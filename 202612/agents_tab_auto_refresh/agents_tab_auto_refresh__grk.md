# Agents tab nodes stay stale until `rr`

**Question.** What is the best way to make Agents-tab nodes update on their own, without the cost of the manual refresh Bryan already runs with `rr`?

**Task.** Bob task `^fix-auto-refresh-issue` in `~/bob/sase.md` (created 2026-12-21): fix the need to refresh with `rr` on the Agents tab to see updated nodes, and do it without hurting machine or TUI performance.

**Short answer.** The task is a good idea. The product already promises that a quiet TUI does not go stale. The failure is a coverage hole, so the fix is a bounded live-node probe that feeds the existing exact-delta scheduler. Running today's `rr` action on a timer is the wrong design.

Governing decisions: `decisions:rust-core-required` (this stays in the TUI), `decisions:check-full-is-explicit` (verify with focused tests).

## What `rr` actually does

On the Agents tab, `r` opens the Refresh panel. A second `r` chooses **This tab**.

- `ace.keymaps.app.agents_refresh` is `r` (`src/sase/default_config.yml`, the Agents sub-tab block). The panel binds `r` to `choose_this_tab` (`src/sase/ace/tui/modals/refresh_panel_modal.py`).
- That choice calls `_schedule_agents_async_refresh(source="manual", full_history=False)` (`src/sase/ace/tui/actions/refresh_panel.py`, `_refresh_current_tab_surfaces`). It is the visible-inbox Tier-1 load. Full history is the separate `f` choice.
- The same key also forces a fleet refresh (`force=True`). Local node staleness and remote fleet staleness are different feeds.

So `rr` is an explicit inbox reload. It works because it reads current markers and workspace claims. It is expensive enough that the auto-refresh path was built to avoid doing it on a cadence.

## How auto-refresh is supposed to work

The default tick is 10 seconds (`docs/reference/tui/global-controls.md`, Auto-Refresh). With the inotify watcher up, a tick reloads a surface only when a dirty flag or a consumed token says so. A 300-second sanity interval (`FULL_SANITY_REFRESH_SECONDS` in `src/sase/ace/tui/actions/event_refresh/_constants.py`) is the missed-event backstop. The same file floors broad agent loads at 5 seconds (`AGENTS_LOAD_MIN_INTERVAL_SECONDS`).

The documented contract is that a quiet TUI does about zero work between real changes and still does not go stale (`docs/reference/tui/global-controls.md`). TUI performance memory says the same thing in operational form:

- Route refreshes through the cached-then-delta path. Do not add a new refresh path (`sase/memory/tui_perf.md`, rule 5).
- Ticks revalidate. Recomputes stay on a longer cadence (rule 10).
- With `ace_refresh_tokens` on, a quiet tick reloads no surfaces (rule 14).

The Agents token is stat-only. It records project membership, each project's `artifacts/` directory, that directory's `.ace_refresh_pulse`, and the agent artifact index (`_probe_agents_token` in `src/sase/ace/tui/actions/event_refresh/_surface_tokens/_probe.py`). It does not stat per-run marker files.

When the watcher is active, an index-only or pulse-only token change is `skip`, not `load` (`agents_token_reload_kind` in `_surface_tokens/_compare.py`). The comment states the assumption: agent-dir pulses and markers are already queued as exact deltas. Tests lock that in (`test_agents_index_and_pulse_skip_with_watcher` in `tests/ace/tui/test_event_handlers_auto_refresh_debounce_tokens.py`). A real watcher dirty flag still loads (`test_watcher_dirty_agents_still_loads_when_index_also_drifted`).

Exact deltas are the cheap path. `load_artifact_delta_agents` reads only the named artifact directories (`src/sase/ace/tui/models/_agent_loader_tiered.py`). Scalar status updates can stay on the affected-closure apply (`src/sase/ace/tui/actions/agents/_loading_delta_scaled.py`). Membership changes fall back to the existing full apply. That fallback is already the contract.

## Why updated nodes wait for `rr`

A sase node is one Agents-tab row: a clan, an agent, a session member turn, a workflow step, or a stand-alone named proc (`glossary:sase-node`). The rows Bryan is refreshing are driven by loader-visible markers inside one per-run directory:

