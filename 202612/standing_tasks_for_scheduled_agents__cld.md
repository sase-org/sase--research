# Standing Tasks: Give Every Scheduled Agent a Task to Answer To

**Yes, build this, and launch it in one go. I'd call it a "standing task" and change five of the requirements.**

A standing task is a task bead whose title is a statement that should stay true, such as "Docs match the code". It stays open until you close it. When a scheduled job finds the statement false, SASE adds a **run** to the standing task, starts the agents, and then checks whether the statement became true.

The routines keep doing the checking. They lose the right to start agents by themselves.

## What I'd change in your requirements

| You asked for | I'd do this instead | Why |
| --- | --- | --- |
| The name "recurring task" | **Standing task**, with **runs** as the children | Bob already uses "recurring task" for habits that repeat on a date. These repeat only when something is wrong. |
| Children nested under the bead | **Link** them, and show them as if nested | SASE refuses a task inside a task. Its shipped rule is that a run links to its bead. |
| Every child is an Obsidian task | Only runs you want to review, plus a question when a task gets stuck | File splits alone made about 31 commits on Dec 22. That would bury your Today list. |
| New "gates" that run an executable | Keep the job scripts you have and call them **checks** | A job already is an executable with optional structured output. "Gate" already means "a person decides". |
| Required attachments | Leave out for now; attach the check's output to every run | None of the first uses needs a file from a person. |
| Standing tasks for daily and weekly summaries | Leave out | Your Bob templates already cover them. |

The rest stays: glossary entries, an agent command, release tasks, and "lives until manually closed".

## Is this a good idea?

Yes. The best reason is not tidiness. It is that **scheduled agents leave almost no record today**, and I found two problems hiding behind that:

- **The docs refresh for sase is stuck.** It launched on Dec 26 at 13:32. About 33 hours later its first agent was still queued and its second was waiting on the first. Meanwhile 164 commits have landed since the last successful refresh, and the limit is 100.
- **The history disappears.** A job keeps its last 10 runs. The file-size job runs every 10 minutes, so its history covers about 100 minutes.

A similar stall stopped file splitting for 126 hours, from Dec 16 to 21.

**The case against:** only two jobs start agents today, `toobig_split` and `refresh_docs`. This adds a task type, store rules and a command group for them. A cheaper fix would be a longer job history plus an alert for stuck agents. That would have caught both problems above.

I still prefer the standing task, because the cheap fix gives you nowhere to:

- switch a job off for one project
- see what past runs achieved
- let an agent ask for a run
- stop a job that keeps failing

Releases are next in line, and they need all four. If you decided against release runs, I'd take the cheap fix.

## How it works

```mermaid
---
title: "What happens when a scheduled job wants to start an agent?"
accTitle: "Life of one run of a standing task"
accDescr: "A job checks the statement. If it is true, nothing happens. If it is false, SASE looks for an open standing task that is free and not paused. Without one it starts nothing and says why. Otherwise it writes a run bead, starts the agents, and asks the same question about the same item afterwards. A yes frees the standing task. Two misses in a row pause it and ask Bryan."
config:
  layout: dagre
  flowchart:
    rankSpacing: 18
    nodeSpacing: 26
    wrappingWidth: 250
---
flowchart TD
  C["`**The job runs its check**<br/>same scripts as today`"]
  T{{"`**Is the statement true?**`"}}
  Z["`**Nothing starts**<br/>the reason is recorded`"]
  G{{"`**Standing task open<br/>and free?**`"}}
  R["`**SASE writes a run bead**<br/>then starts the agents`"]
  A{{"`**Is that item fixed?**`"}}
  F["`**Run closes as done**<br/>standing task stays open`"]
  M["`**A miss**<br/>run closes as partial`"]
  P["`**Standing task pauses**<br/>and asks Bryan once`"]
  C --> T
  T -->|"yes, or can't tell"| Z
  T ==>|"no"| G
  G -->|"missing, busy, paused<br/>or at its daily limit"| Z
  G ==>|"yes"| R
  R ==> A
  A ==>|"yes"| F
  A -->|"no"| M
  M -->|"two in a row"| P
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class C,R focus
  class T,G,A decision
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Z,F outcome
  class M,P risk
```

