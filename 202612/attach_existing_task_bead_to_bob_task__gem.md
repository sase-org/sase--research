# Attaching Existing SASE Task Beads to Bob Tasks: Architecture & Design Research

> **Task brief (`sase-25r`, `sase_bob.md#^attach-existing-bead`):** Add built-in support for creating Obsidian tasks that delegate to an existing SASE task bead (such as one filed by a SASE agent) and prepare for *“Agents launched via routines should require a ‘standing bug’!”* (`sase_bob.md#^standing-bug`). Critique Bryan's sketch (*create a `bob` task bead nested under the other task bead that auto-closes the other task bead when closed*), call out any justified requirement adjustments, and recommend an intuitive, reliable, and beautiful solution.

## Executive Summary

**Build it — using a nested child `bob` task bead (`parent_id = <existing-task-bead-id>`), declared via a `%bead:<id>` directive inside the task's existing Zone 4 `sase` block, with explicit per-delegation parent-close policy rather than unconditional auto-close.**

Bryan's structural instinct — nesting a child `bob` task bead (`sase-25x.1`) under the existing SASE task bead (`sase-25x`) — survives rigorous scrutiny across all five codebases (`sase-core`, `sase`, `sase-bob`, `bob-cli`, and `bob-plugins`). Both credible alternatives (mutating the existing bead in place, or creating an unparented peer `bob` bead linked only via artifact links) break core invariants of `task_type` immutability, redo generations, cancel propagation, or 1-to-many standing bugs.

However, deep code inspection uncovered **six critical gaps and requirement adjustments** in Bryan's initial sketch that must be reshaped before implementation:

1. **Unconditional auto-close directly breaks standing bugs, research-only runs, and `partial`/`declined` returns.** Closing Monday's daily `just toobig` occurrence (`sase-sb1.1`) must *never* close the standing bug (`sase-sb1`), nor should a `partial` return (which `sase-core` currently permits on a `done` bead close!) close an unfinished bug. Parent rollup must be an explicit, immutable child opt-in (`close_parent_on_done`) paired with a parent-level refusal hook for standing bugs and a strict `return_record.outcome == done` check in `sase-core`.
2. **Task nesting must be bounded to depth 1 (`Task → Task`, never `Task → Task → Task`, never `bob → bob`).** `sase-core`'s `IssueWire::validate` currently rejects all `Task` `parent_id` values (`wire.rs:1605`). Allowing only a single delegation hop under a top-level non-`bob` `Task` gives a clean 4-level maximum tree (`Parent Task → Child Bob Task → Child Epic Plan → Phase`) and requires generalizing `close_one_and_delegated_parent` to roll up two levels atomically.
3. **Store the attachment as `%bead:<id>` inside the task's Zone 4 `sase` block — not as a new `bob-cli` anatomy row or inline field.** This keeps `bob-cli` 100% SASE-ignorant (`sase-bob/README.md`), avoids breaking `bob agents requests` schema or `bob capture` grammar, inherits `move`/`archive`/`merge`/`tidy`/`intent_digest` guarantees for free, and unlocks live open-bead autocomplete via `sase-macro-lsp` in Obsidian and Bob Mac Capture.
4. **Server-originated task creation must use `bob-cli`'s Note Queue (`insert_task`), not direct `bob capture`.** On Bryan's dispatch servers (`athena`, `apollo`, configured in `notes.servers`), direct note writes cause vault Git sync conflicts (`decisions:servers-queue-note-writes`). Standing-bug routines and server-side *Send to Bob* actions need a clean, SASE-ignorant queued insertion operation in `bob-cli`, modeled directly on `insert_reading` (`src/native/note_queue/operation.rs:34`).
5. **Prevent split-brain between SASE `TaskTriage` and Bob, and make Cancel asymmetric.** While a `ready` parent task bead has an open delegated child (`sase-25x.1`), `TaskTriage` must suppress its triage gate (and `sase bead work sase-25x` must point to `sase-25x.1`) without mutating `sase-25x` to a fake `in_progress` status. Canceling in Bob closes only `sase-25x.1` (leaving `sase-25x` intact); canceling `sase-25x` in SASE stops the entire subtree via `decisions:canceled-bead-stops-agents`. Redo (`sase-25x.2`) atomically reopens an auto-closed `done` parent while refusing to resurrect a human-canceled parent.
6. **Surface the parent bead explicitly to workers (including swarms), humans (CLI/TUI/pages), and Obsidian cards.** Today, `IssueDetail` in `sase` drops child `IssueType.TASK` beads (`cli_detail_resolution.py:79-88`) and `_build_swarm_task_brief` never quotes parent beads. Workers must be explicitly instructed to run `sase bead read <parent-id>`, CLI/JSON/pages/TUI must render `CHILD TASKS`, and Obsidian's SASE Card and Agent Card should display crisp bead lineage pills.

---

## Critique of Bryan's Sketch & Explicit Requirement Adjustments

### Is this a good idea?

**Yes — unequivocally.** Today the Bob ↔ SASE integration only flows one way: Bob tasks mint fresh top-level `bob` beads (`sase-bob`), while agent-discovered defects (`bug`, `ci`, `flake`, `feature`, `memory`) live in SASE's `TaskTriage` queue with no Obsidian presence, no Today ledger link, no Agent Card review loop, no Redo-with-feedback, and no place for Bryan to attach requirements, notes, or `starts after` relations.

More importantly, `sase_bob#^standing-bug` aims to **obsolete launching agents directly via SASE routines** by having scheduled checks (such as `just toobig`, daily/weekly summaries, and commit-threshold doc audits) create Obsidian tasks backed by a persistent standing-bug bead. Without first-class attachment of Bob tasks to existing SASE task beads, standing bugs would either have to launch raw unreviewed agents or lose their shared lineage across daily/weekly runs.

### Six Justified Requirement Adjustments

