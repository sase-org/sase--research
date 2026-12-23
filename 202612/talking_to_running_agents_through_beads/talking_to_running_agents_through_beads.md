# Talking to a running agent through its bead

> **Research query:** Lead the design of a feature that tells an agent when the bead it is working on has changed, and make it intuitive, reliable and beautiful. What is the best way to implement it, is it a good idea, and would you take a different approach? Clearly call out any justified adjustments to the requirements, and recommend a solution.

![Infographic: talk to a running agent through its bead. Of 1,141 agent turns on one machine over one week, 72% never ran sase tool and 5% ran no sase command. A plain sase bead note shows a reminder at the next sase command and lets a running monitor finish; adding -i confirms the monitor has stopped, then starts one follow-up with the note. A note moves from Saved to Shown to Read, or is marked Too late if finishing had begun. Unread changes get one recovery turn; if still unread, the run fails, the work is held and the bead stays open.](talking_to_running_agents_through_beads_infographic.png)

## Bottom line

**Build it, with changes.** All four researchers reached the same answer independently. The bead already holds the scope, its history and an audited read, so it is the right place to talk to a running agent.

Built exactly as written, though, it would fail in four ways:

1. **Most agents would never see the message.** 72% of agent turns never run `sase tool`. Only 5% never run any `sase` command (cld, 1,141 turns).
2. **Killing the monitor would silence the agent.** `sase monitor stop` cancels the follow-up, so nobody is left to read your note.
3. **A bead can close with no agent looking.** A monitor with a prepared completion commits and closes by itself. Neither requirement covers this.
4. **"Any change" is mostly noise.** SASE records its own bookkeeping under your email address: 2,886 link events since November 22.

