# Showing the running agent's model in the capacity panel

- Swarm: 5-researcher swarm, this report is `__mus`.
- Question: show the model of the running agent behind each row of the
  capacity panel — intuitive, reliable, and beautiful.
- Scope read: the "capacity panel" is the `CAPACITY · <machine>` capacity
  inspector modal (opened with `l` in the screencast
  `~/tmp/screencasts/20261201_175454.mp4`, ~5 s clip: Agents tab → `l` →
  `CAPACITY · athena` modal with `USING CAPACITY` / `QUEUED` sections and a
  three-line detail strip), plus its CLI twin `sase agent load`, which renders
  the same shared view model. Both read `MachineCapacityView` from
  `src/sase/core/runner_slots/_capacity_view.py`, projected by
  `src/sase/core/runner_slots/_capacity_view_rows.py` and rendered by
  `src/sase/agents/cli_load.py` (CLI) and
  `src/sase/ace/tui/modals/capacity_inspector_screen.py` +
  `src/sase/ace/tui/modals/capacity_inspector_options.py` +
  `src/sase/ace/tui/modals/_capacity_inspector_render.py` (TUI).

## What the screencast shows

- Frame 1: Agents tab, `bas athena`, 8 running.
- Frames 2–5: `CAPACITY · athena` modal, `8 / 8 units in use`, gauge fully
  occupied, `USING CAPACITY — 8 units · 8 agents`. Each charged row is
  `mark name kind note age`, e.g. `▰1 bob-cli-15.1.3.1--plan worker … 1000m`,
  kinds `worker` / `verify monitor` / `parallel member`, notes
  `inherited` / `explicit weight` / `budget N` / `+N riders`. Below:
  `QUEUED — 2 waiting` (`needs 1.0 · 0 free · budget 8 · blocked by
  capacity`), `NOT RUNNING — 34 waiting to start · 36 not agent records`,
  and the detail strip
  `bob-cli-9.19.1.1--plan · worker · charges 1 unit (default weight) ·
  running …`.
- The `Keystrokes:` subtitle stream is a single `l` — the whole panel is one
  modal over live state. Nothing in the panel today names the model.

## Is this a good idea?

Yes, with scope adjustments. The capacity panel answers "what is eating my
budget"; the model answers "what kind of work and cost is eating it"
(seven `opus` workers blocked by one `haiku` waiter reads differently from
the reverse). It also unblocks the two questions users actually ask next:
"which expensive model do I kill first" and "is this queue stuck behind a
slow/large-tier run". The cost is horizontal space in the widest modal and
one more field to keep truthful — both manageable (see recommendation).

Critiques and risks:

- Space is the real constraint. The modal container caps at
  `max-width: 150` (`src/sase/ace/tui/styles.tcss`,
  `CapacityInspectorModal #capacity-inspector-container`), and
  `render_capacity_row()` already budgets
  `mark(4) + name(≤40) + kind(16) + note(flex) + age(8)` with a `wide >= 96`
  breakpoint. A model cell must steal ~14–18 cells from `name`/`kind`, not
  from the flexible `note`.
- A wrong model is worse than none. Model data can be missing (old records,
  non-agent rows, monitors/procs with no LLM, gate turns) or stale (scan
  changed since report: `scan_current`, `CAPACITY_REPORT_STALE_AFTER_SECONDS
  = 25.0`). The design must show an explicit unknown state, never a guess.
- Do not turn the panel into a second Models tab. One short cell per row plus
  full provenance in the detail strip is enough; effort (`@ high`), alias
  trails, and fallback history stay in the detail/JSON, not the row.

## Requirement adjustments (justified)

1. **Cover QUEUED, zero-weight, and riders too, not only USING.** A waiter
   blocked behind capacity is exactly where "which model is waiting" matters
   (`needs 1.0 · budget 8 · blocked by capacity` gains its meaning from the
   model). Riders are distinct agents with their own models — show the
   rider's own model, never the holder's. "Not running" aggregate groups stay
   model-free (they are counts, not agents).
2. **Queued rows show the *requested* model, labelled as such.** A queued
   agent has a resolved launch model but no running process yet; the detail
   line should read `requests … · wants CLAUDE(sonnet)` rather than implying
   it is running.
