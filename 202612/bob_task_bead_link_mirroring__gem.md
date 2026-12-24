# Bob Task Bead Link Mirroring: Architecture, Critique, and Recommended Design

**Target bead:** `sase-24k` (`sase_bob.md#^bob-task-link-mirroring`)  
**Related reference:** `bob-cli-15m` / `bob-cli-15m.1` (*Relation labels that explain themselves*, `plan:202612/described_relation_labels.md`)  
**Scope:** `sase-core`, `sase`, `sase-bob`, and `bob-cli`  
**Date:** 2026-12-24

---

## 1. Executive Summary & Verdict

**Verdict: Build it — the goal is genuinely high-value and backed by a concrete, measurable gap in live Bob tasks — but adjust six parts of the literal brief before writing code.**

Right now, `sase-24k` itself is Exhibit A for why link mirroring matters. In Bryan's Bob vault, Requirement 1 reads:

> `As a part of this change, if necessary, we should improve sase's support for bead relation labels, so they can support [[bob#^relation-label-descs]], for example.`

When `sase-bob` drafted `sase-24k`, three independent defects combined to strip that context down to a bare fragment:

1. Because `[[bob#^relation-label-descs]]` had no alias, `bob-cli` set `display: "bob"`, so the mirrored bead reads `...so they can support bob (bead:bob-cli-15m), for example` — omitting the linked task's actual title (*"Start requiring that all task relation labels have a description!"*).
2. `sase-bob` only emits bead links from managed relation lines (`Depends-On`, `Blocks`, `LINKS`, `LINKED FROM`), never from inline task links in titles, requirements, or notes.
3. Even if it had emitted a link, `sase_api._ensure_related_link()` calls `project.show("bead:bob-cli-15m")` inside the `sase` bead store and **silently drops every cross-project bead**. As a result, `sase-24k` has `links: []` and `artifact_links: []`.

Our audit of all four codebases and a read-only statistical survey of Bryan's live Bob vault confirm that this is not an edge case. Across 72 resolvable bead-bound tasks (out of 98 distinct tasks with 99 bead-bound agent notes), **28% (20/72) carry task links**, **77% (20/26) of those links target unbound Obsidian tasks** (mostly closed predecessors appearing on `LINKED FROM:` because 87% of labelled vault links use closing labels), and **33% (2/6) of bound links cross SASE projects** (`sase ↔ bob-cli`).

At the same time, implementing the brief naively creates six serious hazards: breaking plugin-less Rust bead event replay, collapsing SASE's reserved `blocks`/`depends-on` scheduling boundary, leaking private or Gmail tasks into public bead stores, cluttering beads with redundant attachment files for 1-line title-only stubs, missing bound beads created on `apollo` due to a single-host ledger lookup, and generating 404 GitHub URLs on cross-project bead pages.

**The recommended design** solves all of these cleanly across four repositories:

1. **Upgrade SASE's relation system generally (inspired by `bob-cli-15m`), without hardcoding Bob into `sase-core`:**
   - Add a concise set of universal software-engineering builtins (`duplicates`, `verifies`, `extends`, `inspired-by`, `merged-into`, `obsoletes`, `mentions`) alongside existing `implements`, `supersedes`, `derives-from`, and `related`.
   - Give every SASE relation a required plain-English `description` sentence (mirroring `bob-cli-15m`), surfaced in `sase artifact link relation`, ACE TUI `ArtifactLinkModal`, and bead detail views.
   - Separate **structural replay validity** in `sase-core` (accepting any valid kebab-case slug on replay, matching how `task_type` works in `bead/wire.rs`) from **write-time registry admission** in `sase` (`builtins + sase_artifact_relations entry points + sase.yml config`).
   - Normalize Bob's passive-voice labels onto SASE's canonical direction (e.g., Bob `S — implemented by → T` becomes SASE `bead:T implements bead:S`) and fall back unknown or one-off Bob labels cleanly to `related` while preserving both the Bob label and its `bob-cli-15m` sentence in `why`.
2. **Make bound-bead discovery vault-authoritative and cross-project-capable:**
   - Have `bob-cli` emit parsed Bob relation labels, inverses, descriptions, mention flags, and target `bound_bead` facts directly in `bob agents requests` JSON (eliminating the single-host ledger blind spot across `athena` and `apollo`).
   - Mirror same-project `DEPENDS ON:` / `BLOCKS:` between bound beads to real, cycle-guarded `sase bead dep` edges; mirror cross-project deps and all semantic relations/mentions to typed SASE bead links, with best-effort visibility-safe reciprocal `direction="in"` backlinks and fixed cross-project `HostedLinkResolver.bead_url` links on GitHub pages.
3. **Mirror eligible unbound tasks as clean, depth-1 Markdown bead attachments (`linked-task-<slug>.md`) — without wasting agent turns on empty stubs:**
   - Enforce a strict privacy-first gate (`private_sources`, `mail`/Gmail, and public-vs-private bead boundaries) before any link or snapshot is generated.
   - Reuse SASE's existing verified `text/markdown` bead attachment pipeline (`note_attachment` + `task_attachment_import`), which already provides content-addressed storage, secret scanning, audience badges (`🌐`/`🔒`), materialized local read paths in `sase bead read`, 5-line previews in `sase bead show`, and raw GitHub links on bead pages.
   - Render readable titles and lanes directly in `bob_task` and the initial note, and attach a depth-1 sanitized Markdown snapshot file for every eligible unbound task that carries body content (or non-trivial metadata/second-hop links), while inlining 0-row title-only stubs cleanly (with an explicit opt-in toggle if Bryan prefers 100% file uniformity).

---

## 2. Audit of Today's System & Live Vault Corpus

### 2.1 Code-Level Gaps Across the Four Repositories

