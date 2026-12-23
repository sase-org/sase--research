# Usage "Trend" charts: from bar strips to burn-down lanes

> **Question.** How should the "Trend" charts in `sase stats usage` and Admin Center → Statistics → Usage be redesigned so they are intuitive, reliable, and beautiful? Is the request a good idea, and what should change about it? (Bead `sase-23k`, researcher `cld`, 2026-12-22.)

## Bottom line

**Yes, do it, and treat it as a redesign plus a bug fix.** Replace each Trend cell with a **burn-down lane**: the share of the allowance *left* over time, continued past "now" to the next reset.

![Overview mock-up, last 7 days: five burn-down lanes on one shared time axis with projections, even-pace lines, and resets](usage_trend_burndown_charts__cld_overview_7d.png)

*Mock-up from this machine's real history, rendered with the bundled Fira Code. Claude was already empty when history began on Friday, refilled Saturday, is burning faster than even pace, and will be empty about 40 hours before its next reset. Codex lasts.*

- **Overview:** one lane per window, all on one shared time axis with one "now" line.
- **Drilldown:** the same chart drawn large, a burn strip beneath it, and a bar for each past period.
- **Statistics tab:** it gets everything automatically, because the CLI and the Admin Center share one renderer.
- **Cost:** the main chart needs no `sase-core` change. Only the burn strip does.

Today's chart also has a **real bug in the Admin Center**: at normal width it cuts off the newest data. Fix that even if you reject the rest of this design.

## What is wrong today

I checked the code, this machine's history database, and the installed CLI.

| # | Problem | Evidence |
| --- | --- | --- |
| 1 | **The newest data is cut off in the Admin Center.** | At 102 columns (the body width of a 120-column TUI), the 7-day chart builds 42 columns and shows 17. The visible part ends about four days ago. Claude's last visible bar means "100% used", next to "54% left". Leftover bars also wrap onto a stray extra row. |
| 2 | **Almost no vertical detail.** | Three rows of full blocks give three heights. Claude's 23-point burn over 24 hours appears as a single step. |
| 3 | **Most of the space is unused.** | Your screenshot's terminal is about 262 columns wide. The chart uses 24 of them, in a cell about 53 wide. |
| 4 | **A cap hit looks like many resets.** | The tick is drawn when a bucket has a reset *or* is exhausted (`usage_charts.py`, `usage_band_chart`). Claude's one reset shows as nine ticks. |
| 5 | **Red flickers.** | Color flips at 90% used. agy hovers between 90% and 92%, so its strip alternates lavender and red with no real change. |
| 6 | **The chart contradicts its labels.** | Bars show % *used*. Every number and phrase around them (`Left now`, `Low`, `empty in`, `lasts to reset`) is about what is *left*. |
| 7 | **No time axis, no reset time, no future.** | The Overview never says when a window resets. The core already sends the reset time and the projection, but the chart ignores both. |

Problem 1 comes from guessing the chart width (`_overview_trend_budget`) and then cropping. The visual tests miss it because their fixtures have about 16 buckets, while real data has 72 to 120.

## The design

### One chart, readable in five seconds

| Mark | Meaning |
| --- | --- |
| Solid fill, provider color | What was left, as observed |
| Faded fill, verdict color | What will be left at the recent rate |
| Thin line `─` | Even pace: full at the start of the period, empty at the reset |
| Dashed vertical `┊` | A reset, past or upcoming |
| Red floor line | Empty |
| White vertical `│` | Now |

The rule behind the color is **the past shows who, the future shows how it is going**. The projection uses the same green, amber, or red as the existing `Burn rate` verdict, so the two can never disagree.

The shape carries the meaning:

- Fill above the line: you are ahead of pace.
- Fill below the line: you are burning too fast.
- Red floor before the dashed line: you will be locked out, and for that long.

### Overview layout

- **Merge Provider and Window** into one `Allowance` column: name, window, and `resets Sat 19:00 · 4d`.
- **Merge `Low` into `Left`:** `54%` over `low 0%`.
- **Keep `Burn rate` exactly as it is.** It shipped today.
- **Give Trend all remaining width.** The chart measures its real cell when it draws, so it cannot be cropped.

