# How should SASE use less CPU on the MacBook?

**Question.** What is the best way to cut the CPU time SASE uses on Kelly's MacBook, while keeping that machine a first-class SASE citizen? The task notes say to optimize some routines and TUI behavior everywhere, and to configure the rest so they do not run on the Mac.

**Short answer.** Measure an idle Mac against the CPU diet that already shipped, give the TUI a macOS file watcher so it can use the cheap refresh path Linux already has, and stop remote compiles from filling the 8 GB machine. Turning routines off is the smallest part of the work, and it is safe only for fleet jobs that athena already leads and for one optional Bob accelerator. The local control-plane routines are what make the Mac a place an agent can run.

## Critique of the plan

The split in the notes is the right shape: some costs should get cheaper on every machine, and some work should have a single home. Applying that split by disabling routines on `kellys_mbp` would miss the spike in the fleet sample and would risk the "first-class" constraint.

The sample that prompted this task is not an idle Mac. Fleet bead `fleet-4g` (report text captured as Bob reference `mac_cpu_load_remote_agents`, 13:57–14:12 EST on 2026-12-28) averaged two windows on an M1 with 8 cores and 8 GB of RAM. While an athena agent compiled `bob` over SSH:

| Source | Share of one core |
| --- | ---: |
| `kernel_task` (swap and memory compression) | 126% |
| `rustc` for that remote build | 73% |
| SASE scheduler, service, and their jobs | 46% |
| One `sase tui` | 17% |
| Spotlight, Chrome, WindowServer, Obsidian, other named processes | 58% combined |
| Processes `top` could not attribute | 112% |

After the build exited, `kernel_task` fell to 32% and the scheduler group fell to 24%. The TUI was still 13%. Spotlight then burst to 57%, and Bryan's own `just install-all` took over 73%. The report's own estimate is that `rustc` plus the drop in `kernel_task` was about 40% of the CPU in use during the build. A routine trim does not stop the next `rustc`.

The steady SASE tax in that second window is about 0.37 cores (scheduler 0.24, TUI 0.13), on a machine that was still compiling Swift and indexing. The published idle budget is already stricter than "make it feel better": sustained SASE CPU under 0.4 cores, under 25 job spawns a minute, and an idle TUI under 10% of one core (`docs/contribute/perf-runbook.md`, Idle-host CPU diet, epic `sase-wn`, followed by the service-host diet `tailnet-1e.6`). Those numbers were earned on athena. Holding the Mac to them is the right success test. Inventing a second, looser laptop budget would hide a Darwin gap.

`enabled: false` on a job also does less than the notes assume. The scheduler spawns one process per configured routine (`src/sase/axe/orchestrator.py` starts every name in `config.lumberjacks`). A disabled job is skipped inside the tick. The Python process and its interval remain. A config-only disable list will not drop the process until the orchestrator refuses to start a routine whose jobs are all off.

## What the Mac is already configured to be

Chezmoi `home/dot_config/sase/sase_kellys_mbp.yml` already treats memory as the limit. `max_running_agents` is 2, with a comment that 8 GB is already swapping and that the cap should go back to 1 if the machine gets slow. A TUI launch-control override wins over that file until it is cleared. `managed_tmp.agent_cargo_incremental` stays at the default `false`. Only athena sets it `true`, because an incremental Cargo check is about 9 GB (`src/sase/default_config.yml`).

The same file says this is the only machine that runs the TUI locally. It enables the mobile gateway (Obsidian gates), `telegram_receiver` for the Mac's own bot, `tg_outbound`, and both Bob dispatch routines for tasks that name `mac`. Athena's extra routines (`run_every` / `toobig_split`, `refresh_docs`, `ci_watch`) are in `sase_athena.yml` only, so they already stay off the laptop.

The fourteen routines in the fleet report are the eleven built-in routines, the shared Telegram routine, and sase-bob's two dispatch routines:

