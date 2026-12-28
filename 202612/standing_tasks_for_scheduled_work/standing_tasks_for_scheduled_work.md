# Standing tasks: a home for every scheduled agent

> **Research query:** What is the best way to implement the plan that agents launched via SASE routines should require a "recurring task"? Is this a good idea, or would you take a different approach, including to its name and to how it is represented in Obsidian and SASE? Design it to be intuitive, reliable and beautiful, clearly call out any justified changes to the requirements, prefer a safe launch with excellent evidence over a pilot, and end with a recommended solution.

![Infographic of the standing-task proposal: a standing task stays open until you close it and holds runs that each fix one item; a run still waiting after 6 hours says why, 2 misses set the same item aside, and 3 misses in a row pause the task; file splits and docs stay in SASE while releases are reviewed in Obsidian; both jobs are compared for one day before switching](standing_tasks_for_scheduled_work_infographic.png)

## Bottom line

**Verdict: [build it](#recommended-solution), in one launch, but [smaller than the brief](#what-i-would-change-in-your-requirements) and most of the reports suggest.** Call the long-lived thing a **standing task** and each piece of work under it a **run**.

A standing task is a task bead whose title is a statement that should stay true, such as "Python files stay within 700 lines". It stays open until you close it. A scheduled job checks the statement. If it's false, [SASE records a run](#how-it-works), starts the agents, and then checks again.

Your routines keep doing the checking. They lose the right to start agents without a standing task.

*Lead report for bead `sase-26h` · December 27, 2026 · merges four independent reports with my own checks*

### Two things to fix now

Fix these now, without waiting for this feature:

1. **The sase docs refresh can't start.** Its agent has been queued since December 26 at 13:32. The `refresh_docs` routine sets `wait_runners: 1`, so its agents start only when nothing else is running. Raise it in `sase_athena.yml`. The split job uses 5, but a split has also been queued since 16:59 today, so 5 can still mean a long wait on a busy day.
2. **bob-cli hasn't released since December 16.** The dev-30 report traced the block to one Mac-only test, `bob-cli-14e`. That bead is already marked ready and has four +1s. It's waiting for someone to launch it.

## Is it a good idea?

**Yes, but not mainly because it replaces routines.** Only two of your jobs start agents today: `toobig_split` and `refresh_docs`. A longer job history and an alert for stuck agents would be a cheaper fix for those two.

The better reason is what comes next. Release repairs need four things that a job can't give you today:

- **A switch for each project,** so you can pause one without editing config.
- **A lasting record.** A job keeps its last 10 finished runs. At one check every 10 minutes, that can be under two hours.
- **Proof that the work helped,** not just that an agent ended.
- **A brake.** Your two global launch limits are set to 1,000,000, so they stop nothing.

The docs job shows the cost of not having these. Of its last five launches for sase, one succeeded, three died before finishing, and one is still queued. I found no notification that names any of those four. Meanwhile 164 commits have landed since the last good refresh, against a limit of 100.

If you decide against release runs, I'd take the cheap fix instead.

## What I would change in your requirements

| You asked for | I'd do this | Why |
| --- | --- | --- |
| **The name "recurring task"** | **Standing task**, with **runs** below it | In Bob, a recurring task makes its next copy when you finish it. This one does nothing while its statement is true. |
| **1.** Glossary entries | Yes, one in each repo | [Drafts are below](#glossary-drafts). |
| **2.** Four first uses | File size and docs now, summaries later | See [Which ones to create](#which-ones-to-create). |
| **3.** A command for agents | Yes: `sase standing start` | An agent's call becomes [a request that you approve](#commands). |
| **4.** "Gates" that run an executable | Keep today's job scripts and call them **checks** | Jobs already return structured output. In SASE, a gate means a person decides. |
| **5.** Daily or weekly public releases | Repair bob-cli's daily release; drive a weekly one for sase | bob-cli already has a daily release job. You chose weekly for sase in `sase-264.1`. |
| **6.** Required attachments | Leave out for now | None of the first uses needs a file from you. Each run carries its check's output instead. |
| **7.** Support the release train | Yes, as the same task as the weekly sase release | A second path to publish would add risk and no benefit. |
| Children nested under the bead | **Link** them and display them as nested | SASE's store rejects a task inside a task. |
| Every child is an Obsidian task | Only [the runs you want to review](#what-reaches-obsidian) | File splits landed 125 commits in 30 days, 31 of them on one day. |

"Lives forever, or until manually closed" stays exactly as you wrote it.

## How it works

```mermaid
---
title: "When does a scheduled job start an agent?"
accTitle: "Life of one run of a standing task"
accDescr: "A job checks a statement. If it is true, or cannot be checked, nothing starts. If it is false and an open standing task is free, SASE records a run and then starts agents. The same check then looks at the same item again. A pass closes the run as done. A miss is counted. Two misses on one item set that item aside, and three misses in a row pause the standing task."
config:
  layout: dagre
  flowchart:
    rankSpacing: 28
    nodeSpacing: 24
    wrappingWidth: 240
---
flowchart TD
  C["`**A job runs its check**<br/>on its usual schedule`"]
  T{{"`**Is the statement true?**`"}}
  G{{"`**Standing task open<br/>and free?**`"}}
  Z["`**Nothing starts**<br/>the reason is recorded`"]
  R["`**SASE records a run**<br/>then starts the agents`"]
  A{{"`**Is that item fixed?**`"}}
  F["`**Run closes as done**<br/>standing task stays open`"]
  M["`**A miss is counted**<br/>a later check may retry`"]
  S["`**Item set aside**<br/>other items continue`"]
  P["`**Standing task pauses**<br/>and tells you once`"]
  C --> T
  T -->|"yes, or can't tell"| Z
  T ==>|"no"| G
  G -->|"no"| Z
  G ==>|"yes"| R
  R ==> A
  A ==>|"yes"| F
  A -->|"no"| M
  M -->|"2nd miss on<br/>this item"| S
  M -->|"3rd miss<br/>in a row"| P
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class C,R focus
  class T,G,A decision
  class Z,F,M,S,P outcome
```

*An agent starts only when a statement is false and an open, free standing task covers it. The same check then decides whether the run worked.*

One new line connects a job to its standing task:

```yaml
toobig_split:
  script: bugyi_chop_toobig_split
  run_every: 10m
  standing: file-size     # new: no open standing task with this key, no agents
  runs:                   # new and optional
    per_day: 12
    review: misses        # or: each
```

The key is stored on the bead, and each project has its own standing task. That makes **the bead the on/off switch for one project**. The check, schedule and prompts stay in your config. The bead never holds a command to run. [The project-controls diagram](#figure-project-controls) follows one proposed docs job into each project, where its standing task could be waiting, up to date or missing.

<div id="figure-project-controls">

```mermaid
---
title: "How would one docs job serve three projects?"
accTitle: "Proposed project controls for the docs job"
accDescr: "In this mock-up, the same job key finds distinct standing tasks in sase and fleet. The first is waiting and the second is up to date. In actstat there is no standing task, so no agents start."
config:
  flowchart:
    rankSpacing: 36
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TB
  subgraph CONFIG["Job configuration"]
    JOB["`**Docs job**<br/>Check, schedule and prompts`"]
  end
  subgraph SA["sase project"]
    S["`**Standing task**<br/>Docs match<br/>the code`"]
    W["`**Waiting 7 hours**<br/>Machine is full`"]
  end
  subgraph FL["fleet project"]
    F["`**Standing task**<br/>Docs match<br/>the code`"]
    T["`**Up to date**<br/>Checked 40 min ago`"]
  end
  subgraph AC["actstat project"]
    A["`**No standing task**<br/>for this job`"]
    N["`**No launch**<br/>for this project`"]
  end
  JOB -.->|"Key matches"| SA
  JOB -.->|"Key matches"| FL
  JOB -.->|"No match"| AC
  S -.->|"Status"| W
  F -.->|"Status"| T
  A -.->|"Result"| N
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class JOB,S,F focus
  class W,A,N muted
  class T outcome
  class JOB,S,F,W,T,A,N proposed
  style CONFIG fill:none,stroke:#3B78C2
  style SA fill:none,stroke:#3B78C2
  style FL fill:none,stroke:#3B78C2
  style AC fill:none,stroke:#6B7280
```

_In this proposed example, sase waits for capacity, fleet is up to date, and actstat lacks the standing task needed to launch agents._

</div>

### Rules that make it reliable

1. **One open run at a time** for each standing task.
2. **Record first, launch second.** Each run bead carries the job run's ID. After a crash, SASE finds that bead and continues. It never starts a second copy.
3. **One run covers the whole launch.** A docs refresh starts an update agent and then a polish agent. [Both belong to one run](#figure-shared-docs-run).
4. **SASE closes the run, not the agent.** It closes after the last agent ends and the check has looked at that item again.
5. **"Can't tell" never starts an agent.** A broken check shows an error and changes nothing else.
6. **One stubborn item can't stop the rest.** Two misses set that item aside. Three misses in a row, on any items, pause the standing task and tell you once.
7. **A crash or reboot isn't a miss.** That run gets one free retry.
8. **Waiting is visible.** A run that hasn't started after six hours says so and names what it's waiting for. This is [the failure you have today](#two-things-to-fix-now).
9. **Only a person can close, pause or resume a standing task.**

## What you would see

These are mock-ups with invented IDs and activity. Whatever needs you comes first.

```text
$ sase standing
Standing tasks · 4 open                                             1 needs you

  ‖ paused   bob-cli's daily release keeps landing     bob-cli-s1  3 misses in a row
  ○ waiting  sase docs match the code                  sase-s2     queued 7h, machine is full
  ● running  sase Python files stay within 700 lines   sase-s1     4 of 12 runs today
  ✓ true     fleet docs match the code                 fleet-s1    checked 40m ago

  No standing task: refresh_docs for actstat. It will not start agents.
  Resume: sase standing resume bob-cli-s1
```

```text
$ sase bead show sase-s1
⟳ sase Python files stay within 700 lines              standing · open since Dec 28

RUNS · 57 total, newest 20 shown
  ● sase-r57   test_axe_chop_doctor.py       737 lines         running 12m
  ✓ sase-r56   bead_preview_render.py        715 → 402 lines   today 21:40
  ◐ sase-r55   test_github_actions_release   still 739 lines   today 19:02
```

The run marks and the `RUNS` heading already exist in SASE. The bead list and TUI would fold runs under their standing task.

### Commands

| Command | What it does |
| --- | --- |
| `sase standing` | Lists standing tasks, including jobs that have none |
| `sase standing check <id>` | Runs the check now and starts nothing |
| `sase standing start <id> -w "<why>"` | Starts a run |
| `sase standing new` | Creates one, after showing what its check says today |
| `sase standing pause <id>` / `resume <id>` | Stops or restarts new runs |

**`start` works for you and for agents.** When you run it, the run starts. When an agent runs it, SASE creates a run marked `ready`, and the triage gate you already use asks you. The agent keeps working.

A request doesn't block scheduled runs. When you approve it, SASE checks again first and closes it if the statement is already true. [The approval-recheck diagram](#figure-approval-recheck) separates the two proposed paths: your start goes straight to a run, while an agent's request goes through triage and leaves scheduled runs free to proceed.

<div id="figure-approval-recheck">

```mermaid
---
title: "Why might an approved request need no work?"
accTitle: "Proposed handling of a standing task start request"
accDescr: "A person starts a run directly. An agent requests a run through triage. Scheduled runs can continue while the request waits. On approval SASE checks again and closes the request if the statement is already true."
---
sequenceDiagram
  autonumber
  participant A as Agent
  participant S as SASE
  participant Y as You
  alt You call start
    Y-->>S: Start the run now
  else An agent calls start
    A-->>S: Request a run
    S-->>S: Mark the run ready
    S-->>Y: Ask for approval<br/>through triage
    Note over A,S: The agent keeps working.<br/>Scheduled runs can proceed.
    Y-->>S: Approve the request
    S-->>S: Recheck the statement
    S-->>S: If already true,<br/>close the request
  end
```

_Under the proposal, SASE would recheck on approval and close the request if the statement was already true._

</div>

### What reaches Obsidian

SASE has to work without Bob, so runs live in SASE. Each job then chooses how much you see:

- **`misses`** (default): you hear about it only when something is set aside, stuck or paused. Use this for file splits and docs.
- **`each`**: every run is a normal `#agent` task that you review in Obsidian. The next run waits until you finish the review. Use this for releases.

For `each`, the shipped command `sase bob add <bead> --keep --agent` already does most of the work.

## Where it should live

| Option | Verdict | Reason |
| --- | --- | --- |
| **A new task type, `standing`** | **Use this** | Runs can already link to any ordinary task bead. |
| A new kind of bead | No | Every part of SASE that reads beads would have to learn it. |
| A recurring Obsidian task | No | It repeats when you finish it, and dispatch refuses recurring tasks. |
| An Obsidian project or area note | No | A job would then need your vault to start. A note can still link to the bead. |

Runs that skip Obsidian need a small type of their own, `run`. The bead holds no Bob data, which keeps your team-level bug idea possible later.

## Which ones to create

| Statement | Create it? | Details |
| --- | --- | --- |
| **Python files stay within 700 lines** | **Yes, first** | `just toobig` passes today with 6 files over 700 in `src` and `tests`, because it fails only above 1,000. Keep the current job and its 10-minute schedule. |
| **Docs match the code** | **Yes, first** | One per project. Keep the 100-commit limit, which each project can override. Count from the last *successful* refresh, as the job does now. |
| **bob-cli's daily release keeps landing** | **Yes, next** | All 22 scheduled attempts since the last success on December 16 have failed or been cancelled. 325 commits are waiting. |
| **A sase release reaches PyPI every week** | **Yes, after `sase-264.1`** | PyPI still has 0.18.1 from October 25, which is 1,477 commits ago. 0.19.0 was tagged but abandoned. The run prepares a release and stops for your approval. |
| **Past days and weeks have summaries** | Later | Already true for every day since November 17 and every week since W27. Your new templates make each one a single press. Automate it once a run reviewed in Obsidian has worked. Never cover older notes: about 1,190 days have none. |
| **Main branches pass CI** | Later | `ci_watch` already finds failures and deliberately starts no agents. |
| **Delete the 3 largest unused features daily** | Not as written | A quota never becomes true, so it never stops. Try a weekly list that you pick from. |

**[The bob-cli case](#two-things-to-fix-now) has a lesson.** SASE already knew what was broken. The fix was waiting for a launch. So this run should first look for an existing bead about the failure and work on that one.

## Launching safely without a pilot

I agree with you: use evidence, not a trial period. The risk is in moving two live jobs, so test that hardest.

1. **Break it on purpose** against a real bead store: a crash between recording and launching, a reboot during a run, a cancel, a pause, and two starts at once.
2. **Compare for one day.** The new path records what it would do while the old one keeps working. That gives about 144 split comparisons. Replay saved results for docs. Explain every difference.
3. **Switch both jobs** without changing their prompts or schedules.
4. **Keep the undo small.** Removing the `standing:` line restores the old path.
5. **Then refuse scheduled agents that name no standing task.** This delivers your title. Older configs need a warning period first, behind a `sunset` flag.

The last step covers only agents that jobs propose through `proposed_launches`. Mentors, hooks, Bob dispatch and recovery agents use other paths and don't change.

## Where the reports disagreed

| Question | Positions | My call |
| --- | --- | --- |
| **Name** | Three said standing task. grk said "standing order" with "summons". | Standing task. The bead *is* a task, and "summons" is one more word to learn. |
| **Obsidian task for every run?** | cdx and grk: yes. cld and gem: only where useful. | Only where useful. The trail cdx wants to protect stays on the run bead, and today there is none. |
| **Nesting** | grk would relax the store rule. | No. A shipped decision records that one nested task stops every read of the store on machines whose core has the rule. |
| **How runs launch** | gem: approved-launch grants. cld: today's job launch path. | Today's path. It already handles crash recovery, the update-then-polish pair and the last-second recheck. |
| **Daily limit for splits** | cld: 40. cdx, gem and dev-30: 12. | 12. cdx replayed 30 days: at 12 a day, the backlog peaked at 18 files and cleared. |
| **How agents ask** | cdx, gem and grk: a new gate. cld: a `ready` run. | A `ready` run. It reuses triage and doesn't end the agent's turn. |
| **When to pause** | cld, gem and dev-30: after two misses. cdx: set the item aside first. | Both, as in [rule 6](#rules-that-make-it-reliable). |

I agree with most of the dev-30 report, including the name, links, brakes and start dates. I'd drop its two-week pilot. I'd also keep docs out of Obsidian at first, because moving it there would change how its two agents launch in the same step.

**One problem cld left open is solved.** It asked how cancelling a run could stop its agents without the first commit closing the run early. SASE already keeps "launched for this bead" separate from "assigned to this bead". Set only the first, `SASE_LAUNCH_BEAD_ID`, on each agent. [The shared-run diagram](#figure-shared-docs-run) traces how linking both docs agents to one run at launch would let a cancel stop them while the run stays open across commits.

<div id="figure-shared-docs-run">

```mermaid
---
title: "How would two docs agents share one run?"
accTitle: "Proposed links between a docs run and its agents"
accDescr: "SASE would link both agents to a single run at launch without assigning it to them. Cancellation can stop its agents. A commit cannot close the run. SASE rechecks after polish ends."
---
sequenceDiagram
  autonumber
  participant S as SASE
  participant U as Update agent
  participant P as Polish agent
  S-->>S: Record one docs run
  Note over U,P: Neither agent is<br/>assigned the run.
  S-->>U: Start with the run’s<br/>bead ID
  Note over S,P: Cancelling the run can stop its agents.<br/>The first commit leaves the run open.
  U-->>S: Update ends
  S-->>P: Start with the same bead ID
  P-->>S: Polish ends
  S-->>S: Check the item again<br/>and close the run
```

_SASE would check the result after both agents finish and then close their shared run._

</div>

## Decisions for you

Each has a default the plan can use.

| Decision | Default |
| --- | --- |
| May file splits and docs run without an Obsidian task? | **Yes.** They land without your review today, and you'd gain a record and an alert. |
| How many splits a day? | **12** |
| Should bob-cli release repairs start on their own? | **Yes**, as an Obsidian task you review afterwards. |
| May the plan edit the two glossaries? | **Yes**, [those two entries](#glossary-drafts) only. |

## How sure I am

- **Measured tonight on athena:** the queued agents and their limits, docs launch history, file sizes, commit counts, release attempts, PyPI versions, and summaries for recent days and weeks.
- **Taken from the reports:** the 30-day replay (cdx), the count of older missing summaries (cdx and dev-30), and scratch-store tests (cld). Those tests showed that an ordinary bead accepts a second open run, and that a `+1` sends it to triage. The `standing` type must prevent both.
- **Read in code but not run:** passing the launch bead through the job path, and a scheduled job calling `sase bob add`. Test both early.
- **Judgment calls:** six hours, the miss counts, and 20 rows.
- **A limit:** "one run at a time" protects one machine. Keep each job on one machine, as now.

## Recommended solution

**Build standing tasks as one epic, in this order:**

1. **Rules in `sase-core`.** Add the `standing` and `run` types, the project key, and the paused state. Allow one open run, keep standing tasks out of triage, and refuse closes by agents or by a finished run.
2. **Commands and display.** Add `sase standing`, the folded and capped run list, and the glossary and docs entries.
3. **Recording and settling runs** in the scheduler. Start in [compare-only mode](#launching-safely-without-a-pilot).
4. **Move `toobig_split` and `refresh_docs`** after one day with no unexplained differences.
5. **Add the bob-cli release task**, the first one [you review in Obsidian](#what-reaches-obsidian).
6. **Refuse scheduled agents without a standing task**, after the warning period.

**Afterwards, as separate tasks:** the weekly sase release once `sase-264.1` lands, then summaries, then CI.

**Leave out:** required attachments, a new gate type, a second launch path, and grouped review screens.

## Glossary drafts

**sase, "Standing Task":** A task bead whose title is a statement that should stay true, such as "Docs match the code". It stays open until a person closes it. When its check finds the statement false, SASE records a run, starts agents, and checks again. A scheduled job can start agents only through an open standing task. *Also called:* standing bug, standing bead.

**Bob, "Standing Task":** A SASE bead that keeps a statement true by starting agents when it becomes false. It isn't a recurring task, which belongs to you and makes its next copy when you finish it. A Bob task can be one run of a standing task. Finishing it leaves the standing task open.

## Sources

- **The four reports:** [cdx](standing_tasks_for_scheduled_work__cdx.md) (replay, launch tests), [cld](standing_tasks_for_scheduled_work__cld.md) (core design, scratch-store tests), [grk](standing_tasks_for_scheduled_work__grk.md) (the case for a vault-first design), [gem](standing_tasks_for_scheduled_work__gem.md) (attachments, more candidates).
- **Code read:** sase `63ce7afed2`, plus current checkouts of sase-core, sase-bob, bob-cli, bugyi-chops and chezmoi.
- **Where the scheduler work goes:** `src/sase/axe/_chop_proposal_launch_runner.py` launches a job's agents. `src/sase/axe/_chop_lifecycle_runner.py` notices when they end. `src/sase/agent/launch_bead.py` records the launch bead.
- **Store rules:** `schema.rs`, `works_on.rs` and `mutation/plus_one_snooze.rs` under `crates/sase_core/src/bead/` in sase-core.
- **Docs:** `docs/reference/automation/scheduler-jobs.md`, `scheduler-configuration.md` (`wait_runners`), and `docs/reference/work-units/bead-approved-launch.md` and `bead-triage.md` in sase; `docs/commands.md` and `docs/dispatch.md` in sase-bob.
- **SASE decisions this follows:** `run-links-to-its-bead`, `canceled-bead-stops-agents`, `gates-never-block`, `rust-core-required`.
- **Bob decisions this follows:** `bob-owns-recurring-occurrence-spawn`, `agent-tasks-land-in-today`, `bob-cli-releases-ride-a-daily-train`, `task-chips-name-a-template`.
- **Earlier work:** `standing_tasks_for_routine_agents.md` (dev-30, in the dev project's research repo), `research:202612/toobig_split_stall_and_queue_redesign/toobig_split_stall_and_queue_redesign__final.md`, `research:202612/nightly_release_agent/nightly_release_agent.md`, and `plan:202612/release_train_frozen_commit.md`.
