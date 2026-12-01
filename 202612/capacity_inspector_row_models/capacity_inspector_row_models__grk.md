# Show the occupying agent's model on each capacity-inspector row

Researcher: `research.79.grk` (independent). Written 2026-12-01 from the
screencast `~/tmp/screencasts/20261201_175454.mp4`, the capacity inspector
render/view-model, `sase agent load`, agent-meta model fields, and the
Agents-tab identity/header model surfaces. I did not read peer swarm reports.

**Question.** What is the best way to show, on each capacity-inspector row,
the LLM model of the agent that occupies or waits for that row — and is the
feature a good idea?

**Short answer.** Yes. Put a provider-colored compact model slug on every
charged, queued, zero-weight, and rider row, and add a charged-unit mix to
the **Using capacity** header. Read the launch-recorded `agent_meta` model
fields through `MachineCapacityRecordInputs` into the shared `capacity_view`
so the TUI inspector and `sase agent load` stay identical. Keep the full
`PROVIDER(model) @ effort ← @alias` label in the three-line detail strip.
Leave the gauge on headroom colors. Skip folded not-running groups.

Governing decisions: `decisions:rust-core-required` (occupancy accounting
stays in the Rust snapshot; model identity is presentation already carried
on `agent_meta`), `decisions:project-labels-never-keys` (detail-strip
project labels already follow the display snapshot), and
`decisions:size-alias-effort-ladder` (the row shows the concrete model the
alias resolved to; alias provenance belongs in the detail strip).

---

## 1. What the screencast actually shows

File: `/home/bryan/tmp/screencasts/20261201_175454.mp4` (5.17 s, 548 KiB,
2560×1546). ACE build in the title bar: `sase tui (v0.19.0+441.g5c1291d3)`.
Keystroke stream: one `l` at 00:00.649, which is
`ace.keymaps.modes.leader_mode.keys.capacity_inspector` (`,l` on the Agents
tab).

At `00:00` the Agents tab is grouped by status. Eight Running-bucket rows
are live. The header launch-default pill reads `model: gpt-6-astra/xhigh`.
Five usage-window chips sit in the top-right (grok 70%, CLAUDE 63%, CLAUDE
79%, grok 30%, 91%). Those chips are provider *subscription* windows, not
runner slots.

At `00:01` the capacity inspector is open on machine `athena`:

```
8 / 8 units in use   0 free   updated 21s ago
■ Full — all 8 units in use
2 queued · next up #1 bob-cli-sd.9.1.3: needs 1 · 0 free · budget 8 · blocked by capacity
Limit 8 · ACE override for 79d (config 10)     8 running · 8 charged · 0 at 0
```

**Using capacity** lists eight holders. Each row is
`mark · name · kind · note · age`. Seven kinds are `worker`; one is
`verify monitor`. Notes are `inherited` or `explicit weight`. Ages run from
`1h00m` down to `1m`. The highlighted detail strip is:

```
bob-cli-s9.15.1--plan · worker · bob-cli
charges 1 unit (default weight) · running 1h00m, since 2026-12-01 21:53 UTC
claim held alone · Enter jumps to this agent
```

No model, provider, effort, or alias appears on any row, in the section
header, or in the detail strip. The occupying mix is invisible. The header
pill is the *next-launch default*, so it can disagree with every occupying
agent. That is the gap.

The inspector is already the right surface: keyboard-first, authoritative
(the panel does no I/O), shared with `sase agent load`, and the place Bryan
goes when the machine is full and a decision is needed (wait, jump, kill,
or raise the override).

---

## 2. Critique: is this a good idea?

Yes. I would build it, with the adjustments in §7.

Runner capacity and model identity are different scarce resources, and the
inspector currently answers only the first. When eight units are full, the
next question is *who* is sitting on them. Agent names encode clan and
turn, not provider. Kind is almost always `worker`. The Agents-tab list
already paints a provider emoji on some rows
(`provider_emoji_badge` in
`src/sase/ace/tui/widgets/_agent_list_render_agent_prefix.py`), but it does
not print a model slug, and the list is a different job (navigation, not
occupancy). The identity header's `model_value_text` is excellent and
already shared with `sase agent show` — it is just one selected agent at a
time.

The feature earns its keep in three concrete moments:

1. **Full machine, mixed swarm.** A research clan with grok, claude, muse,
   and agy members looks like eight anonymous workers. The inspector should
   make the mix scannable in one glance.
