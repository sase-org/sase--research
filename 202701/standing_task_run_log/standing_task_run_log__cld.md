# A log for standing tasks: make the record true, then show it by recency

> **Research query:** What is the best way to give each standing task a log of all its agents and task beads that people and agents can easily understand, with recent work in detail and older work folded? What is the best interface for it, given that standing tasks are SASE's rival to the "automations" in similar products? Is this a good idea, or would you take a different approach? Call out any justified changes to the requirements, and end with a recommended solution.

*Researcher cld for bead `sase-2ax` · January 1, 2027 · checked on sase `19a725486e`, with sase-core, sase-bob and bob-cli checkouts of the same day*

## Bottom line

**Build it, but not as a new log.** Each standing task already has a durable list of runs. That list doesn't say which agents worked, doesn't say why a run failed, and is sometimes wrong. Fix those three things first. Then show the same record in one command, one TUI view and one web page.

- **Lead with the result, not with the agents.** Each entry says what was false, what was done about it, and whether it's true now. Agents sit one level below.
- **Let recency decide the detail, with one exception:** a problem that is still unsolved never folds.
- **Save each run's agents on its run bead when they end.** Looking them up later already gives wrong answers ([proof below](#why-the-agents-must-be-saved)).

I rendered the proposed log from your real runs to test the idea. It's a throwaway script that only reads.

![Prototype of the proposed log for two standing tasks, grouped into Now, Today, Yesterday and This week, with the agent, commit and cause of each run](standing_task_log__cld_prototype.png)

*Real data from 14:06 today. The "try" labels count attempts on the same item.*

## What the real runs show

Standing tasks went live on December 30. I traced all 12 finished runs in sase and bob-cli to their agents. Five were `fixed`. These are the other seven:

| Run | The log says today | What happened |
| --- | --- | --- |
| `bob-cli-1bb`, `bob-cli-1bk` | missed · "the check still fails" | **SASE crashed** 22 and 18 seconds after the first agent got its slot. The second agent never started. |
| `sase-29x` | missed · 888 → 892 lines | **SASE crashed** after 35 seconds. |
| `sase-2al` | interrupted · "no longer found" | **The fix landed.** The agent was dismissed in the TUI 70 seconds before the run was judged. |
| `sase-29u` | interrupted · still 888 lines | The agent was dismissed while still in the queue. |
| `sase-29r` | interrupted · no agent started | The launch was not admitted. |
| `bob-cli-1bj` | **done** | The check said **missed**, but that verdict is only in a file on athena. |

**At most one of the seven, `bob-cli-1bj`, is an agent that tried and fell short.** The rest are faults in SASE or dismissed agents. Today's log hides that, so "missed" reads as "the agent couldn't do it".

The crashes share one cause. An agent waits hours for a slot, SASE is updated meanwhile, and the old process then loads new code. That's `sase-26p`, which is filed and ready.

### Do these now

1. **Resume bob-cli's docs:** `sase standing resume bob-cli-1b5`. It's set aside until about January 8 because of two SASE crashes. In neither run did an agent get to try. It can crash again until `sase-26p` is fixed.
2. **Launch the fixes that are already filed.** I added the first two today:
   - `sase-2az`: dismissing a finished agent turns a fixed run into an interrupted one.
   - `sase-2b0`: a SASE crash counts as a miss.
   - `dev-5v`: published pages never show runs, and keep saying `open`.
   - `sase-2a2`: a landed fix waits for your local checkout before it's judged.

## Is this a good idea?

**Yes, and it's the right place to compete.** I compared how similar products show past runs:

| Product | History | What's missing |
| --- | --- | --- |
| [Claude Code, cloud](https://code.claude.com/docs/en/routines) | Per task. Each row opens the full session. | The result. Its docs say outcomes "say how the session ended, not whether Claude completed the work your prompt describes." |
| [Claude Desktop](https://code.claude.com/docs/en/desktop-scheduled-tasks) | Per task, including skipped runs. Hover to see why. | The result |
| [Codex](https://learn.chatgpt.com/docs/automations?surface=app) | Under Scheduled, with an unread mark | A history across tasks, which users [have requested](https://github.com/openai/codex/issues/46830). One bug report shows runs [archived with no work done](https://github.com/openai/codex/issues/19742), where the reporter expected "failed". |
| [Devin](https://docs.devin.ai/product-guides/scheduled-sessions) | A Past Sessions tab per schedule | The result |
| [GitHub Agentic Workflows](https://github.github.com/gh-aw/experimental/monitoring-with-projects/) | Command-line reports with cost | Leaves a comment when a run did nothing, which is worth copying |

None of these pages describes a check of whether the work succeeded. **SASE repeats the check after every run, so its log can say "this is true now" with proof.** That only works if the log is right, so the truth fixes come first.

I couldn't read Cursor's own documentation, because it redirected to another site. A [third-party guide](https://www.datacamp.com/tutorial/cursor-automations-hands-on-guide) describes a run list for each automation.

## What I would change in your requirements

| You asked for | I'd do this | Why |
| --- | --- | --- |
| A log of all agents and task beads | **A log of runs.** Agents, commits and filed beads appear under their run. | "Did it work?" is the first question. A flat list of agents can't answer it. |
| Detail based on recency | Recency, **plus unsolved problems stay open** | An item set aside last week matters more than a success from this morning. |
| A log for one standing task | **Also one across all of them** | The morning question is "what ran overnight?", not "what did sase-29k do?" |
| *(not mentioned)* | **Every run that isn't `fixed` states its cause** | This is the biggest gap in the real data. |
| *(not mentioned)* | **Pauses, resumes, set-aside items and requests are entries too** | They explain the quiet periods. |
| *(not mentioned)* | **Leave it out of Obsidian** | Runs you review already have a Bob task. Copying the rest would fill the vault with file splits. |

## The design

### Four levels, and each one names the next

| Level | Command | Answers |
| --- | --- | --- |
| 1. Board | `sase standing` | Does anything need me? |
| 2. Log | `sase standing log [<id>]` | What has it been doing? |
| 3. Run | `sase bead show <run-id>` | What happened in this run? |
| 4. Agent | The Agents tab, or the agent's page | What exactly did it do? |

Levels 3 and 4 exist. Level 3 needs an **AGENTS** section. Without an ID, `log` covers every standing task for the last day.

### How much each period shows

| Period | Shows |
| --- | --- |
| **Now** | The open run, its agents, and what it's waiting for |
| **Today and yesterday** | One line per run and one per agent, plus the cause if it wasn't fixed |
| **This week** | One line per run, plus the cause if it wasn't fixed |
| **Earlier** | One line per week, then per month: `Dec 21–27 · 31 runs · 28 fixed · 2 missed` |
| **Unsolved, any age** | Full detail until it's fixed or you close it |

`--all` opens every period and `-S/--since` picks a start date. Once a later run fixes an item, its earlier misses fold like everything else and say `fixed by sase-2a9`.

### The board

`sase standing` prints all 24 oversized files in one paragraph today, and lists the stuck docs task as `open`. This mock-up uses today's facts:

```text
$ sase standing
Standing tasks · 7                                                  1 needs you

  ⊘ set aside  bob-cli  Docs match the code                  ◐◐         bob-cli-1b5
               until Jan 8 · SASE crashed twice before an agent could try
               sase standing resume bob-cli-1b5

  ● running    sase     Python files stay within 700 lines   ✗✓✗◐✓✗✓✓●  sase-29k
  ✓ true       bob-cli  bob-cli's daily release keeps…       ◐✓         bob-cli-1bi
  ○ not due    sase     Docs match the code                  70 of 100 commits
  ○ not due    actstat  Docs match the code                  57 of 100 commits
```

The marks are the last ten runs, oldest first. `set aside` becomes a state of its own, with its end date and the command that clears it. A quiet task says why it's quiet.

### The TUI

**Put standing tasks in a section of their own at the top of the Beads pane.** Today they're mixed in with 1,943 sase tasks, and you need a filter to find them.

```text
┌ Beads ───────────────────────────────┐┌ Log ─────────────────────────────────┐
│ ── Standing (7) · 1 needs you ────── ││ ⟳ Python files stay within 700 lines │
│ ▸ ⊘ bob-cli · Docs match the code    ││ ● running · 24 files false now       │
│ ▾ ● sase · Python files stay within… ││                                      │
│     NOW                              ││ NOW                                  │
│     ● 11:08  artifacts_beads_loading ││   ● 11:08  test_artifacts_beads_…    │
│     TODAY · 3 runs                   ││     toobig-ep  opus 1h51m            │
│   ▾ ✓ 09:16  escalation_chop_chain   ││     waits for the local checkout     │
│       toobig-eo  opus 1h18m          ││ TODAY                                │
│     ▸ YESTERDAY · 3 runs             ││   ✓ 09:16  728 lines → gone          │
│ ── Tasks (1,936) ─────────────────── ││     fe34dee split the chop chain…    │
└──────────────────────────────────────┘└──────────────────────────────────────┘
```

- **The keys don't change.** `l` and `h` already unfold and fold runs. They would also work on periods and agents.
- **The right side is the log.** It replaces the flat list of 20 runs.
- **`Enter` on an agent** jumps to it in the Agents tab, or opens its page if it's gone.

### For agents

The same command serves agents: plain text by default, `-f json` for structure, and limited output either way. The run's own agents don't need it in their prompt yet. No run so far failed because an agent didn't know about an earlier try, and `decisions:corpus-before-mechanism` says to wait for that evidence.

## Why the agents must be saved

The obvious shortcut is to look up a run's agents when someone opens the log. **That's already wrong today.** `sase-29s` was settled as `fixed`. I ran the same lookup that SASE uses to judge runs, and it now says the agent was `interrupted`. Dismissing an agent deletes the file that says how it ended.

So SASE should save the agents at the moment the last one ends. **The record for this already exists.** A bead can hold *contributions*: the agent, outcome, model, start, end, tries, commits and one sentence. Followers of a bead use it today, and it already works after the bead is closed, in search, in JSON and on published pages.

| Agent | Sentence to save |
| --- | --- |
| Finished | Its own summary if it left one, otherwise its commit's subject |
| Failed | The cause, such as "SASE crashed before the agent replied" |
| Never started | What it was waiting for |

While a run is open, its agents come from the local agent index. My test query took 0.4 ms. The scan SASE uses for judging took 0.2 to 1.3 seconds.

**Beads that a run's agents file** need no new data. Beads already store which agent created them. I found none from file-split or docs agents so far.

## Options I rejected

| Option | Why not |
| --- | --- |
| A separate log file per standing task | A second record that can disagree with the beads, with merge conflicts between machines. The bead page gives you the same readable document. |
| Agents write the log entries | That records what an agent claims. The check's result has to come first. |
| A new TUI tab | Seven rows don't justify a pane. Reconsider at about 20 standing tasks. |
| A log in Obsidian | A standing task has to work without Bob. Bob's Agent Log stays the history of one Bob task. |
| An AI-written summary | Nice later, as a weekly line. It can't be the record. |

## Risks

- **Crash messages can hold local paths, and bead stores can be public.** Save one cleaned line, never a traceback.
- **More history.** At the limit of 12 runs a day, one task makes about 4,400 runs a year. Group and count in `sase-core`, and return only the periods on screen. I measured 9 runs in 10 ms, which proves nothing about thousands.
- **Verdicts on runs you review** need a small new record in `sase-core`, because Bob's bead has no field for them. This also protects the brakes: if athena lost that file today, SASE would forget those misses.
- **The local agent index can miss an open run's agents.** `sase-2am` describes fields that stay empty after an update. Fall back to the slower scan when the index finds nothing.
- **Older SASE versions** must ignore the new record. Test that before it ships.

## How sure I am

- **Measured or traced myself:** the cause of every run above, the dismissal times, the wrong lookup for `sase-29s`, and the lookup times. The boot commits of all three crashed agents predate the code they failed to load.
- **Read in code, not run:** saving contributions on a run bead. Nothing in the store rules I read forbids it, but try it first.
- **From the [guide for `dev-5u`](https://github.com/bugyi-life/dev--research/blob/main/202701/standing_tasks_guide.md):** the count of 1,943 tasks, the January 8 estimate, and a first sketch of this command.
- **Judgment calls:** the period boundaries, ten marks on the board, and 20 tasks before a new tab.
- **From the web:** helpers read the product pages for me, and some came back partly summarized. "Missing" means the page didn't mention it.

## Recommended solution

**Build one log in `sase-core`, shown by the CLI, the TUI and the bead page, in this order:**

1. **Make the record true.**
   - Fix `sase-2az` and `sase-2b0`.
   - Save each run's agents and cause when the last agent ends.
   - Store the verdict of reviewed runs on their bead.
   - Fill in the 13 existing runs from athena's local files before those are cleaned up.
2. **Build the log in `sase-core`.** One function returns the state, the periods, the entries and the counts. It also decides what stays open and what needs you, so every surface agrees.
3. **Ship the CLI.** Add `sase standing log`, the new board with its `set aside` state, and **AGENTS** on a run.
4. **Ship the TUI.** Add the Standing section, the periods and the log on the right.
5. **Ship the page** once `dev-5v` is fixed. Update it when a run starts and when it ends.

**Prove it without a pilot:**

- Use the 13 real runs as test cases, with the causes above as the expected answers.
- Dismiss an agent before its run is judged, crash one before its first reply, and read the log from a second machine.
- Load a task with 5,000 runs and set a time limit for opening its log.
- Compare the CLI, TUI and page for the same task. They must agree.

**Stop after step 3 if you want the smallest useful version.** It answers every question in your note. Steps 4 and 5 make it pleasant to use and easy to share.

**Leave out for now:** AI summaries, a log in Obsidian, a new tab, costs per run, and a history of checks that found nothing. The board's "why it's quiet" line covers that last one.

### Decisions for you

| Decision | Default |
| --- | --- |
| Should a SASE crash stop counting as a miss? | **Yes.** It gets a retry, like an interruption. |
| Should `sase standing log` without an ID show all tasks? | **Yes**, for the last day |
| May the plan change the `sase standing` layout? | **Yes.** `-f json` keeps its current fields and only gains new ones. |

## Sources

- **Live data on athena:** the run beads of `sase-29k`, `bob-cli-1b5` and `bob-cli-1bi`, and the records, error reports and dismissal records of their agents.
- **sase, recording and judging:** `src/sase/axe/standing_agents.py`, `standing_settle.py`, `standing_reviewed.py` and `standing_store.py`.
- **sase, display:** `src/sase/bead/run_presentation.py`, `src/sase/bead/followers.py`, `src/sase/main/standing_handler.py`, and `beads_list.py` and `beads_standing.py` under `src/sase/ace/tui/widgets/artifacts/`.
- **sase-core:** `bead/standing.rs`, `bead/contribution.rs` and `axe_chop/standing.rs` under `crates/sase_core/src/`.
- **sase-bob and bob-cli:** `src/bob_sase/standing_review.py`, `docs/dispatch.md`, and Bob's Agent Log decision, `agent-log-keeps-earlier-runs`.
- **Decisions this follows:** `run-links-to-its-bead`, `rust-core-required`, `corpus-before-mechanism`, `agents-sync-publish-only`.
- **Earlier research:** [standing tasks for scheduled work](../../202612/standing_tasks_for_scheduled_work/standing_tasks_for_scheduled_work.md), which designed the current feature.
