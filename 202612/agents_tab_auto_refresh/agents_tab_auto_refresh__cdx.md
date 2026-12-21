# Why Agents needs repeated `rr` and how to make updates reliable

Independent research by cdx · 2026-12-21 · Bob `sase.md#^fix-auto-refresh-issue`

**Fix the refresh queue first.** In an isolated replay, a simulated stale viewport during an automatic read left a replacement read and two row updates pending with no task to run them. A manual refresh got all three moving. Calling the existing drain routine at the end of the automatic read did the same without a keystroke. In another replay a completed row remained `DONE` while the normal manual loader could already return `FAILED`. That second failure needs better detection of changes to unwatched rows.

These are reproducible ways to get the reported symptom. There is no failing node ID, elapsed time or live trace in the task, so I cannot attribute the user's incidents to a single cause. There is also a simpler latency problem even when every event arrives. An exact watcher event can wait almost ten seconds before processing starts.

## The request and my adjustments

Bob's task at line 129 calls for updated nodes without repeatedly pressing `rr`. Its one child asks to protect both machine and TUI performance. I verified the block ID with `bob capture-tasks -r sase -f json` and the child with a read-only Bob task query. The task defines a good outcome and leaves the implementation open.

I would make the following requirements explicit. I propose the numbers below as acceptance targets.

- **Define “updated” at the screen.** For a local inbox node, check appearance, transition, disappearance, ordering, status text, session root and affected members, badges and the selected detail. Preserve filters, folds, tab placement, focus and scroll. A terminal row can still change. A running child may represent the status of a collapsed session.
- **Distinguish prompt delivery from repair.** With defaults, an idle visible Agents tab and a small local burst of one to eight exact changes, target p95 at most 2 seconds from a completed write to a correct frame. Measure sustained churn separately. With a missed callback, target repair of the selected row and the first 32 covered visible directories within two default auto ticks plus worker time. Test previously unseen local rows separately. Keep a slower recovery path for archive-wide or unobservable changes.
- **Respect intentional deferrals.** Measure time spent navigating, composing, in a transient mode, in startup hold or off-tab separately. Retain accepted work and resume it on the first eligible opportunity. Keep `-r 0` semantics, explicit full history and manual refresh. Preserve the pre-existing notification path when periodic refresh is disabled.
- **Split local and fleet evidence.** A remote row has another source and latency budget. Record whether the manual local load, the forced fleet result or both actually changed a row before adjusting network cadence. Do not promise local timing for disconnected hosts.

## What the two refresh paths really do

Source references below use sase `02541b8b7a`. Paths starting with `actions/`, `models/`, `widgets/` or `util/` are under `src/sase/ace/tui/`. I checked the Rust index files against the CI pin `de84c0a6` and linked checkout `b002857b`. The relevant agent sources had no diff. Experiments used the workspace's installed `sase-core-rs 0.46.13` and Textual 8.0.1.

| Trigger | Work and limitations |
| --- | --- |
| `rr` | The first `r` opens Refresh. The second selects This tab. It schedules an ordinary cached Tier 1 read with `source="manual"`, `full_history=False` and separately forces fleet refresh. A complete same-query roster can use a bounded viewport prefix. Full history is a separate choice. See `actions/refresh_panel.py:44–89`, `modals/refresh_panel_modal.py:110–114`, `actions/agents/_loading_refresh.py:97–104,232–255` and `_loading_disk_viewport.py:17–57`. |
| Filesystem event | The Linux watcher coalesces for 200 ms with a 1 s dispatch deadline. It queues exact directories, explicit deletions or a fallback reason. The callback itself leaves Agents work for a later tick or tab entry. Live replies and notifications have other paths. See `util/_fs_watcher_core.py`, `actions/event_refresh/_watcher.py:99–165` and `_artifact_delta.py:52–170`. |
| Periodic refresh | Default 10 s tick, 5 s minimum spacing on this path for both broad and exact Agents work, 300 s sanity interval. Broad work normally waits for the Agents tab. Exact changes can run off-tab. Sanity bypasses spacing and tab gates but calls the ordinary cached loader. It does not force a history scan. See `src/sase/main/parser_ace.py:64–88`, `actions/_startup_mount.py:236–245` and `actions/event_refresh/_auto_refresh_surface_agents.py:31–69,145–254`. |
| Existing faster routes | The one-second countdown polls five marker signatures for up to 256 newest in-flight directories on an idle Agents tab. It cannot discover an unknown row or generally track a finished one. Notifications can resolve a settled member, ancestors and session root and schedule an exact batch. See `actions/_event_countdown.py:13–55`, `actions/agents/_loading_refresh_polling.py:31–86,270–432` and `_notification_delta_dirs.py:26–145`. |

