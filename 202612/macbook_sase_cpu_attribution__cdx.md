# Cutting SASE CPU on an 8 GB MacBook without losing local capabilities

Independent cdx research for `sase-26s` · 28 December 2026

**Keep the Mac a full participant. Start with the work done on each recovery pass, the TUI’s repeated process checks, and Git cleanup in background agent-state repair.** I would also fix the duplicate services before benchmarking a release. The only job I would switch off unconditionally in this Mac’s profile today is the Linux cgroup reaper. Its saving is tiny. The larger opportunities come from changing the implementation.

## What the red box means

The task image is a marked-up chart from `fleet-4g`, page 2. At 14:01–14:05 EST, two samples during a remote Rust build attributed 46% of **one** core to SASE service/scheduler/jobs and 17% to the TUI. That is 0.63 core, about 7.9% of an eight-core machine’s nominal capacity. The chart also attributes 126% to `kernel_task`, 73% to the build, and leaves 112% unattributed. The original Bob answer records that the build ended by 14:10, swapping nearly stopped and `kernel_task` fell to 32%. Offloading large compiles to an appropriate builder helps the much larger memory-pressure episode. Restricting Mac SASE agents would not control unrelated SSH builds.

I checked the audited fleet bead, its Bob answer and the original screenshot identified by the task’s attachment provenance. The fleet project’s `research:202612/mac_cpu_load_remote_agents.md` could not be resolved by the audited reader. I used the chart and recorded answer for those figures. My later sample measures a different workload with different accounting. It cannot establish a regression since that chart.

## A new measurement on the Mac

**14:37:30–14:47:30 EST, 600.06 seconds.** The selected long-lived processes and CPU credited to them for exited children consumed about **516 CPU-seconds, or 0.86 core**. The service, scheduler, routines, gateway and both receivers accounted for 425 seconds (0.71 core), and the TUI tree for 90.5 (0.15 core). The TUI itself used 65.8 seconds. Its children added 24.6. Its watchdog recorded no hitch or stall events during this window. Responsiveness alone would have missed this cost.

| Group | CPU seconds | % of one core | Recorded job starts / no-ops |
|---|---:|---:|---:|
| `waits` | 112.0 | 18.7 | 79 / 52 |
| TUI | 90.5 | 15.1 | — |
| `hooks` | 59.0 | 9.8 | 140 / 140 |
| `checks` | 46.4 | 7.7 | 6 / 3 |
| Two inbound Telegram receivers | 35.5 | 5.9 | — |
| `sidecar_sync` | 34.0 | 5.7 | 18 / 5 |
| `bob_dispatch` | 32.1 | 5.3 | 10 / 10 |
| `comments` | 21.6 | 3.6 | 9 / 9 |
| Service host, scheduler parent and gateway | 19.0 | 3.2 | — |
| `external_mirror` | 16.0 | 2.7 | 10 / 10 |
| `usage`, `bob_dispatch_lane`, `agent_waits`, `telegram`, `launch_admission`, `publication`, `housekeeping` together | 49.4 | 8.2 | 39 / 22 |

Across 14 routine processes, 331.8 of 370.6 CPU-seconds came from exited children. Metrics advanced by 311 script starts and 251 no-ops, roughly 31 starts/minute and 81% no-ops. The `waits` and `hooks` rows alone account for one third of the total CPU. The two-second `agent_waits` routine used just 8 seconds. Optimizing by shortest configured interval would pick the wrong work.

### How to reproduce and interpret it

