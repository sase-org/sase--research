# Seamless reboots for SASE

Researcher `cld` · task `sase-252` · 2026-12-26

## Recommendation

**Build it, but make "agents survive any reboot" the feature, and `sase reboot` the polished way to start one.**

Three changes to the original idea matter most:

1. **Pause and continue working agents. Don't kill and restart them.** A restart runs the original prompt again and loses the work so far. SASE can already keep a stopped agent's workspace and continue there.
2. **Recover from plain `reboot` and crashes too.** You typed `reboot` in a shell this morning, as you have about 255 times since July 2022. A feature that only works through a new command would miss your habit and every crash.
3. **First fix how SASE reads a shutdown.** SASE already has recovery for agents "a reboot killed". It did nothing this morning, because a normal shutdown looks to SASE like you stopped the agents yourself.

The third item is the smallest piece of work and helps before any new command exists.

## What this morning's reboot did

Athena rebooted about 15 minutes before this research started, so I could trace a real one.

| Time | Event |
| --- | --- |
| 10:30–10:34 | You ran five kill operations in the TUI, one of them covering 5 agents |
| 10:35:31 | You typed `reboot` |
| 10:35:41–10:36:06 | Shutdown stopped the 8 SASE workloads still alive |
| 10:37:45 | Athena was up and the SASE service host started by itself |
| 10:39:34 | You logged in and ran your startup script |
| 10:40:41 | You ran `sase bead work sase-1zz.6.4 sase-23j.1 -Y` by hand |
| 10:45:52–10:49:27 | The six agents of those two epics started |

The machine was away for about 2 minutes. Getting the two epics going again took about 14.

SASE brought none of the 8 workloads back by itself:

| Lost | How SASE recorded it | Effect |
| --- | --- | --- |
| 4 agents waiting in epics | As stopped, so no longer waiting | The `epic_rearm` job skipped them, and you relaunched the epics |
| 2 commands being watched (monitors) | As stopped by a user | Their follow-up agents were canceled, with no notice. Minutes later Bob heard `sase-24w failed: plan cancelled` |
| 2 working agents | As killed from outside | Neither was brought back. One had been working for 8 minutes |

**Why recovery missed them.** `epic_rearm` treats a recorded stop time as proof that someone stopped the agent. A shutdown asks each process to exit, and an exiting agent records a stop time too. The job's log fits: it counted 133 waiting agents before the reboot and 129 after, while its count of agents lost to an earlier boot stayed at 81. The old run folders were replaced when you relaunched, so I confirmed the cause from the code and log, not from the folders.

As built, the job can only catch agents that died without warning, as in a power cut. Monitors have the same gap: their "lost to a reboot" handling never ran.

**The fix has a clean signal.** Only four recorded process stops say why they happened. Two carry a stop request. The other two, both from this shutdown, don't.

## Is it a good idea?

Yes. You reboot athena every 6 to 17 days, and each time costs you a round of killing, remembering and relaunching. The errors are also silent, which is worse than the delay.

Two limits:

- **It shouldn't be a reboot button with a restart list attached.** Most of the value is in what happens after startup. That part has to work without the button.
- **It won't be instant.** Six agents took almost 9 minutes to come back this morning, from command to last start. The screen should show progress instead of implying everything is back at once.

### Why not just let agents finish first?

It would usually take too long. I sampled December 5–26 every 10 minutes. When any agent was working:

- all of them had finished within 15 minutes only **16%** of the time;
- the median wait was **56 minutes**, and one time in ten it was over 2 hours 40 minutes.

These are low estimates, because an agent you killed counts as finished. Waiting should be an option, not the default.

## Changes to your requirement

You asked for one thing: *properly kill running agents and restart them when the machine is back.*

| Change | Why |
| --- | --- |
| **Kill → pause.** Save the work and keep the workspace | `sase agent restart` deletes the previous run's files and starts over |
| **Restart → continue** in the same workspace and, where possible, the same conversation | Starting over spends tokens twice and can repeat pushes or messages |
| **Running agents → everything unfinished** | 8 of the 14 agents listed when I started were waiting, not running. Four belonged to this research swarm, which `epic_rearm` doesn't cover |
| **After reboot → when the machine is ready** | Network and logins can lag behind startup. Telegram failed 7 times this morning until you unlocked your password store |
| **Added: get permission to reboot before pausing anything** | Over SSH, athena asks for a password. A mistyped one shouldn't cost you your agents |
| **Added: let agents that are committing finish** | Interrupting a commit can leave repositories half updated |
| **Added: only a person can reboot** | An agent that wants one must ask through an approval, as with global installs |
| **Added: each agent comes back once** | A crash during recovery must not start duplicates |
| **Left out for now** | Rebooting other machines, scheduled reboots, and reopening tmux or the TUI |