A randomly timed write dependent only on a ten-second tick has a theoretical median wait of 5 s and p95 of 9.5 s **before** loading, assuming uniform phase and no gates. The watcher's one-second deadline only bounds dispatch under normal service. Reducing that coalescing window cannot fix this wait.

Tier 1 cached, Tier 1 revalidate and exact scans answer different questions. Cached reads use the index as published. Revalidation can repair indexed candidates, including hidden rows, and loses the cached viewport shortcut. Discovery of unindexed directories in the Rust query requires revalidation with full history. Exact reads can see the changed source before index publication and normally upsert it. A separate maintenance revalidation arms conditionally after qualifying loads, waits for 2 s input quiet and has a 300 s minimum interval. It is not a 300 s discovery guarantee. See `models/_agent_loader_artifact_index_list.py:205–272`, `models/_agent_loader_tiered.py:368–407`, `actions/agents/_loading_refresh_polling.py:135–191` and sase-core `crates/sase_core/src/agent_scan/index/{query.rs:301–346,refresh.rs:322–347}`.

## Reproduced failure mechanisms

### 1. A pending refresh can have no runner

The scheduled broad worker releases `_agents_loading` and calls `_drain_pending_agents_refresh_work()` in its completion path. Automatic broad loads set that same flag and await `_load_agents_async` directly. Their cleanup clears watcher state and never invokes the drain. The outer auto-tick guard drains a different flag, `_auto_refresh_pending`.

This matters during everyday navigation. A changed query or a moved bounded viewport makes the loader call `reschedule_stale_agent_query_load` and return `False`. With loading still true the replacement becomes pending. Once the direct auto call returns, the pending broad flag also makes subsequent exact requests queue instead of starting.

I combined the scheduler fake from `tests/ace/tui/test_agents_refresh_coalescing.py` and the event fake in `_event_handlers_dirty_flags_helpers.py`. I ran the production `_run_auto_refresh()` on a dirty Agents surface. The injected disk coroutine invoked the real stale-query rescheduler, requested an in-flight delta and returned `False`. I then submitted a second exact directory.

| Observation | Result |
| --- | --- |
| After the rejected read | Broad pending, delta pending, zero runnable jobs, dirty flag clear and the new token accepted |
| After a second exact request | Two pending directories, still zero runnable jobs |
| After scheduling manual refresh and executing the recorded jobs | Manual load, replacement auto load, then one merged two-directory delta |
| Same replay with an explicit drain immediately after auto returned | Replacement auto load and merged delta completed with no manual load |

This forced the stale-result branch, without timing real keystrokes. The production branches are in `actions/agents/_loading_disk_full.py:254–277,377–385`, `_loading_refresh.py:119–137,257–278`, `_loading_refresh_delta.py:219–258,307–316`, and `actions/event_refresh/_auto_refresh_surface_agents.py:203–254`. **This is the first fix I would ship.**

### 2. A read clears changes it did not cover

In the same event fixture I called `_on_artifact_change((B / "agent_meta.json",))` from inside a broad loader after it started. One directory was dirty while the load ran. On success the queue was empty, the flag was clear, and the next eligible tick requested nothing. A different test queued an exact directory before an overdue sanity pass. Only a broad Agents read ran and the directory disappeared. The code only replays queued directories after the broad read when an explicit fallback reason exists.

There are two related early acknowledgments. An exact request accepts the whole Agents token and records `applied_changed` on scheduling, even when unrelated project membership or artifact-root drift remains. I reproduced this with one exact path plus a changed artifacts token. A broad tick also suppresses its own new-notification targeting even when the cached load was rejected or missed the notified member. The existing fallback's post-load re-probe can acknowledge writes newer than the data. Preserve each piece of work until something actually covers it.

### 3. An active watcher can have gaps

Startup watches existing project and artifacts directories, workflows and recent shards. It intentionally skips existing run leaves. The roster re-arms live paths and prunes terminal ones. The application tests watcher object presence, which says nothing about a particular directory. With a watcher present, index and project pulse changes alone are ignored, even together. This is an intentional performance optimization in `5675607a8b`, with explicit tests in `tests/ace/tui/test_event_handlers_auto_refresh_debounce_tokens.py:444–547`.

I used temporary isolated homes, the real Linux watcher, the Rust index, the production tiered and exact loaders and the prepared-apply test harness. These experiments exercise the model and dispatch, without a mounted terminal. No live session was modified.

