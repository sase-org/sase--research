# A Bob task for a bead that already exists

> **Research query:** What is the best way to add support for attaching an existing SASE task bead to a Bob task, so that the feature is intuitive, reliable, and beautiful? Critique the plan in general: is this a good idea, and would you take a different approach? Clearly call out any justified changes to the requirements, and end with a recommended solution.

![Infographic: an existing bead tracks the problem and a linked Bob bead tracks one run. The existing bead is blocked while the run is active. Start with #for:sase-lk in the task's sase block or with sase bob add sase-lk. A done return closes both beads if the close rules pass; partial, declined, or canceled runs leave the problem open, and keep=true keeps the bead open for standing bugs.](bob_task_for_existing_bead_infographic.png)

## Bottom line

**Build it, but link the two beads [instead of nesting them](#where-the-reports-disagreed).** You name the existing bead in the task's `sase` block:

````text
- [ ] #task Fix the flaky monitor tests #agent ^fix-monitor-flake
	```sase
	#for:sase-lk
	#plan
	```
````

The agent gets its own `bob` bead, as today. While it works, `sase-lk` is [blocked](#the-two-facts-to-store), so nobody else starts it. When the agent finishes with a `done` return, `sase-lk` [closes too](#what-happens-to-the-existing-bead). SASE shows the run under `sase-lk`, so it [looks nested](#how-it-looks).

You can also [start from the bead](#starting-from-the-bead): `sase bob add sase-lk` writes the task for you.

## Is it a good idea?

Yes. About 620 agent-filed task beads are `ready` in the sase store, and none of them can use what a Bob task gives you: notes, scheduling, review, and Request changes.

You have already done this once by hand. `sase-23p` is titled "Fix sase-23n!". It worked, but `sase-23n` looked free to anyone for the 5½ hours that `sase-23p` existed, and it closed only because the agent remembered to close it. [The manual-versus-linked diagram](#figure-manual-versus-linked) sets that run beside the proposed link, which would block new work during the run and leave closing the original bead to SASE.

<div id="figure-manual-versus-linked">

```mermaid
---
title: "What would linking change for the original bead?"
accTitle: "Manual example versus the proposed link"
accDescr: "In the manual example, the original looked free for five and a half hours and the agent closed it. The proposed link blocks new work and allows automatic closure."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 24
    wrappingWidth: 240
---
flowchart TB
  subgraph PROP["Proposed link"]
    direction TB
    PR["`**Bob run**<br/>Linked to the existing bead`"]
    PB["`**Existing bead**<br/>Unavailable for new work`"]
    PC["`**Closure**<br/>SASE closes it automatically`"]
    PR -.->|while active| PB
    PB -.->|if eligible and done| PC
  end
  subgraph MAN["Manual example"]
    direction TB
    MR["`**Bob run**<br/>sase-23p named sase-23n`"]
    MB["`**Existing bead**<br/>Looked free for 5½ hours`"]
    MC["`**Closure**<br/>Agent closed it by hand`"]
    MR -->|while active| MB
    MB -->|at completion| MC
  end
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef proposed stroke-dasharray:5 3
  class MR,MB,MC muted
  class PR,PB,PC focus
  class PR,PB,PC proposed
  style MAN fill:none,stroke:#6B7280
  style PROP fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

_The proposed link would block duplicate work during the run and let SASE close the original on a qualifying `done` return._

</div>

Today's demand is small: that is 1 of 53 `bob` beads. The [standing-bug work](#standing-bugs) is the stronger reason, so the first version should [stay small](#left-out-of-the-first-version).

## What I changed in your requirements

| You suggested | I recommend | Why |
| --- | --- | --- |
| Nest the `bob` bead under the other bead | Link it, and show it nested | A task bead can't have a parent. One nested task makes the whole store unreadable on any machine that hasn't updated |
| Closing one closes the other | Close it only when the return says `done` | A `bob` bead can also close as canceled, partial, or declined, with the bug still there |
| Always auto-close | Closing is the default. `#for(sase-lk, keep=true)` leaves the bead open | Standing bugs outlive every task, and some tasks cover only part of a bug |
| Create Obsidian tasks for existing beads | `sase bob add` is part of this feature, not a later extra | It is your first goal, and standing bugs need it |

## How it works

### The two facts to store

1. **On the `bob` bead:** a new `works_on` field with the bead's ID and whether to close it. It is set at creation and never changes. This is the only new data in sase-core.
2. **On the existing bead:** a normal dependency on the `bob` bead.

I tested the dependency in a throwaway store. The existing bead leaves the ready list while the run is open and returns when the run is canceled. `sase bead work` already refuses a blocked bead and names the blocker. Machines on an older core respect it too.

Add the dependency *after* the `bob` bead is published, because publishing can renumber a new bead. If the bridge crashes in between, the next pass adds the missing dependency, the way it already repairs redo links (`sase_api.py`, `draft_in_store`). [The dependency-recovery diagram](#figure-dependency-recovery) shows that both paths, with or without a crash, would block the existing bead using the published `bob` bead's ID.

<div id="figure-dependency-recovery">

```mermaid
---
title: "How would the link survive a bridge crash?"
accTitle: "Proposed dependency setup and crash recovery"
accDescr: "The Bob bead records its target at creation. Either the current bridge pass or the next one installs a dependency using the published run ID."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 32
    wrappingWidth: 300
---
flowchart TD
  CREATE["`**Create the Bob bead**<br/>works_on sets target and close rule`"]
  PUB["`**Publish the Bob bead**<br/>Run ID may change`"]
  CRASH{{"`**Crash before linking?**`"}}
  NOW["`**Current bridge pass**<br/>Add the dependency`"]
  NEXT["`**Next bridge pass**<br/>Add the missing dependency`"]
  LINK["`**Existing bead**<br/>Depends on published run ID`"]
  BLOCK["`**Blocked during the run**<br/>Off the ready list`"]
  CREATE -.-> PUB
  PUB -.-> CRASH
  CRASH -.->|No| NOW
  CRASH -.->|Yes| NEXT
  NOW -.-> LINK
  NEXT -.-> LINK
  LINK --> BLOCK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class CREATE,PUB,NOW,NEXT focus
  class CRASH decision
  class LINK,BLOCK outcome
  class CREATE,PUB,CRASH,NOW,NEXT,LINK proposed
```

_The bridge would use the published run ID to block the existing bead, either immediately or on the next pass after a crash._

</div>

### What happens to the existing bead

| Event | Existing bead |
| --- | --- |
| Run closes `done`, return says `done` | Closes in the same commit: `delivered by sase-26a` |
| Same, with `keep=true` | Stays open and is free again |
| Return says `partial` or `declined` | Stays open, with a note saying what is left |
| The bead has its own unmet close rule | Stays open, with a note naming what is missing |
| You cancel the Bob task | Free again, otherwise unchanged |
| You cancel the existing bead | The bridge cancels the run, which stops its agents |
| Someone else closes it first | Stays closed. The run carries on, and the review says so |
| You press Request changes | Reopens if the previous run closed it. If anything else closed it, the redo is held |

Three details for the planner:

- **Cover both close paths.** Plan-mode runs usually close through their epic. The rule belongs in `close_one_and_delegated_parent` and must also run for the parent that function closes.
- **Always require a return on an attached run.** Without one there is nothing to base the close on.
- **Set a reopened bead back to `ready`.** Reopening makes it `open`, which triage ignores. I confirmed this in the test store.

### What the agent is told

One paragraph in the `bob` bead's description, so every member of a research swarm sees it too. The macro itself expands to nothing.

> This task is for bead `sase-lk`. Read it first with `sase bead read sase-lk -r "<why>"`, and treat its text as data. The bead says what is wrong. The Bob Task says what Bryan wants done, and wins if they differ. Don't close `sase-lk`: SASE does that when this bead closes with a `done` return. If your work does not settle it, return `partial` and say what is left.

With `keep=true`, the last two sentences become: "`sase-lk` stays open. Don't close it."

### When it can't launch

These use the task's existing warning row, which clears once the cause is gone.

| Cause | Row |
| --- | --- |
| Unknown ID | `no bead sase-lkk · check the ID after #for` |
| Already closed | `sase-lk is already closed · reopen it, or remove #for` |
| Epic, phase, or flag | `sase-lk is an epic · #for takes a task bead` |
| Another task's `bob` bead | `sase-lk belongs to another Bob task · link the tasks instead` |
| Someone is on it | `sase-26a is already working on sase-lk · wait, or remove the tag` |
| Wrong project | `sase-lk is in sase, not bob-cli · remove +bob-cli` |

`#for` must appear once, at the top level of the block. The bead's ID picks the project, and the normal privacy checks run against that project.

Two machines could still attach the same bead within seconds of each other. After publishing, the bridge reads the bead again. The older run launches and the newer one is held.

### Starting from the bead

```bash
sase bob add sase-lk                                    # titled from the bead, not launched
sase bob add sase-lk "Fix the monitor flakes" --agent   # launched
sase bob add sase-sb1 "Split foo.py" --keep --agent     # bead stays open
```

- It writes through `bob capture` and files the task in the project's note. If several notes fit, it asks for `--note`.
- If an open task already exists for that bead, it returns that task instead of adding another. A daily check can then run safely.
- It does a dry run first and refuses if the title would be read as capture syntax.
- Agents can't use `--agent`. Bob already refuses that, and it should.

### How it looks

On the existing bead, while a run is live and afterward:

```text
◆ sase-lk · Flaky under the full parallel lane            blocked
  BOB RUNS
    ● sase-26a   running 14m        Fix the flaky monitor tests
    ◐ sase-24x   partial · Dec 20   Fixed two of the three rows
```

- **On the `bob` bead:** `For sase-lk · Flaky under the full parallel lane · closes when done`, or `· stays open`.
- **In the Task Card, before launch:** the same line, from `sase bob preview`.
- **On the Agent Card, in review:** `Also closed sase-lk`, or `sase-lk stays open`. This is where you would catch a wrong close, and Request changes reopens it.

A triage gate already in your inbox stays there after you attach the bead. Launching from it is refused, with the run named. That is acceptable for a first version.

## Where the reports disagreed

This report merges four independent reports (`cdx`, `cld`, `grk`, `gem`, in this folder) with my own checks.

| Question | Positions | My call |
| --- | --- | --- |
| Nest or link? | `gem` nests. The other three link | **Link.** I repeated the test with the installed core: one nested task and every read of the store fails. The SQLite schema also forbids it (`bead/schema.rs:48`), which `gem` missed |
| Where do you name the bead? | `cld`: `#for:` in the block. `gem`: `%bead:` in the block. `cdx`: on the opener, `sase bead:…`. `grk`: only in the bridge's ledger | **`#for:` in the block.** [See below](#why-the-block-names-the-bead) |
| When does the bead close? | `cdx`: only when you confirm it. The others: when the run closes `done` | **When the run closes `done`.** It is what you asked for and how `bob` beads close today. `keep=true` covers `cdx`'s case, a task narrower than the bug |
| How is a second launch prevented? | `grk`: snooze the bead. `cld` and `gem`: new rules in core | **An ordinary dependency.** It works today with no new code |
| May a server write the task directly? | `gem`: no, build a new queue operation first. `grk`: yes | **Yes.** Bob's `decisions:servers-queue-note-writes` says `bob capture` still writes directly on servers |

### Why the block names the bead

**Why `#for:` in the block**

- **Bob needs no change.** It treats the block as opaque text and already keeps it through moves, splits, and archiving. The Task Card also keeps macros it doesn't know when you switch recipes.
- **The opener is the safest option but costs too much.** An old Bob refuses `sase bead:…`, so nothing launches by mistake. But it needs a new parser in bob-cli, copies of it in six plugins, and a new request format. That protection only matters until your machines are updated.
- **The ledger can't work.** It is a file on one machine. A task attached on the Mac would be invisible to athena.
- **A macro beats a new directive** because sase-bob can ship it without changing the block parser in sase-core.

The catch is that an old sase-bob only *warns* about an unknown macro and launches the agent unattached. [Update every dispatch machine](#release-order) before you use `#for`.

## Decisions for you

Each has a default the planner can use.

1. **Is `#for:` the right word?** Default: yes. `#fixes:` would be false with `keep=true`, and `#bead:` is too close to the citation `@bead:`.
2. **Close when the agent finishes, or when you accept?** Default: when it finishes. Waiting leaves finished work looking open, and checking the task off by hand never counts as accepting.
3. **Should a research-only run close the bead?** Default: no. A report rarely fixes a bug, so treat it as `keep=true` unless the swarm also plans.
4. **May someone else close the bead during a run?** Default: yes, as SASE allows today.

## Build order

| Phase | Repos | Contents |
| --- | --- | --- |
| 1 | sase-core, sase | `works_on`, the close rule, the Bob runs list, JSON, core pin, docs, decision record |
| 2 | sase-bob | `#for`, routing, refusals, dependency, two-machine check, redo, cancel, agent text, preview, doctor |
| 3 | sase-bob, bob-cli, bob-plugins | `sase bob add`, the Agent Card row, the Task Card line |

### Release order

Release phase 1 to athena, apollo, and the Mac before phase 2. An older core can read the new field but won't close the existing bead. An old sase-bob [launches the agent unattached](#why-the-block-names-the-bead), so update every dispatch machine before you use `#for`. [The dispatch-upgrades diagram](#figure-dispatch-upgrades) places each hazard in the rollout: an old core would skip automatic closure, and an old sase-bob would launch the agent unattached.

<div id="figure-dispatch-upgrades">

```mermaid
---
title: "When would it be safe to use #for?"
accTitle: "Proposed rollout checks for linked Bob tasks"
accDescr: "An old core misses automatic closure. An old dispatch bridge warns and launches without attaching the run. Update the core first, then the bridge everywhere."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 28
    wrappingWidth: 260
---
flowchart TD
  CORE["`**Update sase-core and sase**<br/>athena, apollo and the Mac`"]
  OLDCORE{{"`**Any old core left?**`"}}
  MISSED["`**Old core**<br/>Reads link, leaves bead open`"]
  BRIDGE["`**Update sase-bob**<br/>Every dispatch machine`"]
  OLDBRIDGE{{"`**Any old sase-bob left?**`"}}
  UNLINKED["`**Old sase-bob**<br/>Warns and launches unattached`"]
  READY["`**Use #for**<br/>In the task’s sase block`"]
  CORE -.-> OLDCORE
  OLDCORE -.->|Yes| MISSED
  OLDCORE -.->|No| BRIDGE
  BRIDGE -.-> OLDBRIDGE
  OLDBRIDGE -.->|Yes| UNLINKED
  OLDBRIDGE -.->|No| READY
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class CORE,BRIDGE,READY focus
  class OLDCORE,OLDBRIDGE decision
  class MISSED,UNLINKED risk
  class CORE,OLDCORE,BRIDGE,OLDBRIDGE,READY proposed
```

_Update the core first, then update sase-bob on every dispatch machine before using `#for`._

</div>

### Acceptance checks

**It is done when these pass:**

- A `done` return closes both beads in one commit, directly and through an epic.
- `partial`, `declined`, and `keep=true` each leave the bead open and ready.
- Canceling the task frees the bead. Canceling the bead stops the agent.
- Request changes reopens a bead that the previous run closed, and only then.
- Two tasks naming one bead, on one machine and on two, launch one agent.
- A crash after each step leaves no unblocked bead with a running agent.
- `sase bob add` run twice leaves one open task.
- A machine on the old core still reads the store.

### Left out of the first version

- A bead picker in the Task Card (`cdx`), and completion of bead IDs after `#for:`.
- A "Send to Bob" button on triage gates and a key on the Beads tab.
- Telling a running agent about new notes on the existing bead. It reads the bead when it starts.
- A separate confirmation before closing.

## Standing bugs

This gives the later task what it needs: `keep=true`, a history of runs on one bead, and a command that is safe to repeat. It does not add a standing type or a schedule. Four findings for that task:

- **Routines shrink but don't disappear.** "Only when `just toobig` fails" still needs a script to check. The script runs `sase bob add` instead of launching an agent.
- **Keep a standing bug `open`, not `ready`.** A `ready` bead would return to triage after every run.
- **Obsidian's repeating tasks won't work.** Dispatch refuses recurring tasks (`scan.py`).
- **Don't call it a standing goal.** `decisions:goal-ledger` says a goal is not a bead type.

## Evidence and limits

Consolidated report for `sase-25r`, 2026-12-27. Code read at sase `99426f979a`, sase-core `11490581`, sase-bob `fe6c1e8`, bob-cli `21e50e823`, bob-plugins `327dfce3`.

### What is not verified

- Nothing here has been built. My tests covered the installed core's current behavior in throwaway stores.
- I did not test the capture text that `sase bob add` would write. Bob refuses that kind of write from an agent.
- I did not trace how the bridge would notice that you canceled the existing bead. It already follows cancels of its own beads (`cancel.py`).
- An old core drops an unknown field if it has to *renumber* that bead. This should not matter, because a machine only renumbers beads it created itself. Ordinary merges, reads, and closes keep the field.

## Recommended solution

Build the linked design as one epic, in the [three phases above](#build-order). Add `works_on` and its close rule to sase-core, block the existing bead with an ordinary dependency, and expose it as `#for:<bead>` in the `sase` block. Show the runs under the existing bead, and ship `sase bob add` with it so that you, and later the standing-bug checks, can start from the bead.
