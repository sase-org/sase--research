# Showing Running Agent Models in the Capacity Panel

## Executive Summary

Adding each running agent's model to the Capacity Inspector (`Leader + l`, `CAPACITY · <machine>`) is a **high-value, low-risk, zero-extra-I/O improvement** — provided we tighten the design around five real semantic and visual constraints uncovered in the codebase:

1. **Non-LLM turns must never show an inherited parent model as a running model.** `verify monitor`, `wait monitor`, and `gate` rows copy their starter's `model`, `llm_provider`, and `reasoning_effort` into their own `agent_meta.json` solely so a later follow-up turn can inherit them. Displaying `agent_meta.model` blindly would falsely paint shell verification commands (such as `sase-1w8.2--mon` in the screencast) as burning LLM quota.
2. **Replace the redundant `kind` column with a unified `Model / Role` column and data-driven clamped column widths.** Bolting a 6th column onto the current `mark / name(40) / kind(16) / note / age(8)` layout crushes `note` to ~5 cells at 120×40 (destroying `QUEUED` blockers and `rider` notes). Instead, letting LLM rows display `<emoji> <model>[@<effort>]` in provider hues while non-LLM turns keep `⚙ verify monitor` / `⚙ wait monitor` / `⋔ gate` eliminates the noisy wall of repeated cyan `worker` / `waiter` labels and actually **increases** space for `QUEUED` blockers.
3. **Carry model fields on `MachineCapacityRecordInputs` and `MachineCapacityView`, not on `RunnerCapacityRequestWire` or by side-joining TUI roster rows.** The Rust `capacity_only=True` scan already fully hydrates `agent_meta` and `running` markers for every retained record; `_record_inputs()` simply drops them today. Forwarding them through `MachineCapacityRecordInputs` → `MachineCapacityView` keeps admission's `#[serde(deny_unknown_fields)]` wire clean, preserves zero-I/O rendering, automatically propagates changes through `_capacity_report_visible_signature`, and lights up the TUI modal, `sase agent load`, `sase agent load -j` / `y copy JSON`, and the `cap` chip hover tooltip from one authoritative source.
4. **Expand scope intentionally beyond charged rows.** Show active models on `USING CAPACITY` and `RUNNING AT ZERO WEIGHT` (LLM workers and LLM riders), show **recessive/planned models** on `QUEUED` rows (where `waiter` was pure noise), show full untruncated provenance (`PROVIDER(model) @ effort ← @alias`) in the 3-line detail strip across all widths, and degrade gracefully on 80-column narrow panes instead of vanishing completely.
5. **Fix two visual traps up front.** Give `#capacity-inspector-options > .option-list--option-highlighted` a translucent tint (matching `#agents-list`) so provider hues (`Muse` sky blue, `Agy` indigo, `Codex` mint, dim `@effort`) stay legible under the selection bar, and select dark- vs light-theme-appropriate provider foregrounds rather than assuming dark `$surface`. Do **not** rainbow-color the top capacity gauge by provider; keep the gauge dedicated to capacity pressure and selection tracking.

---

## 1. Context from the Screencast (`20261201_175454.mp4`)

The 5.2-second silent screencast captures `sase tui` (`v0.19.0+441.g5c1291d83`) on `athena` (150-col max-width modal, ~138 usable option cells). Before `Leader + l` opens the inspector:

- **Top-right operational context** shows five provider quota meters with emoji badges (`70% 6d16h`, `63% 4d1h`, `79% 5d16h`, `38% 2d14h`, `91% 5d1h`), active overrides (`@large@xhigh 20d3h`, `CLAUDE soft 20d3h`), the capacity chip (`△athena cap 8/8*`), and the calm launch default (`model: gpt-6-astra@xhigh`).
- **The Agents list** behind the modal uses provider emojis (`🦋`, `🤖`, `🚀`, `🪐`, `🎭`) so provider mix is immediately scannable there.
- **Pressing `l` (`capacity inspector`)** opens `CAPACITY · athena` at `8 / 8 units in use · 0 free`:
  - `USING CAPACITY` (8 units · 8 agents): seven `worker` rows (`bob-cli-s9.15.1.1--plan` at `1h00m`, `sase-1w8.3`, `bob-cli-su.4`, `tailnet-2g.4`, `sase-1w8.1--1`, `bob-cli-s9.16.1.1`, `bob-cli-s9.14.1.1--3`) and one `verify monitor` row (`sase-1w8.2--mon`, note `inherited`).
  - `QUEUED` (2 waiting): `#1 bob-cli-sd.9.1.3` (`waiter`, `needs 1 · 0 free · budget 8 · blocked by capacity`, `2m`) and `#2 liu` (`waiter`, `needs 1 · 0 free · budget 5 · blocked by capacity`, `26m`).
  - `NOT RUNNING` (holds nothing · 34 live · 300 inactive): collapsed `34 waiting to start`, `264 not live`, and `36 not agent records`.
  - **Detail strip**: `bob-cli-s9.15.1.1--plan · worker · bob-cli` / `charges 1 unit (default weight) · running 1h00m, since 2026-12-01 21:53 UTC` / `claim held alone · Enter jumps to this agent`.

Two visual facts jump off the screen in the recording:
1. **Zero model or provider visibility anywhere in the modal.** Even though the user opened the inspector while running a `CLAUDE soft` override and `@large@xhigh` override at 8/8 full capacity with 5 provider usage meters right above it, the modal cannot answer *"which providers and models are burning these 8 slots, and which one is sitting at `#1` in the queue?"*
2. **Severe horizontal imbalance.** `render_capacity_row()` (`src/sase/ace/tui/modals/_capacity_inspector_render.py:230-250`) reserves a fixed `name_cap = 40` (wasting 17+ blank cells after the longest 23-char name `bob-cli-s9.15.1.1--plan`), then spends `kind_width = 16` repeating bright cyan `worker` seven times and `waiter` twice, followed by ~60 blank cells of empty `note` on five of the eight charged rows.

---

## 2. Critique of the Plan & Justified Requirement Adjustments

