# Migrating SASE Model Aliases from Grok to Gemini (`^gem-over-grok`)

_Independent research report (`__gem`) · 2026-12-17 · Target task: `~/bob/sase.md#^gem-over-grok`_

## Bottom line

**Verdict: Proceed — the strategic direction is strongly backed by data and your Ultra 20x upgrade, but six concrete adjustments are required so the migration does not break Antigravity launches, escalation floors, policy gates, or public plugin users.**

The core shift (replacing Grok with Gemini across default aliases, adding an Opus/Neon pool at the top size alias, adding a Fable/Carbon pool for research consolidation, and shortening `@xsmall`–`@xlarge` to `@xs`–`@xl`) is a good idea. Empirically, `research:202612/research_swarm_model_impact.md` puts Gemini 4 Neon in a dead heat with Claude Opus (`1.34×` vs `1.36×` credit share; `0.12` vs `0.53` factual errors/report) while Grok 4.6 trails at `0.94×` (`0/30` MVP). Meanwhile, SASE's shipped `agy` defaults (`gemini-3.8-flash-*`) are already broken on non-Enterprise accounts (`agy` rejects them), and renaming `@xsmall`–`@xlarge` to `@xs`–`@xl` *before* `^require-size-model-aliases` avoids minting legacy alias names in every newly initialized config.

However, implementing the four bullets literally runs into six concrete traps uncovered in the live codebase:

1. **Stratify Gemini into Neon (`@xl`/`@l`) + Hydrogen (`@m`/`@s`/`@xs`) instead of putting Neon in every size alias.** Running Neon at `medium`/`low` in `@m`/`@s` wastes frontier quota, violates the philosophy of `decisions:size-alias-effort-ladder`, and plan-gates all five tiers on paid Google AI Pro/Ultra. Hydrogen is available on *all* Antigravity plans (including Free/Plus/Pro trials), costs half of Neon, and matches Sonnet/Luna capability (`AA 54` vs Sonnet 5.5 Max `55`).
2. **Give `@xl` a Codex last-resort tail:** `(claude/opus@xhigh | agy/gemini-4-neon-xhigh) || codex/gpt-6.3-astra@xhigh`. When Opus and Neon are available, this strictly round-robins 50/50 between Opus and Neon. Keeping Codex as a `||` tail preserves Codex-only users, keeps same-provider escalation working (`capability_rung/decision.rs`), and does not consume a Codex effort rung (`decisions:size-alias-effort-ladder`).
3. **Fix `@xxl`'s slug, fallback, escalation ranking, and default opt-in:**
   - Live `agy models` proves **Gemini 4 Carbon has no `-xhigh` variant** — only `gemini-4-carbon-high`, `-medium`, `-low` (and `agy` rejects `@effort` suffixes with `LLMInvocationError`). The pool must be `(claude/claude-fable-5@xhigh | agy/gemini-4-carbon-high) || codex/gpt-6.3-astra@xhigh` (a last-resort tail *cannot* reference `@xl` because nested selectors are rejected in `model_alias_resolution_selector.py`).
   - Add `"agy/gemini-4-carbon-*"` to `escalation.top_models`; otherwise a Carbon run launched via `@xxl` has unknown capability rank (`None`) and gets *downgraded* to `@xl` on any question, plan, or strand escalation boundary.
   - Keep `#research_swarm`'s **public** `lead_model` default at `@xl` (not `@xxl`) for now and opt in via your `rsa` snippet (`lead_model=@xxl`). Fable is access-restricted, Carbon burns ~3–4× Neon's quota and has never been benchmarked as a swarm lead (`0/149` judged swarms), and shipping `@xxl` as the public default will fail for non-Fable / free-tier users.
4. **Update `models.yml` and `model_policy.py` first — the Antigravity catalog and validator both have gaps.** `gemini-4-carbon-*` is missing from `src/sase/llm_provider/models.yml` and `_agent_list_helpers.py:short_model_name()`. `gemini-4-hydrogen-*` carries an obsolete paid-Pro advisory while `agy.tiers` still points at Enterprise-only `gemini-3.8-flash-*`. Worse, `model_policy.py` currently skips effort-descent checks on all `agy/` members (`lines 391–394`), so multi-tier Gemini placement would go completely unvalidated unless slug-baked effort parsing is added.
5. **Clean up Grok and dead-Flash leaks that `^gem-over-grok` did not list.** `research_swarm.md` *already* defaults `grok: false`, so disabling Grok by default mainly means removing `grok=true` from your `chezmoi` `rsa` snippet — plus dropping `grok/grok-4.6@xhigh` from `sase-research-artifacts`'s `@image` alias, removing `astra_or_grok`/`opus_or_grok` and dead `gemini-3.7/3.6-flash` macros in `chezmoi`, and removing `research_swarm.md`'s harmful `gemini-3.8-flash-high` fallback hint.
6. **Sequence the rename across four repos with a breaking `sase-core` release and real migration diagnostics.** The `@xsmall`–`@xlarge` → `@xs`–`@xl` rename is a breaking wire-semantic change in `sase-core` (`model_route.rs`), touches 28 `src/` files, 205 `tests/` files, 29 `docs/` files, generated skills (`sase_monitor`), memory templates (`sase_sizes.md`), and ACE PNG goldens in `sase`, and forces a `sase>=0.20.0` floor bump in `sase-research-artifacts` (whose publish workflow smoke-tests against `sase==0.18.0`). Existing `sase doctor` checks miss retired aliases in `escalation.*`, `agent_hijack.escalation_ladder`, and `llm_provider.{default,epic_lander,big_epic_lander}_model` — and an unmigrated `escalation.floors.question: "@xlarge"` silently fails open!

---

## Live system and empirical baseline

All facts below were verified directly against the workspace checkouts (`sase`, `sase-core`, `sase-research-artifacts`, `chezmoi`, `sase-bob`, `sase-nvim`), live `agy` CLI output on 2026-12-17, `sase doctor`, governing SASE decisions, and prior research reports.

### Live Antigravity (`agy`) state vs. SASE's bundled `models.yml`

Running `agy models` and `agy usage` live on 2026-12-17 (post-Ultra 20x upgrade) shows Gemini weekly quota at 100% remaining (reset 2026-12-24) and the following live slugs vs. `src/sase/llm_provider/models.yml`:

