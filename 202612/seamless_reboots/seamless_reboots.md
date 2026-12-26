# Seamless reboots for SASE

> **Research query:** What is the best way to add seamless reboots to the SASE TUI and command line, designed to be intuitive, reliable and beautiful? Critique the plan in general (kill the running agents, then restart them when the machine finishes rebooting): is it a good idea, or would you take a different approach? Clearly call out any justified adjustments to the requirements, and end with a recommended solution.

![Infographic titled "Seamless reboots for SASE: pause agents and keep their workspaces". It shows that 0 of 8 came back automatically on athena, where a reboot stopped 6 agents and 2 watched commands and shutdown erased the records of all 4 waiting agents. Proposed recovery: waiting agents return automatically unless deliberately stopped; working agents continue in the same workspace after sase reboot, and wait for your OK after a plain reboot or crash; a follow-up agent checks the result of a watched command; deliberate stops stay stopped. Before a planned reboot: preview and confirm in the TUI or CLI, authenticate before pausing, and give commits up to 3 minutes, then ask](seamless_reboots_infographic.png)

## Bottom line

**Build it, but change what it promises: SASE brings your agents back after any restart, and `sase reboot` is the careful way to start one.**

Your instinct is right, and killing and restarting is the wrong way to do it. Restarting runs an agent's original prompt from the beginning. It loses the work so far and can repeat a push or a message. SASE can already [stop an agent, keep its workspace and continue there](#pause-working-agents-with-hijack), so use that.

