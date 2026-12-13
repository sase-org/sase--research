---
title: Multiple project tags — compact fan-out with explicit, beautiful completion
researcher: cdx
date: 2026-12-13
task: "~/bob/sase.md#^multiple-project-tags"
status: independent research and design recommendation
---

# Multiple project tags: compact fan-out with explicit completion

**Recommendation:** implement `+bob +sase` as compact syntax for independent project alternatives, and `%m:opus %m:sonnet` as the corresponding model syntax. Lower both into the existing alternation machinery. Preserve replacement as the default completion action; add a visibly labeled, momentary **Add** action. Show the resulting number of agents before submission.

This is a good usability improvement if it remains a small addition to the existing prompt language. It is not a reason to introduce a multi-project agent, a new scheduler, or a second fan-out implementation. The largest risks are ambiguous grouping, accidental Cartesian multiplication, and completion silently deleting an existing selection.

## What the task actually asks

I read the target task and its children through `bob query`, with the task also confirmed by `bob capture-tasks`. The task is **In Progress**. Its substantive requirements are:

1. Support multiple project tags, exemplified by `+bob +sase`.
2. Provide equivalent support for `%m`.
3. Treat the project form as shorthand for `%{ +bob | +sase }`.
4. Retain automatic replacement, including `Ctrl+F` in the composer, as the default.
5. Make non-replacing completion easy, potentially through a new key binding.

The third requirement settles an important ambiguity: this means **one agent per alternative**, not one agent with access to all named projects. A shared multi-repository task remains an ordinary single-project launch whose agent opens additional repositories through `sase repo open`. No change to workspace ownership or instruction composition is needed here.

I researched this independently. I did not inspect the other swarm researchers' reports, transcripts, or findings. No product source was modified and no agents were launched during this investigation.

## Evidence from the current implementation

The inspected snapshots were:

- `sase`: `c341e1a305133f259a0d960438ca871a0650f527`.
- `sase-core`: `3c04c17d07b17868cfa127eb12ab9f3fa53e0ee1`.

### Existing behavior is deliberately scalar

The Rust project-tag scanner recognizes tags outside literal zones and resolves project names, keys, and aliases. Expansion currently converts **every resolved tag** to its VCS workflow reference. Python launch validation rejects multiple targets within a launch unit. A separate embedded-workflow guard also rejects multiple VCS workflows. Removing only the first check would therefore neither implement the intended fan-out nor make the launch reliable. [S1, S2]

Project completion already has a strong replacement contract: remove the query, place the selected target at the earliest existing target or the leading target position, and remove other targets in that segment. Alternatives have special boundaries so a completion inside one branch does not rewrite sibling branches. That is useful behavior to preserve. [S3]

Repeated top-level model directives and multi-positional `%m(opus,sonnet)` are explicitly rejected today, with migration messages pointing to alternation. Parenthesized model directives also carry meaningful keyword metadata, such as `%m(opus, medium=sonnet)`. “Support several models” must not turn those keyword values into additional models. [S4]

### Existing alternation already supplies the desired execution model

Unrelated alternatives form a Cartesian product; matching explicit branch names correlate instead. Nested alternatives expand within their containing branch. `%repeat` has its own sequential behavior. Existing naming, waits, workspace claims, admission, and finalization should remain the authority. [S5]

I ran a read-only probe through the workspace virtual environment and the existing Rust binding. It produced:

| Input | Observed planner result |
| --- | --- |
| `%{+bob \| +sase} Review` | Two slots, containing `+bob Review` and `+sase Review` |
| `%{+bob \| +sase} %{%m:opus \| %m:sonnet} Review` | Four slots, ordered bob/opus, bob/sonnet, sase/opus, sase/sonnet |
| `%{a=+bob \| b=+sase} %{a=fast \| b=thorough} Review` | Two correlated slots, not four |
| `%{+bob} Review` | Two slots: one with the project tag and one without it |
| `%m:opus %m:sonnet Review` | Rejected, with the explicit-alternation migration hint |
| `%m(opus,sonnet) Review` | Rejected, with the explicit-alternation migration hint |

These are planner observations, not end-to-end launch tests. They expose two particularly important implementation constraints: **never wrap a singleton in an alternation**, and **never manufacture named branches merely to obtain attractive agent names**.

### Completion has established keyboard semantics

