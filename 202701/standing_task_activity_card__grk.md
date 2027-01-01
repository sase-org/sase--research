# The standing task is the automation. Give it one card.

**Question.** What should the standing-task log be, and is a log even the right bet against the agent automations in Cursor, Claude, and Codex?

**Task.** Bob task `sase_bob.md#^standing-task-log`, bead `sase-2ax` (created 2027-01-01). Bryan wants a log of the agents and task beads tied to a standing task, easy for a person and for an agent, opened by recency. He also asked what the interface bet is: this is SASE's rival to those automations.

**Short answer.** Build the log. Build it as the body of one standing card, shared by the TUI, `sase standing log`, and (after the published pages are fixed) the bead page. The first line is the statement and whether it holds. Runs are the activity, newest first, with older runs collapsed to a count. Agents and task beads are the inside of one run. Keep the records that already exist. Add no second log in the vault, in a new tab, or in a file of its own.

Governing decisions: `decisions:rust-core-required`, `decisions:corpus-before-mechanism`, `decisions:goal-ledger`. From bob-cli: `decisions:agent-log-keeps-earlier-runs`, `decisions:task-block-anatomy`.

## What already exists

A standing task is a bead whose title is a statement that should stay true, such as "Docs match the code". It stays open until a person closes it. A scheduled job may start agents only through an open one (`feature_flags.scheduled_agents_require_standing_task`, on by default). When a check finds the statement false, SASE records a run bead, launches agents for that run, and later judges the run `fixed`, `missed`, `interrupted`, or `already_true`. One run may be open. Two misses on one item set it aside for seven days. Three misses in a row pause the task. Docs: `docs/reference/work-units/standing-tasks.md`.

The links are already stored.

- Each run bead `works_on` the standing task with `close: never`. Rust `bead_runs` pages those runs newest first (`src/sase/core/bead_read_facade.py`, `run_page`, default limit 20). The scheduler reads up to `HISTORY_RUNS = 500` (`src/sase/axe/standing_store.py`) and still shows 20 (`SHOWN_RUNS` in `src/sase/bead/standing.py`).
- Each launched agent stores that run's id as `launch_bead_id`. The launch sets it with `launch_bead_env(recorded.id)` in `src/sase/axe/standing_launch.py`. The Agents tab shows the run on the agent. Nothing on the run points back.
- A run's row is a glyph, a state, a day, and a headline of the item plus the return summary (`src/sase/bead/run_presentation.py`). Agent names are absent.
- The TUI folds those same 20 runs under the `⟳` row (`l` / `h` in `src/sase/ace/tui/widgets/artifacts/beads_standing.py`). An active run stays on the page even when newer requests would push it off. The detail pane adds the last check, today's count, what the run waits for, and the set-aside item names (`src/sase/axe/standing_detail.py`).
- `sase standing` lists tasks, with paused tasks, failed checks, and missing tasks before ordinary ones. It has `check`, `new`, `pause`, `resume`, and `start`. It has no `log`.
- `standing_state()` is only `paused`, `running`, `open`, or `closed`. The last check can paint `true` or `error`. Set-aside is a detail fact, so a task whose every finding is set aside still reads as idle `open`.
- With `runs.review: each`, sase-bob files a Bob task whose bead is the run (`sase/repos/linked/sase-bob/docs/dispatch.md`). That Bob task can carry its own Agent Log. The standing task is not a Bob task, and a Bob Agent Log is the earlier recipes of one vault task (`decisions:agent-log-keeps-earlier-runs`). Agents are kept from seeing that log in the task text they are given.

The guide registered for bead `dev-5u` (`file:explicit:f597f09c1cf50d725218d3c4`, label `research:202701/standing_tasks_guide.md`, checked 2027-01-01) ran the read-only path against live tasks. It found nine runs on one sase task, verdicts and commits present, and a matching agent on each of the eight runs that started one — found by searching agent files, because no command walks standing task → run → agent. It also found published run pages saying `open` after the runs had ended (filed as `dev-5v`), and `bob-cli-1b5` set aside for about a week while `sase standing` still listed it as `open`.

