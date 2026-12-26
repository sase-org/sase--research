# Seamless Machine Reboots from SASE TUI & CLI — Architectural Critique & Design

**Bead:** `sase-252` (`sase.md#^reboots`)  
**Date:** 2026-12-26  
**Scope:** Local machine reboots initiated from `sase tui` and `sase reboot` (with V2 extensibility for enrolled remote machines)

---

## Executive Summary & Verdict

**Verdict: Build this feature — but reframe it from "kill running agents and restart them" into "Planned Host Checkpoint & Boot-Verified Wave Resume."**

Rebooting a SASE workstation (for example `athena` after a kernel upgrade) is genuinely disruptive today: `systemd` abruptly terminates active LLM runs mid-turn, slices `FINALIZING` commits and staged handoffs, permanently drops non-epic waiting/queued agents, leaves command monitors `lost` behind a broken resume hint, and boots straight into `stale_running_cleanup` and `epic_rearm` races.

At the same time, implementing the raw requirement literally (*kill running agents, reboot, restart them*) would destroy uncommitted workspace edits, double-spend LLM tokens, risk corrupting commits/sudo gates, fail when `systemctl reboot` or SSH needs credentials, and break `%wait`/clan dependency graphs.

The best surprise from inspecting `sase` and `sase-core` is that **SASE already owns roughly 70% of the hard reliability primitives needed to do this right**:

- **Keep-work stop & continuation (`agent_hijack`)** already pins workspaces, captures verified `RepoSnapshot` diffs, inherits goals, beads, finalizer baselines, opened repos, and narrowed autonomy, and continues turns via transcript forking (`successor_context: fork` with `brief` fallback).
- **Dependency-graph forwarding (`_follow_hijack_successor`)** already keeps `%wait` dependents parked while a predecessor is in custody and automatically re-targets them onto the continuation successor once resumed.
- **Finish-boundary locking (`finish_boundary`)**, **boot identity (`current_boot_id`)**, **systemd user lingering (`Linger=yes` on `sase.service`)**, **SSH remote readiness probes (`probe_git_remote_auth`)**, **TUI prompt-draft stashing (`Q` menu)**, and **interactive `/dev/tty` terminal handoff (`suspend_for_external_tool`)** all already exist and are battle-tested.

The recommended design introduces a small, Rust-owned `reboot` domain in `sase-core` (manifest schema, deterministic entity planner, state machine, and fail-open admission fence) orchestrated by a Python pre-reboot/post-boot coordinator, surfaced through:

1. **TUI:** `Q` Quit/Restart menu (`4`/`b` Reboot machine), Command Palette (`;`), Command Line (`:reboot`), and Admin Center → Machines (`b`), opening a clean **Reboot Flight-Check** modal with live **Shutdown Choreography** and an abort-in-place escape hatch.
2. **CLI:** `sase reboot` (interactive flight-check + `--mode checkpoint|drain|fresh`, `--dry-run`, `--drain-wait`, `--yes`, `--json`) plus `status`, `resume`, `abort`, and `history`.
3. **Post-boot:** Automated `boot_id`-verified resumption through `sase.service` / a fast `reboot_resume` scheduler job in three dependency-safe waves (**Wave 0** waiters/queued → **Wave 1** safe monitors → **Wave 2** checkpointed runners & fresh restarts), gated on network + SSH readiness and summarized in a single calm notification card.

---

## 1. Critique of the Original Plan & Proposed Requirement Adjustments

### Is This a Good Idea?

**Yes.** SASE turns a developer workstation into a continuously busy agent factory: epics, research swarms, `%wait` chains, verification monitors, and long-running coding turns are almost always active. Without first-class reboot support, Bryan faces an ugly choice every time Debian or macOS needs a restart:

- **Wait manually** for hours until every agent finishes (and manually hold off new automation), or
- **Reboot raw**, accepting lost mid-turn work, stranded non-epic waiters, half-settled monitors, and manual cleanup afterward.

Building reboot coordination into SASE directly addresses a real, recurring operational pain point and fits naturally alongside `sase service`, `sase agent hijack`, `sase agent auto-restart`, and `epic_rearm`.

### Five Flaws in a Naive "Kill & Restart" Plan

1. **Naive kill + fresh restart throws away in-progress work and LLM spend.**  
   `sase agent restart` (`src/sase/agent/_restart_execute.py`) kills the agent, deletes its artifacts directory, releases its workspace, and re-runs `raw_prompt.md` from scratch. Interrupting a 15-minute coding turn with 8 edited files and discarding both the edits and the reasoning trace wastes real money and time—and fails outright on multi-segment prompts or rows lacking `raw_prompt.md`.
2. **Killing `FINALIZING` turns or settling gates is actively unsafe.**  
   Once a turn crosses `begin_finish` (`src/sase/turns/finish_boundary.py`), it is committing, pushing, or adopting a staged handoff (`decisions:handoffs-end-through-host-completion`). Similarly, an approved gate (`gate_state == "settling"`) or `sase sudo` runner may be executing root or git commands. Killing these mid-flight risks half-pushed work, corrupted state, or lost staged handoffs.
3. **Active SASE work is 11 distinct entity classes, not just "running agents."**  
   Pending human gates and human-hijacked agents are already durable on disk and must *not* be killed or auto-restarted. Pure `sleep <dur>` monitors already survive reboots natively (`src/sase/monitor/reconcile.py`). Standalone `%proc` commands and `!!` oneshots are arbitrary shell commands that cannot be blindly re-executed after boot without risking non-idempotent side effects. Remote agents on enrolled machines (`apollo`) are unaffected by a local reboot.
