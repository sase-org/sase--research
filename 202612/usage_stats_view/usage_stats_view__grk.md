---
title: "Usage statistics: allowance now, history beside the snapshot"
description: "Design for the Statistics Usage view and sase stats usage. Each allowance window stays its own series, the chart never invents a sample, and recorded tokens stay labeled as tokens."
---

# Usage statistics: allowance now, history beside the snapshot

The Usage view is worth building. It should be a Statistics surface for subscription allowance, with a matching `sase stats usage` command on the same loader. The useful version has three layers that do not pretend to be one number: the current windows, a per-window allowance history that starts when the feature ships, and a clearly labeled token series for the selected range. A chart that merges windows, paints a missing sample as zero, or calls token burn "usage" would be worse than no view.

This is a design recommendation for `^usage-stats-view` in `~/bob/sase.md`. The fuzzy Statistics selector it depended on has landed. Digits `1`–`9` already name the nine existing views, and `0` inside an empty picker is free.

## What the task asks

The task is in progress and unblocked:

- Add a Usage view to the Statistics sub-tab.
- Give it a useful graph of the usage trend for enabled providers over the selected time range.
- Add `sase stats usage` on the same logic.
- Support drilling into one provider, and drop drilldown if no detail is actually useful.

The note does not say which "usage" it means. SASE already uses that word for four different things.

## What already exists

| Surface | Question it answers | Time |
| --- | --- | --- |
| Header cluster and Launch Control `u` / Providers · Usage | What remains in the windows the indicator chose to show, and is the collector healthy? | Current snapshot |
| `sase usage list` | Same snapshot, every retained window, no indicator hiding | Current snapshot |
| Statistics → Providers | How many runs, what success rate, what mean runtime, by provider, model, and effort | Range totals, no chart |
| Statistics → Perf, grouped by provider | Token totals, latency, errors | Range totals from telemetry, no token chart |
| Statistics → Macros, By Usage | Which macros launch prompts referenced | Range totals |
| Statistics → Footprint | Which product surfaces were used | Separate census |

The docs already separate these. Subscription usage is "a machine-local view of provider allowance windows" and "current state, not a history of every sample" (`docs/reference/providers/usage.md`). Token counts are a different pipeline: `usage.json` on the agent run, plus `sase_llm_input_tokens_total`, `sase_llm_output_tokens_total`, and `sase_llm_cache_read_tokens_total` when telemetry is on (`docs/contribute/llm-invocation.md`). A usage window's percentages are independent of every other window. They overlap, and they are not added, averaged, or otherwise merged (`glossary:usage-window`).

The live cache on this machine, from `sase usage list --json`, is five providers and ten windows, all with collection status ok:

- agy: `3p-5h`, `3p-weekly`, `gemini-5h`, `gemini-weekly`
- claude: `weekly`, `weekly:claude-fable-5`
- muse: `session`, `weekly`
- codex: `codex:primary`
- grok: `included_weekly`

Claude's five-hour window is not in the cache right now. The view has to render the windows the store actually retains. Antigravity's four family-scoped windows, and Claude's separate Fable window, are why a provider drilldown earns its place and why one percent per provider does not.

The Rust store matches the docs. `ProviderUsageStoredProviderWire.windows` is one `ProviderUsageStoredWindowWire` per key. `record_provider_usage_observation` merges into that map and rewrites `llm_provider_usage.json`. The state struct denies unknown fields. There is no sample series to query. The header reads this file often; growing it would slow a hot path.

Telemetry can already draw a time series, and it is the wrong store for allowance. `telemetry.query_range` returns bucketed counter sums for a year of hourly rollups, and the token counters are labeled by provider only. Telemetry is the debug and health store. It can be disabled. It has no project label and no model label. Codex does not emit `usage.json` at all, and Grok's token counts are best-effort. Perf already warns that its counts are not comparable with the run index, and it marks the project chip **not applied**.

The Statistics loader, registry, envelope, and runner chart are the right presentation machinery. `sase stats` implements only `project` and refuses unknown views with "There are no stubs." Adding `usage` is a real command. The other eight reserved `cli_name`s stay unimplemented.

## Critique

The job is real. The header answers "what is left on the windows I chose to pin." It does not answer "is this weekly window falling inside its own period, and which of agy's four windows is the one that matters." Statistics already owns the range control, the picker, and the shared CLI loader. Usage belongs there.

The task as written is a presentation task sitting on a missing dataset. A trend over `7d` or `30d` cannot be read out of a snapshot that keeps one observation per window. Three tempting shortcuts fail:

