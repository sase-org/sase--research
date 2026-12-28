# Reducing SASE CPU Usage on the MacBook (`kellys_mbp`)

**Bead:** `sase-26s` · **Context:** `fleet-4g` (`research:202612/mac_cpu_load_remote_agents.md`,
`image-1.png`) · **Host studied:** `kellys_mbp` (Apple M1, 8 cores, **8 GB RAM**, macOS 26.5)  
**Date:** 2026-12-28

---

## Executive Summary

**Verdict: Strongly recommended — and the opportunity is much larger and cleaner than simply
switching off routines on the MacBook.**

Earlier today (`fleet-4g`), `top` caught SASE on `kellys_mbp` consuming **63% of one core** during a
remote Rust build (46% scheduler/service/jobs + 17% TUI) and **37% of one core** after the build
ended (24% + 13%), alongside **112% of one core** in unattributed very short processes. Fresh
read-only profiling directly on `kellys_mbp` while completely idle (0 running agents, 30 minutes
since the last keypress) measured **74.9% of one core** across SASE processes and their spawned
children over a 30-second window (plus periodic 5-, 15-, and 60-minute spikes that repeatedly hit
120–303 s timeouts), **32.1 job spawns/min**, **56 `git` spawns/min**, and **~1.2–1.4 GB of physical
memory footprint** (808 MB–1.0 GB in `sase tui` alone plus ~420 MB across 18 daemon/routine
processes) on an 8 GB Mac that is already swapping.

The central finding of this investigation reshapes the plan:

1. **Roughly two-thirds to three-quarters of SASE's idle CPU on the MacBook is NOT healthy
   automation that needs to be traded away — it is caused by concrete bugs, macOS `/proc`-absence
   penalties, and unbounded polling loops that should be fixed in shared code** (`sase`,
   `sase-core`, `sase-telegram`).
2. **A smaller but meaningful remainder (~10–20% core including 5m/15m/60m spikes, plus ~120–150 MB
   RAM) comes from fleet-duplicate GitHub/sidecar polling and Linux-only checks** that `athena`
   already executes 24/7 for the exact same 5 enabled projects (`dev`, `fleet`, `roost`, `bob-cli`,
   `sase`) and that can be disabled or slowed on `kellys_mbp` **without sacrificing first-class
   SASE citizenship**.
3. **One architectural prerequisite blocks clean MacBook routine trimming today:** `sase-core`'s
   routine config schema (`LUMBERJACK_KEYS`) has **no routine-level `enabled` key**, and
   `Orchestrator.run()` spawns a dedicated ~24 MB Python process for every configured routine **even
   when all of its jobs are disabled**. Adding routine-level `enabled: false` and zero-enabled-job
   skipping in `sase-core` (`decisions:rust-core-required`) and `Orchestrator` unlocks both CPU and
   memory reclamation cleanly.

Executing the recommended four-phase plan should cut idle SASE CPU on `kellys_mbp` from
**~37–75% of one core** down to **< 5–8% of one core** (**~85–90% reduction**), cut job spawns from
**32/min** to **< 6–8/min**, eliminate the **~360/min TUI `fork()` storm**, and cut SASE's memory
footprint by **~500–700 MB** — while keeping local `sase tui`, local agents, local Bob `@mac`
dispatch, Obsidian `gateway`, and `sase_mac_bot` (`decisions:one-telegram-bot-per-machine`)
first-class.

---

## 1. Empirical Baseline: Where SASE CPU Actually Goes on `kellys_mbp`

### 1.1 Context from `fleet-4g` (`image-1.png`)

`fleet-4g` measured `kellys_mbp` on 2026-12-28 between 14:01 and 14:12 EST:

| Source | Build running | Build gone | Notes |
| --- | ---: | ---: | --- |
| `kernel_task` (swapping, memory compression) | 126% | 32% | Driven by 8 GB RAM pressure |
| SASE scheduler, service, and their jobs | **46%** | **24%** | 14 routines + frequent job spawns |
| SASE TUI (`sase tui`) | **17%** | **13%** | One open idle `sase tui` |
| Not attributed (very short processes) | 112% | — | Short `ps`, `sysctl`, `git`, `bob`, `sase_job_*` spawns missed by `top` |

### 1.2 Live Idle Measurements on `kellys_mbp` (14:47–14:52 EST, 0 Running Agents)

We collected five read-only datasets directly from `kellys_mbp` (`sase 0.19.0`, `sase-core-rs
0.47.4`, `sase-bob 0.1.0`, `sase-telegram 0.4.40`, `sase-github 0.2.26`, 5 enabled projects: `dev`,
`fleet`, `roost`, `bob-cli`, `sase`):

#### A. Cumulative CPU of Long-Lived SASE Processes (~40 min Uptime)

| Process | PID | Elapsed | Cumulative CPU | Sustained % Core | RSS / Footprint | Status / Root Cause |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `sase -p tui --restart-service` | 51558 | 40:21 | `5:06.10` | **12.6%** | **807.9 MB** (1.0 GB peak) | 360 forks/min (`ps`/`sysctl`), 2 Hz proc rebuild, 1 Hz polling, 22.5k gen-0 GCs |
| `sase_job_tg_inbound --receiver` (orphan!) | 30620 | 48:11 | `1:32.03` | **3.2%** | 21 MB | `PPID=1` orphan fighting PID 54176 over `sase_mac_bot` (`409 Conflict` loop) |
| `sase_job_tg_inbound --receiver` (managed) | 54176 | 39:43 | `1:11.89` | **3.0%** | 21 MB | Fighting orphan PID 30620 (`409 Conflict` + `asyncio.run` per poll) |
| `sase service run` | 52835 | 40:07 | `0:54.26` | **2.3%** | 30 MB | 1 Hz reconcile exception loop on dead `gateway` proc -> **70.9 MB `host.stderr.log`** |
| `sase_gateway` (orphan!) | 87376 | 5:24:02 | `0:00.09` | 0.0% | 4 MB | `PPID=1` orphan holding `127.0.0.1:7629` -> causes `gateway` crash-loop (9 restarts) |
| 14× `sase axe routine run <name>` + `scheduler` | various | 39:35 | `2:59.89` | **7.6%** | **~340 MB** | 10 Hz `time.sleep(0.1)` loops + 5 s `status.json` writes + 2 s/5 s tick boilerplate |
| **Subtotal (long-lived processes only)** | — | — | **`11:44.26`** | **~28.7%** | **~1.22 GB** | **Before counting a single spawned job or child `git`/`bob` process** |

#### B. 30-Second Live Attribution (0.25 s `ps` Sampling — Long-Lived + Spawned Jobs)

Over a quiet 30.0 s window (0 agents running), sampled CPU totaled **74.9% of one core**:

| Group | % Core (30 s window) | CPU-s | Spawns/min | Notes |
| --- | ---: | ---: | ---: | --- |
| `job:epic_rearm` | **11.0%** | 3.30 s | 2.0 (1/60 s) | ~5.5% sustained; re-evaluates `epic_zombie_deferred=1` every 60 s |
| `proc:sase_tui` | **10.8%** | 3.25 s | — | 12.6% over 40 m; Thread 3 alone burned `2:00.41` (`1:16.51` kernel `STIME`) |
| `job:epic_liveness` | **8.6%** | 2.59 s | 2.0 (1/60 s) | ~4.3% sustained; rescans 5 projects / `unknown=57` every 60 s |
| `job:escalation_chop` | **8.3%** | 2.50 s | 2.0 (1/60 s) | ~4.2% sustained; rescans 5 projects / `dev-2d` every 60 s |
| `proc:telegram_receiver` (×2 fighting) | **5.2%** | 1.56 s | — | 6.2% over 40 m; duplicate `getUpdates` `409 Conflict` storm |
| `job:stale_running_cleanup` | **3.3%** | 1.00 s | 10.0–12.0 | Runs every 5 s in `hooks`, 100% `no_op` |
| `job:comment_checks` | **3.1%** | 0.93 s | 2.0 (1/60 s) | 100% `no_op` (`mailed=0`) across 290 Patches |
| `job:sidecar_auto_sync` + `child:git` | **4.7%** | 1.40 s | 2.0 + **55.9 git/m** | Runs every 30 s; `tui_git_ops.jsonl` shows repeated `git fetch` across clones |
| `bob_dispatch` + `child:bob` | **~4.3%** | 1.30 s | 1.0 + **16.0 bob/m** | Spawns `bob` CLI every 60 s, 91% `no_op` |
| `proc:service_host` | **2.3%** | 0.70 s | — | Spinning on `gateway` settlement error |
| 14 idle `routine:*` processes | **~6.1%** | 1.85 s | — | `hooks` 1.4%, `waits` 0.9%, `bob_dispatch_lane` 0.8%, `agent_waits` 0.7%, `launch_admission` 0.7%, … |
| `job:agent_auto_restart` + `tg_outbound` + others | **~2.9%** | 0.88 s | 6.0 | `max_quiet` backstop re-fires |
| *(Incidental non-SASE: tmux `tm-sessions`)* | *(3.0%)* | *(0.89 s)* | *(22–24/m)* | *Shell status-bar helper in tmux, not SASE core* |

#### C. Periodic 5 m / 15 m / 60 m Spikes Missed by Any Short Window

Inspecting the last 10 non-skipped runs under `~/.sase/axe/lumberjacks/*/chops/*/runs/` on
`kellys_mbp` reveals heavy periodic bursts and timeouts:

| Routine / Job | Cadence | Avg Wall | Max Wall | Recent Statuses | Why It Hurts on `kellys_mbp` |
| --- | --- | ---: | ---: | --- | --- |
| `checks/bead_task_triage` | 5 min | **65.0 s** | **302.7 s** | 7 ok, **2 timeout**, 1 fail | Scans 814 skipped / 708 suppressed beads across 5 projects every 5 m |
| `checks/agent_state_refresh` | 5 min | **19.4 s** | 42.6 s | 9 ok, 1 no_op | Runs `git clean -fdx`, `git pull --rebase`, `git checkout --` on 16k-file `sase--agents` (`changed=0`) |
| `checks/plugins_required` | 5 min | **17.9 s** | 51.3 s | **10 no_op** | Re-checks 5 projects' `plugins.required` every 5 m |
| `checks/pr_submitted_checks` | 5 min | **10.8 s** | 37.4 s | 10 ok | Launches 7 remote `cl_submitted` checks duplicating `athena` |
| `checks/orphan_agent_scope_reap` | 5 min | 0.8 s | 1.5 s | **10 no_op** | **Linux systemd-only**; impossible to match anything on macOS |
| `external_mirror/*` (10 jobs) | 15 min | 1–91 s | **888.8 s** | 98 no_op, **2 fail** | Duplicates `athena` GitHub issue/PR mirroring for all 5 repos |
| `housekeeping/artifact_link_backfill` | 60 min | **104.0 s** | **202.9 s** | 9 ok, 1 running | Re-reduces 3,177 bead/link streams on laptop; `athena` already runs it |
| `housekeeping/artifact_run_prune` | 60 min | **51.9 s** | 106.6 s | 9 no_op, 1 running | Scans 235 local `ace-run` dirs every hour |
| `housekeeping/bead_stale_cleanup` | 60 min | 16.1 s | **129.6 s** | 9 no_op, **1 timeout** | Hit 120 s timeout |
| `housekeeping/footprint_fold` | 60 min | 16.5 s | **129.5 s** | 9 no_op, **1 timeout** | Hit 120 s timeout |

#### D. TUI Forensics (`sase tui` PID 51558)

- **Thread CPU (`ps -M -p 51558`, 40 m uptime):**
  - Thread 1 (main event loop): `1:40.13` (`1:06.53` user + `0:33.60` sys) = **4.1% core**
  - Thread 3 (`ProcObserver`): **`2:00.41`** (`0:43.90` user + **`1:16.51` sys**) = **5.0% core**
  - 12 asyncio default-executor worker threads: `~1:25` combined = **3.5% core**
- **3 s `sample 51558` active (non-sleep) top-of-stack:** `_PyEval_EvalFrameDefault` (80),
  **`_xzm_foreach_lock` in `libsystem_malloc.dylib` (44)**, `poll` (24), `read` (19),
  **`__fork` in `libsystem_kernel.dylib` (18)**, `PyObject_GenericGetAttr` (16).
- **12 s direct-child capture (`ps` @ 50 ms on PID 51558):** caught **8 direct child spawns**
  (`sysctl`, `ps`, `ps`, and 5 in-flight `(python3.12)` forks) while the TUI sat completely idle.
- **GC & memory (`~/.sase/logs/tui_stalls.jsonl`):** `Physical footprint: 807.9 MB` (peak `1.0 GB`)
  with only 2 loaded agents (`agent_row_count: 2` in `tui_startup.jsonl`); **22,558 gen-0 GC
  collections** and **2,044 gen-1 collections** in 40 minutes (**~5 gen-0 GCs/sec while idle**);
  `rss_bytes`, `vmswap_bytes`, and `major_faults` all report `null` on macOS (Linux `/proc` paths).

---

## 2. Critique of the Plan & Justified Requirements Adjustments

### 2.1 Is This a Good Idea?

**Yes — emphatically.** Sustained 37–75% single-core burn plus 1.2–1.4 GB RAM usage on an 8 GB M1
MacBook directly degrades battery life, fan/thermal headroom, SSD swap wear (already ~400 GB/day
before the November mitigations in `fleet/mac/busy-processes-2026-11-26.md`), and interactive
responsiveness. Even more importantly, SASE's own `docs/contribute/perf-runbook.md` ("Idle-host CPU
diet") sets an idle budget of `< 0.4 cores`, `< 25 spawns/min`, and `< 10%` idle TUI CPU — and
`kellys_mbp` is currently breaching **all three budgets** while doing zero agent work.

### 2.2 Where a Naive Implementation Would Go Wrong