### Is This a Good Idea?

**Yes — unequivocally.** Capacity saturation and model/provider routing are two halves of the same operational decision in SASE:
- When `cap 8/8*` is full and a provider quota meter is climbing (or a soft disable / alias override is active), you need to see whether slots are occupied by heavy `opus@xhigh` / `gpt-6-astra@xhigh` planners, fast `sonnet` / `gpt-6-luna` workers, or non-LLM `verify monitor` verification runs.
- Because the capacity scanner already reads full `agent_meta.json` and `running.json` for every retained record, surfacing models incurs **zero additional disk I/O, zero extra lock contention, and zero new polling**.
- Every capacity surface shares one view model (`src/sase/core/runner_slots/_capacity_view.py`), so one clean data change upgrades the TUI modal, `sase agent load`, `sase agent load -j` / `y copy JSON`, and the `cap` chip hover tooltip together.

### Adjustments to the Requirements (Explicitly Called Out)

Implementing the literal request (*"show the model of the agent that is running that corresponds with each row"*) without adjustments would introduce **one serious semantic lie**, **one layout regression**, and **several missed high-value surfaces**. Below are the seven concrete adjustments recommended:

| # | Original Assumption | Recommended Adjustment | Why It Is Justified |
|---|---|---|---|
| **1** | Show the agent's model on every row in the capacity panel | **Suppress running-model display on non-LLM turns (`verify monitor`, `wait monitor`, `gate`, `not_agent_record`)**; show their system role (`⚙ verify monitor`, `⚙ wait monitor`, `⋔ gate`) instead | `create_monitor_member()` (`src/sase/monitor/member.py:66-70`) and `create_gate_turn_member()` (`src/sase/gate_turn/member.py:67-78`) copy parent `model`/`llm_provider`/`reasoning_effort` into `agent_meta.json` via `create_followup_artifacts()` (`src/sase/axe/run_agent_helpers_artifacts.py:262-288`) solely for future follow-up inheritance. Rust's `sase_core::agent_models::summarize_agent_models` (`crates/sase_core/src/agent_models.rs:53-56`) explicitly skips `Monitor`/`Gate` rows for this exact reason. |
| **2** | Infer non-LLM vs worker from `row.kind` | **Determine LLM-bearing status from `turn_kind` / `turn_role`, and fix the latent `_holding_kind` bug** | `_holding_kind()` (`src/sase/core/runner_slots/_capacity_view_rows.py:242-246`) currently returns `"wait monitor"` for *any* `weight_source == "explicit_zero"` record, even a user-authored `%q(w=0)` LLM worker! Checking `turn_kind == "monitor"` before `"wait monitor"` fixes that misclassification and ensures `%q(w=0)` workers display their model. |
| **3** | Running rows only | **Also show reserved/planned models on `QUEUED` rows (recessive styling), active models on `RUNNING AT ZERO WEIGHT` LLM workers & LLM riders, full provenance in the 3-line detail strip, and model columns/fields in `sase agent load`, `-j` / `y copy JSON`, and `cap` tooltip** | `extract_directives_and_write_meta()` (`src/sase/axe/run_agent_directives_flow.py:330-370`) resolves and writes `model`/`llm_provider`/`reasoning_effort`/`model_alias` *before* runner-slot queueing. Showing queued models in a visually dimmer treatment answers *"what is waiting next?"* at zero width cost (replacing the redundant `waiter` label) while remaining honest that a queued reservation can still re-resolve at admission if a provider is disabled while parked. |
| **4** | Add a model column alongside `kind` | **Unify `kind` and `model` into one `Model / Role` column and use data-driven clamped column widths** | Adding a 6th column at 120×40 (~105 option cells) leaves `note` with ~5 cells, obliterating `QUEUED` blockers (`needs 1 · 0 free · budget 8 · blocked by capacity`) and `rider` notes (`shares <holder>'s claim`). Unifying the column + tightening `name_width` to actual max name length (clamped) *recovers* space: at 120×40, `note` grows from 31 cells today to ~37 cells while showing full models. Rare `parallel member` moves a `parallel` tag into `note` (and stays full in the detail strip). |
| **5** | Narrow-width fallback can match current `kind` drop | **Keep a compact model token (`<emoji> <model>`, omitting `@effort`) on narrow `< 88`-cell terminals for running rows; always show full model in detail strip** | Today `width < 96` drops `kind` completely (`_capacity_inspector_render.py:230-232`). Dropping the model completely in an 80-col split pane hides the feature right when needed. On narrow panes, running rows keep compact `<emoji> <model>`, `QUEUED` rows prioritize blocker text (with optional leading 2-cell provider emoji or detail-strip model), and the 3-line detail strip always shows the untruncated `PROVIDER(model) @ effort ← @alias`. |
| **6** | Visual styling only inside row text | **Add a translucent selection-bar tint in `styles.tcss` and light-theme-safe provider foregrounds** | `#capacity-inspector-options` currently inherits Textual's opaque solid blue highlight bar, crushing contrast for Muse (`#8CC4FF`), Agy (`#A99CF5`), and dim `@effort` spans. `#agents-list` already solved this with `background: #0062FF 30%`. Likewise, `provider_palette.py`'s `model_style` is lifted 40% toward white for dark themes and washes out on light themes (`dark=False`). |
| **7** | Consider coloring gauge segments by provider | **Explicitly keep the top capacity gauge dedicated to capacity pressure + selection highlight** | Provider-coloring `[████████]` gauge cells collides with `$primary` blue selection highlighting (Muse/Agy/Grok hues match blue) and destroys instant red/orange/yellow/green capacity-pressure readability. If an at-a-glance provider mix is wanted, place a compact optional count chip in the `USING CAPACITY` section header instead (Phase 2 / opt-in). |

---

## 3. Data Architecture & Reliability Analysis

### 3.1 Why the Data Is Already There (Zero Extra I/O)

Tracing the full pipeline proves that model metadata is already scanned and cached in memory today:

