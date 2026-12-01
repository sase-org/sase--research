# Apply prompt placeholders without launching agents

Independent research by **cdx**, 2026-12-01.

**Recommendation:** add an explicit **Apply placeholders** action, defaulting to **Ctrl+S**, that replaces the supplied raw `<...>` values and returns to the same composer. It must accept partial fills, preserve unanswered tags, and remain separate from both launch and stash. The substitution engine already supports this. The substantial work is preserving the originating composer panes until the user actually chooses to launch.

This is a research recommendation, not an implemented change. I independently inspected the SASE source and Rust backend, consulted official Textual documentation, and ran small isolated probes. I did not read or consult the other swarm researchers' reports or findings.

## Why the idea is useful, and what I would change

The motivating workflow is sound. A draft can become more concrete as agents finish, while still being unready to execute. Filling a known filename is an editing operation; requiring launch intent to access structured replacement unnecessarily couples authoring to execution. Applying one value everywhere it occurs also avoids missed manual replacements.

For example, start with:

```text
Compare <first report> with <second report>.
Quote the strongest evidence from <first report>.
```

After supplying only `first report = analysis-a.md`, Apply should produce:

```text
Compare analysis-a.md with <second report>.
Quote the strongest evidence from analysis-a.md.
```

The composer remains open. The user can inspect, undo, edit further, or use the existing stash command. On the next input-collection visit, only `<second report>` remains.

I would explicitly adjust the requirements as follows:

1. **Partial application is required.** Requiring every field would defeat the example involving independently finishing agents. Blank means “leave unresolved,” not “replace with an empty string.”
2. **Apply is an editor operation, not persistence.** It does not stash, update a pinned stash, save a macro definition, or launch. Use the existing stash/save operations afterward. The button should say “Apply placeholders,” not merely “Save.”
3. **The original pane must survive input collection.** This is essential in stacks, not just a desirable refinement. Current selected-pane submission removes the pane before the input modal appears.
4. **Give editing a safe entry point.** Add a `p` choice labeled “Fill placeholders in current pane” to the submit chooser. This opens the same form in edit-only mode, with no Launch button or launch fallback. If there are no raw placeholders, report that and stay in the composer. Users should not have to select Launch to perform an editing task.
5. **Scope the first release to raw `<...>` placeholders.** Declared `input:`/Jinja inputs have different semantics. Preserve their declarations and expressions when applying raw placeholders. The mixed-form limitation and proposed handling are explicit below.
6. **Resolve the nearby Ctrl+S inconsistency deliberately.** The submit chooser currently binds Ctrl+S to “Submit all.” I recommend retiring that alias while preserving its explicit `a`/Enter launch actions. This is a compatibility change, not something to slip into a modal patch unnoticed.

The first three are necessary for the requested behavior. The fourth makes the feature safer and easier to discover. The last two bound complexity and keep the shortcut understandable.

## What the current implementation actually does

The reviewed SASE checkout was at `550d2d5db0b78670c8a058a4b9c6a903081bf628`; the opened `sase-core` checkout was at `d7b8758153a79dcf1d94bfd12ade4107caa9936c`. Runtime probes used Textual **8.0.1** and `sase-core-rs` **0.43.3**. These runtime and checkout versions are recorded separately; I did not assume the installed wheel was built from the opened Rust commit.

| Area | Evidence and consequence |
| --- | --- |
| Collection plan | `build_prompt_input_plan()` in `src/sase/agent/prompt_placeholder_inputs.py:53` scans the body, excludes YAML frontmatter, deduplicates raw placeholders, and includes declared inputs. `ace.prompt_inputs.collect_raw_placeholders` controls automatic raw collection. |
| Modal | `InputCollectionModal` in `src/sase/ace/tui/modals/input_collection_modal.py:41` returns `PromptInputValues` or `None`. It has Launch and Cancel, with no Apply result. |
| Validation | `_all_valid():258` requires every raw field to be nonempty or marked literal, plus valid declared inputs. Applying a subset needs a separate predicate. |
| Enter behavior | `on_single_line_vim_text_area_submitted():297` advances through fields and then invokes `_try_confirm()`. At the last field, Enter can launch. |
| Launch callback | `_collect_prompt_inputs_then_launch()` in `src/sase/ace/tui/actions/agent_workflow/_launch_prompt_inputs.py:110` treats every non-None value result as launch intent, records placeholder names, renders inputs, and calls `_launch_resolved_prompt()`. |
| Raw replacement | `src/sase/macro/raw_placeholders.py` delegates to Rust. `crates/sase_core/src/editor/placeholder.rs:135` replaces mapped raw spans in one pass, leaving omitted names untouched. |
| Full input renderer | `apply_prompt_input_values():95` also invokes `render_prompt_with_inputs()` in `src/sase/agent/prompt_inputs.py:137`. That validates required inputs, renders Jinja, and removes consumed `input`/`inputs` declarations. It is not a general draft-edit function. |
| Selected-pane submission | `_commit_prepared_submission()` in `src/sase/ace/tui/widgets/_prompt_input_bar_submission_actions.py:368` removes the selected pane and rebuilds the remaining stack before the app opens input collection. |
| Launch acceptance | `_accept_resolved_launch()` in `src/sase/ace/tui/actions/agent_workflow/_launch_submission.py:192` creates pending launch state and consumes the whole composer when applicable. Apply must never enter this path. |

