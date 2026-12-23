# Usage-window charts: draw the cycle, not the range

Research for bead `sase-23k` (Bob task `sase.md#^trend-charts`). Question: what should replace the Trend column in `sase stats usage` and in Admin Center → Statistics → Usage, and is "make the charts more useful" the right job?

Recommendation, in one line: keep the Usage dashboard, delete the in-cell range chart, and draw each window's **current reset cycle** — a one-row cycle track in the table, plus one full-width hero of the selected window with the statistics range as a bright slice on top of the cycle.

Observed against live allowance history on athena at 2026-12-23 00:10 UTC (`sase stats usage -j`). History on this machine started about four and a half days earlier (around 2026-12-18). Retention is the configured 90 days. The series below are from that store, not from fixtures.

## Verdict on the request

Yes. Build it. The request is aimed at the one weak part of a view that is otherwise already the right product.

Left, Low, the four KPI cards, and the burn-rate column answer "how much is left" and "does the recent rate empty the window before reset." They should stay. The Trend column does not answer a further question. On the view in the task screenshot (`sase stats usage -r 24h`, weekly windows, Trend circled) it is a short stack of solid blocks. That is not a taste problem. The renderer cannot show the shape those numbers came from.

I would not take the alternative of deleting the column and trusting the burn text. The burn line compresses a projection into `lasts to reset` or `empty in 2.3d`. Tonight Grok's weekly window is classified `lasts` while the same payload projects **99.98% used at the reset**. The word is true and still hides a photo finish. A cycle chart shows the arrival. That is the chart worth adding.

I would also not add a gallery of charts. Two drawings on the overview, both of the cycle, are enough. A third strip of completed cycles earns a place only once a second cycle exists to compare. A calendar heatmap does not, yet.

## What is on screen today

`sase stats usage` (rich) and Admin Center Statistics → Usage are the same picture. `StatisticsUsageRenderingMixin._usage_renderable` calls `render_usage_stats`, which calls `render_usage_overview` or `render_usage_drilldown`. Markdown and JSON come from the same `UsageStatsView`. One chart implementation covers the CLI, the Statistics tab, and drilldown. The task's note about the Statistics tab is already the right scope, and it does not need a second design.

Out of scope: Launch Control → Providers · Usage (the `u` modal) and the header usage-window chips. They show the live cache, not allowance history, and they do not use these charts.

The Trend cell is `usage_band_chart` in `src/sase/stats/render/usage_charts.py`:

- Three text rows, so a value becomes one of four heights: empty, or `ceil(percent / 100 × 3)` which is 1 row up to 33%, 2 rows from 34% to 66%, and 3 rows from 67% to 100%.
- The series is `peak_used_percent` of each pre-binned bucket. `last_used_percent` and `min_used_percent` are on the same bucket and ignored.
- Width is capped by `_overview_trend_budget`: 45, 30, or 15 columns. The hero in drilldown is the same function at 8 rows.
- Missing buckets are a dim `·`. Buckets marked `pre_history` use that same glyph.
- Reset and cap hits replace the bottom glyph with a red tick.
- Provider color comes from `provider_bar_style`. Critical uses `#FF5F5F`. The module is deliberately Fira Code-safe and already standardizes on `▁▂▃▄▅▆▇█`, the same ramp as the runner occupancy plot and the telemetry bars.

The statistics range is shared with every other Statistics view. The TUI default is 7d (`DEFAULT_PRESET`). The screenshot is an explicit 24h range. Both have to look right. Changing the shared default to "something longer" would punish every other tab to rescue one column. Do not do that.

## Why those bricks are flat

Rust pre-bins each window into variants named 15, 30, 60, and 120. The names are target bucket counts, not minutes. The overview then picks the finest variant that fits in 45 columns.

Last 24 hours, weekly windows, variant 30 (the one the overview actually picks: 24 buckets of 60 minutes; the 60-variant is 48 buckets and does not fit):

| Window | Peak spread across the day | Heights the 3-row chart can draw |
| --- | --- | --- |
| agy `gemini-weekly` | 3.3 points, sitting near 91% | every bucket is height 3 |
| claude `weekly` | 22 points, about 30% → 46% | height 1, then height 2 |
| grok `included_weekly` | 27 points, about 25% → 52% | height 1, then height 2 |

Agy's chart is a solid rectangle. Claude and Grok, the two windows that actually moved, become a single step of one block. Muse's weekly window near 6% is the same one-block line as any window up to 33%. A 0–100 axis with three steps cannot show a day inside a weekly allowance, and zooming the axis to the day's min and max would turn Agy's 3-point wiggle, and the whole-percent noise these probes report, into a fake cliff.

