# Automatic Usage-Based Model Alias Management

> **Research Report (`gem`) · Bead `sase-262` (`Automatic Usage-based Model Alias Management`)**
> **Date:** 2026-12-27 · **Scope:** Design, critique, control architecture, and UX specification

---

## Executive Verdict

**Yes — this feature is a clear, high-leverage win, and SASE already has ~80% of the telemetry and routing plumbing required to build it reliably.** The strongest proof is Bryan's own live state on `athena` at the moment this task was filed:

- `~/.sase/llm_provider_disables.json` held a manual **soft disable** on `claude` (`2026-12-20` → `2027-01-19`) because Claude's weekly window (`84%` left, `6.1d` to reset) was burning `19–21%/day` against a `13.7%/day` sustainable pace (projected empty in `4.0d`, two days early).
- `~/.sase/llm_override.json` held **three manual overrides** pinning `@large`, `@medium`, and `@small` all to `codex/gpt-6.3-astra@xhigh` — because Codex (`95%` left, `6.1d` to reset) was burning only `6–8%/day` against a `15.7%/day` sustainable pace (`59%` projected to expire unused).
- Meanwhile `@xlarge` stayed on `claude/opus@xhigh` (because `||` ordered fallbacks ignore soft disables), preserving Claude's remaining allowance for the highest-stakes work.

That hand-maintained state proves two things at once:
1. Existing manual controls (`provider_priority`, `soft` disable, `llm_override.json`) cannot express Bryan's actual routing policy without constant human babysitting.
2. **A naive implementation of the brief would fail in subtle, frustrating ways** — specifically if it rewrites `sase.yml`, stuffs automated writes into `llm_override.json`, switches bang-bang on a lagging 24h burn rate, or scales models down vertically on `#1` before cascading horizontally to `#2`'s flagship.

### Recommended Approach in One Paragraph

Build a **dedicated, `sase-core`-owned Auto-Routing layer** (`crates/sase_core/src/auto_routing/`) that materializes an atomic state snapshot at `~/.sase/llm_auto_routing.json` whenever usage probes or passive stream updates land, and slots **strictly between manual overrides and static `models.yml` defaults** for the five built-in size aliases (`@xsmall`–`@xlarge`). Drive it with a **three-signal stabilized controller** (schedule-normalized remaining position + dual-horizon 6h/24h burn rate + independent 5h-session/monthly guardrails, stabilized by discrete pressure bands, hysteresis, and asymmetric dwell timers) feeding a **Flagship-First Cascading Allocator** that maximizes model intelligence under surplus while shedding load one size rung at a time down the user's tiered provider preference list — always preserving multi-provider `||` last-resort tails. Surface it calmly and unmistakably in **Launch Control (`,m`), the status-row launch-context chip, `%model:` completion, agent provenance, and `sase usage auto`** — while keeping it **completely out of top-bar `overrides:` alerts, header usage text, routine toasts, and main agent roster rows**.

---

## 1. Critique of the Plan & Justified Requirement Adjustments

The core intuition in `sase-262` is sound: SASE already collects per-window subscription usage (`~/.sase/llm_provider_usage.json`) and computes cumulative burn rates, sustainable daily rates, and reset-relative outlooks in `sase-core` (`crates/sase_core/src/provider_usage/history/burn.rs`). However, critiquing the plan against SASE's architecture and live usage dynamics surfaces **eight justified adjustments** to the raw requirements.

