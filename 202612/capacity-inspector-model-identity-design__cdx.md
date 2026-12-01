Capacity inspector: visible models, trustworthy identity, restrained presentation

Independent research by **cdx**, 2026-12-01. No separate implementation plan was supplied; this evaluates the feature request and possible implementation approaches. I inspected the supplied screencast, the local SASE and sase-core checkouts, relevant project decisions, and primary UI documentation. I did not consult the other researchers’ reports or findings. No application code was changed. The sketches below are proposals, not implemented screenshots.

**Assessment.** This is a good addition. The inspector already answers “what is holding my capacity?” A model beside each agent lets the user understand the running mix without repeatedly opening agent details. However, the feature should describe the **recorded model of the concrete turn represented by the row**, rather than infer one from its name, session history, or today’s defaults. Capacity units remain scheduler accounting; they do not measure model cost, token consumption, provider quota, or local compute.

I recommend an aligned **Model** column immediately after **Agent**, with full provider/model/effort information in the existing selected-row detail strip. Reclaim space from the repetitive `worker` kind column. Keep meaningful non-agent roles visible, distinguish queued choices from running choices, and make missing or stale information honest.

**What the screencast establishes.** The supplied `20261201_175454.mp4` is a silent 5.17-second recording; its subtitle shows the `l` keystroke at 0.649 seconds. At approximately 2 seconds, the open inspector shows `CAPACITY · athena`, eight of eight units occupied, eight charged rows, two queued rows, and collapsed “Not running” groups. One charged row is a `verify monitor`; the others shown are `worker`. The selection has a three-line explanatory strip and existing navigation/copy controls. This is the capacity inspector, not the small top-bar indicator or the provider usage windows.

The useful visual observation is the region occupied by repeated `worker` labels and empty notes. It offers room for models without widening the dialog. Verification, inherited/explicit weights, and queue blockers still need to survive. The recording does not expose these rows’ model values: all models below are illustrative, not claims about the recorded agents.

**Recommended requirement adjustments.**

| Original implication | Proposed requirement | Reason |
| --- | --- | --- |
| Every capacity row has a running model | Every concrete row has an honest model state: recorded, planned, no model, or unknown | Monitors, gates, queues, groups, and absent metadata are different cases |
| “Model” could be `@large` | Prefer the persisted concrete choice; put the originating alias in detail | Aliases can pool providers and change over time |
| A session has one model | Attach identity to the exact turn/record | Successive turns and shared claims can involve different models |
| “Running” means real-time certainty | Show the latest recorded choice with record freshness | There is no universal instantaneous provider-confirmed model feed in the inspected path |
| Add a column to everything | Replace redundant worker labels; preserve meaningful role and blocker information | Better use of existing width |
| Model explains charged weight | Keep model identity independent of accounting | Weight is admission policy, not a model-price estimate |

These refinements should not delay the basic feature. I would exclude model filtering, sorting, grouping, model switching, a new modal, per-model capacity totals, and additional keybindings from the first implementation.

**Implementation evidence.** Inspected revisions: SASE `650adbf3db8f2b7887a7fda2aa770d2cbb2f3984`; sase-core `d7b8758153a79dcf1d94bfd12ade4107caa9936c`. These findings concern those checkouts, not an assumption that the recording ran exactly the same revision.