* I took read-only snapshots over SSH. Match live roots by command, PID **and** start time. Use the service host, scheduler, each routine, TUI, gateway and receivers. Count the still-running roots individually and include only the delta of their own and exited-child counters. A short job can vanish between samples while its CPU is still charged to its parent. Do not add child samples to these totals. A job straddling a boundary can contribute earlier CPU at exit or remain uncounted. Split the window on restart, sleep or counter reset. Keep agent work, compilers, LSPs and the sampler separate.
* On this arm64 Mac, `proc_pid_rusage(pid, RUSAGE_INFO_V2, …)` returned the four time counters in Mach ticks. For each pair use `Δ(ri_user_time + ri_system_time + ri_child_user_time + ri_child_system_time) × numer / denom / 1e9` CPU-seconds, then divide by elapsed seconds for cores. `mach_timebase_info` gave 125/3 and the self totals matched `ps time`. The layouts are in the Mac SDK’s `sys/resource.h`. Recheck against `ps` on other hardware. Keep package-idle wakeups separate from interrupt wakeups. Do not convert CPU to battery hours.
* Correlate routine deltas with `~/.sase/axe/lumberjacks/<routine>/metrics.json` and the latest `chops/<job>/runs/*.result.json` counters, excluding historic jobs under their former routines. The metrics can lag by a tick or flush interval. I also briefly sampled active child names and CPU via `proc_listchildpids` and read operation timings. These are attribution clues. A job’s `duration_ms` measures wall time, including waits and contention. A successful pass can still produce zero actions.
* This was an observational sample with ordinary activity and unhealthy services, without control over keyboard input, tab, background sync or other investigators’ activity. It includes a costly five-minute check and a fifteen-minute mirror sweep, and misses hourly work. The host had SASE distribution metadata 0.19.0, core 0.47.4, Telegram 0.4.40 and Bob 0.1.0. Those identify installed packages, not the exact code imported by each live process.

For a repeat measurement, here is a read-only snapshot helper I checked against three live PIDs and `ps`. Pass the long-lived PIDs as numeric arguments on the Mac at each endpoint. It prints PID, start identity, monotonic sample time, cumulative self CPU seconds and cumulative child CPU seconds. Subtract matched rows. This uses the observed macOS 26.5 SDK layout for measurement only.

```python
import ctypes as C
import sys
import time

class Usage(C.Structure):
    _fields_ = [("uuid", C.c_uint8 * 16)] + [
        (name, C.c_uint64) for name in (
            "user system idle irq pageins wired resident footprint start exit "
            "child_user child_system child_idle child_irq child_pageins "
            "child_elapsed disk_read disk_written"
        ).split()
    ]

lib = C.CDLL(None, use_errno=True)
tb = (C.c_uint32 * 2)()
if C.sizeof(Usage) != 160 or lib.mach_timebase_info(C.byref(tb)):
    raise RuntimeError("check macOS SDK and timebase")
for pid in map(int, sys.argv[1:]):
    u = Usage()
    if lib.proc_pid_rusage(pid, 2, C.byref(u)):
        print(pid, "unavailable", C.get_errno())
        continue
    factor = tb[0] / tb[1] / 1e9
    print(pid, u.start, time.monotonic(), (u.user + u.system) * factor,
          (u.child_user + u.child_system) * factor)
```

## What to fix first

### 1. Establish a healthy baseline

At 14:39–14:43 there were two `sase_job_tg_inbound --receiver` processes, one older with parent 1 and one under the current host. The receiver log repeatedly reported termination by another getUpdates request. The supervised gateway was in `crash_loop` after nine restarts. An older gateway with parent 1 held its port and the log showed bind failures. The older listener used negligible CPU in the measured interval. The receivers both spent CPU. Their combined cost is an upper bound on removing the problem, since one receiver must remain.

I added the independent process evidence to the existing gateway investigation `sase-26r`. Verify one functioning listener and one polling receiver after normal and interrupted launchd restarts, including an upgrade and sleep/wake. The observations do not establish how the old processes survived. A parent of 1 alone is no proof of an orphan. Avoid killing by name or port. Check ownership against registry, boot and process identities, preserve unrelated processes and surface ambiguous ownership. The service host’s own lock and one-second reconciliation are separate from daemon ownership (`service/host_lifecycle.py`, `service/host_state.py`). Keep Telegram local per `decisions:one-telegram-bot-per-machine`.

### 2. Shrink the recovery reads

The ten-second `waits` routine includes three jobs due every 60 seconds. In a 16-second probe at 14:39:22 its completed children accumulated 9.48 CPU-seconds. Live samples saw about 3.25 CPU-seconds in `epic_rearm` and 2.62 in `epic_liveness`, plus a busy Python child whose precise identity was less clear. Eight consecutive recorded passes from 14:35:05 through 14:42:52 had the same headline counts.