| # | Original Requirement / Assumption | Critique | Justified Adjustment |
|---|---|---|---|
| **1** | *"Programmatically control the size model alias configuration"* | Mutating `sase.yml` pollutes git/chezmoi diffs and thrashes `current_config_token()`. Writing into `llm_override.json` collides with human overrides, floods the top-bar `overrides:` alert pill permanently, and cannot express weighted pools or `||` fallback tails. | Introduce a **dedicated runtime auto-routing layer** (`~/.sase/llm_auto_routing.json`) sitting strictly *below* manual overrides and *above* static `builtin` / `models.yml` defaults. Never edit `sase.yml` or `llm_override.json`. |
| **2** | *"Based on an analysis of each provider's weekly usage window and trajected exhaustion"* | Relying solely on the 24h burn projection shown in `sase stats usage` creates a classic **lagging feedback loop**: 24h burn stays high for ~18h after throttling (starving Claude unnecessarily), reacts slowly to sudden 4h epic bursts, and is unavailable on cold start or a freshly woken laptop. Conversely, raw 1h burn suffers integer quantization noise (`codex` live 1h = `24.5%/d` with `coarse=true` from a single 1% tick). And 5h session limits can trigger hard lockouts even when weekly quota is abundant. | Combine **three independent signals**: (a) zero-lag **schedule position** ($R_{\text{eff}}$ vs. time remaining $\tau$), (b) **dual-horizon burn** (non-coarse 6h + 24h with asymmetric down/up rules), and (c) **independent short-window (5h session) & monthly guardrails** — never adding or averaging windows (`glossary:usage-window`). |
| **3** | *"Use up their quota at a consistent basis without exhausting it completely"* | The penalty function is sharply asymmetric: exhausting 1 day early causes hard lockouts and agent drains, while finishing a week with 5% unused costs almost nothing. Also `sustainable_percent_per_day` blows up near reset (`muse` live = `705%/d` with `3.5h` left). | Target an explicit **reserve floor** (`reserve_percent: 5.0` default, configurable) so sustainable pace is measured against usable quota $R - R_{\text{reserve}}$, and clamp remaining-time denominators at `6h` (`0.25d`) so near-reset math stays bounded. |
| **4** | *"Always be using the smartest model I can for every task as long as I have enough usage"* | Within one provider, smaller models (`sonnet`, `haiku`) draw from the **same** weekly all-models window as the flagship (`opus`). Dropping `@medium` from `claude/opus` to `claude/sonnet` when Claude is hot is strictly worse than shifting `@medium` to `#2 codex/gpt-6.3-astra@xhigh` (smarter *and* uses Codex's independent 95% bucket). | Use a **Flagship-First Horizontal Cascade**: exhaust flagship capacity down the provider preference tiers *before* dropping vertically to `workhorse` / `light` models during system-wide scarcity. |
| **5** | *"Use opus for 99% of the things I do"* (promoting across all 5 sizes) | Promoting `@xsmall` (trivial lookups, formatting, smoke tests) to `opus@xhigh` trades 3-second responses for 30–90-second reasoning latency on tasks specifically sized `xsmall` to be cheap and fast. | Default **`min_promoted_size: small`** (`@small`–`@xlarge` promote to flagship under surplus; `@xsmall` stays on fast `light` models), while allowing users who want 100% promotion to set `min_promoted_size: xsmall`. |
| **6** | Including `muse` in preference order | `src/sase/llm_provider/models.yml` puts `muse/muse-spark-1.3-contributor` (`severity: warn`, `"trains on your data"`) in static `@xsmall`/`@small`/`@medium`, whereas `muse.tiers.large` is `muse-wonder-1.0` and `muse.tiers.small` is `muse-spark-1.3` (non-training). Auto-routing must never silently send code to a training-data tier. | Default **`allow_advisory_models: false`**: auto-routing skips models carrying `severity: warn` advisories (`muse-*-contributor`) and uses `muse-wonder-1.0` / `muse-spark-1.3` unless the user explicitly overrides or opts in. |
| **7** | *"This behavior should be configurable (I want it enabled in my config)"* | Per `sase/memory/sase_flags.md`, permanent user choices must be normal config fields, never feature flags. | Add permanent config **`llm_provider.auto_routing.enabled`** (default `false` in `default_config.yml`; Bryan enables it in `chezmoi/home/dot_config/sase/sase.yml`). An implementation epic may use temporary `beta` scaffolding only while landing phases, removing it before closeout. |
| **8** | Governance with existing ADRs (`decisions:size-alias-effort-ladder`, `decisions:below-floor-strands-escalate`, `decisions:rust-core-required`) | `decisions:size-alias-effort-ladder` requires shipped static aliases to descend effort rungs and span multiple providers. Promoting `@small`/`@medium` to `opus@xhigh` intentionally breaks static rung differentiation while keeping multi-provider redundancy via `||` tails. | Keep `models.yml` untouched as the static baseline (honoring `decisions:size-alias-effort-ladder` when auto-routing is off); author a new ADR scoping `auto_routing` as an opt-in dynamic overlay; build all core policy in `sase-core` (`decisions:rust-core-required`). |

### Honest Assessment of Inherent Limitations

Even a well-engineered controller has real-world boundaries that we should acknowledge upfront rather than hand-wave:

1. **No vendor-supplied per-model cost weights.** Providers report only aggregate `% used` per window, not how many percentage points an `opus@xhigh` run costs relative to `sonnet@high` or interactive `tmux_agent` sessions outside SASE. Closed-loop pacing handles external usage *automatically* (heavy tmux Claude usage raises Claude's burn, causing SASE to shed lower sizes onto Codex), but it cannot predict the exact `%` drop of a shift before observing 2–6 hours of subsequent burn.
2. **Parallel launch bursts create delayed feedback.** Launching a 12-phase epic at once dispatches several agents before their usage appears in probes 5–20 minutes later. The `reserve_percent` cushion (5–10%) plus 5h-session guardrails absorb normal burst overshoot; an optional v2 enhancement can fold active `runner_capacity` per-provider in-flight counts into a mild speculative pressure term if real-world bursts ever overshoot.
3. **Collector health is imperfect.** In Bryan's live `sase usage list --json`, `claude` already showed `collector_health.state: "degraded"` (`consecutive_failures: 2, timeout`), staying fresh only because passive `stream_event` frames arrived from running Claude agents. Auto-routing must therefore treat `stream_event` freshness as first-class and degrade gracefully (never flapping or hard-blocking launches) if a probe pipeline stalls.

---

## 2. System Architecture & Precedence Integration

### 2.1 Resolution Precedence: Where Auto-Routing Sits

Auto-routing must never fight explicit user intent or break SASE's safety invariants. It inserts cleanly as step 4 of `resolve_model_alias_with_effort()` (`src/sase/llm_provider/model_alias_resolution_resolve.py`) and `model_alias_selector_details()` (`src/sase/llm_provider/model_alias_resolution_selector.py`):

```mermaid
---
title: "Where does auto-routing sit in SASE alias resolution?"
accTitle: "SASE model alias resolution precedence with proposed auto-routing layer"
accDescr: "Staircase decision tree showing resolution order from explicit models and launch kwargs through manual overrides and proposed auto-routing to static defaults and availability filtering."
config:
  layout: dagre
  flowchart:
    rankSpacing: 18
    nodeSpacing: 14
    wrappingWidth: 220
---
flowchart TD
  REQ["`**Launch request**<br/>%model or default_model`"]
  Q1{{"`**Explicit model?**`"}}
  Q2{{"`**Launch kwarg?**`"}}
  Q3{{"`**Manual override?**`"}}
  Q4{{"`**Auto size alias?**`"}}
  CONCRETE["`**Direct target**<br/>Fail-closed if disabled`"]
  LAUNCH["`**Launch-scoped map**<br/>Inherits across lineage`"]
  MANUAL["`**Manual override**<br/>Paused if hard-disabled`"]
  AUTO["`**Auto-routed selector**<br/>llm_auto_routing.json`"]
  STATIC["`**Static config / models.yml**<br/>Fail-open baseline`"]
  FILTER["`**Availability filter**<br/>Hard disables & CLI`"]

  REQ ==> Q1
  Q1 -->|Yes| CONCRETE
  Q1 -->|No| Q2
  Q2 -->|Yes| LAUNCH
  Q2 -->|No| Q3
  Q3 -->|Yes| MANUAL
  Q3 -->|No| Q4
  Q4 -.->|"Yes (proposed)"| AUTO
  Q4 -->|No / stale| STATIC
  AUTO -.-> FILTER
  STATIC --> FILTER

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3

  class REQ,FILTER focus
  class Q1,Q2,Q3,Q4 decision
  class CONCRETE,LAUNCH,MANUAL,AUTO,STATIC outcome
  class Q4 proposed
  class AUTO proposed
```

*Caption: Auto-routing sits strictly between manual human overrides and static `models.yml` defaults for the five built-in size aliases, while explicit models, launch-scoped kwargs, manual overrides, and hard provider disables always remain authoritative.*

### 2.2 Clean Coexistence with Existing Routing Controls

SASE already ships four distinct routing mechanisms (`provider_disable.rs`, `provider_priority.rs`, `temporary_override.py`, `launch_alias_overrides.py`). Keeping their roles orthogonal avoids surprising interactions:

| Mechanism | Owner / File | Precedence vs. Auto-Routing | Interaction Contract |
|---|---|---|---|
| **Explicit `%model:provider/model`** | Prompt directive | Strictly above | Never touched or annotated by auto-routing. |
| **Launch-scoped `%model(medium=...)`** | `SASE_MODEL_ALIAS_OVERRIDES` | Strictly above | Wins for that launch lineage; unaffected by auto-routing. |
| **Temporary alias override** | `~/.sase/llm_override.json` | Strictly above (per alias) | Pinning `@medium` overrides *only* `@medium`; the other four size aliases stay auto-managed. |
| **Hard provider disable** (manual or `usage_limit`) | `~/.sase/llm_provider_disables.json` (`mode: hard`) | Availability invariant (always enforced) | Auto-routing treats hard-disabled providers as `Unavailable`; even between recomputes, the existing availability filter skips them via each auto-selector's `||` tail. |
| **Manual soft provider disable** | `~/.sase/llm_provider_disables.json` (`mode: soft`) | Human constraint on auto-routing | Caps the provider at `Constrained` (`@xlarge` fallback only; never receives lower-size pool load). |
| **Manual provider priority** | `~/.sase/llm_provider_priority.json` | Human temporary preference boost | Temporarily elevates that provider to Tier 0 (above configured `provider_preference`) while active, still respecting hard disables and safety floors. |
| **Custom aliases** (`@xxlarge`, `@blogger`) | `llm_provider.model_aliases.custom` | Untouched directly | Direct targets stay static; a custom alias delegating to `@large` inherits auto-routing naturally through normal alias resolution. |
| **Scalar launch settings** (`default_model`, `epic_lander_model`, `big_epic_lander_model`) | `llm_provider.*` | Inherit through `@large` / `@xlarge` | Automatically benefit whenever they point at a size alias; a manual `setting:default_model` override still wins outright. |

### 2.3 Rust Core Boundary & Event-Driven Materialization (`sase-core` vs. Python)

Under `decisions:rust-core-required` and `rust_core_backend_boundary.md`, every deterministic piece — config normalization, pressure-band classification, hysteresis/dwell state transitions, size-alias selector synthesis, atomic persistence, and structured rationale generation — belongs in **`sase-core`** (`crates/sase_core/src/auto_routing/`), exposed via `crates/sase_core_py/src/provider_policy/` (alongside existing `provider_disable`, `provider_priority`, and `provider_usage` bindings). CLI, TUI, mobile gateway, macro LSP, and agent launch runners all observe the exact same routing state.

```mermaid
---
title: "How do usage signals drive auto-routing across layers?"
accTitle: "Closed-loop auto-routing architecture across sase-core and Python frontends"
accDescr: "Layered architecture showing usage refresh writing to sase-core, which classifies provider pressure bands and synthesizes size-alias selectors into llm_auto_routing.json for authoritative launch resolution and lock-free TUI peeks."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 20
    wrappingWidth: 280
---
flowchart TD
  PROBE["`**Usage refresh & stream hooks**<br/>60s routine + passive events`"]

  subgraph CORE["sase-core (Rust domain engine)"]
    direction TB
    USAGE["`**Usage store & history**<br/>Weekly windows, burn & 5h limits`"]
    BAND["`**Pressure band classifier**<br/>Pace + burn + 5h guardrail + dwell`"]
    ALLOC["`**Size-alias allocator**<br/>Flagship cascade + pools + tails`"]
    STATE["`**llm_auto_routing.json**<br/>Atomic state, selectors & reasons`"]
    USAGE -->|"independent windows"| BAND
    BAND -.->|"5 bands per provider"| ALLOC
    ALLOC -.->|"atomic write"| STATE
  end

  subgraph FRONT["SASE Python, TUI, CLI & Gateway"]
    direction LR
    RESOLVE["`**Alias resolver**<br/>Authoritative launch read`"]
    PEEK["`**Lock-free peek**<br/>TUI & completions`"]
  end

  PROBE -->|"records observation"| USAGE
  STATE -.->|"reads selectors"| RESOLVE
  STATE -.->|"mtime cache"| PEEK

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3

  class USAGE,PROBE muted
  class BAND,ALLOC,STATE focus
  class BAND proposed
  class ALLOC proposed
  class STATE proposed
  class RESOLVE,PEEK outcome
  style CORE fill:none,stroke:#3B78C2
  style FRONT fill:none,stroke:#2E7D4F
```

*Caption: Usage probes and stream events trigger `sase-core` to evaluate weekly pace, dual-horizon burn, and independent short-window guardrails with hysteresis into `~/.sase/llm_auto_routing.json`; launches resolve from that snapshot and TUI keystroke paths peek it lock-free.*

Why materialized state beats both pure-pull and pure-daemon approaches:
- **Zero TUI perf regression (`tui_perf.md` Rule 8):** Keystroke completion (`%m:`, `=`) and TUI rendering call lock-free, mtime-cached `peek_auto_routing_state()` — identical to `provider_priority_peek.py` and `provider_disable_peek.py`. No SQLite opens or locks ever touch the UI thread or message pump.
- **Always fresh without a mandatory daemon:** Recompute runs inline right after:
  1. `sase_job_usage_refresh` (the existing 60-second `usage` AXE routine) finishes a batch,
  2. TUI's fallback usage refresh or `sase usage refresh` commits observations,
  3. Passive stream updates (e.g. Claude `stream_event`) write a new observation (throttled to at most once per 60s),
  4. Manual `sase usage auto recompute` or config-edit reload.
  5. **Launch-time staleness backstop:** If `resolve_model_alias()` sees no snapshot, a mismatched `config_hash`, or `now - computed_at > 300s`, it runs one bounded recompute (fail-open to static defaults on any error or lock timeout — a launch must *never* fail because auto-routing couldn't compute).
- **Escalation & capability-rung harmony (`decisions:below-floor-strands-escalate`):** Because `src/sase/agent/hijack/config.py`'s `build_alias_candidates()` reads through `model_alias_selector_details()`, wiring auto-routing there ensures two things automatically: (a) a `@medium` task auto-promoted to `claude/opus@xhigh` or `codex/gpt-6.3-astra@xhigh` is recognized via concrete dominance in `capability_rung/rank.rs` as already running at `@xlarge` (preventing wasteful redundant escalation), and (b) when top providers are exhausted, `@xlarge` escalation targets the best actually available flagship rather than slamming into an exhausted provider.

---

## 3. Configuration & Per-Provider Model Ladder

### 3.1 Minimal User Config (Bryan's `chezmoi` `sase.yml`)

The common case should need zero threshold tuning — just opt-in and provider preference order (where a bare string is a single-provider tier and a list denotes equal-priority peers):

```yaml
llm_provider:
  auto_routing:
    enabled: true
    provider_preference:
      - claude
      - codex
      - agy
      - [grok, muse]
```

### 3.2 Full Schema & Thoughtful Defaults (`default_config.yml`)

```yaml
llm_provider:
  auto_routing:
    # Permanent user preference (config field, not a feature flag).
    enabled: false
    # "active" routes live traffic; "shadow" computes and logs decisions to
    # llm_auto_routing.json / history without changing alias resolution (ideal
    # for verifying behavior against real usage before switching to active).
    mode: active                  # active | shadow
    # Ordered preference tiers from most-preferred to least-preferred.
    # Required when enabled: true. Each item is a provider id or a list of
    # equal-priority provider ids.
    provider_preference: []
    # Which built-in size aliases auto-routing manages.
    manage_sizes: [xsmall, small, medium, large, xlarge]
    # Lowest size eligible for flagship promotion under surplus.
    # Default "small" keeps @xsmall fast; set "xsmall" to promote all five.
    min_promoted_size: small      # xsmall | small | medium | large
    # Weekly quota floor (%) never knowingly spent by routine routing.
    reserve_percent: 5.0
    # Never auto-select models with severity: "warn" advisories (e.g.
    # muse-*-contributor "trains on your data") unless opted in.
    allow_advisory_models: false
    # Hysteresis and dwell stabilization bounds.
    recover_dwell_minutes: 30
    step_down_dwell_minutes: 5
    max_stale_minutes: 240
    # Optional per-provider model ladder overrides. Omitted providers use the
    # curated ladder from src/sase/llm_provider/models.yml.
    providers: {}
    # providers:
    #   agy:
    #     xlarge: gemini-4-carbon-high
    #     flagship: gemini-4-neon-xhigh
    #     workhorse: gemini-4-hydrogen-xhigh
    #     light: gemini-4-hydrogen-medium
```

### 3.3 Single-Edit-Point Model Ladders in `models.yml`

To keep `src/sase/llm_provider/models.yml` as the single edit point for model maintenance, add a four-rung `routing_ladder` block per provider (all checked by manifest validation + `sase doctor`):

| Provider | `xlarge` | `flagship` (`@large` & promoted sizes) | `workhorse` (conservation mid-tier) | `light` (`@xsmall` & deep conservation) | Advisory Notes |
|---|---|---|---|---|---|
| `claude` | `opus@xhigh` | `opus@xhigh` | `sonnet@xhigh` | `claude-haiku-5-5@xhigh` | Clean (no advisories) |
| `codex` | `gpt-6.3-astra@xhigh` | `gpt-6.3-astra@xhigh` | `gpt-6-luna@xhigh` | `gpt-6-luna@medium` | Clean |
| `agy` | `gemini-4-carbon-high` | `gemini-4-neon-xhigh` | `gemini-4-hydrogen-xhigh` | `gemini-4-hydrogen-medium` | `neon`/`carbon` carry `info` (Pro/Ultra); users on free plans override `flagship`/`xlarge` to `gemini-4-hydrogen-xhigh` |
| `grok` | `grok-4.7@xhigh` | `grok-4.7@xhigh` | `grok-4.6@xhigh` | `grok-4.6@high` | Clean |
| `muse` | `muse-wonder-1.0@xhigh` | `muse-wonder-1.0@xhigh` | `muse-spark-1.3@xhigh` | `muse-spark-1.3@medium` | Deliberately avoids `*-contributor` (`warn`: trains on your data) |

When new models ship (e.g., a future Opus or Astra release), one edit in `models.yml` updates every auto-routed user automatically — zero `chezmoi` churn.

---

## 4. Control Algorithm: Pressure Bands, Hysteresis & Flagship-First Allocation

### 4.1 Stage 1 — Per-Provider Three-Signal Evaluation

For each provider $p$ in `provider_preference`, `sase-core` evaluates its live usage snapshot (`llm_provider_usage.json`) and 7-day burn history (`provider_usage_history.sqlite`, already computed by `provider_usage::history::burn`):

1. **Availability Gate (hard invariants):**
   - Unregistered, non-user-facing, CLI missing, or active **hard disable** → `Unavailable`.
   - Active manual **soft disable** → cap effective band at `>= Constrained`.
   - Active manual **provider priority** → temporarily place $p$ in synthetic Tier 0 ahead of `provider_preference`.

2. **Weekly Anchor Window (`weekly_all == true` via `classify.rs`):**
   - Let $R$ = `remaining_percent`, $R_{\text{eff}} = \max(0, R - R_{\text{reserve}})$, $D$ = `duration_seconds` (nominal `7d` when `null`, e.g. Claude/Muse), $T_{\text{rem}} = \max(0, \text{resets\_at} - \text{now})$.
   - **Zero-lag position metrics** (work even with zero SQLite history):
     - Normalized week remaining: $\tau = \text{clamp}(T_{\text{rem}} / D, 0, 1)$.
     - Schedule surplus: $\Delta = R - 100 \cdot \tau$ (positive = ahead of schedule; negative = over-spent).
     - Usable sustainable daily rate (with `6h = 0.25d` floor preventing near-reset singularities like Muse's `705%/d`):
       $$S_{\text{eff}} = \frac{R_{\text{eff}}}{\max(T_{\text{rem}} / 86400,\ 0.25)}$$
     - End-of-window burnoff trigger: `burnoff = (T_rem <= 24h) and (R_eff >= 15%)`.
   - **Dual-horizon velocity metrics** (from `UsageStatsBurnWire.rates`, **ignoring `coarse == true` rates** where burned `< 2%`):
     - **Defensive (throttle-down) ratio:**
       $$\rho_{\text{down}} = \frac{\max(B_{24\text{h}},\ B_{6\text{h, non-coarse}})}{S_{\text{eff}}}$$
       Catches both sustained over-burn (24h) and fast epic bursts (6h) within ~1–2 hours without reacting to 1h integer quantization noise.
     - **Recovery (step-up) ratio:**
       $$\rho_{\text{up}} = \frac{B_{6\text{h, non-coarse or idle}} \text{ (else } B_{24\text{h}}\text{)}}{S_{\text{eff}}}$$
       Lets a throttled provider recover in ~2–6 hours once cooling is observed, instead of remaining starved for 18–24 hours waiting for yesterday's burn to age out of the 24h trailing window.

3. **Five Discrete Pressure Bands (Schmitt-Trigger Hysteresis):**

| Band | Intuitive Meaning | Enter / Step-Down Rule | Recover / Step-Up Rule (Requires Dwell ≥ 30m, Instant on Reset) |
|---|---|---|---|
| **`Abundant`** | Deep surplus — promote flagship across sizes | $\Delta \ge +5\text{pp}$ (or `burnoff`) **and** $\rho_{\text{up}} \le 0.65$ (or idle) | Drops to `Healthy` when $\rho_{\text{down}} > 0.80$ or $\Delta < +2\text{pp}$ |
| **`Healthy`** | Comfortably on pace — full preferred service | $R_{\text{eff}} > 15\%$ **and** $\rho_{\text{down}} \le 0.95$ **and** $\Delta \ge -5\text{pp}$ | Drops to `Warm` when $\rho_{\text{down}} > 1.05$ or $\Delta < -8\text{pp}$ |
| **`Warm`** | Gently over-pacing — start blending `@large` with next tier, shed `@medium`/`@small` | $\rho_{\text{down}} \in (0.95, 1.30]$ **or** $\Delta \in [-15\text{pp}, -5\text{pp})$ | Recovers to `Healthy` when $\rho_{\text{up}} \le 0.85$ and $\Delta \ge -3\text{pp}$ |
| **`Constrained`** | Projected to empty early — protect `@xlarge` only, shed `@large`–`@xsmall` | $\rho_{\text{down}} > 1.30$ **or** $\Delta < -15\text{pp}$ **or** ($R \le 20\%$ and $T_{\text{rem}} > 24\text{h}$) | Recovers to `Warm` when $\rho_{\text{up}} \le 1.00$ and $R > 22\%$ (dwell ≥ 45m) |
| **`Critical`** | At reserve floor — last-resort `||` tail only | $R \le R_{\text{reserve}}$ **or** ($R \le 10\%$ and $T_{\text{rem}} > 48\text{h}$) **or** `Rejected` / `0%` | Instant on reset; else $R > R_{\text{reserve}} + 3\%$ and $\rho_{\text{up}} \le 0.85$ |

4. **Independent Short-Window (5h Session) & Monthly Guardrail Overlay:**
   - Never summed or averaged with weekly `%` (`glossary:usage-window`).
   - For each applicable `Session` window (`claude:session`, `agy:gemini-5h`, `muse:session`, `codex:secondary`):
     - $R_{\text{5h}} \le 5\%$ or `Rejected` → clamp effective band to **`Critical`** (0s dwell, instant!).
     - $R_{\text{5h}} \le 20\%$ (reset `> 30m` away) → clamp to at least **`Constrained`** (sheds lower sizes immediately so 5h doesn't hit a hard cliff!).
     - $R_{\text{5h}} \le 35\%$ with session outlook `RunsOut` (`> 45m` before 5h reset) → clamp to at least **`Warm`**.
   - For each applicable `Monthly` window (e.g. `grok:included_monthly`), compute its own band independently and take `max(weekly_band, monthly_band)`.

5. **Cursor-Stability Protection (`llm_lb.json`):**
   - `ModelAliasSelector.fingerprint` (`src/sase/llm_provider/load_balancing.py`) hashes `(weights, members)`, resetting `cursor = 0` on every change.
   - Using only **five discrete bands**, **small quantized weight steps** (`100%`, `2:1`, `1:1`, `1:2`, `0%`), **±0.15 hysteresis deadbands**, and **asymmetric dwell timers** (`0s` emergency, `5m` step-down, `30–45m` recovery) ensures selectors remain rock-steady for hours at a time — eliminating both oscillation and cursor-reset bias toward member 0.

### 4.2 Stage 2 — Flagship-First Cascading Allocation Across `@xlarge`…`@xsmall`

Think of the five size aliases as **graduated load valves**, shedding traffic from bottom (`@small`) up to top (`@xlarge`) so preferred providers cool smoothly without sudden cliffs:

| Size Alias | Primary Selection Rule | Model Level Selected | Fallback Tail (`\|\|`) |
|---|---|---|---|
| **`@xlarge`** | Highest-preference tier with band $\le$ `Constrained` (ordered `\|\|`, never random across unequal tiers; `\|` only within an equal-priority tier). | `xlarge` (`opus@xhigh`, `gpt-6.3-astra@xhigh`, `gemini-4-carbon-high`, `grok-4.7@xhigh`, `muse-wonder-1.0@xhigh`) | All remaining usable providers in preference order (`Critical` last). |
| **`@large`** | Highest-preference tier $T_a$ at `Abundant` or `Healthy` takes primary. If $T_a$ is `Warm` and a lower tier $T_b$ is `Abundant`/`Healthy`, **blend smoothly**: `(T_a \| 2 T_b)` (or `1:1` when mildly warm). If every tier is `Constrained`/`Critical`, pool all `Constrained` flagships (at `@high` effort if supported) to spread load. | `flagship` | Remaining usable tiers in preference order (`Constrained` / `Critical` last). |
| **`@medium`** | Highest-preference tier at `Abundant` or `Healthy` takes primary (`Warm` tiers already shed `@medium`!). If all tiers are `Warm`/`Constrained`, enter **vertical conservation**: use healthiest tier(s) at `workhorse`. | `flagship` while any tier is `Abundant`/`Healthy`; `workhorse` under global scarcity | Remaining usable tiers in preference order. |
| **`@small`** | **First pressure-relief valve:** highest-preference tier at **`Abundant`** takes primary at `flagship`. If no tier is `Abundant`, highest-preference `Healthy` tier takes primary at `workhorse`; under global scarcity, pool `workhorse` / `light` across non-critical tiers. | `flagship` when `Abundant`; `workhorse` when `Healthy`; `light` under deep scarcity | Remaining usable tiers in preference order. |
| **`@xsmall`** | Highest-preference tier at `Abundant` or `Healthy`. Uses `light` by default (`min_promoted_size: small`) to preserve low latency; promotes to `flagship` if `min_promoted_size: xsmall`. | `light` (default) or `flagship` (opt-in) | Remaining usable tiers in preference order. |

**Equal-priority tie handling (e.g., `[grok, muse]`):**
When a multi-provider tier is selected as primary:
- If both members are in the same band → equal `|` pool (`grok/grok-4.7@xhigh | muse/muse-wonder-1.0@xhigh`).
- If one is `Abundant` and its peer is `Healthy` → tilt `2:1` toward the roomier peer.
- If one is `Warm`/`Constrained`/`Critical` and its peer is `Abundant`/`Healthy` → the healthier peer carries the tier alone while the tighter peer drops to the `||` fallback tail.

### 4.3 Five Concrete Scenario Walkthroughs

| Scenario | Provider Bands | Synthesized Size Aliases (`@xlarge` down to `@xsmall`) | Why It Matches Intent |
|---|---|---|---|
| **1. Bryan's Live State** (`2026-12-27`, `image-1.png`) | `claude`: `Constrained` (`84%`, `19%/d` vs `13.7%/d`, empty `4d`)<br/>`codex`: `Abundant` (`95%`, `6%/d` vs `15.7%/d`)<br/>`agy`/`grok`/`muse`: `Abundant` | `@xlarge`: `claude/opus@xhigh \|\| codex/gpt-6.3-astra@xhigh \|\| agy/gemini-4-carbon-high`<br/>`@large`: `codex/gpt-6.3-astra@xhigh \|\| agy/gemini-4-neon-xhigh \|\| claude/opus@xhigh`<br/>`@medium`: `codex/gpt-6.3-astra@xhigh \|\| agy/gemini-4-neon-xhigh`<br/>`@small`: `codex/gpt-6.3-astra@xhigh \|\| agy/gemini-4-neon-xhigh`<br/>`@xsmall`: `codex/gpt-6-luna@medium \|\| agy/gemini-4-hydrogen-medium` | Reproduces Bryan's exact manual setup (`opus` on `@xlarge`, `astra@xhigh` on `@large`–`@small`), with automatic failover and zero manual overrides. |
| **2. Quiet Week / Friday Burnoff** | `claude`: `Abundant` (`40%` left, `24h` to reset → `35%/d` safe)<br/>Others: `Abundant` | `@xlarge`–`@small`: `claude/opus@xhigh \|\| codex/gpt-6.3-astra@xhigh \|\| agy/gemini-4-neon-xhigh`<br/>`@xsmall`: `claude/claude-haiku-5-5@xhigh \|\| codex/gpt-6-luna@medium` *(or `opus@xhigh` if `min_promoted_size: xsmall`)* | Delivers Goal 2 ("Opus for 99% of things") and spends expiring surplus before reset. |
| **3. Heavy Mid-Week Sprint** | `claude`: `Warm` (`1.15×` safe)<br/>`codex`: `Healthy` (`0.8×` safe)<br/>`agy`: `Abundant` (`0.2×` safe) | `@xlarge`: `claude/opus@xhigh \|\| codex/gpt-6.3-astra@xhigh \|\| agy/gemini-4-carbon-high`<br/>`@large`: `(claude/opus@xhigh \| 2 codex/gpt-6.3-astra@xhigh) \|\| agy/gemini-4-neon-xhigh`<br/>`@medium`: `codex/gpt-6.3-astra@xhigh \|\| agy/gemini-4-neon-xhigh`<br/>`@small`: `agy/gemini-4-neon-xhigh \|\| (grok/grok-4.7@xhigh \| muse/muse-wonder-1.0@xhigh)`<br/>`@xsmall`: `agy/gemini-4-hydrogen-medium \|\| codex/gpt-6-luna@medium` | Smoothly eases Claude back to safe pace via `1:2` blend on `@large`, while `@small` opens the relief valve to `#3 agy` before Codex heats up. |
| **4. Peak Crunch (Tier-4 Tie)** | `claude`: `Critical` (`4%`, `2d` left)<br/>`codex`/`agy`: `Constrained`<br/>`grok`/`muse`: `Abundant` | `@xlarge`: `codex/gpt-6.3-astra@xhigh \|\| agy/gemini-4-carbon-high \|\| grok/grok-4.7@xhigh`<br/>`@large`–`@small`: `(grok/grok-4.7@xhigh \| muse/muse-wonder-1.0@xhigh) \|\| codex/gpt-6.3-astra@xhigh`<br/>`@xsmall`: `(grok/grok-4.6@high \| muse/muse-spark-1.3@medium) \|\| agy/gemini-4-hydrogen-medium` | Protects Claude's final 4% from hard lockout; splits load evenly across equal-priority `[grok, muse]` without touching `muse-*-contributor`. |
| **5. 5-Hour Session Surge on Claude** | `claude` weekly: `Abundant` (`85%`), **but `session` 5h hits `14%`** → effective band clamped to `Constrained` | `@xlarge`: `claude/opus@xhigh \|\| codex/gpt-6.3-astra@xhigh`<br/>`@large`–`@small`: `codex/gpt-6.3-astra@xhigh \|\| agy/gemini-4-neon-xhigh` | Prevents an avoidable 5h hard lockout; immediately returns Claude to `Abundant` the instant the 5h window resets. |

### 4.4 Failure Modes, Cold Start & Multi-Machine (`athena`, `apollo`, `kellys_mbp`)

| Edge Case | Deterministic Behavior |
|---|---|
| **Cold start (no SQLite history yet, live snapshot present)** | Position signal ($\Delta = R - 100\tau$) and `reserve_percent` still classify providers cleanly (`Healthy`/`Abundant`/`Constrained`/`Critical`); velocity activates automatically once `>= 30m` of samples exist. |
| **Freshly woken laptop (`kellys_mbp`) with stale history gap** | First 60s probe refreshes live `R` and `resets_at` (account-wide truth from vendor API). Because position signal is zero-lag, laptop routing converges with `athena`/`apollo` immediately after its first probe! |
| **Reset just passed (`reset_passed == true`, awaiting probe)** | Hold previous band for up to `10m` (`PendingReset`) while the 60s `usage_refresh` routine collects the post-reset reading; never mistake a stale pre-reset `0%` for an exhausted fresh week. |
| **Provider probe stale (`> max_stale_minutes`) or no collector (`qwen`/`opencode`)** | Classify as `Unknown` (never fabricate surplus or panic). Do not promote an `Unknown` provider over healthy observed providers; if *every* provider in `provider_preference` is `Unknown`, fail open to static `models.yml` / `builtin` aliases and surface a single deduplicated warning notification. |
| **Corrupt or missing `llm_auto_routing.json`** | Self-heal on next recompute; fail open immediately to static `models.yml` / `builtin` aliases with zero launch disruption. |

---

## 5. UX Design: Obvious in the Right Places, Invisible in the Wrong Ones

### Guiding Principle

> **Steady-state auto-routing is calm competence, not an alarm.** Make it effortless to see *what* auto-routing chose and *why* wherever a user inspects or chooses models, while keeping ambient alert chrome (`overrides:`, top header, toasts, roster rows) quiet and uncluttered.

### 5.1 Surface-by-Surface Decision Matrix

| Surface | Verdict | Exact Presentation & Rationale |
|---|---|---|
| **Launch Control (`,m` / Config › Launch)** | **✅ Primary Cockpit** | Compact auto-routing status strip under title + teal `auto` state chips (`auto · shifted`, `auto · promoted`, `auto · blended 1:2`, `auto · protected`, `auto · conserved`) on `@xsmall`–`@xlarge` + two-line selector & plain-English reason strip + dedicated **`A` Auto-Routing** inspector/pause modal. |
| **Status-Row Launch Context (`LaunchContextBar`)** | **✅ Calm Ambient Signal** | When `default_model` resolves via an auto-managed alias, replace `model:` micro-label with calm teal `auto:` (`auto: astra@xhigh · project: +sase`; compact `✦ astra@xhigh · +sase`) using the provider's normal palette (never gold/violet override alarm colors). Hover tooltip shows full rationale. Zero extra rows! |
| **Prompt Composer (`%model:` / `=` menu) & Model Picker** | **✅ Decision-Point Signal** | Show teal `auto` provenance tag + brief shift/promotion hint on built-in size alias rows (`@large  CODEX(gpt-6.3-astra) @ xhigh  auto · claude tight`) so users know the live target before submitting. |
| **Agent Detail Header & Alias History (`H`)** | **✅ Post-Hoc Provenance** | Freeze `alias_routing_source: "auto"` + one-line `auto_routing_reason` into `agent_meta.json` at launch time. Render `Model: CODEX(gpt-6.3-astra) @ xhigh ← @medium (auto)` in Agent Detail and explain the launch-time reason in Alias History's detail strip. |
| **CLI (`sase usage auto`) & `sase stats usage` & `sase doctor`** | **✅ Inspection & Trust** | `sase usage auto` (status, `explain <alias>`, `history`, `pause <dur>`, `resume`, `recompute`, `--dry-run`, `--json`); subtle `#1 · tight` tier/band tag in `sase stats usage`; `sase doctor -C config.auto_routing` validates preference tiers, missing collectors, advisories, and shadowing manual overrides. |
| **Top-Bar `overrides:` Group (`AliasOverridesIndicator`)** | **❌ WRONG PLACE** *(except when paused)* | `overrides:` is reserved for active human interventions and hard disables. Putting steady-state `auto` pills there causes permanent alert fatigue. **Exception:** if the user explicitly *pauses* auto-routing (`P` / `sase usage auto pause 2h`), show `auto paused 1h42m` because pausing *is* a temporary manual override. |
| **Top-Bar Usage Indicator (`UsageHeader` / `ProviderUsageIndicator`)** | **❌ WRONG PLACE** *(tooltip only)* | Header width is tightly budgeted (`usage_header.py`) so the centered title never clips or jumps. Adding `#1` or `[auto]` text causes premature `+N` overflow. Put the provider's preference tier and pressure band in the **hover tooltip** instead (zero cells spent). |
| **Toasts, Notification Inbox & Telegram** | **❌ WRONG PLACE** *(for routine shifts)* | Routine shifts happen multiple times per day; notifying on them would be noise. Log transitions silently to `~/.sase/llm_auto_routing_history.jsonl`. Notify (deduplicated once per incident) **only** on safety degradation: all configured providers `Critical`/`Exhausted`, or auto-routing fell back to static defaults because all usage data went stale/unavailable. |
| **Main Agents Tab Roster Rows** | **❌ WRONG PLACE** | Nearly every agent launches through a size alias; tagging every row `(auto)` adds noise with zero discriminating value. The concrete model badge is already on the row; `(auto)` belongs in the Detail Header. |
| **Explicit `%model` Directives & Custom Aliases** | **❌ WRONG PLACE** | Never touch or annotate concrete `%model:opus` or standalone custom aliases. |
| **Config Files (`sase.yml` / `chezmoi`)** | **❌ WRONG PLACE** | Never mutate tracked user config files from the auto-routing loop. |

### 5.2 Visual Mockups of the Key Surfaces

#### A. Launch Control (`,m` / Config › Launch)

Uses SASE's existing `#00D7AF` (Config teal) for `auto` state tags — visually distinct from dim `#9E9E9E` (`implicit`/`configured`), violet `#AF87FF` (`override`), gold `#FFD75F` (`soft`/paused), and red `#FF5F5F` (`hard-disabled`):

```text
╭─ Launch Control ─────────────────────────────────────────────────────────────╮
│ auto-routing: active · 1.CLAUDE tight · 2.CODEX abundant · 3.AGY abundant    │
│                                                                              │
│ Launch settings                                                              │
│   default model       @large → CODEX(gpt-6.3-astra) @ xhigh   auto · shifted │
│   epic lander         @large → CODEX(gpt-6.3-astra) @ xhigh   auto · shifted │
│   big epic lander     @xlarge → CLAUDE(opus) @ xhigh          auto · protect │
│   ...                                                                        │
│                                                                              │
│ Built-in size aliases (5 aliases · auto-managed)                             │
│   xsmall              CODEX(gpt-6-luna) @ medium              auto · light   │
│   small               CODEX(gpt-6.3-astra) @ xhigh            auto · promoted│
│ ▸ medium              CODEX(gpt-6.3-astra) @ xhigh            auto · promoted│
│   large               CODEX(gpt-6.3-astra) @ xhigh            auto · shifted │
│   xlarge              CLAUDE(opus) @ xhigh                    auto · protect │
│──────────────────────────────────────────────────────────────────────────────│
│ auto: → ✓ codex/gpt-6.3-astra@xhigh · fallback: ✓ agy/gemini-4-neon-xhigh   │
│ why: claude 19%/d vs 13.7%/d safe (empty 4d) → #2 codex 95% left (surplus)   │
│──────────────────────────────────────────────────────────────────────────────│
│ o=Override  x=Clear  e=Edit  r=Reset  A=Auto-routing  p=Providers  u=Usage   │
╰──────────────────────────────────────────────────────────────────────────────╯
```

Notice what happens if Bryan presses `o` on `@medium` to pin `grok/grok-4.7` for `1h`:
- `@medium` immediately switches to violet `override · 59m left` (human wins!), with line 2 of the description strip reading `Manual override active; auto-routing would select CODEX(gpt-6.3-astra) @ xhigh.`
- The other four built-in size aliases remain teal `auto`.

#### B. Launch Control → Auto-Routing Modal (`A`, parallel to `p`=Providers and `u`=Usage)

```text
╭─ Auto-Routing · active · updated 42s ago ────────────────────────────────────╮
│ Provider Preference & Pacing                                                 │
│   #1  CLAUDE   [████████░░] 84% left · 6.1d  19%/d vs 13.7%/d  CONSTRAINED  │
│                ↳ carrying @xlarge only (empty in 4d at 24h rate; 5h ok)     │
│   #2  CODEX    [█████████░] 95% left · 6.1d   6%/d vs 15.7%/d  ABUNDANT     │
│                ↳ carrying @large, @medium, @small (promoted), @xsmall       │
│   #3  AGY      [█████████░] 96% left · 3.7d   1%/d vs 26.1%/d  ABUNDANT     │
│                ↳ standby fallback (gemini-5h 99% ok)                        │
│   #4  GROK     [█████████░] 97% left · 3.9d   idle 20h         ABUNDANT     │
│   #4  MUSE     [████████░░] 85% left · 3.5h   2%/d vs 320%/d   ABUNDANT     │
│                                                                              │
│ Recent Transitions (last 24h)                                                │
│   15:18  CLAUDE Warm → Constrained   @large shifted claude|codex → codex     │
│   11:40  CLAUDE Healthy → Warm       @medium/@small → codex; @large 1:2      │
│   08:05  CODEX Healthy → Abundant    @small promoted luna → gpt-6.3-astra    │
│──────────────────────────────────────────────────────────────────────────────│
│ P=Pause  r=Recompute  e=Edit config  j/k=Navigate  esc=Back                  │
╰──────────────────────────────────────────────────────────────────────────────╯
```

#### C. Status-Row Launch-Context Cluster (`LaunchContextBar`)

- Normal static default: `model: opus@high · project: +sase`
- Manual temporary override (unchanged): `override astra@xhigh 2h · project: +sase` (gold alarm pill)
- Auto-routed default (full): `auto: astra@xhigh · project: +sase` (calm teal `auto:` micro-label + provider palette)
- Auto-routed default (compact): `✦ astra@xhigh · +sase`

---

## 6. Alternative Approaches Considered

| Approach | How It Works | Pros | Cons / Why Rejected or Chosen |
|---|---|---|---|
| **A. Scripted `sase.yml` Rewriter** | Periodic AXE job edits `llm_provider.model_aliases.builtin` in `sase.yml` / chezmoi. | Zero changes to alias resolver. | Pollutes git/chezmoi diffs; breaks cross-machine configs; thrashes `current_config_token()`; destroys user static fallback; cannot separate manual overrides. **Rejected.** |
| **B. Auto-Writer into `llm_override.json` + Soft Disables** | Periodic AXE job writes `source: "auto_routing"` entries into existing `llm_override.json` and soft disables into `llm_provider_disables.json`. | Minimal new storage files; reuses existing override plumbing. | Collides with human overrides; pollutes top-bar `overrides:` pill permanently; `llm_override.json` is single-target only (cannot express equal-priority `grok \| muse` pools, `1:2` smooth blends, or `\|\|` failover tails!). **Rejected.** |
| **C. Dynamic Pool Weighting Only** | Keep static `models.yml` pool members per size; only adjust numeric weights (`1..99`) and soft-disable hot providers. | Simple mental model; preserves `decisions:size-alias-effort-ladder` literally. | **Fails Goal 2 completely:** even with 95% surplus on Claude or Codex, `@medium` stays stuck on `sonnet`/`luna` and `@small` never promotes to `opus@xhigh` or `gpt-6.3-astra@xhigh`. Also cannot route `@large` to `grok`/`muse` during top-3 crunch because they aren't in static `@large`. **Rejected.** |
| **D. Dedicated `sase-core` Auto-Routing Layer + Flagship-First Cascading Allocator** *(Recommended)* | Rust-core evaluator writes `~/.sase/llm_auto_routing.json` with synthesized selectors + reasons; slots cleanly between manual overrides and static defaults. | Satisfies **both** Goal 1 and Goal 2; preserves manual overrides, hard disables, multi-provider `\|\|` tails, and TUI p95 latency; works offline/cold-start; supports `shadow` mode and `--dry-run` simulation. | Adds one new `sase-core` domain (`auto_routing`) and coordinated `sase-core` + `sase` commits (standard pattern per `decisions:rust-core-required`). **Recommended.** |

---

## 7. Recommended Solution & Safe Phased Rollout

To deliver maximum reliability and user trust without risky big-bang cutover, ship in **four clean phases** (with a built-in **Shadow / Dry-Run** validation step):

1. **Phase 1 — `sase-core` Auto-Routing Domain & Manifest Ladders (`sase-core` + `models.yml`)**
   - Add `routing_ladder` metadata to `src/sase/llm_provider/models.yml` (enforcing no `severity: warn` advisory models in defaults).
   - Implement `crates/sase_core/src/auto_routing/` (config validation, 3-signal pressure-band classifier with hysteresis/dwell + independent 5h/monthly guardrails, flagship-first cascading allocator with `||` fallback tails, atomic `~/.sase/llm_auto_routing.json` store, bounded JSONL transition log, lock-free peek) and expose PyO3 bindings in `crates/sase_core_py/src/provider_policy/`.
   - Ship exhaustive deterministic Rust fixture tests covering all 5 scenarios above, coarse-rate immunity, near-reset singularities, 5h spikes, equal-priority ties, and cold-start position-only mode.

2. **Phase 2 — Resolver Wiring, Refresh Hooks & `sase usage auto` CLI (`sase`)**
   - Add `src/sase/llm_provider/auto_routing.py` and `auto_routing_peek.py`.
   - Wire into `model_alias_resolution_resolve.py`, `model_alias_resolution_selector.py`, `alias_view.py`, and `agent_meta.json` provenance recording (`alias_routing_source`, `auto_routing_reason`).
   - Hook recompute into `sase_chop_usage_refresh.py`, `usage/_refresh_execution.py`, and throttled passive stream writes.
   - Ship `sase usage auto` (`status`, `explain`, `history`, `pause`, `resume`, `recompute`, `--dry-run`, `--json`) and `sase doctor -C config.auto_routing`.
   - **Validation milestone:** Enable `mode: shadow` on `athena` for 2–3 days and inspect `sase usage auto history` against real usage charts before flipping to `mode: active`.

3. **Phase 3 — TUI UX Polish (`Launch Control`, `LaunchContextBar`, Completions, Detail Header, `sase stats usage`)**
   - Launch Control (`,m`): status banner, teal `auto` state tags, two-line rationale strip, and `A` **Auto-Routing** modal (provider pace ladder, transition history, `P` pause via `DurationPickerModal`, `r` recompute).
   - Status-row `LaunchContextBar`: calm `auto:` / `✦` chip + hover rationale.
   - Prompt composer `%model:` / `=` menu and Model Picker: teal `auto` provenance annotation.
   - Agent Detail Header & Alias History (`H`): frozen `← @medium (auto)` + reason strip.
   - `ProviderUsageIndicator` tooltip enrichment (zero header width change) + `auto paused` pill in `AliasOverridesIndicator` only when manually paused.
   - Deduplicated degradation-only notifications (all-critical or all-stale fallback).

4. **Phase 4 — Documentation, Decision Record & Chezmoi Activation**
   - Author an immutable decision record (`decisions:usage-auto-routing`) documenting the boundary with `decisions:size-alias-effort-ladder` and `decisions:below-floor-strands-escalate`.
   - Update `docs/reference/providers/{models,routing,usage}.md` and `docs/reference/tui/launch-control.md`.
   - Add Bryan's 8-line `llm_provider.auto_routing` block to `chezmoi/home/dot_config/sase/sase.yml` and clear his now-unnecessary manual overrides and Claude soft disable.

---

## 8. Open Decisions for Confirmation Before Planning

Before converting this design into an implementation epic, four crisp defaults are worth confirming with Bryan:

1. **`@xsmall` promotion default (`min_promoted_size: small` vs. `xsmall`):** Keep `@xsmall` fast on `light` models (`haiku` / `luna@medium` / `hydrogen-medium`) by default, or promote `@xsmall` all the way to `opus@xhigh` under surplus too?
2. **Reserve floor (`reserve_percent`):** Confirm `5%` default (protecting against burst overshoot while utilizing ~95% of each weekly quota) vs. `10%` (more conservative) or `0%` (aggressive).
3. **Muse model choice in Tier 4 (`[grok, muse]`):** Confirm using non-training `muse/muse-wonder-1.0` & `muse/muse-spark-1.3` by default (`allow_advisory_models: false`), or opting into `muse-spark-1.3-contributor` for lower burn on public repos?
4. **AGY flagship slot (`gemini-4-neon-xhigh` vs. `gemini-4-carbon-high`):** Confirm `gemini-4-carbon-high` for `@xlarge` and `gemini-4-neon-xhigh` for `@large`/promoted sizes (matching `models.yml` and `escalation.top_models`), or `gemini-4-neon-xhigh` for both?
