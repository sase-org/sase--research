# Migrating SASE Model Aliases from Grok to Gemini (`^gem-over-grok`)

> **Research query:** Is the `^gem-over-grok` plan in `~/bob/sase.md` a good idea, and what’s the best way to implement it? Would you take a different approach or change any requirements? Explain any changes you’d make and recommend a solution.

![Two-wave plan for Gemini routing and shorter SASE model aliases](gem_over_grok_alias_migration_infographic.png)

## Bottom line

**Verdict: Build — in two decoupled waves.** The strategic direction of `^gem-over-grok` is strongly backed by [empirical research-swarm scoring](#empirical-research-swarm-impact), your completed Google AI Ultra 20x upgrade (`^upgrade-gemini-ai`), and the fact that SASE's shipped Antigravity defaults (`gemini-3.8-flash-*`) are already broken on non-Enterprise accounts. Shipping the work in **[two sequential waves](#ship-in-two-decoupled-waves-instead-of-one-combined-cutover)** captures the Gemini quota and quality benefits immediately with zero wire-breaking risk, then executes the cross-repo `@xsmall`–`@xlarge` → `@xs`–`@xl` cutover cleanly before `^require-size-model-aliases`:

1. **[Wave 1](#wave-1) (ship immediately, non-breaking):** Catalog `gemini-4-carbon-{high,medium,low}` and fix broken `gemini-3.8-flash-*` defaults in `sase` (`models.yml`, `_agent_list_helpers.py`, `model_policy.py`, `escalation.py`); swap Grok out of the five shipped size aliases in favor of **Gemini 4 Neon** (top two tiers) and **Gemini 4 Hydrogen** (bottom three tiers), with `(opus | neon-xhigh) || astra` at the top alias; add `@xxl` and drop Grok from `@image` in `sase-research-artifacts`; and update `chezmoi`'s `rsa` snippet to drop `grok=true` and opt into `lead_model=@xxl`.
2. **[Wave 2](#wave-2) (ship after one weekly quota/quality check, breaking cutover):** Rename the five built-in size aliases from `@xsmall`–`@xlarge` to `@xs`–`@xl` in strict release order — `sase-core` (`0.46.8 → 0.47.0`) → `sase` (`0.19.0 → 0.20.0`) → `sase-research-artifacts` (`0.3.1 → 0.4.0`, bumping its `sase>=0.20.0` floor) → `chezmoi` — paired with a TUI snippet-expansion guard for `%m:@s` / `%m:@xs` and expanded `sase doctor` checks so unmigrated escalation floors never silently fail open.

Implementing the [four Bob bullets](#critique-of-the-plan-and-justified-adjustments) literally would hit **six concrete traps** verified in the live codebase and `agy 1.5.32` CLI:

- **Carbon has no `-xhigh` variant** (live `agy models` exposes only `-high`, `-medium`, `-low`), and `AgyProvider` rejects `@effort` suffixes with `LLMInvocationError`.
- **A Carbon consolidator launched via `@xxl` gets downgraded to `@xl` on escalation** unless `"agy/gemini-4-carbon-high"` is added to `escalation.top_models`.
- **Putting Neon in all four top aliases violates `decisions:size-alias-effort-ladder`** (starving Neon down to `low`), doubles routine quota spend, and breaks Free/Plus Antigravity users on `@m`/`@s` — whereas **Gemini 4 Hydrogen is all-plans** and matches Sonnet 5.5 capability at half the cost.
- **Dropping Codex completely from `@xl` breaks Codex-only installs and same-provider Codex escalation**; keeping `|| codex/gpt-6.3-astra@xhigh` as a [last-resort tail](#keep-codex-astra-as-a-last-resort-tail) costs zero effort rungs and preserves strict 50/50 Opus↔Neon rotation when both are available.
- **Typing `%m:@s<Tab>` or `%m:@xs<Tab>` in the TUI composer triggers Bryan's `chezmoi` snippets (`s` → `#{project}`, `xs` → `macro skill`)** because `_try_expand_snippet()` does not exclude `@`-prefixed model tokens.
- **Unmigrated `escalation.floors.*` / `escalation.ladder` entries silently `FailOpen`** after a rename (`decision.rs:161–166`), and `sase doctor` currently checks only `llm_provider.model_aliases`.

## Live baseline and empirical evidence

_Consolidated research report · lead researcher · 2026-12-17 · Target task: `~/bob/sase.md#^gem-over-grok`_

All baseline findings were verified directly against `sase` (`0.19.0`, `sase-core-revision.txt` `4d19cad6a719`, `pyproject.toml` `sase-core-rs==0.44.2`), `sase-core` (`Cargo.toml` `0.46.8`), `sase-research-artifacts` (`0.3.1`, `sase>=0.18.0`), `chezmoi`, live `agy 1.5.32` and `sase doctor` on athena (2026-12-17), governing decision records, and prior research reports (`research:202612/research_swarm_model_impact.md`, `research:202612/google_ai_ultra_upgrade_and_gemini_lineup/google_ai_ultra_upgrade_and_gemini_lineup.md`).

### Empirical research-swarm impact

From `research:202612/research_swarm_model_impact.md` (212 research swarms, 30 judge-scored):

| Model | Credit share (95% CI) | Kept / overruled per report | Factual errors / report | Decisive | MVP | Median runtime |
| --- | --- | --- | --- | --- | --- | --- |
| Claude Opus (`cld`) | 1.36× (1.31–1.40) | 14.8 / 1.8 | 0.53 | 80% | 23 / 30 | 17.1 min |
| Gemini 4 Neon (`gem`) | 1.34× (1.26–1.41) | 14.5 / 1.6 | 0.12 | 53% | 6 / 17 | 13.8 min |
| Codex (`cdx`) | 1.00× (0.95–1.06) | 10.9 / 1.8 | 0.07 | 33% | 1 / 30 | 11.3 min |
| Grok 4.6 (`grk`) | 0.94× (0.90–0.97) | 9.6 / 2.8 | 0.60 | 20% | 0 / 30 | 13.9 min |
| Gemini 3.8 Flash | 0.91× (0.86–0.95) | 5.5 / 6.6 | 3.15 | 0% | 0 / 13 | 9.8 min |
| Muse Spark (`mus`) | 0.68× (0.65–0.72) | 6.7 / 3.1 | 0.67 | 3% | 0 / 30 | 5.5 min |

Two takeaways govern `^gem-over-grok`: Gemini 4 Neon matches Claude Opus as co-leader while making fewer factual errors, whereas Grok 4.6 is the weakest active seat (`0/30` MVP, 23% overruled) and Gemini 3.8 Flash is actively net-negative (`3.15` errors/report — never keep Flash as a fallback). Meanwhile, Carbon has **0 of 149** judged swarms as a lead consolidator, so treating Fable↔Carbon rotation as an observed experiment on `rsa` before promoting it to a public default is strongly warranted.

### Current routes and hidden leaks

- **SASE (`src/sase/llm_provider/models.yml:353–376`):** `@xsmall` runs broken `agy/gemini-3.8-flash-high`; `@small` and `@medium` rotate through `grok/grok-4.6`; `@large` rotates through `grok/grok-4.7`; `@xlarge` uses ordered fallback `claude/opus@xhigh || codex/gpt-6.3-astra@xhigh || grok/grok-4.7@xhigh`.
- **`sase-research-artifacts`:** `research_swarm.md:42–53` **already** sets `grok: false` and `gemini: false` by default (`lead_model`, `linker_model`, `plan_model` default to `@xlarge`). However, `default_config.yml:5` still puts `grok/grok-4.6@xhigh` inside `@image`, `research_swarm.md:64` still defaults optional `grok_model` to older `grok-4.6@xhigh`, and `research_swarm.md:79–80` still advises dead, net-negative `gemini-3.8-flash-high` for non-Pro accounts.
- **`chezmoi` (`home/dot_config/sase/sase.yml`):** `rsa` (line 208) forces `grok=true`, pins `lead_model=claude-fable-5`, and redundantly pins `codex_model=codex/gpt-6.3-astra` (already the macro default with `@xhigh`). `repr` (line 202) and `work` (line 255) hardcode `%m:@xlarge`. Custom aliases `astra_or_grok` and `opus_or_grok` (lines 281–288) still fall back to Grok, macros `m_agy`/`m_agy_pro`/`m_agy_pro_flash`/`m_swarm` (lines 334–348) point at dead `gemini-3.7/3.6-flash-high`, and `ace.snippets` defines `s: "#{project}"` (line 209) and `xs: "macro skill"` (line 261).

### Live Antigravity state versus SASE's bundled catalog

Post-Ultra upgrade (`agy 1.5.32` on athena, 2026-12-17), Gemini quota stands at **99% weekly remaining** (resets 2026-12-24 08:32 EST) and **98% five-hour remaining**, while the separate Claude/GPT-via-`agy` bucket sits at **100%**. Live `sase doctor` showed `claude` currently hard-disabled on athena, confirming why multi-provider fallback matters even on your own primary host.

| Family | Live `agy models` slugs | Bundled `models.yml` status | Verified plan eligibility & pricing |
| --- | --- | --- | --- |
| Gemini 4 Neon | `gemini-4-neon-{xhigh,high,medium,low}` | Catalogued; `info` advisory (Pro/Ultra) | Paid Pro, Ultra, Team, PAYG, Enterprise (not Free/Plus); `$3/$15` per 1M; AA Index `62` (`xhigh`), `60` (`high`) |
| Gemini 4 Carbon | `gemini-4-carbon-{high,medium,low}` (**no `xhigh`**) | **Missing** from `models.yml` and `short_model_name()` | Paid Pro, Ultra, Team, PAYG, Enterprise; `$4/$20` per 1M; AA Index `60` (`high`), leads long-horizon Agents' Last Exam (`77.4%` vs `75.8%`); est. 3–4× Neon quota burn |
| Gemini 4 Hydrogen | `gemini-4-hydrogen-{xhigh,high,medium,low}` | Catalogued, but carries **stale** paid-Pro advisory | **All plans** (Free, Plus, Pro trials, Pro, Ultra, Enterprise); `$1.50/$7.50` per 1M; AA Index `54` (`xhigh`, beside Sonnet 5.5 Max `55`) |
| Gemini 3.8 Flash | **Rejected** (Enterprise-only) | Still `agy.tiers.{large,small}` and shipped `@xsmall` | Enterprise-only; breaks personal accounts today |
| Gemini 4 Argon | **Rejected** (Enterprise-only) | Catalogued with stale Pro/Ultra advisory | Enterprise-only |
| Orchestrator | `gemini-pro-orchestrator-{neon,argon}`, `gemini-pro-orchestrator` | Missing (explicit pass-through only) | Paid Pro, Ultra, Enterprise |
| Claude 5.5 on `agy` | `claude-{opus,sonnet}-5-5-{low,medium,high}` | Missing (`models.yml` still lists `claude-*-4-6`) | Separate 3P quota bucket (100% untouched today) |

Four Antigravity runtime traits constrain this design:

- **Effort is baked into the slug:** Although `agy 1.5.32 --help` now advertises `--effort`, SASE's `AgyInvocationMixin.invocation_option_args()` (`src/sase/llm_provider/_agy_invocation.py:206–215`) still passes `supported={}` so any explicit `@effort` or `%e:<level>` raises `LLMInvocationError`, while config-default effort (`llm_provider.default_effort: xhigh` in `chezmoi`) is best-effort (`explicit=False` in `src/sase/llm_provider/config.py:94–122`) and quietly skipped. Explicit `%e:high` or `%m:@xl@medium` therefore succeeds on Claude turns and crashes on `agy` turns of a mixed pool.
- **One shared Gemini quota pool:** Neon, Carbon, and Hydrogen all draw from the same five-hour and weekly Gemini windows (`provider_usage/agy.rs` automatically scopes every `gemini-*` ID into that family). A recognized quota error hard-disables `agy` machine-wide (`_agy_provider.py`), after which pools route cleanly to remaining providers.
- **CLI-presence availability checks cannot detect plan gating:** `_registry_availability.py` checks provider registration and executable presence on `PATH` (and `research_swarm.md` checks `provider_enabled("hard")`), not whether the signed-in account has paid Pro/Ultra or Fable access. Because SASE does not fail over after an invocation error, putting restricted models in public defaults breaks Free/Plus or non-Fable users.
- **120 KiB print-mode argv ceiling:** `agy --print` caps prompt argv bytes at 122,880 (`continuation_budget.providers.agy.transport_limit_bytes` already degrades `#fork:` to `"brief"`), and per `decisions:readable-agents-md`, `agy` stays on native `AGENTS.md` discovery.

[The Gemini error diagram](#figure-gemini-errors) separates the failed launch from the machine-wide effect of a recognized quota error on later pool selections.

<div id="figure-gemini-errors">

```mermaid
---
title: "What happens after a Gemini launch fails?"
accTitle: "Current invocation errors and later provider selection"
accDescr: "Either invocation error ends the current attempt without failover. A recognized quota error also disables Antigravity across the machine for later selections."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 22
    wrappingWidth: 250
---
flowchart TD
  CHECK["`**Antigravity installed**<br/>Plan access unchecked`"]
  SHARED["`**Shared Gemini quota**<br/>Neon, Hydrogen and Carbon`"]
  PLAN["`**Access error**<br/>Restricted Gemini model`"]
  LIMIT["`**Quota error**<br/>Gemini limit reached`"]
  FAIL["`**Either error**<br/>No provider switch<br/>for this launch`"]
  OFF["`**Antigravity disabled**<br/>Across the machine`"]
  LATER["`**Later launches**<br/>Pools use other providers`"]
  CHECK -->|"if plan denies access"| PLAN
  SHARED -->|"on a recognized error"| LIMIT
  PLAN --> FAIL
  LIMIT --> FAIL
  LIMIT -->|"also"| OFF
  OFF -->|"affects"| LATER
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class CHECK,SHARED focus
  class PLAN,LIMIT,FAIL,OFF risk
  class LATER outcome
```

_A plan or quota error ends the launch, and a recognized quota error sends later launches to other providers._

</div>

## Critique of the plan and justified adjustments

Overall, `^gem-over-grok` is a **good idea** with one structural tension: it bundles **personal/Ultra-tier model routing** (dropping Grok, adding paid Neon/Carbon/Fable pools) together with a **public four-repo breaking contract change** (renaming `@xsmall`–`@xlarge` to `@xs`–`@xl`). Keeping those two concerns in separate waves — and protecting public defaults from account-gated models until `^require-size-model-aliases` lets `sase init` tailor `builtin.*` to each user's subscriptions — resolves that tension cleanly.

### Ship in two decoupled waves instead of one combined cutover

- **Original plan:** Treat all four bullets as one combined migration.
- **Adjustment:** Ship **Wave 1** (catalog + Gemini-over-Grok pools + `@xxl` + `rsa`) immediately on the existing `@xsmall`–`@xlarge` keys, verify quota burn and Carbon consolidation quality over one weekly cycle, and ship **Wave 2** (the breaking `@xs`–`@xl` rename) immediately after — still before `^require-size-model-aliases`.
- **Why:** Wave 1 touches zero Rust code, requires zero breaking wheel release, regenerates zero ACE PNG goldens, and starts consuming your $200 Ultra 20x quota on day one with a 10-line rollback path. Wave 2 touches `sase-core`, 28 `src/` files, 205 `tests/` files, 29 `docs/` files, generated skills, memory templates, ACE visual goldens, and `sase-research-artifacts`'s published CI smoke pin (`sase==0.18.0` in `.github/workflows/publish.yml:171`). Separating them keeps risk low without blocking `^require-size-model-aliases`.

```mermaid
---
title: "In what order must the four repositories ship?"
accTitle: "Two-wave cross-repo release sequence"
accDescr: "Wave 1 ships Gemini routing and @xxl across sase, sase-research-artifacts, and chezmoi without breaking changes. Wave 2 ships the @xs through @xl rename in release order across sase-core, sase, sase-research-artifacts, and chezmoi."
config:
  layout: dagre
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 220
---
flowchart LR
  subgraph W1["Wave 1: Routing & @xxl"]
    direction TB
    S1["`**sase**<br/>Catalog Carbon, fix Flash,<br/>swap Grok to Gemini`"]
    P1["`**sase-research-artifacts**<br/>Add @xxl, drop Grok<br/>from @image`"]
    C1["`**chezmoi**<br/>rsa: lead @xxl, grok off`"]
    S1 -->|"catalog & top_models"| P1
    P1 -->|"install plugin"| C1
  end
  subgraph W2["Wave 2: @xs–@xl rename"]
    direction TB
    R2["`**sase-core 0.47.0**<br/>Decouple @xs–@xl<br/>from PhaseSizeWire`"]
    S2["`**sase 0.20.0**<br/>Aliases, doctor,<br/>snippet guard`"]
    P2["`**sase-research-artifacts 0.4.0**<br/>sase>=0.20.0, defaults @xl`"]
    C2["`**chezmoi**<br/>repr & work to @xl`"]
    R2 -->|"wheel & ratchet"| S2
    S2 -->|"publish 0.20.0"| P2
    P2 -->|"install plugin"| C2
  end
  W1 -.->|"after weekly<br/>quota check"| W2
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class S1,P1,C1 focus
  class R2,S2,P2 outcome
  class C2 muted
  style W1 fill:none,stroke:#3B78C2
  style W2 fill:none,stroke:#2E7D4F
```

_Ship Wave 1 immediately across `sase`, `sase-research-artifacts`, and `chezmoi` without touching `sase-core`, then execute the Wave 2 `@xs`–`@xl` cutover in strict release order so every downstream dependency floor holds._

### Neon for the top 2 tiers and Hydrogen for the bottom 3 tiers

- **Original plan:** "Gemini Neon should be used instead of grok in the default size model aliases!"
- **Adjustment:** Put **Gemini 4 Neon** on `@xl`/`@l` (`neon-xhigh`, `neon-high`) and **Gemini 4 Hydrogen** on `@m`/`@s`/`@xs` (`hydrogen-xhigh`, `hydrogen-high`, `hydrogen-medium`), replacing dead `gemini-3.8-flash-high` in `@xs` and moving [`providers.agy.tiers`](#target-configurations) from `gemini-3.8-flash-{high,low}` to `gemini-4-hydrogen-{high,low}` while removing Hydrogen's stale paid-Pro advisory.
- **Why:**
  1. `decisions:size-alias-effort-ladder` explicitly states: *"A size alias should buy capability through the model, not by starving a good model of reasoning budget."* Claude steps `opus` (`@xl`/`@l`) → `sonnet` (`@m`/`@s`) → `haiku-5-5` (`@xs`); Codex steps `gpt-6.3-astra` (`@xl`/`@l`) → `gpt-6-luna` (`@m`/`@s`/`@xs`). Neon→Hydrogen matches that exact stratification instead of starving Neon down to `low`.
  2. Hydrogen is **all-plans** (Free, Plus, Pro trials, Pro, Ultra, Enterprise), so `@m`, `@s`, `@xs`, and `agy.tiers` all work out of the box without plan-gating advisories (keeping `test_agy_tier_mapping_never_routes_to_an_advisory_model` green).
  3. Hydrogen costs **half** Neon's API price (`$1.50/$7.50` vs `$3/$15`) while `hydrogen-xhigh` scores `54` on the Artificial Analysis Intelligence Index — right beside its `@m` pool peer Claude Sonnet 5.5 Max (`55`). That protects the shared Gemini weekly quota for `@l`/`@xl` and research swarms.

| Alias (Wave 1 → Wave 2) | Option A (Recommended): Neon top-2, Hydrogen bottom-3 | Option B (Literal): Neon top-4, Hydrogen XS |
| --- | --- | --- |
| `@xlarge` → `@xl` | `agy/gemini-4-neon-xhigh` | `agy/gemini-4-neon-xhigh` |
| `@large` → `@l` | `agy/gemini-4-neon-high` | `agy/gemini-4-neon-high` |
| `@medium` → `@m` | `agy/gemini-4-hydrogen-xhigh` | `agy/gemini-4-neon-medium` |
| `@small` → `@s` | `agy/gemini-4-hydrogen-high` | `agy/gemini-4-neon-low` |
| `@xsmall` → `@xs` | `agy/gemini-4-hydrogen-medium` | `agy/gemini-4-hydrogen-xhigh` |
| Matches Claude/Codex tiering | Yes (flagship × 2, mid/fast × 3) | No (starves Neon to `low`) |
| Works on Free/Plus `agy` | `@m`, `@s`, `@xs` | `@xs` only |
| Quota efficiency | High (half-price Hydrogen on routine work) | Lower (draws Neon on `@m`/`@s`) |

### Keep Codex Astra as a last-resort tail

- **Original plan:** "The `@xl` model alias should start using a pool that round-robins between Opus and Neon!"
- **Adjustment:** Define `@xlarge` / `@xl` as **`(claude/opus@xhigh | agy/gemini-4-neon-xhigh) || codex/gpt-6.3-astra@xhigh`**.
- **Why:** All three independent researchers converged on this exact selector. When Opus and Neon are both available, it round-robins strictly 50/50 between them and never selects Codex. Keeping `|| codex/gpt-6.3-astra@xhigh` protects Codex-only installs and dual-disable states, keeps same-provider Codex escalation intact (`capability_rung/decision.rs:204–212`), prevents an `@l` Codex `gpt-6.3-astra@xhigh` run from spuriously cross-provider-escalating (`decision.rs:248–253`), and consumes **no** Codex effort rung per `decisions:size-alias-effort-ladder`.

[The top alias diagram](#figure-top-alias) traces Astra’s proposed move from second choice in today’s fallback order to last resort behind the Opus–Neon rotation.

<div id="figure-top-alias">

```mermaid
---
title: "When does the top alias choose Codex Astra?"
accTitle: "Top-tier selection before and after the proposed change"
accDescr: "Today the fallback order is Opus, Astra, then Grok. With the proposed pool, Opus and Neon split turns when both are available and Astra covers dual disablement."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 16
    wrappingWidth: 240
---
flowchart TB
  subgraph NEXT["Proposed · @xlarge, then @xl"]
    direction TB
    P["`**Opus and Neon**<br/>Round-robin pool`"]
    E["`**Equal rotation**<br/>50% each`"]
    F["`**Codex Astra**<br/>Last resort`"]
    P -.->|"both available"| E
    P -.->|"both disabled"| F
  end
  subgraph NOW["Today · @xlarge"]
    direction TB
    A["`**Claude Opus**<br/>First choice`"]
    B["`**Codex Astra**<br/>Second choice`"]
    C["`**Grok 4.7**<br/>Last resort`"]
    A -->|"Opus unavailable"| B
    B -->|"Astra unavailable"| C
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class A,B,C focus
  class P,E,F outcome
  class P,E,F proposed
  style NOW fill:none,stroke:#3B78C2
  style NEXT fill:none,stroke:#2E7D4F
```

_Opus and Neon would split turns equally when both are available, with Astra covering the case where both are disabled._

</div>

### Fix `@xxl`'s slug, concrete tail, escalation rank, and opt-in rollout

- **Original plan:** "`sase-research-artifacts` should define a new `@xxl` model alias that uses a pool with Fable and Gemini Carbon (use for final/consolidator agent)! The Grok agent should still be available, but should be disabled by default (update my `rsa` sase snippet)."
- **Adjustments:**
  1. **Exact selector in `sase-research-artifacts/default_config.yml` (custom alias, `researchers` bucket — never a 6th built-in size):**
     `"(claude/claude-fable-5@xhigh | agy/gemini-4-carbon-high) || codex/gpt-6.3-astra@xhigh"`
     Carbon has no `-xhigh` slug (`agy models`), `agy` rejects `@effort`, `model_alias_resolution_selector.py:237–248` rejects nested selectors like `|| @xl`, and `codex/gpt-6.3-astra@xhigh` provides a true third-provider safety tail (unlike `|| claude/opus@xhigh`, which fails whenever Claude is disabled).
  2. **Add `"agy/gemini-4-carbon-high"` to `escalation.top_models`** (`src/sase/default_config.yml:154` and `src/sase/config/escalation.py:21`, alongside `"claude/claude-fable-*"`). Without it, a Carbon run launched via `%m:@xxl` (`explicit_concrete_model_directive=False`) ranks `None` in `capability_rung/rank.rs` and gets **downgraded to `@xl`** (`neon-xhigh` or `opus@xhigh`) on any question/plan/strand escalation. Use the exact `-high` slug rather than `agy/gemini-4-carbon-*` so `carbon-low` is never promoted to the top rung.
  3. **Use `@xxl` for `.final` only, and opt in through `rsa` first:** Keep `research_swarm.md`'s public `lead_model`, `linker_model`, and `plan_model` defaults at `@xlarge` (then `@xl` in Wave 2). The linker only reformats and publishes (explicitly forbidden from doing research), so running it on Fable/Carbon wastes frontier quota; and keeping the public `lead_model` default at `@xlarge`/`@xl` prevents hard failures or silent Claude print-mode usage-credit charges for non-Fable or Free-`agy` users while your `rsa` snippet immediately runs 50/50 Fable↔Carbon A/B swarms.

```mermaid
---
title: "How does the proposed rsa swarm route each seat?"
accTitle: "Proposed rsa research swarm seat routing"
accDescr: "Codex Astra, Claude Opus, and Gemini Neon run as active researchers, while Grok 4.7 stays off unless opted in. All active researchers feed the .final consolidator on @xxl, which feeds .image, optional .plan on @xl, and .linker on @xl."
config:
  layout: dagre
  flowchart:
    rankSpacing: 26
    nodeSpacing: 14
    wrappingWidth: 220
---
flowchart TD
  CDX["`**Codex researcher**<br/>gpt-6.3-astra@xhigh`"]
  CLD["`**Claude researcher**<br/>opus@xhigh`"]
  GEM["`**Gemini researcher**<br/>gemini-4-neon-xhigh`"]
  GRK["`**Grok (off by default)**<br/>grok-4.7@xhigh`"]
  LEAD["`**Lead consolidator (.final)**<br/>@xxl: (Fable | Carbon High) || Astra`"]
  IMG["`**Infographic (.image)**<br/>Codex Astra (rsa pin)`"]
  PLAN["`**Planner (.plan, opt-in)**<br/>@xl: (Opus | Neon) || Astra`"]
  LINK["`**Publisher (.linker)**<br/>@xl: (Opus | Neon) || Astra`"]
  CDX -->|"report"| LEAD
  CLD -->|"report"| LEAD
  GEM -->|"report"| LEAD
  GRK -.->|"if grok=true"| LEAD
  LEAD -->|"draft"| IMG
  LEAD -.->|"if plan=true"| PLAN
  LEAD -->|"draft"| LINK
  IMG -->|"visuals"| LINK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class CDX,CLD,GEM focus
  class GRK muted
  class GRK proposed
  class LEAD outcome
  class IMG,PLAN,LINK focus
```

_Under the proposed `rsa` snippet, Grok leaves automatic launches while staying one flag away, `@xxl` is reserved for the `.final` consolidator, and `.image`, `.plan`, and `.linker` stay off the premium `@xxl` pool._

### Close catalog, policy-validator, TUI-display, and Grok/Flash cleanup gaps

- **`model_policy.py` blind spot (`src/sase/llm_provider/model_policy.py:391–394`):** `validate_manifest_policy()` currently skips effort-descent checks whenever `effort is None` — meaning repeating `agy/gemini-4-neon-xhigh` across all five aliases passes CI! Extend `model_policy.py` (and `tests/llm_provider/test_load_balanced_alias_defaults.py`) to parse slug-baked `agy` effort suffixes (`-xhigh`/`-high`/`-medium`/`-low`) into `(lineage, effort)` so CI enforces `decisions:size-alias-effort-ladder` on Gemini just like Claude and Codex, and replace `test_only_shipped_xsmall_has_antigravity_member`.
- **TUI short name (`src/sase/ace/tui/widgets/_agent_list_helpers.py:10–29`):** Add `"carbon"` to `short_model_name()` so Carbon renders as `carbon` instead of falling back to `gemini`.
- **Active Grok & dead-Flash leaks:** Drop `grok/grok-4.6@xhigh` from `sase-research-artifacts`'s `@image` alias (`codex/gpt-6.3-astra@xhigh | agy/gemini-4-neon-xhigh`), remove `research_swarm.md`'s dead `gemini-3.8-flash-high` fallback advice, bump optional `grok_model` default to `grok/grok-4.7@xhigh`, drop redundant `codex_model=codex/gpt-6.3-astra` from `chezmoi` `rsa`, retire `astra_or_grok` / `opus_or_grok`, and fix dead `m_agy*` / `m_swarm` macros in `chezmoi`.
- **Mixed-pool explicit effort (`%e:<level>` / `%m:@xl@medium`):** Because `AgyInvocationMixin` rejects explicit effort while Claude/Codex accept it, explicit effort overlays on mixed `@xl`–`@xs` pools will succeed on non-`agy` slots and raise on `agy` slots. Reject or diagnose explicit `@effort` on pools containing effort-less providers before consuming a round-robin slot (either in Wave 1 or a tracked follow-up).

### Protect the Wave 2 rename against snippet collisions, silent escalation fail-open, and broken CI floors

- **Keep the rename in scope (do not drop it, and do not fake it with custom forwarding aliases):** `grk` proposed skipping the rename and using `chezmoi` custom forwarding aliases (`xs: "@xsmall"` .. `xl: "@xlarge"`). Code verification confirms `cdx`'s dry-run catch: `model_alias_selector_details("xl")` returns `None` for a forwarding alias (`model_alias_resolution_selector.py:46–60`), causing `build_alias_candidates()` (`src/sase/agent/hijack/config.py:137–193`) to expose only the single current pick rather than all pool candidates, and causing `%model(xl=...)` overrides to miss `@xlarge`. Furthermore, `^gem-over-grok` explicitly blocks `^require-size-model-aliases` — shipping the final `@xs`–`@xl` contract before `sase init` generates user alias config prevents baking legacy names into fresh setups.
  - *Honest caveat (`cdx`):* `src/sase/phase_size_presentation.py:40–46` already abbreviates compact CLI phase-size tokens as `XS`–`XL`, so the rename primarily improves typing ergonomics and distinguishes `size: large` (bead/phase scope) from `@l` (model tier); keep the `@` prefix and document the two concepts separately.
- **Fix the TUI Tab snippet collision before cutover:** `_try_expand_snippet()` (`src/sase/ace/tui/widgets/_snippets.py:128–143`) runs on `Tab` *before* `_try_advance_tabstop()` (`_prompt_text_area_key_handling.py:557`) and extracts any `isalnum() or "_"` suffix right after `@`. Because `chezmoi` defines `s: "#{project}"` and `xs: "macro skill"`, pressing `Tab` after `%m:@s` or `%m:@xs` (with no completion popup open) silently corrupts them into `%m:@sase` and `%m:@macro skill`. Guard `_try_expand_snippet()` against `@`-prefixed model tokens and test Tab with and without a completion popup while keeping bare `s`/`xs` snippets working.
- **Close the silent escalation `FailOpen` gap in `sase doctor`:** Expand `checks_config_model_aliases.py` / `checks_config_common.py` to warn on retired `@xsmall`–`@xlarge` names in `llm_provider.{default,epic_lander,big_epic_lander}_model`, `escalation.floors.*`, `escalation.ladder`, and `agent_hijack.escalation_ladder` (where an unmigrated `@xlarge` floor silently returns `FailOpen("unknown floor @xlarge")` in `decision.rs:161–166`), and flag any preexisting user custom aliases named `xs`..`xl` (since custom wins today's merge).
- **Use a clean `feat!:` cutover (matching `2fcca46eb3`), not a `sunset` flag:** Per `sase/memory/sase_flags.md`, a `sunset` flag is mandatory only when a deprecated runtime resolution branch is kept reachable while callers migrate (and `sunset` defaults **on**, so old names already fail unless opted out). Following commit `2fcca46eb3` (`feat!: replace role model aliases with size launch settings`) — clean cutover + automatic on-read migration of `llm_lb.json` (`load_balancing.py:51–74`) and `llm_override.json` (`temporary_override_state.py:49–71`) + explicit retired-name hints (`@xlarge` → `@xl`) in `sase doctor` and directive validation — keeps `sase-core` and Python free of dual-state compatibility code for a pre-1.0 (`0.19.0 → 0.20.0`) release. Accept that `,m` alias history (`alias_history.py`) starts fresh on `@xl` while historical `xlarge` artifacts stay readable as raw provenance.

## Resolved disagreements across the three reports

| Disputed point | `cdx` | `grk` | `gem` | Lead verification & resolution |
| --- | --- | --- | --- | --- |
| **Hydrogen plan eligibility** | All plans | Paid Pro/Ultra only | All plans | **All plans** (`antigravity.google/docs/models/` and `google_ai_ultra_upgrade_and_gemini_lineup.md`). `grk` read SASE's own stale advisory in `models.yml:152–183`. |
| **Rename `@xsmall`–`@xlarge` → `@xs`–`@xl`** | Separate phase after routing, with `sunset` flag | Skip rename; use personal custom forwarding aliases | Ship in sequenced 4-repo `feat!:` cutover now | **Ship as Wave 2 clean `feat!:` cutover (after Wave 1 routing).** Forwarding aliases break `build_alias_candidates` and `%model(xl=...)`; clean cutover matches `2fcca46eb3` and unblocks `^require-size-model-aliases`. |
| **Gemini on `@m` / `@s` / `@xs`** | Neon on `@xl`–`@s`, Hydrogen on `@xs` | Neon on `@xl`–`@s`, Hydrogen on `@xs` | Neon on `@xl`/`@l`, Hydrogen on `@m`/`@s`/`@xs` | **Neon top-2 + Hydrogen bottom-3 (`gem`).** Honors `decisions:size-alias-effort-ladder`, cuts routine quota burn in half, matches Sonnet 5.5, and keeps `@m`/`@s`/`@xs` all-plans. (Listed below as an open judgment call.) |
| **`@xxl` selector & scope** | `(Fable \| Carbon) \|\| Astra`; lead only; opt-in via `rsa` | `Fable \|\| Carbon \|\| Opus`; lead + linker + plan | `(Fable \| Carbon) \|\| Astra`; lead only; opt-in via `rsa` | **`(Fable \| Carbon High) \|\| Astra`, `.final` lead only, opt-in via `rsa` first.** Matches Bryan's request for a pool, avoids burning frontier quota on `.linker`, adds 3rd-provider safety, and protects public users. |
| **Carbon in `escalation.top_models`** | Exact `agy/gemini-4-carbon-high` | Missed | Glob `agy/gemini-4-carbon-*` | **Exact `agy/gemini-4-carbon-high` (`cdx`).** Unlike `claude-fable-*` (version wildcard), Carbon's slug embeds effort, so `*` would wrongly rank `carbon-low` at `@xl`. |
| **`sase-core` version bump** | Noted `0.46.8` in workspace, `0.44.2` in `sase/pyproject.toml` | No bump (skipped rename) | Proposed `0.45.0` | **`sase-core` is already `0.46.8`** (`Cargo.toml:12`), so `feat!:` cuts **`0.47.0`** via `release-plz` (never hand-edit `version` per `sase-core/AGENTS.md`); `sase` ratchets `sase-core-revision.txt`. |

## Open questions for `research.71.plan` (with recommended defaults)

### Wave sequencing — separate Wave 1 and Wave 2 epics, or one chained multi-wave plan?

**Recommended default:** Plan [Wave 1 and Wave 2](#sequenced-cross-repo-execution-plan) as **two distinct phases/epics**, landing Wave 1 immediately and gating Wave 2 only on Wave 1 verification (or launching Wave 2 right after once Wave 1 is green on athena), rather than folding both into one PR.

### Gemini model on `@m` and `@s` — Hydrogen (`Option A`) vs. Neon (`Option B`)?

**Recommended default:** **[Option A](#neon-for-the-top-2-tiers-and-hydrogen-for-the-bottom-3-tiers) — Neon on `@xl`/`@l`, Hydrogen on `@m`/`@s`/`@xs`** (`decisions:size-alias-effort-ladder` fidelity, all-plans Free/Plus compatibility, half quota cost, Sonnet 5.5 parity). Use Option B (`neon-medium`/`neon-low` on `@m`/`@s`) only if you explicitly want to trade all-plans compatibility and extra Ultra quota for Neon on medium/small tasks.

### `@xxl` selector mode and public `#research_swarm` `lead_model` default

**Recommended default:** Define `@xxl` as the pool **`(claude/claude-fable-5@xhigh | agy/gemini-4-carbon-high) || codex/gpt-6.3-astra@xhigh`**, keep `#research_swarm`'s public `lead_model` default at `@xlarge`/`@xl`, and opt into `lead_model=@xxl` via your `chezmoi` `rsa` snippet. Switch `@xxl` to ordered `||` (or weighted `2:1`) if a week of `rsa` runs shows Carbon lagging Fable or burning excess quota; promote public `lead_model` only after ~10–15 Carbon-led swarms prove out. [The Carbon trial diagram](#figure-carbon-trial) shows how the mix could change independently of Wave 2 while a public switch would depend on Carbon-led results.

<div id="figure-carbon-trial">

```mermaid
---
title: "What can the Carbon trial change?"
accTitle: "Proposed trial of Fable and Carbon High"
accDescr: "Weekly results can change the private mix without delaying the rename. Public adoption requires separate evidence from Carbon-led swarms."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 16
    wrappingWidth: 220
---
flowchart TD
  TRIAL["`**Proposed @xxl trial**<br/>Fable and Carbon High`"]
  REVIEW["`**One-week review**<br/>Quality and quota use`"]
  PUBLIC["`**Public lead**<br/>Keep @xlarge, then @xl`"]
  MIX["`**Adjust @xxl**<br/>Ordered fallback or<br/>2:1 favoring Fable`"]
  RENAME["`**Wave 2**<br/>Shorten aliases<br/>regardless of mix`"]
  ADOPT["`**Consider @xxl**<br/>For the public lead`"]
  TRIAL -.->|"opt-in runs"| REVIEW
  TRIAL -.->|"outside the trial"| PUBLIC
  REVIEW -.->|"if Carbon lags or<br/>uses too much quota"| MIX
  REVIEW -.->|"once Wave 1<br/>is verified"| RENAME
  PUBLIC -.->|"only after about 10–15<br/>successful Carbon-led<br/>swarms"| ADOPT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class TRIAL,REVIEW,PUBLIC focus
  class MIX,RENAME,ADOPT outcome
  class TRIAL,REVIEW,PUBLIC,MIX,RENAME,ADOPT proposed
```

_The trial can favor Fable without delaying the rename, and public adoption would wait for about 10–15 successful Carbon-led swarms._

</div>

### Wave 2 migration style — clean `feat!:` cutover vs. `sunset` feature flag?

**Recommended default:** **Clean `feat!:` cutover** (matching `2fcca46eb3`), with automatic on-read state migration (`llm_lb.json`, `llm_override.json`), expanded `sase doctor` checks, and retired-alias runtime hints — no `sunset` flag unless you specifically want a multi-week runtime opt-out across unmigrated external repos.

### Explicit `%e:<level>` / `@effort` on mixed `agy` pools

**Recommended default:** Handle in a clean guard (rejecting incompatible explicit `@effort` on pools containing effort-less providers before consuming a round-robin slot) in Wave 1 if small, otherwise file as a dedicated follow-up task bead so it does not delay Wave 1.

### Memory file updates (`sase/memory/sase_sizes.md`, `decisions:size-alias-effort-ladder`, `decisions:below-floor-strands-escalate`)

**Recommended default:** Gate all memory edits behind `/sase_memory_write` approval during Wave 2 rather than editing them silently.

## Recommended solution

### Target configurations

**`sase`: `src/sase/llm_provider/models.yml`**

Catalog updates under `providers.agy` (Wave 1):

- Add `gemini-4-carbon-high`, `gemini-4-carbon-medium`, `gemini-4-carbon-low` with `short_aliases` (`carbon4h`, `carbon4m`, `carbon4l`) and `info` advisories (`needs Google AI Pro or Ultra`, noting no `xhigh`).
- Remove the stale paid-Pro advisories on `gemini-4-hydrogen-{xhigh,high,medium,low}`.
- Update `providers.agy.tiers` from broken `gemini-3.8-flash-{high,low}` to `large: gemini-4-hydrogen-high` and `small: gemini-4-hydrogen-low`.
- *(Optional cleanup, non-blocking)*: mark `gemini-3.8-flash-*` and `gemini-4-argon-*` as Enterprise-only and catalog `gemini-pro-orchestrator*` / `claude-{opus,sonnet}-5-5-*`.

Shipped size-alias targets (apply under `xsmall`–`xlarge` in Wave 1; move keys to `xs`–`xl` in Wave 2):

```yaml
aliases:
  xs:
    target: >-
      claude/claude-haiku-5-5@xhigh | codex/gpt-6-luna@medium |
      agy/gemini-4-hydrogen-medium | muse/muse-spark-1.3-contributor@medium
    description: >-
      Extra-small launch alias for lookup, formatting, and tiny edits with obvious
      checks.
  s:
    target: >-
      claude/sonnet@high | codex/gpt-6-luna@high |
      agy/gemini-4-hydrogen-high | muse/muse-spark-1.3-contributor@high
    description: "Small launch alias for straightforward task and phase work."
  m:
    target: >-
      claude/sonnet@xhigh | codex/gpt-6-luna@xhigh |
      agy/gemini-4-hydrogen-xhigh | muse/muse-spark-1.3-contributor@xhigh
    description: "Medium launch alias for ordinary implementation work."
  l:
    target: "claude/opus@high | codex/gpt-6.3-astra@xhigh | agy/gemini-4-neon-high"
    description: "Large launch alias for planning-heavy work and default launches."
  xl:
    target: >-
      (claude/opus@xhigh | agy/gemini-4-neon-xhigh) || codex/gpt-6.3-astra@xhigh
    description: "Extra-large launch alias for maximum-effort work."
```

Effort-ladder verification against `decisions:size-alias-effort-ladder`:

| Provider lineage | `@xl` | `@l` | `@m` | `@s` | `@xs` |
| --- | --- | --- | --- | --- | --- |
| Claude Opus | `xhigh` (pool) | `high` | — | — | — |
| Claude Sonnet | — | — | `xhigh` | `high` | — |
| Claude Haiku 5.5 | — | — | — | — | `xhigh` |
| Codex Astra / Luna | `astra@xhigh` (tail, no rung) | `astra@xhigh` | `luna@xhigh` | `luna@high` | `luna@medium` |
| Gemini Neon (`agy`) | `neon-xhigh` (pool) | `neon-high` | — | — | — |
| Gemini Hydrogen (`agy`) | — | — | `hydrogen-xhigh` | `hydrogen-high` | `hydrogen-medium` |
| Muse Spark Contributor | — | — | `xhigh` | `high` | `medium` |

Scalar & escalation defaults (`src/sase/default_config.yml` and Python/schema mirrors — add Carbon in Wave 1; shorten alias tokens in Wave 2):

```yaml
agent_hijack:
  escalation_ladder: ["@l", "@xl"]

escalation:
  floors:
    question: "@xl"
    tale_plan: "@l"
    epic_plan: "@l"
    strand: "@xl"
  ladder: ["@xs", "@s", "@m", "@l", "@xl"]
  top_models: ["claude/claude-fable-*", "agy/gemini-4-carbon-high"]

llm_provider:
  default_model: "@l"
  epic_lander_model: "@l"
  big_epic_lander_model: "@xl"
```

**`sase-research-artifacts`: `default_config.yml` and `xprompts/research_swarm.md`**

```yaml
llm_provider:
  model_aliases:
    custom:
      xxl:
        model: "(claude/claude-fable-5@xhigh | agy/gemini-4-carbon-high) || codex/gpt-6.3-astra@xhigh"
        description: "Frontier research-swarm consolidation pool (Claude Fable and Gemini Carbon)."
        bucket: researchers
      image:
        model: "codex/gpt-6.3-astra@xhigh | agy/gemini-4-neon-xhigh"
        description: "Research-swarm infographic and image-generation agent."
        bucket: researchers
      audio:
        model: "claude/opus@high | codex/gpt-6.3-astra@high"
        description: "Research-swarm audio-edition narrator script writer."
        bucket: researchers
```

In `xprompts/research_swarm.md`:

- **Wave 1:** Keep `grok: false`, `gemini: false`, and `lead_model`/`linker_model`/`plan_model` at `"@xlarge"`; bump optional `grok_model` default from `"grok/grok-4.6@xhigh"` to `"grok/grok-4.7@xhigh"`; delete the broken `gemini-3.8-flash-high` fallback advice from `gemini_model`'s description.
- **Wave 2 (after `sase 0.20.0` publishes):** Bump `sase>=0.20.0` in `pyproject.toml`, `.github/workflows/publish.yml:171`, and `tests/test_ci_install_contract.py`; switch `lead_model`, `linker_model`, `plan_model` (and `research_plan.md` examples) from `"@xlarge"` to `"@xl"`.

**`chezmoi`: `home/dot_config/sase/sase.yml`**

- **Wave 1:**
  - `rsa`: `#research_swarm(lead_model=@xxl,gemini=true,image=true,image_model=codex/gpt-6.3-astra):: $1` (drops `grok=true` and redundant `codex_model=codex/gpt-6.3-astra`; `grok=true` stays one flag away on demand).
  - Retire `astra_or_grok` and `opus_or_grok` after checking external callers; refresh dead `m_agy`, `m_agy_pro`, `m_agy_pro_flash`, `m_swarm` macros onto Hydrogen/Neon.
- **Wave 2:**
  - Update `repr` and `work` snippets from `%m:@xlarge` to `%m:@xl`; run `sase skill init`, `sase memory init`, and `chezmoi update -a --force`.

## Sequenced cross-repo execution plan

### Wave 1

**Antigravity catalog, Gemini-over-Grok routing, and `@xxl` (non-breaking)**

1. **`sase`:**
   - Update `src/sase/llm_provider/models.yml` (Carbon catalog, Hydrogen advisory removal, `agy.tiers` → Hydrogen, Grok → Neon/Hydrogen in `aliases`).
   - Add `"carbon"` to `short_model_name()` in `src/sase/ace/tui/widgets/_agent_list_helpers.py`.
   - Add `"agy/gemini-4-carbon-high"` to `DEFAULT_ESCALATION_TOP_MODELS` (`src/sase/config/escalation.py`) and `src/sase/default_config.yml`.
   - Extend `src/sase/llm_provider/model_policy.py` and `tests/llm_provider/test_load_balanced_alias_defaults.py` to validate slug-baked `agy` effort descent; replace `test_only_shipped_xsmall_has_antigravity_member` and update `docs/reference/providers/agy.md` + generated tables (`just fix`).
   - Guard (or file a focused follow-up for) explicit `%e:` / `@effort` overlays on mixed pools containing effort-less `agy` members.
   - Pass `just check`.
2. **`sase-research-artifacts`:**
   - Add `xxl` and remove Grok from `image` in `src/sase_research_artifacts/default_config.yml`.
   - Update `research_swarm.md` (`grok_model` → `grok-4.7@xhigh`, remove dead Flash fallback advice) and tests (`test_default_config.py`, `test_macro_loading.py`).
   - Pass `sase tool run check`.
3. **`chezmoi`:**
   - Update `rsa`, retire `*_or_grok` aliases, refresh dead Flash macros, apply with `chezmoi`, and verify live with `sase doctor -C config.model_aliases -C llm.model_advisory`.
4. **One-week observation checkpoint:** Track 5-hour/weekly Gemini quota windows and ~10–15 `rsa` swarms comparing Fable vs. Carbon leads (citations, rework, completion time). If Carbon disappoints or drains quota too fast, flip `@xxl` to ordered `||` or weighted `2 fable | 1 carbon` without touching Wave 2.

### Wave 2

**`@xsmall`–`@xlarge` → `@xs`–`@xl` breaking cutover**

1. **`sase-core` (`feat!:` → `release-plz` cuts `0.47.0`):**
   - In `crates/sase_core/src/model_route.rs`, decouple `PUBLIC_SIZE_ALIAS_NAMES` (`["xs", "s", "m", "l", "xl"]`) and `PUBLIC_SIZE_ALIASES` (`["@xs", "@s", "@m", "@l", "@xl"]`) from `PhaseSizeWire::NAMES` (`["xsmall", ..., "xlarge"]`), and update `public_size_alias()` to return `"@xs"`..`"@xl"` while keeping all `PhaseSizeWire` SQLite/plan values unchanged.
   - Update `crates/sase_core_py/src/provider_policy/` and Rust test suites (`model_route`, `capability_rung`, `agent_hijack`, `editor`, `sase_macro_lsp`).
   - Pass `sase tool run check` and let `release-plz` publish `sase-core-rs 0.47.0`.
2. **`sase` (`feat!:` → `0.20.0`):**
   - Ratchet `sase-core-revision.txt` (`just ratchet-core-revision`); release automation moves `pyproject.toml` once `sase-core-rs 0.47.0` is live.
   - Rename built-in keys in `models.yml`, `model_alias_policy.py`, `model_policy.py`, `model_launch_settings.py`, `alias_view.py`, `default_config.yml`, `sase.schema.json`, `config/escalation.py`, `agent/hijack/config.py`, and the 7 hardcoded escalation/placement fallback sites (`escalation_voluntary.py`, `_escalation_stage_questions.py`, `_escalation_stage_plans.py`, `strand_escalation_launch.py`, `stranded_resolve.py`, `stranded_resolve_modal.py`, `plan_direct_approval_placement.py`).
   - Guard `_try_expand_snippet()` (`src/sase/ace/tui/widgets/_snippets.py`) against `@`-prefixed model tokens so `%m:@s<Tab>` and `%m:@xs<Tab>` never expand snippets.
   - Migrate `llm_lb.json` and `llm_override.json` keys (`xsmall`..`xlarge` → `xs`..`xl`) on read; expand `sase doctor` to detect retired alias names in `llm_provider.*_model`, `escalation.*`, and `agent_hijack.escalation_ladder`, plus custom `xs`..`xl` collisions; add retired-name hints (`@xlarge` → `@xl`) in directive validation.
   - Update `src/sase/macros/skills/sase_monitor.md`, `src/sase/main/init_memory/templates/memory-sase-sizes.template.md`, docs (`just fix` + `docs/reference/upgrading/providers.md`), unit tests, and affected ACE PNG goldens.
   - Via `/sase_memory_write` (only with user approval): update `sase/memory/sase_sizes.md` and record superseding/amended decision notes for `decisions:size-alias-effort-ladder` and `decisions:below-floor-strands-escalate`.
   - Pass `just check` and publish `sase 0.20.0`.
3. **`sase-research-artifacts` (`feat:` → `0.4.0`):**
   - Bump `sase>=0.20.0` in `pyproject.toml`, `.github/workflows/publish.yml:171`, and `tests/test_ci_install_contract.py`; switch `research_swarm.md` and `research_plan.md` defaults from `@xlarge` to `@xl`.
   - Pass `sase tool run check` and publish `0.4.0`.
4. **`chezmoi` (+ optional `sase-nvim` README example):**
   - Update `repr` and `work` to `%m:@xl`, run `sase skill init` and `sase memory init`, apply `chezmoi`, and verify with `sase doctor`.
   - Proceed to `^require-size-model-aliases` (now cleanly unblocked on `@xs`–`@xl`) and `^drop-grok-upgrade-goog`.

[The Wave 2 migration diagram](#figure-stored-names) separates saved keys that would migrate from settings that would trigger warnings and phase sizes that would stay unchanged.

<div id="figure-stored-names">

```mermaid
---
title: "Which long names change in Wave 2?"
accTitle: "Proposed handling of stored model aliases and phase sizes"
accDescr: "Saved balancing and override keys migrate on read. Doctor warns about retired aliases in configuration. Plans and databases retain long phase sizes."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 16
    wrappingWidth: 220
---
flowchart TD
  CUT["`**Proposed alias rename**<br/>@xlarge becomes @xl`"]
  KEYS["`**Saved model keys**<br/>Load balancing<br/>and overrides`"]
  CONF["`**User settings**<br/>Model defaults and<br/>escalation floors`"]
  PHASE["`**Phase sizes**<br/>Plans and SQLite`"]
  MOVE["`**Migrate on read**<br/>xlarge becomes xl`"]
  WARN["`**sase doctor**<br/>Warn about @xlarge`"]
  KEEP["`**Keep long values**<br/>xlarge stays xlarge`"]
  CUT -.->|"saved state"| KEYS
  CUT -.->|"configuration"| CONF
  CUT -.->|"separate names"| PHASE
  KEYS -.-> MOVE
  CONF -.-> WARN
  PHASE -.-> KEEP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef proposed stroke-dasharray:5 3
  class CUT,KEYS,CONF,PHASE focus
  class MOVE,KEEP outcome
  class WARN decision
  class CUT,KEYS,CONF,PHASE,MOVE,WARN,KEEP proposed
```

_Saved model keys would migrate automatically, `sase doctor` would flag stale settings, and phase sizes would keep their long names._

</div>

## Key sources

- **Task & prior research:** `~/bob/sase.md` (`^gem-over-grok`, `^upgrade-gemini-ai`, `^drop-grok-upgrade-goog`, `^require-size-model-aliases`); `research:202612/research_swarm_model_impact.md`; `research:202612/google_ai_ultra_upgrade_and_gemini_lineup/google_ai_ultra_upgrade_and_gemini_lineup.md`.
- **Governing SASE memory & decisions:** `decisions:size-alias-effort-ladder`, `decisions:escalation-floors`, `decisions:below-floor-strands-escalate`, `decisions:rust-core-required`, `decisions:readable-agents-md`, `decisions:adapters-normalize-harnesses`; `sase/memory/sase_flags.md`; `sase/memory/sase_sizes.md`.
- **SASE & linked repositories:** `src/sase/llm_provider/{models.yml,model_policy.py,model_alias_policy.py,model_alias_resolution_selector.py,config.py,_agy_invocation.py,load_balancing.py,temporary_override_state.py}`; `src/sase/config/escalation.py`; `src/sase/agent/hijack/config.py`; `src/sase/ace/tui/widgets/{_snippets.py,_prompt_text_area_key_handling.py,_agent_list_helpers.py}`; `src/sase/doctor/checks_config_model_aliases.py`; `src/sase/phase_size_presentation.py`; `tests/llm_provider/test_load_balanced_alias_defaults.py`; commit `2fcca46eb3`; `sase-core/crates/sase_core/src/{model_route.rs,capability_rung/decision.rs,capability_rung/rank.rs}`; `sase-core/Cargo.toml` (`0.46.8`); `sase-research-artifacts/{pyproject.toml,.github/workflows/publish.yml,src/sase_research_artifacts/default_config.yml,src/sase_research_artifacts/xprompts/research_swarm.md}`; `chezmoi/home/dot_config/sase/sase.yml`.
- **External & live probes:** `agy` `1.5.32` (`agy models`, `agy usage`, `agy --help`) and `sase doctor -C config.model_aliases -C llm.model_advisory -v` on athena (2026-12-17); [Antigravity Models](https://antigravity.google/docs/models/); [Antigravity Plans](https://antigravity.google/docs/plans/); [Claude Code Fable & Usage Credits](https://code.claude.com/docs/en/model-config#fable-and-usage-credits).