So the corpus is real and small enough to read. The hole is a face that walks the links in the order a person asks the question.

## What the other products sell

Checked against their docs in late 2026.

| Product | The object you create | Where you look | What a quiet day looks like |
| --- | --- | --- | --- |
| Cursor Automations | A trigger, a prompt, tools, and a repo choice. Triggers include a schedule, pull requests, Slack, Linear, and webhooks. | Agents window, or cursor.com/automations, including a run history. | Another cloud-agent session. |
| Claude scheduled tasks | A name, a prompt, an approval mode, and a cadence (hourly through weekly, or manual). | **Scheduled** in the sidebar: upcoming runs and past runs. Pause, edit, run now. | A fresh Cowork session per run. |
| Codex scheduled tasks | A prompt on a schedule, sometimes waking the same thread. | **Scheduled** in the sidebar, used as an inbox. | A run with nothing to report stays out of the inbox. |

All three are a prompt that fires. The history is a list of sessions. The person edits the prompt on the automation itself.

A standing task is a different object, and the difference is the advantage. The title is a promise. The job owns the schedule, the check, and the prompt. A run exists only when the promise breaks. The verdict comes from running the check again, after the commits are on the main checkout, and it ignores an agent that claims success while the item is still false. Healthy days produce checks, not sessions.

Copying the prompt-and-transcript page would throw that advantage away. A list of agents makes a healthy promise look idle and a broken one look like a chat log. The rival worth building is the place you look to see whether the promise still holds, and what was done the last time it did not.

## Critique

The request is a good idea. The data is already there, people cannot follow it, and agents cannot either: `sase bead read` on the standing task dumps the bead plus up to 20 full run issues and still omits the agents. The guide's sketch of one command, one TUI view, and one page, with the same content, is the right shape. I would ship that.

I would change the grain and the hero.

The note asks for a log of agents and task beads, ordered by recency. A flat list of those is the wrong top. Agents hang off runs, and runs hang off the statement. Recency should order runs. Opening a run discloses its agents and its beads. A scoreboard above the rows ("9 runs · 4 fixed · 1 missed · 3 interrupted") is the disclosure step before any row, and it is the line a person can trust in two seconds.

The guide's mock puts an agent name on the run line (`toobig-eo`). That fits the eight sase runs that each had one agent. It breaks as soon as a run is a swarm, a review plus a worker, or a session with later turns. The run line should stay the finding and the verdict. The agent count can sit at the end ("1 agent", "3 agents"). Names appear when that run is opened.

Calendar buckets (today, this week, earlier) are the right human grouping. Agents should get timestamps and a page cursor in JSON, and derive "this week" themselves. English buckets change at midnight and are a poor contract.

I would also refuse three nearby expansions, each of which feels helpful and splits the truth:

- A stored activity log, markdown or jsonl, written beside the beads. `bead_runs` and `launch_bead_id` would drift from it on the first crash between record and launch.
- A vault section on a standing-task note. The managed-log set is closed (`decisions:task-block-anatomy`). The Agent Log is per Bob task, newest first, and deliberately absent from the next agent's task text (`decisions:agent-log-keeps-earlier-runs`). A standing task is not a Bob task. Review runs already have a Bob task, and that task's Agent Log remains the place for "we ran a second recipe on this review."
- A new Automations tab, or a prompt editor on the card. Routines and jobs already live on the Services tab. The statement already lives on the Beads pane, and `z` already pauses it there. Moving that home is a tab move, which docs treat as a human decision. The prompt lives in the job file, one file for every project that shares the standing key. A second editor becomes a second source.

Goals stay a separate domain (`decisions:goal-ledger`). A standing task is a bead with a check. Making it a goal would couple the person's outcome ledger to the scheduler's run beads.

## Adjustments to the request

These are changes to the note as written. Each one is deliberate.