4. **Privilege and credential failures happen *after* the point of no return unless checked upfront.**  
   Live verification on `athena` shows `org.freedesktop.login1.Manager.CanReboot` returns `"challenge"` (`pkcheck` exits `2`: authentication required). On macOS, `shutdown -r now` always requires `sudo`. Prompting for a password *after* killing agents leaves all agents dead if the user cancels or mistypes. Likewise, if `sase.service` lacks systemd lingering or relies on an ephemeral login-shell `SSH_AUTH_SOCK`, agents will either fail to wake on boot or crash immediately with `Permission denied (publickey)`.
5. **Post-boot startup has four dangerous race conditions.**  
   Within seconds of boot: (a) `stale_running_cleanup` (5s interval) sweeps unpinned dead-PID workspace claims; (b) `epic_rearm` (60s interval) scans previous-boot dead epic waiters and could double-launch them; (c) `wait_checks` (2s interval) could misfire if runners resume before waiters; and (d) `sase.service` under `WantedBy=default.target` with `Linger=yes` can launch before DNS/Tailscale/network routes come up.

### Proposed Requirement Adjustments

The single original requirement should be refined into eight explicit, testable requirements:

| # | Original vs. Adjusted Requirement | Justification |
|---|---|---|
| **R1** | **Adjusted:** Preserve work by default via **Checkpoint & Continue** (workspace pin + git snapshot + transcript fork/brief) for workspace-backed `RUNNING` turns; offer **Fresh Restart** (`--fresh`) and **Drain Until Idle** (`--mode drain`) as explicit modes. | Prevents discarding uncommitted edits and LLM spend while keeping clean-slate restart and zero-interruption drain one keypress away. |
| **R2** | **Added:** Never kill `FINALIZING` turns, settling `GATE` executions, or in-flight scheduler chop launch batches unless `--force`; drain them first under a bounded grace window. | Upholds `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`, and `decisions:canceled-bead-stops-agents`. |
| **R3** | **Added:** Re-arm **all** pre-provider turns (`STARTING`, `WAITING`, `QUEUED`) across both epics and non-epic clans/waits, preserving `%wait` graphs, names, goals, beads, and absolute `%until`/`%duration` deadlines—while fencing `epic_rearm` to prevent double launches. | Closes the gap where non-epic waiters currently vanish on reboot and prevents racing `epic_rearm`. |
| **R4** | **Added:** Leave already-durable passive state untouched (pending gates, human-initiated hijacks, pure-sleep monitors, remote agents); warn rather than auto-rerun arbitrary transient procs/oneshots and non-idempotent command monitors. | Respects human custody and prevents dangerous blind re-execution of side-effecting shell commands. |
| **R5** | **Added:** Run **upfront preflight & authentication before stopping any agent** (`sase.service` unit, Linux `Linger`, unattended GitHub SSH durability, OS reboot auth on `/dev/tty`), plus an **Abort & Resume In Place** escape hatch if cancelled or OS reboot fails. | Guarantees a cancelled password prompt or failed reboot never strands agents dead. |
| **R6** | **Added:** Gate post-boot resumption on **`boot_id` change + network/DNS + SSH readiness** (pausing cleanly into `awaiting_auth` with a notification instead of crash-storming if SSH is `denied`), and re-check whether any bead was canceled while down. | Eliminates post-boot `NameResolutionError` / `Permission denied` failure storms and honors `decisions:canceled-bead-stops-agents`. |
| **R7** | **Added:** Hard-refuse `sase reboot` inside any SASE agent or monitor (`SASE_AGENT`, `SASE_AGENT_NAME`, `SASE_MONITOR_ID`, exit `2`). | Matches `decisions:global-install-is-human-only` and `sase service start` agent guards: agents may propose a reboot via `/sase_gate`, never execute one. |
| **R8** | **Scoped for V2:** Local reboot ships first; keep CLI (`-m/--machine`), manifest, and Machines-tab hooks designed so remote machine reboot (`apollo`, etc.) layers cleanly over `ssh -t` + fleet health polling in V2. | Delivers immediate reliability on the primary host without conflating local kernel restart with fleet transport recovery. |

---

## 2. Codebase Audit: Reusable Primitives & Discovered Gaps

### Existing SASE Primitives We Should Build On (Not Reimplement)

| Subsystem | Key Files | Role in Seamless Reboots |
|---|---|---|
| **Agent Hijack Custody & Keep-Work Continuation** | `src/sase/agent/hijack/stop.py`, `_preview_prompt.py`, `_recovery_successor_inheritance.py`, `sase-core/crates/sase_core/src/agent_hijack/` | Ordered stop protocol, workspace pinning, `RepoSnapshot`, mandatory goal/bead/baseline/repo/autonomy inheritance, and `fork`/`brief` transcript continuation. |
| **Wait Dependency Hijack Following** | `src/sase/core/wait_dependency_resolution/_index_hijack_queries.py`, `_hijack_follow.py` | Automatically keeps `%wait` dependents parked while a predecessor is in `pending` hijack custody and follows `recovery.successor` once resolved. |
| **Finish Boundary & Graceful Save** | `src/sase/turns/finish_boundary.py`, `src/sase/agent/bead_stop/preserve.py`, `src/sase/workspace_provider/repo_snapshot.py` | Protects `FINALIZING` turns from stop races; provides idempotent git snapshots (`refresh_repo_snapshot`). |
| **User-Kill Intent & Process Verification** | `src/sase/agent/_user_kill_intent.py`, `src/sase/agent/running.py`, `src/sase/axe/runner_kill_provenance.py` | Durable kill-intent marker with typed `mode` field (already supports `hijack` and `bead_cancel`; cleanly extensible to `reboot`) and verified process-tree teardown. |
| **Boot Identity & Service Host** | `src/sase/service/boot.py`, `host_lifecycle.py`, `platform_managers.py`, `platform_units.py` | Cross-platform `current_boot_id()` (`/proc/sys/kernel/random/boot_id` on Linux, `kern.bootsessionuuid` on macOS), systemd/launchd unit + `Linger` inspection, `sase.service` auto-start at boot. |
| **SSH Credential Durability Probe** | `src/sase/service/ssh_agent.py` | `probe_git_remote_auth()` distinguishes `ready`, `denied`, and `unknown` (offline) without false positives. |
| **Stale Sweep & Epic Re-Arm** | `src/sase/ace/scheduler/stale_running_sweep.py`, `src/sase/bead/epic_rearm.py`, `sase-core/crates/sase_core/src/bead/epic_rearm.rs` | `stale_running_cleanup` already respects pinned claims & hijack custody; `epic_rearm` already skips slots carrying `user_kill_intent`. |
| **Monitor Reboot Reconciliation** | `src/sase/monitor/reconcile.py`, `src/sase/agent/hijack/_rerun_monitor.py` | Pure `sleep <dur>` monitors already survive reboots and settle at deadline; hijack already has a monitor-rerun adapter. |
| **TUI Quit/Restart & Terminal Handoff** | `src/sase/ace/tui/modals/quit_options_modal.py`, `quit_impact.py`, `actions/axe_quit.py`, `actions/agents/_notification_sudo.py` | Existing `Q` menu, prompt-draft stashing (`@`), in-flight chop launch detection (`find_inflight_chop_launches`), and `/dev/tty` `suspend_for_external_tool`. |

