---
title: "Unfold the tools: chips into the Tools pane"
question: "What should a click on the TUI header tools: group show, and should that be a new panel?"
recommendation: "Keep the existing Admin Center Tools pane. Make the header click land on a Now lens of the same rows the chips count."
bead: sase-2bf
code: 562d3bf565
---

# Unfold the `tools:` chips into the Tools pane

**Question.** Bryan wants a click on the TUI header `tools:` group to show, for each thing that group counts, the tool and the real command, the agent if there is one, why that call was made, how long it has been running, and how long it is likely to keep running. The panel should reach the matching proc in as few keypresses as possible, and it should live on an existing surface when one already owns the job.

**Answer.** Build that as a **Now** lens on the Tools pane the click already opens. Do not add a tab, a modal, or a second browser. The data for command, agent, elapsed time, and a median-based remainder is already on the ToolRun glance, except the command text and a reason for runs that have no monitor. The beautiful part is that the pane is the chip, unfolded: same glyphs, same three lanes, one row per counted thing, Enter opens the proc.

## This is a good idea

The header is already doing the hard part. It counts live work on the whole machine, ignoring the project filter and the Agents-tab selection, and it separates healthy runs, silent runs, and monitors that are not carrying a run. The missing product is the reading of that count. Hover lists five lines. The click drops you into a historical ledger. Neither one answers "who started this, why, and when does it end?" in one look.

A dedicated panel for that reading is the right product. A *new* panel is the wrong place to put it. Admin Center already has a Tools pane (`#` then `7`, palette command **Open Tools pane**). The Agents tab already has a ⚒ Runs card for one agent. The Procs tab already has the output and a one-way jump back to the run. Three surfaces is enough. The work is to make the header's surface be the machine-wide Now reading, and to give it a one-key door to the proc.

## What the header counts

The group is one Textual widget, `ToolsIndicator`. One click runs `open_live_tool_runs` for the whole group. The body is three chips that hide at zero. The group hides only when all three are zero.

| Chip | Hue | What it counts |
| --- | --- | --- |
| `⚒ N` | sky `#87D7FF` | Healthy live ToolRuns (`created` or `running`), after a live child is folded into its live parent |
| `⚒⚠ M` | red `#FF5F5F` | Those same runs with no activity for 60 seconds |
| `⚙ K` | orange `#FFAF5F` | Bare monitor turns, meaning monitor procs that are not carrying a live run |

A proc that carries a live run is drawn once, as a hammer, never also as a gear. The count is machine-wide. Before the first glance load the hammers stay hidden rather than showing a false zero. After about ten seconds of failed loads the last snapshot renders dim with a trailing `?`. The tooltip lists at most five runs, silent first, then oldest, plus bare-monitor names, and says the click opens Admin Center › Tools for all projects.

Bryan's screenshot (`image-1.png` on bead `sase-2bf`) is that header on athena: the `tools:` group sits just left of `updates:`. The attachment is the trigger. The chip arithmetic above is what the code draws; a vision pass of the screenshot disagreed with itself on the exact digits, so this report does not treat those digits as evidence.

The palette command **Open Tools pane** is a different door. It runs `open_tool_runs_panel`, which does not lift the project filter. Only the header click sets Tools to Runs and all projects, so the pane cannot show fewer runs than the chip claims. Keep that promise.

## Where the four questions stand today

### What is running, and what command

The glance row carries `label` and `tool_name`. The actual argv is `display_argv` on the run detail, and the renderer already refuses to paint `private_argv`. The Tools pane detail includes a `$ <display_argv>` line once detail has loaded. The list row shows the label, a verdict word, the agent or owner id, and an 8-character run id. The command is one focus away, and it is absent from the glance the top bar already holds in memory.

### Which agent

There is not always an agent. `build_begin_request` stores `agent` from `SASE_AGENT_NAME`, or from `SASE_TOOL_RUN_AGENT` when a monitor-owned proc wraps the run, or from an explicit hand-off override. When none of those is set, the field is empty.

That covers humans, CI, `sase tool run -H` from a shell, and a catalog launch from the Tools pane's `r` key. An agent process does record a name: the runner publishes `SASE_AGENT_NAME` as the concrete turn when `agent_meta.json` has one. A detached starter can still record the session-container name when that env value and the meta name diverge; `starter_agent_name` documents that and does not read the meta file. The context line in the run block already says `turn <agent>` when the field is set, `→ proc <id>` or `→ monitor <id>` for the owner, and `inline` otherwise.

