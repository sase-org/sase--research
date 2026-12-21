---
title: "Fixing toobig_split: Root Causes, Platform Regressions, and Queue Redesign"
task: "sase#^fix-toobig-split"
date: 2026-12-21
researcher: gem
---

# Fixing `toobig_split`: Root Causes, Platform Regressions, and Queue Redesign

## Executive Summary

`toobig_split` did **not** fall behind because sequential file-splitting throughput was too slow or because `bugyi_chop_toobig_split` stopped scanning. Through December 14, sequential `toobig_split` routinely held the `sase` repository at **0–7 oversized files**. The backlog exploded to **61 files** (56 remaining after 5 splits succeeded early on Dec 21) because **two interacting SASE platform bugs** turned routine failures and `sase update` code swaps into multi-day lockouts:

1. **P0 — Legacy runtime `%wait` re-injection after admission settlement (`src/sase/axe/_chop_typed_admission_dispatch.py`):** Commit `40490f4b33` (Dec 12, 2026, *"fix(agent): resolve same-plan waits when the producer settles"*) moved typed launch admission to `require_settled_waits=True`, so each dependent unit now waits in the coordinator until its predecessor settles (whether `DONE` or `FAILED`). Ordinary typed launches (`dispatch_agent_unit`) strip `%wait` before launch because the wait is already resolved. **AXE typed chop dispatch did not**: `_chop_typed_admission_dispatch.py` still unconditionally re-injects `%wait:<predecessor>` into the launched prompt. Whenever any single split fails (quota error, lint crash, schema skew) or is killed, the coordinator advances to the next file and injects `%wait:<failed-agent>`—permanently deadlocking the new agent in `WAITING` because runtime `%wait` only resolves on success. Dismissing that stuck waiter causes the coordinator to launch the next member with `%wait:<dismissed-waiter>`, creating a **domino deadlock cascade across the entire clan**. This exact cascade locked out `toobig_split` for **5 full days** (`toobig-bg`, Dec 16 01:17 → Dec 21 07:12; 1,413 inhibited ticks; 0/5 files split) and triggered again today on `toobig-bh` (`unit-6` → `unit-7`). It also splices `%wait:...` mid-sentence after inline `#gh:` tags and forces unnecessary `resolve_wait_chat_paths()` lookups that crashed `unit-6`.
2. **P0 — Detached `launch_admission_coordinator` ignores code swaps and silently spins forever on `newer_schema` (`src/sase/agent/launch_admission_coordinator.py`, `src/sase/agent/launch_producer_settlement.py`):** Unlike AXE routines (`_lumberjack_core.py`), `launch_admission_coordinator` runs detached via `detach_scope` and never consults `long_lived_swap_guard()` (`src/sase/core/code_swap_epoch.py`). Live on `athena` right now, coordinator PID `3451766` (started 07:13:56 for `toobig-bh`) still maps the deleted pre-upgrade `sase_core_rs.abi3.so`. After today's `sase update` bumped `agent_artifact_index.sqlite` to schema version `40`, every 1-second poll calls `find_named_agent()`, raises `AgentNamedLookupUnavailable(availability=newer_schema; schema_version=40)`, and `named_agent_settlement()` silently catches `IndexLookupUnavailable` and returns `None` forever—with `0` bytes logged to `coordinator.log`, `0` visible `toobig` agents in the Agents tab, and `run_every` printing `"batch already has a live owner or typed coordinator; recovery is waiting"` every minute while **54 pending files remain frozen**.

Three secondary SASE platform bugs compound the outage (`<defunct>` zombie child accumulation on long-lived coordinators, garbled ISO-to-artifacts timestamps during recovery history backfill, and invisible queued typed batches with no TUI cancellation path once the active member is dismissed), and three `bugyi_chop_toobig_split` design weaknesses amplify blast radius (alphabetical instead of worst-first ordering, unbounded 61-file monolithic clans that go stale for ~28 hours, and no poison-pill failure demotion).

**Recommendation:** Reframe `^fix-toobig-split` from a narrow routine fix into two sequenced deliverables:
1. **In `sase` (and optionally `sase-core`):** Remove settled-predecessor `%wait` re-injection from AXE typed dispatch, add code-swap self-re-exec and `newer_schema` handling to `launch_admission_coordinator`, reap detached children, fix the recovery timestamp backfill, and add coordinator logging + batch cancellation visibility.
2. **In `bbugyi200/bugyi-chops` (and `chezmoi` `sase_athena.yml`):** Sort emitted proposals worst-first (by severity / descending line count), bound each clan to `max_files: 5` (configurable) so `toobig_split` re-scans fresh `HEAD` every 1–2.5 hours, add lightweight git-blob-SHA failure demotion so a stubborn file cannot starve the backlog, and decide explicitly whether `tests/` should keep a 700-line trigger or move to 850 lines.

---