1. **Rust capacity scan (`sase-core/crates/sase_core/src/agent_scan/scanner.rs:158-174, 414-468`)**:
   - `RUNNER_SLOT_SCAN_OPTIONS` (`src/sase/core/runner_slots/_scan.py:21-27`) calls `scan_agent_artifacts(..., only_workflow_dirs=("ace-run",), include_done_markers=False, capacity_only=True)`.
   - While markerless terminal records are skipped via compact `CAPACITY_META_FIELDS` and `.capacity_scan_cache_v2.json` (`capacity_cache.rs:17-24`), **every retained candidate** (all running, queued, waiting, pending-question/gate, and closure-retained records) is hydrated by `scan_artifact_dir(...)` into a full `AgentArtifactRecordWire`.
   - `AgentMetaWire` (`src/sase/core/agent_scan_wire_markers.py:211-216`) already carries:
     - `model: str | None`
     - `llm_provider: str | None`
     - `reasoning_effort: str | None`
     - `model_alias: str | None`
     - `model_alias_trail: list[str]`, `model_alias_origin: str | None`
   - `RunningMarkerWire` (`agent_scan_wire_markers.py:338-339`) also carries `model: str | None` and `llm_provider: str | None` (home-mode fallback).
2. **Host-wide scan cache (`src/sase/core/runner_slots/_scan_cache.py`)**:
   - `runner_slots.scan.json` serializes and deserializes the full `AgentArtifactRecordWire` records (`agent_scan_wire_to_json_dict` / `agent_artifact_records_from_dicts`), so cached scans **already contain** all model fields on disk and in the mtime-keyed `_parsed_scan_cache`.
3. **Where the fields are currently dropped (`src/sase/core/runner_slots/_machine_capacity.py:39-50, 310-325`)**:
   - `_record_inputs(record)` extracts only `artifact_dir`, `turn_kind`, `turn_role`, `monitor_id`, `slot_requested_at`, `authored_queue_capacity`, and `run_started_at` into `MachineCapacityRecordInputs`, discarding `model`, `llm_provider`, `reasoning_effort`, and `model_alias`.

### 3.2 Architecture Alternatives & the Rust Core Boundary

We evaluated three architectural options against SASE's governing decisions (`decisions:rust-core-required`, `decisions:size-alias-effort-ladder`, `decisions:project-labels-never-keys`) and `tui_perf.md`:

#### Option A (Recommended): Extend `MachineCapacityRecordInputs` + Shared `MachineCapacityView` (Python)
- Add normalized recorded model fields to `MachineCapacityRecordInputs` (`model`, `llm_provider`, `reasoning_effort`, `model_alias`) and project a typed, pure-data `CapacityModelInfo` (or flat fields) onto `CapacityHoldingRow`, `CapacityRiderRow`, `CapacityQueuedRow`, plus a `record_models: Mapping[str, CapacityModelInfo]` lookup (or per-member metadata) for expanded `NOT RUNNING` / `NEEDS ATTENTION` detail strips.
- **Rust Core Boundary check (`decisions:rust-core-required`):**
  - Why *not* put model fields on `RunnerCapacityRecordWire` / `RunnerCapacityAccountingWire` in `sase-core` today?
    1. `RunnerCapacityRecordWire` and `RunnerCapacityAccountingWire` (`crates/sase_core/src/runner_capacity/wire.rs:32-106, 204-222`) are marked `#[serde(deny_unknown_fields)]` and serve the **lock-held admission hot path** (`runner_slots.lock`). Admission policy never inspects model/provider; carrying display strings through admission bloats every waiter poll and forces a coordinated two-repo change + `sase-core-revision.txt` ratchet + minor-window compatibility handling (because released `sase` accepts any core in its minor window).
    2. `MachineCapacityRecordInputs` is *already* the established carrier for display fields that admission math does not echo (`turn_kind`, `turn_role`, `monitor_id`, `run_started_at`, `authored_queue_capacity`).
    3. We verified `crates/sase_gateway/src/contract.rs` and `wire.rs`: the fleet/mobile HTTP gateway does **not** currently expose a capacity-inspector endpoint (only `occupied_runner_slots: u64`). Today, **all** capacity-inspector frontends (`sase tui`, `sase agent load`, `sase agent load -j`, `cap` chip tooltip) consume Python's `MachineCapacityReport` + `capacity_view()`.
    4. **Reopen trigger:** The moment a non-Python frontend (e.g., mobile/web gateway) needs a capacity inspector view, the entire `capacity_view` projection (verdicts, tiers, `turn_kind`, `run_started_at`, and model identity) should move into `sase_core` together as one domain module.
  - **Semantic parity with Rust `sase_core::agent_models`:** Mirror `recorded_identity()` (`crates/sase_core/src/agent_models.rs:73-121`) exactly: trim strings, reject empty or unresolved `@alias` model values, strip redundant `<provider>/` prefix when `llm_provider` is set, recover `provider` from legacy `provider/model` only when `llm_provider` is absent, and **never re-resolve aliases or provider defaults at render time**.

#### Option B (Rejected for Now): Extend `sase_core::runner_capacity` Wire Schema
- Adds `model`, `llm_provider`, `reasoning_effort`, `model_alias` to `RunnerCapacityRecordWire` and echoes them in `RunnerCapacityAccountingWire` / `RunnerCapacityWaiterWire`.
- **Why rejected:** Requires bumping or versioning `RUNNER_CAPACITY_POLICY_SCHEMA_VERSION` (`#[serde(deny_unknown_fields)]`), slows lock-held admission serialization with display-only fields, requires two-repo coordination for zero immediate cross-frontend gain, and still leaves other presentation fields (`run_started_at`, `monitor_id`, `turn_kind`) in `MachineCapacityRecordInputs` unless the entire view model is migrated.