| Routine | Interval | On the Mac today | Role |
| --- | --- | --- | --- |
| `hooks` | 5 s | on | Local Patch hooks, mentors, dead-PID cleanup |
| `waits` | 10 s | on | Bead claims, cancel stops, epic and reboot recovery |
| `agent_waits` | 2 s | on | Resume waiting agents |
| `launch_admission` | 2 s | on | Start an approved launch; the checks lane is the slow backstop |
| `sidecar_sync` | 30 s | on | Fetch bead, plan, and other sidecar clones |
| `publication` | 15 s | on | Publish this machine's agent pages |
| `telegram` | 5 s | job on | This machine's bot, fs trigger plus a 60 s backstop |
| `bob_dispatch` | 60 s | job on | Bob tasks that name `mac` |
| `bob_dispatch_lane` | 2 s | job on | Same work, seconds after a vault sync |
| `comments` | 60 s | on, always trigger | Start comment checks for mailed PRs with a local workspace |
| `usage` | 60 s | on | Provider usage probes, already per-machine opt-out |
| `checks` | 5 min | on | Local repair, triage, plugin gates, PR-submitted checks |
| `external_mirror` | 15 min | on | Full tracker list per enabled project |
| `housekeeping` | 1 h | on | Local retention, procs, temp, disk |

`bob_dispatch_lane` is the one routine whose own docs say disabling the job is always safe: the 60-second tick still harvests, and a tag then waits about a minute (`sase-bob` `docs/dispatch.md`, "The short lane"). The lane's job spawns only when `~/.local/state/bob-cli/agent-tasks-changed` changes, or on a one-hour backstop. Idle savings are one extra interpreter waking every two seconds to stat that file, which is small if ticks are as cheap as the diet claims. The latency cost is real when Bryan is tagging a Mac task and waiting.

Fast local lanes already avoid a subprocess on a quiet tick. Hook jobs except `stale_running_cleanup` use an `fs` trigger and a 120-second `max_quiet`. `wait_checks` and `bead_claim_checks` watch the project pulse. `approved_launch_admission` watches a doorbell. The diet's idle spawn floor is about 22 a minute, and about 12 of those are `stale_running_cleanup`, whose input is process liveness and cannot be a file watch. On athena under load that job fell from 0.24 cores to 0.13, still the largest single job, with about 0.25 seconds of index decode left per run. The runbook deferred a further proc-liveness cache because that floor was under a tenth of a core on a server.

## The TUI gap is structural on macOS

The idle diet's cheap Agents refresh requires a live file watcher. `load_libc()` returns None unless `sys.platform` starts with `linux` (`src/sase/ace/tui/util/_fs_watcher_common.py`). The watcher then does not start, and the doctor check says the TUI will use its polling fallback. `agents_token_reload_kind` sends `index` or `pulse` drift down the full `load` path when no watcher is active, and down the cursor or in-memory skip path when one is (`src/sase/ace/tui/actions/event_refresh/_surface_tokens/_compare.py`).

Sidecar sync touches that pulse after a beads refresh so `agent_waits` wakes. On Linux, pulse-only drift with a watcher is a skip. On the Mac, the same pulse is a full Agents load. During `just install-all` the tree is changing continuously, which lines up with a TUI at 13–17% of a core. An idle Mac may already be near the 10% budget, because a quiet token does not reload. That is why the idle sample comes before any refresh-interval change.

Slowing the Mac's 10-second refresh would paper over a missing watcher on the only machine that keeps the TUI open. A Darwin backend behind the existing `ArtifactWatcher` (kqueue `EVFILT_VNODE`, or FSEvents if the watch set is a tree) makes `watcher_active` true and turns the shipped diet on. The temporary check, if the TUI is hot before that lands, is to run one session with a longer refresh interval and compare `refresh.auto_tick` in `SASE_TUI_TRACE`. That flag is a measurement tool. It should not become the Mac's default.

## Requirement adjustments

These are changes to the task as written. Each one is justified by the fleet sample or by config that already encodes the same constraint.

1. **Add a memory rule beside the CPU rule.** The dominant SASE-caused CPU in the screenshot is swap. One remote `rustc` reached a footprint of about 8 GB on an 8 GB Mac. `kernel_task` then used more CPU than the compiler. "First-class" has to include a promise that a remote command cannot push the machine into that state. The notes mention only routines and the TUI.

2. **Say what first-class means on this machine.** It means a local TUI, local agents up to the existing cap of 2, gates through the gateway, the Mac Telegram bot, Bob tasks that name `mac`, and sidecar sync so beads and plans are current when the lid opens. It does not mean a compile worker, and it does not mean a second copy of athena's CI watch, docs refresh, or file-split chores. Those already have a home.

3. **Judge success on two tests, both required.** An idle Mac (TUI open, no agent, no install, no compile) meets the diet budgets above, including RSS of the service host, routine processes, gateway, Telegram receiver, and TUI so the 8 GB baseline is visible. Separately, an SSH `cargo build` from another machine fails fast and leaves `kernel_task` near its idle share. A sample taken during a build cannot pass the first test, and an idle sample cannot pass the second.

