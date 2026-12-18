---
title: "Usage Statistics View & `sase stats usage`: Architecture, Critique, and Visual Design"
description: "Independent design research for adding a Usage view to Admin Center Statistics and a shared `sase stats usage` CLI, covering history persistence, trend math, provider drilldown, and terminal visualization."
date: 2026-12-18
researcher: gem
task_ref: "bob/sase.md#^usage-stats-view"
---

# Usage Statistics View & `sase stats usage`: Architecture, Critique, and Visual Design

## 1. Executive Summary & Verdict

Adding a **Usage** view to the Admin Center **Statistics** sub-tab together with a shared **`sase stats usage`** CLI command (`^usage-stats-view`) is a **high-value, well-timed feature** — especially now that `^stats-fuzzy-views` has removed the 9-tab ceiling on `StatisticsPane`. It fills an important gap between SASE's live point-in-time usage surfaces (`Providers · Usage` / `sase usage list`) and its agent-run analytics (`Statistics → Providers`): neither tells you **how fast you are burning allowance, whether a provider will run out before reset, how much of a subscription went unused across past billing cycles, or when a vendor anomaly/reset occurred**.

However, direct inspection of `sase` and `sase-core` reveals one foundational constraint that changes the scope of the work:

> **SASE currently stores zero subscription-usage history.** `~/.sase/llm_provider_usage.json` (`sase_core::provider_usage::store`) is strictly an overwrite-in-place latest snapshot per provider (~24 KB). Neither `~/.sase/telemetry/metrics.sqlite` nor `~/.sase/llm_provider_disables.json` records historical allowance percentages or past disable intervals.

Because of this, `^usage-stats-view` is inherently a **two-part system**:
1. **Forward-only durable history recording** in `sase_core` — hooked fail-open into the single existing write choke point (`record_provider_usage_observation`) so every 60-second AXE `usage_refresh` probe and passive Claude stream event builds history automatically with **zero extra provider API/CLI calls**.
2. **A shared Rust query + Python Rich/Markdown/JSON presentation layer** powering both **Statistics → Usage** and **`sase stats usage`**, following the exact architecture already proven by `sase stats project`.

**Answers to the two key design questions:**
- **Is this a good idea?** **Yes**, with seven concrete adjustments documented in Section 3 (most importantly: honest forward-only cold start, explicit window-class lenses that never merge overlapping windows, defining "enabled providers" to retain temporarily routing-disabled providers like Claude at 0%, and keeping Statistics strictly offline/read-only).
- **Is provider drilldown worth building?** **Yes — unequivocally.** Without drilldown, multi-window providers (`agy` with 4 windows, `claude` with 2–3, `muse` with 2) lose their secondary windows, per-reset-cycle depletion history has nowhere to live, and users cannot correlate burn spikes with the local models and projects running on that provider. Drilldown also subsumes the older task in `~/bob/sase_usage.md` (*"Drastically improve the 'Usage' view"*).

---

## 2. Current-State Ground Truth (Verified in Code & Live State)

Every architectural recommendation below is anchored in what `sase`, `sase-core`, and live machine state (`~/.sase/`) actually do today:

