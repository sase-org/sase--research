# Fixing `toobig_split`: Breaking the `%wait` Poison Chain, Hardening Admission Coordinators, and Redesigning the Split Queue

> **Research query:** What is the best way to implement the `^fix-toobig-split` task in `~/bob/sase.md`, and is the plan a good idea or would a different approach be better? Critique the plan, clearly call out any justified requirement adjustments, and end with a recommended solution.

![Infographic: the two ways the toobig_split queue stalled (a 126-hour block behind a failed split and 54 pending units stuck after an update), the proposed one-file-per-scan queue ranked by severity, and the proposed platform repairs](toobig_split_stall_and_queue_redesign_infographic.png)

## Bottom line

**Verdict: BUILD** — keep `toobig_split` as the dedicated scheduled maintenance job that launches `%auto #split_file:<path>` agents (keeping `toobig` out of `just check` and `just check-full`), but split the implementation into [**two coordinated deliverables**](#recommended-implementation-blueprint) plus a [**one-time operational cancellation**](#resume-or-cancel-the-stuck-batch) of today's wedged `toobig-bh` batch:

1. **Queue redesign in `bbugyi200/bugyi-chops` + `chezmoi` (`home/dot_config/sase/sase_athena.yml`):** Remove `wait_on` chaining from `bugyi_chop_toobig_split`. Sort oversized files **worst-first** (`>1000` violations → `>850` warnings → `>700` FYIs, `src/` ahead of `tests/` within each severity band, descending line count) and propose **`max_proposals: 1` file per scan** on a **`run_every: 10m`** cadence behind the existing `inhibit_if: agent_clan: { name_prefix: toobig- }` guard, backed by a lightweight **`(path, sha256)` retry cooldown** (`>= 2` proposals in 24 hours skipped unless all candidates are cooling down). If `max_proposals > 1` is explicitly configured on a recent SASE runtime, serialize subsequent units with bare `%wait` before `%if::` rather than structured `wait_on`. Repair `bugyi-chops`'s four broken `test_toobig_split.py` tests (`sase-1gn`) in the same change.
2. **Platform repair in `sase` (with a `sase-core` follow-up):** Fix the two P0 platform bugs in AXE typed admission and `launch_admission_coordinator` that turned one quota error into a [**126-hour lockout**](#chronology-of-the-five-day-outage-and-the-december-21-freeze) (`toobig-bg`) and froze today's 61-file batch (`toobig-bh`, `PID 3451766`) across a `sase_core_rs` code swap:
   - **Fail fast on failed `wait_on` predecessors (`src/sase/axe/_chop_typed_admission_dispatch.py`):** When a structured `wait_on` local predecessor already settled unsuccessfully, record dependents as skipped (`dependency_failed`) instead of dispatching them with `%wait:<already-failed-agent>` into an eternal `WAITING` deadlock (`sase-20m`); also fix `_after_workspace_line_index()` splicing `%wait:` mid-sentence after inline `#gh:` tags.
   - **Make `launch_admission_coordinator` code-swap-aware and schema-safe (`src/sase/agent/launch_admission_coordinator.py`, `launch_producer_settlement.py`):** Integrate `snapshot_boot_swap_generation()` and `long_lived_swap_guard()` (`src/sase/core/code_swap_epoch.py`) to release `launch_admission/lock` and self-re-exec (`os.execv`) across `sase dev update` swaps; treat `IndexLookupUnavailable(availability="newer_schema")` as a re-exec/escalation trigger rather than a silent `None` retry; reap `<defunct>` children; fix garbled recovery backfill timestamps (`_chop_batch_recovery_resume_ordinary_history.py`); and expose `sase axe batch list` / `cancel` for orphaned batches with zero visible Agents-tab rows.

## Forensic diagnosis

**Why `toobig_split` "Stopped Working the Way It Used To"**

`toobig_split` did **not** fall behind because sequential splitting is too slow or because `toobig` stopped finding oversized files. From August through December 14, sequential `toobig_split` held `sase` at **0–7 files** over 700 lines, landing 14 split commits on December 12–14 alone. On December 21 (`07:13`–`09:35`), the first five units of `toobig-bh` split five real modules down to 20–177 lines in 142 minutes (~28.4 minutes per file, ~40–45 files/day capacity vs. ~5–11 files/day peak inflow).

### Chronology of the five-day outage and the December 21 freeze

| Window (EST) | Clan / Commit | Files >700 / >850 / >1000 | Observed Runtime Behavior |
| --- | --- | --- | --- |
| **Dec 5–12 07:37** | `toobig-b3`..`b9` | 0–7 / 0 / 0 | Pre-`40490f4b33`: same-plan waits resolved at launch; all members succeeded (13/13 `DONE`). |
| **Dec 12 15:03** | Commit `40490f4b33` (`sase-1xe.3`) | 0 / 0 / 0 | `next_admission_actions` moved to `require_settled_waits=True` (`sase-core` `10fc781f`). Coordinators now wait for local predecessors to settle before checking/dispatching dependents, **but** `_chop_typed_admission_dispatch.py` still re-injects runtime `%wait:<predecessor>`. |
| **Dec 13–14** | `toobig-bb`..`be` | 0–3 / 0 / 0 | 6/6 splits succeeded; 100% success hid the failure-path deadlock. |
| **Dec 15 17:07** | `toobig-bf` (`1` file) | 5 / 0 / 0 | Queued 6h35m behind `%queue(capacity=5)`, ran 90m, **FAILED** at Dec 16 `01:16:32` (Claude weekly usage limit). |
| **Dec 16 01:17 – Dec 21 07:12** | `toobig-bg` (`5` files) | Grew **5 → 61**; peaked at **18 >850** and **3 >1000** (blocked 0.19.1 Master Gate, `sase-20n`) | `unit-1` (`sync_git.0`) hit Claude weekly limit in ~90s (`01:19:02`). Coordinator treated `failed` as settled and dispatched `unit-2` at `01:19:06` with `%wait:toobig-bg.sync_git.0` → **parked in `WAITING`**. Four manual dismissals (`Dec 16 08:04`, `Dec 18 06:18`, `Dec 20 07:00`, `Dec 21 07:12`) each settled the killed waiter as failed and caused the coordinator to dispatch the next unit within 2–3s into a fresh `%wait` deadlock. **0/5 split; 126-hour stall; 1,413+ coalesced inhibited ticks.** |
| **Dec 21 07:12 – Present** | `toobig-bh` (`61` files) | **56 / 17 / 0** (`src`: 20 total, 4 >850; `tests`: 36 total, 13 >850) | Fired 1s after `toobig-bg` cleared. `unit-1`..`unit-5` landed (`5a6cebd0d1`, `02541b8b7a`, `dae704a32d`, `5aeb092e6a`, `9430ae78df`). `unit-6` (`statistics_pane_rendering.0`, 965 lines) crashed at `10:12:15` inside `resolve_wait_chat_paths()` (`newer_schema`, schema 40). `unit-7` launched at `10:12:39` with `%wait:unit-6`, parked in `WAITING`, and was dismissed at `10:36:37`. Coordinator `PID 3451766` (booted `07:13`) still maps deleted `sase_core_rs.abi3.so`, spins every 1s on `newer_schema`, holds 6 `<defunct>` children, and freezes all **54 pending units** with **0 visible `toobig` rows** in the Agents tab. |

### Current oversized inventory

Measured at `HEAD` `0a1e0236c3` with `toobig --files-only <tree> 1000 850 700`.

| Tree | Hard Violation (`>1,000`, fails `just lint` in CI) | Warning (`851–1,000`) | FYI (`701–850`) | Total (`>700`) | Largest Remaining File |
| --- | ---: | ---: | ---: | ---: | --- |
| `src/` | 0 | 4 | 16 | **20** | `src/sase/ace/tui/modals/statistics_pane_rendering.py` (965 lines) |
| `tests/` | 0 | 13 | 23 | **36** | `tests/test_bead/test_task_image_import.py` (964 lines) |
| **Total** | **0** | **17** | **39** | **56** | 64% tests · 70% FYI band |

### How the dual-wait deadlock and stale-coordinator freeze interact

**Reader question:** Why did a single failed split freeze `toobig_split` for five days across four manual dismissals, and then freeze differently today?

```mermaid
---
title: "Why did one failed split freeze toobig_split?"
accTitle: "Dual-wait deadlock and stale-coordinator freeze in toobig_split"
accDescr: "Flowchart showing how a failed split satisfies coordinator settlement but deadlocks AXE's re-injected runtime wait, and how a sase_core_rs code swap freezes the detached coordinator on newer_schema."
config:
  layout: dagre
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  SCAN["`**Chained scan**<br/>61 files via wait_on`"]
  COORD["`**Detached coordinator**<br/>Polls producer settlement`"]
  Q_SWAP{{"`**Schema bumped?**`"}}
  SPIN["`**Silent schema spin**<br/>newer_schema returns None`"]
  Q_SETTLE{{"`**Unit N succeeded?**`"}}
  NEXT_OK["`**Unit N+1 runs**<br/>%wait resolves immediately`"]
  INJECT["`**AXE re-injects %wait**<br/>Targets failed unit N`"]
  PARK["`**Unit N+1 parks WAITING**<br/>Holds toobig- clan guard`"]
  KILL["`**Operator kills waiter**<br/>Settles as failed blocker`"]

  SCAN ==>|"spawns"| COORD
  COORD -->|"1s poll"| Q_SWAP
  Q_SWAP -.->|"Yes: old .so"| SPIN
  SPIN -.->|"holds lock"| COORD
  Q_SWAP -->|"No"| Q_SETTLE
  Q_SETTLE -->|"Yes"| NEXT_OK
  Q_SETTLE -.->|"No"| INJECT
  INJECT -.->|"needs completed"| PARK
  PARK -.->|"dismissed"| KILL
  KILL -.->|"next unit"| INJECT

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class SCAN,COORD,NEXT_OK focus
  class Q_SWAP,Q_SETTLE decision
  class SPIN,INJECT,PARK,KILL risk
```

*Caption: Coordinator admission advances on any terminal settlement while AXE's re-injected `%wait` requires predecessor success, so one failure traps every successor in a domino `WAITING` loop until a `sase_core_rs` schema bump freezes the detached coordinator itself.*

## Critique of the implied plan and justified requirement adjustments

The task in `~/bob/sase.md` (`^fix-toobig-split`) states only: *"It clearly doesn't seem to be working appropriately or at least not the way it used to, since we have so many files that are too big."*

- **What is right about the implied direction:** Delegating line-count decomposition to a background routine rather than `just check` (`decisions:check-full-is-explicit`, `decisions:ci-two-speed-split`) is completely vindicated. Feature agents cannot cleanly split a 900-line module mid-turn without derailing their primary task, whereas dedicated `%auto #split_file` agents landed 5 clean decompositions in 2.4 hours this morning.
- **What would fail if treated as a narrow tweak:** Simply restarting the routine, raising parallelism, or patching only `bugyi-chops` (leaving `launch_admission_coordinator` and `_chop_typed_admission_dispatch` broken) or patching only `sase` (leaving 61-file alphabetical batches without poison-pill cooldown) would leave half the failure modes intact.

### Explicit requirement adjustments

1. **Adjustment 1 — Dual-repo scope (`sase` platform + `bugyi-chops`/`chezmoi`), not routine-only:** Fix the generic typed-admission and coordinator bugs in `sase` ([Phase 1](#phase-1-sase-platform-hardening)) alongside the queue redesign in `bugyi-chops`. Both P0 bugs affect other typed workflows (`sase-20m`, LaunchApproval multi-unit prompts, `%proc` chains).
2. **Adjustment 2 — [Replace multi-file `wait_on` chains](#single-file-scans-versus-chained-batches) with `max_proposals: 1` + `10m` cadence + `(path, sha256)` cooldown:** Guarantee that no single agent failure can stall `toobig_split` for more than one `10m` cycle, no split run spawns a multi-hour coordinator, and no repeatedly failing file can monopolize slot #1 after 2 attempts at the same content hash in 24h.
3. **Adjustment 3 — [Strictly worst-first ordering](#line-floor-versus-the-fyi-band) (`violation > warning > fyi`, `src/` before `tests/` within band, `-line_count`):** Never emit proposals in `toobig`'s raw path-sorted order (`src/a..z` then `tests/a..z`). A `>1,000` test violation that breaks CI always preempts an `865`-line `src/` warning, while within the `851–1,000` warning band, `src/` modules take priority over `tests/` modules.
4. **Adjustment 4 — Keep `concurrency = 1` and `700 / 850 / 1000` thresholds (with configurable `min_floor`):** Do not parallelize splits (avoids import/fixture merge conflicts and `%queue(capacity=5)` contention during active development) and do not put `toobig` back into `just check`.
5. **Adjustment 5 — Bundle `bugyi-chops` test repair (`sase-1gn`) and `split_file.md` Symvision hygiene (`sase-21y` prevention):** Repair the four broken `test_toobig_split.py` tests so `bugyi-chops` CI enforces the new contract, and tighten `src/sase/macros/split_file.md` so automated splits stop introducing unused-public Symvision failures on `master`.

## Root-cause verification and resolution of researcher disagreements

All four reports converged on the empirical timeline, but disagreed on **four design questions**. Lead verification against `sase`, `sase-core`, `bugyi-chops`, and `chezmoi` resolves each conflict cleanly.

### Named wait re-injection in typed dispatch

**Conflict 1:** Should AXE Typed Dispatch Strip `%wait` Re-Injection for All Local `wait_on` Predecessors?

- **The disagreement:** `gem` proposed stripping `_add_named_wait_to_prompt()` unconditionally for all local `wait_on` predecessors in `src/sase/axe/_chop_typed_admission_dispatch.py:100-110,374-390`, arguing that `require_settled_waits=True` makes runtime `%wait` redundant. `cdx` and `cld` countered that structured `ChopProposal.wait_on` is documented as a **success-gated dependency** (`docs/reference/automation/scheduler-jobs.md:228-233`), protected by `tests/test_axe_chop_proposal_launch_clan_dispatch_e2e.py:124-223`.
- **Lead verification (`src/sase/axe/run_agent_runner_launch.py:376-383`):** Inspecting `run_agent_runner_launch.py` reveals what `gem` missed: runtime `%wait:<name>` is **not just a timing barrier**. When `info.wait_names` is present, the runner executes `resolve_wait_chat_paths(info.wait_names)` (`wait_context`) and `build_output_variable_namespaces(info.wait_names)` (`sase_var` namespaces). For a genuine pipeline chop (e.g., an `update` → `polish` pair where `polish` has a `%if` guard), stripping `%wait` would silently break `wait_context`, drop `sase_var` output variables, and run `polish` even when `update` failed.
- **Resolution (both sides had half the truth):**
  1. **`toobig_split` should not use `wait_on` at all (`cld`, `cdx`):** Splitting `file_B.py` is independent of splitting `file_A.py`. Injecting `%wait:<file_A>` polluted `file_B` with `file_A`'s `wait_context`, caused `unit-6` to crash inside `resolve_wait_chat_paths()` on `newer_schema`, and deadlocked `unit-7` when `unit-6` failed.
  2. **AXE typed admission MUST still fix two genuine bugs on `wait_on` (`cld` + `gem`):**
     - **Fail fast on failed `wait_on` predecessors:** When a unit carries structured `wait_on` and its local predecessor already settled with `succeeded=False`, dispatching a runner with `%wait:<already-failed-agent>` is 100% guaranteed to park forever. AXE must instead skip/fail-fast that dependent (`dependency_failed`, cascading to downstream `wait_on` dependents) without spawning a doomed waiter. This resolves `sase-20m`.
     - **Fix mid-sentence `%wait:` splicing (`_chop_typed_admission_dispatch.py:456-462`):** `_after_workspace_line_index()` inserts `%wait:<name>` on the line after `#gh:...`. When `#split_file` expanded inline (`#gh:gh_sase-org__sase Can you help me split...`), line 2 became `%wait:toobig-bh.statistics_help_modal.0` right inside sentence 1 (confirmed in `unit-6`'s prompt log). `%wait:` must be inserted in the directive header before prose (or after splitting an inline `#gh:` tag onto its own header line).

[The named-wait diagram](#figure-named-waits) traces the proposed branches: independent splits omit `wait_on`, successful or remote predecessors keep a named `%wait`, and a local failure skips downstream dependents.

<div id="figure-named-waits">

```mermaid
---
title: "Which jobs would keep a named wait?"
accTitle: "Proposed wait rules for independent splits and dependent jobs"
accDescr: "Independent splits omit wait_on. For true dependencies, retain named waits on remote or successful predecessors. Skip failed local dependencies and their dependents without launching runners."
config:
  flowchart:
    rankSpacing: 10
    nodeSpacing: 20
    wrappingWidth: 245
---
flowchart TD
  KIND{{"`**Required predecessor?**`"}}
  SPLIT["`**Independent splits**<br/>Omit wait_on`"]
  REMOTE{{"`**Remote predecessor?**`"}}
  OK{{"`**Did it succeed?**`"}}
  KEEP["`**Keep named %wait**<br/>Preserve context and outputs`"]
  SKIP["`**Record dependency_failed**<br/>Launch no runner`"]
  MORE["`**Skip downstream jobs**<br/>Propagate the failure`"]
  KIND -.->|"No"| SPLIT
  KIND -.->|"Yes, via wait_on"| REMOTE
  REMOTE -.->|"No, settled locally"| OK
  REMOTE -.->|"Yes"| KEEP
  OK -.->|"Yes"| KEEP
  OK -.->|"Failure or<br/>dependency_failed"| SKIP
  SKIP -.->|"via wait_on"| MORE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class KIND,REMOTE,OK decision
  class SPLIT,KEEP outcome
  class SKIP,MORE risk
  class KIND,SPLIT,REMOTE,OK,KEEP,SKIP,MORE proposed
```

_The proposal keeps context and outputs for either a successful or remote predecessor while a failed local dependency stops its branch._

</div>

### Single-file scans versus chained batches

**Conflict 2:** Single-File Scans (`max_proposals: 1` + `10m` Cadence) vs. Multi-File Chained Batches (`max_files: 3..5`)

- **The disagreement:** `cld` recommended `max_proposals: 1`, `wait_on=None`, `run_every: 10m`, and a `(path, sha256)` retry cooldown. `cdx` recommended `max_files: 3` chained with bare `%wait\n` before `%if::`. `gem` and `grk` recommended `max_files: 5` chained via `wait_on`. `gem` worried that `max_proposals: 1` would spin on a poison-pill file, while `grk` claimed an undismissed `DONE (dismissed)` or failed `toobig-` member holds `inhibit_if` until dismissed.
- **Lead verification (`src/sase/axe/_lumberjack_chop.py:55-96`, `chop_policy_snapshots.py:293-310`):**
  1. **`inhibit_if: agent_clan` checks `list_running_agents()` ONLY (`chop_policy_snapshots.py:296`):** Terminal `DONE` or `FAILED` agents sitting undismissed in the TUI do **not** inhibit the next scan (`grk`'s claim was mistaken; only live `RUNNING`/`WAITING` agents and open `pending_batches` block new scans).
  2. **Inhibited ticks do NOT advance `run_every` (`_lumberjack_chop.py:78-80`):** `last_run` is stamped when a scan actually launches (`T = 0`). With `run_every: 10m`, any split taking `>= 10m` (average is ~28m) is followed by the next scan on the **very next 60-second routine tick** (`< 60s` idle gap!), while a fast 90-second quota crash naturally backs off for the remaining ~8.5 minutes before trying the next file.
  3. **Zero detached coordinator exposure:** A 1-proposal batch evaluates `%if` synchronously during `launch_chop_proposals` and exits immediately — spawning **no `launch_admission_coordinator` process** at all.
  4. **Poison-pill protection is strictly stronger with `(path, sha256)` cooldown (`cld`) than with stateless 5-file batches:** A stateless 5-file batch still wastes slot #1 of every batch on a stubborn file forever; recording proposal timestamps per `(path, sha256_bytes)` in `${XDG_STATE_HOME:-~/.local/state}/bugyi-chops/toobig_split/<project>.json` and skipping files with `>= 2` proposals in 24h (with fallback if every candidate is cooling down) gives two attempts (often across distinct `@medium` providers per `decisions:size-alias-effort-ladder`) and then moves on cleanly until the file changes.
  5. **Safe multi-file opt-in (`cdx` synthesis):** Default `max_proposals` to `1`. If an operator explicitly sets `max_proposals > 1`, prefix proposals `1..k-1` with bare `%wait\n` before `%if::` (with `wait_on=None`, gated on a SASE runtime supporting `require_settled_waits`) so multi-file batches still serialize by settlement instead of running conflicting splits in parallel.

| Property | Today (`61` chained, `60m`) | Multi-File Batch (`3–5` chained, `30–60m`) | **Recommended (`max_proposals: 1`, `10m` + hash cooldown)** |
| --- | --- | --- | --- |
| Detached coordinator lifetime | ~28–30 hours | ~1.5–2.5 hours | **0s (none spawned)** |
| Freshness when a `>1,000` CI violation lands | Waits up to 30 hours | Waits up to 2.5 hours | **Picked up next cycle (~1–28 min)** |
| Blast radius of one quota / crash failure | Whole clan (days) | 1 slot (once platform fixed) | **1 cycle (<= 10 min)** |
| Stubborn unsplittable file #1 | Deadlocks chain | Retried in slot #1 of every batch unless stateful | **Cooled down for 24h after 2 tries at same SHA-256** |
| Daily throughput (~28m/split) | ~40–45/day (when unstuck) | ~40–45/day | **~40–45/day (~1.3–1.6 days for all 56 files)** |

### Line floor versus the FYI band

**Conflict 3:** Keep the `700`-Line Floor or Stop Queueing the `701–850` FYI Band?

- **The disagreement:** `grk` argued `toobig_split` should ignore the `701–850` FYI band (39 of 56 files) and only propose files `> 850` (`gem` offered raising `tests/` to `850` as Option B). `cdx`, `cld`, and `gem` (Option A) recommended keeping `700` once ordering is worst-first.
- **Resolution:** **Keep `700` as the default floor (`min_floor: 700`), make it configurable (`vars.min_floor`), and sort strictly worst-first.** `grk`'s concern arose because alphabetical chaining placed 39 FYI files *ahead* of 964-line warnings inside a 30-hour batch. Under worst-first `max_proposals: 1`, an FYI file **never** runs while *any* `>1,000` violation or `>850` warning exists anywhere in `src/` or `tests/`. Keeping proactive `>700` splitting during idle periods is why `master` avoided `>1,000` CI failures for months prior to December 16: splitting an 800-line module down to `<= 500` lines prevents a single +220-line feature commit from breaking Master Gate (`sase-20n`). Expose `vars.min_floor` (default `min(limits)`) so raising the trigger to `850` later is a one-line config change if token spend ever warrants it, and change `%if` from `line_count >= floor` to `line_count > floor` so it matches `toobig`'s strict `>` semantics.

### Resume or cancel the stuck batch

**Conflict 4:** Resume vs. Cancel Today's Stuck `toobig-bh` Batch

- **The disagreement:** `grk` suggested landing stale-coordinator recovery and letting `toobig-bh` resume from `unit-8`. `cld` said to kill the `toobig-bh` clan container in the TUI. `cdx` and `gem` warned against both.
- **Lead verification:** Live `ps -p 3451766` confirms the stale coordinator is still running (`4h08m+` elapsed), and `sase agent list` has **0 `toobig` rows** because `unit-1`..`unit-7` were already dismissed — so **there is no clan container left in the TUI to kill** (`cld`'s TUI step is unreachable). Meanwhile, resuming `toobig-bh` from `unit-8` (`grk`) would either immediately park `unit-8` on `%wait:toobig-bh.publication_replay_recovery_apply.0` (before [Phase 1](#phase-1-sase-platform-hardening) lands) or work through 54 stale alphabetical prompts.
- **Resolution:** Cancel `toobig-bh` cleanly through SASE's shared cancellation backend `cancel_chop_batches_for_clan("toobig-bh", reason=..., routine="run_every", job="toobig_split[sase]")` (`src/sase/axe/_chop_batch_recovery_cancel.py:25`, exposed via a new `sase axe batch cancel` CLI subcommand) **after** deploying the fix ([Phase 3](#phase-3-operational-cutover-and-optional-core-follow-up)), and verify `PID 3451766` exits.

### Additional platform and split-quality findings verified in code

1. **Coordinator silent spin on `newer_schema` (`src/sase/agent/launch_producer_settlement.py:124-126`):** `named_agent_settlement()` has `except IndexLookupUnavailable: return None` with the comment `# A busy or rebuilding index proves nothing; the next poll asks again.` When `sase-core` bumped the SQLite agent artifact index from schema 39 to 40 today (`e6fec6af`), `exc.availability` became `"newer_schema"` — a permanent binary mismatch for that process, not a transient lock. Because `launch_admission_coordinator.py` never calls `snapshot_boot_swap_generation()` or `long_lived_swap_guard()` (`src/sase/core/code_swap_epoch.py`), detached coordinators never re-exec after `sase dev update` and log `0` bytes to `coordinator.log`. **This affects every multi-unit typed launch in SASE (including interactive LaunchApproval prompts), not just AXE jobs.**
2. **`<defunct>` zombie accumulation (`sase-core` `crates/sase_core_py/src/agent_launch/mod.rs:1079-1124`):** `spawn_prepared_detached_process` calls `Command::spawn()` with `setsid()` in `pre_exec` and drops the `Child` handle without double-forking or reaping. Long-lived coordinators accumulate one `<defunct>` child per spawned agent (6 zombies confirmed on `PID 3451766`).
3. **Garbled recovery backfill timestamps (`src/sase/axe/_chop_batch_recovery_resume_ordinary_history.py:83-94`):** Passes ISO-8601 `linkage.started_at` (`"2026-12-21T07:31:14..."`) into `payload.timestamp` with `artifacts_dir=""`, causing `convert_timestamp_to_artifacts_format()` to write `'202026-1-21T07:31:14...'` into `runs/<run_id>.json`. `linkage.artifacts_timestamp` and `record_artifacts_dir(linkage)` already exist on the linkage record and should be used directly.
4. **Split agents breaking Master Gate Symvision (`sase-21y`, `Justfile:636`, `src/sase/macros/split_file.md`):** Two of today's five landed splits (`02541b8b7a`, `dae704a32d`) left public helper names (`projected_detail_row_version`, `provider_badge_markup`) inside `_`-prefixed modules that were only called in-file plus tests, breaking Master Gate CI (`sase-21y`). Two causes compound: `Justfile:636` passes `--external-repo-path sase/repos/linked/sase-bob` (uncloned in 24/28 ephemeral workspaces unless `sase repo open sase-bob` ran, making `just _lint-symvision` fail early on URI pragmas), and `split_file.md` does not remind agents that **tests do not keep a public symbol alive in Symvision** (a helper used by only one module + tests must stay `_`-prefixed).

[The coordinator-recovery diagram](#figure-coordinator-recovery) shows the proposed recovery paths: poll a busy or rebuilding index again, restart after a code swap, and cap newer-schema restarts before notifying an operator.

<div id="figure-coordinator-recovery">

```mermaid
---
title: "When would the coordinator restart?"
accTitle: "Proposed coordinator recovery after a code swap or index error"
accDescr: "A busy or rebuilding index can be polled again. A newer schema triggers a bounded restart or an operator alert. A code swap triggers a restart after waiting for the writer."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TD
  INDEX{{"`**What triggered recovery?**`"}}
  POLL["`**Temporary delay**<br/>Poll again`"]
  LOG["`**Log schema mismatch**<br/>Request restart`"]
  LIMIT{{"`**Restart limit reached?**`"}}
  ALERT["`**Stop**<br/>Notify the operator`"]
  WRITER["`**Wait for swap writer**<br/>120-second timeout`"]
  LOCK["`**Release admission lock**<br/>On either restart path`"]
  EXEC["`**Restart coordinator**<br/>Reload the code`"]
  INDEX -.->|"Index busy<br/>or rebuilding"| POLL
  INDEX -.->|"Newer index schema"| LOG
  LOG -.-> LIMIT
  LIMIT -.->|"Yes"| ALERT
  LIMIT -.->|"No"| LOCK
  INDEX -.->|"Code swap<br/>between actions"| WRITER
  WRITER -.-> LOCK
  LOCK -.-> EXEC
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class POLL,LOG,WRITER,LOCK,EXEC focus
  class INDEX,LIMIT decision
  class ALERT risk
  class INDEX,POLL,LOG,LIMIT,ALERT,WRITER,LOCK,EXEC proposed
```

_The proposed coordinator releases its lock before either restart and alerts the operator when schema retries run out._

</div>

## Open questions and recommended defaults

Recommended defaults for `research.7h.plan`:

| # | Open Question | Options Considered | **Recommended Default** | Rationale |
| --- | --- | --- | --- | --- |
| 1 | **Proposals per scan (`vars.max_proposals`)** | `1` (stateless coordinator-free loop) vs. `3–5` (small batch with bare `%wait`) | **`1` default** (support `>1` via bare `%wait\n` before `%if::`, `wait_on=None`) | Eliminates detached coordinators for `toobig_split`, always scans fresh `HEAD`, matches throughput (~40–45/day) when paired with `run_every: 10m`. |
| 2 | **Scan cadence (`run_every` in `sase_athena.yml`)** | `10m`, `15m`, `30m`, `60m` | **`10m`** | Guard skips do not advance `last_run` (`_lumberjack_chop.py:78`); `10m` gives `<60s` gap after any `>=10m` split and `~8.5m` natural backoff after a fast crash. |
| 3 | **Priority sort key** | Pure `-line_count` vs. `(severity_rank, tree_rank, -line_count, path)` | **`(severity_rank, tree_rank, -line_count, path)`** (`src` rank 0, `tests` rank 1) | Ensures any `>1,000` CI failure (even in `tests/`) goes #1, while `src/` warnings (4 files) drain ahead of `tests/` warnings (13 files). |
| 4 | **Auto-split floor (`vars.min_floor`)** | `700` across `src` + `tests` vs. `850` (warning-only or `tests=850`) | **`700` default**, configurable via `vars.min_floor`, using strict `> min_floor` in `%if` | Worst-first ordering already prevents FYI files from delaying warnings/violations; proactive `>700` splits prevent single commits from crossing `1,000`. |
| 5 | **Poison-pill retry cooldown** | Stateless vs. local JSON `(path, sha256)` state file | **2 proposals per `(path, sha256)` per 24h** (fallback to uncooled sort if all eligible files are cooled) | Simple, zero-SASE-coupling state in `${XDG_STATE_HOME:-~/.local/state}/bugyi-chops/toobig_split/<project>.json`; auto-resets when the file is edited. |
| 6 | **AXE typed `wait_on` behavior on failed local predecessor** | Strip `%wait` unconditionally (`gem`) vs. fail-fast skip (`cld`) | **Fail-fast skip (`dependency_failed`)**; preserve `%wait` when predecessor succeeded or used remote `%dispatch` | Preserves `wait_context` and `sase_var` namespaces (`run_agent_runner_launch.py:376-383`) for true pipeline dependencies while making `%wait` deadlocks impossible. |
| 7 | **Zombie child prevention** | Python `waitpid(-1, WNOHANG)` only vs. `sase-core` double-fork | **Land Python `waitpid(-1, WNOHANG)` in Phase 1**; file/land `sase-core` double-fork as [Phase 3](#phase-3-operational-cutover-and-optional-core-follow-up) or follow-up | Unblocks `sase` immediately without waiting on a `sase-core` wheel cut + `sase-core-revision.txt` bump (`decisions:rust-core-required`), while still scheduling the root Rust fix. |
| 8 | **Disposition of existing beads (`sase-20m`, `sase-1gn`, `sase-21y`)** | Leave separate vs. fold/link | **Fold `sase-20m` ([Phase 1](#phase-1-sase-platform-hardening)) and `sase-1gn` ([Phase 2](#phase-2-split-queue-redesign)) into this plan**; keep `sase-21y` separate for the 2 existing symbols while hardening `split_file.md` here | Avoids duplicate conflicting edits on AXE typed dispatch and `bugyi-chops/tests/test_toobig_split.py`. |

## Recommended implementation blueprint

### Phase 1 SASE platform hardening

Repository: `sase`.

1. **Eliminate `wait_on` failure deadlocks & mid-sentence `%wait:` corruption (`src/sase/axe/_chop_typed_admission_dispatch.py`):**
   - Before dispatching a typed unit with structured `wait_on`, inspect the resolved local ancestor's settlement (`launched_agent_settlement` / unit receipt + journal `waited_outcomes`). If the `wait_on` ancestor settled with `succeeded=False` (or was itself skipped due to `dependency_failed`), do **not** launch a runner with `%wait:<failed-agent>`; record a non-launching `dependency_failed` outcome in the admission/chop run state so downstream `wait_on` dependents also fail fast and the batch closes cleanly.
   - Keep `_add_named_wait_to_prompt()` when the `wait_on` predecessor succeeded (so `wait_context` and `output_variable_namespaces` continue working) or was remotely `%dispatch`ed (`dispatch_target is not None`).
   - Fix `_after_workspace_line_index()` (`_chop_typed_admission_dispatch.py:456-462`): if the line containing the VCS workflow tag (`#gh:...`) also contains prompt prose after the tag, split the VCS tag onto its own line or insert `%wait:<name>` in the directive block above it so `%wait:` never splices into prose.
2. **Make `launch_admission_coordinator` code-swap-aware and `newer_schema`-safe:**
   - In `src/sase/agent/launch_admission_coordinator.py:main()`, call `snapshot_boot_swap_generation()` at startup, instantiate `swap_guard = long_lived_swap_guard()` (`src/sase/core/code_swap_epoch.py`), and write structured lifecycle events (boot PID, `swap_generation`, re-exec, errors, completion) to `launch_admission/coordinator.log` and `started.json`.
   - In `src/sase/agent/launch_admission_engine.py:AdmissionEngine.run()`, check `swap_guard()` at idle boundaries (between unit actions): when true, `wait_for_code_swap_writer(timeout_seconds=120.0)`, return a `"reexec"` exit reason to `run_coordinator_in_bundle`, release `launch_admission/lock`, and `os.execv(sys.executable, [sys.executable, "-m", "sase.agent.launch_admission_coordinator", str(response_dir)])`.
   - In `src/sase/agent/launch_producer_settlement.py:named_agent_settlement()`, inspect `exc.availability` on `IndexLookupUnavailable`: keep returning `None` for transient states (`busy`, `rebuilding`), but on `"newer_schema"` log the diagnostic and raise/signal a coordinator re-exec request (with a bounded re-exec counter in env/marker so a genuinely broken install fails closed with an operator notification rather than an infinite exec loop).
   - In `src/sase/axe/_chop_batch_recovery_resume_typed.py`, if a live coordinator's `started.json` lacks a current `swap_generation` after a completed swap + grace window (covering legacy pre-fix processes like `PID 3451766`), stop and respawn it via `stop_launch_admission` + typed recovery.
   - Reap exited children non-blockingly (`while os.waitpid(-1, os.WNOHANG)[0] > 0: pass`, ignoring `ChildProcessError`) in `AdmissionEngine.run()`.
3. **Fix recovery history backfill & add batch CLI (`src/sase/axe/`):**
   - In `src/sase/axe/_chop_batch_recovery_resume_ordinary_history.py:83-94`, pass `linkage.artifacts_timestamp` directly and populate `artifacts_dir` via `record_artifacts_dir(linkage)` instead of feeding ISO `started_at` through `convert_timestamp_to_artifacts_format()`.
   - Add `sase axe batch list` and `sase axe batch cancel <routine> <job> [<batch_id>|--clan <clan>]` (reading `sase/memory/cli_rules.md` during implementation) wired to `cancel_chop_batches_for_clan` so pending batches are inspectable and cancellable even when 0 member rows remain in the Agents tab.
4. **Harden `src/sase/macros/split_file.md` against `sase-21y` Symvision regressions:**
   - Add an explicit rule to `split_file.md`: a helper called only within its defining `_`-prefixed module (plus tests) **must stay `_`-prefixed**, because test imports do not keep a public symbol alive in Symvision; also instruct the agent to run `sase repo open sase-bob -r "Resolve Symvision external URI pragmas"` if `just _lint-symvision` reports missing `sase/repos/linked/sase-bob`.
5. **Phase 1 verification:**
   - Unit/e2e tests in `tests/test_axe_chop_proposal_launch_clan_dispatch_e2e.py` covering `outcome="failed"` and `outcome="dismissed"` predecessors (asserting zero parked `WAITING` successors), inline `#gh:...` prompt formatting, coordinator code-swap + `newer_schema` re-exec, valid 14-digit recovery `artifacts_timestamp`, and `just check` via `sase tool run check`.

### Phase 2 split queue redesign

Scope: the `toobig_split` queue, in `bbugyi200/bugyi-chops` + `chezmoi`.

1. **Redesign `src/bugyi_chops/toobig_split.py`:**
   - Sort `entries` before selection by `(_severity_rank(entry, limits), _tree_rank(entry.path, trees), entry.line_count is None, -(entry.line_count or 0), entry.path)`.
   - Add `vars.max_proposals` / `SASE_TOOBIG_SPLIT_MAX_PROPOSALS` (default `1`, positive int) and `vars.min_floor` / `SASE_TOOBIG_SPLIT_MIN_FLOOR` (default `min(limits)`).
   - Add `(path, sha256)` cooldown ledger under `${XDG_STATE_HOME:-~/.local/state}/bugyi-chops/toobig_split/<project>.json` ( configurable/disableable via `vars.cooldown_hours`, default `24`, `vars.max_attempts_per_window`, default `2`), pruning entries older than `cooldown_hours` and falling back to uncooled priority order when every candidate is cooling down.
   - Emit selected proposals with `wait_on=None`. When `len(selected) > 1`, prefix proposals `1..` with `%wait\n` before `%if::`. Use strict `(( line_count > floor ))` in `_admission_prompt`.
   - Update `ChopReport` and `_render_clan_summary` to display both total backlog and selected count (e.g., `◆ TOOBIG SPLIT · 1 OF 56 FILES`, showing top 10 by size plus cooldown indicator if skipped).
2. **Repair `bugyi-chops` tests & packaging (`sase-1gn`):**
   - Update `pyproject.toml` `sase` dependency range to include `0.19.x`, replace removed `get_reserved_family_names` monkeypatches in `tests/test_toobig_split.py` with current SASE name-reservation seams, update `%queue` prompt assertions to the current planner contract, update the strict `> floor` boundary test, and add unit tests for worst-first ordering, `max_proposals`, cooldown skip + all-cooled fallback, and `wait_on=None`.
3. **Update `chezmoi` (`home/dot_config/sase/sase_athena.yml`):**
   - Set `run_every: 10m` and `vars.max_proposals: 1` on `axe.routines.run_every.jobs.toobig_split`, update the routine and job `description` blocks to reflect single-file worst-first dispatch, and validate config/description lints.

[The split-priority diagram](#figure-split-priority) follows one proposed scan from severity, tree, line count, and path ranking to the cooldown check that skips unchanged files proposed twice in 24 hours.

<div id="figure-split-priority">

```mermaid
---
title: "Which file would the proposed queue pick?"
accTitle: "Proposed single-file selection with a retry cooldown"
accDescr: "Rank oversized files by severity, tree, size and path. Skip versions proposed at least twice in 24 hours unless every candidate is cooling down."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 24
    wrappingWidth: 340
---
flowchart TD
  BAND["`**Rank files over 700 lines**<br/>Violations, warnings, then FYIs`"]
  TIES["`**Within each band**<br/>Source before tests`"]
  SIZE["`**Within each tree**<br/>Longest first, then path`"]
  MARK["`**Cooldown after 2 proposals in 24h**<br/>Same path and content hash`"]
  ALL{{"`**All candidates cooling down?**`"}}
  PICK["`**Propose one file**<br/>First outside cooldown`"]
  FALL["`**Use the full ranking**<br/>Propose the top file`"]
  BAND -.-> TIES
  TIES -.-> SIZE
  SIZE -.-> MARK
  MARK -.-> ALL
  ALL -.->|"No"| PICK
  ALL -.->|"Yes"| FALL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class BAND,TIES,SIZE,MARK focus
  class ALL decision
  class PICK,FALL outcome
  class BAND,TIES,SIZE,MARK,ALL,PICK,FALL proposed
```

_The proposed queue picks the highest-ranked file outside cooldown and uses the full ranking only when every file is cooling down._

</div>

### Phase 3 operational cutover and optional core follow-up

Host: `athena`; optional follow-up in `sase-core`.

1. **Cutover sequence on `athena`:**
   - Install updated `sase` and `bugyi-chops`, and apply `chezmoi`'s `sase_athena.yml`.
   - Run `sase axe batch cancel run_every 'toobig_split[sase]' --clan toobig-bh` (or invoke `cancel_chop_batches_for_clan("toobig-bh", ...)`), verify `PID 3451766` has exited (terminating if still mapped to pre-fix code), and run `sase axe job run -n -L run_every 'toobig_split[sase]'` (dry run) followed by one live tick.
   - Confirm exactly 1 proposal launches for `src/sase/ace/tui/modals/statistics_pane_rendering.py` (965 lines) with no `%wait` directive and no detached coordinator.
2. **Follow-up (`sase-core`, `decisions:rust-core-required`):**
   - Update `spawn_prepared_detached_process` (`crates/sase_core_py/src/agent_launch/mod.rs:1079`) to double-fork (or reap intermediate child) on Unix so no long-lived caller in SASE ever accumulates `<defunct>` processes, then ratchet `sase-core-revision.txt`.

## About this report

*Consolidated research report for `~/bob/sase.md#^fix-toobig-split` · Synthesizing `cdx`, `cld`, `grk`, `gem`, and lead codebase verification · 2026-12-21 (EST)*