The 24-bucket strip is also left-aligned in a column the table stretches. On a wide terminal the chart is a stub floating in an empty cell. That is the shape circled in the screenshot.

The default 7d view is a different failure. Variant 60 fits in the 45-column budget (42 buckets of 4 hours). About a third of those buckets are `pre_history`, because recording started mid-week. They render as the same dots as a missed sample, so the chart reads as a flaky collector followed by a short colored tail. Claude's week does contain a real sawtooth (capped, then reset, then a climb to 46%), and three rows can show "it was full, then it wasn't." That is the best the current chart ever looks, and it is still the wrong object: the x-axis is the statistics range, so a 24h zoom throws the sawtooth away.

Session windows are worse at the default range. Agy `gemini-5h` has on the order of twenty resets in this short history. A 4-hour bucket is almost the whole 5-hour window, so `peak_used_percent` is "how high did some session in this bucket get," and the reset inside the bucket is a tick on that column. There is no intra-session shape in those bins.

The wire is richer than the chart. Each bucket already carries `last_used_percent`, `min_used_percent`, `peak_used_percent`, `sample_count`, `reset_count`, `exhausted`, and `pre_history`. Each window already carries cycle records (`cycle_start_ts`, `expected_reset_ts`, `start_used_percent`, `end_used_percent`, `peak_used_percent`, `sample_count`, `reset_kind`) and a burn outlook (`state`, `projected_used_at_reset`, `projected_exhaustion_ts`, `reset_ts`, `sustainable_percent_per_day`). A 24h query still returns the **current** cycle even when it started days earlier. It does **not** return the previous cycle, and it does not return points outside the range. Claude's completed cycle (it hit 100%, then reset) is on a 30d query and absent from a 24h query.

## The question the chart should answer

For one usage window, independently of every other window:

1. Where is this cycle — how much is used, how far is the clock, and does the recent rate arrive under the cap, kiss the cap, or empty early?
2. Is the selected range a quiet slice of a climb, or is it the whole story?
3. Once a prior cycle exists, was that one like this one?

Usage windows are refill cycles. Within a cycle the honest series is "percent used since the last reset," ending at the next reset. Percents from two windows are never added, averaged, or stacked. A 5-hour window and a weekly window do not share an x-axis. The glossary definition (`glossary:usage-window`) is the constraint: overlapping windows stay independent, and "time left until reset" is a different clock from "how long the window is."

Plot **percent used, rising**, on a fixed 0–100 axis. A refill is a sawtooth; the drop at reset is the event the eye should catch. Color carries the danger (provider hue under the line, amber above a linear budget, the existing critical red at the cap). Do not invert the series to "percent left" just because the Left column speaks that language. A downward sawtooth fights the reset, and the Left column already says the remainder.

Do not make the selected statistics range the x-axis of the row chart. The range stays in charge of Low, burn-over-the-range, reset counts, the ledger, and a bright brush on the hero. The row answers a range-independent question: "this cycle."

## Requirement adjustments

These are changes to the task as written. Each one is load-bearing.

1. **Rename the column.** "Trend" promises the selected range. Call the weekly column **Cycle**. Call the session column **Sessions** until a real intra-session line exists; the interim glyph is one peak per recent session, and the header must not say otherwise.
2. **The row chart is the current cycle, even when `-r 24h` or the Statistics range is 24h.** The range brushes the hero. It does not choose the row's x-axis. Say so in the legend, in one clause, so the range chip does not look broken.
3. **Draw `last_used_percent`, not the peak.** Peak is a high-water mark. A bucket that contains a reset stays visually high and the drop lands in the next bucket. The hero may show a faint min-to-peak band behind the line so a reset bucket is a range, not a lie. The row sparkline uses the last value only.
4. **Pre-history is not a gap.** A dim `┊` on the baseline means "recording had not started." A dim `·` means "recording was on, and this slot has no sample." Grok's current weekly cycle started about 21 hours before history did. Treating that prefix as missing samples, or as 0% used, both lie. Do not coerce an empty slot to zero.
5. **Session shape needs points the range bins do not have.** At 7d the buckets are hours long. Ship the session row as a peak-per-cycle strip from `cycles[].peak_used_percent` immediately. Ship an intra-session line only together with the cycle series below. Do not resample 4-hour peaks and call it a 5-hour slope.
6. **Add a range-independent `cycle_plot` on each window in the Rust usage-stats query** (`provider_usage_stats_query`). The Python renderer should not open the sqlite history itself, and a second query is a bridge at most. See "Where the data has to come from."
7. **No calendar heatmap in this change.** Four days of history would be four cells. Revisit after a few retained weeks. The task allows several charts; it does not require a chart that the store cannot yet fill.
8. **One caption tweak beside the burn line, not a new outlook state.** When `state` is `lasts` and `projected_used_at_reset` is at or above the critical threshold (the same 90% the chart already uses), the hero caption says "full at reset" rather than repeating "lasts to reset." Optionally use that phrase as the burn cell's first line in the same case. Leave the outlook enum alone.
9. **Do not zoom the y-axis, do not stack providers, do not drop the burn column, do not change the shared 7d default.**

