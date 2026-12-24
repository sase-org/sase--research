# Adding Notes to Node-Attached Beads from the Agents Tab

> **Bead:** `sase-24c` · **Author:** Researcher `gem` · **Date:** 2026-12-23
> **Governing decisions:** `decisions:live-bead-not-snapshot`, `decisions:rust-core-required`, `decisions:single-turn-agents`, `decisions:handoffs-end-through-host-completion`

## 1. Executive Summary & Verdict

**Verdict: Build it — this is a high-leverage, low-risk feature that closes the biggest remaining UX gap in SASE's live-bead steering model (`decisions:live-bead-not-snapshot`).**

Today (since `7e9d4d992c`, `6e1d134fc6`, and `eccef815c9`), SASE already has almost the entire backend and dialog stack required:

- `BeadNoteModal` (`src/sase/ace/tui/modals/bead_note_modal.py`) already supports `@<path>` file-snapshot attachments, Tab completion, paste-to-attach, attachment audience cycling (`Ctrl+T`), and an off-thread monitor-interrupt checkbox (`Ctrl+R`) powered by the exact `sase bead note -i` backend (`interrupt_choice` / `interrupt_for_note` in `src/sase/bead/changes/interrupt.py`).
- `sase-core` already scans and indexes `agent_meta.json["bead_id"]` in both `AgentMetaWire` and `CompactIndexRecord`, and owns all bead-note mutations and unread-change tracking — **zero `sase-core` changes are required**.

The gap is purely ergonomic and architectural inside the TUI: you supervise agents on the **Agents** tab, yet adding a note to an agent's bead forces a 6–10-keystroke tab hop over to `Artifacts → Beads` (`N`) and back. Bringing the Add Note flow directly to the Agents tab — while fixing four concrete bugs and visual rough edges we uncovered in the codebase — turns live-bead steering into a fast, trustworthy, one-keypress habit.

**Recommended design in one paragraph:** Bind **`b`** (`ace.keymaps.app.agents_add_bead_note`) on the Agents tab — completely free today, 1 unshifted keystroke, zero breakage to `N` (`edit_agent_tribe`), shown in the conditional footer as `b bead note` only when the focused node resolves to an attached bead. Fix the TUI loaders to preserve `Agent.bead_id` from `sase-core`, resolve attached beads cleanly across every node type (including session containers, running monitor turns, gate turns, phase workers, and clan containers), extract a shared pane-agnostic note service so `Artifacts → Beads` (`N`) and `Agents` (`b`) reuse one authoring/save/interrupt pipeline, upgrade `BeadNoteModal` with a **bead title header**, a **live 1-line delivery outlook strip** (so users never wonder why `Ctrl+R` is absent on a running LLM turn), fixed CSS/visual hierarchy, and modal-local `Ctrl+T` handling, and invalidate Agents/Beads caches immediately on save so the new note appears on screen right away.

---

## 2. Critique of the Plan & Justified Requirement Adjustments

### Is this plan a good idea?

