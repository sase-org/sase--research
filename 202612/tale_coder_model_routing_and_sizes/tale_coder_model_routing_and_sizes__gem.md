# Research: Allowing `large` / `xlarge` Tales and Explicit Tale Coder Models (`^allow-l-and-xl-tales`)

**Date:** 2026-12-18  
**Task:** `^allow-l-and-xl-tales` in `~/bob/sase.md`  
**Governing Decisions Consulted:** `decisions:size-alias-effort-ladder`, `decisions:below-floor-strands-escalate`, `decisions:escalation-floors`, `decisions:rust-core-required`, `decisions:corpus-before-mechanism`

---

## Executive Summary

Investigating `^allow-l-and-xl-tales` across `sase`, `sase-core`, `sase-telegram`, and the committed plan archive (`202608`–`202612`, 2,523 plans) uncovered an unexpected finding that changes the best path forward:

1. **Explicit `model:` on tales is already accepted, validated, and documented — and silently ignored at runtime.** `sase-core` (`crates/sase_core/src/plan/validate.rs`), `sase plan validate --explain`, `sase/memory/sase_sizes.md`, and `docs/reference/work-units/plan-format.md` all already define top-level `model:` on tales as *"Model for the tale's coder follow-up."* However, `validated_tale_followup_model_directive()` in `src/sase/tale_followup_routing.py:31` hardcodes `phase_model_directive_value(None, size=plan.size)`, silently dropping `plan.model` on every approval path (in-process accept, plan gate turn, direct CLI approval, and TUI `ApproveOptionsModal`). Two real committed tales (`plan:202608/simplify_ci_watch.md` and `plan:202609/sase_14y_2_takeover.md`) already hit this bug.
2. **Allowing `size: large | xlarge` on tales is a conceptual mistake — and strictly less capable than fixing `model:`.** Today `sase_sizes.md` has one crisp, universal rule across SASE: `xsmall | small | medium` means direct implementation (commit-expected, no `#plan`), while `large | xlarge` means plan-first handoff (injects `#plan`, unstamped for commits). Widening tale `size` to `large | xlarge` fractures that invariant, invites unrequested size inflation on a *required* field, still fails to guarantee Opus (since `@xlarge` is a multi-provider pool `(claude/opus@xhigh | agy/gemini-4-neon-xhigh) || codex/gpt-6.3-astra@xhigh`), and cannot express `@xxlarge` / `claude/claude-fable-5`. Meanwhile, 12 direct-execution epic phases in `202612/` already prove the cleaner pattern in production: keep `size: small | medium` for direct execution and set `model: "@xlarge"` or `model: claude/claude-fable-5`.

**Recommended solution:** **Fix and surface explicit `model:` on tales (plus three latent directive-formatting/display/validation bugs), and drop/defer widening tale `size` to `large | xlarge`.** This ships entirely in `sase` (no `sase-core` release or wire bump), satisfies Bryan's exact motivating workflow (*"have an Opus (xlarge) agent write a plan that launches an Opus coder"*), handles `@large`, `@xlarge`, and `@xxlarge` pools too, and preserves the clean universal meaning of SASE sizes. If Bryan still wants `size: large | xlarge` on tales for ergonomic reasons, a complete fallback blueprint for both `sase-core` and `sase` is included at the end.

---

## 1. Current State & Root Cause Analysis

### 1.1 The Task Requirements (`~/bob/sase.md:172-175`)

- **Main requirement (2026-12-17 19:31):** *"Start allowing tales to have a size of large or xlarge if I ask for it!"*
- **Motivating note (2026-12-18 07:27):** *"This way, for example, I can have an Opus (xlarge) agent write a plan that launches an Opus coder."*
- **Sub-requirement (2026-12-18 07:50):** *"We should also allow tales to specify the model that should be used explicitly (like we do for epic phases)."*

Adjacent context from `~/bob/sase.md` reinforces the mental model:
- `^fix-bad-no-commit` (2026-12-17 15:40): *"Only xsmall, small, and medium epic phases should require commits, since large/xlarge phases propose tales/epics."*
- `^rename-xxl-xxlarge` and canceled `@xl` rename note (2026-12-18 07:04): Bryan explicitly notes that model aliases (`@xlarge`, `@xxlarge`) and SASE sizes are *"a related, but different concept."*

### 1.2 Why Tales Cannot Currently Reach Flagship Models

Under `src/sase/llm_provider/models.yml:364-390` (governed by `decisions:size-alias-effort-ladder`), the five built-in size aliases split sharply between `@medium` and `@large`:

| Size / Alias | Shipped Target Pool (`models.yml`) | Tier |
|---|---|---|
| `@xsmall` | `claude/claude-haiku-5-5@xhigh \| codex/gpt-6-luna@medium \| agy/gemini-4-hydrogen-medium \| muse/muse-spark-1.3-contributor@medium` | Fast / lightweight |
| `@small` | `claude/sonnet@high \| codex/gpt-6-luna@high \| agy/gemini-4-hydrogen-high \| grok/grok-4.6@high \| muse/muse-spark-1.3-contributor@high` | Mid-tier |
| `@medium` | `claude/sonnet@xhigh \| codex/gpt-6-luna@xhigh \| agy/gemini-4-hydrogen-xhigh \| grok/grok-4.6@xhigh \| muse/muse-spark-1.3-contributor@xhigh` | Mid-tier max effort |
| `@large` | `claude/opus@high \| codex/gpt-6.3-astra@xhigh \| agy/gemini-4-neon-high` | Flagship |
| `@xlarge` | `(claude/opus@xhigh \| agy/gemini-4-neon-xhigh) \|\| codex/gpt-6.3-astra@xhigh` | Flagship max effort |

Flagship models (Opus, GPT-6.3-Astra, Gemini 4 Neon) exist **only** in `@large` and `@xlarge`, and ultra-tier models (Claude Fable 5, Gemini 4 Carbon) live above `@xlarge` (`@xxl` / future `@xxlarge`). Today, a tale plan has **no working frontmatter path** to reach any of them:

1. **Path 1 (`size: large | xlarge`) is hard-blocked in Rust.**
   Epic `sase-il` / `sase-il.7` (`sase-core` commit `f2c28e7c`) intentionally locked `validate_tale_size` in `crates/sase_core/src/plan/validate.rs:870-935` so that:
   - `Authoring` and `Archived` modes reject `large` and `xlarge` with error `tale-size-invalid` (*"a tale is work one follow-up agent implements directly, and `large` or `xlarge` work belongs in an epic plan"*).
   - `Launch` mode **normalizes `large` and `xlarge` down to `medium`** with a warning (`validate.rs:910-924`).
2. **Path 2 (`model: ...`) is silently broken in Python.**
   In `crates/sase_core/src/plan/validate.rs`, `model` is already a shared `COMMON_FIELDS` property (line 28), documented in `plan_frontmatter_schema("tale")` as `"Model for the tale's coder follow-up."` (line 283), validated via `validate_model_value` (line 619), and returned in `ValidatedPlanWire.model` (line 163) and Python `_ValidatedPlan.model` (`src/sase/sdd/plan_validate.py:109`). Both `src/sase/main/plan_explain.py:58-59` and `sase/memory/sase_sizes.md:13,33-34` explicitly tell planners that `model:` works on tales and overrides size-derived routing.

   Yet the single shared routing choke point, `validated_tale_followup_model_directive()` in `src/sase/tale_followup_routing.py:14-31`, ignores `plan.model`:

   ```python
   validation = require_plan_approval_validation(Path(plan_file).expanduser(), "tale")
   plan = validation.plan
   if plan is None or not plan.size:
       raise _TaleFollowupRoutingError(...)

   from sase.bead.work import phase_model_directive_value

   return phase_model_directive_value(None, size=plan.size)  # <-- drops plan.model!
   ```

   Every tale approval and preview path funnels through this function:
   - In-process accepted plan: `src/sase/axe/run_agent_exec_plan_accept_models.py:45`
   - Plan gate turn follow-up: `src/sase/plan_gate_turn/followup.py:205` → `prepare_accepted_plan_successor`
   - Direct gateless CLI approval: `src/sase/main/plan_direct_approval_placement.py:206`
   - ACE TUI custom approval preview: `src/sase/ace/tui/modals/approve_options_modal.py:37`

```mermaid
---
title: "How does an approved tale choose its coder model?"
accTitle: "Approved tale coder model routing"
accDescr: "Decision flowchart showing tale coder model precedence across custom prompt directives, approval picker overrides, frontmatter model (currently dropped), and size-derived aliases."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Custom prompt %model?**`"}}
  Q2{{"`**Approval picker model?**`"}}
  Q3{{"`**Frontmatter model set?**`"}}
  USE_PROMPT["`**Use custom prompt %model**<br/>Highest precedence`"]
  USE_PICKER["`**Use approval coder_model**<br/>TUI picker or CLI --model`"]
  DROPPED["`**Today: ignored (bug)**<br/>Passes None to router`"]
  USE_FM["`**Proposed: use plan.model**<br/>Opus, @xlarge, or @xxlarge`"]
  USE_SIZE["`**Route from plan.size**<br/>@xsmall, @small, or @medium`"]

  Q1 -->|Yes| USE_PROMPT
  Q1 -->|No| Q2
  Q2 -->|Yes| USE_PICKER
  Q2 -->|No| Q3
  Q3 -->|"Yes (today)"| DROPPED
  DROPPED -->|"falls back"| USE_SIZE
  Q3 -.->|"Yes (proposed)"| USE_FM
  Q3 -->|No| USE_SIZE

  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3

  class Q1,Q2,Q3 decision
  class USE_PROMPT,USE_PICKER,USE_FM,USE_SIZE outcome
  class USE_FM proposed
  class DROPPED risk