| Family | Live `agy models` slugs | Current `models.yml` status | Plan eligibility (verified against `antigravity.google` & `antigravity-guide`) |
| --- | --- | --- | --- |
| Gemini 4 Neon | `gemini-4-neon-{xhigh,high,medium,low}` | Catalogued; `info` advisory (`needs Google AI Pro or Ultra`) | Paid Google AI Pro, Ultra, Team, PAYG, Enterprise (not Free / Plus / Pro trials) |
| Gemini 4 Carbon | `gemini-4-carbon-{high,medium,low}` (**no `xhigh`**) | **Missing** from `models.yml` and `_agent_list_helpers.py` | Paid Google AI Pro, Ultra, Team, PAYG, Enterprise; ~3–4× quota burn vs Neon |
| Gemini 4 Hydrogen | `gemini-4-hydrogen-{xhigh,high,medium,low}` | Catalogued, but **wrongly flagged** with `info` advisory (`needs paid Google AI Pro or Ultra`) | **All plans** (Free, Plus, standard Pro trials, Pro, Ultra, Enterprise) |
| Gemini 3.8 Flash | **Rejected** (Enterprise-only) | Still `agy.tiers.large` (`-high`), `agy.tiers.small` (`-low`), and shipped `@xsmall` | Enterprise-only; breaks personal accounts |
| Gemini 4 Argon | **Rejected** (Enterprise-only) | Catalogued with stale Pro/Ultra advisory | Enterprise-only |
| Orchestrator | `gemini-pro-orchestrator-{neon,argon}`, `gemini-pro-orchestrator` | Missing (explicit pass-through only) | Paid Pro / Ultra / Enterprise |
| Claude 5.5 on `agy` | `claude-{opus,sonnet}-5-5-{low,medium,high}` | Missing (`models.yml` still lists `claude-*-4-6` / `gpt-oss-120b`) | Separate 3P quota bucket (100% untouched today) |

Two important runtime traits of `AgyProvider` (`src/sase/llm_provider/_agy_provider.py`, `_agy_invocation.py`) also govern this migration:

- **No `@effort` CLI flag:** `AgyProvider.llm_supported_reasoning_efforts()` returns `[]`. Any explicit `@effort` suffix on an `agy/*` target raises `LLMInvocationError` at invoke time; effort is expressed solely through the slug suffix (`-xhigh`, `-high`, `-medium`, `-low`).
- **120 KiB argv prompt ceiling:** `agy --print <prompt>` passes the prompt as one argv element (`_AGY_PRINT_PROMPT_ARGV_BYTE_LIMIT = 122880`). `default_config.yml` already sets `continuation_budget.providers.agy.transport_limit_bytes: 122880` so `#fork:` gracefully degrades to `"brief"`, and `provider_usage/agy.rs` automatically scopes every `gemini-*` model ID in `models.yml` into the `gemini` quota family (`scoped_model_ids` checks `id.starts_with("gemini-")`).
- **Native `AGENTS.md` discovery:** Per `decisions:readable-agents-md`, `agy` uses `legacy_instruction_delivery()` rather than per-invocation instruction bundles.
- **Usage-limit auto-disable is already wired:** `AgyProvider` implements `llm_usage_probe` (`agy -p /usage --output-format json`) and `llm_default_usage_limit_config` (`"individual quota reached..."`, `"resource_exhausted"`, `"quota exceeded"`). When Gemini quota exhausts, SASE hard-disables `agy` and pool selection cleanly routes to remaining providers.

### Empirical swarm evidence

From `research:202612/research_swarm_model_impact.md` (212 research swarms, 30 judge-scored):

| Model | Credit share (95% CI) | Kept / overruled | Factual errors / report | Decisive | MVP | Median runtime |
| --- | --- | --- | --- | --- | --- | --- |
| Claude Opus (`cld`) | 1.36× (1.31–1.40) | 14.8 / 1.8 | 0.53 | 80% | 23 / 30 | 17.1 min |
| Gemini 4 Neon (`gem`) | 1.34× (1.26–1.41) | 14.5 / 1.6 | 0.12 | 53% | 6 / 17 | 13.8 min |
| Codex (`cdx`) | 1.00× (0.95–1.06) | 10.9 / 1.8 | 0.07 | 33% | 1 / 30 | 11.3 min |
| Grok 4.6 (`grk`) | 0.94× (0.90–0.97) | 9.6 / 2.8 | 0.60 | 20% | 0 / 30 | 13.9 min |
| Gemini 3.8 Flash | 0.91× (0.86–0.95) | 5.5 / 6.6 | 3.15 | 0% | 0 / 13 | 9.8 min |
| Muse Spark (`mus`) | 0.68× (0.65–0.72) | 6.7 / 3.1 | 0.67 | 3% | 0 / 30 | 5.5 min |

And from `~/bob/ref/chat/google_ai_ultra_upgrade_and_gemini_lineup.md` (2026-12-16):

