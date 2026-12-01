# Capacity inspector: show the model on every row

_Researcher **cld** · 2026-12-01 · input: screencast `~/tmp/screencasts/20261201_175454.mp4`
(athena, leader `L` capacity inspector, 8 of 8 units in use)_

## TL;DR

- **Yes, build it, but treat it as a truthfulness feature, not a cosmetic one.** On a
  machine shared by five providers and rotating size-alias pools, an agent's name
  (`bob-cli-su.4`) tells you nothing about which model is using the slot. Model and
  effort are the best cost and speed signal you have when deciding what to kill, hold,
  or bump while the machine is full.
- **Recommended look:** a provider-coloured `model@effort` column right after the name.
  It uses the exact grammar and palette of the top bar's `model: gpt-6-astra@xhigh` pill
  (`build_calm_default_pill`), so the inspector speaks the same visual language as the
  screen behind it. Provider name, alias provenance (`← @large`), and advisory text live
  in the detail strip, not in the row.
- **Recommended plumbing:** copy four facts that the capacity-only scan already parses
  (`model`, `llm_provider`, `reasoning_effort`, `model_alias`) into
  `MachineCapacityRecordInputs`. This needs no new I/O, no sase-core change, and no
  resolver calls on the UI thread. Project them through the shared view model so
  `sase agent load` and `sase agent load -j` get the same column.
- **Requirement adjustments (§3):** cover every agent row, not just running ones. Show
  effort only when the provider actually applied it. Never re-resolve aliases. Keep the
  CLI and JSON in step with the TUI. Rework the row grid so the new column fits without
  crowding the notes.
- **Two existing bugs found while prototyping, both filed:**
  - `sase-1w9`: fractional-weight rows (`▰0.25`) lose all styling and show a cut-off age.
  - `sase-1wa`: agy runs record an effort that was never applied. The agent detail panel
    shows `@ xhigh` for them, and the TUI restart path writes an explicit effort that agy
    rejects.

## 1. What the screencast shows