## 1. Forensic Evidence & Timeline (Dec 5 – Dec 21, 2026)

### 1.1 Why It "Stopped Working the Way It Used To"

Inspecting `~/.sase/agent_clans/toobig-*.json`, `~/.sase/dismissed_bundles/202612/`, `~/.sase/axe/lumberjacks/run_every/chops/toobig_split[sase]/`, and `git log` establishes an exact behavioral break at commit **`40490f4b33`** (`2026-12-12 15:03:05 -0500`, bead `sase-1xe.3`):

| Window / Clan | Files | Behavior Observed | Outcome |
|---|---:|---|---|
| **Dec 5–10** (`toobig-b3`..`b8`) | 1 each | Pre-`40490f4b33`. Single-file clans ran and finished normally. | All `DONE` (6/6) |
| **Dec 12 07:37** (`toobig-b9`) | 7 | Pre-`40490f4b33` (same-plan waits resolved at launch). All 7 agents launched within 4 minutes (`07:37:41`–`07:41:34`), all visible in the Agents tab chained via runtime `%wait`. | All `DONE` (7/7) |
| **Dec 12 15:03** — Commit `40490f4b33` | — | `next_admission_actions` switched to `require_settled_waits=True`. Only 1 unit launches at a time; remaining units park inside `launch_admission_coordinator`. | Latent regression introduced |
| **Dec 13–14** (`toobig-bb`..`be`) | 3, 1, 1, 1 | Post-`40490f4b33`, 100% success streak. `toobig-bb` launched sequentially at `07:25`, `08:03`, `08:17`. Because no member failed, the `%wait` re-injection bug stayed hidden. Backlog stayed at **0–3 files**. | All `DONE` (6/6) |
| **Dec 15 17:10** (`toobig-bf`) | 1 | Waited 6h35m in `%queue(capacity=5)` (`17:10` → `23:46`), ran 1h30m, then **FAILED** at `Dec 16 01:16:32` (Claude weekly limit). | 0/1 split |
| **Dec 16 01:17 – Dec 21 07:12** (`toobig-bg`) | 5 | **First multi-file clan after `40490f4b33` with a failure.** `unit-1` (`sync_git.0`) hit Claude weekly limit at `01:19:02`. Coordinator advanced 4s later (`01:19:06`) and launched `unit-2` with `%wait:toobig-bg.sync_git.0` → **deadlocked in `WAITING` 6h45m** until dismissed (`08:04:14`). 3s later (`08:04:17`) `unit-3` launched with `%wait:unit-2` → **deadlocked 46h** until dismissed (`Dec 18 06:18`). 3s later `unit-4` launched with `%wait:unit-3` → **deadlocked 48h** until dismissed (`Dec 20 07:00`). 3s later `unit-5` launched with `%wait:unit-4` → **deadlocked 24h** until dismissed (`Dec 21 07:12:54`). | **0/5 split; 5-day lockout; 1,413+ ticks inhibited; backlog grew 5 → 61** |
| **Dec 21 07:12 – Present** (`toobig-bh`) | 61 | Unblocked 1s after `toobig-bg.unit-5` was dismissed. `unit-1`..`unit-5` succeeded (`07:13`–`09:35`, 16–47 min each). `unit-6` (`statistics_pane_rendering.0`, 965 lines) crashed at `10:12:15` inside `resolve_wait_chat_paths()` on `newer_schema` (`schema_version=40`). `unit-7` immediately launched at `10:12:39` with `%wait:unit-6` → **deadlocked in `WAITING`**. After user dismissed `unit-6` and killed/dismissed `unit-7` (`10:36:36`–`37`) and `sase update` swapped code (`10:36`–`10:43`), coordinator PID `3451766` stayed alive on deleted `sase_core_rs.abi3.so` and froze permanently on `unit-7`. | **5/61 split; 54 pending units frozen indefinitely** |

### 1.2 Live Proof of the Frozen `toobig-bh` Coordinator

Direct inspection on `athena` at `2026-12-21 10:53 EST` confirms every detail:

- **Stale shared library in live coordinator:** `/proc/3451766/maps` shows:
  `.../sase-core/crates/sase_core_py/python/sase_core_rs/sase_core_rs.abi3.so (deleted)`
- **Settlement check divergence:** Evaluating `launched_agent_settlement(unit-7)` against `units/unit-7.json`:
  - With the **new global** `/home/bryan/.local/share/uv/tools/sase/bin/python` (schema 40): immediately returns `AgentSettlement(identity='toobig-bh.publication_replay_recovery_apply.0', succeeded=False, outcome='failed')`.
  - With an **older** `sase_core_rs` (matching PID `3451766`): raises `AgentNamedLookupUnavailable: agent name lookup is incomplete (availability=newer_schema; source=fallback; schema_version=40)`, which `named_agent_settlement()` catches and converts to `None`.
