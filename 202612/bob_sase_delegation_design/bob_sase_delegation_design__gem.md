---
title: "Integrating Bob Obsidian Tasks with SASE: Critique, Architecture, and Design"
date: 2026-12-15
author: research.gem
status: research
---

# Integrating Bob Obsidian Tasks with SASE: Critique, Architecture, and Design

## 1. Executive Summary & Verdict

**Verdict: Build it — it is a genuinely high-leverage integration for your workflow, provided we adjust six key assumptions in the initial sketch.**

You already operate two remarkably isomorphic systems:

- **Bob (`~/bob`, `bob-cli`, `bob-plugins`)** is your GTD and personal knowledge control plane, organized into six top-level areas (`body`, `cash`, `dev`, `job`, `love`, `gtd`) and 40+ active projects under `dev` (notably `sase`, `bob`, and their sub-projects).
- **SASE (`sase`, `sase-core`)** is your agentic execution engine, whose enabled projects already mirror those exact life and dev domains (`body`, `cash`, `dev`, `job`, `love`, `nut`, `tailnet`, `yogi-interview`, `bob-cli`, `sase`).

Right now, delegating a straightforward Bob task to SASE requires manual context copying, project switching, progress polling, and evidence transcription. Worse, **Bob already solved the hardest half of this problem for another asynchronous external actor: Gmail** (`bob gmail` + `mail/` inert notes + `#awaiting_reply` holds + `[unblocked:: today]` `TICKLER` resurfacing + display-only `bob-ledger-tools` marks + `Mail Close Card`).

The central architectural recommendation of this report is simple:

> **Treat "delegated to a SASE agent" as a first-class asynchronous delegation loop in the exact aesthetic and behavioral grammar of `bob gmail`, backed by generic, human-authorized auto-launch and enforced completion-evidence primitives in `sase-core` + `sase`, connected by exactly one new bridge/plugin repository (`bobs-org/bob-sase`), with Obsidian UI living inside existing `bobs-org/bob-plugins`.**

### Summary of Justified Requirement Adjustments