So the panel should say the recorded name, and say **no agent** with the launch mode when the field is empty. Guessing an agent from the newest TUI session would contradict the attribution rule: agent escalations, `-d`, and a human `-H` stay unattributed even when a TUI is open.

### Why

Two different records get called "a tool call." The header counts ToolRuns. The Agents-tab Tools deck's LLM Calls card is the provider's tool-call transcript. The glossary keeps them apart on purpose. Scraping the transcript to invent a why would mix those records, miss human and CI runs, and often surface a private tool-call payload rather than the sentence Bryan means.

Monitors already have the sentence. `sase monitor start --reason` is stored as `monitor_reason`. The agent monitor story renders it as **Why**, and renders "No reason recorded" when it is empty. The default, when the flag is omitted, is the literal `run command`. A join's default is `finish <tool> (joined run)`. Both are real stored strings and poor answers. The skill text already tells agents to pass a specific reason; many runs still carry the default.

Inline `sase tool run` has no reason slot. `sase tool run` accepts no `--why`. A short `check` that finishes inside the sync budget never becomes a monitor, so the best-documented why in the product never attaches to the runs the sky chip counts most often.

### How long, and how much longer

Elapsed time and a typical duration are already on the glance: `running_ts` or `created_ts`, `typical_ms`, and `typical_samples`. TYPICAL is the median of at most 30 normally exited native runs of that same tool in 30 days. The catalog docs say a missing sample renders as an em dash, never as zero, and never as an ETA. Duration class (`short`, `long` with a 10-minute floor, `unbounded`) is a floor, not a forecast. Stage progress `k/n` is on the glance when a reference run supplied `stages_expected`.

The Agents-tab Runs card already paints `2m13s / typ 4m13s`, turns that line amber (`#FFAF5F`, the same hue as the monitor gear, distinguished by the hammer glyph) once elapsed passes the typical, and omits the word "typ" when no typical exists. That renderer is `tool_run_outcome_line`, and it clocks only when the caller passes `now_s`.

The Tools pane, which is the surface the header opens, calls `render_tool_run_block` **without** `now_s`. A live run there falls through to the settled wording. The clock Bryan wants is implemented, and it is wired to the per-agent card, not to the click target.

`decisions:record-before-admit` already settled the prediction policy: the ledger lands first, prediction consumes that corpus, and it stays advisory. A new duration model would reopen that decision. The corpus for a remainder is the typical that already ships.

### The proc is one hop in the wrong direction

On the Procs tab, Enter on a row tagged `tool-run:<id>` stays inside Admin Center and focuses that run. The hint is `⏎: run`. A bare monitor whose agent row is loaded closes Admin Center and reveals the agent.

On the Tools pane the hints are `j/k`, Enter for detail, `a` for the agent, `s` to stop, `v` for the log, `y` to copy the id. `a` closes Admin Center and reveals that run's ⚒ Runs block. There is no key that focuses the owning proc. Reaching the proc means leaving, opening Procs (`#` then `4`, or the palette's **Open procs panel**), and hunting a row. That is the gap in requirement 1.

### A queued run can be painted silent on the chip

The Tools pane and the Agents-tab header chip both refuse to call a queued run silent: admission `waiting` wins, and the words are `waiting for <key> (N ahead)`. The top-bar model does not look at admission. After 60 seconds without activity it counts that run in the red `⚒⚠` chip. The docs' "never silent" rule is true in the pane and false on the badge that sent you there. Now should use one classifier for the chip and the list.

## Critique

The request is aimed at the right moment: the badge is the thing you notice, and the answer should be about the things the badge counts, not about the last hundred settled runs. A few parts of the brief fight the product as it exists.