2. **Usage-window pressure.** The header chips can show grok at 70% while
   Claude Fable is at 79%. Mapping those chips onto occupying rows is a
   later enhancement; even without that mapping, seeing `grok-4.6` versus
   `opus` on the holder is enough to choose whom to interrupt.
3. **Queued waiters.** A waiter already has a launched model. Showing it
   tells you whether the next-up agent is the expensive one you care about.

The idea goes wrong if it pretends models consume runner units, if it
recolors the headroom gauge, if it joins the TUI roster, or if it dumps
`PROVIDER(model) @ xhigh ← @large` into a 14-cell column. Those are
design mistakes, not reasons to skip the feature.

---

## 3. What "model" must mean

Use the **launch-recorded identity** on the holder's `agent_meta.json`:

| Field | Role |
| --- | --- |
| `model` | Concrete model slug (`grok-4.6`, `opus`, `gpt-6-astra`) |
| `llm_provider` | Provider key (`grok`, `claude`, `codex`, `agy`, …) |
| `reasoning_effort` | Effective effort (`xhigh`, …), detail-strip only |
| `model_alias` | Launch alias (`large`), detail-strip only |

`AgentMetaWire` already carries all four
(`src/sase/core/agent_scan_wire_markers.py`). The capacity-only scan
already parses `agent_meta` for dirs that survive pruning
(`RUNNER_SLOT_SCAN_OPTIONS.capacity_only=True` in
`src/sase/core/runner_slots/_scan.py`). `_record_inputs` currently copies
`turn_kind`, `turn_role`, `monitor_id`, `slot_requested_at`,
`authored_queue_capacity`, and `run_started_at`, and drops the model
fields (`src/sase/core/runner_slots/_machine_capacity.py`).

That recorded identity is the same fact `model_value_text`
(`src/sase/llm_provider/model_label.py`) already renders as
`PROVIDER(model) @ <effort> ← @<alias>` on the identity header and
`sase agent show`. Alias provenance is a launch-time fact and must not be
re-resolved at render time.

Do **not** use:

- The header launch-default pill (`LLMOverrideIndicator`). That is what
  the *next* prompt will run, not what these eight holders ran.
- `short_model_name` in `_agent_list_helpers.py`. It returns the first
  hyphen segment, so `grok-4.6` and `grok-4.7` both collapse to `grok`.
- Live fallback overlay (`↻N▸opus` on Running rows). `agent_meta` has no
  `fallback_model`; a TUI-only overlay would drift from `sase agent load`.
- `summarize_agent_models` session strips. Those answer "which models did
  this session ever use?" A capacity row is one claim holder. Show that
  holder's recorded model. A verify monitor with no model leaves the cell
  blank.

Blank is the empty state. `?` already means unknown *charge* (`▱?`).
Reusing it for a missing model would look like invalid accounting.

---

## 4. Where the string should come from

`MachineCapacityRecordInputs` is documented as "per-record presentation
fields the Rust snapshot does not echo." That is the correct seam. Kind
already flows through it (`_holding_kind` reads `turn_kind` /
`turn_role`). Model should follow the same path.

```mermaid
---
title: "Where should a capacity row read its model?"
accTitle: "Capacity row model source"
accDescr: "Model identity stays on agent_meta, copies into Python record_inputs, and projects onto the shared capacity view that both the inspector and sase agent load render."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 240
---
flowchart TD
  META["`**agent_meta.json**<br/>model, provider, effort, alias`"]
  SCAN["`**Capacity-only scan**<br/>already parses agent_meta`"]
  RUST["`**Rust occupancy snapshot**<br/>claims, weights, waiters`"]
  INPUTS["`**record_inputs**<br/>presentation sidecar`"]
  VIEW["`**capacity_view rows**<br/>holding, queued, rider`"]
  TUI["`**TUI inspector**`"]
  CLI["`**sase agent load**`"]
  JOIN["`**Join TUI Agent objects**<br/>rejected`"]
  META --> SCAN
  SCAN --> RUST
  SCAN --> INPUTS
  RUST --> VIEW
  INPUTS --> VIEW
  VIEW ==> TUI
  VIEW ==> CLI
  JOIN -.->|"would drift from CLI<br/>and skip hidden rows"| TUI
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class META,SCAN,RUST focus
  class INPUTS,VIEW,TUI,CLI outcome
  class JOIN risk
  class JOIN proposed
```