### Two Concrete Gaps / Bugs Uncovered During Research

1. **Broken post-reboot lost-monitor recovery command (`src/sase/monitor/reconcile.py` vs `src/sase/monitor/resume.py`):**  
   When a non-sleep monitor dies across a reboot, `_post_reboot_lost_notice()` (`reconcile.py:153`) posts a notification telling the user `Recover with sase monitor resume <short_id>`. However, `_validate_resume_request()` (`resume.py:264`) unconditionally refuses `lost` monitors with `"monitor is lost; that state is inspection-only"`. As part of reboot work (or a small companion fix), `lost` monitors should either advertise a working rerun/continue command or allow explicit recovery.
2. **Goal-binding preservation on fresh restarts (`src/sase/agent/_restart_execute.py`):**  
   `execute_agent_restart()` preserves `relaunched_launch_bead_env` and `relaunch_commit_expectation_env`, whereas `decisions:goals-host-binds` requires every resumed turn to stay bound to its original `goal:<id>`. `agent_hijack` already enforces this via `require_recovery_inheritance()`; fresh restarts and waiter re-arms used by `sase reboot` must explicitly propagate the original turn's bound goal as well.

---

## 3. Design Alternatives Compared

| Dimension | A. Naive Kill & Fresh Restart | B. Drain-Only (Wait Until Idle) | C. Checkpoint-Continue + Wave Resume + Optional Drain **(Recommended)** | D. OS Hibernate / CRIU / Provider Native `--resume` |
|---|---|---|---|---|
| **Works across kernel upgrades?** | Yes | Yes | **Yes** | **No** (hibernation restores the old kernel; CRIU cannot survive kernel ABI changes or open HTTPS/TLS streams) |
| **Preserves uncommitted edits & mid-turn reasoning?** | No (wiped) | Yes (waits for finish) | **Yes** (workspace pinned, snapshotted, transcript forked/briefed) | Partial (fragile across providers) |
| **Time to reboot when long agents run** | Fast (~10s) | Slow (10–60+ min) | **Fast default (~15–30s)**, with `--mode drain` when user isn't in a rush | Fast |
| **Preserves `%wait`, clans, deadlines, goals, beads?** | Partial / fragile | Only after running finish; waiters still lost! | **Yes** (Wave 0 re-arm + `_follow_hijack_successor` + goal/bead inheritance) | No |
| **Respects SASE decisions?** | Violates work preservation | Doesn't solve urgent reboots | **100% aligned** (`single-turn-agents`, `host-owned-completion`, `rust-core-required`, `hold-pull-fail-open`, `adapters-normalize-harnesses`) | Violates `single-turn-agents` & `adapters-normalize-harnesses` |
| **Implementation complexity** | Low, high bug risk | Low, incomplete | **Moderate** (leverages `agent_hijack` + `sase-core` rather than inventing a second custody engine) | Very high, unmaintainable |

**Why not provider-native session resume (`claude --resume`, `codex resume`, etc.)?**  
Per `decisions:single-turn-agents` and `decisions:adapters-normalize-harnesses`, SASE deliberately normalizes every provider CLI onto a single-turn contract and owns continuation state itself. Provider session IDs vary wildly in durability across Claude, Codex, Gemini/AGY, and Grok, do not guarantee workspace/finalizer-baseline consistency, and cannot carry SASE's bead/goal/autonomy invariants. By contrast, SASE's own `agent_hijack` continuation (`successor_context: fork` with budget-checked `brief` fallback) works identically across every provider today.

---

## 4. Recommended Architecture

### 4.1 Rust Core Boundary (`sase-core/crates/sase_core/src/reboot/`)

Per `decisions:rust-core-required` and `rust_core_backend_boundary.md`, CLI, TUI, scheduler (`stale_running_cleanup`, `epic_rearm`, `wait_checks`, `reboot_resume`), and future fleet/mobile surfaces must all evaluate the exact same reboot manifest, planner rules, and admission fence. Put all deterministic logic in a new flat `sase_core::reboot` module (bound via `crates/sase_core_py/src/reboot/`):

- **Durable store (`~/.sase/reboot/`):**
  - `active.json` (atomic write + `fsync` under `reboot.lock` via `store_lock.rs`), schema version `REBOOT_WIRE_SCHEMA_VERSION = 1`.
  - `history/<reboot_id>.json` (archived on terminal state for `sase reboot history`).