| Job | Repeated result | First implementation experiment |
|---|---|---|
| `epic_liveness` | 5 projects, 57 unknown, 0 submitted | Measure tree hydration separately from gathering live owners. Read only the complete graph fields used by the evaluator through the Rust read model. |
| `epic_rearm` | 8 waiters, 7 dead from a previous boot, 1 epic deferred as a zombie, 0 eligible | Preserve detection of newly dead runners. Reuse static tree data, and evaluate a targeted dependency closure only if it proves equivalent to the complete report. |
| `escalation_chop` | 5 projects, 2 examined, 2 skipped, 0 submitted | Split the cost of collecting candidates, session evidence and incident reconciliation. Retain reconciliation every pass. |

There is concrete overlap. `scripts/sase_chop_epic_liveness.py:_run_locked` loads a zombie report per eligible project. `scripts/_epic_rearm_evaluate.py:evaluate_groups` also requests that report via `bead/epic_rearm.py:_zombie_states`. The collector in `bead/zombie.py` calls the binding, then assembles owner facts for in-progress plans. In `sase-core/crates/sase_core/src/bead/read.rs:522`, `zombie_plan_tree_snapshot` reads full issues, maps them to smaller records and sorts. The nearby `stranded_snapshot` already has an indexed path. I would first test a narrow projection in the existing read model, returning all graph rows with replay parity. In `bead/zombie_plan.rs:171–211` a missing parent, duplicate or cycle anywhere can invalidate the report. Filtering down to just the requested IDs would lose that safeguard. Add counters by unknown reason before treating those 57 rows as idle. Measure records decoded, bytes crossing PyO3, store validation cost and CPU by stage on a large settled history.

Avoid a new cache daemon. Python’s `bead/_stranded_facts_snapshot.py` already retains some data in process, but these jobs run as separate executables. Rust’s store fingerprint itself enumerates streams (`bead/fingerprint.rs`). Benchmark that cost before adding another pass. Never persist conclusions about liveness or eligibility across ticks. Re-evaluate boot, PID, holds, terminal times, cancellation, ownership, incidents and grace deadlines. Missing or inconsistent evidence must stay unknown and trigger revalidation. Keep cutoffs, fair cursors, submission caps, deduplication and the final pre-launch checks. In particular `zombie_deferred` is explicitly unsettled in `scripts/_epic_rearm_evaluate.py`. Retain the safeguards in `decisions:below-floor-strands-escalate`, `decisions:live-bead-not-snapshot` and `decisions:canceled-bead-stops-agents`. A directory mtime alone misses in-place edits, PID death and time passing.

### 3. Remove process launches from TUI liveness checks

A useful Mac-specific finding is independent of which tab is visible. In `ace/tui/proc_observer.py:78,270–395`, the half-second observer skips reading an unchanged proc store but still calls `live_session_ids()` and builds the projection before comparing signatures. In `sessions/registry.py:132,290`, each live session with an identity reaches both `ace/hooks/processes.py:49–104` and `core/process_identity.py:15–42,148–178`. Absent Linux procfs, the ordinary path invokes `ps -o stat=`, `ps -o lstart=` and `sysctl -n kern.boottime`. The Mac had one session with a recorded identity. One eight-second child probe caught 11 identifiable boot-time subprocesses under the TUI. These very short processes are easy to miss.

I tested the three-command path against a read-only in-process probe using `proc_pidinfo(PROC_PIDTBSDINFO)` for status and start second and `sysctlbyname("kern.boottime")` for boot second. Both produced the same live flag and seconds for four live PIDs. On the same machine, two batches of 20 checks of the sampler’s own PID took 7.20 and 7.27 ms of parent-plus-child CPU per check with subprocesses. Two batches of 2,000 native probes took about 0.0025 ms per check using Python ctypes. That models roughly **1.4 percentage points of one core** for one session checked twice per second. This is a microbenchmark of the probes, excluding the wider session scan and UI. The TUI has other costs.