3. **Unknown is a first-class state.** Missing/unresolvable model renders as
   dim `—` in the cell and `model unknown` in the detail/JSON (`null` in
   `-j`), with the same "never counted as free" honesty as the existing
   `▱?` unknown-capacity convention
   (`docs/reference/tui/agent-row-glyphs.md`).
4. **Keep the `kind` column.** Replacing `worker`/`verify monitor`/`parallel
   member` with the model destroys claim-kind information the panel was built
   to show. Shrink `name_cap`/`kind` instead (concrete numbers below).

## Evidence: the data already exists, the plumbing does not

- Agent identity already carries model + provider. `AgentListEntry` has
  `model`, `provider`, `provider_badge`
  (`src/sase/integrations/_agent_list_entry_models.py`), resolved with the
  fallback chain `record → agent_meta.json → done.json` in
  `src/sase/integrations/_agent_list_entry_build.py`
  (`agent.model or meta.model or done.model`, same for `llm_provider`).
  Scan wires carry `model`, `llm_provider`, `model_alias`
  (`src/sase/core/agent_scan_list_wire.py`,
  `src/sase/core/agent_scan_wire_markers.py`: `DoneMarkerWire`,
  `AgentMetaWire` with `model_alias_trail` / `model_alias_origin`).
- The capacity path drops all of it. `MachineCapacityRecordInputs` in
  `src/sase/core/runner_slots/_machine_capacity.py` passes only
  `artifact_dir, turn_kind, turn_role, monitor_id, slot_requested_at,
  authored_queue_capacity, run_started_at`; the Rust snapshot's
  `accounting`/`claims`/`waiters` maps are keyed by `artifact_dir` with no
  model echo. So `_holding_rows` / `_rider_rows` / `_queued_rows` in
  `_capacity_view_rows.py` cannot display a model today — the join key
  (`artifact_dir`) exists, the payload does not.
- Display convention already exists: `PROVIDER(model)` with provider theming
  via `provider_model_badge_markup()` / `provider_style_for()` in
  `src/sase/ace/tui/provider_styles.py`, short display model via
  `resolve_model_provider()`, and launch-alias provenance chips
  (`Model: CLAUDE(sonnet) ← @fast`, `… @ high ← @fast`) documented in
  `docs/reference/providers/models.md`. Reuse exactly this — no new emoji
  column (row emoji would fight the `▰N`/`▱`/`#N` mark language and the
  parked-amethyst queue tones).
- Both surfaces must change together: `MachineCapacityView` is the shared
  contract (`_capacity_view.py` docstring: CLI, `sase agent list`, and TUI
  agree). CLI tables live in `src/sase/agents/cli_load.py`
  (`_charged_table`, `_queued_text`, `_zero_weight_text`); TUI rows in
  `build_capacity_options()` + `render_capacity_row()` + `render_detail()`.
  `sase agent load -j` serializes via
  `machine_capacity_report_to_json_dict()` and must gain the same fields
  (stable JSON contract).
- Rust boundary: the snapshot shape is Rust-owned (`sase-core` repo;
  `docs/contribute/rust-backend.md`; Python facade
  `src/sase/core/runner_slots/_admission_snapshot.py`). The recommended path
  needs **no Rust change**: enrich Python-side by threading model fields
  through `MachineCapacityRecordInputs` (built from the already-loaded
  `AgentArtifactRecordWire` records in `_record_inputs()`), then joining in
  `_capacity_view_rows.py`. Only if reviewers insist the snapshot itself echo
  models does this need a `sase-core` wire change plus a
  `sase-core-revision.txt` bump — treat that as the fallback, not the plan.
- Perf constraint: this must add zero scan I/O. Join against the records the
  display scan already loaded (`collect_runner_slot_records` cache,
  rate-limited rescan path in `_machine_capacity.py`); never stat/glob per
  row in render paths (`sase/memory/tui_perf.md` rules 1, 7, 8, 10). Model
  alias resolution is memoized per config token today — reuse that, do not
  re-resolve per keystroke.

## Alternatives considered

