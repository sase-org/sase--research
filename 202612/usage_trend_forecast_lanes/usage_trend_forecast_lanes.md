# Usage "Trend" charts: show what is left, and whether it lasts

> **Research query:** What is the best way to make the "Trend" charts much more useful, with a design that is intuitive, reliable, and beautiful, and with the same improvements to the "Statistics" tab of the "SASE Admin Center" panel if applicable? Work out the best UX for visualizing usage windows over time, using multiple charts if they are all genuinely awesome. Also critique the plan: is it a good idea, would you take a different approach, which requirements should change, and what solution do you recommend?

![Infographic titled "Will it last until reset?": the current 7-day chart hides the newest 25 of 42 columns, the proposed Claude chart shows allowance left with a forecast that runs out about 43 hours before reset, and the work runs from fixing false burn readings to Phase 1 charts to the Phase 2 burn strip](usage_trend_forecast_lanes_infographic.png)

## Bottom line

**Build it.** Replace each Trend cell with a wide chart of the allowance **left** over time. Past "now", the chart continues as a forecast up to the next reset.

- **It is also a bug fix.** At normal Admin Center width, today's chart [hides the newest data](#what-is-broken-today).
- **The Statistics tab gets it for free.** The CLI and the Admin Center share one renderer.
- **The main work needs no `sase-core` change.** Only one optional chart in the [Drilldown](#drilldown-charts) does.
- **Order of work:** fix `sase-23c`, then build [Phase 1](#phase-1), then add the burn strip in [Phase 2](#phase-2).
- **One choice is worth your own look:** drawing [% left instead of % used](#why-percent-left).

## What is broken today

I ran the current code on live data at the width the Admin Center body gets in a 120-column terminal. For the default 7-day view, Claude's Trend cell is this:

```text
┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄██
               ██
████
···············││
               ╵╵
└──────────────┴┴
```

It shows 15 columns of "no data" and two of "100% used", next to a label that says `53% left`. The newest 25 of 42 columns are cut off, and the leftovers wrap onto a stray row.

| Page width | 7-day columns drawn | Columns visible |
| ---: | ---: | ---: |
| 80 | 28 | 5 |
| 102 (Admin Center at 120) | 42 | 17 |
| 120 | 42 | 25 |
| 150 and up | 42 | 42 |

The existing test, `test_overview_trend_does_not_crop_latest_buckets`, misses this. It checks the chart before the table squeezes it, and it uses a tiny fixture. [The clipping-test diagram](#figure-clipping-test) sets today's order, with the chart tested before layout, against the proposed one, which measures the available width first and tests the final printed page.

<div id="figure-clipping-test">

```mermaid
---
title: "Why does the Trend test miss clipping?"
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 245
---
flowchart TB
  subgraph NEXT["Proposed layout"]
    direction TB
    TABLE2["`**Table**<br/>Sets column widths`"]
    CHART2["`**Chart**<br/>Fits the space available`"]
    PAGE2["`**Printed page**<br/>Check full chart and “now”`"]
    TABLE2 -.->|"Measured width"| CHART2
    CHART2 -.->|"Test widths 56 to 262"| PAGE2
  end
  subgraph TODAY["Today · 120-column terminal"]
    direction TB
    CHART["`**Chart**<br/>Tested before layout`"]
    TABLE["`**Table**<br/>Squeezes the chart`"]
    PAGE["`**Printed page**<br/>Newest 25 columns hidden`"]
    CHART -->|"Guessed width"| TABLE
    TABLE -->|"7 days in Admin Center"| PAGE
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class CHART,TABLE focus
  class PAGE risk
  class TABLE2,CHART2,PAGE2 outcome
  class TABLE2,CHART2,PAGE2 proposed
  style TODAY fill:none,stroke:#3B78C2
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Testing the printed page would catch clipping that the current test misses before table layout._

</div>

The reports also found these problems, which I confirmed in the code and live data:

- **Three heights only.** Every value from 1% to 33% looks the same.
- **Wasted width.** Your screenshot's chart uses 24 columns of a cell about twice that wide.
- **False resets.** Being empty and being reset draw the same red tick, so one Claude reset looks like nine.
- **No time labels, no reset time, and no forecast,** although the core already sends the last two.

## Critique of the request

It is a good idea. Five plans with independent limits is a real scheduling problem, and the data is already collected. I would change these things:

| # | Change to the request | Why |
| --- | --- | --- |
| 1 | **Aim for "will it last?", not only a nicer history.** | A sharper version of today's chart still could not answer the useful question. |
| 2 | **Draw % left instead of % used.** | [See below](#why-percent-left). |
| 3 | **Rebuild the whole table, not just the Trend cell.** | The chart cannot get enough width otherwise. |
| 4 | **Use one kind of chart in the Overview and three in the Drilldown.** | More chart types in the Overview made it harder to read. |
| 5 | **Leave the other Statistics views alone.** | They have no allowance or reset, so this chart does not apply. |
| 6 | **Fix `sase-23c` first.** | One bad agy reading adds about 88 points of false burn. It is why agy shows `34%/day` over 4.4 days. |

I would not add a heatmap yet, because there are only 4.4 days of history. I would also not add an option to switch between left and used.

## The design

### Overview charts

The Overview gets one chart per allowance.

![Overview mock-up over the last 7 days: five allowance charts on one shared time axis, with forecasts, reset lines, and red hatching where Claude was or will be empty](usage_trend_forecast_lanes__final_overview_7d.png)

*Mock-up drawn from this machine's real history. Claude was empty until Saturday's reset, and at its current rate it runs out again on Friday, about 43 hours before the next one. Codex lasts. Grok reaches its reset with almost nothing left.*

There are four marks to learn:

| Mark | Meaning |
| --- | --- |
| Solid fill in the provider's color | What was left |
| Darker fill in green, amber, or red | Forecast, in the color of the `Burn rate` verdict |
| Red hatching `░` | Empty: you are locked out |
| Dashed line `┊` | A reset, past or upcoming |

A white line marks "now". A provider you are not using is drawn in a darker shade, so a full but idle plan stays in the background.

- **Columns:** `Allowance` (name, window, reset time), `Trend`, `Left` (with `low` under it), and `Burn rate`, which stays exactly as it is.
- **Height is free.** At 7 days the `Burn rate` cell is already five lines tall. A four-row chart plus a blank line fits beside it, and gives 32 heights instead of 3.
- **The time axis goes on top.** Below five charts it would be off screen in the Admin Center.
- **The four summary cards move below the charts.** At 120×40, about three full charts then fit before scrolling, up from fewer than two.

### Time axis

- **Past:** the selected range, or since the first sample if history is shorter. The dates on the axis make that clear.
- **Future:** only as far as the last reset or run-out that falls within one range length of now. If there is none, the chart ends at "now".

[The forecast-horizon diagram](#figure-forecast-horizon) shows the proposed order: the last reset or run-out within one range length sets the shared axis, then each allowance is checked for a core projection.

<div id="figure-forecast-horizon">

```mermaid
---
title: "When would Trend show a forecast?"
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TD
  PAST{{"`**Range already over?**`"}}
  HISTORY["`**History only**<br/>No “now” line`"]
  EVENT{{"`**Reset or run-out ahead?**`"}}
  STOP["`**Stop at now**<br/>No future columns`"]
  AXIS["`**Shared time axis**<br/>Ends at last such event`"]
  OUTLOOK{{"`**Allowance outlook?**`"}}
  BLANK["`**Blank future**<br/>Up to reset`"]
  DRAW["`**Forecast**<br/>Percent left`"]
  PAST -.->|Yes| HISTORY
  PAST -.->|No| EVENT
  EVENT -.->|"None within one<br/>range length"| STOP
  EVENT -.->|"Within one<br/>range length"| AXIS
  AXIS -.-> OUTLOOK
  OUTLOOK -.->|"Idle or unknown"| BLANK
  OUTLOOK -.->|"Core projection"| DRAW
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PAST,EVENT,OUTLOOK decision
  class HISTORY,STOP,BLANK muted
  class AXIS,DRAW outcome
  class PAST,EVENT,OUTLOOK,HISTORY,STOP,BLANK,AXIS,DRAW proposed
```

_An upcoming reset or run-out can extend the shared axis even when an idle or unknown allowance has no forecast._

</div>

So `-r 7d` shows whole weekly periods. `-r 24h`, the view in your screenshot, spends its full width on the day you asked about:

![Overview mock-up over the last 24 hours: gentle slopes, with Grok's overnight burst visible as a cliff](usage_trend_forecast_lanes__final_overview_24h.png)

*Weekly allowances move slowly in a day, so gentle slopes are the truth here. Grok's 26-point burst shows as a cliff.*

### Drilldown charts

The Drilldown gets three charts, one question each.

![Drilldown mock-up for Claude: a large chart of percent left with a forecast, a burn strip, and a bar per reset period](usage_trend_forecast_lanes__final_drilldown.png)

1. **Will it last?** The same chart at about 10 rows, with a % axis and direct labels. A thin line shows the safe pace: from what is left now, down to zero at the reset.
2. **When did I burn it?** Burn per time bucket on the same axis. Leave a blank row above it; the mock-up shows it too close. It is the one chart that needs [Phase 2](#phase-2).
3. **Do I waste it or run out?** One bar per reset period, with the unused share and how it ended. This upgrades the current reset ledger.

## Where the reports disagreed

| Question | Positions | Decision |
| --- | --- | --- |
| Draw % left or % used? | `cld`: left. `cdx`, `grk`, `gem`, and last week's design: used. | **Left.** [See below](#why-percent-left). |
| What is the time axis? | `cdx`, `gem`: the range. `grk`: always the current reset period. `cld`: the range plus an equal future. | **The range, plus a future only when something happens in it.** `grk`'s version would make `-r` mean almost nothing for the chart. |
| Where do the charts go? | `cdx`, `cld`: beside the numbers. `grk`: a one-line track plus one large chart. `gem`: separate full-width panels. | **Beside the numbers.** `gem`'s own mock-up is about 65 lines tall for five providers. |
| Show burn over time in the Overview? | `gem`: yes. `cld`: Drilldown only. `cdx`: defer. | **Drilldown only.** I drew it in the Overview: at 7 days nearly every bar was the shortest one, and it ran into the next chart. |
| Show an even-pace line? | `cld`: all along. `grk`, `gem`: as a diagonal or marker. | **Not in the Overview.** It cut dark notches into the fill. Where the forecast lands already answers the question. |
| Is a new core field a breaking change? | `gem`: no. `cld`: yes. | **Yes.** The Rust types reject unknown fields. Mark it breaking, as the burn-rate commit `15db61c1` did. |

### Why percent left

This reverses a decision made four days ago, so I drew the same data both ways:

![The same Overview drawn as percent used: agy's idle allowance becomes the largest shape and forecasts climb toward the ceiling](usage_trend_forecast_lanes__final_percent_used.png)

- **Everything around the chart already says "left":** `Left`, `low`, `empty in`, `lasts to reset`. In the version above, Codex reads `61% left` beside a chart at 39%.
- **Running out looks like running out.** The shape falls to the floor.
- **The old objections now have fixes.** The earlier design feared that idle plans would look like walls and that 0% would vanish. Darker idle fills fix the first, and red hatching fixes the second.

% used does have one real advantage: the tallest shape is the plan closest to its limit. Both versions work, so this is a matter of taste. It is the one choice worth your own look.

## Making it reliable

- **Give the chart a measured width.** Set explicit column widths and draw to exactly that size. Never guess a width and crop.
- **Show the lowest value in each column's time span,** so a short lockout never disappears. The "now" column uses the live reading.
- **Forecast only what the core projected.** For idle or unknown outlooks, leave the future blank up to the reset. For a range that ended in the past, draw neither a forecast nor a "now" line.
- **Draw a past reset only where the level really recovers.** This already hides agy's false one. If a window resets so often that the lines would crowd, print a count such as `23 resets` instead.
- **Show missing samples as dots.** Leave the time before a window's first sample blank.
- **Keep it readable without color.** Solid, hatched, dotted, and dashed marks already differ. The forecast is the exception: only the "now" line sets it apart.
- **Use fixed darker colors for the forecast and idle fills.** The palette's existing "dim" tint is no darker by itself; it relies on the terminal's dim setting.
- **Stack the label above the chart below 76 columns.**

[The gaps-and-lockouts diagram](#figure-gaps-and-lockouts) shows the proposed checks for a past column: blank before the first sample, dots for a gap, and otherwise the lowest reading, which preserves short lockouts.

<div id="figure-gaps-and-lockouts">

```mermaid
---
title: "How would Trend mark gaps and past lockouts?"
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 235
---
flowchart TD
  START{{"`**Before first sample?**`"}}
  SPACE["`**Blank**<br/>No history yet`"]
  DATA{{"`**Samples in column?**`"}}
  GAP["`**Dots**<br/>Missing readings`"]
  LOW{{"`**Any reading at 0%?**`"}}
  EMPTY["`**Red hatching**<br/>Lockout recorded`"]
  VALUE["`**Solid fill**<br/>Lowest percent left`"]
  START -.->|Yes| SPACE
  START -.->|No| DATA
  DATA -.->|No| GAP
  DATA -.->|Yes| LOW
  LOW -.->|Yes| EMPTY
  LOW -.->|No| VALUE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class START,DATA,LOW decision
  class SPACE,GAP,VALUE muted
  class EMPTY risk
  class START,DATA,LOW,SPACE,GAP,VALUE,EMPTY proposed
```

_Each past column retains even a brief recorded lockout as red hatching, while the “now” column uses the live reading._

</div>

### Tests to add

1. The final printed page, at every width from 56 to 262: each chart is complete and includes "now".
2. Realistic fixtures with 84 to 120 buckets.
3. One case each for: empty, reset, false reset, gap, no reset time, idle, used up, past range, 5-hour window, no history, and no color.
4. Clicking a chart still opens that provider.

## Build plan

No new flag, option, or setting is needed. JSON output does not change in Phase 1.

### Before Phase 1

**First, fix `sase-23c`,** so the numbers beside the new charts are right.

### Phase 1

**`sase` only. This delivers most of the value.**

1. Replace `usage_band_chart` and the width guessing in `src/sase/stats/render/usage_charts.py` with one chart and one shared time axis.
2. Rebuild the table in `usage_overview.py`. Keep the `usage_provider` click data on every chart row.
3. Use the large chart and period bars in `usage_drilldown.py`. Put the chart above the Windows table; today it sits mostly below the fold.
4. Switch `usage_markdown.py` to % left. It also shows only one session window per provider where the terminal shows all of them, so share one selection helper.
5. Fix the Drilldown's `Samples` column, which prints buckets instead of samples.
6. Update the legends in `src/sase/stats/registry.py`, the Statistics help text, `docs/reference/providers/usage.md`, `docs/reference/tui/machines-and-tools.md`, and the three Usage snapshots.

### Phase 2

**`sase-core`, then `sase`.**

1. Add burn per bucket to the usage data. The buckets must add up to the existing `Burned` total. Do not compute this in Python: `cld` tried and got a false 17-point spike.
2. Move the core pin, then add the burn strip to the Drilldown.

### Open questions with defaults

| Question | Default |
| --- | --- |
| % left or % used? | % left. |
| Summary cards below the charts? | Yes. |
| Build Phase 2? | Yes, but only after Phase 1 ships. Phase 1 is complete without it. |
| Rename "Trend"? | No. It still fits. |
| Should warning thresholds color the chart? | No. Red means empty or running out. The numbers keep their colors. |

## Limits

- The mock-ups come from a throwaway prototype. I viewed them as images on a dark background, not in the live TUI.
- I printed the prototype Overview at every width from 76 to 262 for the weekly 7-day view, and at every sixth width for two others. All 251 pages were complete. Narrower layouts are untested.
- Drawing took 5 to 9 ms, against about 10 ms for the current page.
- The burn strip in the Drilldown mock-up is an estimate from bucket peaks, so its exact heights are not reliable.
- With 4.4 days of history, 30- and 90-day views are untested on real data.

## Recommended solution

Fix `sase-23c`, then build [Phase 1](#phase-1): wide % left charts beside the existing numbers, with a forecast to the next reset, one shared time axis, and red hatching for lockouts. Add the burn strip in [Phase 2](#phase-2).

## Sources

- **Question answered:** What is the best way to redesign the "Trend" charts in `sase stats usage` and in Admin Center → Statistics → Usage? Is it a good idea, and what should change about the request? (Bead `sase-23k`, 2026-12-22. Merges four independent reports with new measurements and mock-ups.)
- **Researcher reports, in this folder:** [`cdx`](usage_trend_forecast_lanes__cdx.md) (width measurements, tests), [`cld`](usage_trend_forecast_lanes__cld.md) (the base design), [`grk`](usage_trend_forecast_lanes__grk.md) (reset periods, forecast), [`gem`](usage_trend_forecast_lanes__gem.md) (burn over time, font checks).
- **Earlier design:** `research:202612/usage_stats_view/usage_stats_view.md`, which chose % used.
- **Code read:** `src/sase/stats/render/usage_*.py` in `sase`; `provider_usage/history/{wire,reduce,burn}.rs` in `sase-core`.
- **Project rules:** `decisions:rust-core-required`, `glossary:usage-window`.
