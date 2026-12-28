# Cutting SASE's CPU use on the MacBook

**Research for sase-26s · cld · 28 December 2026**

**Do it, but fix the waste before turning anything off.** With no agents running and nobody touching the TUI, SASE used
about 0.9 of a core on the Mac. SASE's own runbook allows 0.4 cores for an idle host. Most of the excess is a few
defects, two of which only bite on macOS. Fixing them should save roughly 0.3 to 0.4 of a core. The routines that are safe
to slow down on the Mac are then worth only about 0.02.

Memory needs a target too. SASE's processes have a footprint of about 2 GB on this 8 GB Mac, and `kernel_task`, which
does the swapping and compression, was the largest load in your screenshot.

## What is using the CPU

I measured the Mac on 28 December from 14:26 to 14:40 EST. It had no running agents, and the TUI had seen no input for
at least 15 minutes at one check. All figures are a percentage of one core; the Mac has eight.

| Source | CPU | How measured |
| --- | ---: | --- |
| Jobs started by the 14 routines | 58% | Kernel counters, average over 20 minutes since the scheduler started |
| The 14 routine processes themselves | 8% | Same |
| TUI, including its child processes | 14–20% | Same counters; lower figure is a later 40-second idle window |
| Two Telegram receivers (there should be one) | 6% | Same |
| Service host | 3% | Same |

The 20-minute average includes start-up work, so steady state is a little lower. A separate 40-second window gave 88%
in total.

### The jobs that matter

This comes from a 125-second poll of every job process. Jobs that run every five minutes are scaled to their real rate.

| Job | CPU | Why it costs that much |
| --- | ---: | --- |
| `epic_liveness`, `epic_rearm`, `escalation_chop` | 12.9% | Each rereads every project's bead store from disk, once a minute |
| `stale_running_cleanup` | 7.1% | A new Python process every 5 seconds; every retained run found nothing |
| `dispatch_tick` (Bob) | 4.5% | Mostly `git grep` over the vault, about 0.6 s of CPU each time |
| `sidecar_auto_sync` | 3.9% | Starts every 30 seconds |
| `comment_checks` | 3.4% | About 53 `git` commands per run for 7 Patches, none of them mailed |
| `usage_refresh` | 1.8% | Starts every minute and probes provider CLIs |
| `plugins_required`, `bead_task_triage`, `pr_submitted_checks` | 3.4% | Five-minute jobs that repeat unchanged work |

## The defects behind it

### 1. The TUI starts about six processes a second on macOS

In 50 seconds the idle TUI started 336 child processes. I identified 77 as `sysctl -n kern.boottime`. Another 214 were
caught before they had become another program, and most were probably the same call.

`current_boot_id()` in `src/sase/core/process_identity.py` reads a file under `/proc` on Linux. On macOS it runs
`sysctl` every time, and `_darwin_process_start_ticks()` runs `ps` the same way. Forking is expensive here because the
TUI has an 803 MB footprint. One TUI thread spent about 11% of a 40-second sample outside its normal wait, mostly in
fork-related calls.

**Fix:** call `sysctlbyname` and `proc_pidinfo` directly through `ctypes`, and keep the current commands as fallback. On
the Mac, the native boot-time call returned the same value at a cost too small to measure; the subprocess cost about
2 ms even from a small process. This is better than caching, because the recorded identity format and its behavior stay
the same.

### 2. Three jobs reread unchanged bead stores every minute

One snapshot of the `sase` bead store costs about 0.75 s of CPU, and `bob-cli` about 0.55 s. Three separate jobs do this
every minute. Checking whether a store changed costs 0.014 s.

**Fix:** keep the reduced snapshots in a small on-disk cache keyed by `bead_store_fingerprint`. `wait_checks` already
uses this pattern in `_chop_wait_checks_stranded.py`. Cache only bead facts. Process liveness, markers and grace timers
must still be read fresh, because a dead process changes no file.

### 3. The launchd job kills the service host too early

- The installed launchd file dates from 7 November and has no `ExitTimeOut`. launchd reports a limit of **5 seconds**.
- Commit `78c111a1bf` (27 December) raised the limit to 90 seconds in the template, but the installed file was never
  rewritten.
- So a restart can kill the host before it stops its children. The gateway from 09:23 and a Telegram receiver from
  13:59 are both still running with no parent.
- The two receivers fight over one bot, and Telegram rejects them with `Conflict` errors. That wastes CPU and can also
  break Telegram input on the Mac.
- The old gateway holds port 7629, so the new one crash-loops.
- The host now fails every pass with `cannot begin settlement for terminal status "error"`. The code raises that error
  before it reaches the step that starts, stops or restarts service procs.

I inferred the kill from the 5-second limit, the restart times and the orphans. I did not find a launchd log entry for
it. **`sase-26r` is already working on the gateway crash loop**, so this belongs there.

### 4. Checks do the expensive step before the cheap one

- `_start_comment_checks()` resolves the workspace, which runs several `git` commands, before it checks whether the
  Patch is mailed.
- `pr_submitted_checks` starts a GitHub check for the same seven **Archived** Patches every five minutes.

**Fix:** test the status first, and skip Archived and Submitted Patches in both.

