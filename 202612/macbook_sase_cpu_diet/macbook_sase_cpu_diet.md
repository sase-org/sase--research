# Cutting SASE's CPU use on the MacBook

> **Research query:** What is the best way to reduce the amount of CPU time that SASE needs on my MacBook, by
> optimizing routines and TUI functionality in general and by configuring some of them not to run there, without
> breaking anything or making the Mac less than a first-class SASE citizen? Is this plan a good idea, or would you take
> a different approach? Make any justified adjustments to the requirements, call them out clearly, and end with a
> recommended solution.

![Infographic: SASE uses about 90% of one CPU core on an idle MacBook, with a first target of 60% or less and a long-term goal of 40%; bug fixes save an estimated 25 points and Mac settings about 7, so repair the bead cache first, cut repeated work second, and tune the Mac last](macbook_sase_cpu_diet_infographic.png)

## Bottom line

**Verdict: build it, but as bug fixes first and Mac settings last.** SASE uses about 90% of one core on an idle Mac
([the breakdown](#what-uses-the-cpu)). Its own budget for an idle host is 40%. Much of the excess is waste that nobody
chose, and one large piece is a regression that landed today, 28 December 2026.

**The new finding: the bead cache has been broken since this morning, on every machine.** A `sase-core` change made
the old cache unreadable and also blocked its rebuild. Every bead read now replays the full event history. Your
screenshot and all four researchers' measurements were taken with this bug active, and none of them spotted it.
[Fixing the cache](#the-stuck-bead-cache) comes first.

**Almost nothing should be switched off on the Mac.** Only one job is useless there. Two of the bigger switch-offs the
reports suggest would break Mac features that athena does not cover
([what to change and what to keep](#what-to-change-in-the-mac-settings)).

The full order of work is in [the recommended solution](#recommended-solution).

## What uses the CPU

I read the kernel's CPU counters for every long-lived SASE process at 15:24 EST. They cover 76 minutes, including
start-up and one hourly run. Figures are a percentage of one core; the Mac has eight.

| Source | CPU | Main cause |
| --- | ---: | --- |
| `waits` routine | 19 | Three epic-recovery jobs reread every bead store each minute |
| TUI and its child processes | 16.5 | Runs `ps` and `sysctl` several times a second |
| `hooks` routine | 10 | Starts a cleanup job every 5 seconds that finds nothing |
| `checks` routine | 8 | Five-minute jobs that repeat unchanged work |
| Two Telegram receivers | 6 | There should be one |
| `bob_dispatch` | 6 | Vault scan every minute |
| `sidecar_sync` | 5 | Starts every 30 seconds |
| `comments` | 4 | Resolves workspaces before checking status |
| Service host | 3 | Fails the same step every second |
| Other eight routines and the scheduler | 12 | |
| **Total** | **90** | |

The reports measured 88%, 86% and 75% over other windows, so the size of the problem is not in doubt. SASE starts
31 to 34 jobs a minute against a budget of 25, and 78% of them do nothing.

**Memory matters as much.** SASE's processes have a footprint of 2.0 GB on this 8 GB Mac. The TUI holds about 800 MB and
the 14 routine processes about 63 MB each. In your screenshot the largest load was `kernel_task` at 126%, and it fell
to 32% when a remote Rust build ended.

## What to fix

### The stuck bead cache

_Fix 1, new._

**Cause.** `sase-core` commit `0e5a6694` (01:33 EST today) added a `works_on` column and raised the cache to
version 4. On an old cache, the code tries to index the new column before it checks the version. That fails with
`no such column: works_on`, so the step that drops and rebuilds the cache is never reached.
[The bead-cache upgrade diagram](#figure-bead-cache-upgrade) contrasts today's loop, where indexing the missing
`works_on` column blocks every rebuild, with the proposed version check that would let the first read upgrade the cache.

<div id="figure-bead-cache-upgrade">

```mermaid
---
title: "Why does the bead cache stay on version 3?"
accDescr: "Today, indexing a missing column prevents a rebuild on every read. The proposed version check would let the first read upgrade the cache."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 20
    wrappingWidth: 235
---
flowchart TB
  subgraph FIX["Proposed upgrade"]
    direction TB
    START["`**Bead read**<br/>Version 3 cache`"]
    CHECK["`**Check version first**<br/>Version 4 required`"]
    REBUILD["`**Rebuild**<br/>Recreate cache tables`"]
    READY["`**Version 4 cache**<br/>First read matches replay`"]
    START -.->|"before schema changes"| CHECK
    CHECK -.->|"version mismatch"| REBUILD
    REBUILD -.-> READY
  end
  subgraph NOW["Today"]
    direction TB
    OLD["`**Bead read**<br/>Version 3 cache`"]
    INDEX["`**Try to index works_on**<br/>Before version check`"]
    FAIL["`**Missing column**<br/>Rebuild never runs`"]
    REPLAY["`**Full replay**<br/>Read all events`"]
    OLD --> INDEX
    INDEX -.->|"fails"| FAIL
    FAIL --> REPLAY
    REPLAY -->|"next read"| OLD
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OLD,INDEX,START,CHECK focus
  class FAIL,REPLAY risk
  class REBUILD,READY outcome
  class START,CHECK,REBUILD,READY proposed
  style NOW fill:none,stroke:#C0392B
  style FIX fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_The first read could upgrade the version 3 cache and return the same results as a full replay._

</div>

**Evidence.** On the Mac and athena the cache still says version 3 and "the next read rebuilds", even after nine
reads in a row. The files were last written around 09:16 EST. apollo's files stopped at about the same time, but I did
not open them.

| Read of the `sase` bead store (CPU per call, on athena) | Stuck | Rebuilt |
| --- | ---: | ---: |
| Closed bead IDs | 0.67 s | 0.018 s |
| Stranded-work snapshot | 0.72 s | 0.008 s |
| Full bead tree | 0.76 s | 0.27 s |

**Fix.** In `read_model/store.rs`, check the version before applying the new schema, and recreate the tables on a
mismatch. `recreate_cache_tables_in_place` already does the second part. Add a test that starts from a real
version 3 file; today's tests only cover a changed crate version.

**Saving.** About 4 to 5 points from the three epic jobs on the Mac. Every other bead read, on every machine, gets
faster too.

**Tracking.** I noted this on `sase-26h.1`, the open epic that caused it. Check there before starting.

This replaces three proposals from the reports: a new on-disk snapshot cache, a narrower Rust query, and per-project
change tokens. All three work around a cache that already exists. Reconsider them only if the jobs are still
expensive once it works.

### Process checks that start new processes

_Fix 2, macOS only._

The TUI checks twice a second whether its session is alive. Linux reads `/proc`. The Mac starts `ps` twice and `sysctl`
once per check, from a process with an 800 MB footprint. One TUI thread, most likely this one, has used 5% of a core,
mostly in the kernel. The TUI's child processes add another 4.7%.

**Fix.** Call `sysctlbyname` and `proc_pidinfo` directly in `core/process_identity.py` and `ace/hooks/processes.py`,
and keep the commands as fallback. Two researchers tested both calls on the Mac and a third tested one. The results
matched, and each check fell from about 7 ms to 0.004 ms or less.
[The macOS session-check diagram](#figure-macos-session-checks) sets today's three commands per check beside the
proposed direct calls, which would read boot time afresh and use the commands only as fallback.

<div id="figure-macos-session-checks">

```mermaid
---
title: "How would macOS session checks change?"
accDescr: "The terminal interface checks its session twice a second. Direct process calls would read boot time afresh and reserve the existing commands for fallback."
config:
  flowchart:
    rankSpacing: 25
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TB
  subgraph FIX["Proposed macOS checks"]
    direction TB
    CHECK["`**Session check**<br/>Twice a second`"]
    CALL["`**Direct calls**<br/>sysctlbyname<br/>proc_pidinfo`"]
    IDLE["`**No commands**<br/>0.004 ms or less<br/>in tests`"]
    FALL["`**Commands**<br/>ps and sysctl`"]
    CHECK -.->|"read boot time afresh"| CALL
    CALL -.->|"normal path"| IDLE
    CALL -.->|"fallback only"| FALL
  end
  subgraph NOW["Today"]
    direction TB
    POLL["`**Session check**<br/>Twice a second`"]
    SPAWN["`**Commands**<br/>ps twice, sysctl once`"]
    TIME["`**Check time**<br/>About 7 ms in tests`"]
    POLL -->|"every check"| SPAWN
    SPAWN --> TIME
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class POLL,CHECK,CALL focus
  class SPAWN,FALL,TIME muted
  class IDLE outcome
  class CHECK,CALL,IDLE,FALL proposed
  style NOW fill:none,stroke:#6B7280
  style FIX fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Reading boot time afresh would avoid stale values after clock corrections and keep `ps` and `sysctl` available as fallbacks._

</div>

**Do not cache the boot time**, as one report suggests. From general knowledge, macOS can shift that value when the
clock is corrected. A cached copy could then disagree with a fresh one and make live agents look dead. The direct
call is cheap enough not to need it.

**Saving.** Up to 9 points.

### Jobs that do the expensive step first

_Fix 3._

| Job | Fix | Saving (points) |
| --- | --- | ---: |
| `stale_running_cleanup` | Let the `hooks` routine check for dead processes itself, and start the job only when it finds one. Keep the five-minute full run. | 5–6 |
| `comment_checks`, `pr_submitted_checks` | Check the Patch status before resolving its workspace. | 3–4 |
| `agent_state_refresh` | Skip the second Git cleanup when the pull was clean and nothing changed. Prove the tree is clean first, including ignored files. | Varies by run |

### Leftover processes and the stuck service host

_Fix 4._

**`sase-26r` already has a plan in progress for this, so do not repeat it here.** It covers the leftover gateway and
Telegram receiver, the failing host loop, the shutdown order and the outdated launchd file. Expect 3 to 5 points.

## What to change in the Mac settings

Make these edits in `sase_kellys_mbp.yml`, after [the fixes above](#what-to-fix). I combined them with the packaged,
shared and Mac settings in memory, and only the intended fields changed. I left out the Bob plugin's layer, so run
`sase axe job list` on the Mac after deploying.

| Job or routine | Change | Saving (points) | What you give up |
| --- | --- | ---: | --- |
| `orphan_agent_scope_reap` | Off | under 0.5 | Nothing; it only works on Linux |
| `epic_liveness`, `epic_rearm` | 60 s to 5 min | about 5, on top of [fix 1](#the-stuck-bead-cache) | Stranded epics on the Mac are recovered up to four minutes later |
| `usage` | 60 s to 5 min | about 1.5 | Usage figures up to five minutes old |

**Keep everything else running.** These are the disputed ones:

| Suggested switch-off | Why to keep it |
| --- | --- |
| `external_pr_mirror` | Writes Patches to files on the Mac. athena's run fills only athena's files. |
| `agent_state_refresh` | Repairs only pages published by its own machine, so the Mac's agent pages would go stale. |
| `comments` | Finds review comments for Patches stored on the Mac. [Fix 3](#jobs-that-do-the-expensive-step-first) removes most of the cost. |
| `external_issue_mirror` | athena does cover this one, but switching it off saves under 1 point. |
| `bob_dispatch_lane` | Safe to turn off, but saves about 1 point and adds up to a minute to each `mac` task. |
| `bead_task_triage` | The Mac is where you set bead alerts to make a sound. |

Turning off every job in a routine also leaves its process running, because the scheduler starts every configured
routine. That is worth changing only if you later decide to drop whole routines.

## Critique of the request

The goal is right, but the framing would lead to the wrong work. "Which routines should not run on the Mac?" has a
short answer that saves [about 7 points](#what-to-change-in-the-mac-settings). [The bugs](#what-to-fix) are worth
roughly 25.

### Changes to the requirements

These are the changes I would make:

1. **Added: fix the bead cache first, and measure again before anything else.** Current numbers overstate the normal
   cost of some jobs.
2. **Added: report memory before and after.** CPU alone misses the swapping.
3. **Changed: aim for 60% or less in this round, with 40% as the later goal.** My estimates add up to roughly 55–60%.
   One report's target of 5–8% has no support in the measurements.
4. **Added: a macOS measurement recipe in the performance runbook.** The current one works only on Linux, which is how
   [the process checks](#process-checks-that-start-new-processes) went unnoticed.
5. **Moved out: remote Rust builds on the Mac.** They caused the worst of your screenshot, but they are not SASE's own
   CPU use. Blocking them over SSH is a reasonable separate task.
6. **Moved out: the tmux status line**, [covered below](#the-tmux-status-line).

### The tmux status line

**The tmux status line costs about as much as the TUI.** Programs started by tmux used 19% and 16% of a core in two
50-second samples. The status line refreshes every 2 seconds and starts several programs each time, including a Python
one (`tm-sessions`). Refreshing every 10 seconds on the Mac could save around 13 points with a one-line change. The
timer and load figures would update more slowly.

## Where the reports disagreed

| Question | Resolution |
| --- | --- |
| Does the TUI need a macOS file watcher? | Not yet. The code does take a slower path without one, but no slow load has been logged since the TUI started at 14:07. The log only records loads over 2 seconds, so capture a trace first. |
| Will less frequent scheduler wake-ups help? | A little. The slow routines use about 0.2% each, so the limit is about 3 points across all 14. |
| How much memory does a routine use? | About 63 MB of footprint. The 24 MB figure leaves out compressed memory. |
| Is the host error loop filling the 71 MB log? | No. It has written about 4,250 short lines, well under 1 MB. |

## Limits

This is the consolidated research for `sase-26s`, dated 28 December 2026.

- Savings are estimates from measured costs, not from a patched build, and some may overlap.
- The rebuilt-cache timings come from a throwaway copy on athena. Stuck reads cost about the same on both machines.
- The Mac was in use by several researchers, so some samples may read high.
- The tmux figure counts everything tmux started, not only the status line.
- Nothing was changed on the Mac. The detailed measurement method is in the `cdx` report.

## Recommended solution

Plan this as an epic, because it touches `sase-core`, `sase` and the dotfiles.

1. **[Fix the bead cache](#the-stuck-bead-cache)** in `sase-core`, then move the version pin in `sase`. Ship it alone
   and first, since it helps every machine.
2. **[Let `sase-26r` land](#leftover-processes-and-the-stuck-service-host)**, then restart SASE on the Mac and take a
   new 30-minute baseline.
3. **[Replace the macOS process checks](#process-checks-that-start-new-processes).**
4. **[Fix the order of work](#jobs-that-do-the-expensive-step-first)** in `stale_running_cleanup`, the two Patch checks
   and `agent_state_refresh`.
5. **[Apply the three Mac settings](#what-to-change-in-the-mac-settings)**, add the macOS recipe to the runbook, and
   measure again.
6. **Decide the next round from that measurement.** Likely candidates are `sidecar_sync`, `bob_dispatch`,
   `bead_task_triage`, and running the 14 routines in fewer processes. The last could free several hundred MB, but
   routines would be less isolated from each other, so it needs its own plan.

### Tests that protect the Mac

- A version 3 bead cache upgrades on the first read, and results match a full replay.
- Process identity strings are the same before and after the macOS change, including for exited and reused process IDs.
- An idle TUI on macOS starts no `ps` or `sysctl`.
- A process that dies without touching any file is still cleaned up as fast as today.
- On the Mac: a local agent launches, a `mac` Bob task starts, a Telegram reply arrives, a gate can be answered from
  Obsidian, and a waiting agent resumes.

### Open questions and defaults

| Question | Default |
| --- | --- |
| Who fixes the cache, this plan or `sase-26h.1`? | This plan, unless that epic has already started. |
| Clear the old cache files by hand in the meantime? | No. The fix rebuilds them safely while SASE is running. |
| Is slower epic recovery on the Mac acceptable? | Yes. This is a fallback path, and the Mac runs at most two agents. |
| Should the process checks be written in Python or Rust? | Python. The code is there today, and the stored format does not change. |
| Change the tmux refresh rate? | Yes, to 10 seconds on the Mac only, as a separate dotfiles change. |
| Lower the two-agent limit? | No. It has little effect on idle CPU. |