- **Core types & functions:**
  - `plan_reboot(facts: RebootPlanInputWire) -> RebootPlanWire` — pure classifier mapping every observed entity to a deterministic disposition, resume wave (`0`, `1`, `2`), and preflight warnings/blockers.
  - `advance_reboot_state(manifest: RebootManifestWire, event: RebootEventWire) -> RebootManifestWire` — validated state-machine transition with per-item CAS (`pending → stopped → launching → resumed | failed | skipped`) so a crash mid-resume never double-launches.
  - `reboot_admission_blocked(path, current_boot_id, now_unix) -> RebootFenceVerdictWire` — fast, pull-evaluated admission fence mirroring `decisions:hold-pull-fail-open`: blocks new launches while `draining`, `checkpointing`, `rebooting`, or `resuming`, carries a bounded `fence_expires_at` backstop (default 15m during shutdown, refreshed during active post-boot resume), and **fails open** on unreadable/corrupt JSON with a loud warning rather than wedging the host.

### 4.2 Manifest State Machine

```mermaid
---
title: "What states does a Reboot Manifest move through?"
accTitle: "Reboot Manifest state machine"
accDescr: "Persisted states of active.json after upfront auth: Draining, Checkpointing, Rebooting, Awaiting Auth, Resuming, and terminal Aborted or Completed/Partial."
---
stateDiagram-v2
  state "Draining (fence armed)" as DRAINING
  state "Checkpointing (workspaces pinned)" as CKPT
  state "Rebooting (old boot_id)" as REBOOTING
  state "Awaiting Auth (new boot_id)" as PAUSED
  state "Resuming (Waves 0, 1, 2)" as RESUMING
  state "Aborted (resumed in place)" as ABORTED
  state "Completed / Partial" as DONE

  DRAINING --> CKPT : finishing settled
  DRAINING --> ABORTED : user aborts
  CKPT --> REBOOTING : manifest sealed
  CKPT --> ABORTED : user aborts
  REBOOTING --> ABORTED : OS reboot failed (same boot)
  REBOOTING --> RESUMING : new boot_id & SSH ready
  REBOOTING --> PAUSED : new boot_id, SSH denied
  PAUSED --> RESUMING : sase reboot resume
  RESUMING --> DONE : items settled & fence lifted

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class DRAINING,CKPT,REBOOTING,RESUMING focus
  class PAUSED,ABORTED decision
  class DONE outcome
```

*Caption: Every persisted state of `~/.sase/reboot/active.json` is keyed by `boot_id` so pre-reboot aborts or failed OS reboots resume work in place on the old boot, while post-boot recovery only runs after the kernel actually restarts and SSH auth is verified.*

*(Verified with `@mermaid-js/mermaid-cli@12.0.0` PDF config: 776.5 × 1094 px, 81.6% PDF fit, visual PNG inspection passed.)*

### 4.3 Complete Entity Disposition Matrix

`plan_reboot()` classifies every active local entity deterministically:

| Entity / State | Pre-Reboot Action | Post-Boot Wave & Action | Why |
|---|---|---|---|
| **`FINALIZING` agent** (`declaring`/`executing`/`finalizing` or past `begin_finish`) | **Wait to finish** (respects `finish_boundary`; bounded timeout, default 60s; never killed unless `--force`) | None (already settled!) | Prevents corrupting commits, pushes, or staged-handoff adoption. |
| **Settling `GATE` turn** (`gate_state == "settling"`, active option/sudo execution) | **Wait to finish** (never killed unless `--force`) | None | Never slice approved root or git commands mid-execution. |
| **In-flight scheduler chop batch** (`find_inflight_chop_launches`) | **Wait to finish**, then stop `scheduler` before OS reboot | None (newly launched members enter normal scan) | Prevents dropping half-launched chop proposals. |
| **`RUNNING` / `RETRYING` workspace agent** (`provider_running`, numbered workspace) | **Checkpoint-stop** via `stop_agent_for_hijack(..., source="reboot", reason="planned reboot")` — pins workspace, writes `RepoSnapshot`, tags manifest `hijack_id` | **Wave 2:** Auto-continue via `hijack` `continue` (`fork`/`brief` transcript, inherited workspace, goal, bead, baseline, opened repos). In `--fresh` mode: clean stop & fresh relaunch. | Preserves edits and reasoning; `_follow_hijack_successor` keeps `%wait` chains intact automatically. |
| **`RUNNING` `+home` / unnumbered workspace agent** | **Clean stop** (`mode="reboot"` kill intent) | **Wave 2:** Fresh relaunch of stored prompt (preserving name, goal, bead, autonomy) | `+home` has no numbered workspace to pin (`agent_hijack` explicitly refuses `home_mode`). |
| **`STARTING` / `WAITING` / `QUEUED` turn** (epic *and* non-epic!) | **Record** prompt, name, clan, `%wait`, `%queue`, `%tab`, `%tribe`, bead, goal, and **absolute `wait_until` ISO deadline**; clean stop with `mode="reboot"` kill intent | **Wave 0 (first!):** Re-arm under original name & directives (converting relative `%wait:<dur>` to remaining `%wait:<iso-deadline>`; releasing immediately if deadline elapsed) | Zero extra session turns; re-arming waiters *before* Wave 2 runners guarantees no waiter misses a fast upstream completion; `mode="reboot"` intent prevents `epic_rearm` double-launch. |
| **Running `MONITOR` — pure `sleep <dur>`** | **Leave untouched** (do *not* write `user_kill_intent`) | Handled natively by `monitor/reconcile.py` (`monitor_rearmed_after_reboot`) | Existing reboot-proof timer already keeps its deadline promise. |
| **Running `MONITOR` — command** (`just check`, `-f` verify, CI watch, custom) | **Wait during drain grace**; if still running at cutoff, stop via hijack-monitor adapter (`_stop_monitor`) | **Wave 1:** Auto-rerun if profile is declared idempotent (`verify`, `watch`, or user-checked in Flight-Check modal); otherwise park in `held` with a one-key `Rerun monitor` post-boot notification | Avoids re-running non-idempotent side-effecting shell commands without consent while seamlessly re-verifying safe checks. |
| **Pending `GATE` turn** (Plan, Question, Launch, TaskTriage, Sudo, Custom) | **Leave untouched** | Already durable under `~/.sase/interaction_requests/` | No live process; survives reboots natively. |
| **Already-`HIJACKED` agent** (human custody) | **Leave untouched** (excluded from manifest) | Remains `HIJACKED` for the human | Never steal human custody! Only manifest-owned `reboot` hijack IDs auto-resume. |
| **Standalone `%proc` / `!!` oneshots / active `sase agent hold`** | **Warn in preflight**; stop cleanly on shutdown | **Do not auto-rerun** (list in post-boot summary as stopped transient work) | Arbitrary shell commands are not safely idempotent; PID-scoped holds expire on reboot. |
| **Remote agents** (on `apollo`, etc.) | **Leave untouched** | TUI reconnects to fleet after boot | Local reboot affects only local runners. |
| **Unsent TUI prompt draft / pending TUI launches** | **Stash automatically** via existing `_stash_prompt_bar_before_restart` | Remind in post-boot welcome card (`press @ to restore`) | Reuses existing `Q` menu guarantee that no typed text is lost. |