1. **Late status change.** Seed one completed artifact using `tests/perf/agent_load_tiering_fixture.write_completed_artifact`, pre-create the project pulse, build the index and apply a bounded startup load. Start `FreshnessApp`'s watcher and re-arm from the loaded roster. The terminal run was unwatched. Change `done.json` from completed to failed. Before upsert the cached read still returned `DONE`, while the exact scan with index updates disabled returned `FAILED`. Upsert the changed directory and rewrite the existing project pulse. After 1.25 s only the pulse had reached the callback. Feeding the real Agents token to an auto tick gave changed kinds `index,pulse`, decision `skip`, zero requests. The bounded manual load and prepared apply changed the row to `FAILED`. The marker edit is synthetic. A second trial changing a finished row's session metadata also returned the new membership only after an explicit read. A real late metadata writer is `src/sase/agent/_agent_session_promotion.py:191–224`.
2. **New project.** Create a project after watcher startup and seed its first completed run. Membership drift requested a broad load. After accepting that baseline, add a second completed run beneath the same workflow, upsert and rewrite the pulse. The workflow parent was unwatched. Only index and pulse drifted. Auto requested nothing and the manual load added the missing row. Existing in-flight polling cannot select a row it has never seen.
3. **WAL-only change.** Hold a read transaction open in another process against the fixture index and repeat the late status upsert without a pulse. The SQLite main file stayed at 180,224 bytes with unchanged mtime while its write-ahead log grew from 0 to 98,912 bytes. The Agents token saw no change. A cached manual read saw `FAILED`. The loader's snapshot signature includes both files while the surface probe only stats the main one. SQLite [documents why a commit can live in the WAL](https://www.sqlite.org/wal.html#how_wal_works).

See `actions/_startup_watchers.py:32–76`, `util/_fs_watcher_watches.py:152–227`, `actions/agents/_live_watch_coverage.py:26–90`, `actions/event_refresh/_watcher.py:225–235,263–265`, `_surface_tokens/{_probe.py:169–195,_compare.py:88–117}` and `models/_agent_loader_artifact_index_list.py:48–63`.