In the prompt composer, `Ctrl+F` and `Ctrl+L` accept a highlighted completion; Enter submits the text as typed. `Alt+F` already means word motion or word completion, `Ctrl+G` opens the editor, and `Ctrl+Y` opens the workflow editor. Reusing those bindings would introduce avoidable regressions. [S6]

I also inspected the committed project-completion visual snapshot. It already has project accent colors, concise rows, and a border title. The feature should extend that vocabulary, not add a large matrix editor to the composer. [S7]

## Critique and alternatives

| Approach | Advantages | Costs | Judgment |
| --- | --- | --- | --- |
| Only add a completion action that writes `%{...}` | Smallest runtime change; entirely explicit | Does not support the requested hand-typed shorthand; punctuation grows quickly | Useful fallback or intermediate implementation, not the final feature |
| Compact adjacent selector groups, lowered to alternation | Short text; consistent project/model model; reuses proven execution | Requires grouping rules, source-aware diagnostics, and a preview | **Recommended** |
| Gather every project/model occurrence in a segment into an axis | Flexible placement | Distant mentions unexpectedly become launches; unclear pairing and override behavior | Reject for the first version |
| One agent operating in every tagged project | Useful for a different cross-repository task | Changes ownership and context semantics; contradicts the task's explicit example | Separate feature |
| Restore comma-separated model lists immediately | Familiar to former users | Reopens retired grammar and interacts with keyword arguments | Defer; repeated scalar directives are sufficient |

The shorthand saves punctuation, but that alone is a weak justification. Its stronger benefit is that the composer can express **replace this selection** and **add another alternative** directly, with the same actions for projects and models. The feature becomes worthwhile when those two actions and their launch consequences are obvious.

GitHub Actions provides a useful comparison: matrix dimensions generate combinations, while concurrency is controlled separately. Borrow that conceptual distinction, not GitHub's particular limit or its YAML interface. Four planned agents does not mean four agents must run simultaneously. [GitHub matrix documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

## Proposed language contract

### A compact group is adjacent, homogeneous selectors

Recognize a run of two or more project tags separated only by whitespace, or a run of two or more complete scalar model directives separated only by whitespace. Newlines are whitespace; `---` separators, prose, macros, unrelated directives, and enclosing syntax boundaries break a run. Use the existing token and literal-zone machinery, not a regular expression over the whole string.

The composer should place these groups near the beginning of the launch unit, but the parser need not invent a new “header” grammar: a group can occur wherever its constituent selectors are currently active.

```text
+bob +sase %m:opus %m:sonnet Review the README.
```

means:

```text
%{+bob | +sase} %{%m:opus | %m:sonnet} Review the README.
```

It launches all four combinations. Order follows existing alternation axis/source order. No implicit pairing by position and no implicit “last model wins.”

For paired choices, the existing language is already clear:

```text
%{+bob %m:opus | +sase %m:sonnet} Review the README.
```

This launches two agents. Keep explicit alternatives as the escape hatch for pairing, branch-specific prose, branch labels, and complicated composition.

### Examples and boundaries

| Authored prompt | Proposed behavior |
| --- | --- |
| `+bob Review` | Existing single-project behavior |
| `+bob +sase Review` | Two agents |
| `+bob +sase %m:opus Review` | Two agents, each using opus |
| `+bob +sase %m:opus %m:sonnet Review` | Four agents |
| `+bob` then newline then `+sase Review` | Same two-project group |
| `+bob %m:opus +sase %m:sonnet Review` | Error with paired and Cartesian fixes; do not infer intent |
| `+bob Review changes in +sase` | Existing multiple-target error; distant selectors are not implicitly grouped |
| `%{+bob +sase \| +notes} Review` | Three project branches after recursive lowering |
| `+bob +sase Review` then `---` then `+notes Document` | Three total agents; segment scopes stay separate |
| `+bob #gh:some_patch Review` | Existing target conflict; use explicit alternatives |
| `` `+bob +sase` `` in prose | Literal text |
| `chmod +x +r file` | Ordinary text, not an unknown-project list |

Project candidate runs require an existing project signal: an anchored project-like run or a run containing a resolved project tag. Unanchored all-unknown plus words retain today's literal behavior. Once a run is recognized as a project selection, **every member must resolve**. Thus `+bob +saes Review` must report the typo, not quietly launch only bob with the typo left in the prompt.