| # | Original Idea | Critique (Evidence-Backed) | Recommended Adjustment |
|---|---|---|---|
| 1 | Trigger on `#sase` tag | Your real vault already uses `#sase` as a topic tag (`#task #sase Add ~/CLAUDE.md note...`). Worse, `bob vault-sync` runs every 15s, so raw tag polling risks firing an agent on a half-typed line or a Blocked/future-scheduled task. | Use dedicated **`#sase_work`** (auto-launch) and **`#sase_triage`** (triage gate) tags, guarded by a 60s settle window + unblocked-only check (`[ ]`/`[*]`/`[/]`), paired with an instant **Delegate to SASE** Obsidian modal for zero-wait interactive dispatch. |
| 2 | Reuse existing bug mirroring (`external_mirror`) | `src/sase/external_mirror/issues.py` is hardcoded to VCS `list_issues()`, one-way pull only, `task(github)` in `open` status, and per-VCS-project fan-out. We also found a **latent bug**: `_issue_planning.py:203` feeds every `external_ref` through `bug_links.normalize_external_ref()`, which would silently rewrite `bob:z-...` into `bug:<project>#z-...`! | Fix `external_mirror` to guard `external_ref` by scheme (`bug:` vs `bob:`), then build a dedicated bi-directional Bob↔SASE sync engine reusing `sase-core`'s unique `external_ref` index, hidden-clone machine write lane, and `sase_task_types` plugin API. |
| 3 | Generic bead auto-launch | SASE intentionally keeps `TaskTriage` human-only (`src/sase/autonomy/gates.py:26-29`) so agents filing `bug`/`flake` beads cannot trigger runaway self-launch loops. Adding a new bead status (`queued`) would also churn schemas and mixed fleets. | Add an additive **`launch_mode: triage \| auto`** bead field + `TaskTypeSpecWire` launch policy in `sase-core`, **enforced human-only** (refuses inside agent runs just like `sase goal new`), unified under `bead_task_triage`'s lock with strict circuit breakers. |
| 4 | Store & render evidence on the Obsidian task | Prompting alone fails (`decisions:host-owned-completion`). Dumping raw output onto the task line violates `decisions:task-block-anatomy` ("only notes wear the dot") and triggers `bob vault-sync` same-line `_conflicts/` quarantines across `athena`/`apollo`/`mac`. | Enforce a generic typed **`close_evidence`** contract at `sase bead close` + turn finalizer; project full rendered evidence (summary + imported images via `bob attachments import` + hosted links) into one conflict-free **inert Run Note** `sase/<bead_id>.md`, linked from the task by a single wire bullet. |
| 5 | Implicit task completion vs. human review | Auto-checking `[x]` in Obsidian violates both SASE's `decisions:goals-host-binds` ("only a human settles") and Bob's `bob gmail` pattern. | **Agents never check off `[x]` an Obsidian task.** While working, the task is held `[?]` (`#awaiting_sase` + dead-man's nudge `[scheduled::]`). On verified evidence, pending gate, or failure, sync lifts the hold and stamps **`[unblocked:: today]`**, resurfacing the task in `]s` as a `TICKLER` for 1-key human settlement (`Ctrl+Enter`). |
| 6 | Create one or more new repos (`bobs-org/bob-sase`?) | Proliferating 2–3 repos splits a tightly coupled wire contract and duplicates `bob plugins sync` deployment. | Create **exactly one new repo** (`bobs-org/bob-sase`, a SASE plugin + bi-directional sync bridge). Put generic core mechanics in `sase-core`+`sase`, minimal generic vault hooks in `bob-cli`, and Obsidian UI in existing `bobs-org/bob-plugins`. |

---

## 2. Ground Truth: Existing Primitives and Hidden Constraints

Inspecting `sase`, `sase-core`, `bob-cli`, `bob-plugins`, `~/.config/bob/config.yml`, and your live vault (read-only via `bob areas list`, `bob projects list`, and `bob query`) surfaced nine concrete facts that shape every design decision below.

### 2.1 SASE Infrastructure Already Ready to Leverage

1. **Deterministic Task-Bead Workers (`src/sase/bead/cli_work_task.py`, `work_prompt.py`)**:
   - `sase bead work <task-id> --yes-to-all` already validates status, preclaims `status=in_progress` and `assignee=<task-id>`, commits/publishes the bead store checkpoint (rolling back cleanly on failure), and spawns a single worker deterministically named `<task-id>` (`%id(!<bead_id>, bead=<bead_id>)`) routed by `size` (`@xsmall`–`@xlarge`, with `large`/`xlarge` adding `#plan`).
   - Because SASE agent names are unique per machine, the globally unambiguous identity is `<host>.<bead_id>` (e.g., `apollo.bob-cli-4k`), matching your existing Bob convention in `~/.config/bob/config.yml` (`agent.name_env: [SASE_AGENT_NAME, AI_AGENT]` → `🤖 apollo.research.91.grk`).
2. **Rich Plugin Surface (`docs/contribute/plugin-api.md`, `decisions:plugin-commands`)**:
   - SASE already supports `sase_task_types` (declarative `TaskTypeSpecWire` with glyph, accent color, `agent_creatable: false`, typed fields, `body_template`, and `triage`), `sase_macros`, `sase_finalizers`, `sase_commands` (top-level `sase bob ...`), `sase_config`, and structured scheduler job scripts (`sase.jobs`).
3. **Unique `external_ref` Index in Rust (`sase-core/crates/sase_core/src/bead/schema.rs`)**:
   - `issues.external_ref` already carries a partial unique SQLite index (`idx_issues_external_ref`) enforced atomically in Rust (`external_ref_owner`), accepting arbitrary non-empty strings.
   - **Latent bug discovered during inspection**: `src/sase/external_mirror/_issue_planning.py:203` passes *every* bead's `external_ref` into `src/sase/bug_links.py:normalize_external_ref()` without checking its scheme. Because `urlsplit("bob:z-261215-0a")` yields `scheme="bob", path="z-261215-0a"`, `normalize_external_ref()` silently turns it into `bug:<project>#z-261215-0a`! On the next `external_issue_mirror` pass, GitHub mirroring would treat the Bob bead as a deleted GitHub issue and append stale-link notes. Fixing that scheme filter is a mandatory Phase 1 prerequisite.
4. **First-Class Bead Attachments & Hosted Pages (`docs/reference/work-units/bead-attachments.md`, `bead-pages.md`)**:
   - Agents can already attach files, screenshots, and reports via `sase bead attach` or inline `@./shot.png` in `sase bead note` / `sase bead close -n`. Bytes live content-addressed in `<project>--attachments-private` / `<project>--attachments` with Rust-enforced audience policy (`🔒 private` by default for agents).
   - Every bead already has a deterministic generated Markdown page (`sase bead pages url <id>`) linking notes, attachments, refs, agents, and `SASE_BEAD=<id>` commits via `HostedLinkResolver` (`src/sase/sdd/hosted_links.py`).
5. **Authenticated HTTP + SSE Gateway (`crates/sase_gateway/README.md`)**:
   - `sase_gateway` already exposes `GET /api/v1/beads`, `GET /api/v1/beads/{id}`, `GET /api/v1/agents`, `POST /api/v1/agents/{name}/kill|retry`, `GET /api/v1/events` (SSE), `POST /api/v1/actions/gate/{prefix}`, `POST /api/v1/actions/question/{prefix}/answer`, and `GET /api/v1/attachments/{token}` over Tailscale Serve.
6. **SASE Goals (`decisions:goal-ledger`, `decisions:goals-host-binds`, `docs/reference/work-units/goals.md`)**:
   - Goals (`goal:<id>`) are Rust-owned, person-owned outcome records (`active → review → done | dropped`) with `GoalClaimStrengthWire` (`tested`, `committed`, `documented`, `answered`). Crucially, Goals G1 does not yet implement agent binding or execution ("Coming next" in `docs/reference/work-units/goals.md:97-101`).

### 2.2 Bob Vault Realities & Governing Decisions

7. **1:1 Area-to-Project Isomorphism — and Existing `#sase` Collision**:
   - Your Bob top-level areas (`body`, `cash`, `dev`, `job`, `love`) correspond 1:1 to enabled SASE projects (`body`, `cash`, `dev`, `job`, `love`), and `dev` nests `sase.md` (with 25+ `sase_*` sub-projects) and `bob.md` (with `bob_*` sub-projects), corresponding to SASE projects `sase` and `bob-cli`.
   - A read-only `bob query` against `~/bob` confirmed over a dozen historical `#task #sase ...` entries where `#sase` meant the *topic* "sase", not "run a SASE agent on this task".
8. **15-Second Multi-Host Git Sync & Same-Line Conflict Quarantine (`bob-cli/docs/vault-git-sync.md`)**:
   - Obsidian Sync is retired. `~/bob` syncs between `athena`, `apollo`, and your MacBook purely via `bob vault-sync -q` running **every 15 seconds**.
   - `bob vault-sync` auto-merges only disjoint edits or same-point pure insertions. **Any concurrent modification to the same line across two hosts quarantines the entire local note to `_conflicts/`** and raises a desktop conflict notification.
   - Bob protects against this via **single writer pinning** (`gcal.writer`, `gmail.writer`, `tick.writer`) and `bob_sync.lock`-protected, sync-sandwiched scoped commits.
9. **Strict Task Anatomy & Display-Only Visual Discipline (`bob-cli/docs/task-anatomy.md`, `mail-link-marks.md`, `blocked-marks.md`, `task-tag-marks.md`)**:
   - Under `decisions:task-block-anatomy`, every list child inside a `#task` block has one role from a closed set (`subtask`, `req`, `drawer`, `link`, `wire`, `log-header`, `log-entry`, `note`), placed in six writer zones, and **only real notes wear Obsidian's default dot**.
   - Bob's visual language uses monochrome `16×16` (`stroke-width="1.75"`) SVG masks, strict ≥4.5:1 light/dark contrast testing, zero-subprocess metadata-cache rendering, reveal-on-caret raw Markdown honesty, and zero `::` in tooltips (avoiding Dataview re-scans).
   - `bob-cli` deliberately carries **zero SASE coupling** (`bob-cli/docs/records.md:1444`).

---

## 3. Critical Analysis & Architectural Trade-Offs

### 3.1 Is This a Good Idea?
**Yes — when scoped to well-bounded tasks and designed as an async delegation loop rather than blind automation.**

The failure mode of "tag a todo, spawn an AI" tools is always the same three bugs:
1. **Premature triggers** fire agents on half-edited notes or blocked tasks.
2. **Fire-and-forget black holes** leave you unsure what ran, what stalled, or what changed.
3. **Unverified auto-completion** checks off tasks whose "fix" was superficial or wrong.

Because you already rely on Bob's `]s` freshness walk (`decisions:review-walk-is-tiered`), Bob's `TICKLER` resurfacing (`decisions:unblocked-tasks-resurface-as-ticklers`), and SASE's host-owned finalizers (`decisions:host-owned-completion`), you can sidestep all three failure modes cleanly by **composing the invariants both systems already enforce**.

### 3.2 Task Beads vs. SASE Goals: Which Should Back a Bob Task?
It is tempting to map an Obsidian task directly to a SASE **Goal** (`goal:<id>`), since both represent a human-owned outcome that only a human settles. However:

- **Today, Task Beads are the right execution primitive.** Goals G1 is a ledger only; deterministic binding, claim verification, triage, dependencies, `sase bead work`, attachments, and hosted pages all live on Beads today.
- **Keep the bridge Goal-ready.** Align bead evidence categories with `GoalClaimStrengthWire` (`tested`, `committed`, `documented`, `answered`) and reserve an optional `goal_id` field in the inert run note (`sase/<bead_id>.md`). When SASE's Goals G3/G4 lands, each delegated Bob task can mint/bind a Goal automatically without changing the Obsidian UX or vault format.

### 3.3 Why Separate `sase/<bead_id>.md` Run Notes Beat Writing Everything onto the Task Line
Consider two ways to store agent identity, live status, and evidence in Obsidian:

- **Rejected Alternative — Inline on the Task Note (`dev.md`)**: Updating the task line or child bullets in `dev.md` on every transition (`queued → claimed → running → gate → done`) means the SASE host repeatedly rewrites the exact Markdown files you actively edit on your MacBook. With a 15-second `bob vault-sync`, same-line edit races will inevitably trigger `_conflicts/` quarantines, and dumping multi-line evidence + screenshots directly into `dev.md` bloats your primary area/project files.
- **Recommended Pattern — Inert Per-Bead Run Note (`sase/<bead_id>.md`) + Single Wire Bullet**:
  - Exactly like `bob gmail`'s `mail/<thread>.md`, every delegated bead gets **one Bob-owned inert note** (`sase/<bead_id>.md`, `type: "[[sase_run]]"`). You never hand-edit it, so the single pinned writer can update `sase/<bead_id>.md` freely (`queued → running → waiting_gate → done | failed`) with **zero merge conflicts against `dev.md`**.
  - The task note (`dev.md`) is mutated **at most twice** across the entire run:
    1. **On delegation**: mint `^block-id` (if absent), swap `#sase_work` → `#awaiting_sase [scheduled:: <nudge>]` + `[?]`, append one wire child `- [[sase/<bead_id>|🤖 <bead_id>]]`.
    2. **On attention/settlement** (evidence ready, pending gate, or failure): lift `#awaiting_sase` + nudge `[scheduled::]`, stamp `[unblocked:: today]` (restoring `[ ]` as a `TICKLER`), and update the wire bullet's concise display alias (e.g., `🤖 apollo.bob-cli-4k · ✓ Fixed stale cache (9f3a1c2)`).
  - Obsidian's native metadata cache indexes `sase/<bead_id>.md`'s frontmatter automatically; `bob-ledger-tools` paints live agent identity, status pills, and evidence badges directly onto the task row in `dev.md` **with zero subprocesses and zero extra edits to `dev.md`**.

### 3.4 Multi-Machine Topology & Writer Pinning (`athena` / `apollo` / `mac`)
Because `~/bob` is Git-synced every 15 seconds across `athena`, `apollo`, and `mac`, **never allow two hosts to run the Bob↔SASE vault writer concurrently**.

- Pin **one designated writer host** (`bob_sase.writer: apollo` — the machine where your SASE scheduler and enabled SASE project checkouts already run), matching `gcal.writer` / `gmail.writer` / `tick.writer`.
- Every vault mutation on that host goes through **`bob` CLI under `bob_sync.lock`** using Bob's sync-sandwiched scoped commit pattern (`vault-sync` → mutate → scoped commit → `vault-sync`), so `mac` receives updates within ~15 seconds.
- For **instant interactive delegation and gate answering from Obsidian on Mac**, the `bob-sase` Obsidian plugin can optionally talk directly to `apollo`'s `sase_gateway` over Tailscale Serve (or fall back seamlessly to the 15s Git-sync path when offline!).

---

## 4. Repository Boundaries: One New Repo, Not Several

You asked whether to create one or more new repos (`bobs-org/bob-sase`?). **Create exactly one new repository — `bobs-org/bob-sase` — and resist splitting it further.**

| Repository | Status | Exact Ownership | Hard Boundary Rule |
|---|---|---|---|
| **`sase-core` + `sase`** | Existing | **100% generic SASE primitives**: scheme-guarded `external_ref` in `external_mirror`; task-bead `launch_mode` (`triage \| auto`) + `TaskTypeSpecWire` launch & `close_evidence` contracts; human-only trust enforcement; unified `bead_task_triage` + `bead_auto_launch` scheduler job; `sase bead close` evidence gate. | **Zero Bob knowledge.** Every feature works identically for CLI, cron, Telegram, GitHub, or future trackers. Follows `decisions:rust-core-required`. |
| **`bob-cli`** | Existing | **Minimal generic vault primitives**: generalize `task_anatomy.rs` `wire` recognition (configurable wire folders or `sase/` wire rule + shared `TA` vectors); generalize tagged holds alongside `#awaiting_reply` in `reconcile`/`tidy`; expose a clean lock-safe `bob task wire` / `bob task hold` write command (or reuse `bob capture` + `bob attachments import --via`). | **Zero SASE coupling** (preserving `bob-cli/docs/records.md:1444`). All vault Markdown edits stay owned by `bob` under `bob_sync.lock`. |
| **`bobs-org/bob-plugins`** | Existing | **All Obsidian UI**: display-only task marks, anatomy glyph, and waiting checkbox mark in `bob-ledger-tools` (reading `sase/*.md` frontmatter from metadata cache); interactive **`bob-sase`** plugin (Delegation modal, `⌘↵ SASE` open/inspect, Gate-answer modal, Follow-up re-dispatch, SASE Close Guard card, optional status-bar SSE counter). | Deployed via existing `bob plugins sync`. Inert when no `sase/` run notes exist. |
| **`bobs-org/bob-sase`** | **New (Single Repo)** | **The SASE plugin + bi-directional sync bridge** (Python package with `pyproject.toml`): `sase_task_types` (`task(bob)`), `sase_macros` (`#bob/work_task`), `sase_finalizers` (evidence + instant writeback hook), `sase_commands` (`sase bob sync\|delegate\|status\|doctor`), `sase_config` + scheduler job `sase_job_bob_sync` (disabled by default per `docs/contribute/plugin-api.md:231`). | Owns the Bob↔SASE mapping schema, project routing, task-block context extraction, `sase/<bead_id>.md` renderer, and attachment import bridge. |

> **Catalog naming note (`bobs-org/bob-sase` vs. `sase-org/sase-bob`)**: Per `docs/reference/integrations/plugins.md:137-138`, `sase plugin list` classifies `sase-org` repos as built-in and all other orgs as community plugins (with a third-party banner). Because `sase-org` is your public-facing SASE product org while Bob is your personal ecosystem under `bobs-org`, **`bobs-org/bob-sase` is the cleaner organizational fit**; install it via `sase plugin install gh:bobs-org/bob-sase` (or editable dev install) and omit the public `sase--plugin` topic unless you want it in the public catalog.

---

## 5. Detailed System Design

### 5.1 End-to-End Lifecycle

```mermaid
---
title: "How does a delegated Bob task move from tag to verified settlement?"
accTitle: "Delegated Bob task and SASE bead lifecycle"
accDescr: "A flowchart tracing a Bob task through settle and routing checks, SASE auto-launch or triage, active hold, gate or failure recovery, evidence verification, and human Tickler settlement."
config:
  layout: dagre
  flowchart:
    rankSpacing: 26
    nodeSpacing: 26
    wrappingWidth: 210
---
flowchart TD
  OPEN["`**Open Bob Task**<br/>#sase_work or modal`"]
  PRE{{"`**Settled, unblocked,<br/>and routed?**`"}}
  DIAG["`**Hold With Diagnostic**<br/>No bead created`"]
  WIRED["`**Bead Ready + Held**<br/>#awaiting_sase + nudge`"]
  MODE{{"`**Launch policy?**`"}}
  TRIAGE["`**TaskTriage Gate**<br/>Human approves`"]
  RUN["`**Agent Working**<br/>Updates run note only`"]
  EV{{"`**Evidence valid?**`"}}
  GATE["`**Input / Failed**<br/>Lift hold as TICKLER`"]
  READY["`**Evidence Projected**<br/>Run note + TICKLER`"]
  SETTLE["`**Human Settles**<br/>Ctrl+Enter or follow-up`"]

  OPEN --> PRE
  PRE -->|No| DIAG
  PRE -->|Yes| WIRED
  WIRED --> MODE
  MODE -->|"triage / large"| TRIAGE
  TRIAGE -->|Approve| RUN
  MODE -->|"auto + caps"| RUN
  RUN -->|"gate / fail"| GATE
  RUN -->|close| EV
  EV -->|"no proof"| RUN
  EV -->|verified| READY
  GATE -.->|"answer / retry"| RUN
  READY ==>|"Review in ]s"| SETTLE
  SETTLE -.->|"follow-up"| RUN

  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414

  class PRE,MODE,EV decision
  class READY,SETTLE outcome
  class DIAG,GATE risk
```

*Figure 1: A delegated Bob task passes settle, unblocked, and project-routing checks before creating a held bead; SASE enforces launch caps and completion evidence, and lifts the hold into Bryan's `]s` walk as a `TICKLER` so only a human checks off `[x]`.*

*(Diagram rendered and verified with `@mermaid-js/mermaid-cli@12.0.0` under the strict Highlights PDF config: 650.4 × 1156 px, 77.2% fit scale, visually inspected.)*

### 5.2 Trigger Grammar, Settle Guard, and Project Routing

#### Triggering Delegation
- **Primary raw Markdown tags**:
  - **`#sase_work`** — create `task(bob)` bead with `status=ready, launch_mode=auto` (auto-launches subject to size & safety caps).
  - **`#sase_triage`** — create `task(bob)` bead with `status=ready, launch_mode=triage` (raises a `TaskTriage` gate so you review/tweak before launch).
  - Optional inline modifiers: SASE project tag `+bob-cli` / `+sase` / `+cash` (only when overriding ancestor routing); size hint `#sase_xs`, `#sase_sm`, `#sase_md`, `#sase_lg` (default `small` for `#sase_work`, `large` for `#sase_triage` per `sase_sizes.md`!).