An additional risk follows from code inspection. `util/_fs_watcher_runner.py` handles `IN_Q_OVERFLOW` by adding roots only if the same read yielded no paths. An overflow mixed with ordinary events loses its distinct signal. The application queue separately caps at 256 directories. Neither a surviving path nor a cached Tier 1 read proves complete coverage. Linux [documents nonrecursive watches, the gap during directory creation and dropped events on overflow](https://man7.org/linux/man-pages/man7/inotify.7.html). These are reasons to retain repair even on Linux.

## What additional work costs

I built the project's 320-artifact synthetic fixture and added one completed run. I used `patch_snapshot=[]`, one warm-up per case, then 30 sequential samples per loader and 100 per stat probe. Timings are milliseconds from `perf_counter_ns` and `process_time_ns` on this shared machine. I paired the exact cases with and without writes in a second fixture run. The first run had 213 completed directories, so I used all 321 directories as the pool for the second run’s 256-directory probe. These are warm disk-helper and metadata timings. They exclude worker queueing, graph preparation, rendering, fleet traffic and cold-cache behavior.

| Operation | Wall p50 | Wall p95 | Process CPU p50 |
| --- | ---: | ---: | ---: |
| Agents surface token | 0.105 | 0.124 | 0.104 |
| Five marker stats per directory, 32 directories | 1.22 | 1.88 | 1.22 |
| Same, 256 directories | 9.80 | 11.01 | 9.79 |
| Exact, 1 directory, normal index update | 29.46 | 41.77 | 4.22 |
| Exact, 8 directories, normal index update | 234.81 | 284.34 | 25.44 |
| Exact, 1 directory, index update disabled for comparison | 1.03 | 1.38 | 1.03 |
| Exact, 8 directories, index update disabled for comparison | 5.83 | 6.68 | 5.82 |
| Cached Tier 1, 40 visible + 80 prefetched, 120 rows | 64.22 | 79.04 | 64.17 |
| Revalidating Tier 1, same requested viewport, 235 rows | 153.97 | 167.83 | 153.87 |

The broad and exact reads cover different rows. In this sample eight exact directories already cost more elapsed time than the cached viewport. Replacing them with a cached read can still lose the update. The loader calls `update_artifact_index_from_delta` before its UI equality shortcut, and the lifecycle helper upserts each directory separately (`models/_agent_loader_artifact_snapshots.py:213–229`, `src/sase/core/agent_artifact_index_lifecycle_mutations.py:121–158`, `actions/agents/_loading_disk_delta.py:111–205`). Deduplicate before reading, preserve write-through, and benchmark batching before increasing frequency for large bursts. Disabling writes isolates the cost for the experiment. Production still needs index repair.

The repository's earlier live sample found roughly 150 ms median exact loads versus 1,421 ms cached auto loads and 4,066 ms for an explicit history read (`docs/contribute/perf-runbook.md:178–199`). Those are historical observations. They reinforce why a universal timer speedup is risky.

## Changes in implementation order

### 1. Put automatic work under the existing scheduler

Use one owner of the loading flag, coalescing and completion. Replace the inline broad auto call with a request through `_schedule_agents_async_refresh`, or extract its guarded execution and completion so a tick that needs to await the result can reuse it. I prefer scheduling with a request-specific completion record. A global callback alone is ambiguous when other requests coalesce. As a small initial patch, release the inline guard in `finally` and run the existing drain on every exit, including errors. That patch alone does not protect watcher paths.

- Atomically detach the current dirty batch before awaiting work. Keep a fresh pending batch for arrivals, including a second write to the same directory. Keep exact paths, deletion hints, broad reasons, pre-read token and query generation separate. Preserve stronger full-history and revalidation requests and FIFO callbacks. Startup already clears its dirty flag before reading and saves a pre-read token.
- Acknowledge only successful, matching coverage. Exact A cannot clear unrelated B, project membership drift or a changed display-name snapshot. A cached prefix cannot cover a named path outside it. Preserve exact work through sanity and fallback, including resolved notification chains. After a broad read run the still-needed exact batch to avoid overwriting newer source state with older indexed data. Avoid duplicate broad requests for unresolvable notifications.
- Distinguish applied, verified unchanged, discarded stale, lock deferred and failed outcomes. `_defer_lock_busy_keep_roster` returns true today, so checking the boolean alone is insufficient. Keep the existing quiet retry for contention. Retry stale work for the current viewport. Restore other unacknowledged work with bounded backoff and one retry timer. On teardown cancel cleanly. Keep the previous roster on failures.
- Maintain the invariant that outstanding work has a running or scheduled owner, an armed retry, or a recorded gate with a wake-up. Never consume a token re-probed after a load as evidence of what that load read. Keep request time separate from applied time in the Refresh panel and trace.

### 2. Wake exact work promptly and bound it

On an eligible watcher callback, arm one short flush for exact paths only. Start by using the existing coalesced callback with at most one exact batch start per second under sustained writes. Merge watcher, notification and marker-poll requests by directory before dispatch. Keep a trailing batch when a write arrives during a read. Avoid restarting a trailing timer indefinitely. Leave the 10 s cross-surface timer, 5 s broad spacing and 300 s safety interval alone initially. Do not invoke the entire auto tick per event.

Use the existing startup, navigation, prompt, hint, jump, fold and accept gates. Queue changes immediately in memory, then flush once on gate release. Retain off-tab completion handling and tab-gated broad work. Preserve manual urgency. Use `spawn_pump_free_task` and worker-side filesystem classification, including directory existence checks. Re-read selection, query and tab at apply. The [Textual worker guide](https://textual.textualize.io/guide/workers/) explains why waiting inside a message handler stalls input. Keep the existing prepared merge, unchanged projection skip and incremental row patches.

**Check the indirect cost.** A changed local apply can schedule a fleet refresh (`actions/agents/_loading_apply.py:650–652`). The fleet worker can fetch followed rows, attention and catalog pages. Preserve manual force, existing coalescing and explicit remote mutations. Keep additional automatic local batches from increasing network request rate, for example by coalescing those fleet requests behind the existing periodic cadence. Measure requests, retries and bytes with federation both enabled and disabled.

### 3. Repair demonstrable gaps without turning every pulse into a load

- Reconcile the set of watched project and workflow roots when membership changes. Install new parents and current shards off-thread, then check for runs created during installation. Bound enumeration, reuse the existing shard rules and escalate truncation explicitly. Track installation failures, cap hits, thread exit and kernel overflow separately from “watcher exists”. Propagate overflow even when exact events survive.
- Extend the existing worker poll to check a small rotating set of visible terminal directories and session ancestors, starting with the selected row. Try 32 additional directories per ordinary tick. Prioritize recently settled rows, rotate fairly beyond the live cap and avoid repeating work covered by exact loads. Reuse the in-flight signatures for the first experiment and include relevant workflow and plan markers when measuring final cost. Capture a trustworthy baseline with the load. If none exists, verify newly visible rows once in bounded batches. A first stat taken after a missed write cannot establish what the displayed row represents.
- Observe the main DB **and WAL** as cheap drift hints. On unexplained drift, check the bounded set and recent workflow-parent membership first. Track the last **probed** token separately so persistent drift does not repeatedly enqueue repairs. Never treat raw DB churn as proof of a row change. Exact reads themselves write the index. Keep pulse-only churn from triggering full loads. On unresolved structural change or lost coverage, request one rate-limited Tier 1 repair with revalidation when indexed rows may be stale. Unknown new directories need bounded source discovery or the established quiet history repair when coverage cannot be restored. Do not claim completeness on a partial result.
- If large-batch writes or missed discovery still dominate, evaluate a Rust batch upsert or a transactionally maintained changed-directory cursor with deletions, gap detection and rebuild identity. A cursor misses direct marker edits without a producer update. I would defer it until measured need justifies the schema and writer costs. Keep Textual scheduling and presentation in Python. Shared discovery, signature semantics and new index APIs belong in sase-core with binding tests and a CI pin update under `decisions:rust-core-required`. Preserve worker-boundary label refresh under `decisions:project-labels-never-keys`.

## Verification and decision rule

I ran the nine modules below on unchanged code. **138 tests passed.** They protect important behaviors, but the freshness fixture records “visible” when it schedules a delta and the matrix explicitly invokes an auto tick after the callback (`tests/ace/tui/_freshness_fixtures.py:321–333`, `test_freshness_matrix.py:77–86`). The existing session incident replay also uses a harness with no active watcher. Neither proves that an untouched running tab will repaint correctly.

```sh
.venv/bin/python -m pytest -q \
  tests/ace/tui/test_agent_session_status_convergence_repro.py \
  tests/ace/tui/test_agents_refresh_coalescing.py \
  tests/ace/tui/test_event_handlers_auto_refresh_debounce_tokens.py \
  tests/ace/tui/test_event_handlers_auto_refresh_notifications.py \
  tests/ace/tui/test_event_handlers_auto_refresh_clean_ticks.py \
  tests/ace/tui/test_freshness_watcher_path.py \
  tests/ace/tui/test_freshness_surfaces.py \
  tests/ace/tui/test_surface_tokens.py \
  tests/ace/tui/test_tier1_index_meta_self_heal.py
```

1. Add deterministic barriers around the broad read, notification poll and exact apply. Inject new and repeated paths, deletion then recreation, a stale viewport, lock contention, overflow and failure. Assert the final state, a drained queue and at most one active worker. Include a queued exact path at sanity and a project change concurrent with another row's exact event.
2. Extend the incident replay with a watcher present, an unobserved member and delayed index publication. Repeat the terminal, new-project and held-WAL-reader experiments above. Exercise disabled refresh, off-tab return, query changes, an over-cap roster and prompt/navigation deferral. Keep the tests that unchanged ticks avoid broad loads.
3. Run a mounted Textual test with real timers and synthetic stores. Mutate just after a tick. Do not trigger a manual tick. Assert the actual row, session header and detail after paint. Then run `rr` as a comparison on a quiescent source and count any further semantic corrections. Compare independently to source truth because both paths can share a stale cache.
4. Correlate `refresh.watcher_stats`, `refresh.auto_tick`, `agents.refresh_work` and `agents.paint_frame` under `SASE_TUI_TRACE=1`. Add a local batch number, oldest event age, deferred reason, coverage, outcome and frame correlation. The current paint log captures panel geometry and identity. Add test assertions for status text. For real incidents, count changes first seen by manual local versus fleet apply without logging prompts. Separate timing runs from diagnostic tracing.
5. Compare identical idle, typing, navigation, completion-storm and federation workloads before and after each step. Require zero missed final states in the regression matrix, no new idle broad loads or fleet calls, stable CPU, writes and watch count, and no increase in p95 key-to-paint or stalls. Use `SASE_TUI_PERF=1` for navigation and the stall watchdog. The project targets j/k p95 below 16 ms and idle TUI CPU below 10% of one core (`tui_perf.md`, `docs/contribute/perf-runbook.md:202–217`). If the baseline already misses a target, report the absolute miss alongside the comparison.

## Recommended solution

**Ship the queue fix and coverage-aware acknowledgments first, then wake coalesced exact updates directly and add bounded repair for unwatched rows and new projects.** Keep `rr` as a diagnostic and recovery tool. Leave global intervals unchanged. The release criterion is that after a local change settles, the visible node agrees with the source and pressing `rr` reveals no further change, while idle work and navigation latency stay within budget. If only the forced fleet result still changes rows, address remote freshness separately. If index writes dominate the burst tests, batch them in Rust before increasing throughput.