1. The inspector receives `MachineCapacityReport`, projects it through `capacity_view`, and renders an `OptionList`. It deliberately does not derive accounting from the filtered Agents roster. `MachineCapacityRecordInputs` transports kind, role, timing, and budget, but drops model/provider/effort/alias facts. Holder, rider, and queued view rows likewise lack model fields. This is a data-path addition before a renderer change. [Report projection](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/core/runner_slots/_machine_capacity.py#L310), [view types](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/core/runner_slots/_capacity_view.py), [row construction](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/core/runner_slots/_capacity_view_rows.py#L97).

2. Scan wires already carry `model`, `llm_provider`, `reasoning_effort`, and alias provenance. Rust has a deliberately small `CAPACITY_META_FIELDS` classification projection, but retained candidates are hydrated through the full marker parser. **Do not blindly add model fields to that archive-wide classification projection.** First test the fields already available on retained records; the immediate omission is in the report. Capacity scans skip prompt-step markers, which matters if the requirement expands to arbitrary workflow-step tracking. [Marker wires](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/core/agent_scan_wire_markers.py), [scan options](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/core/runner_slots/_scan.py), [retained-record hydration](https://github.com/sase-org/sase-core/blob/d7b8758153a79dcf1d94bfd12ade4107caa9936c/crates/sase_core/src/agent_scan/scanner.rs#L445).

3. `LaunchSelection` records the concrete provider/model/effort choice. Pooled aliases reserve a choice before launch, then redeem or re-resolve it at invocation. The anonymous top-level prompt path reconciles `agent_meta.json` with that invocation choice. A queued model can therefore be a reservation rather than a guarantee. [Launch selection](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/llm_provider/launch_selection.py), [invocation reconciliation](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/macro/workflow_executor_steps_prompt.py#L148), [metadata publication](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/macro/workflow_executor_steps_prompt_launch.py#L136).

4. Rust already owns recorded-model normalization in `agent_models.rs`: it excludes monitor/gate/other turns, rejects unresolved `@...` aliases, permits a known model with unknown provider, and avoids current defaults. Reuse these semantics. A session’s `latest` model summary must not become a selected monitor’s identity. The existing summary is useful precedent; a batched per-record projection would be preferable to a Python–Rust call for every row render. [Rust identity rules](https://github.com/sase-org/sase-core/blob/d7b8758153a79dcf1d94bfd12ade4107caa9936c/crates/sase_core/src/agent_models.rs), [Python adapter](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/core/agent_models.py).

5. The existing Rich formatter offers familiar provider colors, effort, and alias provenance, but `model_value_text()` also calls alias/provider resolution. Reuse its visual vocabulary, not that resolution behavior for recorded facts. Also avoid `short_model_name()`: an unfamiliar GPT slug can collapse to `gpt`, losing the requested distinction. Prefer a pure recorded-fact formatter and explicit truncation. [Model formatter](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/llm_provider/model_label.py#L30), [short-name helper](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/ace/tui/widgets/_agent_list_helpers.py#L10).

6. Refresh already uses a coalesced background feed. The inspector uses stable `agent:{artifact_dir}` option IDs and restores selection on rebuild. The visible signature includes `record_inputs`, which is a suitable publication path for immutable identity facts. JSON copy exports `machine_capacity_report_to_json_dict`; serializer parity is part of this feature. [Feed/signature](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/ace/tui/actions/event_refresh/_auto_refresh_capacity.py#L26), [screen behavior](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/ace/tui/modals/capacity_inspector_screen.py).

**Visual design.** Make agent identity primary, model secondary, and timing/provenance tertiary. Keep capacity marks left and ages right-aligned. Preserve the section rules, gauge, focus treatment, and dialog footprint. Align the model column across concrete rows. Avoid a badge around every value or a different color for every model family.

Wide sketch, with illustrative identities:

```text
USING CAPACITY ────────────────────────────────────────────── 8 units · 8 agents
     AGENT                         MODEL                 NOTES             AGE
▰1   bob-cli-s9.15.1.1--plan        gpt-6.2-astra                         1h00m
▰1   sase-1w8.3                    gpt-6.2-sol                              23m
▰1   sase-1w8.2--mon               No model              verify · inherited  7m
▰1   bob-cli-s9.14.1.1--3          Unknown               explicit weight     1m

QUEUED ───────────────────────────────────────────────────────────── 2 waiting
     AGENT                         PLANNED MODEL         BLOCKER           AGE
#1   bob-cli-sd.9.1.3              gpt-6.2-sol           needs 1 · free 0     2m
#2   liu                           Pending              needs 1 · free 0    26m
```

The default `worker` text disappears. Meaningful roles such as verification remain in Notes and full selection detail. The queued column is explicitly **Planned model**. An unresolved alias can read `@large (pending)` when space allows; the renderer never resolves it. Keep a short blocker visible on every queued row and the complete explanation in detail.

At compact widths, keep the feature visible rather than hiding the model column:

```text
USING CAPACITY ─────────────────────────── 8 units · 8 agents
▰1   bob-cli-…1.1--plan   gpt-6.2-astra              1h00m
▰1   sase-1w8.2--mon      No model · verify             7m
▰1   bob-cli-…1.1--3      Unknown                       1m

QUEUED · planned models ─────────────────────────── 2 waiting
#1   bob-cli-sd.9.1.3     gpt-6.2-sol                   2m
     needs 1 · free 0 · blocked by capacity
```

These are schematic, not pixel-accurate goldens. Calculate widths from the actual option-list content width, not terminal width: the current modal is 96% wide, capped at 150 cells, with padding, borders, and a scrollbar gutter. The renderer’s wide breakpoint is 96 content cells. Retain that as a starting point, budgeting roughly 24–28 cells each for agent and model at wide sizes. Reduce both budgets at compact sizes; optional effort/provenance should disappear before the model does. Middle-truncate agent identifiers to preserve their turn suffix. Model truncation must show an ellipsis and preserve the full value in detail. Use terminal-cell-aware sizing. At exceptionally small widths, use two lines rather than horizontal overflow. [Current renderer](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/ace/tui/modals/_capacity_inspector_render.py#L216), [modal styles](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/ace/tui/styles.tcss#L11277).

Compact queue rows may need the second blocker line. Ordinary holders should remain one line to preserve scanning density. Meaningful weight/role notes must remain available in the detail strip, and critical unknown-accounting diagnostics must never be hidden to make space for a model. Provider identity can stay in the detail strip instead of competing for row width.

Expand the selected-row detail strip by one logical line, with bounded wrapping:

```text
bob-cli-s9.15.1.1--plan · worker · bob-cli
Model: CODEX(gpt-6.2-astra) @ xhigh ← @large
Charges 1 unit (default weight) · running 1h00m
Claim held alone · Enter jumps to this agent
```

Unknown detail should say “Model not recorded for this turn.” Monitor detail should say “No model — this turn runs a command,” not show the starter’s model. Queue detail should say “Planned model …; selection may change before invocation.” If metadata is stale, describe the value as last recorded and use the record scan time. Full values remain available in copied JSON.

Use existing provider colors sparingly in detail; use restrained secondary text for the row model. Verify selected-row contrast in dark and light themes. Text, not color alone, distinguishes planned, unknown, and no-model states. This applies W3C’s general color principle as a design heuristic, not a claim of terminal WCAG certification. [W3C guidance](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html). Showing everyday identity in the row and provenance on selection applies progressive disclosure to this inspector. [NN/g explanation](https://www.nngroup.com/articles/progressive-disclosure/).

**Identity contract.** Carry optional structured facts, not a preformatted colored string: provider, concrete model, effort, originating alias, and an explicit recorded/planned/not-applicable/unknown state. Preserve available provenance without inventing timestamps for old records.

| Evidence or row | Display rule |
| --- | --- |
| Running agent with persisted invocation choice | Show that recorded model; provider and effort in detail |
| Explicit provider/model in a legacy model field | Normalize with existing Rust recorded-identity rules |
| Known model, missing provider | Show model; provider unknown; no current-catalog guessing |
| Only an unresolved alias | Pending for queued work; unknown concrete model for active work, with alias as context |
| Queued concrete reservation | Planned model, not evidence of an executing invocation |
| Monitor, gate, non-agent record | No model, even if inherited metadata contains one |
| Holder and riders | Each identity belongs to its own concrete row; charging remains unchanged |
| Collapsed group | No invented representative model or concatenated list of models |
| Expanded waiting/inactive member | Planned or last-recorded identity where available, never silently “running” |
| Missing/malformed/older fields | Unknown; retain row, totals, navigation, and diagnostics |

Join on the record identity already present in the report. Do not match display names or session containers. Any future fleet transport must pair identity with machine scope, not try to open remote paths locally.

Do not combine provider from one conflicting source with model or effort from another merely to fill blanks. Prefer the persisted invocation selection for that root turn; any legacy marker fallback needs documented precedence and tests. `run_metadata.json` is not yet a universal replacement: the helper describes runtime facts, but inspected adapters can write `model_id` rather than `model`. Provider-confirmed identity would need a separate normalization contract. [Runtime metadata writer](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/llm_provider/_subprocess_artifacts.py#L71).

**Freshness is the hidden risk.** The feed ticks every ten seconds, but display-triggered full rescans are limited to one every 120 seconds. A matching slot token can reuse cached records irrespective of age. Ten-second polling therefore does not promise a model update within ten seconds. The inspector already distinguishes `scan_current=False` and shows “records changed · rescanning.” [Report cache policy](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/core/runner_slots/_machine_capacity.py).

The normal metadata mutation helper updates the artifact index and invalidates the runner-slot token. Reuse that path for changed launch choices. Fallback begins with retry state and a model override; display the actual invocation choice, not just the configured fallback option. Verify the transition end to end. [Mutation helper](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/axe/run_agent_helpers_artifacts.py#L165), [invalidation](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/core/agent_artifact_index_lifecycle_mutations.py#L122), [fallback transition](https://github.com/sase-org/sase/blob/650adbf3db8f2b7887a7fda2aa770d2cbb2f3984/src/sase/axe/run_agent_exec_retry.py#L541).

For the first release I recommend retaining the authoritative snapshot cadence and making stale record state explicit. The accepted tradeoff is up to roughly the existing rescan interval plus feed scheduling before a changed choice appears. Do not label model evidence fresh solely because `computed_at` advanced. If user testing establishes that fallback visibility within one poll is essential, add bounded active-record identity revalidation to the existing background feed, with its own evidence freshness. Do not remove the archive-scan throttle or add per-row reads to rendering/navigation. This is an as-of-snapshot inspector, not token-level telemetry.

**Implementation implications.** This is a moderate cross-layer feature, not a one-line renderer tweak, but scheduling does not need redesign.

- Preserve model facts in `MachineCapacityReport.record_inputs` and the JSON serializer. Make absent fields backward-tolerant. Carry identity into holder, rider, queued, and expanded-member presentation data; collapsed groups stay aggregate.
- Put new normalization, precedence, and semantic-state rules in sase-core, building on `agent_models.rs`, with a batched binding. Python remains thin transport/adaptation; Rich/Textual owns widths, colors, wrapping, and detail. Do not migrate the entire capacity subsystem just to add the column.
- Change `capacity_inspector_options.py`, `render_capacity_row()`, and `render_detail()` together. Reclaim the worker-kind allocation and retain meaningful exceptions. The existing `OptionList` supports IDs and Rich renderables; a migration to `DataTable` adds scope without a clear benefit here. [Textual OptionList documentation](https://textual.textualize.io/widgets/option_list/).
- Preserve option IDs, selected record, scroll position, and gauge-owner mapping when model facts change. Keep disk reads, config resolution, subprocesses, and provider queries outside the render path.
- Keep CLI facts consistent with copied JSON. Reuse a pure recorded-fact formatter for `sase agent load` where appropriate, without making an unrelated CLI redesign a prerequisite.
- If a new binding is introduced, coordinate Rust wire/binding tests and advance `sase-core-revision.txt` beyond the required core commit. This follows `decisions:rust-core-required`. Alias semantics are informed by `decisions:size-alias-effort-ladder`; existing project labels follow `decisions:project-labels-never-keys`. The audited `tui_perf.md` rules govern refresh and rendering.

**Alternatives.**

| Approach | Benefit | Cost | Judgment |
| --- | --- | --- | --- |
| Model only in selected detail | Minimal width pressure | Requires visiting every row to compare models | Insufficient as primary solution |
| Provider icon only | Compact | Provider does not identify model | Optional decoration |
| Full provider/model/effort/alias appended to names | Complete on very wide screens | Ragged layout and crowded blockers | Keep full form in detail |
| Replace kind with model | Reuses repetitive worker space | Can hide monitor roles | Recommended with explicit no-model states and role notes |
| New model breakdown or model grouping | Answers composition questions | Changes ordering and can imply per-model budgets | Defer |
| Join visible TUI Agent objects | Appears easy | Filters, folds, incomplete loads, and remote views can misattribute or omit models | Reject; enrich the report |

**Acceptance evidence to require.** Extend existing report/view, renderer, feed, and visual tests:

1. Facts survive scan → report → view → JSON. Changing current aliases/defaults cannot relabel an existing turn. Older records degrade to unknown.
2. Monitor/gate fixtures deliberately contain inherited model fields and still show no model. Holder/rider models differ while totals and gauge geometry remain identical.
3. Queue fixtures cover concrete reservations, unresolved aliases, and admission with a different invocation choice. A fallback fixture proves that the actual changed selection replaces the identity; stale snapshots remain visibly stale.
4. A metadata-only change with identical weights/statuses publishes a new visible model. An unchanged report avoids unnecessary rebuilds. Exercise the 120-second throttle explicitly rather than inferring latency from a ten-second tick test.
5. Renderer checks cover long/custom model strings, unknown provider, Unicode cell widths, and compact layout. Visual fixtures include eight holders/two waiters, a monitor, an unknown model, zero-weight work, riders, and long names at existing 120×40 and 80×32 sizes, plus a smaller supported viewport. Inspect dark and light output.
6. Keyboard checks preserve selection/scroll during model changes, keep Enter’s jump target correct, and retain folding/copy. Every queue blocker remains readable through the row and selection detail.
7. Verify no new render-path reads, selection-triggered archive scans, or provider calls. Use the project’s normal verification workflow when implementing.

This research did not run tests, performance benchmarks, a working prototype, or a user study. The uncertainty is coverage of identity persistence across every provider retry, native helper, and multi-step workflow. The inspected anonymous root-invocation path is concrete evidence; it does not prove that every internal sub-invocation publishes a universal current-model fact. Audit the supported paths and show unknown when evidence is insufficient. Do not silently broaden the promise to native helpers that have no capacity row of their own.

**Recommended solution.** Implement an always-visible, aligned model column beside the agent name, replacing repetitive worker text; retain monitor roles and queue blockers, and reveal full provider/model/effort/alias detail on selection. Carry exact recorded turn identity through the authoritative capacity report, normalize it in Rust, and preserve freshness and unknown states. Ship this as a focused improvement to the existing inspector, with honest snapshot latency and unchanged accounting. It delivers comparison at a glance while keeping the interface calm, compact, and trustworthy.