- **"Tools Penel" as a possibly new panel.** The pane exists, the palette already calls it the Tools pane, and the click already opens it. A new panel would be a fourth reading of one ledger (tooltip, Tools, Runs card, and the new one).
- **"I think there is always an agent."** The indicator counts executions. Agents are the common callers, not the only ones. Treating an empty agent as a bug to paper over would hide human, CI, and in-TUI catalog runs.
- **"Make agents provide the reason" as a hard gate.** Monitor starts already have a reason field, and the default is a placeholder. Refusing `sase tool run` without a why would break every current agent, human, and CI invocation until each caller is updated. Recording is fail-open for foreground runs (`decisions:explicit-handoff-fails-closed` makes only explicit `-H` fail closed). A new required field should not be stricter than the reservation itself.
- **"How much longer do we expect"** as a forecast. The project has already refused to print an ETA from a thin sample, and it has already refused to treat duration class as a prediction. The honest remainder is `typical − elapsed` with the sample count, amber when the run is past the median, and absent when the median is absent.
- **Screenshots as a product requirement.** They belong on the landing change, as proof the Now lens matches the chip. They are not a reason to invent a visual language. The image pass should draw the wireframe below in the existing hues.

What I would not change about the brief: machine-wide scope, the proc in one step, the command rather than only the tool name, and a why that a person wrote.

## Requirement adjustments

These replace the corresponding lines of the Bob task for planning. Each one is a change, not a restatement.

1. **Home.** The feature is a Now lens on Admin Center › Tools, opened by the header click (and by the palette command, which should grow the same all-projects Now landing when invoked as "what is running"). Runs, Failures, and Catalog stay where they are. History is one key away. Do not add a main-tab entry or a new Admin Center tab.
2. **Population.** The lens lists exactly the chip's population: folded live runs plus bare monitors, all projects. Settled runs stay on Runs. The row count equals `live + silent + bare monitors`, using the same fold the top bar uses.
3. **Agents.** Show the recorded agent turn when `agent` is set. Show **no agent** plus the launch mode (`inline`, `proc`, `monitor`, human/CI when no owner and no agent) when it is empty. Do not infer an agent.
4. **Reason.** Show a monitor's `monitor_reason` for a bare monitor and for a run whose owner or joiner is a monitor. Display the defaults `run command` and `finish <tool> (joined run)` as dim placeholder text, not as a real why. For every other run, show a reason only when one was stored, and **not recorded** otherwise. Add an optional reason on the ToolRun. Do not refuse a run that omits it. Do not backfill from LLM Calls or from the transcript.
5. **Time.** Show elapsed time. Show `about Xm left` only when `typical_ms` is present, labeled as the median of `typical_samples` runs, and switch to `past typical by Xm` in the existing amber once elapsed exceeds it. When no typical exists, show **no typical yet** and, when the catalog class is `long` or `unbounded`, the class floor as a bound. Never print `0s` or a percent-complete countdown for a missing sample.
6. **Waiting.** A run with admission `waiting` is never silent, on the chip or in the lens. It stays inside the sky count. The lens gives it a band of its own, `⚒◷`, between silent and healthy.
7. **Proc.** Enter on a row whose owner is a proc or a monitor focuses that proc in the Procs tab and stays inside Admin Center, mirroring the proc → run jump that already exists. `a` keeps the jump to the agent's Runs block. An inline run with no proc keeps Enter on the row and says there is no proc.
8. **Evidence.** The landing change's screenshots should show the three bands, a no-agent row, a placeholder why, a real why, a remainder, a past-typical amber line, and Enter landing on the proc. This report's wireframe is the spec for that image.

## Recommended solution

### Landing

Clicking `tools:` opens Admin Center on Tools, all projects, on **Now**. The title repeats the chip arithmetic so a mismatch is obvious:

```text
⚒ Now   3 running · 1 silent · 2 waiting · ⚙ 1 monitor      all projects
```

`[` / `]` still cycle views. Now is the new first view; Runs, Failures, and Catalog follow. `h` jumps to Runs (the historical ledger) and back. The palette's **Open Tools pane** uses this same landing. A click that can resolve which chip was hit (the group is one widget today, so this is optional and must not block the feature) opens Now scrolled to that band. Otherwise the cursor starts on the first silent row, which is the row the tooltip would have listed first.

The list is the whole answer. Detail is the focused row itself, not a second panel you must Enter into before you can read the command. Enter means "go to the proc."

### One row

Each row is four lines, using the chip's glyph and hue. The command is the row's main text. Reason sits under it. Time is right-aligned so a column of remainders scans.