## What you would see

*These are mockups.*

### Starting a reboot

In the TUI, add **Reboot athena…** to the existing `Q` quit/restart menu and the command palette. It needs no new shortcut. In a shell, run `sase reboot`. Both show the same preview:

```text
╭─ Reboot athena ─────────────────────────────────────────────╮
│                                                             │
│  14 agents will pause and come back on their own            │
│                                                             │
│   ●  5 working     continue where they left off             │
│   ◌  8 waiting     keep their place in line                 │
│   ◆  1 committing  finishes first, usually under 3 min      │
│                                                             │
│  Check these                                                │
│   ▲  "release window" is cut off. Its agent decides         │
│      whether to run it again.                               │
│                                                             │
│  Not affected: 3 approvals waiting for you                  │
│                                                             │
│   ↵ Reboot now     w Let working agents finish     esc      │
╰─────────────────────────────────────────────────────────────╯
```

The preview groups agents by **what will happen to them**, not by internal status. Anything that won't come back cleanly gets its own line. With nothing running, the panel is one line and one key.

After Enter, the same panel becomes a short checklist: permission, pausing, saved, rebooting. Until the last step, `esc` cancels and resumes everyone.

### Coming back

Agents start returning before you log in. The next time you open the TUI, one line sits above the agent list until everything has settled:

```text
⏻ athena restarted 10:37 · 11 of 14 agents back · 2 starting · 1 needs you   ↵ Details
```

A paused row reads `⏻ PAUSED · reboot`, never `FAILED` or `KILLED`. Send one notification when recovery settles, and only make it loud if something needs you. Bob should show the task as paused, not failed.

### Commands

```text
sase reboot              Preview, confirm, pause agents, reboot
sase reboot -n           Preview only
sase reboot -w 30m       Give working agents up to 30 minutes to finish first
sase reboot status       What came back, what is still paused, and why
sase reboot resume NAME  Try again for an agent that is still paused
```

## What happens to each kind of agent

| Agent is… | Before the reboot | After |
| --- | --- | --- |
| **Waiting or queued** | Stop it. It hasn't started, so nothing is lost | Same name, same place in line |
| **Working** | Save its changes, stop it, keep its workspace | Continue in that workspace |
| **Committing or finishing** | Wait up to 3 minutes, then ask you | Normally nothing left to do |
| **Watching a command** | Stop the command, record "cut off by a reboot" | Start the follow-up agent and tell it that the result is unknown. Plain `sleep` waits resume, as they do today |
| **Waiting for your approval** | Nothing. No process is running | Still waiting for you |
| **Canceled or taken over by you** | Leave alone | Leave alone. A canceled bead still blocks its agents |

The 3 minutes come from history: finishing took a median of 44 seconds in December, and 90% took about 3 minutes or less. 5% took over 15 minutes, so there has to be a limit.

**The monitor row changes documented behavior.** Today a monitor lost to a reboot gets a notice and its follow-up never runs. SASE can't know whether the command finished, but the follow-up agent can check. Handing it the uncertainty keeps the chain moving without rerunning a command blindly.

**What a continued agent is told:** when the machine rebooted, which command was cut off, that its effect is unknown and must be checked before repeating, and that files in `/tmp` are gone. On athena `/tmp` is held in memory, so every reboot clears it.

## How it works