- **Silent spin & recovery hold:** `launch_admission/receipt.json` is rewritten every ~1s, `launch_admission/coordinator.log` is `0` bytes, `sase agent list` shows `0` `toobig` agents, and `~/.sase/axe/lumberjacks/run_every/logs/output.log` logs every 60s:
  `Chop batch recovery held for toobig_split[sase] run 20261221T071255_464399: batch already has a live owner or typed coordinator; recovery is waiting`.
- **Zombie children:** `ps -ef` shows 6 `[python] <defunct>` children (`3650476`, `3879780`, `90580`, `811468`, `1575980`, `2506461`) still parented to PID `3451766`.

### 1.3 Current Backlog Snapshot (`just toobig` on `HEAD`)

CI enforces `toobig` via `just lint` in `.github/workflows/master-gate.yml:190` and `.github/workflows/ci.yml:274` (hard failure above `1000` lines), while local `just check` and `just check-full` deliberately omit `toobig` (`Justfile:1020-1023`, `decisions:check-full-is-explicit`, `decisions:ci-two-speed-split`).

| Tree | Hard Violations (`>1000`) | Warnings (`851–1000`) | FYIs (`700–850`) | Total | Largest File |
|---|---:|---:|---:|---:|---|
| `src/` | 0 | 4 | 16 | 20 | `src/sase/ace/tui/modals/statistics_pane_rendering.py` (965 lines) |
| `tests/` | 0 | 13 | 23 | 36 | `tests/test_bead/test_task_image_import.py` (964 lines) |
| **Total** | **0** | **17** | **39** | **56** | **64% are test files; 70% are FYI-band (700–850)** |

---

## 2. Detailed Root-Cause Analysis

### 2.1 P0 Bug #1: AXE Typed Dispatch Re-Injects `%wait` After Coordinator Settlement

**Where:** `src/sase/axe/_chop_typed_admission_dispatch.py:100-110, 219-245, 372-390`

**Mechanism:**
1. `next_admission_actions()` (`src/sase/core/agent_launch_facade.py:255`) passes `require_settled_waits=True` to Rust (`sase-core/crates/sase_core/src/agent_launch/admission.rs:280-360`).
2. Per the documented typed-admission contract (`docs/reference/macros/directive-syntax.md:433-440`):
   > *"A typed dependency is satisfied when the target settles, not when it launches... A failed target still satisfies the wait; its outcome is available in the `%if::` context and does not automatically cancel the dependent unit."*
3. Ordinary typed launches (`src/sase/agent/launch_admission_runtime.py:114-169`, `dispatch_agent_unit`) call `agent_unit_dispatch_prompt(unit.payload)`, which deliberately **strips `%wait` and `%if`** because the coordinator already resolved them before dispatch.
4. **AXE typed chop dispatch breaks this contract:** `_chop_typed_admission_dispatch.py:100-110` still runs `_resolve_effective_wait_from_metadata()` (which walks `units/<predecessor>.json` receipts without checking whether the predecessor already settled or succeeded) and unconditionally calls `_add_named_wait_to_prompt(prompt, effective_wait.wait_name)`.
5. Why this slipped past tests: Commit `40490f4b33` updated `tests/test_axe_chop_proposal_launch_clan_dispatch_e2e.py:124-223` (`test_typed_clan_batch_restores_sequential_member_waits_end_to_end`) to inject `outcome="completed"` for every predecessor and kept asserting `assert waits == [[], ["toobig-x.first"], ["toobig-x.second"]]`. No test covered `outcome="failed"` or `outcome="dismissed"`.

**Three concrete harms caused by this single bug:**
1. **Domino deadlock cascade:** Runtime `%wait` (`sase_chop_wait_checks`) only unblocks on `WAIT_SUCCESS_OUTCOMES`. When `unit-k` fails or is dismissed, `unit-(k+1)` receives `%wait:<unit-k>`, parks in `WAITING` forever, and keeps `inhibit_if: agent_clan: { name_prefix: toobig- }` armed (`list_running_agents()` includes `WAITING` agents). When the operator dismisses `unit-(k+1)`, `unit-(k+2)` receives `%wait:<unit-(k+1)>` and deadlocks too.
2. **Mid-sentence prompt corruption:** `_after_workspace_line_index()` (`_chop_typed_admission_dispatch.py:385-390`) inserts `%wait:...` on the line immediately after the line containing `#gh:...`. After `#split_file` expands inline after `#gh:gh_sase-org__sase`, this splits sentence 1 in half—observed verbatim in `unit-6`'s log (`20261221093607`):
   ```text
   #gh:gh_sase-org__sase Can you help me split the `...` file into multiple files? Use your best
   %wait:toobig-bh.statistics_help_modal.0
   judgment, but keep every resulting file at 500 lines of code or fewer.
   ```