### 4.4 Pre-Reboot Choreography (6 Safe Steps)

1. **Agent Guard:** If `SASE_AGENT`, `SASE_AGENT_NAME`, or `SASE_MONITOR_ID` is set, refuse immediately (exit `2`) and instruct the agent to propose a reboot via `/sase_gate` or `sase sudo`.
2. **Read-Only Preflight & Preview:** Snapshot all local agents, monitors, gates, oneshots, chop batches, and TUI state. Run four fast readiness checks:
   - `sase.service` native unit installed & enabled (`linux_unit_enabled` / `darwin_unit_active`).
   - Linux `loginctl Linger=yes` (`linux_linger_enabled`) — warn if disabled ("agents will resume after you log back in, not automatically at boot"). On macOS, note LaunchAgent starts at GUI login.
   - Unattended GitHub SSH durability (`probe_git_remote_auth` with login-shell `SSH_AUTH_SOCK` stripped, reusing `sase.service.ssh_agent`) — warn loudly if `denied`.
   - OS reboot capability & auth method: on Linux check `org.freedesktop.login1.Manager.CanReboot` (`"yes"` = passwordless, `"challenge"` = interactive auth needed); on macOS require `sudo` (or configured `reboot.command`).
3. **Upfront Authentication (Before Stopping Anything!):**  
   If interactive auth is required (`CanReboot == "challenge"` or macOS), authenticate **now** on `/dev/tty` (from TUI, via `suspend_for_external_tool`, matching `_notification_sudo.py`), e.g. validating a fresh sudo ticket (`sudo -v`) or invoking a tiny signed `sase_sudo_runner` reboot lease. If the user hits `Ctrl+C` or fails auth, **zero agents were touched** and the operation cancels cleanly.
4. **Arm Fence & Drain:**  
   Atomically write `~/.sase/reboot/active.json` (`state: "draining"`, `pre_reboot_boot_id: current_boot_id()`, `fence_expires_at: now + 900`). The fail-open admission fence immediately blocks new launches across `launch_agents_from_cwd`, `launch_admission`, `wait_checks`, `epic_rearm`, `agent_auto_restart`, and `scheduler` jobs. Wait for `FINALIZING` turns, settling gates, and in-flight chop batches (and in `--mode drain`, all running agents & monitors; in default `checkpoint` mode, a short configurable grace window e.g. `--drain-wait 30s` with instant `[i] Interrupt now` / `[Esc] Abort`).
