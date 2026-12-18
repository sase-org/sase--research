# Usage Statistics View & `sase stats usage`: Consolidated Design & Architecture

> **Research query:** How should the `^usage-stats-view` task in `~/bob/sase.md` be designed and implemented so the feature is intuitive, reliable, and beautiful? Critique the plan overall—whether it is a good idea or warrants a different approach—clearly call out any justified requirement adjustments, and conclude with a recommended solution.

![Infographic summarizing the SASE Usage Statistics View design proposal: an example allowance window plotted as peak percent used hitting a 100% cap before a reset and reaching 42% used (58% left now, 0% lowest left, 142 percentage points used), paired with keeping windows separate and recording history locally without extra provider calls](usage_stats_view_infographic.png)

## Bottom line

**Verdict: BUILD.**

Now that the fuzzy Statistics view selector (`^stats-fuzzy-views`) has removed the nine-view digit ceiling on `StatisticsPane`, adding **Usage** as the tenth Admin Center Statistics view alongside **`sase stats usage`** is high-leverage and well-timed. Today SASE splits provider visibility across two surfaces that leave a blind spot between them:

- **Live operational cache** — the TUI header usage cluster, Launch Control `Providers · Usage` (`u`), and `sase usage list` / `sase usage refresh` answer *"What remains right now, and is the collector healthy?"*
- **Agent execution analytics** — `Statistics → Providers` answers *"How many runs, what models/efforts, what success rate, and what runtime ran on this machine?"*

Neither answers the historical subscription-capacity questions that actually govern scheduling and subscription decisions: **Which provider allowance ran low or hit 0% earlier this week, how fast is an active cycle burning relative to its reset, how much paid quota goes unused across billing cycles, and when did an unexpected vendor jump or early reset occur?**

Codebase and live-state inspection across `sase` and `sase-core` establishes one foundational scope constraint that all three independent reports confirmed:

> **SASE stores zero historical subscription-allowance data today.** `~/.sase/llm_provider_usage.json` (`sase_core::provider_usage::store`) overwrites each provider's `windows` map in place under a `512 KiB` cap and `250 ms` file lock. Neither `~/.sase/telemetry/metrics.sqlite` nor `~/.sase/llm_provider_disables.json` records historical allowance percentages or expired disable windows.

`^usage-stats-view` must therefore ship as **two tightly paired layers**:

1. **Forward-only durable allowance history and query reduction in `sase-core`** — recording accepted per-window merge winners fail-open after `record_provider_usage_observation` releases `llm_provider_usage.lock`, into a [dedicated WAL-mode SQLite database](#sqlite-schema-with-compaction-and-strict-read-only-queries) (`~/.sase/provider_usage_history.sqlite`), with **zero extra provider CLI or API calls**.
2. **One shared Textual-free loader and Rich / Markdown / JSON rendering stack in `sase`** — powering both **[Admin Center `Statistics → Usage`](#tui-overview)** and **[`sase stats usage`](#cli-contract-and-versioned-json-envelope)**, mirroring `sase stats project` and respecting `decisions:rust-core-required`, `glossary:usage-window`, `tui_perf.md`, and `cli_rules.md`.

Consolidated design report · Lead synthesis (`cdx`, `grk`, `gem` + independent verification) · December 18, 2026 · `~/bob/sase.md#^usage-stats-view`

---

## Ground-truth audit

Direct verification against the current `sase` workspace, linked `sase-core` (`crates/sase_core/src/{provider_usage,telemetry}`), and live `~/.sase/` state on `athena` establishes the constraints the plan must honor:

| Subsystem / Store | Current Ground Truth | Consequence for `Statistics → Usage` |
| --- | --- | --- |
| **Hot usage snapshot** (`~/.sase/llm_provider_usage.json`) | `sase_core::provider_usage::store::record_provider_usage_observation` (`store.rs:302–364`, `1155–1314`) merges incoming windows per key and overwrites the file (`512 KiB` max). Denies unknown fields. | Do **not** grow or alter `llm_provider_usage.json`. History must live in a sibling store written **after** the snapshot lock releases. |
| **Telemetry store** (`~/.sase/telemetry/metrics.sqlite`) | `414 MB` debug/health DB (`samples` 48h, `rollup_5m` 30d, `rollup_1h` 365d). Generic `(ts, metric, labels_json, value)` schema; can be disabled via `telemetry.enabled: false`; token counters carry provider labels only and miss Codex completely. | Wrong store for allowance history. Allowance history must work when `telemetry.enabled` is `false` and carry first-class reset, scope, and cycle fields. |
| **Bundled SQLite in `sase-core`** (`Cargo.toml`) | `rusqlite = { version = "0.32", features = ["bundled"] }` is already linked into `sase_core` and `sase_core_py`; `telemetry/store.rs:527–566` already ships a proven `enable_wal_mode` retry helper, `DEFAULT_BUSY_TIMEOUT = 250ms`, and `OpenFlags::SQLITE_OPEN_READ_ONLY`. | Dedicated WAL SQLite in `sase-core` requires **zero new Rust dependencies** and behaves identically on Linux and macOS wheels. |
| **Live multi-window inventory on `athena`** (`sase usage list --json`) | 5 eligible providers, 10 active windows: `agy` (`gemini-weekly`, `gemini-5h`, `3p-weekly`, `3p-5h`), `claude` (`weekly`, `weekly:claude-fable-5`, optional `session`), `codex` (`codex:primary`), `grok` (`included_weekly`), `muse` (`weekly`, `session`). | Multi-window providers are the norm. `agy` scopes windows by `model_family`; `muse/weekly` and `claude/weekly` omit `duration_seconds`; untouched `agy` windows have `resets_at: null`; `muse/session` is hidden from the header by `indicator` config. |
| **Provider disables** (`~/.sase/llm_provider_disables.json`) | Prunes expired records on read. When a provider hits `0% left` (or is manually disabled via ACE), routing disables it while `eligible_usage_providers()` keeps it collection-eligible. | Filtering "enabled providers" by routing status would hide an exhausted provider right when the user opens Usage to inspect it. |
| **Picker shortcuts & keymaps** (`statistics_view_picker_modal.py`, `default_config.yml`) | `select_view` is `"v,0"`. `test_empty_input_digit_jumps_but_zero_and_pasted_digits_stay_literal` and `test_statistics_view_picker_burst.py` (`v0`) enforce that `0` inside an empty picker is **not** a view jump, and `jump_hint` formats `f"{shortcuts[0]}–{shortcuts[-1]} jump"`. `prev_row` is `"up,ctrl+p"` because Footprint binds `k` to `keep_feature`. | Leave `STATISTICS_VIEW_DIGIT_MAP` strictly `1`–`9` (never map `"usage": "0"`). Generalize `next_row`, `prev_row`, `open_row`, and `drill_up` to `usage`, accepting `k` as previous row when `keep_feature` is inactive. |
| **Bundled TUI font metrics** (`FiraCode-Regular.ttf`) | Verified with `fontTools`: box-drawing (`─│╵┼┴`), eighth-blocks (`▁..█`), `×`, `·`, `▣` (`U+25A3`), and `◒` (`U+25D2`) are native in `FiraCode` at exact `0.6154em` width. **Braille (`U+2800..U+28FF`) and `↻` (`U+21BB`) are absent (`0` glyphs)** and fall back to `DejaVuSans.ttf` (`0.732em`, `+19%` wider). | Use eighth-block band charts (`▁..█`) and native box-drawing ticks (`╵` / `│`) in fixed-width plot lanes; **never** use Braille or inline `↻` inside chart grids. |

### Governing decisions and project rules

- **`decisions:rust-core-required`** — History storage, time-bin reduction, cycle/reset detection, and pace math belong in `sase-core` (`crates/sase_core/src/provider_usage/`) exposed via `sase_core_py`, with `sase-core-revision.txt` ratcheted and no Python fallback.
- **`decisions:corpus-before-mechanism`** — Keep metrics deterministic (observed peaks/lows, cumulative burn, in-cycle linear pace); defer ML forecasting, cross-machine sync, and automated alias routing until real corpus evidence warrants them.
- **`decisions:project-labels-never-keys`** — Any correlated local project breakdown in drilldown must render `PROJECT_NAME` via `ProjectDisplaySnapshot`, never directory keys.
- **`glossary:usage-window`** — Overlapping windows are independent percentages: never sum, average, or dynamically splice `min(remaining)` across distinct window keys.
- **`tui_perf.md`, `cli_rules.md`, `ace.md`, `docs_writing.md`** — All SQLite/snapshot reads stay off-thread on `StatisticsPane`'s existing worker/debouncer path; highlight movement (`j`/`k`) stays in-memory (`< 16 ms` p95); CLI options stay alphabetical with short aliases; `?` help modal, `footprint/catalog.jsonl` (`just fix`), and reference docs stay synchronized.

---

## Critique and requirement adjustments

The user's request in `^usage-stats-view` fits `StatisticsPane` and `sase stats` naturally. Taking the brief literally without accounting for SASE's snapshot-only store and multi-window vendor semantics, however, would produce misleading charts. Eight concrete adjustments are recommended:

| # | Original Assumption in Task | Problem if Taken Literally | Recommended Adjustment |
| --- | --- | --- | --- |
| **1** | "Usage" is left undefined across four SASE meanings | SASE uses "usage" for allowance windows, run counts (`Providers`), macro invocations (`Macros`), and feature census (`Footprint`). | **Scope `Usage` to subscription allowance windows over time** (subtitle: *"Subscription allowance trends, burn pace, and reset cycles"*). Surface local runs/tokens only as a clearly labeled correlation card in single-provider drilldown. |
| **2** | Plot usage trend over the selected range immediately | Zero historical samples exist on disk today. A chart-only screen would look broken on Day 1. | **Ship [forward-only SQLite capture](#sqlite-schema-with-compaction-and-strict-read-only-queries) paired with an always-populated live `Now` column/strip and an explicit coverage note** (`Allowance history started <timestamp> · collecting every 2–5m`). Never synthesize or backfill fake curves. |
| **3** | Show *"enabled providers"* | "Enabled" could mean routing-enabled, header-pinned, or collection-eligible. Hiding routing-disabled providers hides a provider disabled **because** it hit `0% left`, and header indicator rules hide `muse/session` and healthy `agy` `3p-*` windows. | **Default to `eligible_usage_providers()` (collection-eligible, including routing-disabled providers with a `[disabled]` badge)**, ignoring header `indicator` hiding. Append a **`History only`** group (or `-D / --include-disabled` in CLI) for non-eligible providers that still have retained samples in range. |
| **4** | One overview trend per provider | Multi-window providers (`agy` 4 windows, `claude` 2–3, `muse` 2) cannot be merged (`glossary:usage-window`), yet plotting all 10–14 windows as 3-row lanes overflows standard terminals while plotting only `weekly` can hide an intraday `5h` exhaustion. | **Plot one exact `(provider, window_key)` per lane using switchable window lenses (`g` / `-g`: `weekly` default · `session` · `all`)**, AND display **compact secondary-window chips** on each provider's default `weekly` row (highlighting any secondary window `< 20% left` or `0% low` in range). |
| **5** | Unspecified chart polarity (`% left` vs `% used`) | Plotting `% left` as vertical bars paints idle `99% left` subscriptions as solid full-height walls (`████`) while actual `0% left` emergencies vanish to zero height! Conversely, users read `% left` in the TUI header. | **[Dual-polarity presentation](#visual-system-and-firacode-safe-rendering):** plot **`% used` (`0–100%`, `used_max` per bucket)** so idle plans stay quiet at baseline (`▁▁`), burn rises, and cap hits (`100% used`) hit the red ceiling — while displaying **`Left` (now)** and **`Low` (minimum remaining in range)** as `% left` in SASE's 10-bucket capacity palette. |
| **6** | *"Maybe we don't need drilldown support?"* | Skipping drilldown leaves `agy`'s 4 family windows and `claude`'s Fable/session windows without dedicated charts, hides reset-cycle utilization/waste, and loses low-incident forensics. | **Build [Provider Drilldown](#provider-drilldown) (`Enter` in TUI / `-p <provider>` in CLI; `Backspace` up).** Drilldown hosts per-window `j`/`k` focus (zero reload), a high-res hero chart, a reset-cycle & low-incident ledger (subsuming `sase_usage.md`'s *"Drastically improve the 'Usage' view"*), collector/disable status, and local machine activity correlation. |
| **7** | Inherit `StatisticsPane` project filter (`p` / `P`) | Subscription quotas are account-wide across projects and machines; filtering allowance curves by project would fabricate numbers. | **Keep the `Project` scope chip visible and mark it `not applied`** (identical to `Statistics → Perf`), preserving the user's filter for other views. Bind `sase stats usage -p / --provider` to provider IDs (matching `sase usage list -p`). |
| **8** | Refresh behavior in Statistics and CLI | Spawning live provider CLIs on `r` or `sase stats usage` would add 5–15 s latency, consume rate limits, and break `StatisticsPane`'s offline contract. | **Keep both surfaces strictly offline and read-only.** `r` reloads local SQLite + snapshot files off-thread; AXE's `usage_refresh` routine and `sase usage refresh` remain the sole probe triggers. |

---

## Adjudication of researcher disagreements and open-question defaults

The three independent reports (`cdx`, `grk`, `gem`) agreed on the verdict, Rust-core boundary, single write choke point, window independence, project-filter non-applicability, and two-level provider drilldown, but diverged on seven concrete design choices. Every conflict is resolved below with an explicit recommended default for `research.76.plan`:

| Open Question / Conflict | `cdx` Position | `grk` Position | `gem` Position | Consolidated Decision & Recommended Default |
| --- | --- | --- | --- | --- |
| **1. Chart Y-axis & bucket reducer** | `% left` (`0–100%`), plotting `remaining_min` (`Low`) per bin (`×` for `0%`). | `% left`, plotting last fresh sample per bin (breaks at resets). | `% used` (`0–100%`), plotting `used_max` per bin; `Left` badges in `% left`. | **Plot `% used` (`used_max` per bucket) on charts; show `Left` (now) and `Low` (in-range min remaining) in `% left` badges.** `used_max` preserves brief `0% left` (`100% used`) cap hits inside 6h/24h bins just like `cdx`'s `remaining_min`, without painting idle providers as giant `████` walls or ending recovered rows with an ambiguous `×`. |
| **2. Overview row unit** | Every retained window of every provider on Overview (10–12 rows). | One card per provider (anchor `weekly_all` sparkline + secondary chips) + token panel. | One 3-row lane per provider for active lens (`weekly` / `session` / `all`) + table. | **Default Overview to `weekly` headline lanes (3 rows/provider) with inline secondary-window chips (flagging any `< 20% left` or in-range `0% low`), plus `g` / `-g` to switch to `session` or `all` in-memory.** Combines compact 5-provider scanability, zero hidden 5h exhaustion, and full per-window strips on one keypress. |
| **3. Write-hook semantics in `store.rs`** | Record **only per-window `merge_window` winners**, written **after** `llm_provider_usage.lock` releases; no throttling that drops diagnostic samples. | Append sibling log after accepted write, throttled to `≥ 1%` move, `15m` heartbeat, or reset/gen change. | Append every accepted `Ok` observation (deduping exact replays) into WAL SQLite. | **Adopt `cdx`'s exact `merge_window` winner extraction + [post-lock fail-open WAL SQLite write](#fail-open-write-hook-and-offline-read-path) (no lossy `1%` / `15m` throttling).** Partial updates and late batches can win for one window and lose for another (`store.rs:1228–1252`); `Unchanged` replays are already filtered out, and full cadence (~5k–10k rows/day) easily fits SQLite. |
| **4. SQLite schema, journal mode, & retention** | Rollback journal initially; `series` + `WITHOUT ROWID` `samples`; `history_days: 90` config, `128 MiB` cap; `SQLITE_OPEN_READ_ONLY` on reads. | Flat sample log compacted at 400 days. | WAL SQLite (`14d` raw `usage_samples`, `2y` `usage_rollup_1h`, permanent `usage_cycles`, `1y` `usage_events`). | **WAL SQLite (`enable_wal_mode` already proven in `telemetry/store.rs`) + normalized `usage_series` + `90d` raw `WITHOUT ROWID` `usage_samples` + `2y` `usage_rollup_1h` (min/max/first/last/resets) + `2y` `usage_cycles` & `usage_events` + `history_days: 90` (`0` disables) + `128 MiB` cap + `SQLITE_OPEN_READ_ONLY` reads.** Preserves 90 days of exact forensic timestamps (`cdx`) AND instant multi-year cycle history (`gem`) in ~25–35 MiB. |
| **5. Correlated tokens & local agent runs** | Exclude tokens and runs completely from Usage. | Put telemetry token time-series on Overview and token split in Drilldown. | Omit from Overview; add `"Local activity on <machine> (correlation, not billing)"` card in Drilldown only. | **Omit tokens/runs from Overview; include `"Local activity on <machine>"` (`query_run_stats` models/projects + optional telemetry token totals) in single-provider Drilldown only.** Keeps Overview fast and independent of the 414 MB debug telemetry DB and `telemetry.enabled`, while explaining local burn spikes when drilled in. |
| **6. Picker shortcut `0` & `k` navigation** | Leave `1`–`9` untouched (`0` stays picker opener); keep existing row actions. | Map `"usage": "0"` in `STATISTICS_VIEW_DIGIT_MAP` (`00` jumps). | Leave `1`–`9` untouched; accept `k` for `prev_row` on `Usage` where Footprint `keep_feature` is inactive. | **Keep `STATISTICS_VIEW_DIGIT_MAP` strictly `1`–`9` (never map `0`, which breaks `^stats-fuzzy-views` tests and renders `"1–0 jump"`). Accept `k` as `prev_row` when `self._view == "usage"`.** Access Usage via `v u Enter`, `[` from Overview, or `]` from Footprint. |
| **7. View glyph & inline reset glyph** | Unspecified glyph; ASCII-safe `×` and `·`. | Glyph `▣`; plain sparkline. | Glyph `◒`; inline `↻` reset marker in chart. | **Recommended glyph: `▣` (`U+25A3`)** — verified native in `FiraCode-Regular.ttf` (`0.6154em`) with a distinct meter silhouette that never blurs with `Perf` (`◔`) or `Footprint` (`◎`). **Use `╵` / `│` on the X-axis for resets** — never `↻` (`U+21BB`), which is absent from `FiraCode`. |

---

## Storage and analytics architecture in sase-core

### Fail-open write hook and offline read path

Every usage observation — whether from AXE's 60-second `usage_refresh` routine, manual `sase usage refresh`, or Claude's passive stream-event hook (`_claude_passive.py`) — enters `sase_core::provider_usage::store::record_provider_usage_observation`.

```mermaid
---
title: "How does usage history record and query without risking live state?"
accTitle: "Fail-open usage history write and offline read flow"
accDescr: "Collectors pass normalized observations to record_provider_usage_observation in sase-core, committing llm_provider_usage.json under lock first and writing per-window merge winners fail-open after lock release to provider_usage_history.sqlite, which provider_usage_stats_query combines offline with the snapshot."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 18
    wrappingWidth: 185
---
flowchart TD
  COLL["`**Collectors (sase)**<br/>60s probes and Claude stream`"]
  WRITE["`**record_provider_usage_observation**<br/>sase-core merge choke point`"]
  SNAP["`**llm_provider_usage.json**<br/>Hot snapshot (512 KiB)`"]
  HIST["`**provider_usage_history.sqlite**<br/>Proposed sase-core WAL store`"]
  HEAD["`**Header and Launch Control**<br/>Existing live snapshot readers`"]
  QUERY["`**provider_usage_stats_query**<br/>Proposed read-only reducer`"]
  SURF["`**Statistics Usage and CLI**<br/>Proposed shared offline loader`"]

  COLL -->|"normalized observation"| WRITE
  WRITE ==>|"1. commit under lock"| SNAP
  WRITE -.->|"2. post-lock fail-open winners"| HIST
  SNAP -->|"current windows"| HEAD
  SNAP -->|"live state"| QUERY
  HIST -.->|"proposed series and cycles"| QUERY
  QUERY -.->|"proposed wire payload"| SURF

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3

  class COLL,WRITE,SNAP focus
  class HEAD muted
  class HIST,QUERY,SURF outcome
  class HIST proposed
  class QUERY proposed
  class SURF proposed
```

*Caption: Every arrow represents data flow (`provider_usage_stats_query` reads both inputs when available, falling back to `llm_provider_usage.json` alone before the history database exists); the authoritative hot snapshot commits under lock first (`==>`), while winning per-window history points append fail-open after lock release (`-.->`). Rendered with Mermaid CLI 12.0.0 at 673.4 × 1014 px, fit 88.0%.*

#### Critical write-path rules

In `crates/sase_core/src/provider_usage/store.rs`:

1. **Extract per-window winners inside `merge_window` (`store.rs:1228–1252`), never from raw envelopes or full post-merge snapshots:**
   - Partial updates (`UsageCompleteness::Partial` from `_claude_passive.py`) omit untouched windows; recording the full post-merge `record.windows` map would fabricate duplicate timestamps and hide outages.
   - Late multi-window batches can lose `stored_window_wins` (`ordering_token`, then `received_at`) on window `A` while winning on window `B`; recording the incoming envelope would invent stale lows on `A`.
   - `UsageCollectionOutcome::Error` updates `last_attempt` (`outcome.status == Recorded`) with zero window samples; emit a sparse `collector_error_start` transition event when entering failure, never a `0%` window sample.
   - Complete inventory removals (`reconcile_complete_inventory` / `authoritative_empty`) emit a boundary event, never a `0%` reading.
   - Exclude any window reading already expired at `observed_at` or timestamped before its declared `period_start`.
2. **Commit snapshot first, release lock, then write history fail-open:**
   - Only when `outcome.accepted` is `true` and `write_state_unlocked` succeeds, release `llm_provider_usage.lock` and open `~/.sase/provider_usage_history.sqlite` (when history recording is enabled, i.e., `history_days > 0`).
   - Upsert on `(series_id, observed_at)` conditional on `(ordering_token, received_at)` winning so delayed post-lock writes remain deterministic.
   - Any SQLite error returns/logs a rate-limited, sanitized history diagnostic without failing `record_provider_usage_observation`, without altering routing disables, and without triggering retry probes.
   - Preserve existing v1 wire compatibility on `provider_usage_record_observation` (either via an optional trailing `history_retention_days: Option<u32>` argument defaulting to enabled in SASE's facade or an additive sibling binding `provider_usage_record_observation_with_history`).
3. **Account-context & epoch caveat:**
   - `_refresh_model.py` and `_claude_passive.py` currently pass `context_id = "default"`, so a vendor CLI account switch outside SASE does not automatically bump `account_generation`. Partition series by `(provider, context_id, account_generation, storage_epoch, window_key, period_kind, scope_signature)` (bumping `storage_epoch` if `llm_provider_usage.json` is recreated at generation 1), store zero credentials or PII, and label the surface honestly as **machine-observed history (`this machine`)**.

### SQLite schema with compaction and strict read-only queries

Create `~/.sase/provider_usage_history.sqlite` with `0600` permissions (`0700` parent directory), `PRAGMA journal_mode = WAL`, `PRAGMA synchronous = NORMAL`, and `busy_timeout = 250 ms` (reusing the `enable_wal_mode` pattern in `telemetry/store.rs:527–566`):

1. **`meta`** — `(key TEXT PRIMARY KEY, value TEXT)`: `schema_version`, `storage_epoch`, `earliest_sample_ts`, `last_compacted_ts`, `truncated_before_ts`.
2. **`usage_series`** — `(series_id INTEGER PRIMARY KEY, provider TEXT, context_id TEXT, account_generation INTEGER, storage_epoch INTEGER, window_key TEXT, window_label TEXT, period_kind TEXT, scope_kind TEXT, scope_label TEXT, weekly_all INTEGER, first_observed_ts REAL, last_observed_ts REAL)` with unique index on identity columns. Keeps repeating strings out of sample rows.
3. **`usage_samples` (Tier 0 — Raw samples, default `history_days = 90`, ~20–35 MiB steady state)** — `WITHOUT ROWID` table keyed by `PRIMARY KEY (series_id, observed_at)`:
   - Numeric/compact columns: `used_percent REAL`, `resets_at REAL NULL`, `period_start REAL NULL`, `duration_seconds REAL NULL`, `vendor_state INTEGER`, `source INTEGER`, `ordering_token REAL`, `received_at REAL`.
   - Retaining 90 days of raw observations preserves exact forensic timestamps around lows (`cdx`'s sizing benchmark measured `< 16 ms` indexed 7d queries and `< 90 ms` 90d queries even at worst-case 60s continuous polling across 12 series; real 300s/120s cadences are 3–5× smaller).
4. **`usage_rollup_1h` (Tier 1 — Hourly rollups, 730-day / 2-year retention, ~6 MiB/yr)** — `WITHOUT ROWID`, `PRIMARY KEY (series_id, bucket_ts)`:
   - Columns: `sample_count`, `used_min`, `used_max`, `used_first`, `used_last`, `resets_at_last`, `reset_count`, `exhausted_count`, `rejected_count`.
   - Folded opportunistically from `usage_samples` older than `history_days` (at most once per hour during writes, plus bounded batch eviction if DB size approaches a `128 MiB` safety cap). Never averages away a 100% peak before a reset.
5. **`usage_cycles` (Tier 2 — Materialized reset-cycle ledger, 730-day retention, `< 100 KiB/yr`)** — `PRIMARY KEY (series_id, cycle_start_ts)`:
   - Incremental row per reset period: `expected_reset_ts`, `actual_reset_ts`, `first_observed_ts`, `last_observed_ts`, `sample_count`, `start_used_percent`, `peak_used_percent`, `end_used_percent`, `burned_pp`, `first_exhausted_ts`, `max_jump_pp`, `reset_kind` (`active` | `scheduled` | `early_reset` | `inferred_drop`).
6. **`usage_events` (Tier 3 — Sparse state transitions, 365-day retention, `< 500 KiB/yr`)** — indexed on `(provider, ts)`:
   - Records `exhausted` (`used_percent >= 100` or `rejected`), `reset_scheduled`, `reset_early` (`Δused <= -15 pp` without crossing scheduled `resets_at`), `spike_anomaly` (`Δused >= +25 pp` within `<= 15m`, capturing the Codex `+40%` jump noted in `~/bob/sase_usage.md`), `collector_error_start`, `collector_recovered`, and `account_generation_changed`.

**Read-only query rule:** `provider_usage_stats_query` checks whether `provider_usage_history.sqlite` exists; if absent, it returns `store_exists: false` merged with the live snapshot. When present, it opens with `OpenFlags::SQLITE_OPEN_READ_ONLY` and rejects unknown newer `schema_version` cleanly — readers never create, migrate, or prune the store. [The missing-history diagram](#figure-missing-history) traces how the proposed command returns a valid report from the live snapshot alone or a successful history read, separating store read failures.

<div id="figure-missing-history">

```mermaid
---
title: "How would sase stats usage handle missing history?"
accTitle: "Proposed command outcomes for absent or unreadable history"
accDescr: "Missing history yields a live snapshot. Both that and partial coverage are valid. A store read failure sends an error to standard error and exits with code one."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 20
    wrappingWidth: 205
---
flowchart TD
  DB{{"`**History database present?**`"}}
  NOW["`**Live snapshot only**<br/>Show current allowances`"]
  OPEN["`**Open read-only**<br/>Reject unknown newer schemas`"]
  DATA["`**Snapshot and history**<br/>Partial coverage is valid`"]
  OK["`**Exit 0**<br/>Return the report`"]
  ERR["`**Exit 1**<br/>Send diagnostic to<br/>standard error`"]
  DB -.->|"No"| NOW
  DB -.->|"Yes"| OPEN
  OPEN -.->|"Read succeeds"| DATA
  OPEN -.->|"Store read fails"| ERR
  NOW -.->|"No history yet"| OK
  DATA -.->|"Full or partial"| OK
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class DB,OPEN decision
  class NOW,DATA,OK outcome
  class ERR risk
  class DB,OPEN,NOW,DATA,OK,ERR proposed
```

_An absent database or partial coverage yields exit 0, while a store read failure yields exit 1 and a diagnostic on standard error._

</div>

### Deterministic trend and cycle math

```mermaid
---
title: "How is one provider allowance series drawn across a time range?"
accTitle: "Allowance series and bucket plotting decision rule"
accDescr: "Overlapping windows are never combined. Within a single window and account generation, buckets with no sample render as a gap, reset crossings break the cycle, and sampled buckets plot peak used percent while keeping current remaining percent separate."
config:
  layout: dagre
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  Q1{{"`**Multiple windows?**`"}}
  Q2{{"`**Sample in bucket?**`"}}
  Q3{{"`**Reset crossed?**`"}}
  REFUSE["`**Never merge**<br/>Separate lane or chip`"]
  GAP["`**Render gap dots**<br/>Missing is not 0%`"]
  SPLIT["`**Break cycle**<br/>Mark reset on axis`"]
  PLOT["`**Plot peak % used**<br/>Preserve cap hits`"]

  Q1 -->|"Yes"| REFUSE
  Q1 -->|"No (one key)"| Q2
  Q2 -->|"No"| GAP
  Q2 -->|"Yes"| Q3
  Q3 -->|"Yes"| SPLIT
  Q3 -->|"No"| PLOT
  SPLIT -->|"new cycle"| PLOT

  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414

  class Q1,Q2,Q3 decision
  class GAP,SPLIT,PLOT outcome
  class REFUSE risk
```

*Caption: Every edge follows the exclusive branch for one `(provider, window_key)` time bucket; converging arrows into `Plot peak % used` mean either path plots the single-window bucket after an optional cycle split. Rendered with Mermaid CLI 12.0.0 at 606.1 × 652 px, fit 100.0%.*

All analytical math runs deterministically in `sase_core::provider_usage`:

1. **Time-range & shared bin axis:** Accept half-open `[start_ts, end_ts)` from `parse_stats_range` (`src/sase/stats/ranges.py`), capping `end_ts` at `now` so clock-skewed future timestamps never leak in. For `-r all`, anchor `start_ts` at `earliest_sample_ts` among selected providers (never 1970); for explicit ranges (`7d`, `30d`), preserve the requested X-axis and mark leading pre-history slots distinctly from mid-range collection gaps. Choose the smallest uniform step in `(5m, 10m, 15m, 30m, 1h, 2h, 3h, 6h, 12h, 24h, 48h, 72h, 7d, ...)` yielding `<= 120` canonical bins, and precompute width-adapted variants (`60`, `30`, `15` cells) in Rust so TUI terminal resizes never re-query SQLite.
2. **Reset detection (jitter-tolerant):** Classify a reset between consecutive samples `(prev, curr)` of one series when:
   - `curr.resets_at - prev.resets_at > 300s` (5-minute tolerance absorbs Claude's prose-parsed minute rounding), OR
   - `curr.period_start - prev.period_start > 300s`, OR
   - `prev.observed_at < prev.resets_at <= curr.observed_at` accompanied by `curr.used_percent < prev.used_percent`, OR
   - `curr.used_percent <= prev.used_percent - 15.0` without crossing `resets_at` (flagged as `early_reset`).
3. **Honest gaps & coverage:** Buckets with `sample_count == 0` emit `null` (`···`), never `0%`. Report `sampled_bins / total_bins`, `longest_silence_seconds` (including leading/trailing silences inside post-start coverage), and distinguish `"history starts with next observation"`, `"collection off"`, `"history recording off (history_days=0)"`, and `"no observations in range"`.
4. **Cumulative burn (`burned_pp` & window-equivalents):** Sum positive in-cycle increments `max(0, u_i - u_{i-1})` plus each post-reset cycle's initial `u_j`. Burning a full weekly window, resetting, and burning `42%` more reports `142 pp (1.4×)` rather than a meaningless `end - start`.
5. **In-cycle pace & projection (strictly single-cycle, noise-guarded):** Computed **only within the active reset period** when `elapsed >= 30m` and `sample_count >= 2` (never across a reset boundary). Using reported `duration_seconds` or nominal classified period (`604,800s` weekly, `18,000s` 5h session, explicitly marked nominal when inferred):
   - `pace_state`: `idle` (`burned_pp < 2.0`), `flat` (non-depleting), `depleting` (`pace_ratio = (used / 100) / (elapsed / duration)` + projected time-to-0% when `pace_ratio > 1.0`, e.g., `1.5× · hits 0% 2d 11h early`), `exhausted` (`0% left`), or `insufficient` (`—`).
6. **Low-incident forensic neighbours (`cdx`):** For each window's minimum remaining (`peak_used`) in range, return the preceding observation, the most recent occurrence of the low, the first observation after recovery/reset, and the final observation in range so drilldown can explain exact depletion and recovery times without scanning raw tables in Python.

[The reset-and-pace diagram](#figure-reset-and-pace) contrasts the two proposed calculation paths after a reset: cumulative burn spans cycles, whereas pace estimation draws only from the active cycle.

<div id="figure-reset-and-pace">

```mermaid
---
title: "What carries across a reset in the proposed Usage view?"
accTitle: "Cumulative usage and current pace across a reset"
accDescr: "For one window, cumulative usage spans cycles. Pace uses only the active cycle and needs at least 30 minutes and two samples."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 224
---
flowchart TD
  W["`**One allowance window**<br/>Range spans a reset`"]
  B["`**Cumulative usage**<br/>Sum positive changes<br/>within each cycle`"]
  R["`**After each reset**<br/>Include initial usage`"]
  T["`**Example**<br/>100 + 42 = 142<br/>percentage points`"]
  A["`**Current pace**<br/>Use only the active cycle`"]
  Q{{"`**At least 30 minutes**<br/>**and two samples?**`"}}
  P["`**Assess pace**<br/>Use cycle duration`"]
  I["`**Insufficient data**<br/>No pace estimate`"]
  W -.->|"across cycles"| B
  B -.->|"also count"| R
  R -.->|"full cycle then 42%"| T
  W -.->|"since reset"| A
  A -.->|"check evidence"| Q
  Q -.->|"Yes"| P
  Q -.->|"No"| I
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class W,B,R,A focus
  class Q,I decision
  class T,P outcome
  class B,R,T,A,Q,P,I proposed
```

_Usage accumulates across resets, while a new pace estimate requires at least 30 minutes and two samples in the active cycle._

</div>

---

## Visual and CLI design in sase

### Visual system and FiraCode-safe rendering

- **Aligned Small-Multiples Band Charts (`▁▂▃▄▅▆▇█`):** Every plotted series gets its own fixed `0–100% used` lane (3 rows = 24 vertical sub-levels in Overview; 8 rows = 64 vertical sub-levels in Drilldown) aligned to one shared X-axis. Zero overplotting, zero single-cell color collisions, and 100% native `FiraCode` monospace widths (`0.6154em`) in both terminals and `resvg_py` PNG snapshots.
- **Reused SASE Palettes:**
  - **Curve bars & provider headers:** `sase.integrations.provider_palette.provider_style_for(provider)` (Claude `#FF5F00`/`#FFAF00`, Codex `#10A37F`/`#63D9B6`, AGY `#6E5DE7`/`#A99CF5`, Grok `#00C8D7`/`#5FE3EF`, Muse `#3D9BFF`/`#8CC4FF`), shifting the top cap-hit row (`>= critical_percent`, default `90%`) to critical `#FF5F5F`.
  - **`Left` (now) & `Low` (in-range min remaining) badges:** `usage_percent_color(remaining, dark=...)` (SASE's 10-bucket header capacity palette, inverted red chip at exact `0%`, `usage_neutral_color` when stale or from a closed historical range). Positive remainders `< 1%` format as `<1%` (`provider_usage_format_remaining_text`), never `0%`.
  - **Gaps & reset markers:** Dim `·` baseline dots for unsampled buckets; native box-drawing `╵` tick on the X-axis at reset boundaries (ASCII fallback: `_.:-=+*#` for bars, `.` for gaps, `^` for resets).

### TUI overview

`Statistics → Usage`, default `Weekly` lens, ~108 columns:

```text
Statistics  ▸  v ▣ Usage ▾   ◀ 10/10 ▶                                                     updated 08:15:12
› Track subscription allowance trends, burn pace, and reset cycles across providers.
 t/T Range Last 7 days · Dec 11 – Dec 18   g Group Usage · Weekly Windows   p/P Project All · not applied

╭─ Tightest Now ──────────╮╭─ Low in Range ───────────╮╭─ Fastest Burn ───────────╮╭─ Coverage & Events ─────╮
│ 🎭 Claude   0% left      ││ 🎭 Claude  0% (weekly)    ││ 🎭 Claude  22.0 pp/d     ││  2 resets · 1 cap hit   │
│ weekly · resets 1d 11h  ││ 🪐 AGY    12% (3p-5h)     ││ 1.54× budget · hit 0%    ││ 28/28 bins · this host  │
╰─────────────────────────╯╰──────────────────────────╯╰──────────────────────────╯╰─────────────────────────╯
╭─ Allowance used · Weekly windows · peak % used per 6h bin (0–100%) ────────────────────────────────────────╮
│ █ % used (0% floor → 100% cap) · red ≥90% · ╵ reset · ··· no sample · [g] Weekly / Session / All           │
│                                                                                                            │
│ 🪐 AGY      75% left │                                                             ▁▂▃▄ │ low 18% · 0.6×   │
│    gem-wk   5d 20h   │                 ▁▁▂▃▄▄▅▅▆▆▆▇▇         ▁▁▁▁▂▂▂▃▃▃▄▄▄▄▅▅▆▆▇▇██████ │ +3: 3p-5h low12% │
│                      │ ▁▁▂▃▄▅▆▇█████████████████████ ·· ▁▂▃▄▄▅▆████████████████████████ │                  │
│                                                                                                            │
│ 🎭 CLAUDE    0% left │                              ▃▆█████████████████████████████████ │ low  0% · 1.5×   │
│    weekly   1d 11h   │                  ▂▄▅▇███████████████████████████████████████████ │ [disabled]       │
│                      │ ▁▂▃▅▇███████████████████████████████████████████████████████████ │ +1: fable 89%    │
│                                                                                                            │
│ 🤖 CODEX    66% left │                                                                  │ low 66% · 0.8×   │
│    primary  3d 9h    │                                     ▁▁▂▂▃▃▃▄▄▅▅▆▆▆▇▇████████████ │ 0 resets         │
│                      │ ▁▁▂▃▃▄▄▅▅▆▆▇▇▇████████ ··· █████████████████████████████████████ │                  │
│                                                                                                            │
│ 🚀 GROK     99% left │                                                                  │ low 98% · idle   │
│    weekly   6d 6h    │                                                                  │ 1 reset          │
│                      │ ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁ │                  │
│                                                                                                            │
│ 🦋 MUSE     85% left │                                                                  │ low 85% · 0.4×   │
│    weekly   2d 11h   │                                                          ▁▁▂▂▃▃▄ │ +1: session 100% │
│                      │ ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▂▃▄▅▆▇██████████████████ │                  │
│                      └─────────────┴────────╵─────┴──────────────┴─────╵────────┴───────┘                  │
│                      Dec 11        Dec 13         Dec 15         Dec 17             Now                    │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Eligible providers · Enter to inspect windows, cycles, and lows ──────────────────────────────────────────╮
│   Provider   Headline Window   Left    Low   Resets   Burned        Pace                  Other Windows    │
│ ────────────────────────────────────────────────────────────────────────────────────────────────────────── │
│   🪐 agy     gemini-weekly      75%    18%   5d 20h   107 pp 1.1×   0.6× · ~58% at reset  3p-5h 90%(12%!)  │
│ ▸ 🎭 claude  weekly              0%     0%   1d 11h   100 pp 1.0×   1.5× · hit 0% -2d11h  fable 89% [dis]  │
│   🤖 codex   codex:primary      66%    66%   3d 9h     34 pp 0.3×   0.8× · ~78% at reset  —                │
│   🚀 grok    included_weekly    99%    98%   6d 6h      2 pp 0.0×   idle                  —                │
│   🦋 muse    weekly             85%    85%   2d 11h    15 pp 0.2×   0.4× · ~36% at reset  session 100%     │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
History since Dec 11, 2026 · this machine (athena) · Left = remaining now · Low = lowest remaining in range
        v view   [ / ] cycle   t range   g group   j/k select   Enter drill in   r refresh   ? help
```

### Provider drilldown

`Enter` on Claude / `sase stats usage -p claude`:

```text
Statistics  ▸  v ▣ Usage ▾   ◀ 10/10 ▶                                                     updated 08:15:12
› Track subscription allowance trends, burn pace, and reset cycles across providers.
 t/T Range Last 7 days · Dec 11 – Dec 18   Backspace Provider 🎭 claude   p/P Project All · not applied

╭─ 🎭 claude · subscription · [hard-disabled (ace) until Dec 19 20:00] ────────────────── Last 7 days ───────╮
│ NOW      weekly 0% left (resets 1d 11h) · weekly:claude-fable-5 89% left (resets 1d 11h) · fresh (1m ago)  │
│ PACE     weekly hit 100% used in 4d 13h (22.0 pp/d · 1.54× budget · exhausted 2d 11h before reset)         │
│ EVIDENCE 28/28 bins sampled (1,910 observations · probe + stream · longest silence 14m · collector ok)     │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Focused window · weekly (all models) · peak % used per 3h bin (0–100%) ───────────────────────────────────╮
│ █ % used · ┄ 90% critical · ┄ 75% warn · ═ active disable · ╵ reset                                        │
│ 100%┤                                             ════════════════════════════════════════════════════════ │
│     ┤                                           ▆█████████████████████████████████████████████████████████ │
│  90%┼┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄███████████████████████████████████████████████████████████ │
│  75%┼┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄▁▄▇█████████████████████████████████████████████████████████████ │
│  50%┤                           ▁▂▄▆██████████████████████████████████████████████████████████████████████ │
│  25%┤        ▁▂▃▄▅▆▇██████████████████████████████████████████████████████████████████████████████████████ │
│   0%└──────────────────┴───────────────────┴───────────────────┴───────────────────┴──────────────────────┘│
│     Dec 11             Dec 13              Dec 15              Dec 17                                  Now │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Windows · j/k switches focused window chart & cycle ledger (in-memory) ───────────────────────────────────╮
│   Window                  Scope        Left    Low   Resets   Trend (7d)         Burned    Pace            │
│ ────────────────────────────────────────────────────────────────────────────────────────────────────────── │
│ ▸ weekly                  all models     0%     0%   1d 11h   ▁▂▃▅▇███████████   100 pp    1.54× · hit 0%  │
│   weekly:claude-fable-5   fable-5       89%    89%   1d 11h   ▁▁▁▁▁▂▃▄▄▄▅▅▆▆▇█    11 pp    0.17× · ~17% pk │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Reset cycles & low incidents (weekly) ─────────────╮╭─ Local activity on athena (correlation, not billing)╮
│ Cycle / Observation     Left/Peak  Detail           ││ Runs    64 runs (✓ 59 · × 5) · 9h 14m agent time    │
│ ─────────────────────────────────────────────────── ││ Models  opus/xhigh 38 · sonnet/high 21 · fable 5    │
│ Dec 12→19 (active)      100% pk    0% at Dec16 21:04││ Projs   ■ sase 48 · ■ bob-cli 11 · ■ dev 5          │
│   ↳ Dec 16 20:55         3% left   probe (pre-low)  ││ Tokens  41.2M in · 1.8M out (89.4M cache read)      │
│   ↳ Dec 16 21:04         0% left   stream · cap hit ││ Note: shared accounts used on other machines or     │
│   ↳ Dec 18 08:14         0% left   probe (latest)   ││ direct CLIs also consume this provider allowance.   │
│ Dec 05→12               100% pk    0% (-20h early)  │╰─────────────────────────────────────────────────────╯
│ Nov 28→Dec 05            84% pk    16% left unused  │
╰─────────────────────────────────────────────────────╯
     v view   [ / ] cycle   t range   j/k window   Backspace all providers   r refresh   ? help
```

### Responsive breakpoints and navigation rules

- **Width adaptation (computed purely at render time from Rust's pre-binned variants — zero disk I/O on resize):**
  - **Wide (`>= 100` cols):** 4 KPI cards side-by-side (`Columns`), 3-row Overview trend lanes with right-hand `low / pace / secondary chip` gutter, full summary table, side-by-side Drilldown Cycle/Incident Ledger and Local Activity panels (`_USAGE_STACK_BELOW_WIDTH = 108`).
  - **Medium (`76–99` cols):** 2×2 KPI cards, compact 2-row lanes, drop `Burned` from Overview table, stack Cycle/Incident Ledger above Local Activity.
  - **Narrow / ASCII (`< 76` cols or `not ctx.unicode`):** Wrapped per-provider blocks (`Provider · Left · Low · Pace` on line 1, 15/30-cell sparkline on line 2), ASCII `_.:-=+*#` fallback when Unicode is disabled.
- **Navigation & Keybindings:**
  - `STATISTICS_VIEW_SPECS` appends `StatisticsViewSpec("usage", "Usage", ..., glyph="▣", cli_name="usage", groupings=(...), keywords=("allowance", "quota", "limits", "windows", "capacity", "subscription", "burn", "depletion", "resets", "remaining"))`.
  - `STATISTICS_VIEW_DIGIT_MAP` keeps `1`–`9` unchanged.
  - On `self._view == "usage"`: `j`/`Down`/`Ctrl+N` and `k`/`Up`/`Ctrl+P` move selection by stable provider ID (Overview) or window key (Drilldown) purely in-memory; `Enter` (`open_row`) drills into the selected provider (defaulting focused window to the window with the lowest in-range `Low`, or headline window on ties); `Backspace` (`drill_up`) restores Overview selection and scroll offset; `g` (`cycle_group`) cycles `Weekly Windows` → `Session Windows` → `All Windows` in-memory on Overview; `t`/`T`/`c` changes range; `r` schedules an off-thread local reload. Row clicks select and open the clicked provider/window.

[The window-focus diagram](#figure-window-focus) maps the proposed drilldown branch for the chart and cycle ledger: the window with the lowest remaining percentage in range, or the headline window on ties.

<div id="figure-window-focus">

```mermaid
---
title: "Which window would Usage open first?"
accTitle: "Proposed provider selection and return to overview"
accDescr: "Enter opens the window with the lowest remaining percentage in range. Ties use the headline window. Moving between windows updates the chart and ledger. Backspace restores the provider selection and scroll position."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 218
---
flowchart TD
  subgraph OVER["Proposed overview"]
    PROVIDER["`**Select a provider**<br/>j or k changes provider`"]
    RETURN["`**Restore overview**<br/>Keep selection and<br/>scroll position`"]
  end
  TIE{{"`**Tie for lowest % left**<br/>**in range?**`"}}
  subgraph DETAIL["Provider detail"]
    LOW["`**Focus the window**<br/>Least left in range`"]
    HEAD["`**Focus the headline**<br/>Default on ties`"]
    VIEW["`**Chart and cycle ledger**<br/>j or k switches windows<br/>in memory`"]
    LOW -.->|"Show"| VIEW
    HEAD -.->|"Show"| VIEW
  end
  PROVIDER -.->|"Enter"| TIE
  TIE -.->|"No"| LOW
  TIE -.->|"Yes"| HEAD
  VIEW -.->|"Backspace"| RETURN
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PROVIDER,RETURN focus
  class TIE decision
  class LOW,HEAD,VIEW outcome
  class PROVIDER,RETURN,TIE,LOW,HEAD,VIEW proposed
  style OVER fill:none,stroke:#3B78C2
  style DETAIL fill:none,stroke:#2E7D4F
```

_Enter opens the lowest window, ties favor the headline window, and Backspace restores the selected provider and scroll position._

</div>

### CLI contract and versioned JSON envelope

For `sase stats usage`, following `cli_rules.md` (alphabetical options, short alias on every long option, rich default, crisp `-h/--help` with metric definitions and `jq` examples):

```text
usage: sase stats usage [-h] [-D] [-f {json,markdown,rich}] [-g {all,session,weekly}]
                        [-j] [-p PROVIDER] [-r RANGE] [-w WINDOW]
```

| Option | Short | Default & Semantics |
| --- | --- | --- |
| `--format` | `-f` | `rich` (default; uses `RenderContext.from_console`), `markdown` (GFM tables + fenced aligned strips), or `json`. |
| `--group-by` | `-g` | Overview window lens: `weekly` (default), `session`, or `all`. |
| `--help` | `-h` | Metric definitions (drawn from `USAGE_REPORT_LEGENDS`) + copy-pasteable `jq` recipes. |
| `--include-disabled` | `-D` | Include collection-disabled or removed providers that have retained local history in range when `-p` is omitted. |
| `--json` | `-j` | Shorthand for `--format json` (exit `2` on conflicting `-f rich -j`). |
| `--provider` | `-p` | Repeatable provider ID (`ValueKind.PROVIDER` completion; also accepts exact retained provider IDs in history). Omitted → Overview; **1 provider → Provider Drilldown**; 2+ providers → filtered Overview (or per-provider detail blocks when `-w` is given). Unknown IDs (e.g., project name `-p sase`) exit `2` naming valid provider IDs. |
| `--range` | `-r` | `parse_stats_range` grammar (`today`, `24h`, `7d`, `30d`, `90d`, `all`, `Nh/Nd/Nw`, `YYYY-MM`, `YYYY-MM-DD`, `START..END`; default `7d`). |
| `--window` | `-w` | Repeatable exact window key filter (e.g. `gemini-5h`, `weekly:claude-fable-5`). |

- **Exit codes:** `0` valid report (including [cold-start empty history or partial coverage](#figure-missing-history)), `2` invalid CLI arguments/unknown provider/conflicting format flags, `1` store read failure or missing Rust binding (errors to `stderr`, never polluting JSON `stdout`).
- **JSON Envelope (`sase.stats.envelope.usage_stats_envelope`):**
  - `schema: "sase.stats.usage"`, `schema_version: 1`, `generated_at`, `machine`, `versions` (`sase`, `sase_core`, `metric_policy`), `query` (`providers`, `include_disabled`, `group_by`, `windows`, `timezone`, `range`, `project_filter_applied: false`).
  - `data`: `{coverage: {store_exists, collection_enabled, history_enabled, history_days, history_started_ts, truncated_before_ts, resolution, diagnostics}, providers: [{provider, eligibility, plan, account_generation, active_disable, collector_health, headline_window_key, windows: [{key, label, period_kind, duration_seconds, nominal_duration, scope, weekly_all, current, range_stats: {low_remaining_percent, low_observed_at, peak_used_percent, last_remaining_percent, last_observed_at, burned_pp, window_equivalents, reset_count, cap_hit_count, anomaly_count, sampled_bins, total_bins, longest_silence_seconds}, pace: {state, pp_per_day, pace_ratio, projected_exhaustion_ts}, low_neighbours: [...], bins: [...], cycles: [...], events: [...]}], local_activity: ...}]}`. Missing bucket values serialize as `null`, never `0`, and there is **no** combined multi-window percentage field.

---

## Recommended implementation plan and acceptance matrix

For `research.76.plan`:

1. **Phase 1 — `sase-core` History Store, Write Hook, and Query Reducer (land & ratchet first):**
   - Add `crates/sase_core/src/provider_usage/history/` ([WAL SQLite schema](#sqlite-schema-with-compaction-and-strict-read-only-queries), [fail-open post-lock writer](#fail-open-write-hook-and-offline-read-path) for `merge_window` winners, opportunistic `history_days` rollup/compaction + `128 MiB` cap, [`SQLITE_OPEN_READ_ONLY` query reducer](#deterministic-trend-and-cycle-math) with jitter-tolerant reset detection, width-variant bins, cycle ledger, and low-incident neighbours).
   - Register PyO3 bindings (`provider_usage_stats_query`, `provider_usage_history_prune` / additive history retention param on `provider_usage_record_observation`) in `crates/sase_core_py/src/provider_policy/` with round-trip tests; run `sase tool run check` in `sase-core`; ratchet `sase-core-revision.txt` and `tools/validate_sase_core_rs` in `sase`.
2. **Phase 2 — Config, Shared Loader, Pure Renderers, and `sase stats usage` CLI (`sase`):**
   - Add `llm_provider.usage_metrics.history_days: 90` (`0` disables history writes) to `src/sase/default_config.yml` and usage config loader/schema.
   - Add `src/sase/stats/usage/` (`models.py`, `query.py`, `loader.py`, `view.py`) and `src/sase/stats/render/usage_*.py` ([Rich Overview](#tui-overview), [Rich Drilldown](#provider-drilldown), Markdown, `usage_stats_envelope`), branching early in `stats/loader.py::load_statistics_view` so `view == "usage"` skips generic run/activity scans on Overview and queries `query_run_stats` + optional telemetry token totals only when drilling into one provider.
   - Wire [`sase stats usage`](#cli-contract-and-versioned-json-envelope) in `src/sase/main/{parser_stats,stats_handler,stats_handler_usage}.py` (updating `{project,usage}` metavar and unknown-view message).
3. **Phase 3 — `StatisticsPane` Integration, Docs, and Verification (`sase`):**
   - Append `"usage"` (`▣ Usage`) to `STATISTICS_VIEW_SPECS` in `src/sase/stats/registry.py`; wire `StatisticsPane` painting, `Project · not applied` scope styling, [in-memory `j`/`k`/`g`/`Enter`/`Backspace` actions](#responsive-breakpoints-and-navigation-rules), and `StatisticsHelpModal` Usage methodology copy.
   - Update tests with nine-view assumptions (`tests/ace/tui/test_statistics_{scope_header,view_picker_model,pane_view_navigation}.py`, `tests/stats/{test_registry,test_cli}.py`), add synthetic history + visual PNG snapshot tests, update `docs/reference/providers/usage.md` and `docs/reference/tui/machines-and-tools.md`, and run `just fix` (regenerating `docs/reference/cli/stats.md` and `src/sase/footprint/catalog.jsonl`) followed by `sase tool run check`.

| Verification Case | Required Outcome |
| --- | --- |
| Partial Claude stream updates, late out-of-order multi-window batches, `Unchanged` replays, `Error` probes, and `authoritative_empty` removals | Only winning per-window observations persist; no stale lows, duplicate timestamps, or fake `0%` points; `llm_provider_usage.json` hot path untouched. |
| Simulated history DB lock timeout, read-only filesystem, corrupt SQLite file, newer `schema_version`, or missing DB (Day-1 cold start) | Snapshot write and routing disables succeed without retry probes; cold start renders live `Now` values + `"History starts with the next observation"` (`SQLITE_OPEN_READ_ONLY` creates nothing). |
| Multi-window provider (`agy` 4 windows, `claude` weekly + Fable, `muse` hidden `session`) + `0%`, `0.3%` (`<1%`), `100%`, and a `0% left` dip followed by a reset inside one 6h bin | Zero summed/merged window percentages; `muse/session` visible; 6h bin preserves `100% used` peak while `Left` shows recovered `% left` and `Low` shows `0%`. |
| Routing-disabled provider (`claude` hard-disabled in `llm_provider_disables.json`) and project filter active (`p` set to `sase`) | `claude` remains visible in Overview with `[disabled]` badge; `Project` chip displays `not applied` and payload is invariant to project filter; `sase stats usage -p sase` exits `2`. |
| Picker & TUI navigation (`v0`, `0`, `1`–`9`, `v u Enter`, `[`, `j`/`k`, `g`, `Enter`, `Backspace`, resize `120` → `80` → `56` cols) | `1`–`9` unchanged; empty-picker `0` stays a no-op; `j`/`k`/`g`/`Enter`/`Backspace`/resize mutate in-memory without blocking the pump or re-querying SQLite; all chart glyphs native to `FiraCode`. |