```text
⚒⚠ check                                          past typical by 2m
   $ just check
   sase-2bf.grk · bead sase-2bf · +sase · → proc k7m2
   why: verify the tools-panel change before finishing
   6m12s · median 4m13s · n=14 · stage test 7/11

⚒◷ check
   $ just check
   sase-9aa.cld · +sase · → proc a91c
   why: run command
   waiting for check (2 ahead) · not started

⚒ lint
   $ just lint
   no agent · inline
   why: not recorded
   1m04s · no typical yet

⚙ sase-2bf--mon                                    25m
   $ sase monitor start -- sase tool run check-full
   sase-2bf--mon · monitor · not running a tool
   why: Verify the refactor before replying to the user
```

Rules that keep it honest and fast:

- The command is `display_argv`, joined for display, never `private_argv`. Bare monitors use the proc's `command`, which the observer already holds.
- Reason for a monitor-backed row is `monitor_reason` from the loaded agent turn. When the agent row exists and the turn detail is still loading, say **reason still loading**, the same honesty the monitor story uses. Do not say "not recorded" for a load that has not finished.
- Placeholder reasons render dim. A reason the caller wrote renders in the body color.
- Elapsed time, stage `k/n`, typical, and the amber past-typical state come from the glance plus `now`, through the existing `tool_run_outcome_line` rules. The Tools pane's current detail call must pass `now_s` even on the historical Runs view, so a live row there clocks the same way.
- Sample count rides with the remainder. Below the corpus the product already trusts, print **no typical yet**. Do not invent a cutoff different from the one `sase tool list` uses; if that command stays silent below a sample count, Now stays silent too. (Calibration text stays quiet below 10 samples. TYPICAL itself renders whenever the median exists. Follow TYPICAL, not the calibration silence, for the remainder, and always show `n=`.)
- Waiting rows use `⚒◷` and the admission key. They contribute to the sky count only.
- Stop stays `s`, with the same confirmation the pane uses now. Copy id stays `y`. Log stays `v`.

### Keys

| Key | Action |
| --- | --- |
| click `tools:` | Open Now, all projects, cursor on the first silent row |
| `j` / `k` | Move. The row you are on is fully readable without Enter |
| Enter | Focus that proc in the Procs tab, still inside Admin Center |
| `a` | Close Admin Center and reveal the run's ⚒ Runs block, as today |
| `s` | Stop the live run |
| `h` | History: the existing Runs view |
| `[` / `]` | Now, Runs, Failures, Catalog |
| Esc | Close |

From the badge to the proc log: one click and one Enter. Today the same trip is the click, then a search through settled rows, then a trip to Procs and another search.

### Reason, as a stored field

Monitors need no new column. The work there is display, plus treating the two default strings as placeholders. Update the monitor skill so a default reason does not count: agents already have the flag, and the Now row will make a placeholder obvious.

Inline and human runs need an optional reason on the ToolRun begin wire, because that fact has to match in the CLI, the TUI, and any later frontend. That is core, per `decisions:rust-core-required`. Shape:

- `sase tool run --why TEXT` (and the same spelling on the hand-off and detach paths) stores one line, capped at 160 characters, on the run at reservation time.
- Omit the flag and the field stays empty. The run still starts. Foreground recording stays fail-open.
- The glance used by the top bar gains `display_argv` and `reason` so Now can paint every visible row from memory. Detail (stages, triage, log tail) still loads for the focused row only, off the keystroke path.
- When a monitor joins a run, the lens prefers the monitor's reason over the run's, because that is the sentence the agent was asked to write. The run's own `--why` shows when there is no monitor.

Teach the inline path in the tool-run instructions the same way the monitor skill already teaches `--reason`: one line, specific, written for someone looking at the header. Do not scrape, and do not require it.

### What not to build

- A new main tab, modal, or Admin Center tab.
- A second copy of the Runs card renderer with different words for the same states.
- A duration predictor, a percent bar, or an ETA that hides the sample count.
- A transcript scrape, or a hard error when `--why` is missing.
- A per-chip click target as a prerequisite. Lane headings inside Now carry that job if hit-testing the Rich text is awkward.
- A 1-second timer that reads the store. The top bar already rebuilds from the in-memory glance plus `now`. Now paints from that same snapshot. The collapsed agent-row chip keeps its rule of not ticking a relative age; Now is an opened surface, like the Runs card, which already clocks.

### Performance

`tui_perf` applies directly. Painting Now is a pure function of the glance snapshot, the proc-gear lanes, and `now`. No SQLite, no proc-store stat, and no log read on the click or on `j`/`k`. The existing glance loader already runs off the pump. Detail for the focused row stays on that loader's cache. Debounce the detail body; move the highlight immediately. Re-read the selected run id after any await. Do not add a refresh path beside the tool-runs snapshot the top bar uses.