- **Neon** (`$3/$15` per 1M, AA Intelligence Index `62` at xhigh, `60` at high) outscores **Carbon** (`$4/$20` per 1M, AA `60` at high, no xhigh) on the broad benchmark at ~32% lower cost per task, while Carbon leads long-horizon/adversarial evals (Agents' Last Exam v1.1 `77.4%` vs `75.8%`) at an estimated 3–4× quota burn.
- **Hydrogen** (`$1.50/$7.50` per 1M, AA `54` at xhigh) sits right below Claude Sonnet 5.5 Max (`55`) at half Neon's cost and works on every Antigravity plan.

### Current shipped aliases and personal config

Current `sase` shipped size aliases (`src/sase/llm_provider/models.yml:353-376`):

```yaml
aliases:
  xsmall: "claude/claude-haiku-5-5@xhigh | codex/gpt-6-luna@medium | agy/gemini-3.8-flash-high | muse/muse-spark-1.3-contributor@medium"
  small:  "claude/sonnet@high | codex/gpt-6-luna@high | grok/grok-4.6@medium | muse/muse-spark-1.3-contributor@high"
  medium: "claude/sonnet@xhigh | codex/gpt-6-luna@xhigh | grok/grok-4.6@high | muse/muse-spark-1.3-contributor@xhigh"
  large:  "claude/opus@high | codex/gpt-6.3-astra@xhigh | grok/grok-4.7@xhigh"
  xlarge: "claude/opus@xhigh || codex/gpt-6.3-astra@xhigh || grok/grok-4.7@xhigh"
```

Current `sase-research-artifacts` defaults (`default_config.yml` and `xprompts/research_swarm.md`):

- `custom.image`: `"codex/gpt-6.3-astra@xhigh | grok/grok-4.6@xhigh | agy/gemini-4-neon-xhigh"` (still includes Grok!)
- `custom.audio`: `"claude/opus@high | codex/gpt-6.3-astra@high"`
- `#research_swarm` inputs: `codex: true`, `claude: true`, `grok: false` (**already false**), `muse: false`, `gemini: false`, `grok_model: "grok/grok-4.6@xhigh"`, `gemini_model: "agy/gemini-4-neon-xhigh"`, `lead_model: "@xlarge"`, `linker_model: "@xlarge"`, `plan_model: "@xlarge"`.

Current `chezmoi` personal config (`home/dot_config/sase/sase.yml`):

- `ace.snippets.rsa`: `#research_swarm(lead_model=claude-fable-5,gemini=true,grok=true,image=true,image_model=codex/gpt-6.3-astra,codex_model=codex/gpt-6.3-astra):: $1`
- `ace.snippets.repr` and `ace.snippets.work`: both use `%m:@xlarge`
- `llm_provider.model_aliases.custom`: `astra_or_grok` and `opus_or_grok` (both still fall back to `grok/grok-4.6@xhigh`)
- `macros`: `m_agy`, `m_agy_pro`, `m_agy_pro_flash`, `m_swarm` (still point at rejected `agy/gemini-3.7-flash-high` and `agy/gemini-3.6-flash-high`)

---

## Plan critique and justified requirement adjustments

### Overall critique: is this plan a good idea?

**Yes, with one overarching architectural observation:** `^gem-over-grok` mixes two concerns that have very different blast radii:

1. **Personal/power-user model mix** (dropping Grok, leaning into paid Gemini Ultra 20x, experimenting with Carbon as a research lead).
2. **Public SASE contract changes** (renaming the five built-in size aliases across Rust + Python + plugins + docs, changing shipped default alias pools, and changing plugin alias definitions).

The main risk in this task is letting (1) leak unguarded into (2) — specifically, putting plan-gated or restricted models (`gemini-4-neon`, `gemini-4-carbon`, `claude-fable-5`) into shipped defaults where SASE's CLI-existence availability probe (`_registry_availability.py`) cannot detect whether a user's account actually has access to those models. Because SASE does not fail over to another pool member after an invocation error (`docs/reference/providers/models.md:117`), a Free/Plus Antigravity user or non-Fable Claude user hits hard launch failures whenever round-robin picks a gated model.

That tension is *directly* why **`^require-size-model-aliases`** ("Require users to configure size model aliases on init!") is queued immediately after `^gem-over-grok`. Doing the `@xs`–`@xl` rename *first* is the exact right sequence, because `sase init` should author the final alias names (`xs`..`xl`) rather than names slated for retirement.

Below is the requirement-by-requirement critique, with each justified adjustment called out explicitly.

---

### Requirement 1: "Gemini Neon should be used instead of grok in the default size model aliases!"

**Critique:** Taking this literally — putting `agy/gemini-4-neon-*` into `@xl`, `@l`, `@m`, and `@s` (and keeping `gemini-3.8-flash-high` in `@xs`) — fails on four counts:

1. `agy/gemini-3.8-flash-high` in `@xs` is **dead today** (`agy` rejects it on non-Enterprise accounts).
2. `decisions:size-alias-effort-ladder` explicitly rejects starving a frontier model at low effort when a smaller model fits the tier: *"A size alias should buy capability through the model, not by starving a good model of reasoning budget."* Running Neon at `low` in `@s` violates the same principle that keeps Claude on `opus` (`@xl`/`@l`), `sonnet` (`@m`/`@s`), and `haiku-5-5` (`@xs`), and Codex on `gpt-6.3-astra` (`@xl`/`@l`) and `gpt-6-luna` (`@m`/`@s`/`@xs`).
3. Putting Neon in `@m` and `@s` burns frontier Ultra quota on routine implementation work where Hydrogen costs half as much and scores `54` (`xhigh`) — right beside Sonnet 5.5 Max (`55`).
4. Putting Neon into four tiers instead of two exposes `@m` and `@s` to Neon's plan-gating advisory and breaks Free/Plus `agy` users on routine tiers, whereas **Hydrogen is available on every Antigravity plan**.

#### Comparison of Gemini placement options across `@xl` → `@xs`

| Alias | Option A (Recommended): Neon top-2, Hydrogen bottom-3 | Option B (Literal): Neon top-4, Hydrogen `@xs` | Option C (Middle ground): Neon top-3, Hydrogen bottom-2 |
| --- | --- | --- | --- |
| `@xl` | `agy/gemini-4-neon-xhigh` | `agy/gemini-4-neon-xhigh` | `agy/gemini-4-neon-xhigh` |
| `@l` | `agy/gemini-4-neon-high` | `agy/gemini-4-neon-high` | `agy/gemini-4-neon-high` |
| `@m` | `agy/gemini-4-hydrogen-xhigh` | `agy/gemini-4-neon-medium` | `agy/gemini-4-neon-medium` |
| `@s` | `agy/gemini-4-hydrogen-high` | `agy/gemini-4-neon-low` | `agy/gemini-4-hydrogen-xhigh` |
| `@xs` | `agy/gemini-4-hydrogen-medium` | `agy/gemini-4-hydrogen-xhigh` | `agy/gemini-4-hydrogen-high` |
| Parity with Claude & Codex | Exact match (`opus`/`astra` × 2, `sonnet`/`luna` × 2–3) | Starves Neon down to `low` | Reasonable, but mixes flagship into `@m` |
| Free/Plus `agy` compatibility | `@m`, `@s`, `@xs` all work out of the box | Only `@xs` works | Only `@s`, `@xs` work |
| Quota efficiency | High (routine tasks use half-price Hydrogen) | Low (burns Neon on `@m`/`@s`) | Medium |

> **Adjustment 1 (Justified):** Replace Grok with **Gemini 4 Neon on `@xl` (`-xhigh`) and `@l` (`-high`)**, and **Gemini 4 Hydrogen on `@m` (`-xhigh`), `@s` (`-high`), and `@xs` (`-medium`)** (replacing the broken `gemini-3.8-flash-high` in `@xs`). Also update `agy.tiers` in `models.yml` from `gemini-3.8-flash-{high,low}` to `gemini-4-hydrogen-{high,low}` and remove the stale paid-Pro advisory on Hydrogen (preserving `test_agy_tier_mapping_never_routes_to_an_advisory_model`).

**Hidden validator bug uncovered:** `src/sase/llm_provider/model_policy.py` currently skips effort-descent validation for every `agy/` member (`lines 391–394`: `"Effort-less members of effort-less providers (agy) consume no rung"`), and `tests/llm_provider/test_load_balanced_alias_defaults.py:288-290` does the same. While `agy` had only one entry (`@xsmall`), this was harmless. Once `agy` spans all five aliases, `model_policy.py` MUST extract the slug-baked effort suffix (`-xhigh`, `-high`, `-medium`, `-low`) from `agy` model IDs (mapping `gemini-4-neon-xhigh` → lineage `agy/gemini-4-neon`, effort `xhigh`) so CI enforces the exact same descent rule from `decisions:size-alias-effort-ladder` on Gemini as on Claude and Codex.

---

### Requirement 2: "The `@xl` model alias should start using a pool that round-robins between Opus and Neon!"

**Critique:** Changing `@xl` from an ordered fallback (`||`) to a round-robin pool (`|`) between Opus and Neon is well-motivated:

- Opus (`1.36×`) and Neon (`1.34×`) are empirically the two strongest frontier models.
- Spreading `@xl` launches across Claude and Google AI Ultra 20x prevents Claude's 5-hour/weekly quota from draining unilaterally (in fact, live `sase doctor` during this investigation showed `claude/opus` currently unavailable on athena!).

**However, dropping Codex completely from `@xl` creates three regressions:**

1. **Codex-only installations break on `@xl`.** Any user (or CI/machine state where Claude and `agy` are both hard-disabled) has zero available candidates in `claude/opus@xhigh | agy/gemini-4-neon-xhigh`.
2. **Escalation floors lose same-provider escalation for Codex.** In `sase-core/crates/sase_core/src/capability_rung/decision.rs:204-212`, an `@m` Codex agent hitting an `@xl` question or strand floor looks for a `codex` candidate at `@xl` first. Without Codex in `@xl`, every Codex escalation is forced cross-provider, and an `@l` Codex agent (`codex/gpt-6.3-astra@xhigh`) no longer matches an `@xl` concrete candidate — causing a spurious cross-provider escalation from Astra `xhigh` to Opus or Neon!
3. **Zero cost to keep Codex as a last-resort tail.** SASE's selector grammar already supports `(A | B) || C` (`load_balancing.py:570-579`), and `decisions:size-alias-effort-ladder` explicitly states: *"Non-primary ordered-fallback candidates and `(A | B) || C` last-resort tails do not consume a rung."*

> **Adjustment 2 (Justified):** Define `@xl` as **`(claude/opus@xhigh | agy/gemini-4-neon-xhigh) || codex/gpt-6.3-astra@xhigh`**. When Opus and Neon are available, `@xl` round-robins strictly 50/50 between them and never selects Codex. If both are hard-disabled or uninstalled, Codex cleanly takes over without breaking launches, Codex-only installs, or same-provider escalation — and `codex/gpt-6.3-astra@xhigh` stays valid at `@xhigh` in `@l`.

**Note on `sase doctor -C llm.model_advisory`:** Because `gemini-4-neon-*` carries an `info` advisory (`needs Google AI Pro or Ultra`), putting Neon into shipped `@xl` and `@l` means `check_llm_model_advisory()` will emit `status="WARN"` on stock installs for `@xl` and `@l` (currently it already warns on `@xsmall`/`@small`/`@medium` for Muse Contributor `warn` advisories and `@image` for Neon `info`). That is acceptable short-term — and aligns cleanly with `^require-size-model-aliases`, where `sase init` will tailor `builtin.*` to the user's actual plans — though a nice polish is having `checks_providers_advisory.py` report `severity: "info"` findings as informational details without escalating overall check status to `WARN` when no `severity: "warn"` finding is present.

---

### Requirement 3: "`sase-research-artifacts` should define a new `@xxl` model alias that uses a pool with Fable and Gemini Carbon (use for final/consolidator agent)! The Grok agent should still be available, but should be disabled by default (update my `rsa` sase snippet)."

This requirement has **five** important catches:

1. **Carbon has no `-xhigh` variant and `agy` rejects `@effort` suffixes.**
   Live `agy models` lists `gemini-4-carbon-high`, `gemini-4-carbon-medium`, and `gemini-4-carbon-low` — no `xhigh`. Using `agy/gemini-4-carbon-xhigh` fails in `agy`, and `agy/gemini-4-carbon-high@xhigh` raises `LLMInvocationError` in `AgyInvocationMixin.invocation_option_args()`. The exact member string MUST be `agy/gemini-4-carbon-high`, paired with `claude/claude-fable-5@xhigh`.
2. **No nested selectors in a last-resort tail.**
   If `@xxl` wants a fallback when neither Claude nor `agy` is available, `|| @xl` is **illegal**: `model_alias_resolution_selector.py:237-248` rejects any selector member that resolves to another selector (`round_robin` or `fallback`). Any last-resort tail must name a concrete model: `(claude/claude-fable-5@xhigh | agy/gemini-4-carbon-high) || codex/gpt-6.3-astra@xhigh`.
3. **Escalation floor downgrade bug for Carbon.**
   `default_config.yml:154` and `src/sase/config/escalation.py:21` currently define:
   ```yaml
   escalation:
     top_models: ["claude/claude-fable-*"]
   ```
   Because `@xxl` is an alias (not an explicit concrete model directive, so `explicit_concrete_model_directive=False` in `launch_selection.py:378`), a Carbon run launched via `%m:@xxl` is NOT exempt via `respect_pinned_models`. In `capability_rung/rank.rs`, `agy/gemini-4-carbon-high` matches neither any `@xs`–`@xl` candidate nor `top_models`, so it ranks as `None` (below every floor!) and **gets downgraded to `@xl`** (`agy/gemini-4-neon-xhigh` or `claude/opus@xhigh`) if it ever triggers a question, plan, or strand escalation! Adding `"agy/gemini-4-carbon-*"` to `escalation.top_models` fixes this cleanly.
4. **Alias naming/ownership tension (`@xxl` in a plugin vs. `@lead` vs. personal config) and public `lead_model` default safety:**
   - **Naming tension:** `@xxl` visually reads like a 6th built-in size alias (sitting above `@xl`), yet putting it in `sase-research-artifacts/default_config.yml` places it under `llm_provider.model_aliases.custom.xxl` in the `researchers` bucket. That means `@xxl` appears inside the collapsed `researchers` bucket in `,m` rather than next to `@xl`, and disappears if `sase-research-artifacts` is uninstalled. Compare two clean options:
     - **Keep `@xxl` in `sase-research-artifacts/default_config.yml` (custom, `researchers` bucket)** — matches Bryan's explicit request and stays installable on every machine with the plugin (`sase` already requires `sase-research-artifacts`), while avoiding a fake 6th bead size in `sase-core`.
     - **Alternative:** Name the plugin alias **`@lead`** (matching `@image` and `@audio` in `sase-research-artifacts/default_config.yml`) and define `@xxl` in `chezmoi` if Bryan also wants `@xxl` outside research. (If Bryan wants `@xxl` specifically for research and possibly occasional manual `%m:@xxl` use across machines without duplicating config, putting `xxl` in `sase-research-artifacts/default_config.yml` is fine — just document clearly that it is a plugin custom alias, not a 6th bead size.)
   - **Public `lead_model` default safety:** Do **NOT** change `research_swarm.md`'s shipped `lead_model` default from `@xl` to `@xxl` yet! Why:
     - `claude-fable-5` is restricted-access and `gemini-4-carbon-high` requires paid Pro/Ultra; SASE's availability probe sees `claude`/`agy` binaries on PATH and routes unsuspecting public users into hard API/CLI failures.
     - Carbon is **completely untested** as a `#research_swarm` consolidator (0 of 149 judged swarms in `research_swarm_model_impact.md`), carries an estimated ~3–4× quota weight vs Neon, and is subject to `agy`'s 120 KiB argv prompt limit.
     - Keeping `#research_swarm`'s public defaults on `@xl` (`lead_model`, `linker_model`, `plan_model`) while setting `lead_model=@xxl` in Bryan's `rsa` snippet gives Bryan immediate 50/50 Fable↔Carbon A/B runs on every `rsa` swarm without breaking public users. After ~10–15 Carbon-led swarms confirm quality and quota burn, promoting `lead_model` default can be a 1-line decision.
5. **Grok is already disabled by default in `research_swarm.md`, but still leaks elsewhere:**
   - `sase-research-artifacts/src/sase_research_artifacts/xprompts/research_swarm.md:42-45` ALREADY sets `grok: default: false` (and `gemini: default: false`). Only Bryan's `chezmoi` `rsa` snippet sets `grok=true` (and redundantly sets `codex_model=codex/gpt-6.3-astra`, which already became the macro default in commit `20eb887` — and Bryan's override was dropping `@xhigh`!).
   - **Forgotten Grok & dead-Flash references that SHOULD be cleaned up in the same effort:**
     - `sase-research-artifacts/src/sase_research_artifacts/default_config.yml:5`: `@image` is still `"codex/gpt-6.3-astra@xhigh | grok/grok-4.6@xhigh | agy/gemini-4-neon-xhigh"` → drop Grok to `"codex/gpt-6.3-astra@xhigh | agy/gemini-4-neon-xhigh"`.
     - `sase-research-artifacts/src/sase_research_artifacts/xprompts/research_swarm.md:79-80`: description still advises `gemini_model=agy/gemini-3.8-flash-high` for non-Pro accounts — remove that hint (Flash is both rejected by `agy` and empirically net-negative at 3.15 factual errors/report; `research_swarm_model_impact.md` advises skipping Gemini rather than falling back to Flash).
     - `sase-research-artifacts/src/sase_research_artifacts/xprompts/research_swarm.md:64`: bump optional `grok_model` default from `grok/grok-4.6@xhigh` to `grok/grok-4.7@xhigh` so opt-in `grok=true` uses Grok's current flagship.
     - `chezmoi/home/dot_config/sase/sase.yml`: remove `astra_or_grok` and `opus_or_grok` (lines 281–288); update `m_agy`, `m_agy_pro`, `m_agy_pro_flash`, and `m_swarm` (lines 334–348) off rejected `gemini-3.7/3.6-flash-high` onto Hydrogen/Neon.