A residual second workspace target or second model after group lowering still fails the existing per-leaf validation. Two separate project groups in the same scope do not make a useful matrix: each resulting leaf would contain two workspace targets. Report this with a fix rather than choosing an arbitrary grouping.

### Models stay scalar inside each choice

Support both `%m` and `%model`, colon and valid single-positional parenthesized forms. A complete directive is the choice, including its existing effort suffix and keyword metadata:

```text
%m(opus, medium=sonnet) %m(sonnet, medium=haiku) Review
```

lowers to two branches containing those intact directives. Keyword-only model-alias override directives are not choices in this shorthand; keep their current semantics and use explicit alternatives for complex combinations. Keep existing validation of effort conflicts and malformed model arguments.

Do not make `%m(opus,sonnet)` or `%m:opus,sonnet` additional new spellings in this change. Supporting repeated complete directives gives the requested symmetry without reinterpreting argument syntax.

### Duplicates should be visible errors in compact groups

For project choices, compare canonical project identity so `+bob +BOB` or a project plus its alias cannot accidentally create duplicate work. For models, reject duplicate complete specifications; do not merge distinct aliases or specifications merely because they currently resolve to the same model. Their provenance, effort, or alias overrides may differ.

Offer “Remove duplicate” in the editor. The Add action on an already-selected choice should be a no-op with a small “Already selected” message. Deliberately duplicated parallel runs remain available through explicit alternatives. `%repeat` remains sequential and is not a substitute for parallel duplicates.

This is an intentional restriction beyond pure textual equivalence. For valid unique compact groups, the resulting plan must match the explicit form. Do not silently deduplicate a submitted prompt and hide the change in launch count.

## Completion and visual design

### Two actions, no persistent mode

Keep **Replace** as the default. Add a contextual **Add alternative** action, tentatively bound to **Alt+A**. The inspected prompt bindings did not reveal an Alt+A conflict; terminal, tmux, and platform behavior still needs hands-on verification. Make the action configurable and render the actual configured key in hints.

Do not use Ctrl+Shift+F as the only path: it overlaps an existing application action, and modified control keys require careful terminal compatibility testing. Do not change Enter's composer semantics or repurpose Ctrl+L.

| Context | Replace / Ctrl+F (Ctrl+L alias) | Add / Alt+A |
| --- | --- | --- |
| Project completion with `+bob` selected | Select only the highlighted project | Keep bob and add the highlighted project |
| Project completion with `+bob +sase` selected | Replace that scope's selection with one project | Extend the group |
| Whole-model completion or `=alias` / `==model` shortcut | Replace the model selection | Extend the model group |
| Effort value, model keyword value, directory, ordinary word | Existing acceptance | No Add-alternative action |
| Inside an explicit alternative branch | Preserve existing branch-local editing | Add only within that branch; never modify siblings |
| Patch/non-project VCS row | Existing replacement behavior | Initially unavailable; explain that explicit alternation supports this target |

Apply Add through the same structural edit planner as Replace. It removes only the query and inserts the chosen selector beside the existing group; it preserves other axes, prose, fences, and other segments. One acceptance must be one undo step, with the caret after the accepted selector. Dismiss the menu after acceptance; users can type another `+` or model shortcut to continue. A persistent multi-select mode is unnecessary.

For a project whose display name is not tag-shaped, use a valid tag-shaped alias if available. Otherwise Add should direct the user to explicit alternatives rather than quietly creating a second VCS target. Leave single-project replacement behavior unchanged.

### Make the consequence visible in one line

A sketch, using existing project accents and otherwise restrained styling:

```text
╭ Prompt ──────────────────────────────────────────────────╮
│ +bob +sase  %m:opus %m:sonnet                             │
│ Review the README for setup instructions that are stale. │
╰ 2 projects × 2 models → 4 agents · independent runs ──────╯
```

With a project menu open:

```text
projects                                      Selected: 2
  +bob           selected
  +sase          selected
› +notes         Personal notes

Ctrl+F Replace 2 projects     Alt+A Add → 6 agents
```

The count refers to **accepted prompt text** until an action is taken. Merely highlighting `+notes` must not change “4 agents” to “6 agents”; show six only in the Add action hint. Replacement affects only the selected axis, so the two models remain.

Use project colors for project names, ordinary text for model labels, and emphasis for the resulting agent count. Do not depend on color to express membership or error. At narrow widths, shorten to `4 agents`; retain the full formula and project names in an accessible detail view. Use `PROJECT_NAME` through the display snapshot, never storage-directory keys, as required by `decisions:project-labels-never-keys`.

