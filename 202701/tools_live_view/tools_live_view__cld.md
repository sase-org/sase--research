# A tools panel worth clicking: what to build when you click `tools:`

*Researcher cld, for bead `sase-2bf`, 2027-01-02.*

## The short answer

**Build it, but not as a new panel.** Clicking `tools:` already opens a panel: Admin
Center › Tools. It is the right home and it is in poor shape. Give it a new first view,
**Live**, that answers your four questions for every item the header counts, without a
keypress.

**Fix the header first, because it is giving you false alarms.** Your screenshot shows
three red "silent" tools. I rebuilt that moment from athena's records. None of the three
was a tool that had gone quiet:

| Red item in your screenshot | What it really was |
| --- | --- |
| `check` for `dev-66.1.2` | Waiting in line for a free check slot. It later passed. |
| `check` for `sase-2bc--code` | Waiting in line for a free check slot. It later passed. |
| a shell command for `dev-1f.land--1` | Created 11 days earlier and never started. Still counted today. |

This is the same moment, redrawn in the proposed view:

![The proposed Live view at the moment of the screenshot](tools_panel_live_view__cld_live.png)

*Prototype drawn with SASE's own screenshot renderer. The runs, agents, stages, times and
time ranges are real. The "why" lines are written by me, because almost no reason is
stored today. The monitor row is copied from your screenshot.*

## What you get when you click today