- Repeating today's remaining percent across the range draws a history that never happened.
- Plotting one line per provider merges windows the glossary forbids. On this machine that would mix agy's Gemini week with its third-party five-hour window, and Claude's all-model week with Fable.
- Relabeling the existing Providers view, or Perf's provider token totals, as Usage answers a different question and collides with names people already use.

Drilldown is justified, and model drilldown is not, yet. The useful detail is the set of windows, each with its own meter, reset, freshness, and series. Models are not on the token counters. `usage.json` has them, and walking every agent directory from the Statistics worker is the kind of unbounded read the TUI performance rules exist to prevent. Leave models out until the agent stats index carries them.

I would not put the chart in Launch Control's usage modal. That modal's job is the cache and the probe. It has no range chrome. I would not wait to ship the view until a week of samples exists. The current windows and an honest pace line are useful the day the log starts. I would also not hang allowance history on telemetry. Product history should not disappear when `telemetry.enabled` is false, and it should not share a store whose own follow-up is "fix `sase telemetry`."

Governing constraint: shared numbers belong in `sase-core` (`decisions:rust-core-required`). The TUI and `sase stats usage` must call one loader. The loader calls existing bindings for the snapshot and for token ranges, and a new binding for allowance samples. Python renders.

## Adjustments to the requirements

These are deliberate changes to the task as written.

1. **Usage means allowance windows, plus a separate token series.** The view is named Usage. Its caption says allowance. Token totals are titled "Recorded tokens" and are never the allowance number.
2. **The graph requires a new sample log.** The current file stays the snapshot. History starts at the first sample after ship. There is no backfill and no synthetic line.
3. **The big percent is now. The range scopes the charts.** A `24h` range must not look like the weekly window was consumed today. The card is labeled now. The sparkline and the token panel are the only range-scoped pictures.
4. **The project filter does not apply.** Allowance is account-wide. Token counters have no project label. Follow Perf: leave the chip visible and mark it **not applied**. `sase stats usage -p` is a provider, matching `sase usage list -p`, and the help says so in the first screen.
5. **Drilldown is per window, not per model.** Enter opens the highlighted provider. Backspace returns. No model table in this version.
6. **Show every retained window.** Do not apply the header's `always` / `never` / threshold policy. Muse's session window stays hidden in the header and visible here, which is what `usage_windows_report()` already does.
7. **No new keybindings, no new config keys, and no renumbering of digits `1`–`9`.** Pane-level `0` keeps opening the picker. Inside an empty picker, `0` jumps to Usage. That is the `00` sequence. `g` stays a no-op on this view because there is no grouping.
8. **Pace is shown only inside one reset period.** A rate that crosses a reset is omitted. A flat or rising remaining percent says "not depleting in this period" once there are enough samples.

## Recommended solution

### The screen

Overview, top to bottom:

1. **Provider cards**, in provider-name order, the same order as the header. Each card is the runner-summary pattern: provider mark, plan, collector badge, and one large remaining percent for the anchor window. The anchor is the `weekly_all` window chosen by the same ordering as `_ordered_provider_entries` in `src/sase/ace/tui/widgets/_provider_usage_indicator.py`: the `weekly_all` entry with the lowest window key, then the other windows by key. If `usage_windows_report()` does not currently expose `weekly_all`, add that flag to the shared row instead of re-deriving it in the widget. When no window is `weekly_all`, the card leads with the first key-sorted window and prints that window's compact name. It does not invent an anchor.
2. **Chips for the other windows** on the same card, using `format_usage_compact_name` and the header's middle-dot join. The chips are independent readings. They are not summed into the large number.
3. **An allowance sparkline under the anchor**, scoped to the Statistics range. One muted series, so the shape stays readable and the large number carries status. Color that number with `usage_percent_color` for the active theme. Exact `0%` uses the header's inverted red. Stale or unknown-age numbers use `usage_neutral_color` and stay out of the fresh sparkline. A missing history renders the telemetry empty-state voice: the cards still show now, and the sparkline slot says that allowance history starts with the next stored sample.
4. **Recorded tokens**, one row per eligible provider, same provider color every time via `categorical_color`. Input and output are the spent series. Cache-read is its own figure and is never folded into spent. A provider with no token events, Codex today, says "no token events" instead of drawing a zero. If telemetry is off, this panel is one empty state and the cards remain. A dim extra row appears only when telemetry recorded tokens for a provider outside the eligible set, so that work stays visible without looking like an allowance.
5. **Footer** in the runner-chart voice: range label, bucket size, "account-wide · project filter not applied", "windows are not added."