3. **Unnecessary runtime wait-chat resolution & crash vector:** Even when `unit-5` succeeded, the re-injected `%wait` forced `unit-6` to execute `resolve_wait_chat_paths(info.wait_names)` → `find_agent_clan()`, both pulling unrelated predecessor wait context into an independent file split and directly causing `unit-6`'s fatal `AgentArtifactGroupLookupUnavailable (newer_schema)` crash after waiting 35 minutes for a runner slot.

**Important compatibility check (`refresh_docs` and remote `%dispatch`):**
- `sase_chop_refresh_docs` (`src/sase/scripts/sase_chop_refresh_docs.py:138`) is the **only other chop in `sase` or `bugyi-chops`** that uses `wait_on`. It has no `%if`/`%proc`, so `has_typed_launch_directive()` is `False` and it uses the **ordinary** chop launch path (`update` → `polish` chained via runtime `%wait`), where blocking `polish` when `update` fails is the intended behavior. Removing `%wait` re-injection on the **typed** path does not affect `refresh_docs`.
- If a future typed chop *does* want to abort a dependent when its predecessor fails, the typed contract already passes `waited_outcomes` (each carrying `outcome: "launched" | "launch_error" | ...`) into `%if::` via `SASE_CONDITION_CONTEXT`—and we can optionally offer a declarative proposal field (e.g., `wait_policy: "settled" | "succeeded"`) later if a second caller actually needs it.
- The **only** typed-plan predecessor that has *not* settled before dependent dispatch is a remote `%dispatch` unit (`agent.dispatch_target is not None`), because `admission.rs:584-591` resolves remote producers at launch. For all local same-plan predecessors under `require_settled_waits=True`, runtime `%wait` must **never** be re-injected. (Lineage metadata `wait_on` / `wait_name` in `launch_descriptor_from_metadata` can still record the admission ordering separately, or be clearly distinguished from runtime `%wait`.)

---

### 2.2 P0 Bug #2: `launch_admission_coordinator` Ignores Code Swaps & Swallows `newer_schema` Forever

**Where:**
- `src/sase/agent/launch_admission_coordinator.py`
- `src/sase/agent/launch_admission.py:157-212` (`run_coordinator_in_bundle`)
- `src/sase/agent/launch_admission_engine.py:121-171` (`AdmissionEngine.run`)
- `src/sase/agent/launch_producer_settlement.py:106-138` (`named_agent_settlement`)
- `src/sase/axe/_chop_batch_recovery_resume_typed.py:45,158-163`

**Mechanism:**
1. SASE already has a dedicated, dependency-light code-swap detection module (`src/sase/core/code_swap_epoch.py`: `snapshot_boot_swap_generation()`, `long_lived_swap_guard()`, `code_swap_writer_live()`, `wait_for_code_swap_writer()`). AXE routines (`_lumberjack_core.py:342`) use `long_lived_swap_guard()` to pause during a swap and exit cleanly (`ROUTINE_CLEAN_RESTART_EXIT_CODE = 75`) so the orchestrator respawns them on the new code.
2. `launch_admission_coordinator` **never calls `long_lived_swap_guard()` or `snapshot_boot_swap_generation()`**, and runs detached outside AXE/service supervision (`detach_scope`), so `sase update` / `just install` leaves it running on deleted Python/Rust artifacts indefinitely.
3. When `sase-core` bumps the SQLite index schema (as happened today to `schema_version=40`), `named_agent_settlement()` calls `find_named_agent()` → raises `AgentNamedLookupUnavailable(availability="newer_schema")`. Line 124 catches `IndexLookupUnavailable` uniformly (`return None`)—designed for transient `busy`/rebuilding states, not permanent schema-version incompatibility.
4. Because `named_agent_settlement()` returns `None` forever and logs nothing, the coordinator loops once per second forever, keeps holding `launch_admission/lock`, and blocks `recover_typed_batch()` forever.
5. **Blast radius beyond `toobig_split`:** This breaks **every** long-lived `launch_admission_coordinator`—including interactive LaunchApproval multi-unit prompts waiting on agents, procs, beads, or timers across any `sase update`!

**Clean Fix (Defense in Depth):**
1. **Coordinator self-re-exec on code swap (works for both AXE chops and non-chop LaunchApproval bundles):**
   - At the very start of `launch_admission_coordinator.main()`, call `snapshot_boot_swap_generation()` and create `swap_guard = long_lived_swap_guard()`.
   - In `AdmissionEngine.run()` (at the top of the idle loop, before checking conditions or dispatching any unit): if `swap_guard()` is true, wait for any live swap writer to finish (`wait_for_code_swap_writer`), return a clean `"reexec"` signal, release `launch_admission/lock`, close open FDs as needed, and **`os.execv(sys.executable, [sys.executable, "-m", "sase.agent.launch_admission_coordinator", str(response_dir)])`** (re-anchoring holds/started marker on restart).
   - Note: `os.execv` preserves the same PID/cgroup (or cleanly transitions `started.json`) and works even when **no AXE routine exists** to respawn the coordinator (e.g. human-approved LaunchApproval bundles).