**Figure 1.** Copy model fields from the scan's `agent_meta` into
`record_inputs`, then onto `capacity_view` rows. Both surfaces render the
same projection. Joining in-memory TUI `Agent` objects is rejected.

![Where should a capacity row read its model?](capacity_inspector_per_row_model__grk_source.svg)

Rendered size: 785.547 × 566 px; fit scale: 83.1%. Mermaid CLI 12.0.0.

This stays on the Python side of `decisions:rust-core-required`. Occupancy
(who charges, how much) is already a Rust snapshot. Model identity is a
recorded launch fact the scan already loaded. Putting it into the Rust
accounting snapshot would mix presentation into the claim ledger. A TUI
roster join would skip agents the list has folded, filtered, or not yet
loaded, and `sase agent load` has no roster to join.

`y` copies `sase agent load -j`. Add the new fields to
`machine_capacity_report_to_json_dict` `record_inputs` objects so the
clipboard payload matches the screen. Additive JSON is compatible; do not
remove existing keys.

---

## 5. How it should look

The inspector is already a dense, geometric table: `▰`/`▱` marks, cyan
kind, dim notes, right-aligned ages, a headroom-colored gauge that shares
the usage-window ten-step gradient
(`docs/reference/tui/agents-tab-grouping.md`). Beauty here is alignment
and restraint, not new glyphs.

### Row (the scan line)

Insert a dedicated **model column** between name and kind.