**Fix one bug first.** SASE already has a job that brings waiting agents back after a reboot. This morning it [missed all four that were waiting](#waiting-agents-were-missed), because a normal shutdown makes them erase the record the job looks for. The fix is small, helps every reboot you do, and [everything else depends on it](#build-order).

There are [two questions for you](#questions-for-you). The planner can proceed on both recommendations.

Lead report for `sase-252` · 2026-12-26 · merges the `cdx`, `cld`, `grk` and `gem` [reports](#source-reports) with new checks

## What happened this morning

You rebooted athena at 10:35, just before this research began.

| Time | Event |
| --- | --- |
| 10:35:40 | You ran `reboot`, which athena aliases to `sudo reboot` |
| 10:35:41–10:36:06 | The shutdown stopped 6 agents and 2 watched commands |
| 10:37:45 | Athena was back, and SASE started by itself |
| 10:40:41 | You relaunched two epics by hand (`cld`) |
| 10:45–10:49 | Their six agents started (`cld`) |

SASE brought back none of the eight.

### Waiting agents were missed

The recovery job, `epic_rearm`, looks for each agent's `waiting.json`. When a waiting agent gets a normal stop signal, it deletes that file on its way out. The job's log shows this: 133 waiting agents before the reboot, 129 after, and no increase in the number it counts as lost to a reboot. [The waiting-record diagram](#figure-waiting-record) sets today's path beside the proposed one, where a recorded stop request would separate an ordinary shutdown from a deliberate stop.

<div id="figure-waiting-record">

```mermaid
---
title: "Why do waiting agents disappear on shutdown?"
accTitle: "Waiting records during shutdown, today and under the proposal"
accDescr: "Today a waiting agent deletes its record on shutdown. The proposal keeps the record unless someone requested a stop. On startup the earlier boot's record identifies a lost agent."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 12
    wrappingWidth: 235
---
flowchart TD
  subgraph FIX["Proposed"]
    D["`**Waiting agent**<br/>Gets a stop signal`"]
    Q{{"`**Stop request recorded?**`"}}
    STAY["`**Stop requested**<br/>Stays stopped`"]
    KEEP["`**On exit**<br/>Keeps waiting.json`"]
    BACK["`**At startup**<br/>Recovery finds it`"]
    D -.-> Q
    Q -.->|"Yes"| STAY
    Q -.->|"No"| KEEP
    KEEP -.->|"Earlier boot record"| BACK
  end
  subgraph NOW["Today"]
    A["`**Waiting agent**<br/>Gets a stop signal`"]
    B["`**On exit**<br/>Deletes waiting.json`"]
    C["`**At startup**<br/>Recovery misses it`"]
    A -->|"Normal shutdown"| B
    B -->|"No record remains"| C
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class A,D,Q,STAY focus
  class B,C risk
  class KEEP,BACK outcome
  class D,Q,STAY,KEEP,BACK proposed
  style NOW fill:none,stroke:#C0392B
  style FIX fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_If nobody requested a stop, keeping the waiting record would let SASE find the agent after reboot._

</div>

I ran the job's own code on made-up agents to confirm it:

| How the agent ended | Does the job bring it back? |
| --- | --- |
| Power cut | Yes |
| Normal shutdown | **No, it never sees the agent** |
| You killed it | No, correctly |

So the job works for power cuts and misses ordinary reboots. This corrects two reports. `grk` relies on the job as it is today. `cld` found the failure but blamed a recorded stop time, and fixing only that would change nothing.

### Watched commands lost their follow-ups

Both watched commands were recorded as stopped by a user, so their follow-up agents were canceled. The record does show the difference: your two real stops have a stop request, and these two don't.

## Is this a good idea?

Yes. You reboot athena every 6 to 17 days (`cld`), and each time you have to remember what was running. The failures are also silent.

The weak part of the original plan is that it only covers reboots started from SASE. Your habit is typing `reboot`, and crashes give no warning at all. That is why recovery comes before the button in the [build order](#build-order).

**Waiting for agents to finish first isn't a good default.** In December, when any agent was working, the median wait for all of them to finish was 56 minutes (`cld`). Offer it as [an option](#commands).

## Changes to your requirement

| Change | Why |
| --- | --- |
| **Kill → pause.** Save the changes and keep the workspace | A restart deletes the previous run's files |
| **Restart → continue** in the same workspace, as a new turn | Keeps the work and avoids paying for it twice |
| **Running agents → everything unfinished** | Most of what a reboot loses is waiting or being watched, not running |
| **Added: works after a plain `reboot` or a crash** | That is how most restarts happen |
| **Added: password before pausing** | A mistyped password shouldn't cost you your agents |
| **Added: agents that are committing finish first** | Interrupting a commit can leave repositories half updated |
| **Added: only a person can reboot** | An agent must ask through an approval |
| **Left out for now** | Rebooting other machines, macOS, scheduled reboots, reopening the TUI |

## What you would see

*These are mockups.*

### Before the reboot

Choose **Reboot athena…** in the `Q` menu or the command palette, or run `sase reboot`. All of them show the same preview:

```text
╭─ Reboot athena ──────────────────────────────────────────╮
│                                                          │
│  ●  5 working      pause, then continue where they were  │
│  ◌  8 waiting      keep their place in line              │
│  ◆  1 committing   finishes first, usually under 3 min   │
│                                                          │
│  Needs you afterwards                                    │
│  ▲  notes-cleanup  has no workspace to keep              │
│                                                          │
│  3 approvals stay open.                                  │
│                                                          │
│  y Reboot athena    w Let agents finish    esc Cancel    │
╰──────────────────────────────────────────────────────────╯
```

- It groups agents by **what will happen to them**, not by internal status.
- Anything that won't come back by itself is named. Nothing is dropped silently.
- It follows SASE's other confirmations: `y` confirms, and the default is no.
- After `y`, the panel becomes a checklist: password, committing, pausing, saved, rebooting. `esc` cancels until the last step and resumes everyone.

### After the reboot

Agents start returning before you log in. When you open the TUI, one line sits above the agent list until everything settles:

```text
⏻ athena restarted 10:37 · 12 of 14 back · 1 starting · 1 needs you   ↵ Details
```

A paused agent reads `⏻ PAUSED · reboot`, never `FAILED` or `KILLED`. You get one notification when recovery settles.

### Commands

```text
sase reboot               Preview, confirm, pause agents, reboot
sase reboot -n            Preview only
sase reboot -w 30m        Give agents up to 30 minutes to finish first
sase reboot status        What came back, what is paused, and why
sase reboot resume NAME   Try a paused agent again
```

**Then change one line in your dotfiles:** make the `reboot` alias run `sase reboot` on athena. Your habit gets the careful version, and `sudo reboot` still works if SASE is broken.

## What comes back

```mermaid
---
title: "Which agents come back after a restart?"
accTitle: "How SASE decides which agents come back after a restart"
accDescr: "Agents someone stopped stay stopped. Agents that had not started begin again. Agents that were working continue on their own after sase reboot, and wait for one key after a plain reboot or crash."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 20
    wrappingWidth: 220
---
flowchart TD
  Q1{{"`**Did someone stop it?**`"}}
  Q2{{"`**Had it started work?**`"}}
  Q3{{"`**Was it sase reboot?**`"}}
  STAY["`**Stays stopped**<br/>Nothing restarts it`"]
  AGAIN["`**Starts by itself**<br/>Same name, same place`"]
  CONT["`**Continues by itself**<br/>Same workspace, new turn`"]
  HELD["`**Paused with its work**<br/>One key continues all`"]
  Q1 -->|Yes| STAY
  Q1 -->|No| Q2
  Q2 -->|No| AGAIN
  Q2 -->|Yes| Q3
  Q3 ==>|Yes| CONT
  Q3 -->|"No: plain reboot<br/>or crash"| HELD
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1,Q2,Q3 decision
  class AGAIN,CONT outcome
  class STAY,HELD muted
```

*Proposed. Waiting agents always return, because nothing they did can be repeated. Working agents continue without asking only when you agreed to it in the preview. The pause that `sase reboot` makes doesn't count as someone stopping the agent.*

### Special cases

Some work needs its own rule:

| Work | What happens |
| --- | --- |
| **Committing or finishing** | Gets up to 3 minutes, then SASE asks you. In December 90% finished within about 3 minutes (`cld`) |
| **Watching a command** | The command isn't rerun. Its follow-up agent starts, is told the result is unknown, and checks. Plain `sleep` waits already survive |
| **A check that commits when it passes** | Never commits on an unknown result. It stays paused for you |
| **No workspace of its own** | Listed under "Needs you afterwards". This was 3% of December's agent turns |
| **Approvals and questions** | Unchanged. No process is running |
| **Canceled bead** | Stays stopped, even if you cancel it while the machine is down |

The watched-command row changes documented behavior: today a command lost to a reboot never starts its follow-up.

## How it works

The six rules below belong in `sase-core`, so the terminal, TUI and phone agree (`decisions:rust-core-required`).

### Believe a stop only when someone asked for it

**Rule 1.** If an agent or watched command is told to exit and no stop request is recorded, it leaves its record in place. After startup, a record from an earlier boot with no stop request means "lost to a restart". This needs no shutdown detection, and it treats a reboot like a power cut, which already works.

First, every deliberate stop must record its request. I found two that don't, both undoing a launch that partly failed: `agent/partial_launch.py` and `bead/cli_work_cleanup.py`. That was a quick search, so the plan should include a full one. If a stop is missed, an agent that was meant to stay stopped could come back.

### Leave waiting agents alone before a reboot

**Rule 2.** With [rule 1](#believe-a-stop-only-when-someone-asked-for-it) in place, `sase reboot` only has to handle agents that are working. `epic_rearm` keeps owning epics, and a new startup step covers other waiting agents, such as research swarms.

### Pause working agents with hijack

**Rule 3.** Hijack already stops an agent, keeps the workspace, carries over goals and beads, and starts a successor. Give reboot its own label, because a hijack waits for a person. An agent counts as saved only after its snapshot is read back, since `cdx` found that hijack's snapshot is best effort today.

### Get the password first

**Rule 4.** Athena asks for a password over SSH. Start the privileged step before pausing anything, and have it wait for a "go" from SASE. If SASE cancels or dies, it exits without rebooting. If the reboot itself fails, everyone resumes in place. [The reboot-permission diagram](#figure-reboot-permission) traces the proposed exchange step by step, including the branches where you cancel or SASE dies before the go signal and nothing reboots.

<div id="figure-reboot-permission">

```mermaid
---
title: "When can the proposed reboot proceed?"
accTitle: "Password and go signal for a proposed SASE reboot"
accDescr: "The privileged step waits for SASE even after password entry. It exits without rebooting on cancellation or if SASE dies. Cancellation and a failed reboot both resume agents."
config:
  sequence:
    mirrorActors: false
    actorMargin: 55
    messageMargin: 20
    noteMargin: 10
---
sequenceDiagram
  autonumber
  participant U as You
  participant S as SASE
  participant P as Privileged step
  U-->>S: Confirm preview
  S-->>P: Start privileged step
  U-->>P: Enter password
  Note over P: Wait for go signal
  Note over U,P: SASE waits for commits and asks after 3 minutes.<br/>It pauses working agents and checks their snapshots.<br/>Esc cancels until the reboot step.
  alt You cancel before the signal
    U-->>S: Press Esc
    Note over S: Resume agents
    Note over P: Exit without rebooting
  else SASE dies before the signal
    Note over P: Exit without rebooting
  else Ready to reboot
    S-->>P: Go
    Note over P: Attempt reboot
    opt Reboot fails
      Note over S: Resume agents in place
    end
  end
```

_Under the proposal, the privileged step waits for a separate signal from SASE after authentication, so you can still cancel._

</div>

### Keep one small record per reboot

**Rule 5.** The record is written to disk before the first pause. Each agent is marked "starting" before launch, so an interrupted recovery looks for that agent before trying again. If the result is unclear, ask.

### Start when the machine is ready

**Rule 6.** Check the network, the Git login and the agent's provider first. If one fails, the agent stays paused with the reason. If the machine restarts again within 10 minutes, stop and ask.

### The riskiest part

**An epic could start the same phase twice.** Suppose one phase is paused and its later phases are waiting. The recovery job relaunches the whole epic, and I found nothing in the epic launch code that checks for a paused agent. Until a test proves otherwise, hold an epic's relaunch until its paused phases have continued. [The epic-relaunch diagram](#figure-epic-relaunch) shows where the two paths part: relaunching for the waiting phases could duplicate the paused one unless the recovery job waits for it.

<div id="figure-epic-relaunch">

```mermaid
---
title: "How could an epic start a phase twice?"
accTitle: "Risk of duplicate phases during epic recovery"
accDescr: "With a paused phase and later phases waiting, relaunching the whole epic could start the paused phase twice. The proposed hold delays relaunch until paused phases continue."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 20
    wrappingWidth: 255
---
flowchart TD
  subgraph HOLD["Proposed safeguard"]
    D["`**One phase paused**<br/>Later phases waiting`"]
    E["`**Recovery job**<br/>Holds the epic relaunch`"]
    F["`**Recovery job**<br/>Relaunches the whole epic`"]
    D -.->|"While a phase<br/>is paused"| E
    E -.->|"Once paused<br/>phases continue"| F
  end
  subgraph RISK["Possible failure"]
    A["`**One phase paused**<br/>Later phases waiting`"]
    B["`**Recovery job**<br/>Relaunches the whole epic`"]
    C["`**Duplicate risk**<br/>Phase could start twice`"]
    A -->|"To restore<br/>waiting phases"| B
    B -.->|"If the job misses<br/>the paused phase"| C
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class A,B,D focus
  class C risk
  class E,F outcome
  class D,E,F proposed
  style RISK fill:none,stroke:#C0392B
  style HOLD fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_The proposed safeguard delays relaunching the whole epic until its paused phases continue._

</div>

## Build order

Each step is useful if you stop there.

1. **Fix what a shutdown erases.** Record every deliberate stop, [keep the other records](#believe-a-stop-only-when-someone-asked-for-it), and treat lost watched commands as lost. Also fix their notice, which suggests `sase monitor resume`, a command that refuses them (`gem`).
2. **Bring back everything that was waiting.** Add the startup step, [readiness checks](#start-when-the-machine-is-ready) and [once-only rule](#keep-one-small-record-per-reboot). Start the follow-ups of lost commands.
3. **Add `sase reboot`.** Build the preview first, then pause and continue, and the real reboot last. Paused agents after a plain reboot or crash belong here too.
4. **Add the TUI preview and return line,** then change your alias.

**Test it with real shutdowns.** `epic_rearm` ran for ten days and then failed its first real reboot. Use a disposable virtual machine and try `sase reboot`, a plain `reboot` and a forced power-off, each with an agent in every state above. Never let automated tests reach the real reboot command.

## Questions for you

1. **After a crash or plain reboot, should working agents continue without asking?** I recommend asking, with one key to continue them all and a setting to make it automatic. The catch is that they sit idle until you look.
2. **Should a cut-off command be handed to its follow-up agent?** I recommend yes. Rerunning it is quicker for checks but risky for releases.

The planner can proceed on both recommendations.

## What I could not confirm

- **The fix on a real shutdown.** I tested the recovery job's logic with made-up records, not a reboot.
- **The two working agents this morning.** `cld` reports they were recorded as killed and never returned. I found no surviving stop record for them.
- **The [duplicate-phase risk](#the-riskiest-part).** I read the code but did not run it.
- **Whether other waiting agents relaunch cleanly.** `sase agent restart` refuses prompts that define several agents, so swarms need their own test.

## Where the reports disagreed

| Question | Decision | Why |
| --- | --- | --- |
| Should working agents continue by themselves? (`grk`: no) | **Yes, after `sase reboot`** | You agree to it in the preview |
| Stop waiting agents first? (`gem`: yes) | **No** | Marking them as killed would block recovery if power failed halfway |
| Resume the provider's own conversation? (`cld`: yes) | **Not at first** | Hijack's transcript works for every provider now. `cld`'s three successful tests make this a good later upgrade |
| Refuse to reboot if something can't be recovered? (`cdx`: yes) | **No, name it and let you decide** | A button that is usually disabled is no use |
| Block all new launches during the pause? (`cdx`: strictly) | **Best effort, then list again** | [Rule 1](#believe-a-stop-only-when-someone-asked-for-it) catches anything that slips through |
| Type the hostname to confirm? (`cdx`, `grk`: yes) | **No** | The name is in the title and on the button, and SSH asks for a password |
| Where in the TUI? | **`Q` menu and palette** | It only opens a preview, so it's safe there. Add the Machines tab when remote reboots exist |

## Evidence

### Checked for this report

On athena:

- The system journal for the shutdown, `~/.sase/axe/logs/lumberjack-waits.log` for the 133 → 129 count, and `~/.sase/procs/procs.jsonl` for stop requests.
- `scan_epic_waiters` from this checkout and `epic_rearm_evaluate` in `sase-core-rs` 0.47.1, both on made-up agents.
- 3,335 December agent turns, of which 92 had no numbered workspace.
- Reboot permission is `challenge`, meaning a password is needed. SASE's user service is set to start at boot, and `/tmp` is in memory, so a reboot clears it.

### Code

- `src/sase/axe/run_agent_runner.py:230` and `src/sase/axe/run_agent_wait.py:80` delete the waiting record.
- `src/sase/scripts/_epic_rearm_scan.py` and `src/sase/axe/wait_marker_scan.py` find waiting agents only through that record.
- `src/sase/monitor/_proc_adapter_helpers.py:19` turns any killed command into "stopped".
- `src/sase/axe/runner_kill_provenance.py` already separates a user's kill from any other.
- `src/sase/service/host_lifecycle.py:28` is where the startup step belongs, before the scheduler starts.
- `src/sase/agent/hijack/` holds pause and continue. `src/sase/monitor/resume.py:263` refuses lost commands.

### Decisions that apply

`single-turn-agents`, `host-owned-completion`, `handoffs-end-through-host-completion`, `canceled-bead-stops-agents`, `hold-pull-fail-open`, `rust-core-required`. The rule ["believe a stop only when someone asked for it"](#believe-a-stop-only-when-someone-asked-for-it) deserves its own record.

### Source reports

In this folder: `seamless_reboots__cdx.md` has the most detail on failure cases and disk safety, `seamless_reboots__cld.md` on this morning's reboot and the timing data, `seamless_reboots__gem.md` on reusable code and each kind of work, and `seamless_reboots__grk.md` on command behavior and tests. Web sources are linked there.