1. **The top of the log is runs, plus a one-line scoreboard.** Agents and task beads are the next disclosure, inside one run. The note asked for agents and beads as the log itself.
2. **The hero is the statement and its health**, on the list and on the card: true, running, waiting, paused, set aside, or error, with the last check and which machine said so. A log that opens on a bead id fails the comparison with Scheduled sidebars, where the name of the automation is the name on the screen.
3. **Set-aside is a visible state when it is why nothing will run.** Today it is a detail fact, so an idle-looking `open` can mean "blocked until next week." Show item names in the header. Show an end date only when the same start-decision that already computes the seven-day window exposes that instant. Otherwise say "for seven days," which is what the notice already says. Do not invent a stored until-field for the first version.
4. **Current pause and set-aside stay in the header.** Past pauses stay in `sase bead history`. Merging bead-field history into the run timeline is a second source and can wait.
5. **Quiet checks stay a header fact** ("true · athena · 14m ago"), plus one dim line when the newest run is older than a day ("nothing false since Tue"). They do not become rows. A check that finds the statement true already means an empty finding list. Logging every tick would bury the runs.
6. **The human page is at most eight run lines, newest first, with the open run pinned even if that makes nine.** Older runs collapse to "N earlier" and a count of verdicts. `sase bead show` keeps its newest-20 contract (`tests/test_bead/test_standing.py` locks the wording "newest 20 shown"). The new command is the paged one. Eight is about one terminal screen, and a job with `per_day: 12` would otherwise fill the card with a single day.
7. **An agent or a task bead counts only through a link that is already written.** An agent counts when `launch_bead_id` or its assigned bead is the run. A task bead counts when it is the run, or when it `works_on` the run or the standing task. A Bob review task is the run bead, so it is one line on that run ("Bob task · you review this run"), not a second bead. Beads filed during the same hour with no `works_on` link stay out. Time overlap is not an association.
8. **The web page waits for `dev-5v`.** Shipping a log page while published runs still read as `open` would make the shareable face the lying one. The command and the TUI can land first.
9. **The first version reads and operates. It does not author.** Pause, resume, check, and start stay the actions. Creating a task stays `sase standing new` plus the job file. Editing the prompt on the card is a later product, and only if it writes the job file rather than a copy.
10. **The log displays the stored verdict.** If an interrupted run actually fixed the item (guide gap 7, `sase-2al`), the card shows `interrupted` until the settle rule changes. A prettier word would hide the bug.

## Recommended solution

One read model, three faces, built in that order. The model answers: header, scoreboard, this page of runs, and the agents and beads of one run. The TUI detail, `sase standing log`, and later the standing-task page all call it. Glyphs and sentences stay in the presentation layer that already owns `run_view`.

### The card

Home is the Beads pane, on the `⟳` row that already exists. Selecting the row shows the card in the detail pane. `l` unfolds the same run lines under the row. `Enter` on a run opens that run. `Enter` on an agent jumps to the Agents tab. `z` still pauses and resumes.

At rest:

```text
Python files stay within 700 lines
✓ true · athena · checked 14m ago
Today 1 of 12 · 9 runs · 4 fixed · 1 missed · 3 interrupted

● running 6m    test_artifacts_beads_loading.py    710 lines     2 agents
✓ fixed · Tue   test_escalation_chop_chain.py      728 → ok      1 agent
◐ missed · Mon  cli_work_task.py                   888 → 892     1 agent

6 earlier · 3 fixed · 1 missed · 2 interrupted
```

A task with nothing left to try:

```text
Docs for bob-cli match the code
◌ set aside · the docs item · for seven days
sase standing resume bob-cli-1b5
Today 0 of 12

✓ fixed · Dec 30   docs/cli.md    checkpoint advanced    1 agent
```

A paused task keeps its activity and leads with the reason already stored in `paused_reason`. A machine with no job says "No job configured on this machine" and does not claim the statement is true. That sentence already exists in `load_standing_detail`. An error check leads with `!` and the check's reason, and the older runs stay visible underneath.