A lightweight details action should show the concrete project/model combinations. Reuse the existing launch review/confirmation surface where appropriate; do not add an extra confirmation for ordinary two-choice launches. If the current settings submit without confirmation, the count should still be visible before Enter.

This is a direct application of visible system status: show the effect of a selection immediately and preserve the user's sense of control. [NN/g, Visibility of System Status](https://www.nngroup.com/articles/visibility-system-status/)

The WAI combobox guidance usefully distinguishes navigating suggestions from accepting them and recommends preserving ordinary editing keys. Its web-specific Enter behavior is not a reason to change SASE's established terminal contract. [WAI-ARIA combobox pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)

### External editors need the same operations

The Rust editor/LSP already returns structural completion edits. Extend the shared edit operation with an explicit `replace` versus `add_alternative` intent; default it to replacement for existing clients. Provide Add through an editor command or code action using the same planner, rather than duplicating every completion row into “replace” and “add” variants.

Standard completion acceptance does not automatically communicate which modifier the user pressed. A SASE editor integration must explicitly invoke the Add operation. The CLI, pasted prompts, and editors without that integration still support the typed shorthand. Do not claim keyboard parity before testing the client integration.

## Architecture: one lowering pass, one fan-out engine

The governing boundary is `decisions:rust-core-required`: shared parsing, grouping, edit semantics, and launch behavior belong in `sase-core`; Python remains orchestration and presentation glue. The resulting leaves still obey `decisions:host-owned-completion` and `decisions:goals-host-binds`. Each leaf is an ordinary single-project agent with the existing host-managed lifecycle.

### Pure core operation

Add a source-aware compact-choice normalization operation beside `project_tag` and `agent_launch`. Its proposed result should contain:

- A normalized representation suitable for the existing alternation planner.
- Choice groups with kind, original source span, ordered options, and resolved project identities where applicable.
- Source mappings for diagnostics and completion edits.
- Structured diagnostics and an expansion-count summary, including an unresolved state.

These are proposed fields, not existing API names. Accept catalog snapshots as inputs; do not perform repository discovery, cloning, or network calls inside this operation.

A minimal implementation may emit explicit alternation text plus source mappings. A structural representation is preferable if source spans are already available in the existing planner. Either way, reuse the existing Cartesian/correlation logic rather than reproduce it in a new helper.

### Ordering and invariants

1. Respect literal, definition, macro-argument, segment, and explicit-alternative boundaries using the established parsers. Process shorthand in each original branch independently.
2. Validate selectors and lower recognized groups before the current one-target checks and before tag canonicalization erases their authored grouping.
3. Emit unnamed alternatives for groups of two or more choices. Preserve scalar selections verbatim. Never emit `%{one}`.
4. Preserve the existing macro/swarm and explicit-alternative expansion phases. Normalize shorthand when a newly produced prompt enters launch planning, but do not recursively rescan rendered adjacent fragments and invent choices that were never grouped in the source.
5. Run the ordinary leaf checks: exactly one workspace target, one model selection, enabled/available project, valid directives, and ordinary admission policy.
6. Bind names and launch through existing paths. Shorthand and explicit equivalents must produce the same ordered semantic slots and naming behavior under a fixed catalog/configuration.

Do not add generated branch labels such as `bob=` or `opus=` for readability. Explicit labels can correlate with other groups; introducing them would change the number of agents. Keep the existing naming allocator and show project/model labels in metadata and the UI.

Normalization must be idempotent. It must also preserve `%m` keyword metadata, alias provenance, effort, and non-selector prompt text. A source map is necessary so a diagnostic points to the user's `+saes`, not an offset in a longer generated `%{...}` string.

### Launch parity and bounded work

Wire the same operation into TUI submission, CLI launch, agent-requested launch preview, typed admission, macro-generated launch units, and replay. Updating only `validate_project_tags_for_launch()` is insufficient. In particular, `build_preview_plan()` must agree with execution or an agent request can pass its `max_slots` allowance and spawn more work than previewed. [S8]

Count before materializing the complete Cartesian product, using checked or saturating arithmetic and the launch surface's existing slot budget. Agent-requested launches already have `max_slots`. I recommend a configurable interactive expansion ceiling as well, initially 64 slots, if no wider launch policy already supplies one. This number is a proposed starting policy, not a benchmark-derived optimum. A refused launch should state the factorization and the supported way to change the limit. A runner concurrency limit is not an expansion-count limit.