#### Option C (Strongly Rejected): Side-Join the TUI's In-Memory `self._agents` Roster Inside `CapacityInspectorModal`
- Look up `artifact_dir` against the Agents tab's loaded `Agent` list inside the modal.
- **Why strongly rejected:**
  1. Violates the Capacity Inspector's foundational invariant (*"The report is authoritative; this panel does no I/O"* and never estimates from visible/filtered roster rows — `self._agents` may be filtered by a search query, scoped to a single tab, or mid-refresh, causing rows in the capacity panel to randomly lose models!).
  2. Fails to update `sase agent load`, `sase agent load -j`, `y copy JSON`, and `AgentLoadIndicator` tooltips.
  3. Introduces dual-source drift between `MachineCapacityReport` and the TUI roster.

### 3.3 Reliability & Edge-Case Matrix

Every edge case below was traced directly against runner and TUI code:

| Edge Case | What Happens on Disk / in Code | Required Design Behavior |
|---|---|---|
| **Normal running worker** | `build_agent_meta()` writes `model`, `llm_provider`, `reasoning_effort`, `model_alias` at launch (`run_agent_directive_metadata_build.py:84-95`). | Show `<emoji> <model>[@<effort>]` in provider hue; full `PROVIDER(model) @ effort ← @alias` in detail strip. |
| **`verify monitor` / `wait monitor` / `gate`** | `create_followup_artifacts()` copies parent's `model`/`llm_provider`/`reasoning_effort` into `agent_meta.json` (`run_agent_helpers_artifacts.py:262-288`) for future follow-up inheritance; `turn_kind` is `"monitor"` or `"gate"`. | **Never** treat as an LLM model on the row. Show `⚙ verify monitor` / `⚙ wait monitor` / `⋔ gate` in role styling. In detail strip, keep role clear (optionally note `follow-up model: ...` only if explicitly labeled as follow-up, never running). |
| **User `%q(w=0)` LLM worker** | `queue_weight=0.0`, `queue_weight_explicit=True`, `turn_kind=None`. Currently mislabeled `"wait monitor"` by `_holding_kind()`! | Fix `_holding_kind()` so only `turn_kind == "monitor"` becomes `"wait monitor"`; `%q(w=0)` LLM worker renders its real model in `RUNNING AT ZERO WEIGHT` with note `explicit zero weight`. |
| **Serial `rider` (`riding_claim`)** | Live member sharing holder's claim; may be an LLM turn OR a monitor/gate turn. | Apply the same `turn_kind`/`turn_role` check. LLM riders show their model; monitor/gate riders show `⚙ verify monitor` / `⋔ gate`. |
| **`QUEUED` waiter** | `resolve_launch_model_selection()` reserves and writes `model`/`llm_provider`/`reasoning_effort`/`model_alias` before queueing (`run_agent_directives_flow.py:330-370`). If a provider is disabled while parked, `resolve_prompt_step_launch_selection()` re-resolves at admission and calls `update_root_agent_meta_from_launch()` (`workflow_executor_steps_prompt.py:148-158`). | Show planned/reserved model on the `QUEUED` row in **recessive/dim provider styling** (distinguishing planned from executing); detail strip labels it `planned: PROVIDER(model) @ effort ← @alias` (or `queued model`). Automatically updates once admitted and reconciled. |
| **In-process retry fallback (`SASE_MODEL_OVERRIDE`)** | `run_agent_exec_retry.py:550` sets `SASE_MODEL_OVERRIDE` and writes `retry_state.json`. On the retry invocation, anonymous workflows call `update_root_agent_meta_from_launch()` (`workflow_executor_steps_prompt.py:154`) → `update_meta_fields()` → `update_agent_artifact_index_for_marker_mutation()` → `_notify_runner_slot_state_changed()` (`agent_artifact_index_lifecycle_mutations.py:128`), bumping `runner_slots.token`. | `agent_meta.json` updates mid-run and bumps `runner_slots.token`. Because `_capacity_report_visible_signature()` (`_auto_refresh_capacity.py:54`) already freezes `report.record_inputs`, the TUI detects the model change automatically on the next rescan. *(Honest limit: display rescans are rate-limited to `DISPLAY_RESCAN_INTERVAL_SECONDS = 120.0` unless an admission lock holder refreshes `runner_slots.scan.json` or the user runs `sase agent load -r`; the header's existing `⟳ records changed · rescanning` indicator already surfaces this.)* |
| **Named multi-step workflows** | `workflow_executor_steps_prompt.py:148` guards `update_root_agent_meta_from_launch` with `if self.workflow.is_anonymous_workflow:`, and `RUNNER_SLOT_SCAN_OPTIONS` omits `prompt_step_*.json`. | Displays the workflow run's launch model from `agent_meta.json` (matching `sase agent list`). Document as a known boundary; do not add `prompt_step_*.json` scanning to the hot capacity scan. |
| **Home-mode / legacy `running.json`-only records** | `agent_meta.model` may be `None` while `record.running.model` / `record.running.llm_provider` is populated (`agent_scan_wire_markers.py:338-339`). | Fall back from `record.agent_meta` to `record.running` inside `_record_inputs()`. |
| **Legacy `"claude/opus"` packed in `model`, or duplicate `"claude"` + `"claude/opus"`, or unresolved `"@large"`** | Seen in older records (explicitly tested in `crates/sase_core/src/agent_models.rs:166-194`). | Normalize in `_record_inputs()` / `capacity_view()` using the exact `recorded_identity()` rules: strip duplicate `provider/`, split `provider/model` only when `llm_provider` is missing, treat `@...` or whitespace as `None` (never re-resolve aliases!). |
| **Unknown/missing model** | Legacy/corrupt metadata or minimal unit-test fixtures with no model. | Render dim `—` in the model slot (honest absence; never guess the ambient launch default!). Detail strip still shows `name · kind · project`. |
| **Third-party provider without emoji badge** | `provider_emoji_badge(provider)` returns `None`, while `provider_style_for(provider)` derives a palette from `llm_cli_status_color` (`provider_palette.py:203-222`). | Render `provider/model[@effort]` (keeping provider visible without an emoji) in the derived provider hue. |
| **Antigravity (`agy`) models** | Effort is baked into the model slug (`gemini-4-neon-xhigh`, `gemini-3.8-flash-high`), so `reasoning_effort` is `None` (`decisions:size-alias-effort-ladder`). | Naturally renders `🪐 gemini-4-neon-xhigh` with no redundant `@effort` suffix. |
| **UI-thread performance (`tui_perf.md` Rules 1 & 8)** | `provider_style_for()` calls `_plugin_primary_color()` → `_llm_metadata_payload()`, whose cold first call walks pluggy entry points (`registry.py:106-125`). `format_model_directive_label()` calls `model_alias_names()` and `resolve_model_provider()`. | **Never** call `resolve_model_provider()` or `model_alias_names()` on the render path. Warm `_llm_metadata_payload()` off-thread (already warmed by `LaunchContextSource` and cheap to ensure in `_build_machine_capacity_report`), or read a cached provider-color lookup that degrades to `PROVIDER_FALLBACK_STYLES` without triggering cold plugin discovery on the UI thread. |

---

## 4. Visual & UX Design

### 4.1 Rejecting `short_model_name()` and Designing the Model Token

SASE's existing `short_model_name()` (`src/sase/ace/tui/widgets/_agent_list_helpers.py:10-29`) is **unsuitable** for the capacity panel:
- `gpt-6-astra`, `gpt-6.1-sol`, `gpt-6-luna`, `gpt-5.6-sol`, and `gpt-5.3-codex-spark` all collapse to `"gpt"`.
- `grok-4.7` and `grok-4.6` both collapse to `"grok"`.
- `gemini-4-neon-xhigh` and `gemini-4-neon-high` both collapse to `"neon"`.
- `muse-spark-1.3` and `muse-spark-1.2` both collapse to `"muse"`.

Similarly, `short_aliases` from `models.yml` (`gpt61sol`, `neon4x`, `spark13c`) are optimized for `%model` typing, not instant visual recognition, and do not exist for every model.

Instead, align directly with **two idioms the user already sees on screen** in `frame_01.png`:
1. **Row cell (compact, scannable, two-tone)**: `<emoji> <model>[@<effort>]`
   - Leading provider emoji from `provider_badges.py` (`🎭`, `🤖`, `🚀`, `🪐`, `🦋`, `🐼`, `🐙`, `🧪`) — 2 cells + 1 space = 3 cells — matching both the Agents list and the top-right Usage Windows bar. Visually accessible without relying on hue alone.
   - Normalized concrete model slug (`gpt-6-astra`, `opus`, `grok-4.7`, `gemini-4-neon-xhigh`, `muse-wonder-1.0`) in `provider_text_palette(provider).subject_style` (dark theme) or a darker contrast-safe provider shade (`style.secondary_style` / `style.name_style` without bold) on light themes.
   - Optional `@<effort>` (`@xhigh`, `@high`, `@medium`, `@low`, spelled verbatim as in the top bar's `gpt-6-astra@xhigh`) in `palette.detail_style` (recessive dim tint from the same hue family, mirroring `build_calm_default_pill()` in `_override_pill.py:119-141`).
   - **Queued (`QUEUED`) rows**: render `<emoji> <model>[@<effort>]` using `palette.detail_style` (recessive tint for both model and effort) so actively burning rows pop vividly while parked rows stay visually subordinate.
   - **Non-LLM rows**: render SASE's established turn glyphs and cyan role label — `⚙ verify monitor`, `⚙ wait monitor`, `⋔ gate` (using `MONITOR_GLYPH = "⚙"` from `sase/monitor_state.py:15` and `GATE_GLYPH = "⋔"` from `sase/gate_turn/state.py:19`, with the glyph in its accent `#FFAF5F` / `#0BCDEC` or unified `cyan` so non-LLM rows are unmistakable at a glance).
   - **Overflow fitting when a model exceeds `model_width`** (e.g., 35-cell `🦋 muse-spark-1.3-contributor@xhigh` inside a 26-cell cap):
     1. If `<badge> <model>@<effort>` fits → render verbatim (covers >90% of real models in `models.yml`: `🎭 opus@high` [12], `🎭 sonnet@xhigh` [15], `🚀 grok-4.7@xhigh` [17], `🤖 gpt-6-astra@xhigh` [20], `🪐 gemini-4-neon-xhigh` [22], `🦋 muse-wonder-1.0@xhigh` [24], `🪐 gemini-4-hydrogen-xhigh` [26]).
     2. Else if `<badge> <model>` fits without `@<effort>` (on narrow panes or borderline lengths) → drop `@<effort>` on the row (still shown in full in the detail strip).
     3. Else → `middle_truncate(model, remaining_cells)` so both family prefix and variant/effort suffix stay visible (e.g., `🦋 muse-spark-1…ntributor` or `🪐 claude-opus…thinking`), using `rich.cells.cell_len` throughout.

2. **3-line detail strip (lossless, full provenance)**:
   - Reuses the canonical `PROVIDER(model) @ <effort> ← @<alias>` visual language (`src/sase/llm_provider/model_label.py` / `provider_model_text` in `model_alias_styles.py`, using the consistent `provider_palette.py` hues so Codex isn't chartreuse `#87FF00` in one place and emerald `#10A37F` in another!).
   - Shown on **line 1** of the detail strip alongside identity (`bob-cli-s9.15.1.1--plan · worker · bob-cli · CODEX(gpt-6-astra) @ xhigh ← @large`), or with `planned:` prefix for `QUEUED` rows (`bob-cli-sd.9.1.3 · bob-cli · planned CODEX(gpt-6.1-sol) @ xhigh ← @large`).
   - For non-LLM rows (`verify monitor`, `wait monitor`, `gate`), line 1 stays crisp (`sase-1w8.2--mon · verify monitor · sase`) with **no running model**; if `monitor_next_model` / inherited model is worth noting at all, it stays off line 1 or is explicitly labeled `no LLM (verify monitor)`.

### 4.2 Column Layout, Data-Driven Widths, and Three-Tier Responsive Breakpoints

Today `render_capacity_row()` uses fixed caps (`name_cap = 40`, `kind_width = 16`). Computing **two shared column widths once per view** inside `build_capacity_options()` keeps every row aligned to vertical rails while eliminating dead whitespace:

| Breakpoint (`option_width`) | `mark` | `name` (data-driven, clamped) | `model / role` (data-driven, clamped) | `note` | `age` |
|---|---|---|---|---|---|
| **Wide** (`width >= 116`, e.g., 150-col modal ≈ 138 cells) | `4` | `clamp(max_name, 18, 34)` | `clamp(max_model, 16, 28)` (`<emoji> <model>[@<effort>]`) | remainder (~65–72 cells) | `8` |
| **Standard** (`88 <= width < 116`, e.g., 120×40 ≈ 105 cells) | `4` | `clamp(max_name, 16, 26)` | `clamp(max_model, 14, 24)` (`<emoji> <model>[@<effort>]`) | remainder (~35–42 cells; **+6 vs today!**) | `8` |
| **Narrow** (`width < 88`, e.g., 80×32 ≈ 66 cells) | `4` | `clamp(max_name, 12, 20)` | **Running/zero rows**: `clamp(max_compact_model, 12, 18)` (`<emoji> <model>`, no `@effort`; `⚙ verify`, `⚙ wait`, `⋔ gate`). **Queued rows**: omitted (or 2-cell provider emoji prefix only) so blocker text keeps priority! | remainder (~14–18 cells on running; ~32 cells on queued) | `6`–`7` |

**Group rows (`NOT RUNNING`):** Collapsed rows (`▸ 34 waiting to start`) have no model. Letting their member-preview text start at the `model / role` column boundary (instead of leaving 24 blank spaces!) preserves clean vertical alignment with row content above while showing ~24 extra characters of waiting/inactive member names.

**Parallel members:** Because `parallel member` is an LLM worker, its `model / role` cell shows its model, and `"parallel"` prepends to `note` (e.g., `parallel · explicit weight`), while the detail strip still reads `<name> · parallel member · <project>`.

### 4.3 Concrete Terminal Mockups

#### Wide (~138 cells — matching the user's screencast `frame_03.png`)
```text
USING CAPACITY ───────────────────────────────────────────────────────────── 8 units · 8 agents
▰1  bob-cli-s9.15.1.1--plan   🤖 gpt-6-astra@xhigh                                        1h00m
▰1  sase-1w8.3                🎭 opus@high                                                  23m
▰1  bob-cli-su.4              🦋 muse-wonder-1.0@xhigh                                       9m
▰1  tailnet-2g.4              🚀 grok-4.7@xhigh                                              9m
▰1  sase-1w8.2--mon           ⚙ verify monitor          inherited                            7m
▰1  sase-1w8.1--1             🪐 gemini-4-neon-xhigh    explicit weight                      3m
▰1  bob-cli-s9.16.1.1         🤖 gpt-6.1-sol@xhigh                                           3m
▰1  bob-cli-s9.14.1.1--3      🎭 sonnet@xhigh           explicit weight                      1m
QUEUED ────────────────────────────────────────────────────────────────────────────── 2 waiting
#1  bob-cli-sd.9.1.3          🤖 gpt-6.1-sol@xhigh      needs 1 · 0 free · budget 8 · b…     2m
#2  liu                       🎭 opus@high              needs 1 · 0 free · budget 5 · b…    26m
NOT RUNNING ────────────────────────────────────────────── holds nothing · 34 live · 300 inactive
▸   34 waiting to start       bob-cli-s9.14.1.2, bob-cli-s9.14.1.3, bob-cli-s9.14.1.4, bob-cl…
▸   264 not live              05h, 05i, 0nt.f0.f0.1--gate, 0nt.f0.f0.1--plan, 0nt.f0.f0.2--ga…
▸   36 not agent records      20260812125020, 20260815143332, 20260818114220, 20260819110502,…
───────────────────────────────────────────────────────────────────────────────────────────────
bob-cli-s9.15.1.1--plan · worker · bob-cli · CODEX(gpt-6-astra) @ xhigh ← @large
charges 1 unit (default weight) · running 1h00m, since 2026-12-01 21:53 UTC
claim held alone · Enter jumps to this agent
```
*(Note: at 138 cells, `note` has ~70 cells, so `needs 1 · 0 free · budget 8 · blocked by capacity` [49 chars] renders completely untruncated!)*

#### Standard (~105 cells — matching visual test `capacity_inspector_busy_120x40.png`)
```text
USING CAPACITY ───────────────────────────────────────────────────── 8 units · 7 agents
▰2  sase-1oa.4                  🤖 gpt-6-astra@xhigh     explicit weight          3h12m
▰1  sase-1nf.14.1.2             🎭 opus@high                                      2h01m
▰1  bob-cli-an.6.6…6.6.6.6.land 🪐 gemini-4-neon-xhigh                              50m
▰1  sase-1lou.5.1.3             ⚙ verify monitor         inherited · +1 rider       18m
▰1  sase-1nf.14.1.3             🚀 grok-4.7@xhigh                                   12m
▰1  sase-1nf.14.1.4             🦋 muse-wonder-1.0@xhigh                             6m
▰1  sase-1nf.14.1.5             🎭 sonnet@xhigh                                      4m
QUEUED ────────────────────────────────────────────────────────────────────── 2 waiting
#1  sase-1nf.15                 🤖 gpt-6.1-sol@xhigh     needs 1 · 0 free · bud…     4m
#2  sase-1oc.2                  🎭 opus@high             held by sase-1ob            1m
RUNNING AT ZERO WEIGHT ─────────────────────────────────────────────────────── 2 agents
▰0  sase-1n6.10--mon            ⚙ wait monitor           explicit zero weight     1h15m
⇢   sase-1lou.2                 🎭 sonnet@high           shares sase-1lou.5.1.3…      —
```
Compare with today's `capacity_inspector_busy_120x40.png`: every running and queued model is immediately visible in provider color, `verify monitor` and `wait monitor` stand out cleanly as non-LLM system turns, and `note` actually has *more* breathing room than before.

#### Narrow (~66 cells — matching visual test `capacity_inspector_busy_80x32.png`)
```text
USING CAPACITY ───────────────────────────────── 8 units · 7 agents
▰2  sase-1oa.4          🤖 gpt-6-astra     explicit weig…  3h12m
▰1  sase-1nf.14.1.2     🎭 opus                            2h01m
▰1  bob-cli-an…6.6.land 🪐 gemini-4-neon…                    50m
▰1  sase-1lou.5.1.3     ⚙ verify           inherited · …     18m
QUEUED ────────────────────────────────────────────────── 2 waiting
#1  sase-1nf.15         🤖 needs 1 · 0 free · budget 8 · …    4m
#2  sase-1oc.2          🎭 held by sase-1ob                   1m
```
On narrow panes, running rows preserve `<emoji> <model>` without crashing into `age`, `QUEUED` rows keep the provider emoji + full blocker text, and highlighting any row shows the complete untruncated `PROVIDER(model) @ effort ← @alias` in the detail strip.

### 4.4 Selection Highlight & Light/Dark Theme Contrast

In `src/sase/ace/tui/styles.tcss` (around line 11315), add:
```css
CapacityInspectorModal #capacity-inspector-options > .option-list--option-highlighted {
    background: $primary 25%;
}
```
This matches `#agents-list > .option-list--option-highlighted` (`styles.tcss:769-771`), eliminating the opaque blue wash that otherwise degrades Muse (`#8CC4FF`), Agy (`#A99CF5`), cyan (`verify monitor`), and dim `@effort` spans when a row is selected.

For theme polarity (`dark = self._current_dark_theme()`):
- **Dark themes (`dark=True`)**: use `provider_text_palette(provider)` (`style.model_style` for model name, `style.dim_style` for `@effort` and queued rows).
- **Light themes (`dark=False`)**: use `style.secondary_style` (darker saturated brand hue, e.g., `#D75F00` Claude, `#0E8F70` Codex, `#00A0AD` Grok, `#5B4FD0` Agy, `#1877F2` Muse) for the model name and `dim <secondary>` for `@effort` so bright pastels (`#FFE08A`, `#8CC4FF`) remain crisp on light backgrounds.

### 4.5 Companion Surfaces (Kept in Sync via Shared `capacity_view`)

1. **`sase agent load` CLI (`src/sase/agents/cli_load.py`)**:
   - Add a `MODEL` column to `_charged_table()` (`UNITS | NAME | MODEL | KIND | RUNNING | NOTE`) and `_queued_text()` (`# | NAME | MODEL | REQUESTS | WAITING | BLOCKER`), and include the model inline on LLM rows in `_zero_weight_text()`. Because Rich `Table` auto-sizes columns cleanly and CLI users often grep/pipe output, keeping both `MODEL` (showing `—` on monitors/gates) and `KIND` in the CLI table preserves full backward compatibility with existing `sase agent load` output expectations (`test_agent_load_cli.py`).
2. **`sase agent load -j` and TUI `y copy JSON` (`_machine_capacity.py:115-126`)**:
   - Emit additive fields on each `record_inputs` object: `"model"`, `"llm_provider"`, `"reasoning_effort"`, `"model_alias"` (normalized or raw-plus-nullable; additive so existing JSON consumers keep working).
3. **`AgentLoadIndicator` hover tooltip (`src/sase/ace/tui/widgets/agent_load_indicator.py:278-294`)**:
   - In `_view_holder_lines(view)`, show `• bob-cli-s9.15.1.1--plan (gpt-6-astra@xhigh): 1` for LLM holders and `• sase-1w8.2--mon (verify monitor): 1` for non-LLM holders.

### 4.6 Optional Phase-2 Polish: Active Provider Mix Chip

In wide mode (`width >= 104`), when `len(view.charged) >= 2` and at least one holder has a resolved provider, we can optionally prepend a compact provider count breakdown to the `USING CAPACITY` section header's right-aligned summary — e.g.:
```text
USING CAPACITY ────────────────────────────────── 🤖3 🎭2 🪐1 🚀1 ⚙1 · 8 units · 8 agents
```
*(Ordered by count descending, then provider name; counting agents rather than fractional units, or omitted when any charged row has `weight != 1` to avoid units-vs-agents ambiguity.)* Keeping this clearly scoped as a small optional enhancement lets the core row + detail + CLI change ship cleanly first if Bryan prefers a quieter section rule.

---

## 5. Recommended Implementation Blueprint

### Phase 1: Core Data Carrier & View Model (Pure Stdlib, Zero Extra I/O)

1. **`src/sase/core/runner_slots/_machine_capacity.py`**:
   - Extend `MachineCapacityRecordInputs` with optional trailing fields (default `None` for test backward compatibility):
     - `model: str | None = None`
     - `llm_provider: str | None = None`
     - `reasoning_effort: str | None = None`
     - `model_alias: str | None = None`
   - In `_record_inputs(record)`: read from `record.agent_meta` with fallback to `record.running` for `model` and `llm_provider`.
   - In `machine_capacity_report_to_json_dict(report)`: include the four additive keys in each `record_inputs` dict.
   - *(No change needed in `_auto_refresh_capacity.py` — `_capacity_report_visible_signature` already freezes `report.record_inputs`!)*

2. **`src/sase/core/runner_slots/_capacity_view.py` & `_capacity_view_rows.py`**:
   - Add a small pure dataclass `CapacityModelInfo(provider: str | None, model: str, reasoning_effort: str | None = None, model_alias: str | None = None)` (or flat optional fields) to `CapacityHoldingRow`, `CapacityRiderRow`, and `CapacityQueuedRow`, plus `record_models: Mapping[str, CapacityModelInfo]` on `MachineCapacityView` (for expanded `NOT RUNNING` / `NEEDS ATTENTION` detail strips without inflating group tuples).
   - Add a pure helper `_recorded_row_model(record: MachineCapacityRecordInputs | None) -> CapacityModelInfo | None`:
     - Return `None` immediately when `turn_kind in {"monitor", "gate"}` or `turn_role in {"monitor", "gate"}` (honest non-LLM exclusion, matching `sase_core::agent_models`).
     - Normalize `(llm_provider, model)` with the exact rules from `sase_core::agent_models::recorded_identity` (trim, reject empty or `@...`, deduplicate `provider/` prefix, split `provider/model` only if `llm_provider` is `None`).
   - Fix `_holding_kind()` (`_capacity_view_rows.py:242-246`): check `turn_kind == "monitor"` before returning `"wait monitor"` so a `%q(w=0)` LLM worker has `kind == "worker"` (not `"wait monitor"`) and keeps its model.

### Phase 2: Shared Textual-Free Model Formatting + TUI Inspector Polish

3. **Shared pure-Rich capacity model formatter** (e.g., `src/sase/ace/tui/modals/_capacity_inspector_model.py` or a Textual-free module importable by both TUI and CLI):
   - `render_capacity_model_cell(row_or_model, *, role_kind, width, dark, compact, queued) -> Text`:
     - Non-LLM turn (`verify monitor`, `wait monitor`, `gate`): renders `⚙ verify monitor` / `⚙ wait monitor` / `⋔ gate` (shortened to `⚙ verify` / `⚙ wait` / `⋔ gate` when `compact=True`).
     - LLM turn with `CapacityModelInfo`: renders `<emoji> <model>[@<effort>]` (or `provider/model[@effort]` when no emoji badge exists) using theme-aware provider colors (`provider_palette.py`), with `dim`/recessive styling for `queued=True`, omitting `@effort` when `compact=True`, and middle-truncating the model slug with `rich.cells.cell_len` only when it exceeds `width`.
     - LLM turn with `model_info is None`: renders dim `—`.
   - `render_detail_model_badge(model_info, *, dark, planned=False) -> Text`:
     - Renders full untruncated `PROVIDER(model) @ effort ← @alias` (with `planned ` prefix for `QUEUED` rows) using `provider_palette.py` hues and `append_effort_suffix` / `_append_model_alias_provenance` semantics — never calling `resolve_model_provider()` or re-resolving aliases!
   - Guard against cold plugin discovery on the UI thread by warming provider metadata off-thread in `_build_machine_capacity_report()` (or reading cached colors with fallback to `PROVIDER_FALLBACK_STYLES`).

4. **`src/sase/ace/tui/modals/capacity_inspector_options.py`, `_capacity_inspector_render.py`, `capacity_inspector_screen.py`, and `styles.tcss`**:
   - Compute shared data-driven `(name_width, model_width)` once per `build_capacity_options()` call across all visible rows for the active breakpoint (`wide >= 116`, `standard >= 88`, `narrow < 88`).
   - Replace `kind` with the styled `Text` `model_cell` in `render_capacity_row()`, move `parallel` into `note` for `parallel member` rows, and let collapsed `NOT RUNNING` group previews start at the `model / role` column rail.
   - Pass `dark=self._current_dark_theme()` into `build_capacity_options()` and `render_detail()` (which already re-runs on `_theme_changed()`).
   - Append the full `render_detail_model_badge(...)` to line 1 of `render_detail()` for `holder`, `zero`, `rider`, `queued`, and live `member` rows.
   - Add `#capacity-inspector-options > .option-list--option-highlighted { background: $primary 25%; }` in `styles.tcss`.

### Phase 3: Companion Surfaces, Tests, Visual Goldens, and Docs

5. **CLI & Tooltip parity**:
   - `src/sase/agents/cli_load.py`: add `MODEL` column to `_charged_table()` and `_queued_text()`, and inline model on LLM rows in `_zero_weight_text()`.
   - `src/sase/ace/tui/widgets/agent_load_indicator.py`: show compact model (instead of `(worker)`) in `_view_holder_lines()`.
6. **Tests & Visual Snapshots**:
   - Extend `tests/_runner_slots_helpers.py:_record()` with optional `model`, `llm_provider`, `reasoning_effort`, `model_alias`, and `running_model` kwargs (all defaulting to `None`).
   - Add unit tests in `tests/test_machine_capacity_report.py` and `tests/test_capacity_view.py` covering:
     - Monitor/gate inherited-model suppression (critical regression test!).
     - `%q(w=0)` LLM worker vs `-w 0` wait monitor distinction.
     - Legacy `"claude/opus"`, duplicate `"claude"` + `"claude/opus"`, unresolved `"@large"`, `running.json` fallback, unknown provider, and `None` model.
     - JSON serialization parity (`sase agent load -j` == TUI `y copy JSON`).
   - Add render tests in `tests/ace/tui/modals/test_capacity_inspector_render.py` covering wide (138), standard (105), and narrow (66) widths, Unicode emoji `cell_len` alignment, long model middle-truncation (`muse-spark-1.3-contributor@xhigh`), dark vs light theme contrast, and detail-strip full provenance.
   - Populate realistic diverse models (Codex, Claude, Agy, Grok, Muse, plus a `verify monitor` and `wait monitor`) in `tests/ace/tui/visual/_capacity_inspector_fixtures.py` and re-capture the PNG visual snapshots (`capacity_inspector_busy_120x40.png`, `capacity_inspector_busy_80x32.png`, etc.) to visually verify alignment, color harmony, and selection contrast.
   - Update `docs/reference/runner-slots.md` and `docs/reference/cli/agent.md` to document the new `MODEL` column and JSON fields.

---

## 6. Summary Recommendation

Adopt **Option A (extend `MachineCapacityRecordInputs` → `MachineCapacityView`)** paired with the **unified `Model / Role` column**, **data-driven clamped column widths**, **strict non-LLM turn suppression**, **translucent selection-bar styling**, and **full-provenance detail strip**. This gives Bryan an intuitive, zero-I/O, visually cohesive Capacity Inspector (plus matching `sase agent load` CLI, JSON, and tooltip output) that directly connects running/queued capacity slots to provider usage and model overrides — without cluttering the layout, misleading on monitor turns, or touching admission's lock-held Rust wire.