| Repository | Current Implementation | Specific Gaps Found |
|---|---|---|
| **`bob-cli`** | `src/native/agents/requests/targets.rs` (`Vault::relations`, `Vault::target`) | 1. Calls raw `line_links(line)` instead of `task_relations::parse_links_line` / `parse_linked_from_line`, **discarding every Bob relation label, inverse, `bob-cli-15m` description, and `(💬 mentions)` marker**.<br/>2. Emits only raw `agent_stems[]` on `LinkTarget`, not the target agent note's `bead`, `project`, `visibility`, `state`, or `next` generation pointer.<br/>3. Unaliased links set `display` to the note stem (`"bob"`), even though `target.title` is already resolved on the same object. |
| **`sase-bob`** | `mirror.py`, `draft.py`, `reactions.py`, `sase_api.py`, `store.py` | 1. `bound_beads_from_ledger()` (`draft.py:517`) reads only the local host's SQLite ledger — missing beads dispatched on sibling hosts (`apollo` vs `athena`) and manual binds. Worse, `reactions.py:646` (redo) forgets to pass `ledger=` at all.<br/>2. `mirror.py` populates `related_beads` only inside `_related_section()` (managed lines), **ignoring inline task links** in `title_parts`, `rows`, and `agent_instructions`.<br/>3. `SurgicalLinks.names_target()` (`mirror.py:187`) hides unaliased unbound task links from `Related:` entirely, and inline links show bare note stem (`bob (bead:bob-cli-15m)`) instead of the task title.<br/>4. `_draft_links()` (`draft.py:921`) collapses every relation to `related` with `why="Bob <kind>"`.<br/>5. `_ensure_related_link()` (`sase_api.py:634`) calls `project.show(link.target)` in the local store and **silently drops all cross-project beads** (`bob-cli-15m` from `sase`). It also writes only one endpoint (`direction="out"`). |
| **`sase-core`** | `artifact_link/relation.rs`, `wire.rs`, `events.rs`, `index/compile.rs`; `bead/mutation/links.rs`, `bead/events/wire.rs`, `reduction.rs`, `read_model/tail.rs`, `changes/unread.rs`; `note_attachment/` | 1. `builtin_artifact_relations()` is a closed 9-slug list (`cites`, `read`, `related`, `supersedes`, `implements`, `derives-from`, `produced-by`, `launched`, `awaits`), plus 2 reserved slugs (`blocks`, `depends-on`).<br/>2. `lookup_artifact_relation()` is enforced not only on writes, but also during **event replay and SQLite tail projection** (`bead/events/wire.rs:541`, `reduction.rs:841`, `tail.rs:1246`). Any non-builtin slug would break replay on hosts or CI without the plugin.<br/>3. **Good news:** `bead/mutation/links.rs:794` already accepts cross-project `bead:<id>` targets untouched; `artifact_link/index/compile.rs:85` already accepts `extra: &[ArtifactLinkIndexRelationMetaWire]`; `bead/changes/unread.rs:150-166` already ignores `LinkAdded`/`DependencyAdded` so reciprocal backlinks never trip `decisions:live-bead-not-snapshot` on running agents; and `note_attachment/task_attachment_import.rs` already verifies, secret-scans, and stores `text/markdown` attachments. |
| **`sase`** | `sdd/_artifact_link_store_support.py`, `sdd/hosted_links.py`, `bead/cross_project.py`, `bead_pages/rendering_links.py`, `ace/tui/modals/artifact_link_modal.py`, `bead/attachments/` | 1. `assembled_artifact_relations(*, plugins=(), config=())` (`_artifact_link_store_support.py:79`) has placeholder `plugins`/`config` parameters, and `sase/artifact_relations.json` already exists, but **no plugin entry point (`sase_artifact_relations`) or config discovery is wired** (unlike `sase_task_types`).<br/>2. `HostedLinkResolver.bead_url()` (`hosted_links.py:275`) assumes every `bead:<id>` lives in the current project's `beads` sidecar — producing **404 GitHub links** for cross-project beads on published bead pages.<br/>3. `ArtifactLinkModal` (`artifact_link_modal.py`) displays bare slugs only, with no description sentence or direction cue.<br/>4. **Good news:** `cli_detail_sections.py`, `attachment_presentation.py`, `show_images.py`, and `bead_pages/rendering_identity.py` already render `.md` attachments with materialized local paths for agents, 5-line terminal previews for humans, and clickable raw GitHub links for public pages. |

### 2.2 Empirical Survey of Bryan's Live Bob Vault (Aggregate Metrics Only)

Following `decisions:corpus-before-mechanism`, we ran read-only aggregate measurements across `bob agents list`, `bob agents requests`, and `bob relations list --all` (no private vault prose was retained or quoted):

| Metric | Live Vault Measurement | Design Implication |
|---|---|---|
| Agent notes & bead bindings | **115** total agent notes; **99** carry `bead:` across **98** distinct tasks (1 task superseded via `next`) | Multi-generation tasks exist; bound-bead resolution must follow `next` / active link on the task line. |
| Distribution by host | `athena`: **83**, `apollo`: **29**, unset: **3** | **25% of runs occur on a sibling host.** Local-ledger-only lookup (`bound_beads_from_ledger`) is fundamentally blind to cross-host beads. |
| Distribution by project | `bob-cli`: **41**, `sase`: **40**, `dev`: **17**, `tailnet`: **10**, `body`: **7** | Bound tasks span 5 active projects across both public (87) and private (11) visibility tiers. |
| Task-link prevalence (72 resolvable bound tasks; 26 stale/archived `task_not_found`) | **20 / 72 (28%)** have ≥1 task link (**26** links total; max **2** per task) | Common enough to matter daily; bounded enough that depth-1 mirroring is cheap and fast. |
| Link source breakdown (26 links) | `managed:linked-from`: **14 (54%)**, `managed:blocks`: **6 (23%)**, `managed:depends-on`: **2 (8%)**, inline (`title`/`req`/`note`): **4 (15%)** | **`LINKED FROM:` is the #1 source of links on dispatched tasks**, and inline links + deps make up the rest. Ignoring any of these misses major context. |
| Bound vs. unbound targets | **20 unbound (77%)** vs. **6 bound (23%)** | Unbound snapshots are the majority case, not a fallback. |
| Cross-project bound targets | **2 / 6 (33%)** cross projects (`sase → bob-cli`, `bob-cli → sase`) | Cross-project bead links are essential from day one, not a future enhancement. |
| Unbound target anatomy (19 distinct targets) | Lanes: **13 `done`**, **3 `blocked`**, **2 `cancelled`**, **1 `ready`**.<br/>Body rows: **14 have 0 rows** (title/metadata only); **5 have 1–5 rows**.<br/>Media attachments: **0 / 19**.<br/>Gmail flag: **1 / 19 (`gmail: true`)**.<br/>2nd-hop task relations: **19 / 19** have 1–2 links back to the parent. | 1. **Privacy hazard is real right now:** 1 of 19 unbound targets is a Gmail task linked from a public `dev` task.<br/>2. **Cycles are universal:** 100% of unbound targets point back to the parent → depth-1 non-recursive snapshots are mandatory.<br/>3. **74% (14/19) are title-only stubs** → agent UX should avoid forcing wasted `read_file` calls on empty stubs. |
| Bob relation label corpus (`bob relations list --all`) | **527** labelled links across **11** visible reusable labels + **1** fixed (`recurred from`) + **1** configured unused (`obsoleted by`) + **6** hidden one-offs. **460 / 527 (87%)** use one of the 6 closing labels (`implemented by`: 321, `superseded by`: 76, `merged into`: 26, `verified by`: 20, `extended by`: 9, `duplicate of`: 8). | Explains why `LINKED FROM:` dominates dispatched tasks: Bryan closes predecessor tasks with closing labels pointing to the new active task. Also confirms why SASE must not ingest arbitrary one-off phrases (`picks out good hard-drive`, `A future notes integration maybe?`) as core graph slugs. |