`agent_meta.json`, `done.json`, `running.json`, `waiting.json`, `pending_question.json`, `workflow_state.json`, `plan_path.json`, `retry_state.json`, plus `prompt_step_*.json` (`_AGENTS_RELEVANT_ARTIFACT_MARKERS` in `_constants.py`). `FINALIZING` is a render overlay of `agent.finalizer_status`, which enrichment copies from agent meta (`apply_finalizer_status` in `src/sase/ace/tui/models/_loaders/_meta_enrichment_status.py`). A meta rewrite is the signal for that overlay too.

Those files live inside a 14-digit run directory. On the day-sharded layout that directory sits under `artifacts/ace-run/<YYYYMM>/<DD>/<timestamp>/`.

Startup watches do not include those run directories:

- `_iter_startup_watch_paths` watches each `artifacts/` directory, its direct children, and a bounded set of month and day shards (`src/sase/ace/tui/util/_fs_watcher_watches.py`). The comment says this intentionally stops before timestamp and history directories.
- `iter_startup_ace_run_shard_watch_paths` yields at most two month shards and fourteen day shards, and it yields the day directory, not the run directories under it (`src/sase/core/agent_artifact_shards.py`).
- `test_watcher_start_does_not_walk_existing_descendants` asserts that an already-present `.../ace-run/<timestamp>` directory is not watched.
- inotify on a directory reports children of that directory. A watch on today's day shard sees a **new** run directory being created. It does not see a later rewrite of `agent_meta.json` inside a run directory that already existed at startup.
- `_add_watch_tree` follows directories created after the watcher is running, and it stops at a 14-digit run directory so later marker writes there are visible. `test_watcher_dispatches_under_existing_workflow_dir` covers that only after `marker_dir.mkdir()` post-start.

Rewriting a file inside an existing run directory also leaves the Agents token unchanged. Creating or renaming a direct child updates a directory mtime. A content rewrite under `artifacts/ace-run/<month>/<day>/<timestamp>/` does not update `artifacts/` itself, which is the directory the token stats. The index and the project pulse often do change, and those two kinds are exactly what `agents_token_reload_kind` skips while the watcher is active.

Two related routes also fail to mark the Agents surface dirty:

- A project-level `.ace_refresh_pulse` is ignored on purpose so it cannot become a broad load (`_dirty_surfaces_for_paths` in `src/sase/ace/tui/actions/event_refresh/_watcher.py`). An agent-dir pulse would name a row, but that file sits in the unwatched run directory, so the watcher never sees it.
- A `.sase` / `.gp` write, including a `RUNNING` claim update, is routed to Artifacts and Services, not Agents. Exact deltas also skip a ProjectSpec `RUNNING` rescan (`_mark_live_artifact_delta_runners`: "Artifact deltas intentionally do not rescan ProjectSpec RUNNING claims"). Claim release without a visible marker write is a second hole. The common completion path still writes `done.json` or `agent_meta.json` in the run directory, so the unwatched-marker hole is the one `rr` keeps covering.

The kernel overflow path does not close this. Overflow with no parsed paths re-queues the startup watch roots (`_collect_relevant_events` in `_fs_watcher_runner.py`). Unwatched run directories emit no events, so they never overflow.

What remains is the 300-second sanity reconcile, or `rr`. Sanity ignores the dirty flags and runs a broad load. That is a backstop, not a live view. On a long-lived TUI, most of the nodes on screen already existed when the watcher started, so their status, `FINALIZING` overlay, session and clan rollup, and completion all wait for one of those two.

```mermaid
---
title: "Why does rr see a node the tick missed?"
accTitle: "Agents node refresh miss"
accDescr: "A marker rewrite in an existing run directory misses the watcher and the agents token, so the row stays stale until sanity or rr. A proposed live-marker probe schedules the existing exact delta instead."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 12
    wrappingWidth: 200
---
flowchart TD
  WRITE["`**Marker rewrite**<br/>inside an existing run dir`"]
  WATCH{{"`**Is that run dir watched?**`"}}
  KIND{{"`**Index or pulse only?**`"}}
  STALE["`**Row stays stale**`"]
  SANITY["`**Sanity backstop**<br/>300s broad load`"]
  USER["`**User presses rr**<br/>Tier-1 inbox load`"]
  DELTA["`**Exact artifact delta**<br/>existing scheduler`"]
  PROBE["`**Live-marker probe**<br/>proposed stat-only`"]
  NODE["`**Node row updates**`"]
  WRITE --> WATCH
  WATCH -->|No| KIND
  WATCH -->|Created later| DELTA
  KIND -->|Yes, watcher on| STALE
  KIND -->|Membership changed| DELTA
  STALE -->|Wait| SANITY
  STALE -->|Press rr| USER
  SANITY --> NODE
  USER --> NODE
  DELTA --> NODE
  PROBE -.-> DELTA
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class WATCH,KIND decision
  class DELTA,NODE outcome
  class WRITE,STALE,SANITY,USER muted
  class PROBE muted
  class PROBE proposed
```

