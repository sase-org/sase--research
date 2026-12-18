# Usage in Statistics — when did a provider run low?

Independent design study · cdx · December 18, 2026 · `sase.md#^usage-stats-view`

**Build it.** The most useful question is “Which allowance ran low this week, when, and did it recover?” A current reading of 91% can hide an exhausted session earlier this morning. A graph that preserves the low and a detail view that identifies its time would change how I schedule a long job. A second live usage dashboard would add little.

The expensive part is retaining trustworthy observations. The existing collector overwrites current state. **There is no week of allowance history to plot on launch day.** I would fund the recorder and graph together. If the real question is “Which models did my agents use most?”, improve the existing Providers view instead. That question has a different data source and a much smaller implementation cost.

## What I would keep and change

The Bob task requests a Usage view under Statistics, an equivalent `sase stats usage` command, an overview graph over the selected range for enabled providers, and provider drilldown if it earns its place. The prerequisite `^stats-fuzzy-views` is checked off in Bob and the picker is present in the checkout.

| Decision | Proposed interpretation or adjustment | Reason |
| --- | --- | --- |
| Keep both surfaces | One read-only historical report, with keyboard navigation in the TUI and a provider argument in the CLI | Scripts and people should see the same lows, missing samples and timestamps. |
| Clarify “usage” | Plot **percentage of subscription allowance left**, with the subtitle “Provider allowance over time” | This matches the header and Launch Control. Runs, tokens, costs and SASE feature adoption answer different questions. |
| Change the unit of the graph | Group by provider, draw one strip per independent window | A five-hour pool, a weekly pool and a model-specific pool can all apply to one request. Adding or averaging them invents capacity. Even following the lowest window changes the identity of the line. |
| Define “enabled” | Start with providers eligible for usage collection on this machine today. Keep temporarily unavailable history discoverable. | A routing disable often happens precisely when the history matters. Header visibility is a separate preference. |
| Keep one level of drilldown | Show the low in context, recovery evidence and gaps for each window | It explains why a healthy latest reading can coexist with an alarming chart. |
| Add limits to the promise | Local observations only, up to 90 days by default, with explicit gaps and a way to turn recording off | There is no basis for attributing changes to a project, estimating spend or promising complete historical coverage. |

The product boundaries are already clear in `docs/reference/providers/usage.md`, `docs/reference/tui/launch-control.md` and `src/sase/stats/registry.py`. Keep `sase usage list` and Launch Control → Providers · Usage for **now** and `sase usage refresh` for an explicit probe. Statistics → Providers already describes **runs**, and Footprint describes feature adoption. Use **Usage** as the requested short picker name and put *allowance* in the caption and CLI help.