**Yes — unequivocally.** Under `decisions:live-bead-not-snapshot`, the bead is the single live channel for steering a running agent. Making users leave the Agents tab (where they actually see the agent's live reply, tool calls, and running monitor) to go find that bead in `Artifacts → Beads` creates friction at the exact moment a human wants to intervene.

That said, a direct "just wire `BeadNoteModal` to a key on the Agents tab" implementation would hit **four real traps** — one conceptual, two technical bugs already lurking in the codebase, and one visual/UX gap. Below is our critique and the **four explicit requirement adjustments** we recommend.

### Explicit Requirement Adjustments

| # | Original Requirement / Assumption | Critique | Proposed Adjustment |
|---|---|---|---|
| **A1** | *"We should have the ability to choose to interrupt the agent! Using the same logic that we use for the `sase bead note` command's `-i` option."* | **Terminology & expectation mismatch.** `sase bead note -i` (`src/sase/bead/changes/interrupt.py`) does **not** interrupt a running LLM turn — it only stops a local, non-epic **running or staged monitor** that the bead's assigned agent is waiting on, then launches a follow-up agent with the note. For an active LLM turn, SASE delivers a `BEAD CHANGED` reminder after the next `sase` command (and refuses finish commands until read); forcibly stopping an active LLM turn is **Agent Hijack (`,k`)**. Today, `BeadNoteModal` silently hides the checkbox when `interrupt_choice(issue)` returns `None`, which will look broken when invoked from a running LLM agent on the Agents tab. | **Keep `-i` semantics strictly monitor-only** (do *not* merge `,k` hijack into bead notes), **and add a live 1-line Delivery Outlook strip inside `BeadNoteModal`** (computed off-thread via `sase.bead.changes.outlook`) so the modal *always* tells the user what saving will do: offer `Ctrl+R` when a local monitor can be stopped, or explain *"Agent working — sees note on next sase command (`,k` to hijack)"*, *"Waiting for your answer"*, *"Runs on `<machine>` — sees note after sync"*, or *"Agent finished — saved to bead only"*. |
| **A2** | *"bead attached to node"* (assumed already available on `Agent`) | **Hidden data-model gap.** `sase-core` already scans `agent_meta.json["bead_id"]` into `AgentMetaWire.bead_id` and `CompactIndexRecord.bead_id`, and `resolve_assigned_bead_id()` treats `phase_bead_id` then `bead_id` as authoritative. Yet `AgentStatePlanFields` (`src/sase/ace/tui/models/_agent_state_plan.py`) and all three TUI meta loaders drop `meta.bead_id` — only keeping `epic_bead_id` and `phase_bead_id`! Without plumbing `bead_id`, custom-named bead agents, `%id:<bead>` runs, and Bob planners like `research.sase-24c.plan` would report "no bead attached". | **Promote `bead_id: str | None = None` onto `AgentStatePlanFields`** and wire it through all three TUI loaders plus session metadata propagation (`copy_missing_plan_metadata`). Define an explicit node-to-bead resolution contract covering agent turns, phase workers, session containers, monitor turns, gate turns, epic landers, and clan containers. |
| **A3** | Implicit assumption that `BeadNoteModal` works unchanged from the Agents tab | **Two real integration bugs + missing visual polish.** (1) `BeadNoteModal` binds `Ctrl+T` to `app.beads_toggle_note_audience`, which is in `BEADS_ARTIFACT_ACTIONS` and is **silently blocked by `check_artifacts_availability`** whenever `current_tab != "artifacts"`! Opening `BeadNoteModal` from Agents would silently break `Ctrl+T`. (2) `.bead-modal-hint` and `.bead-modal-error` have **no CSS rules in `styles.tcss`**, rendering hints in harsh bright white and errors unstyled. (3) The modal header shows only the bead ID (`Add note · sase-24c`) with no bead glyph or title — fine when the Beads list sits behind the modal, disorienting on the Agents tab. | **Make `Ctrl+T` a modal-local action** on `BeadNoteModal` (matching `Ctrl+R` / `toggle_interrupt`), **style `.bead-modal-hint` / `.bead-modal-error` + armed interrupt state** in `styles.tcss`, and **show the bead type glyph + truncated title** in the modal header. |
| **A4** | Implicit assumption that the Agents tab reflects the saved note immediately | **60-second stale cache after saving.** `_PLAN_ASSOCIATION_CACHE` caches bead notes for 60s (`_ASSOCIATION_TTL_SECONDS = 60.0`), `_plan_enrichment_peek` caches the resolved `AgentPlanEnrichment`, and `DetailHeaderSummary` caches the `plan-bead` lane for 10s — with no per-bead invalidation. Saving a note from the Agents tab would leave the visible `BEAD` lane stale for up to a minute. | **Add targeted per-bead cache invalidation** on write success (clearing the bead's entries from `_PLAN_ASSOCIATION_CACHE`, `_plan_enrichment_peek`, `_BEAD_DISPLAY_CACHE`, and the focused `DetailHeaderSummary`), request refresh on `ArtifactsBeadsPane` if mounted, and schedule an Agents refresh after a monitor interrupt so `INTERRUPTED` + the follow-up turn appear immediately. |

### Would we take a different approach?

We evaluated two genuinely different approaches before settling on the recommended modal architecture:

1. **Inline prompt-bar / bottom composer instead of a modal?**
   - *Pros:* Keeps the Agents detail panel completely unobstructed while typing.
   - *Cons:* The Agents tab already uses the bottom bar for the full SASE Prompt Composer (`+` / `<space>`), search filter (`/`), and conditional keybinding footer. Adding a second inline composer with `@`-attachment completion, audience toggle, and monitor-interrupt checkbox would duplicate `BeadNoteModal`'s entire widget tree, break visual consistency with `Artifacts → Beads`, and fight the Agents prompt-input ownership guards (`_prompt_input_owns_keys`).
   - *Verdict:* **Keep the centered `BeadNoteModal`.** Users already know it from `Artifacts → Beads`, and upgrading it benefits *both* tabs simultaneously.
2. **A multi-verb `b` bead-action mode (`b n` note, `b v` view, `b c` close, `b e` edit) on the Agents tab?**
   - *Pros:* Mirrors `b` (`bead_issue_mode`) on the Beads pane and reserves a namespace if Agents ever gains many direct bead mutations.
   - *Cons:* Today only one verb is requested; `$` (`follow_artifact_link`) already jumps to the bead and `Enter` already opens the stranded-bead resolve modal (including Close). Forcing 2 keystrokes (`b n`) for the single most frequent steering action is classic premature generalization and adds mode-bar plumbing for speculative verbs.
   - *Verdict:* **Keep `b` direct (1 keystroke) for Add Bead Note.** If Agents ever genuinely needs 3+ direct bead verbs later, `b` is still easy to evolve or complement with `,b` / palette commands.

---

## 3. Codebase Ground Truth & Four Hidden Gaps

### What already exists and should be reused verbatim

1. **Monitor-interrupt backend (`src/sase/bead/changes/interrupt.py`, `src/sase/monitor/interrupt.py`):**
   - `interrupt_choice(issue)` checks `person_is_acting()`, locates the unfinished (`running` or unheld `staged`) non-epic monitor on the bead's assigned session lane matching `resolve_assigned_bead_id(env={}, artifacts_dir=row.artifact_dir) == issue.id`, and returns a compact label like ``Stop `just check` now (8m so far)`` (truncated to 32 command chars) or `None`.
   - `interrupt_for_note(watch, issue, note)` re-reads the published bead, acquires the monitor lane lock, saves `MonitorInterrupt` *before* signalling (crash-safe), performs an identity-checked process-group stop (`stop_exact_monitor`), waits up to 30s for settlement, and returns `_InterruptReply(lines, ok, left_alone)`.
   - `docs/reference/work-units/bead-changes.md` documents the exact invariants: human-only, new-note-only, local-machine-only, never stops epic-launch monitors, marks the monitor `INTERRUPTED` (`state: stopped`), suppresses prepared host completion, and starts one follow-up agent in the same workspace leading with the change notice.
2. **Delivery outlook backend (`src/sase/bead/changes/outlook.py`):**
   - `watch_person_changes(beads_dir, [bead_id])` captures pre-write event IDs; `watch.replies([bead_id])` returns human-readable lines for every active agent state (`working`, `monitoring`, `asking`, `starting`, `finished`, `elsewhere`, `none`).
   - Its internal `_bead_agent_outlooks([issue])` already computes the exact structured `_AgentOutlook` we need for the pre-save modal strip — exposing a thin read-only helper (e.g., `note_delivery_outlook(issue)`) requires zero new store logic!
3. **Add Note modal (`src/sase/ace/tui/modals/bead_note_modal.py`):**
   - Already implements `_BeadNoteTextArea` (read-only `@<path>` Tab completion, drag-and-drop/clipboard paste-to-attach), `AUDIENCE_MODES` (`auto → private → public`), off-thread `find_interrupt` via `asyncio.to_thread`, `ace.keymaps.bead_note.toggle_interrupt` (`ctrl+r`), and `BeadNoteResult(text, audience_requested, interrupt=...)`.
4. **Beads-tab authoring & two-worker execution (`src/sase/ace/tui/actions/_artifacts_beads_mutations.py`, `_artifacts_beads_common.py`):**
   - Already runs `author_note_attachments(...)` off-thread (re-opening the modal with preserved text on authoring errors, confirming irreversible `public` widening via `ConfirmActionModal`), submits Worker 1 (`bead-note`) using `bead_store_mutation` + attachment upload queueing + `watch_person_changes`, toasts immediately once saved, and chains Worker 2 (`bead-interrupt`) with dedup key `beads:interrupt:{project}:{bead_id}` so a slow stop never puts the saved note at risk.
   - However, it is currently tightly coupled to `(pane: ArtifactsBeadsPane, row: BeadRow)` — extracting the core into a pane-agnostic helper unlocks reuse from Agents (and any future surface).

### Four concrete gaps discovered during codebase audit

1. **Gap 1 — `Agent` drops `meta.bead_id`:**
   - `sase-core` scans `agent_meta.json["bead_id"]` in `crates/sase_core/src/agent_scan/wire.rs:531`, `scanner.rs:2451`, and `index/index_wire.rs:97`.
   - `src/sase/ace/tui/models/_agent_state_plan.py` only defines `epic_bead_id` and `phase_bead_id`.
   - All three loaders — `_meta_enrichment_wire.py:121-124`, `_meta_enrichment_filesystem_impl.py:134-139`, and `_compact_meta_enrichment.py:206-209` — plus `copy_missing_plan_metadata` (`_agent_status_agent_session_planner.py:26-29`) copy `epic_bead_id` and `phase_bead_id` but never copy `bead_id`.
2. **Gap 2 — `Ctrl+T` (`beads_toggle_note_audience`) breaks on the Agents tab:**
   - `BeadNoteModal._bind_configured_keys()` (`bead_note_modal.py:346-348`) binds `keymaps.app.beads_toggle_note_audience` (`ctrl+t`) to `"app.beads_toggle_note_audience"`.
   - `beads_toggle_note_audience` is listed in `BEADS_ARTIFACT_ACTIONS` (`src/sase/ace/tui/actions/artifacts_beads.py:28`), which `check_artifacts_availability` (`_app_action_availability_artifacts.py:217-222`) disables whenever `app.current_tab != ARTIFACTS_TAB or app.current_artifacts_pane_key != "beads"`.
   - Result: opening `BeadNoteModal` from the Agents tab would silently disable `Ctrl+T`.
3. **Gap 3 — Unstyled CSS classes in `BeadNoteModal`:**
   - `bead_note_modal.py:367, 372, 378` assign `classes="bead-modal-hint"` and `classes="bead-modal-error"`, neither of which has any rule in `src/sase/ace/tui/styles.tcss` (confirmed visually in `tests/ace/tui/visual/snapshots/png/bead_note_modal_interrupt_120x40.png`, where the hint lines render in harsh full-brightness white text competing with the user's input).
4. **Gap 4 — Missing `rebase` tab guard & missing bead-cache invalidation:**
   - `action_rebase` (`src/sase/ace/tui/actions/proposal_rebase.py:479`, bound to `b`) has no `current_tab` guard in `_app_action_availability_artifacts.py` or `_app_action_availability_agents.py`. Sharing `b` cleanly requires gating `rebase` to `current_tab == ARTIFACTS_TAB and current_artifacts_pane_key == "patches"` and adding contextual duplicate allowlist pairs in `src/sase/ace/tui/keymaps/registry_app.py`.
   - `_PLAN_ASSOCIATION_CACHE` (`_agent_associated_plan_cache.py:29`) holds bead notes for 60s with no targeted invalidation helper; saving a note from the Agents tab must explicitly evict the mutated bead across `_PLAN_ASSOCIATION_CACHE`, `_plan_enrichment_peek`, `_BEAD_DISPLAY_CACHE`, and the active detail widget's `DetailHeaderSummary`.

---

## 4. Keymap Analysis & Design

### Complete audit of free keys on the Agents tab

Auditing `src/sase/default_config.yml` and `_app_action_availability_agents.py` yields every currently unbound letter and leader key on the Agents tab:

- **Free lowercase single keys:** `b` (Patches `rebase`, Beads `start_bead_issue_mode`), `c` (Patches `start_checkout_mode`, Beads `beads_close`).
- **Free uppercase single keys:** `C` (Patches `checkout`), `M` (Patches `mail`), `O` (disabled on Agents; Artifacts `cycle_grouping_mode_reverse`, Beads `beads_open_attachments`), `S` (Patches `bulk_change_status`), `Y` (Patches `sync`, Files `files_copy_path`).
- **Taken relevant keys on Agents:** `n` = `rename_cl` (name agent), `N` = `edit_agent_tribe` (edit tribe & tab on focused/clan/marked rows), `B` = `toggle_deck_view_lock`, `m` = `toggle_mark`.
- **Free leader-mode (`,`) keys:** `,n`, `,N`, `,b`, `,d`, `,e`, `,f`, `,g`, `,i`, `,o`, `,p`, `,q`, `,s`, `,t`, `,v`, `,w`, `,z`.

### Candidate comparison

| Candidate | Key(s) | Keystrokes | Conflicts / Churn | Cross-Tab Safety | Discoverability & Footer Fit | Assessment |
|---|---|---|---|---|---|---|
| **1. Bare `b`** (`agents_add_bead_note`) | `b` | **1 (unshifted)** | **None** (tab-disjoint with `rebase` and `start_bead_issue_mode`) | **Safe:** on Beads `b` enters non-destructive issue mode (`Esc` cancels); on Patches `b` opens cancelable Rebase modal | **Excellent:** appears in conditional footer as `b bead note` *only* when the focused node has an attached bead (`ace.md` rule) | **Recommended** |
| **2. Leader `,n`** (`leader_mode.keys.add_bead_note`) | `,n` | 2 | **None** | **Safe:** pairs alongside `,k` (hijack), `,x` (kill & edit), `,r` (revert) | **Weak:** no leader chords appear in the Agents conditional footer today; hidden behind `?` / palette | **Best conservative runner-up** |
| **3. Reclaim `N`** (move `edit_agent_tribe`) | `N` | 1 (shifted) | **Breaking churn** on `edit_agent_tribe` (recently extended for clans & agent tabs; no free `t`/`T` home because tmux owns both) | **Best parity:** identical to `N` (`beads_add_note`) on `Artifacts → Beads` | **Good**, but steals an established key from muscle memory and config overrides | **Viable only if Bryan explicitly chooses cross-tab `N` parity over keeping `N` for tribes** |
| **4. `b` prefix mode** (`b n`) | `b n` | 2 | **None** | Mirrors Beads' `b` prefix | Costs 2 keystrokes for the only verb; over-engineered today (`$` and `Enter` already cover bead navigation & stranded resolve) | **Reject for v1** |
| **5. `M`** (Message bead) | `M` | 1 (shifted) | **None** (`mail` is Patches-only) | Safe | Visually looks like the Shift-pair of `m` (mark) — misleading in a tab where `w`/`W`, `x`/`X`, `t`/`T`, `d`/`D`, `r`/`R`, `n`/`N` are paired | **Reject** |
| **6. `c`** (Comment) | `c` | 1 (unshifted) | **None** | **DANGEROUS:** `c` on `Artifacts → Beads` is **Close bead**! | Muscle memory trained on `c` = note will hit `c` on Beads and trigger Close Bead | **Hard reject** |
| **7. Add to `Enter`** (`act_on_agent`) | `Enter` | 1 → **2** | **Regresses `Enter`!** | — | Today `Enter` opens a lone pending gate or jumps to a lone Patch in **1 keypress**; adding bead note as an always-present `Enter` target would turn every gate/Patch `Enter` on bead agents into a 2-step `AgentActionChooserModal`! | **Hard reject** |

### Why `b` is the best default

1. **Matches the Agents tab's native ergonomics:** Every high-frequency single-node action on the Agents tab is a single unshifted key — `w` (edit wait), `n` (name), `a` (artifact files), `t` (tmux), `e` (edit chat), `r` (refresh), `x` (kill/dismiss). Steering a live agent via its bead belongs in that exact tier.
2. **Instant mnemonic & clean conditional footer:** `b` reads immediately as **b**ead note. Because it is conditional on the focused node having an attached bead, it satisfies `ace.md`'s Footer Keybinding Convention (*"appears in the footer if and only if it has a condition that is sometimes true and sometimes false"*). Sorted alphabetically alongside existing bindings, it renders as `b bead note` (or `b note` when space is tight, though `b bead note` is unambiguous next to `n name` and `N edit tribe`).
3. **Zero breaking changes:** `N` remains `edit_agent_tribe`, `B` remains `toggle_deck_view_lock`, and every existing user config stays valid.
4. **Configurable:** Because it lives in `ace.keymaps.app.agents_add_bead_note`, any user who prefers `,n` or wants to swap `N` can rebind it in `sase.yml` without code changes (we should also add `{"agents_add_bead_note", "beads_add_note"}` to `_CONTEXTUAL_APP_DUPLICATES` so a user who *does* want to rebind both to `N` and move `edit_agent_tribe` isn't blocked by duplicate validation!).

### Modal-internal keys (unchanged & fixed)

| Key | Action | Scope / Config Key |
|---|---|---|
| `Ctrl+S` | Add note (and interrupt monitor if checked) | Fixed modal binding |
| `Esc` | Cancel without saving | Fixed modal binding |
| `Ctrl+R` | Toggle monitor interrupt checkbox (when a local interruptible monitor exists) | `ace.keymaps.bead_note.toggle_interrupt` |
| `Ctrl+T` | Cycle attachment audience (`auto → private → public`) | Modal-local binding reading `ace.keymaps.app.beads_toggle_note_audience` (fixes Gap 2!) |
| `Tab` | Complete `@<path>` file snapshot attachment | `_BeadNoteTextArea` |

*(Update the comment in `src/sase/default_config.yml:601` — currently "Keys for the Add note dialog on the Beads pane" — to reflect that `ace.keymaps.bead_note` applies to the Add note dialog from both Beads and Agents.)*

---

## 5. UX, Node-Resolution & Visual Craft Design

### 5.1 Complete Node-to-Bead Resolution Matrix

On the Agents tab, "the focused node" can be any of 10 distinct row kinds. Resolving its attached bead must be **O(1) and disk-free** on the UI thread (for footer computation and `j/k` navigation per `tui_perf.md` rules 1, 7, 8), using only in-memory fields and caches, while deferring bead-store reads (`show(bead_id)`, outlook, and `interrupt_choice`) off-thread once the user presses `b`.

| Focused Node Type | Target Bead Resolution (Precedence) | Footer (`b bead note`)? | Notes & Edge Cases |
|---|---|---|---|
| **Phase worker row** (`sase-11y.4`) | `agent.phase_bead_id` (ignores parent `epic_bead_id`) | **Yes** | Phase workers follow their own phase bead, never the parent epic (`docs/reference/work-units/bead-changes.md`). Opens `BeadNoteModal` directly — no chooser friction. |
| **Task / Flag / Bound agent row** (`sase-24c`, `research.sase-24c.plan`, `%id:<bead>`) | `agent.bead_id`, else confirmed `derive_agent_bead_id_from_name(...)` (`agent_has_confirmed_bead`) | **Yes** | Fixing Gap 1 (`Agent.bead_id`) makes custom-named bead agents and Bob planners work seamlessly. |
| **Epic lander / plan author** (`sase-11y.land`) | `agent.bead_id`, else `agent.epic_bead_id`, else `launched_epic_bead_id(agent)` (`created_epic_ids[0]`) | **Yes** | If an author launched multiple epics (`len(created_epic_ids) > 1`) and has no own `bead_id`/`phase_bead_id`, open `AgentActionChooserModal` to pick which epic bead to note. |
| **Session container row** (collapsed or expanded) | Container's `phase_bead_id` → `bead_id` → `epic_bead_id`, else scan `concrete_agent_session_member_rows(agent)` newest-first for the first member with a bead ID, else confirmed container name | **Yes** (if resolved) | Ensures collapsed sessions waiting on a monitor or gate immediately expose `b bead note` and `Ctrl+R`. |
| **Monitor turn row (`--mon`)** | Row's own `phase_bead_id` / `bead_id`, else `agent_session_roster_container(agent)`'s resolved bead | **Yes** (if resolved) | **Crucial:** pressing `l` on a monitoring session jumps straight to its monitor row (`default_config.yml:1051`). Must NOT be skipped by the early `if agent.is_monitor: return bindings` branch in `_keybinding_bindings_agents.py`! |
| **Gate turn row (`--gate`)** | Row's own `phase_bead_id` / `bead_id`, else `agent_session_roster_container(agent)`'s resolved bead | **Yes** (if resolved) | Same early-return fix in `_keybinding_bindings_agents.py`. Outlook shows *"Waiting for your answer — will see this when it continues"*. |
| **Clan container row** (e.g. `sase-11y`, `research.sase-24c`) | Shared `epic_bead_id` across members, else if all bead-bearing members share one unique `bead_id` (e.g. research swarm on `sase-24c`), target that bead | **Yes** (if a single root/shared bead exists) | Keeps tree hierarchy intuitive: clan = epic (`sase-11y`), member = phase (`sase-11y.4`). Outlook explicitly tells the user which agent(s) follow the epic bead. |
| **Remote fleet agent** (`fleet_origin_alias`) | Same metadata/name resolution *if* a local bead store exists for that project (checked lazily on press; footer shows when bead ID is known and project is local) | **Yes** (when local project matches) | Beads sync via git, so adding a note locally works! Outlook displays *"Runs on `<machine>` — sees this after beads sync"*; `Ctrl+R` is hidden because cross-machine monitor stop is unsupported. If the project has no local store, toast clearly on press. |
| **Agents Archive row** | Hydrated `archive_read_target(app)` using the same resolver | **Optional (Recommend Yes)** | Adding a note mutates the live bead store, not the read-only agent archive. Outlook honestly states *"Agent has already finished — saved to bead only"*. *(If Bryan prefers a strict read-only Archive boundary, guard it in `ARCHIVE_LIVE_ONLY_ACTIONS` instead — called out in §7.)* |
| **Non-bead node** (ad-hoc agent, named proc, tribe panel, group banner, unconfirmed name) | `None` | **Hidden** | Direct press of `b` shows a brief warning toast: *"No bead attached to this node"*. |
| **Marked agents active** (`marked_count > 0`) | Focused node's attached bead (ignores marks) | **Yes** (if focused node has a bead) | Matches single-node actions (`n`, `w`, `R`, `V`). Notes are prose tailored to one bead; bulk-applying one note to arbitrary marked beads is error-prone. |

**How does pressing `b` resolve the target bead and decide whether to show the interrupt toggle?**

```mermaid
---
title: "How does pressing b resolve a node's bead and interrupt toggle?"
accTitle: "Agents-tab bead note resolution and interrupt flow"
accDescr: "Two-step resolution from a focused Agents-tab node to BeadNoteModal, then an off-thread check that shows either the Ctrl+R monitor interrupt toggle or a delivery outlook line."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  NODE["`**Focused Agents node**<br/>User presses b`"]
  Q1{{"`**Own bead ID?**`"}}
  Q2{{"`**Session, clan, or name?**`"}}
  INFER["`**Resolve linked bead**<br/>Session, clan root, or cache`"]
  NOBEAD["`**No bead attached**<br/>Hide footer · toast`"]
  MODAL["`**Open BeadNoteModal**<br/>Thread: title, outlook, monitor`"]
  Q3{{"`**Local monitor waiting?**`"}}
  TOGGLE["`**Show Ctrl+R toggle**<br/>Unchecked · stops monitor`"]
  OUTLOOK["`**Show delivery outlook**<br/>Working, gate, remote, done`"]

  NODE --> Q1
  Q1 -->|"phase / bead_id"| MODAL
  Q1 -->|No| Q2
  Q2 -->|Yes| INFER
  Q2 -->|No| NOBEAD
  INFER -.->|"any resolved bead"| MODAL
  MODAL ==> Q3
  Q3 -->|"Yes (non-epic)"| TOGGLE
  Q3 -->|No| OUTLOOK

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3

  class NODE,INFER,MODAL focus
  class INFER proposed
  class MODAL proposed
  class Q1,Q2,Q3 decision
  class TOGGLE,OUTLOOK outcome
  class OUTLOOK proposed
```

*Caption: Pressing `b` resolves the focused node in memory (preferring own `phase_bead_id`/`bead_id` before falling back to a session container, clan root, or confirmed name; either resolved branch opens `BeadNoteModal`), then probes the bead store off-thread to show either the opt-in `Ctrl+R` monitor-stop toggle or a one-line delivery outlook.*

*(Rendered with `@mermaid-js/mermaid-cli@12.0.0`, PDF-mirroring neutral/strict config: 717.9×1136 px, 78.6% fit, visually verified.)*

### 5.2 Visual Craft — Upgrading `BeadNoteModal`

Comparing `tests/ace/tui/visual/snapshots/png/bead_note_modal_interrupt_120x40.png` against SASE's newest modals (`BeadEditorModal`, `AgentTribeModal`, `AgentActionChooserModal`) reveals five targeted visual upgrades that make the dialog feel genuinely **crafted** on both the Agents and Beads tabs:

1. **Context-rich title header (bead type glyph + ID + truncated title):**
   - Today: `Add note · sase-24c` (centered magenta `#D787FF`).
   - Upgraded: `Add note · ◆ sase-24c` on line 1, with a muted subtitle directly beneath showing the bead's truncated title (e.g. `Allow adding note to bead attached to node from the "Agents" tab`) once loaded (or immediately when passed from `BeadRow` or warm `DetailHeaderSummary`). On the Agents tab, confirming *which* bead you are writing to before you hit `Ctrl+S` eliminates misdirected notes.
2. **Fix the missing `.bead-modal-hint` and `.bead-modal-error` styles in `styles.tcss`:**
   - `.bead-modal-hint`: `color: $text-muted;` (calm, legible hierarchy so the user's own prose in `#bead-note-text` is the visual focal point).
   - `.bead-modal-error`: `color: #FF5F5F; text-style: bold; margin-top: 1;` (unmistakable authoring diagnostics when an `@<path>` fails).
   - Key badges (`Ctrl+T`, `Ctrl+R`, `Tab`) styled with crisp accent color (`bold #D787FF`, or `bold #FFAF5F` when interrupt is armed) instead of plain text appended with two spaces.
3. **Live 1-line Delivery Outlook strip (zero layout jump!):**
   - Reserve a single subtle status row (`#bead-note-outlook`) directly below the attachment audience row so the modal height stays calm while the off-thread probe resolves (starts as dim `Checking delivery…`, resolves in ~5–20 ms on a local store).
   - When a local interruptible monitor exists, `#bead-note-interrupt` renders cleanly in-place with Rich-styled command text (no raw literal backticks `` `just check` ``) and a reactive border/accent shift when armed:
     - **Unchecked (default — safe):** neutral checkbox `[ ] Stop just check now (8m so far)  Ctrl+R` + muted outlook `Unchecked: delivers when the monitor finishes`.
     - **Checked (armed — destructive stop):** amber/gold accent (`#FFAF5F`) `[✓] Stop just check now (8m so far)  Ctrl+R` + amber outlook `⚡ Will stop the monitor and restart the agent with this note` + primary save button label dynamically shifts from `Add note  Ctrl+S` → **`Add & stop monitor  Ctrl+S`**!
   - When *no* local monitor is interruptible, `#bead-note-interrupt` stays hidden and `#bead-note-outlook` gives the honest delivery answer:
     - Working LLM turn: `● Agent working · sees note on next sase command (,k to hijack)`
     - Waiting on gate: `● Waiting for your answer · sees note when it continues`
     - Starting / queued: `● Starting · sees note when its next turn begins`
     - Epic launch monitor: `● Epic launch in progress · cannot be interrupted; note saves safely`
     - Remote machine: `● Runs on apollo · sees note after beads sync (interrupt on apollo)`
     - Finished / idle: `● Agent finished · saved to bead only`
4. **Keep interrupt OFF by default — even on a running monitor row:**
   - We considered defaulting `interrupt=True` when the user presses `b` while highlighted specifically on a running monitor turn (`--mon`). We recommend **defaulting OFF everywhere** (matching `Artifacts → Beads` and CLI `sase bead note` requiring explicit `-i`). Stopping a 10-minute `just check` destroys in-flight work and skips prepared completion; making `Ctrl+R` an intentional 1-keystroke opt-in (with an unmistakable amber state + button label change when armed) prevents accidental kills while staying effortless.
5. **Smart `@<path>` completion CWD:**
   - On `Artifacts → Beads`, `@<path>` resolves against the project's primary workspace.
   - On `Agents`, prefer `agent.workspace_dir` (when it exists on disk) so relative paths like `@tests/foo.py` or `@out.png` resolve inside the agent's active workspace, falling back to the project's canonical workspace root, then `Path.cwd()`. (Absolute and `~/...` pasted paths continue to work identically.)

### 5.3 Visual Mockups

**State A — Waiting on a monitor (unchecked, safe default):**

```text
╭───────────────────────── Add note · ◆ sase-23i ──────────────────────────╮
│  Return JSON from the exporter                                           │
│                                                                          │
│  ╭────────────────────────────────────────────────────────────────────╮  │
│  │ Keep the existing JSON shape for v1 callers.█                      │  │
│  │                                                                    │  │
│  │                                                                    │  │
│  ╰────────────────────────────────────────────────────────────────────╯  │
│  @<path> attaches file · Tab completes · paste path · @@ literal @       │
│  Attachments: automatic (SASE decides)                           Ctrl+T  │
│                                                                          │
│  [ ] Stop just check now (8m so far)                             Ctrl+R  │
│  ◦ Unchecked: agent sees this when the monitor finishes                  │
│                                                                          │
│                 [ Add note  Ctrl+S ]   [ Cancel  Esc ]                   │
╰──────────────────────────────────────────────────────────────────────────╯
```

**State B — Waiting on a monitor (armed via `Ctrl+R` — amber emphasis + explicit button):**

```text
╭───────────────────────── Add note · ◆ sase-23i ──────────────────────────╮
│  Return JSON from the exporter                                           │
│                                                                          │
│  ╭────────────────────────────────────────────────────────────────────╮  │
│  │ Stop. Use tests/fixtures/new instead.█                             │  │
│  │                                                                    │  │
│  │                                                                    │  │
│  ╰────────────────────────────────────────────────────────────────────╯  │
│  @<path> attaches file · Tab completes · paste path · @@ literal @       │
│  Attachments: automatic (SASE decides)                           Ctrl+T  │
│                                                                          │
│  [✓] Stop just check now (8m so far)                             Ctrl+R  │
│  ⚡ Will stop the monitor and restart the agent with this note           │
│                                                                          │
│             [ Add & stop monitor  Ctrl+S ]   [ Cancel  Esc ]             │
╰──────────────────────────────────────────────────────────────────────────╯
```

**State C — Running LLM turn (no monitor to stop — clear, calm honesty):**

```text
╭───────────────────────── Add note · ◆ sase-24c ──────────────────────────╮
│  Allow adding note to bead attached to node from the "Agents" tab!       │
│                                                                          │
│  ╭────────────────────────────────────────────────────────────────────╮  │
│  │ Also check monitor turn rows, not just session containers.█        │  │
│  │                                                                    │  │
│  │                                                                    │  │
│  ╰────────────────────────────────────────────────────────────────────╯  │
│  @<path> attaches file · Tab completes · paste path · @@ literal @       │
│  Attachments: automatic (SASE decides)                           Ctrl+T  │
│  ● Agent working · sees note on next sase command (,k to hijack)         │
│                                                                          │
│                 [ Add note  Ctrl+S ]   [ Cancel  Esc ]                   │
╰──────────────────────────────────────────────────────────────────────────╯
```

**Agents tab conditional footer (when a bead-attached node is focused):**

```text
<enter> go to PR   A auto-approve   b bead note   h parent tribe   n name   N edit tribe   w edit wait   x kill
```

And on a **running monitor row** whose session has an attached bead:

```text
b bead note   F fork   h parent session   V metadata   x stop monitor   0-9 turn
```

### 5.4 Reliability & Failure Semantics

Every failure mode is already cleanly separable because the write and the interrupt run as **two sequential tracked session workers** (matching `test_artifacts_beads_interrupt.py`):

1. **Authoring error (`NoteAttachmentAuthoringError`):** Runs off-thread before any write. Re-opens `BeadNoteModal` with the user's exact typed text, audience choice, and interrupt toggle intact, showing the inline diagnostic in `#bead-note-error` plus an error toast. Zero lost typing.
2. **Bead not found / store unavailable:** If the off-thread load inside `BeadNoteModal` discovers the bead no longer exists (deleted or uncloned project), display an inline error and disable Save cleanly — never crash the pump.
3. **Note write fails:** Error toast from Worker 1 (`bead-note`); Worker 2 (`bead-interrupt`) never starts.
4. **Note saves, monitor stops:** Toast 1 announces `"Added note to <id>\nStopping the monitor its agent is waiting on…"` immediately after commit; Worker 2 (`bead-interrupt`) runs up to 30s in the background, then Toast 2 announces the exact `interrupt_for_note` reply (`"Stopped just check after 8m 14s.\nThe agent is starting again with your note."`).
5. **Note saves, monitor finished first / epic launch / hijack already pending / stop unconfirmed:** The note stays safely committed; Toast 2 reports `interrupt_for_note`'s honest reply (with `severity="error"` only when `reply.ok` is `False`, and appending `watch.replies([bead_id])` whenever `reply.left_alone` is `True`).
6. **Double-trigger while an interrupt is already in flight:** Dedup key `beads:interrupt:{project}:{bead_id}` is shared across *both* tabs, so adding a second note while the first stop is still settling saves the second note and toasts `"Already stopping the monitor on <id>. Its agent will see this note too."`!

---

## 6. Architecture, Performance & Implementation Blueprint

### 6.1 Shared Pane-Agnostic Pipeline

Today, `action_beads_add_note` (`_artifacts_beads_mutations.py`) and `_submit_bead_mutation` / `_submit_bead_interrupt` (`_artifacts_beads_common.py`) require an `ArtifactsBeadsPane` and a `BeadRow`. Extracting a small shared module (e.g. `src/sase/ace/tui/actions/_bead_note_service.py`) decouples note authoring, store writes, and monitor interruption from the Beads pane so both `Artifacts → Beads` (`N`) and `Agents` (`b`) execute the **exact same code path**:

```mermaid
---
title: "How should Beads and Agents share note authoring and interruption?"
accTitle: "Shared bead note and monitor interrupt pipeline"
accDescr: "Ownership diagram showing Artifacts Beads and Agents tabs sharing one BeadNoteModal and pane-agnostic note service backed by bead store writes, optional monitor interruption, and cross-tab cache refresh."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 16
    wrappingWidth: 260
    subGraphTitleMargin:
      top: 4
      bottom: 8
---
flowchart TB
  subgraph ENTRY["TUI Entry Points"]
    direction LR
    BEADS["`**Beads pane**<br/>Key N · BeadRow`"]
    AGENTS["`**Agents tab**<br/>Key b · node resolver`"]
  end

  subgraph SHARED["Shared Note Pipeline (Proposed)"]
    direction LR
    MODAL["`**BeadNoteModal**<br/>Title, outlook, @-files, Ctrl+R/T`"]
    SVC["`**Pane-Agnostic Service**<br/>Author attachments + workers`"]
  end

  subgraph BACKEND["Workers & Refresh"]
    direction LR
    STORE["`**Write Worker**<br/>bead_store_mutation`"]
    INT["`**Stop Worker**<br/>interrupt_for_note`"]
    REFRESH["`**Cross-Tab Refresh**<br/>Caches, Beads, Agents`"]
  end

  BEADS --> MODAL
  AGENTS -.->|"new path"| MODAL
  MODAL ==>|"Ctrl+S"| SVC
  SVC -->|"always"| STORE
  SVC -.->|"if Ctrl+R"| INT
  STORE -->|"on save"| REFRESH
  INT -.->|"on stop"| REFRESH

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3

  class BEADS,AGENTS focus
  class AGENTS proposed
  class MODAL,SVC outcome
  class MODAL proposed
  class SVC proposed
  class STORE,INT,REFRESH muted
  class REFRESH proposed

  style ENTRY fill:none,stroke:#3B78C2
  style SHARED fill:none,stroke:#2E7D4F
  style BACKEND fill:none,stroke:#6B7280
```

*Caption: Both `Artifacts → Beads` (`N`) and `Agents` (`b`) feed a single `BeadNoteModal` and pane-agnostic note service, sharing attachment authoring, two-stage write/interrupt workers, and cross-tab cache invalidation.*

*(Rendered with `@mermaid-js/mermaid-cli@12.0.0`, PDF-mirroring neutral/strict config: 645.5×1083 px, 82.4% fit, visually verified.)*

### 6.2 Store Resolution Without Relying on Ephemeral `agent.workspace_dir`

One critical reliability trap to avoid: an agent's ephemeral workspace (`sase_27`) may already be cleaned up (e.g. a finished or dismissed/archived agent), or may be `~` (home-mode agent), even though the bead lives in the project's canonical bead store!

Therefore, **separate the two paths explicitly**:

- **Bead store mutation directory (`store_workspace`):** Resolve from `canonical_beads_dir_for_project(project_key)` (just like `_stranded_resolve_actions.py:381-387` already does!) — or fall back to `owning_beads_dir(bead_id, cwd=...)` when the bead's project prefix differs from `agent.project_file` (cross-project agents!). Pass `bead_context` / `cwd=beads_dir.parent` to `bead_store_mutation`.
- **Attachment `@<path>` completion directory (`attachment_cwd`):** Prefer `agent.workspace_dir` (if non-empty and an existing directory), else `store_workspace`, else `Path.cwd()`.

### 6.3 Rust Core Backend Boundary (`decisions:rust-core-required`)

Applying the `AGENTS.md` §1.3 litmus test:
- **Already in `sase-core`:** `AgentMetaWire.bead_id`, `CompactIndexRecord.bead_id`, bead note event mutations, bead change ledger, unread-change queries.
- **Stays in Python (`sase`):** Process signaling / monitor lane locking (`interrupt_monitor`, `interrupt_for_note` — side-effectful host orchestration), node-to-bead TUI view resolution, `BeadNoteModal`, keymaps, footer, cache invalidation.
- **Result:** **0 commits in `sase-core`**, no `sase-core-revision.txt` ratchet needed. *(Note: if `sase_gateway` / mobile ever exposes "add note + interrupt from an agent card", that would be a separate follow-up adding a gateway route.)*

### 6.4 `tui_perf.md` Compliance Checklist

- **Rule 1 (Never block the event loop):** Target detection for footer/palette (`resolve_agent_note_target`) is strictly O(1) in-memory (reads `agent.phase_bead_id`, `agent.bead_id`, `agent.epic_bead_id`, `agent.created_epic_ids`, session container/members, and `cached_bead_display`). Issue loading, `note_delivery_outlook`, `interrupt_choice`, attachment hashing (`author_note_attachments`), `bead_store_mutation`, and `interrupt_for_note` all run off-thread (`asyncio.to_thread` / `run_worker(..., thread=True)` / `_submit_session_worker`).
- **Rule 2 (Off the pump):** Modal's initial off-thread probe uses `self.run_worker(...)` (already in `BeadNoteModal.on_mount`), never an async `call_later` / `set_timer` callback.
- **Rule 3 (Durable/tracked user operations):** Both `bead-note` and `bead-interrupt` submit through `_submit_session_worker` with shared dedup keys (`beads:note:{project}:{bead_id}`, `beads:interrupt:{project}:{bead_id}`), so quit-impact tracking and proc visibility work identically across tabs.
- **Rule 4 (Re-capture UI state after `await`):** In `on_complete`, re-query `#agent-detail-panel` and `#artifacts-beads-pane` defensively and re-check the currently selected agent before triggering a repaint.
- **Rule 8 (No disk stat on render/keypress):** Zero filesystem reads on `j/k` or footer rebuilds; `@<path>` Tab completion inside `_BeadNoteTextArea` remains one bounded `os.scandir` (`_COMPLETION_SCAN_LIMIT = 500`) with zero subprocesses or locks.

### 6.5 Concrete File-Level Implementation Map

| Layer | Files to Touch | Responsibility |
|---|---|---|
| **1. Data model (`Agent.bead_id`)** | `src/sase/ace/tui/models/_agent_state_plan.py`<br>`src/sase/ace/tui/models/_loaders/_meta_enrichment_wire.py`<br>`src/sase/ace/tui/models/_loaders/_meta_enrichment_filesystem_impl.py`<br>`src/sase/ace/tui/models/_loaders/_compact_meta_enrichment.py`<br>`src/sase/ace/tui/models/_agent_status_agent_session_planner.py`<br>`src/sase/ace/tui/_bead_touches_merge.py` | Preserve `bead_id` from `AgentMetaWire` / `agent_meta.json` / `CompactIndexRecord` onto `Agent`; propagate in `copy_missing_plan_metadata`; include in `own_bead_ids_for_agent`. |
| **2. Outlook helper** | `src/sase/bead/changes/outlook.py` | Expose read-only `note_delivery_outlook(issue) -> NoteDeliveryOutlook` (reusing `_bead_agent_outlooks([issue])`) so `BeadNoteModal` can render pre-save delivery status without duplicating logic. |
| **3. Shared TUI note service & cache invalidation** | `src/sase/ace/tui/actions/_bead_note_service.py` *(new)*<br>`src/sase/ace/tui/actions/_artifacts_beads_mutations.py`<br>`src/sase/ace/tui/actions/_artifacts_beads_common.py`<br>`src/sase/ace/tui/models/_agent_associated_plan_cache.py`<br>`src/sase/ace/tui/models/agent_bead.py` | Pane-agnostic `open_bead_note_flow(...)` + `submit_bead_note(...)` + `submit_bead_interrupt(...)`; targeted per-bead cache invalidation across `_PLAN_ASSOCIATION_CACHE`, `_plan_enrichment_peek`, `_BEAD_DISPLAY_CACHE`, active `DetailHeaderSummary`, mounted `ArtifactsBeadsPane`, and Agents refresh on interrupt. |
| **4. Upgraded `BeadNoteModal`** | `src/sase/ace/tui/modals/bead_note_modal.py`<br>`src/sase/ace/tui/styles.tcss` | Bead glyph + title subtitle; live `#bead-note-outlook` row; styled interrupt checkbox (amber accent + `"Add & stop monitor  Ctrl+S"` button when checked, Rich-styled command name without raw backticks); modal-local `action_toggle_audience` (fixes Gap 2!); CSS rules for `.bead-modal-hint`, `.bead-modal-error`, `.bead-modal-subtitle`, `#bead-note-outlook`, `#bead-note-interrupt.-armed`. |
| **5. Agents-tab resolver & action** | `src/sase/ace/tui/actions/agents/_bead_note.py` *(new)*<br>`src/sase/ace/tui/actions/agents/_core.py` (mixin wiring) | Pure in-memory `resolve_agent_note_target(agent)` covering all node kinds (phase, task/bound, lander, session container, monitor turn, gate turn, clan container, remote, archive); `action_agents_add_bead_note()` with `AgentActionChooserModal` only for multi-epic authors. |
| **6. Keymaps, availability, footer, palette, help, docs, footprint** | `src/sase/default_config.yml` + `src/sase/config/sase.schema.json`<br>`src/sase/ace/tui/bindings.py` + `keymaps/{app_keymaps,metadata,registry_app}.py`<br>`src/sase/ace/tui/_app_action_availability_{agents,artifacts}.py`<br>`src/sase/ace/tui/widgets/_keybinding_bindings_agents.py` + `_display_detail_footer.py`<br>`src/sase/ace/tui/commands/{_app_metadata_actions,_availability_agents}.py`<br>`src/sase/ace/tui/modals/help_modal/agents_main_sections.py`<br>`src/sase/footprint/catalog.jsonl`<br>`docs/reference/tui/keymaps.md`, `docs/reference/work-units/bead-changes.md` | Wire `agents_add_bead_note: "b"`; add missing `rebase` Patches-tab guard; allowlist `b` and optional `N` contextual duplicates; surface `b bead note` in conditional footer (including monitor/gate/clan branches!); register palette command, help row, and footprint catalog entry. |
| **7. Tests & visual goldens** | Unit tests for `resolve_agent_note_target`, `Agent.bead_id` loading, modal `Ctrl+T` on Agents tab, outlook strip rendering, armed checkbox button label, cache invalidation, and end-to-end Agents-tab note + monitor interrupt (`AcePage`); PNG snapshots for Agents-tab `BeadNoteModal` (waiting monitor armed + active LLM turn) and updated `bead_note_modal_interrupt_120x40.png`. | Proves zero regression on `Artifacts → Beads`, zero `j/k` I/O regression, and visual polish across 120×40 and 90×40 viewports. |

### 6.6 Optional Phase 2 Delight (Explicitly Deferred to Keep v1 Tight)

Once v1 ships cleanly, one small follow-up would elevate the Agents-tab bead loop from great to unforgettable:

- **Show `BeadDelivery` (`Saved` / `Shown` / `Read 18:26` / `Too late`) next to notes in the Agents tab's `BEAD` lane** (`src/sase/ace/tui/widgets/prompt_panel/_agent_bead_section.py`), mirroring `Artifacts → Beads` (`beads_note_body.py`). Today, after you add a note from the Agents tab, you see your note text in the `BEAD` lane — adding the subtle delivery badge right beside each note lets you *watch* the agent pick up and read your note live without ever leaving the Agents tab.

---

## 7. Recommended Solution & Decision Checkpoints

### Recommended Solution

Implement the **v1 unified Agents-tab Bead Note flow** as designed above:

1. **Keymap:** `b` (`ace.keymaps.app.agents_add_bead_note: "b"`), conditional footer `b bead note`, with `Ctrl+R` (interrupt monitor) and `Ctrl+T` (attachment audience, fixed modal-locally) inside `BeadNoteModal`. Keep `N` on `edit_agent_tribe` and keep `Enter` focused exclusively on urgent/blocking actions.
2. **Target Resolution:** Plumb `Agent.bead_id` from `sase-core` into the TUI model first, then resolve every node kind (`phase_bead_id` → `bead_id` → session container/turns → clan root → confirmed name/created epic) in O(1) memory, explicitly supporting **monitor turns** and **gate turns** so `l` → `b` → `Ctrl+R` → `Ctrl+S` works seamlessly on a running monitor.
3. **Interrupt Semantics & Honest UX:** Reuse `interrupt_choice` / `interrupt_for_note` verbatim (`sase bead note -i` logic, opt-in / unchecked by default), and upgrade `BeadNoteModal` with a **bead title header**, **fixed hint/error CSS**, an **amber armed-interrupt state + dynamic `Add & stop monitor` CTA**, and a **live 1-line Delivery Outlook strip** so every agent state (monitoring, working LLM turn, gate, remote, epic launch, finished) communicates honestly before the user hits `Ctrl+S`.
4. **Shared Service & Instant Refresh:** Extract `_bead_note_service.py` so Beads (`N`) and Agents (`b`) share one authoring, two-worker write/interrupt, and cross-tab cache-invalidation pipeline — zero `sase-core` changes, zero stale 60-second caches.

### Two Quick Decision Checkpoints for Bryan

Everything else is unambiguous from the codebase; only two taste calls merit a quick nod before planning:

1. **Keymap confirmation (`b` vs `,n` vs reclaiming `N`):** Our recommendation is **`b`** (1 unshifted keypress, clean conditional footer `b bead note`, zero churn to `N` = `edit_agent_tribe`). Pick **`,n`** only if you strongly want to reserve bare `b` for a future multi-verb bead mode; pick **reclaiming `N`** only if you're willing to relocate `edit_agent_tribe` for 100% cross-tab parity with `Artifacts → Beads`.
2. **Agents Archive behavior:** Our recommendation is **allow `b` in Agents Archive** (since the note mutates the live bead store, not the read-only archive, and the outlook line explicitly says *"Agent has already finished — saved to bead only"*). Say so if you prefer Archive to stay strictly mutation-free (`b` guarded alongside `x`/`N`/`w`).
