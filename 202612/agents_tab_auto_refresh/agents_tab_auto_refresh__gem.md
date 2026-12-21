# Agents-Tab Auto-Refresh Staleness (`^fix-auto-refresh-issue`): Root-Cause Forensics, Critique, and Recommended Architecture

- **Task reference**: `^fix-auto-refresh-issue` in `~/bob/sase.md` (*"Fix issue where I constantly need to refresh (using rr on the 'Agents' tab) in order to see updated nodes! Think hard about the best way to fix this without hurting performance (for the machine or the TUI)!"*)
- **Date**: 2026-12-21
- **Researcher**: `gem` (independent investigation)
- **Governing decisions**: `decisions:rust-core-required`, `decisions:project-labels-never-keys`, `decisions:goal-ledger`
- **Relevant memory / runbooks**: `sase/memory/tui.md`, `sase/memory/tui_perf.md`, `sase/memory/ace.md`, `docs/contribute/perf-runbook.md`

---

## 1. Executive Summary

The reason `rr` is constantly required on the **Agents** tab is **not** a single missing `inotify` event or an overly long refresh interval. Live telemetry from `athena` and a full trace of the refresh pipeline expose **two interlocking failures** that reinforce each other:

1. **Detection and queueing blindness across multiple layers**:
   - Commit `5675607a8b` (*"skip unchanged agent-delta prep and pulse-only loads"*) suppressed both project-level `.ace_refresh_pulse` events and `index`/`pulse`-only surface-token changes whenever `_watcher_active()` returns `True`. Because creating or mutating files inside `artifacts/ace-run/YYYYMM/DD/<ts>/` never changes `project/artifacts`'s mtime, the 10 s token probe became effectively blind to agent lifecycle mutations whenever `inotify` misses, drops, or stops delivering events.
   - `_watcher_active()` (`src/sase/ace/tui/actions/event_refresh/_watcher.py:263-265`) only checks `self._fs_watcher is not None` — never whether the `ace-fs-watcher` thread is actually alive — while `_fs_watcher_core.py:197-200` silently terminates the thread on any `RuntimeError` without logging. Even on non-watcher hosts (macOS), `_probe_agents_token` (`_surface_tokens/_probe.py:182-207`) stats `agent_artifact_index.sqlite` while **omitting `agent_artifact_index.sqlite-wal`**, missing SQLite WAL commits before checkpointing.
   - Even when `inotify` fires, day-shard creation (`ace-run/YYYYMM/DD`) poisons off-tab deltas with `fallback_reason="unknown_watcher_path"`, broad loads wipe concurrently arrived delta dirs in their `finally:` block, `_agents_loading` drops 10 s ticks instead of draining on completion, `.sase` `RUNNING`-claim updates never route to `"agents"`, remote fleet refreshes only run as a side effect of local loads, and `_observe_machine_capacity_drift` already observes exact drifted `artifact_dir`s every 10–30 s and discards them into a log file.
2. **A hidden production performance cliff makes every exact delta take 2.0–3.97 s**:
   - The delta-scaled worker fast path (`try_scoped_worker_boundary` in `src/sase/ace/tui/actions/agents/_loading_delta_scaled.py:283-287`) unconditionally returns `None` whenever `len(dismissed_bundle_snapshot) > 0`.
   - On `athena`, `dismissed_bundle_identities_snapshot()` contains **80,922 identities** (`465 ms` to load; `256 ms` to rebuild lookup sets on every load). That single `if len(dismissed_bundle_snapshot) > 0: return None` guard makes the entire `eed6ddb7af`/`6d57fc60ce` delta-scaled optimization **100% dead code in production**.
   - Every 1–6 row `artifact_delta` falls back to full-corpus preparation (`2.0–3.97 s` in live logs), which holds `_agents_loading = True` across auto-refresh ticks, amplifies GIL contention, and drives the exact CPU/latency spikes that motivated suppressing pulses in the first place.

**Recommended solution**: Do **not** revert `5675607a8b`, shorten broad-refresh timers, or keep piling heuristics onto directory-tree `inotify`. Instead, execute a two-phase fix:

- **Phase 1 (immediate high-leverage wins in `sase`)**: Fix the dead `try_scoped_worker_boundary` guard and pre-index the 80k dismissed-bundle snapshot so exact deltas actually run in `< 100 ms`; fix `_watcher_active()` liveness checks + `IN_CLOEXEC`; add `-wal` stat probing to `_probe_agents_token`; fix delta-queue wiping, day-shard fallback poisoning, and `notification` delta bursts; turn `capacity_drift` into a bounded self-healing exact-delta trigger; and decouple fleet refresh from local-load side effects.
- **Phase 2 (architectural fix in `sase-core` + `sase`, per `decisions:rust-core-required`)**: Add a monotonic `change_seq` cursor + tombstone table to `agent_artifact_index.sqlite` in `sase-core`, exposed via a new `query_agent_artifact_changes_since(since_seq, limit)` Rust FFI binding. Pair it with a **2-stat WAL-aware probe** (`agent_artifact_index.sqlite` + `-wal`) for zero-CPU idle ticks and use Linux `inotify` strictly as an optional sub-second wakeup nudge on `~/.sase/` (plus the single selected agent's `live_reply.md`) rather than watching hundreds of dynamic artifact directories. This delivers sub-second freshness, **zero** extra idle CPU, full Linux + macOS + multi-client parity, and eliminates the entire class of path-watcher races.

---

## 2. Critique of the Task Framing & Justified Requirement Adjustments

### Is fixing this a good idea?

**Yes — decisively.** Pressing `rr` on the Agents tab (`src/sase/ace/tui/actions/refresh_panel.py:48-65`) triggers a full Tier 1 index reload (measured at **`4.19 s`** on `athena`) plus a forced remote fleet refresh (`force=True`). Relying on manual `rr` wastes both user attention and machine CPU while concealing broken background convergence: production logs show nodes staying missing or stale for **60–325+ seconds** even after their markers are written and already indexed in SQLite.

### Critique of naive fixes

Several tempting "quick fixes" would actively make the system worse:

1. **Reverting `5675607a8b` or tightening `refresh_interval` / `sanity_refresh_interval`**: Re-enabling broad Agents reloads on project-level `.ace_refresh_pulse` or lowering the 300 s sanity floor would blow past the `tailnet-1e.6` / `tailnet-1e.7` idle-host CPU diet (`docs/contribute/perf-runbook.md`), because every background pulse would run a 4 s broad load.
2. **Only patching Linux `inotify` edge cases**: Even a bug-free directory-tree `inotify` watcher is structurally fragile here. It is Linux-only (leaving macOS on broken polling), depends on watch budgets (`MAX_LIVE_AGENT_WATCHES=256`, `MAX_INOTIFY_WATCHES=4096`), races against the `45–69 s` gap between directory creation and `agent_meta.json` creation, and cannot cleanly observe SQLite or auxiliary JSON stores.
3. **Fixing freshness detection without fixing `try_scoped_worker_boundary`**: Making exact deltas fire reliably *while* every delta costs `2.0–3.97 s` of worker `prep` would **degrade** both host CPU and TUI interactivity. Freshness and delta-prep speed are two halves of the same requirement.

### Clearly Called-Out Requirement Adjustments

Based on the evidence, five adjustments to the implicit scope of `^fix-auto-refresh-issue` are justified:

| # | Original Implicit Scope | Justified Adjustment | Why It Is Required |
|---|---|---|---|
| **R1** | Fix why auto-refresh misses updates | **Include fixing `try_scoped_worker_boundary` and caching dismissed-bundle indexes** | Without this, every newly-caught delta triggers a 2.0–3.97 s full-corpus prep (4–40× too slow), hurting both machine CPU and TUI responsiveness. |
| **R2** | Fix TUI filesystem watching (`inotify`) | **Move local change detection into a `sase-core` SQLite `change_seq` cursor (`decisions:rust-core-required`), demoting `inotify` to an optional wakeup nudge** | Gives exact O(changed rows) deltas on Linux, macOS, TUI, CLI, and gateway frontends with 2 `stat()` calls when idle and no fragile 233+ watch tree. |
| **R3** | Treat "Agents nodes" as one monolithic refresh surface | **Explicitly cover all non-artifact node channels**: `.sase` `RUNNING` claims, remote fleet rows, `agent_tribes.json`, `dismissed_agents.json`, and finalizer status writes | `rr` refreshes both local and remote fleet rows; auto-refresh currently drops fleet updates on quiet local ticks and ignores `.sase` `RUNNING` claims for `"agents"`. |
| **R4** | Passive drift logging (`capacity_drift`) | **Promote `capacity_drift` into a rate-limited exact-delta self-heal** | The capacity feed already detects missing/extra live `artifact_dir`s within 10–30 s; reconciling those exact dirs costs ~70–100 ms once R1 is fixed and closes any missed-event tail. |
| **R5** | Qualitative "feels fresher" validation | **Adopt measurable freshness + perf SLOs**: zero persistent `capacity_drift` (>15 s), `<150 ms` p95 exact-delta `prep` with 80k+ dismissed bundles, zero SQLite opens on idle ticks, and j/k p95 `<20 ms` | Prevents re-introducing idle CPU regressions from `docs/contribute/perf-runbook.md` or silent fast-path regressions like `try_scoped_worker_boundary`. |

---

## 3. Forensic Evidence from Live Production Telemetry (`athena`)

Read-only inspection of `~/.sase/logs/tui_agent_loads.jsonl` (plus rotated `.1`), `~/.sase/logs/tui_toasts.jsonl`, `~/.sase/logs/tui_startup.jsonl`, `~/.sase/agent_artifact_index.sqlite`, and live agent artifact directories on `athena` (2026-12-18 through 2026-12-21) confirms the exact failure pattern right when Bryan filed `^fix-auto-refresh-issue` at **07:53 EST (`12:53Z`)**.

### 3.1 Persistent Roster Drift Correlates Directly with Manual `rr` Refreshes

Across `.1` and the active log, the TUI recorded **1,522 `capacity_drift` events** (1,259 in `.1`; 263 in current) where the authoritative capacity report disagreed with the TUI's loaded Agents roster. In the active 3-hour session `ba29368d` (PID `2851932`, hot-restarted at `05:11:29 EST` / `10:11:29Z`, `refresh_interval=10s`, `sanity_refresh_interval=300s`), there were **95 drift events across 30 unique artifact directories**:

| Artifact Dir (Project / Run) | Dir Created (EST) | `agent_meta.json` Written (EST) | `indexed_at` in SQLite (EST) | Drifted in TUI (`capacity_drift`) | What Cleared It / Context |
|---|---|---|---|---|---|
| `gh_bbugyi200__dev` / `20261221051826` (`--mon`) | `05:18:26` | `06:01:12` | `06:01:12` | `05:19:26..06:01:53` (**42 consecutive drifts / 42 min**) | Completion + `done.json` |
| `gh_bbugyi200__dev` / `20261221074029` | `07:40:31` | `07:40` | `07:42` | `07:41:44..07:42:44` (60 s, 2×) | Completion notification toast at `07:42:39` |
| `gh_bobs-org__bob-cli` / `20261221074802` | `07:48:25` | `07:49:41` | `08:06:09` (final) | `07:50:04..07:51:15` (71 s, 2×) | **Bryan pressed `rr` (`Refreshed` toast at `07:51:14`)** |
| `gh_bobs-org__bob-cli` / `20261221074805` | `07:51:02` | `07:52:08` | `08:09:51` (final) | `07:52:15..07:53:17` (62 s, 2×) | **Bryan filed `^fix-auto-refresh-issue` at `07:53`** |
| `gh_sase-org__sase` / `20261221075451` | `07:55:04` | `07:55` | — | `07:56:14` (`roster=5.0 < report=6.0`) | **Bryan pressed `rr` (`Refreshed` toast at `07:56:59`)** |
| `gh_sase-org__sase` / `20261221075454` | `07:57:25` | `07:58:18` | `08:00:22` | `07:58:17..08:00:19` (**122 s, 3×**) | `Started 8 agent(s)` (`08:00:18`) + `tier1_index_revalidate` (`08:00:36`) |
| `gh_sase-org__sase` / `20261221080806` | `08:08:43` | `08:09:52` | **`08:09:52`** | `08:10:16..08:15:41` (**325+ s, 6× — past the 300 s sanity window!**) | Still missing from TUI roster 5m 49s after being indexed in SQLite! |

The `20261221080806` trace is decisive proof: its `workflow_state.json` (`08:09:48`), `.ace_refresh_pulse` (`08:09:52.585`), `agent_meta.json` (`08:09:52.765`), and SQLite `agent_artifacts` row (`indexed_at = 2026-12-21 13:09:52`, `status='running'`, `hidden=0`, `has_done_marker=0`) were all live at `08:09:52 EST`, yet the running TUI failed to load it for over **5 minutes and 49 seconds**.

### 3.2 Complete Disappearance of `source="watcher"` Loads

Grouping `tui_agent_load_slow` events by `app_instance_id` reveals that `watcher`-driven delta loads vanished completely across the last three consecutive sessions:

- **Dec 18 17:51Z – Dec 20 21:17Z**: `watcher` accounted for **106 slow loads** (e.g., `859fb8fb`: 22, `a0ec2660`: 11, `986fef33`: 10, `40a1b4ac`: 9, `001e496a`: 8).
- **Last `watcher` slow load ever recorded**: `2026-12-20T21:17:56Z` (`app=2116b832`).
- **Last 3 sessions (`dd66cfeb` 1.5 h, `fdb0c256` 11.2 h, `ba29368d` 3.0 h = 15.7+ hours)**: **`watcher = 0`**, even though every non-skipped `artifact_delta` in those sessions took `2.0–3.97 s` in `prep` (guaranteed to exceed the `2.0 s` slow-load threshold if it ran).
- Meanwhile, `notification` (`47` slow loads in current log, `1,024` in `.1`) fired tight bursts of 3–4 reloads in 14 seconds with `agents=23` and `prep=2.0–3.97 s` each (e.g. `12:47:39`, `12:47:43`, `12:47:47`, `12:47:53`), and `tier1_index_revalidate` (`3.5–6.2 s` disk + `1.1–5.1 s` prep) became the primary fallback that accidentally rescued stale rosters.

### 3.3 Live Read-Only Microbenchmarks on `athena`

Measured directly against `~/.sase/agent_artifact_index.sqlite` (`443.5 MB` main DB, active `4.75 MB` `-wal`, `28,726` artifact rows, `107,246` `dismissed_agents` rows, `80,922` `dismissed_bundle_identities_snapshot()` entries) using the installed `sase` Python 3.14.7 + `sase_core_rs` environment:

| Operation | Measured Latency | Notes |
|---|---:|---|
| Tier 1 cached broad load (`load_agents_from_disk_with_state`, `n=388`) | **4,189.0 ms** | What `rr` and broad `auto_refresh` pay |
| Exact 1-dir delta disk scan (`load_agent_artifact_delta_from_disk_with_state`, `20261221080806`, `n=6`) | **68.7 ms** | **61× faster** than Tier 1 cached |
| `dismissed_bundle_identities_snapshot()` (cold, `80,922` tuples) | **465.4 ms** | Called on delta/full loads |
| Pure-Python set rebuild over `80,922` bundle tuples (`compute_apply_loaded_agents`) | **256.2 ms** | Rebuilt **twice** per fallback delta load! |
| `prepare_loaded_agents_worker_boundary` on 1-dir delta **with** 80k `bundle_sn` (prod today) | **432.2 ms** (warm solo) / **2,000–3,970 ms** (live TUI) | `try_scoped_worker_boundary` bails out -> full-corpus fallback |
| `prepare_loaded_agents_worker_boundary` on 1-dir delta **without** 80k bailout | **100.3 ms** | **4.3× faster** immediately (even before optimizing slot/display steps) |
| SQLite indexed PK point lookup (`meta` cursor check) | **0.062 ms** | 62 microseconds; zero-cost cursor check when WAL/DB stat changes |
| SQLite unindexed scan of `indexed_at` (28.7k rows) | **126.5 ms** | Proves why `change_seq` MUST have a B-tree index |

---

## 4. Complete Root-Cause Taxonomy (11 Interlocking Defects)

### A. Detection Blindness

1. **RC1 — Silent `ace-fs-watcher` thread death + lying `_watcher_active()` + missing `IN_CLOEXEC`**:
   - `src/sase/ace/tui/util/_fs_watcher_core.py:197-200` catches `RuntimeError` around `self._schedule_callback(dispatch)` and silently calls `self._stop_event.set()` with **no log message**. Because Textual's `call_from_thread` re-raises exceptions raised inside `_on_artifact_change` (including any transient `RuntimeError` during mount/query/hot-reload), a single `RuntimeError` permanently kills the watcher thread.
   - `src/sase/ace/tui/actions/event_refresh/_watcher.py:263-265` defines `_watcher_active()` as `return getattr(self, "_fs_watcher", None) is not None` — never checking `thread.is_alive()` or `not stop_event.is_set()`. Once the thread dies, `_watcher_active()` stays `True` forever, **permanently suppressing the non-watcher token fallback**.
   - Additionally, `src/sase/ace/tui/util/_fs_watcher_runner.py:61-62` calls `libc.inotify_init1(0x800)` (`IN_NONBLOCK` only) without `IN_CLOEXEC` (`0x80000`), bypassing Python's PEP 446 close-on-exec guarantee against `max_user_instances = 128`.

2. **RC2 — Commit `5675607a8b` cut off pulse and index-drift signals without an exact-dir substitute**:
   - Over a dozen lifecycle writers (`gate_turn/{handoff_launch,settlement,_settlement_publish,transaction}`, `monitor/settlement`, `plan_propose_handler`, `runner_artifacts`, `run_agent_exec_markers`, `run_agent_wait_markers`, `notification_gates/decision`, `sase_chop_sidecar_auto_sync`, `epic_launch_handoff_monitor`) call `touch_turn_refresh_pulse(project_name)` writing `<project>/artifacts/.ace_refresh_pulse`.
   - `_watcher.py:226-231` explicitly ignores project-level `.ace_refresh_pulse`, and `_surface_tokens/_compare.py:118-119` (`agents_token_reload_kind`) returns `"skip"` whenever changed token kinds are `<= {"index", "pulse"}` and `watcher_active=True`.
   - Yet `_probe_agents_token` (`_surface_tokens/_probe.py:182-207`) only stats `projects_root`, `agent_index_path` (`kind="index"`), each `project/artifacts` (`kind="artifacts"`), and `project/artifacts/.ace_refresh_pulse` (`kind="pulse"`). Writes 3–4 directories below `project/artifacts` (`ace-run/YYYYMM/DD/<ts>/`) **never** change `project/artifacts`'s mtime. Thus when `watcher_active=True`, the token probe cannot detect *any* agent creation or marker update.

3. **RC3 — `_probe_agents_token` omits `agent_artifact_index.sqlite-wal` (breaks macOS and non-watcher fallback)**:
   - `sase-core/crates/sase_core/src/agent_scan/index/storage.rs:46` opens `agent_artifact_index.sqlite` in `PRAGMA journal_mode = WAL` with a 64 MiB `journal_size_limit`.
   - Unlike `probe_tool_runs_token` (which stats both `runs.sqlite` and `runs.sqlite-wal`), `_probe_agents_token` (`_surface_tokens/_probe.py:188-189`) stats **only** `agent_artifact_index.sqlite`. During normal WAL writes prior to a checkpoint, the main `.sqlite` file's `mtime`/`size` does not change (confirmed live on `athena`: `-wal` grew to `4.75 MB` and was newer than `.sqlite`). Even with `watcher_active=False` (macOS or dead watcher), the token probe misses uncommitted WAL updates!

4. **RC4 — Day-shard directory creation poisons off-tab watcher deltas**:
   - When a project's first agent of a new day creates `artifacts/ace-run/YYYYMM/DD`, `artifact_watch_path_is_relevant` and `artifact_path_affects_agents` return `True`, while both `artifact_dir_from_known_marker_path` and `artifact_dir_from_directory_path` return `None` (`_artifact_paths.py:165-178`).
   - `_agent_artifact_delta_dirs_for_paths` (`_artifact_delta.py:72-86`) therefore sets `_dirty_agent_artifact_fallback_reason = "unknown_watcher_path"`.
   - In `_auto_refresh_surface_agents.py:37-40`, `agent_delta_ready` requires `fallback_reason is None`. While off the Agents tab, that single day-shard creation **blocks all subsequent exact watcher deltas** until tab switch or the 300 s sanity pass.

### B. Queueing, Scheduling, and Race Defects

5. **RC5 — Delta-queue wiping, 10 s watcher latency, and `_agents_loading` tick starvation**:
   - `_watcher.py:173-175` intentionally does **not** schedule an Agents delta refresh on inotify arrival (unlike Patches and Notifications); it only sets `_dirty_agents = True` and waits up to `refresh_interval` (`10 s`) plus `AGENTS_LOAD_MIN_INTERVAL_SECONDS = 5.0`.
   - `_auto_refresh_surface_agents.py:131-135`: if `self._agents_loading` is `True` when the 10 s tick fires (very frequent while 2–4 s notification/inflight deltas run), the tick returns `False` and waits **another 10 s** rather than draining when the load finishes. Similarly, `_auto_refresh.py:45` returns early whenever `_prompt_input_active()` is `True`.
   - `_auto_refresh_surface_agents.py:246`: the `finally:` block of a broad auto-refresh load calls `self._clear_agent_artifact_delta_state()`, **unconditionally discarding** any `_dirty_agent_artifact_dirs` enqueued by inotify while that 4–8 s load was in flight!

6. **RC6 — `try_scoped_worker_boundary` is dead code in production (the 2–4 s delta prep cliff)**:
   - `src/sase/ace/tui/actions/agents/_loading_delta_scaled.py:283-287`:
     ```python
     if dismissed_bundle_snapshot:
         if len(dismissed_bundle_snapshot) > 0:
             return None
     ```
   - Because `dismissed_bundle_identities_snapshot()` is persistently non-empty (`80,922` entries on `athena`), every single `artifact_delta` falls back to `prepare_loaded_agents_worker_boundary` -> `compute_apply_loaded_agents`, which rebuilds `effective_dismissed`, `dismissed_suffixes`, and `dismissed_cl_suffixes` over 80k tuples twice (`256 ms+`), detaches the full roster, runs `refresh_runner_slot_context` twice (`_loading_compute.py:362-375`), updates the full content-search index (`_loading_disk_delta.py:217-219`), and runs full finalize (`2.0–3.97 s` total `prep`).
   - Compounding this, notification arrivals in `_notification_polling.py` + `_notification_delta_dirs.py` repeatedly expand session chains into `agents=23` delta loads (`3–4` loads in `14 s`), saturating `_agents_loading` and blocking auto-refresh ticks.

7. **RC7 — `capacity_drift` already knows exact missing dirs and throws them away**:
   - `_auto_refresh_capacity.py:383-444` (`_observe_machine_capacity_drift`) polls `runner_slots.token` every 10–30 s on an independent timer, computes `differing_dirs = tuple(sorted(roster_dirs ^ report_dirs))`, and after 2 consecutive observations writes `differing_artifact_dirs` to `tui_agent_loads.jsonl` — without ever scheduling an exact delta reconcile for those dirs!

### C. Unwatched / Unmapped Node State Channels

8. **RC8 — `.sase` `RUNNING` claims never route to `"agents"`**:
   - `_startup_watchers.py:54-56` explicitly installs a watch on `project_dir` with the comment *"watching the dir picks up RUNNING-field updates"*, yet `_watcher.py:233-235` maps `.sase`/`.gp` files solely to `{"artifacts", "axe"}` — never `"agents"`. Exact deltas also skip `RUNNING`-field scans (`_agent_loader_tiered.py:169`).

9. **RC9 — `_poll_inflight_agent_transitions` blind spots**:
   - `_loading_refresh_polling.py:30-37` only polls agents **already present** in `_agents_with_children` (so it can never discover newly launched agents or follow-up `--gate`/`--mon` turns) and only stats 5 markers (`agent_meta.json`, `done.json`, `waiting.json`, `retry_state.json`, `pending_question.json`), omitting `workflow_state.json`, `running.json`, `plan_path.json`, `prompt_step_*.json`, `.ace_refresh_pulse`, and finalizer updates (`finalizers/status_summary.py:486-487` writes `agent_meta.json` + `<artifact_dir>/.ace_refresh_pulse`, which requires an active dir watch).

10. **RC10 — Remote fleet decoupling and unwatched auxiliary stores**:
    - `rr` calls `_schedule_agents_fleet_refresh(source="manual", force=True)` (`refresh_panel.py:61-65`). Auto-refresh only schedules fleet refresh indirectly inside `_apply_loaded_agents_prepared` (`_loading_apply.py:650-652`) — meaning **whenever local auto-refresh skips an idle tick, remote fleet nodes on the Agents tab are never refreshed** (only the separate attention-inbox cache/network poll runs).
    - Non-artifact metadata stores that mutate Agents-tab nodes (`agent_tribes.json`, `dismissed_agents.json`, `agent_clans/`, `agent_hijacks/`, `escalation_incidents/`) are neither watched for `"agents"` nor included in `_probe_agents_token`.

11. **RC11 — Multi-agent serial launch window & birth-before-markers race**:
    - Multi-agent launches (`sase run` spawning 8 agents serially across ~5 minutes) only emit `_handle_launch_results_delta` when the entire batch finishes (`Started 8 agent(s)`). Meanwhile, each directory is created `45–69 s` before `workflow_state.json` and `agent_meta.json` exist (`20261221075454`: dir `07:57:25` -> markers `07:58:13–18`; `20261221080806`: dir `08:08:43` -> markers `08:09:48–52`). An early scan on directory creation sees 0 records (`repair_recommended=True`) before markers land, and if the later marker write is missed, the agent remains invisible until batch end or the 300 s revalidate sweep.

---

## 5. Today vs. Proposed Refresh Architecture

**Reader question**: Why do Agents-tab nodes go stale today, and how does the proposed index-cursor architecture close every freshness gap without hurting idle CPU?

**Caption**: Replacing fragmented directory-tree watching and suppressed pulses with a Rust-owned SQLite `change_seq` cursor, WAL-aware 2-stat probing, and a fixed O(delta) prep pipeline catches every local mutation on Linux and macOS in under 100 ms while preserving zero-query idle ticks. *(Rendered with `@mermaid-js/mermaid-cli@12.0.0`; measured `761.73 × 727 px`, `85.7%` PDF fit.)*

```mermaid
---
title: "Why Agents nodes go stale vs. index-cursor refresh"
accTitle: "Agents tab auto-refresh today versus proposed index-cursor architecture"
accDescr: "Compares today's broken inotify and suppressed token-probe pipeline against the proposed Rust SQLite change cursor and fixed scoped delta preparation."
config:
  layout: dagre
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TB
  subgraph PROPOSED["Proposed: index cursor"]
    direction TB
    P_W["`**Writers & runners**<br/>Upsert + change_seq`"]
    P_DB["`**SQLite cursor + WAL**<br/>Monotonic seq (sase-core)`"]
    P_PR["`**WAL stat + inotify nudge**<br/>Query change_seq > last`"]
    P_D["`**Fixed scoped delta**<br/>O(delta) apply (<100 ms)`"]
    P_UI["`**Fresh Agents nodes**<br/>Low idle CPU; Linux + macOS`"]
    P_W ==>|"atomic write"| P_DB
    P_DB -.->|"2 stats / nudge"| P_PR
    P_PR -.->|"changed rows"| P_D
    P_D -.->|"reconcile"| P_UI
  end

  subgraph TODAY["Today: fragmented watchers"]
    direction TB
    T_W["`**Writers & runners**<br/>Markers, pulses, WAL`"]
    T_I["`**Inotify watcher**<br/>Silent death; drops`"]
    T_P["`**Token probe**<br/>Skips pulse & WAL`"]
    T_D["`**Delta prep (2–4 s)**<br/>Scoped path dead`"]
    T_S["`**Stale nodes**<br/>Wait for rr / 300 s`"]
    T_W -->|"shard gaps"| T_I
    T_W -->|"suppressed"| T_P
    T_I -->|"wiped/slow"| T_D
    T_P -->|"blind"| T_S
    T_D -->|"blocks ticks"| T_S
  end

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3

  class T_W,P_W focus
  class T_I,T_P,T_D,T_S risk
  class P_DB,P_PR,P_D,P_UI outcome
  class P_DB proposed
  class P_PR proposed
  class P_D proposed
  class P_UI proposed

  style TODAY fill:none,stroke:#C0392B
  style PROPOSED fill:none,stroke:#2E7D4F
```

---

## 6. Evaluation of Implementation Options

| Dimension | Option A: Patch Existing `inotify` + Token Probe Only | Option B: `sase-core` SQLite `change_seq` Cursor + WAL Probe + Fixed Scoped Delta **(Recommended)** | Option C: Push Event Bus via `sase service` IPC |
|---|---|---|---|
| **Correctness / Completeness** | Medium — closes known bugs, but dynamic tree watching still has shard/cap/birth-before-marker edge cases | **High** — single transactional log of every upserted/deleted/dismissed row + capacity-drift self-heal | High when daemon is up; degrades whenever `sase service` is stopped or restarting |
| **Idle-Host CPU** | Good (keeps `5675607a8b` suppression) | **Best** — 2 `stat()` calls per tick (`sqlite` + `-wal`) when idle; 0 SQLite queries, 0 directory walks | Low idle CPU (blocked socket read), but requires persistent daemon + per-writer IPC connects |
| **Active TUI Latency & j/k p95** | Poor unless `try_scoped_worker_boundary` is also fixed; still up to 10 s tick wait unless watcher schedules directly | **Best** — sub-second nudge on Linux (`inotify` on `~/.sase/`), ~0.06–0.5 ms cursor query, `<100 ms` scoped delta prep off-thread, `_nav_gate` preserved | Lowest theoretical latency (~1–10 ms), but still needs Option B's delta-prep fix |
| **macOS & Non-TUI Parity** | Poor — `inotify` is Linux-only; macOS still relies on broad loads | **Full parity** — Linux, macOS, TUI, CLI, and gateway/web read the exact same `sase-core` cursor | Requires cross-platform daemon/socket transport + replay buffer |
| **`sase-core` Boundary (`decisions:rust-core-required`)** | Poor — keeps complex change-detection logic in Python TUI | **Ideal** — backend change-feed belongs in `sase_core`; TUI stays a thin subscriber | Moderate — adds IPC protocol surface to `sase service` |
| **Complexity / Risk** | Low (1–2 days), high ongoing maintenance burden | **Moderate (phased: Phase 1 immediate, Phase 2 clean Rust schema v40 + FFI)**; dramatically *reduces* TUI watcher complexity | High (daemon protocol, reconnect/replay, writer migration) |

**Why Option B beats Option C right now**: Any reliable push bus (Option C) still needs a durable, replayable sequence cursor to survive TUI restarts, reconnects, and offline writers. Building Option B's `change_seq` cursor in `sase-core` solves the full problem today *with zero daemon dependency* and also serves as the exact replay foundation if push IPC is ever added later.

---

## 7. Recommended Solution (Concrete Phased Blueprint)

### Phase 1: Immediate High-Leverage Fixes (`sase` repo — ships independently, zero schema bump)

Deliver these first so freshness improves dramatically and exact deltas stop stalling the TUI before the Rust schema bump lands:

1. **Fix `try_scoped_worker_boundary` & pre-index `dismissed_bundle_snapshot` (fixes RC6)**:
   - In `src/sase/ace/tui/actions/agents/_loading_delta_scaled.py:283-287`, remove the blanket `if len(dismissed_bundle_snapshot) > 0: return None` bailout.
   - Instead, maintain a cached immutable `DismissedLookupIndex(identities, suffixes, cl_suffixes)` keyed by the `dismissed_bundle_identities_snapshot()` version/object identity (eliminating the `256 ms` per-load set rebuild in `compute_apply_loaded_agents` too!).
   - In `try_scoped_worker_boundary`, check only whether any of the `<= 16` incoming rows match `DismissedLookupIndex` (O(delta) = ~16 hash lookups, `< 0.05 ms`!). Only bail to full pipeline if an incoming row is actually newly dismissed/recovered.
   - Also skip redundant `_prepare_agent_content_search_index_async` full-roster rebuilds on scalar deltas — update only the changed rows' entries in the content search index.
   - **Expected impact**: Exact-delta `prep` drops from **`2.0–3.97 s`** to **`< 100 ms`**, eliminating `_agents_loading` starvation and saving huge worker CPU.

2. **Fix `_watcher_active()` liveness, silent death, and `IN_CLOEXEC` (fixes RC1)**:
   - Add `ArtifactWatcher.is_alive() -> bool` checking `self._thread is not None and self._thread.is_alive() and not self._stop_event.is_set() and self._fd >= 0`.
   - Update `_watcher.py:263-265` (`_watcher_active`) to check `watcher is not None and watcher.is_alive()`.
   - In `_fs_watcher_core.py:197-200`, log `RuntimeError` with `log.warning(..., exc_info=True)` before setting `_stop_event` (and distinguish "app is shutting down" from a bug inside `_on_artifact_change` so a transient UI callback error does not permanently kill the watcher thread!).
   - Pass `IN_NONBLOCK | IN_CLOEXEC` (`0x800 | 0x80000`) to `libc.inotify_init1` in `_fs_watcher_runner.py:61-62`.

3. **Fix `_probe_agents_token` to stat SQLite `-wal` and auxiliary stores (fixes RC3, partial RC10)**:
   - In `_surface_tokens/_probe.py:182-207`, stat `Path(f"{agent_index_path}-wal")` alongside `agent_index_path` (matching `probe_tool_runs_token` for `runs.sqlite-wal`).
   - Add lightweight `stat()` parts for `agent_tribes.json` and `dismissed_agents.json` (2 extra stats per 10 s tick).

4. **Fix watcher delta-queue drops, day-shard poisoning, and 10 s latency (fixes RC4, RC5)**:
   - **Day-shard create (`RC4`)**: In `_artifact_paths.py` / `_artifact_delta.py`, when `relative_parts` is `("ace-run", YYYYMM)` or `("ace-run", YYYYMM, DD)`, `_add_watch_tree` already installs watches on the new shard — do **not** emit `fallback_reason = "unknown_watcher_path"` for pure shard-container directories.
   - **Do not wipe concurrent arrivals (`RC5`)**: Before launching a broad load in `_auto_refresh_surface_agents.py:216-246`, snapshot `consumed_dirs = set(self._dirty_agent_artifact_dirs)` and in `finally:` remove only `consumed_dirs`, preserving any new dirs that arrived during the load and re-arming `_dirty_agents = bool(self._dirty_agent_artifact_dirs)`.
   - **Prompt watcher-delta dispatch (`RC5`)**: Once `try_scoped_worker_boundary` runs in `< 100 ms`, allow bounded exact watcher deltas (`len(queued) <= 16`, `fallback_reason is None`, on Agents tab or completion-relevant) to schedule through a short coalesced timer (e.g., `0.5–1.0 s`, honoring `_nav_gate` and `_prompt_input_active`) instead of waiting up to `10 s` for `_on_auto_refresh`! And when `_agents_loading` finishes, drain any pending queued delta dirs immediately instead of waiting another 10 s tick.

5. **Turn `capacity_drift` into a bounded exact-delta self-heal (fixes RC7, RC11)**:
   - In `_auto_refresh_capacity.py:383-444`, when `differing_dirs` is non-empty (after 1–2 observations, with per-signature cooldown e.g. `15 s` and bounded by `<= AGENT_ARTIFACT_DELTA_QUEUE_LIMIT`), schedule `_schedule_agent_artifact_delta_refresh(list(map(Path, differing_dirs)), source="capacity_drift_reconcile")`!
   - This immediately heals multi-agent serial launches, missed `IN_CREATE`s, and birth-before-markers races within 10–30 s — at ~70–100 ms cost — without ever running a broad Tier 1 scan.

6. **Close `.sase` `RUNNING` claims, notification burst amplification, and fleet refresh decoupling (fixes RC8, RC10)**:
   - **`.sase` `RUNNING` claims**: On `.sase` watcher change, do a cheap single-file `RUNNING:` block hash/extract off-thread (already fast via `sase-core`); only dirty `"agents"` when the `RUNNING` entries actually changed (preventing Patch-edit churn from refreshing Agents).
   - **Notification bursts**: In `_notification_delta_dirs.py`, target only the newly arrived notification's own `artifacts_dir` (and direct parent if session-linked) and deduplicate identical in-flight delta dirs instead of re-scanning 23 unchanged session rows 3–4× in 14 seconds.
   - **Fleet decoupling**: On the Agents tab when federation is enabled, run a dedicated, lightly-throttled fleet refresh check (e.g., every 30 s or when `fleet_attention_inventory` reports a change) rather than coupling `_schedule_agents_fleet_refresh` solely to local `_apply_loaded_agents_prepared`.

### Phase 2: Architectural Fix — Rust `change_seq` Cursor in `sase-core` (`decisions:rust-core-required`)

Once Phase 1 stabilizes production, replace heuristic directory-tree watching with the authoritative index change feed in `sase-core` (moving `sase-core-revision.txt` past the landing commit per `docs/rust_backend.md`):

1. **Schema v40 in `sase-core/crates/sase_core/src/agent_scan/index/storage.rs`**:
   - Add column `change_seq INTEGER NOT NULL DEFAULT 0` to `agent_artifacts` with B-tree index `idx_agent_artifacts_change_seq ON agent_artifacts(change_seq)`.
   - Add table `agent_artifact_tombstones(artifact_dir TEXT PRIMARY KEY, change_seq INTEGER NOT NULL)` + `idx_agent_artifact_tombstones_seq`.
   - Maintain a monotonic integer in `meta(key='change_seq')` (plus `meta(key='dismissed_change_seq')`), atomically incremented in the same transaction on every `upsert_agent_artifact_index_row`, `delete_agent_artifact_index_row`, `dismissed_agents` write, and full rebuild. Lazily prune tombstones older than the last 10,000 seqs (returning `overflow=true` if a caller's `since_seq` predates the tombstone floor or DB epoch).
   - Add `meta(key='index_epoch')` (random UUID generated on DB creation/schema migration) so a deleted/rebuilt index forces a clean cursor reset.

2. **New Rust query & Python FFI binding**:
   - `query_agent_artifact_changes_since(index_path, projects_root, since_epoch, since_seq, limit) -> AgentArtifactChangesWire`:
     - Opens read-only connection, checks `(index_epoch, change_seq)` in `meta` (~`0.06 ms`).
     - If `since_epoch != index_epoch` or `current_seq - since_seq > limit` or `since_seq < min_tombstone_seq`: returns `overflow: true` (caller does one normal Tier 1 load and records the new `(epoch, current_seq)`).
     - If `current_seq == since_seq`: returns empty delta immediately.
     - Otherwise returns the exact `Vec<AgentArtifactRecordWire>` (`WHERE change_seq > since_seq`) + `deleted_dirs` from `agent_artifact_tombstones` + `dismissed_changed` flag — **zero directory re-scans needed** because `record_json` is already materialized in SQLite!

3. **Writer completeness audit (close every local bypass)**:
   - Audit every agent lifecycle mutation to confirm it calls `update_agent_artifact_index_for_marker_mutation(artifact_dir)` (already called by ~20+ writers: `agent_meta.py`, `run_agent_runner.py`, `runner_lifecycle_phase.py`, `gate_turn/*`, `monitor/reconcile.py`, `plan_approval_actions.py`, `commit_tracking.py`, `running.py`, etc.).
   - Add missing index upserts for: (a) initial `STARTING` artifact dir registration when `sase run` creates the directory (closing the 45–69 s pre-`agent_meta.json` visibility gap), (b) `finalizers/status_summary.py:_write` (`update_meta_field` -> ensure index upsert runs), and (c) external `dismissed_agents` writes so `dismissed_change_seq` advances atomically.

4. **Drastically simplify the TUI watcher & refresh loop**:
   - **Startup / full Tier 1 load** records `(self._agent_index_epoch, self._agent_index_change_seq)`.
   - **Idle tick (`_probe_agents_token`)**: stats `agent_artifact_index.sqlite` and `agent_artifact_index.sqlite-wal` (2 `stat()` syscalls). If unchanged -> **skip completely** (0 SQLite queries, 0 CPU).
   - **Linux fast-path nudge**: Watch `~/.sase/` (catching `agent_artifact_index.sqlite-wal`, `runner_slots.token`, `agent_tribes.json`, `dismissed_agents.json`) plus `~/.sase/notifications/` and only the **single currently-selected live agent's directory** for `live_reply.md` streaming. That drops TUI `inotify` watches from **233+ dynamic directory watches** down to **< 10 static watches**, eliminating watch caps, shard rollover bugs, `rearm_live_agent_watch_coverage`, and `unknown_watcher_path` poisoning!
   - **On WAL/DB change (from inotify nudge or 10 s stat probe on macOS/Linux)**: Run `query_agent_artifact_changes_since(epoch, seq)` off-thread -> feed the exact changed/deleted rows directly into the fixed `try_scoped_worker_boundary` delta pipeline -> advance `(epoch, seq)` on apply!
   - **Retain lightweight safety nets**: `capacity_drift` self-heal (Phase 1.5) and a relaxed `tier1_index_revalidate` (300–600 s) catch any rogue third-party file edits that bypass `sase` writers, while `_poll_inflight_agent_transitions` can be simplified or retired once cursor latency is proven `< 1 s`.

---

## 8. Verification & Performance Benchmark Plan

Before marking `^fix-auto-refresh-issue` done, validate both correctness and performance against the `tui_perf.md` and `docs/contribute/perf-runbook.md` guardrails:

1. **Automated unit & integration tests**:
   - `sase-core`: Rust unit tests for `change_seq` monotonicity across upsert, delete, tombstone pruning, `index_epoch` rebuild reset, and `overflow` boundary.
   - `sase`:
     - `try_scoped_worker_boundary` test with a 10,000+ entry `dismissed_bundle_snapshot` proving it **takes the scoped fast path** (does not return `None`) and still filters genuinely dismissed incoming rows accurately.
     - `_probe_agents_token` test writing to a WAL-mode SQLite database without checkpointing, proving `-wal` mtime/size triggers drift.
     - `ArtifactWatcher` test verifying `_watcher_active()` turns `False` if the worker thread exits and `inotify_init1` sets `FD_CLOEXEC`.
     - Day-shard creation test (`ace-run/202612/22`) proving off-tab watcher deltas are not poisoned by `unknown_watcher_path`.
     - Broad-load overlap test proving delta dirs arriving during an in-flight broad load survive its `finally:` block.
     - `capacity_drift` test proving differing dirs schedule a rate-limited exact delta reconcile.
2. **Live production / trace verification (`SASE_TUI_TRACE=1` + `tui_agent_loads.jsonl`)**:
   - **Freshness SLO**: Launch an 8-agent swarm and follow-up gate/monitor turns while staying on Agents tab (and while off-tab); verify new and updated nodes appear within **`<= 2 s`** on Linux (and `<= refresh_interval` on macOS) with **zero** manual `rr` presses and **zero** persistent (`>= 2` consecutive) `capacity_drift` events.
   - **Active delta performance SLO**: Confirm exact-delta `prep` in `tui_agent_loads.jsonl` drops from `2.0–3.97 s` to **`< 150 ms` p95** (disappearing from `tui_agent_load_slow`) and `j/k` navigation p95 remains `< 20 ms`.
   - **Idle-host CPU diet SLO (`docs/contribute/perf-runbook.md`)**: Run a 30-minute idle `SASE_TUI_TRACE=1` capture; verify **0** SQLite cursor queries and **0** Agents loads on idle ticks (only the 2-file `stat()` probe), keeping idle CPU equal to or lower than post-`5675607a8b` baseline.