| Surface / Store | Location | What It Stores Today | Gap for Usage Trends |
|---|---|---|---|
| **Live usage cache** | `~/.sase/llm_provider_usage.json` (`sase_core::provider_usage::store`) | Latest merged observation per provider (`BTreeMap<String, ProviderUsageStoredProviderWire>`, capped at 512 KiB). | `merge_window` (`store.rs:1228-1252`) overwrites `used_percent` and `observed_at` in place. Zero historical samples. |
| **Telemetry SQLite** | `~/.sase/telemetry/metrics.sqlite` (`sase_core::telemetry::store`) | 414 MB; tiered `samples` (48h raw), `rollup_5m` (30d), `rollup_1h` (365d). Tracks `sase_llm_invocations_total`, tokens, latency, errors, and `sase_llm_provider_auto_disables_total`. | Zero subscription-allowance metrics; generic `(ts, metric, labels_json, value)` schema cannot carry `resets_at`, `period_start`, `vendor_state`, or cycle metadata without label-cardinality blowup. |
| **Provider disables** | `~/.sase/llm_provider_disables.json` (`sase_core::provider_disable`) | Active hard/soft disables only; expired records are pruned on read (`provider_disable.rs:147-156`). | No historical disable intervals; manual ACE disables (e.g., today's live `claude` hard disable with `source: "ace"`) leave no trace after expiry. |
| **Agent artifact index** | `~/.sase/agent_artifact_index.sqlite` (`sase_core::agent_stats`) | Durable local run history: start/finish timestamps, `provider`, `model`, `effort`, `project`, `status`, commits, runtime. | Great for **correlating** what drove a burn on this machine; cannot measure subscription quota itself (and misses runs on other machines sharing the same subscription). |
| **Live Usage UI & CLI** | `ProviderUsageModal` (`u`), `ProviderUsageIndicator` header, `sase usage list/refresh` | Live snapshot inspection, manual refresh submission, header attention badges (`weekly_all: always`, others `< 20% left`). | Point-in-time only; explicitly documented in `docs/reference/providers/usage.md:102-103` as *"current state, not a history of every sample"*. |
| **Statistics TUI & CLI** | `StatisticsPane` (`src/sase/ace/tui/modals/statistics_pane*.py`), `sase stats project` (`src/sase/stats/`) | 9 registered views (`overview`, `runners`, `projects`, `providers`, `activity`, `macros`, `plans_questions`, `perf`, `footprint`), fuzzy view picker (`v`/`0`/`'`), shared `RenderContext`, `sase.stats.*` JSON envelope. | `Statistics → Providers` only shows agent run counts, success rates, and average runtimes — no allowance trends. |

### Live Multi-Provider Realities Observed on `athena`
Inspecting `sase usage list --json` and `~/.sase/llm_provider_disables.json` on `athena` surfaces concrete vendor quirks that the design MUST handle faithfully:

| Provider | Active Windows Today | Headline (`weekly_all`) | `duration_seconds` | `resets_at` | Probe Floor | Real-World Quirks |
|---|---|---|---|---|---|---|
| **`agy`** | `gemini-weekly` (76% left), `gemini-5h` (90% left), `3p-weekly` (100%), `3p-5h` (100%) | `gemini-weekly` (special-cased in `indicator.rs:828-832`) | `604800`, `18000` | Set once used; `null` when untouched | `120s` | 4 windows across 2 `model_family` scopes (`gemini`, `3p`); untouched windows sit at `0% used` with no reset clock. |
| **`claude`** | `weekly` (0% left), `weekly:claude-fable-5` (89% left); optional `session` (5h) | `weekly` | `null` (key-classified) | Present (parsed prose) | `300s` + passive stream | Currently **hard-disabled** (`source: "ace"`) precisely because `weekly` hit 0% left! Reset timestamps can jitter slightly from prose parsing; passive stream events write partial updates. |
| **`codex`** | `codex:primary` (66% left); optional `codex:secondary` / extra buckets | `codex:primary` | `604800` | Present | `120s` | Reported in `~/bob/sase_usage.md` to occasionally jump +40% or reset early unexpectedly. |
| **`grok`** | `included_weekly` (99% left); optional `included_monthly` | `included_weekly` | `604800` | Present + `period_start` | `120s` | `vendor_state: "unknown"`, diagnostic `grok_build_billing_first_party_unstable`; post-reset omitted fields normalize to 0% used. |
| **`muse`** | `weekly` (85% left), `session` (100% left) | `weekly` | `null` on `weekly`, `18000` on `session` | Present (`session` has `period_start`) | `180s` | `weekly` deliberately omits `duration_seconds` (`muse.rs:8-11`); `session` is hidden from header by default (`muse.windows.session: never`). |

### Governing SASE Decisions & Constraints
- **`decisions:rust-core-required`:** Shared query, rollup, reset-cycle detection, and burn-pace math MUST live in `sase-core` (`sase_core::provider_usage`) with PyO3 bindings and no Python fallback.
- **`decisions:corpus-before-mechanism`:** Do not invent speculative ML forecasting or cross-machine sync before the local history corpus exists; keep metrics deterministic and honest about coverage.
- **`glossary:usage-window`:** *"Usage windows can overlap, and their percentages are independent: do not add, average, or otherwise merge them."*
- **`tui_perf.md`:** Never block Textual's event loop or message pump; run disk/SQLite reads in off-thread workers (`StatisticsPane`'s existing worker + debouncer path), keep `j`/`k` highlight movement instant (p95 < 16 ms), and never spawn provider CLIs from a Statistics view.
- **`cli_rules.md`:** Alphabetical subcommands/options, short alias for every public long option, rich colored output by default, clear `-h/--help`.
- **Bundled Visual Font Constraint (measured with `fontTools`):** In `src/sase/ace/tui/fonts/`, `FiraCode-Regular.ttf` and `FiraCode-Bold.ttf` cover **128/128 box-drawing** and **32/32 block elements** at an exact `0.615em` cell width, but **0/256 Braille glyphs (`U+2800`–`U+28FF`)**. Braille falls back to proportional `DejaVuSans.ttf` at **`0.732em` (+19% wider)**, causing horizontal cell-overflow/alignment artifacts in `resvg_py` visual snapshots. Native vertical eighth-blocks (`▁▂▃▄▅▆▇█`) and box drawing (`─│┆┈`) avoid this completely.

---

## 3. Critique of the Plan & Justified Requirement Adjustments

Overall, the plan in `^usage-stats-view` is sound in spirit and fits SASE's Statistics architecture naturally. However, taking the brief literally without adjustments would produce a view that either misleads the user or breaks SASE invariants. Seven concrete adjustments are warranted:

| # | Original Requirement / Assumption | Critique / Risk | Proposed Adjustment |
|---|---|---|---|
| **1** | Show usage trends over the selected time range (`today`..`all`) | Zero usage history exists on disk today; shipping a chart-only view makes it look broken for days after rollout. | **Pair forward-only SQLite history recording with an always-populated Day-1 live status strip + explicit coverage banner** (`Usage history begins <date> · collecting every 2–5m`). Never backfill or synthesize fake curves. |
| **2** | *"overview of the usage trend for enabled providers"* | "Enabled" is ambiguous in SASE (routing-enabled vs collection-eligible vs installed). Filtering out routing-disabled providers would **hide Claude today — the single provider at 0% left!** | **Default to `eligible_usage_providers()` (collection-eligible, *including* temporarily routing-disabled providers)**, badging disabled providers clearly (`[disabled · resets 1d 11h]`). Add **`-D` / `--include-disabled`** (matching `sase stats project -D`) to include collection-disabled or historical providers with data in range (e.g., Grok after cancelling a subscription). |
| **3** | One usage trend per provider in the overview | Multi-window providers (`agy` 4 windows, `claude` 2–3, `muse` 2) cannot be merged or switched mid-line (`glossary:usage-window`). Plotting `summary.used_percent` would let 5h spikes hijack a 7d weekly curve. | **Every plotted series represents one exact `(provider, window_key)`.** Default the Overview chart to each provider's headline **`weekly`** window (`is_weekly_all_window`), and wire **`g` / `-g --group-by`** to switch lenses: `weekly` (default) · `session` (5h windows for intraday) · `all` (every observed window). |
| **4** | Unspecified Y-axis polarity (`% used` vs `% remaining`) | Header badges show `% left` (fuel gauge), while "usage trend" implies rising consumption (0% idle → 100% cap). | **Plot `% used` (0% floor → 100% ceiling) on trend graphs** so spikes rise, exhaustion hits the top rail, and unused plans (`grok` at 1%) hug the bottom — while **displaying `Left` (`76% left`, `0%`) with SASE's 10-bucket capacity palette in KPI tiles and tables** for continuity with the header indicator. |
| **5** | Global `StatisticsPane` project filter (`p` / `P`) | Subscription quotas are account-wide, not project-scoped. Filtering a quota line by project would be factually wrong. | **Ignore the project filter on quota series and mark `Project · not applied` in the scope bar** (identical to `Statistics → Perf`). Surface per-project local run attribution inside **Provider Drilldown** instead. |
| **6** | *"Maybe we don't need drilldown support?"* | Skipping drilldown leaves multi-window providers half-blind, drops reset-cycle depletion statistics, and loses burn-spike attribution. | **Build Provider Drilldown as a first-class 2-level view** (`Enter` on a provider row in TUI / `-p <provider>` in CLI; `Backspace` returns). Inside drilldown, `j`/`k` switches the focused window among that provider's windows, updating the high-res chart and reset-cycle ledger live. |
| **7** | Live refresh vs offline Statistics | If `r` in Statistics or `sase stats usage` triggered live provider CLIs, it would add 5–15s latency, risk vendor rate limits, and violate `StatisticsPane`'s offline contract. | **Keep `Statistics → Usage` and `sase stats usage` strictly offline/read-only.** `r` reloads from local disk (`llm_provider_usage.json` + history DB); `sase usage refresh` and AXE's 60s `usage` routine remain the sole probe triggers. |