```

*Figure 1: Approved tale coder model resolution across in-process acceptance, plan gate turns, direct CLI approval, and TUI `ApproveOptionsModal`. Either branch converging on `Route from plan.size` ("any") falls through to size-derived routing. Today `validated_tale_followup_model_directive()` drops frontmatter `model:` and falls back to `plan.size`; wiring `plan.model` ahead of `plan.size` unlocks Opus, `@large`, `@xlarge`, and `@xxlarge` coders on every approval path.*

### 1.3 Empirical Evidence from the Committed Plans Corpus

Scanning every committed plan from the schema cutover through today (`202608`–`202612`, 2,523 files in `sase/repos/plans`; zero pre-`202608` tales carry a `size` field) yields three high-signal facts:

| Corpus Metric (`202608`–`202612`) | Count / Breakdown | Takeaway |
|---|---|---|
| Total plans | 1,694 tales (67.1%), 829 epics (32.9%) | Tales are the majority work unit |
| Tale `size` distribution | `medium`: 1,249 (73.7%), `small`: 437 (25.8%), `xsmall`: 8 (0.5%) | Nearly 3 in 4 tales already sit at the `medium` ceiling |
| Epic phase `size` distribution (4,333 phases) | `medium`: 3,041, `small`: 907, `large`: 343, `xsmall`: 24, `xlarge`: 18 | `large` / `xlarge` phases are 8.3% (planning handoffs) |
| Tales with frontmatter `model:` | **2** (`0.12%`): `202608/simplify_ci_watch.md` (`codex/gpt-5.6-sol`), `202609/sase_14y_2_takeover.md` (`opus`) | Real planners already authored tale `model:` expecting it to work — and were silently downgraded to `@medium` |
| Epic phases with explicit `model:` | **13** (`0.30%`): 11× `@xlarge`, 1× `claude/claude-fable-5`, 1× `claude/sonnet` | **12 of 13** were December 2026 direct-execution phases (`size: small\|medium` + `model: "@xlarge"` or `claude/claude-fable-5`) |
| Single-phase epics | 15 (`xsmall`: 1, `small`: 6, `medium`: 8; **0** `large`/`xlarge`) | Nobody is creating 1-phase epics solely to work around the tale size cap |

Two observations jump straight out of those numbers:

1. **The `model:` bug already bit production plans.** In `plan:202608/simplify_ci_watch.md`, the planner explicitly documented *"This tale therefore explicitly routes its implementation agent to `codex/gpt-5.6-sol`"* and set `model: codex/gpt-5.6-sol` in frontmatter — which validated cleanly and then did nothing.
2. **Optional `model:` does NOT suffer from LLM inflation, whereas required `size:` sits right against its ceiling.** Across 6,027 work units (4,333 epic phases + 1,694 tales), planners only added optional `model:` 15 times (0.25%), all intentional. By contrast, 73.7% of tales already pick the maximum allowed `size` (`medium`). Adding `large` and `xlarge` to the required `size:` field creates immediate upward pull whenever a single-agent task feels substantial.

---

## 2. Critique of the Proposed Plan

### 2.1 Is This a Good Idea? — Split Verdict

The task bundles two distinct changes with very different architectural profiles:

- **Part A — Supporting explicit `model:` on tales (like epic phases): Unconditionally YES.** It repairs a broken contract that is already specified in `validate.rs`, `plan_explain.py`, `sase_sizes.md`, and `plan-format.md`. It is strictly more expressive than `size: large | xlarge` and aligns tales with epic phases.
- **Part B — Allowing `size: large | xlarge` on tales ("if I ask for it"): Skeptical — Recommend AGAINST (or defer).** Once Part A works, Part B adds architectural contradictions and enforcement problems while solving almost no real use case that Part A does not already solve better.

### 2.2 Four Concrete Problems with Allowing `size: large | xlarge` on Tales

#### Problem 1: It fractures the unified meaning of `large` and `xlarge` across SASE

Today, SASE's five-step size scale has one clean partition across every work unit:

| Work Unit | `xsmall` / `small` / `medium` | `large` / `xlarge` | Explicit `model:` |
|---|---|---|---|
| **Task bead** (`work_prompt.py:97`) | Direct worker, commit-expected | Injects `#plan`, unstamped | Overrides model |
| **Epic phase** (`work_prompt.py:217`, `validate.rs:1072`) | Direct worker, commit-expected (`expect_commit` honored) | Injects `#plan`, unstamped (`expect_commit` ignored with warning) | Overrides model (proven in `202612` epics with `size: medium` + `model: "@xlarge"`) |
| **Tale plan (today + Part A)** | Direct coder, commit-expected (`expect_commit` honored) | Invalid — tales are already post-plan | Overrides coder model |
| **Tale plan (with Part B)** | Direct coder, commit-expected | **Direct coder, commit-expected (NO `#plan`!)** | Overrides coder model |