Catalog load failure must not silently turn a compact selection into scalar launch behavior. The editor can show “Checking projects…” using a background refresh; authoritative multi-selection planning must obtain a valid snapshot or return a retryable error. Existing fail-open catch paths need specific attention when integrating the new syntax. [S2, S8]

Validate all planned leaves before spawning any for deterministic input errors. Runtime spawn failures remain ordinary partial-launch failures: record which slots started, which failed, and reuse existing recovery. Do not promise an atomic transaction across independent agents or introduce a new rollback system here.

Dispatch should continue sending authored syntax for resolution on the destination machine, as current project tags do. A local catalog can provide an advisory preview; destination validation is authoritative. Do not substitute local storage keys or workspace paths into the remote request.

### Editing and replay must retain intent

Keep both the user-authored compact prompt and its canonical executable representation in launch/history metadata. Preserve the current canonical raw-history contract; add an authored-text field rather than silently redefine old records. Recovering a failed launch should restore the typo and the user's compact grouping. Replaying should revalidate project state and show the recalculated count.

Version any new wire fields according to the repository's compatibility conventions and update Python mirrors, bindings, fixtures, and the `sase-core-revision.txt` pin together. Avoid schema machinery beyond what these actual consumers require.

### Keep typing fast

Live preview uses immutable cached project/model snapshots and pure bounded parsing. Do not read ProjectSpecs, resolve remote providers, execute macros with side effects, or enumerate thousands of expanded prompts on each keystroke. Coalesce asynchronous updates and discard results for stale text. A cheap preview may say “count pending” until the authoritative plan is available; it must not assert a guessed exact count.

These constraints follow `tui_perf.md`. They also keep the visual design calm: immediate highlighting, stable rows, and no flickering warning toast on every incomplete token.

## Explicit requirement adjustments

| Adjustment | Why it is justified |
| --- | --- |
| Limit implicit grouping to adjacent same-kind selectors | Avoid collecting distant prose mentions or guessing pairing from interleaved fields |
| Define project × model as Cartesian, never positional zip | Matches the task's equivalence to existing independent alternations |
| Support repeated scalar `%m` forms first; defer comma lists | Preserves meaningful keyword arguments and keeps the language addition narrow |
| Reject unresolved members and duplicates in a recognized compact group | Prevents typo-dependent partial fan-out and accidental duplicate work |
| Add a visible count and shared preview/execution contract | Additional selections change resource usage and number of independent agents |
| Add a bounded expansion policy where none exists | Queue capacity alone does not prevent a huge Cartesian plan |
| Keep Patch/new-repository alternatives explicit in the first release | Their targets carry semantics beyond a registered project tag |
| Preserve authored text alongside the canonical form | Makes editing, failed-launch recovery, and explanations predictable |

These are recommendations, not requirements discovered in the task note. In particular, the adjacency and duplicate rules should be visible in the eventual user documentation and acceptance examples.

## Delivery sequence and acceptance evidence

**First, implement and verify the semantic core.** Add compact grouping, diagnostics, and equivalence tests in Rust, then expose bindings. Test project and model groups together; implementing one by a special Python loop and the other in Rust would create inconsistent semantics.

**Second, integrate every launch boundary.** Retain existing one-target checks on final leaves. Cover actual CLI/TUI submission, launch-request previews and limits, typed admission, macro-generated prompts, remote resolution, and history. Ship the core dependency/pin before callers rely on the new API.

**Third, ship Replace/Add and the count together.** Update the shared edit planner, composer handlers, configured binding and hints, LSP actions, and language documentation. The new launch count is part of the feature's usability, not optional later polish.

The high-value acceptance cases are:

1. **Equivalence:** compact and explicit forms produce the same ordered leaf project/model/prompt tuples and names, with identical catalogs and a fixed naming base.
2. **Singleton trap:** one selected project or model produces one run; removing one member from a two-member group never creates a default-project extra run.
3. **Scope:** code, disabled regions, frontmatter, macro arguments, explicit branches, and `---` boundaries cannot leak choices into each other.
4. **Errors:** unknown second project, disabled project, missing provider, duplicate aliases, malformed model, residual multiple targets, and excessive slot counts fail before spawn.
5. **Model fidelity:** keyword metadata, per-model effort, aliases, and two distinct aliases resolving to the same concrete model survive unchanged.
6. **Correlation:** shorthand never adds named correlation keys; existing explicit named alternatives retain their behavior.
7. **Composition:** `%repeat`, waits, explicit alternatives, and macro fan-out match the explicit equivalent rather than a newly invented ordering.
8. **Editing:** Replace remains the default; Add preserves existing choices; Undo reverses one action; caret offsets work with Unicode preceding the selector; sibling branches remain intact.
9. **Preview parity:** authoritative count equals admitted logical slots, including the agent-request `max_slots` check; stale previews never get submitted as current.
10. **Visual and interaction review:** inspect narrow/wide and dark/light snapshots, keyboard-only operation, long names, unresolved catalogs, selection markers, and replacement of a group containing several choices. Test Alt+A in the actual supported terminals/tmux setup.

A short usability check should ask someone to (a) switch projects, (b) add one project, (c) add a model, and (d) predict the number of agents before submitting. If they cannot predict four runs from two projects and two models, improve the labels and preview before expanding the syntax.

## Sources, confidence, and limits

Internal source references below are repository-relative to the snapshots recorded above. They were read locally through the authorized checkouts, not fetched from a peer report.

- **S1:** `sase-core/crates/sase_core/src/project_tag/{scan,resolve,expand,wire}.rs`; `sase/docs/reference/macros/reference-syntax.md`.
- **S2:** `sase/src/sase/project_tags/tags.py`; `sase/src/sase/macro/workflow_executor_steps_embedded_expand.py`; `sase/src/sase/agent/launch_cwd_guards.py`; `sase/tests/test_project_tag_launch.py`.
- **S3:** `sase-core/crates/sase_core/src/project_tag/accept.rs`; `sase/tests/test_project_tags_trigger.py`; `sase/src/sase/ace/tui/widgets/_file_completion_accept_kinds.py`.
- **S4:** `sase/src/sase/macro/_directive_alt.py`; `sase/src/sase/macro/_directive_edit_model.py`; `sase/tests/test_directives_split_models.py`; `sase-core/crates/sase_core/src/editor/model_alias_shortcut.rs`.
- **S5:** `sase-core/crates/sase_core/src/agent_launch/fanout.rs` and `tests/fanout.rs`; `sase/src/sase/macro/_directive_alt_naming.py`; `sase/docs/reference/macros/directive-composition.md`.
- **S6:** `sase/src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py`; `prompt_text_area.py`; `vim_text_area.py`; `sase/src/sase/default_config.yml`; `sase/docs/reference/tui/prompt-completion.md`.
- **S7:** `sase/tests/ace/tui/visual/snapshots/png/vcs_project_completion_panel_120x40.png`.
- **S8:** `sase/src/sase/agent/launch_cwd_agents.py`; `launch_request_planning.py`; `launch_request.py`; `sase/src/sase/core/agent_launch_facade.py`; `sase-core/crates/sase_macro_lsp/src/lsp_convert.rs`.
- Audited task source: `~/bob/sase.md`, block `^multiple-project-tags`, task and child lines approximately 123–130 at read time.
- Governing audited memory: `macros.md`, `tui.md`, `tui_perf.md`, `glossary:project-tag`, `decisions:rust-core-required`, `decisions:project-labels-never-keys`, `decisions:host-owned-completion`, and `decisions:goals-host-binds`.

Confidence is high in the current scalar restrictions, completion replacement behavior, and alternation reuse opportunity; they are supported by code, tests, and the planner probe. The exact Add binding, 64-slot starting ceiling, and visual density are design judgments requiring interaction testing. I did not benchmark rendering, run provider processes, test remote dispatch, or prototype an LSP client action. External documentation was consulted as supporting design precedent, not as evidence that SASE already implements those behaviors.

## Recommended solution

Proceed with **compact adjacent project/model alternatives lowered by the Rust core into the existing fan-out engine**. Keep each resulting agent single-project, preserve default replacement, and introduce one contextual **Add alternative** action with a visible launch count. Preserve explicit `%{...}` for pairing and complex composition.

The first release should include the scalar/duplicate/unknown rules, preview parity, and undo-safe shared edits. Defer comma-separated models, implicit pairing, Patch shorthand, and any multi-project workspace redesign. That produces a useful feature whose text is short, whose effects are predictable, and whose interface stays recognizably SASE.