*A scheduled agent starts only when a statement is false and an open, free standing task covers it. The same check then decides whether the run worked.*

### The job names its standing task

One new line connects the two:

```yaml
toobig_split:
  script: bugyi_chop_toobig_split
  run_every: 10m
  standing: file-size      # new: without an open standing task, nothing starts
  runs:                    # new and optional
    per_day: 40
    pause_after: 2
    review: only_misses
```

`file-size` is a short key stored on the standing task. Each project needs its own open standing task with that key. So **the bead is the on/off switch for one project**, and the config keeps the check, timing and prompts. The bead never holds a command to run.

### Rules that make it reliable

1. **One open run at a time.** Both jobs already work this way, each through its own guard. The rule moves into `sase-core`, so every way of starting a run obeys it.
2. **Bead first, agents second.** Each run bead carries the job run's ID, which the store keeps unique. After a crash, SASE finds the bead and finishes or closes it. It never starts a second copy.
3. **One run covers the whole launch.** A docs refresh starts an update agent and then a polish agent. Both belong to one run, and SASE closes it after the last one ends.
4. **The check decides, not the agent.** For a file split, SASE asks again whether that file is over the limit. A job with no per-item check counts as done when its agents succeed.
5. **"Can't tell" never starts an agent.**
6. **A restart is not a miss.** Two docs refreshes failed within two minutes of each other on Dec 26, just before athena came back from a reboot. A run lost that way gets one free retry.
7. **A stuck run speaks up.** A run still open after 24 hours raises one alert.
8. **Each standing task has a daily limit.** The machine-wide launch limits are set to 1,000,000, so they stop nothing.
9. **Only a person closes a standing task.** Agents can start, finish and report runs.

## What you would see

These are mock-ups with invented IDs. Whatever needs you comes first.

```text
$ sase standing
Standing tasks · sase · 3 open                                      1 needs you

  ‖ paused   A release goes out every week       sase-st3   2 misses in a row
  ● fixing   Docs match the code                 sase-st2   run open 33h, still queued
  ✓ true     Python files stay within 700 lines  sase-st1   checked 4m ago · 4 runs today

  Resume: sase standing resume sase-st3
```

```text
$ sase bead show sase-st1
Python files stay within 700 lines                       standing · open since Dec 28

RUNS · 57 total, newest 20 shown
  ● sase-r57   test_axe_wait.py        753 lines        running 12m
  ✓ sase-r56   bead_runs.py            802 → 214 lines  today 21:40
  ◐ sase-r55   notification_modal.py   still 731 lines  today 19:02
```

The run marks are the ones SASE already uses. The bead list and TUI would fold runs under their standing task, which gives you the nesting without changing how beads are stored.

## Where it should live

| Option | Verdict | Reason |
| --- | --- | --- |
| **New task type, `standing`** | **Use this** | Runs can already link to any ordinary task bead, and the list, search and gates keep working. |
| New kind of bead | No | Every part of SASE that handles beads would need to learn it, for no extra behavior. |
| Recurring Obsidian task | No | Bob creates the next one by date, and its agent dispatch refuses recurring tasks. |
| Obsidian project or area note | No | SASE would then need your vault just to start a job. A note can still link to the bead. |

An ordinary task bead is not quite enough. I tested one in a scratch store:

- It accepted a second open run.
- A `+1` moved it to `ready`, which would send it to triage as new work.

The `standing` type needs rules for both. I also gave one bead 355 finished runs. It stayed open and still displayed in 31 ms, so only the length of the list needs a limit.

The bead holds no personal or Bob data. That keeps your later team-level idea possible.