The source links in the evidence inventory below pin these observations to the reviewed revisions.

### The main implementation trap: a missing origin pane

A single-pane composer remains mounted while the input form is open, which makes a tiny callback patch appear plausible. A selected-pane submission from a multi-pane stack is different: the originating pane is already gone. `Submitted` currently carries the joined text, mode, and scope booleans; it does not carry an origin pane handle.

I reproduced the removal order using the real `_commit_prepared_submission()` method with a minimal harness that only logged its message. Given two panes, the logged Submitted event already saw just the other pane in the stack. No agent was launched by this probe.

Consequently, “find the current text area and load the resolved text” can overwrite a sibling pane. Reconstructing a removed pane from the submitted string would also discard editor history and risk losing its identity, cursor, binding, or original placement. The correct change is to defer consumption of the originating pane until launch acceptance, retaining an explicit source snapshot across collection.

There is already a useful local precedent: `HistoryRequested` in `_prompt_input_bar_messages.py:313` carries origin bar, text area, and generation-scoped pane ID specifically to avoid editing whichever pane happens to be active when a modal closes. `_PreparedSubmission` and `_prepared_submission_is_current()` already capture/check stronger stack state for delayed submission. Reuse those ideas instead of introducing another generic DOM lookup.

### The replacement engine already supports the core request

Isolated runtime probes returned:

| Input and supplied mapping | Result |
| --- | --- |
| `Compare <a> with <b>; again <a>.`, `a=first.md` | `Compare first.md with <b>; again first.md.` |
| Raw `<a>` alongside backticked and fenced `<a>`, `a=first.md` | Only the raw occurrence changed. |
| `<a> <b>`, `a=<b>`, `b=done` | `<b> done`; inserted values were not rescanned. |
| `<a> <b>`, `a=""` | ` <b>`; an explicitly supplied empty string deletes the tag. |
| `<résumé> <Résumé>`, `résumé=完成` | `完成 <Résumé>`; matching is exact and case-sensitive. |

The empty-value result is why Apply must omit unanswered keys, not submit every field with its default empty string. Preserve whitespace in nonempty values to match existing raw-value semantics; do not introduce `.strip()` normalization casually. Deliberate empty replacements can be a later, explicit control if needed.

The established literal zones include inline code, fenced code, and `%macros_enabled:false` regions. Keep using the canonical engine; a Python regex or global `str.replace()` would be a regression. Values that introduce another raw placeholder should be collected on a later visit, never recursively expanded in the same Apply operation. The operation does not expand macro bodies, resolve files, or reinterpret filename values.

## Keybinding choice

| Candidate | Assessment |
| --- | --- |
| **Ctrl+S** | Best default. It already means stash in the composer and save/confirm in many forms. In the input form it can mean committing the supplied edits back to the draft. Clearly label the action and keep its scope local. |
| Ctrl+A | “Apply” mnemonic is outweighed by existing start-of-line behavior and Vim number increment. |
| Ctrl+E | Conflicts with end-of-line editing in these fields. |
| Ctrl+R | Conflicts with Vim redo and other history/replacement associations. |
| Ctrl+Enter / Shift+Enter | Suggest an alternate submission action and require terminal-specific verification. Poor sole defaults for a portable terminal editing action. |
| Alt+Enter | Weak terminal portability and a submission association. |
| Plain `a`, `s`, or `p` | Appropriate inside a non-editing chooser, but would consume ordinary input text in the fields. |
| F2 | Reasonable user-configured fallback, but less memorable than Ctrl+S. |

These field conflicts are grounded in SASE's `VimTextArea` bindings, not just general shortcut conventions. Textual also documents terminal differences and recommends checking actual emitted keys with `textual keys`; I did not test a physical terminal matrix. [Textual keyboard FAQ](https://textual.textualize.io/FAQ/#why-do-some-key-combinations-never-make-it-to-my-app)