The statement is the largest text. The state uses the glyphs the product already has (`✓ ● ◌ ‖ ○ !`, and `◐` / `✗` on runs). The scoreboard is dim. Run lines use a fixed rhythm: glyph, verdict, when, finding, proof, agent count. Bead ids use the gold already used for ids, and in the TUI they appear on the focused row. Relative time is for the list. The opened run shows the clock time.

Empty states are sentences. "No runs yet · last check found nothing." "No check on this machine." A brand-new task never gets a blank pane.

### The command

`sase standing log <id>` prints the card as text. `<id>` is a standing-task bead id or the job name, matching `check` and `start`. `-P` picks the project when a job covers several.

```text
sase standing log sase-29k
sase standing log sase-29k --run sase-2au
sase standing log sase-29k -f json --page 2
```

Default text matches the card: header, scoreboard, at most eight runs from the newest page, the open run pinned, then one earlier line. `--page 2` is the next older page of eight, newest first inside the page. `--run` is depth 2 and ignores the page. JSON is the agent contract, schema version 1, with timestamps and ids on every row so an agent does not parse "Tue". Fields worth fixing now:

- `statement`, `state`, `machine`, `last_check`
- `today` (`started`, `limit`), `set_aside` (item names, and `until` only when the decision has it)
- `scoreboard` (`runs`, `fixed`, `missed`, `interrupted`, `already_true`)
- `runs` for this page, each with id, verdict, `created_at`, `closed_at`, item, summary, evidence, agent_count
- `earlier` (`count` and the same verdict tallies) and `next_page`

Agents should call the JSON. The text is for a person and for a paste. Do not inject the log into the next agent's task text. Bob already learned that old runs in the prompt crowd out the recipe. An agent that needs history runs the command.

Depth 2, text:

```text
sase-2au · fixed · Tue 14:02 · athena
test_escalation_chop_chain.py
728 lines → within the limit
commit fe34deed

Agents · 1
  toobig-eo    done · 22m · Split the file and updated the guide

Beads
  sase-2au     this run · stays open on sase-29k
```

A session counts once on this list: one line, outcome, and duration from its first turn to its last. Member turns stay on the Agents tab. Task beads are the run itself, any bead that `works_on` the run, and any bead that `works_on` the standing task. The Bob review line appears when this run was filed through `standing_review`.

### The list

`sase standing` already floats problems. Add one case it misses: when there is no active run, the last check is not an error, and every current finding is set aside, the row says `set aside` and the resume command, and it sorts with the other problems. A task that still has work besides the set-aside items keeps its ordinary state and shows the set-aside names only on the card.

### The page, after dev-5v

The standing-task page and each run page render this same model. A run page shows the stored verdict and the agents. Until publication stops reporting ended runs as `open`, leave the pages alone. The command is the shareable text in the meantime.

### Picture for the lead

One figure is enough. Title it as a question: "What do you see when you open a standing task?" Show the card at rest (statement, state line, scoreboard, three run lines, an earlier line) and the same card with the middle run opened (finding, proof, one agent line, one bead line). Caption: the promise and its health stay on screen, and the people and beads that did the work appear inside the run you open. Use the glyphs above. No new status language, no prompt editor, no second column of raw ids.

## Approaches I would leave aside