### 5. The cleanup job starts Python just to find nothing

**Fix:** let the long-lived `hooks` routine do a cheap check for dead claims, monitors and procs, and start the job only
when it finds one. Keep the full five-minute run in the `checks` routine as the safety net.

## Which routines to turn off on the Mac

**None completely.** Disabling is a weak lever here, and most routines are what make the Mac a full SASE machine. After
the fixes, slow these down in `sase_kellys_mbp.yml`:

| Routine or job | Change | Saves | What you give up |
| --- | --- | ---: | --- |
| `usage` | 60 s to 300 s | ~1.5% | Usage figures up to five minutes old |
| `external_issue_mirror` | 15 min to 6 h | ~0.7% | Nothing while athena is up; it mirrors the same five projects |
| `stale_running_cleanup` in `hooks` | 5 s to 60 s | ~6% | Dead claims linger up to a minute. Only needed until the in-process check lands |

**Leave these alone:** `agent_waits`, `launch_admission`, `waits`, `telegram`, both Bob lanes, `publication`,
`sidecar_sync`, `housekeeping` and `external_pr_mirror`. The PR mirror writes Patches to local files, so athena's copy
does not cover the Mac.

The docs say an overlay can patch one field of a packaged job. I did not test that for these jobs, so check the result
with `sase axe job list`.

## Critique of the request

1. **CPU alone is the wrong target.** The 14 routine processes hold about 880 MB and the TUI 803 MB. When the remote
   build ended in the `fleet-4g` report, `kernel_task` fell from 126% to 32%.
2. **"Which routines should not run on the Mac?" is the weaker question.** The same jobs are cheap when nothing changed,
   once the defects are fixed. The bead and check fixes help athena and apollo too.
3. **Some of the Mac's load is not SASE.** The tmux status line runs several scripts every 2 seconds. `tm-sessions`
   alone took 9.6%, more than any single SASE job. Native tmux formatting would remove it.
4. **Past work could not have caught the macOS part.** Both earlier CPU efforts were measured on athena, and the
   runbook's attribution recipe only works on Linux.

### Changes I would make to the requirements

- **Added:** a target of at most 0.4 cores when idle, which is the existing runbook budget, plus a memory figure
  reported before and after.
- **Added:** a macOS version of the measurement recipe, so the result can be checked and regressions noticed.
- **Changed:** general fixes come first, and Mac-only settings second.
- **Moved out:** the orphans and host failure go to `sase-26r`; the tmux status line goes to a separate dotfiles task;
  keeping agent builds off the Mac is a separate policy choice.
- **Not recommended now:** a battery or idle mode that slows everything down. It adds a new behavior to explain and
  test, and it would hide these defects.

## Recommended solution

**Step 0. Repair the Mac, through `sase-26r`.** Run `sase service init` to rewrite the launchd file, stop the host, stop
the two orphans after confirming they have no parent, and start it again. Have updates rewrite an outdated launchd file
automatically, and make one bad proc unable to block the whole host pass. Until this is done, use `sase service restart`
instead of `sase scheduler restart` on the Mac, because the stuck host may never act on the latter.

**Step 1. Ship the general fixes, one commit each.**

| Order | Fix | Expected saving |
| ---: | --- | ---: |
| 1 | Native macOS process identity | 5–9% |
| 2 | Shared bead snapshot cache for the three epic jobs | ~8% |
| 3 | In-process check before `stale_running_cleanup` | 5–6% |
| 4 | Status before workspace in the comment and PR checks | ~4% |
| 5 | Skip `plugins_required` and `bead_task_triage` when their inputs are unchanged | ~2% |
| 6 | Start `sidecar_auto_sync` from its hint files, with a five-minute backstop | 2–3% |

The bead cache is shared backend behavior, so under `decisions:rust-core-required` it belongs in `sase-core`. The
`sidecar_auto_sync` change must keep the 30-second path for agents waiting on beads.

**Step 2. Apply the Mac overlay** for `usage` and `external_issue_mirror`, and make `bob`'s `git grep` cheaper in the
`bob-cli` repo (2–3%).

**Step 3. Measure again before doing more.** With Steps 0 to 2 done, I expect 45–55% of a core, down from 88%. That
may still miss the 40% budget. If it does, run the 14 routines in fewer processes. That is the largest remaining gain,
up to about 8% CPU and several hundred MB, but it weakens the isolation between routines, so it needs its own plan. A
heap profile of the TUI is the other candidate.

### How to protect against breakage

- Test that an idle TUI on macOS starts no `sysctl` or `ps` processes.
- Test that identity strings are identical before and after the macOS change. A mismatch would make live agents look dead.
- Test that a changed bead store always invalidates the cache, and that a dead process is still noticed when no bead
  changed.
- On the Mac, confirm that a Bob tag still launches, a Telegram reply arrives, an agent wait resolves, and a restart
  leaves no orphans.

## Limits

- Savings are estimates from measured costs, not results from a patched build, and they may overlap.
- The windows were short, and my own checks added some load to the Mac. The TUI samples in particular may read high.
- The TUI's memory was measured but not broken down, so I can't say what fills it.
- Nothing was changed on any machine, and I filed no beads, to avoid four researchers filing the same ones.