Ctrl+S has a historical software-flow-control concern, but it is not a sufficient reason to reject it here. The installed Textual Linux driver's `_patch_iflag()` explicitly clears IXON and IXOFF, and SASE already uses this chord. Terminal/multiplexer interception remains a practical smoke-test concern. Software flow control's Ctrl+S/Ctrl+Q association is documented by [GNU Screen](https://www.gnu.org/software/screen/manual/screen.pdf#page=39).

The more immediate concern is local: `PromptSubmitChoiceModal` binds Ctrl+S to **Submit all**. The desired end state is that Ctrl+S in this authoring flow never means launching agents. Retire that chooser alias in an explicit compatibility change; leave `a` and Enter intact. If it must remain reachable during migration, follow the project's `sase_flags.md` sunset procedure. Do not make removal of a legacy alias an undocumented side effect of adding Apply. If migration is deferred, document the inconsistency prominently rather than claiming Ctrl+S is universally safe throughout the existing flow.

The modal should expose a visible **Apply placeholders** button and footer hint (`^s apply placeholders`). Register the binding on that modal, active from both INSERT and NORMAL field modes and from buttons/literal rows. Textual's binding precedence matters; a priority modal binding can claim it before focused editors. Tests must confirm it cannot reach an app-level Ctrl+S action. [Textual input and binding guide](https://textual.textualize.io/guide/input/#bindings)

Applying and then pressing Ctrl+S again in the composer naturally stashes the edited active pane. Those are two deliberate presses. Do not propagate the first event through the modal dismissal and accidentally stash immediately.

## Proposed behavior contract

| User action/state | Required behavior |
| --- | --- |
| Apply with some raw values supplied | Replace those exact names throughout the captured target scope, preserve other tags, return focus to the originating composer. |
| Apply with all raw values supplied | Same behavior; completeness must never turn Apply into Launch. |
| All blank, or only keep-literal rows | No document changes. Disable Apply or show “No placeholder values to apply”; keep the form available. |
| Keep literal | Exclude that row from replacement, even if its hidden editor retains text. |
| Cancel | Discard form changes and preserve the source draft and panes. Keep existing INSERT-Esc/NORMAL-Esc behavior. |
| Launch | Preserve current complete-form validation and intentional literal behavior; use the launch renderer only here. |
| Selected-pane scope | Edit only the captured pane; never a sibling selected later. |
| Whole-stack scope | Edit only captured agent panes; preserve order, IDs, frontmatter, auxiliary panes, and bindings. Apply the same name consistently across the intended scope. |
| Origin closed, rebuilt, or changed incompatibly | Reject applying to the stale origin; keep the collected values available for recovery rather than dismissing and losing them. |
| Invocation without a composer | Do not expose Apply. Existing external-editor/relaunch callers lack the destination this feature promises. |

Keep empty/unanswered tags distinct from “keep literal.” Today, Ctrl+L is a launch-time instruction to leave a tag in the executed text; it does not permanently escape the source. Applying other values should not mark unresolved tags literal, inject backticks, or suppress their next collection.

For the new chooser `p` entry, use current-pane scope in its label. In its edit-only form, Enter advances fields and ends on Apply; it never launches. In the existing launch form, preserve current Enter-to-launch behavior initially, with a clear Launch button and hint. Making last-field Enter always return to editing would be a separate behavioral change, not a prerequisite for this request.

Do not automatically stash. Automatic stash would hide the result, choose a persistence scope, and potentially interact with pinned-stash update rules. Keeping the draft visible makes the operation easier to understand and verify. An apply-and-stash shortcut could be considered after actual usage establishes a need.

### Declared inputs: a deliberately bounded first release

The first release should transform raw placeholders only, leaving frontmatter, Jinja expressions, macros, and declared defaults unchanged. For example, applying `<file>` in a prompt that also contains `{{ service }}` must not require `service` or consume its declaration.

A probe confirmed that calling the existing full renderer with only the raw value raises `PromptInputError: Missing required input 'service'`. Even when declared inputs are complete, the renderer removes their declarations. That is materially more than substituting raw tags in an editable draft.

For mixed forms, use this concrete minimum policy:

- The edit-only `p` path displays raw fields only and states that declared inputs are collected at launch.
- The existing launch form offers Apply for raw fields without requiring declared validity **provided no declared field has been edited**.
- If declared fields have edits, disable Apply with an inline explanation that those values cannot yet be saved into the draft. Keep the form and values intact; do not silently discard them on Apply. Track edits relative to initial state, not merely the presence of defaults.
- Declared-input-only forms keep their existing behavior and do not show this raw-placeholder action.

This is an explicit first-release limitation. It favors preserving user input over pretending that partial Jinja evaluation is simple. If preserving declared values across stash becomes a requirement, design typed draft bindings as a separate feature. Arbitrary partial rendering of Jinja conditionals, loops, and filters is not equivalent to replacing independent angle-bracket tags.

## Implementation shape and boundaries

Use an explicit result discriminant, conceptually `ApplyPlaceholders(values)` versus `Launch(values)` versus cancellation. Do not infer intent from completeness, an empty dictionary, a magic boolean mixed into values, or which field currently has focus.

There should be a single guarded completion controller owning the collection result and the captured composer origin. A modal that dismisses immediately and only afterward discovers that its destination is stale loses all entered values; validate/apply before dismissal or keep the result in recoverable controller state. One-shot handling should make duplicate button/key messages harmless.

For composer launches, defer selected-pane removal until the launch is accepted. Pass a captured origin/scope through the event boundary, or open collection before the destructive submission step. Existing submission snapshots provide the required state checks. Do not post a normal Submitted event for Apply, and do not feed an already-collected launch back through collection; that can re-prompt tags intentionally kept literal.

The branches should have visibly different destinations:

```text
captured composer + form
  Apply  -> validate origin -> replace raw spans -> retain composer
  Launch -> validate complete values -> render launch prompt -> accept launch
  Cancel -> retain original composer
```

The Apply branch must bypass `_launch_resolved_prompt()`, `_accept_resolved_launch()`, dispatch/hold/provider launch guards, launch prediction recording, pending launch records, and launched-prompt history. Ordinary later stash/save actions remain unchanged. Common-placeholder learning is distinct from execution history; for a minimal change, leave its existing launch recording in the launch branch rather than adding incidental writes to Apply.

Keep source identity and editor state intact. Update the existing mounted pane text through an undoable edit and synchronize the stack model. Do not `load_text()` or join-and-reparse the stack: Textual documents that `load_text()` clears history, while reparsing can change pane boundaries and whitespace. Use an explicit edit-history checkpoint before and after replacement so one undo per affected pane restores its substitutions; do not promise a new stack-wide undo facility. Preserve selection/cursor meaning where possible, clamp safely, restore focus/mode, and refresh highlights/dirty state. [Textual TextArea editing and history](https://textual.textualize.io/widgets/text_area/)

Reuse `substitute_raw_placeholders()` on the original body text through the existing Rust facade. The canonical frontmatter is already separate in the composer stack; preserve it verbatim. When deriving edits for multiple panes, preserve the canonical scanner's literal-zone context and map to original pane identities. Never split the *result* on `---`: a replacement value or existing authored separator must not reorganize the stack during Apply.

The governing architectural decision is **`decisions:rust-core-required`**. Deterministic parsing/replacement rules shared by another frontend belong in Rust. This feature may need no new Rust behavior at all, because partial replacement already works. Textual result routing, focus, editor history, and captured pane identity can stay in Python. If implementation needs a shared edit-plan/frontmatter API, add it in `sase-core`, expose/test the binding, and advance `sase-core-revision.txt`; do not build a parallel Python parser.

Likely change surfaces are the input modal, launch-input coordinator, submission preparation/acceptance, and message origin payloads. The chooser gets its separate edit-only entry. Help text and `docs/reference/tui/prompt-input.md`/`prompt-stacks.md` should describe scope, partial fills, and Enter behavior. If remapping is supported, add a focused `prompt_inputs` keymap scope with `apply_placeholders: "ctrl+s"` through the typed registry, loader, validation, and `src/sase/default_config.yml`; that scope does not exist today, so adding an otherwise unused YAML key is insufficient. Do not register this as a global app shortcut.

## Alternatives and tradeoffs

**Only add Ctrl+S to the modal:** superficially small, but insufficient. The current result contract means launch, selected-pane origins can already be gone, and full rendering rejects missing declared inputs.

**Apply and stash immediately:** convenient for one workflow but couples transformation with persistence and deprives users of a visible result. Keep these composable.

**Replace on every field edit:** eliminates a final action but makes Cancel and Undo more complicated, mutates the source while values are incomplete, and complicates changing an earlier value. An explicit Apply fits the existing modal better.

**Store unresolved template plus bindings in the stash:** supports revisiting values and typed inputs elegantly, but introduces a second editable representation, serialization/versioning, binding invalidation after manual text changes, and stash compatibility work. The motivating need is satisfied by replacing text; do not add this architecture yet.

**Use artifact references or agent dependencies instead of filenames:** helpful where there is already a stable output identity, but it does not replace the requested feature. A dependency can wait for an agent without knowing which of several outputs the user wants to cite. Automatic result discovery/binding would be a separate design with different ambiguity and failure cases.

The proposed work is therefore worthwhile but larger than a keybinding addition. The high-risk part is composer lifecycle and launch isolation, not replacement syntax. Avoid expanding it into general partial template evaluation or asynchronous artifact binding.

## Verification needed before shipping

Build on existing tests instead of only unit-testing a new button handler:

1. Extend `tests/ace/tui/modals/test_input_collection_modal.py`: partial Apply enabled independently of Launch, last field behavior in both modes, literal exclusions, empty/no-op handling, mixed declared-field guard, and actual Ctrl+S in INSERT/NORMAL/button focus.
2. Extend `tests/ace/tui/test_prompt_input_collection_launch.py`: separate result branches; Apply creates no launch task, pending launch, execution history, or prediction signal; normal Launch remains unchanged; no collection rerun for literal tags.
3. Add a real multi-pane composer test through chooser/current submission and the modal: Apply and Cancel retain the original pane; sibling text and IDs remain unchanged; accepted Launch consumes only its intended pane. The minimal probe above establishes the risk, but does not replace this integration test.
4. Exercise whole-stack scope, common names across panes, shared frontmatter, auxiliary panes, bound-source dirty state, stale sessions, and duplicate callbacks.
5. Verify a complete use case: restore stash, fill one of two tags, Apply, stash using the existing command, restore again, and collect only the remaining tag. Include pinned-stash behavior without silently overwriting the pinned record.
6. Verify undo/redo preserves older edit history; Unicode and whitespace survive; blank raw fields are omitted; protected literal zones remain protected; inserted placeholder syntax is not recursively substituted.
7. Review modal layout at narrow widths and keyboard navigation; smoke-test the user's actual terminal/multiplexer path. Run the project's required checks for the changed repositories when implementing. This research did not modify application code or run a full test suite.

## Evidence inventory

All repository evidence was read from authorized local checkouts. Links below identify the reviewed source revisions for future reviewers; no other swarm report supplied evidence.

- [SASE input modal](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/modals/input_collection_modal.py), [collection plan and values](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/agent/prompt_placeholder_inputs.py), [declared-input rendering](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/agent/prompt_inputs.py).
- [Launch-input coordinator](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/actions/agent_workflow/_launch_prompt_inputs.py), [submission snapshot and pane removal](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/widgets/_prompt_input_bar_submission_actions.py), [launch acceptance](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/actions/agent_workflow/_launch_submission.py).
- [Chooser keybindings](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/modals/prompt_submit_choice_modal.py), [composer Ctrl+S handler](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py), [Vim field bindings](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/widgets/vim_text_area.py).
- [Origin-aware message precedent](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/widgets/_prompt_input_bar_messages.py), [stack state](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/widgets/_prompt_stack_state.py), [configured keymap registry](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/src/sase/ace/tui/keymaps/registry.py).
- [Rust placeholder scanner and substitution](https://github.com/sase-org/sase-core/blob/d7b8758153a79dcf1d94bfd12ade4107caa9936c/crates/sase_core/src/editor/placeholder.rs), [Python facade tests](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/tests/macro/test_raw_placeholders.py), [input plan tests](https://github.com/sase-org/sase/blob/550d2d5db0b78670c8a058a4b9c6a903081bf628/tests/agent/test_prompt_placeholder_inputs.py).
- Audited project memory: decisions roster, `decisions:rust-core-required`, `tui.md`, `ace.md`, `sase_flags.md`, `sase_artifacts.md`, and composer/stash glossary definitions.
- External primary references: the official Textual and GNU documentation linked beside the claims above. Runtime probes were read-only or in-memory harnesses; they establish specific behavior, not end-to-end terminal verification.

## Recommended solution

**Implement Ctrl+S → Apply placeholders as an explicit, undoable, partial raw-placeholder edit that returns to the same composer.** Preserve unanswered tags, frontmatter, pane identity, and older editing history. Keep stash and launch separate. Add the chooser's `p` edit-only entry so this workflow never requires launch intent, and deliberately retire the chooser's conflicting Ctrl+S launch alias through the applicable compatibility process.

Use the existing Rust substitution engine. Spend the implementation effort on an explicit Apply/Launch result, a guarded origin snapshot, and delaying pane consumption until launch acceptance. Scope the initial release to raw placeholders with the stated mixed-input limitation. This solves the actual filename-and-re-stash workflow without introducing a second template storage model or partial Jinja evaluation.