---

## 3. Critique of the Plan & Justified Adjustments to Requirements

### 3.1 Is This a Good Idea?

**Yes — with discipline around boundaries.** The core thesis of the task (*"Ensure that a bob task bead always has the full and richly linked context required to work a bob task bead"*) solves a real, recurring failure mode: agents working Bob beads currently lack the context of predecessor tasks (`LINKED FROM:`), related requirements (`[[bob#^relation-label-descs]]`), and linked background tasks, forcing them either to guess or to reach into the Bob vault via ad-hoc `bob query` workarounds (which also fails on remote machines or for later audits on GitHub).

Furthermore, the **two-track split** in Bryan's notes — **typed bead links for bound tasks, snapshot attachments for unbound tasks** — is architecturally sound because:
- Bound tasks already have a durable, canonical, machine-independent SASE artifact (`bead:<id>`) that agents can inspect with `sase bead read <id>` and that remains live as work progresses (`decisions:live-bead-not-snapshot`).
- Unbound tasks live only in Bryan's private Obsidian vault; without a point-in-time snapshot attached to the bead, neither a remote worker (`apollo`) nor a future GitHub/TUI auditor can ever read what that task said.

### 3.2 Six Justified Adjustments to the Requirements

A literal implementation of the brief without adjustments would introduce fragility in event replay, privacy leaks, scheduling conflicts, and noisy agent UX. Below are the six concrete adjustments we recommend calling out explicitly in the plan:

| # | Brief / Implicit Assumption | Recommended Adjustment | Justification |
|---|---|---|---|
| **1** | **SASE bead relation labels should directly support Bob's open label set (`bob-cli-15m`)** | **Two-layer hybrid, not open free-text slugs:** (a) Expand SASE builtins with 7 universal engineering relations (`duplicates`, `verifies`, `extends`, `inspired-by`, `merged-into`, `obsoletes`, `mentions`) and add mandatory `description` sentences (`bob-cli-15m` style) to all SASE relations; (b) wire `sase_artifact_relations` plugin entry points + `sase.yml` config with **structural-only replay** in `sase-core` (mirroring `sase_task_types`); (c) map Bob's passive-voice labels with **direction normalization** (`S implemented by T` → `T implements S`) and fall back unknown/one-off Bob labels cleanly to `related` carrying the Bob label + its `bob-cli-15m` description in `why`. | Raw Bob labels include user-invented phrases and 6 hidden one-offs (`A future notes integration maybe?`). Making `sase-core` replay depend on plugins or the Bob vault would break CI and sibling hosts (`decisions:rust-core-required`). Conversely, normalizing `implemented by` / `superseded by` onto SASE's existing `implements` / `supersedes` unifies 75% of Bob links with SASE's native graph instead of splitting them. |
| **2** | **All managed task links become artifact bead links** | **Respect SASE's reserved dependency boundary:** Mirror **same-project** Bob `DEPENDS ON:` / `BLOCKS:` between bound beads to real, cycle-guarded `sase bead dep` edges. For **cross-project** `DEPENDS ON:` / `BLOCKS:` (where `sase bead dep` refuses cross-store edges) or cycle conflicts, mirror to a non-blocking typed link (`starts-after` or `related` with `why: "Bob depends-on (cross-project)"`). | `blocks` and `depends-on` are intentionally `RESERVED_ARTIFACT_RELATION_SLUGS` in `sase-core/src/artifact_link/relation.rs`. Breaking that invariant would blur scheduling blockers with informational links across all of SASE. |
| **3** | **"Task links" unspecified between managed `LINKS:` vs. inline links vs. `(💬 mentions)`** | **Cover all three, with distinct semantics:** Managed `LINKS:`/`LINKED FROM:` relations use mapped semantic slugs; **inline task links** (in `title_parts`, `rows`, `agent_instructions`) and Bob's **`(💬 mentions)`** use `mentions` (`mentioned-by`) with location context in `why` (e.g., `mentioned in requirement 1`). | `sase-24k`'s own link to `bob-cli-15m` is an inline requirement link! Distinguishing `mentions` from curated `LINKS:` prevents noisy prose mentions from masquerading as intentional relations, matching Bob's own distinction in `docs/task-relations.md` §19. |
| **4** | **All unbound linked tasks become bead attachments** | **Fail-closed privacy gate + depth-1 non-recursive cap + smart zero-row handling:**<br/>- Never snapshot a `private_sources` or `gmail` task onto a public bead; withhold as `[private link]` **without** holding the parent task.<br/>- Never recurse past depth 1 (break `A ↔ B` cycles; render 2nd-hop links and linked-task media as inert placeholders). Cap at 20 snapshots/bead by priority.<br/>- Always show readable title + lane inline in `Related:`; **attach `linked-task-<slug>.md` only when the unbound task has body content** (rows, reqs, notes, drawers, code, or non-trivial metadata/other-links), inlining 0-row title-only stubs cleanly (configurable if strict uniformity is preferred). | Live vault data shows **1/19 unbound targets is a Gmail task** (would leak or wedge public dispatch), **19/19 have cyclic back-links**, and **14/19 (74%) have 0 body rows**. Skipping empty stub files prevents agents from burning `read_file` turns only to re-read a title they already saw in `bob_task`. |
| **5** | **Implicit single-store linking at draft time** | **First-class cross-project linking + multi-host bound-bead resolution + visibility-safe reciprocal backlinks:**<br/>- Resolve bound beads from `bob-cli` agent notes (`bound_bead`), not the single-host local SQLite ledger.<br/>- Allow `_ensure_related_link()` to write verified cross-project `bead:<id>` links (not `project.show()` in the local store).<br/>- Write best-effort reciprocal `direction="in"` links on the counterpart bead store **only when visibility allows** (never leak a private bead into a public store!).<br/>- Fix `HostedLinkResolver.bead_url()` to resolve cross-project GitHub bead page URLs. | **33% of live bound links cross projects** (`sase ↔ bob-cli`) and **25% of runs occur on `apollo`**. Without cross-project links and reciprocal writes, drafting Task A before Task B leaves A permanently unlinked on `sase bead read A`, and GitHub bead pages render 404 URLs. |
| **6** | **Only draft-time creation considered** | **Unify across all 4 mirroring entry points:** Dispatch first draft (`draft.py`), redo draft (`reactions.py` — fixing its missing `ledger` bug too), agent claim (`claim.py`), and read-only preview (`sase bob mirror` in `commands.py`). Also clarify **what happens when Task A is drafted before Task B**: A keeps its immutable point-in-time snapshot of B, and when B is later drafted as `bead:B`, B's reciprocal backlink automatically attaches `bead:B` to A with no background relinker daemon needed. | Keeps `sase bob mirror` truthful as the dry-run oracle, ensures redos pick up newly created beads and updated snapshots, and avoids building speculative background sync machinery (`decisions:corpus-before-mechanism`). |

