# A log for standing tasks: list runs, and say why each one ended

> **Research query:** What is the best way to implement a log, easy for humans and agents to understand, of all the
> agents and task beads associated with a standing task, organized for progressive disclosure based on recency? The
> design should be intuitive, reliable and beautiful, with the best interface for what is SASE's rival to the agent
> "automations" in similar products. Is this a good idea, or would a different approach be better, which adjustments to
> the requirements are justified, and what is the recommended solution?

![Infographic titled Standing task run log. Of 13 finished runs, 7 were fixed, SASE crashed in 3, no agent started in 2, and 1 agent fell short. One release took two attempts: both runs said done, but the check failed at 07:43 and passed at 13:43. Unsolved items stay in view at any age, recent runs show details, older runs this week take one line each, and the rest become monthly totals. Fix the record first, then build in sase-core, sase standing log, the Beads pane and the published page.](standing_task_run_log_infographic.png)

## Bottom line

**Build it, with one change: make it a log of runs, not of agents and beads.** A run is one attempt to make the standing
task's statement true again. Its agents, commits and beads appear under it. A table below lists
[every change to your requirements](#changes-to-your-requirements).

**Fix the record before you display it.** SASE already stores every run. But it doesn't store which agents worked on a
run or why the run failed, and it [sometimes stores the wrong result](#what-the-current-history-hides). A nicer view of
today's data would mislead you.

**The [recommended solution](#recommended-solution) has five steps.** The smallest useful version stops after step 3, the
CLI. [Four decisions are yours](#decisions-for-you), and each has a default.

*Written January 1, 2027, for `sase-2ax`. [Sources](#sources) lists the four reports this one merges and the commits I
checked.*

## Whether this is a good idea

**Yes. It's also where SASE can beat the rivals.** In their docs, each run is a session that you open and judge
yourself:

| Product | Where past runs are | Does it say whether the work succeeded? |
| --- | --- | --- |
| [Claude Code routines](https://code.claude.com/docs/en/routines) | A History list per task | No: outcomes "say how the session ended, not whether Claude completed the work" |
| [Claude Desktop](https://code.claude.com/docs/en/desktop-scheduled-tasks) | A History list per task. Skipped runs give a reason. | Not stated |
| [Codex](https://learn.chatgpt.com/docs/automations?surface=app) | One Scheduled page for all tasks | Not stated |
| [Devin](https://docs.devin.ai/product-guides/scheduled-sessions) | A Past Sessions tab per schedule | Not stated |

SASE repeats the check after each run, so its log can lead with the result. Two things are worth copying: an obvious
place to look, and a reason for every run that did nothing. I couldn't read Cursor's page, which redirects to another
site.

**One caveat:** five of your seven standing tasks are "Docs match the code". For those, `fixed` only proves that the
agents finished, not that the docs are right. The log should say "agents finished" there, not "ok".

## What the current history hides

![Flow chart of 13 finished runs. The history says 5 fixed, 3 interrupted, 2 done and 3 missed. In fact 7 were fixed, 2 never had an agent, 1 agent fell short, and SASE crashed in 3](standing_task_run_log__final-causes.png)

*All 13 finished runs of `sase-29k`, `bob-cli-1b5` and `bob-cli-1bi`. The other four standing tasks have no runs yet.*

- **All three misses are SASE crashes.** Each agent's error report shows an `ImportError` from SASE itself. Two of them
  set bob-cli's docs aside until January 8, and no agent ever got to try.
- **The one real miss says `done`.** The check rejected `bob-cli-1bj`, but that verdict exists only in a file on athena.
- **One success says `interrupted`.** `sase-2al` landed its fix. You dismissed its agent before SASE checked the result,
  and dismissing deletes the file that says how the agent ended.

Looking agents up when the log is opened won't fix this. I queried the local agent index for the 14 agents of these runs
that have ended. It has the right ending for 5. It lists 4 as `running` or `starting`, and 5 as `abandoned`, one of which
landed its fix.

## Changes to your requirements

| You asked for | I'd build | Why |
| --- | --- | --- |
| A log of all agents and task beads | **A log of runs**, with agents and beads inside | A flat list of agents can't tell you whether the problem is gone |
| Detail by recency | Recency, **but an unsolved problem never folds** | A stuck item from last week matters more than this morning's success |
| One standing task's log | **Also one log across all of them** | It answers "what ran overnight?" |
| *(not mentioned)* | **A cause on every run that wasn't fixed** | This is the biggest gap in the real data |
| *(not mentioned)* | **A `set aside` state with its end date** | bob-cli's docs are stuck for a week, but show as `open` |
| *(not mentioned)* | **Nothing new in Obsidian** | Runs you review already have a Bob task. The rest would fill the vault with file splits. |

## The design

### Each level leads to the next

| Level | Where | Question |
| --- | --- | --- |
| 1. All tasks | `sase standing`, or the Standing section in [the TUI](#the-tui) | Does anything need me? |
| 2. One task | **`sase standing log <id>`**, or the right side of the TUI | What has it been doing? |
| 3. One run | `sase bead show <run>`, with a new **AGENTS** section | What happened this time? |
| 4. One agent | The Agents tab, or the agent's page | What exactly did it do? |

Without an ID, `sase standing log` covers today and yesterday for every standing task.

### How detail fades with age

| Part | Shows |
| --- | --- |
| **Now** | The open run, its agents, and what it waits for. Also requests that wait for your approval. |
| **Unsolved** | Any item that the last check still finds after a failed try, at any age |
| **Today and yesterday** | A line per run and per agent, plus the cause. Always includes the newest three runs, so a quarterly job isn't empty. |
| **Earlier this week** | One line per run |
| **Older** | One line per month: runs, fixed, missed, interrupted |

- **"Unsolved" needs the last check, not only the history.** The run for `plan_research_host.py` failed on December 30
  and was never retried, but the file is no longer over the limit.
- **Pauses, resumes and set-asides are entries too.** They explain the quiet periods.
- **Checks that find nothing get no entry.** The header says when the last one ran.

### What the command prints

This mock-up uses your two release runs. Today both say `✓ done`:

```text
$ sase standing log bob-cli-1bi
⟳ bob-cli's daily release keeps landing                            bob-cli-1bi
  ✓ true · checked 13:46 on athena

YESTERDAY  2 runs · 1 fixed
✓ 13:43  fixed   release after v0.10.0   2nd try · reviewed        bob-cli-1bs
         bob-cli-1bs  opus, 3 turns  edc64b5  The train now stops before pushing…
◐ 07:43  missed  release after v0.10.0   1st try · reviewed        bob-cli-1bj
         bob-cli-1bj  opus, 3 turns  81f43ef  Fixed the macOS unit test that…
         The agent said done, but the check still failed
```

**Agents use the same command** with `-f json`. It gives exact times and IDs, the counts for folded periods, and a cursor
for older runs. An agent sees the whole shape without loading every run.

### The TUI

![Mock-up of the Beads pane with a Standing section at the top left and, on the right, the log of one standing task grouped into Now, Today, Yesterday and Earlier this week](standing_task_run_log__final-tui.png)

*Mock-up with real data from 14:35 today. Under each run are its agent, its commit, and the cause if it wasn't fixed.*

- **A Standing section at the top of the Beads pane.** What needs you comes first. Each task has a state, a reason, and
  marks for its last ten runs.
- **The log replaces the property table on the right.** IDs and dates move to the bottom.
- **Keys keep their meaning.** `l` and `h` show and hide runs, and `z` pauses. `Enter` on an agent opens it.

## Where the reports disagreed

| Question | Options | My choice |
| --- | --- | --- |
| **Where in the TUI?** | A fourth top-level tab (gem), a section in Beads (cld), or today's mixed rows (cdx, grk) | **The section.** Seven rows don't need a tab, but mixed in with about 1,900 tasks they're lost. Both would use the same log, so a tab can come later. |
| **Where do agents come from?** | Look them up each time (grk), look up now and save later (cdx), save on the run (cld, gem) | **Save on the run.** The lookup is [already wrong for most of them](#what-the-current-history-hides). |
| **Save them as what?** | The bead's existing *contributions* (cld), a new field (gem), a new record (cdx) | **[Contributions](#what-the-storage-tests-showed).** They already hold the agent, outcome, model, times and commits. |
| **Save them when?** | When the run's last agent ends (cld), or when the run is judged (gem) | **When each agent ends.** You can dismiss the first agent while the second still works. |
| **Point each new agent at the log?** | Yes (gem) or no (cld, grk) | **Not yet.** In the one retry after a real miss, the agent found the earlier run by itself. |

### What the storage tests showed

**I tested contributions in a temporary store.** A closed run accepted two, and nothing else on the bead changed. Saving
one twice added nothing. They arrive with the run list, so no extra lookup is needed. Two limits:

- There's **no field for a cause.** The installed version silently drops an unknown one, so it needs one new optional
  field.
- Runs you review need **a small new record for the verdict**, because a Bob bead has no place for it.

**Size isn't a problem yet.** With 470 runs, reading the newest 20 took 20 ms and reading all took 29 ms. All 470 came to
643 KB of JSON, though, and 12 runs a day would be about 4,400 a year. So `sase-core` should do the grouping and counting
and return only what's shown.

## Risks

- **Crash messages can contain local paths, and bead stores can be public.** Save one cleaned line, never a traceback.
- **Old evidence expires.** Agents' files are kept for 14 days, so fill in the existing runs by about January 12.
- **Old verdicts stay as recorded.** Add the cause beside them, as [the TUI mock-up](#the-tui) does for `sase-2al`. Don't
  rewrite them.
- **Older SASE versions must be able to read the new field and record.** I didn't test that.
- **The published page has a second bug.** `dev-5v` covers pages that never refresh. But the bulk refresh also drops
  finished runs, because `IssueDetailIndex.resolve` never fills in the run history. Refreshing alone won't fix it.

## How sure I am

- **Checked myself:** the stored results, the agent index, the three crash reports, the missing outcome file of
  `sase-2al`, the verdict rule, the page bug, and the temporary-store test.
- **From cld:** when each agent was dismissed. I confirmed only that `sase-29u`'s agent never started.
- **From the earlier guide:** the number of ordinary tasks.
- **Judgment calls:** the period boundaries, ten marks per task, and 20 tasks before a tab.
- **Not tested:** the TUI layout in the real app, and saving contributions in a live store.

## Recommended solution

**Build one log in `sase-core` and show it in the CLI, the TUI and the bead page, in this order:**

1. **Make the record true.**
   - Save each agent's ending on its run when that agent ends. The scheduler's next tick fills in any that are missing,
     and runs are judged from what was saved.
   - Call a run `fixed` whenever its items are gone (`sase-2az`).
   - Stop counting a SASE crash as a miss (`sase-2b0`).
   - Store the verdict of reviewed runs on their bead.
   - Fill in agents and causes for the existing runs.
2. **Build the log in `sase-core`.** One function returns the state, the periods, the entries, the counts and what needs
   you. It adds `set aside` with its end date, and `checking` for a run whose agents are done. `sase-2aw` said `running`
   for 41 minutes after its agent had finished.
3. **Ship the CLI:** [`sase standing log`](#what-the-command-prints), a shorter `sase standing`, and AGENTS on each run.
4. **Ship the TUI:** [the Standing section and the log](#the-tui).
5. **Ship the page,** with [both fixes for `dev-5v`](#risks).

**Stop after step 3 for the smallest useful version.** It answers everything in your note.

**Leave out for now:** a new tab, starting a run from the TUI, AI summaries, cost per run, showing the verdict in
Obsidian, and pointers in agents' prompts. `sase-26p` (the cause of the crashes) and `sase-2a2` (slow checks) stay
separate tasks.

### Decisions for you

| Decision | Default |
| --- | --- |
| Section in Beads, or a tab of its own? | **Section.** Reconsider at about 20 standing tasks. |
| Should a SASE crash stop counting as a miss? | **Yes.** It gets one free retry, like an interruption. |
| May `sase standing` change its layout? | **Yes.** `-f json` only gains fields. |
| Include `sase-2az`, `sase-2b0` and `dev-5v` in this work? | **Yes,** unless you launch them first. |

**You can do one thing today:** `sase standing resume bob-cli-1b5` lets bob-cli's docs try again. It can crash again until
`sase-26p` is fixed.

### How to prove it works

- The log gives the causes in [the chart above](#what-the-current-history-hides) for all 13 runs.
- Dismiss an agent before its run is judged, and the run still says `fixed`.
- Crash an agent before its first reply, and the run isn't a miss.
- A second machine shows the same agents and verdicts. Where it can't know the last check, it says so.
- The CLI, TUI and page agree on the same task.
- A task with 5,000 runs opens within a set time limit, and its oldest run can be reached.

## Sources

This lead report for `sase-2ax` merges the cdx, cld, grk and gem reports with my own checks on sase `19a725486e`,
sase-core `b0090cb2`, sase-bob `84c89e1` and bob-cli.

- **The four reports:** [cdx](standing_task_run_log__cdx.md), [cld](standing_task_run_log__cld.md),
  [grk](standing_task_run_log__grk.md), [gem](standing_task_run_log__gem.md). The guide from `dev-5u` is
  `research:202701/standing_tasks_guide.md` in the dev project.
- **sase, `src/sase/`:**
  - Judging runs: `axe/standing_agents.py`, `axe/standing_settle.py`, `axe/standing_reviewed.py`
  - Saving contributions: `bead/contributions.py` (`save_after_exit` skips a run's agents today), `bead/followers.py`
  - Display: `bead/run_presentation.py`, `bead/cli_detail_resolution.py`, and `beads_list.py` and `beads_standing.py`
    under `ace/tui/widgets/artifacts/`
- **sase-core, `crates/sase_core/src/`:** `axe_chop/standing.rs` (verdicts and set-asides), `bead/standing.rs`
  (`bead_runs`), `bead/contribution.rs`
- **sase-bob and bob-cli:** `src/bob_sase/standing_review.py`, and bob-cli's `decisions:agent-log-keeps-earlier-runs`,
  which keeps Bob's Agent Log to one Bob task
- **sase decisions this follows:** `decisions:run-links-to-its-bead`, `decisions:rust-core-required`,
  `decisions:corpus-before-mechanism`, `decisions:agents-sync-publish-only`