If someone approached `sase-26s` primarily as a **MacBook config-trimming exercise** ("turn off a
bunch of routines in `sase_kellys_mbp.yml`"), four serious mistakes would happen:

1. **Disabling routines wouldn't touch the 11–17% TUI CPU burn.** The TUI's biggest idle cost is
   `ProcObserver` forking `ps` and `sysctl` 360 times/min from an 808 MB process plus 1 Hz
   countdown/terminal polling.
2. **Disabling jobs in `sase_kellys_mbp.yml` today still leaves all 14 routine Python processes
   running.** Because `sase-core` has no routine-level `enabled` field and `Orchestrator.run()`
   spawns every routine unconditionally, disabling every job inside `external_mirror`, `comments`,
   or `bob_dispatch_lane` still wastes ~24 MB RAM and a 10 Hz sleep loop per routine.
3. **Disabling `gateway` or `telegram_receiver` to stop their 7.5% CPU would break first-class
   citizenship** (and violate `decisions:one-telegram-bot-per-machine`), when that 7.5% is purely a
   reconcile-exception bug plus macOS orphan leaks.
4. **Blindly disabling `bead_task_triage` on `kellys_mbp` would silently break Bryan's explicit
   Mac-only notification rule!** `chezmoi`'s `sase.yml` (`quiet-beads`) and `sase_kellys_mbp.yml`
   (`announce-beads`) deliberately configure the MacBook as **the only machine that announces beads
   with toast + `Glass.aiff`**. Because SASE notifications and gates are machine-local (not synced
   across machines), turning off `bead_task_triage` on `kellys_mbp` without Bryan opting out would
   silence his Beads inbox on the Mac.

### 2.3 Justified Requirements Adjustments (Explicit Call-Outs)

We recommend five concrete adjustments to the task requirements before planning:

| # | Adjustment | Why It Is Justified |
| --- | --- | --- |
| **R1** | **Track RAM / physical footprint alongside CPU time** | On an 8 GB M1 Mac, SASE's ~1.2–1.4 GB footprint feeds macOS memory compression and swap (`kernel_task`: 32–126% CPU). Killing unnecessary ~24 MB routine processes and shrinking the 808 MB TUI cuts *both* SASE CPU and `kernel_task` CPU. |
| **R2** | **Treat live macOS service/orphan bugs as P0 prerequisites before any config disabling** | Fixing the `host_state.py` settlement crash loop, macOS daemon orphan cleanup, and `sase-telegram` `409 Conflict` storm immediately recovers ~7.5% CPU and 71 MB of stderr churn while *improving* MacBook reliability. |
| **R3** | **Add native routine disablement (`axe.routines.<name>.enabled: false` + skip zero-enabled-job routines) in `sase-core` and `Orchestrator`** | Required by `decisions:rust-core-required` and `orchestrator.py:424` so MacBook routine config overrides actually eliminate routine processes and RAM instead of spawning empty 10 Hz supervisors. |
| **R4** | **Adopt an explicit "Fleet-Singleton vs. Machine-Local" ownership split** | Codifies what "first-class citizen" means: `kellys_mbp` keeps every local capability (TUI, local agents, local Bob `@mac` dispatch, Obsidian `gateway`, `sase_mac_bot`, local disk hygiene), while `athena` (which enables all 5 of the Mac's projects plus 9 more, 24/7) owns global GitHub mirroring and shared-repo sweeps. |
| **R5** | **Define an explicit idle MacBook acceptance budget** | Gives verification a falsifiable bar: idle TUI `< 3%` CPU and `< 400 MB` footprint; idle scheduler/service/jobs `< 5%` sustained CPU and `< 8` job spawns/min; `0` TUI `ps`/`sysctl` forks/min; `0` orphan daemons; `0` crash loops. |

```mermaid
---
title: "How should each MacBook SASE workload be handled?"
accTitle: "Decision routing for MacBook SASE workloads"
accDescr: "Three questions route each SASE CPU source to a shared code fix, Mac-only disablement, fast local retention, or a wider Mac cadence."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 220
---
flowchart TD
  Q1{{"`**Bug or wasteful poll?**`"}}
  Q2{{"`**Fleet-wide on athena<br/>or Linux-only?**`"}}
  Q3{{"`**Needs fast local<br/>Mac latency?**`"}}
  FIX["`**Fix in shared code**<br/>TUI forks, waits trio, loops`"]
  OFF["`**Disable on Mac**<br/>Mirrors, comments, scope reap`"]
  KEEP["`**Keep fast on Mac**<br/>TUI, telegram, gateway, waits`"]
  SLOW["`**Widen cadence**<br/>Sidecar sync, usage, cleanup`"]
  Q1 ==>|Yes| FIX
  Q1 -->|No| Q2
  Q2 -->|Yes| OFF
  Q2 -->|No| Q3
  Q3 -->|Yes| KEEP
  Q3 -->|No| SLOW
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2,Q3 decision
  class FIX focus
  class OFF,KEEP,SLOW outcome
```

*Figure 1. Route every measured MacBook SASE CPU source through three questions: fix bugs and
wasteful polling in shared code first, disable only fleet-duplicate or Linux-only jobs on
`kellys_mbp`, and keep machine-local workloads running at fast or widened cadences so the MacBook
stays a first-class SASE citizen.*

---

## 3. Part I — General Optimizations & Bug Fixes (All Machines + macOS)

These fixes belong in shared code because they eliminate wasted CPU on every machine (especially
macOS) without removing any functionality.

### 3.1 Eliminate the macOS `fork()` Storm in Process Liveness & `ProcObserver` (~6–9% TUI CPU + Unattributed Short-Process CPU)

**Root cause (code-verified):**

1. `ProcObserver._thread_main()` (`src/sase/ace/tui/proc_observer.py:75, 269`) wakes every **`0.5 s`**
   and unconditionally calls `_build_snapshot()` -> `live_session_ids()` ->
   `sase.sessions.registry.live_sessions()` (`src/sase/sessions/registry.py:132`).
2. For every file in `~/.sase/sessions/*.json`, `_record_is_live()` calls:
   - `is_process_running(pid)` (`src/sase/ace/hooks/processes.py:55-103`) -> tries `/proc/{pid}/status`
     -> fails on macOS -> spawns **`ps -o stat= -p <pid>`**!
   - `process_identity_token(pid)` (`src/sase/core/process_identity.py:34-52, 148-179`) -> tries
     `/proc/{pid}/stat` -> fails on macOS -> spawns **`ps -o lstart= -p <pid>`** AND calls
     **uncached** `current_boot_id()` -> spawns **`sysctl -n kern.boottime`**!
3. That executes **3 subprocess `fork()`+`exec()` calls per session every 0.5 s** (= **360
   forks/min** for 1 session!) inside an **808 MB, 25-thread TUI process**. On macOS, `fork()` in a
   multi-threaded process acquires all malloc zone locks (`_xzm_foreach_lock`, 44 samples in 3 s)
   and duplicates page tables (`__fork`, 18 samples in 3 s), causing Thread 3 to burn `2:00.41`
   (`1:16.51` kernel `STIME`) in 40 minutes. The same `ps` + `sysctl` path is also hit by
   `machine_capacity_report()` (`src/sase/core/runner_slots/_scan.py:41`) and
   `stale_running_cleanup` (`hooks`, every 5 s).
4. Worse, `ProcObserver._build_snapshot()` rebuilds all ~100 `ObservedProc` dataclasses and calls
   `_local_datetime()` (`to_local()` -> timezone config lookup) **~600 times/second** even when
   `_store_rows()` returned the unchanged cached list! That churn drives a large fraction of the
   TUI's **~5 gen-0 GC collections/second** (`22,558` in 40 m).

**Benchmark verified on `kellys_mbp` (Apple M1, macOS 26.5):**

Replacing `sysctl` + `ps` on macOS with direct `ctypes` calls into `/usr/lib/libSystem.B.dylib`
(`sysctlbyname("kern.boottime", ...)` and `proc_pidinfo(pid, PROC_PIDTBSDINFO=3, ...)` which returns
both `pbi_status == SZOMB (5)` and `pbi_start_tvsec` in a single syscall):

- **Direct `ctypes` (`sysctlbyname` + `proc_pidinfo`):** `3.58 ms` for 1,000 calls = **`0.0036 ms/call`**
  (exact second-level parity with `sysctl` and `ps`, **zero `fork()`/`exec()`**).
- **Subprocess pair (`sysctl` + `ps`) from a tiny empty Python process:** `7.17 ms/call` (**~2,000×
  slower**, and far heavier from an 808 MB multi-threaded TUI).

**Concrete fixes:**

- **F1a — Native macOS `ctypes` process/boot identity + boot-ID caching:**
  - In `src/sase/core/process_identity.py`: cache `_darwin_boot_seconds()` / `current_boot_id()` for
    process lifetime (`@functools.lru_cache(maxsize=1)` — boot time never changes without reboot),
    and implement `_darwin_boot_seconds()` via `sysctlbyname("kern.boottime")` and
    `_darwin_process_start_ticks(pid)` via `proc_pidinfo(pid, PROC_PIDTBSDINFO)` (falling back to
    subprocess only if `libSystem` lookup fails).
  - In `src/sase/ace/hooks/processes.py`: replace `_ps_process_state(pid)` on macOS with the same
    `proc_pidinfo(pid, PROC_PIDTBSDINFO)` zombie check (`pbi_status == SZOMB`).
  - *(Note: per `decisions:rust-core-required`, OS `/proc`/Darwin liveness plumbing is explicitly
    Python-side today per `sessions/registry.py`'s docstring, so Python `ctypes` lands immediately
    with no `sase-core-rs` pin bump; moving it into `sase-core` later is optional if non-Python
    frontends ever need it.)*
- **F1b — Short-circuit & cache `ProcObserver` (`src/sase/ace/tui/proc_observer.py`):**
  - Stat `~/.sase/sessions` mtime alongside `probe_procs_token(proc_store_path())`. When neither
    `procs.jsonl` nor `~/.sase/sessions` changed AND there are no active procs, watched procs, or
    live tail subscriptions, skip `_build_snapshot()` completely (returning without allocating a
    single `ObservedProc`!).
  - Cache `ObservedProc` conversions keyed by `(proc_id, proc.status, proc.updated_at/finished_at,
    session_live)` instead of re-parsing ISO timestamps and calling `to_local()` 600×/sec.
  - Use adaptive polling: keep `0.5 s` while any proc is active/watched or tailed; back off to
    `5.0 s` when completely idle (waking immediately via `self._stop` / nudge `Event` on
    `request_poll()`!).

### 3.2 Fix Live Service-Host Spin Loop & macOS Orphaned Daemons (~7.5% CPU + 71 MB Disk Churn)

**Root cause (code-verified):**

1. **Service-host 1 Hz exception spin (`src/sase/service/host_state.py:135-144` &
   `host_exits.py:72`):**
   ```python
   for name, running in list(self._children.items()):
       return_code = running.process.poll()
       if return_code is None:
           continue
       self._settle_exit(name, running, return_code, config=config, state=state)
       del self._children[name]
   ```
   When `gateway` exits with code 1 and `stale_running_cleanup` (running every 5 s in `hooks`)
   terminalizes its proc row to `"error"` before `service_host`'s next 1 s tick, `begin_proc_settlement()`
   raises `invalid proc "j1jwgn7e3n8f": cannot begin settlement for terminal status "error"`. That
   exception aborts `_observe_exits()` **before `del self._children[name]`**, skips
   `_reconcile_desired()`, and repeats **every 1.0 s forever** — burning **2.3% CPU** and growing
   `~/.sase/service/host.stderr.log` to **70.9 MB**!
2. **Orphaned macOS daemons (`sase_gateway` PID 87376 + `sase_job_tg_inbound` PID 30620):**
   `host_spawn.py:137` launches service procs with `start_new_session=True`. On Linux, systemd's
   cgroup kills surviving grandchildren; on macOS, `launchctl bootout` / `sase service restart`
   (already flagged in `fleet/mac/sase-service-and-cargo-profile-2026-11.md`) leaves daemon children
   alive with `PPID=1`. When the new service host starts, `sase_gateway` crash-loops on
   `Address already in use (127.0.0.1:7629)` and two `telegram_receiver` instances ping-pong
   Telegram's `getUpdates` with `telegram.error.Conflict` (**5.2–6.2% sustained CPU**).
3. **`sase-telegram` receiver inefficiency (`sase_tg_inbound.py:529`, `telegram_client.py:46`):**
   - No single-instance lockfile for `telegram_receiver`.
   - `telegram.error.Conflict` is not classified specially in `degraded.py`, so both processes log
     full tracebacks and retry every fixed backoff interval forever.
   - `telegram_client.get_updates()` calls `asyncio.run(coro)` on every poll — constructing and
     tearing down a fresh asyncio loop and HTTP/TLS connection pool on every single long-poll!

**Concrete fixes:**

- **F2a (`src/sase/service/host_state.py` & `host_exits.py`):** Always remove the reaped child from
  `self._children` (use `try ... finally: self._children.pop(name, None)`), and treat an
  already-terminal proc row in `_settle_exit` as idempotent (skip `begin_proc_settlement` /
  `finish_proc` when the store already recorded a terminal state, still running
  `decide_service_restart`!). Also prevent `stale_running_cleanup` from racing a live `service-host`
  supervisor over its own child proc rows.
- **F2b (`src/sase/service/platform_managers.py` & `host_spawn.py`):** Fix macOS `sase service
  restart` to use `launchctl kickstart -k` (or wait for full unload before bootstrap, per
  `fleet/mac/sase-service-and-cargo-profile-2026-11.md`), write/check per-service-proc PID files
  before launch so a surviving orphan from a previous host is terminated cleanly before spawning a
  replacement, and stop `host.stderr.log` unbounded growth (rate-limit identical reconcile errors
  and rotate `host.stderr.log`).
- **F2c (`sase-telegram`):** Add an `fcntl.flock` single-instance lock for `--receiver`, handle
  `telegram.error.Conflict` with exponential backoff (up to 60 s) + a single degraded alert instead
  of tight traceback spam, and reuse one persistent event loop + `httpx` client across `get_updates`
  polls.
- **Immediate operator cleanup on `kellys_mbp` (day-0):** Kill orphan PIDs `87376` (`sase_gateway`)
  and `30620` (`sase_job_tg_inbound`), truncate the 70.9 MB `host.stderr.log`, and run
  `launchctl kickstart -k gui/$(id -u)/sh.sase.service`.

### 3.3 Optimize the `waits` Trio (`epic_rearm`, `epic_liveness`, `escalation_chop`) (~14% Sustained Core Idle)

**Root cause (code-verified):**

All three jobs run inside `waits` with `run_every: "60s"`, **no `fs` trigger**, and **no input
change-token short-circuit**, burning **3.6–4.9 s wall (2.5–3.3 s CPU) EACH every single minute** on
an idle host — **~8.4 CPU-seconds every 60 s (~14% of one core continuously!)**:

- `sase_chop_epic_rearm.py`: Designed as a **post-reboot fallback** for dead previous-boot waiters,
  yet runs every 60 s forever even days after boot! On `kellys_mbp` it re-scans 11 projects / 8
  waiters and re-evaluates `epic_zombie_deferred=1` every minute (`3.89 s`).
- `sase_chop_epic_liveness.py`: Calls `enabled_project_store_snapshots()`, `project_activation()`,
  and `load_zombie_report(project)` across all 5 projects every 60 s (`3.63 s`), re-evaluating 57
  unchanged `unknown` historical epics every minute — even though its own `_SETTLEMENT_GRACE_SECONDS`
  is **120 s**!
- `sase_chop_escalation_chop.py`: Calls `collect_stranded_work_input(project)` +
  `reduce_stranded_work(facts)` across all 5 projects every 60 s (`3.57 s`) just to re-skip the same
  cross-machine beads (`gh_bbugyi200__dev/dev-2d: last-turn artifacts unavailable`, whose local run
  artifacts live on `athena`, not `kellys_mbp`).
- All three return `status: "success"` instead of `no_op` when 0 submissions/notices happen, masking
  their idle waste in `sase axe routine status`.

**Concrete fixes:**

- **F3a — Add `fs` triggers + change-token short-circuits + sane cadences in `default_config.yml`:**
  - `epic_rearm`: Watch `projects/*/artifacts/.ace_refresh_pulse` (or keep a `boot_id` completion
    stamp in `epic_rearm_state.json`); once all previous-boot waiters for `current_boot_id` are
    settled or classified and no live waiters exist, skip in `< 5 ms` (and widen `run_every` /
    `max_quiet` from `60s` -> `10m`!).
  - `epic_liveness`: Widen `run_every` from `60s` -> `5m` (consistent with its 120 s settlement
    grace), gate on an `fs` trigger watching `projects/*/artifacts/.ace_refresh_pulse` + bead-store
    change token with `max_quiet: 10m`, and persist per-project `(beads_head_sha, index_mtime_ns)`
    in `epic_liveness_cursor.json` so unchanged projects skip `load_zombie_report()` entirely!
  - `escalation_chop`: Widen `run_every` from `60s` -> `5m`, gate on `escalation_ledger` +
    `*/artifacts/.ace_refresh_pulse` with `max_quiet: 10m`, skip unchanged projects via
    `(beads_head_sha, index_mtime_ns, ledger_mtime_ns)`, and cache negative `"last-turn artifacts
    unavailable"` lookups keyed by `(project, bead_id, bead_updated_at)` so cross-machine beads like
    `dev-2d` are not re-probed every tick.
- **F3b — Honest `no_op` reporting:** Emit `reason="nothing_actionable"` (`status: no_op`) when all
  three jobs produce 0 submissions, 0 reconciles, and 0 notices so `sase axe routine status` reflects
  reality.

### 3.4 Scheduler & Routine Loop Diet + Routine-Level Disablement (~7–9% CPU + ~200 MB RAM)

**Root cause (code-verified):**

1. **No routine-level `enabled: false` and no zero-job skip:**
   - `sase-core/crates/sase_core/src/axe_chop/config.rs:32-42` (`LUMBERJACK_KEYS`) omits `"enabled"`.
   - `src/sase/axe/orchestrator.py:424` spawns `sase axe routine run <name>` for every entry in
     `self.config.lumberjacks` even if every job in that routine has `enabled: false`.
2. **10 Hz busy-polling across 14 Python processes (`src/sase/axe/_lumberjack_core.py:369-371`):**
   ```python
   while self._running:
       self.scheduler.run_pending()
       time.sleep(0.1)
   ```
   Every routine wakes **10 times/second** (140 wakeups/sec across 14 processes), even `housekeeping`
   (3600 s interval) and `external_mirror` (900 s interval)!
3. **5-second `status.json` disk churn (`_lumberjack_core.py:345`):**
   `self.scheduler.every(5).seconds.do(self._update_status)` rewrites 14 `status.json` files every
   5 s (**168 disk writes/min**), and every tick in `_lumberjack_tick.py` allocates a brand-new
   `ThreadPoolExecutor`, runs `_recover_pending_batches()` (importing `sase.agent.launcher`),
   `finalize_launched_chop_runs()`, `refresh_project_display_snapshot()`, and writes
   `tick/context.json`, `status.json`, and `metrics.json` — every **2 seconds** for `agent_waits`,
   `bob_dispatch_lane`, and `launch_admission`!

**Concrete fixes:**

- **F4a — Routine-level `enabled: false` + skip empty routines (`sase-core` + `sase`):**
  Per `decisions:rust-core-required`, add `"enabled"` (boolean, default `true`) to `LUMBERJACK_KEYS`
  and `config/axe.rs` in `sase-core`, ratchet `sase-core-revision.txt`, and update
  `Orchestrator.run()` (`src/sase/axe/orchestrator.py:424`) to skip spawning any routine whose
  `enabled` is `false` OR that has zero enabled jobs (writing a static `"disabled"` status marker so
  the TUI Services tab displays it cleanly).
- **F4b — Event-driven sleep in `_lumberjack_core.py`:** Replace `time.sleep(0.1)` with a
  `threading.Event.wait(timeout=min(scheduler.idle_seconds, 30.0))` signaled from `_handle_shutdown`
  (cutting 140 wakeups/sec -> `< 1` wakeup/sec!).
- **F4c — Reduce idle tick & status-file churn:**
  - Change `_update_status` heartbeat cadence from `5 s` -> `30 s` (still writing immediately when
    a tick actually spawns a job or changes state).
  - In `_lumberjack_tick.py`: run single-job ticks directly without constructing a
    `ThreadPoolExecutor` (or reuse one long-lived pool), skip `tick/context.json` serialization when
    all eligible jobs are skipped by their `fs`/`run_every` triggers (evaluate cheap triggers *before*
    writing `tick/context.json`!), and gate `_recover_pending_batches()` /
    `finalize_launched_chop_runs()` on a cheap directory mtime check.

### 3.5 Additional TUI Idle CPU & macOS Parity Fixes (~4–7% TUI CPU + Memory Reduction)

Beyond `ProcObserver` (Section 3.1), four TUI paths explain the remaining ~4–7% idle CPU and 808 MB
footprint:

1. **1 Hz countdown tick & terminal-agent polling (`_event_countdown.py:13-73`,
   `_loading_refresh_polling.py:292-337`):**
   - Every 1 second on the Agents tab, `_on_countdown_tick()` calls `_update_agents_info_panel()`
     (triggering a Textual repaint for the countdown digit every second even after 30 minutes idle!),
     `_patch_agent_runtime_rows()`, and `_poll_inflight_agent_transitions()`.
   - Even with **0 running agents**, `_poll_inflight_agent_transitions()` calls
     `take_terminal_poll_batch(self)` and spawns an `asyncio.to_thread()` worker **every single
     second** to stat dead terminal agent directories!
   - **Fix:** Skip `_patch_agent_runtime_rows()` when 0 agents are live; run
     `take_terminal_poll_batch` only on the 10 s auto-refresh tick (or every 30 s) when 0 agents are
     in-flight; and throttle cosmetic countdown repaints when idle (`input_age_s > 60s` -> repaint on
     auto-refresh only, or show coarse `~10s` cadence when idle).
2. **macOS `ArtifactWatcher` absence disables the `changes_since` SQLite cursor
   (`_fs_watcher_runner.py:53`, `_surface_tokens/_compare.py:119`):**
   - `ArtifactWatcher.start()` checks Linux `inotify_init1` and always returns `False` on macOS.
   - In `agents_token_reload_kind()` (`_compare.py:119`):
     ```python
     if kinds <= {"index", "pulse"}:
         if not watcher_active:
             return "load"
         return "cursor" if "index" in kinds else "skip"
     ```
     Because `watcher_active` is `False` on macOS, any index or pulse drift bypasses the cheap
     bounded `changes_since` cursor and escalates to a full Tier 1 broad reload (1.8–4.0 s)!
   - **Fix (2-step):**
     - **Immediate (10 lines):** Allow `kinds <= {"index", "pulse"}` with `index` changed to use the
       SQLite `changes_since` cursor **even when `watcher_active` is `False`** (the cursor reads the
       authoritative SQLite index directly, so it does not require `inotify`!).
     - **Follow-up:** Add a macOS native watcher backend (`kqueue`/FSEvents via Rust `notify` crate
       or macOS `FSEvents`) so macOS gets full watcher parity with Linux.
3. **Other idle TUI timers:**
   - `LaunchContextSource._tick()` (`launch_context_source.py:258`): fires every 5 s and
     unconditionally runs `self._broadcast()` (querying widgets across all 3 tabs) even when state
     didn't change and no temporary override is active. **Fix:** Broadcast only when state changed or
     `override is not None`.
   - `EventLoopStallWatchdog` (`_stall_watchdog_config.py:25`): wakes every `0.5 s` and injects
     *two* wakeups into Textual's event loop and message pump (`call_soon_threadsafe` +
     `app.call_later`), preventing the event loop from sleeping deeply. **Fix:** When idle
     (`input_age_s > 30s` and no active workers), back off watchdog poll interval to `2.0 s` (still
     well under the `5.0 s` stall threshold!).
4. **macOS TUI memory visibility & arena trimming (`_gc_telemetry_recorder.py`, `gc_policy.py`):**
   - `GCTelemetry` reads `/proc/self/status` and `/proc/self/stat`, logging `null` for RSS/swap/faults
     on macOS and disabling `GCPolicy`'s swap-pressure awareness. On macOS, `resource.getrusage` /
     `mach_task_basic_info` provides RSS and major faults cleanly; and `malloc_zone_pressure_relief`
     (in `libSystem.B.dylib`) is macOS's equivalent of Linux `malloc_trim`.
   - Before tuning memory blind, run one 15-minute `SASE_TUI_HEAP=1` capture on `kellys_mbp` to
     attribute the `807.9 MB` / `4.07M` allocated blocks (likely Textual widget/DOM caches,
     frozen-generation survivor retention, or artifact/patch caches).

### 3.6 General Optimizations for Heavy Individual Jobs

Even where a job stays enabled on `athena` (or `kellys_mbp`), our MacBook run logs exposed clear
general wins:

- **`checks/orphan_agent_scope_reap`:** Short-circuit in `Orchestrator` / `default_config.yml` or
  `sys.platform != "linux"` (systemd user scopes do not exist on macOS).
- **`checks/bead_task_triage` (avg 65 s, max 302.7 s timeout!):** Cache per-project bead-store
  fingerprint `(beads_head_sha, notifications_mtime, lane_state_mtime)` so unchanged projects skip
  iterating 1,500+ beads in `< 50 ms` instead of 65 s!
- **`checks/plugins_required` (avg 17.9 s, 100% no-op):** Add an `fs` trigger watching
  `sase/sase.yml` + venv `site-packages` metadata (or move from 5 m `checks` to hourly
  `housekeeping`).
- **`comments/comment_checks` (avg 2.6 s every 60 s, 100% no-op):** Add an `fs` trigger on
  `projects/*/*.sase` and `projects/*/*.gp` with `max_quiet: 10m` (or check whether any Patch is
  currently `Mailed` before spawning a subprocess).
- **`hooks/stale_running_cleanup` (12 spawns/min = 3.3% CPU, 100% no-op):** Beyond removing `ps`
  forks via `ctypes`, evaluate a fast in-routine pre-check (if 0 workspace claims exist in
  `*.sase` `RUNNING` blocks and 0 active rows exist in `procs.jsonl`, skip spawning the Python
  subprocess up to `max_quiet: 60s`!). That cuts `stale_running_cleanup` on an idle host from
  **12 spawns/min -> 1 spawn/min**!
- **`sidecar_sync/sidecar_auto_sync` (`56 git/min`!):** `tui_git_ops.jsonl` shows `sdd.clone.fetch`
  running repeatedly against both primary clones and `_10` workspace clones and `sidecar_auto_sync`
  waking every 30 s only to report `backed_off=13`. Add a lightweight in-routine or early-exit
  next-due timestamp check so it doesn't boot Python and load config every 30 s when all 13 targets
  are backed off, and inspect why `sase/repos/plans` is fetched every ~60–120 s.
- **`bob_dispatch/dispatch_tick` (16 `bob` spawns/min, 91% no-op):** When the dispatch ledger has
  0 active Mac-owned requests and `agent-tasks-changed` hasn't moved since the last tick, skip
  spawning `bob` CLI subcommands (`intake_ms=804`, `draft_ms=218`) up to a 5-minute backstop.
- **`housekeeping/footprint_fold` & `bead_stale_cleanup` (120 s timeouts):** Investigate lock
  contention / slow SQLite or bead-store scans causing 120 s timeouts on `kellys_mbp`.

---

## 4. Part II — Complete MacBook Configuration Matrix (`sase_kellys_mbp.yml`)

### 4.1 What "First-Class SASE Citizen" Means on `kellys_mbp`

`athena` is online 24/7 and already has **all 5 of the MacBook's enabled projects** (`dev`, `fleet`,
`roost`, `bob-cli`, `sase`) plus 9 more enabled. Meanwhile, `kellys_mbp` has a distinct, first-class
role:

- **Must keep working natively on `kellys_mbp`:**
  1. Local `sase tui` with fresh local + synced state (Agents, Artifacts, Beads, Services, Procs) and
     local macOS sound/toast alerts.
  2. Launching and supervising local agents (`max_running_agents: 2`), including wait resolution,
     claim/proc cleanup, approved launches, reboot recovery, and outward agent publication.
  3. Local Bob `#agent` dispatch for `mac`-owned tasks (`sase-bob`) and Obsidian gate answering via
     `gateway`.
  4. Mac's own Telegram bot (`sase_mac_bot` via `telegram_receiver` + `tg_outbound`, per
     `decisions:one-telegram-bot-per-machine`).
  5. Local disk/state hygiene (`disk_pressure`, `managed_tmp_reap`, `proc_runtime_sweep`,
     `state_retention`, `notification_store_compact`, `error_digest`) — critical on a 500 GB SSD Mac.
- **Does NOT need to run redundantly on `kellys_mbp`:**
  - Global GitHub polling/mirroring into shared git repos that `athena` already polls 24/7.
  - Linux-only systemd scope reaping.
  - Cross-project historical artifact-link backfill and full `sase--agents` repair sweeps that
    `athena` already performs.

### 4.2 Routine-by-Routine & Job-by-Job Disposition for `kellys_mbp`