| Terminal width | Chart columns today (7d) | Proposed |
| --- | --- | --- |
| 102 (Admin Center at 120) | 17 visible of 42 | 49 |
| 150 | 42 | 97 |

Height stays the same: four chart rows and a spacer replace three rows, a tick row, and an axis row. Eighth-height blocks raise the number of distinct levels from 3 to 32. That matters: in Heer, Kong and Agrawala's study, reading error stayed stable down to 24 pixels of chart height and rose steadily below it [1]. Mapping their pixels to block levels is my inference, but 3 is far under the threshold and 32 is over it.

At Admin Center width:

![The same overview at 102 columns, with all five lanes complete](usage_trend_burndown_charts__cld_overview_admin_center.png)

### Time axis

- **Past:** the selected range, starting at the first sample if history is younger than the range.
- **Future:** up to the last reset shown, but never longer than the selected range.

So `-r 7d` shows whole weekly periods, and `-r 24h` shows the last day and the next one:

![Overview mock-up, last 24 hours, with a 24-hour projection](usage_trend_burndown_charts__cld_overview_24h.png)

### Drilldown: three charts, one question each

![Drilldown mock-up: large burn-down with percent axis, burn strip, and period bars](usage_trend_burndown_charts__cld_drilldown.png)

1. **Will it last?** The burn-down at about 10 rows, with a % axis and direct labels (`now 54% left`, `empty Fri 03:25`, `reset Sat 19:00`).
2. **When did I burn it?** Burn per time bucket on the same axis, like volume under a stock price.
3. **Do I waste it or run out?** One bar per past period with the unused share and how it ended. This upgrades the current reset ledger.

### Without color

The chart must work in plain text, Markdown exports, and for color-blind readers. This is prototype output:

```text
▔▔▔▔▔▔▔▔▔▔▔▔┊▇▇▇▇▆▅▄▄▄▄▄▄▃▃▂▁▁▔▔▔▔▔▔▔▔▔│▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔┊
            ┊███████████████▔▔▇▆▆▅▅▄▃▂▁▁▁▁▁                               ┊
            ┊███████████████████████████░░░▔▔▔▔▔▔─────▁▁▁▁▁               ┊
▁▁▁▁▁▁▁▁▁▁▁▁▁███████████████████████████░░░░░░░░░░░░░░░░░░░▔▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁
─────┬───────┬────────┬────────┬───────┴─────────┬────────┬────────┬────────
  Sat 19  Sun 20   Mon 21   Tue 22    now     Thu 24   Fri 25   Sat 26
```

It exposes one fix to make: "empty" and "almost empty" are both `▁` here. Use `×` for empty when there is no color.

## Critique of the request

It is a good idea: five providers with independent weekly limits is a real scheduling problem, and the data to answer it is already collected. My objections are to the framing.

- **"More useful" is the wrong target by itself.** A sharper version of today's chart would still only describe the past. The useful question is "will this last until it resets?"
- **More charts would not fix the Overview.** I tried a burn strip under every lane. It added five rows, and because each strip scaled itself, Muse's 1% steps looked as large as Codex's bursts. It earns its place only in Drilldown.

### Changes to the requirements

| # | Change | Why |
| --- | --- | --- |
| 1 | **Plot % left, not % used.** This reverses the earlier Usage design [2]. | It matches every label beside it, and "empty" becomes the floor. That design feared that 0% left would vanish and idle plans would look like walls. The red floor line fixes the first. The second now reads as a full tank. |
| 2 | **Show the future.** | It is the most useful part, and the core already computes it. |
| 3 | **Several charts in Drilldown, one kind in the Overview.** | See above. |
| 4 | **Restructure the table, not just the Trend cell.** | The chart cannot get enough width otherwise. |
| 5 | **Treat the Admin Center cropping as a bug.** | It currently shows misleading data. |
| 6 | **Other Statistics views are out of scope.** | They have no allowance or reset, so this chart does not apply to them. |

## Alternatives I rejected