2. **Distinguish permanent `newer_schema` from transient `busy` in `named_agent_settlement()`:**
   - When `IndexLookupUnavailable` has `availability == "newer_schema"`, do **not** treat it as a silent transient poll miss: log the exact availability/schema error to `coordinator.log` and immediately trigger the swap-wait + `os.execv` path (bounded by a small retry limit/backoff so a genuinely broken install fails loudly with a notification instead of spinning forever).
3. **Stale-coordinator detection in `recover_typed_batch()` (belt-and-suspenders):**
   - Record `swap_generation` in `launch_admission/started.json`. If a future recovery tick observes a live coordinator whose `started.json` predates the current `code-swap-last.json` generation by more than a grace window (e.g. 60s—meaning an older pre-fix coordinator failed to self-re-exec), `recover_typed_batch()` can stop it (`stop_launch_admission`) and respawn a fresh coordinator on the new binary.

---

### 2.3 Secondary SASE Platform Bugs Discovered

| Bug | Location | Root Cause | Impact & Fix |
|---|---|---|---|
| **P1 Bug #3: `<defunct>` zombie child leak** | `sase-core/crates/sase_core_py/src/agent_launch/mod.rs:1079-1124` (`spawn_prepared_detached_process`) & `src/sase/agent/launch_admission_engine.py` | `Command::spawn()` does a single fork + `setsid()` and drops the `Child` handle without reaping. Fine for short-lived CLIs, but a long-lived coordinator accumulates one `<defunct>` zombie per spawned agent (6 live on PID `3451766`). | **Short-term (`sase`):** Reap exited children non-blockingly (`while os.waitpid(-1, os.WNOHANG)[0] > 0: pass`, catching `ChildProcessError`) on each idle iteration of `AdmissionEngine.run()`.<br>**Root fix (`sase-core` + `sase-core-revision.txt` pin per `decisions:rust-core-required`):** Double-fork (or reap via grandchild) inside `spawn_prepared_detached_process` so detached agents are reparented to init/subreaper immediately for *all* long-lived callers (coordinators, AXE, ACE TUI). |
| **P1 Bug #4: Garbled `artifacts_timestamp` in recovery backfill** | `src/sase/axe/_chop_batch_recovery_resume_ordinary_history.py:83-94` | Passes `linkage.started_at` (ISO-8601 `"2026-12-21T07:31:14.595978-05:00"`) into `payload.timestamp` and drops `artifacts_dir=""`. `resumed_launch_descriptor` runs `convert_timestamp_to_artifacts_format()` on that ISO string, producing `'202026-1-21T07:31:14.595978-05:00'` in `runs/<run_id>.json` (`launches[1..6]`). | Read `linkage.artifacts_timestamp` directly (already stored in `agent_chops.json`!) into `artifacts_timestamp` instead of feeding `started_at` to `convert_timestamp_to_artifacts_format()`, and populate `artifacts_dir` via `record_artifacts_dir(linkage)`. |
| **P2 Bug #5: Zero coordinator diagnostics & orphaned batch cancellation UX** | `src/sase/agent/launch_admission_coordinator.py`, `src/sase/axe/_chop_batch_recovery_cancel.py` | `coordinator.log` stayed `0` bytes across 3.5 hours and thousands of `newer_schema` errors. Once the single visible agent in a typed clan is dismissed, `0` rows appear in the Agents tab while 54 queued units stay alive in `pending_batches_by_clan.json` with no clan container left to cancel them. | Log coordinator lifecycle events (boot, swap re-exec, settlement errors with rate-limiting, unit dispatch/skip/cancel, completion) to `coordinator.log`. Add a CLI/TUI escape hatch (e.g., `sase axe batch list` / `sase axe batch cancel <routine> <job> <batch_id>` or Admin Center Routines batch action) to inspect and cancel open pending batches even when no member is visible in the Agents tab. |

---

## 3. Critique of the Current `toobig_split` Design & Justified Requirement Adjustments

The original Bob task (`^fix-toobig-split`) says simply:
> *"Fix `toobig_split` routine! It clearly doesn't seem to be working appropriately or at least not the way it used to, since we have so many files that are too big."*

Treating this solely as a patch to `bugyi_chop_toobig_split` or `sase_athena.yml` would miss the root causes in SASE core, while fixing *only* the SASE platform bugs would leave genuine queue-design flaws in `toobig_split`. Below are five explicit critiques and recommended requirement adjustments.