### Obsidian's part

SASE should work without Bob, so runs live in SASE. Each job then picks how much reaches your vault:

- **`only_misses`** (default): you hear about it only when the standing task pauses. Use this for file splits and docs.
- **`every_run`**: the run starts as an Obsidian task with `#agent`, and you accept the result there.

For `every_run`, `sase bob add <bead> "<title>" --keep --agent` already does most of the work. It is documented for schedulers, returns the existing open task instead of adding another, and leaves the bead open afterwards.

## The command for agents

| Command | What it does |
| --- | --- |
| `sase standing` | Lists standing tasks, with those that need you first |
| `sase standing check <id>` | Runs the check now and starts nothing |
| `sase standing start <id> -w "<why>"` | Starts a run |
| `sase standing new` | Creates one, after showing what its check says today |
| `sase standing pause <id>` / `resume <id>` | Stops or restarts it |

**`start` is the same command for you and for agents.** When you run it, the run starts. When an agent runs it, SASE creates the run as `ready`, and the triage gate you already have asks you. The agent keeps working while it waits.

If a run is already open, the command says so and prints its ID.

## Which standing tasks to create

| Statement | Create it? | Notes |
| --- | --- | --- |
| Python files stay within 700 lines | **Yes, first** | `just toobig` passes today with 6 files over 700, so it can't be the trigger. Keep the current job, which does see them. Check every 10 minutes, not daily. |
| Docs match the code | **Yes, first** | Keep the 100-commit limit and let each project set its own. |
| bob-cli's daily release keeps landing | **Yes, next** | The most useful new one. No scheduled release has succeeded since Dec 16, and 324 commits are waiting. |
| A sase release goes out every week | **Yes, after sase-264.1 lands** | The last tag is Nov 11, 1,002 commits ago. The run prepares the release and stops at your approval gate. |
| The main branch passes CI | Later | `ci_watch` reports failures but starts no agents, by design. |
| Every past day or week has a summary | No | Every day since you began on Nov 17 has one, except today. Use the templates. |
| Delete the 3 largest unused features daily | Not as written | That is a quota, so it is never finished. "No feature has gone unused for 90 days" would work. |

**Requirement 5 is really two jobs.** bob-cli already has a daily release, so its run should repair that. sase has the release train (sase-264), so its run should drive that, which also covers requirement 7. Neither needs a second way to release.

## Required attachments

I'd wait. An attachment matters when a person must supply something the agent can't fetch, such as a bank statement. None of the tasks above does.

The useful half is the reverse: **every run carries the check's output**, so you can see why it started. Add required attachments when the first standing task needs a file from you.

## A safe launch instead of a pilot

I agree with you on this. The risky part is moving two live jobs, so test that part hardest:

1. **Break it on purpose.** Test a crash between bead and launch, a reboot during a run, a cancel, a pause, and two starts at once, all against a real bead store.
2. **Compare before switching.** For one day, record what the new path would have done beside what the old one did. The file job gives about 144 comparisons. Replay saved results for docs, which only checks every 3 hours. Every difference needs an explanation.
3. **Switch both jobs without changing their behavior.** Keep the same prompts, timing and limits.
4. **Keep the undo small.** Removing the `standing:` line restores the old path, and `sase standing pause` stops new runs at once.
5. **Then refuse scheduled agents that name no standing task.** This is the step that delivers your title. Older configs need a warning period first, behind a feature flag.

This applies only to agents that scheduled jobs propose. Mentors, hooks and recovery agents are unaffected.

## Glossary drafts

**sase, "Standing Task":** A task bead whose title is a statement that should stay true, such as "Docs match the code". It stays open until a person closes it. When its check finds the statement false, SASE adds a run and starts agents to fix it. It pauses after repeated misses. A scheduled job can start agents only through an open standing task.

