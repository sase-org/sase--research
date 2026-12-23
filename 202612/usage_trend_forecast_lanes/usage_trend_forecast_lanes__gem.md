# Usage Trend Charts UX & Architecture Redesign (`sase stats usage` & Admin Center `Statistics → Usage`)

> **Research brief (`sase-23k`, `sase.md#^trend-charts`):** Make the `"Trend"` charts in `sase stats usage` (and the Admin Center `Statistics` tab, if applicable) much more useful. Design the UX from first principles—intuitive, reliable, and genuinely beautiful—without hesitating to render multiple charts if each earns its space. Critique the original framing, call out justified requirement adjustments, and recommend a concrete implementation plan.

---

## Executive Summary & Verdict

**Verdict: BUILD — with a structural redesign from a cramped table-cell bar into a three-chart Stock + Flow + Runway system.**

Inspecting Bryan's screenshot (`image-1.png`: `sase stats usage -r 24h`), the three live Admin Center PNG goldens, the Python renderers (`src/sase/stats/render/usage_*.py`), and live SQLite allowance history on `athena` reveals that the current `"Trend"` column is not merely unpolished—it is **structurally broken on four simultaneous axes**:

1. **Extreme vertical quantization (3 discrete levels):** Overview calls `usage_band_chart(..., rows=3)` with full blocks (`█`) only. Every value from `0.1%` to `33.3%` renders identically (1 row), `33.4%`–`66.6%` as 2 rows, and `66.7%`–`100%` as 3 rows. `muse` at `6% used` (`94% left`) looks like `33% used`; `agy` moving between `88.6%` and `92.0%` becomes a flat solid brick; `warn` (`75%`) and `critical` (`90%`) collide on row `0`, silently erasing the red critical threshold line.
2. **Broken width math & catastrophic narrow cropping:** `_overview_trend_budget()` caps at `45` columns, and `_choose_variant()` drops from `48` bins down to `24` bins for `24h`—leaving >60% of the `Trend` column empty on a 240-column terminal (`image-1.png`). Worse, at 80 columns, `table.add_column("Trend", overflow="crop")` shrinks to **5 characters** and slices off the **right side (latest data!)**, showing only `·····` pre-history dots on `7d` and wrapping reset ticks onto 7 vertical lines in `-g session`.
3. **Conflated semantics & zero axes:** `usage_charts.py:188` merges `reset_count` and `exhausted` into the same `│` / `╵` / `┴` marks, making Claude's 9 exhausted bins in `7d` look like 9 resets. Neither Overview nor Drilldown displays a single Y-axis value (`0%`, `50%`, `100%`) or X-axis timestamp, and `pre_history` bins (already computed by Rust) are ignored and rendered identically to mid-range collection outages.
4. **Stock-only blindness:** Plotting only `% used` (`0–100%`) hides **Flow** (when consumption actually happened) and **Runway** (whether current burn will beat or miss the reset clock). On live `24h` data, `grok` spiked `+26%` in a single hour then sat idle for 18 hours, yet its Stock-only chart paints a giant 51% wall across all 18 idle hours; `agy` sits at 91% used while almost completely idle (`+2.5%` burned in 24h); and neither chart reveals that `claude` will empty 1.7 days before reset while `muse` is on pace to waste 89% of its weekly allowance.

**Recommended solution:** Evict the multi-row time series out of the `Providers` table cell and replace it with **three genuinely distinct, FiraCode-native (`0.6154em`) visualizations** shared identically between `sase stats usage` and Admin Center `Statistics → Usage` (which already share `render_usage_stats()`):

| Chart | Surface | Physical Quantity | Distinct Question Answered |
| --- | --- | --- | --- |
| **1. Cycle Runway & Pacing Bullet Chart** | Inline in compact Overview `Providers` table (1 line/window) | **Runway** (`% used` vs. cycle `% elapsed` par vs. projected `% at reset`) | *"Am I ahead or behind schedule for this reset cycle, and will I hit 0% early or leave paid quota unused?"* Works even on **Day-1 cold start**. |
| **2. Usage Over Time (`% Used · 0%→100%`)** | Full-width aligned small-multiples panel (Overview: 4 rows = 32 eighth-block levels; Drilldown: 8 rows = 64 levels + **Live Forecast Tail `║ Now → Reset`**) | **Stock** (level, spikes, cap hits, resets, spillover) | *"How did each window climb, cap out, or reset across the exact same timeline—and did load spill from one provider to another?"* |
| **3. Burn Activity / Velocity (`Δ% Burned`)** | Full-width aligned 1-row/window activity strip (Overview) & 4-row linear histogram with sustainable-rate `┄` rule (Drilldown), column-locked to Chart 2's X-axis | **Flow** (instantaneous burn per time bucket) | *"WHEN did I actually burn quota (bursts vs. idle sleep), and which hours exceeded my sustainable rate?"* |