> **Adjustment 3 (Justified):**
> - Define `xxl` in `sase-research-artifacts/default_config.yml` as `(claude/claude-fable-5@xhigh | agy/gemini-4-carbon-high) || codex/gpt-6.3-astra@xhigh` (bucket `researchers`), and add `"agy/gemini-4-carbon-*"` to `sase`'s `escalation.top_models`.
> - Keep `research_swarm.md`'s public `lead_model` default at `@xl` (alongside `linker_model: "@xl"` and `plan_model: "@xl"`), and opt into `@xxl` in Bryan's `rsa` snippet: `#research_swarm(lead_model=@xxl,gemini=true,image=true,image_model=codex/gpt-6.3-astra):: $1`.
> - Drop Grok from `sase-research-artifacts`'s `@image` alias and `chezmoi`'s `astra_or_grok`/`opus_or_grok`, remove the broken `gemini-3.8-flash-high` fallback advice in `research_swarm.md`, and keep `GrokProvider` + `grok=true` working on demand.

---

### Requirement 4: "The size aliases should be renamed to `@xs`, `@s`, ..., `@xl`!"

**Critique:** **Good idea, worth doing now** — especially because it unblocks `^require-size-model-aliases` cleanly.

Why it works well in SASE's architecture:

- **Decouples two genuinely distinct concepts:** Bead/tale/phase sizes (`xsmall`, `small`, `medium`, `large`, `xlarge`) stay unchanged in SQLite (`PhaseSizeWire` in `sase-core/crates/sase_core/src/bead/schema.rs` and `wire.rs`) and plan frontmatter (`plan/validate.rs`), where they control *scope and plan-first routing*. Built-in model aliases (`@xs`, `@s`, `@m`, `@l`, `@xl`) represent *model capability tiers*. `sase-core`'s `model_route::public_size_alias()` is already the single choke point mapping `PhaseSizeWire → "@<alias>"`.
- **Works cleanly with `=` shortcut completion:** Verified in `sase-core/crates/sase_core/src/editor/model_alias_shortcut.rs:696-748` and `model_completion.rs:125-139`. There is no minimum query length on `=alias` shortcuts, and implicit aliases appear first in catalog order (`_model_completion_catalog.py:77-94`). Typing `=s` matches `@s` first, `=m` matches `@m` first, `=l` matches `@l` first, `=xs` matches `@xs`, `=xl` matches `@xl`, and `=xxl` matches `@xxl`.

