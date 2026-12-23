# Canceling an Obsidian Task → Canceling the Bead → Killing Corresponding Agents

> **Research report (`gem`)** · 2026-12-23 · bead `sase-249` · Task `sase_bob.md#^canceled-bead-kills-agents`
>
> **Request:** *Canceling an Obsidian task should cancel the bead, which should kill the corresponding agent(s)!* — lead the design so it is intuitive, reliable, and beautiful; critique the plan; call out justified requirement adjustments; and end with a recommended solution.

---

## Executive Verdict

**Build it — with six deliberate architectural adjustments.**

The two-hop decomposition you proposed (`Obsidian task canceled → bead canceled → corresponding agent(s) killed`) is **fundamentally the right architecture**. Because the bead is already the canonical control plane between Bob (`sase-bob`) and SASE (`sase` / `sase-core`), owning agent termination at the **bead-cancellation layer** rather than inside `sase-bob` gives you three structural wins at once:

1. **One engine for every surface:** Canceling a bead from Obsidian (`sase-bob`), the SASE CLI (`sase bead close -R canceled`), the SASE TUI (`BeadCloseModal`), or Telegram/Mobile gateway executes the exact same verified termination policy.
2. **Multi-machine convergence for free:** Because bead events sync via git (`beads` sidecar) across `athena`, `apollo`, and Mac, canceling an Obsidian task on Mac or a bead on `athena` can reliably terminate a running agent on `apollo` without requiring direct SSH or bespoke RPC.
3. **Clean ownership boundaries:** `bob-cli` stays SASE-free (owns vault bytes), `bob-plugins` stays UI + paired gateway, `sase-bob` only cancels beads and renders Agent Notes, and `sase-core` + `sase` own the deterministic kill planner and process teardown.

**However, a literal, naive implementation (`close_in_store` + `kill_named_agent(bead_id)`) would silently fail or corrupt state in seven verified ways in today's codebase:**