```mermaid
---
title: "How do agents come back after a reboot?"
accTitle: "Three ways a machine restarts, one way agents come back"
accDescr: "A planned sase reboot, a plain reboot command, and a crash all lead to one reboot record. After startup SASE reads the record, waits until logins and network work, and brings each agent back once."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 16
    wrappingWidth: 190
---
flowchart TD
  PLAN["`**sase reboot**<br/>Pauses agents first`"]
  PLAIN["`**Plain reboot**<br/>Seconds to save`"]
  CRASH["`**Crash, power loss**<br/>No warning`"]
  REC["`**Reboot record**<br/>Who was doing what`"]
  READY{{"`**Machine ready?**`"}}
  HOLD["`**Still paused**<br/>Reason shown`"]
  BACK["`**Agents are back**<br/>Each started once`"]
  PLAN ==>|"saved<br/>before"| REC
  PLAIN -->|"saved<br/>during"| REC
  CRASH -.->|"rebuilt from<br/>run files"| REC
  REC ==>|"machine starts"| READY
  READY ==>|Yes| BACK
  READY -->|"No login<br/>or network"| HOLD
  HOLD -->|"once ready"| BACK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class PLAN,PLAIN,CRASH,REC focus
  class READY decision
  class HOLD,BACK outcome
```

*Proposed design. All three kinds of restart produce the same record, so there is one recovery path to build and test. An agent that can't start yet stays paused with a reason.*

### One record, filled in three ways

Keep one small file per reboot, listing each agent, what it was doing and what should happen next.

- **`sase reboot`** writes it before stopping anything.
- **Plain `reboot`** gives a short window. Linux lets a program ask for a brief delay at shutdown, and the service host would use it to write the record. Kubernetes protects its workloads the same way. Athena allows 30 seconds, while the systemd default is 5.
- **A crash or power cut** gives no warning, so SASE rebuilds the record at startup. Each agent already records which boot it started in.

The third way is the safety net for the other two. Kubernetes warns that some shutdown commands never trigger the delay, so nothing should depend on it. macOS needs this path too, since the delay is a Linux feature.

### Reading a shutdown correctly

When a process is told to exit and nobody requested a stop, check for a shutdown before recording "stopped". Use a new reason, `reboot`, for agents and monitors alike. Then make `epic_rearm` look at who stopped the agent, not at whether a stop time exists.

### Continuing a working agent

Reuse the machinery behind hijack, which already saves work, holds the workspace, writes a continuation prompt and starts a successor there. Give reboot its own status, because a hijack waits for a person and this must not.

Prefer resuming the provider's own conversation, and fall back to hijack's transcript when that isn't possible. I tested resuming after a kill in the middle of a command:

| Tool | Killed by | Result |
| --- | --- | --- |
| Claude Code 2.1.358 | Normal stop signal | Resumed, and knew the command was cut off |
| Claude Code 2.1.358 | Forced kill | Resumed, and knew the result was unknown |
| Codex 0.180.0 | Normal stop signal | Resumed, and knew which command had started |

That is one run each with a tiny prompt, so it shows this is possible, not that it's dependable. Grok and Antigravity list a resume option that I didn't test.

**One gap blocks this today.** SASE saves the conversation ID only after a turn ends. For the four agents researching this task, the saved field was empty mid-run. Claude, Grok and Antigravity left the ID in a tool log, but Codex didn't. Save it when the conversation starts.

### Waiting until the machine is ready

Before each start, check the network, the Git login and the agent's provider. If a check fails, keep the agent paused, show the reason and don't use up its one attempt. Athena's Git login worked without your SSH agent when I tested it, so agents there needn't wait for you to log in. A Mac with an encrypted disk should have to wait until you log in.

### Coming back once

- Mark an agent as "starting" before launching it. If recovery is interrupted, look for that agent before trying again.
- Start agents one at a time through the normal queue, working agents first.
- If the machine goes down again within 10 minutes of recovery, stop and ask. Otherwise an agent that crashes the machine would do it forever.

### Getting permission first

Start the privileged step before pausing, and have it wait for a "go" from SASE. If SASE cancels or dies, it exits without rebooting. This grants no lasting extra rights. A one-time system rule that skips the password can be an optional extra.

### Where the rules live

The choice of what happens to each agent belongs in `sase-core`, because the CLI, TUI and phone app must agree (`decisions:rust-core-required`). Four other decisions shape the build:

- `hold-pull-fail-open`: a hold can block new agents during the pause, but it's a courtesy, not a guarantee. List the agents again after setting it.
- `canceled-bead-stops-agents`: check for a canceled bead before every start.
- `host-owned-completion` and `handoffs-end-through-host-completion`: never cut into a commit or a handoff.
- `single-turn-agents`: a resumed conversation must be a new turn started by SASE. This deserves its own decision record.

## Alternatives I would not choose