A narrow terminal stacks the cards and then the token panel, the way Runners already switches to `_runners_stacked`.

Provider drilldown replaces the card row with one block per window, in the same order:

- Meter, compact name, scope, remaining text, reset countdown, age, freshness, source, attention.
- That window's own allowance chart for the range. A reset whose `resets_at` falls inside the range is a tick labeled reset, and the line breaks there. The sawtooth is the story. It is not smoothed.
- Token split for that provider only: in, out, cache-read.
- Collector health when the probe streak is degraded or failing: streak, failing-since, last success. This explains a flat or missing line.
- An active `usage_limit` disable, with its expiry, when one exists. That connects the chart to routing without becoming a second Launch Control.

`j` / `k` move the highlight. Enter opens. Backspace returns. `r` refreshes. `t` / `T` and `c` keep the existing range controls. `p` / `P` still move the Statistics project chip and the caption keeps saying the chip is not applied. `m` stays gated to Macros.

### The chart rule

```mermaid
---
title: "When may a window percent be drawn?"
accTitle: "Window percent drawing rule"
accDescr: "Combining windows is not drawn. One window with a stored sample is drawn as its own series. A bucket with no sample is a gap, not a zero."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 200
---
flowchart TD
  Q2{{"`**Combining windows?**`"}}
  Q3{{"`**Sample in bucket?**`"}}
  REFUSE["`**Do not draw**<br/>Windows stay independent`"]
  DRAW["`**Draw that window**<br/>One series, one key`"]
  GAP["`**Leave a gap**<br/>Missing is not zero`"]
  Q2 -->|Yes| REFUSE
  Q2 -->|No| Q3
  Q3 -->|Yes| DRAW
  Q3 -->|No| GAP
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q2,Q3 decision
  class DRAW,GAP outcome
  class REFUSE risk
```

Draw a window percent only for one window with a stored sample in that bucket. Combining windows is refused, and a missing sample stays a gap rather than a zero.

Each arrow is that question's answer, and one path is taken. Rendered with Mermaid CLI 12.0.0 at 617.6 × 540 px, fit 100%.

If the quantity is not a window percent, the only other series this view draws is recorded tokens for one provider, labeled as recorded tokens. A bucket sum is the counter delta telemetry already stores. A run count, a success rate, a merged percent, and a dollar estimate are not drawn.

Bucket size follows `bucket_seconds_for`: one hour when the range is 48 hours or shorter, otherwise one day. Inside a bucket, the point is the last fresh sample. If `resets_at` changes inside the bucket, the bucket emits two points and the line breaks. Stale samples are not fresh points.

Pace sits on the anchor in the overview and on the focused window in drilldown. It requires samples that share one `resets_at` and cover at least 30 minutes. The states are `depleting`, `flat`, `insufficient`, and `reset_crossed`. Only `depleting` prints a time-to-empty, from remaining percent divided by the used-percent rate. `flat` prints "not depleting in this period." The other two omit the rate. Grok's verified empty-period shape is already classified as zero used; the card shows the collector diagnostic the store already recorded, so a flat zero is explained by that text.

### The sample log

Add a sibling of the snapshot, owned by `sase-core`, written from `record_provider_usage_observation` after an accepted change. Do not add fields to `llm_provider_usage.json`. The header, `sase usage list`, and Providers · Usage keep reading the snapshot only.

Append a sample when the window's `resets_at` or account generation changes, when used percent moves by at least one point, or when 15 minutes have passed since the last stored sample for that provider, account generation, and window key. An `Unchanged` store write appends nothing. Each sample carries provider, account generation, window key, observed time, used percent, remaining percent, `resets_at`, freshness, and scope.

The query binding takes the Statistics range and returns, per window, the bucketed points above. Absent points are JSON null, not zero. Samples older than 400 days are dropped by compaction when the file crosses a size threshold. Compaction does not run on the header path, and the Statistics load stays on the existing off-thread statistics worker. A year of hourly points for this machine's ten windows is small. The bound matters for `all`, which otherwise means "since the log started, up to 400 days." The footer says when the log starts, the way Perf says how far its logs actually go.

Pin `sase-core-revision.txt` when the Python loader starts calling the binding.

### Registry, CLI, and JSON

Append one spec. Do not insert it in front of Overview.