1. **Direct contradiction with `decisions:live-bead-not-snapshot` (landed hours ago in `sase-23l`):** Today, canceling a bead emits a passive `◈ BEAD CANCELED` stderr reminder and deliberately leaves monitors running (`sase-23l` landing note: *"canceling a bead leaves its monitor running"*).
2. **Orphaned research swarms and child epics:** In a research swarm (`src/sase/bead/work_sase_swarm.py`), only the bead owner (`.plan` or `.final`) carries `bead_id`; all sibling researchers (`.cdx`, `.cld`, `.grk`, `.gem`), `.final`, `.linker`, `.image`, and `.audio` carry only `agent_clan`. And closing a sponsor `bob` bead that spawned a child epic (`parent_id == bead_id`) is **refused** without `force=True` (`sase-core: crates/sase_core/src/bead/mutation/close_remove.rs`).
3. **A 2-second wake-up race in `wait_checks`:** `src/sase/axe/run_agent_wait_deps.py` wakes `%wait` waiters whenever waited-on bead IDs appear in `closed_ids` — **without distinguishing `done` from `canceled`** — and wakes downstream agents when upstream agents exit. Killing upstream workers before downstream waiters (`.land`, `.final`, `.plan`) will actively launch downstream agents on a canceled bead.
4. **Cross-machine & spawn races:** Synchronous killing inside `sase bead close` cannot reach another host (`apollo` vs `athena`), misses in-flight `sase bead work` launch procs, and diverges across SASE's eight separate `project.close(..., resolution="canceled")` call sites.
5. **Silent `origin="host"` and `no_push=True` bugs in `sase-bob`:** `bob-sase-dispatch-tick` inherits `SASE_BEAD_EVENT_ORIGIN=host` from `src/sase/axe/chop_runner_script.py`, and `sase-bob`'s `close_in_store` never wraps its write in `bead_event_origin("bridge")` and uses `no_push=True`, bypassing `publish_changes`.
6. **False `✕ Failed · run failed` alerts in `sase-bob` harvest:** Killing a worker writes `done.outcome = "killed"`, which `sase-core`'s `host_completion_verdict` classifies as `verdict = "failed"`. `sase-bob`'s `_stopped_cancellation` (`harvest.py`) only accepts `verdict in ("", "unknown")`, so every canceled-and-killed agent would flip the Obsidian Agent Note to **`✕ Failed · run failed`** and fire a failure notification instead of **`⊘ Dropped · task canceled`**. (And `_map_research` does not check `_stopped_cancellation` at all.)
7. **Moved or archived canceled tasks vanish into `task_not_found`:** `harvest.py` queries `request.anchor`, which goes stale after `bob task move` or `bob task archive` (even though `bob` updates the agent note's `task:` frontmatter), and `bob agents requests --task` skips the `done/` archive folder (`live_notes` in `bob-cli: src/native/agents/requests.rs`).

The design below resolves every one of these cleanly.

---

## Critique of the Plan & Justified Requirement Adjustments

Is the idea sound? **Yes.** When you cancel a task in Obsidian (`[-]`) or cancel a bead in SASE, keeping an LLM swarm or multi-phase epic running wastes tokens, creates merge-conflict noise, risks stray PRs/commits, and forces you to chase agents down manually in ACE just to press `x`.

At the same time, making cancellation automatically destructive (sending `SIGTERM` / `SIGKILL` to live processes across hosts) changes the risk profile from *"annoying leftover run"* to *"accidental click killed a 25-minute research swarm."* Every adjustment below makes the behavior predictable, safe, and coherent across all five repositories:

| # | Original statement / implicit assumption | Justified adjustment | Why |
| :-: | :--- | :--- | :--- |
| **1** | *"Cancel the bead, which should kill the agent(s)"* alongside `decisions:live-bead-not-snapshot` | **Carve out `resolution == "canceled"` (with `origin ∈ {human, bridge}`) from passive reminders into an active stop**, and record a superseding decision (`decisions:canceled-bead-stops-agents`). Keep `done` and `superseded` non-killing by default; add `--keep-agents` opt-out on CLI/TUI. | Notes, edits, and reopens are *steering* (keep working); `canceled` is *stop*. Passive reminders waste full turns and can trigger a recovery turn just to read the cancel. `done` closes happen while the agent/finalizer is still settling and must never kill. `origin ∈ {human, bridge}` ensures host bookkeeping or agent writes never silently kill siblings. |
| **2** | *"Kill the corresponding agent(s)"* (singular/simple lookup) | **Kill the entire execution graph in strict reverse dependency order:** admission grants & launch procs → pending gates → downstream waiters (`.plan`, `.linker`, `.final`, `.land`) → live monitors & prepared completions → upstream workers (researchers, phases, direct worker). Guard `wait_checks` and unattended launch claim against canceled beads. | Prevents orphaned swarm siblings (`work_sase_swarm.py`), stops `wait_checks` (2s cadence) from waking `.final`/`.land` during teardown, prevents prepared completions from auto-committing canceled work, and covers delegated child epics via `force=True` cascade. |
| **3** | Synchronous kill inside `sase bead close` | **Two-speed engine:** (a) immediate local kill fast-path (`<1s`) for same-host UX, plus (b) durable axe reconciler backstop in the 10s `waits` lane woken by `sidecar_auto_sync` / `publish_synced_changes`, keyed by **unseen `IssueClosed(canceled)` event ID** against `sase-23l`'s `baseline_event_ids`. | Handles cross-machine cancellation (`mac`/`athena` → `apollo`), eliminates spawn/handoff races, unifies all 8 close entrypoints, costs `O(live agents)`, and **never kills intentional post-cancel inspection runs** (`CLOSED-BEAD LAUNCH:`) or reopened beads because their baseline already contains the old cancel event ID. |
| **4** | Blanket kill of everything attached to the bead | **Preserve hard safety boundaries:** never kill or unpin **hijacked** agents (`held_record_for_agent`), never tear a **settling** gate decision (`GateKillGuard`), and never kill an in-flight **epic-launch** monitor mid-creation (let it finish or let the reconciler sweep what it creates). | Hijacked workspaces hold your live interactive session; settling gates may be mid-`sudo` or mid-`git push`; half-killed epic launches leave torn bead trees (`interrupt.py`). |
| **5** | *"Canceling an Obsidian task"* (vs completing `[x]` or deleting/moving) | **Trigger mid-run cancellation strictly on `lane == "cancelled"` (`[-]`) — never on `[x]` (Done) or `task_not_found`.** Resolve via `note.task` first (handling moved tasks) and add explicit archive-path read support in `bob-cli` so already-archived `[-]` tasks still resolve as `cancelled`. Keep cancellation **one-way** (Obsidian `[-]` → SASE bead cancel, never SASE bead cancel → Obsidian `[-]`). | `[x]` mid-run is a human completion, not a cancellation (and pre-launch `[x]` already drops cleanly). `task_not_found` can result from a sync conflict or move and must fail safe, never kill. One-way propagation preserves the core Bob rule: *only Bryan settles the Obsidian task checkbox*. |
| **6** | Silent background kill with no UI guard or non-canceling stop gesture | **(a) Obsidian live-agent cancel guard:** warn with a single-keystroke confirm modal (`↵ Cancel & stop agent · Esc Keep open`) when canceling a task with an active agent. **(b) Clean `⊘ Dropped` landing** in `sase-bob` with zero false failure notifications. **(c) Upgrade SASE `BeadCloseModal` & CLI output** to preview/report exact stopped agents. **(d) Companion phase:** enable `Drop` on a `running` Agent Card to stop the agent & cancel the bead *while keeping the Obsidian task open*. | Prevents catastrophic accidental cancels of long runs in Obsidian, eliminates red `✕ Failed` visual whiplash, makes blast radius visible before `Ctrl+S` in ACE, and separates *"I don't want this task"* (`[-]`) from *"stop this bad run, keep the task"* (Agent Card `d`). |

---

## Architecture: How the Whole Loop Works

```mermaid
---
title: "How does canceling a task or bead stop every agent?"
accTitle: "Two-speed cancellation flow from Obsidian, CLI, or TUI to SASE agents"
accDescr: "Obsidian cancel syncs through sase-bob into a force-canceled bead alongside CLI and TUI cancels. SASE stops local agents immediately and reconciles remote or racing agents via bead sync, then harvest marks the Bob Agent Note Dropped."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  OBS["`**Obsidian: Cancel [-]**<br/>warns if agent live; vault-sync`"]
  CLI["`**SASE CLI / TUI**<br/>bead close -R canceled`"]
  CLS["`**Bead store: IssueClosed**<br/>bridge/human, cascades epic`"]
  Q1{{"`**On this host?**`"}}
  FAST["`**Fast local kill**<br/>reverse order (under 1s)`"]
  SYNC["`**Reconciler backstop**<br/>sync + 10s waits lane`"]
  DONE["`**Work stopped · Note Dropped**<br/>hijacks & settling kept, no alert`"]
  OBS -->|"sase-bob tick"| CLS
  CLI --> CLS
  CLS ==> Q1
  Q1 -->|Yes| FAST
  Q1 -->|"No / race"| SYNC
  FAST --> DONE
  SYNC -->|"unseen cancel ID"| DONE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class OBS,CLI,CLS,FAST,SYNC focus
  class Q1 decision
  class DONE outcome
```

*Proposed design: either an Obsidian `[-]` cancel (via `sase-bob`) or a direct SASE CLI/TUI close writes one `IssueClosed (canceled)` bead event. Converging arrows mean "either": same-host agents stop under 1 second, while remote or racing agents are caught by the reconciler backstop once their host syncs the bead store.*

### Layer 1 — SASE Core & Host: Bead Cancellation Stops Its Execution Graph

Shared deterministic planning belongs in `sase-core` (`decisions:rust-core-required`), while process signalling, monitor stops, gate cancellation, and workspace release stay in one shared Python executor in `sase` (e.g., `src/sase/bead/cancel_kill.py`).

#### 1.1 Pure kill-plan reducer in `sase-core`

Given:
- the set of just-canceled bead IDs (the target plus any `--force`-cascaded child epic/phase beads),
- the host's active agent artifact records (from the active tier of the agent artifact index — `O(live agents)`),
- active monitor records, pending gate turns, active `sase bead work` launch procs, and `approved_launch` grants/reservations,

the Rust planner deterministically computes an ordered **`BeadCancelKillPlanWire`** across every member of the execution graph:

1. **Direct owners & multi-turn sessions:** every active turn/session whose `agent_meta.bead_id` is in the canceled set (or whose session base matches an `issue.assignee` whose latest turn belongs to that bead).
2. **Clan siblings (research swarms & declared clans):** whenever an owned member declared a clan (`agent_clan` + `agent_clan_generation`, as validated by `work_sase_swarm.py`), **every member of that exact `(agent_clan, agent_clan_generation)`** is pulled into the kill set — catching `.cdx`, `.cld`, `.grk`, `.gem`, `.final`, `.linker`, `.image`, `.audio`, and `.plan` together, without ever touching an unrelated generation with a recycled name.
3. **Delegated child epics & phases:** because `close_issues` with `force=True` cascades `IssueClosed(canceled)` to every unclosed descendant (`parent_id` tree), every child `plan` bead and child `phase` bead is already in `closed_ids ∪ cascade_closed_ids`, so all phase workers (`e.1`, `e.2`, …) and `e.land` are collected automatically by rule 1!
4. **Monitors & prepared completions:** every `running` or `staged` monitor owned by any collected session/member (including prepared host completions `-f <ref>`).
5. **Gate turns & bead gates:** every pending gate turn (`plan`, `question`, `custom`, `sudo`, `launch`) owned by any collected session/member, plus `TaskTriage`, `BeadSnooze`, and `FlagTriage` bead gates.
6. **Admission grants & in-flight launch procs:** any `approved_launch` grant/reservation and any active `sase bead work <bead>` proc naming a canceled bead.

#### 1.2 Reverse-dependency termination order & safety shields

```mermaid
---
title: "In what order must a canceled bead's graph stop?"
accTitle: "Reverse-dependency termination order for a canceled bead"
accDescr: "Stopping grants, pending gates, downstream waiters, monitors, and finally live workers prevents wait_checks from waking downstream agents while preserving hijacked workspaces and settling gate commands."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart TD
  S1["`**1. Revoke admission**<br/>grants and launch procs`"]
  S2["`**2. Cancel pending gates**<br/>plan, question, triage, launch`"]
  S3["`**3. Kill downstream waiters**<br/>.plan, .linker, .final, .land`"]
  S4["`**4. Stop live monitors**<br/>group-verified, no follow-up`"]
  S5["`**5. Kill upstream workers**<br/>researchers, phases, worker`"]
  G1["`**Shielded: settling gates**<br/>finish cmd, drop follow-up`"]
  G2["`**Shielded: hijacked runs**<br/>keep workspace, notify user`"]
  G3["`**wait_checks guard**<br/>never wake canceled bead`"]
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
  S2 -.->|"GateKillGuard"| G1
  S5 -.->|"custody hold"| G2
  S3 -.->|"race barrier"| G3
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class S1,S2,S3,S4,S5 focus
  class G1,G2 decision
  class G3 outcome
```

*Proposed termination sequence: canceling admission, gates, and downstream waiters before stopping monitors and upstream workers eliminates wake-up races, while existing custody and gate guards remain intact.*

Each stage reuses SASE's proven primitives rather than inventing parallel kill machinery:

- **Stage 1 (Admission):** Revoke/retire matching `approved_launch` grants (`approved_launch.py`), stop active `sase bead work <bead>` procs (`stop_named_proc`), and update `claim_bead_for_agent_launch` (`run_agent_runner_bead.py`) so an unattended launch arriving at a `closed` + `canceled` bead aborts cleanly before invoking any LLM provider (recording a clean `canceled` skip instead of burning a turn on `closed_bead_launch_notice`; explicit human relaunches can still opt in).
- **Stage 2 (Gates):** Cancel pending gate turns via `cancel_gate_turn(..., reason="bead canceled")` and bead triage/snooze/flag gates via `settle_closed_task_bead_gates`. Any **settling** gate decision (`gate_state == "settling"` or protected by `GateKillGuard`) is never SIGKILLed; its follow-up is simply suppressed once its command finishes.
- **Stage 3 (Downstream waiters + `wait_checks` barrier):** Terminate agents in `waiting` / `queued` state first (`.plan`, `.linker`, `.final`, `.land`, `%wait` siblings) via `request_user_kill(..., source="bead_cancel", reason=f"bead {bead_id} canceled")`. Simultaneously, add a fast guard in `src/sase/axe/run_agent_wait_deps.py` so `wait_checks` never writes `ready.json` for a waiter whose own assigned bead (or clan owner's bead) is closed `canceled`.
- **Stage 4 (Monitors & prepared completions):** Stop active/staged monitors with **follow-up suppressed** (`stop_monitor` + the full process-group verification added in `sase-23l` so child processes cannot leak, addressing `sase-23w`), except an active `epic_launch` monitor (`_launches_an_epic`), which is left to finish so the reconciler cleanly sweeps anything it minted. Prepared completion intents (`-f <ref>`) are invalidated/skipped on stopped monitors so a canceled bead can never auto-commit.
- **Stage 5 (Upstream live workers):** Terminate running workers through `kill_located_agent` / `request_user_kill` + verified `terminate_agent_processes` (SIGTERM → grace → rediscover → SIGKILL → verify dead → release workspace claim → dismiss agent notifications → update artifact index).
  - **Hijack shield:** If `held_record_for_agent(name)` is active, skip termination, keep the workspace hold intact, and surface `"Agent '<name>' is hijacked; workspace preserved."`
  - **Kill provenance:** Stamp `source="bead_cancel"` (with `bead_id` and cancel event ID) in `.sase_user_kill_pending` and record a distinct outcome/reason (`killed` + `kill_reason: "bead_canceled"`) so `agent_auto_restart`, `escalation_chop`, `epic_liveness`, and `epic_rearm` all recognize it as an intentional stop and never relaunch or escalate it.

#### 1.3 Two-speed trigger: fast local path + durable reconciler backstop

1. **Fast path (immediate local execution):** Right after `bead_store_mutation` commits & publishes a `resolution == "canceled"` close from `origin in {"human", "bridge"}` (unless `--keep-agents` was passed):
   - CLI (`handle_bead_close`, `handle_bead_update --status closed`), TUI (`_submit_bead_close`), gate cancel actions, and `sase-bob` (`close_in_store`) all call one shared post-close entrypoint `stop_agents_for_canceled_beads(project_key, canceled_ids, ...)`.
   - When the agent runs on the **local host**, it stops immediately (`<1s` for waiters/gates/SIGTERM; bounded grace window for stubborn processes, or handed to `sase agent persist-cleanup` in TUI so the UI stays non-blocking!).
   - When the agent runs on **another host** (detected via `foreign_agent_owner_root` / `record_is_remote`, exactly like `src/sase/bead/changes/outlook.py`), CLI/TUI reports honestly: `Agent <name> runs on <machine>; will stop after <machine> syncs beads.`
2. **Durable backstop (axe reconciler + `sidecar_auto_sync` doorbell):**
   - Add a lightweight job `bead_cancel_reconcile` in the existing 10-second `waits` routine (alongside `bead_claim_checks`, woken immediately on `.ace_refresh_pulse` and when `publish_synced_changes` sees a `canceled` close event pulled from remote!).
   - Also keep `sidecar_auto_sync` hinting the `beads` role for any project that has live agents (just as it already hints projects with live bead-waiters in `default_config.yml`), guaranteeing **≤30s cross-machine propagation** even without `auto_sync: true`.
   - **Exact kill predicate (zero false kills!):** For each currently live local agent (and its clan owner), check its bound bead in the local store:
     - Bead exists, `status == "closed"`, `resolution == "canceled"`.
     - The latest `IssueClosed(canceled)` event has `origin in {"human", "bridge"}`.
     - That `IssueClosed` event ID is **NOT** in the agent session's `baseline_event_ids` (from `sase-23l`'s `BeadSessionRecord`, which already snapshots the bead's event IDs at launch!).
     - *(Fallback when no `BeadSessionRecord` exists, e.g., pre-`sase-23l` or clan sibling)*: inherit the clan owner's `BeadSessionRecord`, or fall back to `closed_at > agent_launched_at` AND no `CLOSED-BEAD LAUNCH:` note for this run.
     - *(Rollout safety)*: arm a per-project rollout cutoff on first pass (just like `epic_liveness` and `epic_rearm`), so historical canceled beads never trigger surprise actions on upgrade.
   - Because `baseline_event_ids` is compared by **event ID** (not wall-clock timestamp):
     - An intentional post-cancel relaunch (`CLOSED-BEAD LAUNCH:`) has the cancel event in its baseline → **never killed**.
     - A bead canceled, later reopened (`sase bead open`), and relaunched has `status != "closed"` → **never killed**.
     - A clock skew between Mac, `athena`, and `apollo` can **never** cause a missed or spurious kill!

---

### Layer 2 — Bob Bridge (`sase-bob` + `bob-cli`): Reliable Obsidian Cancel Detection & Clean Note Settling

#### 2.1 Detecting a canceled Obsidian task reliably (`sase-bob` + small `bob-cli` upgrade)

Today, `sase-bob`'s `harvest.py` only checks whether the Bob task closed **before** launch (`_closed_before_launch`, lines 310, 385, 608, 2489), and it checks `request.anchor` directly. Here is how to make mid-run cancellation rock-solid without adding slow vault scans:

1. **Resolve through `note.task` first, falling back to `request.anchor`:**
   - `reactions.py` ALREADY calls `bob agents list` once per tick. Pass that `by_stem` map (or `note.task`) into `harvest` (or handle active-task cancellation in a dedicated step right after `reactions` and before `harvest`!).
   - Because `bob task move` and `bob task archive` update `note.task` (`bob-cli: src/native/agents/residence.rs`), resolving `note.task` finds tasks even after Bryan moves them to another note!
2. **Make `bob agents requests --task` archive-aware for explicit archive paths (`bob-cli`):**
   - Today `located_request` (`bob-cli: src/native/agents/requests.rs:953`) only indexes `live_notes(root)`, which excludes `done/`, so an already-archived cancelled task (`done/2026/sase_bob.md#^id`) fails with `task_not_found`.
   - **Targeted, safe `bob-cli` change:** When `--task` receives an explicit path inside the configured archive directory (or an opt-in `--include-archived` flag on `requests --task`), allow reading that exact archived note to report its `lane` (`done` vs `cancelled`) and `block_id` — while keeping collection `bob agents requests` strictly live-notes-only so archived tasks can never re-enter intake!
   - *(Backward compatibility)*: If running against an older `bob-cli`, `task_not_found` continues to fail safe (never kills on missing!).
3. **Only act on `lane == "cancelled"` (`[-]`):**
   - For every non-terminal request in `CLAIMED`, `GATED`, `LAUNCHING`, `LAUNCHED`, `HELD`, or `REVOKED` (covering **both** `#agent` dispatch AND `enforcement`-mode `#bob(...)` / `sase bob claim` rows!):
     - Read the task's current lane.
     - **`lane == "cancelled"` (`[-]`):**
       1. Revoke any pending `approved_launch` grant or cancel any pending `bob-launch-*` gate.
       2. Call `beads.close(project, bead_id, reason="task canceled in Bob", force=True)` wrapped in **`bead_event_origin("bridge")`** (fixing the `SASE_BEAD_EVENT_ORIGIN=host` leak from `chop_runner_script.py`!).
       3. Publish the bead commit, emit the bead-change signal, and invoke SASE's shared `stop_agents_for_canceled_beads(...)` fast-path (stopping local agents immediately; remote agents stop via the reconciler).
       4. Mark `bead_settled="closed"`, transition the ledger row to `S.DROPPED` (`reason="task canceled"`), and update the Bob Agent Note to **`state="dropped"`, `reason="task canceled"`** — with **no failure notification**!
       5. *(Crash safety)*: If `beads.close` fails transiently (git lock, remote push failure), defer to the next 60s tick without dropping the ledger row yet so cancellation converges reliably.
     - **`lane == "done"` (`[x]`):**
       - *Before launch*: keep today's `_drop_closed` behavior (`Dropped · task closed`, bead closed `canceled`).
       - *After launch*: **do NOT kill the agent or cancel the bead.** The task was marked done, not canceled; leave it to finish (and the Obsidian live-agent close guard can warn Bryan if he ticks `[x]` while an agent is still running).
     - **`task_not_found` / transient error:** **fail safe — never kill.** Log/defer and leave the live agent alone.
4. **Accidental raw-edit debounce? Keep it zero-friction for Bob-managed cancels:**
   - Every managed cancel gesture (`task-status-cycler`, Task Card, `bob task cancel`, `bob capture`, `bob projects sync`) writes `[cancelled:: YYYY-MM-DD]`.
   - Act on the **first tick** when `lane == "cancelled"` has a `[cancelled::]` stamp (since Obsidian already showed the live-agent confirmation modal and vault-sync already adds natural latency).
   - For a **bare manual `[-]` edit** without `[cancelled::]` (someone hand-editing Markdown in Vim/Obsidian), an optional 1-tick settle (`dispatch.raw_cancel_settle_seconds`, default `60`) protects against typos/half-typed lines while still canceling within 2 minutes!

#### 2.2 Fixing `sase-bob`'s reverse-path harvest (when canceled directly in SASE CLI/TUI)

When Bryan cancels a `bob` bead directly via `sase bead close <id> -R canceled` (or `BeadCloseModal`), SASE immediately kills the agent(s), and `sase-bob`'s next harvest tick observes the result. Fix all three gaps in `src/bob_sase/harvest.py`:

1. **Accept killed/stopped outcomes in `_stopped_cancellation` (`harvest.py:2841`):**
   - Today `_stopped_cancellation` rejects `completion.verdict == "failed"` even when `completion.outcome == "killed"`!
   - Update it so that when the sponsor `bob` bead is `closed` with `resolution == "canceled"` AND no live agent/gate/wait remains, `completion.verdict == "failed"` with `completion.outcome in {"killed", "stopped", "canceled", "cancelled"}` (or `completion is None` / bare `unknown`) maps cleanly to **`⊘ Dropped · bead canceled`** instead of **`✕ Failed · run failed`**, with **zero failure notifications**.
2. **Extend canceled-sponsor handling to research swarms & child epics:**
   - Call `_stopped_cancellation` in **`_map_research`** (currently missing!) and **`_map_planned_research`** (when the sponsor bead is `closed` + `canceled` and the clan has no live members).
   - In **`_map_plan`** (line 1190): when the child epic is `closed` + `canceled` **and its sponsor `bob` bead is also `closed` + `canceled`**, map to **`⊘ Dropped · bead canceled`** (not `✕ Failed · epic canceled` + failure alert!). Keep `✕ Failed · epic canceled` only when a child epic was canceled while its sponsor `bob` bead is still open.
3. **Preserve one-way Obsidian task sanctity:**
   - Canceling a bead in SASE **never** marks the Obsidian task `[-]`. The task stays open with its `⊘ dropped` chip (until re-tagged or settled by Bryan), honoring the delegation rule that only Bryan settles Obsidian task checkboxes.

---

### Layer 3 — Making It Intuitive, Safe, and Beautiful (Obsidian, CLI, TUI)

A cancellation loop that silently kills processes in the background feels scary; one that flashes red `✕ Failed` errors after you intentionally canceled feels broken. Four small UX touches make this feel **intentional, calm, and cohesive**:

#### 3.1 Obsidian (`bob-plugins`) — Live-Agent Cancel Guard

Mirroring the existing `agentTodoGuard` (`plugins/task-status-cycler/src/144a-plugin-agent-todo-guard.js`) and Gmail close confirmation patterns:

- **When triggered:** Bryan invokes Cancel (`task-status-cycler` or Task Card Cancel) on an open `#task` whose line links a dispatch agent note in a non-terminal state (`claimed`, `queued`, `held`, `running`, `needs_you`). *(Obsidian already holds these states in `metadataCache` — zero `bob` CLI latency!)*
- **What it shows:** A compact, keyboard-first modal matching Bob's Task Card styling:
  - Header: **`Cancel task & stop agent?`**
  - Context pill: the exact agent chip (`● Running · 14m` · `sase-249` · `sase 🔒 · Research`)
  - One-line explanation: *"Canceling this task will cancel bead `sase-249` and stop its running agent(s)."*
  - Footer / keys: **`↵ Cancel & stop`** · **`Esc Keep open`**
- **Project-cancel cascade (`decisions:project-cancel-takes-its-work`):** When canceling a `^prj` task whose open residents include `N` live agents, add one quiet warning line to the existing project-cancel confirmation (`"2 resident tasks have live agents that will be stopped"`).
- **Done (`[x]`) guard (bonus clarity):** If Bryan checks `[x]` while an agent is `running` or `needs_you`, show a gentle non-blocking notice or optional confirm (`"Agent sase-249 is still running — marking Done will not stop it; cancel the task or drop the agent to stop it"`).
- **Calm visual settlement:** On the next sync after cancellation, the task is `[-]` (no chip shown on closed lines, per `bob-cli/docs/agents.md`), the Agent Note reads `⊘ Dropped · task canceled`, the task drops off the `]a` Agent Walk immediately, and zero red failure notifications fire.

#### 3.2 Companion Gesture: "Stop agent, keep task open" (Agent Card `Drop` on `running`)

Right now there is an awkward gap in Bob's UX:
- `bob agents drop` explicitly forbids `state == "running"` (`bob-cli/docs/agents.md:450`).
- `142n-agent-card-model.js:51` hides the **`Drop` (`d`)** action whenever `state == "running"`.
- `reactions.py:13` explicitly leaves live workers running when a note is dropped.

Once Layer 1 (canceled bead kills agents) lands, supporting **`Drop` (`d` → confirm `"Stop & drop"`) on a `running` dispatch Agent Note** takes very little extra code:
1. `bob agents drop` allows `state == "running"` (writing `state: dropped`, timeline entry `dropped while running`).
2. `reactions.py`'s `_drop` closes the live bead `canceled` (`force=True`, `origin="bridge"`, reason `"dropped from the card"`) instead of setting `bead_settled="left_open"`, which immediately invokes SASE's bead-cancel kill engine!
3. The Obsidian task stays **open** (untouched) so Bryan can edit the prompt/requirements and re-tag `#agent` or do the task himself.

That gives Bryan a completely intuitive two-button mental model:
- **Cancel task (`[-]`)** → *"Never mind the whole task"* (cancels task + cancels bead + kills agents + marks note `Dropped · task canceled`).
- **Agent Card `Drop` (`d`)** → *"Stop this agent run, keep my task"* (keeps task open + cancels bead + kills agents + marks note `Dropped`).

#### 3.3 SASE CLI & TUI Feedback (`sase bead close` & `BeadCloseModal`)

- **CLI (`sase bead close <id> -R canceled -r "<why>"`):** Print a crisp indented action summary immediately after the close line (matching `sase-23l`'s `print_replies` style):
  ```text
  ✓ Closed          sase-249 — Canceling an Obsidian task… (canceled)
    ↳ Stopped 5 agents (research.sase-249: .plan, .final, .cdx, .cld, .gem)
    ↳ Cancelled 1 pending gate (plan approval)
  ```
  Cross-machine:
  ```text
  ✓ Closed          sase-249 — Canceling an Obsidian task… (canceled)
    ↳ Agent research.sase-249.plan runs on apollo; will stop after apollo syncs beads.
  ```
  Hijacked:
  ```text
  ✓ Closed          sase-249 — Canceling an Obsidian task… (canceled)
    ! Agent sase-249 is hijacked; workspace preserved (use `sase agent recover sase-249 -a dismiss`).
  ```
  And support `--keep-agents` when a human deliberately wants to cancel a bead without killing its live agent.

- **TUI (`BeadCloseModal` in `src/sase/ace/tui/modals/bead_close_modal.py`):**
  - Replace the vague static warning (*"Warning: an agent may currently be working this phase"*) with a live preflight preview when `resolution == canceled`:
    - Lists the exact active execution graph that will be stopped (e.g., `Will stop: 4 live agents, 1 monitor, 1 pending gate`, naming any hijacked agent that will be preserved).
    - Adds a **checked-by-default** checkbox (`[x] Stop active agents for canceled bead(s)`) enabled when `resolution == canceled` and live work exists (mirroring `BeadNoteModal`'s interrupt checkbox from `sase-23l`, inverted to on-by-default because stopping is the expected default for cancellation!).

#### 3.4 Optional Latency Accelerator (Future / Phase 5): Gateway Fast-Path

Today, Mac Obsidian → `bob vault-sync` → `athena` `bob vault-sync` → 60s `bob_dispatch` tick introduces **~1–3 minutes** of natural latency before a Mac cancel kills an agent on `athena` or `apollo`. That is completely reliable (works offline, on mobile, from CLI, and across project-cancel cascades) and is the right **authoritative** path.

Later, if 1–2 minutes feels too slow when watching a live Mac cancel, `bob-ledger-tools` **already ships a paired HTTP gateway client** (`plugins/bob-ledger-tools/src/271m-plugin-agent-gateway.js`) pointing at the owning machine (`note.dispatch_host`). Adding one optional best-effort gateway endpoint (`POST /beads/<project>/<id>/cancel` — or kicking the owning host's `bob_dispatch` tick right after `vault-sync` pushes) can drop Mac→athena kill latency from ~90s down to **~2 seconds**, while gracefully falling back to the vault-sync + tick path whenever unpaired or offline. Do **not** make the gateway a hard dependency of v1.

---

## Alternatives Considered & Why Rejected

| Alternative | What it would do | Why rejected |
| :--- | :--- | :--- |
| **A. Have `sase-bob` call `kill_named_agent` directly** | `sase-bob` detects `[-]` and kills agents itself without teaching SASE bead cancellation to kill. | Splits behavior across surfaces (CLI/TUI bead cancels still leave agents alive); forces `sase-bob` to duplicate clan/epic/monitor/gate logic; fails across machines; violates `decisions:rust-core-required` and `sase-bob` boundaries. |
| **B. Rely on `sase-23l`'s passive `◈ BEAD CANCELED` reminder** | Cancel the bead and wait for the agent to notice the reminder and voluntarily stop. | Burns full LLM turns (often 2–15m) plus a potential recovery turn; non-Claude models miss it until their next `sase` command; leaves monitors and research-swarm siblings running; contradicts the user's explicit *"kill the corresponding agent(s)"*. |
| **C. Synchronous kill inside `sase bead close` only (no reconciler)** | Kill local agents inside `handle_bead_close` with no background reconciler. | Completely broken across machines (`mac`/`athena` → `apollo`); races against in-flight `sase bead work` launches, monitor handoffs, and recovery chops; misses TUI / `sase-bob` / gate closes unless duplicated across 8 call sites. |
| **D. Reconciler-only (no fast local path)** | Let the 10s axe job kill everything asynchronously. | Reliable, but sluggish locally and produces zero confirmation output in `sase bead close` or `BeadCloseModal` (leaving you wondering if anything stopped). Two-speed gives instant local feedback + durable cross-machine convergence. |
| **E. Obsidian Gateway push as the sole trigger** | Obsidian POSTs directly to SASE gateway on cancel; `sase-bob` never polls for `[-]`. | Fails when Mac is offline, gateway is unpaired, or cancel comes from `bob capture`, `bob task cancel`, `bob projects sync` cascade, or raw Markdown edit. Good as an optional accelerator; bad as the source of truth. |
| **F. Bidirectional cancel (canceling bead in SASE marks Obsidian task `[-]`)** | SASE bead cancel also cancels the Obsidian task line. | Violates Bob's foundational rule (*only Bryan settles the Obsidian task checkbox*). Canceling a bad agent run in ACE should leave the Obsidian task open so you can re-delegate or finish it yourself. |

---

## Recommended Phased Implementation Plan

Ship in **four focused phases** (plus one optional latency accelerator) so each layer is independently testable and immediately useful:

| Phase | Repos | Scope & Key Deliverables | Size |
| :---: | :--- | :--- | :---: |
| **1. Core cancel-kill planner & engine** | `sase-core`, `sase` | • New decision record `decisions:canceled-bead-stops-agents` (partly superseding `decisions:live-bead-not-snapshot` for `resolution == "canceled"`).<br>• Rust planner `plan_bead_cancel_kill` in `sase-core` (direct owners, full `(agent_clan, generation)` swarms, cascaded descendants, monitors, pending gates, admission grants, launch procs, strict reverse-dependency order).<br>• Shared Python executor `src/sase/bead/cancel_kill.py` respecting `GateKillGuard`, hijacked custody, epic-launch monitors, and verified monitor process-group teardown (no follow-up, no prepared completion).<br>• Guards in `run_agent_wait_deps.py` (`wait_checks` never wakes a canceled bead's waiter) and `run_agent_runner_bead.py` (unattended launch aborts cleanly on a `canceled` bead).<br>• Wire fast local path into CLI (`--keep-agents` opt-out + clear summary output), TUI (`BeadCloseModal` live blast-radius preview + checked-by-default stop box), and gate cancel actions. | large |
| **2. Cross-machine & race reconciler** | `sase` | • Add `bead_cancel_reconcile` job to the 10s `waits` routine, triggered by `.ace_refresh_pulse` and `publish_synced_changes` on synced `IssueClosed(canceled)` events.<br>• Hint `sidecar_auto_sync` on `beads` for projects with live local agents.<br>• Match strictly on `origin ∈ {human, bridge}` AND cancel event ID not in `baseline_event_ids` (plus per-project rollout cutoff), so post-cancel inspection runs and reopened beads are immune.<br>• End-to-end tests with `fakey` + real subprocesses + simulated remote bead sync. | medium |
| **3. Bob bridge cancellation & clean harvest** | `bob-cli`, `sase-bob` | • `bob-cli`: allow `bob agents requests --task` to read explicit archived (`done/`) task paths so archived `[-]` tasks report `lane: "cancelled"` instead of `task_not_found`.<br>• `sase-bob`: check active ledger rows (`CLAIMED`…`LAUNCHED`/`HELD`/`REVOKED`, including `#bob(...)` and `sase bob claim`) via `note.task` → `request.anchor`; on `lane == "cancelled"` (immediate with `[cancelled::]`, optional 1-tick settle for bare manual `[-]`): revoke grant / cancel launch gate, close bead with **`origin="bridge"` + `force=True`**, publish & trigger local kill fast-path, and settle note + ledger to **`⊘ Dropped · task canceled`** with no failure alert.<br>• Fix `harvest.py`: accept `outcome ∈ {killed, stopped, canceled, cancelled}` in `_stopped_cancellation`, add canceled-sponsor handling to `_map_research` and `_map_planned_research`, and map canceled child epics of canceled sponsors to **`⊘ Dropped · bead canceled`** instead of `✕ Failed · epic canceled`. | large |
| **4. Obsidian UX polish & running-agent Drop** | `bob-plugins`, `bob-cli`, `sase-bob` | • `bob-plugins`: add single-keystroke live-agent confirmation modal to Task Card / `task-status-cycler` Cancel (and active-agent count warning in project-cancel confirmation); optional gentle notice on mid-run `[x]`.<br>• Companion gesture: allow `bob agents drop` and Agent Card `Drop` (`d`) on `state == "running"` (with confirm), letting `reactions.py` force-cancel the bead (`origin="bridge"`) to stop the agent while keeping the Obsidian task open. | medium |
| *(Optional 5)* | `bob-plugins`, `sase-core` (`sase_gateway`) | • Best-effort paired-gateway cancel nudge right after Obsidian commits `[-]`, cutting Mac→athena kill latency from ~1–2m to ~2s while keeping vault-sync + tick authoritative. | small |

### Acceptance Criteria ("What Done Looks Like")

1. **Direct task cancel:** Canceling an active Obsidian task (`[-]`) cancels its `bob` bead (`origin: bridge`, `resolution: canceled`), kills its running agent cleanly, releases the workspace claim, and lands the Agent Note on `⊘ Dropped · task canceled` with **zero** failure notifications.
2. **Research swarm cancel:** Canceling a task backed by `#research_swarm(plan=true)` stops `.plan`, `.linker`, `.final`, `.image`, and every running researcher (`.cdx`, `.cld`, `.grk`, `.gem`) — zero orphaned researchers, zero downstream wake-ups from `wait_checks`.
3. **Child epic cancel:** Canceling a `plan`-mode or escalated task whose child epic has running phase agents and a waiting `.land` agent cascades `canceled` across the sponsor, epic, and all unclosed phase beads (`force=True`), kills `.land` before phase workers, and stops every phase worker cleanly.
4. **Monitor & prepared completion cancel:** Canceling a bead whose agent is waiting on `sase monitor` (including `-f` prepared completion) stops the entire monitor process group, suppresses its follow-up, and never commits or closes `done`.
5. **Cross-machine cancel:** Canceling a bead on Host A (or canceling in Obsidian on Mac for a task owned by `apollo`) stops the running agent on Host B automatically after bead sync (within ~30–40s of sync) with no manual intervention.
6. **Safety invariants:**
   - A hijacked agent's workspace is preserved and reported, never killed or wiped.
   - A settling gate decision finishes its command without being SIGKILLed; its follow-up is suppressed.
   - An intentional post-cancel relaunch (`CLOSED-BEAD LAUNCH:`) or reopened bead is never killed by the reconciler.
   - Checking `[x]` (Done) mid-run or hitting `task_not_found` never kills a live agent.
   - Canceling a bead directly in SASE CLI/TUI kills the agent(s), marks the Bob Agent Note `⊘ Dropped · bead canceled`, and leaves the Obsidian task checkbox open.

### Open Questions (with Recommended Defaults)

1. **Should `bob agents drop` / Agent Card `Drop` on a `running` agent ship in the same epic (Phase 4) or separately?**
   *Default: include in Phase 4.* It reuses 100% of the Phase 1–3 machinery and completes the UX symmetry between *"cancel task & stop agent"* (`[-]`) and *"stop agent, keep task"* (`d`).
2. **Should canceling a bead with `resolution == "superseded"` also kill live agents by default?**
   *Default: no.* Keep auto-kill strictly on `resolution == "canceled"` (matching the request and avoiding surprises when superseding a bead whose agent is pivoting); add `--kill-agents` later only if real use asks for it.
3. **Should bare manual `[-]` edits (without `[cancelled::]`) wait one extra tick (`60s`) before killing?**
   *Default: yes (`raw_cancel_settle_seconds: 60`), while Bob-managed cancels (with `[cancelled::]`) act on the very next tick (`0s`).* Protects hand-editing typos in Vim/Obsidian without slowing down confirmed UI cancels.
4. **Should Phase 5 (paired-gateway fast-path from Obsidian) be in this epic or deferred?**
   *Default: defer until after Phases 1–4 soak.* Measure whether vault-sync + 60s tick latency feels sluggish in daily use before adding a new gateway mutation route.

---

## Provenance & Verified Evidence

All findings and design constraints were verified directly against the current repository checkouts and audited memory/artifacts (no peer reports from this swarm were consulted):

- **Checkouts inspected:**
  - `sase` at `650e4e4a98`: `src/sase/bead/cli_crud_lifecycle.py`, `src/sase/bead/_project_mutations_lifecycle.py`, `src/sase/bead/close_gate_settle.py`, `src/sase/bead/work_sase_swarm.py`, `src/sase/bead/work_liveness.py`, `src/sase/bead/approved_launch.py`, `src/sase/bead/sync.py`, `src/sase/bead/changes/{origin,session,signals,outlook,interrupt,gates,reminder,enforcement}.py`, `src/sase/agent/{user_kill,_user_kill_tree,_user_kill_request,gate_kill_guard,running,host_completion}.py`, `src/sase/agents/cli_kill.py`, `src/sase/axe/{run_agent_runner,run_agent_runner_bead,run_agent_wait_deps,chop_runner_script}.py`, `src/sase/ace/tui/modals/bead_close_modal.py`, `src/sase/ace/tui/actions/_artifacts_beads_mutations.py`, `src/sase/ace/tui/actions/agents/{_kill_transactions,_kill_cleanup_planning,_kill_member_intents,_plan_reject_cleanup}.py`, `src/sase/default_config.yml`.
  - `sase-core` at `a6d7a306`: `crates/sase_core/src/bead/mutation/close_remove.rs`, `crates/sase_core/src/agent_scan/host_completion.rs`, `crates/sase_core/src/agent_cleanup/planner.rs`, `crates/sase_core/src/wait_target.rs`.
  - `sase-bob` at `654edd4`: `src/bob_sase/{harvest,reactions,launch_gate,sase_api,dispatch_tick}.py`, `README.md`, `docs/{dispatch,bob-contracts,macro}.md`.
  - `bob-cli` at `e5b7ee521`: `src/native/agents/{requests,drop_cli,residence}.rs`, `src/native/task_cancel/mod.rs`, `docs/{agents,vault-git-sync,tick}.md`.
  - `bob-plugins` at `fbde9f18`: `plugins/bob-ledger-tools/src/{142n-agent-card-model,271m-plugin-agent-gateway}.js`, `plugins/task-status-cycler/src/144a-plugin-agent-todo-guard.js`, `plugins/bob-navigation-hotkeys/src/310-task-card-previews.js`.
- **Governing decisions & prior artifacts read:**
  - SASE decisions: `decisions:live-bead-not-snapshot`, `decisions:rust-core-required`, `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`, `decisions:single-turn-agents`, `decisions:gates-never-block`, `decisions:goals-host-binds`, `decisions:hold-pull-fail-open`, `decisions:plugin-commands`; reference notes `sase_beads.md`, `sase_artifacts.md`.
  - Bob decisions: `decisions:project-cancel-takes-its-work`, `decisions:machine-owns-agent-request`, `decisions:agent-walk-counts-waiting-tasks`.
  - Prior artifacts: `research:202612/bob_sase_delegation_design/bob_sase_delegation_design.md`, `research:202612/talking_to_running_agents_through_beads/talking_to_running_agents_through_beads__final.md`, `plan:202612/bead_change_messages.md`, and landed epic bead `sase-23l`.
- **Diagrams:** Both Mermaid figures were rendered with Mermaid CLI `12.0.0` under the PDF-mirroring config (`499.4×924 px` at `96.6%` fit and `771.3×790 px` at `84.6%` fit) and visually verified via PNG inspection; both depict the proposed design.