#### Blast radius & non-obvious pitfalls of the rename

The rename is **significantly wider** than a config-only tweak and must be planned as a coordinated breaking migration (very similar in shape to commit `2fcca46eb3`, epic `sase-mf`):

| Surface | Concrete impact verified in codebase |
| --- | --- |
| `sase-core` (breaking `feat!:` bump, e.g. `0.45.0`) | `crates/sase_core/src/model_route.rs`: `PUBLIC_SIZE_ALIAS_NAMES` must decouple from `PhaseSizeWire::NAMES` (`["xs","s","m","l","xl"]` vs `["xsmall",...,"xlarge"]`); `PUBLIC_SIZE_ALIASES` and `public_size_alias()` return `"@xs"`..`"@xl"`. Must bump minor version via `feat!:` per `sase-core/AGENTS.md` because returning `"@l"` to older `sase` breaks resolution. Also decide `parse_phase_size_name` input rules: accept `PhaseSizeWire` names (`"large"`, etc.) and optionally `"@l"`/`"l"`, while clearly specifying whether retired `"@large"` is rejected. |
| `sase` Python source (`28` files) | `models.yml`, `model_alias_policy.py` (`BUILTIN_MODEL_ALIAS_NAMES` + retired constants), `model_policy.py` (`_POLICY_ALIAS_ORDER`), `model_launch_settings.py` (`@l`/`@l`/`@xl`), `alias_view.py`, `default_config.yml`, `sase.schema.json`, `config/escalation.py`, `agent/hijack/config.py`, plus hardcoded fallbacks in `escalation_voluntary.py:271`, `_escalation_stage_questions.py:286`, `_escalation_stage_plans.py:329`, `strand_escalation_launch.py:85`, `stranded_resolve.py:55`, `stranded_resolve_modal.py:282`, `plan_direct_approval_placement.py:208`. |
| Persisted machine state | `~/.sase/llm_lb.json` (`load_balancing.py:51-74`) and `~/.sase/llm_override.json` (`temporary_override_state.py:49-71`) must map `xsmall→xs`, `small→s`, `medium→m`, `large→l`, `xlarge→xl` on read (and update older `*_worker`/`smart`/`cheap` migration targets to point directly to `xs`..`xl`). |
| **Doctor & silent escalation fail-open gap (CRITICAL)** | Today `doctor/checks_config_model_aliases.py` only inspects `llm_provider.model_aliases`. If a user configured `escalation.floors.question: "@xlarge"`, `escalation.ladder: ["@xsmall", ...]`, `agent_hijack.escalation_ladder: ["@large", "@xlarge"]`, or `llm_provider.default_model: "@large"`, `capability_rung/decision.rs:161-166` returns **`FailOpen("unknown floor @xlarge")`** — silently disabling escalation floors! Extend `sase doctor` to warn on retired alias names in *all* of those config paths too. |
| Runtime migration hints | Add explicit retired-alias diagnostics in `checks_config_model_aliases.py`, `checks_config_common.py`, and `model_validity/classifier.rs` / `_directive_values.py` so typing `%m:@xlarge` tells the user `"@xlarge was renamed to @xl"`. |
| Alias history continuity | `src/sase/llm_provider/alias_history.py` queries the agent artifact index by exact alias string. After renaming, `,m` history for `@xl` starts empty (older runs recorded `model_alias: "xlarge"`). Accept clean break (consistent with `2fcca46eb3`) and document it, rather than complicating the Rust index query. |
| Skills, memory, & templates | `src/sase/macros/skills/sase_monitor.md:76` (`--model '@small'` → `'@s'`) deploys across all 7 provider skill directories via `sase skill init`. `src/sase/main/init_memory/templates/memory-sase-sizes.template.md` and `sase/memory/sase_sizes.md` (plus `chezmoi/sase/memory/sase_sizes.md` and other projects on next `sase memory init`) must update. Governing decisions `decisions:size-alias-effort-ladder` and `decisions:below-floor-strands-escalate` need updates/supersession via `/sase_memory_write`. |
| Tests & visual goldens | `205` test files in `sase`, `tests/_model_alias_defaults_fixture.py`, plus ACE visual PNG goldens (Models panel, alias completion, override indicators, and top-bar `← @large` → `← @l` pill snapshots — commit `0f63a62ab` regenerated 152 pill-only goldens during `sase-mf.4`). |
| Docs (`29` files) | `tools/render_model_docs` regenerates the `models.md` / `agy.md` tables via `just fix`; remaining prose across `docs/reference/` and `docs/reference/upgrading/providers.md` needs a targeted sweep. |
| `sase-research-artifacts` CI floor | `pyproject.toml` (`sase>=0.18.0`), `.github/workflows/publish.yml:171` (smoke-tests against `sase==0.18.0`), and `tests/test_ci_install_contract.py` MUST bump to the newly published `sase` release (e.g. `sase>=0.20.0`) *after* `sase` publishes, before switching `research_swarm.md` defaults from `@xlarge` to `@xl`. |
| `chezmoi` & `sase-nvim` | `chezmoi`: `repr`/`work` snippets (`@xlarge` → `@xl`), `sase skill init`, `sase memory init`, `chezmoi update -a --force`. `sase-nvim`: optional README example update (`@large` → `@l`; its Lua smoke test uses a synthetic custom fixture so nothing breaks). `sase-bob`: confirmed zero size-alias references. |