## Alternatives I would not build

**Taller band in the cell.** Eight rows would make every provider a screen of its own and would still draw Agy's day as a flat top on a 0–100 axis. The cell is the wrong place for a multi-row plot. The current 3-row compromise is why the column failed.

**Sparkline of the selected range, 8 levels, same x-axis.** Better quantization (12.5 points per level) and it matches `usage_sparkline`, which markdown already uses. It still goes flat on a 24h weekly zoom, and it still turns pre-history into a long run of dots. This is the smallest edit and the wrong one.

**Y-axis zoomed to the data.** Rejected above. Whole-percent probes make a zoomed day look like an emergency.

**Remaining-capacity area, draining down.** Matches the word "left" and reads as a tank. It makes the reset a jump upward, which is harder to learn than a sawtooth, and it duplicates the Left number. Keep the tank reading in the Left column and in color.

**One stacked or overlaid chart of every provider.** A shared percent is not a shared quantity. Small multiples, one track per window, aligned so slopes compare. Alignment is the reason the row track has a fixed width instead of filling the column.

**GitHub-style daily heatmap.** Right chart at 90 days, empty gesture at 4 days. Deferred on purpose.

**Drop Trend, keep burn.** Honest about today's pixels, and it throws away the photo-finish case the burn word erases. The cycle chart is the missing sentence, not a decoration on top of a finished dashboard.

## Recommended design

Two charts on the overview. The drilldown reuses the second, taller, and keeps the ledger.

### 1. Cycle track, in the table

Fixed width, one text row, 21 slots, same width on every row so the eye can compare. Weekly group and All-windows rows whose period is weekly:

```
Provider   Window            Left now    Cycle                        Low     Burn rate
agy        Gemini weekly     9% left     ▁▂▃▄▅▆▇███┊┊┊┊┊┊  d6        8%      lasts to reset
claude     Claude weekly     54% left    ▁▂▄▆█░░░░░░░░░░░  d3        0%      empty in 2.3d
grok       Grok weekly       48% left    ▏▁▂▃▅▆▇█▓▓▓▓▓▓▓▓  d5        48%     lasts to reset
muse       Muse weekly       94% left    ▁▂················  d2        75%     idle 8h
```

Reading the glyphs, all of which this repo already uses or can approximate with the existing ramp:

- `▁▂▃▄▅▆▇█` is percent used from the last reset up to now, in the provider's bar color.
- Slots above a straight line from 0 at the reset to 100% at the next reset take the amber used for "faster than sustainable." Slots at or above the window's critical percent take the existing bold `#FF5F5F`. Level and pace both survive in one row: Agy can be red because it is near the cap and still have a quiet tail because the outlook is idle.
- `░` or the lower blocks `▓` after now are the projection from the current last value to `projected_used_at_reset` at `reset_ts`, colored the way the burn cell already colors a rate (green lasts, amber up to 1.5× sustainable, red empties first). The projection is not a measured sample. If the outlook is missing, the future is blank.
- `┊` is the part of this cycle from before history started. It is not a zero and not a hole in the middle.
- `·` is an internal gap.
- `d6` is the clock position, day of the cycle, dim, after the track. Session rows say `2h/5h` instead.

The track does not grow with the terminal. The hero does.

Session group, until intra-session points exist: 12 slots, each one completed-or-active cycle, height = that cycle's `peak_used_percent`, oldest at the left, red if `first_exhausted_ts` is set. Header **Sessions**. A row of mostly `▁` with a few `▂` is a true picture of Agy's 5-hour window this week (peaks of a few percent, many zeros). Do not draw a fake slope through them.

### 2. Hero, under the table