4. **Leave `max_running_agents: 2` where it is unless the idle RSS sample shows the baseline swapping with no agents.** The overlay already documents the retreat to 1. Using that retreat as the design gives away the ability to run a pair of agents in order to save a process slot.

## Recommended solution

Do the work in this order. Later steps wait on the measurement they depend on. The main path is the compile guard and the Darwin watcher. Config trims are hygiene after the orchestrator makes a disabled job actually stop a process.

```mermaid
---
title: "Which Mac CPU change comes first?"
accTitle: "Order of Mac CPU work"
accDescr: "Remote compiles are refused first. An idle sample then decides whether a hot job is fixed. The TUI gets a macOS watcher. Empty routines are not started, and only then are optional fleet jobs turned off."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  COMPILE["`**Remote compile guard**<br/>SSH cargo fails fast`"]
  SAMPLE{{"`**Idle host over budget?**`"}}
  JOB["`**Fix that job**<br/>on every machine`"]
  WATCH["`**macOS file watcher**<br/>cheap TUI refresh`"]
  EMPTY["`**Skip empty routines**<br/>then optional jobs`"]
  COMPILE --> SAMPLE
  SAMPLE -->|Yes| JOB
  SAMPLE -->|No| WATCH
  JOB --> WATCH
  WATCH --> EMPTY
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class SAMPLE decision
  class COMPILE,WATCH focus
  class JOB,EMPTY outcome
```

_Figure 1. Refuse the remote compile first, then let an idle sample decide whether any job needs a code fix. The watcher and the empty-routine skip proceed either way._

### 1. Refuse remote compiles on the Mac

The fleet incident was `bob-cli-19k.1.3` on athena, SSHed to the Mac, running Cargo to time `capture-lexicon`. It had finished by 14:10. Lowering Cargo's job count does not help: one `rustc` held the RAM.

`sase tool run` admission would not have caught it. The compiler was a shell command inside SSH, and the Mac has no cgroup equivalent of athena's slice. A prompt telling agents to use a GitHub macOS runner is how the fleet report put it, and the next agent can ignore a prompt.

Put the guard on the Mac, in chezmoi, for non-interactive SSH only. Interactive Terminal and tmux stay uncapped, so Bryan's own `just install-all` still runs. A non-interactive session that tries `cargo build`, `cargo test`, `cargo check`, or `rustc` exits immediately with a one-line reason: compile on athena or on a GitHub macOS runner, or set an explicit override for a build he asked for. Check that an ordinary remote `sase` command still starts. A virtual-memory ulimit is a worse tool here, because a number low enough to stop `rustc` is a guess about how much Python SASE itself maps, and a number high enough for SASE will not stop the compiler that already reached 8 GB.

This is the change that matches the screenshot. It does not reduce idle CPU.

### 2. Take the idle sample the diet already specifies

Run the runbook's diagnosis on the Mac for about ten quiet minutes: TUI open on the Agents tab, no agent, no install, Spotlight settled. macOS has no `sase.service` cgroup, so sample process CPU and RSS with `ps` twice, a minute apart, and sum the service host, scheduler, `axe routine run` children, gateway, Telegram receiver, and TUI. Record `sase axe routine status` (spawn rate, last-tick skips) and one `SASE_TUI_TRACE` capture of `refresh.auto_tick`.

If sustained SASE CPU is under 0.4 cores, spawns are at or under the ~22/minute floor, and the TUI is under 10% with quiet ticks reloading nothing, the idle problem is already solved and step 4 stays optional. If one job is over the floor, fix that job on every machine. The likely candidate, from the athena numbers, is `stale_running_cleanup`. Reopen the deferred proc-liveness cache only with that Mac sample in hand. Lengthening `agent_waits` or `launch_admission` would slow local agents to save a stat, which is the wrong trade on the machine Bryan actually sits at.

The unattributed 112% in the fleet sample is a known blind spot. `top` misses short processes, and the service-host diet found the same hole on athena: git and ssh children of jobs between 0.1-second polls. Part of that bucket is SASE. It is not a reason to delete a lane before the spawn counter names the parent.

### 3. Port the file watcher to macOS