| Option | Verdict |
| --- | --- |
| **Kill everything, then relaunch from a saved list** | Closest to the request and simplest to build. Loses work, repeats side effects and misses plain reboots |
| **Always wait for agents to finish** | Safest for the work, but a median of 56 minutes. Keep it as `-w` |
| **Recovery only, no `sase reboot`** | A good stopping point, with most of the value. It lacks the preview, the wait for commits and permission up front |
| **Freeze processes and thaw them after startup** | Agents hold live connections to their providers, which won't survive |
| **Restart only the software above the kernel** (`systemctl soft-reboot`) | Doesn't load a new kernel, and still stops ordinary user processes |

## Build order

Each step is useful if you stop there.

1. **Read shutdowns correctly** *(small)*. Record `reboot` as the reason, fix `epic_rearm`, and send a notice for lost monitors. Also log whether the shutdown delay fires, so your next normal reboot tests it.
2. **Bring back waiting agents and monitor follow-ups** *(medium)*. Add the reboot record, the readiness checks and the once-only rule. Cover swarms as well as epics.
3. **Continue working agents** *(large)*. Save conversation IDs early, keep workspaces and add the continuation message.
4. **Add `sase reboot`, the TUI preview and the return line** *(medium)*.

Steps 1 and 2 come first because they fix every kind of reboot. Building the button first would look finished while still losing agents.

**Test it on real shutdowns.** `epic_rearm` had been running for ten days when it met its first real reboot and missed it. Before calling this done, try a planned reboot, a plain `reboot` and a forced power-off, each with an agent in every state from the table above. A disposable virtual machine can cover most of this.

## Questions for you

1. **Should crashes and plain reboots bring agents back automatically?** I recommend yes, with one off switch. The catch is that agents may start spending tokens before you look at the machine.
2. **Should a cut-off command be rerun or handed to its agent?** I recommend handing it over. Rerunning is quicker for checks but risky for releases.

## What I could not confirm

- **Whether plain `reboot` triggers the shutdown delay on athena.** I confirmed that SASE can ask for the delay without special rights. The systemd 257 source says plain `reboot` respects it unless forced. Step 1 tests this for real.
- **Whether a conversation survives a power cut.** I tested killed processes, not lost disk writes.
- **Whether waiting agents can restart in their existing run folder.** This would keep other agents' waits on them intact. If not, use today's relaunch under the same name.
- **macOS behavior.** Everything here was measured on athena.

## Evidence

**Athena, read on 2026-12-26:** the system journal for the shutdown and startup, `~/.sase/procs/procs.jsonl`, the `epic_rearm` log and state, notifications, shell history, and 3,226 agent turns from December for the timing figures.

**Code:**

- `src/sase/procs/supervisor.py:165-260` records any exit signal as a stop.
- `src/sase/monitor/_proc_adapter_helpers.py` turns that into a stopped monitor.
- `src/sase/axe/run_agent_runner_finalize.py:154` records the stop time.
- `src/sase/bead/epic_rearm.py:187` and `src/sase/scripts/_epic_rearm_scan.py` skip those agents.
- `src/sase/llm_provider/_instruction_boundary.py:508` saves conversation IDs after the turn.
- `src/sase/agent/hijack/` and `src/sase/agent/bead_stop/preserve.py` save work and keep workspaces.

**Earlier SASE work:** `plan:202612/rearm_dead_epic_waiters.md`, `plan:202612/rails_reboot_and_gate_fixes.md`, `research:202612/canceled_task_stops_agents/canceled_task_stops_agents__final.md`.

**External:**

- [systemd inhibitor locks](https://systemd.io/INHIBITOR_LOCKS): how a program delays a shutdown.
- [Kubernetes node shutdowns](https://kubernetes.io/docs/concepts/cluster-administration/node-shutdown/): the same approach and its gaps.
- [systemd v257 `reboot` source](https://raw.githubusercontent.com/systemd/systemd/v257/src/systemctl/systemctl-compat-halt.c): read on the web, not through a SASE checkout.
- [systemd soft reboot](https://man7.org/linux/man-pages/man8/systemd-soft-reboot.service.8.html): why it doesn't fit.
- [Claude Code sessions](https://code.claude.com/docs/en/agent-sdk/sessions): where conversations are stored and how they resume.
- [Claude Code issue 18880](https://github.com/anthropics/claude-code/issues/18880): an older version failed to resume after a kill, which I didn't see in 2.1.358.