One panel. In Admin Center it follows the provider `j` / `k` already select. In `sase stats usage` with no cursor, it follows Tightest Now, and the title says so. A single `-p` is already drilldown; repeated `-p` is a filtered overview and uses the same rule.

Six text rows at width ≥ 100, four rows from 60 to 99, hidden below 60 (the track remains). Build it the way the runner plot and `sase.telemetry.render.bars` already build columns: each column is one time slot, stacked from `▁▂▃▄▅▆▇█`, so six rows are 48 levels, about two percentage points. That is enough to show Grok's 27-point day as a slope and Agy's 3-point day as a flat top. Stay on that ramp. Do not switch this view to braille; the chart module is Fira Code-safe on purpose, and braille is the glyph most likely to break the alignment.

X-axis is the current cycle, from `cycle_start_ts` to `expected_reset_ts`, labeled with the reset and a few day or hour ticks. Y-axis gutter is `0 / 25 / 50 / 75 / 100`. Put the warn and critical thresholds on those gutter labels (amber, red) rather than as rules across the plot. A rule through the series is how the current band chart draws thresholds, and they disappear into the blocks.

Layers, back to front:

1. Dim provider color for the parts of the cycle **outside** the selected range. Full provider color for the buckets inside the range. On the screenshot's 24h view, tonight is the bright slice and the rest of the week is still there, quieter. This is the entire fix for "Last 24 hours looks like a brick."
2. A dim dashed diagonal, the sustainable line, from the cycle start to 100% at the expected reset.
3. The series: `last_used_percent`. Where a slot has a min and a peak that differ by more than a couple of points, draw the extra span in the dim hue so a reset bucket reads as a range.
4. A now rule in the current column.
5. The projection, dotted, in the outlook color, from now to the reset. If exhaustion is before the reset, the dots hit the top and the remaining columns stay on that cap in red.
6. When the payload includes a prior cycle, one ghost line in the dimmest hue, on the same "time since reset" axis, partial if that cycle was partial. Corner text `1 prior`, not "typical week." Do not average a baseline until four completed cycles exist. That average is a later change.

Caption, one generated line, under the frame:

```
Claude weekly · 46% used · day 3 of 7 · bright slice is the last 24h
· empties in 2.3d at 53%/day · sustainable 14%/day
```

Grok's caption, from tonight's 24h payload (`projected_used_at_reset` 99.98, state `lasts`):

```
Grok included weekly · 52% used · day 5 of 7 · full at reset
· 27%/day against a sustainable 27%/day
```

That second caption is the picture the burn cell currently flattens to "lasts to reset."

Pre-history stays a hatched baseline gutter, labeled `history starts` once, not a line at 0%.

### 3. Completed-cycle strip, only when it adds a fact

A single row of one glyph per completed cycle (peak, red on a cap hit), under the hero, only when at least two completed cycles are in the payload. Tonight most weekly windows have one completed cycle, and that cycle is partial because recording started mid-cycle. Hide the strip. Do not render an empty frame. Session mode can show this strip sooner, because those windows already have many cycles; it is the same component as the session column, so do not draw it twice. The session **hero** is the current session once `cycle_plot` has points; the column is the strip.

### Drilldown

Replace the 8-row `usage_band_chart` panel with this hero at the drilldown's current full width (`ctx.width - 6`) and 8 rows. Keep the windows table, the Reset Cycles & Low Incidents ledger, and Local Activity. Drilldown is the forensic page; it should not be a bigger copy of a chart the overview already shows poorly. Backspace still returns to the overview, and the overview hero is the same component, so the picture does not jump.

### Markdown and JSON

Markdown gets the cycle track in place of today's range sparkline, plus the caption as a sentence. It does not get a fake band chart. JSON grows `cycle_plot` and otherwise stays. The legend strings in `USAGE_REPORT_LEGENDS` and the Statistics Usage paragraph in `docs/reference/tui/machines-and-tools.md` should describe the cycle, the brush, and the two gap glyphs. `docs/reference/providers/usage.md` already documents peak-%-used charts; that sentence has to change with the renderer.

### Responsive and empty states