#### Clean breaking cutover vs. `sunset` feature flag (`sase_flags.md`)

`sase_flags.md` requires a `sunset` feature flag whenever a deprecated or backward-compatible runtime branch is kept reachable while callers migrate. Notice the two valid designs:

- **Option 1 (Recommended — Clean `feat!:` cutover, no runtime compat branch):** Follow the exact precedent of commit `2fcca46eb3` (`feat!: replace role model aliases with size launch settings`). Ship only `xs`–`xl`, automatically remap persisted machine state (`llm_lb.json`, `llm_override.json`), and surface loud migration errors/hints in `sase doctor` and prompt validation. Because no deprecated runtime resolution branch is kept in code, no `sunset` flag is needed and Rust/Python stay clean.
- **Option 2 (Temporary `sunset` flag `legacy_size_alias_names`):** Only worth doing if you want an emergency escape hatch (`feature_flags.legacy_size_alias_names: false`) to make `@xsmall`–`@xlarge` resolve again during a multi-week transition across external machines/projects. Given `sunset` defaults *on* anyway (meaning old names already fail unless a user explicitly toggles the flag off), Option 1's clean cutover + explicit rename hints is strictly lower complexity for a pre-1.0 (`0.19.0 → 0.20.0`) release.

> **Adjustment 4 (Justified):** Pair the clean `feat!:` rename cutover with (a) `sase doctor` checks covering `llm_provider.{default,epic_lander,big_epic_lander}_model`, `escalation.floors.*`, `escalation.ladder`, and `agent_hijack.escalation_ladder`, and (b) explicit retired-name hints (`@xlarge` → `@xl`) in directive/model validation.