The [changes to your requirements](#changes-to-your-requirements) address all four: a message from [every `sase` command](#what-the-agent-sees), a stop that also [starts the follow-up](#interrupting-a-monitor), a [check before prepared completions commit](#figure-prepared-completion), and a filter on [which changes count](#deciding-what-is-unread).

The [recommended solution](#recommended-solution) is one epic in five phases. After phase 2 you can talk to running agents. Demand is [unproven](#demand-and-alternatives), which argues for shipping in stages and stopping if you don't use it.

Editing the task in Obsidian will still not reach the agent after this ships. That is a separate task you already have, covered under [Bob and Obsidian](#bob-and-obsidian).

## How it works

```mermaid
---
title: "How does a bead change reach a running agent?"
accTitle: "Path of a bead change to a running agent"
accDescr: "A change from someone else is shown at the agent's next sase command, or an interrupt stops its monitor and starts the follow-up. If the change is still unread when the turn ends, the agent gets one recovery turn. If it is still unread after that, the run fails and its work is held."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 20
    wrappingWidth: 260
---
flowchart TD
  EDIT["`**Bead changes**<br/>made by someone else`"]
  Q1{{"`**Interrupt chosen?**`"}}
  NUDGE["`**Reminder**<br/>at next sase command`"]
  STOP["`**Monitor stopped**<br/>follow-up starts now`"]
  Q2{{"`**Read by turn's end?**`"}}
  RETRY["`**One recovery turn**<br/>read, edit, declare again`"]
  DONE["`**Normal completion**<br/>commit and close`"]
  FAIL["`**Run fails**<br/>work held, bead open`"]
  EDIT --> Q1
  Q1 -->|No| NUDGE
  Q1 -->|"Yes, and a<br/>monitor is running"| STOP
  NUDGE --> Q2
  STOP --> Q2
  Q2 -->|Yes| DONE
  Q2 -->|No| RETRY
  RETRY -->|read| DONE
  RETRY -->|"still unread"| FAIL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class EDIT,NUDGE,STOP,RETRY focus
  class Q1,Q2 decision
  class DONE,FAIL outcome
```

*A change waits for the agent's next `sase` command unless you interrupt its monitor. Either way, the agent must read it before the run can finish.*

### What you do

Add a note as you do today. To stop the running monitor too, add `-i` / `--interrupt`, or tick a box in the TUI's existing **Add note** dialog. The reply always says what will happen:

```text
$ sase bead note sase-23i "Keep the existing JSON shape."
Noted on sase-23i. Its agent is waiting on a monitor (just check, 8m so far)
and will see this when the check finishes.
To stop the check now, add -i to a note.

$ sase bead note -i sase-23i "Stop. Use tests/fixtures/new."
Noted on sase-23i. Stopped just check after 8m 14s.
The agent is starting again with your note.
```

If no agent is running, it says so. The TUI box is off by default and names the command it would stop.

The bead then shows how far the change got: **Saved**, **Shown** (reminder printed), **Read 18:26**, or **Too late** (it arrived [after finishing began](#enforcing-the-read)). "Read" means SASE showed the agent the change. It can't prove the agent understood or obeyed.

### What the agent sees

The first `sase` command after a change ends with this:

```text
◈ BEAD CHANGED · sase-23i · 2 unread changes
  + note from Bryan          18:12
  ~ description edited       18:14
  Read them before you continue:
    sase bead read sase-23i -r "Review bead changes"
```

Later commands print a one-line version until the agent reads it. If you cancel the bead, the heading says **BEAD CANCELED**.

- It prints last, on stderr, and never changes the exit code, so JSON output stays valid.
- It names the change but doesn't quote it. The text arrives only through the audited read, marked as quoted data.
- That read puts a **Changed since your last read** section at the top.
- Monitored commands, background jobs and people never see it.

## Changes to your requirements

| You asked for | I recommend | Why |
| --- | --- | --- |
| Any change notifies | Only changes that matter, made by someone else | The rest is bookkeeping |
| Message from `sase tool` | Message from every `sase` command | 72% of turns never run `sase tool` |
| A Bob note can kill the monitor | An explicit `-i` option on any bead's note, never a phrase in the text | Pasted or synced text must not be able to kill a process |
| Kill the monitor | Stop it **and start the follow-up** | A plain stop leaves the agent silent |
| "Immediately, definitely" | Ask it to exit, force-kill after 5 seconds, confirm it is gone | If that can't be confirmed, say so and don't start a second agent |
| Add or modify a finalizer | Build the check into the completion controller | Re-running a finalizer can't make an agent read. It needs a new turn |
| Fail after one retry | Same. The retry may edit files, and a failed run's work is held, not committed | Reading a change often means more work |
| Teach agents in a skill | Put the command in the reminder itself, plus one line in the worker prompt | Agents that need the skill won't open it |
| *(added)* | Check prepared completions before they commit | They can skip your note entirely |
| *(added)* | Refuse `sase bead close` while changes are unread | SASE doesn't reopen a bead closed by a run with no file changes |
| *(added)* | Show Saved, Shown, Read or Too late | Otherwise you are typing into a void |

## Demand and alternatives

This is the right approach, but demand is unproven. Since November 22, I found only three notes and two cancellations under your address on beads already in progress. That is expected when nobody is listening, but it argues for shipping in stages and stopping if you don't use it.

| Alternative | Why not |
| --- | --- |
| Hijack, then continue | Works today and is right for stopping an agent. Too heavy for "also handle empty input" |
| Separate message channel | Splits the scope across two places. Revisit it for agents with no bead |
| Provider-specific live input | Covers one provider at a time |
| Restart the agent on each edit | Throws away good work |

## Bob and Obsidian

Three vault tasks cover this area:

- **This one:** SASE tells the agent its bead changed.
- **`^bob-task-changes-trigger-bead-changes`:** an Obsidian edit adds a note to the bead. It is blocked on this task.
- **`^bead-card`:** a card that controls agents from Obsidian.

Keep them separate, and do the second one next. Until then, use the CLI or TUI. That sync should add notes with `origin: bridge` and get no special treatment here. Its privacy checks matter: this project's bead store is public, so text typed under a running task could be published within minutes.

## Design details for the planner

### Deciding what is unread

**Compare sets of event IDs, not times.** Unread means the relevant events on the bead, minus those already shown to this agent session, minus its own. Events can merge in late with older timestamps, and bead times only have one-second precision, so "newer than my last read" misses real changes. cdx reproduced this against the real merge code.

- **Starting point:** the bead as it was when the agent's prompt was built. Follow-up turns inherit the record.
- **Counts as a read:** a full or JSON `sase bead read` with a reason, recorded after the output prints. A `compact` read doesn't count.
- **Storage:** a small per-session file on the host. Never write read status back to the bead.

| Must be read | Never notifies |
| --- | --- |
| Notes added, edited or removed | Links, references, dependencies |
| Title, description, design, Bob task and feedback text | Assignee and claim changes |
| Bead closed, canceled or reopened by someone else | +1s, snoozes, returns, SASE's own notes |

**Record who made each change.** Add an optional `origin` to bead events: human, agent, bridge or host. The author field can't do this. Of 22 notes under your address since November 22, 8 were SASE's "NO COMMIT" notes and 10 were mirrored Bob attachments. The event format has no strict-field check, so older readers should ignore the new field.

This logic belongs in `sase-core` (`decisions:rust-core-required`).

### Checking cheaply, and never from stale data

Each local bead write updates a small signal file. Every `sase` command compares it with the session's record, with no git access. The signal is only a hint. Completion checks the real store.

Workspaces hold their own bead clones, refreshed in the background with a 120-second limit. If the signal names an event the local clone lacks, `sase bead read` must refresh first. Otherwise the agent is told to read a change it can't see. [The refresh-before-read diagram](#figure-refresh-before-read) traces the proposed order: a signal alone can trigger the reminder, but a stale copy is refreshed before the change is shown and recorded.

<div id="figure-refresh-before-read">

```mermaid
---
title: "How would an agent read an edit missing locally?"
accTitle: "Proposed read of a bead after a local change signal"
accDescr: "A command compares a signal with the session record. A full read with a reason refreshes a stale copy first, then prints changes before the session records the read."
config:
  sequence:
    actorMargin: 16
    width: 112
    height: 46
    messageMargin: 26
    mirrorActors: false
---
sequenceDiagram
  autonumber
  participant A as Agent
  participant C as sase
  participant S as Session record
  participant B as Local copy
  A-->>C: Run a command
  C-->>S: Compare signal<br/>with record
  C-->>A: Name the changes<br/>in a reminder
  A-->>C: Request a full read<br/>with a reason
  opt Local copy lacks the signaled event
    C-->>B: Refresh before reading
  end
  C-->>A: Print the bead<br/>with changes first
  C-->>S: Record the read
```

_When the local copy lacks the signaled edit, the proposed read refreshes it first and records the read only after printing._

</div>

### Interrupting a monitor

1. Save the note, then a durable interrupt request, then signal.
2. Reuse Hijack's stop path (`agent/hijack/_stop_monitor.py`), which confirms the exact monitor before signaling and waits for it to exit.
3. **Keep the monitor state `stopped`, and record the interrupt separately.** Handle it in `monitor/_settlement_followup.py`, beside the existing Hijack check. Label it **INTERRUPTED** in the UI.
4. Start one follow-up in the same workspace, led by the change and a warning that the partial output proves nothing. Never run the prepared completion.

[The interrupt follow-up diagram](#figure-interrupt-follow-up) shows the proposed branches: a finished monitor keeps its normal follow-up, and otherwise one follow-up starts only after the stop is confirmed.

<div id="figure-interrupt-follow-up">

```mermaid
---
title: "When would an interrupt start a follow-up?"
accTitle: "Proposed handling of an interrupt on an eligible running or finishing monitor"
accDescr: "If the monitor already finished, its normal follow-up carries the reminder. Otherwise the host must verify the monitor and confirm it stopped before starting one recorded or default follow-up."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 250
    padding: 12
---
flowchart TD
  DONE{{"`**Monitor already finished?**`"}}
  NORMAL["`**Normal follow-up**<br/>Carry the reminder`"]
  STOP["`**Verify the monitor**<br/>Ask it to exit`"]
  FORCE["`**Send kill signal**<br/>Force the stop`"]
  EXIT{{"`**Exit confirmed?**`"}}
  HOLD["`**Report uncertainty**<br/>No second agent`"]
  NEXT{{"`**Follow-up recorded?**`"}}
  SAVED["`**Recorded follow-up**<br/>Lead with the change`"]
  DEFAULT["`**Default follow-up**<br/>Read, then continue`"]
  DONE -.->|Yes| NORMAL
  DONE -.->|No| STOP
  STOP -.->|"still running<br/>after 5 seconds"| FORCE
  FORCE -.-> EXIT
  STOP -.->|"exits sooner"| EXIT
  EXIT -.->|No| HOLD
  EXIT -.->|Yes| NEXT
  NEXT -.->|Yes| SAVED
  NEXT -.->|No| DEFAULT
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class DONE,EXIT,NEXT decision
  class NORMAL,STOP,FORCE,SAVED,DEFAULT focus
  class HOLD risk
  class DONE,EXIT,NEXT,NORMAL,STOP,FORCE,SAVED,DEFAULT,HOLD proposed
```

_The proposed interrupt requires confirmed exit after either stop attempt. If the monitor already finished, its normal follow-up carries the reminder._

</div>

Cases to handle:

- **No follow-up recorded:** use a default one ("read the change, then continue"). This applied to 71 of 357 bead-bound monitors in December.
- **Monitor already finished:** its normal follow-up carries the reminder.
- **Monitor not started yet:** skip the command and go straight to the follow-up.
- **Several agents on one bead:** everyone assigned sees the change, but only the assignee's monitor stops.
- **SASE's own epic-launch monitors:** wait, and say so. Killing one could leave an epic half launched (cld).
- **Who can use it:** people only, on the machine running the monitor.

### Enforcing the read

1. **In the same turn, for free.** `sase final context` lists unread changes. `sase final submit`, `sase final prepare`, `sase bead close`, `sase monitor start` and `sase plan propose` refuse until they are read. Most misses should end here.
2. **One recovery turn.** Model it on `declaration_recovery.py`, but allow file edits, which that prompt forbids. If the declaration is missing too, one turn covers both.
3. **Then fail.** Don't commit, keep the bead open and notify you.

Set a cutoff: refresh once when finishing starts and check against that version. A later edit is marked **Too late** and never fails the run. [The prepared-completion diagram](#figure-prepared-completion) contrasts a monitor that can commit and close on its own today with the proposed check, which would block on changes unread at the cutoff.

<div id="figure-prepared-completion">

```mermaid
---
title: "Can a monitor close a bead with an unseen edit?"
accTitle: "Prepared completion today and under the proposal"
accDescr: "A monitor can commit and close on its own today. The proposal checks the bead when finishing starts. An unread change at that point blocks completion."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 10
    padding: 10
    wrappingWidth: 250
---
flowchart TD
  subgraph NEW["Proposed"]
    C["`**Prepared completion**<br/>Monitor can finish`"]
    D["`**Refresh the bead**<br/>Set the cutoff`"]
    Q{{"`**Unread changes at cutoff?**`"}}
    E["`**Blocked**<br/>Agent must read`"]
    F["`**May proceed**<br/>Commit and close`"]
    C -.->|"as finishing starts"| D
    D -.-> Q
    Q -.->|Yes| E
    Q -.->|No| F
  end
  subgraph TODAY["Today"]
    A["`**Prepared completion**<br/>Monitor can finish`"]
    B["`**Commit and close**<br/>Edit can go unseen`"]
    A -->|"without an agent"| B
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class A,C,D,F focus
  class B,E risk
  class Q decision
  class C,D,Q,E,F proposed
  style TODAY fill:none,stroke:#3B78C2
  style NEW fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

_The proposed check would block automatic completion for unread changes at the cutoff. Later edits would be marked Too late._

</div>

## Where the reports disagreed

| Question | Decision | Reason |
| --- | --- | --- |
| Commit or hold a failed run's work? | **Hold** (cdx, grk, gem) | cld feared lost work, but SASE already snapshots uncommitted repositories when finalizing fails. Committing would land work that ignored you |
| New `interrupted` monitor state? | **No** (cdx) | Hijack already works this way. A new state means changing a fixed list in `sase-core`, and unrecognized outcomes fall back to the "failed" branch. Tool runs also already use `interrupted` for Ctrl-C |
| New `sase bead tell` command? | **No**, extend `note` (cdx, cld, gem) | One verb to remember. I kept grk's reply style |
| Quote the note in the reminder? | **No** (cdx, cld, gem) | Quoting it makes the audited read look optional |
| Must agents read new dependencies? | **Not yet** (grk) | SASE recorded 320 of them under your address since November 22. Revisit once events carry an origin |
| Claude hook first or later? | **Later, but include it** | It works, but helps only one provider |
| Include Obsidian sync? | **No** (grk) | It is already a separate task |

### Claude hook test

I ran headless Claude with a `PostToolUse` hook, and the injected message reached the model right after its next tool call. None of the reports had tested this. It could cut the typical wait from about 2 minutes to under 30 seconds, based on cld's timings.

## Recommended solution

One epic, in this order:

| Phase | Delivers | Size |
| --- | --- | --- |
| 1. Core | Event origin, unread set, read record, "Changed since your last read" | large |
| 2. Reminder | Message on every `sase` command and in follow-ups, prepared-completion check, Saved/Shown/Read, worker prompt text | large |
| 3. Enforcement | Refusals, one recovery turn, hold and notify, Too late | large |
| 4. Interrupt | `-i`, the TUI box, stop and follow-up | large |
| 5. Claude hook | Faster reminders for Claude agents | small |

The details are in [Deciding what is unread](#deciding-what-is-unread) (phase 1), [What the agent sees](#what-the-agent-sees) (phase 2), [Enforcing the read](#enforcing-the-read) (phase 3), [Interrupting a monitor](#interrupting-a-monitor) (phase 4) and [Claude hook test](#claude-hook-test) (phase 5).

**After phase 2 you can talk to running agents.** Have it also log every run that phase 3 would have failed, and review a week of those before turning enforcement on. Enforcement ships before interrupt, so an interrupted agent can't finish without reading why.

### Acceptance tests

It is done when tests show that:

- An agent's own notes, returns and closes never trigger a reminder.
- A late-merged change with an old timestamp still shows as unread.
- A change during a turn, a monitor or a prepared completion always reaches an agent before the bead closes.
- An agent that ignores everything gets exactly one recovery turn. Its work is then held and its bead stays open.
- An interrupt that races a finishing monitor starts one follow-up, never zero or two.
- A command that ignores the polite stop, or leaves a child process running, is never reported as stopped.
- `sase monitor stop` behaves exactly as it does today.

### Open questions, with defaults

1. **How should you interrupt from Obsidian?** Default: a button on the bead card, not a text marker. If you want text, use `INTERRUPT:` as the first line of a new note.
2. **Must agents read notes from other agents?** Default: yes. They are rare and often report breakage in the same work.
3. **Should canceling a bead also stop its monitor?** Default: no. The reminder says CANCELED, and Hijack still stops agents.
4. **Should this get a decision record?** Default: yes, once you approve the plan. It reverses the [delegation design](../bob_sase_delegation_design/bob_sase_delegation_design.md), which judges a task edited mid-run against its original snapshot.

## Evidence and limits

### Source reports

Consolidated research report · 2026-12-22 · bead `sase-23i` · merges the [cdx](talking_to_running_agents_through_beads__cdx.md), [cld](talking_to_running_agents_through_beads__cld.md), [grk](talking_to_running_agents_through_beads__grk.md) and [gem](talking_to_running_agents_through_beads__gem.md) reports with my own checks

### What I checked

I checked `sase` at `4bd59363ff` and `sase-bob` at `e164684` and `sase-core` at `c93dba56`:

- Failed runs: `finalizers/_failed_close_recovery_apply.py` and `_assess.py` snapshot unlanded repositories and skip runs with none.
- No hidden extra retry: `decisions:below-floor-strands-escalate` exempts failed runs.
- Stop and settlement: `turns/settlement.py`, `monitor/outcome_policy.py`, and `continuation/policy.rs` in `sase-core`.
- December monitors on this machine: 840 finished, 357 tied to a bead, 2 stopped by hand. 115 carried a prepared completion, and 24 of those finished with no agent.

### Not verified

- The interrupt design is based on reading the code. Nothing was prototyped.
- The turn and wait figures are cld's, from one week on this machine. I didn't repeat them.
- The [Claude hook test](#claude-hook-test) was one run with one model. Codex has hooks too, but I didn't test them.
- Outside Claude, SASE can't tell a helper agent's read from its parent's. A helper could clear a change without passing it on, so `sase final context` should list every change read that turn.