### Wireframe for the image pass

Draw the header `tools: ⚒ 3  ⚒⚠ 1  ⚙ 1` and, under the same click, this pane. Use sky `#87D7FF` for healthy and waiting hammers, red `#FF5F5F` for silent, orange `#FFAF5F` for the gear and for a past-typical remainder, dim gray for placeholder why and for "not recorded" / "no typical yet". The footer is one line: `⏎ proc   a agent   s stop   h history   [ ] views`.

```text
┌ tools:  ⚒ 3   ⚒⚠ 1   ⚙ 1 ─────────────────────────────────────────────┐
│ ⚒ Now    3 running · 1 silent · 0 waiting · ⚙ 1          all projects │
│                                                                        │
│ ⚒⚠ check                                      past typical by 2m      │
│    $ just check                                                        │
│    sase-2bf.grk · +sase · → proc k7m2                                  │
│    why: verify the tools-panel change before finishing                 │
│    6m12s · median 4m13s · n=14 · stage test 7/11                       │
│                                                                        │
│ ⚒ check                                                                │
│    $ just check                                                        │
│    no agent · human shell · → proc b31e                                │
│    why: not recorded                                                   │
│    1m04s · about 3m left · median 4m13s · n=14                         │
│                                                                        │
│ ⚙ sase-2bf--mon                                                 25m    │
│    not running a tool                                                  │
│    why: Verify the refactor before replying to the user               │
│                                                                        │
│ ⏎ proc   a agent   s stop   h history   [ ] views              Esc     │
└────────────────────────────────────────────────────────────────────────┘
```

That picture is the feature. The historical Runs list, the failure groups, and the catalog stay one key away and do not need a new drawing.

## How to tell it worked

1. With one silent `check`, one healthy run started from a shell, and one bare monitor, the header numbers and the Now title match, and no settled run is in the list.
2. The shell run says **no agent**. The monitor shows its `--reason`. An inline agent run that passed `--why` shows that line. An inline run that did not says **not recorded**.
3. A run with a typical shows elapsed and a labeled remainder, and turns amber after the median. A tool with no samples says **no typical yet**.
4. A queued run stays in the sky count and reads `waiting for …`, including after it has been quiet for more than 60 seconds.
5. Enter focuses the owning proc. `a` still lands on that agent's ⚒ Runs block.
6. Opening Now and moving the cursor does not stat the proc store or read a log on the UI thread.

## Sources

Code at `562d3bf565`.

- Header model and click: `src/sase/ace/tui/tool_runs/top_bar.py`, `src/sase/ace/tui/widgets/tools_indicator.py`, `action_open_live_tool_runs` in `src/sase/ace/tui/actions/_base_admin.py`.
- Existing pane: `docs/reference/tui/machines-and-tools.md` (Tools tab), `src/sase/ace/tui/modals/tool_runs_pane_render.py` (detail call omits `now_s`), `tool_runs_pane_shell.py` (hints), `tool_runs_pane_data.py` (row format).
- Live clock and amber typical: `src/sase/ace/tui/tool_runs/deck.py`, `tests/ace/tui/test_tool_runs_header_field_parity.py`. The collapsed agent chip does not tick (`header_chip.py`).
- Proc jump, one direction: `docs/reference/tui/procs-tab.md` (Opening a row).
- Attribution: `src/sase/tool/executor_recording.py` (`build_begin_request`), `src/sase/tool/starter.py`, `src/sase/axe/run_agent_exec_markers.py`.
- Why on monitors: `docs/reference/automation/monitors.md`, `src/sase/ace/tui/widgets/prompt_panel/_agent_monitor_story.py`.
- TYPICAL, and the refusal to print an ETA: `docs/reference/automation/tools.md`, `docs/reference/cli/tool.md`.
- Lanes: `ProcGearLanes` in `src/sase/ace/tui/_proc_observer_models.py`.
- Decisions: `decisions:record-before-admit`, `decisions:rust-core-required`, `decisions:explicit-handoff-fails-closed`.
- Refresh rules: `tui_perf.md`.
- Vocabulary: Tool Run, Proc, Tool Catalog, LLM Calls, Sase Monitor, in the glossary.
