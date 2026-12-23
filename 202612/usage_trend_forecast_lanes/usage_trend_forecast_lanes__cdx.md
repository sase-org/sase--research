# Make every hour visible in SASE Usage

Independent design research for sase-23k · cdx · 22 December 2026

**Build it.** The most urgent defect is that the right side of a trend can disappear while the adjacent numbers still describe the entire range. The most important design improvement is to let the eye follow a rise, then read its size and time without opening another screen. I would give each independent allowance one aligned chart, a few numbers immediately below it, and a separate line for resets and exhaustion. Keep the existing burn verdict beside it. In Drilldown, show what was left of a spike by the last reading in the same bucket.

## What Bryan circled

The [attached screenshot](#evidence-and-scope) shows the CLI Overview for **weekly allowances over the last 24 hours**. Those are two different clocks. The red outline isolates Trend, with room to its right inside the column. Five charts are visible. Agy has 9% left and a “lasts to reset” verdict. Claude has 55% left but an “empty in 2.3d” verdict. Muse has 94% left, yet its chart fills a third of the available height. The first two examples are a good reason to preserve both balance and outlook. The last is a good reason to change the drawing.

The design should answer three questions in order.

1. **Which limit needs attention?** Scan the allowance name, left now, and outlook.
2. **How did it get there?** Compare the same time across rows. Locate a climb, a period at the cap, a reset, or missing observations.
3. **Was the peak still true by the end of that interval?** Read the corresponding last value in the focused view, then inspect the existing evidence if necessary.

The current table makes the reader infer the times. Wide terminals get three solid levels, a mostly empty row and an unlabelled axis. In three rows, `ceil(3 × used / 100)` paints 1% and 33% identically, and 67% looks as full as 100%. The default 75% and 90% guides both land on the top row, where the warning style wins in blank cells. Reset and exhausted share the same red marks, one of which replaces part of the bar. The legend cannot repair this loss of information.

### The missing right edge is reproducible

I ran the checkout's read-only `load_usage_stats` with a common clock near 19:08 EST on Dec 22, then printed `render_usage_stats` to a width-pinned Rich `Console` with Unicode on and colour off. I counted the visible time-axis cells in the rendered provider rows. This was a new local observation with five weekly rows, separate from the screenshot. No provider probes or raw account exports were needed.

| Width in cells | 24h chosen → visible today | 7d chosen → visible today | Proposed 24h / 7d complete buckets |
|---:|---:|---:|---:|
| 56 | 14 → no axis | 14 → no axis | 48 / 42 stacked |
| 80 | 24 → 8 | 28 → 8 | 24 / 28 |
| 100 | 24 → 18 | 42 → 18 | 48 / 42 |
| 120 | 24 → 24 | 42 → 28 | 48 / 42 |
| 160 | 24 → 24 | 42 → 42 | 96 / 84 |
| 260 | 24 → 24 | 42 → 42 | 96 / 84 |

In this 24h report at 80 columns that is **the oldest eight hours with the newest sixteen missing**. As a control I took `tests.stats._usage_render_fixtures.usage_view()`, populated 84/42/28/14 bins with 15% used except for a final exhausted 100%, and printed the entire report. The final tick disappeared at 56, 80 and 100, and survived at 120. The visible count varies with other cell contents. The existing `test_overview_trend_does_not_crop_latest_buckets` checks the pre-layout string against its own budget using four bins, so it cannot catch this.

The cause sits between `_overview_trend_budget` and Rich. Above 99 columns the renderer budgets 45 cells regardless of the space left after names, badges and rates. Rich then negotiates column widths and `overflow="crop"` discards the tail. In a 24-hour query Rust actually supplies **96 × 15m, 48 × 30m, 24 × 1h, or 14 × up to 1h45**. The last group in the coarsest variant is short. The 45-cell budget skips both detailed variants even in Bryan's very wide terminal.

There is also a limit to what higher resolution alone buys. At the finest 24h resolution I counted 24 distinct Claude peaks giving two current heights and six with the proposed 24-step drawing. Agy's 21 distinct peaks yielded one and two heights respectively. Muse's two values still shared one height. Hence the numerical labels. Across seven days, one weekly window had **17 exhausted buckets but one cap hit**. A session window had multiple resets in six buckets even on the finest grid. Counting red columns as incidents would badly mislead.

## The proposed reading experience

### Overview

Illustrative 80-cell body, with synthetic readings. The provider and allowance share a column, as do the two balances. The times are **bucket starts**. The end of the range is explicit in the heading. The three numbers under each chart give the peaks at the marked columns. Read straight down to compare windows.

```text
Weekly allowances   Dec 21 19:00 – Dec 22 19:00 EST
Trend   Peak used 0–100%   1h per bar   Times mark bucket starts

Provider / Window          Left         19:00     07:00    18:00  Burn rate
▸ agy [disabled]           Now      9%  ▅▅▅▆▆▆▆▆▆▆▆▆▆▆▆▆▆▆▆▆▆▆▆▆  lasts to reset
  Gemini weekly            Low      8%  ████████████████████████  1h      0%/day
  3% burned                at    15:10  ████████████████████████  6h     ~4%/day
                                        ┬───────────┬──────────┬  24h     3%/day
                                        89%        90%       91%
  claude                   Now     58%       ▁ ▂▃▃▄▅▅▆▇██         lasts to reset
  Weekly all               Low      0%  ▇▇▇███ ██████████   ▂▂▂▂  1h      0%/day
  82% burned               at    10:12  ██████·██████████▄▅▇████  6h    100%/day
                                        ┬───────────┬──!*──────┬  24h    82%/day
                                        61%        88%       42%

· no samples   ! exhausted   R reset detected   * both in one bucket
```

Agy's apparently flat top has moved from 89 to 91 at the labelled times. The 8% low at 15:10 still identifies a higher peak between labels. Claude hit the cap, reset and recovered. The 42% at the right is a historical peak for the final hour. `Now` comes from the separate snapshot and can differ. Keep the known future reset time or countdown under the balance where it fits, clearly labelled `Due` and separate from detected history.

Use the provider palette on the name and top of each bar, quieter fill below, and a thin neutral baseline. Keep white space between text groups. Remove the box around every column and both floating dashes through blank data. Use warning/critical emphasis on the peak tip and lowest balance with the configured thresholds. Pair that emphasis with the actual numbers and a short `warn` or `critical` label on the low where relevant. A reset alone is neutral. Red `!` means exhaustion evidence. A future burn risk stays in the outlook column. The monochrome example omits status decoration, KPI summaries and the other providers for space.

### Drilldown

Make the chart the first substantial object after a short identity, balance and outlook line. The committed 120×40 Admin Center screenshot shows only the top of today's chart after a tall header and Windows table. Put the full rate detail, selectable Windows table, reset ledger and Local Activity below the chart. Keep the active window name and its position, e.g. `5h session   2/3`, above the plot so switching windows is intelligible even if the table is below the fold.

```text
5h session   2/3                     79% left
Dec 22   12:00–14:00 EST   5m per bar
Used   12:00     13:00    13:55
100%           ▂▆▇▇█
          ▂▄▄  █████
       ▇▇████  █████
       ██████  █████
 50%   ██████  █████
       ██████  █████
       ██████  █████    ▁▄▄▅▅▅▅
  0%   ██████··█████▃▄▅▆███████
       ┬───────────*──────────┬
Peak   73%       100%       21%
Last   73%        4%        21%

13:00–13:05   Peak 100%   Last 4%   1 reset
              Exhaustion observed
```

This second example uses a different synthetic range. The chart covers the last two hours of observations for a five-hour allowance. In one five-minute bucket the allowance reached 100% and the last reading was 4%. A line through successive peaks hides the recovery. Plotting only the last reading hides the cap. The extra **Last** row solves both problems at the labelled buckets. For an unlabelled incident, print a corresponding interval detail as in the example. Prioritize the bucket containing the in-range low and the latest bucket with reset/exhaustion evidence, deduplicate, and cap at two evidence groups before the existing ledger. Include min/peak/last used, sample count and reset count as space permits. Draw these from `min_used_percent`, `peak_used_percent`, `last_used_percent`, `sample_count` and `reset_count` on that exact bin. Avoid implying the order of the min and max.

I would ship this before adding a chart cursor. A later keyboard and mouse inspector could reveal the same readout for arbitrary buckets if people use Drilldown to investigate specific times. The static CLI must already answer the common questions.

## Rendering and data contract

**One grid per comparison.** Choose the finest common Rust variant whose actual length fits, trying `120`, `60`, `30` and `15`. The names are budgets. Check actual edges and lengths, skip empty data, and keep the same x origin, scale and variant across comparable rows. Rows without history get an explicit text state in the chart area. If a legacy fixture has only `bins`, use them when they fit. If no complete grid fits, reflow or print the range and numerical summary. Never silently slice, interpolate, shift the visible time range to the first reading, or duplicate observations to fill a huge terminal.

**Measure after layout.** Give a shared Rich renderable control of the whole provider block. Use the lesser of the actual `ConsoleOptions.max_width` and available body/context width. Measure in terminal cells including emoji, cursor, separators and the widest rendered `burn_cell` line. Reserve 19 cells minimum for the identity, 11 for balances and three two-cell gutters. With a 14-cell burn column the fixed cost is 50. For an 80-cell body the other 30 can show all 24 hourly bars, with six more for labels. Cap the identity near 46, wrap long names, preserve scope and status, and put surplus beyond the group or use it for dates. Use explicit widths in `Table.grid`. Give low-secondary notices their own wrapped continuation outside chart geometry. Rich documents the [measurement protocol](https://rich.readthedocs.io/en/latest/protocol.html) and [renderable width limit](https://rich.readthedocs.io/en/latest/reference/console.html#rich.console.ConsoleOptions.max_width).

If side by side cannot show at least `min(24, canonical_count)` complete columns, stack the name, balance and verdict above a full-width plot with two cells of indentation, and wrap the rates below. Wrap long rate lists at period boundaries. The switch can trade some resolution for more providers on screen as width grows. Keep the step label visible. Compact the four KPI boxes into short lines on narrow bodies. In the 90×30 cold-start golden they currently consume almost the entire viewport before any provider appears.

**Quantize only the drawing.** Use the existing `▁▂▃▄▅▆▇█` ramp for the partial top cell, full cells below. With `L = rows × 8`, map positive readings below 100 to `clamp(floor(used × L / 100 + 0.5), 1, L−1)`. Only readings at or above 100 reach the full height. Keep 3 rows in Overview and up to 8 in Drilldown. At short TUI heights, use 5 or 6 detail rows to keep the axis in view. Preserve overage in text. Use the unrounded values for threshold styling. Respect the Rust remaining formatter for `<1%`, `0%` and `100%`. A used label just under 100 must also avoid a false 100. Use more precision or `<100%`. No auto-scaling by provider. A tiny variation near empty must never resemble a full charge.

| Evidence in the selected bucket | Presentation |
|---|---|
| Observed zero | A short baseline `_` and `0%` at a labelled position |
| `pre_history` with no samples | Quiet `/` pattern along the floor, explained as “before retained history” |
| Empty within history | `·` on the floor, `.` in ASCII. Leave the rest blank |
| Samples present | Peak height plus the labelled values. A single reading is valid. Avoid claiming full interval coverage |
| `reset_count` positive | `R` for one, `2`–`9` for multiples, `+` for more. Show exact count in detail |
| `exhausted` true | `!` for an exhausted or rejected reading, `*` if a reset also occurred in the bucket. Event glyphs take precedence over tick marks |
| No historical samples at all | `Live only`, `No samples in range`, or `Recording off` when supported by settings. Keep live balance where available. Suppress empty axes and zero-burn claims |

Use a sparse key showing the symbols in use. In ASCII use a separate positive ramp without the missing or zero symbols, e.g. `:-=%#`, and `-`/`|` for the axis. Keep the same event letters and numerical readouts. A reset multiplicity `+` belongs only on the event line. A disabled route can still have usage. A stale or expired snapshot gets an explicit age or `reset passed` tag using `current.freshness` and `reset_passed`. Never append `current` to the final bucket, including when `snapshot_tail_newer` is true. A past range gets its actual end date and historical rates, with any live balance plainly separated. Use `burn.outlook` only when provided.

**Label real intervals.** Read `window.bin_variants[key].bins`, preserving the existing list-form adapter. Use the selected variant's `step_seconds` and each bucket's `[start_ts, end_ts)`. Include the effective range and configured timezone. Prefer first and last bucket starts, then a few evenly spaced interior starts. Use real dates for multi-day ranges, include hours if dates repeat, and disambiguate repeated wall times at DST transitions with offsets or fewer ticks. Keep labels horizontal. Drop interior labels that collide, align edge labels inward, and anchor numerical readouts at the same indices. Name a shortened final interval, for example “up to 6h per bar”. Ignore subsecond clock clamping for that label. For `all` use the effective start. Repeat the time key after a screenful of long lists or per stacked plot.

**Tell the truth about resolution.** `sampled_bins / total_bins` describes buckets containing evidence at that resolution. `sample_count` counts observations. Fix the Drilldown “Samples” cell currently preferring `sampled_bins`. Coarsening can hide short gaps. Hourly rollups attach evidence to the hour start and older range edges can have only partial overlap. Use approximate times or hour intervals for older data. `coverage.raw_cutoff_ts` describes retention policy. It cannot identify the source of an individual bucket. Where precision is uncertain, give the containing interval. A detected reset belongs to the bucket of evidence and may be inferred. Its timestamp may differ from the actual refill. Count cap hits from `range_stats.cap_hit_count`, never by counting `!` marks.

## Product choices and changes to the brief

- **Keep the scope on Usage.** Apply the same chart to CLI Rich and Statistics → Usage, including the focused window. Other Statistics views measure different things. Keep the weekly default, session/all lenses, provider and window filters, and independent scopes. A weekly limit and a session limit can overlap. Adding or averaging their percentages would invent a capacity that nobody reports.
- **Add one companion line and a numerical readout.** The event line answers “what happened?” without obscuring height. A second full percentage plot would usually repeat the first. Aligned values handle changes smaller than a glyph. A pressure heatmap loses the direction of small rises, and a multi-provider overlay is hard to read after resets. A per-window zoomed scale would exaggerate small movements in the Overview. This choice follows the UK Analysis Function's [guidance on comparable charts and axes](https://analysisfunction.civilservice.gov.uk/policy-store/charts-a-checklist/). Grafana's [gap controls](https://grafana.com/docs/grafana/latest/visualizations/panels-visualizations/visualizations/time-series/#connect-null-values) illustrate the interpolation decision. Here we lack evidence during gaps, so leave them open. The [W3C use-of-colour guidance](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) supports retaining symbols and text when the colours disappear.
- **Keep forecasts in the outlook.** A burn-by-time chart could eventually answer “when was the burst?” A difference between adjacent peaks cannot do it. Core tracks a running peak, corrections, refills and prior samples separately, with special handling for older rollups. A future histogram would need core-owned per-bin burn with rules for gaps and mixed cycles, reconciliation to range totals and a clearly labelled estimate where timing is unknown. Defer that cost unless the focused view proves insufficient.
- **Tighten nearby copy.** Mark the summary as covering all filtered windows. The screenshot's eleven resets can belong to windows omitted by the weekly lens. Rename “Fastest Burn” to “Most burned” in presentation because it ranks total `burned_pp`. Describe 90 days as raw retention policy, since recording can have started just days ago. Label any fallback window with its actual scope. Preserve existing routing markers, secondary low warnings and all rates.
- **Extend the fix to Markdown.** Keep the numeric table and fenced output. Use the same window selection, interval key, small chart and event semantics in plain text. Rich currently shows all matching session windows while Markdown slices to one. Use a shared presentation helper. Leave raw JSON, CLI options, collection, retention and config unchanged.

## Implementation boundaries

| Location | Change |
|---|---|
| `src/sase/stats/render/usage_charts.py` | Share the variant selection, time indices, glyphs, event line, value formatting and ASCII path. Separate pure geometry from styling. Avoid copying every bin dictionary on each candidate check |
| `usage_overview.py` in the same directory | Replace the width tiers and six-column auto-sized table with the measured grid and stacked form. Keep `usage_provider` metadata throughout the rows, including chart cells and notices |
| `usage_drilldown.py`, `usage_burn.py` | Bring the chart up, keep the named window, compact header, evidence, rates, outlook, ledger and correlation. Reuse verdict and rate wording. Retain `usage_window` metadata on selectable window rows |
| `usage_markdown.py`, `src/sase/stats/registry.py`, `_statistics_help_modal_methodology.py` | Share row selection, synchronize legend and methodology, and update the Usage sections in provider and Admin Center documentation |
| `src/sase/ace/tui/modals/statistics_pane_usage.py` and adjacent actions, workers and layout | Keep `render_usage_stats` and the mounted body width, scrollbar compensation and post-layout repaint. Ensure selection remains visible when a row grows or moves. No I/O on paint |

Preserve `g`, `j/k`, arrows, Enter/provider click, window click, Backspace with selection and scroll restoration, range controls and refresh. Keep the current provider default of lowest in-range balance with headline tie-break. A later explicit click on a specific trend could target that window directly, with an equivalent keyboard path. Avoid surprising changes to provider-level selection in this pass. Respect the existing worker and result identity checks, with no new database loads on group, focus or resize. A separate Textual [Sparkline widget](https://textual.textualize.io/widgets/sparkline/#different-summary-functions) can summarize buckets, but the Rust bins already encode what to show and the CLI needs identical geometry.

Under `decisions:rust-core-required` these changes can remain in shared Rich presentation because core already supplies all the measures. Keep history reduction, reset classification and forecast math in `sase-core`. If the team later needs a new measure or exact provenance, coordinate the Rust wire, binding tests, Python adapter and `sase-core-revision.txt` pin before depending on it.

## What I tested and what to verify before shipping

I exercised an in-memory Rich grid prototype, with one long window name, emoji, a disabled marker, the fixture burn cell with a pinned 2026-01-01 UTC clock, and distinctive first and last events. I tried every integer width from 48 through 260 for the 24h, 7d and 30d grids, **639 renders**. The complete event line, latest 100%, verdict and first and last rates survived, with no line wider than the console. The proposed counts above are from this geometry experiment. It did not integrate the complete page, Textual selection, live resizing, styles or screen readers. No application code was changed.

1. **Protect the time range.** Expand `tests/stats/test_render_usage.py` with realistic variant lengths, partial final groups, first and last sentinels, long names, wide badges, cold start, no observations, and mismatched or missing variants. Assert final console output and timestamp alignment at 56, 76, 80, 100, 108, 120, 160 and 260, including one cell on either side of reflow. Exercise the real 24h and default 7d shapes.
2. **Protect meaning.** Distinguish pre-history, missing, observed zero, sub-percent, 99.5%, 100%, overage and rejection below 100%. Include isolated resets, sustained exhaustion, a reset plus exhaustion, multiple resets, a high peak with a low last reading, custom thresholds, fallback scopes, past-only and mixed rollup ranges, DST and a snapshot newer than history. Compare Rich, Markdown, ASCII and no-colour outputs. Keep the Fira Code checks against Braille and unsupported glyphs.
3. **Protect navigation.** Extend `tests/ace/tui/test_statistics_usage.py` to click chart cells and test repeated resizing and refresh while focused, scroll visibility, group switching and return to cached Overview. Verify no added loads. Inspect the existing overview, drilldown and cold-start PNGs plus a populated narrow case with pinned clock, zone and host. Follow the project's targeted visual checks and `decisions:check-full-is-explicit`.
4. **Test comprehension.** Give a reader the two mockups without coaching. Ask which limit is tightest, whether the 13:00 interval finished exhausted, which interval has no data and when the graph ends. Repeat without colour. A wrong answer about a cap, gap or final bucket blocks release even if every snapshot matches.

## Evidence and scope

I inspected `attachment:sase-23k/image-1.png` and the checked-in `tests/ace/tui/visual/snapshots/png/config_center_statistics_usage_{overview_120x40,drilldown_120x40,cold_start_narrow_90x30}.png` files. Source review used SASE `4bd59363ff`, including `stats/usage/{loader,view}.py`, `stats/render/{compose,usage_*}.py` under `src/sase`, `docs/reference/providers/usage.md` and `docs/reference/tui/machines-and-tools.md`. In `sase-core` I checked `crates/sase_core/src/provider_usage/history/{wire,reduce,query,burn,compaction}.rs` at `c93dba56`. That history directory was unchanged from SASE's CI pin `15db61c1`. The chart contract follows `glossary:usage-window`. The measurements are one machine's offline observations and controlled rendering exercises. The examples illustrate the proposal and do not reconstruct private time series.

## Recommended solution

Ship the **full-range, aligned peak charts with timestamped values and an independent reset/exhaustion line** in the shared Usage renderer. Start with the final-output regression for the lost right edge. Then give Drilldown its paired Peak and Last readings, move the chart into view and carry the same meanings into Markdown. This makes Bryan's 24-hour comparison legible, preserves evidence of short-lived caps, and uses data SASE already has. Leave new collection, forecasts, custom chart modes and a second full graph out of the first release.