- **Interactive Obsidian Modal (`bob-sase` plugin)**:
  - Invoked from Command Mode or a dedicated hotkey on any open `#task` line.
  - Pre-fills the deterministically resolved SASE project, suggested size, mode (`Auto-launch` vs `Triage gate`), and an optional "Extra instructions" field.
  - Submitting mints `^block-id`, writes the wire + hold atomically, and pushes immediately via `sase_gateway` (or local `sase bob delegate`), bypassing the 60s settle window because intent is explicit.
- **Pre-flight Intake Guards (raw-tag path)**:
  1. **Open & unblocked only**: Task status must be `[ ]`, `[*]`, or `[/]`. A `[?]` Blocked task (open `[dependsOn::]`, `#prj_is_blocked`, or future `[scheduled::]`) waits silently until Bob unblocks it — giving you **free delayed and dependency-chained auto-launches**!
  2. **Settle window**: Note mtime/git-commit timestamp must be ≥60s quiet (configurable) so typing `#sase_work` before adding child bullets never fires an incomplete prompt.
  3. **Stable identity**: Mint a vault-unique `^block-id` via `bob capture-task-id` before creating the bead; store `external_ref = "bob:<block_id>"` (if a hand-authored short ID collides across notes, qualify as `bob:<note_stem>__<block_id>` or mint a fresh `z-YYMMDD-xx` ID). Because `bob task move` preserves `^block-id`, moving a task between notes never breaks its bead link.