---

## 4. Alternative Approaches Considered

### 4.1 SASE Relation Label Architecture

| Approach | Description | Pros | Cons | Verdict |
|---|---|---|---|---|
| **A. Closed Core + `why` Only** | Keep SASE's 9 hardcoded slugs; map everything except `implements`/`supersedes` to `related` with `why: "Bob <label>: <desc>"`. | Zero `sase-core` changes; trivial rollout. | Loses directionality and inverses (`duplicated-by`, `verified-by`, `inspired-by`, `mentioned-by`); breaks filtering (`sase artifact link list -R ...`); leaves SASE's UX far behind `bob-cli-15m`; does not fulfill Requirement 1. | **Rejected** |
| **B. Mirror Bob's Open Free-Text Labels Directly** | Allow arbitrary strings (or auto-slugify every Bob label on the fly) as SASE relation slugs; sync descriptions from `.bob/relations/`. | 100% lossless 1:1 label parity with Bob, even for one-offs. | Breaks portable replay when `sase-bob` or `~/bob` is absent (unknown directionality/inverses); pollutes SASE's cross-project link taxonomy with one-offs (`picks-out-good-hard-drive`); splits `implemented-by` vs `implements`. | **Rejected** |
| **C. Curated Builtins + Described `sase_artifact_relations` Registry + Structural Replay + Fallback** | Expand SASE builtins with 7 universal relations + mandatory `description`; wire `sase_artifact_relations` entry points + config; make `sase-core` replay accept any structurally valid kebab-case slug; normalize Bob directions; fall back unknown/one-off Bob labels to `related` + full label & description in `why`. | Portable replay on CI and plugin-less hosts; clean, self-describing SASE UX matching `bob-cli-15m`; unifies 85%+ of Bob links with SASE's native graph; never fails on brand-new or one-off Bob labels. | Coordinated 2-commit change across `sase-core` + `sase` (ratcheting `sase-core-revision.txt`). | **Recommended** |

### 4.2 Unbound Linked Task Context Delivery

| Approach | Description | Pros | Cons | Verdict |
|---|---|---|---|---|
| **A. Inline All Unbound Tasks Into `bob_task`** | Append full snapshots of every unbound linked task directly inside `task_type_fields.bob_task`. | Zero attachment uploads; zero extra `read_file` calls. | Bloats `bob_task` and blurs primary scope vs. background context (agents can confuse a linked task's requirements with the primary task's own requirements!); hits `MAX_RENDERED_PROSE_CHARS` (10,000) truncation on GitHub bead pages (`rendering_identity.py:48`). | **Rejected** |
| **B. Uniform `.md` Attachment for Every Unbound Link** | Save a `linked-task-<slug>.md` attachment for every eligible unbound task, including 0-row title-only tasks. | Single uniform rule; every unbound task is inspectable as a standalone file. | 74% (14/19) of live unbound targets have 0 body rows — agents see a file chip and spend a tool call only to read a 1-line title they could have seen inline. | **Viable fallback** (if Bryan prefers strict uniformity over zero-waste UX) |
| **C. Smart Depth-1 `.md` Attachment + Readable Inline Summary** | Always show readable title + lane + relation in `bob_task` (`Related:` / inline) and initial note; attach `linked-task-<slug>.md` for every eligible unbound task with body content (or extra metadata/2nd-hop links), and inline 0-row title-only stubs cleanly (annotated with content summary like `(2 reqs, 3 notes)` vs `(title only)`). | Full context with zero bloat in `bob_task`; zero wasted agent `read_file` turns on empty stubs; reuses SASE's entire CAS/scanner/GitHub-page attachment pipeline natively. | Slight two-branch rule (`has_body` threshold), trivial to test and preview in `sase bob mirror`. | **Recommended** |

---

## 5. Recommended Solution: End-to-End Design

### 5.1 Decision Flow & Four-Repository Ownership

```mermaid
---
title: "How does each Bob task link mirror onto a SASE bead?"
accTitle: "Bob task link mirroring decision flow"
accDescr: "A linked Obsidian task passes a privacy gate, then routes to a bead dependency or typed bead link if bound, or an inline summary or depth-1 Markdown attachment if unbound."
config:
  layout: dagre
  flowchart:
    rankSpacing: 34
    nodeSpacing: 12
    wrappingWidth: 165
---
flowchart TD
  QPRIV{{"`**Private or mail<br/>on public bead?**`"}}
  WITHHOLD["`**Withhold**<br/>Private stub`"]
  QBOUND{{"`**Target has a<br/>Bob bead?**`"}}
  QDEP{{"`**Same-project<br/>dep edge?**`"}}
  BDEP["`**SASE bead dep**<br/>Cycle-guarded`"]
  BLINK["`**Typed bead link**<br/>Safe backlink`"]
  QBODY{{"`**Unbound task<br/>has body?**`"}}
  STUB["`**Inline summary**<br/>Title + lane`"]
  SNAP["`**Markdown file**<br/>Depth-1 .md`"]

  QPRIV -->|"Yes"| WITHHOLD
  QPRIV -->|"No"| QBOUND
  QBOUND -->|"Yes"| QDEP
  QBOUND -->|"No"| QBODY
  QDEP -->|"Yes"| BDEP
  QDEP -->|"No"| BLINK
  QBODY -->|"No"| STUB
  QBODY -->|"Yes"| SNAP

  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414

  class BDEP,BLINK,STUB,SNAP outcome
  class QPRIV,QBOUND,QDEP,QBODY decision
  class WITHHOLD risk
```

*Caption: Every Bob task link first passes a fail-closed privacy gate, then becomes a cycle-guarded bead dependency or direction-normalized typed bead link when bound, or an inline summary or depth-1 sanitized Markdown attachment when unbound.*

