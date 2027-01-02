# Clicking `tools:` should tell you what is running

> **Research query:** What is the best way to build an intuitive, reliable, beautiful and
> still fast panel, whether new or an improvement to an existing one, that opens when we
> click any of the "tools:" in the TUI's header and shows, for each tool run counted there,
> what is running, which agent it belongs to, why the agent made the call, and how long it
> has run and is expected to keep running? It should link to the corresponding procs in as
> few keypresses as possible, with screenshots or mocks demonstrating the UX. Is this a good
> idea, would you take a different approach, which requirement changes are justified, and
> what solution do you recommend?

![Infographic summarizing the proposal: add a Live view to the existing Admin Center Tools panel, fix the red alerts first (two were queued, one never started), show one row per header item, and go from a click to the matching proc, or the agent if there is no proc, with Enter](tools_live_view_infographic.png)

## Bottom line

**Build it, as a new view in a panel you already have.** Clicking `tools:` already opens a
panel: Admin Center › Tools. All four researchers said to improve that panel, not add a
second one, and I agree. Give it a new first view called
[**Live**](#what-live-looks-like), with one row for every item the header counts.

**Fix the header before anything else, because its red count is wrong.** Your screenshot
shows three red tools. I checked athena's records for that minute, and none of them was a
tool that had gone quiet. [Here is what they really were](#why-the-red-count-is-wrong).

- **Your four questions.** Today SASE can say what is running, which agent (almost always)
  and how long, with time left as a range. It cannot say
  [why the agent ran the tool](#your-four-questions).
- **The proc.** It is [one click and one key away](#getting-to-the-proc). A third of runs
  have no proc on record, so for those `enter` opens the agent.
- **How much longer.** Show [a range from past runs](#how-much-longer-it-will-run), or
  nothing.
- **Reasons.** Start with [a reminder, then a requirement](#whether-to-require-a-reason).
- **The build.** It takes [four steps](#recommended-solution). If you do only one, do
  step 1, "Make it true".

## What Live looks like

Here is the minute from your screenshot in the proposed view:

![Proposed Live view: one never-started run, three running, two queued and one monitor, with the selected run's details below](tools_live_view__final_live.png)

*Design mock. The runs, agents, elapsed times and time ranges come from athena's records.
The "why" lines are invented, because almost no reason is stored today. The monitor row is
read from your screenshot.*

For comparison, [this is what a click shows today](tools_panel_live_view__cld_today.png):
no elapsed time, no reason and no time left. The monitor is missing too, although the
header counts it.

### Your four questions

| You want to know | Can SASE answer today? | What Live shows |
| --- | --- | --- |
| What is running? | Yes | The tool and its current stage. Shell commands show the real command, not `sh`. |
| Which agent? | Almost always | The agent's name, or "started by hand". |
| Why? | **No** | One sentence the agent writes when it starts the tool. |
| How long, and how much longer? | Yes, as a range | "41m, 3–30m left", or "no estimate". |

**Is there always an agent?** Nearly. Over 30 days on both machines, 3 of 3,135 finished
runs had none. Runs you start yourself from a shell or the Catalog are the valid exception.

### Getting to the proc

One click, one key:

![Three steps: click a chip, press enter to open the exact proc, press enter again to return](tools_live_view__final_jump.png)

*Design mock. The Procs output lines are invented.*

- **`enter` goes to where the tool runs.** From a proc, `enter` already goes back to its run.
- **A third of runs have no proc on record** (1,024 of 3,135). They usually run inside the
  agent's own turn. For those, `enter` opens the agent, and the key hint says so.
- **Each chip is its own click target.** It selects the first row of its group.
- **From the keyboard, `,t` opens Live.** That key is free today.

## Is this a good idea?

Yes. The header raises a question the panel does not answer. But the request treats the
missing view as the whole problem, and two deeper problems come first:
[red means the wrong thing](#why-the-red-count-is-wrong), and
[the current panel can act on the wrong run](#the-current-panel-can-act-on-the-wrong-run).

### Why the red count is wrong

**Red means the wrong thing.** These are the three red tools in your screenshot, checked
against athena's records for that minute. None of them was a tool that had gone quiet:

| Red item in your screenshot | What it really was |
| --- | --- |
| `check` for `dev-66.1.2` | In line for a free check slot. It later passed. |
| `check` for `sase-2bc--code` | In line for a free check slot. It later passed. |
| A shell command for `dev-1f.land--1` | Created 11 days earlier and never started. |

Three things are mixed together in what red means:

- *Queued runs turn red after 60 seconds.* This is routine on athena: 597 of 727 finished
  checks last week waited at least a minute, with a median wait of 29 minutes.
- *Short gaps turn healthy runs red.* 45 of 729 longer runs had a gap of over 60 seconds
  between heartbeats. None reached three minutes.
- *A hung tool never turns red.* The heartbeat comes from SASE's recorder, not from the
  tool. Red means "we lost contact", so a stuck tool looks healthy. Live should mark it
  "longer than usual" instead.

### The current panel can act on the wrong run

The code that reads the cursor always gets nothing, so the details and the stop key stay on
an earlier run. One researcher confirmed in a test app that stop asked to stop the wrong run.
A confirmation dialog is the only guard.

### Other places I considered

| Option | Why not |
| --- | --- |
| The Procs tab | A third of runs have no proc, so it could never match the header. |
| The Runs card on the Agents tab | It covers one agent. This question covers all of them. |
| A small pop-up | No room for the reason, queue and details. The tooltip is already the short version. |
| A new screen | A second Tools screen to learn and maintain, for no gain. |

## What I changed in your requirements

1. **No new panel.** Live joins the Tools tab. Today's Runs view is relabeled History.
2. **"Link to the proc" became "go to where it runs"**, because
   [a third of runs have no proc](#getting-to-the-proc).
3. **"How much longer" became a range, or nothing.** A single number is
   [usually wrong](#how-much-longer-it-will-run).
4. **Added a queued state**, with its own calm chip (`⚒◷`) in the header.
5. **Added rows for plain monitors** (`⚙`). They are not tool runs, but the header counts
   them.
6. **Added a fix-first step.** Today's panel has bugs that would undermine any new design.
   That is step 1 of the [recommended solution](#recommended-solution).

## Where the researchers disagreed

### How much longer it will run

**Use a range from past runs.** The four reports gave four answers, so I replayed 45 days of
runs on both machines, using only runs that had already finished at each point. This compares
the methods at the same 2,465 points on athena:

| Method | True finish fell inside | Typical width |
| --- | --- | --- |
| Middle 80% of past runs | 69% | 34 min |
| **Middle 90% of past runs (use this)** | **78%** | **43 min** |
| Middle 80%, based on the current stage | 66% | 27 min |

- **A countdown fails.** Fifteen minutes in, "typical time minus elapsed" already said zero
  for 45% of the athena runs that were still going and had enough history to judge.
- **The current stage helps less than hoped.** Its ranges are narrower, but they miss more
  often and are available less often. Leave it out of the first version.
- **Expect misses.** About one run in five finishes outside the range. In your screenshot,
  two of the three running tools finished inside it. So say "usually", and let nothing act
  on the estimate.

The rule: take the last 30 matching runs from the past 30 days, keep those that lasted longer
than this one has so far, and show their 5th to 95th percentile. Require at least 8 past runs,
with 5 still in play. Otherwise show "no estimate". Past every earlier run, show "longer than
usual".

### Whether to require a reason

One report said require it from agents now. Three said make it optional. **I recommend a
reminder first, then a requirement.**

You asked that agents provide it, and optional does not get there: agents give a reason on
85% of monitor starts, where the flag is optional. Refusing is also cheap. The command stops
at once and prints the corrected form, as `just check` already does for agents. But refusing
on day one would break callers that do not know the rule yet. The
[open questions](#open-questions-and-defaults) give the default for when to switch.

Monitors pass their own reason along, nested runs inherit it, and people are never asked.

### Smaller calls

| Question | Decision |
| --- | --- |
| List beside details, or above? | Above. Every row then answers all four questions at full width. |
| Is a new "real start" time needed? | No. The queue's admission time was within 30 seconds of the real start for all 588 queued runs I checked. Today's clock wrongly includes the wait. |
| `p`, or `enter`? | `enter`. It matches the Procs tab and adds no key. |
| A second key for a monitor following the run? | No. Make it a clickable link in the details. |

## Recommended solution

Build **Live** in four steps. Steps 1 and 2 can run in parallel.

1. **Make it true** (`sase`). Never count a queued run as silent, and add the `⚒◷` chip. Fix
   the cursor, details and stop target. Measure elapsed time from admission. This also
   resolves open bead `sase-1yp`. **If you do only one step, do this one.**
2. **Record and predict** (`sase-core`). Store a reason on each run. Add the reason, the
   command and the time range to the live list the header already loads. Raise the silent
   limit from 60 seconds to 3 minutes. Settle runs that never started.
3. **Ask for reasons** (`sase`). Add `sase tool run -r/--reason`, copy monitor reasons across
   and update the agent instructions. Start early, because past runs can never get a reason.
4. **Build Live** (`sase`). Add the view, chip clicks, `enter`, `,t`, help, docs and
   screenshot tests. Cover running, queued, needs a look, no estimate, a single run and empty.

**To keep it fast:** draw the first frame from memory, with no database read on a click or
cursor move. Update only the clocks each second, and only while Live is visible. Load the
selected run's details in the background.

**It is done when:**

- The number of Live rows equals the sum of the header chips.
- A queued run never turns red.
- Stop always names the highlighted run.
- Click then `enter` lands on the right proc, even one from another session.

## Open questions and defaults

| Question | Default |
| --- | --- |
| When do reasons become required? | When 90% of direct agent runs have one for a week and SASE's own callers all pass one. |
| Should "longer than usual" turn red? | No. Amber text, in the Running group. |
| Show when a queued run will start? | No. Nobody tested that estimate. Show its place in line and who holds the slots, [as drawn here](tools_panel_live_view__cld_queued.png). |
| Does `enter` change in History too? | Yes. If the proc is gone, say so and point to `v` for the log. |
| Is a feature flag needed? | Not for Live, if it lands whole in [step 4](#recommended-solution). Check `sase_flags.md` before making reasons required. |
| Wait for epic `sase-1ih`? | No, but check its three open phases first. They touch the same live list. |

## Risks

- **The [proc jump](#getting-to-the-proc) can fail silently today.** Procs searches only the
  current session unless you widen it. The jump must widen it, say so, and restore it
  afterward.
- **Reasons can become filler.** Ask what the agent wants to learn ("check the rename in
  sase-core"), not what the command does ("run check").
- **Commands can contain secrets.** Show only the redacted command SASE already stores for
  display.
- **Clearing never-started runs changes shared logic**, so it needs its own tests in
  `sase-core`.

## How this was checked

*Consolidated report for bead `sase-2bf`, 2027-01-02. Merges four independent reports with
new tests by the lead.*

- **I reran** the screenshot minute, queue waits, heartbeat gaps, agent and proc counts, and
  the time-range comparison, read-only, on athena and apollo. Waits and gaps cover 7 days on
  athena. The comparison covers named tools only, and one run can supply several points.
- **The middle-90% range held up across machines.** It caught 75–79% of finishes on athena and
  77–81% on apollo, at 5, 15 and 30 minutes in. At an hour, few past runs lasted long enough
  to compare.
- **I read the code** for the cursor, silent-count, heartbeat and proc-search problems.
- **I did not rerun** the [wrong-stop test](#the-current-panel-can-act-on-the-wrong-run) or the
  [85% figure](#whether-to-require-a-reason). Both come from the cld report.
- **Decisions that apply:** `decisions:record-before-admit` (estimates stay advisory),
  `decisions:rust-core-required` (the range and reason belong in `sase-core`) and
  `decisions:guarded-recipes` (how agents are refused today).
- No SASE code was changed, and the mocks are drawings.

**Source reports:** [cdx](tools_live_view__cdx.md) (jump edge cases, test list) ·
[cld](tools_live_view__cld.md) (false alarms, layout) ·
[grk](tools_live_view__grk.md) (what the header counts) ·
[gem](tools_live_view__gem.md) (bug list, every way a run can start)
