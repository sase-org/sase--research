# Explicit Tale Coder Models and `large` / `xlarge` Tale Sizes (`^allow-l-and-xl-tales`)

> **Research query:** How should the `^allow-l-and-xl-tales` task in `~/bob/sase.md` be implemented, and is the planned approach a good idea or should a different approach be taken? Critique the plan in general, call out any justified adjustments to the requirements, and recommend a solution.

![Infographic summarizing explicit tale coder model routing, archive evidence, six hidden edge cases, and the Option A recommendation for ^allow-l-and-xl-tales](tale_coder_model_routing_and_sizes_infographic.png)

## Bottom line

**Verdict: BUILD — with a justified scope adjustment.**

1. **Build immediately (unanimous across all reports):** Wire, validate, and surface top-level `model:` on tale plans so an approved tale launches the requested coder model or alias pool across `%auto`, live TUI/CLI approval gates, and direct `sase plan approve`. Top-level `model:` on tales is **already defined, validated, and serialized in `sase-core`**, and already documented in `plan_explain.py`, `sase_sizes.md`, and `plan-format.md`—but `src/sase/tale_followup_routing.py:31` hardcodes `phase_model_directive_value(None, size=plan.size)` and [silently drops `plan.model`](#why-tales-cannot-reach-flagship-coders-today).
2. **Recommended requirement adjustment (adjudicating the swarm split):** **Keep tale `size` restricted to `xsmall | small | medium`, and express user-requested flagship or pool coders through `model:`** (for example `model: claude/opus@xhigh` for Claude Opus specifically, `model: "@xlarge"` for the multi-provider xlarge pool, or `model: "@xxl"` / `"@xxlarge"` for ultra-tier models). `cdx` and `grk` recommended widening tale `size` in `sase-core` alongside fixing `model:`; `gem` and lead verification recommend fixing `model:` only ([size-widening adjudication](#should-tales-also-allow-large-or-xlarge-sizes)).
   - **Default instruction for `research.77.plan`:** Author a pure-`sase` implementation plan for [**Option A**](#recommended-implementation-blueprint). Because Option B spans two repositories (`sase-core` + wheel/revision ratchet + `sase`), do not try to bundle Option B as a local `decisions:` toggle; the [Option B fallback delta](#option-b-fallback-delta-for-large-and-xlarge-tale-sizes) documents the exact delta if Bryan chooses to widen `size:` as well.

## Current behavior and archive evidence

### Source requirements and research inputs

Consolidated research report merging independent investigations by `cdx`, `grk`, and `gem` with lead codebase and full-archive verification (2026-12-18).

**Governing decisions consulted:** `decisions:size-alias-effort-ladder`, `decisions:below-floor-strands-escalate`, `decisions:escalation-floors`, `decisions:rust-core-required`, `decisions:handoffs-end-through-host-completion`, `decisions:corpus-before-mechanism`.

Querying `~/bob/sase.md` via `bob query` confirms the task hierarchy and surrounding context:

- **Main task (`sase.md:177`, `^allow-l-and-xl-tales`, 2026-12-17):** *"Start allowing tales to have a size of large or xlarge if I ask for it!"*
- **Child requirement (`sase.md:178`, 2026-12-18):** *"We should also allow tales to specify the model that should be used explicitly (like we do for epic phases)."*
- **Motivating note (`sase.md:180`, 2026-12-18):** *"This way, for example, I can have an Opus (xlarge) agent write a plan that launches an Opus coder."*
- **Adjacent notes (`sase.md:182, 845, 874`):** `^rename-xxl-xxlarge` (*"Rename `@xxl` to `@xxlarge`?!"*), the alias note stating model aliases and SASE sizes *"are a related, but different concept,"* and `^fix-bad-no-commit` (*"Only xsmall, small, and medium epic phases should require commits, since large/xlarge phases propose tales/epics"*).

### Why tales cannot reach flagship coders today

In `src/sase/llm_provider/models.yml:364-390` (governed by `decisions:size-alias-effort-ladder`), flagship models appear only above `@medium`:

| Public Alias | Shipped Target Expression (`models.yml`) | Role Today |
|---|---|---|
| `@xsmall` | `claude/claude-haiku-5-5@xhigh \| codex/gpt-6-luna@medium \| agy/gemini-4-hydrogen-medium \| muse/muse-spark-1.3-contributor@medium` | Tiny lookups and formatting |
| `@small` | `claude/sonnet@high \| codex/gpt-6-luna@high \| agy/gemini-4-hydrogen-high \| grok/grok-4.6@high \| muse/muse-spark-1.3-contributor@high` | Focused direct implementation |
| `@medium` | `claude/sonnet@xhigh \| codex/gpt-6-luna@xhigh \| agy/gemini-4-hydrogen-xhigh \| grok/grok-4.6@xhigh \| muse/muse-spark-1.3-contributor@xhigh` | Ceiling for size-routed tales today |
| `@large` | `claude/opus@high \| codex/gpt-6.3-astra@xhigh \| agy/gemini-4-neon-high` | Default launch and tale-planning floor |
| `@xlarge` | `(claude/opus@xhigh \| agy/gemini-4-neon-xhigh) \|\| codex/gpt-6.3-astra@xhigh` | Rotating flagship pool (~50% Opus, ~50% Neon) |

Two separate code paths prevent an authored tale from reaching Opus or `@large` / `@xlarge` / `@xxl`:

1. **Intentional Rust size cap (`sase-core`):** `validate_tale_size` in `crates/sase_core/src/plan/validate.rs:870-935` rejects `large` and `xlarge` in `Authoring` and `Archived` modes (`tale-size-invalid`) and rewrites `large` / `xlarge` to `medium` with a warning in `Launch` mode (`validate.rs:910-924`).
2. **Unintentional Python `model:` drop (`sase`):** `crates/sase_core/src/plan/validate.rs:278-287, 619` already defines optional top-level `model` on tales (*"Model for the tale's coder follow-up"*), validates it, and passes it across PyO3 on `ValidatedPlanWire.model` into `_ValidatedPlan.model` (`src/sase/sdd/plan_validate.py:109`). However, `validated_tale_followup_model_directive()` in `src/sase/tale_followup_routing.py:14-31` passes `None` instead of `plan.model`:

   ```python
   return phase_model_directive_value(None, size=plan.size)
   ```

   Every approval and preview path funnels through this helper (`axe/run_agent_exec_plan_accept_models.py:45`, `plan_gate_turn/followup.py:205`, `main/plan_direct_approval_placement.py:206`, and `ace/tui/modals/approve_options_modal.py:37`). Today the only workaround is a manual CLI or TUI picker override (`sase plan approve <plan> -m claude/opus@xhigh`), which does not help `%auto` launches or persisted plan intent.

```mermaid
---
title: "How does an approved tale select its coder model?"
accTitle: "Approved tale coder model precedence"
accDescr: "Four-step decision flowchart showing custom-prompt %model, approval picker or --model override, non-converted frontmatter model (currently dropped), and size-derived @size routing."
config:
  layout: dagre
  flowchart:
    rankSpacing: 28
    nodeSpacing: 20
    wrappingWidth: 210
---
flowchart TD
  Q1{{"`**Custom %model?**`"}}
  Q2{{"`**Picker / --model?**`"}}
  PICKER["`**Reviewer override**<br/>Not worker sentinel`"]
  Q3{{"`**Tale model set?**`"}}
  PROMPT["`**Custom %model**<br/>Highest priority`"]
  DROP["`**Today: ignored**<br/>Passes None`"]
  FM["`**Proposed: plan.model**<br/>Opus, @xlarge, @xxl`"]
  SIZE["`**Size alias @size**<br/>@xsmall..@medium`"]

  Q1 -->|Yes| PROMPT
  Q1 -->|No| Q2
  Q2 -->|Yes| PICKER
  Q2 -->|No| Q3
  Q3 -->|"Yes (today)"| DROP
  DROP -->|fallback| SIZE
  Q3 -.->|"Yes (proposed)"| FM
  Q3 -->|"No, or epic→tale"| SIZE

  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3

  class Q1,Q2,Q3 decision
  class PROMPT,PICKER,FM,SIZE outcome
  class FM proposed
  class DROP risk
```

*Figure 1: Custom-prompt `%model` and reviewer `--model` or TUI picker overrides keep top priority, while a tale's own frontmatter `model` (excluding cross-tier epic-to-tale conversions) routes ahead of `@<size>` instead of being dropped. Either branch converging on `Size alias @size` ("any") falls through to size-derived routing.*

### Full-archive corpus census

Lead verification scanned all **5,972** committed plan files across every month directory in `sase/repos/plans` (`4,613` tales and `1,355` epics total; `1,694` tales and `829` epics post-cutover in `202608`–`202612`), resolving the historical-plan question left open in `cdx` and `grk`:

| Corpus Metric (`sase/repos/plans`) | Full Archive (`all months`) | Post-Cutover (`202608`–`202612`) | Implications |
|---|---|---|---|
| Tales with `size: large` or `size: xlarge` | **0** | **0** | No archived tale relies on `Launch`-mode `large`/`xlarge` → `medium` downgrade |
| Post-cutover tale `size` distribution | — | `medium`: 1,249 (**73.7%**), `small`: 437 (25.8%), `xsmall`: 8 (0.5%) | Nearly 3 in 4 tales pick the highest legal value on the *required* `size` field |
| Tales with top-level `model:` | **2** | **2** (`0.12%`) | `plan:202608/simplify_ci_watch.md` (`codex/gpt-5.6-sol`) and `plan:202609/sase_14y_2_takeover.md` (`opus`) both hit the silent drop bug |
| Epics with top-level `model:` (lander) | **0** | **0** | Supported by schema (`validate.rs:284`), so cross-tier epic→tale conversion still requires protection |
| Epic phases with explicit `model:` | **25** (of 5,217 phases) | **13** (of 4,333 phases, `0.30%`) | **12 of 13** post-cutover overrides are `202612` direct-coding phases (`size: small\|medium` + `model: "@xlarge"` 11×, `claude/claude-fable-5` 1×) |

## Critique and adjudication of approaches

### Unanimous judgments across all reports

1. **Fix `plan.model` on tales unconditionally.** The schema, wire types, and user-facing `--explain` docs already promise it; `plan:202608/simplify_ci_watch.md` explicitly relied on `model: codex/gpt-5.6-sol` to steer its coder and monitor chain and was silently downgraded to `@medium`.
2. **Never auto-inherit the planner's model onto the coder.** SASE's cost model (`default_model: "@large"`, `escalation.floors.tale_plan: "@large"`) intentionally pairs flagship planners with mid-tier (`@small` / `@medium`) coders. Inheriting `%model:claude/opus@xhigh` from the planner turn would silently multiply coding costs on routine work and cannot faithfully reproduce rotating pool aliases.
3. **Do not add mechanical human-quote verification (`size_requested:` / `model_requested:`) or a feature flag.** All three researchers rejected quote-gating and flags: verbatim substring matching breaks on `%m:opus` launches, paraphrased requests, and generated `large` epic phases proposing tales, violating `decisions:corpus-before-mechanism`. Feature flags (`sase/memory/sase_flags.md`) are for incomplete user-reaching work or deprecated compatibility branches, not opt-in frontmatter fields.
4. **Never inject `#plan` or drop `expect_commit` on a tale coder.** A tale is already an approved implementation plan for one coder.

### Should tales also allow large or xlarge sizes

`cdx` and `grk` recommended doing both (wiring `plan.model` *and* allowing `size: large | xlarge` in `sase-core` when requested), arguing that *"write an xlarge tale"* maps naturally onto `size: xlarge` once tier (workflow shape) is decoupled from size (capability pool). `gem` recommended fixing `plan.model` only and keeping tale `size` restricted to `xsmall | small | medium`.

Weighing both arguments against the codebase and [the 5,972-plan archive](#full-archive-corpus-census) favors **Option A (fix and surface `model:`; keep tale `size` at `xsmall | small | medium`)** for four concrete reasons:

1. **Preserves one universal meaning of `size` across every SASE work unit.** Today, across task beads, epic phases, and tales, `xsmall | small | medium` always means *one direct implementation turn, commit-expected, no `#plan`*, while `large | xlarge` always means *plan-first (`#plan` injected, unstamped for commits)*. Even on epic phases—where `large` and `xlarge` are legal—planners wanting a direct `@xlarge` or Fable coder **cannot** write `size: xlarge` (which would inject `#plan`); they already write `size: small | medium` + `model: "@xlarge"` (11× in `202612/sase_blog_anchor_fold_cut.md` and `202612/sase_blog_conclusion_cue_cards.md`). Widening `size` on tales alone gives `size: xlarge` opposite meanings on tales versus epic phases/tasks while creating two redundant ways to write `@xlarge` on tales (`size: xlarge` vs `size: medium, model: "@xlarge"`).
2. **`size: xlarge` fails Bryan's motivating Opus example and cannot reach `@xxl` / `@xxlarge`.** `@xlarge` rotates primary candidates 50/50 between `claude/opus@xhigh` and `agy/gemini-4-neon-xhigh`. Only `model: claude/opus@xhigh` guarantees an Opus coder, while `model: "@large"`, `model: "@xlarge"`, and `model: "@xxl"` (or `"@xxlarge"`) select multi-provider pools cleanly—including ultra-tier aliases above the 5-value `size` enum.
3. **Natural `"if I ask for it!"` discipline without brittle quote gates.** Because `size` is *required* on every tale, 73.7% of tales already cluster at the `medium` ceiling; soft prompt guidance alone leaves high risk of planners labeling multi-file single-agent plans `size: large` under `%auto` (a risk `cdx` explicitly noted). Because `model` is *optional*, planners omitted it on **99.75%** (6,012 / 6,027) of post-cutover work units under soft guidance alone.
4. **Zero `sase-core` release or wheel-pin churn (`decisions:rust-core-required`).** `sase-core-rs 0.46.8` already validates and exposes `plan.model`. Option A ships in one repository (`sase`) with no `sase-core` PR, PyPI wheel release, `sase-core-revision.txt` ratchet, or `validate-committed-plans` version skew across machines.

[The xlarge direct-coding diagram](#figure-xlarge-direct-coding) contrasts both workflows: `size: medium` with `model: "@xlarge"` would keep direct coding, whereas `size: xlarge` triggers phase planning or fails Option A tale validation.

<div id="figure-xlarge-direct-coding">

```mermaid
---
title: "How can the @xlarge pool code directly?"
accTitle: "Two ways to specify xlarge on an epic phase and a tale"
accDescr: "A medium size with the xlarge model pool keeps both units on direct coding. An xlarge size starts planning on a phase and fails tale authoring under Option A."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 22
    wrappingWidth: 240
---
flowchart LR
  subgraph PHASE["Epic phase today"]
    direction TB
    PS["`**size: xlarge**<br/>Workflow size`"]
    PP["`**Plan first**<br/>No commit expected`"]
    PM["`**size: medium**<br/>model: #quot;@xlarge#quot;`"]
    PC["`**Direct coding**<br/>Commit expected`"]
    PS -->|"adds #plan"| PP
    PM -->|"uses @xlarge"| PC
  end
  subgraph TALE["Tale under Option A (proposed)"]
    direction TB
    TS["`**size: xlarge**<br/>Workflow size`"]
    TR["`**Authoring fails**<br/>Maximum size is medium`"]
    TM["`**size: medium**<br/>model: #quot;@xlarge#quot;`"]
    TC["`**Direct coding**<br/>Commit expected`"]
    TS -.->|"invalid size"| TR
    TM -.->|"uses @xlarge"| TC
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class PS,PM,TS,TM,PP focus
  class PC,TC outcome
  class TR risk
  class TC proposed
  style PHASE fill:none,stroke:#3B78C2
  style TALE fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Under Option A, a medium tale could use the `@xlarge` pool and still require a commit, just like a medium epic phase._

</div>

**Mitigating the `"xlarge tale"` prompt phrasing under Option A:** Update `memory-sase-sizes.template.md`, `sase_plan.md`, and `plan_explain.py` to state explicitly that when a user asks for a *"large/xlarge tale"* or a stronger coder, the planner keeps `size: xsmall | small | medium` and sets `model: "@large"`, `model: "@xlarge"`, or the requested concrete model (such as `claude/opus@xhigh`). Even if a planner forgets and writes `size: xlarge`, `/sase_plan`'s mandatory `sase plan validate --explain` loop immediately prints that exact instruction.

## Hidden edge cases and bugs

Combining all three reports with lead code inspection uncovered six concrete issues that the implementation plan must address.

### Cross-tier epic to tale conversion leaks the land model

Cross-tier Epic → Tale conversion leaks the epic's land `model` into the coder (`cdx` catch, lead-verified):

- On `tier: epic`, top-level `model` configures the **land agent** (`validate.rs:284`, `bead/work_prompt.py:231-235`).
- When a reviewer downgrades an epic to a tale at approval (`_plan_approval_protocol.py:136-166`), `_validate_plan_for_approval` rewrites only `tier: tale` in memory, and `sdd/plan_archive.py:118-123` (plus `bead/plan_archive_doctor.py:473-478`) writes `tier: tale` and `size: medium` without removing the epic's top-level `model`.
- Once `plan.model` drives tale coders, downgrading an epic that had a top-level land `model` (e.g., `@medium` or `claude/sonnet`) would silently pin the tale coder to the lander's model. Cross-tier epic→tale validation and archive normalization must strip/ignore the authored epic top-level `model` while preserving explicit reviewer `--model` / picker overrides.

### Compound model expressions with spaces break bare interpolation

Compound `%model` expressions with spaces break bare `%model:{directive}` interpolation (`gem` & `cdx` catch):

- `axe/run_agent_exec_plan_accept_models.py:49,73`, `main/plan_direct_approval_prompt.py:30`, and `bead/work_prompt.py:94,196,235` emit `f"%model:{value}"` / `f"%m:{value}"`. If `model:` is a pool or fallback expression containing spaces (e.g., `"claude/opus@xhigh || codex/gpt-6.3-astra@xhigh"`), unquoted directive parsing truncates at the first space.
- Reuse the canonical rule from `src/sase/macro/_directive_edit_model.py:20-23`: emit `%model({format_directive_arg(model)})` whenever whitespace or `,()=` is present, else `%model:{model}`.

### Effort suffix bugs in approval options and directive formatting

`@effort` suffix bugs in `ApproveOptionsModal` and `format_model_directive_value` (`gem` catch):

- `ace/tui/modals/approve_options_modal.py:43,72` calls `resolve_model_provider(directive)` without `split_model_effort(directive)`, turning `opus@xhigh` into `(None, "opus@xhigh")` instead of `("claude", "opus")` with effort context.
- `llm_provider/model_alias_config.py:256-261` (`format_model_directive_value`) strips `@` before checking `model_alias_names()` without peeling `@effort`, missing bare `xlarge@high`. Note also that Rust's `classify_model_value` (`crates/sase_core/src/model_validity/classifier.rs:159-162`) intentionally requires leading `@` on aliases (`"@xlarge"`), so docs and host validation should require `"@<alias>"` (quoted in YAML) while `format_model_directive_value` safely handles `@effort` overlays.

### Author-time and approval-preflight model validation

Author-time and approval-preflight `model:` validation (`cdx` + `gem` + lead synthesis):

- `sase-core` plan validation (`validate_model_value` in `bead/wire.rs:411-418`) checks only non-empty strings without control characters so archived plans stay decoupled from live provider catalogs. Consequently, `model: "@missing-alias"` or `model: "cluade/opus"` passes `sase plan validate` and `sase plan propose` today.
- Furthermore, `sase_core::model_validity::classify_model_value` (`classifier.rs:164-170`) intentionally accepts opaque `known_provider/<rest>` tokens, assuming the caller rejects internal whitespace first (as `crates/sase_core/src/editor/frontmatter.rs:1446` does!). Thus `"claude/opus high"` passes `classify_model_value` unless single-token whitespace is rejected before classification.

**Unified rule:** Validate `model` (top-level `plan.model` and `phases[].model`) in Python host validation by first parsing compound `|` / `||` selectors with `parse_model_alias_selector`: for each member (or the single value when not a compound selector), reject internal whitespace and run `classify_model_value` against `model_validity_snapshot()`. Run this check in:

1. **Authoring CLI checks** (`sase plan validate` and `sase plan propose` via `_plan_propose_validation.py` / `plan_command_handler.py`).
2. **Approval preflight** (`GateAdapter.preflight_decision` before `accept_gate_decision` in `notification_gates/executor.py`, and direct `sase plan approve` preview/resolution) **only when `plan.model` is the effective winning expression**—so a reviewer override (`-m` / picker / custom `%model`) can still rescue a draft with a stale alias!
3. **Never** run live-catalog checks in `mode="archived"` / `validate_committed_plans.py`, so historical plans like `plan:202608/simplify_ci_watch.md` (`codex/gpt-5.6-sol`) remain valid permanently.

[The stale-alias approval diagram](#figure-stale-alias-at-approval) traces the proposed gate branches, blocking acceptance only if the coder would use the stale alias so a reviewer override could rescue the draft.

<div id="figure-stale-alias-at-approval">

```mermaid
---
title: "When would a stale tale alias block approval?"
accTitle: "Proposed live catalog check for a tale with a model alias"
accDescr: "Only a coder launch using the tale alias checks that alias. A real override bypasses it. A stale winning alias blocks acceptance."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TD
  RUN{{"`**Launch a coder?**`"}}
  SKIP["`**No coder**<br/>Skip alias check`"]
  OVERRIDE{{"`**Reviewer override?**`"}}
  RESCUE["`**Use the override**<br/>Skip tale alias`"]
  VALID{{"`**Alias in live catalog?**`"}}
  PASS["`**Alias valid**<br/>Continue checks`"]
  BLOCK["`**Block acceptance**<br/>Report stale alias`"]
  RUN -.->|"No"| SKIP
  RUN -.->|"Yes"| OVERRIDE
  OVERRIDE -.->|"Yes, picker, -m<br/>or custom %model"| RESCUE
  OVERRIDE -.->|"No, or #quot;worker#quot;"| VALID
  VALID -.->|"Yes"| PASS
  VALID -.->|"No"| BLOCK
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class RUN,OVERRIDE,VALID decision
  class SKIP,RESCUE,PASS outcome
  class BLOCK risk
  class RUN,OVERRIDE,VALID,SKIP,RESCUE,PASS,BLOCK proposed
```

_Under the proposal, a stale tale alias would block approval only if the gate would launch a coder with that alias._

</div>

Also remove the silent `except Exception: return "@medium"` fallback in `main/plan_direct_approval_placement.py:202-209` (`_size_directive`) so broken validation fails closed instead of silently launching `@medium` (`cdx` catch).

### Top-level model is hidden in TUI and CLI review surfaces

Top-level `model:` is hidden in TUI and CLI review surfaces (all reports):

- `PlanFileMetadata` / `PlanDisplay` (`sdd/_plan_display_models.py`, `_plan_display_loading.py`, `_plan_display_rendering.py`) and `sase plan show` (`main/plan_show_render.py`) render `· model <m>` on epic phases, but completely omit top-level `model:`.
- `PlanApprovalModal` (`ace/tui/modals/plan_approval_modal_view.py`) badges only the *planner's* model in its header, hiding the tale's coder `model` unless the reviewer opens `ApproveOptionsModal` (`c`) or scrolls raw YAML.
- `render_gate_approval_dry_run` (`main/plan_approve_render.py:88-107`) omits the effective coder model (unlike direct approval dry-run).

### Generated memory and skill mechanics

Generated memory & skill mechanics (`lead` verification resolving `grk` vs `gem` + `cdx`):

- `sase/memory/sase_sizes.md` is a **generated** project reference note (`src/sase/main/init_memory/root_rendering_notes.py:126-136`). Direct edits are refused; edit `src/sase/main/init_memory/templates/memory-sase-sizes.template.md` and run `sase memory init`.
- Because `sase memory init` modifies `sase/memory/sase_sizes.md`, `/sase_memory_write` requires `research.77.plan`'s implementation plan to declare a frontmatter memory decision (`memory: ["sase_sizes.md"]`, `default: true`, using `corrects:` against the verbatim sentence `"A tale is single-agent direct implementation work, so \`large\` and \`xlarge\` are invalid tale sizes; work that large belongs in an epic."`).
- Update `src/sase/macros/skills/sase_plan.md` and `tests/main/test_init_skills_sources.py`, previewing with `sase skill init --diff` only (do **not** deploy `sase skill init` from an unmerged workspace checkout per `generated_skills.md`).
- **Escalation floors require zero code changes** (`gem` verification in `agent/escalation_facts.py:129-132`): `policy.pinned` is computed from `root_meta` (`prompt_origin == "typed"` and `explicit_concrete_model_directive`), so generated coder `%model` prefixes preserve normal `@xlarge` strand-recovery semantics (`decisions:below-floor-strands-escalate`).

## Justified requirement adjustments and recommended defaults

Every open design question below carries a single recommended default for `research.77.plan`:

| Question / Requirement | Recommended Default for `research.77.plan` | Rationale |
|---|---|---|
| **1. Allow `size: large \| xlarge` on tales vs route via `model:`?** | **Keep `size: xsmall \| small \| medium`; route flagship/pool coders via `model:` (Option A)** | Preserves universal `#plan` vs direct-coding invariant, matches `202612` epic phases, supports Opus and `@xxl`/`@xxlarge`, prevents `%auto` size inflation (0.25% vs 73.7%), and needs no `sase-core` release |
| **2. Precedence order for tale coder model?** | **1. Custom prompt `%model`/`%m` → 2. Approval picker / `-m` (excluding `"worker"`) → 3. Non-converted tale `plan.model` → 4. `@<plan.size>` (missing size → `@medium` at launch)** | Matches epic-phase override semantics while preserving reviewer last word |
| **3. How to enforce *"if I ask for it!"*?** | **Authoring instructions (`sase_sizes.md`, `sase_plan.md`, `plan_explain.py`) + prominent TUI/CLI `model:` display; no `requested:` quote field and no feature flag** | Optional `model:` already exhibits 99.75% non-inflation across 6,027 committed units; avoids brittle quote matchers (`decisions:corpus-before-mechanism`) |
| **4. When should `model:` be validated against the live catalog?** | **Authoring (`plan validate`, `plan propose`) and approval preflight (only when `plan.model` wins); never in `archived` mode (`validate_committed_plans`)** | Catches typos and whitespace early, lets `-m`/picker rescue stale drafts, and keeps historical committed plans permanently valid |
| **5. What happens when an epic with top-level `model:` is downgraded to a tale?** | **Drop/ignore the epic's authored top-level `model` (land model) during cross-tier epic→tale validation and archiving; honor explicit reviewer `-m`/picker overrides** | Prevents an epic's lander model from silently pinning the converted tale's coder |
| **6. Where to surface top-level `model:` in UI/CLI?** | **`PlanDisplay` (`Size` row `· model <m>` or `Model:` row), `sase plan show`, `PlanApprovalModal` coder summary, `ApproveOptionsModal` default label, and live-gate `plan approve -n`** | Gives reviewers immediate visibility before pressing Enter and aligns tales with epic phases (without breaking versioned JSON in `plan_show/model.py`) |

## Recommended implementation blueprint

Primary blueprint for `research.77.plan`: **Option A — Explicit Tale `model:` Routing, Validation, and Visibility (`sase` Only)**.

### Wire tale model routing and guard cross-tier conversions

- In `src/sase/tale_followup_routing.py:31`, pass `plan.model` into `phase_model_directive_value(plan.model, size=plan.size)` and update docstrings in `tale_followup_routing.py` and `axe/run_agent_exec_plan_accept_models.py`.
- Verify alias provenance (`resolve_model_alias_provenance` / `normalize_model_alias_reference`) in `run_agent_exec_plan_accept_models.py:45-54`: concrete `plan.model` values (`claude/opus@xhigh`) must clear `model_alias` (`None`) and set `ALIAS_ORIGIN_NONE`, whereas alias `plan.model` values (`"@xlarge"`) retain `model_alias="xlarge"` and `ALIAS_ORIGIN_DIRECTIVE`, with planner `reasoning_effort` stripped via `plan_followup_base_meta`.
- In `src/sase/_plan_approval_protocol.py:150-166` (`_validate_plan_for_approval`), `src/sase/sdd/plan_archive.py:118-123`, and `src/sase/bead/plan_archive_doctor.py:473-478`, when `tier == "tale"` and `authored_tier == "epic"`, [remove top-level `model`](#cross-tier-epic-to-tale-conversion-leaks-the-land-model) from the converted tale copy (leaving the original source file untouched).
- In `src/sase/main/plan_direct_approval_placement.py:202-209`, remove the broad `except Exception: return "@medium"` catch-all in `_size_directive` (reuse the launch validation result from `plan_direct_approval_resolve.py:91` or surface actionable refusals).

### Share safe model directive formatting and effort splitting

- Extract a [shared helper](#compound-model-expressions-with-spaces-break-bare-interpolation) (using `macro/_directive_edit_model.py:20-23`: `%model({format_directive_arg(value)})` when whitespace or `,()=` is present, else `%model:{value}`) and apply it in `axe/run_agent_exec_plan_accept_models.py`, `main/plan_direct_approval_prompt.py`, and `bead/work_prompt.py`.
- In `llm_provider/model_alias_config.py:256` (`format_model_directive_value`), peel `@effort` via `split_model_effort` before checking `model_alias_names()`, reattaching `@<effort>` when present.
- In `ace/tui/modals/approve_options_modal.py:25-74`, split `@effort` before `resolve_model_provider()`, display any `@effort` suffix, and label frontmatter-routed defaults distinctly from size-derived defaults.

### Add host-side model validation at authoring and preflight

- Build one shared validator for authored `model` strings (`plan.model` and `phases[].model`) that accepts either a valid `parse_model_alias_selector` compound expression or a single whitespace-free token, and checks every member through `classify_model_value` + `model_validity_snapshot()` (surfacing fuzzy suggestions and bare-alias `@` hints without advancing pool cursors).
- Call it in `main/_plan_propose_validation.py` (`validate_plan_text`, covering `sase plan propose`) and `main/plan_command_handler.py` (`sase plan validate`), and in approval preflight (`GateAdapter.preflight_decision` for plan gates when `run_coder` is true and no picker/custom-prompt `%model` overrides `plan.model`, plus `main/plan_direct_approval_resolve.py` before archive/launch side effects). Keep `sdd/committed_plan_validation.py` (`mode="archived"`) untouched.

[The selector-whitespace diagram](#figure-selector-whitespace) maps the proposed handoff: the validator would check each model token separately, and the launch formatter would protect the full selector from first-space truncation.

<div id="figure-selector-whitespace">

```mermaid
---
title: "Where would a model selector allow spaces?"
accTitle: "Checking model names and formatting the whole selector"
accDescr: "Reject spaces inside a member, check every member against the catalog, then format the entire expression for the launch directive."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 240
---
flowchart TD
  PARSE["`**Parse the selector**<br/>Pool | or fallback ||`"]
  SPACE{{"`**Whitespace in a token?**`"}}
  BAD["`**Reject token**<br/>claude/opus high`"]
  CHECK{{"`**All tokens pass<br/>catalog checks?**`"}}
  FAIL["`**Reject selector**<br/>Invalid model`"]
  FORMAT{{"`**Full selector has**<br/>**whitespace or ,()= ?**`"}}
  LONG["`**Format full value**<br/>%model(…)`"]
  BARE["`**Use bare syntax**<br/>%model:value`"]
  PARSE -.->|"check each token"| SPACE
  SPACE -.->|"Yes"| BAD
  SPACE -.->|"No"| CHECK
  CHECK -.->|"No"| FAIL
  CHECK -.->|"Yes, at launch"| FORMAT
  FORMAT -.->|"Yes"| LONG
  FORMAT -.->|"No"| BARE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class SPACE,CHECK,FORMAT decision
  class PARSE,LONG,BARE outcome
  class BAD,FAIL risk
  class PARSE,SPACE,CHECK,FORMAT,LONG,BARE,BAD,FAIL proposed
```

_The proposal rejects whitespace inside a model token and uses `%model(…)` to preserve spaces between alternatives at launch._

</div>

### Surface top-level model in TUI and CLI displays

- Add `model: str | None = None` to `PlanFileMetadata` and `PlanDisplay` (`sdd/_plan_display_models.py`), populate it in `sdd/_plan_display_loading.py` and `main/plan_show_render.py` (without changing versioned JSON schemas in `plan_show/model.py`), and append `· model <value>` (styled with `PLAN_PHASE_MODEL_STYLE`) on the tale `Size:` row in `sdd/_plan_display_rendering.py:361-365` (matching epic phase rows, or a dedicated row for epic land `model` when set).
- Show the effective coder model on `PlanApprovalModal` (`ace/tui/modals/plan_approval_modal_view.py`) and align `main/plan_approve_pending.py` / `main/plan_approve_render.py` (`render_gate_approval_dry_run`) with direct-approval dry-run output.

### Update memory templates alongside skill and reference docs

- Include a frontmatter memory decision for `sase_sizes.md` (`memory: ["sase_sizes.md"]`, `default: true`, `corrects: "A tale is single-agent direct implementation work, so \`large\` and \`xlarge\` are invalid tale sizes; work that large belongs in an epic."`).
- Update `src/sase/main/init_memory/templates/memory-sase-sizes.template.md` and run `sase memory init`: teach that when the user requests a `large`/`xlarge` tale, a pool (`"@large"`, `"@xlarge"`, `"@xxl"`), or a concrete coder (`claude/opus@xhigh`), planners keep `size: xsmall | small | medium` and set `model:`, and never copy the planner's own model onto the tale unasked.
- Update `src/sase/main/plan_explain.py` (`TALE_PLAN_EXPLANATION`), `src/sase/macros/skills/sase_plan.md` (+ `tests/main/test_init_skills_sources.py`; preview with `sase skill init --diff` only), and reference docs (`docs/reference/work-units/plan-format.md`, `docs/reference/macros/directive-composition.md`, `docs/reference/providers/models.md`, `docs/reference/config/llm-provider-behavior.md`, `docs/reference/tui/agent-workflows.md`).

### Verification matrix

- Medium tale + `model: claude/opus@xhigh` from an Opus planner → emits `%model:claude/opus@xhigh`, clears alias provenance, strips planner effort, expects commit, injects no `#plan`.
- Small/medium tale + `model: "@xlarge"` → emits `%model:@xlarge`, preserves alias provenance, consumes pool cursor once at launch (never during preview/validation).
- 4-tier precedence test (`custom %model` > `picker / -m` > `plan.model` > `@<plan.size>`), including `"worker"` sentinel fallback and [reviewer `-m` rescuing a stale `plan.model`](#figure-stale-alias-at-approval).
- Cross-tier epic (with top-level land `model`) approved as `tale` → drops land `model`, routes coder via `@medium` unless reviewer supplies `-m`.
- Host validation rejects `"@missing"`, `"xlarge"` (suggests `"@xlarge"`), `"claude/opus high"`, and `"opus@turbo"` at authoring/preflight, while `validate-committed-plans` still passes `202608/simplify_ci_watch.md` (`codex/gpt-5.6-sol`).

## Option B fallback delta for large and xlarge tale sizes

If Bryan reviews [the size-widening adjudication](#should-tales-also-allow-large-or-xlarge-sizes) and still wants literal `size: large | xlarge` accepted on tales, apply **all of [the Option A blueprint](#recommended-implementation-blueprint)** plus:

1. **`sase-core` (`crates/sase_core/src/plan/validate.rs` + `crates/sase_core_py/src/plans/tests.rs`):** Replace `is_tale_size` with `is_plan_size` so `Authoring`, `Launch`, and `Archived` modes accept all five sizes; **delete** the `(PlanValidationMode::Launch, "large" | "xlarge")` downgrade-to-`medium` branch (`validate.rs:910-924`) while retaining missing-size `Launch` fallback to `medium`; update `TALE_SIZE_FIELD_TYPE` and `TALE_SIZE_DESCRIPTION`; update `tale_size_is_required_strict_and_normalized`; land `sase-core` first and advance `sase-core-revision.txt` (and release/bump `sase-core-rs` wheel floor per `docs/rust_backend.md`).
2. **`sase` display, tests, and docs:** Widen `_AUTHORED_TALE_SIZES` in `src/sase/main/plan_show_render.py:55` to all five sizes so `large`/`xlarge` are not badged `(default)`; flip downgrade assertions in `tests/test_plan_validate.py`, `test_plan_gates_validation.py`, `test_axe_run_agent_exec_plan_followup_model_selection.py`, `test_plan_display.py`, and `tests/main/test_plan_show_render.py`; verify `large`/`xlarge` tales still inject no `#plan` and still stamp `role:code` commit expectations (`expect_commit` honored); and update `memory-sase-sizes.template.md`, `sase_plan.md`, `plan_explain.py`, and the 7 reference docs (`plan-format.md`, `directive-composition.md`, `models.md`, `llm-provider-behavior.md`, `agent-workflows.md`, `agents-main-deck.md`, `agents-tab-panels.md`) to document that `large`/`xlarge` means `#plan` on tasks/phases and user-requested direct flagship coding on tales.