Under Part B, `size: large` and `size: xlarge` mean **opposite things** depending on context: *"do not implement directly, run `#plan`, no commit expected"* on task beads and epic phases, versus *"implement directly, no `#plan`, commit expected, honor `expect_commit: false`"* on tales. Every explanation in `sase_sizes.md`, `/sase_plan`, `plan_explain.py`, and `plan-format.md` must then carry caveats explaining why `large`/`xlarge` does not mean `#plan` on tales.

#### Problem 2: `size: xlarge` does not actually satisfy Bryan's own motivating example

Bryan's note states: *"This way, for example, I can have an Opus (xlarge) agent write a plan that launches an Opus coder."*

- Under `decisions:size-alias-effort-ladder` and `src/sase/llm_provider/models.yml:386-390`, `@xlarge` is `(claude/opus@xhigh | agy/gemini-4-neon-xhigh) || codex/gpt-6.3-astra@xhigh` — a load-balanced multi-provider pool. Setting `size: xlarge` on a tale therefore routes ~50% of runs to Gemini 4 Neon, **not** Opus.
- Conversely, if Bryan wants an Opus coder, `model: claude/opus@xhigh` (or `model: claude/opus`) hits Opus deterministically. If he wants the `@xlarge` pool, `model: "@xlarge"` hits the pool deterministically. And if he wants Claude Fable 5 / Gemini 4 Carbon (`@xxl` / future `@xxlarge`), `model: "@xxlarge"` or `model: claude/claude-fable-5` works immediately — whereas `size:` has no `xxlarge` tier at all.

#### Problem 3: The *"if I ask for it!"* guard has no clean implementation for `size:`

Bryan deliberately added *"if I ask for it!"* to prevent planners from routinely inflating tales to `large`/`xlarge` and burning Opus/Neon quota (especially under `%auto` / `%auto:tale` and `autonomy.roles.epic_phase: standard`, where approved tales launch coders with zero human review). Enforcing that guard for `size:` leaves three awkward choices:

1. **Soft prompt guidance only (`sase_sizes.md` / `/sase_plan`):** Weak on a *required* field where 73.7% of tales already choose the ceiling (`medium`). Whenever a single-agent plan touches several files, an LLM naturally classifies it as `large`.
2. **Mechanical human-quote verification (like memory decisions' `requested:` via `src/sase/sdd/plan_human_text.py` + `plan_decision_quote_match`):** Heavy and brittle for a single turn's model choice:
   - Fails closed on `large` epic phases proposing a tale (their `prompt_origin` is `"generated"`, not `"typed"`, so `human_authored_texts()` returns `()`, requiring a second epic-inheritance layer).
   - Fails or forces awkward quoting when the user asks via `%m:opus` or paraphrases rather than writing a verbatim quote.
   - Fails to guarantee semantic consent (substring matchers verify string presence, not intent).
   - Adds a new frontmatter field (`size_requested:`?), Rust wire/validation/archived-mode plumbing, and `validate_committed_plans` complexity — disproportionate to the blast radius compared to memory mutations, which permanently alter every future agent's instructions (`decisions:corpus-before-mechanism` spirit).
3. **Park `large`/`xlarge` tales out of `%auto`:** Breaks Bryan's hands-free `+sase %auto %m:opus #plan ...` workflow, which is one of the main reasons to put routing in frontmatter rather than using the approval modal's `m` picker.

By contrast, **optional `model:` already achieves 99.7%+ discipline with zero mechanical quote machinery** (only 15 uses across 6,027 plans/phases), because omitting an optional field is the zero-effort default.

#### Problem 4: Cross-repo release friction (`decisions:rust-core-required`)

- Allowing `size: large | xlarge` requires modifying `sase-core/crates/sase_core/src/plan/validate.rs` (including **removing** the `Launch`-mode downgrade of `large`/`xlarge` to `medium` at lines 910–924), releasing a new `sase-core-rs` wheel, ratcheting `sase-core-revision.txt` and `pyproject.toml`, updating `src/sase/main/plan_show_render.py` (`_AUTHORED_TALE_SIZES`), regenerating `sase/memory/sase_sizes.md` via `sase memory init`, redeploying the generated `/sase_plan` skill, and rewriting 7 reference docs.
- Fixing explicit `model:` on tales requires **zero `sase-core` changes** — `sase-core` already validates and returns `plan.model` in `ValidatedPlanWire`!

### 2.3 Steelmanning the Counterargument (When You Might Still Want `size: large | xlarge`)

To be fair, there are two legitimate reasons Bryan might still want `size: large | xlarge` on tales even after seeing the above:

1. **Natural prompt ergonomics:** If Bryan types *"make this an xlarge tale"*, `size: xlarge` feels direct, whereas `size: medium` + `model: "@xlarge"` requires the planner to translate "xlarge tale" into two fields. (Mitigation: a single explicit sentence in `sase_sizes.md` and `plan_explain.py` — *"To route a tale coder to `@large`, `@xlarge`, `@xxlarge`, or a specific model when asked, keep `size: xsmall | small | medium` and set `model:`"* — makes that translation automatic, just as epic planners already did 11 times in `202612/`.)
2. **Conceptual fit for hard single-agent tasks:** Some changes genuinely need flagship reasoning yet cannot be cleanly split into multi-agent epic phases. Labeling such a tale `size: medium` + `model: "@xlarge"` separates *scope* (`medium` = single-agent direct implementation) from *model capability* (`@xlarge`), which is actually more accurate once you read `size` as workflow scope — and matches Bryan's own remark in `~/bob/sase.md:840` that model aliases and SASE sizes are *"a related, but different concept."*

### 2.4 Why Automatic Planner-Model Inheritance Would Be a Bad Alternative

A tempting third approach is *"if the user launched the planner with `%m:opus`, automatically inherit `opus` for the tale coder."* **Do not do this.** SASE's entire cost model (`default_model: "@large"`, `escalation.floors.tale_plan: "@large"`, `sase_sizes.md`) intentionally uses strong models to *plan* and cheaper `@xsmall`/`@small`/`@medium` models to *implement* approved tales. Making the coder inherit the planner's model by default would silently multiply coding costs across routine work. Escalating the coder model must remain an explicit opt-in via frontmatter `model:` (or approval-time `--model` / picker).

---

## 3. Hidden Edge Cases & Latent Bugs Found in the Codebase

Whichever option Bryan chooses, our code trace exposed **five concrete gaps** along the tale `model:` and escalation paths that must be addressed for a clean implementation:

### 3.1 Top-Level `model:` Is Invisible in Plan Displays and Review Headers

- `PlanDisplay` / `PlanFileMetadata` (`src/sase/sdd/_plan_display_models.py`, `_plan_display_loading.py`, `_plan_display_rendering.py`) displays `Title`, `Goal`, `Size`, and `Path` for tales, and renders `· model <m>` on epic phases — **but does not carry or render top-level `model:` at all.**
- `sase plan show` (`src/sase/main/plan_show_render.py:213-233`) inherits `plan_field_rows` and therefore also omits `model:` from `PROPERTIES`.
- `PlanApprovalModal` (`src/sase/ace/tui/modals/plan_approval_modal_view.py`) shows the *planner's* model in its title badge and does not show the tale's effective coder model in its header/verdict line (you only see the resolved follow-up model if you press `c` to open `ApproveOptionsModal`, or read raw YAML frontmatter).
- `render_gate_approval_dry_run` (`src/sase/main/plan_approve_render.py:88-107`) omits the resolved coder model (unlike `render_direct_approval_dry_run`, which prints `%model:<directive>`).
- *Good news:* Telegram (`sase-telegram/src/sase_telegram/formatting.py:631`) renders all frontmatter keys via `_ordered_plan_properties()`, so `model` is already visible in Telegram review messages.

**Why this matters:** Making frontmatter `model:` prominently visible in `PlanDisplay`, `sase plan show`, and `PlanApprovalModal` is the best zero-friction defense against accidental or unrequested model overrides during human review.

### 3.2 Space-Containing Compound Model Expressions Break Bare `%model:`

`validate_model_value` allows arbitrary `%model` expressions, including pools and fallbacks with spaces (e.g., `"claude/opus@xhigh | agy/gemini-4-neon-xhigh"`). Yet three follow-up emitters interpolate bare `%model:{directive}`:
- `src/sase/axe/run_agent_exec_plan_accept_models.py:49,73` (`f"%model:{directive}\n"`)
- `src/sase/main/plan_direct_approval_prompt.py:30` (`f"%model:{model_directive}"`)
- `src/sase/bead/work_prompt.py:196,235` (`f"%model:{model_value}"`, `f"%m:{...}"` at line 94)

Without quoting, the directive parser stops at the first space. `src/sase/macro/_directive_edit_model.py:20-23` already implements the canonical rule:

```python
if any(char.isspace() or char in ",()=" for char in model):
    replacement = f"%model({format_directive_arg(model)})"
else:
    replacement = f"%model:{model}"
```

All plan/phase/task emitters should share one tiny helper for this.

### 3.3 `@effort` Suffix Handling in `ApproveOptionsModal` and `format_model_directive_value`

1. `src/sase/ace/tui/modals/approve_options_modal.py:43,72` calls `resolve_model_provider(directive)` directly without calling `split_model_effort(directive)` first. For a bare model with effort like `opus@xhigh`, `model_to_provider_map().get("opus@xhigh")` misses and returns `(None, "opus@xhigh")` instead of `("claude", "opus")` (contrast `resolve_model_meta` in `run_agent_exec_plan_accept_models.py:24-25`, which splits effort first).
2. `format_model_directive_value()` in `src/sase/llm_provider/model_alias_config.py:256-261` calls `strip_model_alias_prefix(value)` before checking `model_alias_names()`. If someone writes `model: xlarge@high` (bare alias + effort), it fails to recognize `xlarge` as an alias. Splitting effort before alias lookup (or formatting `@<alias>@<effort>`) handles this cleanly.

### 3.4 No Author-Time Validation That `model:` Actually Resolves

`sase_core::bead::validate_model_value` (`crates/sase_core/src/bead/wire.rs:411-418`) only rejects control characters — intentionally, because `sase-core` does not own dynamic user custom aliases or provider plugins. As a result, a planner typo like `model: claude/opus-5` or `model: @xl` passes `sase plan validate` and `sase plan propose` cleanly and only fails (or falls back silently to the default provider!) when the coder launches.

Adding a host-side model check in `sase plan validate` / `sase plan propose` (paralleling `validate_host_checks` in `src/sase/main/_plan_propose_validation.py`) catches invalid aliases, unknown providers, unsupported explicit `@effort` combinations, and malformed compound selectors *before* proposal.

### 3.5 Interaction with Escalation Floors (`decisions:below-floor-strands-escalate`)

Verified in `src/sase/agent/escalation_facts.py:129-132` and `crates/sase_core/src/capability_rung/decision.rs:168-180`:
- `policy.pinned` is computed from **`root_meta`** (`prompt_origin == "typed"` and `explicit_concrete_model_directive is True`), not from the coder turn's generated `%model:` prefix.
- Therefore:
  - A tale coder launched via `model: "@xlarge"` or `model: claude/opus@xhigh` runs at `@xlarge` (at/above the `@xlarge` strand floor).
  - A tale coder launched via bare `model: claude/opus` (without `@xhigh`, using default effort) or `model: "@large"` runs below `@xlarge`, so if it strands (`kept` / `unclosed`) in an unpinned session, strand recovery still provides one `@xlarge` recovery turn.
  - If the user launched the *planner* itself with a typed concrete model (`%m:claude/opus`), `root_meta` is already pinned and `respect_pinned_models` behaves consistently across both planner and coder.
- No changes to `capability_rung` or `escalation_facts` are needed.

---

## 4. Comparison of Implementation Approaches

| Criterion | **Option A (Recommended):** Fix & Surface Tale `model:` Only | **Option B:** Fix Tale `model:` + Allow `size: large\|xlarge` (Soft Rule) | **Option C:** Fix Tale `model:` + Allow `size: large\|xlarge` (Quote-Verified) |
|---|---|---|---|
| Launches Opus coder from Opus planner | **Yes** (`model: claude/opus@xhigh` — exact, not pool-rotated) | Yes (via `model:`; `size: xlarge` still rotates to Neon ~50%) | Yes (via `model:`) |
| Launches `@large` / `@xlarge` / `@xxlarge` pools | **Yes** (`model: "@large"`, `"@xlarge"`, `"@xxlarge"`) | `@large`/`@xlarge` via `size` or `model`; `@xxlarge` via `model` only | Same as B |
| Preserves single universal `sase_sizes.md` invariant | **Yes** (`large`/`xlarge` always = `#plan`, unstamped) | **No** (`large`/`xlarge` splits into opposite meanings) | **No** (same semantic split) |
| Prevents unrequested cost/size inflation | **High** (proven 99.7%+ adherence on optional `model:` across 6,027 units) | **Low** (required `size:` already 73.7% at `medium` ceiling) | **High** (mechanical quote gate), with false-negative friction on epic phases & `%m:` prompts |
| Works under `%auto` / `%auto:tale` | **Yes** | Yes (higher runaway-cost risk) | Partial (breaks on generated epic phases unless inheritance added) |
| Requires `sase-core` change + release + pin ratchet | **No** (pure `sase` Python change) | **Yes** (`validate.rs` + release + pin bump + 7 docs) | **Yes** (heavier: new frontmatter field + Rust wire + host checks + archived mode) |
| Alignment with existing `202612` epics | **100%** (matches `size: medium` + `model: "@xlarge"` / `fable`) | Creates two overlapping ways to do the same thing on tales | Same as B + schema clutter |

---

## 5. Justified Requirement Adjustments (Explicitly Called Out)

If adopting the recommended direction, the original `^allow-l-and-xl-tales` requirements are adjusted as follows:

1. **Drop (or defer) widening tale `size` to `large | xlarge`.**
   - *Original requirement:* Allow tales to declare `size: large` or `size: xlarge` when asked.
   - *Adjustment:* Keep tale `size` restricted to `xsmall | small | medium`, and route flagship / Opus / `@large` / `@xlarge` / `@xxlarge` tale coders through frontmatter `model:`.
   - *Justification:* Preserves the clean universal `#plan` vs direct-implementation contract of `sase_sizes.md`, matches how `202612` epic phases already request `@xlarge`/`claude-fable-5`, actually guarantees Opus when asked (unlike `@xlarge` which load-balances Opus and Gemini 4 Neon), avoids size inflation without heavy quote-verification machinery, and requires zero `sase-core` release churn.
2. **Add UI/CLI visibility for top-level `model:` on plans.**
   - *Adjustment:* Surface `model:` in `PlanDisplay` (ACE PLAN lane), `sase plan show`, `PlanApprovalModal` (effective coder model badge/line), and live-gate `sase plan approve --dry-run`.
   - *Justification:* Visibility at review time is the lightest, highest-leverage safeguard against accidental model overrides, and closes an existing parity gap between epic phases (which already display `model`) and tales.
3. **Add author-time host validation of `model:` resolvability + directive-quoting/effort fixes.**
   - *Adjustment:* Validate `model:` resolution in `sase plan validate` / `sase plan propose`, quote space-containing `%model(...)` values across follow-up emitters, and split `@effort` in `ApproveOptionsModal` and `format_model_directive_value`.
   - *Justification:* Prevents silent fallback or launch-time crashes from malformed/hallucinated `model:` strings or compound expressions.
4. **Explicitly document precedence and effort guidance for tale `model:`.**
   - *Adjustment:* Document the 4-level precedence (custom prompt `%model` > approval picker/`--model` > frontmatter `model:` > `@<size>`) and instruct planners in `sase_sizes.md` / `plan_explain.py` / `/sase_plan` that when a user asks for a stronger coder or "large/xlarge tale", they keep `size: xsmall | small | medium` and set `model:` (e.g., `model: claude/opus@xhigh` for Opus at xlarge effort, or `model: "@xlarge"` for the xlarge pool).

---

## 6. Recommended Solution (Implementation Blueprint)

### 6.1 Primary Recommendation: Option A (Pure `sase` Implementation)

1. **Fix tale follow-up routing (`src/sase/tale_followup_routing.py`)**
   - Change line 31 from `phase_model_directive_value(None, size=plan.size)` to `phase_model_directive_value(plan.model, size=plan.size)`.
   - Preserve exact precedence in `src/sase/axe/run_agent_exec_plan_accept_models.py` and `src/sase/main/plan_direct_approval_placement.py`:
     1. `%model` in custom `coder_prompt`
     2. Explicit approval-time `coder_model` (excluding the legacy `"worker"` sentinel, which falls through to the plan's own routing)
     3. Tale frontmatter `plan.model`
     4. Tale frontmatter `plan.size` → `@<size>` (with launch-mode missing-size fallback to `@medium`).
   - Update docstrings/comments in `tale_followup_routing.py` and `run_agent_exec_plan_accept_models.py` (which currently describe routing as size-only).

2. **Fix `%model` quoting and `@effort` handling**
   - Add a shared helper (e.g., `format_model_directive(value: str) -> str`) using the `_directive_edit_model.py:20-23` rule: `%model(<quoted>)` when whitespace or `,()=` is present, else `%model:<value>`. Use it in `run_agent_exec_plan_accept_models.py`, `plan_direct_approval_prompt.py`, and `bead/work_prompt.py`.
   - Update `format_model_directive_value()` (`src/sase/llm_provider/model_alias_config.py:256`) to split `@effort` before checking `model_alias_names()`.
   - Update `ApproveOptionsModal._tale_followup_lane` and `_model_display_label` (`src/sase/ace/tui/modals/approve_options_modal.py:25-74`) to call `split_model_effort()` before `resolve_model_provider()` and render any explicit `@effort` suffix cleanly; distinguish frontmatter-specified models from size-derived defaults in the label (e.g., `Plan model — CLAUDE(opus@xhigh)` vs `Follow-up — @medium (...)`).

3. **Surface top-level `model:` in plan displays and approval views**
   - Add `model: str | None = None` to `PlanFileMetadata` and `PlanDisplay` (`src/sase/sdd/_plan_display_models.py`), populate it from `validation.plan.model` (or raw frontmatter fallback) in `_plan_display_loading.py` and `plan_show_render.py`.
   - Render a `Model:` row in `plan_field_rows` (`src/sase/sdd/_plan_display_rendering.py`) when `summary.model` is set (styling consistently with `PLAN_PHASE_MODEL_STYLE`), which automatically surfaces it in ACE's PLAN lane and `sase plan show` `PROPERTIES`.
   - Surface the effective coder model in `PlanApprovalModal` (e.g., on the verdict summary line `→ Tale · coder: CLAUDE(opus@xhigh)` when `plan.model` is set, or always for tales) and in `render_gate_approval_dry_run` (`src/sase/main/plan_approve_render.py`).

4. **Add host-side `model:` resolvability validation**
   - In `src/sase/main/_plan_propose_validation.py` and `src/sase/main/plan_validate_handler.py`, validate authored top-level `model` (and `phases[].model`) against the live alias/provider catalog (reusing `resolve_model_alias_with_effort` / `resolve_model_provider` / selector parser), emitting a clear diagnostic (`model-unresolved` or `model-invalid`) when an alias is unknown, a provider is unrecognized, or an explicit `@effort` is invalid. Keep committed-plan validation (`validate_committed_plans.py`, `Archived` mode) unaffected so historical model names (like `codex/gpt-5.6-sol` in `202608/simplify_ci_watch.md`) stay valid forever!

5. **Align guidance, generated memory, and docs**
   - Update `src/sase/main/init_memory/templates/memory-sase-sizes.template.md` (then run `sase memory init`, never hand-edit `sase/memory/sase_sizes.md`) to state explicitly: when a user asks for a stronger coder (Opus, `@large`, `@xlarge`, `@xxlarge`, etc.) on a tale, keep `size: xsmall | small | medium` and set top-level `model:`. Note that `claude/opus@xhigh` selects Opus specifically whereas `"@xlarge"` selects the multi-provider xlarge pool.
   - Update `src/sase/main/plan_explain.py` (`TALE_PLAN_EXPLANATION`) and `src/sase/macros/skills/sase_plan.md` (plus generated-skill deploy per `sase/memory/generated_skills.md`) with a short example showing `model:`.
   - Update `docs/reference/providers/models.md`, `docs/reference/macros/directive-composition.md`, `docs/reference/config/llm-provider-behavior.md`, and `docs/reference/tui/agent-workflows.md` so they document `plan.model` precedence ahead of `plan.size`.

6. **Tests**
   - Unit tests for `validated_tale_followup_model_directive()` (frontmatter `model:` concrete, with `@effort`, with `@xlarge`/`@xxlarge` alias, with compound selector, and fallback to `size:` when absent).
   - End-to-end precedence tests across `resolve_followup_model`, `plan_gate_turn/followup.py`, `plan_direct_approval_placement.py`, and `ApproveOptionsModal` (custom prompt `%model` > picker `coder_model` > frontmatter `model:` > `size:`).
   - Display & validation tests for `PlanDisplay`, `sase plan show`, `PlanApprovalModal`, and host-side `model:` validation (confirming historical archived plans like `codex/gpt-5.6-sol` are never rejected by `validate-committed-plans`).

---

### 6.2 Fallback Blueprint: If Bryan Explicitly Wants `size: large | xlarge` on Tales Too (Option B)

If after reviewing the critique above Bryan still prefers allowing `size: large | xlarge` directly on tales (with soft guidance *"only when the user explicitly requests it"* rather than heavy quote verification), apply **all of Section 6.1** plus these coordinated changes:

1. **`sase-core` (`crates/sase_core/src/plan/validate.rs` + `crates/sase_core_py/src/plans/tests.rs`):**
   - Widen `is_tale_size` (or replace with `is_plan_size`) so `validate_tale_size` accepts all five sizes (`xsmall | small | medium | large | xlarge`) in `Authoring`, `Archived`, and `Launch` modes.
   - **Critical:** Remove the `(PlanValidationMode::Launch, "large" | "xlarge")` downgrade-to-`medium` branch at `validate.rs:910-924` (keep only the missing-size legacy fallback to `medium`).
   - Update `TALE_SIZE_FIELD_TYPE` to `SIZE_FIELD_TYPE` and update `TALE_SIZE_DESCRIPTION` to point to `sase/memory/sase_sizes.md`.
   - Release `sase-core-rs` and ratchet `sase-core-revision.txt` + `pyproject.toml` floor in `sase` (note: pre-release `sase` wheels would fail `validate-committed-plans` on any committed `large`/`xlarge` tale until upgraded).
2. **`sase` display & guidance:**
   - Update `_AUTHORED_TALE_SIZES` in `src/sase/main/plan_show_render.py:55` to all five sizes (otherwise `sase plan show` renders `large`/`xlarge` tales as `M (default)`).
   - Verify `commit_expectation_plan.py` / `commit_expectation_stamp.py` behavior: tale coders remain `role:code` commit-expected (and honor `expect_commit: false`) even when `size` is `large` or `xlarge` — document this explicit asymmetry versus `large`/`xlarge` epic phases.
   - Update `memory-sase-sizes.template.md` (+ `sase memory init`), `src/sase/macros/skills/sase_plan.md` (+ skill redeploy), `src/sase/main/plan_explain.py`, and the seven reference docs (`plan-format.md`, `models.md`, `directive-composition.md`, `llm-provider-behavior.md`, `agent-workflows.md`, `agents-main-deck.md`, `agents-tab-panels.md`) to explain the dual rule: `large`/`xlarge` means `#plan` on task beads and epic phases, and user-requested flagship direct coding on tales.
   - Update `tests/test_plan_validate.py` (`test_facade_rejects_over_sized_tales_in_authoring_mode` and `test_legacy_over_sized_tale_is_normalized_for_launch` flip to asserting `large`/`xlarge` are accepted natively).

Even in this fallback, **do not add mechanical quote verification (`size_requested:`) initially** — let real corpus telemetry show whether soft guidance plus prominent approval-UI visibility actually produces unrequested `large`/`xlarge` tales first (`decisions:corpus-before-mechanism`).
