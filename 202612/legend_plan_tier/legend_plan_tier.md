# Legend Plan Tier: Critique, Architecture, and UX Design

> **Research query:** Evaluate the `^legend-tier` task in `~/bob/sase.md` and determine the best way to design and implement it so the feature is intuitive, reliable, and beautiful. Critique whether the plan is a good idea or warrants a different approach, clearly call out any justified requirement adjustments, and conclude with a recommended solution.

![Legend plan tier overview infographic: one plan for multiple epics, showing corpus stats (69 of 1,357 epics spawned multiple child epics, 4 declared multiple xlarge phases up front), three qualification rules (existing research, 2+ xlarge phases, human approval), reuse of the existing epic engine, and two-track progress (2/4 epics landed, 5/7 support phases done)](legend_plan_tier_infographic.png)

## Bottom line

**Verdict: Build `tier: legend`** as a high-threshold, research-backed third plan-file tier (`tale | epic | legend`) layered cleanly over SASE's existing epic phase DAG and `BeadTier.EPIC` execution engine.

A `legend` is warranted when — and only when — an upfront, pre-existing research artifact already justifies coordinating **two or more child epics (`size: xlarge` phases)** alongside optional supporting and rollout-gate phases under one shared goal. By enforcing [structural guardrails](#frontmatter-schema) and [human-only approval](#autonomy-floors-and-child-phase-safeguards) in `sase-core`, projecting `tier: legend` across [every TUI and CLI surface](#visual-identity-and-ux-design), and reusing [`BeadTier.EPIC` storage plus `EpicApproval` gate transport](#bead-storage-and-gate-transport), SASE gets an intuitive, reliable, and visually unmistakable multi-epic program tier with zero bead-store or cross-client wire breakage.

---

## Critique and empirical evidence

### Does the corpus justify a third tier

Under `decisions:corpus-before-mechanism`, SASE does not add structural machinery ahead of real demand. Auditing all **5,971 committed plans** in `sase/repos/plans/` and recent bead hierarchies confirms that multi-epic umbrella planning is already an established workflow with clear pain points:

| Corpus metric (`sase/repos/plans/`, as of 2026-12-18) | Count | Share |
| --- | ---: | ---: |
| Total committed plans | 5,971 | 100.0% |
| `tier: tale` plans | 4,614 | 77.3% |
| `tier: epic` plans | 1,357 | 22.7% |
| Epics referencing `research:` | 210 | 15.5% of epics |
| Epics that spawned `>= 1` child epic (`parent_bead` children) | 216 | 15.9% of epics |
| Epics that spawned `>= 2` child epics | 69 | 5.1% of epics |
| Epics authored upfront with `>= 1` `xlarge` phase | 6 | 0.44% of epics |
| Epics authored upfront with `>= 2` `xlarge` phases | 4 | 0.29% of epics |

Inspecting all six historical epics authored upfront with `xlarge` phases reveals a sharp structural boundary at **`>= 2` `xlarge` phases**:

| Plan file | Bead | Phases | `xlarge` | `large` | Research-backed? | Actual shape |
| --- | --- | ---: | ---: | ---: | :---: | --- |
| `202608/artifacts_pane_contract.md` | `sase-m6` | 10 | 1 | 5 | No | Single epic with 1 oversized phase |
| `202610/sase_sh_docs_redesign.md` | `sase-1le` | 20 | 1 | 0 | Yes | Single epic with 1 deferred phase |
| `202608/supervised_proc_shells.md` | `sase-m9` | 3 | **3** | 0 | No | Deliberate 3-epic umbrella |
| `202611/notification_log_audit_fixes.md` | `sase-1tz` | 4 | **4** | 0 | Yes | Deliberate 4-epic audit program |
| `202611/red_ci_repair.md` | `sase-1rq` | 5 | **5** | 0 | Yes | Deliberate 5-project CI repair program |
| `202612/bob_loop_umbrella.md` | `sase-1yx` | 11 | **4** | 1 | Yes | **Canonical legend** (4 epics + 7 support/go-live phases) |

In the most recent 30-day window (2026-11-18 through 2026-12-17, `57` epic beads / `323` phase beads), `5` parent epics spawned multiple child epics, `2` of which (`sase-1tz` and `sase-1yx`) were deliberate upfront multi-`xlarge` programs while `2` others were nested *inside* `sase-1yx` (`sase-1yx.6.1.12.1`). That confirms two things:

1. **Intentional multi-epic programs exist and hurt today:** On `sase-1yx` (`plan:202612/bob_loop_umbrella.md`), the author (`1n5`) read `research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md` (verified `status: exact` in `+sase` via `sase artifact show`), designed an 11-phase two-track DAG (4 `xlarge` build epics running unattended + 1 `large` supporting `Rails` phase + 2 prep/pilot phases + 4 gated go-live phases), and had to hack around missing tier semantics with prose research links, a custom `child_plans` decision, and identical `epic` badges everywhere.
2. **Legends must be authored upfront, never inferred retroactively from descendants:** When `sase-1yx.2` (`size: large`, `Rails`) discovered it needed a supporting child epic (`sase-1yx.2.1`), `sase-1yx` still represented **4 promised product epics**, not 5. Counting raw descendant beads or auto-promoting any branching epic into a legend would shift the denominator mid-flight and misclassify deep internal sub-epics as legends.

### Lessons from the deleted legend runtime

Commit `1815d551553a` (`feat!: remove legend and myth planning flows`, 2026-07-09) deleted an earlier, fundamentally different `legend` implementation that used a dedicated `legends/` directory, `BeadTier.LEGEND`, `legend_bead_id`, `epic_count`, and a separate `sase bead work` loop that spawned `N` planners without phase beads.

That older design failed because `epic_count` drifted from real work, could not express mixed prep/rollout dependencies like `sase-1yx`'s build-and-live DAG, and duplicated launch, recovery, and landing logic. **The new `legend` tier succeeds precisely by NOT rebuilding a second execution engine:** it keeps files in `plans/YYYYMM/`, compiles onto `IssueType.PLAN` + `BeadTier.EPIC` phase DAGs, and puts all new value into **upfront validation, autonomy safety, research lineage, and program-level UX**.

### Four failure modes and design defenses

1. **Premature Legend Syndrome (LLM tier inflation):** Models gravitate toward grand labels. Without mechanical friction, agents will propose `tier: legend` for ordinary 5-phase epics whenever a research doc is nearby.
   - *Defense:* Enforce **`>= 2` `xlarge` phases** and **[pre-existing, non-self-created `research:`](#two-layer-plugin-independent-research-validation-and-lineage)** in validation, plus explicit negative guidance in `/sase_plan` (*"Choose the smallest tier that fits; if one epic suffices or no fitting research exists, write `tier: epic`"*).
2. **Multi-host & cross-client wire breakage:** Adding `BeadTierWire::Legend` to `sase--beads` or inventing a new `LegendApproval` notification action would break deserialization on un-upgraded hosts (`apollo`, `mac`) and drop interactive keyboards/PDFs in `sase-telegram` and `sase_gateway` (`mobile_api_v1.json`) until lockstep upgrades.
   - *Defense:* Reuse `BeadTier.EPIC` in the bead store and `EpicApproval` / `epic_plan` as the gate transport (`payload.authored_tier = "legend"`, `action_data.plan_tier = "legend"`), while evaluating autonomy in `sase-core` under `gate_kind = "legend_plan"` (`PRIVILEGED_KINDS`).
3. **Silent false-`Done` on canceled child epics (core bug uncovered during research):** In `crates/sase_core/src/bead/mutation/close_remove.rs:688–712`, closing a child `Plan` bead with `Canceled` or `Superseded` checks `delegated_child_done` only when `parent` is a `delegated_task_parent`, *not* when `parent` is `IssueTypeWire::Phase` — meaning a canceled child epic automatically closes its parent `Phase` bead as `Done` (`"delegated work landed"`)!
   - *Defense:* [Guard `IssueTypeWire::Phase` delegated auto-close](#completion-safety-and-epic-progress) in `close_remove.rs` with the same `BeadResolutionWire::Done` check (a 4-line core fix requiring zero bead-schema changes) so canceled or superseded child epics never mark a phase complete.
4. **Binary `if tier == "epic" else "tale"` landmines & `#research/plan` contradiction:** Over 30 call sites in `sase` and `sase-core` treat plan tiers as binary (e.g., `project_stats/plans.rs` buckets non-`"epic"` plans as `Tale`, and `cli_work_from_plan.py` passes hardcoded `"epic"` to `archive_plan_file`), and `sase-research-artifacts`'s `xprompts/research_plan.md` (rule 7) currently tells `#research/plan` to *"plan the first independently landable [epic] and list the rest as follow-ups."*
   - *Defense:* [Migrate behavioral checks to `is_multi_phase_tier()`](#five-critical-landmines-to-guard-against), pass `authored_tier` through archiving, bump `PLANS_CACHE_SCHEMA_VERSION` (`3 → 4`), and update `sase-research-artifacts` rule 7 in a clean independent plugin commit.

---

## Requirement adjustments and researcher adjudication

### Recommended adjustments to initial requirements

Recommended adjustments to `~/bob/sase.md#^legend-tier`:

| # | Initial note in `^legend-tier` | Recommended adjustment | Justification |
| --- | --- | --- | --- |
| **A1** | *"The phases that will create epics in a legend should always have a size of 'xlarge'. The legend can contain other, non-xlarge phases..."* | **Require `>= 2` phases with `size: xlarge`** as a validator error in `authoring`/`archived` modes (warning in `launch` mode). | Empirically separates every true multi-epic program (`3–5` `xlarge` phases) from single epics with one deferred phase (`sase-m6`, `sase-1le`). Blocks single-epic inflation mechanically. |
| **A2** | *"Think hard about what other fields (if any) we should require on legend plans."* | **Upgrade `phases[].description` from warning to required error** on all phases of a legend (`<id>: <scope>` prefix convention); add **no other required fields** (reject `summary`, `phases[].plans`, `repos`, `tracks`). | Every `xlarge` phase launches an autonomous child-epic planner whose primary scope contract is `phases[].description`. Requiring `summary` or `phases[].plans: epic` adds redundant YAML ceremony (`goal` and `size: xlarge` already carry those facts). |
| **A3** | *"...require a `research` field that points to a research artifact somewhere... sase-research-artifacts plugin repo needs to remain independent... agent MUST already know of a research file that fits (they should NOT attempt to create the research file themselves)."* | **Accept `research` as a string scalar or 1–5 unique list** of canonical non-plan document/file artifact refs (`research:...`, custom `<doc>:...`, `file:explicit:...`, `file:<path>`, `attachment:...`) or safe repo-relative file paths (`docs/...`); **reject** `plan:`/`bead:`/operational refs, `@` prefixes, URLs, and **same-turn self-created/dirty files** (plus require an [audited read](#figure-research-verification) when an agent cites an artifact ref). | Keeps 1-report YAML concise while supporting multi-report synthesis; keeps `sase-research-artifacts` 100% optional; closes the loophole of citing an old `plan:` or `bead:` as fake research; mechanically enforces the no-self-creation rule. |
| **A4** | *"This should work a lot like the 'epic' tier..."* | **Make `legend` human-review-only in autonomy** (`"legend_plan"` in `sase-core` `PRIVILEGED_KINDS`, never auto-approved by `%auto` / `standard` / `epic`) and set **`escalation.floors.legend_plan: "@xlarge"`** (up from `@large` on `epic_plan`). | Approving a legend authorizes multiple child epics and dozens of downstream agents. One deliberate human review at the top level — authored by an `@xlarge`-floor model — preserves unattended child-epic execution afterward. |
| **A5** | *(Implicit nesting behavior)* | **Forbid nested legends:** reject `sase plan propose` for `tier: legend` when the proposing agent's active bead is a `phase` or `plan` bead (allow top-level or `task`-bead parent only). | Bounds orchestration cleanly to `Legend → Epic → Phase/Tale` and prevents recursive umbrella sprawl inside child phases. |
| **A6** | *(Implicit child-phase autonomy & rollup)* | **Park unplanned child epics from non-`xlarge` legend phases for [human review](#figure-child-epic-review)**, and **require [`BeadResolutionWire::Done`](#figure-phase-completion) before auto-closing a parent `Phase` bead** in `sase-core`. | Preserves `large` supporting phases (like `sase-1yx.2` `Rails`) while ensuring an unexpected expansion into a full child epic is reviewed, and prevents a `Canceled` child epic from marking a promised phase `Done`. |

### Resolution of disagreements across independent reports

Resolution of key disagreements across the independent reports (`cdx`, `grk`, `gem`):

| Topic | `cdx` | `grk` | `gem` | Lead resolution (verified against codebase) |
| --- | --- | --- | --- | --- |
| **Where plan validation lives** | `sase-core` (Rust) | Claimed Python-only (`plan_validate.py`) | `sase-core` (Rust) + Python host checks | **`sase-core` Rust + Python host resolution.** `src/sase/sdd/plan_validate.py:155` is a thin adapter over `require_rust_binding("plan_validate")` (`decisions:rust-core-required`). |
| **Does `sase-1yx` qualify as a legend?** | Yes | Claimed No (misread `+dev` prose note at line 79) | Yes | **Yes.** `bob_loop_umbrella.md:135` cites `research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md`, which resolves with `status: exact` in `+sase` and was read by author `1n5`. |
| **Gate kind & notification transport** | New `LegendApproval` / `legend_plan` adapter | New `legend_plan` gate kind | Reuse `EpicApproval` / `epic_plan` + `authored_tier: "legend"` + `legend_plan` autonomy kind | **Reuse `EpicApproval` / `epic_plan` transport + `"legend_plan"` autonomy kind.** Verified in `sase-telegram` (`formatting.py:512,1066`, `sase_tg_outbound.py:291`) and `sase_core::notifications::mobile`: a new action drops Telegram keyboards/PDFs and breaks `mobile_api_v1.json`, whereas `EpicApproval` works on day 1 everywhere while `kind_validation/plan.py` pins edits strictly to `payload.authored_tier` (`"legend"`). |
| **Extra YAML fields (`plans: epic`, `summary`)** | Add `phases[].plans: epic` | Add top-level `summary` (`<= 140` chars) | Neither; require `phases[].description` | **Neither.** Bryan explicitly designated `size: xlarge` as the epic-phase marker (`plans: epic` duplicates `size: xlarge`), and `goal` already provides the concise summary across plans. |
| **Allowed `research:` targets** | Single canonical doc/file ref; reject `plan:`, paths, URLs | 1–5 canonical doc refs; reject `plan:`, paths, URLs | Scalar or list of refs, paths, or `http(s)://` URLs | **Scalar or 1–5 list of non-plan doc/file refs or safe repo-relative paths; reject `plan:`/operational refs and `http(s)://` URLs.** Rejecting `plan:`/`bead:` closes the gate-bypass loophole (`cdx`/`grk`); allowing safe repo-relative paths supports zero-plugin repos (`gem`); rejecting URLs keeps host checks deterministic and offline. |
| **Phase & Land `%auto` overrides** | Keep `epic_phase` / `epic_land` roles; manual gate on unplanned non-XL child epic | Hardcode `%auto:epic` on XL, `%auto:tale` on L, strip `%auto` from Land | Keep `epic_phase` / `epic_land` roles | **Keep `autonomy.roles` (never override a stricter user config like `manual`!) + park unplanned child epics from non-`xlarge` legend phases.** Hardcoding `%auto:epic` would bypass `epic_phase: manual`, and stripping `%auto` from `epic_land` breaks standard land integration tales (`bd/land_epic` lines 2538–2558). |
| **Visual accent & glyph** | Apricot `#FFAF87`, keep `▤` | Coral `#FF875F`, no glyph | Mythic orange `#FF8700`, `✵` glyph, `📜` `[legend]` | **`#FF8700` + `✵` + `📜` `[legend]`**, paired with `cdx`'s live **`2/4 epics · 5/7 support`** progress breakdown and selection-row foreground contrast safety on `#205EA6`. |

---

## Recommended architecture

### Tier qualification and proposal guardrails

```mermaid
---
title: "When does a proposal qualify as a legend, and how is it gated?"
accTitle: "Legend tier qualification and proposal guardrails"
accDescr: "Decision tree routing single-coder work to tale, single-clan multi-phase work to epic, and multi-epic research-backed programs through nesting, floor, and human review checks."
config:
  layout: dagre
  flowchart:
    rankSpacing: 16
    nodeSpacing: 12
    wrappingWidth: 200
---
flowchart TD
  Q1{{"`**Fits one coder?**`"}}
  Q2{{"`**2+ xlarge phases?**`"}}
  Q3{{"`**Existing research ref?**`"}}
  Q4{{"`**Nested in phase?**`"}}
  Q5{{"`**At @xlarge floor?**`"}}
  TALE["`**Author tale**<br/>Single-coder plan`"]
  EPIC["`**Author epic**<br/>Single multi-phase clan`"]
  FAIL["`**Reject proposal**<br/>Nested or self-created`"]
  ESC["`**Proposed: escalate**<br/>Pipe draft to @xlarge`"]
  REV["`**Proposed: Legend Review**<br/>Human-only gate`"]

  Q1 -->|Yes| TALE
  Q1 -->|No| Q2
  Q2 -->|No| EPIC
  Q2 -->|Yes| Q3
  Q3 -->|"No (missing)"| EPIC
  Q3 -->|"Self-created"| FAIL
  Q3 -->|"Yes (pre-existing)"| Q4
  Q4 -->|Yes| FAIL
  Q4 -->|No| Q5
  Q5 -.->|"No (proposed)"| ESC
  Q5 ==>|Yes| REV
  ESC -.->|"re-proposes"| REV

  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3

  class Q1,Q2,Q3,Q4,Q5 decision
  class TALE,EPIC,ESC,REV outcome
  class ESC proposed
  class REV proposed
  class FAIL risk
```

*Caption: A planner selects `legend` only when two or more `xlarge` epic-creating phases and a pre-existing research artifact both exist; `sase plan propose` rejects self-created research or phase-nested legends, escalates sub-`@xlarge` models, and always parks at a human-only Legend Review gate (arrows trace routing order; converging arrows into `Author epic`, `Reject proposal`, and `Proposed: Legend Review` mean any single incoming branch suffices).*

### Cross-repository ownership boundaries

Ownership boundaries across `sase-core`, `sase`, and plugins:

```mermaid
---
title: "How does a legend reuse epic execution across SASE boundaries?"
accTitle: "Legend ownership across sase-core, sase host, and optional plugins"
accDescr: "Shows sase-core owning legend schema, autonomy, and phase close guards while sase reuses EpicApproval transport, BeadTier.EPIC execution, and pluggy reference lookup."
config:
  layout: dagre
  flowchart:
    rankSpacing: 24
    nodeSpacing: 16
    wrappingWidth: 180
    padding: 16
    subGraphTitleMargin:
      top: 6
      bottom: 18
---
flowchart TB
  subgraph CORE["sase-core (Rust)"]
    VAL["`**Proposed schema & floor**<br/>2+ xlarge + @xlarge`"]
    POL["`**Proposed policy & close**<br/>Always ask + Done guard`"]
  end
  subgraph HOST["sase (Python host and TUI)"]
    GATE["`**EpicApproval gate**<br/>authored_tier: legend`"]
    REG["`**Pluggy ref lookup**<br/>file: or doc provider`"]
    DAG["`**Epic bead clan**<br/>BeadTier.EPIC + land`"]
    UI["`**Proposed Legend UX**<br/>#FF8700 + epic counts`"]
  end
  subgraph PLUG["Optional plugin"]
    RES["`**sase-research-artifacts**<br/>research: sidecar ref`"]
  end

  VAL -.->|"validates"| GATE
  POL -.->|"parks for human"| GATE
  GATE -.->|"verifies ref"| REG
  GATE ==>|"approves"| DAG
  POL -.->|"guards rollup"| DAG
  DAG -.->|"derives-from"| REG
  DAG -->|"projects tier"| UI
  REG -.->|"if installed"| RES

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3

  class VAL,POL focus
  class VAL proposed
  class POL proposed
  class GATE,REG,DAG,UI outcome
  class UI proposed
  class RES muted
  style CORE fill:none,stroke:#3B78C2
  style HOST fill:none,stroke:#2E7D4F
  style PLUG fill:none,stroke:#6B7280
```

*Caption: `sase-core` owns deterministic legend validation, human-only autonomy, `@xlarge` capability floors, and `Done`-only phase close rollups, while `sase` reuses `EpicApproval` gate transport, `BeadTier.EPIC` clan execution, and generic pluggy reference lookup so `sase-research-artifacts` remains completely optional (dotted lines show proposed enforcement/resolution hooks; converging arrows into `EpicApproval gate` and `Epic bead clan` apply together).*

### Frontmatter schema

`tier: legend` extends the multi-phase (`epic`) schema in `crates/sase_core/src/plan/validate.rs`:

| Field | Rule on `tier: legend` | Diagnostic on violation |
| --- | --- | --- |
| `tier` | Required literal `legend` (`PlanTier::Legend`, `is_multi_phase() == true`). | `tier-invalid` / `tier-mismatch` |
| `title`, `goal` | Required non-empty strings (inherited from common plan schema). | `required-missing` |
| `research` | **Required.** Single string scalar or list of **1 to 5** unique non-empty strings. Normalized to `Vec<String>` on `ValidatedPlanWire` (`#[serde(default, skip_serializing_if = "Vec::is_empty")]`, keeping `PLAN_WIRE_SCHEMA_VERSION = 3`). On `tale` or `epic`, emits inert warning `research-inert-field` so downgrading a draft legend to an epic is frictionless. | `required-missing`, `research-empty`, `research-too-many`, `research-duplicate` |
| `phases` | **Required** non-empty list with **at least 2 phases declaring `size: xlarge`** (error in `authoring`/`archived` modes; warning in `launch` mode). Non-`xlarge` phases (`xsmall`, `small`, `medium`, `large`) are freely allowed for prep, shared rails, pilot checks, and rollout gates. | `legend-too-few-xlarge-phases` (*"found N xlarge phase(s); legend plans coordinate at least 2 child epics — use `tier: epic` or declare >= 2 `xlarge` phases"*) |
| `phases[].description` | **Required non-empty string** on every phase in a legend (upgraded from `epic`'s warning in `authoring`/`archived` modes), following the `<id>: <scope>` convention so child-epic planners receive a self-contained brief. | `legend-phase-description-missing` |
| `phases[].id`, `title`, `depends_on`, `size`, `model`, `expect_commit` | Inherited from `epic` (`expect_commit` applies only to `xsmall`/`small`/`medium` direct phases; `large` and `xlarge` launch with `#plan`). | Existing phase codes |
| `model`, `decisions`, `patch`, `bug_id`, `parent_bead`, `links` | Optional, inherited from `epic` (`parent_bead` pointing to a `phase` or `plan` bead is rejected at `sase plan propose`). | Existing codes / `legend-nested-not-allowed` |
| Top-level `size`, `expect_commit` | Forbidden (same as `epic`: `epic-inert-field` / `legend-inert-field`). Unknown keys (`epic_count`, `legend_bead_id`) remain hard errors. | `legend-inert-field`, `unknown-key` |

Example frontmatter modeled directly on `sase-1yx`:

```yaml
---
tier: legend
title: "Bob → SASE agent loop · epics 2–5"
goal: "#agent on an open Bob task yields one named SASE worker and a 20-second review; each loop epic builds unattended and goes live through its own gate."
research: research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md
phases:
  - id: prep
    title: "Supersede duplicate hop-3 planner and bind umbrella chip"
    size: small
    depends_on: []
    description: "prep: retire the dev hop-3 follow-up and bind one Bob tracking chip."
  - id: rails
    title: "Survive reboots and failed gates across multi-week runs"
    size: large
    depends_on: []
    description: "rails: plan and land reboot recovery and gate-failure surfacing."
  - id: dispatch
    title: "Epic 2 · #agent dispatch"
    size: xlarge
    depends_on: [prep]
    description: "dispatch: author and land the child epic turning #agent into one named, gated worker."
  - id: live-dispatch
    title: "Go live · epic 2 dispatch on athena"
    size: medium
    depends_on: [dispatch]
    description: "live-dispatch: gate enabling live dispatch on athena after pilot checks."
  - id: enforcement
    title: "Epic 3 · approved launch and attested Agent Card actions"
    size: xlarge
    depends_on: [dispatch, rails]
    description: "enforcement: author and land approved-launch admission and host-attested review actions."
---
```

### Two-layer plugin-independent research validation and lineage

**Layer 1 — Deterministic offline syntax in `sase-core` (zero plugin coupling):**

- Reject leading `@` (`research-at-prefix`: *"omit leading `@`; write bare canonical ref"*), placeholders (`TBD`, `TODO`, `none`, `n/a`, `<...>`, `research-placeholder`), fragments on unsupported kinds, `http(s)://` URLs (`research-url-not-allowed`: *"cite a resolvable artifact reference or repo-relative file path; place external URLs in the plan body"*), and absolute or `~/` paths or `..` segments (`research-unsafe-path`).
- If the entry contains `:`, parse with `sase_core::artifact_ref::parse_artifact_ref`:
  - **Accept** `ArtifactRefKindWire::File` (`file:explicit:<hex24>`, `file:default:<hex24>`, `file:<path>`) and `ArtifactRefKindWire::Document { role }` where `canonical_role` is **not** in `{"plan", "plans", "chop", "job"}`. This natively accepts `research:...` (when `sase-research-artifacts` is used), any user-configured inline sidecar/document provider (`study:...`, `rfc:...`, `design:...`), and `attachment:...` without naming any plugin in `sase-core`.
  - **Reject** `plan:`/`plans:`, `chop:`/`job:`, and operational kinds (`bead:`, `stitch:`, `commit:`, `patch:`, `goal:`, `agent:`, `tool:`, `chat:`, `bug:`) with `research-kind-not-allowed` so an agent can never cite an old plan, commit, or bead to bypass the research requirement.
- If the entry has no `:`, accept a clean repo-relative file path (`docs/research/architecture.md`) so a standalone repository with zero plugins and zero configured `artifact_refs.file.roots` still works out of the box.

**Layer 2 — Host resolution, anti-self-creation, and lineage in `sase` (`authoring` / `sase plan propose` only; skipped in CI `archived` mode so committed-plan CI stays plugin-free):**

- **Existence & readability:** For `<kind>:<arg>`, verify `<kind>` is registered in `parsable_artifact_ref_kinds()` (`legend-research-unknown-kind` if missing) and `resolve_cli_reference(entry)` resolves to a readable, non-empty text/Markdown document (`status in {"exact", "drifted", "vcs_backed"}`; `legend-research-unresolved` otherwise). For a repo-relative path, verify `(workspace_root / entry).is_file()` and non-empty UTF-8 (`legend-research-missing-file`).
- **Mechanical anti-self-creation & audited-read guard:** At `sase plan propose`, inspect dirty/untracked paths in the primary workspace and any repositories opened in the current agent run (`sase repo log` / git status), plus same-turn `file:explicit:` creations by the proposing agent. If any `research:` target was created or modified in the current turn, fail closed with `legend-research-self-created` (*"Legend plans require pre-existing research; do not create or modify the research artifact in the planning turn"*). When proposed inside an agent turn and the target is an artifact ref, also verify an attributable `ArtifactReadEvent` exists in the current session/handoff chain (`legend-research-unread`, instructing `sase artifact read <ref> "<reason>"` — skipped for direct human CLI validation).

[The research-verification diagram](#figure-research-verification) contrasts archived validation, which stops at offline syntax, against proposals that verify the source and check audited reads for agent-cited artifacts.

<div id="figure-research-verification">

```mermaid
---
title: "Which Legend research checks run offline?"
accTitle: "Proposed research checks for archived plans and proposals"
accDescr: "Archived validation stops after offline syntax checks. Proposals also require readable pre-existing research. Agents citing artifacts must show a recorded read."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 248
    padding: 12
---
flowchart TD
  CORE["`**Proposed syntax check**<br/>Validate offline`"]
  MODE{{"`**Which context?**`"}}
  CI["`**Syntax only**<br/>No live lookup`"]
  HOST["`**Verify the source**<br/>Readable, nonempty text`"]
  SAME{{"`**New or edited this turn?**`"}}
  BLOCK["`**Reject proposal**<br/>Research must predate turn`"]
  LOG{{"`**Agent citing an artifact?**`"}}
  READ["`**Require audited read**<br/>Session or handoff chain`"]
  SKIP["`**Skip read log check**<br/>Human or relative path`"]
  CORE -.-> MODE
  MODE -.->|"Archived validation"| CI
  MODE -.->|"Plan proposal"| HOST
  HOST -.-> SAME
  SAME -.->|"Yes"| BLOCK
  SAME -.->|"No"| LOG
  LOG -.->|"Yes"| READ
  LOG -.->|"No"| SKIP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class CORE,CI,HOST,READ,SKIP focus
  class MODE,SAME,LOG decision
  class BLOCK risk
  class CORE,MODE,CI,HOST,SAME,BLOCK,LOG,READ,SKIP proposed
```

_Proposals require readable research that predates the planning turn, and agents citing artifact references must also have a recorded read._

</div>

**Automatic `derives-from` link & child-phase propagation:**

- Add `src/sase/artifact_links/derive/_plan_research.py` (mirroring `_plan_implements.py`, writing via the machine outbox per `decisions:machine-link-writes-off-primary`): every canonicalizable `research:` ref automatically emits `plan:<relpath> derives-from <research_ref>`, deduplicating any matching `links:` entry.
- In `sase bead read` (`src/sase/bead/cli_detail_sections.py`), render a `RESEARCH` section on the legend bead *and* directly beneath `EPIC PLAN` on every child phase bead of a legend, so every `xlarge` child-epic planner sees the governing research reference immediately on its first `sase bead read`.

### Bead storage and gate transport

**Bead model (`IssueType.PLAN` + `BeadTier.EPIC`, verified):** `crates/sase_core/src/bead/wire.rs` defines `enum BeadTierWire { Plan, Epic }` as a closed serde enum without `#[serde(other)]`. Keeping legend beads on `IssueType.PLAN` + `BeadTier.EPIC` guarantees 100% multi-host compatibility (`athena`, `apollo`, `mac`) and preserves all ~28 epic scheduling, preclaim, recovery, `%w(bead=...)`, and land-cascade paths unchanged. Display surfaces project `tier: legend` from the linked plan file via `cached_plan_tier` (mtime/size-cached off-thread).

**Shared `EpicApproval` / `epic_plan` gate transport with strict `authored_tier` pinning:**

- `sase plan propose` on a legend creates an `epic_plan` gate (`notification.action = "EpicApproval"`) carrying `payload.authored_tier = "legend"`, `action_data.plan_tier = "legend"`, `action_data.plan_research = primary_ref`, and `action_data.plan_epic_phase_count = str(xl_count)`.
- Update `notification_gates/kind_validation/plan.py` and `adapter_plan.py::validate_plan_edited_resource` so `epic_plan` gates accept `payload.authored_tier in {"epic", "legend"}` and validate both the initial `plan.md` resource and any `e` (`edit_plan`) edits strictly against `payload.authored_tier` (`"legend"`), preventing an in-modal edit from silently dropping `research:` or `< 2` `xlarge` phases.
- Because `sase-telegram` (`formatting.py:512` wraps `validate_plan(..., "epic")` in a safe `try/except` fallback while `load_gate_view` reads `expected_kind="epic_plan"`) and `sase_gateway` (`MobileActionKindWire::EpicApproval`) already handle `EpicApproval`, remote review, decision sheets, and PDF attachments work on day 1 across every host and client.

### Autonomy floors and child-phase safeguards

**Autonomy & `@xlarge` capability floor (`sase-core`):**

- Add `"legend_plan"` to `PRIVILEGED_KINDS` in `crates/sase_core/src/autonomy/evaluate.rs` (always returns `outcome: "ask", rule: "not_auto_allowable"`, leaving `canonical_policy_json` digests unchanged) and map `Some("legend") => "legend_plan"` in `fleet_auto_approved`.
- In `notification_gates/service_evaluation.py` and `_plan_gate_metadata.py` (`plan_auto_covers_tier`, `recorded_auto_covers_plan`), route `authored_tier == "legend"` to `gate_kind = "legend_plan"` so bare `%auto`, `%auto:epic`, `standard`, and `epic` profiles never auto-approve a legend.
- Add `EscalationTrigger::LegendPlan` (`floors.legend_plan`, default `"@xlarge"` in `src/sase/default_config.yml` and `sase-core`) so any sub-`@xlarge` agent attempting `sase plan propose` on a legend escalates once with its draft (`decisions:escalation-floors`).

**Child-phase autonomy & non-`xlarge` expansion guard:**

- Keep `autonomy.roles.epic_phase` and `autonomy.roles.epic_land` authoritative (never escalate above a user's `manual` or `tale` setting).
- Add one targeted safeguard at `sase plan propose` / `service_evaluation.py`: if the proposing agent's active bead is a **non-`xlarge` phase of a `legend` plan** and it proposes `tier: epic`, override gate evaluation to `ask` (human review) even under `epic_phase: standard`. Planned `xlarge` epic phases still auto-approve their child epics under `epic_phase: standard`, while unplanned scope expansions from a `large` support phase pause for human confirmation.
- Add a tier-aware line in `work_prompt.py` (`render_multi_prompt`) for `xlarge` phases of a legend reminding the worker that it owns one commissioned child epic of a legend (and pointing to `RESEARCH` in `sase bead read`), while allowing a `tale` fallback if earlier phases already satisfied most of the scope rather than forcing ceremonial multi-phase inflation.

[The child-epic review diagram](#figure-child-epic-review) shows the proposed approval branches: phase policy governs planned `xlarge` epics, whereas epics from smaller support phases always route to human review.

<div id="figure-child-epic-review">

```mermaid
---
title: "Which child epics need human review?"
accTitle: "Proposed child epic review rules after Legend approval"
accDescr: "A support phase always needs a person to approve an unexpected epic. For a planned epic the phase policy controls approval."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 22
    wrappingWidth: 240
---
flowchart TD
  CHILD["`**Proposed Legend rules**<br/>A phase proposes an epic`"]
  SIZE{{"`**Which phase size?**`"}}
  POLICY{{"`**Which phase policy?**`"}}
  EXTRA["`**Human review**<br/>Unplanned support epic`"]
  AUTO["`**Automatic approval**<br/>Planned child epic`"]
  ASK["`**Human review**<br/>Planned child epic`"]
  CHILD -.-> SIZE
  SIZE -.->|"xlarge"| POLICY
  SIZE -.->|"Any smaller size"| EXTRA
  POLICY -.->|"Standard"| AUTO
  POLICY -.->|"Manual or tale"| ASK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class CHILD,EXTRA,ASK focus
  class SIZE,POLICY decision
  class AUTO outcome
  class CHILD,SIZE,POLICY,EXTRA,AUTO,ASK proposed
```

_Under standard policy, planned child epics qualify for automatic approval, while unexpected epics from support phases always need human review._

</div>

### Completion safety and epic progress

**Core phase-close `Done` guard (`crates/sase_core/src/bead/mutation/close_remove.rs:688–712`):** Today, closing a child `Plan` bead with `Canceled` or `Superseded` checks `delegated_child_done` only when `parent` is a `delegated_task_parent`, *not* when `parent` is `IssueTypeWire::Phase` — meaning a canceled or superseded child epic automatically closes its parent `Phase` bead as `Done` (`"delegated work landed"`). Extend the existing `delegated_child_done` check in `close_one_and_delegated_parent` so `IssueTypeWire::Phase` parents (not just `delegated_task_parent`) auto-close as `Done` (`"delegated work landed"`) **only** when the closing child `Plan` has `resolution == BeadResolutionWire::Done` (and at least one child `Plan` resolved `Done`). A `Canceled` or `Superseded` child epic leaves the phase bead open for retry or deliberate handling.

**The central UX principle — promised epics vs. supporting work:** Across every review and live-progress surface, SASE should separate **commissioned `xlarge` epic phases** from **non-`xlarge` supporting/gate phases** rather than flattening `sase-1yx` into `"11 phases"` or counting incidental sub-epics:

- At review: **`4 epics (XL) · 7 support phases · 6 waves`**
- While active: **`2/4 epics landed · 5/7 support done`** (counting an `xlarge` phase as landed only when that phase — and its `Done` child epic — has closed with `resolution == Done`; an incidental child epic under a `large` support phase like `Rails` displays nested under `Rails` without changing the `4` promised epics denominator).

[The phase-completion diagram](#figure-phase-completion) contrasts today's false closure against the proposed `Done` check that leaves parent phases open on cancellation or supersession and gates promised epic progress.

<div id="figure-phase-completion">

```mermaid
---
title: "When can a child epic close its phase?"
accTitle: "Delegated phase completion today and under the Legend proposal"
accDescr: "Today canceled or superseded child epics can close their phases as Done. The proposal keeps those phases open and counts only completed xlarge phases with completed epics."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    padding: 10
    wrappingWidth: 220
    subGraphTitleMargin:
      top: 6
      bottom: 16
---
flowchart TB
  subgraph NEXT["Proposed Legend rules"]
    NEW{{"`**Child epic status?**`"}}
    OPEN["`**Open phase**<br/>Retry or review`"]
    DONE["`**Phase closes**<br/>Marked Done`"]
    COUNT["`**Epic progress**<br/>One epic landed`"]
    NEW -.->|"Canceled or<br/>Superseded"| OPEN
    NEW -.->|"Done"| DONE
    DONE -.->|"For an xlarge phase"| COUNT
  end
  subgraph NOW["Today"]
    OLD["`**Child epic**<br/>Canceled or<br/>Superseded`"]
    FALSE["`**Phase marked Done**<br/>Incorrectly closed`"]
    OLD -->|"Closes parent"| FALSE
  end
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class OLD,NEW,OPEN decision
  class FALSE risk
  class DONE,COUNT outcome
  class NEW,OPEN,DONE,COUNT proposed
  style NOW fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Cancellation or supersession leaves the phase open, and a promised epic counts only when both the epic and its xlarge phase reach Done._

</div>

---

## Visual identity and UX design

### Cohesive tier visual language

Collision- and contrast-verified tier visual language:

| Tier | Accent Hex | Pill / Header Style | Row Glyph | Gate Inbox Icon & Badge | Mental Model |
| --- | --- | --- | :---: | --- | --- |
| **Tale** | `#FFD75F` (warm gold) | `bold #FFD75F` | `▤` | `📝` `[plan]` | Single focused story |
| **Epic** | `#AF87FF` (royal purple) | `bold #AF87FF` | `▤` | `🗺️` `[epic]` | Multi-phase clan map |
| **Legend** | **`#FF8700`** (mythic orange, xterm 208) | `bold #FF8700` / pill `bold #1a1a1a on #FF8700` | **`✵`** (U+2735, 1 cell) | **`📜`** `[legend]` | Multi-epic program chronicle |

- **Zero glyph collisions:** `rg "✵|📜" src/sase/` confirms **zero existing uses** across the entire codebase (avoiding `❖` panel-focus chrome, `★` stripped status suffix, `✦` `TaskTriage`, and `◈` `BeadSnooze`).
- **Verified WCAG contrast:** `#FF8700` measures **7.22∶1** (AAA) on TUI dark `#1a1a1a`, **7.14∶1** (AAA) on Flexoki `#1C1B1A`, and **6.19∶1** (AA+) on Flexoki panel `#282726`, while staying unmistakably distinct from `FAILED` red (`#FF5F5F`), `CANCELLED` amber (`#FFAF00`), `TALE` gold (`#FFD75F`), and `EPIC` purple (`#AF87FF`). On highlighted blue selection rows (`#205EA6`, where `#AF87FF` is `2.41∶1` and `#FF8700` is `2.71∶1`), use the active selection's high-contrast foreground token and keep the word `legend` + `✵` explicit so monochrome / `NO_COLOR` terminals lose zero information.

### Per-surface UX specification

1. **`✵ Legend Review` Modal (`PlanApprovalModal` & `ApproveOptionsModal`):**
   ```text
   ✵ Legend Review  CLAUDE(opus)
   ∴ Research: research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md  [R view]
   4 epics (XL) · 7 support phases · 6 waves · Child epics: auto (standard)
   ──────────────────────────────────────────────────────────────────────────────
   [... Decisions rail / folded Markdown plan body ...]
   ──────────────────────────────────────────────────────────────────────────────
   → Launch legend · 4 epics (XL) + 7 support phases · 4 decisions (defaults)
   [Enter: ✵ Legend]  [c: Custom]  [e: Edit]  [R: Research]  [r: Reject]  [f: Feedback]
   ```
   - Header switches from `Epic Review` to **`✵ Legend Review`** in `bold #FF8700`.
   - Subheader surfaces the primary `research:` ref (`+N more` when multiple), the **`N epics (XL) · M support phases · W waves`** breakdown, and the **effective child-epic policy** read directly from `autonomy.roles.epic_phase` (`Child epics: auto (standard)` vs `Child epics: ask (manual/tale)`), so the reviewer sees immediately what will run unattended after approval.
   - **`R` quick-preview:** Pressing **`R`** opens the `research:` artifact in `PreviewPanelModal` directly over `PlanApprovalModal` (via pluggy ref resolution or workspace path) and returns to the exact scroll offset and in-progress decision draft on `Esc`/`q`. (Conditional binding: active only when the plan has `research:`.)
2. **Notification Inbox & Toasts (`notification_modal_constants.py`, `_toasts.py`, `plan_summary.py`, `plan_gate_turn/create.py`):**
   - `notification_icon_for_action_data` and `notification_action_badge` inspect `action_data.get("plan_tier") == "legend"` on `EpicApproval` rows (the same pattern already used for `ViewReport` → `🧹 [prune]`) to render **`📜`** and **`[legend]`** in `bold #FF8700`.
   - Toasts & desktop notifications render `Legend ready for @1n5: bob_loop_umbrella.md` with `4 epics (XL) · 7 support · 6 waves · 4 decisions`.
3. **`Artifacts ▸ Plans` Pane (`plans_rendering.py`, `plans_detail.py`, `plan_filter_bar.py`, `_plans.py`, `_plan_display_rendering.py`):**
   - Style tier labels across all three tiers with `plan_tier_presentation(tier).rich_style` (`tale` gold, `epic` purple, `legend` mythic orange) and prefix active/archived legend rows with **`✵ `** in `bold #FF8700` (with compact width shedding on narrow `< 80`-cell panes: shed wave count and age before eliding title).
   - Add `"legend"` to `tier:` filter completions (`tier:legend`) and `by_kind` grouping (`Proposals ▸ Legend`, `Active plans ▸ Legend`, `Archive ▸ Legend`).
   - Add `"research"` right after `"goal"` in `PLAN_PROPERTY_ORDER` and `plan_field_rows`; mark `xlarge` epic-seed phases with **`✵`** and non-`xlarge` support phases with **`◆`** in `_plan_display_rendering.py`.
4. **`Agents` Tab, Statuses, & Clan Summary (`status_buckets.py`, `sase_core::agent_archive::status`, `sase_clan_summary_epic.py`, `agent_session_plan_preview.py`):**
   - Add lifecycle statuses **`LEGEND`** (`Stopped`, placed first in `PENDING_PLAN_REVIEW_STATUSES = ("LEGEND", "EPIC", "TALE", "PLAN")`), **`LEGEND APPROVED`** (`Running`), **`LEGEND CREATED`** (`Done`), and **`LEGEND FAILED`** (`Failed`), plus `LEGEND REJECTED` / `LEGEND CANCELLED` / `LEGEND TIMED OUT`.
   - In `sase_clan_summary_epic.py`, when the linked plan's `authored_tier == "legend"`, switch the header to **`✵ LEGEND · <bead-id>`** in `bold #FF8700`, show the `Research:` row, and render the **[`X/Y epics landed · A/B support done`](#completion-safety-and-epic-progress)** progress summary above the phase/child-epic rollup.
5. **`Artifacts ▸ Beads` Pane, Bead Preview, & `sase bead read` (`bead_plan_links.py`, `beads_rendering.py`, `bead_preview_render.py`, `cli_detail_sections.py`):**
   - Populate `BeadPlanLink.plan_tier` off-thread via `cached_plan_tier(resolved.path)` (zero UI-thread I/O per `tui_perf.md`) so legend-backed epic beads render **`✵ legend`** in the Beads list, **`✵ LEGEND`** + `Research:` in the Bead Preview card and Beads detail panel, and `Tier: epic (legend plan)` + `RESEARCH` in `sase bead read` (including `RESEARCH` beneath `EPIC PLAN` on every child phase bead).
6. **CLI Commands, Statistics, & Skills:**
   - Update `sase plan validate --explain` (`LEGEND_PLAN_EXPLANATION`), `sase plan list`, `sase plan show`, `sase plan search --kind legend` (`sase_core::plan::read::plan_kind_from_tier`), and `sase plan approve [--kind legend]`.
   - Add `PlanTier::Legend` and `plans_legend: Option<u64>` in `crates/sase_core/src/project_stats/plans.rs`, **bumping `PLANS_CACHE_SCHEMA_VERSION` from `3` to `4`**, and render `Legend` counts in `sase stats` and the TUI Statistics tab.
   - Update `src/sase/macros/skills/sase_plan.md` (land on canonical branch first, then deploy via `sase skill init --force` per `generated_skills.md`), author memory decisions via `/sase_memory_write` for `sase/memory/sase_sizes.md` and `sase/memory/sase_beads.md`, and land optional independent follow-ups in `sase-research-artifacts` (`xprompts/research_plan.md` rule 7) and `sase-telegram` (`action_data["plan_tier"] == "legend"` wording).

---

## Implementation sequencing and landmine checklist

Implementation sequencing and landmine checklist for `research.78.plan`:

### Recommended rollout phases

1. **Phase 1 — `sase-core` (Rust core, landed first):**
   - `plan/validate.rs` & `sase_core_py/src/plans/`: `PlanTier::Legend`, `is_multi_phase()`, additive `ValidatedPlanWire.research: Vec<String>` (`PLAN_WIRE_SCHEMA_VERSION = 3` preserved), `LEGEND_FIELDS`, Layer-1 `research` locator/kind validation, `>= 2` `xlarge` phases rule, required `phases[].description`, `research-inert-field` warning on `tale`/`epic`, and `plan_frontmatter_schema("legend")`.
   - `plan/read.rs`: recognize `"legend"` in `plan_kind_from_tier`.
   - `autonomy/evaluate.rs` & `sentences.rs`: add `"legend_plan"` to `PRIVILEGED_KINDS` and map `Some("legend") => "legend_plan"` in `fleet_auto_approved`.
   - `capability_rung/` (`wire.rs`, `decision.rs`): add `EscalationTrigger::LegendPlan` and `floors.legend_plan` (default `"@xlarge"`).
   - `bead/mutation/close_remove.rs`: require `BeadResolutionWire::Done` before auto-closing `IssueTypeWire::Phase` on delegated child plan completion.
   - `agent_archive/status.rs` & `project_stats/plans.rs`: `LEGEND*` status buckets, `PlanTier::Legend` + `plans_legend`, and `PLANS_CACHE_SCHEMA_VERSION = 4`.
2. **Phase 2 — `sase` (ratchet `sase-core-revision.txt`, then Python host, TUI, CLI, & `/sase_plan`):**
   - Tier primitives (`plan_tiers.py`, `plan_tier_presentation.py`, `plan_style.py`, `plan_validate.py`, `plan_properties.py`).
   - Layer-2 host `research:` resolution, anti-self-creation & audited-read checks, nesting ban, non-`xlarge` child-epic manual-review guard, `@xlarge` floor wiring, and `_plan_research.py` `derives-from` link derivation.
   - Archive & bead launch preservation (`archive_plan_file`, `cli_work_from_plan*.py`, `epic_from_plan.py`, `committed_plan_validation.py`, `plan_archive_doctor.py`, `work_prompt.py`, `cli_detail_sections.py`).
   - Gate metadata & review UX (`plan_gate.py`, `_plan_gate_metadata.py`, `kind_validation/plan.py`, `adapter_plan.py`, `service_evaluation.py`, `plan_approval_modal*.py` with [`R` preview](#per-surface-ux-specification), `notification_modal_constants.py`, `_toasts.py`).
   - Plans pane, Beads pane (`BeadPlanLink.plan_tier`), Agents statuses, `sase_clan_summary_epic.py`, `sase plan *` CLI, `sase stats`, `/sase_plan` skill template, help modal (`?`), and tests (including a `sase-1yx`-shaped fixture + TUI snapshot updates).
3. **Phase 3 — Independent plugin follow-ups (separate repos, no core lockstep required):**
   - `sase-research-artifacts`: update `src/sase_research_artifacts/xprompts/research_plan.md` rule 7 so `#research/plan` can propose `tier: legend` when a report justifies `>= 2` upfront epics.
   - `sase-telegram`: read `action_data.get("plan_tier") == "legend"` in `formatting.py`, `decision_keyboard.py`, `decision_receipt.py`, and `gate_completions.py` to display `📜 Legend Review` wording (already works safely as `EpicApproval` before this lands).

### Five critical landmines to guard against

1. **Never overwrite `tier: legend` during archive/launch:** `cli_work_from_plan.py:106`, `cli_work_from_plan_helpers.py:77`, `epic_from_plan.py:102`, and `_cli_work_from_plan_transaction.py` currently pass literal `"epic"` into validation and `archive_plan_file` — thread the plan's actual `authored_tier` (`"legend"` or `"epic"`) while still creating `BeadTier.EPIC` beads.
2. **Audit every binary `tier == "epic"` branch:** Replace multi-phase behavioral checks with `is_multi_phase_tier(tier)` across `plan_summary.py`, `plan_show_render.py`, `_plan_display_loading.py`, `plan_decision_handoff.py`, `plan_archive_doctor.py`, `_agent_associated_plan_summary.py`, and `_plan_archive_approval.py` so `"legend"` never falls into an `else:` tale branch.
3. **Fix `_plan_gate_metadata.py::recorded_auto_covers_plan` (`line 136`):** Today `if tier not in {"tale", "epic"}: return True` treats any unknown tier as auto-covered! Explicitly return `False` for `"legend"`.
4. **Keep CI `archived` validation offline and plugin-free:** `validate_committed_plans.py` (`mode="archived"`) must run only Layer-1 `sase-core` validation, never requiring `sase-research-artifacts` or live sidecar resolution in CI, and must allow `legend` alongside `tale` and `epic` for newly committed plans.
5. **Maintain `?` help modal & 57-char box budget (`ace.md`):** Update `?` help popup entries if `R` or `tier:legend` filter hints are documented, respecting `BOX_WIDTH = 57` / `CONTENT_WIDTH = 50`.

---

## Open questions and recommended defaults

Every open design choice below has a defended default ready for `research.78.plan` to encode in `decisions:` frontmatter:

1. **What locator forms should `research:` accept beyond canonical document/file artifact references (`research:...`, `<doc>:...`, `file:...`, `attachment:...`)?**
   - **Recommended default: [Also accept safe repo-relative file paths (`docs/research/foo.md`), and reject `http(s)://` URLs.](#two-layer-plugin-independent-research-validation-and-lineage)**
   - *Why:* Repo-relative paths let any standalone repo with zero plugins and zero configured `artifact_refs.file.roots` author legends immediately while remaining offline-verifiable on the host; rejecting `http(s)://` URLs prevents unverifiable external links from satisfying the research gate (external URLs remain welcome in the Markdown body).
2. **How strictly should `sase plan propose` enforce the "no self-created research" and "already known" requirement?**
   - **Recommended default: Hard error on same-turn dirty/created files or snapshots (`legend-research-self-created`), plus require an [audited `sase artifact read`](#figure-research-verification) in agent turns for artifact-ref entries.**
   - *Why:* Prompt rules alone drift under LLM pressure; checking workspace/opened-repo git status and the turn's read log enforces Bryan's rule mechanically while leaving direct human CLI runs friction-free.
3. **What happens when a non-`xlarge` supporting phase (`size: large`) inside a legend proposes a child `epic`?**
   - **Recommended default: Allow the proposal, keep it nested under the supporting phase (outside the promised `xlarge` epic count), and [force human gate review (`ask`)](#figure-child-epic-review) even under `epic_phase: standard`.**
   - *Why:* Preserves real-world flexibility (`sase-1yx.2` `Rails`) without letting an uncommissioned child epic launch silently or distort the `"2/4 epics landed"` progress denominator.
4. **Include the `R` in-modal research quick-preview inside `PlanApprovalModal` in v1?**
   - **Recommended default: Yes.**
   - *Why:* Reuses the existing `PreviewPanelModal` and generic artifact-ref resolver with minimal code, letting the reviewer inspect the governing research report in one keystroke without losing scroll position or decision drafts.
5. **Update `sase/memory/sase_sizes.md` and `sase/memory/sase_beads.md` to document `tier: legend`?**
   - **Recommended default: Author as opt-in memory decisions defaulting to `no` (per `#research/plan` rule 6 memory carve-out, so Bryan can toggle `yes` at review time).**
   - *Why:* Keeps the plan compliant with memory-authorization rules while giving Bryan a 1-key toggle in `PlanApprovalModal` to land the `sase_sizes.md` and `sase_beads.md` updates alongside the feature.

---

## Sources and governing decisions

*Consolidated design report for `~/bob/sase.md#^legend-tier` · 2026-12-18*

- **Task & live corpus:** `~/bob/sase.md#^legend-tier` (via `bob query`); `sase-1yx` (`sase bead read`); `plan:202612/bob_loop_umbrella.md` (`sase artifact read`); `research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md` (`sase artifact show`); historical deletion commit `1815d551553a` (`feat!: remove legend and myth planning flows`); full scan of `sase/repos/plans/` (`5,971` plans) and 30-day bead join (`57` epics / `323` phases).
- **Predecessor swarm reports:** `research.78.cdx` (`legend_plan_tier__cdx.md`), `research.78.grk` (`legend_plan_tier__grk.md`), and `research.78.gem` (`legend_plan_tier__gem.md`).
- **Codebase verification across repos:**
  - `sase`: `src/sase/sdd/{plan_tiers,plan_validate,plan_archive,plan_summary,_plan_display_rendering}.py`, `src/sase/plan_tier_presentation.py`, `src/sase/_plan_gate_metadata.py`, `src/sase/notification_gates/{kind_validation/plan,adapter_plan,service_evaluation}.py`, `src/sase/bead/{work_prompt,cli_work_from_plan,epic_from_plan,cli_detail_sections}.py`, `src/sase/ace/tui/modals/{plan_approval_modal,plan_approval_modal_view,notification_modal_constants}.py`, `src/sase/ace/tui/widgets/artifacts/{plans_rendering,bead_plan_links}.py`, `src/sase/scripts/sase_clan_summary_epic.py`, `src/sase/macros/skills/sase_plan.md`, `src/sase/default_config.yml`.
  - `sase-core`: `crates/sase_core/src/{plan/validate.rs,plan/read.rs,bead/wire.rs,bead/mutation/close_remove.rs,autonomy/evaluate.rs,capability_rung/,artifact_ref/kinds.rs,artifact_ref/file_roots.rs,notifications/mobile.rs,project_stats/plans.rs,agent_archive/status.rs}`.
  - Linked plugins: `sase-research-artifacts` (`src/sase_research_artifacts/xprompts/research_plan.md`), `sase-telegram` (`src/sase_telegram/formatting.py`, `scripts/sase_tg_outbound.py`), `sase-bob` (`src/bob_sase/draft.py`).
- **Governing decisions (`roster:decisions`):** `decisions:rust-core-required`, `decisions:corpus-before-mechanism`, `decisions:size-alias-effort-ladder`, `decisions:escalation-floors`, `decisions:below-floor-strands-escalate`, `decisions:handoffs-end-through-host-completion`, `decisions:gates-never-block`, `decisions:host-owned-completion`, `decisions:plugin-commands`, `decisions:goal-ledger`, `decisions:goals-host-binds`, `decisions:project-labels-never-keys`, `decisions:machine-link-writes-off-primary`.