**Bob, "Standing Task":** A SASE bead that keeps a statement true by starting agents when it becomes false. It is not a recurring task, which is yours and repeats by date. A Bob task can be one run of a standing task, and finishing it leaves the standing task open.

I chose "standing" partly because it is already your word: a linked task says "standing bug", and a comment in `sase-bob` says "standing bead". "Duty" was my second choice.

## Where I differ from the dev-30 report

I agree with it on the name, runs, linking instead of nesting, the new type and pausing. I disagree on four points:

- **Pilot:** it wants one. I'd use the safe launch above.
- **Docs:** it counted 83 commits and called the docs current. The job's own checkpoint now gives 164, so that statement is false today.
- **Moving docs through Bob first:** that would split the update and polish pair. Starting them from SASE keeps them together.
- **Agents asking for runs:** it ends the agent's turn. Creating a `ready` run does not.

## How sure I am

- **Measured on athena on Dec 27:** the stuck docs run, commit counts, file sizes, release history and summary counts.
- **Tested in a scratch store:** the refused nesting, the second open run, the `+1` behavior and the 355-run timing.
- **Read in code but not run:** where SASE would write and close the run bead, and a scheduler calling `sase bob add`.
- **Not settled:** how cancelling a run stops its agents. If the agents are simply assigned the run bead, the first one to commit could close it early. The plan must solve this before anything else.
- **Guesses to tune:** the 24-hour alert, two misses before pausing, and the daily limits.
- **One limit:** rule 1 protects a single machine. Keep each job on one machine, as now, because two could both start a run before their stores sync.

## Sources

- **Code read:** sase `63ce7afed2`, sase-core `1b483da5`, sase-bob `b5159cd`, bob-cli `297bc9e3e`, bugyi-chops `069ce4b`.
- **Where runs start and settle:** `src/sase/axe/chop_runner_script_result_launch.py` and `src/sase/axe/_chop_lifecycle_runner.py`. The 10-run history limit is in `_state_chops.py`.
- **Run links and store rules:** `works_on.rs`, `create.rs`, `close_remove.rs` and `plus_one_snooze.rs` in sase-core's bead code.
- **Job contract:** `docs/reference/automation/scheduler-jobs.md`. Bob side: `docs/dispatch.md` and `docs/commands.md` in sase-bob, `docs/task-templates.md` and `docs/agents.md` in bob-cli.
- **Decisions this follows:** `run-links-to-its-bead`, `gates-never-block`, `canceled-bead-stops-agents`, `host-owned-completion` and `rust-core-required` in sase; `bob-owns-recurring-occurrence-spawn` and `agent-tasks-land-in-today` in Bob.
- **Earlier work:** `research:202612/standing_tasks_for_routine_agents.md` (dev-30, in the dev project), the `toobig_split` stall report in `202612/`, and `plan:202612/release_train_frozen_commit.md`.

## Recommended solution

**Build standing tasks as one epic, in this order:**

1. **Store rules in `sase-core`.** Add the `standing` type with a key, one open run at a time, a paused state, no triage, and closing by people only. Settle how cancelling a run stops its agents here.
2. **Commands and display.** Add the `sase standing` group, the folded run list, and the glossary and docs entries. The plan should ask you to authorize the glossary edits.
3. **Starting and settling runs.** Have the scheduler write the run bead, start the agents, repeat the check and close the run. Begin in compare-only mode.
4. **Move `toobig_split` and `refresh_docs`** after a day of comparison with no unexplained differences.
5. **Refuse scheduled agents without a standing task**, after the warning period.
6. **Add the bob-cli release task**, then the weekly sase release once sase-264.1 lands.

Leave out required attachments, summary tasks and a new template system.

**One decision for you:** should any runs appear in Obsidian from day one? I'd start file splits and docs as `only_misses`, and use `every_run` for bob-cli release repairs. You keep a quiet Today list and still review the work that ships to other people. The catch is that routine fixes land without you seeing each one, as they do now.