---

## Summary of all justified adjustments to `^gem-over-grok`

| # | Original requirement | Justified adjustment | Why |
| --- | --- | --- | --- |
| 1 | Use Gemini Neon instead of Grok in default size aliases | Use **Neon** on `@xl`/`@l` and **Hydrogen** on `@m`/`@s`/`@xs`; also fix `agy.tiers` (`gemini-4-hydrogen-{high,low}`), remove stale Hydrogen advisory, catalog `gemini-4-carbon-{high,medium,low}`, and add `"carbon"` to `short_model_name()` | `gemini-3.8-flash-*` is Enterprise-only/rejected; Neon at `low` violates `decisions:size-alias-effort-ladder` & wastes quota; Hydrogen is all-plans and matches Sonnet/Luna |
| 2 | `@xl` pool round-robins between Opus and Neon | Use **`(claude/opus@xhigh \| agy/gemini-4-neon-xhigh) \|\| codex/gpt-6.3-astra@xhigh`** | Preserves exact 50/50 Opus↔Neon rotation while protecting Codex-only users, same-provider escalation, and `@l` effort descent |
| 3 | `sase-research-artifacts` defines `@xxl` (Fable + Carbon) and uses it for final/consolidator | Use exact slug **`agy/gemini-4-carbon-high`** (no `xhigh`, no `@effort`), concrete tail **`\|\| codex/gpt-6.3-astra@xhigh`** (no nested `@xl`), add `"agy/gemini-4-carbon-*"` to `escalation.top_models`, and keep `#research_swarm`'s public `lead_model` default at `@xl` while opting in via `rsa` (`lead_model=@xxl`) | Prevents `agy` errors, nested-selector rejection, Carbon escalation downgrades, and breaking public plugin users before Carbon is benchmarked as a swarm lead |
| 4 | Grok stays available, disabled by default (update `rsa`) | Also remove `grok/grok-4.6@xhigh` from `sase-research-artifacts`'s `@image`, drop `astra_or_grok`/`opus_or_grok` and dead Flash macros from `chezmoi`, remove the broken `gemini-3.8-flash-high` hint from `research_swarm.md`, and bump optional `grok_model` to `grok-4.7@xhigh` | `research_swarm.md` already defaults `grok: false`; the actual active Grok leaks live in `@image` and `chezmoi` |
| 5 | Rename size aliases to `@xs`..`@xl` | Extend `model_policy.py` to validate slug-baked `agy` effort descent; expand `sase doctor` to check `escalation.*`/`agent_hijack.*`/`llm_provider.*_model`; follow strict 4-repo release order (`sase-core` → `sase` → `sase-research-artifacts` → `chezmoi`) | Prevents silent `agy` ladder drift, silent `FailOpen` on unmigrated escalation floors, and `sase-research-artifacts` CI smoke failures |

---

## Recommended solution

### Target alias definitions

#### 1. `sase`: `src/sase/llm_provider/models.yml`

Catalog updates under `providers.agy`:
- Add `gemini-4-carbon-high`, `gemini-4-carbon-medium`, `gemini-4-carbon-low` with `short_aliases` (`carbon4h`, `carbon4m`, `carbon4l`) and `info` advisories (`needs Google AI Pro or Ultra`).
- Remove the obsolete paid-Pro advisories on `gemini-4-hydrogen-{xhigh,high,medium,low}` (Hydrogen is now all-plans).
- Move `providers.agy.tiers` from broken `gemini-3.8-flash-{high,low}` to:
  ```yaml
  tiers:
    large: gemini-4-hydrogen-high
    small: gemini-4-hydrogen-low
  ```
- *(Optional follow-up, not blocking)*: also refresh `models.yml` with `gemini-pro-orchestrator*` and `claude-{opus,sonnet}-5-5-*` and mark `gemini-3.8-flash-*`/`gemini-4-argon-*` as Enterprise-only.

Shipped size aliases in `models.yml`:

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

Verify every invariant from `decisions:size-alias-effort-ladder` against this table:
- **Claude:** `opus` (`@xl` xhigh → `@l` high); `sonnet` (`@m` xhigh → `@s` high); `haiku-5-5` (`@xs` xhigh). Valid.
- **Gemini (`agy`):** `gemini-4-neon` (`@xl` xhigh → `@l` high); `gemini-4-hydrogen` (`@m` xhigh → `@s` high → `@xs` medium). Valid (and enforceable once `model_policy.py` parses `agy` slug suffixes!).
- **Codex:** `gpt-6.3-astra` (non-primary `||` tail in `@xl`, so first primary appearance is `@l` xhigh); `gpt-6-luna` (`@m` xhigh → `@s` high → `@xs` medium). Valid.
- **Muse:** `muse-spark-1.3-contributor` (`@m` xhigh → `@s` high → `@xs` medium). Valid.
- **Provider redundancy:** Every alias reaches 3–4 providers. Valid.

Scalar & escalation defaults in `src/sase/default_config.yml` (and Python/schema mirrors):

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
  top_models: ["claude/claude-fable-*", "agy/gemini-4-carbon-*"]

llm_provider:
  default_model: "@l"
  epic_lander_model: "@l"
  big_epic_lander_model: "@xl"