5. **Checkpoint & Stop (Parallel with Bounded Workers):**  
   In parallel (like `bead_stop/crew.py`, up to 8 workers), checkpoint eligible workspace runners via `stop_agent_for_hijack(..., source="reboot")`, stop `+home` runners and pre-provider waiters/queued turns with `mode="reboot"` kill intent (writing each item's `hijack_id` or prompt/directive/deadline/goal/bead snapshot into `active.json` as it completes), and stop remaining command monitors. Refresh `active.json` atomically after every item.
6. **Seal, Stop Scheduler, & Trigger OS Reboot:**  
   Stash TUI prompt draft, stop the `scheduler` service proc cleanly (`stop_service_proc("scheduler")`, so no last-millisecond chop fires during OS teardown—note `ServiceStop` is already boot-scoped by `boot_id` in `sase-core/crates/sase_core/src/service/state.rs`, so `scheduler` automatically starts again on the new boot!), mark `active.json` `state: "rebooting"` + `fsync`, exit TUI cleanly, and execute the OS reboot (`/usr/bin/systemctl reboot` via polkit if `"yes"`, else `/usr/bin/sudo -n /usr/bin/systemctl reboot` on Linux; `/usr/bin/sudo -n /sbin/shutdown -r now` on macOS; or user-configured `reboot.command`).
   - **If the OS reboot command exits non-zero (or user aborts in steps 4–5):** Immediately invoke `sase reboot abort` — lifts the fence, restarts `scheduler` if stopped, and runs the exact same resume engine **in place on the current boot** so every checkpointed/stopped agent picks right back up within seconds!

### 4.5 Post-Boot Choreography (5 Automated Steps)

When the machine finishes rebooting, `systemd` (with `Linger=yes`) or `launchd` starts `sase.service`, which starts `scheduler` (clearing the previous boot's boot-scoped `scheduler` stop automatically).

1. **Fast Trigger & `boot_id` Verification:**  
   A new builtin job `reboot_resume` (in the fast `waits` or `hooks` routine, `interval: 5s`, filesystem-triggered on `~/.sase/reboot/active.json` so it does zero work when no reboot is active) — plus a one-shot check on `sase.service` startup — reads `active.json`:
   - If `state == "rebooting"` and `current_boot_id() == manifest.pre_reboot_boot_id`: the OS reboot has *not* completed yet (or `sase.service` was manually restarted before reboot). Wait briefly; if past `fence_expires_at`, transition to `aborted`/`needs_attention` and notify.
   - If `state == "rebooting"` and `current_boot_id() != manifest.pre_reboot_boot_id`: **reboot confirmed!** Extend `fence_expires_at` by 10m and enter readiness check.
2. **Post-Boot Readiness Gate (Network, DNS, SSH):**  
   - Poll network/DNS reachability (bounded, default up to 90s, e.g. TCP connect to configured endpoints / `github.com:443`) so `sase.service` launching ahead of `network-online.target` or Tailscale never causes a `NameResolutionError` storm.
   - Check `probe_git_remote_auth()` in the service host's effective environment:
     - `ready` → proceed immediately.
     - `unknown` (still offline after 90s) → proceed with warning or pause if `reboot.require_network: true` (default: pause in `awaiting_auth` / `awaiting_network` with retry backoff and one clear notification!).
     - `denied` (SSH key not loaded / login-shell key lost across reboot) → transition to `awaiting_auth`, **keep workspaces pinned and fence active** (with extended notification), and post one actionable alert: *"Reboot resume paused: GitHub SSH auth denied. Load your key (`ssh-add`) and run `sase reboot resume`."*
3. **Canceled-Bead Recheck (`decisions:canceled-bead-stops-agents`):**  
   Before launching each item, check whether its `assigned_bead_id` was canceled or closed while the host was down (e.g. synced from another machine or Bob). If canceled, mark the item `skipped (bead_canceled)`, cleanly release/snapshot its workspace, and do not relaunch.
4. **Dependency-Safe 3-Wave Resume (Idempotent & Staggered):**  
   - **Wave 0 — Waiters & Queued (`WAITING`, `QUEUED`, `STARTING`):** Re-arm first with original names, `%wait` edges, `%clan`, `%queue`, `%tab`, `%tribe`, bound `goal_id`, `assigned_bead_id`, and preserved absolute `%wait:<iso-deadline>`. Because Wave 2's predecessors are still in `pending` hijack custody, `wait_checks` keeps Wave 0 parked cleanly!
   - **Wave 1 — Opted-In Safe Monitors:** Re-launch safe/opted-in command monitors (pure-sleep monitors are already reconciled natively by `monitor/reconcile.py`).
   - **Wave 2 — Checkpointed Runners & Fresh Restarts:** Sequentially (respecting `max_running_agents` / runner slot capacity) resolve each manifest-owned `hijack_id` via `sase.agent.hijack.recover(..., action="continue")` (automatically wiring `recovery.successor` so Wave 0 waiters follow via `_follow_hijack_successor`!), and relaunch `+home` / `--fresh` turns.
   - Every item transitions atomically `stopped → launching → resumed | failed | skipped` in `active.json` before spawning, ensuring idempotency even if the machine crashes a second time mid-resume!
5. **Lift Fence, Archive, & Publish Single Summary Card:**  
   Clear the admission fence, move `active.json` to `~/.sase/reboot/history/<reboot_id>.json`, and emit **one calm summary notification** (`sender=system.reboot`, icon `⟳`, same single-episode report pattern as `agent_auto_restart`) with a live **Before → Action → Now** table and any retry hints.

---

## 5. User Experience Design: Intuitive, Reliable, and Beautiful

### 5.1 TUI Design

All surfaces follow SASE's established visual grammar: `▌` left accent gutters, semantic color tokens (teal `#5FAFAF` for finishing/services, cyan `#87D7FF` for running/continue, violet `#AF87FF` for waiters/re-arm, amber `#FFAF5F` for warnings/resuming, red `#FF5F5F` for danger/errors), single-key modal accelerators, and cancel-first danger confirmation.

#### Entry Point 1: Updated `Q` Quit / Restart Menu (`QuitOptionsModal`)

Adds one natural bottom rung to the existing `Q` escalation ladder (zero new top-level keymaps needed; also discoverable via `;` Command Palette as `Reboot machine…`, `:` Command Line as `:reboot`, and Admin Center → Machines `b`):

```text
╭─ Quit sase's TUI ────────────────────────────────────────────────╮
│                                                                  │
│   1/s  Quit & Stop Scheduler                                     │
│        Stop the Scheduler and exit.                              │
│                                                                  │
│   2/r  Restart TUI                                               │
│        Reopen the TUI. The service host keeps running.           │
│                                                                  │
│   3/a  Restart TUI & service host                                │
│        Reopen the TUI and restart the service host.              │
│                                                                  │
│   4/b  Reboot machine (athena)                                   │
│        Checkpoint 2 running, 3 waiting · resume after boot.      │
│                                                                  │
│   1/s quit · 2/r restart · 3/a restart + host · 4/b reboot · esc │
╰──────────────────────────────────────────────────────────────────╯
```

#### Entry Point 2: The Reboot Flight-Check Modal

Pressing `4`/`b` (or `:reboot` / Machines `b`) opens a calm, scannable preflight screen **before touching any process**:

```text
╭─ ⟳ Reboot athena ────────────────── [1] Checkpoint  [2] Drain  [3] Fresh ─╮
│                                                                            │
│  Preflight   ✓ sase.service   ✓ linger on   ✓ GitHub SSH   ⚑ sudo prompt   │
│                                                                            │
│  ▌ WAIT TO FINISH (1)                                                      │
│    ● sase-251.land        FINALIZING · 14s       wait up to 60s            │
│                                                                            │
│  ▌ CHECKPOINT & CONTINUE AFTER BOOT (2)                                    │
│    ▶ sase-249.2           RUNNING · 8m           +142/-18 · fork chat      │
│    ▶ research.foo.cld     RUNNING · 3m           +0/-0    · fork chat      │
│                                                                            │
│  ▌ RE-ARM AFTER BOOT (3)                                                   │
│    ◷ sase-249.land        WAITING on sase-249.2  preserve %wait graph      │
│    ◷ nightly-audit        WAITING · 18m left     preserve deadline         │
│    ◷ refactor-core        QUEUED                 re-arm Wave 0             │
│                                                                            │
│  ▌ MONITORS & PASSIVE STATE                                                │
│    ⚙ sase-249.1--mon      MONITOR (just check)   wait 30s, else rerun W1   │
│    ✓ Untouched            2 pending gates · 1 human hijack · 1 sleep mon   │
│    ⚠ Will not restart     1 oneshot (#1 just test) · 1 draft (stashes @)   │
│                                                                            │
│  Enter Authenticate & Reboot · Space Cycle row · 1/2/3 Mode · Esc Cancel   │
╰────────────────────────────────────────────────────────────────────────────╯
```

- **Per-row control (`Space`):** Highlight any agent or monitor row with `j`/`k` and press `Space` to cycle its individual action (`Continue` → `Fresh restart` → `Skip (leave stopped)`; for command monitors: `Rerun W1` ↔ `Pause for manual rerun`).
- **Drain mode (`2`):** Switches the disposition header to `WAIT UNTIL IDLE (3 active) — new launches fenced; reboots automatically once idle`, with zero interrupted LLM turns.
- **Cancel-first safety:** `Esc` or `q` exits cleanly with nothing changed; `Enter` runs upfront auth first so declining `sudo` never stops a single agent.

#### Moment 3: Live Shutdown Choreography (TUI Modal & CLI Live View)

Once confirmed and authenticated, the modal transitions seamlessly into a live progress rail (and the CLI renders the same layout via Rich `Live`):

```text
╭─ ⟳ Rebooting athena ──────────────────────────────────────────────────────╮
│                                                                           │
│  [✓] Auth   [✓] Fence   [●] Drain (18s)   [○] Checkpoint   [○] OS Reboot  │
│                                                                           │
│  ✓ sase-251.land      FINALIZING → committed & settled (4.2s)             │
│  ● sase-249.1--mon    MONITOR (just check) — draining (18s left)          │
│  ○ sase-249.2         queued for workspace snapshot & checkpoint          │
│  ○ research.foo.cld   queued for workspace snapshot & checkpoint          │
│  ○ 3 waiters          queued for clean stop & Wave 0 manifest             │
│                                                                           │
│  i Interrupt drain now · Esc Abort reboot & recover in place              │
╰───────────────────────────────────────────────────────────────────────────╯
```

#### Moment 4: Post-Boot Welcome Card & Agents-Tab State

- While Waves 0–2 are starting after boot, recovering rows in the Agents tab render with a calm amber `⟳ RESUMING` chip (matching `agent_auto_restart`'s `↻ RESTARTING`) instead of red `FAILED`/`KILLED` rows.
- When all waves settle, SASE posts **one** upserted notification card (`sender=system.reboot`, `action=ViewReport`):
  - **Headline:** `⟳ Resumed 6 agents after reboot (athena · down 1m 42s)`
  - **Body table:** Per-agent `Name · Before · Action · Now` (`sase-249.2 | RUNNING | continued → sase-249.2--1 | RUNNING`), plus any skipped/failed rows with exact retry commands and a reminder if a TUI prompt draft was stashed for `@`.

### 5.2 CLI Design (`sase reboot`)

Following `sase/memory/cli_rules.md` strictly:

- **No `list` subcommand** (uses `history` instead) so bare `sase reboot` does **not** trigger `_default_list_subcommands()` delegation — running `sase reboot` runs the interactive flight-check directly!
- **Every public long option has a short alias**, and subcommands/options are sorted alphabetically:

```text
sase reboot [-d DURATION] [-f] [-j] [-m MODE] [-n] [-t DURATION] [-y]
sase reboot {abort, history, resume, status} ...

Options (default reboot action):
  -d, --drain-wait DURATION   Grace period for finalizing/active work before checkpointing (default: 30s)
  -f, --force                 Override soft preflight warnings (linger off, unverified SSH, oneshots)
  -j, --json                  Emit structured JSON (for --dry-run, status, history, resume, abort)
  -m, --mode MODE             checkpoint (default) | drain | fresh
  -n, --dry-run               Read-only preflight & disposition preview; touches nothing (exit 0)
  -t, --timeout DURATION      Max wait time in --mode drain before prompting/aborting (default: none)
  -y, --yes                   Skip interactive confirmation prompt (still requires OS reboot auth)

Subcommands:
  abort     Cancel an active/draining/failed reboot, lift fence, and resume stopped agents in place
  history   Show past reboot manifests and recovery outcomes (-l/--limit N, -j/--json)
  resume    Manually run or retry post-boot recovery (e.g. after loading SSH key) (-n, -j)
  status    Show active reboot/resume progress or most recent reboot summary (-j)
```

- **Exit codes:** `0` = reboot initiated / dry-run previewed / subcommand succeeded; `1` = runtime failure (with recovery instructions); `2` = refused (inside an agent, auth cancelled, or preflight blocker without `-f`); `3` = paused awaiting manual action (`awaiting_auth`).
- **TUI Command Line (`:`) policy (`src/sase/ace/tui/command_line/policies.py`):** `:reboot` (without `status`/`history`/`-n`) opens the TUI Reboot Flight-Check modal directly; `:reboot status`, `:reboot history`, and `:reboot -n` run as ordinary `proc` blocks.

### 5.3 Configuration Surface (`src/sase/default_config.yml`)

Permanent user configuration (not a feature flag):

```yaml
reboot:
  default_mode: checkpoint        # checkpoint | drain | fresh
  drain_wait_seconds: 30          # grace window before interrupting non-finalizing work
  finalizing_wait_seconds: 60     # max wait for FINALIZING turns & settling gates
  post_boot_network_wait_seconds: 90
  pause_on_ssh_denied: true       # pause in awaiting_auth instead of crashing agents
  rerun_safe_monitor_profiles: [verify]
  fence_ttl_seconds: 900          # fail-open backstop if shutdown crashes before OS reboot
  command: []                     # optional explicit argv override (e.g. custom reboot wrapper)
```

---

## 6. Edge Cases, Failure Modes & Mitigations

| Failure / Edge Case | What Could Go Wrong | Mitigation in Recommended Design |
|---|---|---|
| **User cancels `sudo` password** | Agents already killed, machine didn't reboot | Auth happens in Step 3 **before** arming fence or stopping any agent. |
| **OS reboot command fails after checkpointing** | Agents stuck stopped; fence blocks new work | Step 6 detects non-zero exit and immediately runs `abort` → lifts fence, restarts `scheduler`, resumes all checkpointed/stopped agents in place on the current boot. |
| **Power loss / crash mid-checkpoint** | Half the agents stopped, manifest left in `checkpointing` | On next boot, `current_boot_id() != pre_reboot_boot_id` still triggers `reboot_resume` for items already recorded in `active.json`; `epic_rearm` and `stale_running_cleanup` handle anything unrecorded; `fence_expires_at` prevents permanent lock-out. |
| **User clicks Reboot, then reboots manually via OS** | `active.json` is in `draining`/`checkpointing` when boot changes | Post-boot coordinator treats any non-terminal manifest with `pre_reboot_boot_id != current_boot_id()` as eligible to resume all recorded items and lift the fence. |
| **`sase.service` starts before network / Tailscale** | Resumed agents fail with DNS / connection errors | Post-boot Readiness Gate waits up to `post_boot_network_wait_seconds` (90s) before Wave 0–2 launch. |
| **Login-shell SSH agent died across reboot** | Every resumed agent fails `git fetch/push` | Preflight warns before reboot; post-boot probe sees `denied` → pauses in `awaiting_auth` with one actionable notice (`sase reboot resume`). |
| **`epic_rearm` vs `reboot_resume` double-launch** | Same epic launched twice after boot | Planned reboot stops waiters with `user_kill_intent` (`mode="reboot"`), which `epic_rearm.rs` already classifies as `Stopped` and skips; `epic_rearm` remains the safety net for *unplanned* crashes. |
| **`stale_running_cleanup` 5s sweep at boot** | Reaps workspace claims before Wave 2 resumes | Workspace runners are pinned in `agent_hijack` custody, which `stale_running_sweep.py` explicitly preserves (`matching_hijack_record` + `claim.pinned`). |
| **Bead canceled while machine was down** | Resumed agent wastes tokens on canceled work | Step 3 post-boot checks live bead status (`decisions:canceled-bead-stops-agents`); skips & releases cleanly if canceled. |
| **Unplanned reboot (power outage, kernel panic)** | No `active.json` exists | Planned-reboot orchestrator stays silent; existing `epic_rearm`, `monitor/reconcile.py`, and `stale_running_cleanup` handle unplanned crashes cleanly without interference. |
| **Linux `Linger=no` or macOS LaunchAgent** | `sase.service` doesn't start until user logs back in | Preflight warns clearly beforehand; the moment user logs in and `sase.service` boots, `reboot_resume` detects the new `boot_id` and resumes automatically! |

---

## 7. Recommended Implementation Roadmap

This breaks naturally into four clean, independently verifiable phases (plus a well-scoped V2):

1. **Phase 1 — Rust Core Reboot Domain (`sase-core`):**  
   Add `crates/sase_core/src/reboot/` + PyO3 bindings (`reboot_plan`, `reboot_advance`, `reboot_fence_check`, atomic manifest read/write/archive) with exhaustive unit and schema round-trip tests; ratchet `sase-core-revision.txt`.
2. **Phase 2 — Python Orchestrator, Post-Boot Coordinator & Prerequisite Fixes (`sase`):**  
   - Implement `src/sase/reboot/` (fact collector, preflight probes, upfront auth, drain + hijack-checkpoint + waiter-rearm stop engine, abort-in-place recovery, 3-wave post-boot resume).
   - Wire fail-open `reboot_admission_blocked()` into launch admission, `wait_checks`, `stale_running_cleanup`, and `sase_chop_reboot_resume.py`.
   - Extend `user_kill_intent` with `mode="reboot"`, ensure fresh/waiter restarts propagate bound `goal_id`, and fix the `lost`-monitor recovery notice mismatch in `src/sase/monitor/reconcile.py` / `resume.py`.
3. **Phase 3 — CLI (`sase reboot`):**  
   Add `sase reboot` (`abort`, `history`, `resume`, `status`, bare reboot with `-m`, `-d`, `-n`, `-y`, `-f`, `-t`, `-j`), Rich preflight table + Live progress view, agent guard refusal, and docs (`docs/reference/cli/reboot.md`).
4. **Phase 4 — TUI Experience (`sase tui`):**  
   Add `4`/`b` to `QuitOptionsModal`, build the **Reboot Flight-Check** and **Live Choreography** modals, wire `:reboot` command-line policy, `;` Command Palette entry, Admin Center → Machines `b` binding, Agents-tab `⟳ RESUMING` chip, and the single-episode post-boot summary notification card.
5. **Future V2 — Remote Machine Reboots (`sase reboot -m <alias>` & Machines Tab `b`):**  
   Delegate remote reboot initiation over `ssh -t <target> sase reboot ...` (reusing `sase sudo`'s remote SSH handoff), then run a lightweight local background watcher polling `sase machine status <alias>` until the remote returns with a new `boot_id` and reports resume completion.