![Today's Tools panel on athena](tools_panel_live_view__cld_today.png)

*Live capture from athena with all projects shown, which is what a click on `tools:` selects.*

It does not say how long anything has run, why it was started, or how long is left. The
panel also never lists plain monitors, though the header counts them (`⚙ 1`). And it has
real bugs. I drove the actual panel in a test app to confirm the first three:

1. **Stop can target the wrong run.** I opened the panel focused on run 1, moved the
   cursor to run 3 and pressed stop. It asked to stop run 1. A confirmation dialog stands
   between this and damage.
2. **The details never follow the cursor.** They stay on the first run. `_selected_identity`
   (`tool_runs_pane_render.py`) reads `.id` from a number, so it always gets nothing.
3. **The cursor disappears on each background refresh.**
4. **Old live runs are missing.** The panel loads only the newest 100 runs. The 11-day-old
   run is counted in the header but is not in the list.
5. **Moving the cursor can read the database on the UI thread.** One read takes 24 ms
   (median) on athena's 1 GB store. The TUI's own budget is 16 ms per keypress.

Open bead `sase-1yp` covers one more: live details leave out stage, elapsed and waiting.

## Why the header cries wolf

athena allows two `check` runs at once. Others wait in line, and a waiting run sends no
heartbeat. After 60 seconds without one, the header paints it red. Other surfaces already
test for waiting with `run_waiting_ahead`; `top_bar.py` does not.

This is common. In the last 7 days on athena, **609 of 837 finished runs (73%) waited at
least a minute, with a median wait of 29 minutes**. Every run that was slow to send its
first heartbeat was one of these.

The wait also spoils the "54m / typ 37m" comparison used elsewhere. Elapsed time includes
the wait, and the typical time does not. The new view counts from when the command really
started and shows the wait separately.

## Your four questions, and what the data can support

| Question | Can we answer it now? | What to show |
| --- | --- | --- |
| What is running? | Yes | Tool, current stage, then the full command. For shell commands, show the real command, not `sh`. |
| Which agent? | Almost always | 3 of 3,285 finished runs in 30 days had no agent. Show those as "started by hand". |
| Why? | **No** | Needs a new `--reason`. See below. |
| How long, and how much longer? | Yes, as a range | "41m, 5–25m left". Never a countdown. |

### Why: agents must say it at launch

Nothing in the run record holds a reason. Some AI tools happen to describe each command,
but coverage depends on which one is running (last 14 days, both machines):

| Source | Launches with a reason or description |
| --- | --- |
| Grok | 144 of 144 |
| Claude | 727 of 1,053 (69%) |
| Codex | 0 of 1,081 |
| Gemini (agy) | 0 of 866 |
| `sase monitor start --reason` | 861 of 1,009 (85%) |

So add **`sase tool run -r/--reason`**, store it with the run, and copy the monitor's
reason across when a monitor starts the run. The monitor number suggests that an optional,
documented flag gets most of the way.

Do not refuse a run that lacks a reason yet. Print a one-line reminder, show "no reason
given", and measure. A refused check costs an agent turn. Decide on refusal once there
are a few weeks of numbers. **Start this early: past runs can never be given a reason.**

### How much longer: a range is honest, a single number is not

I replayed about 9,400 past named runs, predicting each from earlier runs only:

- **A single estimate is poor.** Only about 25% of runs finished within 25% of their
  typical time, and about 1 in 5 took more than twice as long.
- **A range works.** Take past runs that lasted longer than this one has so far, and show
  their 10th to 90th percentile. The true finish fell inside 74% of the time.
- **Using the current stage did not help.** It was no more accurate and could answer far
  less often, so leave it out.

For the three runs in your screenshot, the ranges were <1–22m, 5–25m and 6–61m. They
really took 22.7, 16.5 and 23.6 minutes more: two hits and one near miss.

Show a range only with at least 8 past runs, 5 of them longer than the current elapsed
time. Otherwise say "no estimate". Past every earlier run, say "longer than usual".
Shell commands qualify when the exact command has run often enough; about a quarter had at
least 5 earlier runs.

This departs from December's research, which said `typ` should never become an ETA. I
agree about a single number. A tested range with a cut-off is a different thing.

## The design

**One line says what, who and how long. The line under it says why.** The track shows
time so far (blue), the usual finish window (violet) and the midpoint (tick).

**Groups match the header chips.** A new calm chip, `⚒◷`, counts queued runs, so red
means something again. Clicking a chip selects the first row in its group.

**Queued runs explain themselves**, including who holds the slots:

![A queued run showing who holds the slots](tools_panel_live_view__cld_queued.png)

**Red always comes with a cause and a fix:**

![A run that never started, with its cause and fix](tools_panel_live_view__cld_needs_a_look.png)

It still fits at [106 columns](tools_panel_live_view__cld_narrow.png).

### Keys

| From | To | Today | Proposed |
| --- | --- | --- | --- |
| Header | A run's proc | Click, `4`, then find it by eye | **Click, `enter`** |
| Keyboard only | Live tools | `#`, `7`, often `A` | **`,t`** |
| Proc | Its run | `enter` | `enter` (no change) |
| Run | Its agent | `a` | `a` (no change) |

`enter` then flips between a run and its proc in both directions. It currently moves
focus to the details, which no longer need it.

### Keeping it fast

- Draw the first frame from the live list the header already keeps in memory. No query.
- Update only the changing text once a second, and only while the view is visible.
- Load stages and log off the UI thread, after the cursor rests. Never rebuild the list on
  a refresh; keep the selection by run id.

## Critique of the request, and the changes I would make

The goal is good. The request treats a missing panel as the problem. The larger problem
is a header you cannot trust and a panel too thin to notice. **I changed these
requirements:**

1. **No new panel.** A second "Tools" screen would compete with the first.
2. **"Link to the proc" becomes "go to where it runs".** About a third of runs (1,080 of
   3,285) run inside the agent's own turn and have no proc. For those, `enter` opens the
   agent, and the key hint says so.
3. **"How much longer" becomes a range, or nothing.**
4. **Added: a queued state**, in the header and the view.
5. **Added: plain monitors (`⚙`) get rows.** They are not tool runs, but you asked about
   everything the indicators count.
6. **Added: the header and stop fixes ship first**, on their own.

### Other homes I considered

| Option | Why not |
| --- | --- |
| Procs tab | A third of runs have no proc, so it can never match the header's count. |
| The Runs card on the Agents tab | Good for one agent. This question spans all of them. |
| Small pop-up under the header | Fast, but no room for the reason, queue and log. The tooltip already does the short version. |
| New standalone screen | Duplicates Tools and its keys, for no gain. |

## Recommended solution

Add a **Live** view to Admin Center › Tools, make it what `tools:` and `,t` open, and
rename today's Runs view to History. Build it in this order:

1. **Make it true.** Stop counting queued runs as silent and add the `⚒◷` chip. Fix stop,
   the details and the cursor. List every live run, not the newest 100. Measure elapsed
   from the real start. Raise the heartbeat limit from 60 seconds to 3 minutes: the longest
   mid-run gap on athena last week was 131 seconds. Settle runs that never started.
   This also closes `sase-1yp`.
2. **Record why.** Add `--reason` to the command, the run record, monitors and the agent
   instructions.
3. **Predict.** Compute the range in `sase-core`, beside the existing typical time, so the
   CLI can show it too.
4. **Build Live**, with help text, docs and screenshot tests for running, queued, needs a
   look, no estimate and empty.

Steps 1 and 2 do not depend on each other. Step 4 can start once step 1 lands and can
show "no reason given" and "no estimate" until the others arrive.

**If you only do one thing, do step 1.** It is small, and it turns three false alarms
into none.

### Risks

- **Overlap.** Epic `sase-1ih` is still open and touches the same live list. Check its
  open phases before starting.
- **Reasons could turn into filler.** Ask for what the agent wants to learn ("check the
  rename in sase-core"), not what the command does ("run check").
- **Jumping to a proc from another session.** The Procs tab can be limited to this
  session, and its focus call then finds nothing. The jump must widen the scope. I read
  this in the code and did not test it.
- **Settling never-started runs changes shared logic** in `sase-core`, so it needs its own
  tests. The 11-day-old run shows the gap: its launcher died before the last reboot and its
  monitor no longer exists, yet it is still counted as live.

### Decision for you

**Should agents be refused if they give no reason?** I recommend a reminder for now. The
cost is some blank reasons for a few weeks. Refusing now gives full coverage at once, but
running agents that do not know the rule will lose a turn.

## How I checked this

- Read-only queries of the run records on athena (11,942 runs) and apollo (2,820).
- Heartbeat, queue and ownership figures cover 7, 7 and 30 days. Queue figures are from
  athena only. Reason counts cover 14 days on both machines.
- Panel bugs 1–3 come from driving the real panel with made-up runs. Bug 4 was checked
  against athena's live list, and bug 5 combines a code read with timings there.
- Silence was measured from the same fields `sase-core` uses for its last-activity time.
- Related decisions: `decisions:record-before-admit` (predictions stay advisory until
  tested) and `decisions:rust-core-required` (the range belongs in core).
- I changed no SASE code and ran no test suite. The mocks are drawings, not a working view.