Use typed Darwin definitions from the platform SDK (`sys/proc_info.h`, `sys/proc.h`) behind the shared Rust binding. Keep the existing persisted token format and distinguish missing, inaccessible, zombie, recycled and indeterminate PIDs. Preserve the separate service boot-session UUID convention. Do not copy raw struct offsets or cache “alive” from one poll into a destructive decision. Check old tokens, timezone/DST transitions, process exit during lookup, permission errors and non-Darwin parity before changing cleanup behavior. Keep an OS-probe failure distinct from confirmed death and use the existing command probe for unsupported system calls. Start by testing the observer as a consumer. Reuse immutable projected rows when store, relevant live-session set, pending launches, watches and tail subscriptions permit. A changed log tail or completed proc must still be delivered promptly.

For the remaining UI CPU, profile with `SASE_TUI_TRACE=1` and a fresh TUI, separate self and child CPU, and count work by thread. `ace/tui/actions/_startup_watchers.py` falls back from Linux inotify. Preserve stat tokens, dirty deltas, periodic repair and manual refresh in `actions/event_refresh/_auto_refresh_surfaces.py`. In `actions/_event_countdown.py`, the one-second timer also drives history reconciliation and exact deltas. Gate only demonstrably redundant formatting, warmup scans or nonvisible panel work, then catch up on visibility change. Keep project label revalidation (`decisions:project-labels-never-keys`), active countdowns, badge changes, remote attention, navigation and prompt handling responsive. Disabling refresh or equating lack of recent keystrokes with an invisible terminal would break passive monitoring. I would defer a native event watcher until traces show token probes dominate.

### 4. Avoid doing Git recovery work on clean state

The `checks` burst at 14:42:29 is particularly actionable. `agent_state_refresh` took 32.619 seconds elapsed for 100 examined, 8 already current, 92 unresolved and **0 changed**. The shared Git operation log recorded reset, restore and clean at 2.412, 8.474 and 5.621 seconds, then a 4.069-second repair pull, then another 1.353, 5.708 and 2.808 seconds of cleanup. The two trios total 26.38 seconds of elapsed time. I observed Git children directly under that job. The log’s `tui_git_ops` filename does not establish TUI ownership. This pass was unusually expensive. Five preceding passes ranged from 1.765 to 33.416 seconds. As a cross-check outside the main window, the next refresh at 14:48:01 took 2.18 seconds, and all jobs in that `checks` pass used 15.2 CPU-seconds in exited children versus 45.5 in the main window. Compare complete project rotations.

The two calls are explicit in `agents_sync/_publication_state_repair_service.py:_apply_project_locked`. `agents_sync/_git_sync_ops_payload.py:clean_agents_payload_worktree` restores regenerable paths in a shared checkout. Within the same lock, try skipping the **second** cleanup after a proven clean pull and a strictly read-only plan, starting with successful no-change windows. Preserve `_push_ahead_convergence`, cursor and retry behavior even when nothing changed.