#### Deterministic Project Routing (Ancestor Walk, Fail-Closed)
Resolve the target SASE project in strict precedence order:
1. **Explicit task override**: `+project` token on the task line (matching `sase`'s existing project-tag vocabulary) or explicit pick in the Delegation Modal.
2. **Nearest ancestor frontmatter**: Walk `note → parent → ... → top-level area` (reusing `bob areas`/`bob projects` parent walk); first note with `sase_project: <name>` wins (e.g., set `sase_project: bob-cli` once on `bob.md` and `sase_project: sase` once on `sase.md`, covering all 40+ child project notes automatically!).
3. **Config mapping table** (`~/.config/bob-sase/config.yml`): e.g. `bob: bob-cli`, `body: body`, `cash: cash`, `dev: dev`, `job: job`, `love: love`.
4. **Exact stem/alias match** against `sase project list --json` (`effective_project_name` or `aliases`).
5. **Fail closed**: If still unresolved (e.g., a task in `mac_inbox.md` or `gtd.md`), **do not guess**. Leave the task untouched, record a calm local diagnostic (surfaced as a muted `⚠ pick SASE project` badge in Obsidian and `sase bob status`), and wait until routed.

### 5.3 Generic Task-Bead Auto-Launch in `sase-core` + `sase`

To make auto-launching task beads cleanly reusable across *all* of SASE (not just Bob), extend the Rust core (`sase_core`) and Python CLI/scheduler with four small, additive pieces:

#### 1. Additive Bead & TaskType Wire Fields (`sase-core`)
- **`IssueWire` / `issues` table** (additive nullable/defaulted column, mixed-fleet safe):
  - `launch_mode: LaunchModeWire` (`"triage"` default | `"auto"`).
  - `auto_launch_attempts: u32` (default `0`; incremented atomically on auto-launch preclaim so failures never loop).
- **`TaskTypeSpecWire` (`crates/sase_core/src/task_type/spec.rs`)**:
  - Extend `TaskTypeTriageWire` with:
    - `default_launch_mode: LaunchModeWire` (default `"triage"`).
    - `allow_auto_launch: bool` (default `false` for all built-ins: `bug`, `ci`, `feature`, `flake`, `memory`).
    - `auto_launch_max_size: Option<PhaseSizeWire>` (default `Some(Medium)` — `large`/`xlarge` beads always fall back to `TaskTriage` unless explicitly overridden, preventing unbounded autonomous runs).
    - `auto_launch_autonomy: Option<String>` (e.g., `"manual"` so plan/question gates always ask the human, or `"standard"` for low-risk chore types).
    - `work_macro: Option<String>` (lets `task(bob)` select `#bob/work_task` instead of generic `#bd/work_task`).
    - `close_evidence: Option<TaskTypeCloseEvidenceWire>` (see §5.4).

#### 2. CLI Ergonomics & Human-Only Trust Boundary
```bash
# Generic SASE CLI — works for any opt-in task type or explicit human request:
sase bead create -T 'task(bob)' -t "Check DNS records" -z small \
  -w "Delegated from Obsidian task ^z-261215-0a" \
  --ready --auto-launch

# Promote an existing draft/open task bead to auto-launch:
sase bead update sase-4k -s ready --auto-launch

# Revoke auto-launch back to human triage before pickup:
sase bead update sase-4k --launch-mode triage
```

- **Hard security invariant (matching `sase goal new` and `sase bead attachment publish`)**:
  - Whenever `discover_agent_identity() is not None` (the caller is a SASE agent), passing `--auto-launch` / `--launch-mode auto` **refuses with exit 2** and directs the agent to create a `ready` bead for `TaskTriage` (or propose via `/sase_gate`).
  - Only a human terminal invocation or a trusted host-local daemon/bridge (outside `SASE_AGENT_NAME`, explicitly configured under `bead.auto_launch.trusted_actors`) may set `launch_mode=auto`.

#### 3. Unified Scheduler Loop (`bead_task_triage` + `bead_auto_launch`)
- Run auto-launch admission inside the **same lock and reconciliation pass** as `bead_task_triage` (`src/sase/scripts/_bead_task_triage_reconcile.py`) — OR on a fast `fs`-triggered 15–30s routine sharing `bead_task_triage.lock` — so a bead can **never** race into having both a `TaskTriage` gate and an auto-launch!
- **Admission predicates (all must hold)**:
  1. `bead.status == ready` and `bead.launch_mode == auto`.
  2. `bead.plus_one_count >= effective_min_plus_ones` (`0` for `task(bob)`).
  3. **Every bead dependency in `bead.dependencies` is `closed`** (strictly stricter than `TaskTriage` today!).
  4. `!bead_work_in_flight` and `bead.auto_launch_attempts < 1` (single-shot; never auto-retry a crashed run).
  5. `bead.size <= effective_auto_launch_max_size` (else downgrade to `TaskTriage` gate with note explaining why).
  6. No active SASE Hold (`decisions:hold-pull-fail-open`) blocks admission.
  7. Within global & per-project guardrails in `sase.yml`:
     - `bead.auto_launch.enabled: true` (default `false` globally — opt-in!)
     - `bead.auto_launch.max_concurrent: 3`
     - `bead.auto_launch.max_per_hour: 12`
     - `bead.auto_launch.batch_breaker_limit: 5` (if >5 auto-launchable beads appear in one tick — e.g., an accidental bulk edit — pause all of them and raise **one** human `LaunchApproval` gate!).
- **Launch execution**: Calls `launch_task_bead_work(..., yes_to_all=True)` (updating `status=in_progress, assignee=<bead_id>`, running `#<work_macro>:<bead_id>`, emitting `%auto:<profile>` if configured, and rolling back cleanly on spawn failure).

### 5.4 Mechanical Evidence Enforcement & Projection

#### Generic `close_evidence` Contract (Reusable Across All SASE Task Types)
Rather than hoping prompt prose convinces an LLM to leave good notes, extend `TaskTypeSpecWire` with an optional `close_evidence` block enforced in `sase-core` / `sase bead close` (and verified by a host finalizer):

```yaml
close_evidence:
  required: true
  min_summary_chars: 40
  accepted_proofs:
    - commit        # SASE_BEAD=<id> commit SHA (+ optional verified check receipt)
    - pr            # Attached Patch / GitHub PR URL
    - artifact      # Explicit artifact ref (research:, plan:, file:explicit:)
    - attachment    # Bead note attachment via `sase bead attach` / inline `@path`
    - bob_note      # Vault wikilink to an agent-signed Bob note
    - answer        # Explicit substantive text answer (--evidence-kind answer)
```

- **How an agent submits evidence** (ergonomic, zero ceremony):
  - For code tasks: normal `/sase_final` commit (`SASE_BEAD=<id>`, `bead_action: "close"`) + `just check` automatically satisfies `commit` proof, paired with a meaningful close `--note` (≥40 chars, rejecting placeholder `"done"` / `"fixed"`).
  - For visual / UI / script tasks: `sase bead close <id> --note "Verified layout after fix: @./after.png"` automatically attaches the screenshot via existing bead attachments (`src/sase/bead/cli_crud_lifecycle.py`) and satisfies `attachment` proof!
  - For research / life-area tasks (`body`, `cash`, `job`, `love`): `sase artifact create -p summary.md -l "..." --bead <id>` + `sase bead close <id> --note "..."` (or `--evidence-kind answer` with a structured summary note) satisfies `artifact` / `answer` proof!
- **Host-enforced gate**:
  1. `sase bead close` checks the bead's `close_evidence` spec when `resolution == done` (`canceled`/`superseded` exempt). If no qualifying proof or summary exists, `close` **refuses with a concrete error naming which proofs satisfy the contract**.
  2. The `bob-sase` turn finalizer (`sase_finalizers`) verifies at turn end that if the assigned `task(bob)` bead was closed as `done`, its evidence bundle is complete — and **immediately triggers the vault writeback** (so evidence hits `~/bob` on the very next 15s sync instead of waiting for a 5-minute poll!).

#### Projected Inert Run Note (`sase/<bead_id>.md`)
When evidence lands (and at each lifecycle milestone), `bob-sase` writes/updates `sase/<bead_id>.md` (one file per bead, outside `done/`, ignored by task dashboards via `type: "[[sase_run]]"`):

```markdown
---
type: "[[sase_run]]"
content: bob-sase-run
bead_id: bob-cli-4k
sase_project: bob-cli
task_block_id: z-261215-0a
task_link: "[[dev#^z-261215-0a]]"
status: done
resolution: done
agent: apollo.bob-cli-4k
model: codex/gpt-6.1-sol
size: small
started_at: 2026-12-15T09:12:04-05:00
completed_at: 2026-12-15T09:18:41-05:00
evidence_kind: committed
evidence_headline: "Fixed stale cache invalidation (9f3a1c2 · just check ✓)"
bead_url: https://github.com/bobs-org/bob-cli--beads/blob/master/pages/bob-cli-4k/README.md
agent_url: https://github.com/bobs-org/bob-cli--agents/blob/master/pages/apollo.bob-cli-4k.md
commit_urls:
  - https://github.com/bobs-org/bob-cli/commit/9f3a1c2
goal_id: null
---

# bob-cli-4k · Fix stale cache invalidation in capture parser

> [!sase-evidence] Verified · `apollo.bob-cli-4k` · 6m 37s
> Fixed the stale-index key in `capture_parse` so renamed area notes invalidate
> the in-memory route cache immediately. Added regression test `test_area_rename_cache`.

## Proof
- **Commit:** [`9f3a1c2`](https://github.com/bobs-org/bob-cli/commit/9f3a1c2) · `just check` passed (`+42 / -7`, 2 files)
- **Bead page:** [bob-cli-4k](https://github.com/bobs-org/bob-cli--beads/blob/master/pages/bob-cli-4k/README.md)
- **Agent transcript:** [apollo.bob-cli-4k](https://github.com/bobs-org/bob-cli--agents/blob/master/pages/apollo.bob-cli-4k.md)

## Attachments
- ![[img/20261215_bob-cli-4k_after.png|400]]

## Task
- Source: [[dev#^z-261215-0a]]
```

- All bead image/PDF attachments (up to Bob's size policy, honoring `attachments.md`'s 50 MiB warning / 95 MiB refusal) are copied into `~/bob/img/` or `~/bob/file/` via **`bob attachments import --via sase`**, so they render offline in Obsidian, zoom with Bob's `Z` image viewer, and carry SHA-256 origin provenance in `.bob/attachments/<host>.jsonl`!
- All untrusted/agent text is sanitized through the same inert Markdown escaping `bob gmail` uses (neutralizing stray `#task`, Dataview `[k:: v]`, and Templater syntax so an agent's evidence note can never accidentally spawn fake Bob tasks!).

### 5.5 Beautiful Obsidian UX (Matching Bob's Craft Contract)

Every visual choice below extends `bob-ledger-tools` (`task-anatomy.md`, `blocked-marks.md`, `mail-link-marks.md`, `task-tag-marks.md`) with zero jarring visual dialects:

#### Raw Markdown vs. Rendered Live Preview

```text
1. Queued / Running (held while SASE owns the turn):
   stored:   - [?] #task #awaiting_sase Fix stale cache invalidation [scheduled:: 2026-12-16] ^z-261215-0a
               - [[sase/bob-cli-4k|🤖 bob-cli-4k]]
   rendered: [⚙] ⌗ Fix stale cache invalidation  ● apollo.bob-cli-4k · 4m         ⌘↵ SASE
               ⚡ bob-cli-4k · running on apollo (codex · small)

2. Agent hit a SASE Gate (needs human decision — hold lifted!):
   stored:   - [ ] #task Fix stale cache invalidation [unblocked:: 2026-12-15] ^z-261215-0a
               - [[sase/bob-cli-4k|🤖 apollo.bob-cli-4k · ? question waiting]]
   rendered: [ ] ⌗ Fix stale cache invalidation  ◈ input needed · apollo.bob-cli-4k  TICKLER
               ⚡ apollo.bob-cli-4k · ? "Keep legacy cache key?" · ⌘↵ answer

3. Evidence Verified & Projected (ready for 1-key human settlement in ]s):
   stored:   - [ ] #task Fix stale cache invalidation [unblocked:: 2026-12-15] ^z-261215-0a
               - [[sase/bob-cli-4k|🤖 apollo.bob-cli-4k · ✓ Fixed stale cache (9f3a1c2)]]
   rendered: [ ] ⌗ Fix stale cache invalidation  ✓ apollo.bob-cli-4k · 9f3a1c2       TICKLER
               ⚡ apollo.bob-cli-4k · ✓ Fixed stale cache (9f3a1c2)                  ⌘↵ SASE

4. Stalled past dead-man's nudge date (sync died or agent hung):
   stored:   - [ ] #task #awaiting_sase Fix stale cache invalidation [scheduled:: 2026-12-16] ^z-261215-0a
   rendered: [ ] ⌗ Fix stale cache invalidation  ⚙ no update since Tue, Dec 16       TICKLER
```

#### Visual & Interaction Contract Details
- **Zero-dot anatomy guarantee (`task-anatomy.md`)**: Direct child `- [[sase/…|…]]` bullets register as a `wire`/`sase-wire` role with a `16×16` monochrome stroke glyph (`stroke-width="1.75"`, round caps/joins, `link-authored` ink tier), suppressing the raw `🤖 ` emoji at rest (revealed on caret line and in source mode, identical to `✉️ ` on Gmail wires).
- **Waiting checkbox mark (`blocked-marks.md`)**: `#awaiting_sase` + future `[scheduled::]` joins the hollow `waiting` family alongside `[✈]` (`awaiting`), using the exact same P1 red-ramp ink (`≥4.5:1` verified in light and dark themes) and 5.5% row tint. Precedence: `dep > prj > awaiting_reply / awaiting_sase > date`.
- **Metadata-cache-only rendering**: `bob-ledger-tools` reads `sase/<bead_id>.md` frontmatter from `app.metadataCache` — **never spawning a process or hitting the network during render**.
- **Hover & Page Preview**: Hovering the inline agent badge shows a clean plain-text tooltip (never containing `::`):
  `apollo.bob-cli-4k · done 12m ago · commit 9f3a1c2 · just check passed · Cmd+Enter inspect`
  Hovering the wire link triggers Obsidian's native Page Preview, showing the entire Evidence Report and embedded screenshots right over `dev.md`.
- **`⌘↵ SASE` keymap**: On any SASE-wired task row, `⌘↵` (macOS) / `M-↵` (Linux) opens:
  - the **Gate Answer Modal** if `status: waiting_gate` (calling `sase_gateway` `POST /api/v1/actions/gate/{prefix}` or `/question/{prefix}/answer`),
  - the **Run Note / Evidence Sheet** (with buttons for **Open Bead on GitHub**, **Open Agent Transcript**, **Send Follow-Up**, **Retry**) if `done` or `failed`,
  - or live **Agent Peek / Kill** controls if `running`.
- **SASE Close Guard Card (mirroring `docs/mail-close-card.md`)**: If you try to mark `[x]` or `[-]` on a task whose `sase/<bead_id>.md` has `status: running | queued | waiting_gate`, a calm confirmation card intercepts accidental muscle memory (`y` confirms, any other key keeps open) and offers **Keep open**, **Close & leave agent running**, or **Close & cancel bead / kill agent**.

---

## 6. Ambitious Scope Triage: Build vs. Exclude

### 6.1 High-Value Capabilities Worth Building

1. **Full Task-Block Context Extraction**: Don't send just the one-line task title to the bead! Serialize the entire Bob task block into `task(bob)`'s description: requirements (`req`), drawers (`- **Notes**`, `- **API Design**`), linked `mail/` thread summaries, linked `ref/` notes, `LINKS` relations, and the parent project's `^prj` summary. Pair with `#bob/work_task` instructing the agent to use `/bob_query` / `/bob_ref` when following wikilinks.
2. **Bob Dependencies & Schedules → Automatic Chained & Delayed Agent Execution**:
   - Future `[scheduled::]` or open Bob `[dependsOn::]` keeps the task `[?]` so the bridge naturally waits until Bob unblocks it.
   - If Task B depends on Task A in Bob (`DEPENDS ON`) and *both* are delegated to SASE, mirror the edge via `sase bead dep add <bead-B> <bead-A>` so SASE's own scheduler enforces ordering!
3. **In-Obsidian Gate Answering & Follow-Up Re-Dispatch**:
   - Leveraging `sase_gateway`'s existing gate/question HTTP routes lets you answer a blocked agent's question or approve its `#plan` without leaving Obsidian, immediately re-arming `#awaiting_sase`.
   - From a `done` or `failed` task, a one-key **Follow-Up** command reopens/notes the bead (`sase bead open` + `sase bead note` + `sase bead work`), appends a new turn section to `sase/<bead_id>.md`, and re-arms `#awaiting_sase`.
4. **Dual-Mode Evidence for Life-Area Tasks (`body`, `cash`, `job`, `love`)**:
   - Many Bob tasks aren't code commits. Allow `#bob/work_task` agents on life-area projects to file an **agent-signed Bob record note** (`🤖 apollo.<bead_id>`, already built into `bob records new`!) or a Markdown research artifact, automatically linked as verified evidence inside `sase/<bead_id>.md`.
5. **Quiet Obsidian Status-Bar & Run Ledger**:
   - Optional SSE subscription to `sase_gateway` (`GET /api/v1/events`) displays a whisper-quiet status bar item (`🤖 2 running · 1 review`) with instant cache refresh on state transitions, while `type: "[[sase_run]]"` notes power a native Dataview/Bases dashboard of all delegated work across projects.
6. **Clean Two-Way Cancellation**:
   - Confirming Cancel (`[-]`) in Obsidian cancels the bead (`sase bead close -R canceled`) and optionally kills the agent. Canceling the bead from SASE TUI/Telegram/mobile lifts `#awaiting_sase` and surfaces the Bob task as a `TICKLER` (`⊘ bead canceled`) so you decide whether to cancel or do it manually.

### 6.2 Explicit Anti-Scope (What NOT to Build)

1. **No automatic `[x]` completion of Obsidian tasks.** Only humans settle tasks (`decisions:goals-host-binds` + Bob GTD).
2. **No two-way sync of task titles, priorities, lanes, or freshness after bead creation.** Bob owns GTD prioritization/freshness; SASE owns execution/beads. Two-way text sync creates ping-pong edits and `_conflicts/` storms.
3. **No unattended auto-launch of `large`/`xlarge` tasks beyond `#plan`.** Keep `auto_launch_max_size: medium` by default (or route `large` into `#plan`, which mechanically halts at human `PlanApproval`). Never attach `%auto:epic` to tag-triggered tasks.
4. **No direct Markdown edits by `sase` core or LLM workers.** Every vault write goes through `bob` CLI under `bob_sync.lock` on the single pinned writer host.
5. **No streaming token logs or full chat transcripts stored in `~/bob`.** Keep `~/bob`'s Git repo lean; `sase/<bead_id>.md` stores structured frontmatter + concise verified evidence + hosted link to SASE's agents-sidecar transcript.
6. **No infinite auto-retry on agent failure.** Max 1 automatic launch per delegation; failures lift the hold and surface as `TICKLER` for human inspection.
7. **No multi-host vault writers.** Always pin one writer host (`bob_sase.writer`).
8. **No separate Obsidian-plugin repo or core-library repo.** Keep repo count to **one** new repo (`bobs-org/bob-sase`).

---

## 7. Recommended Solution & Phased Implementation Roadmap

### Phase 1 — Generic SASE Core Primitives (`sase-core` + `sase`)
*Delivers immediate standalone value to SASE even before Bob connects.*
1. **Fix `external_mirror` scheme guard**: Restrict `src/sase/external_mirror/_issue_planning.py:203` to `bug:` / legacy GitHub refs so foreign `external_ref` schemes (`bob:...`) never collide.
2. **Add generic bead auto-launch**: Add `launch_mode` (`triage | auto`) and `auto_launch_attempts` to `sase-core`'s bead schema/wire, extend `TaskTypeTriageWire` (`default_launch_mode`, `allow_auto_launch`, `auto_launch_max_size`, `auto_launch_autonomy`, `work_macro`), enforce the human-only trust boundary on `--auto-launch`, and unify `bead_auto_launch` with `bead_task_triage` under one lock with concurrency/rate/batch circuit breakers and dependency-unblocked filtering.
3. **Add generic `close_evidence` enforcement**: Extend `TaskTypeSpecWire` with `close_evidence`, validate qualifying proofs (`commit`, `pr`, `artifact`, `attachment`, `bob_note`, `answer`) in `sase bead close` and host completion, and refuse un-evidenced `done` closes with actionable errors.

### Phase 2 — Minimal Bob Hooks & Single Bridge Repo (`bob-cli` + `bobs-org/bob-sase`)
*Establishes the reliable, conflict-free end-to-end loop.*
1. **In `bob-cli`**: Extend `task_anatomy.rs` + `vectors.json` for `sase/` wire bullets (preserving the dot guarantee); generalize tagged holds (`#awaiting_sase` alongside `#awaiting_reply`) in `reconcile`/`tidy`; expose a lock-safe `bob task wire` / hold helper (and `via: "sase"` in `bob attachments import`).
2. **Create `bobs-org/bob-sase`**:
   - Register `sase_task_types` (`task(bob)`), `sase_macros` (`#bob/work_task`), `sase_commands` (`sase bob sync|delegate|status|doctor`), `sase_finalizers` (evidence + immediate writeback), and disabled-by-default `sase_job_bob_sync` (pinned to one writer host, e.g. `apollo`).
   - Implement ancestor-walk project routing (with fail-closed diagnostics), full task-block context extraction, `external_ref = "bob:<block_id>"` idempotency, `sase/<bead_id>.md` inert run-note projection, bead attachment import, and hold-lift `[unblocked:: today]` `TICKLER` resurfacing.

### Phase 3 — Beautiful Display Layer (`bobs-org/bob-plugins`)
*Makes agent ownership and verified evidence effortless to read in Obsidian.*
1. **In `bob-ledger-tools`**: Add `sase-link-marks` (mirroring `mail-link-marks.md`), reading `sase/<bead_id>.md` frontmatter from Obsidian's metadata cache to paint:
   - hollow waiting checkbox mark on `[?] #awaiting_sase`,
   - monochrome `16×16` wire glyph on `- [[sase/…]]` (hiding leading `🤖 ` at rest),
   - quiet inline status/agent/evidence capsules (`● apollo.bob-cli-4k · 4m`, `◈ input needed`, `✓ apollo.bob-cli-4k · 9f3a1c2`, `✕ failed`),
   - overdue nudge pill (`⚙ no update since …`) and cursor-line `⌘↵ SASE` hint, all with `≥4.5:1` contrast tests and session toggles.
2. **In `bob-plugins/plugins/bob-sase`**: Ship the **SASE Close Guard Card** (preventing accidental closes on running tasks) and `⌘↵` open/inspect action.

### Phase 4 — Interactive Power Loop (`bobs-org/bob-plugins` + `bob-sase` + `sase_gateway`)
*Turns Obsidian into a zero-friction SASE command deck.*
1. **Interactive Delegation Modal** (Command Mode / hotkey) with instant `sase_gateway` dispatch (skipping the 60s raw-tag settle delay).
2. **In-Obsidian Gate Answering** (`Question` / `PlanApproval` modals backed by `sase_gateway`'s existing `/api/v1/actions/gate/{prefix}` and `/question/{prefix}/answer` endpoints).
3. **One-Key Follow-Up / Retry** from completed or failed runs, **Bob-to-SASE dependency mirroring** for chained delegated tasks, and an optional **status-bar SSE counter** (`GET /api/v1/events`).

---

## 8. Governing Decisions Cited

- **SASE**: `decisions:rust-core-required`, `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`, `decisions:goal-ledger`, `decisions:goals-host-binds`, `decisions:plugin-commands`, `decisions:hold-pull-fail-open`, `decisions:machine-link-writes-off-primary`.
- **Bob**: `decisions:task-block-anatomy`, `decisions:gmail-reply-wait-is-a-tagged-hold`, `decisions:unblocked-tasks-resurface-as-ticklers`, `decisions:review-walk-is-tiered`, `decisions:mac-capture-is-a-thin-client`, `decisions:areas-hang-from-the-vault-root`, `decisions:task-lanes-are-sticky`.