| Option | Verdict |
|---|---|
| New `MODEL` column (CLI table + TUI row cell) | **Recommended** (below). |
| Append model to `note` / blocker text | Rejected: notes already carry weight/budget/rider facts and truncate first; mixes two fact kinds. |
| Replace `kind` with model | Rejected: loses `worker` vs `verify monitor` vs `parallel member`, the panel's core vocabulary. |
| Detail strip + `y` copy-JSON only, no row cell | Rejected as sole fix: undiscoverable; but do it anyway as the provenance half. |
| Provider-color row backgrounds | Rejected: fights verdict/tone colors (`ok/tight/full/over/blocked`, queue `ready/capacity/held/never_fits/deferred`) and accessibility. |
| Gauge segments labelled by model | Rejected: gauge cells are unit counts, not agent identities; highlight-by-owner already uses the accent. |

## Recommended solution

**Row cell: short `PROVIDER(model)`, text-only, provider-colored, middle-truncated.**

- Content per row: `CLAUDE(sonnet)`, `CODEX(gpt-6.1-sol)`, `GROK(grok-4)` —
  short display model from `resolve_model_provider()`, provider upper-cased,
  styled with `provider_style_for(provider)` (same as agent detail `Model:`
  field). Alias provenance (`← @fast`) and effort (`@ high`) stay out of the
  cell; they go in the detail strip and JSON.
- Unknown: dim `—`; non-agent rows (`not agent records` groups): no cell.
- TUI geometry (`_capacity_inspector_render.py::render_capacity_row`): add a
  `model` cell of 16 cells (`_take_cells`, middle-truncate to fit, e.g.
  `CODEX(gpt-6.1-…)`), keep `wide >= 96` breakpoint for `kind + model`;
  reduce `name_cap` 40 → 30 and `kind_width` 16 → 12 to fund it; below the
  breakpoint show model only in the detail strip (rows already collapse `kind`
  there). CLI (`cli_load.py::_charged_table`): add a `MODEL` column between
  `KIND` and `RUNNING`; queued table likewise between `REQUESTS` and
  `BLOCKER`.
- Detail strip (`render_detail()`): first line gains `· CLAUDE(sonnet)`;
  holder second line appends `· model CLAUDE(sonnet) ← @fast` when alias
  provenance exists; queued second line reads `wants CLAUDE(sonnet)`.
  `y` copy-JSON includes `model`, `llm_provider`, `model_alias_origin` per
  row.
- Data (`_machine_capacity.py` → `_capacity_view.py` →
  `_capacity_view_rows.py`): add `model`, `llm_provider`,
  `model_alias_origin` to `MachineCapacityRecordInputs` (sourced from the
  same `record.agent_meta` / `record.running` / `record.done` precedence the
  agent-list builder uses); add matching `model: str | None`,
  `provider: str | None` fields to `CapacityHoldingRow`,
  `CapacityRiderRow`, `CapacityQueuedRow`; fill in `_holding_rows`,
  `_rider_rows`, `_queued_rows` via the existing `inputs[artifact_dir]`
  map; sort order unchanged. Serialize the three fields in
  `machine_capacity_report_to_json_dict()`.
- Sorting/grouping unchanged; riders show their own model; serial-session
  holder shows the holder's current-turn model; monitors with no LLM show
  `—`.
- Tests + docs: extend `tests/test_capacity_view.py`,
  `tests/ace/tui/modals/test_capacity_inspector_render.py`,
  CLI snapshot tests, and one visual golden update via
  `just fix-tui-screenshots` (never hand-edit goldens); document the column
  in `docs/reference/runner-slots.md` and the Machines-page inspector
  section (`docs/reference/tui/machines-and-tools.md` mentions capacity only
  in passing — the inspector deserves its row-spec table there or beside
  `runner-slots.md`).

## Follow-ups worth filing (not part of this change)

- Session-container rows aggregating mixed models already have a convention
  (`expanded_session_model_summary` in
  `widgets/prompt_panel/_session_model_strip.py`); if holder rows later roll
  up sessions, reuse that strip rather than inventing `2 models` text.
- A `f` filter or `1/2` sort by model in the inspector is a natural second
  step once the cell exists; do not bundle it here.

## Bottom line

Approve the feature with the adjusted scope above: per-row short
`PROVIDER(model)` cell (USING + zero-weight + riders + QUEUED), explicit `—`
unknowns, full alias provenance in the detail strip and `-j` JSON, zero new
scan I/O via `record_inputs` enrichment, no Rust change on the primary path.
It makes the panel answer the question users ask while standing in front of
it — what exactly is burning my 8 units — without disturbing the mark/kind/
tone language that already works.