### Adjustment 1 (Scope): Target SASE's Shared Typed Admission First, Not Just `toobig_split`
- **Critique:** Both P0 bugs live in SASE's generic typed-admission layer (`_chop_typed_admission_dispatch.py` and `launch_admission_coordinator.py`), not inside `bugyi_chop_toobig_split`. Fixing them in `sase` fixes `toobig_split` *and* protects every other typed chop and LaunchApproval multi-unit workflow.
- **Adjustment:** Require the primary implementation to land in `sase` (with regression tests covering failed/dismissed predecessors and code-swap re-exec), followed by targeted improvements in `bbugyi200/bugyi-chops` and `chezmoi`.

### Adjustment 2 (Ordering): Emit Proposals Worst-First, Never Alphabetically
- **Critique:** In `bugyi-chops/src/bugyi_chops/toobig_split.py:546`, `build_result()` sorts entries by descending line count *only* for `_target_rows()` (the display banner), then loops `for path in files:` (alphabetical by tree: `src/a…` → `src/z…` → `tests/a…` → `tests/z…`) when emitting proposals! Today, `toobig-bh` split smaller `src/sase/ace/tui/...` files for 2.5 hours while 930–964-line `tests/` WARNING files approaching CI's 1,000-line cliff sat near the back of a 61-file queue.
- **Adjustment:** Emit proposals strictly **worst-first**—ordered by `(severity_rank, -line_count, tree_priority, path)` so hard violations (`>1000`) always run first, then warnings (`>850`), then FYIs (`>=700`), largest first (optionally preferring `src/` over `tests/` within the same tier).

### Adjustment 3 (Batch Size): Replace Unbounded Monolithic Clans with Bounded Small Clans (`max_files: 5`)
- **Critique:** Dumping all 61 oversized files into a single sequential clan creates a **~28-hour frozen snapshot** (at ~28 min/file average). While that clan runs, `inhibit_if: agent_clan` + `pending_batches` block re-scanning—so a brand-new 1,050-line file added today cannot even be noticed until tomorrow! Long-lived monolithic batches also maximize exposure to updates, outages, and invisible queue drift.
- **Why NOT stateless `max_files: 1` without backoff?** An appealing alternative is dropping `wait_on` chains completely and running `max_files: 1` every 5–10 minutes (no coordinator, no hidden queue, always fresh `HEAD`). **That has a fatal trap:** if the #1 largest file repeatedly fails to split (circular import, flaky test, tricky refactor), a stateless `max_files: 1` loop retries that exact file forever, burning LLM credits and starving the other 55 files!
- **Adjustment:** Cap each scan at **`max_files: 5`** (configurable via `vars.max_files`, default e.g. `5`) sorted worst-first, with `run_every: 30m` (or keep `60m`; since `inhibit_if` inhibits while the clan is active, `15m–30m` only reduces idle gap between finished batches from up to 60 min down to 15–30 min).
  - Each clan runs for ~1.5–2.5 hours, completes cleanly, and triggers a fresh scan of `HEAD` that immediately promotes any newly oversized file to slot #1.
  - Within a 5-file batch, if file #1 fails, files #2–#5 still proceed (once Bug #1 is fixed), eliminating single-file starvation.
  - **Add lightweight poison-pill demotion (optional Phase 2 in `bugyi-chops`):** Track consecutive failed attempts per `(path, git_blob_sha)` (or check recent failed `toobig-` runs for the same file at unchanged blob SHA) and demote a file that failed 2+ times at the same blob SHA behind fresh files (or cool it down for 24h until its content changes). This eliminates infinite retry burn without ever permanently ignoring a file that keeps growing.

### Adjustment 4 (Threshold & Cost Economics): Re-Evaluate the 700-Line Trigger for `tests/`
- **Critique:** Right now **0 files** exceed CI's 1,000-line limit, **17 files** exceed 850 (WARNING), and **39 of 56 files (70%)** are only in the 700–850 FYI band; **36 of 56 (64%)** are test files. At ~28 min and one `@medium` xhigh session per file, splitting 23 test files sitting at 701–841 lines spends ~11 hours of runner time and substantial provider quota on files 160–300 lines away from failing CI.
- **Adjustment (Explicit Decision for Bryan):**
  - **Option A (Recommended default — minimal policy change):** Keep `limits: ["1000", "850", "700"]` for both `src` and `tests`, relying on **worst-first ordering + `max_files: 5`** so every >1000 violation and >850 warning always jumps ahead of 700–850 FYIs. Once the one-time 56-file backlog clears, steady-state churn is only ~1–3 files/day (as observed Dec 5–14).
  - **Option B (Lower token burn — ~60% fewer splits):** Allow per-tree thresholds in `bugyi_chop_toobig_split` (or set `min_severity: warning` / `floor: 850` for `tests/` while keeping `700` for `src/`), so `tests/` only auto-split above 850 lines while `just toobig` keeps reporting 700-line FYIs.