- Width under 60: track plus the existing KPI cards and burn column. No hero.
- No samples and no live value: the current "no allowance observations" line. No empty frame.
- Live value, cycle not started in the payload: the track is a single end cap at the current percent and the caption says the cycle bounds are unknown. Do not invent a reset.
- Idle at 0% for the whole cycle (Agy's unused `3p-weekly` is this, all week): a quiet baseline, caption "no usage this cycle." Keep the row.
- Disabled providers stay in the table, chart and all, as they do now.

### Color

Use `provider_bar_style` for the series, `provider_text_palette.dim_style` for the out-of-range slice and the prior ghost, the burn cell's green / amber / red for the projection, and `#FF5F5F` for critical. No new palette. The overview already has a selected-row wash (`on #253044`); the hero's title carries the provider name in `provider_name_style`, and the selected row keeps that wash.

## Where the data has to come from

The presentation can live entirely in `src/sase/stats/render/usage_charts.py` and the overview, drilldown, and markdown callers. The series cannot, not if 24h is supposed to work.

A 24h query's buckets cover 24 hours. The current cycle started days earlier, and the previous cycle is omitted. Resampling those buckets in Python cannot draw the week the user is looking at. Widening the statistics query itself would also widen Low, burn, and reset counts, which must stay range-scoped.

Preferred shape, attached to each window by `provider_usage_stats_query`, independent of `start_ts` / `end_ts`:

```text
cycle_plot:
  origin_ts
  reset_ts
  history_started_ts
  points: up to 64, current cycle, including slots before the selected range
    offset_seconds
    last_used_percent | null
    min_used_percent | null
    peak_used_percent | null
    sample_count
    pre_history
  projection:
    state
    used_at_reset | null
    exhaustion_ts | null
  prior: the same point list for the previous cycle, or null
```

Null percents wherever `sample_count` is 0. Never a filled zero. Cap 64 points; the renderer resamples to 21 or to the hero width. The reducer already walks samples to compute cycle peak and `sample_count`, so this is another emit from that walk, not a new store.

That field is shared backend behavior: CLI JSON, markdown, and the TUI all need the same points. It belongs in `sase-core`, and the sase pin in `sase-core-revision.txt` moves with the binding. A Python-only second call of the existing query, from the earliest current `cycle_start_ts` through now, may fill `cycle_plot` in the view model as a bridge. It will still miss the prior cycle on a short range, and two reads can disagree if a probe lands between them. Do not leave the bridge in place as the design. Do not have the renderer open `provider_usage_history.sqlite`.

Session intra-cycle points are the same field with `origin_ts` at the session reset. The peak strip does not need it and can ship first.

## What I would leave alone

- KPI cards, Left, Low, burn periods, the `~` rough marker, idle / used-up / empty / lasts classification, except the optional "full at reset" phrase.
- `g` cycling Weekly / Session / All. All-windows still draws each row on its own cycle. It does not overlay a 5-hour window on a weekly axis.
- Secondary-window chips when a hidden weekly window is under 20% left.
- The ledger's jitter rules and Local Activity as correlation, not billing.
- Header chips and the Providers · Usage modal.
- The shared Statistics range default.

## How to know it worked

On this machine, `sase stats usage -r 24h -g weekly` should show:

- Agy's Gemini weekly track as a high, nearly flat top with a quiet projection, not a solid brick, and a hero whose bright slice is only the last day of a climb.
- Claude weekly as a mid-cycle climb whose projection hits the cap before the reset, with the caption naming the empty time.
- Grok weekly as a climb whose projection arrives at the cap essentially on the reset, caption "full at reset," including a pre-history mark at the start of the cycle.
- Muse weekly as a low, short track. Idle stays visually idle.

Then `-g session`: session rows are a peak strip, not a weekly sawtooth squeezed into 24 hours. Admin Center → Statistics → Usage at the default 7d shows the same tracks (range-independent) and a hero whose bright slice covers the whole recorded cycle, with a distinct pre-history gutter rather than a field of gap dots. Drilldown's hero matches the overview hero for that window. A width under 60 columns keeps the track and drops the hero. JSON for `-r 24h` includes `cycle_plot.points` from the cycle start, not from the range start.

Visual snapshots under `tests/ace/tui/visual/` for the Statistics Usage view, plus the usage renderer tests fed by `tests/stats/_usage_render_fixtures.py`, are the regression net. Fixtures need a cycle that starts before the range, a `pre_history` prefix, a gap, a projection that empties early, and a projection that arrives at the cap on the reset. Those five cases are the bug.

## Closing

The Usage view is the right dashboard and the Trend column is the wrong chart of the right data. Draw the refill cycle at a fixed 0–100 scale, brush the selected range on a single hero, and keep the burn numbers beside a projection that is allowed to tell the truth those numbers compress. Do it once, in the shared renderer, so the CLI and the Statistics tab cannot drift.