- **Wide** (`width >= 96`, today's kind breakpoint):
  `mark · name · model · kind · note · age`
- **Narrow** (`width < 96`):
  `mark · name · model · note · age`

Kind already drops at the narrow breakpoint
(`test_capacity_row_drops_kind_at_narrow_breakpoint`). Keep **model** at
that breakpoint. Kind is mostly `worker` or `waiter` (the section title
already says that). Model is the new information, and the 80×32 visual
(`capacity_inspector_busy_80x32`) is the layout that would otherwise hide
the whole feature.

Budget the new column at **14 cells** wide (12 when narrow). Steal from
`name_cap` (40 → 32 wide, 28 → 24 narrow) and shrink kind 16 → 12. Names
already middle-truncate (`bob-cli-an.6.6.6…6.6.land`); the detail strip
keeps the full name. Align the column so slugs form a vertical scan line,
the way kind and age already do
(`test_capacity_rows_align_kind_and_age_across_name_lengths`).

**Token.** Provider-colored model slug, same two-tone palette as the
session model strip (`provider_text_palette` /
`_session_model_strip.py`). Qualify with `provider/` only when two
providers share the slug. Truncate with the strip's middle-ellipsis helper
when the slug exceeds the column. Append the advisory marker glyph when
`model_advisory_for` is set (the identity header already does this). Skip
emoji badges: the inspector's language is `▰ ▱ # ▾ ⇢`, and double-width
emoji would break the column.

**Empty cell.** A monitor, gate, or rider with no recorded model leaves
the column blank. Do not write `—` unless every other empty numeric cell
in this modal already uses it (age on riders in the busy snapshot uses
`—` because duration is missing; model absence is different).

### Header mix (the glance)

Append a charged-unit mix to the **Using capacity** summary, provider
name in that provider's `name_style`:

```
USING CAPACITY ──────── 8 units · 8 agents · 5 GROK · 3 CLAUDE
```

Sum `charged_weight` per resolved provider, not row count, so a `▰2` grok
holder counts as two units. Integers when possible, matching
`format_capacity_number`. Omit providers with zero charge. Skip the mix
when every charged row has a blank model (the header stays as it is
today). This is the one-look answer to "what is occupying me?" before
anyone moves `j`/`k`.

### Detail strip (the confirmation)

Line 1 already does `name · kind · project`. Append the full
`model_value_text` value after kind:

```
bob-cli-s9.15.1--plan · worker · GROK(grok-4.6) @ xhigh ← @large · bob-cli
```

`model_value_text` is the established grammar. Reuse it. Effort and alias
belong here, where there is room. Project labels stay on
`project_display_name_for` (`decisions:project-labels-never-keys`).

### Gauge

Leave it. Selected-owner highlight already uses the modal accent
(`#87D7FF`). Recoloring used cells by provider would break the documented
contract that a given color means the same headroom on the cap chip, the
usage windows, and this gauge.

```mermaid
---
title: "How should a wide inspector row change?"
accTitle: "Today versus proposed capacity inspector row"
accDescr: "Today the wide row is mark, name, kind, note, and age. The proposal inserts a provider-colored model slug between name and kind, and adds a provider mix to the Using capacity header."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TB
  subgraph TODAY["Today"]
    direction TB
    TH["`**Header**<br/>8 units · 8 agents`"]
    TR["`**Row**<br/>mark name kind note age`"]
    TD["`**Detail**<br/>name · kind · project`"]
    TH --> TR --> TD
  end
  subgraph PROPOSED["Proposed"]
    direction TB
    PH["`**Header**<br/>8 units · 8 agents<br/>5 GROK · 3 CLAUDE`"]
    PR["`**Row**<br/>mark name model kind note age`"]
    PD["`**Detail**<br/>PROVIDER(model) @ effort`"]
    PH --> PR --> PD
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class TH,TR,TD muted
  class PH,PR,PD outcome
  style TODAY fill:none,stroke:#6B7280
  style PROPOSED fill:none,stroke:#2E7D4F
```

**Figure 2.** Today (right) has no model. The proposal (left) adds a
provider mix on the section header, a compact slug on the row, and the
full `PROVIDER(model) @ effort` label in the detail strip.

![How should a wide inspector row change?](capacity_inspector_per_row_model__grk_layout.svg)

Rendered size: 682.812 × 457 px; fit scale: 95.6%. Mermaid CLI 12.0.0.

### CLI

`sase agent load` already shares `capacity_view` and renders a Rich table
with columns `UNITS / NAME / KIND / RUNNING / NOTE`
(`src/sase/agents/cli_load.py`). Insert `MODEL` after `NAME`. Color the
cell with `model_value_text` (CLI already imports Rich; colored output is
required by `cli_rules.md`). The JSON form grows `record_inputs` fields
only.

---

## 6. Rejected alternatives

| Alternative | Why it loses |
| --- | --- |
| Detail-strip only | `j`/`k` through eight rows to learn the mix. The scan use case dies. |
| Header mix only | Names the mix, hides which row to jump to. |
| Replace kind with model | Loses `verify monitor` / `gate` / `rider` as a dedicated cyan column. Keep kind at wide widths. |
| Group **Using capacity** by provider | Hides weight-then-runtime occupancy order, which is the capacity question. |
| Recolor the gauge by provider | Breaks shared headroom color with the cap chip and usage windows. |
| Join TUI `Agent` objects by `artifact_dir` | Filtered/folded/unloaded rows vanish; CLI cannot follow; the modal's "this panel does no I/O" contract is the wrong place to grow a second source of truth. |
| Put model in the Rust occupancy snapshot | Accounting does not need it. `record_inputs` exists for this. |
| Emoji-only (`🚀` `🎭`) | Provider without model; collisions (grok vs xAI); double-width cells. |
| `short_model_name` | Collides `grok-4.6` / `grok-4.7`. |
| Show model on folded not-running groups | Those rows are counts (`34 waiting to start`). Expanding 36 `not agent records` into model cells is noise. |
| Agents-tab row model slugs as the *primary* fix | The list is already over-badged (`▰`, `wN`, `cN`, provider emoji, runtime). The inspector is the occupancy surface. List slugs can be a later, separate density experiment. |
| Correlate exhausted usage windows in v1 | Different domain (subscription windows vs runner slots). A later pass can dim or mark holders whose provider window is the one flashing red. Do not block v1 on that. |

---

## 7. Requirement adjustments

The original request is "show the model of the agent that is running that
corresponds with each row." I would tighten it as follows.

1. **Rows in scope.** Charged holders, queued waiters, zero-weight
   holders, and riders. Attention-section agent rows may show the slug
   too (they already call `_add_agent`). Folded not-running groups stay
   count rows. Expanded not-running members are optional and should wait
   for a follow-up; v1 can leave them nameless.
2. **Recorded launch model**, not live fallback, not session history, not
   the header default pill.
3. **Shared view-model**, TUI and CLI together. A TUI-only overlay is a
   defect.
4. **Two densities of the same fact.** Compact slug on the row; full
   `model_value_text` in the detail strip. Effort and alias never compete
   with name/kind/age.
5. **Narrow breakpoint keeps model and drops kind.** Reverse of a naive
   "drop the newest column first" rule.
6. **Charged-unit mix on Using capacity**, summed by provider.
7. **Gauge unchanged.**
8. **Blank when missing.** Verify monitors and gates often have no model.
   That is correct, not a data bug.
9. **No usage-window join in v1.** Call it out as follow-up.
10. **JSON grows additively** on `record_inputs`.

---

## 8. Implementation sketch

Stay in this repo's Python adapter. No `sase-core` occupancy change.

1. **`MachineCapacityRecordInputs`** — add `model`, `llm_provider`,
   `reasoning_effort`, `model_alias` (all `str | None`). Fill them in
   `_record_inputs` from `record.agent_meta`. Extend
   `machine_capacity_report_to_json_dict`.
2. **View rows** — add the same four fields (or a nested
   `AgentModelIdentity` plus effort/alias) to `CapacityHoldingRow`,
   `CapacityQueuedRow`, and `CapacityRiderRow`. Project in
   `_holding_rows`, `_queued_rows`, `_rider_rows`. Compute a
   `charged_provider_mix: tuple[tuple[str, float], ...]` on
   `MachineCapacityView` for the header.
3. **Render** — extend `render_capacity_row` with a `model: Text | str`
   column and the wide/narrow rules above. A small helper, sibling to
   `_session_model_strip._identity_label`, builds the compact slug from
   provider+model without importing Textual. `render_section_header`
   already takes a `summary` string; `build_capacity_options` composes
   the mix into it with Rich spans. `render_detail` appends
   `model_value_text(...)`.
4. **Options** — `capacity_inspector_options._add_agent` passes
   `row.model` / `row.llm_provider`. Queued rows use the waiter's
   recorded launch model. Riders use the rider's own meta, which may
   differ from the holder in a parallel session.
5. **CLI** — `MODEL` column in `_charged_table`; the same on queued and
   zero-weight listings.
6. **Fixtures** — `_record()` in `tests/_runner_slots_helpers.py` grows
   optional `model=` / `llm_provider=` kwargs so visual snapshots can
   show a mixed swarm (five grok, two claude, one blank monitor).
7. **Docs** — `docs/reference/tui/agents-tab-grouping.md` (Capacity
   inspector), `docs/reference/runner-slots.md` (What holds capacity),
   `docs/reference/cli/agent.md` (`sase agent load`). This is a new
   user-visible fact on an existing surface: update the Reference pages,
   no new Guide.

Performance (`tui_perf.md`): no disk I/O, no roster walk, no
`resolve_model_alias` on the render path (alias is already recorded).
Option rebuild on resize already happens; one extra padded column is
cheap. Do not resolve provider from the model slug inside
`render_capacity_row` if `llm_provider` is present.

---

## 9. Tests and visuals

Must change:

- `tests/ace/tui/modals/test_capacity_inspector_render.py` — column
  alignment with a model slug; narrow width keeps model and drops kind;
  blank model does not shift kind/age; mix summary formatting.
- View-model tests around `_capacity_view_rows.py` — fields copy from
  `record_inputs`; mix sums weights.
- `tests/ace/tui/modals/test_capacity_inspector_modal.py` — detail strip
  contains `model_value_text` output.
- CLI load tests — `MODEL` column present; JSON `record_inputs` grows.
- Visual PNG goldens (after `just fix-tui-screenshots` with the
  capacity-inspector selectors):
  `capacity_inspector_120x40`,
  `capacity_inspector_busy_120x40`,
  `capacity_inspector_over_limit_120x40`,
  `capacity_inspector_blocked_120x40`,
  `capacity_inspector_busy_80x32`.
  The busy fixture should use mixed providers so the mix header and
  column color are actually visible.

Pin time and host as the existing fixtures already do (`NOW` in
`tests/ace/tui/visual/_capacity_inspector_fixtures.py`). Prove
host-independence with the visual `--check` recipe in
`tui_screenshot.md` if goldens change.

---

## 10. Recommended solution

Build it as a **shared occupancy-view column**, not a TUI garnish.

- Source: `agent_meta.{model,llm_provider,reasoning_effort,model_alias}`
  via `MachineCapacityRecordInputs` → `capacity_view` rows.
- Surfaces: TUI inspector rows + detail strip, `sase agent load` table,
  additive JSON.
- Look: provider-colored 14-cell slug aligned between name and kind;
  charged-unit mix on **Using capacity**; full `model_value_text` in the
  detail strip; gauge untouched; blank when the holder has no model.
- Out of v1: not-running member models, usage-window correlation,
  Agents-tab list slugs, gauge recolor, Rust snapshot changes.

That is intuitive (the occupancy panel names its occupants), reliable
(one recorded fact, one view-model, two surfaces), and beautiful (a
vertical scan of provider color plus a one-line mix, in the visual
language the inspector already speaks).