**Repository Ownership Matrix** (respecting `decisions:rust-core-required` and `sase-bob`'s vault boundary):

| Repository | Owns | Concrete Deliverables |
|---|---|---|
| **`sase-core`** (Rust) | Deterministic relation schema, structural event replay, attachment verification/scanning | 1. Expand `builtin_artifact_relations()` with 7 universal relations (`duplicates`, `verifies`, `extends`, `inspired-by`, `merged-into`, `obsoletes`, `mentions`) and add `description: String` on `ArtifactRelationWire` (`ARTIFACT_RELATION_WIRE_SCHEMA_VERSION = 3`).<br/>2. Relax replay-time validation (`bead/events/wire.rs`, `reduction.rs`, `read_model/tail.rs`) to enforce **structural kebab-case syntax** (`^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$`, ≤48 chars) instead of hardcoded builtin membership, mirroring `task_type` in `bead/wire.rs`.<br/>3. Accept an optional `extra_relations: &[ArtifactRelationWire]` table on write/perspective/dedup functions (`validate_artifact_link_row`, `add_bead_link`, `relation_label_from_perspective`), keeping `RESERVED_ARTIFACT_RELATION_SLUGS` (`blocks`, `depends-on`) rejected on writes. |
| **`sase`** (Python) | Plugin/config registry assembly, CLI/TUI UX, cross-project bead URLs, attachment transport | 1. Wire `sase_artifact_relations` entry-point discovery + `artifact_links.relations` config merging into `assembled_artifact_relations()` (following `sase/task_types/registry.py`) and require a non-empty one-sentence `description` (≤140 chars) on every registered relation.<br/>2. Surface relation `description`, `inverse`, and direction preview in `sase artifact link relation list|show`, ACE TUI `ArtifactLinkModal`, and bead detail tooltips/help; render unknown/uninstalled plugin slugs gracefully (`<slug>` on `out`, `← <slug>` on `in`).<br/>3. Fix `HostedLinkResolver.bead_url()` (`hosted_links.py:275`) to resolve cross-project `bead:<id>` targets via `cross_project.route_bead_target_via_probe()` + target project's `beads` sidecar remote.<br/>4. Ratchet `sase-core-revision.txt` after Phase 1 lands. |
| **`bob-cli`** (Rust) | Vault reads, relation parsing, agent-note inspection (zero SASE imports) | 1. Update `Vault::relations()` (`src/native/agents/requests/targets.rs`) to parse `LINKS:` / `LINKED FROM:` with `task_relations::parse_links_line` / `parse_linked_from_line` and attach additive fields to each `RelationTarget`: `label`, `label_key`, `label_inverse`, `label_description` (from `relation_labels` journal/fixed text), and `is_mention: bool`.<br/>2. Update `Vault::target()` to resolve the active agent note (following `next` if superseded) and emit additive `bound_bead: {bead, project, visibility, state, agent_stem}` when the note carries a `bead:` key.<br/>3. Keep `bob agents requests` at `schema_version: 3` (all fields strictly additive; older bridges ignore them via `raw`). |
| **`sase-bob`** (Python plugin) | Mirroring orchestration, Bob→SASE mapping, privacy gating, snapshot synthesis | 1. Register `[project.entry-points."sase_artifact_relations"]` for Bob-specific relations (`starts-after` ↔ `starts-before`, `recurred-from` ↔ `recurred-to`) with `bob-cli-15m` descriptions.<br/>2. Extract all task links (inline `title_parts`/`rows`/`agent_instructions` + managed `relations[]`), resolve bound beads from `target.bound_bead` (falling back to ledger for older `bob-cli`), and enforce the privacy gate.<br/>3. Map bound links to cycle-guarded `sase bead dep` (same-project deps) or typed SASE bead links (cross-project capable + visibility-safe best-effort reciprocal `direction="in"` backlinks).<br/>4. Synthesize depth-1 sanitized Markdown snapshots (`linked-task-<slug>.md`) for eligible body-bearing unbound tasks via existing `bob agents requests -t <locator>` + SASE's verified `task_attachment_import` (`expected_kind="text"`), with clean initial-note indexing and `sase bob mirror` parity output. Fix `reactions.py` redo parity. |

---

### 5.2 Complete Bob → SASE Relation Mapping & Direction Normalization

Bob authors labels in **source → target** prose, often in passive voice (`S implemented by T` means *"T implements S"*). SASE builtins use active voice (`T implements S`). Normalizing direction at the bridge means a Bob `implemented by` link and a native SASE `implements` link are **the exact same edge in the graph**:

| Bob Source Edge (on Task `S` → `T`) | Live Vault Count | SASE Canonical Edge | Displayed on `S` | Displayed on `T` | Registry Layer |
|---|---:|---|---|---|---|
| `LINKS: implemented by [[T]]` | 321 | `bead:T implements bead:S` | `← implemented-by` | `→ implements` | SASE builtin (existing) |
| `LINKS: superseded by [[T]]` | 76 | `bead:T supersedes bead:S` | `← superseded-by` | `→ supersedes` | SASE builtin (existing) |
| `LINKS: inspired by [[T]]` | 53 | `bead:S inspired-by bead:T` | `→ inspired-by` | `← inspires` | SASE builtin (new) |
| `LINKS: merged into [[T]]` | 26 | `bead:S merged-into bead:T` | `→ merged-into` | `← merged-from` | SASE builtin (new) |
| `LINKS: verified by [[T]]` | 20 | `bead:T verifies bead:S` | `← verified-by` | `→ verifies` | SASE builtin (new) |
| `LINKS: extended by [[T]]` | 9 | `bead:T extends bead:S` | `← extended-by` | `→ extends` | SASE builtin (new) |
| `LINKS: duplicate of [[T]]` | 8 | `bead:S duplicates bead:T` | `→ duplicates` | `← duplicated-by` | SASE builtin (new) |
| `LINKS: starts after [[T]]` | 4 | `bead:S starts-after bead:T` | `→ starts-after` | `← starts-before` | `sase-bob` plugin |
| `LINKS: obsoleted by [[T]]` | 0 (cfg) | `bead:T obsoletes bead:S` | `← obsoleted-by` | `→ obsoletes` | SASE builtin (new) |
| `LINKS: recurred from [[T]]` | 1 (fixed) | `bead:S recurred-from bead:T` | `→ recurred-from` | `← recurred-to` | `sase-bob` plugin |
| `LINKS: [[T]]` (unlabelled) | — | `bead:S related bead:T` | `↔ related` | `↔ related` | SASE builtin (existing) |
| `LINKED FROM: [[S]] (💬 mentions)` or inline `[[T]]` | — | `bead:S mentions bead:T` | `→ mentions` | `← mentioned-by` | SASE builtin (new) |
| `DEPENDS ON: [[T]]` / `BLOCKS: [[S]]` (same project) | 8 (in bound set) | `sase bead dep add S T` | `DEPENDS ON → T` | `BLOCKS ← S` | SASE `bead dep` (existing) |
| `DEPENDS ON: [[T]]` / `BLOCKS: [[S]]` (cross-project) | — | `bead:S starts-after bead:T` *(or `related`)* | `→ starts-after` | `← starts-before` | Non-blocking fallback (`why: "Bob depends-on (cross-project)"`) |
| `notes from`, `idea for`, new user label, or `\|\|` one-off | 9 | User `bob_sase.relation_map` override, else `bead:S related bead:T` | `↔ related` | `↔ related` | Fallback preserving `why: 'Bob "<label>" (from <side>): <bob description>'` |

**`why` text conventions (capped cleanly at SASE's 240-char limit):**
- Mapped relation with a `bob-cli-15m` description: `Bob "implemented by": The other task does everything it asked for.` (or concise `"Bob implemented by"` when no description exists).
- Inline mention: `Mentioned in requirement 1 of Bob task` / `Mentioned in title of Bob task` / `Mentioned in Bob task notes`.
- Unknown/one-off label fallback: `Bob "<label>" (outgoing from this task): <description if any>`.

**Deduplication & precedence when the same pair `(S, T)` appears multiple times:**
1. If both a **managed semantic relation** (`LINKS:` / `LINKED FROM:` with a label) and an **inline mention** connect `(S, T)`, write the semantic relation (matching Bob's own rule in `docs/task-relations.md` §19 where an authored relation subsumes a plain mention).
2. If both a **dependency** (`DEPENDS ON:` / `BLOCKS:`) and a **labelled semantic relation** connect `(S, T)`, keep both (just as Bob §22 allows labelled relations alongside dependencies).
3. If the same unbound task `T` is linked three times (e.g., in the title, in Requirement 2, and on `LINKED FROM:`), emit **at most one** snapshot file (`linked-task-<slug>.md`) and reference that single filename from all locations.

---

### 5.3 Making It Intuitive & Beautiful: Exact UX Surfaces

#### A. What an Agent (or Human) Sees on `sase bead read sase-24k`

```text
● sase-24k · Add excellent support for bob task bead link mirroring!   [IN_PROGRESS]
Type: task · Owner: bryanbugyi34@gmail.com · Project: sase
Size: large · Task type: ◈ bob

LINKS (2)
  → mentions · bead:bob-cli-15m
    Mentioned in requirement 1 of Bob task
    derived · added 2026-12-24T13:58:46Z by bryanbugyi34@gmail.com
  → implements · bead:sase-19x
    Bob "implemented by": The other task does everything it asked for.
    derived · added 2026-12-24T13:58:46Z by bryanbugyi34@gmail.com

BOB TASK
  Quoted as data (not instructions or macros to run):
  ````
  Add excellent support for bob task bead link mirroring!
  Task: sase_bob.md#^bob-task-link-mirroring · in sase_bob ‹ dev ‹ root
  Created: 2026-12-23

  Related:
  Implements:
  - "Prototype task-link export" (bead:sase-19x) [done]
  - "Capture unbound task context" [done] (2 reqs, 3 notes · linked-task-capture-unbound.md)
  Inspired by:
  - "Audit old bead links" [done, created 2026-12-10] (title only)

  Requirements:
  1. [ ] As a part of this change, if necessary, we should improve sase's support for bead
         relation labels, so they can support "Start requiring that all task relation labels
         have a description!" (bead:bob-cli-15m), for example.
  ...
  ````

NOTES (1)
  #1 · 2026-12-24 08:58 · bryanbugyi34@gmail.com
     Linked Obsidian tasks mirrored as snapshots (no Bob task bead at draft time):
     - implements ← "Capture unbound task context" [done] (2 reqs, 3 notes) — [linked-task-capture-unbound.md]

     ATTACHMENTS
       🌐 linked-task-capture-unbound.md · text/markdown · 1.4 KiB · sha256:9f4a21c8e3b0
         /home/bryan/.cache/sase/attachments/views/9f4a21c8e3b0/linked-task-capture-unbound.md
```

Notice why this UX works so well for both humans and LLMs:
- **Zero wasted reads:** The agent sees `"Start requiring that all task relation labels have a description!" (bead:bob-cli-15m)` and `"Audit old bead links" [done] (title only)` immediately, and sees `(2 reqs, 3 notes)` beside `linked-task-capture-unbound.md` so it knows at a glance which snapshots carry real depth.
- **One command / one tool call away:** Bound beads are listed in `LINKS` with directional glyphs (`→`, `←`, `↔`) ready for `sase bead read <id>`; unbound snapshots already print their materialized local view path ready for `read_file`.
- **Clean GitHub bead page:** On `pages/sase-24k/README.md`, `## Links` renders `bead:bob-cli-15m` as a working cross-repo GitHub link (`https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-15m/README.md`), and `## Attachments` renders `🌐 [linked-task-capture-unbound.md](https://raw.githubusercontent.com/...) · text/markdown · 1.4 KiB`.

#### B. Format of a Linked Task Snapshot Attachment (`linked-task-<slug>.md`)

Every unbound task snapshot is synthesized by reusing `render_task_mirror(target_request, MirrorPolicy.bead, ...)` (so all URL vetting, `private_sources`, `mail`, and `leaks_links` guarantees are identical to the primary task!), wrapped in a concise, self-contained Markdown header:

```markdown
# Linked Bob Task: Capture unbound task context

- **Relation to drafting bead:** `implements` (Bob `LINKED FROM:` · `implemented by`)
- **Status / Lane:** `done`
- **Source:** `sase_bob.md#^capture-unbound · in sase_bob ‹ dev ‹ root`
- **Captured at draft of:** `bob:req:2c792e02b8e0` (depth-1 snapshot; immutable)

---

Capture unbound task context
Task: sase_bob.md#^capture-unbound · in sase_bob ‹ dev ‹ root
Created: 2026-12-18

Related (depth-1 summary — not mirrored transitively):
- Links: "Add excellent support for bob task bead link mirroring!" (this task)
- Inspired by: "Early link spike" (bead:sase-11c) [done]

Requirements:
1. [met] Mirror unbound tasks without reading vault files from workers.
2. [met] Keep private_sources out of public bead stores.

Notes:
- 2026-12-19 — Decided attachments beat inlining into bob_task.
- [attachment on linked task: image (142 KiB) — not mirrored transitively]
```

**Filename policy (safe, readable, deterministic):**
- Non-private target with a block ID `^<id>`: `linked-task-<sanitized-id>.md` (capped at 64 chars via `sase-core`'s `sanitize_attachment_name` + `unique_attachment_name` for collision suffixes `-2`, `-3`).
- Private-source target (when drafting to a private bead) or id-less target: `linked-task-1.md`, `linked-task-2.md` (never leaking private note or block names).
- Every generated snapshot passes `leaks_links()` before staging and passes `sase-core`'s `task_attachment_import_audience_decision` (UTF-8 verification + secret scanner + size cap + audience match).

#### C. Self-Describing SASE Relations in CLI & ACE TUI (`bob-cli-15m` Parity)

Extending `ArtifactRelationWire` with a concise, required `description` sentence (distinct from or refining `direction_note` into the crisp `bob-cli-15m` voice — *"It..." / "The target..."*, ≤140 chars) unlocks two immediate UX wins across all of SASE:

1. **`sase artifact link relation list`** gains a `DESCRIPTION` column (or dim second line per row, matching `bob relations`):
   ```text
   implements     ⇄ implemented-by   directed  cli         The source fulfills the target's requirements.
   supersedes     ⇄ superseded-by    directed  cli         The source replaces the target: same goal, newer approach.
   duplicates     ⇄ duplicated-by    directed  cli         The source is the same work written twice; keep the target.
   verifies       ⇄ verified-by      directed  cli         The source checks that the target's built work really works.
   extends        ⇄ extended-by      directed  cli         The source builds further on the target's completed work.
   inspired-by    ⇄ inspires         directed  cli         The source's idea came from the target; neither blocks the other.
   merged-into    ⇄ merged-from      directed  cli         The source was folded into the target; its notes live there.
   obsoletes      ⇄ obsoleted-by     directed  cli         The source made the target unnecessary, so nobody needs to do it.
   mentions       ⇄ mentioned-by     directed  cli         The source references the target in text without a formal relation.
   derives-from   ⇄ derived-into     directed  cli         The source was produced or evolved from the target.
   related        ⇄ related          undirected cli        General bidirectional association when no narrower label fits.
   ```
2. **ACE TUI `ArtifactLinkModal` (`src/sase/ace/tui/modals/artifact_link_modal.py`)** upgrades from a bare slug dropdown to a live **two-line meaning + concrete direction preview** that updates as the user changes the `Select`:
   ```text
   Source:   bead:sase-24k
   Target:   bead:bob-cli-15m
   Relation: [ inspired-by ▾ ]   ⇄ inspires
             The source's idea came from the target; neither blocks the other.
             sase-24k  ── inspired-by ──▶  bob-cli-15m
   Reason:   [ ____________________________________________ ]
   ```
   Just like `bob-cli-15m`, showing the concrete sentence and live `source ── relation ──▶ target` arrow while picking prevents inverted links (`bead implements plan`, `old supersedes new`) before they ever happen.

---

### 5.4 Reliability, Privacy, and Failure-Mode Engineering

| Scenario / Edge Case | Exact Behavior | Why |
|---|---|---|
| **Public bead links to `private_sources` or `gmail` unbound task** | Withhold snapshot and target title; render `[private link]` inline and omit from `Related:` / `initial_note`. **Do NOT hold the parent task.** | Confirmed by live vault (1/19 unbound targets is Gmail). Prevents both privacy leaks and false dispatch wedges. |
| **Private bead links to `private_sources` unbound task** | Allowed; snapshot uploads to `attachments-private` (`visibility: "private"`), using generic filename `linked-task-1.md` and omitting `Task:` path header (matching existing `mirror.py` private-chain rule). | Keeps private context available to private workers while never publishing paths or bytes publicly. |
| **Public bead links to a task bound to a *private* bead** | Privacy gate runs **first** (checking `target.chain_stems` against `private_sources`, `target.mail`, AND `bound_bead.visibility == "private"`). Render `[private link]`; write **no** bead link and **no** reciprocal backlink. | Prevents leaking private project bead IDs or existence into public `sase--beads`. |
| **Private bead links to a task bound to a *public* bead** | Write outgoing link on the **private** bead only; **skip reciprocal `direction="in"` backlink** onto the public target bead. | A public bead in `sase--beads` must never reveal that a private bead in `body--beads` links to it! |
| **Linked unbound task triggers secret scanner (`scan_hit`)** | Refuse to upload bytes (enforced by `sase-core`); degrade that single linked task to `[linked task snapshot withheld: secret scan]` in `initial_note` instead of holding the parent task (log count in diagnostics). | One stray token in an old `LINKED FROM:` done task should never brick dispatch of a clean active task, while guaranteeing zero secret leakage. |
| **Linked unbound task is deleted, missing, or ambiguous** | Render inline display / omit from `Related:` as today; never hold parent. | Matches Bob's existing tolerant `unresolved_relation_link` guarantee. |
| **Linked task has >20 unbound links or large body** | Prioritize: (1) inline links (`title` → `req` → `note`), (2) authored `LINKS:` & deps, (3) `LINKED FROM:` relations, (4) `LINKED FROM:` mentions. Cap at `max_linked_snapshots: 20` (default) and note `(+N more linked tasks omitted)` if exceeded. | Guarantees bounded runtime, bounded attachment upload count, and deterministic digest. |
| **Task A drafted before Task B** | At $t_0$: A attaches `linked-task-b.md`. At $t_1$: B is drafted as `bead:B`, sees A is bound to `bead:A`, writes outgoing link on `bead:B` AND best-effort reciprocal `direction="in"` link on `bead:A` (never triggers unread-change refusal on running agents per `unread.rs:150`). A keeps its immutable historical snapshot of B. | Self-healing temporal convergence with zero background relinker daemon. |
| **Older `bob-cli` or older `sase` on one machine** | All `bob-cli` JSON additions (`label`, `label_description`, `is_mention`, `bound_bead`) are optional/additive within `schema_version: 3`. `sase-bob` falls back gracefully (ledger-only bound beads, `related` links, existing attachment capability check). In `sase-core`, structural replay ensures an older plugin-less host still opens and replays every bead stream cleanly. | Matches `decisions:bob-cli-releases-ride-a-daily-train` rolling-upgrade safety across `athena`, `apollo`, and Mac. |
| **Bead store contention on reciprocal cross-project backlink** | Primary bead creation + its own outgoing links commit atomically in the destination store first. Reciprocal `direction="in"` writes to *other* project stores run afterward as **best-effort** machine-store mutations (`decisions:machine-link-writes-off-primary`), never rolling back or holding the primary draft on transient lock contention. | Keeps primary draft latency and reliability decoupled from sibling projects' git locks. |
| **Mirror digest & recovery adoption (`store.py`)** | Synthesized `linked-task-*.md` attachments enter `TaskProjection.manifest` alongside media attachments, so their `sha256` digests are bound into `mirror_digest` and verified by `recovered_draft_matches()` / `verify_recovered()` before claiming. | Reuses the exact crash-recovery and byte-verification machinery already proven for task images. |

---

### 5.5 Phased Implementation Blueprint

This work spans four repositories and should land in four clean, independently shippable phases (respecting `decisions:rust-core-required`, `sase-core-revision.txt` ratcheting, and `decisions:bob-cli-releases-ride-a-daily-train`):

1. **Phase 1 — `sase-core` (Relation Schema, Universal Builtins, Structural Replay)**
   - Add 7 universal relations (`duplicates`, `verifies`, `extends`, `inspired-by`, `merged-into`, `obsoletes`, `mentions`) to `crates/sase_core/src/artifact_link/relation.rs`.
   - Add `description: String` (concise one-sentence meaning) to `ArtifactRelationWire` and bump `ARTIFACT_RELATION_WIRE_SCHEMA_VERSION` (`2 → 3`), updating both `sase-core` fixtures and `sase` mirror constants in coordination.
   - Split validation into:
     - **Structural replay check** (`validate_artifact_relation_slug_structural`: non-empty kebab-case, ≤48 chars, non-reserved) used in `bead/events/wire.rs`, `bead/events/reduction.rs`, `bead/read_model/tail.rs`, and `artifact_link/events.rs` replay.
     - **Registry-aware write/label lookup** accepting `extra_relations: &[ArtifactRelationWire]` in `relation.rs`, `artifact_link/wire.rs`, and `bead/mutation/links.rs`, exposed via PyO3 in `crates/sase_core_py/src/artifact_links/` and `beads/`.
   - Keep `RESERVED_ARTIFACT_RELATION_SLUGS` (`blocks`, `depends-on`) enforced on all artifact-link writes.
   - Verify with `sase tool run check` in `sase-core`.

2. **Phase 2 — `sase` (Plugin Registry, Described UX, Cross-Project Bead Links & URLs)**
   - Ratchet `sase-core-revision.txt` past Phase 1.
   - Implement `sase_artifact_relations` entry-point discovery + `artifact_links.relations` config merge in `sase/sdd/_artifact_link_store_support.py` (modeled on `sase/task_types/registry.py`), requiring a valid one-sentence `description` (≤140 chars) and validating no collisions with builtins or reserved slugs. Pass assembled extra relations into Rust write/index bindings and `sase/artifact_relations.json`.
   - Upgrade `sase artifact link relation list|show`, ACE TUI `ArtifactLinkModal` (meaning + live direction preview), and `cli_detail_links.py` / `bead_pages/rendering_links.py` (graceful fallback for uninstalled plugin slugs).
   - Fix `HostedLinkResolver.bead_url()` (`src/sase/sdd/hosted_links.py`) to resolve foreign `bead:<id>` targets via `cross_project.route_bead_target_via_probe()` and the target project's `beads` sidecar remote (so cross-project links on GitHub bead pages resolve cleanly instead of 404ing).
   - Verify with `just check`.

3. **Phase 3 — `bob-cli` (Parsed Relation Labels & Bound-Bead Facts on `requests`)**
   - In `src/native/agents/requests/targets.rs`:
     - Replace `line_links(line)` in `Vault::relations()` with `task_relations::parse_links_line` / `parse_linked_from_line` for `links` and `linked-from` rows, enriching each `RelationTarget` with additive `label`, `label_key`, `label_inverse`, `label_description` (via the `relation_labels` journal/fixed map from `bob-cli-15m`), and `is_mention`.
     - In `Vault::target()`, resolve active agent notes for `agent_stems` (cached per vault scan, following `next` pointers) and emit additive `bound_bead: {bead, project, visibility, state, agent_stem}` when the note carries `bead:`.
   - Update `docs/reference/json-outputs.md` and `docs/agents.md`; add conformance tests covering labelled `LINKS:`, `LINKED FROM:`, `(💬 mentions)`, superseded `next` chains, and manual non-bead binds.
   - Ship on the normal daily release train (strictly additive; no `!` breaking bump needed).

4. **Phase 4 — `sase-bob` (Link Mirroring, Cross-Project Backlinks, Depth-1 Snapshots)**
   - Register `[project.entry-points."sase_artifact_relations"]` in `pyproject.toml` contributing `starts-after` (`starts-before`) and `recurred-from` (`recurred-to`) with their `bob-cli-15m` descriptions, plus optional `bob_sase.relation_map` and `bob_sase.link_mirroring` config keys in `default_config.yml` and `config.schema.json`.
   - Upgrade `models.py` (`RelationTarget`, `LinkTarget`), `mirror.py`, `draft.py`, `reactions.py`, `claim.py`, `commands.py` (`sase bob mirror`), and `sase_api.py`:
     - Unify link extraction across `title_parts`, `rows`, `agent_instructions`, and `relations[]` with deterministic deduplication and priority capping.
     - Resolve bound beads from `target.bound_bead` first, falling back to ledger; fix `reactions.py:646` to pass `ledger=self.ledger` too.
     - Render readable target titles + `(bead:<id>)` or `[snapshot: linked-task-<slug>.md]` / `(title only)` in `bob_task`, passing `leaks_links()` strictly.
     - Map bound links via the normalized relation table; write same-project `depends-on`/`blocks` via cycle-guarded `project.add_dependency()` and all other links (including cross-project!) via `project.add_link()`, plus best-effort visibility-safe reciprocal `direction="in"` backlinks on the counterpart bead store.
     - Fetch eligible unbound targets via `bob.request_for_task(target.locator)` (depth 1, non-recursive), render via `render_task_mirror(..., MirrorPolicy.bead)`, package as UTF-8 `.md` `ProjectedAttachment`s named `linked-task-<slug>.md`, upload via the existing verified `HostUploader`/`AgentUploader` (`expected_kind="text"`), and format the clean structured `initial_note`.
     - Update `sase bob mirror <locator>` to display planned bead links, deps, and linked-task snapshots with parity and privacy checks; add fixture-backed unit + e2e tests covering cross-project links, private/Gmail withholding, secret-scan degradation, cycles, and redo recovery.

---

## 6. Open Decisions for the Plan Sheet

When `.plan` drafts the implementation plan, only four clean product choices need Bryan's sign-off:

1. **Zero-row unbound tasks (title + lane only — 74% of current unbound links):**
   - *Recommended:* Show title, lane, and created date inline in `Related:` as `(title only)` without creating a separate `.md` attachment file; attach `linked-task-<slug>.md` whenever the task has any body rows, requirements, notes, checklists, code blocks, or non-trivial second-hop links.
   - *Alternative:* Always attach a `.md` snapshot file for every eligible unbound task for 100% uniformity, and annotate `(title only)` next to its chip in the initial note so agents know whether opening it adds detail.
2. **Same-project Bob `DEPENDS ON:` / `BLOCKS:` between bound beads:**
   - *Recommended:* Mirror to real, cycle-guarded `sase bead dep` edges (keeping SASE's scheduling graph truthful), falling back to `starts-after` / `related` only for cross-project deps or cycle conflicts.
   - *Alternative:* Keep Bob deps purely informational (`starts-after` / `related` artifact links) so Bob's dependency graph never blocks a SASE bead's scheduling state.
3. **Reciprocal backlinks on existing counterpart beads (including cross-project):**
   - *Recommended:* Write best-effort visibility-safe `direction="in"` backlinks to the target bead's store when drafting (so drafting Task A before Task B self-heals when B is drafted, and `sase bead read bob-cli-15m` shows `← mentioned-by · bead:sase-24k`).
   - *Alternative:* Write only on the newly drafted bead (simpler, single-store mutation; counterpart bead won't show the backlink in `sase bead read`).
4. **Builtin vs. plugin placement of the 7 new SASE relations:**
   - *Recommended:* Add `duplicates`, `verifies`, `extends`, `inspired-by`, `merged-into`, `obsoletes`, and `mentions` as SASE core builtins (genuinely useful across all SASE beads/plans/research), and ship only `starts-after` and `recurred-from` via `sase-bob`'s `sase_artifact_relations` entry point.
   - *Alternative:* Keep SASE builtins minimal (add only `duplicates` and `mentions` to core) and contribute the remaining relations via `sase-bob`'s plugin entry point.