- `id`: `usage`
- `label`: Usage
- `glyph`: `▣`
- `cli_name`: `usage`
- `keywords`: `quota`, `limits`, `windows`, `allowance`, `capacity`, `subscription`, `burn`, `depletion`
- description: current allowance for each enabled provider, a per-window history, and recorded tokens over the range
- legends: Now, Window, Pace, Recorded tokens, Gap, Account-wide

`▣` reads as a meter. A rising-chart glyph would point the wrong way, because the number that matters is remaining capacity. Map `"usage": "0"` in `STATISTICS_VIEW_DIGIT_MAP`. Leave `1`–`9` alone. `select_view` stays `v,0`.

`sase stats usage` options, alphabetical, each long option with a short alias:

| Option | Meaning | Default |
| --- | --- | --- |
| `-f`, `--format` | `json`, `markdown`, or `rich` | rich |
| `-j`, `--json` | shorthand for JSON | off |
| `-p`, `--provider` | provider id, repeatable, same resolver as `sase usage list -p` | every eligible provider |
| `-r`, `--range` | the Statistics range grammar | `7d` |
| `-w`, `--window` | window key, repeatable | every retained window of the selected providers |

An unknown `-p` exits 2 and says that this flag is a provider, listing the eligible ids. A project name fails that way on purpose. There is no `-g` and no project flag. Rich output uses the ten-bucket colors and the sparkline. Markdown uses the same plain sparkline as project pace. JSON uses the shared envelope with schema `sase.stats.usage` and schema version 1. `data` has `project_filter_applied: false`, `history_started_at`, collection and telemetry flags, and one provider object per row. Each provider names `anchor_window_key` and lists `windows` and `tokens`. There is no summed-percent field. `pace_state` is the enum above.

The TUI branch in `load_statistics_view` follows the Projects and Footprint special cases and calls `sase.stats.usage.load_usage_stats`. The CLI handler calls that same function. Rendering stays in a Statistics pane module next to the runner chart, using `sparkline` and the runner plot's gap and axis habits. The loader does not stat or parse the sample log on the UI thread, and it does not glob agent `usage.json` files.

### Tests that hold the rules

- Two windows on one provider never produce a combined percent, and the JSON object has no sum field.
- A bucket with no sample is null, including a leading gap before `history_started_at`. An observed `0%` is a point.
- A `resets_at` change breaks the series. Pace is `reset_crossed` across that boundary and `depleting` only inside one `resets_at` with at least 30 minutes of decline.
- Stale points keep a neutral now-reading and are absent from the fresh series.
- The card's remaining text for the anchor equals `usage_windows_report()` for that window.
- Muse's session window is present even when the header indicator hides it.
- Changing the Statistics project filter does not change the payload.
- `sase stats usage -p sase` exits 2 and names the provider flag.
- Digits `1`–`9` still map to the current nine views, and `usage` maps to `0`.
- With telemetry disabled, token rows are the empty state and allowance cards still render.
- A provider with no token events is distinct from a zero bucket.
- The header read path does not open the sample log.

### Docs

`just fix` regenerates `docs/reference/cli/stats.md`. Hand-edit two reference pages, because both currently hardcode the old world:

- `docs/reference/providers/usage.md`: the snapshot remains current state; Statistics Usage and `sase stats usage` read the sample log; history starts at first sample; windows stay independent.
- `docs/reference/tui/machines-and-tools.md`: nine views becomes ten; inside an empty picker, `0` jumps to Usage and `1`–`9` stay as they are; the project chip is marked not applied, in the same sentence shape Perf already uses.

No guide page. This is a reference behavior, not a new tutorial.

### What this version leaves alone

Model tables, price estimates, backfill, a config surface for retention, new keybindings, the header's indicator policy, the hot snapshot schema, telemetry as a product store, and the other eight `sase stats` views. Those views get commands when they have their own loaders, which is the rule the CLI already states.

## Recommendation

Ship Usage as the tenth Statistics view and as `sase stats usage`, on one loader. The hero is the current anchor window for each eligible provider, colored and ordered like the header, with every other retained window as its own chip. The range chart is a per-window sample log in `sase-core`, with gaps where samples are missing and a break at each reset. Recorded tokens sit underneath, labeled as tokens, from the existing telemetry range query. Pace is a single-period rate or it is omitted. Drilldown is that provider's windows, collector health, and disable expiry. The project chip stays on screen and is marked not applied.

That is the version that is intuitive, because now and history are different labels; reliable, because it refuses a merged or invented percent; and beautiful, because it reuses the runner cards, the ten-bucket capacity palette, and a quiet sparkline instead of a new visual language.