| Option | Why not |
| --- | --- |
| Keep the bars, add rows and width | Fixes problems 1 to 3 only. Still no pace, reset, or future. |
| Rising "% used" chart | I rendered it from the same data. It works, but a locked-out provider becomes a full wall, and it still contradicts the labels. |
| All providers as lines in one chart | Codex and Grok colors are nearly identical (ΔE 7.7, where 15 is the usual minimum). |
| Braille or finer Unicode dots | The bundled Fira Code has no such glyphs. Eighth blocks, shades, and box lines are all present at the correct width. |
| X-axis per period instead of shared time | Loses the common "now" line and ignores `-r`. |
| Hour-of-day heatmap | Only 4.4 days of history exist. Revisit after a few months. |
| Forecast ranges or cones | A second forecast could contradict the verdict text. |

Outside precedent supports the choice. Honeycomb's budget chart "starts at 100% and decreases", and marks resets with a dashed line [3]. Grafana draws a dashed ideal burn-down line beside the actual one [4].

## Making it reliable

- **Draw only what the core projected.** For `idle` and unknown outlooks, leave the future empty apart from pace and reset. For `used up`, draw the red floor to the reset. For a range that ended in the past, draw no future.
- **Each column shows the lowest value in its time span**, so a brief cap hit never disappears.
- **Keep missing samples visible** as dots, never as zero.
- **Compute burn per bucket in `sase-core`, not Python.** My first Python version showed a false 17% Claude spike, because its two data sources disagree by a point (112 small drops in the current period). With the core's rules it totals 46%, matching the core exactly.
- **Fix `sase-23c` first or alongside.** One bad agy reading counts as a reset and adds about 88 points of false burn. It is why the mock-up shows agy at `34%/day`. As a safeguard, draw a past reset only where the level actually rises.

**Tests that would have caught today's bugs:**

- At every width from 60 to 262, each lane exactly fills its cell and includes "now".
- The column at "now" matches the `Left` number.
- Fixtures use 72 to 120 buckets, not 16.
- One case each for: cap hit, reset, false reset, gap, no reset time, idle, used up, past range, 5-hour window, no history, and no color.

## Recommended solution

Build burn-down lanes in two phases under one plan.

**Phase 1: `sase` only. Delivers most of the value.**

1. Add one self-measuring chart renderable and a shared time axis in `src/sase/stats/render/`. Replace `usage_band_chart` and the width guessing.
2. Rebuild the Overview table as above. Stack label over chart below 76 columns.
3. Use the same chart, larger, in Drilldown, and turn the reset ledger into period bars.
4. Switch the Markdown sparkline to % left. Update the legend, metric definitions, help, docs, and image snapshots.
5. Keep row clicks working by carrying the existing row metadata on every chart segment.

**Phase 2: `sase-core`, then `sase`.**

1. Add burn per bucket to the usage wire. Buckets must sum to the existing `Burned` total. Older Rust readers reject unknown fields, so mark it breaking, as the burn-rate change did, and move the core pin.
2. Add the burn strip to Drilldown.

I would not add a flag or a new command-line option. `-j` output is unchanged in Phase 1.

### Decisions for you

| Question | My default |
| --- | --- |
| Flip the chart to % left? | Yes. Everything else here depends on it. |
| Merge the Window and Low columns to make room? | Yes. |
| Move the four summary cards below the lanes? | Yes, as an optional extra. At 120×40 the Admin Center shows fewer than two providers before scrolling. |

## Limits of this research

- The mock-ups come from a throwaway prototype, not production code. They omit provider emoji and `[disabled]` tags.
- I viewed them as rendered images, not in a live TUI, and only on a dark background. The code already assumes dark colors.
- The pace line has small gaps where it crosses the edge of the fill, because one cell can hold only one glyph.
- I did not measure drawing speed in the TUI.
- With 4.4 days of history, 30- and 90-day views are untested on real data.

## Sources

1. Heer, Kong, Agrawala, [Sizing the Horizon](https://hci.stanford.edu/courses/cs448b/w09/Heer-Horizon.pdf), CHI 2009.
2. Earlier design: `research:202612/usage_stats_view/usage_stats_view.md`.
3. Honeycomb, [SLO detail view](https://docs.honeycomb.io/reference/honeycomb-ui/slos/slo-detail-view).
4. Grafana, [Knowledge Graph SLOs](https://grafana.com/docs/grafana-cloud/knowledge-graph/configure/slos/).
5. Code read: `src/sase/stats/render/usage_{overview,charts,drilldown,burn}.py`, `src/sase/stats/usage/`, and `provider_usage/history/{reduce,burn,wire}.rs` in `sase-core`.