This distinction also exists upstream. OpenAI documents separate [rate-limit windows and daily token activity](https://learn.chatgpt.com/docs/app-server#6-rate-limits-chatgpt). The latter cannot reproduce the former. Percent left behaves like a [gauge](https://prometheus.io/docs/concepts/metric_types/), which can move in either direction. A rise can reflect a reset, a rolling allowance, a correction or a changed plan. A drop can include activity from another client. Neither change identifies the responsible agent.

## The experience

### A glance across the week

Illustrative data, with a subset of windows shown. The layout uses 76 terminal cells at its widest. Dates are local to the configured SASE timezone.

```text
Usage ▾   ◀ 10/10 ▶     Last 7 days  ·  This machine  ·  Dec 11–18 EST
Allowance left                       Lowest seen per 6h  ·  older → newer

  Provider  Window          Last   Low   Dec 11                Dec 18   Seen
  agy       Gemini 7d        58%   58%   ████████▇▇▇▇··▇▇▆▆▆▆▆▆▆▆▅▅▅▅     2m
            3P 7d            42%   12%   ▄▄▄▃▃▃▂▂▂▂▁█··█▇▇▇▆▆▆▅▅▄▄▄▄▄     2m
› Claude    Week · all       36%   36%   █▇▇▇▇▆▆▆▆▆▆▆▅▅▅▅▅▄▄▄▄▄▄▄▄▃▃▃     1m
            Session          91%    0%   ▆▄█▆▄▇▂█▆▂▆▇▅▆▅▇█▂▂▆▇▃▇▆▇█▄×     1m
            Week · Fable     79%   79%   ··············████████▇▇▇▇▇▇     4m
  Codex     7d               15%   15%   ▇▆▆▆▆▆▆▅▅▅▄▄···▄▄▃▃▃▃▂▂▂▂▂▂▂   14m*
            5h               65%    6%   ▆▄▆▃▆▆▆▃▄▆▁▄···▄▆▅▆▅▆▄▄▂▁▅▅▆   14m*
  Muse      No observations in this range

  × 0% left   · no sample   * stale   ▁ low → █ high
  ↓ ↑ provider    Enter details    t range    ? definitions
```

Read the Claude group. The session reached zero, while the shared weekly allowance stayed above a third. The session recovered to 91%. The last chart cell is still `×` because that six-hour interval contained the low. The gap in both Codex rows is visible even though the machine has newer numbers. No point is drawn for Muse.

**Why show the low in each cell?** Consider observations of 34%, 0%, 96% and 91% in the same interval. The last sample hides exhaustion. The mean is 55.25% and also depends on when probes happened. The lowest observed value preserves the incident. Its cost is that one brief dip can dominate a long interval. Always label the interval and low, pair it with Last, and provide the actual observations around the low. Longer or more densely sampled intervals have more chances to catch a dip. Never turn the strips into a reliability ranking.

Use aligned [small multiples with common axes](https://service-manual.ons.gov.uk/data-visualisation/chart-types/small-multiple-charts). Keep the same left edge, time boundaries and 0–100% scale across every row. A provider that never exceeds 12% left should never get a tall bar. A stacked graph implies a shared total. A multi-colour line chart asks the reader to untangle several coincident resets. A single weekly line per provider would miss the session incident above.

### Enter on Claude

```text
Usage  /  Claude                     Dec 11 12:00 – Dec 18 12:00 EST
Session · Claude product             91% last     0% low     11:59 last seen
  Low   ▆▄█▆▄▇▂█▆▂▆▇▅▆▅▇█▂▂▆▇▃▇▆▇█▄×    6h per cell

  Dec 18   09:55     34% left    probe
           10:02      0% left    stream    reset reported for 10:30
           10:34     96% left    probe     next observation
           11:59     91% left    probe     last in range

  28/28 cells sampled   ·   longest silence 32m   ·   probe + stream

Week · all      36% last    36% low    Dec 18 11:59
Week · Fable    79% last    79% low    Dec 18 11:56    partial history

  ↑ ↓ window    Backspace providers    c custom range
```

These are selected observations. Show the preceding point, the most recent occurrence of the minimum, the following point and the last in range. Deduplicate identical rows. Here the provider reported a 10:30 reset and SASE next saw 96% at 10:34. We cannot say exactly when it recovered or that it was unavailable for 32 minutes. Label the reported reset separately. Show an absolute date when a row crosses midnight, and an offset for ambiguous local times.

This is the case for drilldown. The existing live modal already has plan, status, reset and health. History adds **which window, exactly when, and what was observed next**. Start on the window with the lowest observed remainder, label its scope prominently, and show every other window with a directly selectable summary. Keep the same range and scale. In the CLI print the same detail blocks for each window of the requested provider. For a single sample, use “One reading · no trend yet” and its timestamp. Omit nonexistent neighbours and avoid presenting one number twice.

### Interaction and visual finish

- Append `usage` to `STATISTICS_VIEW_SPECS`. Leave the existing 1–9 shortcuts alone. Zero opens the picker from the pane and stays literal inside it. From Overview, `[` reaches the new last view in one key. From anywhere in Statistics, `v` `u` `Enter` works. In a synthetic ten-view catalog I ran the checkout’s actual `search_statistics_views` with the installed Rust matcher. `u`, `usage`, `quota` and `capacity` each ranked Usage first from all ten starting views. `provider` still led to Providers from the tested Providers context. Add `allowance`, `remaining`, `resets`, `subscription` and `windows` as keywords too. Preserve Last and cancel behaviour.
- Keep navigation stable. One stop per provider at the top level, then one per window inside. Use the existing `next_row`, `prev_row`, `open_row` and `drill_up` actions. Defaults are `j`/Down/Ctrl+N, Up/Ctrl+P, Enter and Backspace. Footprint reserves `k` for Keep. Let the help and hints reflect configured keys. Keep Esc for the containing screen. Backspace restores the provider, viewport and range. Keep selection by stable ID across refreshes, falling back explicitly if that ID disappears. A row click should select and open the same target.
- Keep `t`/`T`, `c`, `r` and `?`. Here `r` **rereads local data**. Say “This machine · all projects” in the scope area, disable project and grouping actions, preserve the user’s project filter for their return, and explain that subscription capacity may be shared with other machines. If showing a saved project name, use the display snapshot per `decisions:project-labels-never-keys`.
- Use one quiet surface. Keep the Statistics accent for the selected group and a visible `›`, right-align numbers, and use restrained single-colour bars. Reserve the existing dark/light usage badge palette and its matching background for fresh readings. Mark stale or unknown age with neutral text and a word or key. Do not paint an old low as a live emergency. Follow [W3C guidance on colour](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) with redundant glyphs, numbers and labels.
- Give the chart width before adding columns. At 100+ available cells add **Low at**. Around 76 cells use the layout above. Below that, wrap at the group level, keep the same time axis across groups and move the chart to its own line. For very narrow consoles keep a numeric list and put the graph on a separate short line. Never truncate two different scopes into identical labels. Rich cell width, including wide characters, determines layout. Plain ASCII can use `?` for missing, `0` for empty and `1`–`8` for ascending positive levels. Markdown should preserve the legend, aligned strips and absolute times in a fenced block.

```text
› Claude   ·   lowest seen per 6h
  Session    Last 91%    Low 0%    1m ago
  ▆▄█▆▄▇▂█▆▂▆▇▅▆▅▇█▂▂▆▇▃▇▆▇█▄×
```

### The CLI contract

```sh
sase stats usage
sase stats usage -r 24h
sase stats usage -p claude -r 2026-12-11..2026-12-17
sase stats usage --provider codex --range 30d -f markdown
sase stats usage -r all -j
```

Adopt `-f/--format {json,markdown,rich}`, `-j/--json`, `-p/--provider` and `-r/--range`. Rich and 7d are the defaults. Follow `sase usage list -p` for the provider spelling. An explicit provider opens detail, and repeated selectors print separate details in first-request order after deduplication. Use canonical registered IDs with completion, accept exact retained IDs for removed plugins, and reject typos. Avoid a second command for details. No project filter, fetch, probe, login, raw SQL or vendor options.

Reuse the versioned Statistics envelope in `src/sase/stats/envelope.py`. Set `schema` to `sase.stats.usage`, `schema_version` to 1. Include `generated_at`, `machine`, runtime and metric policy versions, timezone, requested and effective range, provider selectors, and explicit coverage limits. JSON always contains per-window facts and canonical time bins, independent of terminal width and colour. Example paths for consumers are `.data.providers[].windows[].low.observed_at` and `.data.providers[].windows[].bins[].sample_count`. Missing readings are `null`. No ANSI, raw context identifiers, prompts or collector payloads.

Return 0 for a valid report including no observations or a clearly marked partial result, 2 for bad arguments including conflicting format flags, and 1 for a failed report read or missing binding. Keep errors off JSON stdout. Match the distinction in `src/sase/main/stats_handler_project.py`. Add the parser, examples, `ValueKind.PROVIDER`, group metavar, dispatch and unknown-view message in `src/sase/main/{parser_stats,stats_handler}.py`. A registry `cli_name` alone does not implement a command. This checkout only dispatches `project`.

## The measurement contract

### Who appears

Take a single worker-side snapshot of `eligible_usage_providers()` from `src/sase/llm_provider/usage/_refresh_eligibility.py`. Its contract considers registration, picker visibility, probe capability, executable readiness, configuration or credential evidence, and global and provider collection switches. Reuse that decision. The TUI header’s `indicator` rules can hide collected windows, including Muse’s session. They must never filter history.

1. Show every currently eligible provider, sorted by stable ID, including a no-samples row. Within each provider, put broad scopes first, then explicitly scoped and unknown ones, with deterministic period and key ordering. Use provider display names where available. Shorthand such as agy and 3P in the mockup expands to Antigravity and Claude/GPT in detail. Preserve window identity even when display labels change.
2. Under a separate **History only** heading show non-hidden providers with in-range samples whose collection is allowed but who are no longer probe-eligible. This covers a missing executable or a passive-only collector. Mark them as outside today’s eligible set. A model routing disable alone changes neither list.
3. Respect global and provider collection opt-outs. Omit hidden, removed and explicitly opted-out providers from automatic discovery. Allow explicit `-p` access to their retained local data with a status label and no new collection. If collection is globally off, explain that fact and how to inspect retained readings. Distinguish a failed registry lookup from an empty registry. The report cannot reconstruct the historical enablement schedule.

### What a point means

| Term | Rule |
| --- | --- |
| Series | One machine, provider, observed account context generation, canonical window key and compatible scope/period. Separate changed identities. Use structured applicability, including unknowns. A reset within the same kind of window remains in the same row. Use the classified period, so a 28-day and 31-day monthly pool can match, but a slot moving from five hours to weekly splits. |
| Sample | An accepted, normalized window reading at its own `observed_at`. Preserve raw `used_percent`, source, vendor state, optional duration, period start and reported reset. A later observation with the same value is useful evidence of coverage. |
| Last | Most recent eligible reading inside the selected range, never a later live value. For a past range show the observation timestamp. For ranges ending now, show age. Qualify stale, unknown-age, superseded and reset-passed readings. |
| Low | Smallest observed `remaining_percent`. On ties choose the most recent timestamp. Derive remaining via core, floored at zero. Keep overage separately. A positive remainder below 1% must display `<1%`. A rejected state remains distinct from 0%. |
| Graph | One minimum per time bin per series. Missing = `·`, 0% = `×`, positive = glyph number `ceil(8 × left / 100)` from `▁▂▃▄▅▆▇█`. Use raw precision for mapping and comparisons. |
| Evidence | First and last sample times, distinct sample count, bins containing a sample out of displayed bins, source mix, and longest silence. Measure silence between adjacent points and at the range edges, labelling leading and trailing gaps. Never call filled cells “uptime”. |

Keep `Last` historical. For a closed range, do not show present-day countdowns or apply today’s freshness colours to past samples. For current context only, consult `load_provider_usage` with the current probe floors, cadence and clock. Reuse core freshness and reset logic. Show a collection failure independently of the last good reading. If the cache is newer than the history tail, label the discrepancy. Do not inject recent cache points into historical bins. A reading valid when observed remains valid history after its reset. Exclude readings already expired at observation time or dated before their declared period start, count them as invalid for charting and report the reason. Missing reset metadata is allowed. A rise alone never establishes a reset.

The existing core summary chooses a limiting fresh window and skips expired ones (`provider_usage/mod.rs::summarize_filtered_windows`). Useful now, but recording that single value would splice unrelated series. Follow the project definition `glossary:usage-window`. Reuse the period classification in `provider_usage/indicator.rs` independently of header selection. Examples that should drive fixtures include Claude's two names normalized to `weekly:claude-fable-5` in `compatibility.rs`, agy’s separate Gemini and 3P families, Muse weekly with no duration, and Codex `<limit_id>:<slot>` with unknown scope outside the shared bucket. See `src/sase/llm_provider/usage/codex_collector.py:420–495`. Keep nulls and genuine uncertainty.

### Time boundaries and resolution

Use `parse_stats_range` and `resolve_preset` in `src/sase/stats/ranges.py` with one captured clock. The existing range is half-open `[start_ts, end_ts)`. Relative ranges are elapsed time, calendar ranges use the SASE zone, closed dates include the last day and the end is capped at now. Also exclude observations beyond the actual clock, since the rounded exclusive end and accepted clock skew can admit future values. For `all`, anchor the graph at the earliest retained reading among the selected providers, never 1970. For explicit ranges keep the requested axis even if the data starts late. Mark the unsupported prefix and distinguish it from a hole in collection.

I would put the following resolution rules in core for v1.

- Choose the smallest step in 5m, 10m, 15m, 30m, 1h, 2h, 3h, 6h, 12h, 24h, then doubling, that gives at most 120 bins. Anchor to the range start, clip the final bin. Use elapsed seconds and show local labels with offsets where needed. A 24h step is an elapsed day. Do not imply local midnight alignment.
- Precompute compact alternatives from the canonical bins for budgets of 60, 30 and 15 cells. Combine consecutive groups of `ceil(bin_count / budget)`, reducing only within the same series. Keep the most recent tied minimum, latest, count and missing-bin count. Derive the filled/total label for each variant in core. A wholly empty group stays empty. Indicate partial coverage in text even if coarsening hides a gap. The renderer chooses the widest fitting common variant. Minima, last values and evidence timestamps stay invariant across widths.
- The 30-cell version yields 24 × 1h for 24h, 28 × 6h for 7d, 30 × 24h for 30d and 30 × 72h for 90d. A 5h allowance can cycle several times in a wide bin. Use the 24h preset or a single date to inspect a burst. Do not reuse the Projects pace renderer’s averaging, automatic height scaling or quiet-day baseline.

## How to capture history safely

I reviewed SASE `f3c0e1ad8917` and sase-core `8203e7cd424b`. The provider usage and Python provider-policy binding directories have no diff from SASE’s pinned core `1185cadcd98d`. Core paths below are relative to `crates/sase_core/src/` unless specified.

### The important trap in the write path

Both `src/sase/llm_provider/usage/refresh_runner.py` and `_claude_passive.py` call `_facade.py::record_provider_usage_observation`. The binding in `crates/sase_core_py/src/provider_policy/mod.rs` enters `provider_usage/store.rs:302–364`. The store holds a last attempt, retained windows, tombstones, schedules and reservations in `llm_provider_usage.json`. The store has a **512 KiB** limit and a **250 ms** default lock timeout. A failure can update the attempt while preserving earlier windows. A late batch can win for only a subset of keys.

I replayed synthetic observations through the installed `sase-core-rs 0.46.9` bindings in a disposable home, using two windows from the shape of `provider_usage/fixtures/mixed_ages.json`. The table shows actual store results and the proposed history output. Times are relative seconds. No live providers were called.

| Input in arrival order | Returned status | Cache remaining after merge | Points to record |
| --- | --- | --- | --- |
| A 60%, B 70% at t1 | recorded | A 60%, B 70% | A and B at t1 |
| Exact replay | unchanged | A 60%, B 70% | None |
| Partial A 20% at t3 | recorded | A 20%, B 70% | A at t3 |
| Late A 5%, B 61% at t2, received t4 | recorded | A 20%, B 61% | B at t2 only |
| Probe error at t5 | recorded | A 20%, B 61% | None |
| Complete B 102% used at t6 | recorded | B 0% | B at t6, preserve 2 points over |
| Wrong context, same generation | stale_writer | B 0% | None |
| New generation, A 98% left | recorded | A 98% | A in new series |
| Old writer returns | stale_writer | A 98% | None |

A naive logger of accepted envelopes invents a 5% low for A. A logger of the whole post-merge cache fabricates repeated readings and hides outages. A TUI sampler misses activity while the TUI is closed. The best insertion point is **inside the merge decision, with persistence after the cache write and lock release**.

1. In `provider_usage/store.rs:1135–1327`, collect the normalized per-key winners at `merge_window`, including initial creation. Apply existing generation, tombstone, ordering-token and receipt-time rules exactly once. Capture complete inventory removals as boundaries when needed, never as zero. A retained key omitted by a partial update generates no sample.
2. Complete the normal atomic cache write. If it fails, discard the batch. Release the usage lock before opening the history database. Insert the owned batch in one short transaction. A unique key on `(series_id, observed_at)` plus conditional update using the winning ordering token and receipt time makes duplicate deliveries and reversed post-lock writes deterministic. Preserve original time precision. Never delete newer data in response to a late event.
3. Prefer an additive Rust recording entry point returning the existing write result plus a separate optional history diagnostic. Keep existing strict v1 wires intact. The thin Python facade passes the recording preference for both producers, returns the original write result and rate-limits a sanitized warning on history failure. Existing users of an older host should not silently start a new store just by upgrading a wheel.
4. The cache is authoritative. A crash after cache commit can lose a sample. A busy, full, corrupt or newer history store should skip history, report degraded capture where known and leave the cache, scheduling, routing and usage-limit decisions untouched. No exception from the secondary write should trigger another probe. Compare the current cache tail with the latest durable observation to detect recent loss. An interior lost sample can go undetected. If lossless audit becomes a requirement, revisit the two-store design.

**Account caveat.** The generation fence protects changes the host actually signals. `_refresh_model.py` sets `USAGE_REFRESH_CONTEXT_ID = "default"` and both probe preparation and Claude passive capture use it. A vendor login change need not advance that generation. Describe the result as machine-observed history, never an audited per-account timeline. Partition on known context changes using a local opaque identity, and start a new epoch when cache state is recreated or the generation restarts. Carry the epoch with the batch so delayed writes cannot cross it. Where continuity is uncertain show separate labelled segments. Never derive identity by collecting credentials. If true account isolation is required, obtain a reliable nonsecret provider context signal first.

### Storage choice and evidence

Use a separate private SQLite file under the SASE home. Core already depends on `rusqlite`. Normalize repeating identity and scope metadata into a series table. Keep numeric sample columns in a `WITHOUT ROWID` table keyed by series then observation time. Query indexed ranges, reduce to bounded bins in Rust and fetch low neighbours by index. Keep no transcripts, raw diagnostics, secret material, account names, project paths or CLI payloads. Mirror the current store’s private directory and file permissions, including journals. Sanitize display metadata and render it as literal text.

| Alternative | Where it helps | Why I would pass for v1 |
| --- | --- | --- |
| Extend the current JSON | Single atomic file | Rewrites history under the hot lock, reaches the size ceiling and changes the compatibility contract. |
| Poll from a new job or use agent records | Easy to prototype | Adds another cadence or measures a different quantity. Neither reconstructs missed passive readings. |
| Append daily JSONL | Simple append and day deletion | Needs its own crash-tail handling, deduplication, late ordering and scans for provider-specific ranges. |
| Aggregate on write only | Saves space | Discards neighbours and makes exact custom edges and corrected samples harder. Keep this in reserve if measured volume warrants it. |

**Sizing experiment.** I created temporary on-disk SQLite databases using Python SQLite 3.53.1, rollback journal, memory temp storage, 12 synthetic series, 90 days, regularly spaced fractional timestamps, varying used percentages, reset, nullable start, source, vendor state, ordering token and receipt. I measured 84 bins per series returning max used, latest time and count. Each time is a median of five warm runs after one initial execution. The first query groups an integer time expression. The second uses three indexed range subqueries per bin. `EXPLAIN QUERY PLAN` showed a temporary grouping tree in the first and primary-key range searches in the second. See [SQLite’s explanation of multi-column indexes](https://www.sqlite.org/queryplanner.html#multi_column_indices).

| Interval | Samples | Sample table DB | 7d grouped / indexed | 90d grouped / indexed |
| --- | ---: | ---: | ---: | ---: |
| 300s | 311,040 | 16.7 MiB | 11.8 / 4.4 ms | 147.9 / 35.3 ms |
| 120s | 777,600 | 41.8 MiB | 28.9 / 9.3 ms | 375.4 / 85.4 ms |
| 60s | 1,555,200 | 83.7 MiB | 56.7 / 15.6 ms | 749.5 / 172.4 ms |

These are **feasibility measurements**. They omit metadata, contention, full evidence extraction, Rust conversion, rendering and cold startup. The 84-bin comparison holds workload constant even for 90 days. The UI rule would choose 90 base bins there. The default idle/hot cadences are 300/120 seconds (`src/sase/default_config.yml:2157–2162`), subject to provider floors. Passive event bursts can exceed those rates. Benchmark a single ordered Rust pass too, especially for gaps, before committing to a SQL shape. Avoid per-tick unbounded scans.

- **Retention choice.** Propose a durable `llm_provider.usage_metrics.history_days` preference, default 90 and 0 for snapshot only. This extends local retention and merits explicit release notes. Treat it as a lasting config preference in `default_config.yml` and the usage settings parser. Gate new writes on collection and history settings. Apply the cutoff at read time and prune in bounded batches on writes. Setting 0 stops capture and should explain what remains on disk. Provide documented local removal instructions. Avoid a background process solely for pruning. Without writes, old bytes can remain on disk beyond the query cutoff. Use a second space limit, initially 128 MiB for the main database, evict oldest batches before hitting it, and surface truncation and earliest retained timestamps. [SQLite’s page cap](https://www.sqlite.org/pragma.html#pragma_max_page_count) does not budget temporary or journal files. Treat the proposed cap as a tuning choice.
- **Concurrency choice.** Start with short, bounded reads and writes using the default rollback journal. Measure busy failures during long reads and simultaneous passive writes. Release the GIL and keep all database work outside the usage lock. If contention warrants WAL, first verify the SQLite version bundled in the deployed Rust wheel and local filesystem support. [SQLite documents its WAL concurrency constraints and reset fix](https://sqlite.org/wal.html). The Python benchmark says nothing about that bundled version.
- **Cold start and failure.** Read-only queries never initialize, migrate or repair a store. Missing store means “History starts with the next observation” with a separate labelled cache reading if available. Distinguish “collection off”, “history off”, “no observations in this range”, “earlier history expired”, and “history unavailable”. On transient failures retain the last matching report marked stale, offer `r`, and never display a previous range under a new heading.

## Implementation sequence and acceptance tests

1. **Capture and query in sase-core.** Under `provider_usage` add isolated history storage, a pure reducer and versioned query wires. Accept the resolved range, injected now, provider selection, retention and current settings. Return structured provider and window rows, coverage, diagnostics, neighbours and chart variants. Keep vendor normalization in the existing adapters. Add PyO3 registration and round trips under `crates/sase_core_py/src/provider_policy`. This follows `decisions:rust-core-required`. Move SASE's `sase-core-revision.txt` pin past the new commit and update binding validation before calling it. No Python fallback.
2. **Make the report usable without Textual.** Add `src/sase/stats/usage/` with a small immutable query and view plus `load_usage_stats`. Resolve plugin/config inputs once off-thread. Use the same loader for the CLI and an early branch of `stats/loader.py::load_statistics_view`, returning `StatisticsViewData.usage`. Skip the generic run, activity and project queries. Keep existing pane selection metadata for matching, but omit project and macro filters from the underlying metric request. Share Rich layout functions and `stats/render/context.py::RenderContext` across terminal surfaces. Pass the clock, zone and width in explicitly.
3. **Wire the pane.** Update `stats/registry.py` and the Statistics help, hints and legends. In `ace/tui/modals/statistics_pane.py` and `statistics_pane_rendering.py` handle the new payload in selection matching, paint eligibility, resize and empty states. A generic run result cannot paint Usage. Skip filter-option seeding from a Usage result in `statistics_pane_workers.py`. Route the Footprint-only action guards and handlers in `statistics_pane_actions_{views,footprint}.py` through view-specific dispatch. Keep highlight changes and drilldown in memory. Reuse visible-only, debounced 30-second workers with generation checks. Resize selects a new presentation variant without I/O. Preserve generic keymap defaults in `default_config.yml`.
4. **Release together.** Use seeded fixtures for development. Register the CLI and picker only when the recorder, query and both renderers work. Update CLI reference generation, Admin Center, provider docs, the telemetry view inventory and generated Footprint catalog. Explain forward-only history in the first-run empty state. Keep forecasting, cross-machine aggregation, routing automation and per-agent attribution out of scope.

| Acceptance case | Required result |
| --- | --- |
| Merge trace above, duplicate aliases, equal timestamps, passive bursts, complete removals, generation changes and cache recreation | Only winning measurements persist, no stitched account or scope changes, current cache behaviour unchanged. |
| 0%, 0.3%, 100% left, overage, unknown reset, expired-at-observation, a low followed by a reset in one bin | Exact labels, no invented zeros or reset events, low and last both survive every width. |
| DST jump and repeated hour, fractional boundary, `all` on an empty DB, closed dates and partially retained ranges | Correct half-open membership, local labels, one shared axis, no future leakage. |
| Simulated disk full, history lock, crash between commits, deleted database, bad version and cold read | No provider probe, read repair, routing change or failure of a successful cache write. Failure and missing data stay distinguishable. |
| One clock and fixture through TUI, CLI Rich, Markdown and JSON | Same scope, low, last, times and counts. Check 42/76/120 cells, dark/light, no colour, ASCII, long labels, single sample and zero runs. |
| Tenth view, picker cancel, remaps, rapid range changes and late worker, drill in/out, resize and hidden tab | Existing digits survive. No stale paints, probe calls or disk reads on navigation. Check `tests/ace/tui/test_statistics_{scope_header,view_picker_model,pane_view_navigation}.py` for explicit nine-view assumptions. Update `tests/stats/{test_registry,test_cli}.py` and parser goldens. |

Before release, give a reader the mockup without the explanation. Ask which limit ran out, whether it is still empty and whether Codex had zero allowance during the gap. The intended answers are “Claude session”, “last seen at 91%” and “unknown”. If readers interpret the final `×` as a current outage, make **Lowest seen per 6h** more prominent or separate the Last column further before adding any new metrics.

## Recommended solution

Ship **Usage** as the tenth Statistics view and `sase stats usage` as its command. Start with a bounded, machine-local history of accepted per-window observations. Show aligned strips of the **lowest allowance seen** beside the **last reading**. Let Enter or `-p` reveal the observations around the low, any reported reset and the gaps in the evidence. That is enough to distinguish a short session constraint from a week-long one and decide what to investigate before launching more work. If reliable capture cannot ship yet, defer the graph. The existing live view already answers what is available now.