### Adjustment 5 (Concurrency & Model Speed): Do NOT Parallelize Splits Yet
- **Critique:** It is tempting to add parallel splitting (`concurrency=2` or `3`) to chew through the 56-file backlog faster.
- **Why to reject parallelism for now:**
  1. Historical data (Dec 5–14) proves `concurrency=1` already kept steady-state backlog at 0–7 files; the 61-file backlog was a one-time artifact of the 5-day deadlock, not insufficient throughput.
  2. Parallel splits increase merge-conflict churn (`src/` imports, shared `tests/` fixtures, `symvision` cross-file checks) and consume runner slots during daytime work (`toobig-bf` already waited 6.5 hours behind `%queue(capacity=5)`).
  3. Even at `concurrency=1`, `toobig-bh` split 5 files in 2h22m this morning (~28 min/file); the 17 WARNING files will drain in ~8 hours of idle time once fixed, and the remaining 39 FYIs over the next ~1–2 nights.
  4. If Bryan ever wants a one-time fast drain of the current backlog, an explicit `#split_epic` (already defined in `~/.config/sase/sase.yml`) or temporary `max_files: 10` handles it without adding permanent conflict complexity to `toobig_split`.

---

## 4. Comparison of Implementation Approaches

| Approach | Fixes Deadlock Cascade? | Fixes Code-Swap Freeze? | Fixes Stale 61-File Queue & Order? | Protects Other Typed Chops / Launches? | Complexity & Risk |
|---|---|---|---|---|---|
| **A. Patch `bugyi-chops` only (remove `wait_on` / `max_files=1`)** | Works around it for `toobig_split` only | Works around it for `toobig_split` only | Partial (introduces poison-pill retry loop on persistent failure) | **No** — leaves both P0 bugs live in `sase` | Low code, **high hidden risk** (leaves platform broken + poison-pill loop) |
| **B. Fix `sase` platform bugs only** | **Yes** | **Yes** | **No** — still emits 61 alphabetical files into 28h stale clans | **Yes** | Medium |
| **C. Fix `sase` platform bugs + bounded worst-first `bugyi_chop_toobig_split` (Recommended)** | **Yes** | **Yes** | **Yes** (worst-first + `max_files=5` + optional blob-SHA demotion) | **Yes** | Medium, clean separation across repos |
| **D. Parallelize `toobig_split` (`concurrency=2–3`) + C** | **Yes** | **Yes** | **Yes** | **Yes** | Higher (merge-conflict & `symvision` churn; unnecessary at steady state) |

---

## 5. Recommended Solution & Implementation Plan

### Immediate Operational Unblock (Right Now on `athena`)
Before or independent of code changes, `toobig-bh` (`PID 3451766`, run `20261221T071255_464399`) is currently wedged on the deleted pre-upgrade `sase_core_rs.abi3.so`. Killing PID `3451766` alone will let `run_every` respawn the coordinator on the new schema-40 binary—**however, until Bug #1 is fixed, `unit-8` will immediately deadlock on `%wait:toobig-bh.publication_replay_recovery_apply.0` (which was killed/dismissed)!** Therefore, the clean operational step is either to cancel the `toobig-bh` batch (`cancel_chop_batches_for_clan("toobig-bh", ...)`) and wait until Phase 1 lands, or land Phase 1 first and then cancel/re-scan.

### Phase 1 — SASE Core Typed-Admission & Recovery Fixes (`sase` repo)
1. **Stop re-injecting runtime `%wait` for settled local predecessors (`src/sase/axe/_chop_typed_admission_dispatch.py`):**
   - Do not call `_add_named_wait_to_prompt()` when the predecessor is a local same-plan unit (already settled before admission under `require_settled_waits=True`). Only retain runtime `%wait` if the predecessor is a remote `%dispatch` unit (`dispatch_target is not None`) that resolved at launch rather than settlement—and fix `_after_workspace_line_index()` so any wait directive is placed in the directive header, never spliced after an inline `#gh:` sentence line.
   - Keep/clarify provenance fields in `launch_descriptor_from_metadata` as needed without mutating the dispatched prompt.
   - Update `tests/test_axe_chop_proposal_launch_clan_dispatch_e2e.py` to assert no redundant runtime `%wait` on settled local predecessors, and add an explicit regression test where `unit-1` fails (`outcome="failed"`) and `unit-2` is dismissed (`outcome="dismissed"`) while `unit-3` still dispatches cleanly with no `%wait` directive.
2. **Make `launch_admission_coordinator` code-swap-aware & fail-safe on `newer_schema` (`src/sase/agent/launch_admission_coordinator.py`, `launch_admission.py`, `launch_admission_engine.py`, `launch_producer_settlement.py`):**
   - Call `snapshot_boot_swap_generation()` and `long_lived_swap_guard()` (`src/sase/core/code_swap_epoch.py`) in `launch_admission_coordinator.main()`.
   - When a swap completes (and after `wait_for_code_swap_writer` returns), release `launch_admission/lock` and self-re-exec via `os.execv(sys.executable, ...)` so both AXE chop bundles and standalone LaunchApproval bundles seamlessly load the updated Python + `sase_core_rs` binaries.
   - In `launch_producer_settlement.py:named_agent_settlement()`, detect `IndexLookupUnavailable` with `availability == "newer_schema"` instead of silently returning `None`: log to `coordinator.log` and request an immediate coordinator re-exec (with bounded retry/failure notification if `newer_schema` persists after re-exec).
   - Record `swap_generation` in `started.json` so `recover_typed_batch()` can also recover if a legacy pre-fix coordinator outlives a swap.