![Today's rows (crop of the screencast at 0:03)](capacity_inspector_model_column__cld_today.png)

Each row is `mark · name · kind · note · age`. In the frame:

- Seven of the eight holders read `worker`, and most notes are empty. At the modal's
  maximum width (`max-width: 150`, about 138 cells of row), roughly 64 cells per row are
  blank note space.
- Nothing in the modal says which vendor or model each slot is using. Yet the same
  screen's top bar tracks per-provider usage windows (`🎭 70% · 🤖 79% · 🚀 38% · 🦋 91% …`)
  and the launch default (`model: gpt-6-astra@xhigh`). The Agents list behind the modal
  shows only provider emoji.
- The inspector already has a detail strip (three lines under the list) that describes
  the highlighted row. That is the natural home for longer model provenance.

## 2. Critique: is this a good idea?

**Why it's worth doing**

1. **The name does not predict the model.** In 9,894 recent `ace-run` records on
   apollo, five models each account for 12–24% of runs:

   | Model | Runs |
   | --- | --- |
   | `opus` | 2,381 |
   | `gpt-6-luna` | 1,986 |
   | `muse-spark-1.3-contributor` | 1,831 |
   | `gpt-6-astra` | 1,292 |
   | `grok-4.6` | 1,198 |

   Size aliases (`@medium`, `@xlarge`, …) rotate across providers by design (decision
   `decisions:size-alias-effort-ladder`: "every alias should span more than one
   provider").
2. **It's what you need when the machine is full.** The inspector is where you decide
   what to stop or hold. `opus@xhigh` for 3h12m and `grok-4.6@medium` for 4m are very
   different things to kill.
3. **It ties capacity to subscription burn.** If all 8 slots are `codex` while the codex
   window reads 79%, you want to see that at a glance.
4. **It fits the inspector's own design principles** (plan `202610/capacity_inspector_redesign.md`):
   "who is using it?" is one of the three questions the modal exists to answer.

**Risks the naive version would hit**

| Risk | Evidence | Mitigation (§5, §6) |
| --- | --- | --- |
| **Recorded effort can be false** | Every agy record shows `reasoning_effort = "xhigh"` (299 of 299 sampled), but agy passes `supported={}` to `effort_cli_args`, so a config-default effort is logged and skipped. Model `gemini-3.8-flash-high` actually ran at `high`. | Show effort only when the provider honours it (filed as `sase-1wa`). |
| **Model can go stale mid-run** | On a retry fallback, `run_agent_exec_retry.py` sets `SASE_MODEL_OVERRIDE` and writes `retry_state.json`. `agent_meta.model` is only rewritten at finalize (`run_agent_exec_finalize.py`). | Writer fix in the same epic (Phase 3). |
| **Width** | Adding a fixed column to a five-column grid squeezes queued blockers (up to about 50 cells). | Content-fit column plan (§5.4). |
| **Noise** | 84% of runs are `xhigh`. | Effort drawn in the provider's dim tint, so the eye lands on the model; non-`xhigh` effort stands out by length. |
| **UI-thread work** | The modal builds the view on the UI thread (`_project_view`); `tui_perf.md` rule 8 forbids resolver or config reads in render paths. | All facts captured off-thread by the report builder; rendering is a dict lookup. |

**Verdict:** a good idea and low risk, provided the truth rules below are part of the
feature from the start. I would not take a fundamentally different approach. I would
broaden the scope slightly (A1, A4) and add the truth rules (A3).

## 3. Requirement adjustments (explicit)

| # | Adjustment | Why |
| --- | --- | --- |
| **A1** | Show the model on **every agent row**: Using capacity, Queued, Running at zero weight (wait monitors and riders), Needs attention members, and expanded Not running members. Group summary rows (`▸ 34 waiting to start`) get none. | A queued agent's model is fixed at launch. Verified: not-yet-started records already carry the resolved `model`, `reasoning_effort`, and `model_alias` (for example `bob-cli-sr.11 · gpt-6-luna · high · @small`). Knowing the head of the queue is an `opus@xhigh` changes what you do next. |
| **A2** | Show **model and effort** (`model@effort`) at wide widths. Show the model alone at narrow widths, with effort dropped for **every** row at once. | Effort is half the cost story. Dropping it only on rows that overflow implies "this row has no effort", which is false (the prototype showed this inconsistency). |
| **A3** | **Truth rules.** (a) Show the recorded concrete model and never re-resolve an alias on the display path. (b) Show `@effort` only when the provider honours that level. (c) Show a dim `—` when the record has no model. (d) Fix the writer so `agent_meta.model` follows a retry fallback. | This is the redesign's own "truth over comfort" principle. (a) matches `model_label.py` ("Alias provenance is a launch-time fact … never re-resolved"). |
| **A4** | **Parity:** add the model to the shared view model, so `sase agent load` gets a MODEL column and `-j` (and the modal's `y` copy) carries the raw facts. | The redesign explicitly chose CLI parity (`cli_parity=adopt`). One projection for two renderers is cheaper to keep correct. |
| **A5** | **Fix the row grid while touching it:** a content-fit mark column (fixes `sase-1w9`) and ellipsis truncation for notes. | You cannot add a column cleanly to a grid that already overflows. |
| **A6** | **Keep the row calm.** Provider name, alias provenance, and the advisory sentence go in the detail strip. The row shows only a warning-severity `⚠` glyph. | This follows the redesign's "answer first, explain second" principle and the cross-surface rule in `model_label.py`: "An advisory-flagged model is marked for the run's whole life." Info advisories ("needs Google AI Pro") only matter when choosing a model, so they are dropped from rows. |

**Non-goals for v1:** recolouring the gauge, sorting or grouping by model, and a
provider-mix summary (see §7).

## 4. Data: where the model comes from

Everything needed is already parsed. The capacity report's record inputs just don't carry
it yet.

```
agent_meta.json ──(Rust capacity_only scan, off-thread)──▶ AgentMetaWire
   model · llm_provider · reasoning_effort · model_alias          (all present today)
            │
            ▼  _record_inputs()  in machine_capacity_report()   ← runs in asyncio.to_thread
MachineCapacityRecordInputs  (+ model, llm_provider, reasoning_effort, model_alias)
            │                 + effort_honoured / advisory_severity resolved here (cached registry)
            ▼  project_capacity_view()   (stdlib-only, pure)
CapacityHoldingRow / CapacityRiderRow / CapacityQueuedRow / attention members
            │   .model: CapacityModelIdentity | None
     ┌──────┴───────────────┬──────────────────────────┐
     ▼                      ▼                          ▼
TUI inspector rows    `sase agent load` table    `-j` JSON + `y` copy
```

What I checked:

- `AgentMetaWire` (`src/sase/core/agent_scan_wire_markers.py`) has `model`,
  `llm_provider`, `reasoning_effort`, `model_alias`, `model_alias_trail`, and
  `model_alias_origin`.
- The capacity-only scan (`RUNNER_SLOT_SCAN_OPTIONS`, `capacity_only=True`) keeps those
  fields. A live sample of `collect_runner_slot_records()` on apollo returned, for
  example, `bob-cli-ix.3 | muse-spark-1.3-contributor | muse | xhigh | medium`.
- `MachineCapacityRecordInputs` is documented as "Per-record presentation fields the
  Rust snapshot does not echo" (`turn_kind`, `run_started_at`, …). That is exactly the
  right seam.
- The TUI builds the report in a worker (`_auto_refresh_capacity.py` →
  `asyncio.to_thread(self._build_machine_capacity_report)`) but projects the view on the
  UI thread (`capacity_inspector_screen._project_view`). Any registry lookup must
  therefore happen in the report builder, not the view or renderer.
- Missing models are rare: 42 of 9,894 records (0.4%), mostly non-agent records.

**Plumbing options**

| Option | Verdict |
| --- | --- |
| **A. Extend `MachineCapacityRecordInputs`** (copy wire fields, plus derived `effort_honoured` and `advisory_severity` in the off-thread builder) | **Recommended.** Zero new I/O, one seam, CLI, TUI, and JSON parity, and pure-function tests. |
| B. Join with the Agents tab's loaded `Agent` objects by `artifact_dir` in the modal | Rejected. It couples the modal to Agents-tab load state, which may be filtered, bounded, or stale. It fails for rows the Agents tab hasn't loaded, and the CLI can't use it. |
| C. Have sase-core echo the model in accounting entries | Rejected. The model is not admission logic, and this needs two coordinated repo changes plus a `sase-core-revision.txt` move. Per `decisions:rust-core-required` and the redesign's guardrail, reopen only if a non-Python frontend needs this projection. |
| D. Read `running.json`'s `model` | Rejected. It is redundant with `agent_meta`, absent for queued rows, and has the same fallback staleness. |

## 5. Visual design

### 5.1 Grammar: how to spell a model in one cell

| Option | Example | Width | Verdict |
| --- | --- | --- | --- |
| Provider emoji (Agents list) | `🤖` | 2 | Rejected as the only signal: `gpt-6-astra` and `gpt-6-luna` look identical, and it doesn't answer the request. Emoji width is also fragile in cell-exact grids. |
| `PROVIDER(model) @ effort ← @alias` (agent detail panel, `model_value_text`) | `CODEX(gpt-6-astra) @ xhigh ← @large` | 25–45 | Too heavy for a row, and it calls config and alias resolvers. Use it as inspiration for the detail strip instead. |
| **`model@effort`, provider-tinted (top-bar launch pill)** | `gpt-6-astra@xhigh` | 10–32 | **Recommended.** It is the shortest `%model` spelling you would type, it is already on screen in the top bar, and the provider colour carries the vendor for free. |
| Separate PROVIDER and MODEL columns (`sase agent list`) | `codex  gpt-6-astra` | +8 | Redundant: the colour and the model id already say the provider. |
| Manifest short aliases | `spark13c`, `flash38h`, `astra` | 5–10 | Too cryptic as a default. Shown alongside full ids, they would look inconsistent. |
| `short_model_name()` keywords | `gpt`, `grok`, `flash` | 4–6 | Too lossy: it can't tell `astra` from `luna`. |

### 5.2 The recommended model cell

- **Subject:** the bare recorded model id, styled with
  `provider_text_palette(provider).subject_style`.
- **Effort:** `@<effort>` in the same palette's `detail_style` (the dim tint of the same
  hue). This is exactly `build_calm_default_pill`'s two-tone recipe, so `gpt-6-astra@xhigh`
  looks identical in the top bar and in the row.
  - Show it only when the provider honours that level (A3b). agy and qwen never show it.
    For agy, the slug (`gemini-3.8-flash-high`) already states the effort, which matches
    `decisions:size-alias-effort-ladder`.
- **Advisory:** `" ⚠"` in bold `#FF8700`, for warning-severity advisories only. Today
  that means the `*-contributor` muse models ("trains on your data"). Info advisories
  are plan-gating and moot once a run has started. Their `ⓘ` glyph also isn't in the
  bundled snapshot fonts and rendered as a blank box in my prototype PNG.
- **Collisions:** when the same model id appears under two providers in the same view,
  qualify both as `provider/model`. This is the in-memory rule already used by
  `_session_model_strip._model_labels`.
- **Unknown:** a dim `—`, never blank. A blank looks like a rendering bug, and the
  inspector already uses `—` for unknown durations.
- **Highlighted row:** keep the provider hues on the selection background. The kind
  column already does this today (cyan on blue).

### 5.3 Placement: directly after the name

The name and model are one identity ("who, and what"). The kind and note explain the
capacity charge, and the age ends the row. Putting the model second makes it the most
scannable column after the name. Provider hues form vertical colour bands, so mixed
fleets read at a glance (see the live render below).

### 5.4 Column plan (computed once per view)

`build_capacity_options` builds every row in one pass. It should first compute a column
plan across **all** agent rows in the view, including folded members, so expanding a
group never shifts columns. Widths then change only when the set of agents changes.

| Column | Wide (≥ 96 cells, breakpoint unchanged) | Narrow (< 96) |
| --- | --- | --- |
| mark | widest mark, at least 4 (fixes `▰0.25`, `#10`; `sase-1w9`) | same |
| name | widest name, clamped to 14..36, middle-truncated (as today) | 14..22 |
| **model** | widest label, clamped to 10..34 | 8..16; effort dropped for **all** rows |
| kind | widest kind, at most 16 | dropped (stays in the detail strip, as today) |
| note | the remaining width, **at least 16**, truncated with `…` | the remaining width |
| age | 8, right-aligned | 8 |

- **Shrink order** when the note would fall below 16 cells:
  1. Shrink the name toward 24.
  2. Shrink the model toward 22.
  3. Drop the kind.
  4. Fall back to the narrow caps.

  Without this rule, the 120-column golden size (about 104 cells of row) leaves the note
  **0 cells** once a 34-cell label is present. I found this in the prototype; the first
  draft of this plan got it wrong.
- **Model overflow:** middle-truncate the model id (the same helper as names) and always
  keep `@effort` and `⚠`, so effort is never present on some rows and missing on others.
  Distinguishing information sits at both ends of model ids
  (`muse-spark-1.3-…`/`…-contributor`, `gemini-4-…`/`…-xhigh`).
- **Measured on the prototype:**

  | Input | Width | name | model | kind | note |
  | --- | --- | --- | --- | --- | --- |
  | Busy fixture | 136 | 36 | 34 | 14 | 32 |
  | Busy fixture (after shrinking) | 104 | 24 | 30 | 14 | 16 |
  | Live apollo report | 136 | 16 | 34 | 6 | 59 |

  The queued blocker always keeps its full text in the verdict line and the detail
  strip.
- **Optional polish:** render the default kind `worker` in dim cyan, so `verify monitor`,
  `gate`, `wait monitor`, and `rider` stand out. This follows the redesign's "calm by
  default" principle.

### 5.5 Detail strip

Keep three lines, and put the full model provenance on the identity line:

```
sase-1oa.4 · worker · sase · opus@xhigh (claude) ← @xlarge · ⚠ trains on your data
charges 2 units (explicit weight) · running 3h12m, since 2026-12-01 18:51 UTC
claim held alone · Enter jumps to this agent
```

For a holder with riders, add the riders' models on line 3
(`shared with sase-1lou.2 (gpt-6-luna@xhigh)`). Each row's model belongs to its own
record, so the active rider's model is always one keypress away.

### 5.6 Prototype renders

These are throwaway Rich renders (not repo code). They reuse the inspector's own header,
gauge, and section renderers and draw the proposed rows.

**Live apollo report, 136 cells (real data).** Ten agents across five providers; the
research swarm runs at `w=0.25`, which also shows the mark-column fix:

![Live apollo report, proposed model column](capacity_inspector_model_column__cld_proto_live.png)

**Busy visual-test fixture, 136 cells (the models are illustrative and assigned by
me).** It shows every section, an agy row without a false `@xhigh`, the warning glyph,
the rider with an unknown model (`—`), and the detail strip:

![Busy fixture, wide](capacity_inspector_model_column__cld_proto_wide.png)

**Narrow (74 cells, as in an 80-column terminal).** The model is shown without effort on
every row, middle-truncated when long, and the note ends with `…`:

![Busy fixture, narrow](capacity_inspector_model_column__cld_proto_narrow.png)

Exact plain-text output of the prototype on the busy fixture (models illustrative). At
136 cells (the modal near its maximum width):

```
USING CAPACITY ────────────────────────────────────────────────────────────────────────────────────────────────────── 8 units · 7 agents
▰2   sase-1oa.4                            opus@xhigh                          worker          explicit weight                     3h12m
▰1   sase-1nf.14.1.2                       gpt-6-astra@xhigh                   worker                                              2h01m
▰1   bob-cli-an.6.6.6.5….6.6.6.6.6.6.land  muse-spark-1.3-contributor@xhigh ⚠  worker                                                50m
▰1   sase-1lou.5.1.3                       gpt-6-luna@xhigh                    verify monitor  inherited · +1 rider                  18m
▰1   sase-1nf.14.1.3                       grok-4.6@high                       worker                                                12m
▰1   sase-1nf.14.1.4                       gemini-3.8-flash-high               worker                                                 6m
▰1   sase-1nf.14.1.5                       gpt-6-luna@xhigh                    worker                                                 4m
QUEUED ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── 2 waiting
#1   sase-1nf.15                           grok-4.6@high                       waiter          needs 1 · 0 free · budget 8 · b…       4m
#2   sase-1oc.2                            opus@xhigh                          waiter          held by sase-1ob                       1m
RUNNING AT ZERO WEIGHT ──────────────────────────────────────────────────────────────────────────────────────────────────────── 2 agents
▰0   sase-1n6.10--mon                      grok-4.6@medium                     wait monitor    explicit zero weight                1h15m
⇢    sase-1lou.2                           —                                   rider           shares sase-1lou.5.1.3's claim          —
NOT RUNNING ──────────────────────────────────────────────────────────────────────────────────────── holds nothing · 3 live · 9 inactive
▸    3 waiting to start                                                        waiting-1, waiting-2, waiting-3
▸    4 not live                                                                inactive-1, inactive-2, inactive-3, inactive-4
▸    5 not agent records                                                       record-1, record-2, record-3, record-4, record-5
```

At 104 cells (a 120-column terminal, the PNG-golden size). The shrink order has
narrowed the name to 24 cells and the model to 30; the long model id is
middle-truncated, but its `@xhigh` and `⚠` are kept:

```
USING CAPACITY ────────────────────────────────────────────────────────────────────── 8 units · 7 agents
▰2   sase-1oa.4                opus@xhigh                      worker          explicit weight     3h12m
▰1   sase-1nf.14.1.2           gpt-6-astra@xhigh               worker                              2h01m
▰1   bob-cli-an.6….6.6.6.land  muse-spark-…ontributor@xhigh ⚠  worker                                50m
▰1   sase-1lou.5.1.3           gpt-6-luna@xhigh                verify monitor  inherited · +1 …      18m
▰1   sase-1nf.14.1.3           grok-4.6@high                   worker                                12m
▰1   sase-1nf.14.1.4           gemini-3.8-flash-high           worker                                 6m
▰1   sase-1nf.14.1.5           gpt-6-luna@xhigh                worker                                 4m
QUEUED ─────────────────────────────────────────────────────────────────────────────────────── 2 waiting
#1   sase-1nf.15               grok-4.6@high                   waiter          needs 1 · 0 fre…       4m
#2   sase-1oc.2                opus@xhigh                      waiter          held by sase-1ob       1m
```

## 6. Edge cases and truth rules

| Case | What the row shows | Notes |
| --- | --- | --- |
| No-effort provider (agy, qwen) with a recorded default effort | `gemini-3.8-flash-high` (no suffix) | Needs a provider "honoured effort levels" capability: the keys of each adapter's existing `_EFFORT_CLI_ARGS`, exposed as registry metadata. The same primitive fixes `sase-1wa`. Coordinate with `sase-1st`, which plans per-model agy effort maps. |
| Unsupported level for a provider that has effort (for example a `max` default on codex) | model only | Same capability check: `effort in levels(provider)`. |
| Model id with the effort in its slug | the slug as-is | Never parse the effort out of the slug for display. |
| Retry fallback in progress | today: the stale original model | Phase 3 writer fix: on switching to the fallback, update `agent_meta.model` and `llm_provider` to the fallback's resolved identity. Finalize already rewrites these at the end, so the meaning ("model of the current or latest attempt") is unchanged. |
| Record without a model | dim `—` | 0.4% of records. |
| Same model id under two providers | `agy/claude-sonnet-4-6` vs `claude/…` | In-memory collision rule. |
| Queued, not yet admitted | resolved model and effort | The pool was consumed at launch, so the recorded model is the model that will run. |
| Serial rider active under a holder | each row shows its own record's model | Holder detail line 3 lists riders' models. |
| Gate turn | the gate reviewer's model | A gate has its own `agent_meta`. |
| Theme change or light theme | provider palettes are theme-agnostic hex | Same as the top-bar pill; no new risk. |
| Model column on a machine with one provider | still shown | Effort and model still vary (for example `grok-4.6@medium` vs `@xhigh`). |

## 7. Ideas considered and not recommended for v1

- **Recolour the gauge by provider** (stack the slots in vendor hues). It's beautiful but
  breaks a deliberate decision: the gauge fill colour means headroom and matches the
  `⌂athena cap` chip. Codex green would read as "free capacity". Keep the theme accent
  for the highlighted holder's slots.
- **A provider mix in the USING CAPACITY header** (`codex 3 · claude 2 · grok 2 · muse 1`).
  It's cheap and useful, but the column already makes the mix visible as colour bands.
  Revisit if you find yourself counting rows by colour.
- **Sorting or grouping rows by model.** It would fight the "biggest and longest holders
  first" ordering that answers "what do I stop?". A future `o`-style toggle could add it.
- **Provider emoji before the name.** It duplicates the hue, adds width-fragile glyphs,
  and doesn't carry the model.
- **Hiding `@xhigh` because it is the common case.** That rule is unpredictable ("why does
  only this row show effort?"). The dim tint already handles the noise.

## 8. Implementation sketch

**Phase 1 (`medium`): model column, end to end.**

- `src/sase/core/runner_slots/_machine_capacity.py`
  - Add `model`, `llm_provider`, `reasoning_effort`, `model_alias`, `effort_honoured`
    (`bool | None`, where `None` means unknown and the effort is shown), and
    `advisory_severity` to `MachineCapacityRecordInputs`.
  - Fill them in `_record_inputs()` and serialize them in
    `machine_capacity_report_to_json_dict`. The new JSON fields are additive.
  - Do the registry lookups here. They are off-thread for the TUI and cached by
    `functools.cache`.
- `src/sase/core/runner_slots/_capacity_view.py` and `_capacity_view_rows.py`
  - Add a frozen `CapacityModelIdentity(provider, model, effort, alias, warn)`, where
    `effort` is already filtered by `effort_honoured`.
  - Add `model: CapacityModelIdentity | None = None` to the holding, rider, and queued
    rows and to attention and group member entries. Group members need a parallel
    `member_models` tuple, or `_GroupMember` grows a field.
  - Keep the module stdlib-only.
- `src/sase/ace/tui/modals/_capacity_inspector_render.py` and `capacity_inspector_options.py`
  - Add a `CapacityColumnPlan` computed once per view, and replace
    `render_capacity_row`'s fixed widths with the plan (this also fixes `sase-1w9`).
  - Add a model-cell renderer reusing `provider_text_palette` (and ideally a shared
    two-tone helper extracted from `build_calm_default_pill`).
  - Extend the detail strip. Both files must stay under the 700-line `toobig` limit;
    the render module is at 431 lines, so a new `_capacity_inspector_columns.py` is
    likely.
- `src/sase/agents/cli_load.py`: add a MODEL column after NAME in the Using and Queued
  tables, in provider colour.
- **Tests:**
  - Label-builder units: agy suppression, unknown, collision, warning glyph, middle
    truncation, and narrow mode dropping effort for every row.
  - Column-plan units, including the `▰0.25` mark.
  - View rows carrying the model.
  - JSON keys.
  - Recapture all five capacity-inspector PNG goldens and the fixture records. Note that
    `sase-1qb` already flags these goldens as unstable in Full CI.
- **Docs:** `docs/reference/runner-slots.md` ("What holds capacity") and the
  `sase agent load` description. Read `docs_writing.md` first.

**Phase 2 (`small`, or folded into `sase-1wa`): the effort-honoured capability.**

- Add an optional provider hook (for example `llm_provider_effort_levels`) returning
  the keys of each adapter's `_EFFORT_CLI_ARGS`, plus a registry map. A missing hook
  means "unknown", so the recorded effort is shown and nothing regresses.
- Use it in the capacity report builder, `model_value_text`, and
  `_restart_model_directive`. Until it lands, Phase 1 can ship with
  `effort_honoured = None`, and agy rows will show the false `@xhigh` the detail panel
  shows today.

**Phase 3 (`small`): keep `agent_meta.model` in step with a retry fallback.**

- In the fallback branch of `run_agent_exec_retry.py` (and the retry-spawn handoff),
  write the resolved fallback `model` and `llm_provider` to `agent_meta` when the switch
  happens, not only at finalize.

**Guardrails:**

- No sase-core change and no revision-pin move (`decisions:rust-core-required`; the
  redesign's boundary note still applies, since this is presentation over recorded
  facts).
- No stat, read, or resolver call in compose, render, highlight, or tick paths
  (`tui_perf.md` rules 1 and 8).
- Project labels keep going through `project_display_name_for`
  (`decisions:project-labels-never-keys`).

## 9. Open questions and risks

- **Column jitter.** Content-fit widths shift by up to about 17 cells when the only
  `muse-spark-1.3-contributor` agent ends. The floors (model at least 10, name at least
  14) limit this. If it still bothers you, pin the model column at 34 whenever the modal
  is at least 130 cells wide.
- **Warning glyph volume.** About 18% of recent runs use a `*-contributor` model, so `⚠`
  will be common. It is the established cross-surface marker. If it feels loud in
  practice, dim it rather than drop it.
- **The agy effort decision (`sase-1st`).** If agy gains real effort passthrough, the
  capability map makes agy rows start showing `@effort` automatically. No capacity code
  changes.
- **Remote machines.** The inspector is per-machine (`CAPACITY · athena`). A future
  cross-machine view would want the same `CapacityModelIdentity` on the wire. That would
  be the moment to reconsider the Rust boundary.

## 10. Recommended solution

1. **Scope:** a model cell on every agent row of the capacity inspector (holders,
   queued, zero-weight, riders, attention, expanded members), plus the same column in
   `sase agent load` and the raw facts in `-j` JSON.
2. **Look:** right after the name, `model@effort` in the provider's two-tone palette
   (identical to the top bar's `model: gpt-6-astra@xhigh` pill). Add `⚠` for
   warning-severity advisories, `provider/model` on collisions, and a dim `—` when the
   model is unknown. Narrow widths show the model only. Full provenance
   (`opus@xhigh (claude) ← @xlarge · ⚠ trains on your data`) goes in the detail strip.
3. **Layout:** replace the fixed row widths with a per-view content-fit column plan.
   Guarantee the note at least 16 cells, with an explicit shrink order (name → model →
   drop kind → narrow caps). This fixes the existing `▰0.25` overflow (`sase-1w9`) and
   uses `…` truncation. Keep the 96-cell breakpoint, the sort order, and the gauge's
   headroom colours unchanged.
4. **Data:** extend `MachineCapacityRecordInputs` from the `AgentMetaWire` the
   capacity-only scan already parses. Derive `effort_honoured` and the advisory severity
   in the off-thread report builder, and keep the view and renderers pure.
5. **Truth:** never re-resolve aliases. Show effort only when the provider honours it
   (a capability map shared with the `sase-1wa` fix). Make the retry fallback update
   `agent_meta` when it switches.
6. **Delivery:** one `medium` phase for the column, plus two `small` truth phases. The
   column can ship first, with `effort_honoured = None` until the capability lands.

---

### Appendix: method and evidence

- **Screencast:** probed it (5.2 s, 2560×1546, keystroke track `l`), extracted frames at
  0.2 s and 3.0 s, and cropped the rows.
- **Code read:** `src/sase/core/runner_slots/{_capacity_view,_capacity_view_rows,_machine_capacity,_scan}.py`,
  `src/sase/ace/tui/modals/{_capacity_inspector_render,capacity_inspector_options,capacity_inspector_screen}.py`,
  `styles.tcss` (modal CSS), `src/sase/agents/cli_load.py`, `sase/integrations/{provider_badges,provider_palette}.py`,
  `sase/ace/tui/{provider_styles,model_alias_styles}.py`, `widgets/_override_pill.py`,
  `llm_provider/{model_label,model_directive_label,_effort_args,agy,models.yml}`,
  `widgets/prompt_panel/_session_model_strip.py`, the retry and finalize paths, and the
  redesign plan `plan:202610/capacity_inspector_redesign.md` with epic `sase-1ox`.
- **Data:**
  - Live `collect_runner_slot_records()` and `machine_capacity_report()` on apollo
    (read-only display path).
  - A scan of 9,894 recent `ace-run` records for the model, provider, effort, and
    alias distributions.
  - Effort split: `xhigh` 8,292 · `high` 1,393 · `medium` 149 · `low` 3 · none 34.
  - `model@effort` label widths: 10–17 cells for about 75% of runs, 32 cells for the
    contributor muse model.
- **Bugs filed:**
  - `sase-1w9`: fractional-weight row overflow.
  - `sase-1wa`: unhonoured recorded effort in the agent detail panel and TUI restart
    (related to `sase-1st`).
- **Prototype:** throwaway scripts in `/tmp`; the images in this report are their output.