| # | Requirement in Brief | Critiqued Tension / Codebase Reality | Justified Adjustment |
| --- | --- | --- | --- |
| **R1** | *"auto-closes the other task bead when closed"* | Directly conflicts with standing bugs (`sase_bob#^standing-bug`), research-only `#research_swarm` tasks, and `partial`/`declined` returns (in `sase-core/src/bead/mutation/close_gate.rs:28-38`, a `partial` return still closes the `bob` bead with `resolution: done`!). | Replace unconditional auto-close with an explicit per-child immutable flag (`close_parent_on_done`), defaulting to `true` for direct/plan/planning-swarm on ordinary task beads and `false` for research-only runs or standing-bug parents; require `resolution == done` **and** `return_record.outcome == done` **and** all sibling children closed. |
| **R2** | *"nested under that bead, right?"* | `sase-core`'s `IssueWire::validate` (`wire.rs:1605`) forbids `Task` beads from carrying `parent_id`, and unbounded `Task → Task → Task` chains would turn tasks into a shadow epic engine. | Allow `parent_id` on `Task` beads **strictly at depth 1** under a top-level `Task` (`parent.issue_type == Task && parent.parent_id.is_none()`). `sase-bob` further refuses attaching to another `bob` bead. Child epics under the child `bob` bead still work (`Parent Task → Child Bob Task → Child Epic → Phase`). |
| **R3** | *(Unstated)* Where attachment lives on the Bob task | Putting `[bead:: ...]` or a new managed row in `bob-cli` would violate *"bob knows nothing about SASE"* (`sase-bob/README.md`), bump `bob capture` grammar + `bob-mac-capture` + every plugin twin, and forfeit `sase-macro-lsp` autocomplete (`decisions:task-owned-sase-blocks`). | Encode the delegation inside the task's existing Zone 4 `sase` block as `%bead:<id>` (short alias `%b:<id>`, optional `close=false|true`). Keep `bob-cli` completely SASE-ignorant; add only optional opaque `parent_bead` / `parent_close` sparse keys on Agent Notes for Obsidian display. |
| **R4** | *"builtin support for creating Obsidian tasks that delegate..."* | Running `bob capture` directly from `athena` or `apollo` writes directly to project notes, causing Git merge conflicts with the Mac (`bob-cli/docs/vault-git-sync.md:332-336`, `decisions:servers-queue-note-writes`). | Build `sase bob task create` (and `sase bob task attach`) backed by a SASE-ignorant `bob` write path that queues `insert_task` through `.bob/note-queue/<host>.jsonl` on `notes.servers` hosts (just like `insert_reading`) and writes directly on workstations, with `--dedupe-open` for standing-bug routines. |
| **R5** | *(Unstated)* Triage, Redo, and Cancel semantics | Leaving `sase-25x` in `ready` without suppression triggers duplicate `TaskTriage` gates; flipping `sase-25x` to `in_progress` triggers false stranded-bead alerts (`read.rs:603`); closing `sase-25x` on gen-1 breaks gen-2 Redo; canceling in Bob would destroy a bug or standing bug if cancel propagated upward. | Suppress `TaskTriage` dynamically while any open child exists (mirroring `work.rs:111-120` for phases with open child epics); keep `sase-25x` in its original status; make Redo atomically reopen a `done`-rolled-up parent while refusing human-canceled parents; keep Bob cancel strictly scoped to the child `bob` bead. |
| **R6** | *(Unstated)* Cross-project routing & privacy | A task in `dev.md` or under `private_sources` referencing `%bead:sase-25x` (a 🌐 public store) could leak private vault text or conflict with a `+other` override. | Let `%bead:<id>` resolve its owning enabled SASE project via SASE's bead-prefix router (refusing conflicts with `+project`), and enforce the exact `qualify_exposure` privacy gates (`private_source`, `gmail_private_required`, `allow_public`, `store_unknown`) against the bead's project stores before any write. |

---

## Architectural Comparison: Three Models Evaluated

Before committing to nested child beads, we evaluated all three viable data models against actual invariants verified in the repositories.