```

#### 2. `sase-research-artifacts`: `src/sase_research_artifacts/default_config.yml` & `xprompts/research_swarm.md`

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

In `xprompts/research_swarm.md` (and `research_plan.md`):
- Update `lead_model`, `linker_model`, and `plan_model` defaults from `"@xlarge"` to `"@xl"` (keeping `grok: false`, `gemini: false`).
- Update `grok_model` default from `"grok/grok-4.6@xhigh"` to `"grok/grok-4.7@xhigh"`.
- Remove the `gemini-3.8-flash-high` fallback advice from `gemini_model`'s description.

#### 3. `chezmoi`: `home/dot_config/sase/sase.yml`

- Update `ace.snippets`:
  - `rsa`: `#research_swarm(lead_model=@xxl,gemini=true,image=true,image_model=codex/gpt-6.3-astra):: $1`
  - `repr`: `... #research %m:@xl %q(1.5x,w=0.3) $1`
  - `work`: `Can you help me complete the work associated with $1? #plan %m:@xl $2`
- Remove `llm_provider.model_aliases.custom.astra_or_grok` and `opus_or_grok` (or retarget if any external script still cites them).
- Update dead `m_agy`, `m_agy_pro`, `m_agy_pro_flash`, and `m_swarm` macros to `agy/gemini-4-hydrogen-high` / `agy/gemini-4-neon-xhigh`.

---

### Sequenced cross-repo execution plan

Because `sase` pins `sase-core-rs==0.44.2` and `sase-research-artifacts` smoke-tests against its published minimum `sase` version, execute in four ordered phases:

1. **Phase 1 — `sase-core` (`feat!:` → `0.45.0`):**
   - Update `crates/sase_core/src/model_route.rs`: decouple `PUBLIC_SIZE_ALIAS_NAMES` (`["xs", "s", "m", "l", "xl"]`) and `PUBLIC_SIZE_ALIASES` (`["@xs", "@s", "@m", "@l", "@xl"]`) from `PhaseSizeWire::NAMES`; map `PhaseSizeWire` → `"@xs"`..`"@xl"` in `public_size_alias()`; keep `PhaseSizeWire` SQLite/plan values (`xsmall`..`xlarge`) unchanged.
   - Update `crates/sase_core_py/src/provider_policy/` and Rust test suites (`model_route`, `capability_rung`, `agent_hijack`, `editor`, `sase_macro_lsp`).
   - Pass `sase tool run check` and release `sase-core-rs 0.45.0`.
2. **Phase 2 — `sase` (`feat!:` → `0.20.0`):**
   - Ratchet `sase-core-revision.txt` and `pyproject.toml` (`sase-core-rs==0.45.0`).
   - Update `models.yml` (Carbon catalog, Hydrogen advisory/tier fix, `@xs`–`@xl` pools), `_agent_list_helpers.py` (`"carbon"`), `model_policy.py` (`_POLICY_ALIAS_ORDER` + slug-baked `agy` effort-descent validation), `model_alias_policy.py`, `model_launch_settings.py`, `alias_view.py`, `default_config.yml`, `sase.schema.json`, `config/escalation.py` (with `"agy/gemini-4-carbon-*"` in `top_models`), `agent/hijack/config.py`, and the 7 hardcoded fallback call sites.
   - Add state migrations (`load_balancing.py`, `temporary_override_state.py`), retired-alias doctor checks (`checks_config_model_aliases.py`, `checks_config_common.py`, plus new checks covering `llm_provider.*_model`, `escalation.*`, and `agent_hijack.escalation_ladder`), and retired-alias runtime hints.
   - Update `src/sase/macros/skills/sase_monitor.md`, `src/sase/main/init_memory/templates/memory-sase-sizes.template.md`, docs (`just fix` for `render_model_docs` + prose + `upgrading/providers.md`), unit tests, and affected ACE PNG goldens (regenerating only genuine `@large`→`@l` / Models-panel diffs).
   - Via `/sase_memory_write` (user-approved): update `sase/memory/sase_sizes.md` and supersede/amend `decisions:size-alias-effort-ladder` (to cover `@xl`→`@xs`, `(Opus | Neon) || Astra`, and `agy` slug-effort descent) and note `@xl` in `decisions:below-floor-strands-escalate`.
   - Pass `just check` and publish `sase 0.20.0`.
3. **Phase 3 — `sase-research-artifacts` (`feat:` → `0.4.0`):**
   - Bump `sase>=0.20.0` in `pyproject.toml`, `.github/workflows/publish.yml`, and `tests/test_ci_install_contract.py`.
   - Update `default_config.yml` (`@xxl` + drop Grok from `@image`), `xprompts/research_swarm.md` (`@xlarge` → `@xl`, `grok_model` → `grok-4.7@xhigh`, drop dead Flash fallback advice), `xprompts/research_plan.md`, `AGENTS.md`, and tests.
   - Pass `sase tool run check` and publish `sase-research-artifacts 0.4.0`.
4. **Phase 4 — `chezmoi` (+ optional `sase-nvim` README polish):**
   - Update `home/dot_config/sase/sase.yml` (`rsa`, `repr`, `work`, drop `*_or_grok`, fix `m_agy*`/`m_swarm`).
   - Run `sase skill init` and `sase memory init`, commit, and run `chezmoi update -a --force`.
   - Verify live with `sase doctor -C config.model_aliases -C llm.model_advisory`.
   - Follow up with `^require-size-model-aliases` (now cleanly unblocked on the final `@xs`–`@xl` contract) and evaluate Carbon's performance as a consolidator after ~10–15 `rsa` swarms before considering `@xxl` as `#research_swarm`'s public default.

### Open judgment calls for Bryan (with recommended defaults)

1. **`#research_swarm` public `lead_model` default:** Keep at `@xl` and opt into `@xxl` via `rsa` (**recommended**), vs. immediately defaulting `#research_swarm` `lead_model` to `@xxl` (faster for personal use, breaks non-Fable / Free-`agy` public users).
2. **Name of the Fable/Carbon alias in `sase-research-artifacts`:** `@xxl` as requested (**recommended** if you want to use `%m:@xxl` manually outside swarms too), vs. `@lead` (more consistent with `@image`/`@audio` in the `researchers` bucket and avoids looking like a 6th built-in size alias).
3. **`@m` Gemini model:** `agy/gemini-4-hydrogen-xhigh` (**recommended** — half the quota cost, all-plans compatible, matches Sonnet/Luna tiering), vs. `agy/gemini-4-neon-medium` (stronger on hard `@m` work at higher Ultra quota cost and paid-plan gating).
