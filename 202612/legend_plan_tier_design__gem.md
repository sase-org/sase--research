---
title: "Legend Plan Tier: Critique, Architecture, and UX Design"
status: draft
create_time: 2026-12-18 09:05:00
tags:
  - plans
  - tiers
  - architecture
  - tui
  - sase-core
---

# Legend Plan Tier: Critique, Architecture, and UX Design

## Executive Summary

**Verdict: Build `legend` — with tight structural guardrails, zero breaking bead-store changes, and a shared gate transport.**

A corpus audit of all **5,971 committed SASE plans** (`4,614` tales, `1,357` epics) proves that multi-epic roadmap planning is not speculative (`decisions:corpus-before-mechanism`): **69 epics (5.1%)** have spawned two or more child epics, and four recent flagship plans (`sase-m9`, `sase-1tz`, `sase-1rq`, and Bryan's canonical example `sase-1yx`) were deliberately authored upfront with **3–5 `xlarge` phases** each. Today, those multi-week programs look identical to a 3-phase epic everywhere in SASE — sharing the same autonomy auto-approval path, the same `@large` escalation floor, no structured link to the research that justified them, and no visual distinction in `sase tui`.

A `legend` tier earns its place only if it carries **real behavioral and safety semantics** rather than just a third badge color. The recommended design delivers five concrete capabilities while keeping implementation blast radius narrow and multi-host safe:

1. **Deterministic core tier + structural guardrails (`sase-core`):** Extend `PlanTier` to `tale | epic | legend`. A `legend` requires `research` (single locator or list of locators), **at least two `xlarge` phases** (blocking premature legend use), and **required `phases[].description`** (scoping every child-epic planner).
2. **Human-only autonomy & `@xlarge` authoring floor:** Route legend gate evaluation to a new `"legend_plan"` autonomy kind in `PRIVILEGED_KINDS` (always `ask`, never silently auto-approved by `%auto` / `standard` / `epic`) and set `escalation.floors.legend_plan: "@xlarge"`.
3. **Reuse `IssueType.PLAN` + `BeadTier.EPIC` (no bead schema breakage):** Verified directly against `crates/sase_core/src/bead/wire.rs`: `BeadTierWire` is a closed serde enum (`Plan | Epic`), so adding `BeadTierWire::Legend` would break bead-store deserialization on any un-upgraded host (`mac`, `apollo`). Mapping legends to `BeadTier.EPIC` keeps every bead workflow intact while `BeadPlanLink.plan_tier` (via existing `cached_plan_tier`) gives full visual parity in the Beads pane, Preview Card, and `sase bead read`.
4. **Reuse `EpicApproval` / `epic_plan` gate transport with `authored_tier: legend`:** Because a legend has the exact same review grammar (`approve OR reject OR feedback`) and host launch (`sase bead work`) as an epic, reusing `EpicApproval` with `payload.authored_tier: "legend"` and `action_data.plan_tier: "legend"` keeps `sase-telegram`, `sase_gateway` mobile clients, and `sase-bob` working immediately with zero lockstep breakage — while giving SASE's TUI full native `Legend Review`, `[legend]`, `LEGEND`, and `LEGEND APPROVED` UX.
5. **100% plugin-independent `research` resolution + automatic `derives-from` links:** `sase-core` validates portable locator syntax without naming any plugin; Python host checks resolve registered artifact-ref kinds dynamically via pluggy (picking up `research:` when `sase-research-artifacts` is installed, or `file:` / workspace paths otherwise), guard against self-created research in the same turn, auto-derive `derives-from` links, and propagate `RESEARCH` into `sase bead read` for every child phase.
6. **Cohesive, high-contrast visual identity:** Mythic orange **`#FF8700`** (completing the intuitive *Tale `#FFD75F` → Epic `#AF87FF` → Legend `#FF8700`* progression), 1-cell glyph **`✵`** (collision-free across SASE), and notification icon **`📜`** (`[legend]`, pairing with `📝` `[plan]` and `🗺️` `[epic]`).

---

## 1. Critique of the Idea & Empirical Corpus Audit

### 1.1 Does the Corpus Justify a Third Tier?

Under `decisions:corpus-before-mechanism`, SASE does not introduce structural machinery ahead of real usage. Measuring `sase/repos/plans/` directly shows the multi-epic pattern is already well-established:

| Metric (`sase/repos/plans/`, as of 2026-12-18) | Count | Share |
| --- | ---: | ---: |
| Total committed plans | 5,971 | 100.0% |
| `tier: tale` plans | 4,614 | 77.3% |
| `tier: epic` plans | 1,357 | 22.7% |
| Epics mentioning `research:` | 210 | 15.5% of epics |
| Epics that spawned >= 1 child epic (`parent_bead` children) | 216 | 15.9% of epics |
| Epics that spawned >= 2 child epics | 69 | 5.1% of epics |
| Epics authored upfront with >= 1 `xlarge` phase | 6 | 0.44% of epics |
| Epics authored upfront with >= 2 `xlarge` phases | 4 | 0.29% of epics |

All six historical epics with upfront `xlarge` phases tell a remarkably clear story:

| Plan file | Bead | Phases | `xlarge` | `large` | Mentions `research:` | Real shape |
| --- | --- | ---: | ---: | ---: | :---: | --- |
| `202608/artifacts_pane_contract.md` | `sase-m6` | 10 | 1 | 5 | No | Single epic with 1 oversized phase |
| `202610/sase_sh_docs_redesign.md` | `sase-1le` | 20 | 1 | 0 | Yes | Single epic with 1 deferred phase |
| `202608/supervised_proc_shells.md` | `sase-m9` | 3 | **3** | 0 | No | Deliberate 3-epic umbrella |
| `202611/notification_log_audit_fixes.md` | `sase-1tz` | 4 | **4** | 0 | Yes | Deliberate 4-epic audit program |
| `202611/red_ci_repair.md` | `sase-1rq` | 5 | **5** | 0 | Yes | Deliberate 5-project CI program |
| `202612/bob_loop_umbrella.md` | `sase-1yx` | 11 | **4** | 1 | Yes | **Canonical legend** (4 epics + 7 support/rollout phases) |

Notice the razor-sharp separation at **`>= 2` `xlarge` phases**:
- The two plans with only 1 `xlarge` phase (`sase-m6`, `sase-1le`) were ordinary epics with one deferred piece.
- Every plan with `>= 2` `xlarge` phases (`sase-m9`, `sase-1tz`, `sase-1rq`, `sase-1yx`) was unmistakably an intentional multi-epic program — and **all three recent ones** (`sase-1tz`, `sase-1rq`, `sase-1yx`) were grounded in finished research or audit reports.

### 1.2 Case Study: What Hurt on `sase-1yx` (`bob_loop_umbrella.md`)

Inspecting `sase-1yx` (`plan:202612/bob_loop_umbrella.md`) and its child beads (`sase-1yx.4`, `sase-1yx.6`, `sase-1yx.6.1.12.1`) exposes four concrete pain points a `legend` tier directly fixes:

1. **Autonomy collision between umbrella and child epics:** `bob_loop_umbrella.md` had to embed a custom `child_plans` decision because `autonomy.roles.epic_phase: standard` and top-level `standard`/`epic` profiles treat an umbrella epic and a child epic identically. With `tier: legend`, the legend itself always pauses for human review while approved `xlarge` phases continue following `epic_phase` autonomy for their child epics.
2. **Unstructured research lineage:** `bob_loop_umbrella.md` cited `research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md` only in body prose (line 268 and line 1051). Because no frontmatter field carried it, SASE created no automatic `derives-from` artifact link, could not surface the research report in the review modal or Plans detail grid, and could not hand the reference to child phase planners via `sase bead read`.
3. **Zero visual distinction at portfolio scale:** `sase-1yx` is a 5-repo, multi-week program spawning 4 child epics (and even depth-4 sub-epics like `sase-1yx.6.1.12.1`), yet in Plans, Beads, Notifications, and Agents it displays identically to a 2-hour, 3-phase epic.
4. **No structural depth ceiling:** Nothing stopped `sase-1yx.6.1.12` from spawning yet another umbrella; `legend` lets SASE enforce a clean top-level (or task-parented) boundary so nested phases author `epic` or `tale`, never nested legends.

### 1.3 Candid Critique: Four Real Risks

Is `legend` a good idea? **Yes, if and only if we guard against four real failure modes:**

1. **Premature Legend Syndrome (LLM inflation):** Frontier models are drawn to grandiose labels. Without a mechanical gate, planners will mark routine 6-phase features as `tier: legend` whenever a research report happens to exist.
   - *Countermeasure:* Enforce **`>= 2` `xlarge` phases** in `sase-core`, require **pre-existing** `research` (verified on host + anti-self-creation check), and state explicit negative criteria in `/sase_plan` (*"If one epic with direct phases suffices, choose `epic`"*).
2. **`#research/plan` prompt contradiction:** In the independent `sase-research-artifacts` plugin, `src/sase_research_artifacts/xprompts/research_plan.md` (rule 7, line 57) currently instructs: *"If it sequences several epics, plan the first independently landable one and list the rest as follow-ups."* Unless updated in a clean plugin follow-up, `#research/plan` will actively fight `/sase_plan` on multi-epic research reports.
3. **Wire-compatibility landmines across hosts & plugins:** Two tempting shortcuts — adding `BeadTierWire::Legend` to bead events and adding a brand-new `LegendApproval` notification action — would break un-upgraded hosts (`apollo`, `mac`), `sase-telegram`, and `sase_gateway` mobile clients until every repo upgrades in lockstep. Keeping bead storage on `BeadTier.EPIC` and gate transport on `EpicApproval` avoids both traps completely.
4. **Hidden binary `if tier == "epic" else "tale"` landmines:** Code inspection found **30+ sites** across `sase` and `sase-core` that treat plan tiers as a binary toggle (`"epic"` vs everything else). Missing even one silently corrupts a legend into a tale (for example, `sase_core::project_stats::plans` line 161 buckets any non-`"epic"` tier into `PlanTier::Tale`, and `archive_plan_file` line 120 overwrites frontmatter `tier:` with its caller's argument). Every behavioral check must migrate to an explicit `is_multi_phase_tier()` helper or exhaustive 3-way dispatch.

### 1.4 Proposed Requirement Adjustments (Explicitly Called Out)

The table below flags every deliberate adjustment to the initial `^legend-tier` notes:

| # | Original note in `~/bob/sase.md` | Proposed adjustment | Justification |
| --- | --- | --- | --- |
| **A1** | *"The phases that will create epics in a legend should always have a size of 'xlarge'. The legend can contain other, non-xlarge phases..."* | **Enforce `>= 2` `xlarge` phases as a validator error** in authoring/archived modes (warning in launch mode). | Empirically separates real multi-epic umbrellas (`3–5` XL) from single epics with 1 deferred phase (`sase-m6`, `sase-1le`). Prevents LLMs from slapping `tier: legend` on normal epics. |
| **A2** | *"Think hard about what other fields (if any) we should require on legend plans."* | **Upgrade `phases[].description` from warning to required error** on legends; keep all other new fields out of required frontmatter. | Every `xlarge` phase spawns an autonomous child-epic planner whose primary scope contract is `phases[].description`. All 4 historical multi-epic umbrellas already wrote crisp phase descriptions. |
| **A3** | *"...require a `research` field that points to a research artifact somewhere."* | **Accept `research` as either a single string or a non-empty list of unique strings** (normalized to `Vec<String>` on the wire), rejecting leading `@`, placeholders (`TBD`), and self-created files. | Single-file legends stay 1-line YAML (`research: research:202612/foo.md`), while multi-report legends like `sase-1yx` (which combined a swarm report and a dev roadmap) don't have to pick one arbitrarily. |
| **A4** | *(Implicit: works a lot like `epic`)* | **Legends always require human review in autonomy** (`legend_plan` in `PRIVILEGED_KINDS`) and enforce **`escalation.floors.legend_plan: "@xlarge"`**. | A legend commits multiple child epics (dozens of agents across days/weeks). Neither bare `%auto` nor `standard`/`epic` autonomy should launch a multi-epic cascade unattended, and no sub-`@xlarge` model should author one. |
| **A5** | *(Implicit: works a lot like `epic`)* | **Prohibit nested legends:** reject `tier: legend` at `sase plan propose` when the active bead is a `phase` or `plan` bead (allow top-level or `task` bead parent only). | Keeps orchestration cleanly bounded to Legend → Epic → Phase instead of unbounded recursive umbrellas (`sase-1yx.6.1.12.1`). |
| **A6** | *"the sase-research-artifacts plugin repo needs to remain independent"* | **Two-layer validation + optional plugin follow-up:** `sase-core` validates portable syntax only; `sase` resolves via generic pluggy registry; update `sase-research-artifacts`'s `#research/plan` rule 7 separately. | Zero import/name coupling from core to `sase-research-artifacts`, while ensuring `#research/plan` doesn't contradict `/sase_plan` for Bryan's own research-swarm workflow. |

---

## 2. Architectural Decisions & Trade-Off Analysis

### 2.1 Governing Decisions Alignment

Every architectural choice below respects SASE's active decision records:
- `decisions:rust-core-required`: `PlanTier`, frontmatter validation, schema metadata, `read_plans`, `autonomy::evaluate`, `capability_rung`, `agent_archive::status`, and `project_stats::plans` all live in `sase-core` with no Python fallback.
- `decisions:corpus-before-mechanism`: Only mechanics backed by real multi-epic corpus needs ship in v1; speculative frontmatter fields (`repos`, `tracks`, `out_of_scope`, `child_autonomy`) are deferred.
- `decisions:size-alias-effort-ladder` & `decisions:below-floor-strands-escalate`: Legend authoring enforces the `@xlarge` floor; support phases keep honest sizes (`xsmall`–`large`) rather than blanket `xlarge`.
- `decisions:plugin-commands`: `sase-research-artifacts` stays an independent pluggy plugin.
- `decisions:machine-link-writes-off-primary`: Auto-derived `derives-from` links from `research:` flow through the existing machine artifact-link outbox.

### 2.2 Decision 1: Bead Model — Reuse `BeadTier.EPIC` (Verified)

Bryan asked to verify whether legends need a new bead type or can map directly to epic beads.

In `sase-core` (`crates/sase_core/src/bead/wire.rs`), beads have two orthogonal fields:
- `issue_type`: `plan | phase | task` (even epics use `issue_type: plan`, never a dedicated type).
- `tier`: `Option<BeadTierWire>` where `enum BeadTierWire { Plan, Epic }` is a **closed serde enum with no `#[serde(other)]` fallback**.

| Criterion | **Option B1 (Recommended): Reuse `IssueType.PLAN` + `BeadTier.EPIC`** | Option B2: Keep `IssueType.PLAN`, add `BeadTier.LEGEND` |
| --- | --- | --- |
| **New bead `IssueType` needed?** | No | No |
| **Multi-host bead-store safety** | **100% safe.** Existing `apollo`/`mac`/PyPI binaries deserialize all beads cleanly. | **Breaking on older readers.** Writing `"tier": "legend"` into `sase--beads` fails deserialization on any un-upgraded host (`sase-core/AGENTS.md` breaking-change rule). |
| **Core/Python blast radius** | **Zero bead-engine edits.** All ~28 `issue.tier == BeadTier.EPIC` checks (`preclaim`, `work_plan`, `phase_selector`, `zombies`, `created_epics`, `cli_work_entry`, `stranded`) work unchanged. | Must update all ~28 checks across Rust + Python to `is_epic_like()`, plus gateway mobile contract & CLI flags. |
| **TUI Beads pane & `sase bead read` UX** | **Full visual parity** by caching `plan_tier` on `BeadPlanLink` off-thread via existing `cached_plan_tier(resolved.path)` (mtime-cached, zero UI-thread I/O) and reading linked plan tier in `sase bead read`. | Native O(1) without reading plan frontmatter. |
| **Raw CLI `sase bead list --tier legend`** | Not supported without reading plans (use `sase plan search --kind legend` or Plans pane `tier:legend` instead). | Native CLI & `/api/v1/beads?tier=legend`. |

**Recommendation: Option B1.** Map legends directly to `IssueType.PLAN` + `BeadTier.EPIC` beads. The plan file's `tier: legend` is the canonical source of truth, projected cheaply onto `BeadPlanLink` and `sase bead read`. If native `sase bead list --tier legend` ever becomes high-value later, Option B2 has a clean two-release upgrade path (ship reader tolerance for `BeadTierWire::Legend` across all hosts first, start writing it in a later release).

### 2.3 Decision 2: Gate Kind, Notification Action, and Autonomy

Plan approval gates sit at the intersection of `sase`, `sase-core`, `sase-telegram`, `sase_gateway` (`mobile_api_v1.json`), and `sase-bob`. Two architectures are credible:

| Criterion | Option G1: New `legend_plan` gate kind & `LegendApproval` action | **Option G2 (Recommended): Reuse `epic_plan` / `EpicApproval` + `authored_tier: legend` + `legend_plan` autonomy kind** |
| --- | --- | --- |
| **Gate option grammar & launch path** | Identical to `epic_plan` (`approve OR reject OR feedback`, edit `plan.md`, host `prepare_epic_launch`). | Reuses `epic_plan` grammar, commands, and `prepare_epic_launch` directly. |
| **Autonomy enforcement (`sase-core`)** | Native: `"legend_plan"` in `PRIVILEGED_KINDS`. | **Identical core enforcement:** `service_evaluation.py` passes `gate_kind="legend_plan"` to `sase_core::autonomy::evaluate` when `authored_tier == "legend"`; `"legend_plan"` sits in `PRIVILEGED_KINDS` (`outcome: "ask"`, `rule: "not_auto_allowable"`). `fleet_auto_approved` also maps `Some("legend") => "legend_plan"`. |
| **TUI & CLI visual distinction** | Full (`Legend Review`, `[legend]`, `📜`, `LEGEND` status, toasts). | **Identical full distinction:** `_toasts.py` already checks `action_data["plan_tier"]` first; `notification_modal_constants.py` already inspects `action_data` for badges/icons; `plan_gate_turn_block(tier)` takes `tier` directly; `PlanApprovalModal` reads `authored_tier`. |
| **Cross-repo compatibility (`sase-telegram`, mobile gateway, `sase-bob`)** | **Drops/ignores** legend gates on Telegram and mobile until every repo updates in lockstep and `mobile_api_v1.json` revs. | **Works on day 1 everywhere.** Telegram and mobile already approve `EpicApproval` gates; a tiny optional follow-up in `sase-telegram` reads `action_data["plan_tier"] == "legend"` to render "Legend" wording. |
| **Bundle edit validation (`e` key)** | Native `legend` validation. | `validate_plan_edited_resource` reads `envelope["payload"]["authored_tier"]`, validating edits strictly as `legend` (never silently downgrading to `epic`). |

**Recommendation: Option G2.** `epic_plan` needed a distinct gate kind from `plan` (`tale`) because tales and epics have **different option grammars and execution models** (coder + optional commit vs. DAG launch). Legends share the exact same option grammar and execution model as epics; the only behavioral difference at gate time is **autonomy**, which is enforced cleanly in `sase-core` via `gate_kind = "legend_plan"` in `PRIVILEGED_KINDS` without breaking any remote notification consumer.

#### System Boundary Overview

```mermaid
---
title: "How does a legend connect core, host, and plugins?"
accTitle: "Legend tier architecture across SASE ownership boundaries"
accDescr: "Shows how sase-core owns legend validation, autonomy, and floors while sase reuses EpicApproval and BeadTier.EPIC and resolves research refs generically through optional plugins."
config:
  layout: dagre
  flowchart:
    rankSpacing: 28
    nodeSpacing: 16
    wrappingWidth: 180
    padding: 18
    subGraphTitleMargin:
      top: 6
      bottom: 18
---
flowchart TB
  subgraph CORE["sase-core (Rust)"]
    VAL["`**Validator**<br/>legend + research`"]
    AUTO["`**Autonomy & floor**<br/>asks; @xlarge`"]
    READ["`**Reader & stats**<br/>tale, epic, legend`"]
  end
  subgraph HOST["sase (Python host & TUI)"]
    GATE["`**EpicApproval**<br/>tier: legend`"]
    BEAD["`**Bead launch**<br/>BeadTier.EPIC`"]
    TUI["`**TUI & CLI**<br/>Plans, Beads`"]
  end
  subgraph PLUG["Optional plugin"]
    REF["`**Pluggy registry**<br/>generic ref lookup`"]
    RES["`**sase-research-artifacts**<br/>research: provider`"]
  end

  VAL -->|"schema ok"| GATE
  AUTO -->|"always asks"| GATE
  GATE ==>|"approved"| BEAD
  READ -->|"tier meta"| TUI
  BEAD -->|"cached tier"| TUI
  GATE -.->|"resolve"| REF
  BEAD -.->|"derives-from"| REF
  REF -.->|"if installed"| RES

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3

  class VAL,AUTO,READ focus
  class VAL,AUTO proposed
  class GATE,TUI,BEAD outcome
  class REF,RES muted
  style CORE fill:none,stroke:#3B78C2
  style HOST fill:none,stroke:#2E7D4F
  style PLUG fill:none,stroke:#6B7280
```

*Caption: A legend adds deterministic schema, autonomy, and `@xlarge` floor rules in `sase-core` while reusing `EpicApproval` transport, `BeadTier.EPIC` bead storage, and generic pluggy reference resolution so `sase-research-artifacts` remains completely independent.* (Rendered and checked at 76.6% PDF fit under `@mermaid-js/mermaid-cli@12.0.0`.)

### 2.4 Decision 3: The `research:` Field & Plugin-Independent Validation

To keep `sase-research-artifacts` 100% decoupled while preventing hallucinated or self-authored research citations, split validation into the exact same two layers `decisions.<id>.memory` already uses (`validate.rs:329`):

#### Layer 1 — Deterministic Core Syntax (`sase-core`, zero plugin knowledge)
- **Accepted YAML shapes:**
  ```yaml
  # Common 1-report shorthand:
  research: research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md

  # Multi-source list (also valid):
  research:
    - research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md
    - file:explicit:0123456789abcdef01234567
  ```
- **Normalized wire representation (`ValidatedPlanWire`):**
  ```rust
  #[serde(default, skip_serializing_if = "Vec::is_empty")]
  pub research: Vec<String>,
  ```
  Additive and omitted when empty, so `PLAN_WIRE_SCHEMA_VERSION` stays `3`.
- **Portable locator grammar (no hardcoded plugin names):** Each item must be a single non-empty line, deduplicated, and match one of:
  1. **Generic SASE artifact reference** (`<kind>:<arg>`, matching `^[a-z][a-z0-9_-]*:.+$`) — covers `research:...` (when `sase-research-artifacts` is installed), core `file:explicit:...`, `plan:...`, `bead:...`, or any custom user plugin ref kind (`rfc:...`, `spec:...`).
  2. **Workspace-relative or filesystem path** (e.g., `docs/research/auth_architecture.md`, `~/notes/study.md`) — allows users with zero artifact plugins to point directly to Markdown research files in their repo or home directory.
  3. **Optional `https://` / `http://` URL** — allows teams whose research lives in external RFCs, Notion, or Google Docs. *(Trade-off: host existence verification cannot prove a private URL is real without network access, so URLs emit a mild informational note or skip filesystem checks; see Open Question 2 in Section 5.)*
- **Deterministic rejections in core:**
  - Missing or empty `research` on `tier: legend` → `required-missing`.
  - Leading `@` (`@research:...`) → `research-at-prefix` (*"omit the leading `@`; stored artifact references use bare `<kind>:<arg>` form"*).
  - Placeholder strings (`TBD`, `TODO`, `none`, `n/a`, `pending`, `<...>`) → `research-placeholder`.
  - Duplicate entries → `research-duplicate`.
  - On `tier: tale` or `tier: epic`: `research` emits an inert warning (`research-inert-field`, mirroring `tale-inert-field` at `validate.rs:818`), so downgrading a legend to an epic stays frictionless and lossless!

#### Layer 2 — Host Verification & Lineage (`sase` Python, authoring & propose time only)
Run inside `validate_plan_text` (`src/sase/main/_plan_propose_validation.py`) and `sase plan validate` (when in agent/host context; skipped in CI `mode="archived"` so committed-plan CI never requires `sase-research-artifacts` to be installed):
1. **Dynamic pluggy ref resolution:** If an entry looks like `<kind>:<arg>` (and is not `http`/`https`):
   - Check `parsable_artifact_ref_kinds()` (core + all discovered pluggy providers).
   - If `<kind>` is registered on this host, call `resolve_cli_reference(entry)`. Require status in `{"exact", "drifted", "vcs_backed"}`; otherwise fail with `legend-research-unresolved` (catches typos and hallucinated `research:202612/made_up.md` paths!).
   - If `<kind>` is NOT registered on this host, fail with `legend-research-unknown-kind` listing registered kinds and noting workspace-relative file paths are also accepted.
2. **Local file existence check:** If an entry is a local/repo-relative path, verify the resolved file exists and is readable; fail with `legend-research-missing-file` if absent.
3. **Anti-self-creation guard (enforcing Bryan's rule mechanically):**
   - Remember Bryan's rule: *"the agent MUST already know of a research file that fits (they should NOT attempt to create the research file themselves)."*
   - At `sase plan propose`, check whether any `research` entry corresponds to a path that is newly added/untracked in the current turn's workspace git status or in any opened `research` checkout modified during this turn (via `sase repo log` / dirty status). If so, reject with `legend-research-self-created` explaining that legends require pre-existing research.
4. **Automatic `derives-from` artifact links + child phase propagation:**
   - Add a pure derivation rule `src/sase/artifact_links/derive/_plan_research.py` (mirroring `_plan_implements.py`): for every `research:` entry that canonicalizes via `canonicalize_artifact_link_ref`, emit `plan:<relpath> derives-from <target_ref>` automatically at `sase plan propose` and backfill. Authors never have to duplicate the ref into the transient `links:` block!
   - In `sase bead read <phase-id>` (`src/sase/bead/cli_detail_sections.py`), when the parent plan has `research:` frontmatter, render a compact **`RESEARCH`** line directly beneath `EPIC PLAN` so every `xlarge` child-epic planner sees the canonical research ref immediately.

### 2.5 Decision 4: Frontmatter Schema — Required vs. Optional vs. Rejected

Evaluating every candidate field against real multi-epic plans (`sase-1yx`, `sase-1tz`, `sase-1rq`, `sase-m9`):

| Field | Status on `legend` | Rationale |
| --- | --- | --- |
| `tier: legend` | **Required** | Selects legend schema, autonomy barrier, `@xlarge` floor, and TUI presentation. |
| `title` | **Required** | Inherited from common plan schema. |
| `goal` | **Required** | Inherited; serves as the concise end-state summary for the entire program. |
| `research` | **Required (unique to legend)** | Grounds multi-epic planning in finished research; drives `derives-from` links, modal preview, and phase propagation. |
| `phases` | **Required (`>= 2` with `size: xlarge`)** | Inherited DAG structure + structural minimum ensuring the legend truly plans multiple epics in advance. Non-`xlarge` phases (`xsmall`–`large`) remain freely allowed. |
| `phases[].description` | **Required (upgraded from warning)** | Every `xlarge` phase launches an autonomous child-epic planner; an explicit `<id>: <scope>` contract prevents scope drift between sibling epics. |
| `model`, `decisions`, `patch`, `bug_id`, `parent_bead`, `links`, `phases[].model`, `phases[].expect_commit` | **Optional (inherited from `epic`)** | Same semantics as `epic`, except `parent_bead` is rejected at propose time if it points to a `phase` or `plan` bead (top-level or `task` parent only). |
| `size`, `expect_commit` (top-level) | **Forbidden** | Same as `epic` (phases carry their own `size` and `expect_commit`). |
| `summary` | **Rejected (deferred)** | Covered globally across all 5 doc types by `^5-summarized-doc-types`; `goal` already summarizes plans today. |
| `out_of_scope` / `non_goals` | **Rejected as YAML** | Needs prose/links/bullets; belongs in Markdown body (recommended in `LEGEND_PLAN_EXPLANATION`), not YAML. |
| `repos` / `tracks` | **Rejected** | No mechanical host consumer; drifts when child epics touch additional repos, and `depends_on` already captures dual-track topologies like `sase-1yx`. |
| `child_autonomy` | **Deferred to v2** | Interesting lesson from `sase-1yx`'s `child_plans` decision (per-legend override of `autonomy.roles.epic_phase`), but premature before observing multiple live legends (`decisions:corpus-before-mechanism`). If needed later, belongs as an optional reviewer toggle in the approval modal, not a required authored field. |

#### Proposal Validation & Gate Flow

```mermaid
---
title: "How are legend proposals validated and gated?"
accTitle: "Legend proposal guardrail decision flow"
accDescr: "Decision tree for sase plan propose on a legend plan, checking research validity, two or more xlarge phases, nesting, capability floor, and human review before launching the epic DAG."
config:
  layout: dagre
  flowchart:
    rankSpacing: 26
    nodeSpacing: 18
    wrappingWidth: 220
---
flowchart TD
  Q1{{"`**Research exists?**`"}}
  Q2{{"`**2+ XL phases?**`"}}
  Q3{{"`**In epic phase?**`"}}
  Q4{{"`**At @xlarge?**`"}}
  FAIL["`**Reject proposal**<br/>Actionable diagnostic`"]
  ESC["`**Escalate to @xlarge**<br/>Pipe draft once`"]
  GATE["`**Legend Review**<br/>Human gate only`"]
  LAUNCH["`**Launch epic DAG**<br/>Preserves tier: legend`"]

  Q1 -->|"No / self-created"| FAIL
  Q1 -->|Yes| Q2
  Q2 -->|"No (< 2 XL)"| FAIL
  Q2 -->|Yes| Q3
  Q3 -->|"Yes (nested)"| FAIL
  Q3 -->|No| Q4
  Q4 -.->|"No (below floor)"| ESC
  Q4 -->|Yes| GATE
  GATE ==>|"Approved"| LAUNCH

  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3

  class Q1,Q2,Q3,Q4 decision
  class ESC,GATE,LAUNCH outcome
  class ESC proposed
  class FAIL risk
```

*Caption: Four layered guardrails — pre-existing research resolution, two or more `xlarge` phases, no nesting inside an epic phase, and `@xlarge` floor plus human-only review — keep legends deliberate before launching the epic DAG.* (Rendered and checked at 100.0% PDF fit under `@mermaid-js/mermaid-cli@12.0.0`.)

---

## 3. Visual & UX Design — Intuitive, Reliable, and Beautiful

### 3.1 Cohesive Visual Language (Verified Collision-Free)

Auditing every color and glyph across `plan_tier_presentation.py`, `phase_size_presentation.py`, `bead_type_presentation.py`, `notification_modal_constants.py`, `_agent_list_render_rail_chrome.py`, and `status_buckets.py` reveals a clean, unmistakable slot for Legends:

| Tier | Accent Hex | Secondary / Chip | TUI/CLI Glyph | Notification Icon & Badge | Mental Model |
| --- | --- | --- | --- | --- | --- |
| **Tale** | `#FFD75F` (warm gold) | `bold #FFD75F` | `▤` | `📝` `[plan]` | Single focused story |
| **Epic** | `#AF87FF` (royal purple) | `bold #AF87FF` | `▤` | `🗺️` `[epic]` | Multi-phase map |
| **Legend** | **`#FF8700`** (mythic orange, xterm 208) | `bold #1a1a1a on #FF8700` (pill), `#FFAF5F` (subtle tint) | **`✵`** (U+2735, 1 cell) | **`📜`** `[legend]` | Multi-epic chronicle |

Why these exact tokens work:
- **Zero glyph collisions:** `❖` is already taken by panel-focus chrome (`_agent_list_render_rail_chrome.py`), `★` is stripped as a trailing agent-status glyph (`status_buckets.py:217`), `✦` is `TaskTriage`, and `◈` is `BeadSnooze`. **`✵`** (Dingbats 8-pointed star, 1 cell wide, crisp in DejaVu Sans and every modern terminal font) and **`📜`** have **zero existing usages** in `src/sase/`.
- **Iconic color progression & AAA contrast:** *Gold (`tale`) → Purple (`epic`) → Orange (`legend`)* is instantly readable without a legend key; `#FF8700` on `#1a1a1a` (and `#1a1a1a` on `#FF8700`) achieves **7.6:1 AAA contrast** and stays sharply distinct from `FAILED` (`#FF5F5F`), `DONE` (`#5FD75F`), `EPIC` (`#AF87FF`), and `TALE` (`#FFD75F`).

### 3.2 Per-Surface UX Specification

#### 1. Legend Review Modal (`PlanApprovalModal` & `ApproveOptionsModal`)
The review modal is where Bryan commits SASE to a multi-epic run, so it should surface **scope, research grounding, and child-epic shape** immediately above the fold:

```text
✵ Legend Review  CLAUDE(opus)
∴ Research: research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md  [R view]
4 epics (XL) · 7 support phases · 5 waves · 4 decisions
──────────────────────────────────────────────────────────────────────────────
[... folded Decisions panel + Markdown plan body ...]
──────────────────────────────────────────────────────────────────────────────
→ Launch legend · 4 child epics + 7 support phases · 4 decisions (defaults)
[Enter: ✵ Legend]  [c: Custom]  [e: Edit]  [R: Research]  [r: Reject]  [f: Feedback]
```

- **Title:** `✵ Legend Review` in `bold #FF8700` (replacing `Epic Review` when `authored_tier == "legend"`).
- **Research banner + `R` quick-preview:** A compact 1-line `∴ Research: <ref>` header (showing `+<N> more` when `research` is a list). Pressing **`R`** resolves the research artifact via the generic pluggy registry (or local file) and pushes `PreviewPanelModal` right over the review modal — letting Bryan verify the governing research in one keystroke without losing scroll position or decision drafts!
- **Phase-split summary:** Distinguishes **`N epics (XL)`** from **`M support phases`** (rather than flattening to `11 phases`) so the reviewer immediately sees how many child epics will spawn.
- **Edit (`e`) & Custom (`c`):** `e` validates the edited file strictly against `"legend"` (never downgrading); `c` (`ApproveOptionsModal`) preserves `wait` and `capacity` (essential for pacing a multi-week legend) and displays `"Configured by legend plan frontmatter"`.

#### 2. Notification Modal & Toasts
- **Notification Inbox (`notification_modal_constants.py`):** `notification_icon_for_action_data` and `notification_action_badge` inspect `action_data.get("plan_tier") == "legend"` on `EpicApproval` rows to render **`📜`** and **`[legend]`** (styled `bold #FF8700`) in the **Gates** tab.
- **Toast (`_toasts.py` & `plan_summary.py`):** `encode_plan_counts` / `decode_plan_counts` extend to `is_multi_phase_tier(tier)` and optionally encode `plan_epic_phase_count` (count of `xlarge` phases), producing:
  ```text
  Legend ready for @1n5: bob_loop_umbrella.md
  4 epics (XL) · 7 other · 5 waves · 4 decisions · 🧠 0
  ```
- **Desktop notification (`plan_gate_turn/create.py`):** `"{prefix} Legend Complete"` / `"Legend ready for review in sase tui"`.

#### 3. Artifacts ▸ Plans Pane (`plans_rendering.py`, `plans_detail.py`, `plan_filter_bar.py`, `plans_list.py`)
- **Row list (`proposal_text`, `active_plan_text`, `archive_text`):**
  - Upgrade tier tokens across **all three tiers** to use `plan_tier_presentation(tier).rich_style` instead of one uniform accent (`tale` gold `#FFD75F`, `epic` purple `#AF87FF`, `legend` orange `bold #FF8700`).
  - Give active and archived legends the **`✵ `** leading glyph in `bold #FF8700` so multi-epic roadmaps pop visually out of hundreds of archived tales and epics:
    ```text
    ✵ Bob → SASE agent loop · epics 2–5  legend  sase-1yx ◐ in progress  2d
    ▤ Usage Statistics view and sase stats usage  epic  sase-203 ◐ in progress  15m
    ▤ Fix typo in footer keybinding  tale  done  12-18
    ```
- **Filter bar & completion (`plan_filter_bar.py`, `_plans.py`):** Add `"legend"` to `STATIC_VALUE_COMPLETIONS["tier"]` (`("tale", "epic", "legend", "plan")`). `tier:legend` and `-tier:tale` work identically across Proposals, Active, and Archive.
- **Grouping (`plans_list.py`):** `by_kind` mode automatically produces `Proposals ▸ Legend`, `Active plans ▸ Legend`, and `Archive ▸ Legend` groups.
- **Detail panel & shared `plan_display` (`plans_detail.py`, `_plan_display_rendering.py`, `plan_properties.py`):**
  - Add `"research"` to `PLAN_PROPERTY_ORDER` immediately after `"goal"`.
  - Render `Tier` as a pill chip (` ✵ legend ` in `bold #1a1a1a on #FF8700`) in detail headers.
  - Render a dedicated **`Research:`** field row right below `Goal:` in `plan_field_rows` (`∴ research:202612/...`).
  - Render legend phase counts as **`4 epics (XL) · 7 support · 5 waves`**.
  - Inside `_render_phase_block`, mark `xlarge` (epic-spawning) phases with **`✵`** (orange/purple) and non-`xlarge` support phases with **`◆`** so the multi-epic backbone separates visually from prep/rollout phases at a glance.

#### 4. Agents Tab, Statuses, Clan Summary, & Session Preview
- **Agent statuses (`status_buckets.py`, `sase_core::agent_archive::status`, `_workflow_render.py`, `plan_gate_turn/create.py`):**
  - Pending review: **`LEGEND`** (`bold #FF8700`, bucket `Stopped`), placed **first** in `PENDING_PLAN_REVIEW_STATUSES = ("LEGEND", "EPIC", "TALE", "PLAN")` so pending Legend reviews always take highest display priority on a session/clan row!
  - Settled / lifecycle: **`LEGEND APPROVED`** (`#5FD7AF`, bucket `Running`), **`LEGEND CREATED`** (`#5FD7AF`, bucket `Done`), **`LEGEND FAILED`** (`#FF5F5F`, bucket `Failed`), **`LEGEND REJECTED`** (`#FF5F5F`), **`LEGEND CANCELLED`** / **`LEGEND TIMED OUT`** (`#FFAF00`).
  - Compact identity header (`_identity_header_compact.py`): `_auto_approve_chip` never fires for legends (since legends don't auto-approve), and `plan_tier_presentation("legend")` powers all shared metadata chips cleanly.
- **Clan summary (`sase_clan_summary_epic.py`):**
  - When the clan's plan has `authored_tier == "legend"`, switch the banner style from `#D75FFF` to **`bold #FF8700`** (`✵ LEGEND · sase-1yx`), render the **`Research:`** row, and group/highlight the spawned `child_epics` rollup (which `sase_clan_summary_epic.py` already fetches!).
- **Agent-session completion preview (`agent_session_plan_preview.py`):**
  - Add `"legend"` to `AgentSessionPlanPreviewKind` with label `"Legend"`, accent `"#FF8700"`, and structure text showing XL epic count (`"4 epics · 7 support · 5 waves"`).

#### 5. Artifacts ▸ Beads Pane, Bead Preview Card, & `sase bead read`
Because legends map to `BeadTier.EPIC` beads (Decision 1), projecting the linked plan's tier keeps the Bead surfaces completely honest with zero wire breakage:
- **`BeadPlanLink` (`bead_plan_links.py`):** Add `plan_tier: str | None = None`, populated off-thread during `build_bead_plan_links` via `cached_plan_tier(resolved.path)`.
- **Beads list (`beads_rendering.py`):** On an epic row whose `plan_link.plan_tier == "legend"`, render a crisp **`✵ legend`** tag in `bold #FF8700` next to the `▤` plan indicator.
- **Bead Preview Modal (`bead_preview_render.py`) & Beads Detail (`beads_detail.py`):** When `plan_tier == "legend"`, show **`✵ LEGEND`** in `#FF8700` as the card identity header (instead of `▸ EPIC`) and display **`Research:`** alongside `Plan reference:`.
- **`sase bead read` (`cli_detail_sections.py`):**
  - On the legend bead itself: display `Tier: epic (legend plan)` and a **`RESEARCH`** section right next to `PLAN`.
  - On every child phase bead of a legend (especially `xlarge` phases!): display **`RESEARCH`** right beneath `EPIC PLAN` so every child-epic planner gets the canonical research ref on its very first `sase bead read`!

#### 6. CLI Plan Commands & Statistics
- **`sase plan validate --explain` (`plan_explain.py`):** Add `LEGEND_PLAN_EXPLANATION` with a realistic multi-track YAML template (`research:`, 2+ `xlarge` phases, support/gate phases, `decisions:`) and update `INVALID_PLAN_TIER_HINT`.
- **`sase plan list` (`plan_inventory_render.py`):** Style `legend` as `bold #FF8700` alongside `tale` (`green`) and `epic` (`magenta`).
- **`sase plan show` (`plan_show_render.py`, `plan_show/load.py`):** Update all three `plan.tier == "epic"` branches (lines 76, 163, 191) to `is_multi_phase_tier(plan.tier)`, add `research` row in `PROPERTIES`, show `N epics (XL)` in header chips, and render `PHASES` identically to epics with XL emphasis.
- **`sase plan search --kind legend`:** Works natively once `sase_core::plan::read::plan_kind_from_tier` recognizes `"legend"` and `plan_style.py` adds `"legend": "bold #FF8700"`.
- **`sase plan approve`:** Accept `--kind legend` (and auto-detect `tier: legend` when `--kind` is omitted), preserving `tier: legend` in `archive_plan_file`.
- **Statistics (`sase-core/crates/sase_core/src/project_stats/plans.rs` & `src/sase/stats/`):**
  - Add `PlanTier::Legend` and `plans_legend: Option<u64>` to `ProjectStatsPlanCountsWire` + bump `PLANS_CACHE_SCHEMA_VERSION` from `3` to `4` (critical: prevents stale caches or miscounting legends as tales!).
  - Render `LEGEND` column/row in `sase stats` tables and Statistics TUI sub-tab (`src/sase/stats/render/tables.py`, `_view_builders.py`, `_view_models.py`).

#### 7. Agent Instructions & Skills (`/sase_plan`, Memory, & Optional Plugin)
- **`src/sase/macros/skills/sase_plan.md`** (generated skill source — remember `generated_skills.md`: commit to master first, then deploy via `sase skill init --force`):
  - Add `legend` under step 2 (*Choose the plan tier*) and step 3 (*Frontmatter shape*):
    - Choose `legend` **only** when the work justifies planning **multiple epics in advance** (`>= 2` `xlarge` phases) AND you already know of an existing research artifact that fits.
    - Never author a research file yourself to satisfy `research:`; if no fitting research exists, author an `epic` (or ask via `/sase_questions`).
    - Every epic-creating phase in a legend MUST have `size: xlarge`; non-`xlarge` phases (`xsmall`–`large`) are permitted for prep, shared rails, integration, or rollout gates.
    - Every phase MUST include a concise `description` (`<id>: <scope>`).
    - Never author a `legend` inside an existing epic/legend phase; child plans inside a legend are `epic` or `tale`.
    - Authoring a legend plan is `xlarge` work (`escalation.floors.legend_plan: "@xlarge"`).
- **Memory updates (authored as memory decisions via `/sase_memory_write`):**
  - `sase/memory/sase_sizes.md`: mention `legend` alongside `epic` for `xlarge` phases and plan-first routing.
  - `sase/memory/sase_beads.md`: note that legend plans map to `issue_type=plan, tier=epic` beads.
- **Independent follow-up in `sase-research-artifacts` (separate repo, zero core coupling):**
  - Update `src/sase_research_artifacts/xprompts/research_plan.md` rule 7 so when a research report sequences multiple epics that warrant planning upfront, `#research/plan` allows choosing `tier: legend` with `research: <report ref>` instead of unconditionally planning only the first epic.

---

## 4. Recommended Implementation Plan & Landmine Checklist

Because of `decisions:rust-core-required` and `sase-core`'s revision pin (`sase-core-revision.txt`), implement in **two coordinated repo phases** plus **two optional independent plugin follow-ups**:

### Phase 1 — `sase-core` (Rust Core)
Land first so `sase-core-revision.txt` can ratchet past it:
1. `crates/sase_core/src/plan/validate.rs` & `crates/sase_core_py/src/plans/`:
   - Extend `PlanTier` with `Legend` + `is_multi_phase()`.
   - Add `research: Vec<String>` (additive `skip_serializing_if = "Vec::is_empty"`, keeping `PLAN_WIRE_SCHEMA_VERSION = 3`).
   - Add `LEGEND_FIELDS = &["research"]`, portable locator validation, `@`-prefix/placeholder/duplicate checks, `>= 2` `xlarge` phase rule, required `phases[].description` on legends, inert `research` warning on `tale`/`epic`, and `plan_frontmatter_schema("legend")`.
2. `crates/sase_core/src/plan/read.rs`: recognize `"legend"` in `plan_kind_from_tier`.
3. `crates/sase_core/src/autonomy/` (`evaluate.rs`, `sentences.rs`, `tests.rs`):
   - Add `"legend_plan"` to `PRIVILEGED_KINDS` (always `ask`, zero change to `canonical_policy_json` digests!).
   - Map `Some("legend") => "legend_plan"` in `fleet_auto_approved`.
   - Add `"legend_plan"` display phrasing in `sentences.rs`.
4. `crates/sase_core/src/capability_rung/` (`wire.rs`, `decision.rs`):
   - Add `EscalationTrigger::LegendPlan` and `floors.legend_plan: Option<String>` defaulting to `Some("@xlarge")`.
5. `crates/sase_core/src/agent_archive/status.rs`:
   - Add `"LEGEND"` (`Stopped`), `"LEGEND APPROVED"` (`Running`), `"LEGEND CREATED"` (`Done`), `"LEGEND FAILED"` (`Failed`).
6. `crates/sase_core/src/project_stats/plans.rs` & `wire/response.rs`:
   - Add `PlanTier::Legend` and `plans_legend: Option<u64>`, bump `PLANS_CACHE_SCHEMA_VERSION` from `3` to `4`.
7. Add Rust unit + PyO3 round-trip tests; run `sase tool run check` in `sase-core`.

### Phase 2 — `sase` (Python Host, Validation, Bead Launch, TUI, CLI, Skill)
Ratchet `sase-core-revision.txt`, then implement in cleanly testable slices:
1. **Shared tier primitives & helpers:**
   - `src/sase/sdd/plan_tiers.py`: `PLAN_TIERS = ("tale", "epic", "legend")` + `is_multi_phase_tier(tier)`.
   - `src/sase/plan_tier_presentation.py`: add `"legend": _PlanTierPresentation(label="Legend", accent_color="#FF8700", glyph="✵")` (plus optional `glyph` field on `_PlanTierPresentation`).
   - `src/sase/plan_style.py`: add `"legend": "bold #FF8700"`.
   - `src/sase/sdd/plan_validate.py`: hydrate `research: tuple[str, ...]` on `_ValidatedPlan`.
   - `src/sase/sdd/plan_properties.py`: add `"research"` right after `"goal"` in `PLAN_PROPERTY_ORDER`.
2. **Host validation, link derivation, propose, escalation, & autonomy:**
   - `src/sase/main/_plan_propose_validation.py` & `plan_validate_handler.py`: add plugin-independent `research:` host resolution + anti-self-creation check.
   - `src/sase/main/plan_propose_handler.py`: add nesting guard (`legend` forbidden when active bead is `phase`/`plan`), wire `plan_trigger = "legend_plan"`, update `src/sase/agent/_escalation_stage_plans.py`, `src/sase/config/escalation.py`, `src/sase/default_config.yml` (`legend_plan: "@xlarge"`), and `src/sase/config/sase.schema.json`.
   - `src/sase/artifact_links/derive/_plan_research.py` + `_entry.py`: derive `plan:<rel> derives-from <target_ref>` from `research:` frontmatter.
3. **Gate, archive, and bead launch (preserving `tier: legend`!):**
   - `src/sase/plan_gate.py`, `_plan_gate_metadata.py`, `_plan_gate_shared.py`, `plan_approval_choices.py`, `_plan_approval_protocol.py`, `notification_gates/adapter_plan.py`, `notification_gates/kind_validation/plan.py`, `notification_gates/service_evaluation.py`: allow `authored_tier in {"epic", "legend"}` on `epic_plan` gates, pass `gate_kind="legend_plan"` to `evaluate_gate`, validate edits against `authored_tier`, and include `plan_tier`, `plan_research`, and `plan_epic_phase_count` in `action_data`.
   - `src/sase/plan_gate_turn/create.py` & `src/sase/agent/status_buckets.py`: add `LEGEND` / `LEGEND APPROVED` / `LEGEND CREATED` / `LEGEND FAILED`.
   - `src/sase/sdd/plan_archive.py`, `committed_plan_validation.py`, `src/sase/bead/cli_work_from_plan.py`, `cli_work_from_plan_helpers.py`, `epic_from_plan.py`, `plan_archive_doctor.py`: replace hardcoded `"epic"` tier arguments with detected `authored_tier` so archiving NEVER overwrites `tier: legend` with `tier: epic`, while continuing to create `BeadTier.EPIC` beads.
4. **TUI, Notifications, Beads, CLI, & Stats:**
   - `src/sase/sdd/plan_summary.py`, `_plan_display_models.py`, `_plan_display_loading.py`, `_plan_display_rendering.py`
   - `src/sase/ace/tui/modals/plan_approval_modal*.py`, `approve_options_modal.py`, `notification_modal_constants.py`, `bead_preview_render.py`
   - `src/sase/ace/tui/actions/agents/_toasts.py`, `_notification_plan_gate_load.py`, `_notification_plan_gate_submit.py`, `_agent_enter_labels.py`, `_revive_artifacts.py`, `_loading_helpers.py`
   - `src/sase/ace/tui/widgets/artifacts/plans_rendering.py`, `plans_detail.py`, `plan_filter_bar.py`, `bead_plan_links.py`, `beads_rendering.py`, `beads_detail.py`
   - `src/sase/ace/query_profile/profiles/_plans.py`, `src/sase/agent_session_plan_preview.py`, `src/sase/scripts/sase_clan_summary_epic.py`, `src/sase/bead/cli_detail_sections.py`
   - `src/sase/main/plan_explain.py`, `plan_show_render.py`, `plan_inventory_render.py`, `plan_approve_pending.py`, `plan_direct_approval_resolve.py`
   - `src/sase/stats/` (`_view_models.py`, `_view_builders.py`, `render/tables.py`)
5. **Skill & docs:**
   - Update `src/sase/macros/skills/sase_plan.md` (deploy via `sase skill init --force` after landing!).
   - Add memory decision for `sase/memory/sase_sizes.md` and `sase/memory/sase_beads.md`.
   - Update TUI visual/snapshot tests and `just check`.

### Phase 3 — Optional Independent Plugin Follow-Ups (Separate Repos)
1. **`sase-research-artifacts`:** Update `xprompts/research_plan.md` rule 7 so `#research/plan` can select `tier: legend` when a report justifies multiple epics upfront.
2. **`sase-telegram`:** Read `n.action_data.get("plan_tier") == "legend"` in `formatting.py` / `decision_keyboard.py` / `decision_receipt.py` / `gate_completions.py` to label legend gates as `"Legend"` (`📜`) instead of `"Epic"` (works smoothly as `"Epic"` even before this lands).

### Critical Landmine Checklist for Implementers

1. **Audit every binary `tier == "epic"` check:** Replace behavioral checks with `is_multi_phase_tier(tier)` so `"legend"` never falls into an `else:` tale branch (`plan_summary.py:84,109`, `plan_show_render.py:76,163,191`, `_plan_display_loading.py:162,174,189`, `plan_archive_doctor.py:397,451`, `_agent_associated_plan_summary.py:178,323`, `_plan_archive_approval.py:175`).
2. **Never overwrite `tier: legend` on archive:** `cli_work_from_plan.py:106`, `epic_from_plan.py:102`, `cli_work_from_plan_helpers.py:77`, and `archive_plan_file` must pass the plan's actual tier (`"legend"` or `"epic"`), never hardcoded `"epic"`.
3. **Bump `PLANS_CACHE_SCHEMA_VERSION` (`3` → `4`)** in `crates/sase_core/src/project_stats/plans.rs` so cached statistics re-scan and count legends cleanly.
4. **Keep CI plugin-free:** `validate_committed_plans.py` / `mode="archived"` must run only `sase-core`'s portable locator checks, never requiring `sase-research-artifacts` to be installed.
5. **Keep `sase_core_rs` compatibility:** Adding `"legend_plan"` to `PRIVILEGED_KINDS` leaves `canonical_policy_json` digests untouched, and `ValidatedPlanWire.research` uses `#[serde(default, skip_serializing_if = "Vec::is_empty")]`, keeping `PLAN_WIRE_SCHEMA_VERSION = 3`.

---

## 5. Open Decisions for Implementation Planning

Three small design choices remain best confirmed via Plan Decisions when authoring the implementation plan:

1. **Allow `http(s)://` URLs in `research:`?**
   - *Recommended default:* **Yes** (portable for users without sidecar repos, while artifact refs and local paths get strict host existence verification).
   - *Alternative:* Local paths and registered artifact refs only (stricter, guarantees every `research:` target is host-verifiable offline, at the cost of rejecting external RFC/doc URLs).
2. **Enforce the anti-self-creation check as a hard error or a warning?**
   - *Recommended default:* **Hard error** at `sase plan propose` (mechanically enforces Bryan's *"they should NOT attempt to create the research file themselves"* rule until `/sase_research` swarm invocation exists).
   - *Alternative:* Prompt-only instruction in `/sase_plan` (simpler, no git-diff inspection at propose time, relies on model compliance).
3. **Add `R` quick-preview for the `research:` artifact directly inside `PlanApprovalModal` in v1?**
   - *Recommended default:* **Yes** (small addition — reuses existing `PreviewPanelModal` and generic ref resolution — and makes reviewing a multi-epic legend genuinely delightful).
   - *Alternative:* Display the `∴ Research:` line in the modal header in v1 and open research from the Plans pane instead.