3. **Eliminate `<defunct>` zombie accumulation:**
   - Reap exited children non-blockingly (`os.waitpid(-1, os.WNOHANG)`) in `AdmissionEngine.run()`'s poll loop (`sase`).
   - Follow up in `sase-core` (`crates/sase_core_py/src/agent_launch/mod.rs:1079`, plus `sase-core-revision.txt` pin per `decisions:rust-core-required`) to double-fork/detach in `spawn_prepared_detached_process` so no long-lived caller ever accumulates zombies.
4. **Fix recovery backfill `artifacts_timestamp` (`src/sase/axe/_chop_batch_recovery_resume_ordinary_history.py`):**
   - Use `linkage.artifacts_timestamp` directly instead of passing `linkage.started_at` to `convert_timestamp_to_artifacts_format()`, and populate `artifacts_dir` from `record_artifacts_dir(linkage)`.
5. **Add coordinator observability & batch cancellation escape hatch:**
   - Emit structured lifecycle lines to `launch_admission/coordinator.log` (boot, swap re-exec, settlement warnings, unit launch/skip/error, exit).
   - Expose pending typed batches and cancellation in CLI/TUI (e.g., `sase axe batch list` / `sase axe batch cancel`) so an orphaned invisible queue with 0 Agents-tab rows is always inspectable and cancellable.

### Phase 2 — `toobig_split` Queue Redesign (`bbugyi200/bugyi-chops` + `chezmoi`)
1. **Worst-first proposal ordering (`src/bugyi_chops/toobig_split.py`):**
   - Sort `entries` before building proposals (not just inside `_target_rows()`), ordering by `(severity_rank, -line_count, path)` (or `src/` before `tests/` within the same severity tier) so >1000 violations and >850 warnings always run first.
2. **Bounded batches (`vars.max_files`, default `5`):**
   - Slice the sorted targets to `max_files` (while still reporting total oversized file count in the ChopReport and clan summary, e.g., `◆ TOOBIG SPLIT · 5 OF 56 FILES`).
   - In `chezmoi`'s `sase_athena.yml`, optionally tighten `run_every` from `60m` to `15m` or `30m` (still guarded by `inhibit_if: agent_clan: { name_prefix: toobig- }`) so fresh scans start promptly after each 5-file clan finishes.
3. **Poison-pill demotion (optional hardening):**
   - Track recent failed attempts per `(path, git_blob_sha)` (or demote files that failed 2+ times at the same blob SHA to the end of the queue / 24h cooldown) so one unsplittable file never monopolizes slot #1 across consecutive 5-file clans.
4. **Threshold tuning (decision for Bryan):**
   - Keep `700` across both `src` and `tests` initially (worst-first + `max_files: 5` already ensures high-risk files go first), or optionally raise `tests` to `850` if reducing background token spend by ~60% is preferred.

### Verification Criteria
- **Unit/integration tests (`sase`):**
  - Typed AXE chop batch where `unit-1` settles `FAILED` and `unit-2` settles `dismissed` while `WAITING`: verify `unit-2` and `unit-3` dispatch **without** `%wait:` directives and never deadlock.
  - Inline `#gh:...` + macro expansion prompt: verify no directive is ever spliced mid-sentence.
  - `launch_admission_coordinator` swap test: advance `code-swap-last.json` generation while coordinator waits on a unit; verify it waits for any live swap writer, releases `lock`, and invokes re-exec cleanly; verify `newer_schema` triggers re-exec instead of silent infinite `None` polling.
  - Recovery backfill test: verify `backfill_launched_history_descriptors` produces valid 14-digit `artifacts_timestamp` (never `202026-...`) and non-empty `artifacts_dir`.
- **Unit tests (`bugyi-chops`):**
  - Proposals emitted in descending severity / line-count order, bounded by `max_files`, with summary showing `N of M files`.
- **Live validation on `athena`:**
  - Cancel wedged `toobig-bh`, deploy updated `sase` + `bugyi-chops`, observe a fresh 5-file worst-first `toobig-*` clan drain `statistics_pane_rendering.py` (965), `test_task_image_import.py` (964), `test_inventory_scope.py` (939), `test_commit_expectation_acceptance.py` (933), and `test_statistics_view_number_select.py` (928), survive a `sase update` mid-batch via coordinator re-exec, and proceed cleanly across any simulated or real single-member failure.