Plus two zero-bloat inline upgrades in **Provider Drilldown**: a **1-row eighth-block sparkline + `Resets in` + `Outlook`** in the `Windows` table (making multi-window providers like `agy`'s 4 windows scannable at once), and **inline Cycle Utilization Bars** inside the `Reset Cycles` table (making multi-week `30d`/`90d` subscription sizing immediately visible).

To honor `decisions:rust-core-required` and `glossary:usage-window`, `sase-core` gains two small, additive, backward-compatible wire fields (`burned_pp` per bin on `UsageStatsBinWire` and `cycle_elapsed_percent` on `UsageStatsBurnOutlookWire`) while Python owns exact-width resampling and pure Rich presentation.

---

## Ground-Truth Audit: Codebase, Fonts, Live Data, and Screenshots

Direct verification across `sase`, linked `sase-core`, bundled fonts, visual snapshot goldens, and live `~/.sase/provider_usage_history.sqlite` on `athena` establishes the exact facts driving this design.

### 1. Forensic Defect Inventory (Current Implementation)

| # | Defect | Exact Location | Observed Failure Mode |
| --- | --- | --- | --- |
| **1** | **Full-block 3-row quantization** | `src/sase/stats/render/usage_charts.py:181–186`, `usage_overview.py:216` | `math.ceil(clamped / 100 * 3)` produces only 4 heights (`0, 1, 2, 3`). `muse` (`6% used`) draws a 33%-tall bar; `agy` (`88.6%–92.0%`) draws a flat solid brick; `claude` (`24%→46%`) collapses into one flat step (`image-1.png`). Drilldown (`rows=8`) also uses `"█"` only (12.5% steps), despite `statistics_pane_runners.py:25` and `telemetry/render/bars.py:32` already using eighth-blocks (`▁▂▃▄▅▆▇█`). |
| **2** | **Threshold row collision** | `src/sase/stats/render/usage_charts.py:199–203` | At `rows=3`, `warn=75` → `row 0` and `critical=90` → `row 0`. Because `row_index == warn_row` is checked first, the red `90%` line never renders; a dim `┄` sits at the 100% ceiling with no label. |
| **3** | **Variant-cliff width waste** | `src/sase/stats/render/usage_charts.py:55–70`, `usage_overview.py:293–299` | `_overview_trend_budget()` caps at `45` cols even at 240-col width. For `24h` (`96` canonical bins → variants `96, 48, 24, 14`), `48 > 45` drops straight to `24` columns inside a ~60-col cell (`image-1.png`). In Drilldown (`7d`: `84, 42, 28, 14`), a 120-col terminal drops to `42` cols; a 240-col terminal caps at `84` cols, leaving >60% blank. |
| **4** | **Narrow-width crop & wrap bugs** | `src/sase/stats/render/usage_overview.py:166` | `table.add_column("Trend", overflow="crop")` has no `min_width` and `no_wrap=False`. At 80 cols (verified live with `sase stats usage -r 7d`), Rich shrinks `Trend` to **5 chars**, cropping off the right (latest data!) so every row shows `·····` pre-history dots. In `-g session`, spaces in the reset tick line (`"  ╵   ╵"`) wrap onto **7 extra vertical lines**. |
| **5** | **`exhausted` conflated with `reset`** | `src/sase/stats/render/usage_charts.py:187–189, 208–228` | `if bucket.get("reset_count") or bucket.get("exhausted"):` overwrites the bottom bar cell with `│` and stamps `╵` and red `┴`. On live `sase stats usage -r 7d -p claude`, 9 exhausted bins draw `│││││││││` + `┴┴┴┴┴┴┴┴┴`, falsely showing 9 resets for 1 actual reset. On 5h windows over `7d` (`gemini-5h`, `muse/session`), nearly every bin contains a reset, producing an unreadable red barcode. |
| **6** | **No axes, no timestamps, no `pre_history` distinction** | `usage_charts.py`, `usage_overview.py`, `usage_drilldown.py` | Zero Y-axis numbers (`0%`, `50%`, `100%`), zero X-axis timestamps, and no `Resets in` countdown in Overview. Rust sends `"pre_history": true/false` on every `UsageStatsBinWire` (`reduce.rs:682–689`), yet Python ignores it—making pre-history (`10/28` bins in `7d`) indistinguishable from a collection outage. |
| **7** | **Admin Center above-the-fold bloat** | `config_center_statistics_usage_overview_120x40.png`, `drilldown_120x40.png` | In the `120×40` Admin Center modal (~24 visible body lines), duplicating `Usage · Weekly windows · Last 7 days` below the scope bar plus 5–6 line table rows fits only **1.5 providers** above the fold (`agy` + half of `claude`, with `low secondary` colliding visually onto Claude's chart). In Drilldown, the hero chart is pushed almost completely below the fold and spans only 16 of ~105 columns. |
| **8** | **Live-data discovery: `agy` single-sample zero-bounce glitch** | Live `~/.sase/provider_usage_history.sqlite`, `sase-core` `burn.rs:84–106` | On `athena`, `agy/gemini-weekly` recorded one transient probe glitch at `2026-12-21 12:02:52` (`used=0.00%`, `resets_at=12-28 12:02:52`), bracketed by `12:00:45` (`87.41%`, `resets_at=12-24 08:32:08`) and `12:08:11` (`88.00%`, `resets_at=12-24 08:32:08`). `classify_step` treated the bounce as a full refill followed by `+88%` instant burn—inflating 7d burn from `~61%` to **`149%`** (`34%/day`) and producing a phantom `+88%` spike in any Flow chart unless guarded. |

### 2. Shared CLI / Admin Center TUI Architecture

Both `sase stats usage` (`src/sase/main/stats_handler_usage.py:119`) and Admin Center `Statistics → Usage` (`src/sase/ace/tui/modals/statistics_pane_usage.py:239–257`) already delegate to one pure composer: `sase.stats.render.compose.render_usage_stats()`, which dispatches to `render_usage_overview()` or `render_usage_drilldown()`.

- **Consequence:** Improving the shared renderer automatically upgrades **both** CLI and Admin Center `Statistics → Usage` with zero logic duplication.
- **TUI-specific requirements we must preserve (`tui_perf.md`, `statistics_pane_actions_views.py:456–474`):**
  - `j`/`k`, `g`, `Enter`, `Backspace`, and window resizes must remain **purely in-memory** (zero SQLite I/O, zero pump blocking, target `p95 < 16 ms`).
  - Clickable Rich metadata (`Style.from_meta({"usage_provider": ...})` in Overview and `Style.from_meta({"usage_window": ...})` in Drilldown) must be attached not only to table rows but also to the new full-width chart lanes so clicking a provider's chart drills directly into that provider.
  - Admin Center's other 9 Statistics views (`Overview`, `Runners`, `Projects`, `Providers`, `Activity`, `Macros`, `Plans & Questions`, `Perf`, `Footprint`) have their own distinct visualizations (`Runners` already uses a labeled 6-row eighth-block timeline; `Projects` has its own commit-pace sparkline) and should **not** be churned as part of `^trend-charts`.

### 3. Rendering Technology & Font Metric Verification

Because ACE visual snapshot tests rasterize Textual SVG exports through `resvg_py` using only the bundled fonts in `src/sase/ace/tui/fonts/` (`FiraCode-Regular.ttf`, `FiraCode-Bold.ttf`, `DejaVuSans.ttf`, `NotoEmoji-Regular.ttf`), we audited glyph coverage and exact advance widths directly with `fontTools`:

| Glyph Family | Sample Glyphs | `FiraCode-Regular.ttf` Coverage & Advance | `DejaVuSans.ttf` Fallback Advance | Verdict for Charts |
| --- | --- | --- | --- | --- |
| **Vertical eighth-blocks** | `▁▂▃▄▅▆▇█` | **8/8** · `0.6154em` (exact cell) | `0.7690em` | **USE** — 8 vertical levels per row (**2× finer vertically than Braille's 4 dots/row!**) |
| **Horizontal eighth-blocks** | `▏▎▍▌▋▊▉█` | **7/7 + █** · `0.6154em` | `0.7690em` | **USE** — crisp sub-cell horizontal Runway & Cycle bars |
| **Half-blocks & shades** | `▀▄█ ░▒▓` | **6/6** · `0.6154em` | `0.7690em` | **USE** — pre-history (`░`), forecast fill (`▒`), headroom |
| **Box drawing & dashed rules** | `─│┌┐└┘├┤┬┴┼┄┆┈┊╵╷┃║` | **25/25** · `0.6154em` | `0.6021em` | **USE** — axes, ticks, `┃` par needle, `┄` thresholds, `┆` resets, `║` Now divider |
| **Markers** | `·•◆◇●○▲▼` | **Present** · `0.6154em` | varies | **USE** — missing gaps (`·`), exhaustion/cap cues (`▲`) |
| **Braille (`U+2800–U+28FF`)** | `⠀⠁⠂…⣿` | **0/256** (missing!) | `0.7324em` (**+19.0% wider!**) | **REJECT** — overflows panel right borders in `resvg_py` (~11.4 cells drift over 60 cols), varies across terminal fallback fonts, and is explicitly banned by `tests/stats/test_render_usage.py::_assert_firacode_safe`. |
| **Kitty / Sixel pixel graphics** | PNG via `resvg_py`/`Pillow` | N/A (escape sequences) | N/A | **REJECT as primary** — `src/sase/ace/tui/graphics/_viewer_kitty_capability.py` limits Kitty graphics to `kitty`/`ghostty` and requires tmux passthrough; breaks Textual `VerticalScroll` compositing, `Style.meta` clicks, `export_svg()` PNG goldens, scrollback/copy-paste, and pipes (`less -R`). |

**Key takeaway:** Pure `FiraCode`-native eighth-block + box-drawing charts give **higher vertical resolution than Braille** (8 levels/row vs. 4), render byte-deterministically in CLI, tmux/SSH, Textual Admin Center, and `resvg_py` PNG goldens, copy-paste cleanly, and degrade gracefully to ASCII (`_.:-=+*#`, `#|=.`, `-|+-`).

### 4. Live Data Characteristics (`~/.sase/provider_usage_history.sqlite` on `athena`)

Inspecting 4.4 days of real history across all 5 active providers (`agy`, `claude`, `codex`, `grok`, `muse`) surfaces critical real-world patterns the charts must handle gracefully:

- **Sampling cadence:** Median sample interval is `311.6s` (~5 minutes), yielding 1,100–2,400 raw samples per weekly window in 4.4 days.
- **Integer vs. fractional providers:** `claude`, `codex`, `grok`, and `muse` report whole integer percentages (`1%` minimum step), whereas `agy` reports fractional floats (`88.6%`, `90.75%`) that can fluctuate downward by `0.5–1.5pp` without resetting.
- **Wildly different temporal signatures across providers in the exact same `24h` window:**
  - `agy/gemini-weekly`: hovering `88.6% → 92.0% → 90.8%` (`+2.5%` burned, idle 6h, resets in 1.6d).
  - `claude/weekly`: smooth steady climb `24% → 46%` (`+23%` burned, `23%/day` vs. `13.5%/day` sustainable → empties 1.7d early!).
  - `codex/codex:primary`: gentle intermittent climb `28% → 38%` (`+10%` burned, `10%/day` vs. `15.9%/day` sustainable → projected `77%` at reset).
  - `grok/included_weekly`: flat `25%` for 6h, **one `+26%` burst in a single hour** (`25% → 51%`), then near-idle (`+1%`) for 18h!
  - `muse/weekly`: flat `5% → 6%` (`+1%` burned, idle 8h → projected `11%` at reset, leaving `89%` unused).
- **High-frequency session resets:** Over `7d`, `agy/gemini-5h` resets 23 times and `muse/session` resets 21 times—roughly once per 2h/6h bin. Per-bin reset hairlines must automatically suppress when resets occur in a dense share of bins (annotated instead as `23 resets` in the lane gutter).

---

## Critique of the Brief & Justified Requirement Adjustments

The user's goal in `^trend-charts`—making usage-window history genuinely actionable and beautiful on both CLI and Admin Center—is **spot-on and high-leverage**. However, implementing the brief literally ("improve the `Trend` column inside the `Providers` table") would remain trapped by the table layout. Six concrete adjustments are justified:

| # | Literal / Current Premise | Critique | Justified Adjustment |
| --- | --- | --- | --- |
| **1** | Keep multi-row time-series charts inside the `Trend` column of the `Providers` table | A lose-lose trade-off: tall readable charts destroy table scanability (only 1.5 providers fit in `120×40` Admin Center), while compact cells destroy chart legibility (3-row Lego bricks with no axes, cropped to 5 chars at 80 cols). Separate cells also prevent scanning vertically across providers at the same timestamp. | **Evict the time-series charts out of the table into dedicated full-width, X-axis-aligned chart panels**, and replace the table's `Trend` column with a compact **1-line Cycle Runway & Pacing Bullet Chart**. |
| **2** | Plot only one metric (`peak % used` over time) | Stock (`% used`) alone cannot tell you *when* quota burned (`grok`'s 1-hour `+26%` burst looks like 18 hours of heavy use; `agy` at 91% looks busy while idle) or *whether you are ahead/behind schedule* for the reset clock. | **Ship a three-chart Stock + Flow + Runway triad:** (1) Cycle Runway & Pacing Bullet Chart, (2) Usage Over Time (`% used`, aligned small-multiples + Drilldown Forecast Tail), and (3) Burn Activity / Velocity (`Δ% burned` per bucket, column-aligned to Chart 2). |
| **3** | Pick one of Rust's 4 fixed `bin_variants` (`120 / 60 / 30 / 15`) | Causes huge width cliffs (`48 > 45` drops to `24` cols in `image-1.png`; `84 > 74` drops to `42` cols in Drilldown) and wastes >60% of wide monitors. | **Resample canonical `bins` directly to exact `plot_width` in Python** (merging contiguous bins with `max(peak)`, `sum(burned_pp)`, `sum(resets)`, `any(exhausted)`, `all(pre_history)` when narrower; stretching cleanly when wider). Keep `MAX_CANONICAL_BINS = 120` and `bin_variants` untouched for backward compatibility. |
| **4** | Pure Python renderer-only change (zero `sase-core` changes) | Python cannot compute accurate per-bin `burned_pp` from coarsened `(peak, min, last)` across mid-bin resets or jitter (`agy` proved this directly in our live prototype). Approximating it in Python violates `decisions:rust-core-required`. | **Add two additive, `#[serde(default)]` response fields in `sase-core`:** `UsageStatsBinWire.burned_pp` (derived from `cumulative_burn` / `rollup_burn`) and `UsageStatsBurnOutlookWire.cycle_elapsed_percent` (derived from `BurnClock.now`). Graceful fallback on pre-ratchet wheels keeps rollout non-breaking. |
| **5** | Unspecified chart polarity (`% used` vs. `% left`) | Plotting `% left` as filled bars paints idle 94%-left plans as full-height walls and hides 0%-left emergencies at zero height; yet `image-1.png` felt inverted because the unlabeled `% used` bars sat 2 cells away from `% left` numbers. | **Keep `% used` (`0%` floor → `100%` cap) for vertical eighth-block charts**, and eliminate polarity confusion by separating them from the `% left` table columns, adding explicit `100% / 50% / 0%` Y-axis labels, and naming the panel `Usage Over Time · % Used (0% → 100%)`. |
| **6** | *"Make the same improvements to the 'Statistics' tab of the 'SASE Admin Center' panel, if applicable"* | Admin Center `Statistics → Usage` already shares `render_usage_stats()`, so all chart upgrades land automatically. However, Admin Center's `120×40` viewport needs tighter chrome (omit duplicate title line; sync `j`/`k` and mouse clicks onto chart lanes), and the other 9 Statistics views (`Runners`, `Projects`, `Perf`, etc.) are out of scope. | **Share 100% of the chart engine across CLI and Admin Center `Statistics → Usage`**, add `compact_header=True` and chart-lane click/highlight sync for TUI, and leave the other 9 Statistics views untouched. |

### Alternative Approaches Evaluated & Rejected

1. **Multi-provider overlaid line chart (all 5 providers on one shared canvas):** Rejected. Without Braille (banned for FiraCode `+19%` width mismatch), overlapping 5 series on character cells creates unavoidable single-cell color collisions whenever providers cross (`codex` 38%, `claude` 46%, `grok` 52%). Half-blocks (`▀`/`▄`) support at most 2 colors per cell. Aligned small-multiples deliver zero overplotting, 8× vertical sub-row precision, and exact vertical timestamp comparison.
2. **Plot `% left` (burn-down) or add a `--polarity` toggle:** Rejected. Filled burn-down bars invert visual salience (idle = giant solid blocks, cap hit = empty void). A polarity toggle adds config/CLI surface, doubles visual tests, and forces users to re-read every axis. Clear Y-axis labeling (`0% → 100% used`) alongside `% left` badges solves the problem cleanly.
3. **Kitty / Sixel inline raster charts (`resvg_py` / `Pillow`):** Rejected as primary renderer because it breaks Textual `StatisticsPane` scrolling/clicks/SVG goldens, tmux scrollback without passthrough, SSH/non-Kitty terminals, and piped CLI output. (If Bryan ever wants standalone shareable PNG charts, a future explicit `--export-png` flag could be added separately without compromising the core terminal UX.)
4. **Raise `MAX_CANONICAL_BINS` from `120` to `240` in `sase-core`:** Deferred/rejected for this pass. `crates/sase_core/src/provider_usage/history/query_tests.rs:142,256,258` assert `total_bins <= 120`, and `120` canonical bins already yield 15-minute buckets on `24h` (`96` bins) and 2-hour buckets on `7d` (`84` bins)—plenty crisp when stretched cleanly across wide terminals, with zero test churn or wire-size increase.

---

## Recommended UX & Visual Design

### Visual Grammar (100% FiraCode-Native, Accessible, Theme-Safe)

- **Colors:** Keep SASE's established `provider_bar_style(provider)` hue per provider (`agy` `#A99CF5`, `claude` `#FFAF00`, `codex` `#63D9B6`, `grok` `#5FE3EF`, `muse` `#8CC4FF`) so every lane is instantly recognizable, and `usage_percent_color(remaining, dark=True)` for `% left` badges and green/amber/red burn-rate/runway verdicts. **Avoid hardcoded dark background hexes inside CLI charts** so custom terminal themes (Catppuccin, Solarized, light themes) stay crisp; rely on foreground glyphs and styles.
- **Distinct visual encoding for every state (never overloaded):**
  - **Normal utilization:** Smooth vertical eighth-blocks (`▁▂▃▄▅▆▇█`) in provider brand hue.
  - **Critical / cap-hit (`≥ critical_percent`, default `90%`):** Only cells in the top critical band highlight bold `#FF5F5F` (keeping the lower bar body in provider hue so you still recognize the provider!). Exact `100%` (`exhausted`) caps out solid bold red at the top row—**never** overwrites the bottom row with `│` or emits a fake reset tick.
  - **Reset transition (`reset_count > 0`):** A crisp dim cyan/white vertical hairline `┆` drawn through empty cells above the bar, plus a single `╵` / `┴` marker on the X-axis. **Density guard:** when `reset_count > 0` occurs in more than one-third of sampled bins (e.g., 5h windows over `7d`), suppress per-bin hairlines and show `23 resets` in the lane gutter instead.
  - **Pre-history vs. outage gap:** `pre_history == true` renders as faint baseline shade `░` (with a subtle `┆` history-start boundary); a mid-range collection outage (`sample_count == 0` and `not pre_history`) renders as dim `·`—never `0%`.
  - **ASCII / `--no-color` fallback:** Eighth-blocks → `_.:-=+*#`, Runway `█┃▒░` → `#|=.`, dividers `─│└┴┘┄┆║` → `-|+-|-:|`. All status signals carry explicit text (`empty 2.3d`, `lasts`, `idle 8h`, `USED UP`).

### Overview Layout (`sase stats usage` & Admin Center `Statistics → Usage`)

Shown below using **Bryan's actual live `athena` `24h` data** (matching `image-1.png`, at ~108 columns—Admin Center `120×40` inner width):

```text
Forward-only allowance history · earliest sample 4.4d ago · 24h (15m bins)
╭─ Tightest Now ──────────╮╭─ Low in Range ───────────╮╭─ Fastest Burn ───────────╮╭─ Coverage & Events ─────╮
│ 9% left                 ││ 8% left                  ││ 27% burned               ││ 1 events                │
│ agy · gemini-weekly     ││ agy · gemini-weekly      ││ grok · included_weekly   ││ 90d retained · 11 resets│
╰─────────────────────────╯╰──────────────────────────╯╰──────────────────────────╯╰─────────────────────────╯

Providers · Weekly windows · Cycle Runway (█ used · ┃ elapsed par · ▒ projected · ░ headroom)
┏━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃ Provider        ┃ Window/Reset ┃ Left/Lo ┃ Cycle Runway (0% ────► 100%) ┃ Burn rate & Outlook ┃
┡━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ ▸ 🪐 agy [dis]  │ Gemini wkly  │  9% lft │ ██████████████████┃███▒░     │ idle 6h             │
│                 │ resets 1.6d  │  low 8% │ 91% · par 78% · proj 95%     │ 1h 0% · 6h ~<1%     │
│                 │              │         │                              │ 24h 2.5%/day        │
│ 🎭 claude [dis] │ Claude wkly  │ 54% lft │ ██████████┃▒▒▒▒▒▒▒▒▒▒▒▒▒     │ empty in 2.3d       │
│                 │ resets 4.0d  │ low 54% │ 46% · par 43% · empty -1.7d  │ 1h ~24% · 6h 28%    │
│                 │              │         │                              │ 24h 23%/day         │
│ 🤖 codex        │ Codex prim.  │ 62% lft │ █████████▒┃▒▒▒▒▒▒▒▒░░░░░     │ lasts to reset      │
│                 │ resets 3.9d  │ low 62% │ 38% · par 44% · proj 77%     │ 1h 0% · 6h 12%      │
│                 │              │         │                              │ 24h 10%/day         │
│ 🚀 grok         │ Grok weekly  │ 48% lft │ ████████████▒▒▒▒▒┃▒▒▒▒▒▒     │ empty in 43h        │
│                 │ resets 1.8d  │ low 48% │ 52% · par 75% · empty -2m    │ 1h 0% · 6h ~4%      │
│                 │              │         │                              │ 24h 27%/day         │
│ 🦋 muse         │ Muse weekly  │ 94% lft │ █▏▒▒░░░┃░░░░░░░░░░░░░░░░     │ idle 8h             │
│                 │ resets 5.0d  │ low 94% │ 6% · par 29% · proj 11%      │ 1h 0% · 6h 0%       │
│                 │              │         │                              │ 24h ~1%/day         │
└─────────────────┴──────────────┴─────────┴──────────────────────────────┴─────────────────────┘

╭─ Usage Over Time · % Used (0% floor → 100% cap · ┄ 90% critical · ┆ reset · ░ pre-history) ────────────────╮
│ ▸ 🪐 agy     100%┤▄▄▄▄▄▄▄▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅▅│ 91% used │
│     gem-wk       ┤████████████████████████████████████████████████████████████████████████│ 9% left  │
│     +2.5%     50%┤████████████████████████████████████████████████████████████████████████│          │
│                  ┤████████████████████████████████████████████████████████████████████████│          │
│              ────┼────────────────────────────────────────────────────────────────────────┤          │
│   🎭 claude  100%┤┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄│ 46% used │
│     weekly       ┤                                                                        │ 54% left │
│     +23%      50%┤           ▁▁▁▁▁▂▂▂▂▂▂▂▂▂▂▂▃▃▃▃▃▃▃▃▃▃▃▃▃▃▃▄▄▄▄▄▄▄▄▄▄▄▄▄▅▅▅▅▅▅▅▅▆▆▆▆▆▆▆▆▇│          │
│                  ┤▇▇██████████████████████████████████████████████████████████████████████│          │
│              ────┼────────────────────────────────────────────────────────────────────────┤          │
│   🤖 codex   100%┤┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄│ 38% used │
│     primary      ┤                                                                        │ 62% left │
│     +10%      50%┤▁▁▁▁▁▁▁▁▁▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▃▃▃▃▃▃▃▃▃▃▃▃▃▃▃▃▃▃▃▄▄▄▄▄▄▄▄▄▄▄▄▄│          │
│                  ┤████████████████████████████████████████████████████████████████████████│          │
│              ────┼────────────────────────────────────────────────────────────────────────┤          │
│   🚀 grok    100%┤┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄│ 52% used │
│     weekly       ┤                                                           ▁▁▁▁▁▁▁▁▁▁▁▁▁│ 48% left │
│     +27%      50%┤                    ████████████████████████████████████████████████████│          │
│                  ┤████████████████████████████████████████████████████████████████████████│          │
│              ────┼────────────────────────────────────────────────────────────────────────┤          │
│   🦋 muse    100%┤┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄│  6% used │
│     weekly       ┤                                                                        │ 94% left │
│     +1%       50%┤                                                                        │          │
│                  ┤▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂│          │
│                0%└─────────────────┴─────────────────┴────────────────┴─────────────────┘          │
│                  19:06           01:06             07:06            12:36             Now          │
╰────────────────────────────────────────────────────────────────────────────────────────────────────╯

╭─ Burn Activity · Δ% Burned per Bucket (shared scale, aligned to Usage Over Time · · = idle) ───────────────╮
│ ▸ 🪐 agy     gem-wk  │▁······▁▁▂···········································▂▁·················│  +3% · pk 1% │
│   🎭 claude  weekly  │▂·▂··▂··▂··▂·▂▂·▂·▂··▂·····▂····▂··▂······▂····▂··▂··▂·▂···▂▂··▂·▂··▂··▂│ +23% · pk 2% │
│   🤖 codex   primary │·····▂···▂···▂················▂·········▂·········▂·▂······▂···▂····▂···│ +10% · pk 1% │
│   🚀 grok    weekly  │····················█······································▁············│ +27% · pk 26%│
│   🦋 muse    weekly  │···············································▁························│  +1% · pk 1% │
│                      └─────────────────┴─────────────────┴────────────────┴─────────────────┘              │
│                      19:06           01:06             07:06            12:36             Now              │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
```

**Why this exact three-chart layout works:**

1. **Above-the-fold clarity in Admin Center (`120×40`):** Removing the redundant `Usage · Weekly windows · Last 7 days` line in TUI (`compact_header=True`) and replacing the 5–6 line table Trend cell with the 2–3 line `Cycle Runway` row brings **all 5 providers** (with `Left`, `Low`, `Resets in`, `Cycle Runway`, and multi-period `Burn rate`) cleanly above the fold—while wide CLI sessions (`image-1.png`) display all three charts on one commanding screen!
2. **Chart 1 (`Cycle Runway`) answers pacing instantly:** You immediately see `claude` (`46%` vs. `43%` par, red `▒` blasting to `100%` `-1.7d` early), `grok` (`52%` under `75%` par cumulatively, yet recent spike pushes `▒` to `100%`), `codex` (under par, lands safely at `77%`), `agy` (over par at `91%`, yet cooled off so `▒` lands at `95%`), and `muse` (`89%` unused).
3. **Chart 2 (`Usage Over Time`) delivers 11× higher vertical precision and full-width alignment:** 4 eighth-block rows = **32 vertical levels (`3.125%` per step)**, zero wasted right margin, explicit `100% / 50% / 0%` Y-axis, non-colliding `90%` critical `┄`, distinct `░` pre-history vs. `·` gaps vs. `┆` resets, and **one shared X-axis** so vertical cross-provider spillover (e.g., Claude hitting `100%` on Dec 19 while Codex climbs) jumps off the page! When `-g all` renders `> 6` windows, lanes automatically compact to 3 eighth-block rows (still 24 vertical levels—8× finer than today).
4. **Chart 3 (`Burn Activity`) unlocks Flow visibility in just 8–9 lines:** Using a **shared robust scale across all lanes** (`cap = max(8.0, min(global_max, 2.5 * p90_nonzero))` with `sqrt` compression and bold-red spike highlight for outliers `≥ cap`), you instantly distinguish `grok`'s single `+26%` burst from `claude`'s continuous hourly burn and `agy`/`muse`'s idle sleep—all locked column-for-column to Chart 2's timestamps!
5. **Interactive parity in Admin Center:** Pressing `j`/`k` highlights the active provider (`▸` + `#253044`) in **all three panels**, and clicking any row or chart lane (`Style.meta({"usage_provider": provider_id})`) drills straight into that provider.

### Provider Drilldown Layout (`sase stats usage -p <provider>` & Admin Center `Enter`)

```text
╭─ 🎭 claude · Last 7 days · disabled (soft) until 2027-01-19 06:55 EST · athena (EST) ──────────────────────╮
│ Now: 54% left (observed 19:06 EST) · Low in range: 0% left · Resets: Dec 26 19:00 (4.0d)                   │
│ Burn rate: 1h ~24%/day · 6h 28%/day · 24h 23%/day · 4.4d 11%/day · Sustainable: up to 13%/day              │
│ Outlook: at the 24h rate, empty in 2.3d (Dec 25 03:25 EST), 1.7d before reset                              │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯

Windows · independent allowances (j/k switches hero charts below)
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┓
┃ Window                   ┃ Now left ┃     Low ┃ Resets   ┃ Trend (7d)       ┃ Burned ┃ Outlook            ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━┩
│ ▸ Claude weekly all      │ 54% left │ 0% left │ in 4.0d  │ ░░░░████▁▂▃▄▅▆▇  │    46% │ empty in 2.3d      │
│   Claude weekly (Fable)  │ 91% left │ 89% lft │ in 4.0d  │ ░░░░▂▁▁▁▁▁▁▁▁▁▂  │     9% │ lasts to reset     │
└──────────────────────────┴──────────┴─────────┴──────────┴──────────────────┴────────┴────────────────────┘

╭─ Allowance Used & Forecast · Claude weekly all · 0%→100% (┄ 90% crit · ┄ 75% warn) ─── ║ Forecast (+4.0d) ─╮
│ 100%┤                     ███████████████┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄║┄┄┄┄┄┄▲ 100% Dec 25│
│     ┤                     ███████████████                                              ║     ▒▒▒▒▒▒▒▒▒▒▒▒▒ │
│  75%┤                     ███████████████┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄║┄┄┄▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒ │
│     ┤                     ███████████████                                              ║ ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒ │
│  50%┤                     ███████████████                                          ▄▆██║▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒ │
│     ┤                     ███████████████                                   ▁▂▃▄▅▆█████║▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒ │
│  25%┤                     ███████████████                         ▁▂▃▄▅▆▇██████████████║▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒ │
│     ┤░░░░░░░░░░░░░░░░░░░░░███████████████▁▁▁▁▁▂▃▃▄▄▄▄▄▄▄▅▅▆▇▇██████████████████████████║▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒ │
│   0%└─────────────────────┴──────────────┴──────────────┴──────────────┴───────────────╩──────────────────┘│
│     Dec 15                Dec 17         Dec 19 (reset) Dec 21                       Now            Dec 26 │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯

╭─ Burn Velocity · Claude weekly all · %/day equivalent per 2h bucket (┄ 13%/day sustainable) ───────────────╮
│  60%┤                                                                                  █                   │
│  40%┤                                          ▃▃    ▄▄▃        ▂▄▂▄▃▂▃▃▄▄▃ ▃▃▃█                           │
│  13%┼┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄██┄┄┄┄███┄┄┄┄┄┄┄┄███████████┄████┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄│
│   0%└─────────────────────┴──────────────┴──────────────┴──────────────┴───────────────────────────────────┘│
│     Dec 15                Dec 17         Dec 19         Dec 21                                         Now │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯

Reset Cycles & Low Incidents (Claude weekly all)                                    Local Activity (athena)
┏━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓  Runs: 64 (59 ok · 5 fail)
┃ Evidence  ┃ Time           ┃ Utilization          ┃ Detail                     ┃  Projects: sase (48), ...
┡━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩  Tokens: 41.2M in, 1.8M out
│ active    │ Dec 19 19:02   │ ████▌┃▒▒▒▒▒▒  46.0%  │ 46% burned · proj 100%     │
│ scheduled │ Dec 18 10:36   │ ████████████ 100.0%  │ cap hit · locked 32h       │
│ low       │ Dec 19 18:57   │              100.0%  │ probe · 0% left            │
│ recovery  │ Dec 19 19:02   │                0.0%  │ probe · 100% left          │
└───────────┴────────────────┴──────────────────────┴────────────────────────────┘
```

**Drilldown highlights:**
- **Windows table** gains a 1-row 16-cell eighth-block sparkline, `Resets` countdown, and `Outlook` so multi-window providers (`agy` 4 windows, `claude` weekly + Fable + session) can be compared simultaneously.
- **Hero Chart A (`Allowance Used & Forecast`)** uses 8 eighth-block rows (**64 vertical levels = `1.56%` accuracy**; 6 rows = 48 levels on short TUI viewports) so `90%` critical (row 0) and `75%` warn (row 2) never collide. On live ranges with a future `resets_at`, a clearly demarcated **`║ Forecast (+4.0d)`** right compartment (~20% of plot width, with explicit double-bar scale-break `║` so users never misread a compressed future horizon as the historical time scale) projects the linear burn trajectory to `resets_at` or `▲ 100%` exhaustion.
- **Hero Chart B (`Burn Velocity`)** renders directly below on the **exact same history X-axis** with a linear `%/day` Y-axis and a horizontal **`┄` sustainable-rate line** (`13%/day` for Claude). Every bar poking above `┄` immediately shows *which* hours exceeded the budget—the stock-price + volume pairing for quota telemetry.
- **Reset Cycles table** embeds inline **12-cell horizontal eighth-block utilization bars** (`████▌┃▒▒▒▒▒▒ 46.0%`, `████████████ 100.0%`) so `30d`/`90d` subscription efficiency is immediately scannable with zero extra panels.

### Responsive Behavior, Edge Cases, and Markdown Parity

```mermaid
---
title: "Which charts render for a given history state, range, and width?"
accTitle: "Responsive layout routing for Usage statistics charts"
accDescr: "Three decisions route cold start, narrow terminals, live ranges, and historical ranges to the matching subset of Runway, Usage Over Time, and Burn Activity charts."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**History DB exists?**`"}}
  Q2{{"`**Width ≥ 76 cols?**`"}}
  Q3{{"`**Range ends at now?**`"}}
  COLD["`**Cold-Start Layout**<br/>Live Runway + Now table;<br/>history charts collapsed`"]
  NARROW["`**Compact Layout (<76)**<br/>Stacked rows, Runway,<br/>2-row eighth-block trend`"]
  LIVE["`**Full Triad (Live)**<br/>Runway, Usage Over Time<br/>(+ forecast), Burn Activity`"]
  PAST["`**Historical Pair (Past)**<br/>Usage Over Time + Burn<br/>Activity; no live forecast`"]
  Q1 -->|"No (Day 1)"| COLD
  Q1 -->|"Yes"| Q2
  Q2 -->|"No"| NARROW
  Q2 -->|"Yes"| Q3
  Q3 ==>|"Yes"| LIVE
  Q3 -->|"No (past range)"| PAST
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1,Q2,Q3 decision
  class LIVE outcome
  class COLD,NARROW,PAST muted
```

*Caption: Cycle Runway renders on every live range including Day-1 cold start; Usage Over Time and Burn Activity adapt their height and layout to history availability, live vs. past ranges, and terminal width.*

- **Day-1 cold start (`store_exists: false`):** Live `Cycle Runway` (`█` used + `┃` cycle elapsed par) works immediately from the live snapshot; `Usage Over Time` and `Burn Activity` collapse into a single concise coverage banner instead of empty boxes.
- **Past ranges (`burn.outlook is None`):** Omit the live `Cycle Runway` column and Drilldown `║ Forecast` tail; render `Usage Over Time` + `Burn Activity` with exact historical timestamps (no fake `"Now"` label).
- **Idle windows (`outlook.state == "idle"`):** Render `▒` projection in `dim` style so an idle provider (`agy`, `muse`) never reads as an active alarm.
- **No `resets_at` (`agy/3p-weekly`, `3p-5h`) or `reset_passed: true`:** Omit `┃` par and `▒` forecast; show utilization bar `█`/`░` with `"no reset time"` or `"reset pending"`.
- **Narrow terminals (`< 76` cols, including `56`-col test breakpoint):** Replace the multi-column table with stacked per-provider blocks (line 1: provider + `Left` + verdict; line 2: compact 16-cell `Runway`; line 3: 2-row eighth-block trend fitted to exact width) so rightmost (latest) buckets are **never cropped** and reset ticks **never wrap**.
- **Markdown (`sase stats usage -f markdown`):** Add `Resets in` and `Par / Proj` columns to the Overview/Drilldown tables, and render both aligned `Usage (% used)` and `Burn Activity (Δ%)` strips inside a single timestamp-labeled ` ```text ` fence so shared GitHub/Obsidian reports gain the same clarity.

---

## Architecture & Rust/Python Boundary (`decisions:rust-core-required`)

```mermaid
---
title: "How do sase-core and sase split usage chart work?"
accTitle: "Usage charts architecture boundary between Rust core and Python renderers"
accDescr: "sase-core reduces SQLite history and live snapshots into canonical bins with per-bin burn and cycle pacing; Python resamples bins to terminal width and renders Runway, Timeline, and Burn Activity charts for both CLI and Admin Center TUI."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TB
  subgraph CORE["sase-core (Rust)"]
    direction LR
    REDUCE["`**Window Reducer**<br/>Bins, resets, burned_pp`"]
    BURN["`**Burn & Outlook**<br/>Rates, par %, forecast`"]
  end
  subgraph RENDER["sase Shared Renderers (Python)"]
    direction LR
    CHARTS["`**FiraCode Charts**<br/>Resample; Runway, Timeline, Burn`"]
    COMPOSE["`**Usage Composer**<br/>Overview, Drilldown, Markdown`"]
    CHARTS -->|"renderables"| COMPOSE
  end
  subgraph SURFACES["User Surfaces"]
    direction LR
    CLI["`**sase stats usage**<br/>CLI, Markdown, JSON`"]
    TUI["`**Admin Center TUI**<br/>Statistics › Usage`"]
  end
  REDUCE -.->|"proposed: burned_pp"| CHARTS
  BURN -.->|"proposed: par %"| CHARTS
  COMPOSE ==>|"full width"| CLI
  COMPOSE -->|"compact + clicks"| TUI
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class REDUCE,BURN,CHARTS focus
  class REDUCE proposed
  class BURN proposed
  class CHARTS proposed
  class COMPOSE,CLI,TUI outcome
  style CORE fill:none,stroke:#3B78C2
  style RENDER fill:none,stroke:#6B7280
  style SURFACES fill:none,stroke:#2E7D4F
```

*Caption: `sase-core` owns deterministic per-bin burn and cycle pacing so every frontend agrees; Python owns terminal-width resampling and FiraCode-safe chart composition shared by CLI, Admin Center TUI, and Markdown.*

### Phase 1 — `sase-core` Additive Wire Enrichment (Small, Non-Breaking)

Files in linked `sase-core` (`crates/sase_core/src/provider_usage/history/`):

1. **`wire.rs`:**
   - Add `#[serde(default)] pub burned_pp: f64` to `UsageStatsBinWire` (exact burn credited to that bin).
   - Add `#[serde(default)] pub cycle_elapsed_percent: Option<f64>` to `UsageStatsBurnOutlookWire` (`clamp((1 - (resets_at - now) / duration_seconds) * 100, 0, 100)` when live, `!reset_passed`, `resets_at > now`, and `duration_seconds > 0`).
   - Keep `PROVIDER_USAGE_STATS_WIRE_SCHEMA_VERSION = 1` unchanged (additive response fields only; Python `query_provider_usage_stats` returns a plain `dict` without exact-field rejection, matching how `burn` landed in `76402da3e1`).
2. **`reduce.rs` & `burn.rs`:**
   - Attribute each `BurnPoint` delta in `cumulative_burn` (and each hourly rollup delta in `rollup_burn`) to its owning bin in `bin_accs[idx].burned_pp`, so `sum(bin.burned_pp) == range_stats.burned_pp` identically across resets and rollups!
   - Sum `burned_pp` inside `coarsen_bins()`.
   - Populate `cycle_elapsed_percent` in `window_outlook()`.
   - **Recommended hardening (live-data bug):** Guard `classify_step` (or add a 1-sample lookahead filter in `cumulative_burn` / `load_series_range_input`) against **one-sample transient zero-bounce glitches** where `curr.used_percent == 0.0` shifts `resets_at` forward and the immediately following sample restores the exact prior `resets_at` (within `RESET_TOLERANCE_SECONDS`) and `used_percent >= prev.used_percent - EARLY_RESET_PP`. This eliminates `agy`'s phantom `+88%` burn spike on Dec 21 without masking genuine resets.
3. **Verify & ratchet:** Run `sase tool run check` in `sase-core`, add round-trip tests in `crates/sase_core_py/src/provider_policy/usage_stats_tests.rs`, and ratchet `sase-core-revision.txt` in `sase`.

### Phase 2 — Shared Chart Engine & Renderers in `sase`

Keep modules clean and under `toobig` limits by splitting chart primitives cleanly from layout composers:

1. **`src/sase/stats/render/usage_charts.py` (and optional sibling `_usage_charts_axis.py` / `_usage_charts_runway.py`):**
   - Replace `_choose_variant()` cliff-dropping with `resample_usage_bins(window, target_width)` reading canonical `window["bins"]` (falling back to `bin_variants` if `bins` is absent in old test fixtures):
     - Narrowing (`len > target_width`): merge contiguous buckets (`max(peak)`, `min(min)`, `last(last)`, `sum(burned_pp)`, `sum(reset_count)`, `any(exhausted)`, `all(pre_history)`).
     - Widening (`len < target_width`): distribute bins cleanly across `target_width` columns (`src = col * n // target_width`), emitting reset markers only on the first column of a reset bin and prorating `burned_pp` smoothly across stretched columns (or keeping bin-rate invariant in `%/day`!).
   - Implement the five FiraCode-native primitives:
     - `usage_runway_bar(window, ctx, *, width, now_ts, provider)` — eighth-block `█` + `┃` par + `▒` projected + `░` headroom.
     - `usage_timeline_lane(bins, ctx, *, rows, provider, warn_percent, critical_percent, forecast=None)` — smooth `▁..█` eighth-block area with non-colliding thresholds, distinct `pre_history`/`gap`/`exhausted`/`reset`, and optional Drilldown `║ Forecast` tail.
     - `usage_burn_activity_strip(bins, ctx, *, scale, provider, sustainable_per_day)` — 1-row aligned Flow strip with shared robust scale and pace-relative highlighting.
     - `usage_burn_velocity_chart(bins, ctx, *, rows, provider, sustainable_per_day)` — 4-row linear `%/day` Flow histogram with horizontal `┄` sustainable-rate line.
     - `usage_time_axis(bins, ctx, *, span_seconds, live, forecast_width=0, reset_ts=None)` — local-timezone aligned X-axis ticks (`HH:MM` for `≤ 48h`, `Mon DD` for `3d–90d`, `Mon YYYY` for `> 90d`, `Now` pinned flush right).
   - Keep `usage_sparkline()` upgraded to use `resample_usage_bins()` (preserving clean 1-row sparklines for Drilldown's `Windows` table and Markdown).
2. **`src/sase/stats/render/usage_overview.py`:**
   - Accept `compact_header: bool = False` (used by Admin Center TUI to drop the duplicate title line).
   - Evict the cramped `Trend` column from `_provider_table()`; add `Resets in` and `Cycle Runway` (on live ranges) alongside compact multi-period `Burn rate`.
   - Render dedicated full-width **Usage Over Time** (aligned 4-row small-multiples, 3-row when `> 6` windows) and **Burn Activity** (aligned 1-row Flow strip) panels below the table, sharing one exact column grid and attaching `Style.from_meta({"usage_provider": provider_id})` + `▸` highlight to every lane.
   - Add dedicated narrow (`< 76` cols) stacked layout so no column ever crops the latest buckets or wraps reset ticks.
3. **`src/sase/stats/render/usage_drilldown.py`:**
   - Upgrade `_windows_table()` with `Resets`, 1-row `Trend` sparkline, and `Outlook`.
   - Replace the single full-block hero chart with synchronized **Allowance Used & Forecast** (8 rows CLI / 6 rows compact TUI + `║ Forecast` tail) stacked directly above **Burn Velocity** (4 rows + `┄` sustainable rate) on one shared X-axis.
   - Add inline 12-cell horizontal eighth-block utilization bars inside `_cycle_ledger()`.
4. **`src/sase/stats/render/usage_markdown.py`:**
   - Add `Resets` and `Par / Proj` context to Markdown tables and pair `Usage (% used)` with `Burn Activity (Δ%)` inside the fenced chart block.

### Phase 3 — Admin Center TUI Polish, Docs, Legends, and Verification

1. **`src/sase/ace/tui/modals/statistics_pane_usage.py`:**
   - Pass `compact_header=True` into `render_usage_stats()`.
   - Verify `on_click` (`usage_provider` / `usage_window`) works on both table rows and the new chart lanes with zero extra I/O (`tui_perf.md`).
2. **Legends, Help Modal, and Docs (`ace.md`):**
   - Update `USAGE_REPORT_LEGENDS` in `src/sase/stats/registry.py`, `_usage_methodology_text()` in `src/sase/ace/tui/modals/_statistics_help_modal_methodology.py`, and `docs/reference/providers/usage.md` to document Cycle Runway (`par`, `projected`), eighth-block Usage Over Time (`pre_history` vs. gap, reset vs. cap hit), and Burn Activity / Velocity.
3. **Tests & Visual Snapshot Verification (`tui_screenshot.md`):**
   - Unit-test width resampling (narrowing, widening, pre-history preservation, cap-hit preservation, dense-reset suppression), threshold non-collision, narrow `56`-col non-cropping, ASCII fallback, and `_assert_firacode_safe` in `tests/stats/test_render_usage.py`.
   - Update synthetic fixtures in `tests/ace/tui/visual/_ace_config_center_statistics_usage.py` (including `burned_pp` and `resets_at` so all three charts render realistically in goldens).
   - Regenerate and visually inspect the 3 Usage PNG goldens (`overview_120x40`, `drilldown_120x40`, `cold_start_narrow_90x30`) with `just fix-tui-screenshots`, proving host-independence via `TZ=UTC just fix-tui-screenshots --check`, and run `sase tool run check`.

---

## Acceptance Matrix

| Scenario | Required Observable Outcome |
| --- | --- |
| **`sase stats usage -r 24h` (200+ cols, `image-1.png` repro)** | Compact Summary + Cycle Runway table shows all 5 providers with reset countdowns, `█┃▒░` pacing bars, and multi-period burn rates; full-width `Usage Over Time` (4-row eighth-blocks, 32 levels, Y-axis `100%/50%/0%`, local `HH:MM` X-axis) fills 100% of panel width; `Burn Activity` aligns column-for-column below, immediately surfacing `grok`'s `+26%` burst vs. `claude`'s steady climb vs. `agy`/`muse` idle stretches. |
| **`sase stats usage -r 7d` at 80 cols & 56 cols** | Zero right-side cropping of latest data (`·····`-only bug eliminated); zero multi-line wrapping of reset ticks in `-g session`; clean narrow stacked fallback below 76 cols. |
| **`sase stats usage -r 7d -p claude` (Drilldown)** | `Windows` table shows 1-row sparklines + `Resets` + `Outlook`; 8-row `Allowance Used & Forecast` shows non-colliding `90%` & `75%` rules, solid red `100%` plateau without fake `│││││` resets, single crisp `┆` reset on Dec 19, and `║ Forecast` hitting `▲ 100%` before Dec 26; 4-row `Burn Velocity` below shares the exact history X-axis with a `┄ 13%/day` sustainable-rate line; `Reset Cycles` shows inline utilization bars. |
| **Admin Center `Statistics → Usage` (`120×40` TUI)** | All 5 providers + Cycle Runway fit cleanly above the fold; `j`/`k` highlight syncs across table and chart lanes in-memory (`p95 < 16 ms`, zero disk I/O); clicking a chart lane drills into that provider; all glyphs native `FiraCode` (`0.6154em`, zero Braille); PNG goldens pass `TZ=UTC` check. |
| **Edge cases (cold start, past range, dense 5h resets, pre-ratchet core, ASCII)** | Cold start renders live `Cycle Runway` and collapses empty history charts; past ranges omit live forecast/par; 5h windows over `7d` suppress per-bin reset clutter in favor of `N resets` gutter count; missing `burned_pp` degrades gracefully; `--no-color`/ASCII passes pure `<128` assertion. |
