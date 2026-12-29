# Project Beads: A Good Idea, If They Stay a Container

**Yes, build it. Keep it small: a container that holds tasks and is never work itself.** Store it as a new *task type* plus one "belongs to" field on each task. A fourth kind of bead would stop older machines from reading the bead store.

Before you start, settle two things: its name, because "project" is taken, and how it relates to goals.

## Why not just link the tasks to another task?

You're right that something is missing. In Obsidian you do make a task for the project, `^prj`, but you never let it act like one. The note holds the tasks. `^prj` stays hidden until the open work runs out, then asks whether the project is finished.

![Two panels. In Obsidian, tasks sit inside a project note and the project's own task is hidden. In SASE today, a grouping task is one more row in the same task list, joined to the others by links.](project_beads_container__cld.png)

*A project note holds work. A grouping task gets mistaken for work.*

| What you get | Obsidian project note | Task + links | Task + dependencies |
| --- | --- | --- | --- |
| Stays out of the way while work is open | Yes | No | Yes, it's blocked |
| Each task shows its group | Yes | Only as one link among many | Only in the command line |
| Clear edge to the group | Yes | No | Yes |
| Canceling the group can take its tasks along | Yes | No | No |

Dependencies come closest, but they say "wait for this", not "belongs to this". Links have no edge at all: follow the links between task beads and 255 of them join into one chain.

SASE has already been burned by a container that looked like work. `sase-ct` was one task for all flaky TUI tests. It collected 62 +1s, was closed and reopened 8 times, and took an epic to retire. Its failures were added as +1s, not as linked tasks, so it isn't exactly your idea. The lesson still holds: a container must refuse +1s and launches.

## Is it worth building?

I think so, because most task beads have no home:

- The sase project has **680 open task beads**, and half are at least 51 days old.
- Only **14** came from Bob, so only those have a project note behind them.
- Grouping already happens by hand. 17 open tasks start their title with "sase-bob:".

**Your migration example is the weaker case.** If you know the components and want them all started, an epic already does that, with phases, order and an agent that lands the result. A project bead fits when you pick tasks one at a time, or when they keep arriving.

```mermaid
---
title: Which way of grouping tasks fits?
config:
  flowchart:
    rankSpacing: 34
    nodeSpacing: 28
    wrappingWidth: 230
---
flowchart TD
  A{{"Must one finish first?"}} -->|Yes| DEP["`**Dependency**
  one task waits for another`"]
  A -->|No| B{{"All parts known now?"}}
  B -->|"Yes, start them together"| EPIC["`**Epic**
  one plan, ordered phases`"]
  B -->|"No, or I'll pick when"| C{{"Is it a real group?"}}
  C -->|"No, just see also"| LINK["`**Link**
  two related tasks`"]
  C -->|"Yes, tasks join over time"| PROJ["`**Project bead**
  proposed: a home for tasks`"]
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class A,B,C decision
  class DEP,EPIC,LINK muted
  class PROJ outcome
```

*A project bead fills one gap: a group that grows over time and that you work through at your own pace.*

## Blockers you may not know about

None of these stops the idea. Each one rules out an obvious way to build it.

**1. A new kind of bead breaks older machines.** I wrote four new shapes into a throwaway store and read each with the bead code installed on this Mac:

| Shape | Can today's version read the store? |
| --- | --- |
| New kind of bead, next to plan, phase and task | **No.** The whole read fails |
| Task nested under another bead | **No.** The whole read fails |
| New task type | Yes |
| New "belongs to" field on a task | Yes |

One bad bead is enough to block the whole store, so use the last two. Standing tasks shipped as a task type too. An older machine could still launch or +1 the container, so update all three machines before you create the first one.

**2. "Project" already means a registered repo in SASE.** `--project` and `+project` both use that meaning. I'd call this a **campaign**, a word that appears nowhere in the docs or the Python source today.

**3. Goals already cover part of this.** A goal is your record of an outcome and how you'll know it's done. An accepted decision (`goal-ledger`) keeps goals separate from beads. The sase project has no active or finished goals yet, so this overlap is cheap to settle now.

**4. Each repo has its own bead store.** SASE refuses dependencies between stores. A migration across sase and bob-cli would meet the same wall.

## Questions for you

| Question | My pick |
| --- | --- |
| What is it called? | Campaign |
| Is it a goal? | No. It lists tasks. A goal could point to it later, but the outcome is written in one place only |
| Must it span repos in the first version? | No. If your first real use is a migration across sase and bob-cli, this changes the design, so tell me now |
| What happens to open tasks when you cancel it? | Ask each time, and show how many tasks and running agents would stop. Obsidian cancels them for you, but no agents are at stake there |
| Can agents use it? | They can add tasks to one. Only you create, close or cancel it |
| Should it mirror an Obsidian project note? | Not at first. A link between the two is enough |

I'd also give each task at most one campaign, as your project notes do. Links can cover the rest.

## The smallest useful version

```mermaid
---
title: How a project bead would live (proposed)
config:
  flowchart:
    rankSpacing: 40
    nodeSpacing: 36
    wrappingWidth: 230
---
flowchart TD
  NEW["`**You create it**
  tasks join and leave`"] --> QUIET["`**Quiet**
  shows progress, like 5 of 12`"]
  QUIET -->|"last open task closes"| ASK{{"Anything left?"}}
  ASK -->|"Yes, add tasks"| QUIET
  ASK -->|"No"| DONE["`**Closed as done**`"]
  QUIET -->|"you cancel it"| CAN["`**Canceled**
  asks about open tasks`"]
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class NEW,QUIET focus
  class ASK decision
  class DONE,CAN outcome
```

*It asks for you once, when its last open task closes. That is the `^prj` behavior you already rely on.*

- **Build:** the task type, the field, a folded group in the Beads tab, a list filter, and the question at the end.
- **Leave out:** campaigns inside campaigns, dates, shared agent instructions, "launch everything", and Obsidian sync.

It touches the shared bead code, the command line and the Beads tab, so plan it as an epic.

**You can try the grouping first, with no new code.** Make one draft task as the container and leave it `open`, so it never asks for triage. Then tag the 17 sase-bob tasks with it:

```bash
sase bead ref add <task-id> bead:<container-id>
sase bead search "bead:<container-id>"
```

If you never run that search, you don't need the feature.

## How I checked

- **Bead counts:** the sase bead store on Dec 28, 2026, with 9,762 beads, of which 1,893 are tasks. The 255-task chain includes closed tasks.
- **Obsidian behavior:** `docs/projects.md` in bob-cli, its decisions on canceling and blocking projects, and `bob projects list`, where all 50 active projects hide `^prj`.
- **Store test:** two beads in a temporary store, read with the installed `sase_core_rs`. It covered creating beads, not editing them later.
- **Trial commands:** I confirmed in the source that search covers references. I did not tag any real tasks.
- **Decisions that apply:** `goal-ledger`, `run-links-to-its-bead`, `canceled-bead-stops-agents`, `rust-core-required`.
