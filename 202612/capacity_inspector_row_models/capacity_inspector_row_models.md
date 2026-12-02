# Capacity inspector: show each row's model — consolidated research

> **Research query:** What is the best way to start showing, on each row of the capacity panel, the model of the running agent that row corresponds to, designed to be intuitive, reliable, and beautiful? Is this a good idea overall, would a different approach be better, and which requirement adjustments are justified (called out clearly)? End with a recommended solution.

![Infographic of the proposed capacity inspector design: a unified Model / Role column, truth rules for each row's identity, the reused capacity-scan data path, and the three-phase shipping order](capacity_inspector_row_models_infographic.png)

## Bottom line

**Build it.** [All five researchers and the lead agree](#is-this-a-good-idea): this is a high-value,
zero-new-I/O feature, provided it is treated as a [*truthfulness* feature](#truth-rules-and-edge-cases) rather than a
cosmetic one. The capacity inspector answers "what is holding my 8 units?"; the model is
the missing half of that answer — the cost/speed signal you need when deciding what to
kill, hold, or jump to while the machine is full. Every fact needed is already parsed by
the capacity-only scan and then dropped on the floor by `_record_inputs()`.

**Recommended solution in one paragraph.** Carry the four launch-recorded facts
(`model`, `llm_provider`, `reasoning_effort`, `model_alias`) from the scan's
`agent_meta` wire through `MachineCapacityRecordInputs` onto the shared
`capacity_view` rows, and render them as a **[unified Model / Role column](#unified-model-and-role-column)** that
replaces today's mostly-redundant `kind` column: LLM rows show a provider-colored
`model[@effort]` token (effort only when the provider honours it), non-LLM rows
(verify/wait monitors, gates) keep their role label and **never** show their inherited
model, queued rows show their reserved model in a recessive tint, and unknown models
render a dim `—`. Full `PROVIDER(model) @ effort ← @alias` provenance lives in the
3-line detail strip. The same projection feeds `sase agent load`, `-j` JSON, and the
`y` copy payload. [No Rust admission-wire change](#alternatives), no new polling, no render-path I/O.

Three real bugs surfaced during this research, all now filed: `sase-1w9`
(fractional-weight `▰0.25` rows overflow the fixed mark column), `sase-1wa`
(no-effort providers record an unhonoured default effort that surfaces as a false
`@ xhigh`), and `sase-1wb` (`_holding_kind` labels explicit-zero LLM workers
`wait monitor` before checking `turn_kind`). [The column work](#implementation-plan) should fix or build on all
three.

## What the screencast shows

All five researchers transcribed the 5.2 s recording consistently (two extracted frames;
details agree, so the lead did not re-extract). `sase tui v0.19.0+441` on athena; one
`l` keystroke opens `CAPACITY · athena` at `8 / 8 units in use · 0 free`. The
**USING CAPACITY** section lists eight rows of `mark · name · kind · note · age` —
seven kinds read `worker`, one `verify monitor` (`sase-1w8.2--mon`, note `inherited`).
**QUEUED** holds two waiters with blockers (`needs 1 · 0 free · budget 8 · blocked by
capacity`). **NOT RUNNING** groups stay collapsed counts. The highlighted row's 3-line
detail strip shows name/kind/project, charge, runtime, and claim facts.

Two observations drive the design:

1. **Nothing names a model or provider anywhere in the modal** — even though the top
   bar right above it shows five per-provider usage windows and the next-launch default
   pill (`model: gpt-6-astra@xhigh`, which can disagree with every occupying agent).
2. **The row grid wastes the exact space the feature needs.** At the modal's
   `max-width: 150` (~138 row cells), a fixed `name_cap = 40` leaves ~17 blank cells
   after the longest name, `kind_width = 16` repeats cyan `worker` seven times, and
   most notes are empty (verified in
   `src/sase/ace/tui/modals/_capacity_inspector_render.py:216-264`: fixed widths,
   `wide >= 96` breakpoint, kind dropped entirely below it).

Why the name cannot carry this information: on a machine shared by five providers and
rotating size-alias pools (`decisions:size-alias-effort-ladder`: every alias spans more
than one provider), the agent name encodes clan and turn, not vendor. cld's scan of
9,894 recent `ace-run` records found five models each holding 12–24% of runs; only 0.4%
of records lack a model.

## Is this a good idea

Yes — every researcher independently endorsed it, and the inspector's own redesign plan
(`202610/capacity_inspector_redesign.md`, epic `sase-1ox`, closed) names "who is using
it?" as one of the three questions the modal exists to answer. The feature earns its
keep in three moments: a full machine with a mixed swarm (which holder do I interrupt —
`opus@xhigh` at 3h12m or `grok-4.6@medium` at 4m?); provider usage-window pressure (all
8 slots on one provider while its window reads 79%); and queued waiters (is the head of
the queue the expensive run I care about?).

The idea goes wrong only in predictable ways, each avoided below: pretending models
consume runner units (they don't — weight is admission policy), showing a monitor's
inherited metadata as a running model (a semantic lie), re-resolving aliases at render
time, joining the TUI roster instead of the authoritative report, recoloring the
headroom gauge, or dumping full provenance strings into a 14-cell column.

## Requirement adjustments

The original request — "show the model of the agent that is running that corresponds
with each row" — is adjusted as follows:

| # | Adjustment | Why |
| --- | --- | --- |
| **A1** | Cover **every concrete agent row**, not just running ones: holders, queued waiters, zero-weight holders, riders, attention members, and expanded not-running members. Collapsed group rows (`▸ 34 waiting to start`) stay counts. | A queued agent's model is resolved and written before queueing (`run_agent_directives_flow.py`); knowing the head of the queue changes what you do next. Riders are distinct agents with their own records. |
| **A2** | **Never show a non-LLM turn's inherited model.** Verify/wait monitors and gates copy the starter's `model`/`llm_provider`/`reasoning_effort` into their own `agent_meta.json` purely so follow-up turns can inherit them (verified: `src/sase/axe/run_agent_helpers_artifacts.py:263-266`). Rust's `summarize_agent_models` already excludes Monitor/Gate turns for this reason. | Displaying it would falsely paint shell verification commands as burning LLM quota — the single worst failure mode of a naive implementation. |
| **A3** | Show the **recorded concrete launch identity**, never a re-resolved alias, session history, live-fallback overlay, or the header default pill. Queued rows are **planned** identity (recessive styling; detail strip says so). | Matches `model_label.py`'s "alias provenance is a launch-time fact" rule and the pooled-alias reservation semantics (a parked reservation can re-resolve at admission if a provider is disabled). |
| **A4** | **Unknown is a first-class state**: dim `—` in the cell (never blank for an LLM row, never a guess), `null` in JSON. | A wrong model is worse than none; blank looks like a render bug; `—` is the modal's existing unknown-value idiom. |
| **A5** | Show `@effort` **only when the provider honours that level**, via a provider effort-capability map (keys of each adapter's `_EFFORT_CLI_ARGS`). | Verified: agy passes `supported={}` (`src/sase/llm_provider/agy.py:426-431`), yet real records carry `reasoning_effort: "xhigh"` (cld: 299/299 sampled) — a recorded default that was never applied. Filed as `sase-1wa`. |
| **A6** | **CLI/JSON parity is part of the feature**: the same projection feeds the TUI, `sase agent load` (new MODEL column), `-j`, and `y` copy. Additive JSON only. | `MachineCapacityView` is the shared contract; a TUI-only overlay is a defect, per the redesign's own `cli_parity=adopt` choice. |
| **A7** | **Fix the row grid while touching it**: [data-driven clamped column widths](#layout) computed once per view (fixes `sase-1w9`), ellipsis truncation, and the `_holding_kind` explicit-zero fix (`sase-1wb`) so `%q(w=0)` LLM workers keep their model. | You cannot add a column cleanly to a grid that already overflows and misclassifies. |

Non-goals for v1 (unanimous or majority): model sorting/filtering/grouping, per-model
capacity totals, gauge recoloring by provider, usage-window correlation, Agents-tab list
slugs, and a provider-mix header chip (see [where the researchers disagreed](#where-the-researchers-disagreed-and-the-rulings), deferred).

## Data architecture

### Where the model comes from

The capacity-only scan
(`RUNNER_SLOT_SCAN_OPTIONS`, `src/sase/core/runner_slots/_scan.py:22-28`) already
hydrates every retained record's `agent_meta` marker; `AgentMetaWire` carries `model`,
`llm_provider`, `reasoning_effort`, `model_alias`, and the alias trail
(`src/sase/core/agent_scan_wire_markers.py`). `_record_inputs()`
(`src/sase/core/runner_slots/_machine_capacity.py:310-325`) currently copies only
kind/role/timing fields into `MachineCapacityRecordInputs` — documented as "per-record
presentation fields the Rust snapshot does not echo" — and drops the model facts. That
docstring names the exact seam this feature needs.

![Where does a capacity row read its model?](capacity_inspector_row_models__final_dataflow.svg)

**Figure 1.** Model identity recorded at launch flows through the capacity-only scan
into the proposed `MachineCapacityRecordInputs` carrier and onto the shared
`capacity_view` rows that the TUI inspector and `sase agent load` both render; the Rust
admission snapshot is untouched, and the two tempting shortcuts — joining the TUI
roster, or extending the Rust admission wire — are rejected. Rendered size:
821.5 × 662 px; fit scale 79.5%; Mermaid CLI 12.0.0 (adapted from the `__grk` report's
Figure 1).

```mermaid
---
title: "Where does a capacity row read its model?"
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 240
---
flowchart TD
  META["`**agent_meta.json**<br/>model, provider, effort, alias<br/>recorded at launch`"]
  SCAN["`**Capacity-only scan**<br/>already parses these fields`"]
  RUST["`**Rust admission snapshot**<br/>claims, weights, waiters<br/>unchanged`"]
  INPUTS["`**MachineCapacityRecordInputs**<br/>presentation sidecar<br/>proposed carrier`"]
  VIEW["`**capacity_view rows**<br/>holder, queued, rider, member`"]
  TUI["`**TUI capacity inspector**`"]
  CLI["`**sase agent load**<br/>table, -j JSON, y copy`"]
  JOIN["`**Join TUI roster**<br/>rejected`"]
  WIRE["`**Extend Rust admission wire**<br/>rejected`"]
  META --> SCAN
  SCAN --> RUST
  SCAN --> INPUTS
  RUST --> VIEW
  INPUTS --> VIEW
  VIEW ==> TUI
  VIEW --> CLI
  JOIN -.->|"drifts from CLI,<br/>misses hidden rows"| TUI
  WIRE -.->|"bloats lock-held<br/>admission path"| RUST
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class META,SCAN,RUST focus
  class INPUTS,VIEW,TUI,CLI outcome
  class JOIN,WIRE risk
  class JOIN proposed
  class WIRE proposed
  class INPUTS proposed
```

### Alternatives

All five researchers agree on the verdicts:

| Option | Verdict |
| --- | --- |
| **Extend `MachineCapacityRecordInputs` → shared `capacity_view`** | **Adopted.** Zero new I/O (fields are already in the scan cache), one seam, TUI/CLI/JSON parity, pure-function tests. |
| Extend the Rust `runner_capacity` wire (`RunnerCapacityRecordWire` etc.) | Rejected. `#[serde(deny_unknown_fields)]` lock-held admission path; admission never inspects models; two-repo coordination for zero cross-frontend gain (the gateway exposes no capacity-inspector endpoint today). |
| Side-join the TUI's in-memory `Agent` roster by `artifact_dir` | Rejected. Violates the modal's "the report is authoritative; this panel does no I/O" invariant; roster may be filtered/folded/mid-refresh; CLI cannot follow. |
| Read `running.json`'s model as primary | Rejected as primary; **adopted as fallback** for home-mode/legacy records where `agent_meta.model` is empty but `running.model` is set. |

### Rust-boundary ruling

This is the one real disagreement. cdx recommended putting
normalization in sase-core (building on `agent_models.rs`); the other four recommended
mirroring its rules in Python. The lead's ruling, honoring both the majority and the
`rust_core_backend_boundary` litmus test: **v1 ships with no sase-core change and no
reimplementation.** Python applies only two thin display guards in the off-thread
report builder — treat empty or `@`-prefixed model values as `None`, and suppress model
display when `turn_kind`/`turn_role` is monitor/gate (a field already carried today) —
and otherwise passes the recorded strings through untouched. The full
`recorded_identity()` legacy normalization (splitting packed `provider/model`,
deduplicating prefixes) stays unported: it is private Rust logic
(`crates/sase_core/src/agent_models.rs:73`), and porting it would duplicate core
behavior. **Reopen trigger:** if legacy packed values visibly surface in rows, or a
non-Python frontend (gateway/mobile) needs the capacity view, expose a public batched
recorded-identity projection from sase-core (a sibling of `summarize_agent_models`,
which already has a Python binding in `src/sase/core/agent_models.py`) and move the
pin — rather than ever porting the rules.

## Truth rules and edge cases

| Case | Row shows | Evidence / note |
| --- | --- | --- |
| Running LLM worker | `model[@effort]` in provider color | `build_agent_meta` writes all four fields at launch. |
| Verify monitor / wait monitor / gate | Role label (`verify monitor`, `wait monitor`, `gate`), **no model** | Inherited-copy trap verified (`run_agent_helpers_artifacts.py:263`); detail strip may say "no model — this turn runs a command" (cdx wording). |
| `%q(w=0)` explicit-zero LLM worker | Its real model, kind `worker` | Requires the `sase-1wb` fix: today `_holding_kind` short-circuits on `explicit_zero` before checking `turn_kind` (verified, `_capacity_view_rows.py:239-251`). |
| Queued waiter | Reserved model in recessive tint | Resolved and written before queueing; can re-resolve at admission if a provider was disabled while parked — detail strip says `planned …; selection may change before admission`. |
| Rider under a holder | The rider's own record's model | Never the holder's; holder detail line 3 can list rider models. |
| No-effort provider (agy, qwen) | Model only, no `@effort` suffix | Capability-gated ([A5](#requirement-adjustments)). agy slugs already encode effort (`gemini-3.8-flash-high`). gem's claim that agy records `reasoning_effort=None` is wrong — cld's 299-record sample and the `supported={}` adapter code show a recorded-but-unhonoured default (`sase-1wa`). |
| In-process retry fallback | The actual invocation's model, after the retry launches | Verified: the fallback sets `SASE_MODEL_OVERRIDE` (`run_agent_exec_retry.py`), and the retry invocation reconciles `agent_meta` via `update_root_agent_meta_from_launch` — but **only for anonymous workflows** (`workflow_executor_steps_prompt.py:148-158`). cld's "only at finalize" is too strong for the anonymous path; gem's account is right. Named multi-step workflows keep the launch model until finalize — document as a known boundary; cld's optional hardening (write the fallback identity at the switch itself) is a reasonable small follow-up. |
| Legacy packed `"claude/opus"` / duplicate prefixes | Pass through as recorded (v1) | See the [Rust-boundary ruling](#rust-boundary-ruling); reopen trigger defined. |
| Missing/corrupt model | Dim `—` | 0.4% of records; never guess the ambient default. |
| Same model slug under two providers | `provider/model` qualification | Existing in-memory rule from `_session_model_strip._model_labels`. |
| Warning-severity advisory (e.g. `*-contributor` muse models) | Trailing `⚠` glyph | Established cross-surface marker; info-severity advisories are launch-time-only and stay off rows. |
| Collapsed not-running groups | Nothing | Counts, not agents; no invented representative model. |

Explicitly rejected identity sources: the header launch-default pill (next launch, not
these holders), `short_model_name()` (collapses `gpt-6-astra`/`gpt-6-luna` → `gpt`;
unanimous rejection), and session model summaries (a row is one claim holder, not a
session history).

## Visual design

### Unified Model and Role column

Insert one aligned column between name and note,
replacing today's `kind` column at every width. The lead sides with gem (and cdx's
variant) over the three keep-both-columns proposals, because the verified inheritance
trap makes model and role **mutually exclusive facts**: an LLM row has a model and the
noise-kind `worker`; a non-LLM row has a meaningful role and must show no model. Two
columns would spend ~14 cells showing a blank in one of them on every single row;
one column shows exactly the informative value, kills the wall of repeated cyan
`worker`/`waiter`, and *grows* note space at the 120-column golden size. Role labels
keep their existing cyan so non-LLM rows stay unmistakable; `parallel member` moves a
`parallel` tag into the note and keeps its model. Kind remains in the detail strip and
in the CLI table (which auto-sizes and keeps both `MODEL` and `KIND` for backward
compatibility).

### Model token

Bare recorded model slug in
`provider_text_palette(provider).subject_style`, with `@effort` (when honoured) in the
same palette's dim `detail_style` — exactly the two-tone recipe of the top bar's
`model: gpt-6-astra@xhigh` pill, so the inspector speaks the visual language already on
screen. No provider emoji in rows (4-of-5 ruling: double-width glyphs are fragile in a
cell-exact grid and clash with the modal's `▰ ▱ # ▸ ⇢` vocabulary; the hue carries the
vendor). Queued rows use the dim variant throughout. Middle-truncate long slugs
(distinguishing text sits at both ends: `muse-spark-1.3-…contributor`), always keeping
`@effort` and `⚠`.

### Layout

Replace fixed widths with a column plan computed once per
`build_capacity_options()` pass across **all** agent rows including folded members (so
expanding a group never shifts rails): content-fit mark column (fixes `sase-1w9`),
name clamped ~14..34 with middle-truncation, model/role clamped ~10..34, note gets the
remainder with a **16-cell floor** and an explicit shrink order (name → model → narrow
caps) — cld's prototype proved that without the floor, a 34-cell model label leaves
zero note cells at 120 columns. Keep the 96-cell breakpoint; at narrow widths every row
keeps a compact model token with effort dropped *for all rows at once* (per-row
dropping falsely implies "this row has no effort"), including queued rows — the full
blocker stays in the facts strip and detail. The 80×32 golden is precisely where a
full machine needs this feature most, so narrow must not hide it.

Wide sketch (models illustrative, matching the screencast's rows; `⚠` = warning
advisory):

```text
USING CAPACITY ────────────────────────────────────────────────── 8 units · 8 agents
▰1   bob-cli-s9.15.1.1--plan   gpt-6-astra@xhigh                              1h00m
▰1   sase-1w8.3                opus@xhigh                                       23m
▰1   bob-cli-su.4              muse-spark-1.3-contributor@xhigh ⚠                9m
▰1   tailnet-2g.4              grok-4.6@high                                     9m
▰1   sase-1w8.2--mon           verify monitor        inherited                   7m
▰1   sase-1w8.1--1             gemini-3.8-flash-high explicit weight             3m
▰1   bob-cli-s9.16.1.1         gpt-6-luna@xhigh                                  3m
▰1   bob-cli-s9.14.1.1--3      sonnet@xhigh          explicit weight             1m
QUEUED ──────────────────────────────────────────────────────────────────── 2 waiting
#1   bob-cli-sd.9.1.3          gpt-6.1-sol@xhigh     needs 1 · 0 free · bud…     2m
#2   liu                       opus@xhigh            needs 1 · 0 free · bud…    26m
```

### Detail strip

The detail strip is the lossless layer: line 1 appends the canonical full label —
`bob-cli-s9.15.1.1--plan · worker · bob-cli · CODEX(gpt-6-astra) @ xhigh ← @large` —
reusing `model_value_text`'s grammar but **as a pure formatter over recorded facts**
(cdx's warning: the current helper calls alias/provider resolution, which must never
run on the render path). Queued detail reads `planned CODEX(…) …`; monitor detail
states the role with no model; holder detail can list rider models on line 3.

### Polish shipped with the column

Gem's two visual traps, endorsed: give
`#capacity-inspector-options` the translucent selection tint `#agents-list` already
uses (`background: $primary 25%`) so provider hues survive the highlight bar, and pick
light-theme-safe provider foregrounds (`secondary_style`-tier hues) instead of assuming
a dark surface. Verify both themes in the goldens. Text, not color alone, distinguishes
planned/unknown/no-model states.

### Unchanged on purpose

The headroom gauge keeps its capacity-pressure colors
(recoloring by provider would break the documented shared-gradient contract with the
cap chip and usage windows — unanimous), sort order stays weight-then-runtime, and
project labels keep flowing through `project_display_name_for`
(`decisions:project-labels-never-keys`).

## Freshness and reliability

The report is a snapshot, and the design keeps that honest rather than promising
telemetry. The TUI feed ticks every ~10 s, but display-triggered full rescans are
throttled (`DISPLAY_RESCAN_INTERVAL_SECONDS = 120`), so a mid-run model change (retry
fallback) may take up to the rescan interval to appear; the header's existing
`⟳ records changed · rescanning` indicator already covers this, and metadata mutations
go through `update_agent_artifact_index_for_marker_mutation`, which bumps the
runner-slot token so `_capacity_report_visible_signature` — which already freezes
`record_inputs` — picks the change up automatically. Do not weaken the throttle, add
per-row reads, or put resolver/config/plugin-discovery calls on the render path
(`tui_perf.md` rules); any registry lookup (effort capability, advisory severity,
provider palette warm-up) happens in the off-thread report builder and lands as plain
data on the view.

## Implementation plan

One epic, three phases (sizes per `sase_sizes.md`):

**Phase 1 — effort-honoured capability (small; fixes `sase-1wa`).** Optional provider
hook returning the keys of each adapter's `_EFFORT_CLI_ARGS` (empty for agy/qwen),
exposed as cached registry metadata; consume it in the agent detail panel's
`model_value_text` and the TUI restart directive. A missing hook means "unknown →
show the recorded effort", so nothing regresses. Coordinate with `sase-1st` (per-model
agy effort maps): if agy gains real passthrough, rows start showing `@effort` with no
capacity-code change. [The effort-suffix diagram](#figure-recorded-effort-visibility) traces when a proposed row keeps `@effort`: narrow layouts drop it on every row, a present hook shows only honoured levels, and a missing hook keeps it.

<div id="figure-recorded-effort-visibility">

```mermaid
---
title: "Proposed LLM rows: show recorded effort?"
accTitle: "Proposed effort suffix rules for language-model rows"
accDescr: "For a language-model row with recorded effort, narrow layouts omit the suffix on every row. Otherwise a missing capability hook preserves the recorded effort; a present hook shows only honoured levels. Either qualifying branch reaches the show outcome."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart TD
  NARROW{{"`**Narrow layout?**`"}}
  ALLHIDE["`**Model only**<br/>Hide effort on all rows`"]
  KNOWN{{"`**Capability hook present?**`"}}
  HONOURED{{"`**Recorded level honoured?**`"}}
  SHOW["`**Show recorded effort**<br/>Append @effort`"]
  HIDE["`**Model only**<br/>Unsupported effort stays hidden`"]
  NARROW -.->|Yes| ALLHIDE
  NARROW -.->|No| KNOWN
  KNOWN -.->|"No: unknown capability"| SHOW
  KNOWN -.->|Yes| HONOURED
  HONOURED -.->|Yes| SHOW
  HONOURED -.->|No| HIDE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class NARROW,KNOWN,HONOURED decision
  class SHOW outcome
  class ALLHIDE,HIDE muted
```

_Proposed language-model rows hide effort at narrow widths; otherwise, supported levels or missing capability hooks permit the recorded suffix._

</div>

**Phase 2 — the column, end to end (medium; fixes `sase-1w9`, `sase-1wb`).**

- `_machine_capacity.py`: add `model`, `llm_provider`, `reasoning_effort`,
  `model_alias` (+ derived `effort_honoured`, `advisory_severity`) to
  `MachineCapacityRecordInputs`; fill in `_record_inputs()` with the
  `agent_meta → running` fallback; serialize additively in
  `machine_capacity_report_to_json_dict`.
- `_capacity_view.py` / `_capacity_view_rows.py`: frozen
  `CapacityModelIdentity(provider, model, effort, alias, warn)` on holding, rider,
  queued, attention, and expanded-member rows (`None` for monitor/gate turns); fix
  `_holding_kind` ordering; keep the module stdlib-only.
- `capacity_inspector_options.py` / `_capacity_inspector_render.py` (likely a new
  sibling module under the 700-line limit): per-view column plan, unified Model/Role
  cell renderer sharing the `build_calm_default_pill` two-tone recipe, detail-strip
  extension, selection-tint CSS, theme-aware palette.
- `cli_load.py`: MODEL column in charged/queued/zero-weight tables (colored; CLI color
  is required by `cli_rules.md`).
- Tests: label-builder units (suppression, unknown, collision, truncation, narrow
  all-rows effort drop), column-plan units including `▰0.25`, view-row projection,
  JSON keys, CLI snapshots, and recaptured PNG goldens via `just fix-tui-screenshots`
  with mixed-provider fixtures (note `sase-1qb` already flags these goldens as
  unstable in full CI). Exercise the 120 s throttle explicitly; verify both themes.
- Docs: `docs/reference/runner-slots.md`, the capacity-inspector section of the TUI
  reference, and `docs/reference/cli/agent.md` (read `docs_writing.md` first).

**Phase 3 — optional polish (small, each independently droppable).** Rider models on
the holder's detail line 3; `AgentLoadIndicator` tooltip models; retry-fallback
hardening (write the fallback identity at the switch, covering named workflows);
provider-mix header chip if color bands prove insufficient.

Guardrails: no sase-core change and no revision-pin move in v1
(`decisions:rust-core-required` — reopen triggers in [the Rust-boundary ruling](#rust-boundary-ruling)); no new render-path I/O; alias
provenance never re-resolved; additive JSON only.

## Where the researchers disagreed and the rulings

| Question | Positions | Ruling |
| --- | --- | --- |
| Column treatment | Keep kind + add model column (cld, grk, mus) · unified Model/Role (gem) · replace worker text, roles to notes (cdx) | **[Unified Model/Role](#unified-model-and-role-column)** — model and role are mutually exclusive once monitor suppression is accepted; two columns waste a blank cell per row. |
| Effort in the row | Detail-only (cdx, grk, mus) · `@effort` gated by an honoured-capability (cld) · optional (gem) | **cld's gated `@effort`**, with the capability landing first so a false effort is never shown (also fixes `sase-1wa`). Dim tint keeps the 84%-xhigh noise down. |
| Provider emoji in rows | Yes (gem) · no (cdx, cld, grk, mus) | **No.** Hue carries the vendor; emoji are width-fragile. |
| Provider mix in the section header | Core (grk) · phase-2 (gem) · skip, color bands suffice (cld, cdx) | **Defer.** Revisit if counting rows by color becomes a habit. |
| Monitor rows | Suppress model (cdx, gem) · prototype showed one (cld) · assumed blank (grk) | **Suppress** — the inheritance copy is verified fact, not an assumption. |
| agy recorded effort | Recorded unhonoured default (cld, empirical) · `None` (gem) | **cld is right** (verified `supported={}` plus sampled records). |
| Retry fallback staleness | Stale until finalize (cld) · reconciled at retry invocation (gem) | **gem, for anonymous workflows** (verified guard); named workflows stay stale until finalize — documented boundary, optional small hardening at the switch. |
| Normalization location | sase-core batched binding (cdx) · Python mirror of `recorded_identity` (gem, others) | **Neither in v1**: thin display guards only, raw pass-through, with a [defined reopen trigger](#rust-boundary-ruling) to expose the Rust projection rather than port it. |
| Narrow queued rows | Keep model (cld) · drop model for blocker (gem) | **Keep model** for column consistency; blockers truncate with `…` and survive in the facts strip and detail. |

## Open questions

- **Column jitter**: content-fit widths shift when the longest model leaves the view;
  the clamps bound it, and pinning the model column at wide sizes is an easy follow-up
  if it bothers in practice.
- **`⚠` volume**: ~18% of recent runs use a contributor-tier model; dim rather than
  drop the glyph if it reads loud.
- **Cross-machine capacity**: the inspector is per-machine. A future fleet view is the
  moment the whole `capacity_view` projection (including `CapacityModelIdentity`)
  moves into sase-core as one domain module — not before.

## Sources and verification

_Lead consolidation of five independent researcher reports (`__cdx`, `__cld`, `__grk`,
`__mus`, `__gem`, in this directory) plus the lead's own code verification ·
2026-12-01 · input: screencast `~/tmp/screencasts/20261201_175454.mp4` (Agents tab →
leader `l` → `CAPACITY · athena`, 8/8 units in use). Code facts verified against sase
master `3064121206` and the linked sase-core checkout._

### Lead verification notes

Independently confirmed this session, against sase `3064121206` and the linked
sase-core checkout: `MachineCapacityRecordInputs`/`_record_inputs` field set (model
facts dropped today); monitor/gate metadata inheritance
(`run_agent_helpers_artifacts.py:263-266`); `_holding_kind` explicit-zero short-circuit
(filed `sase-1wb`, linked to the adjacent `sase-1ow`); agy `supported={}` effort
handling; the `is_anonymous_workflow` guard on `update_root_agent_meta_from_launch`;
`recorded_identity` being private in `agent_models.rs` with only
`summarize_agent_models` bound to Python; current fixed row widths and the 96-cell
breakpoint; capacity-only scan options; beads `sase-1w9`/`sase-1wa` existing as filed.
Governing decisions cited: `decisions:rust-core-required`,
`decisions:size-alias-effort-ladder`, `decisions:project-labels-never-keys`.
Researcher-specific evidence retained in the sibling reports: cld's live prototype
renders and record-distribution data, gem's edge-case trace matrix, cdx's freshness
and acceptance-evidence analysis, grk's surface survey and diagrams, mus's
alternatives table.