**Caption.** A rewrite inside a run directory that already existed at startup is invisible to inotify and looks like index or pulse churn, so the row stays stale until sanity or `rr`. Any arrow into the update box is enough. The dashed probe is the proposed path: stat those markers and schedule the exact delta the watcher was assumed to have queued.

Rendered with `@mermaid-js/mermaid-cli` 12.0.0: 754×986 px, PDF fit 86.6%. The prose above is the source of the claim.

## Critique of the task

The task is worth doing. `rr` has become the steady state for a promise the docs already make. Leaving it would mean every status change on a long-lived TUI costs a manual Tier-1 load, and those loads are the expensive ones.

Measured cost of the path `rr` uses, from `docs/contribute/perf-runbook.md` (untraced live TUI, slow loads only):

| Load | Measurement |
| --- | --- |
| Provider inside slow `auto_refresh` | p50 0.62 s, p95 2.12 s |
| Slow `auto_refresh` loads, 208 rows, n=269 | p50 4.70 s, p95 8.11 s |
| Traced soak under host load, not a quiet-host number | warm `auto_refresh` 101–169 s at ~210 rows |

A quiet tick that starts doing that work every 10 seconds would heat the machine and stall the UI. The task's performance sentence is the right constraint. It rules out the obvious implementation.

What I would not change:

- The Refresh panel, the `rr` chord, or the `f` full-history action. Those stay the explicit escape hatches.
- The 300-second sanity floor. It is the right recovery for a missed event. It is the wrong live-update interval.
- The index-and-pulse skip while a real row signal exists. Index churn is documented as not a roster change. Treating every index rewrite as a Tier-1 load puts the expensive path back on the hot tick.
- Startup's refusal to walk historical artifact trees. `MAX_INOTIFY_WATCHES` is 4096 (`_fs_watcher_watches.py`). History does not fit in that budget, and the startup test forbids the walk.

What is weak about the task as written is the missing success test. "Updated nodes" can be read as "call the manual refresh on a timer." That reading fails the performance sentence. The success test should be about which rows move, and which load kind is allowed to move them.

## Requirement adjustments

These are changes to the task, called out so they are not silent scope edits.

1. **Success means an in-flight node updates without `rr`.** A loader-visible marker change for a non-terminal node on the current Agents tab becomes visible on the existing tick, or sooner when a watch is installed. A quiet tick still records no Agents reload (`refresh.auto_tick` with an empty agents surface). The load kind for a status rewrite is `artifact_delta_load`, not a Tier-1 broad load.
2. **The live set is non-terminal rows already in memory, plus run directories created after startup.** It is not the archive, not full history, and not every timestamp directory on disk. Cap it (512 artifact directories is enough headroom for a swarm and stays far under the 4096 watch cap).
3. **Full history, usage windows, and "everything" stay manual.** The automatic path does not grow a history scan.
4. **Stand-alone named proc nodes are a follow-up, not this fix.** They are sase nodes, and `rr` refreshes them because the Tier-1 apply rebases the proc projection. Their state lives in the proc store. The procs token is already probed and then ignored by the Agents tick. Patching those rows when the procs token drifts should be a separate small change. Do not block the marker fix on it, and do not satisfy it with another Tier-1 load.
5. **Remote fleet rows stay on the fleet feed.** `rr` forces that feed. The auto tick already schedules fleet attention on its own. Do not copy `force=True` into the local-node fix.
6. **A `RUNNING`-claim-only transition is in scope only when it names an artifact directory the roster already has or the day-shard watch just created.** Off-thread, one dirty project spec can enqueue those directories as an exact delta. A claim with no artifact directory yet still depends on the existing create watch. Do not rescan every project spec on every tick.
7. **Accept the agents token only after the delta apply succeeds.** Today `_refresh_auto_refresh_agent_surfaces` clears `_dirty_agents` and accepts the agents token when the delta is *scheduled* (`_auto_refresh_surface_agents.py`). A failed or empty apply then looks clean until sanity. The live probe must not copy that early accept.
8. **The running TUI will not pick the fix up by itself.** An editable install keeps executing the imported snapshot until restart (`sase/memory/tui_perf.md`, rule 15).