Implement the Darwin watch in the existing TUI watcher, keep the public `ArtifactWatcher.start` contract (false means "fall back to polling"), and add a doctor line that distinguishes "no watcher on this OS" from "inotify limits too low." Success is an idle Mac TUI under 10% of a core, with `refresh.auto_tick` showing no Agents `load` on pulse-only drift.

Do this even when step 2 is inside the budget. The code path is dead on the only local TUI, and the next busy tree (an install, a sync, an agent) takes the expensive branch again. The watcher is presentation code and can stay in this repo. Scheduler `fs` triggers are already stat-based and are not this bug.

### 4. Make a disabled job stop the process, then drop two optional jobs

Teach the orchestrator to skip a routine when every job is disabled, and to stop the child if a reload reaches that state. Until that lands, `enabled: false` only skips work inside a live interpreter.

After it lands, two overlay edits are justified:

- **`bob_dispatch_lane` on the Mac only.** The plugin documents this as always safe. Athena and apollo can keep the short lane; CPU is cheap there and nobody is waiting on a fan. The Mac keeps `bob_dispatch` at 60 seconds, which is the lane that harvests. Restart the scheduler after the overlay change. The expected CPU win is small. The reason to do it is to stop paying a two-second process for a latency optimization the laptop does not need.

- **`external_issue_mirror` and `external_pr_mirror` on the Mac and on apollo.** A healthy pass is 1–3.5 seconds every 15 minutes, so this is not the 24% steady tax. It is a full tracker listing per enabled project, on every machine, writing beads that then wake the hook jobs. Athena is already the always-on writer for CI and the default Bob machine. Sidecar sync on the laptop is what brings those beads and Patches over. Confirm one sync cycle moves a bead created on athena onto the Mac before calling this done. Leave `comment_checks` and `pr_submitted_checks` in place until the idle sample shows them spawning for workspaces athena already covers. They are how a mailed PR whose checkout is on the Mac gets review comments, and the comment job is workspace-gated.

Keep the rest. Hooks, waits, agent waits, launch admission, sidecar sync, publication, housekeeping, usage, the Mac Telegram bot, the gateway, and `bob_dispatch` are the control plane. Decision `one-telegram-bot-per-machine` already says the Mac's bot is the only consumer of that token. Usage probes already have `llm_provider.usage_metrics.providers.<name>.enabled: false` for a shared account. `orphan_agent_scope_reap` returns immediately when the platform is not Linux, so it costs one short process every five minutes inside a routine that should keep running for triage and repair.

## What to leave alone

Spotlight, Chrome, WindowServer, and Obsidian were a small share of the build window, and Spotlight's later burst is outside SASE. `just install-all` was Bryan's own command and it ends. The gateway stays, because Obsidian on the Mac answers gates through it. The scheduler stays running. A laptop power profile that stretches every interval whenever no agent is local would be new machinery on top of a diet that already tried to make ticks cheap instead of rare. Build that only if step 2 misses the budget and no single job explains the miss.

## How to check

1. From another machine, a non-interactive SSH `cargo build` on the Mac exits with the refusal line. `kernel_task` stays near its idle share. A normal remote `sase bead list` still works. A build Bryan starts in Terminal still runs.
2. Ten quiet minutes with the TUI open meet the diet ceilings: under 0.4 SASE cores, under about 22 job spawns a minute, TUI under 10% of a core, quiet ticks with `surfaces_reloaded` empty. Record RSS next to those numbers.
3. With the Darwin watcher, a beads sidecar refresh does not produce an Agents `load` in the TUI trace. Agents still update.
4. After the empty-routine skip, `bob_dispatch_lane` does not appear in `sase axe routine status` on the Mac, and a Bob task that names `mac` still launches on the minute tick. A bead mirrored on athena shows up on the Mac after one sidecar sync.

## Limits

This report did not resample the live Mac. The CPU figures are the fleet-4g windows from 2026-12-28, read from the Bob reference copy of `mac_cpu_load_remote_agents`. The registered `research:202612/mac_cpu_load_remote_agents.md` ref is missing from this sase research checkout; the vault copy names origin commit `a082e4ac` on `fleet--research`. Routine membership was checked against `src/sase/default_config.yml`, chezmoi `sase.yml` and the three machine overlays, and sase-bob `src/bob_sase/default_config.yml` in this workspace. Idle cost of a two-second routine tick on macOS was not measured, so the Bob short-lane disable is ranked as optional hygiene. The mirror move assumes sidecar sync delivers athena's bead and Patch writes to the laptop; step 4's check is there because that assumption is unverified here.