### Why NOT Merge `Providers · Usage` Modal (`u`) or `Statistics → Providers`?
- **`Providers · Usage` (`u`) & `sase usage`** are **operational controls**: they check live freshness, show collector backoff/retry diagnostics, and trigger bounded durable probes (`u` / `sase usage refresh`).
- **`Statistics → Providers`** answers **agent execution mix**: run counts, model/effort shares, success rates, and runtimes from `agent_artifact_index`.
- **`Statistics → Usage` & `sase stats usage`** answer **capacity & subscription economics over time**: allowance burn trends, pacing vs reset, cycle utilization/waste, and anomalies. Keeping the three responsibilities cleanly separated preserves crisp mental models and zero UX bloat.

---

## 4. Storage & Data-Model Architecture (`sase_core`)

### 4.1 Where History Plugs In (Fail-Open Single Choke Point)

Every subscription-usage observation in SASE — whether from AXE's 60-second inline `usage_refresh` routine, a manual `sase usage refresh`, or Claude's passive stream-event hook (`_claude_passive.py:240`) — already flows through **one Rust function**: `sase_core::provider_usage::store::record_provider_usage_observation`.

```mermaid
---
title: "How does history storage plug in without risking live usage?"
accTitle: "Fail-open usage history architecture"
accDescr: "Probes and passive stream hooks feed record_provider_usage_observation, which writes the live JSON cache first and appends fail-open to a proposed Rust SQLite history store queried by both the TUI and CLI."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 180
---
flowchart TD
  IN["`**Probes & Claude stream**<br/>Existing 60s collection`"]
  WRITE["`**record_provider_usage_observation**<br/>Single Rust write choke point`"]
  LIVE["`**llm_provider_usage.json**<br/>Live cache · header & sase usage`"]
  HIST["`**provider_usage_history.sqlite**<br/>Proposed 14d raw, 1h rollup, cycles`"]
  QUERY["`**query_provider_usage_stats**<br/>Proposed Rust query + run correlation`"]
  UI["`**Shared sase.stats.usage render**<br/>Statistics → Usage + sase stats usage`"]

  IN --> WRITE
  WRITE ==>|"1. authoritative"| LIVE
  WRITE -.->|"2. fail-open"| HIST
  LIVE -->|"current state"| QUERY
  HIST -.->|"time-series & cycles"| QUERY
  QUERY -.->|"UsageStatsResponseWire"| UI

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3

  class IN,WRITE,LIVE focus
  class HIST,QUERY,UI outcome
  class HIST proposed
  class QUERY proposed
  class UI proposed
```

*Caption: Every probe and passive stream observation writes the authoritative live JSON cache first and mirrors fail-open into a dedicated Rust SQLite history store; `query_provider_usage_stats` merges **both** live current state and historical series/cycles for the shared TUI and CLI renderer.*

### 4.2 Storage Backend Trade-Offs

| Criterion | **Dedicated Rust SQLite** (`~/.sase/provider_usage_history.sqlite`) — **Recommended** | Reuse `~/.sase/telemetry/metrics.sqlite` | Append-Only JSONL (`~/.sase/provider_usage_history.jsonl`) |
|---|---|---|---|
| **Domain fidelity** | **Native** — first-class columns for `resets_at`, `period_start`, `vendor_state`, `account_generation`, `weekly_all`, materialized `usage_cycles`, and sparse `usage_events`. | **Poor** — `(ts, metric, labels_json, value)` forces reset timestamps into labels (unbounded cardinality) or discards them entirely. | **Moderate** — lossless raw log, but requires full scan or secondary index for rollups/cycles. |
| **Works when `telemetry.enabled: false`** | **Yes** | **No** | **Yes** |
| **Write isolation & lock contention** | **High** — separate WAL-mode SQLite DB with `busy_timeout`; zero contention with telemetry's 15s flushes across all subsystems (already 414 MB). | Contends on a 414 MB multi-subsystem database. | Requires manual `fs2` locking + atomic file rewrite during compaction. |
| **Query latency (`90d` / `all`)** | **< 5 ms** via indexed scans on `usage_rollup_1h` and `usage_cycles`. | Moderate (mixed with 750k unrelated rows). | Linear O(N) parse; degrades over months. |
| **Failure blast radius** | **Fail-open** — live `llm_provider_usage.json` write commits first; SQLite errors log a diagnostic without breaking probes or header badges. | Couples live usage writes to telemetry health. | Fail-open possible, but partial line corruption needs recovery logic. |

### 4.3 Concrete SQLite Schema & Disk Budget

Using `rusqlite` in WAL mode (`PRAGMA journal_mode = WAL; synchronous = NORMAL; busy_timeout = 250`):