## Alternatives

| Approach | What it does | Why it loses |
| --- | --- | --- |
| Timer-driven Tier-1, "`rr` every 10s" | Calls `_schedule_agents_async_refresh` from the tick | Pays the slow-load numbers above on the hot cadence. Breaks rules 5, 10, and 14. |
| Shorten sanity from 300s to 10s | Forces a full reconcile every tick | Same cost. Sanity is defined as the path that ignores dirty flags. |
| Watch every run directory at startup | Walk history and `inotify_add_watch` | Startup explicitly refuses the walk. The watch cap is 4096, and history is larger than the live set. |
| Stop skipping index and pulse | Any index rewrite becomes `load` | Index churn is not a roster change. This restores broad loads for writes the loader does not display. |
| A core dirty journal | Writers append the artifact dir; the TUI tails one file | `decisions:rust-core-required` puts shared backend in sase-core when another frontend needs the same behavior. The TUI is the client with this hole, and it already trusts the marker files. A second publication protocol has to stay in lockstep with those files. Reopen this only if a non-TUI client needs push updates. |

## Recommended solution

Keep the tick, the watcher, the token skip, and the exact-delta scheduler. Close the hole those pieces assume is already closed.

**1. Live-marker probe on the existing auto-refresh body.** After the current stat-only token probe, still off the UI thread and still inside the pump-free tick:

- From the in-memory roster, collect artifact directories for non-terminal nodes. Use the same status set as `_LIVE_FILE_REFRESH_STATUSES`, and include `STARTING` and any row whose `finalizer_status` phase is still active. Include session and clan members, not only roots.
- Stat only the loader-visible marker names in those directories. Compare `(mtime_ns, size)` with the last fingerprint accepted for that directory.
- On drift, call `_schedule_agent_artifact_delta_refresh(dirs, source="live_marker_probe")`. Do not set a broad-load reason. Do not accept the agents surface token until that apply succeeds.
- A quiet probe schedules nothing and opens no agent file contents.

Cost is one `stat` per live marker. A swarm of 100 live runs and 8 marker names is about 800 stats. That is the revalidate step rule 10 already asks for. It is not a roster decode.

**2. Install watches for that same live set, and drop them when a run leaves it.** Use the off-thread `ensure_watches` pattern the prompt-source watcher already uses. Startup stays shallow. Run directories created later are already followed by `_add_watch_tree`. Adding watches for the live set makes a marker rewrite visible to inotify, so the row can move in the coalesce window instead of waiting for the 10-second tick. The stat probe remains the backstop for the create/write race, a full inotify queue, and the watch cap.

The skip in `agents_token_reload_kind` stays. Its assumption becomes true: row updates are queued by the live probe and by watches on the live set, not by the index mtime. If the probe is ever disabled, that skip has to fail open to `load`, or the hole comes back.

**3. Optional, same change if it stays one dirty spec file.** When a watched `.sase` write is already in hand, resolve that file's claims off-thread and enqueue artifact directories the roster already knows. That covers a claim clearing when the marker write was missed. It is still an exact delta.

Parent session and clan status follows from the existing affected-closure apply. Scalar updates rebuild presentation on the detached closure (`_loading_delta_scaled.py`). New members and deletions already fall back to the full apply. Do not add a third paint path.

### Verification

Focused tests, not `just check-full`:

- An existing run directory is not watched at startup. After the roster apply, a non-terminal run directory from that roster is watched, and a historical done run directory is not.
- With the watcher active and an index-or-pulse-only token change, a rewritten `agent_meta.json` in a pre-existing live run directory schedules `artifact_delta_load` and does not schedule a Tier-1 load.
- An unchanged live set schedules no agents work, and the tick does not count an agents reload.
- A failed delta leaves the directory dirty for the next tick.
- A child status change still updates the session or clan row through the existing closure apply.

On a live TUI, `SASE_TUI_TRACE=1` should show a quiet `refresh.auto_tick` with no agents surface, and a marker rewrite with `agent_load_kind=exact_delta`. Restart the TUI before judging the result.

### What I would ship first

Ship the probe and the "accept the token only after apply" fix first. That removes the 300-second stall even if watch installation slips. Add the live-set watches in the same change if the off-thread `ensure_watches` call stays small. Leave named-proc projection and any core journal out of the patch.