| Dimension | Model A: Direct Reuse (mutate existing `bug` bead in place) | Model B: Peer `bob` Bead + Artifact Link (`implements`) | Model C (Recommended): Nested Child `bob` Bead (`parent_id = <existing-task>`) |
| --- | --- | --- | --- |
| **`task_type` immutability** (`_project_mutations_crud.py:18`) | **Broken.** Existing `bug`/`ci`/`flake` beads cannot become `bob` beads; `has_sase_block` (`work_sase_block.py:67`) and `sase-bob` require `task_type == "bob"`. | Preserved. | Preserved (`sase-25x` stays `bug`; `sase-25x.1` is `bob`). |
| **`external_ref` uniqueness** (`wire.rs:1738`) | **Broken.** Collides with GitHub mirror `external_ref` and breaks redo generations. | Preserved. | Preserved (`bob:req:<digest12>` lives on `sase-25x.1`, `sase-25x.2`, ...). |
| **Standing bugs (1-to-many runs)** | **Impossible.** One bead cannot hold dozens of Bob task mirrors, returns, and Agent Notes over time. | Works, but flat — no tree ownership or `.N` numbering. | **Native.** `sase-sb1.1`, `sase-sb1.2`, ..., `sase-sb1.47` form one clean history under `sase-sb1`. |
| **Hierarchical legibility** | N/A | Opaque (`🤖 sase-26a` gives no hint it is working `sase-25x`). | **Immediate.** `🤖 sase-25x.1` tells you the target bead in Obsidian, TUI, CLI, commits, and bead pages. |
| **Cancel stops agents** (`bead_stop/scope.py:103,216`) | Canceling Bob task destroys the underlying bug! | Canceling `sase-25x` in SASE does **not** stop agents on `sase-26a` (links aren't parent trees). | **Exact fit.** Canceling `sase-25x` stops `sase-25x.1` + `sase-25x.1.1`; canceling Bob task stops only `sase-25x.1`. |
| **Atomic parent rollup & non-cascading close** (`close_remove.rs:321,689`) | N/A | Cannot run atomically in `sase-core`'s close transaction; conflates lateral `linked_tasks` links with delegation. | **Atomic in `sase-core`.** Closing `sase-25x` manually while `sase-25x.1` is open is guarded; closing `sase-25x.1` rolls up atomically. |
| **Duplicate `TaskTriage` suppression** | Automatic only because no second bead exists. | Requires scanning artifact links on every triage pass. | **O(children) in same store read** (`parent_id == sase-25x`), matching `work.rs:111-120`. |
| **Core surgery required** | Massive rewrite of `task_type` and `sase-bob`. | Minimal in `sase-core`, high ad-hoc logic in `sase-bob`. | **Moderate, clean, generic** in `sase-core` (relax `wire.rs:1605`, add `close_parent_on_done`, recursive rollup, `rm` cascade, `doctor` check, `ready` suppression). |

**Verdict:** Model C is the clear winner. Model A is structurally infeasible; Model B duplicates half of `parent_id` semantics poorly in Python while violating `decisions:rust-core-required` and losing hierarchical IDs and cancel propagation.

### Why Timing of Parent Close Matters: Agent Close vs. Obsidian Accept

A subtle design question is **when** a one-shot parent bead (`sase-25x`) should close:

- **Timing A (Recommended) — Atomic `sase-core` rollup when `sase-25x.1` closes `done` (with `return_record.outcome == done`), plus atomic reopen on Obsidian Redo:**
  - Matches how `sase bead work <bug-id>` works today (the agent closes the bug when the fix lands) and how `close_on_delegated_child` already rolls up child epics onto `bob` beads (`close_remove.rs:689`).
  - Lives atomically in `sase-core` (`decisions:rust-core-required`), with zero split-brain between SASE and Bob.
  - Works even when Bryan completes the Obsidian task directly (`Ctrl+Enter` or `bob capture '!note:id'`) rather than clicking *Accept* on the Agent Card (`bob agents accept`). Under `sase-bob/src/bob_sase/reactions.py`, checking `[x]` directly never sets `note.state == "accepted"`.
  - Unblocks downstream SASE `sase bead dep` dependents immediately when code lands, while Redo cleanly reopens `sase-25x` if Bryan rejects the fix.
- **Timing B (Rejected) — Leave `sase-25x` open until `bob agents accept`:**
  - Would leave `sase-25x` permanently open whenever Bryan closes a task via `Ctrl+Enter` / `!note:id`, puts core bead lifecycle logic into `sase-bob`'s polling loop, and blocks dependent SASE beads until a Mac sync + server tick completes.

---

## Ground-Truth Audit Across the Five Codebases

Every recommendation below is grounded in direct inspection of the five repositories and both decision webs (SASE's 36 decisions and Bob's 174 decisions).

### 1. `sase-core` (Rust Core Backend)

- **Hard constraint to relax (`crates/sase_core/src/bead/wire.rs:1605-1608`):** `IssueWire::validate()` currently returns `"Task issues cannot have a parent_id"`. Relaxing this to allow `parent_id: Some(_)` on `IssueTypeWire::Task` must be paired with validation in `create.rs:110-118` requiring `parent.issue_type == IssueTypeWire::Task && parent.parent_id.is_none()`.
- **Existing multi-level infrastructure that already works out of the box:**
  - `read_model/alloc.rs:139,396-397` and `mutation/view.rs:1170` already allocate arbitrary dot depths (`sase-25x` → `sase-25x.1` → `sase-25x.1.1` → `sase-25x.1.1.1`).
  - `events/merge.rs:353,413` (`next_sibling_issue_id` and `remapped_event`) already relocates concurrent sibling child collisions (`sase-25x.1` → `sase-25x.2`) and remaps descendants (`sase-25x.1.1` → `sase-25x.2.1`).
  - `read.rs:1343` (`issue_ancestors_in_issues`) and `read_model/queries.rs:276` already walk multi-level `parent_id` chains with cycle detection, and `show_issue_detail_in_issues` (`read.rs:1169-1174`) already returns *all* direct children regardless of `issue_type`.
  - `mutation/close_remove.rs:321-337` (`unresolved_descendants`) already blocks closing a parent task while any child task is unclosed, and `reopen_closed_ancestors_via_view` (`close_remove.rs:815-846`) already walks `parent_id` upward.
- **Concrete bugs/gaps found in `sase-core` that must be updated:**
  1. **Delegated parent close (`close_remove.rs:675-728`):** Currently checks `if issue.issue_type != IssueTypeWire::Plan { return Ok(true); }`, checks only `parent.close_on_delegated_child`, ignores `return_record.outcome`, and steps up only **one** level. Must: (a) add `close_parent_on_done: bool` (default `false`) on `IssueWire` and `BeadCreateRequestWire`, plus an optional parent-side `allow_delegated_parent_close: bool` guard (default `true`; future standing bugs set `false`, failing closed at create and close); (b) verify `return_record.outcome == Done` whenever a child carries a return or `close_requires_return`; (c) loop upward so closing a child epic `sase-25x.1.1` rolls up to `sase-25x.1` and then to `sase-25x` in one atomic commit (halting if `sase-25x.1` is withheld for a missing return or answer!).
  2. **Redo parent reopen (`create.rs:110-118`):** `run_create` currently allows creating a child under a closed parent without reopening it (violating the invariant that closed parents have no open children). Add explicit `reopen_closed_parent: bool` (default `false`): reject creating a child under a closed parent when `false`; when `true` (used by `sase-bob` Redo), atomically reopen a `closed (done)` parent with `IssueOpened` (preserving `close_history`), and still refuse if the parent was closed `canceled` or `superseded`!
  3. **`rm` descendant cascade (`close_remove.rs:899`):** `run_remove` currently cascades descendants *only* when `issue.issue_type == IssueTypeWire::Plan`. Must cascade for any issue with descendants so removing a parent task never orphans child tasks or child epics.
  4. **`doctor` orphan check (`read.rs:1122-1138`):** `orphan_phase_ids` and `orphan_nested_plan_ids` exist; add `orphan_nested_task_ids` (`orphan_child_ids(issues, IssueTypeWire::Task)`).
  5. **`ready_issues_in_issues` (`read.rs:1480-1495`):** Filter out `Ready` tasks that currently have any non-closed child (`parent_id == Some(issue.id)` and `status != Closed`), matching `work.rs:111-120`. (Also update `read_model/queries.rs` cached ready query to stay in lockstep!)
  6. **SASE-block scanner & analyzer (`editor/sase_block/{scan,analyze,wire}.rs`, `editor/directive/metadata.rs`):** Neither `%bead` nor `%b` is taken as a top-level directive (`metadata.rs:387-783`). Add `%bead` (alias `%b`) with colon form `%bead:sase-25x` and parenthesized form `%bead(sase-25x, close=false|true)`, parsed into structured `bead_delegation: Option<SaseBlockBeadDelegationWire>` on `SaseBlockAnalysisWire`, with diagnostics for duplicate `%bead`, nested `%bead`, missing/shorthand bead ID, or unknown keyword arguments.

### 2. `sase` (Python Host, CLI, TUI, Bead Pages)

- **Detail resolution & rendering gap (`cli_detail_resolution.py:79-88`, `cli_detail_render.py:227`, `cli_detail_json.py:85-92`, `bead_pages/rendering_tables.py:25`):** `IssueDetail` currently drops child `IssueType.TASK` beads completely! Must add `child_tasks: tuple[IssueRef, ...]`, render a `CHILD TASKS` subsection in `sase bead read`/`show`, add `"tasks": [...]` to JSON `"children"`, and render child tasks on hosted bead Markdown pages (`sase--beads/pages/`). Note that `cli_query_render.py:120` *already* renders `← <parent_id>` on list rows and `bead_pages/rendering_graph.py:28` *already* draws Mermaid `parent_id --> id` edges!
- **Cancel propagation (`agent/bead_stop/scope.py:103,216`):** Already walks `parent_id` generically across all issue types — canceling `sase-25x` will automatically stop agents running on `sase-25x.1` and `sase-25x.1.1` with zero extra code!
- **Task launch compilation (`bead/work_sase_block.py:131`, `bead/work_sase_swarm.py`):** Strip top-level `%bead(...)` spans just like leading `+project` refs are stripped before Jinja rendering and prompt compilation, and validate that the block's bead matches `issue.parent_id` (fail-closed if tampered!). Guard `cli_work_task.py` against launching a parent task bead directly while it has an open child task bead (pointing the user to `sase-25x.1`).
- **Triage & gate settling (`scripts/_bead_task_triage_tick.py`, `bead/cli_crud_lifecycle.py:464-480`):** Because `_settle_close_task_gates` already cancels gates for `cascade_closed_ids` where `issue_type == TASK`, an atomic parent rollup automatically cancels any pending `TaskTriage` gate on `sase-25x`. Meanwhile, excluding delegated parents from `ready` causes `_bead_task_triage_tick.py` to cancel pending triage gates as soon as `sase-25x.1` is drafted.
- **TUI Beads pane (`ace/tui/widgets/artifacts/beads_data.py:124-156`):** Currently groups only `phases_by_epic`; update to nest child `bob` tasks visually under their parent task bead (or show `← sase-25x` and parent jump, which `bead_preview_modal.py:356` already supports!).
- **Dotted bead IDs (`sase-25x.1`):** Verified safe across `parse_agent_session_name` (`agent_identity/identity.rs:1206`), `cli_work_task.py`, `work_sase_swarm.py`, and `approved_launch.rs`.
- **Ratchet requirement (`sase-core/AGENTS.md`):** New `sase-core` wire fields/bindings require ratcheting `sase-core-revision.txt` in `sase` and keeping `sase_core_rs` compatibility checks fail-closed.

### 3. `sase-bob` (Bridge Plugin)

- **Two-pass `sase_block` analysis (`src/bob_sase/sase_block.py`):**
  - Pass 1 extracts `bead_delegation` (`bead_id`, `close_parent: bool | None`).
  - Resolves `bead_id`'s owning enabled SASE project via SASE's bead-prefix router (when no `+project` is given, infers that project as the route; when `+project` is also given and differs, refuses with `sase_block_bead_project_conflict`).
  - Pass 2 computes `effective_mode` (`direct` | `plan` | `research`), `plan_requested`, and `effective_close_parent`: explicit `close=` wins (unless refused by parent's standing guard), else `false` for research-only (`mode == "research" and not plan_requested`), else `true`.
- **Ledger (`src/bob_sase/ledger/`):** Add `parent_bead_id TEXT` and `close_parent INTEGER` columns (schema migration) on `requests`, mixed into `request_fingerprint` so changing `%bead:...` or `close=` is caught as drift (`task changed`).
- **Intake & Draft validation (`intake.py`, `draft.py`, `sase_api.py`):**
  - Verify `parent_bead_id` exists in the resolved destination project's bead store, has `issue_type == "task"`, `parent_id is None`, `task_type != "bob"`, and is not `closed` (on gen 1).
  - If `close_parent` is true and another active (non-closed) `bob` bead under `parent_bead_id` belongs to a *different* Bob request, refuse with `parent_bead_already_attached`.
  - Pass `parent_id=request.parent_bead_id`, `close_parent_on_done=request.close_parent`, and (on Redo only) `reopen_closed_parent=True` into `project.create(...)`.
  - Emit a clear parent-delegation paragraph in `description` (reaches both single workers and `#research_swarm` briefs!): tell the worker to run `sase bead read <parent-id> -r "..."`, state that Bob Task + Feedback override the parent on conflict, and state whether `<parent-id>` auto-closes on `done` or stays open (and never to close `<parent-id>` manually).
  - Store `parent_bead` and `parent_close` (`auto` | `keep`) in `bob_task_fields` (or read directly from `issue.parent_id` + `issue.close_parent_on_done`), and pass `--parent-bead` / `--parent-close` to `bob agents bind` when Bob supports them (feature-detected, graceful on older `bob`).
- **Redo (`reactions.py`):** Inherit `parent_bead_id` and `close_parent` on generation N+1; draft `sase-25x.2` with `parent_id="sase-25x"`, `derives_from="sase-25x.1"`, and `reopen_closed_parent=True`; if `sase-25x` was human-canceled, hold Redo cleanly (`parent bead canceled`).
- **Cancel (`cancel.py`) & Harvest (`harvest.py`):**
  - Bob `[-]` cancel calls `sase.cancel(project, "sase-25x.1")` — cancels `sase-25x.1` and any child epic `sase-25x.1.1`, **never** touching `sase-25x`.
  - SASE cancel of `sase-25x` cascades through `bead_stop/scope.py` to `sase-25x.1`, and `CancelDesk.follow` marks the Agent Note `Dropped · bead canceled`.
  - `harvest.py` `child_plan(rows, request.bead_id)` filters by `row["parent_id"] == request.bead_id` (`sase-25x.1`), so `sase-25x.1.1` (child epic) is tracked identically whether or not `sase-25x.1` itself has a parent!
- **New built-in commands (`commands.py`, `cli.py`):** `sase bob task create` and `sase bob task attach` (detailed below).

### 4. `bob-cli` & `bob-plugins` (Vault Writer & Obsidian UI)

- **Zero SASE coupling preserved in `bob-cli`:**
  - `sase_blocks.rs` and `sase_opener.rs` need **zero changes**! `%bead:sase-25x` lives inside the opaque UTF-8 `sase` fence.
  - `agents/bind.rs` already accepts dotted agent stems (`agents/2026/sase-25x.1.md`, `[[agents/2026/sase-25x.1|🤖 sase-25x.1]]`).
  - **Two small, generic, SASE-ignorant additions in `bob-cli`:**
    1. **Queued task creation (`note_queue/operation.rs` + `bob agents create-task` or `bob task create --queue`):** Add `insert_task` (v1) to `note_queue` alongside `insert_reading`, taking opaque `{note, title, block_id, notes[], reqs[], sase_block?, tags[], dedupe_key?}` so `sase-bob` on `athena`/`apollo` (`notes.servers`) can create Obsidian tasks for existing beads and standing bugs **conflict-free**! On non-server hosts (Mac), it writes directly through the guarded task-block layout writer (and runs the Today-link planner when `#agent` is included per `decisions:agent-tasks-land-in-today`).
    2. **Optional opaque Agent Note lineage keys (`agents/note.rs`, `agents/model.rs`, `agents/bind_cli.rs`):** Two sparse, inert frontmatter keys — `parent_bead` and `parent_close` (`auto` | `keep`) — written on `bob agents bind --parent-bead <str> --parent-close <auto|keep>`. Older `bob-cli` versions continue working without them.
- **Obsidian UX (`bob-plugins`):**
  1. **SASE Block Card (`plugins/bob-sase/src/069-card.js`):** Add a crisp bead pill to `saseCardBadges` right next to the project badge (`↳ sase`) and machine pill (`@athena`):
     - One-shot bug (`close=true`): **`◈ sase-25x`** (subtle muted-lavender chip, tooltip: *"Delegates to sase-25x · auto-closes parent on done"*).
     - Standing / keep-open (`close=false`): **`◈ sase-sb1 · standing`** or **`◈ sase-25x · keep open`** (distinct quiet outline pill, tooltip: *"Delegates to sase-sb1 · parent stays open"*).
     - Clicking the pill opens the hosted bead page (when preview provides its verified URL) or focuses the directive for editing.
     - Note: `bob-sase` already queries `sase bob preview` (`069-card.js:31`), so extending preview's JSON with `parent_bead: {id, title, task_type, status, close_parent, url?}` gives rich, accurate, zero-vault-leak display with minimal JS!
  2. **Agent Chip (`plugins/bob-ledger-tools/src/142m-agent-chips.js`):** Already renders `🤖 sase-25x.1` + status pill — the `.1` suffix immediately signals a nested delegation!
  3. **Agent Card (`plugins/bob-ledger-tools/src/142n-agent-card-model.js`):** When `frontmatter.parent_bead` is present, render one compact lineage row in the card header/metadata band:
     - `Parent` · `◈ sase-25x` · `auto-closes on done` (or `stays open`), with a quiet `open ↗` link if a verified hosted bead URL is present in evidence/metadata.
  4. **LSP completion (`sase-macro-lsp` in `sase-core`):** Typing `%b` or `%bead:` inside any `sase` block (in Obsidian or Bob Mac Capture, via `decisions:recipe-completion-has-one-contract`) lists open/ready task beads from the resolved project (or all enabled projects when unrouted), showing `<glyph> <id> · <title> [+N]` and inserting the canonical full ID `%bead:sase-25x`!

---

## Lifecycle & Rollup Semantics

### Parent Auto-Close Decision Flow

The single most important behavioral invariant is deciding when closing a child `bob` bead rolls up to close its parent task bead. Figure 1 shows the exact ordered decision tree owned atomically by `sase-core`.

```mermaid
---
title: "When does closing a child bob bead auto-close its parent task bead?"
accTitle: "Delegated parent close decision tree"
accDescr: "Three ordered checks in sase-core decide whether a closing child bob bead rolls up to close its parent task bead or leaves the parent open."
config:
  layout: dagre
  flowchart:
    rankSpacing: 22
    nodeSpacing: 16
    wrappingWidth: 220
---
flowchart TD
  START["`**Child bob bead closes**<br/>Direct close or epic rollup`"]
  Q1{{"`**Done close and<br/>return done?**`"}}
  Q2{{"`**close_parent_on_done<br/>and parent allows?**`"}}
  Q3{{"`**All sibling children<br/>closed?**`"}}
  ROLLUP["`**Auto-close parent done**<br/>Same commit; settles gate`"]
  OPEN["`**Parent stays open**<br/>Standing, research, partial, or sibling open`"]

  START ==> Q1
  Q1 -->|"No (partial, declined,<br/>or canceled)"| OPEN
  Q1 ==>|"Yes"| Q2
  Q2 -->|"No (standing bug or<br/>close=false)"| OPEN
  Q2 ==>|"Yes"| Q3
  Q3 -->|"No (other child open)"| OPEN
  Q3 ==>|"Yes"| ROLLUP

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24

  class START,OPEN focus
  class Q1,Q2,Q3 decision
  class ROLLUP outcome
```

*Figure 1: `sase-core` evaluates three ordered checks inside the single `run_close` commit — covering both direct closes (`sase-25x.1`) and 2-level child-epic rollups (`sase-25x.1.1 → sase-25x.1 → sase-25x`) — so one-shot bugs close atomically while standing bugs, research runs, partial/declined returns, and split work leave the parent open. (Rendered via Mermaid CLI 12.0.0 under strict PDF config: 666.7 × 772 px, 97.9% fit.)*

### Complete Event Matrix (Close, Epic Rollup, Redo, Cancel, Triage)

| Event | Child `bob` Bead (`sase-25x.1`) | Parent Task Bead (`sase-25x`) | Bob Vault / Agent Note |
| --- | --- | --- | --- |
| **Draft & Claim** | Created `open` (`parent_id=sase-25x`, `close_parent_on_done=true\|false`). | Status unchanged (`open`/`ready`/`snoozed`); pending `TaskTriage` gate suppressed/canceled automatically. | Task line gets `[[agents/2026/sase-25x.1\|🤖 sase-25x.1]]`; Agent Note gets sparse `parent_bead` + `parent_close`. |
| **Direct close (`done`, return `outcome=done`, `close=true`)** | Closed `done`. | **Auto-closed `done`** in same commit (if all siblings closed and parent allows); triage gate settled. | Harvest sets `Review` (with evidence links); Agent Card shows parent closed on done. |
| **Direct close (`done`, return `partial`/`declined` OR `close=false`)** | Closed `done`. | **Stays open** (standing bug, research-only, or incomplete fix). | Harvest sets `Review` / `Declined` as normal; Agent Card shows parent kept open. |
| **Plan / Epic lands (`sase-25x.1.1` closes `done`)** | Lander records `sase bead return sase-25x.1 -o done` then closes `sase-25x.1.1`; rollup closes `sase-25x.1`. | **2-level atomic rollup** closes `sase-25x` in the same commit (if `close=true` & `outcome=done`), else stays open. If `sase-25x.1` was withheld (missing return), rollup halts and `sase-25x` stays open. | Harvest transitions `Epic · n/n` → `Review`. |
| **Obsidian Accept (`bob agents accept`)** | Already closed `done`. | Already closed `done` (one-shot) or stays open (standing). | Task marked `[x]`; Agent Note set `accepted`. |
| **Obsidian Redo (`bob agents redo`)** | Mints **`sase-25x.2`** (`parent_id=sase-25x`, `derives-from sase-25x.1`). | If auto-closed `done` by `.1`, **atomically reopened** (preserving `close_history`). If canceled/superseded by a human, **refused/held**. | Task line swaps to `🤖 sase-25x.2`; `.1` note gets `next: sase-25x.2`. |
| **Bob task canceled (`[-]`) or Card/Gate Drop** | Closed `canceled` (`task canceled in Bob` / `dropped from card`); its agents stop. | **Untouched** (stays open; returns to `TaskTriage` if `ready` and no other open child remains). | Note reads `Dropped`. |
| **Parent canceled in SASE (`sase bead close sase-25x -R canceled --force`)** | Swept `canceled`; agents on `.1` and `.1.1` stopped (`canceled-bead-stops-agents`). | Closed `canceled`. | `CancelDesk.follow` marks note `Dropped · bead canceled`. |
| **Manual close of `sase-25x` while `sase-25x.1` is open** | Still open. | **Refused** by non-cascading descendant guard (`cannot close sase-25x: 1 descendant(s) are not closed: sase-25x.1`). | Protects against stranding a running Bob task. |

---

## Built-in Creation & Ergonomics (Preparing for `standing-bug`)

### Layer 1: Cross-Repo Data Flow & Ownership

| Layer | Repository | Responsibility | Contract / Primitive |
| --- | --- | --- | --- |
| **Vault storage & sync** | `bob-cli` | Owns every vault byte; zero SASE imports. Queues `insert_task` on `notes.servers`; stores opaque `sase` fence & optional `parent_bead`/`parent_close` note keys. | `bob agents create-task` (or queued `insert_task` v1), `bob agents requests` (unchanged v3/v4), `bob agents bind` (additive flags). |
| **Obsidian presentation** | `bob-plugins` | Renders SASE Card bead pill (`◈ sase-25x`), Agent Card parent lineage row, and LSP completion inside `sase` fences. | Consumes `sase bob preview -f json`, note frontmatter, and `sase-macro-lsp`. |
| **Bridge & creation CLI** | `sase-bob` | Validates parent bead, resolves project ↔ Bob note mapping, invokes `bob` to create/edit task, parses `%bead:` during dispatch, drafts child `bob` bead, binds & harvests. | `sase bob task create`, `sase bob task attach`, `sase bob preview`, `sase bob scan`, dispatch tick. |
| **Host orchestration** | `sase` | Strips `%bead:` at compile time, renders `CHILD TASKS` in CLI/JSON/pages/TUI, suppresses `TaskTriage`, guards `sase bead work <parent>`. | `work_sase_block.py`, `cli_detail_*`, `bead_pages`, `beads_data.py`, `TaskTriage` gate option (Phase 4). |
| **Core domain truth** | `sase-core` | Validates depth-1 `Task → Task` nesting, parses `%bead:` in `analyze_sase_block`, runs atomic 2-level rollup + return-outcome check + `reopen_closed_parent` + `rm` cascade + `doctor` + `ready` filter. | `bead/{wire,read,mutation}`, `editor/sase_block`, `sase_macro_lsp`. |

### Layer 2: Ergonomic User & Automation Flows

#### Flow 1 — Create an Obsidian Task From an Existing Bead (Human & Standing-Bug Automation)

```bash
# Quick human send (infers Bob route from bead's SASE project, title from bead, close=true):
sase bob task create --bead sase-25x

# Human send, armed immediately with a recipe:
sase bob task create --bead sase-25x --recipe "#plan" --arm

# Standing-bug routine (preparing directly for sase_bob#^standing-bug):
sase bob task create --bead sase-sb1 \
  --title "Split oversized Python files (2026-12-27)" \
  --note "just toobig failed: src/sase/foo.py (742 lines)" \
  --recipe "%m:@large" \
  --keep-parent-open \
  --arm \
  --dedupe-open \
  -f json
```

Key design properties of `sase bob task create`:
- **Automatic reverse routing (SASE project → Bob note):** Walks Bob's project/area notes (via `bob` discovery, matching `bob_sase.routes`, `sase_project:` frontmatter, stem, or `project_name_aliases`). If unambiguous, selects that note automatically; if ambiguous or unmapped, fails closed and asks for `--route <note>` (never guesses!).
- **Deterministic block ID & `--dedupe-open`:** Generates a clean, readable block ID (e.g. `^bead-sase-25x` for one-shot, `^bead-sase-sb1-2026-12-27` for dated standing runs). With `--dedupe-open`, checks open Bob tasks (via `bob` query/requests) for an existing open task whose `sase` block already targets `--bead <id>` (and optional `--dedupe-key`), returning `status: "already_exists"` with exit 0 instead of spamming duplicate tasks if yesterday's standing-bug task is still open!
- **Server-safe via `note_queue`:** On a workstation (Mac), writes directly to the vault note (and lands in Today when `--arm` is passed, per `decisions:agent-tasks-land-in-today`). On a server (`notes.servers`), queues `insert_task` so the Mac delivers it cleanly on sync with zero Git conflicts.
- **No raw bead text dump into the vault:** Copies only the sanitized bead title (or caller's `--title`), optional caller `--note`/`--req` bullets, and the Zone 4 `sase` fence (`%bead:sase-25x` + recipe). Keeps vault tasks crisp and avoids leaking stale bead snapshots; the worker reads the live parent bead via `sase bead read`.

#### Flow 2 — Attach an Existing Bead to an Already-Existing Obsidian Task

```bash
# Preserves any existing recipe directives (#plan, %m:@xlarge) while inserting %bead:sase-25x:
sase bob task attach sase:fix-timeout sase-25x
sase bob task attach sase:fix-timeout sase-sb1 --keep-parent-open
```

Or directly from **Bob Mac Capture / `bob capture`** (works immediately once `sase-bob` & `sase-core` ship, with zero `bob-cli` capture grammar break!):

```bash
bob capture 'Fix queue retry timeout @sase^fix-timeout %o:agent %sase: %bead:sase-25x #plan'
```

Or directly inside **Obsidian** by typing `%b` inside any task's `sase` code fence and accepting the `sase-macro-lsp` completion row for `sase-25x`!

#### Flow 3 — Future `TaskTriage` Gate Integration (Natural Phase-4 Follow-On)

Once `sase bob task create` exists, SASE's `TaskTriage` notification gate (`src/sase/bead/_task_gate_spec.py`) — or a TUI Beads-pane hotkey — can optionally offer a fourth action (**Send to Bob**) that invokes `sase bob task create --bead <id> --arm` (or unarmed into the project note's Ready lane), turning SASE triage into a seamless funnel into Obsidian without coupling `sase` core to `bob-cli` (invoked through the plugin hook / `sase bob` command).

### How This Prepares Cleanly for `sase_bob#^standing-bug`

Inspecting the four standing-bug examples in `linked-standing-bug.md` (*`just toobig` daily*, *daily summaries*, *weekly summaries*, *doc drift every X commits*), every prerequisite is satisfied cleanly without prematurely building standing-bug scheduling here:

1. **Non-closing parent contract:** `close=false` (`close_parent_on_done = false`) + a generic parent-side opt-out (`allow_delegated_parent_close: false` on a future `standing_bug` task type) guarantees a standing bug can *never* be accidentally auto-closed by a child run.
2. **1-to-many child history:** `sase-sb1.1`, `sase-sb1.2`, ..., `sase-sb1.N` preserve every occurrence's return, commits, evidence, and Agent Note under one standing bug bead.
3. **Conflict-free server task creation + deduplication:** `sase bob task create --bead sase-sb1 --keep-parent-open --arm --dedupe-open` gives future standing-bug trigger checks (running as lightweight deterministic chops on `athena`/`apollo` instead of agent-launching routines!) a single idempotent, sync-safe command to spawn Obsidian tasks.
4. **Shared governance:** Every standing-bug occurrence automatically inherits Bob's Today link, Agent Card review, Redo, cancel-stops-agents, live edits, `max_running_agents`, and approved-launch pacing — completely obsoleting raw routine-launched agents.

---

## Phased Rollout Plan

| Phase | Repos | Scope | Verification Gate |
| --- | --- | --- | --- |
| **1. Core nesting & block syntax** | `sase-core`, `sase` | Relax `wire.rs:1605` to depth-1 `Task → Task`; add `close_parent_on_done`, parent `allow_delegated_parent_close` guard, `return_record.outcome == done` check, 2-level recursive rollup in `close_remove.rs`, `reopen_closed_parent` in `create.rs`, `rm` descendant cascade, `doctor` orphan check, `ready` suppression; parse `%bead`/`%b` in `editor/sase_block`; strip `%bead` in `work_sase_block.py`/`work_sase_swarm.py`; render `CHILD TASKS` in CLI/JSON/pages/TUI; ratchet `sase-core-revision.txt`. | `sase-core` & `sase` unit + integration tests (including 2-level epic rollup, withheld return halt, `partial` return non-rollup, redo reopen vs. human-cancel refusal, concurrent sibling merge relocation). |
| **2. Bridge dispatch & Redo/Cancel** | `sase-bob` | Parse `bead_delegation` in `sase_block.py` (prefix routing, `+project` conflict check, privacy/exposure gates, active-sibling check); ledger migration (`parent_bead_id`, `close_parent`); pass `parent_id` & `close_parent_on_done` in `draft.py`/`sase_api.py`; add worker parent-read instructions; handle Redo reopen & asymmetric cancel; expose `parent_bead` in `sase bob preview` & `scan`. | Real-binary `tests/e2e/` test covering direct, `#plan` (2-level rollup), `#research_swarm` (`close=false` default), `partial` return, Redo reopen, Bob cancel, and SASE parent cancel. |
| **3. Queued creation CLI & Obsidian polish** | `bob-cli`, `sase-bob`, `bob-plugins`, `sase-core` (`sase-macro-lsp`) | Add SASE-ignorant `insert_task` to `bob-cli`'s `note_queue` + `bob agents create-task` + optional `--parent-bead`/`--parent-close` on `bob agents bind`; ship `sase bob task create` (with reverse routing & `--dedupe-open`) and `sase bob task attach`; add SASE Card bead pill and Agent Card parent row in `bob-plugins`; add `%bead:` open-task autocomplete in `sase-macro-lsp`. | `bob-cli` note-queue delivery tests (server → Mac sync), `sase-bob` creation/dedupe tests, `bob-plugins` unit + visual tests. |
| **4. Optional ergonomic follow-ons** | `sase`, `sase-bob` | Add *Send to Bob* action on `TaskTriage` gates and TUI Beads pane; then build `sase_bob#^standing-bug` directly on top of Phases 1–3. | Gate round-trip tests; first standing bug (`just toobig`) dogfooded end-to-end. |

---

## Open Decisions for Planning Approval

1. **Directive spelling:** Confirm **`%bead:<id>`** (with short alias **`%b:<id>`** and **`%bead(<id>, close=false)`**) inside `sase` blocks — neither `%bead` nor `%b` is currently used in `sase-core`'s directive table.
2. **Research-only default close policy:** Confirm that `#research_swarm` without `plan=true` defaults to `close=false` (keeps the parent bug open after producing a report) while direct, `#plan`, and `#research_swarm(plan=true)` default to `close=true`.
3. **Scope of Phase 3 (`bob-cli` `insert_task` note queue):** Confirm bundling server-safe queued task creation in this effort (recommended, since standing-bug triggers on `athena`/`apollo` immediately need conflict-free vault writes) rather than shipping a workstation-only `bob capture` wrapper first.
4. **Decision records to write at implementation time:** Record one SASE decision (`task-delegation-nesting` covering depth-1 `Task → Task` nesting and `close_parent_on_done` rollup) and extend Bob's `decisions:servers-queue-note-writes` (or add a record) when `insert_task` lands in `bob-cli`.

---

## Governing Decisions & Ground-Truth References

- **SASE Decisions:** `decisions:rust-core-required`, `decisions:canceled-bead-stops-agents`, `decisions:live-bead-not-snapshot`, `decisions:plugin-commands`, `decisions:host-owned-completion`, `decisions:goal-ledger`, `decisions:goals-host-binds`.
- **Bob Decisions:** `decisions:task-owned-sase-blocks`, `decisions:task-block-anatomy`, `decisions:capture-edits-sase-blocks`, `decisions:machine-owns-agent-request`, `decisions:servers-queue-note-writes`, `decisions:agent-tasks-land-in-today`, `decisions:task-text-stays-live-on-its-bead`, `decisions:recipe-completion-has-one-contract`, `decisions:agents-wait-on-their-tag`.
- **Key Source Files Verified:**
  - `sase-core`: `crates/sase_core/src/bead/{wire.rs,read.rs,work.rs,approved_launch.rs}`, `crates/sase_core/src/bead/mutation/{create.rs,close_remove.rs,close_gate.rs,notes_update.rs}`, `crates/sase_core/src/bead/events/merge.rs`, `crates/sase_core/src/bead/read_model/{alloc.rs,queries.rs}`, `crates/sase_core/src/editor/sase_block/{scan.rs,analyze.rs}`, `crates/sase_core/src/editor/directive/metadata.rs`.
  - `sase`: `src/sase/bead/{cli_work_task.py,work_sase_block.py,work_sase_swarm.py,cli_crud_create.py,cli_crud_lifecycle.py,cli_detail_resolution.py,cli_detail_render.py,cli_detail_json.py,_project_mutations_crud.py,_task_gate_spec.py}`, `src/sase/agent/bead_stop/scope.py`, `src/sase/bead_pages/{rendering_tables.py,rendering_graph.py}`, `src/sase/ace/tui/widgets/artifacts/beads_data.py`, `src/sase/default_config.yml`.
  - `sase-bob`: `README.md`, `docs/{dispatch.md,bob-contracts.md,commands.md}`, `src/bob_sase/{sase_block.py,draft.py,sase_api.py,task_types.py,reactions.py,cancel.py,harvest.py,enforcement.py,swarm_owner.py,claim.py,prompt.py}`.
  - `bob-cli`: `docs/{agents.md,task-anatomy.md,capture.md,vault-git-sync.md}`, `src/native/note_tasks/sase_blocks.rs`, `src/native/sase_opener.rs`, `src/native/agents/{requests.rs,note.rs}`, `src/native/note_queue/operation.rs`.
  - `bob-plugins`: `plugins/bob-sase/src/069-card.js`, `plugins/bob-ledger-tools/src/142n-agent-card-model.js`.
- **Prior Unrelated Research Consulted:** `research:202612/bob_sase_delegation_design/bob_sase_delegation_design.md`.