Verify the postcondition under the lock for exactly the managed paths, including index-only changes, deletes, ignored and untracked payloads. Ordinary [Git status](https://git-scm.com/docs/git-status) alone can miss files covered by [Git clean with `-x`](https://git-scm.com/docs/git-clean). The existing protection helper even skips worktree deletions for its own purpose. It cannot directly prove cleanliness. If the check is incomplete, a writer or hook could have touched the tree, or the pass failed, retain full cleanup and protection. Price the proof itself on the large checkout. Avoid changing the publication path, protection rules or ownership to make the benchmark pass. Respect `decisions:agents-sync-publish-only` and `decisions:machine-link-writes-off-primary`.

Also profile `bead_task_triage` separately. Its same-cycle result was 0 gates raised, 814 skipped and 708 suppressed in 17.531 seconds elapsed. An earlier pass raised a gate. Measure per-row presentation, dismissal, snooze, due-time and agent checks before narrowing candidates. Preserve one pending gate per eligible task and sweep stale gates.

### 5. Make the cheap paths genuinely cheap

* **Hooks.** In a 12-second child sample I saw three `stale_running_cleanup` processes and about 0.91 CPU-seconds of their own time. It runs on every 5-second hooks tick plus a 300-second backstop. Seven sibling jobs already have filesystem triggers. Time the three stages in `axe/hook_jobs.py` separately. The monitor path requests `only_monitors=True` in `monitor/store.py:433–477`, but Rust `agent_scan/index/selection.rs` can decode JSON before `record_matches_selection` checks monitor membership. If counters confirm it, push a **conservative** candidate predicate before deserialization. Include unknown and legacy rows and revalidate changed markers. Preserve ordering, limits, supervisor-before-release, monitor holds, direct proc reconciliation and cleanup for disabled projects. A process can die without touching a file. Keep real liveness checks.
* **Wakeups.** In `axe/_lumberjack_core.py:344–375` even the hourly routine sleeps only 100 ms between scheduler checks. Fourteen routines imply up to roughly 140 sleep completions/s while otherwise free. They need not wake that often. Wait interruptibly until the nearest job, five-second status or 30-second metrics deadline with a bounded clock recheck and immediate shutdown wake. Recompute on wake, preserve startup cadence and maintenance/recovery ordering. Measure wakeups as a separate benefit. Even deleting all routine-parent work could save only 38.8 CPU-seconds here. [Apple’s timer guidance](https://developer.apple.com/library/archive/documentation/Performance/Conceptual/power_efficiency_guidelines_osx/Timers.html) explains why needless wakeups also matter on battery.
* **Comments.** Eight recent runs each considered 290 patches, zero mailed. A representative run filtered to seven. In `axe/check_cycles.py:175,265` check the base status before workspace and pending-check lookups. Then profile `ace/patch/__init__.py:find_all_patches`, which parses active and archive files. Cache a verified empty set of mailed candidates across scheduled invocations, keyed on the complete project/file inventory, if parsing dominates. Keep query, lock and pending-state checks fresh once candidates exist. Remote comments can appear without a local edit. Never suppress polling solely on a stable local token when a mailed patch exists.
* **Bob.** In the latest eight minute-tick summaries at 14:43:54, intake alone took 0.88–2.13 seconds elapsed. Target that stage in `sase-bob`, including unchanged-vault work. Keep the authoritative tick, cancellations, gates, harvesting and live updates. The optional short path has a two-second marker check with a one-hour backstop and a 45-second follow period (`src/bob_sase/default_config.yml:113–154`). It spawned only once here. Disabling it could cost a minute or more of responsiveness for a modest and workload-dependent saving.

## What belongs in the Mac profile

Use the existing `home/dot_config/sase/sase_kellys_mbp.yml` in chezmoi. Merge this one contribution into its existing `axe.routines` mapping.

```yaml
checks:
  jobs:
    orphan_agent_scope_reap:
      enabled: false
```

`agent/_scope_sweep_reap.py:228–263` returns `not_linux` before doing any work. The latest Mac run scanned zero scopes. This avoids one interpreter launch per checks pass. A general pre-spawn capability check could eventually replace the override. Leave `agent_scope_teardown` and all other `checks` jobs alone.

I composed the default, Bob, Telegram, shared and Mac AXE layers through `sase.axe.config_backend.compose_axe_config` with core 0.47.4, in memory. Fourteen routines and all six checks declarations remained. There were no diagnostics and only the one enabled field changed. A second experiment verified that adding `hooks.jobs.stale_running_cleanup.run_every: "10s"` leaves its checks counterpart untouched. **Do not ship that second change by default.** It trades slower dead-claim recovery for roughly half as many fast sweeps in the best case. A due time is a minimum, rounded to a later tick plus runtime and backlog. If emergency relief is needed, test that isolated knob with a killed-runner fixture and explicit acceptance of the delay. Avoid resizing the whole routine.

| Keep on the Mac | Reason and possible later refinement |
|---|---|
| `agent_waits`, `launch_admission`, recovery and publication | Local ownership, approved launches and real deadlines. Keep the two-second response paths. |
| `sidecar_sync`, `usage`, housekeeping | Sync includes waiter hints, conservative primary fast-forwards, pending goal publication and repair. Usage feeds local pacing. Retention matters on small disks. Preserve bounded backstops and look for repeated unchanged work. |
| Gateway, receiver, outbound Telegram, both Bob routines, all TUI tabs | They are part of the selected Mac workflow. Reducing agent concurrency does little to these costs. Keep the overlay’s two-agent limit during testing. |
| PR and issue mirroring | All ten instances were no-ops in this window. PR adoption writes a local ProjectSpec. Only consider centralizing issue polling after proving the always-on machine covers every relevant project, publishes promptly to the Mac and handles outages. The measured cost is small relative to recovery. |

The additional `run_every`, `refresh_docs` and `ci_watch` routines already live in the Athena overlay. A new laptop mode, an OS-wide disable list, a persistent interpreter pool, or replacing local operation with a server dependency would add risk before addressing the measured costs.

## Adjustments to the brief and acceptance tests

1. **Define success in CPU-seconds per awake minute, split by owner.** The screenshot is motive and context. Use three matched 30-minute windows on the same revision, power source, project set, history size and active-agent count, alternating baseline and candidate. Include a capture spanning an hourly boundary. Compare service alone, a parked TUI on Agents and Services, and a scripted active session with sync, launch, gate, cancellation and a completed wait. Include one run on battery, one sleep/wake and one disconnect/reconnect. Do not stop a working service or user TUI to obtain an unapproved comparison. Pair runs with the same due jobs and report variation and worst bursts.
2. **Suggested targets, subject to the healthy baseline.** Seek at least 25% less combined CPU in paired quiet runs beyond noise and no worsening of the active workload. Aim for the existing `docs/contribute/perf-runbook.md` idle budgets of <0.4 core combined, TUI <0.1 core and <25 job starts/minute. Report plugin and builtin starts separately. The older spawn-floor arithmetic predates several current recovery jobs. Treat it as a diagnostic, never an incentive to turn off useful checks. Record footprint, compression, swap deltas, package wakeups, token misses, rows decoded and git operations. Compare stacks with [Apple CPU Profiler](https://developer.apple.com/videos/play/wwdc2025/308/) where available and use uninstrumented runs for the final comparison.
3. **Protect behavior before rollout.** Exercise clean, dirty, ignored, deleted, retry, crash and unpushed publication fixtures. Compare old and narrowed recovery reports on the same frozen inputs, then vary boot, holds, PID reuse, missing data, deadlines and cancellations without file changes. Verify no missed or doubled actions, no postponed cleanup beyond existing cadence, exactly one functioning receiver and gateway, same-machine and remote tab freshness, manual refresh and first paint. Check `refresh.auto_tick`, `axe.collect`, watchdog and `SASE_TUI_PERF=1` key-to-paint p95 (existing goal <16 ms). Test both Linux and macOS without inotify, and Linux with it.
4. **Land independently reversible changes.** Shared query, projection and identity behavior belongs in `sase-core` and PyO3 with the revision pin updated before Python callers depend on it (`decisions:rust-core-required`). Keep UI scheduling in Textual and Python I/O in adapters. Use existing suites including `test_idle_cpu_diet_guardrails.py`, `test_process_identity.py`, `test_axe_lumberjack_tick.py`, the epic recovery and triage tests and `test_axe_chop_agent_state_refresh.py`. Restart the appropriate scheduler and TUI processes during an authorized rollout, verify effective configuration and imported versions, and revert the offending change if freshness or ownership regresses. Avoid a global restart during the current service incident.

Source paths above are under SASE `src/sase/` unless qualified. Reviewed SASE `9bbfdd4b73`, core `fdbdf13c`, chezmoi `5acf2cda`, Bob plugin `a6e5caa` and Telegram plugin `a653625`. No vault edits, service changes or deployed configuration changes were made.

## Recommended solution

Proceed. First restore single-instance service health through `sase-26r` and repeat the baseline. Make the narrow recovery reads the main CPU project. Replace the measured Darwin liveness subprocesses and prove a safe clean path for agent-state repair. Follow with targeted hooks, comments and scheduler wakeup reductions, using the measurements to decide how far to go. Keep the Mac overlay limited to the Linux-only reaper unless a separately measured trade is worth the delay. This preserves local launch, recovery, notifications and monitoring while attacking the work that actually consumed CPU.