| Routine | Current Mac Cadence / Cost | Jobs | Recommendation for `kellys_mbp` | Impact on First-Class Citizenship |
| --- | --- | --- | --- | --- |
| **`external_mirror`** | 15 m · 10 jobs · up to 888 s fail · 100% no-op | `external_issue_mirror` (×5), `external_pr_mirror` (×5) | **DISABLE routine** (`enabled: false`) | **None.** `athena` mirrors all 5 GitHub repos into shared git `beads` / Patches; `sidecar_auto_sync` pulls them to Mac. |
| **`comments`** | 60 s · 2.6 s/run (~2–3% core) · 100% no-op | `comment_checks` | **DISABLE routine** (`enabled: false`) | **None.** `athena` polls PR critique comments; Mac had `mailed=0` on every run. |
| **`bob_dispatch_lane`** | 2 s · 0.8% routine + 24 MB RAM · 100% no-op | `dispatch_lane` | **DISABLE routine** (`enabled: false`) | **Negligible (~30–60 s pickup latency).** `sase_kellys_mbp.yml` itself notes *"bob_dispatch does the same work a minute later, so this can be turned off at any time."* |
| **`checks`** | 5 m · ~60–115 s/5m burst + timeouts | `orphan_agent_scope_reap`<br/>`pr_submitted_checks`<br/>`agent_state_refresh`<br/>`plugins_required`<br/>`stale_running_cleanup`<br/>`bead_task_triage` | **Disable 3 jobs** (`orphan_agent_scope_reap`, `pr_submitted_checks`, `agent_state_refresh`).<br/>**Keep & optimize** `plugins_required` (fs-triggered or hourly) and `stale_running_cleanup`.<br/>**Decision gate on `bead_task_triage`:** keep & optimize (widen `checks` to `15m`) if Bryan wants Mac-local Beads chimes (`announce-beads`), OR disable if he triages beads on `athena`. | **None** for the 3 disabled jobs (Linux-only; GitHub PR poll on `athena`; `sase--agents` publish repair on `athena` per `decisions:agents-sync-publish-only`). `bead_task_triage` explicitly preserved unless Bryan opts out. |
| **`hooks`** | 5 s · 14.6 spawns/m · 4.7%+ core · 99.8% no-op | `stale_running_cleanup` + 7 fs-guarded Patch jobs (`hook_checks`, `mentor_checks`, `workflow_checks`, `pending_checks_poll`, `comment_zombie_checks`, `suffix_transforms`, `orphan_cleanup`) | **Widen routine interval `5s` -> `15s`–`30s`** on Mac; widen the 7 Patch jobs' `max_quiet` from `120s` -> `30m` (or disable the 7 Patch jobs if Bryan never runs Patch hook/mentor pipelines locally on Mac). Keep `stale_running_cleanup` (optimized!). | **None** with `max_quiet: 30m` — editing a `.sase` Patch on Mac still triggers immediately, while idle spawns drop >5×. |
| **`waits`** | 10 s · **~14% sustained core** (trio) + 0.9% routine | `bead_claim_checks`, `bead_cancel_checks`, `epic_launch_flush`, `reboot_recovery`, `agent_auto_restart`, `epic_rearm`, `epic_liveness`, `escalation_chop` | **KEEP routine** (essential for local agents!). After Part I fixes (F3a), widen `waits` interval `10s` -> `20s` on Mac and keep `epic_rearm`/`epic_liveness`/`escalation_chop` at `10m`–`15m` with change-token short-circuit. | **None.** Local agent claims, cancels, reboot recovery, auto-restart, and epic recovery all stay intact. |
| **`agent_waits`** | 2 s · 0.7% routine · 0.6 spawns/m | `wait_checks` | **KEEP routine**; widen interval `2s` -> `5s` and `max_quiet` `120s` -> `5m` on Mac (after F4b event-driven sleep). | **None.** Waiting local agents still wake within 5 s of a completion pulse. |
| **`launch_admission`** | 2 s · 0.7% routine · 1.0 spawns/m | `approved_launch_admission` | **KEEP routine**; widen interval `2s` -> `5s` and `max_quiet` `60s` -> `5m` on Mac. | **None.** Approved grants touch `approved_launch.doorbell` and start within 5 s. |
| **`sidecar_sync`** | 30 s · 2.6% + `56 git/m` | `sidecar_auto_sync` | **KEEP routine** (required so Mac TUI sees `athena`'s synced beads/plans & goals per `decisions:goal-ledger`); widen interval `30s` -> `120s` on Mac (hints still sync promptly when Mac runs an agent). | **None.** Slight 90 s delay in passive background pulls from `athena`, zero impact on local work. |
| **`usage`** | 60 s · 2 s/run (~2% core) | `usage_refresh` | **KEEP routine**; widen interval `60s` -> `300s` (5 m) on Mac. | **None.** Subscription usage windows change slowly; 5 m cadence keeps pacing and TUI indicators fresh. |
| **`bob_dispatch`** | 60 s · 2.5 s/run + `bob` spawns | `dispatch_tick` | **KEEP routine** (required for `@mac` Bob tasks); rely on Part I idle skip (back off to 5 m when 0 active Mac requests and `agent-tasks-changed` unchanged). | **None.** Mac keeps full Bob `#agent` dispatch authority. |
| **`publication`** | 15 s · 0.2 spawns/m | `agent_publication` | **KEEP routine**; widen interval `15s` -> `30s` on Mac. | **None.** Doorbell-triggered when local Mac agents finish. |
| **`telegram`** | 5 s · 0.8 spawns/m | `tg_outbound` | **KEEP routine** (required by `decisions:one-telegram-bot-per-machine`); widen `max_quiet` `60s` -> `5m`. | **None.** New notifications still fire within 5 s via `fs` trigger on `notifications.jsonl`. |
| **`housekeeping`** | 60 m · heavy hourly spikes (`104 s`, `52 s`, 2 timeouts) | 13 jobs | **Disable `artifact_link_backfill`** on Mac (or run local-outbox-drain-only; `athena` owns full cross-project backfill per `decisions:machine-link-writes-off-primary`).<br/>**Run `artifact_run_prune`, `bead_stale_cleanup`, `footprint_fold` daily** (`run_every: 24h`) instead of hourly.<br/>**KEEP hourly:** `disk_pressure`, `managed_tmp_reap`, `proc_runtime_sweep`, `state_retention`, `notification_store_compact`, `error_digest`, `artifact_retention`, `gate_turn_reclaim`, `staged_handoff_reconcile`. | **None.** Local disk safety and cleanup stay hourly; heavy multi-minute scans drop 24× or defer to `athena`. |
| **Service procs** | `gateway`, `telegram_receiver`, `scheduler` | All 3 enabled | **KEEP all 3 enabled** after fixing F2a/F2b/F2c! | **Full first-class citizen preserved.** |

**Net effect of the MacBook config overlay alone (on top of Part I):** drops active routines from
**14 -> 11** (saving ~75 MB RAM + 3 Python supervisors), eliminates 14 fleet-duplicate / Linux-only
job slots (`external_mirror` ×10, `comments` ×1, `checks` ×3, `housekeeping` ×1, `bob_dispatch_lane`
×1), and widens idle polling cadences across the remaining routines.

---

## 5. Recommended Solution: Phased Implementation Plan

### Phase 0 — Day-0 Live Hygiene & Bug Fixes (Immediate ~7.5% CPU + 71 MB Disk Relief)

**Repos:** `sase`, `sase-telegram` (+ one-time live cleanup on `kellys_mbp`)

1. Fix `src/sase/service/host_state.py:135-144` & `host_exits.py:72`: always remove reaped children
   from `self._children` in `finally:` and make settlement idempotent when the proc row is already
   terminal; stop `stale_running_cleanup` from racing live `service-host` procs.
2. Fix macOS `sase service restart` (`platform_managers.py` -> `launchctl kickstart -k` / wait for
   exit) and add per-daemon PID/orphan cleanup before launch (`host_spawn.py`), plus rate-limited /
   rotated `host.stderr.log`.
3. In `sase-telegram`: add single-instance flock for `--receiver`, exponential backoff on
   `telegram.error.Conflict`, and a persistent event loop/client instead of `asyncio.run()` per poll.
4. On `kellys_mbp`: kill orphan PIDs `87376` and `30620`, truncate `host.stderr.log`, run
   `sase config trust allow ~/projects/github/sase-org/sase` (eliminates repeated trust warnings in
   every job/TUI log), and restart `sh.sase.service`.

**Expected savings:** **~7.5% sustained core**, **0 crash loops**, **0 orphan daemons**, **-71 MB
log spam**.

### Phase 1 — TUI macOS `fork()` Elimination & Idle Diet (~10–14% TUI CPU + Unattributed Short-Process Drop)

**Repo:** `sase`

1. Replace macOS `sysctl` and `ps` subprocesses in `src/sase/core/process_identity.py` and
   `src/sase/ace/hooks/processes.py` with cached `ctypes` calls into `libSystem.B.dylib`
   (`sysctlbyname("kern.boottime")` + `proc_pidinfo(pid, PROC_PIDTBSDINFO)`).
2. Gate `ProcObserver._build_snapshot()` on `procs.jsonl` + `~/.sase/sessions` tokens, cache
   `ObservedProc` conversions, and back off poll cadence `0.5 s -> 5.0 s` when idle.
3. Gate `_on_countdown_tick()` & `_poll_inflight_agent_transitions()`: stop spawning
   `take_terminal_poll_batch` every 1 s when 0 agents are in-flight, skip `_patch_agent_runtime_rows`
   with 0 live agents, and throttle cosmetic countdown repaints when idle.
4. Unlock SQLite `changes_since` cursor in `agents_token_reload_kind()` (`_compare.py:119`) when
   `watcher_active` is `False` (macOS), gate `LaunchContextSource._broadcast()` on state changes, and
   relax `EventLoopStallWatchdog` poll interval from `0.5 s -> 2.0 s` while idle.
5. Add macOS `GCTelemetry` RSS/major-fault sampling + `malloc_zone_pressure_relief` trim, and run a
   15-minute `SASE_TUI_HEAP=1` capture on `kellys_mbp` to diagnose and bound the `808 MB` footprint.

**Expected savings:** Idle `sase tui` drops from **11–17% core -> < 2–3% core**, eliminates **~360
forks/min** (shrinking `top`'s 112% unattributed bucket), and cuts gen-0 GC churn by >80%.

### Phase 2 — `waits` Trio, Routine Engine & Core Routine-Disablement (~18–22% CPU + ~200 MB RAM)

**Repos:** `sase-core`, `sase`, `sase-bob`

1. In `sase-core` (`crates/sase_core/src/axe_chop/config.rs`, `config/axe.rs`, per
   `decisions:rust-core-required`): add routine-level `enabled: bool` (default `true`). Ratchet
   `sase-core-revision.txt` in `sase`.
2. In `src/sase/axe/orchestrator.py:424`: skip spawning routines that are `enabled: false` OR have 0
   enabled jobs (record `"disabled"` status cleanly).
3. In `src/sase/axe/_lumberjack_core.py` & `_lumberjack_tick.py`: replace `time.sleep(0.1)` with
   event-driven sleep until next due run, raise status heartbeat from `5 s -> 30 s`, evaluate cheap
   triggers before serializing `tick/context.json`, and avoid per-tick `ThreadPoolExecutor` churn.
4. Optimize `epic_rearm`, `epic_liveness`, and `escalation_chop` (change-token short-circuit,
   `fs`/stamp triggers, 5 m–10 m `run_every`, cache permanently-absent cross-machine bead artifacts,
   honest `no_op` reporting).
5. Optimize `stale_running_cleanup` (in-routine zero-claim/zero-active-proc pre-check),
   `bead_task_triage` (per-project bead-store change-token short-circuit), `plugins_required`
   (`fs` trigger), `comment_checks` (`fs` trigger / zero-mailed short-circuit),
   `orphan_agent_scope_reap` (Linux-only skip), and `bob_dispatch` (idle ledger skip).

**Expected savings:** Cuts `waits` trio from **~14% -> < 0.5%**, cuts idle routine supervisors from
**~7.6% -> < 1.5%**, and fixes 5m/60m timeouts across **all** hosts (`kellys_mbp`, `athena`,
`apollo`).

### Phase 3 — MacBook Overlay Tuning & Verification (~5–10% Additional CPU + ~100 MB RAM)

**Repo:** `chezmoi` (`home/dot_config/sase/sase_kellys_mbp.yml`)

1. Apply the Section 4.2 MacBook overlay:
   - `axe.routines.external_mirror.enabled: false`
   - `axe.routines.comments.enabled: false`
   - `axe.routines.bob_dispatch_lane.enabled: false`
   - `axe.routines.checks.jobs.{orphan_agent_scope_reap,pr_submitted_checks,agent_state_refresh}.enabled: false`
   - `axe.routines.housekeeping.jobs.artifact_link_backfill.enabled: false` (and `run_every: "24h"`
     for `artifact_run_prune`, `bead_stale_cleanup`, `footprint_fold`)
   - Widen Mac intervals: `hooks: 15` (with `max_quiet: "30m"` on the 7 Patch jobs), `waits: 20`,
     `agent_waits: 5`, `launch_admission: 5`, `sidecar_sync: 120`, `usage: 300`, `publication: 30`.
2. Deploy via `chezmoi update -a --force` on `kellys_mbp`, restart `sh.sase.service` and `sase tui`,
   and verify against the acceptance budget:
   - 30-minute macOS `ps` attribution (same script as Section 1.2) -> sustained SASE scheduler +
     service + jobs **< 5% core**, idle `sase tui` **< 3% core** and **< 400 MB** footprint, total
     job spawns **< 8/min**.
   - `sase service status` -> `gateway`, `scheduler`, `telegram_receiver` all `running` with 0
     restarts, 0 host errors, 0 orphan PIDs.
   - `SASE_TUI_TRACE=1` idle capture (`docs/contribute/perf-runbook.md`) -> `surfaces_reloaded=0`,
     `axe_file_opens≈0`, 0 `ps`/`sysctl` child spawns over 60 s.
   - Functional smoke tests on `kellys_mbp`: launch a local agent, answer a gate from Obsidian,
     verify `@mac` Telegram command & outbound notification, verify a synced bead from `athena`
     appears in the Mac TUI.

### Open Decisions for Bryan Before Planning

1. **`bead_task_triage` on `kellys_mbp`:** Keep it enabled (optimized with change-token skip, at 15 m
   cadence) so `announce-beads` keeps chiming locally on the Mac, OR disable it on Mac and triage
   beads exclusively in `athena`'s TUI? *(Recommended: **keep & optimize** so Mac stays first-class.)*
2. **`hooks` 7 Patch jobs on `kellys_mbp`:** Keep them fs-triggered with `max_quiet: 30m` (~0% idle
   cost, still works if you ever edit a Patch locally on Mac), OR disable all 7 on Mac?
   *(Recommended: **keep with `max_quiet: 30m`** — zero breakage for virtually identical CPU savings.)*
3. **Optional bonus (outside `sase` repo):** `chezmoi`'s tmux status bar runs `tm-sessions 'ace'
   'sase'` ~22–24×/min (~3% core on `kellys_mbp`). Worth widening tmux `status-interval` on Mac in a
   separate small tweak if you want every last percent back.

---

## 6. Governing Decisions & References

- `decisions:rust-core-required` — Routine-level `enabled` validation/composition lives in
  `sase-core` (`crates/sase_core/src/axe_chop/config.rs`, `crates/sase_core/src/config/axe.rs`),
  not a Python-only config shim.
- `decisions:one-telegram-bot-per-machine` — `kellys_mbp` keeps its own `sase_mac_bot`,
  `telegram_receiver`, and `tg_outbound` in the shared Telegram group; fix the orphan/conflict bug
  rather than turning Telegram off.
- `decisions:agents-sync-publish-only` — `agent_state_refresh` only converges outward published
  pages; `athena` already covers the shared 5 repos.
- `decisions:machine-link-writes-off-primary` — `artifact_link_backfill` operates on hidden
  machine-owned clones; `athena` already owns fleet-wide backfill.
- `decisions:goal-ledger` — `sidecar_auto_sync` stays enabled on `kellys_mbp` (widened cadence) so
  goals, beads, and plans converge cleanly.
- Prior evidence: `fleet-4g` (`research:202612/mac_cpu_load_remote_agents.md`),
  `fleet/mac/sase-service-and-cargo-profile-2026-11.md`, `fleet/mac/busy-processes-2026-11-26.md`,
  `docs/contribute/perf-runbook.md` ("Idle-host CPU diet" & "Service-host CPU diet").