1. **`usage_samples` (Tier 0 — Raw, 14-day retention, ~5 MB steady-state):**
   - Columns: `(provider, context_id, account_generation, window_key, observed_at, used_percent, resets_at, period_start, duration_seconds, period_kind, scope_kind, weekly_all, vendor_state, source, window_label, plan)`
   - Primary key / index: `(provider, window_key, account_generation, observed_at)`.
   - Write policy: append every accepted `Ok` window observation (plus de-duplicate exact `(observed_at, used_percent, resets_at)` replays). With 5 providers × ~10 windows × 20 samples/hr = ~4,800 rows/day → ~67,000 rows over 14 days (~5 MB).
   - Preserves full 2–5 minute fidelity for `today`, `24h`, and `7d` (two full weekly cycles!).

2. **`usage_rollup_1h` (Tier 1 — Hourly rollups, 2-year retention, ~7 MB/year):**
   - Columns: `(provider, context_id, account_generation, window_key, bucket_ts, sample_count, used_min, used_max, used_first, used_last, resets_at_last, reset_count, exhausted_samples, rejected_samples, period_kind, scope_kind, weekly_all, window_label)`
   - Primary key: `(provider, window_key, account_generation, bucket_ts)`.
   - Folded automatically from `usage_samples` rows older than 14 days (opportunistically at most once per hour during writes + from `sase_chop_state_retention`, mirroring `telemetry::store::maintain`).
   - **Critical invariant:** storing `used_min`, `used_max`, `used_first`, `used_last`, and `reset_count` means a 100% cap hit followed by a reset inside the same hour is **never averaged down to 50%**.

3. **`usage_cycles` (Tier 2 — Materialized Reset-Cycle Ledger, retained forever, ~50 KB/year):**
   - One row per `(provider, context_id, account_generation, window_key, cycle_id)` (updated incrementally on each observation):
   - Columns: `cycle_start_ts`, `expected_reset_ts`, `actual_reset_ts` (nullable while active), `first_observed_ts`, `last_observed_ts`, `sample_count`, `start_used_percent`, `peak_used_percent`, `end_used_percent`, `total_positive_burn_pp`, `first_exhausted_ts` (first reading `>= 100.0` or `vendor_state == 'rejected'`), `max_single_jump_pp`, `reset_kind` (`active` | `scheduled` | `early_reset` | `inferred_drop`).
   - Makes multi-month cycle economics (`90d`, `all`) instant (`< 1 ms`) even after raw samples roll off!

4. **`usage_events` (Tier 3 — Sparse Notable Events, 1-year retention, < 500 KB/year):**
   - Columns: `(ts, provider, context_id, account_generation, window_key, event_kind, detail_json)`
   - Captures state transitions only (never repetitive ticks):
     - `collector_error_start` / `collector_recovered` (distinguishes outages from idle flatness)
     - `exhausted` (crossing `used_percent >= 100` or `vendor_state == rejected`)
     - `reset_scheduled` / `reset_early` (explicit reset boundary markers)
     - `spike_anomaly` (`Δused >= +25 pp` in `<= 15 min` — surfaces Codex-style sudden jumps)
     - `account_generation_changed`
     - `provider_disabled` / `provider_enabled` (optional Phase 4 hook from `provider_disable.rs` recording `source` + `mode` + `expires_at`!)

**Total 1-year footprint:** ~12–15 MB — under 4% the size of `metrics.sqlite` — with zero impact on `llm_provider_usage.json`.

---

## 5. Reliable Trend Mathematics & Edge-Case Handling

Terminal dashboards lose user trust fastest when naive math lies across resets, sleep gaps, or vendor quirks. All of the following rules should live deterministically in `sase_core::provider_usage::history`:

1. **Reset-Boundary Detection (Never Interpolate or Regress Across a Reset):**
   Between consecutive samples `(prev, curr)` of the same `(provider, window_key, account_generation)`, classify a **reset** if any condition holds:
   - `curr.resets_at - prev.resets_at > 300s` (5-minute tolerance absorbs Claude's minute-rounded prose reset parsing), OR
   - `curr.period_start - prev.period_start > 300s`, OR
   - `prev.resets_at` was crossed (`prev.observed_at < prev.resets_at <= curr.observed_at`) and `curr.used_percent < prev.used_percent`, OR
   - **Unexpected early reset:** `curr.used_percent <= prev.used_percent - 15.0` without a scheduled reset crossing (directly detects Codex early resets and records `reset_kind = "early_reset"`).

2. **Honest Gap Handling (Sleep / Collector Outage ≠ 0% Usage):**
   - Define `gap_threshold = max(4 × effective_cadence, 30 min)` (using each provider's probe floor from `usage_probe_floors()`).
   - Any interval exceeding `gap_threshold` is emitted as an explicit **missing bucket (`None`)**, rendered as a subtle baseline dot strip (`···`) rather than a fabricated flat zero or linear ramp across a closed laptop.
   - Compute **`coverage_ratio`** (`covered_seconds / (range_end - max(range_start, earliest_recorded_ts))`) and surface it openly.

3. **Exact Burn Total (`Total Burned` in Percentage Points & Window-Equivalents):**
   - Because sawtooth waves drop back to 0% at reset, `end_used - start_used` is meaningless across a reset!
   - Instead compute **cumulative positive burn**:
     $$\text{Burned}_{[a,b]} = \sum_{\text{in-cycle }(i-1 \to i)} \max(0,\, u_i - u_{i-1}) + \sum_{\text{post-reset first sample } j} u_j$$
   - Example: burning 100% of Claude's weekly quota, resetting, then burning 42% more over a 10-day range reports **`142 pp (1.4× weekly)`**. Over 30d (~4.3 weeks), `392 pp` vs `12 pp` immediately quantifies subscription utilization.

4. **In-Cycle Burn Pace & Budget Pacing Delta (Guarded Against Noise):**
   - Computed **strictly within the active cycle** (`cycle_start` → `now`), where `cycle_duration` uses `duration_seconds` when reported, or the classified nominal period (`604,800s` for `Weekly`, `18,000s` for `Session` — explicitly marked nominal for `claude/weekly` and `muse/weekly`).
   - **Minimum evidence guard:** Emit `pace = None` (`—`) unless `elapsed >= 30 min`, `sample_count >= 2`, and `cycle_burn_pp >= 2.0` (prevents absurd 1-sample extrapolations).
   - **Budget ratio (`pace_ratio`):**
     $$\text{pace\_ratio} = \frac{\text{used\_percent} / 100}{\text{elapsed} / \text{cycle\_duration}}$$
     - `1.0×` = exactly steady linear burn (`14.3 pp/day` on a 7d window).
     - `1.5×` = burning 50% faster than budget → projects hitting 100% at `cycle_duration / 1.5` (e.g., `hits 0% 2d 8h early`).
     - `0.4×` = on pace to end the week around `40% used` (`~60% unused at reset`).
   - Also report a **recent 24h velocity** (`recent_pp_per_day`) in drilldown so a sudden burst today stands out against a quiet week.

5. **Bucket Downsampling Without Erasing Peaks:**
   - When compressing samples/rollups into `W` terminal plot columns (40–100 cols), each column carries `(used_min, used_max, used_last, has_reset, has_exhausted, has_anomaly, sample_count)`.
   - **Overview lanes** plot `used_max` (peak utilization in that column) so a brief 100% cap hit is never smoothed into 55%.
   - **Drilldown hero chart** renders `used_last` (or `used_max`) with a subtle shade band (`░`) spanning `[used_min, used_max]` when zoomed out (`30d`, `90d`, `all`) and marks reset columns with `↻` on the axis!

6. **Account-Generation Fencing:**
   - Queries partition strictly by `account_generation` (never diffing across an account switch) and default to the current generation while emitting a subtle notice if a generation change occurred inside the range.

---

## 6. Visual & Interaction Design (Intuitive, Reliable, and Beautiful)

### 6.1 Charting Primitive Decision: Aligned Small-Multiples Band Charts vs. Overlaid Braille

| Criterion | **Aligned Small-Multiples Band Chart** (`▁▂▃▄▅▆▇█`, 3 rows/provider) — **Recommended** | Single Overlaid Braille Chart (`U+2800`–`U+28FF`, 10 rows) |
|---|---|---|
| **Overplotting / color collision (5 providers)** | **Zero.** Each provider owns its own clean 0–100% lane in its exact brand hue (`provider_palette.py`). | **Severe.** A single terminal cell has only 1 foreground color; crossing or hugging series (`grok` 1%, `muse` 5%) overwrite each other's color. |
| **Vertical resolution** | **24 sub-levels per lane** (4.2% precision) in Overview; **64–80 sub-levels** (1.25% precision) in Drilldown hero chart! | 40 sub-levels total across all 5 series combined. |
| **Font & Visual Snapshot fidelity (`resvg_py`)** | **100% native `FiraCode`** at exact `0.615em` monospace width — byte-exact in visual snapshots and every terminal. | **0/256 Braille in `FiraCode`**; falls back to `DejaVuSans` at `0.732em` (+19% wider), risking glyph overlap/misalignment. |
| **Cross-provider story** | **Superior.** Shared aligned X-axis makes handoffs visually unmistakable (Claude peaks at 100% Wed → AGY & Codex slope up immediately underneath!). | Tangled spaghetti once 4–5 sawtooth curves cross resets at different weekdays. |
| **Consistency with SASE** | Directly extends `StatisticsRunnersRenderingMixin._runner_timeline` (vertical eighth-blocks + box axes) and `sase.stats.render` (`RenderContext`, ASCII `_.:-=+*#` fallback, Markdown). | Introduces an unrelated glyph family with poor ASCII/Markdown degradation. |

**Color System (Reusing Existing SASE Palettes — Zero Invented Clashes):**
- **Provider curve fills & headers:** `sase.integrations.provider_palette.provider_style_for(provider)` — Claude `#FF5F00`/`#FFAF00`, Codex `#10A37F`/`#63D9B6`, AGY `#6E5DE7`/`#A99CF5`, Grok `#00C8D7`/`#5FE3EF`, Muse `#3D9BFF`/`#8CC4FF`.
- **Current remaining % badges (`Left` column & KPI tiles):** `sase.ace.tui.widgets._usage_indicator_palette.usage_percent_color(remaining, dark=...)` — exact 10-bucket capacity scale from header badges (blue/cyan 81–100% → green 61–70% → amber 31–40% → red 0–10%, inverted chip for `0%`).
- **Threshold & exhaustion accents:** `STATUS_COLORS` (`#FFD700` warn at `warn_percent` 75%, `#FF5F5F` critical cap highlight at `critical_percent` 90% / exhaustion, `#6C6C6C` dim axes & gap dots).
- **View accent & glyph:** `#FF87D7` Statistics accent + **`◒`** glyph (verified native in `FiraCode-Regular.ttf` at `0.615em`; distinct from all 9 existing view glyphs `◆ ≡ ◫ ◈ ✦ # ? ◔ ◎`).

### 6.2 Mockup 1 — Overview (All Enabled Providers, 108 Columns)

```text
Statistics  ▸  v ◒ Usage ▾   10/10                                                         updated 07:53:12
› Track subscription allowance trends, burn pace, and reset cycles across providers.
 t/T Range Last 7 days · Dec 11 – Dec 18   g Lens Weekly   p/P Project All · not applied

╭─ Tightest ──────────────╮╭─ Fleet Health ───────────╮╭─ Fastest Burn ───────────╮╭─ Range Activity ────────╮
│ 🎭 Claude  0% left       ││     4 / 5 healthy        ││ 🎭 Claude  22.0 pp/d     ││   2 resets · 1 cap hit  │
│ weekly · resets 1d 11h  ││ 1 exhausted · 1 disabled ││ 1.54× budget · Codex 8.4 ││ 98% sampled · since Dec11│
╰─────────────────────────╯╰──────────────────────────╯╰──────────────────────────╯╰─────────────────────────╯
╭─ Usage trend · Weekly windows · 0–100% used ───────────────────────────────────────────────────────────────╮
│ █ % used (fixed 0–100% per lane) · red top ≥90% · ↻ reset · ··· no samples · [g] Weekly / Session / All    │
│                                                                                                            │
│ 🪐 AGY     76% left │                                                             ▁▂▃▄ │ peak 24% · 0.6×   │
│    gem-wk  5d 20h   │                 ▁▁▂▃▄▄▅▅▆▆▆▇▇  ↻      ▁▁▁▁▂▂▂▃▃▃▄▄▄▄▅▅▆▆▇▇██████ │ 1 reset           │
│                     │ ▁▁▂▃▄▅▆▇█████████████████████  ▁▂▃▄▄▅▆██████████████████████████ │                   │
│                                                                                                            │
│ 🎭 CLAUDE   0% left │                              ▃▆█████████████████████████████████ │ peak 100% · 1.5×  │
│    weekly  1d 11h   │                  ▂▄▅▇███████████████████████████████████████████ │ disabled · 1 hit  │
│    [disabled]       │  ▁▂▃▅▇██████████████████████████████████████████████████████████ │                   │
│                                                                                                            │
│ 🤖 CODEX   66% left │                                                                  │ peak 34% · 0.8×   │
│    primary 3d 9h    │                                     ▁▁▂▂▃▃▃▄▄▅▅▆▆▆▇▇████████████ │ 0 resets          │
│                     │  ▁▁▂▃▃▄▄▅▅▆▆▇▇▇█████████████████████████████████████████████████ │                   │
│                                                                                                            │
│ 🚀 GROK    99% left │                                                                  │ peak  2% · idle   │
│    weekly  6d 6h    │                                                                  │ 1 reset           │
│                     │  ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁↻▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁ │                   │
│                                                                                                            │
│ 🦋 MUSE    85% left │                                                                  │ peak 15% · 0.4×   │
│    weekly  2d 11h   │                                                          ▁▁▂▂▃▃▄ │ 0 resets          │
│                     │  ▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▂▃▄▅▆▇████████████████ │                   │
│                     └─────────────┴──────────────┴──────────────┴──────────────┴───────┘                   │
│                     Dec 11        Dec 13         Dec 15         Dec 17             Now                     │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Enabled providers · Enter to drill down ──────────────────────────────────────────────────────────────────╮
│   Provider       Window           Left   Resets    Peak    Burned       Pace                  Health       │
│ ────────────────────────────────────────────────────────────────────────────────────────────────────────── │
│   🪐 AGY         gemini-weekly     76%   5d 20h     82%    106 pp 1.1×  0.6× · ~58% peak      ok · 99%     │
│ ▸ 🎭 CLAUDE      weekly            0%    1d 11h    100%    100 pp 1.0×  1.5× · hit 0% -2d11h  ok · 98%     │
│   🤖 CODEX       codex:primary     66%   3d 9h      34%     34 pp 0.3×  0.8× · ~78% peak      ok · 99%     │
│   🚀 GROK        included_weekly   99%   6d 6h       2%      2 pp 0.0×  idle                  ok · 97%     │
│   🦋 MUSE        weekly            85%   2d 11h     15%     15 pp 0.2×  0.4× · ~36% peak      ok · 99%     │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
Usage history since Dec 11, 2026 · this machine (athena) · Left = remaining now · Burned = in-cycle pp used
        v view   [ / ] cycle   t range   g lens   j/k select   Enter drill in   r refresh   ? help
```

Notice what happens visually in that single screen:
- Your eye scans vertically down the shared Dec 11–Now axis and **immediately sees Claude slam into 100% on Dec 15**, followed by **AGY's reset and steep ramp** and **Muse picking up** right after!
- `Grok` visibly hugs the bottom line at 1% — immediately informing a subscription-cancellation decision!
- Every row in the bottom table is selectable with `j`/`k` (`▸` cursor); pressing **`Enter`** drills straight into that provider!

### 6.3 Mockup 2 — Provider Drilldown (`Enter` on Claude / `sase stats usage -p claude`)

```text
Statistics  ▸  v ◒ Usage ▾   10/10                                                         updated 07:53:12
› Track subscription allowance trends, burn pace, and reset cycles across providers.
 t/T Range Last 7 days · Dec 11 – Dec 18   Backspace Provider 🎭 Claude   p/P Project All · not applied

╭─ 🎭 Claude · subscription · [hard-disabled until Dec 19 20:00] ─────────────────────── Last 7 days ────────╮
│ NOW      weekly 0% left (resets 1d 11h) · weekly:fable 89% left (resets 1d 11h)                            │
│ PACE     Active weekly cycle hit 100% in 4d 13h (22.0 pp/d · 1.54× budget) · exhausted 2d 11h early        │
│ HEALTH   Collector ok · 98.4% sampled over 7d (1,910 samples · 0 rate limits · longest gap 14m)            │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ 🎭 Claude · weekly (all models) · 0–100% used ────────────────────────────────────────────────────────────╮
│ █ % used · ┄ 90% critical · ┄ 75% warn · · ideal pace · ═ disabled · ↻ reset                               │
│ 100%┤                                             ════════════════════════════════════════════════════════ │
│     ┤                                           ▆█████████████████████████████████████████████████████████ │
│  90%┼┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄███████████████████████████████████████████████████████████ │
│  75%┼┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄▁▄▇█████████████████████████████████████████████████████████████ │
│  50%┤                           ▁▂▄▆██████████████████████████████████████████████████████████████████████ │
│     ┤                  ▁▂▃▄▆██████████████████████████████████████████████████████████████████████████████ │
│  25%┤        ▁▂▃▄▅▆▇██████████████████████████████████████████████████████████████████████████████████████ │
│   0%└─────────────────────────────────────────────────────────────────────────────────────────────────────┘│
│     Dec 12              Dec 14              Dec 16              Dec 18                                 Now │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Windows · j/k selects plotted window ─────────────────────────────────────────────────────────────────────╮
│   Window                  Scope        Left   Resets   Trend (7d)         Peak   Burned    Pace            │
│ ────────────────────────────────────────────────────────────────────────────────────────────────────────── │
│ ▸ weekly                  all models    0%    1d 11h   ▁▂▃▅▇███████████   100%   100 pp    1.54× · hit 0%  │
│   weekly:claude-fable-5   fable-5      89%    1d 11h   ▁▁▁▁▁▂▃▄▄▄▅▅▆▆▇█    11%    11 pp    0.17× · ~17% pk │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
╭─ Depletion by cycle (weekly) ───────────────────────╮╭─ Local activity on athena (correlation, not billing)╮
│ Cycle              Peak   Outcome          Avg Burn ││ Runs    64 runs (✓ 59 · × 5) · 9h 14m agent time    │
│ ─────────────────────────────────────────────────── ││ Tokens  41.2M in · 1.8M out · 89% cache read        │
│ Dec 12→19 (active) 100%   0% at 65% (-2d11h) 22.0/d ││ Limits  0 auto-disables · 1 manual disable (ace)    │
│ Dec 05→12          100%   0% at 88% (-20h)   16.2/d ││ Models  opus/xhigh 38 · sonnet/high 21 · fable 5    │
│ Nov 28→Dec 05       84%   16% unused          12.0/d ││ Projs   ■ sase 48 · ■ bob-cli 11 · ■ dev 5          │
│                                                     ││ Note: shared accounts used on other machines also   │
│                                                     ││ consume this quota.                                 │
╰─────────────────────────────────────────────────────╯╰─────────────────────────────────────────────────────╯
     v view   [ / ] cycle   t range   j/k window   Backspace all providers   r refresh   ? help
```

### 6.4 Responsive Breakpoints, Navigation & Keybindings
- **Responsive widths (matching `Projects` / `Runners` / `Perf`):**
  - **Wide (`>= 100` cols):** 4 KPI tiles side-by-side; full trend lanes with right peak/pace gutter; full summary table columns; drilldown Cycle Ledger + Local Activity side-by-side (`Columns`).
  - **Medium (`80–99` cols):** 2×2 KPI tiles or compact 4-tile row; drop `Burned` and `Health` columns from Overview table; stack Cycle Ledger above Local Activity (`_USAGE_STACK_BELOW_WIDTH = 108`).
  - **Narrow / ASCII (`< 80` cols or `not ctx.unicode`):** Compact 1-row-per-provider sparkline lanes (`_.:-=+*#`), minimal columns (`Provider`, `Left`, `Peak`, `Pace`).
- **Picker & Keymaps (`src/sase/stats/registry.py`, `statistics_view_picker_model.py`, `default_config.yml`):**
  - Register `"usage"` as the **10th view** in `STATISTICS_VIEW_SPECS` (preserving `STATISTICS_VIEW_DIGIT_MAP` `1`–`9` untouched!). Instant access via `v`/`0`/`'` + `u` + `Enter`, or `[` from Overview / `]` from Footprint.
  - Reuse existing `StatisticsPaneKeymaps` actions (`next_row`, `prev_row`, `open_row = enter`, `drill_up = backspace`, `cycle_group = g`, `cycle_range = t/T`, `custom_range = c`, `refresh = r`, `help = ?`).
  - **Important keymap catch:** `prev_row` in `default_config.yml:744` is `"up,ctrl+p"` because `k` is bound to Footprint's `keep_feature`. Because `keep_feature` is inactive outside `footprint` (`check_action` returns `False`), `Usage` should accept `k` for previous row as well (via view-scoped binding or fallback dispatch) so `j`/`k` works naturally without touching Footprint!
  - Update `StatisticsHelpModal` with a **Usage methodology** section explaining reset boundaries, gap honesty, nominal durations, and multi-machine run correlation (per `ace.md` Help Popup Maintenance).

---

## 7. CLI Contract (`sase stats usage`) & Shared Backend

Following `cli_rules.md` and mirroring `sase stats project` (`src/sase/main/parser_stats.py`, `src/sase/main/stats_handler_project.py`, `src/sase/stats/envelope.py`):

```text
usage: sase stats usage [-h] [-D] [-f {json,markdown,rich}] [-g {all,session,weekly}]
                        [-j] [-p PROVIDER] [-r RANGE] [-w WINDOW]
```

| Flag | Short | Behavior |
|---|---|---|
| `--format` | `-f` | `rich` (default; auto-adapts width, color, and Unicode via `RenderContext.from_console`), `markdown` (pipe-safe GFM with plain-text sparklines and cycle tables), or `json`. |
| `--group-by` | `-g` | Overview window lens: `weekly` (default), `session`, or `all`. Ignored or maps to window filter in single-provider drilldown. |
| `--help` | `-h` | Complete help with metric definitions and `jq` examples (matching `sase stats project -h`). |
| `--include-disabled` | `-D` | Include collection-disabled or historical providers with samples in range when `-p` is omitted. |
| `--json` | `-j` | Shorthand for `--format json`. |
| `--provider` | `-p` | Repeatable provider name (with `ValueKind.PROVIDER` shell completion). Omitted → all enabled providers overview; **1 provider → Provider Drilldown**; 2+ providers → filtered comparison overview. |
| `--range` | `-r` | Exact `parse_stats_range` grammar (`today`, `24h`, `7d`, `30d`, `90d`, `all`, `Nh/Nd/Nw`, `YYYY-MM`, `YYYY-MM-DD`, `START..END`; default `7d`). |
| `--window` | `-w` | Exact window key (e.g. `gemini-5h`, `weekly:claude-fable-5`) to focus in single-provider drilldown (error with valid window keys if unknown). |

### Versioned JSON Envelope (`schema: "sase.stats.usage"`, `schema_version: 1`)
Built through `sase.stats.envelope._build_stats_envelope`, keeping `data` verbatim from Rust's `ProviderUsageStatsResponseWire`:
- `query`: `{providers, include_disabled, range: {preset, start_ts, end_ts, label}, timezone, group_by, window}`
- `data.coverage`: `{history_started_ts, store_exists, raw_retention_days, resolution ("raw"|"1h"|"mixed"|"empty"), sample_count, diagnostics}`
- `data.providers[]`: `{provider, enabled_collection, active_disable, collector_health, plan, account_generation, headline_window_key, windows[], active_cycle_summary, correlated_activity (when drilled down)}`
- `data.providers[].windows[]`: `{key, label, period_kind, duration_seconds, nominal_duration, scope_kind, weekly_all, current: {used_percent, remaining_percent, resets_at, freshness, vendor_state}, stats: {peak_used_percent, min_used_percent, burned_pp, window_equivalents, reset_count, cap_hit_count, anomaly_count, coverage_ratio, pace_pp_per_day, pace_ratio, projected_exhaustion_ts}, series: [{start_ts, end_ts, used_min, used_max, used_last, sample_count, reset_count, exhausted, anomaly}], cycles: [...], events: [...]}`

Example `jq` queries (immediately scriptable by humans and agents):
```bash
# Check every enabled provider's current cycle burn pace and projected exhaustion
sase stats usage -j | jq '.data.providers[] | {provider, left: .windows[0].current.remaining_percent, pace_ratio: .windows[0].stats.pace_ratio}'

# Inspect Claude's weekly depletion cycles over the last 30 days
sase stats usage -p claude -r 30d -j | jq '.data.providers[0].windows[] | select(.key == "weekly") | .cycles'

# Export a Markdown report across all providers including cancelled/disabled ones
sase stats usage -D -r 90d -f markdown > usage-90d.md
```

---

## 8. Recommended Solution & Phased Implementation Plan

### Recommended Architecture Summary
Build **Usage Statistics** on **one Rust-owned history & analytics engine** plus **one shared Python rendering stack**, shipping in three tightly scoped phases so history collection starts accruing real data immediately:

1. **Phase 1 — Rust History Store & Query Engine (`sase-core`, ship & ratchet first!):**
   - Add `crates/sase_core/src/provider_usage/history/` with WAL SQLite store (`~/.sase/provider_usage_history.sqlite`), 4-table schema (`usage_samples`, `usage_rollup_1h`, `usage_cycles`, `usage_events`), fail-open recording inside `record_provider_usage_observation()`, deterministic reset/early-reset/jump/gap/pace math, and opportunistic + explicit compaction.
   - Expose `provider_usage_stats_query` and `provider_usage_history_compact` in `crates/sase_core_py/src/provider_usage/` with round-trip tests and wire schema version constant.
   - Ratchet `sase-core-revision.txt` and wire compaction into `sase_chop_state_retention` so every active SASE machine immediately starts accumulating rich usage history.

2. **Phase 2 — Shared Loader, Pure Renderers & `sase stats usage` CLI (`sase`):**
   - Create `src/sase/stats/usage/` (`models.py`, `query.py`, `loader.py`, `view.py`) mirroring `src/sase/stats/project/` — combining `provider_usage_stats_query` with live `eligible_usage_providers()`, `get_provider_disables()`, and (for single-provider drilldown) `query_run_stats` + telemetry token totals.
   - Create `src/sase/stats/render/usage_*.py` implementing the **Aligned Small-Multiples Band Chart** (native `FiraCode` vertical eighth-blocks `▁..█`), **High-Resolution Drilldown Hero Chart** (with warn/critical dashed lines, ideal budget-pace diagonal, reset ticks, disable rail), **Reset-Cycle Ledger**, **Local Activity Correlation panel**, and **Markdown renderer**.
   - Add `sase stats usage` to `src/sase/main/parser_stats.py`, `src/sase/main/stats_handler.py`, and `src/sase/main/stats_handler_usage.py`, plus `sase.stats.envelope.usage_stats_envelope` and CLI docs (`just fix`).

3. **Phase 3 — Admin Center `Statistics → Usage` TUI Integration & Visual Tests (`sase`):**
   - Add `"usage"` (`◒ Usage`) as the 10th entry in `STATISTICS_VIEW_SPECS` (`src/sase/stats/registry.py`), preserving `1`–`9` digit shortcuts.
   - Wire `StatisticsPane` (`statistics_pane.py`, `statistics_pane_usage.py`, `statistics_pane_actions*.py`, `statistics_pane_rendering.py`, `statistics_help_modal.py`, `loader.py`) so:
     - Overview supports `j`/`k`/`up`/`down` row selection, `Enter` to drill into a provider, `g` to cycle `Weekly` / `Session` / `All`, `t`/`T`/`c` for range, and `r` for offline reload.
     - Provider Drilldown supports `j`/`k`/`up`/`down` to switch the focused window in-memory (zero reload!) and `Backspace` to return to Overview.
     - `Project` scope chip shows `not applied` (like `Perf`).
   - Add deterministic fixture tests (extending `src/sase/testing/usage_synthetic.py`) and visual PNG goldens covering Overview (populated + cold-start + disabled provider) and Provider Drilldown (multi-window `agy` + exhausted `claude`).

4. **Phase 4 — Optional Follow-Up (Separate Task Beads, Not Blocking MVP):**
   - Record `provider_disabled` / `provider_enabled` events from `sase_core::provider_disable` into `usage_events` so manual and automatic disable rails appear historically on the drilldown chart.
   - Reuse `usage_events` (`spike_anomaly` / `reset_early`) to drive the separate notification task in `~/bob/sase_usage.md` (*"Start sending a sase notification when usage is unexpectedly increased"*).