- **A new stored log.** The beads and the launch ids are the log. A writer that copies them will diverge the first time a launch is recorded and the agent record lands a moment later, which is already how `standing_launch` works: the run is recorded, then the agents start.
- **An Obsidian STANDING LOG.** It would be a new managed row in a closed anatomy, on a note that is not the standing task. The review task's Agent Log continues to record repeat recipes for that one Bob task.
- **An Automations tab, or editing the prompt on the card.** The Beads pane is already where the statement is paused. The job file is already where the prompt is edited. A tab can be proposed later as its own decision if the card feels buried among 1,943 ordinary tasks. The filter `task_type:standing` already exists; the card should not depend on a new destination.
- **A reverse index of every agent that ever named a run.** `decisions:corpus-before-mechanism` says the mechanism waits for a corpus that plain reads cannot serve. The guide resolved eight historical agents by reading their files. Resolve agents for the runs on the current page, behind one function. Add an index when that scan shows up in a profile, not before.
- **Putting the join in sase-core on day one, and also not leaving it forever in a widget.** `decisions:rust-core-required`: a rule that CLI, TUI, and a published page must answer the same way belongs in `sase-core`. `bead_runs` is already there. The association rule ("this agent belongs to this run", "this bead belongs to this standing task") should move with the page, so the publisher cannot invent a third definition. The first command and the TUI can share one Python function that calls `bead_runs` and the existing agent-meta read. That function is the only place those two sentences are decided. Presentation (glyphs, "for seven days", the eight-line cap) stays in this repo, next to `run_view`.

## How it stays reliable

- The open run stays pinned, as `shown_runs` already requires.
- Check facts stay labeled with the machine. Manual runs do not replace the scheduled check. Both are current rules.
- Verdict text comes from the run's stored verdict, then from its return, using the order `_outcome` already uses.
- Pause, resume, and start keep today's authority: a person pauses and resumes; an agent's start is a request. The log command writes nothing.
- Page cursors are `(created_at, id)`, newest first, so a run created while someone pages does not shuffle the page they are on more than an insert at the head.
- JSON schema version is 1. Adding a field is fine. Changing a meaning is a new version.

## What the implementer needs

- Read `sase/memory/cli_rules.md` before adding `sase standing log`. Read `sase/memory/tui.md` before touching the Beads pane. Read `sase/memory/docs_writing.md` before editing `docs/reference/work-units/standing-tasks.md` and the generated `sase standing` page. Behavior of an existing feature goes on the Reference page. The new command's help is generated from the argparse tree.
- Open `sase-core` with `sase repo open` only when the association rule moves there. A binding sase calls also needs `sase-core-revision.txt` moved past that commit (`docs/rust_backend.md`).
- Do not edit the vault. Do not add a managed log kind in bob-cli. Do not close or return bead `sase-2ax`; the planner owns it.
- Leave `sase bead show`'s newest-20 RUNS section alone, including its tests.
- Tests to add: the default page caps at eight and still includes an older open run; `--page 2` does not repeat page 1; `--run` lists a fixture agent whose `launch_bead_id` is that run and omits an agent launched for a different bead; a swarm session is one line; set-aside changes the `sase standing` row only in the all-findings-set-aside case; a missing job does not render `true`; JSON includes `schema_version` and timestamps. The TUI detail and the command render the same header for one fixture.
- `dev-5u`'s guide describes today's `l` / `h` / `z` behavior. Update that guide only if those keys change meaning. This design keeps them and changes what `l` reveals (eight lines and an earlier line, from the shared model).
- Out of scope, already named by the guide: several findings per run, the checkout-wait bug `sase-2a2`, the `undecided` display bug `sase-2av`, the missing `sase axe job runs` hint `dev-5w`, and rewriting `interrupted` into `fixed`.

## How sure I am

- **Read in this workspace:** the standing-task reference and CLI page, `run_view`, `SHOWN_RUNS`, `run_page` / `bead_runs`, `load_standing_detail`, the TUI fold, `launch_bead_env` on the recorded run, the sase-bob review dispatch, and the Bob Agent Log decision.
- **Read as a registered snapshot:** the `dev-5u` guide, including its live counts from the morning of 2027-01-01. Those counts will have moved.
- **Read on the web:** Cursor Automations, Claude scheduled tasks, and Codex scheduled tasks, as their docs described them in late 2026. I did not click through a signed-in product.
- **Not measured:** how long a page-scoped agent-meta scan takes once a task has hundreds of runs. The cap of eight runs on the default page is what keeps that question off the first version.
