# Research: Applying Raw Placeholder Values Without Submitting in the Prompt Composer

## 1. Executive Summary

**Verdict:** The core idea—letting you substitute one or more raw `<placeholder>` values back into a prompt draft without launching any agents—is **genuinely valuable and worth building**. It directly fits SASE's real-world human-in-the-loop workflow (staging drafts with `<plan_file>` / `<report>` tags while upstream agents run, filling values incrementally as agents complete, and re-stashing).

However, implementing this **only** as a keymap inside the submit-triggered `InputCollectionModal` has a major ergonomic and safety flaw: **you have to pretend to launch the prompt** (`Enter` → `PromptSubmitChoiceModal` → potentially a `TODO` warning dialog) just to reach the placeholder form, and if no live placeholders remain you **accidentally launch an agent**.

**Recommended solution (Dual-Entry Model):**

1. **In-modal apply keymap (`Ctrl+S`) + explicit `Apply` button inside `InputCollectionModal`** (launch mode): lets you bail out of an in-progress launch at any point—including with a **partial fill** (1 of *N* placeholders)—and bake your typed values back into the Prompt Composer without launching.
2. **Direct composer entry (`g<` in NORMAL mode / `Ctrl+G <` in INSERT & NORMAL modes):** opens `InputCollectionModal` directly in dedicated **Apply mode** (no submit chooser, no `TODO` confirmation, zero accidental-launch risk, `Enter` on the last field applies instead of launching). Only hinted in the `g`/`Ctrl+G` bar when raw `<...>` tags exist in the draft.
3. **Per-pane in-place substitution via `_replace_via_keyboard`:** reuses `sase-core`'s existing `substitute_raw_placeholders` (**zero Rust core changes required**), preserves multi-pane boundaries (even if a replacement contains `---`), preserves Vim single-step undo (`u`), cursor position, frontmatter, bound macro targets, and auxiliary panes.
4. **Defer single-pane (`g<enter>` / chooser `c`) removal until launch acceptance:** fixes both a pre-existing cancel data-loss bug and makes `Apply` work seamlessly for single-pane stack submissions.

---

## 2. Current Architecture & Codebase Ground Truth

Tracing the existing prompt-composer placeholder pipeline establishes what is already built and where the boundaries sit:

| Layer | File | Current Responsibility |
| --- | --- | --- |
| Rust core (`sase-core`) | `crates/sase_core/src/editor/placeholder.rs` | `raw_placeholder_fields` scans single-line `<...>` spans excluding literal zones (inline backticks, fenced code, `%macros_enabled:false`). **`substitute_raw_placeholders(text, values)` already performs partial single-pass left-to-right substitution**: any placeholder absent from `values` stays untouched. |
| Python Rust facade | `src/sase/macro/raw_placeholders.py` | Thin typed wrapper (`RawPlaceholderField`, `raw_placeholder_fields`, `substitute_raw_placeholders`). Compliant with `decisions:rust-core-required`. |
| Launch input planner | `src/sase/agent/prompt_placeholder_inputs.py` | `build_prompt_input_plan(prompt)` combines raw placeholders (gated by `ace.prompt_inputs.collect_raw_placeholders`) with frontmatter `input:` declarations. `apply_prompt_input_values` runs `substitute_raw_placeholders` on the body, then `render_prompt_with_inputs` (full Jinja2 + removes `input:` frontmatter). |
| Frontmatter input renderer | `src/sase/agent/prompt_inputs.py` | `render_prompt_with_inputs` requires *every* required declared input (`StrictUndefined`), evaluates all Jinja2 (`{% if %}`, `{% for %}`), and strips the `input:`/`inputs:` frontmatter keys. Cannot safely partially render. |
| Prompt Inputs modal | `src/sase/ace/tui/modals/input_collection_modal.py` | `InputCollectionModal(ModalScreen[PromptInputValues | None])`. Renders raw placeholders (`SingleLineVimTextArea`, no completion) above `TypedInputForm` declared inputs. Currently binary exit: `Launch N agent(s)` (disabled until `_all_valid()`) or `Cancel` (`None`). |
| Launch hook | `src/sase/ace/tui/actions/agent_workflow/_launch_prompt_inputs.py` | `_finish_agent_launch` opens `InputCollectionModal` when `plan.needs_collection`, records pre-substitution placeholders via `record_prompt_placeholders`, substitutes, and calls `_launch_resolved_prompt`. |
| Composer submission | `src/sase/ace/tui/widgets/_prompt_input_bar_submission_actions.py` | Handles `Enter` (submit chooser), `g<enter>` (selected pane), and `TODO` confirmation modal before posting `PromptInputBar.Submitted`. |

**Key architectural fact:** Under `decisions:rust-core-required`, shared placeholder parsing and substitution belong in `sase-core`—and **`substitute_raw_placeholders` in `sase-core` already supports partial substitution natively** (`placeholder.rs:135-161`). No `sase-core` commit or `sase-core-revision.txt` bump is needed.

---

## 3. Critique of the Original Plan

### What Is Strong About the Idea

1. **Solves a real multi-occurrence, multi-pane editing pain point.** A single placeholder like `<plan_file>` often appears 2–4 times across a prompt or across multiple panes in a stack. `InputCollectionModal` already deduplicates tags, displays `×N` counts and surrounding context snippets, and replaces every non-literal occurrence in one pass while respecting backticks and fenced code blocks.
2. **Validates a durable workflow.** Stashing a draft while upstream agents run—and filling in output paths as agents complete—is not merely missing automation (`%wait` cannot replace human review when the next prompt's wording or launch timing depends on reading an agent's output first). Incremental placeholder fill belongs in the authoring loop.
3. **Minimal conceptual surface.** Reusing `InputCollectionModal` avoids inventing a brand-new modal widget or learning a separate UI layout.

### Four Concrete Flaws With Doing *Only* an In-Modal Keymap on Submit

#### Flaw 1: The "Pretend-to-Launch" Anti-Pattern
Today, the *only* way to open `InputCollectionModal` is to submit the prompt:
1. Press `Enter` → opens `PromptSubmitChoiceModal` (`"Launch prompt?"` or `"Submit prompt stack"`, because `ace.prompt_submission.confirm_on_enter` defaults to `true`).
2. Press `Enter` / `s` / `a` to confirm launch.
3. **If the draft contains any visible `TODO` marker**—extremely common on a half-finished stashed prompt waiting on running agents—`ConfirmActionModal` (`"Launch prompt with TODOs? Launch it anyway?"`, default **Keep editing**) intercepts submission *before* `InputCollectionModal` ever opens (`_prompt_input_bar_submission_actions.py:293-330`). The user must deliberately override a launch-safety warning just to fill a placeholder.
4. `InputCollectionModal` opens with title `"Fill in this prompt"` and primary button `"Launch 1 agent"`, even though the user never wanted to launch.

#### Flaw 2: The Accidental-Launch Footgun
Because the entry gesture is indistinguishable from launching, any mistake about whether a live placeholder still exists in the draft causes an **immediate unintended agent launch**:
- You already replaced the last placeholder earlier and forgot.
- The remaining `<foo>` tag is inside inline backticks `` `<foo>` `` or a fenced code block (literal zone → `plan.needs_collection` is `False`).
- `ace.prompt_inputs.collect_raw_placeholders` is `false`.

Requiring users to pull the launch trigger to open an editing form trains risky muscle memory.

#### Flaw 3: Pre-Existing `g<enter>` / Chooser `c` Premature Pane-Removal Trap
In `src/sase/ace/tui/widgets/_prompt_input_bar_submission_actions.py:376-388`:
```python
if prepared.shape in ("selected_pane", "drop_empty"):
    self._stack.remove_selected()
    self._clear_active_completion_state()
    if prepared.shape == "selected_pane":
        self.post_message(
            self.Submitted(
                prepared.value,
                mode=prepared.mode,
                keep_bar=prepared.keep_bar,
            )
        )
    self._rebuild_stack(enter_mode="insert")
    return
```
When submitting a single pane of a multi-pane stack via `g<enter>` or chooser `c`, **`PromptInputBar` deletes the pane from `self._stack` and rebuilds the DOM *before* `InputCollectionModal` opens**.
- Today, even pressing `Esc` (Cancel) inside `InputCollectionModal` after `g<enter>` silently drops that pane!
- For an "apply without submitting" action, the originating pane no longer exists in `PromptInputBar` to receive the substituted text unless this lifecycle is fixed.

#### Flaw 4: Non-Composer / Detached `_finish_agent_launch` Call Sites
`_finish_agent_launch` is not exclusively called from a live `PromptInputBar.Submitted` event. Seven other paths call it:
- Single-pane `$EDITOR` return (`_prompt_bar_requests.py:58`) — **the bar is still mounted, holding the *pre-`$EDITOR`* text**, while `prompt` is the newly edited text! Naively applying substitutions to the mounted bar would discard the user's `$EDITOR` edits.
- Live-bar History direct-submit / edit-in-editor (`_prompt_bar_requests.py:186, 203`) — same mismatch: the bar holds an unrelated draft while `prompt` comes from History.
- Bar-less `$EDITOR` (`_prompt_bar_mount_home.py:288`), bar-less History (`_entry_prompt_history.py:101, 121`), `_mentor_review.py:229`, `_wait_relaunch.py:197`, and `statistics_pane_actions_footprint.py:215` — **no `PromptInputBar` is mounted at all**.

Any robust implementation must explicitly model where the prompt came from instead of blindly mutating `_mounted_prompt_bar()`.

---

## 4. Keymap Analysis

### 4.1 In-Modal Keymap (`InputCollectionModal`): Complete 26-Letter `Ctrl+<a–z>` Collision Audit

Inside `InputCollectionModal`, focus sits inside a `SingleLineVimTextArea` (raw placeholders) or a `TypedInputForm` widget (`_InputCollectionInput`, `_PathField`, `_SecretInput`, `_MultilineInput`, `_EnumField`, `_ModelField`). Checking `TextArea.BINDINGS`, `VimTextArea.BINDINGS`, `SingleLineVimTextArea._on_key`, `_PathField.BINDINGS`, `VimNormalEditingMixin` / `VimNormalMotionsMixin`, `InputCollectionModal.BINDINGS`, and terminal ASCII control-code aliases eliminates **21 of 26** `ctrl+<letter>` chords immediately:

| Category | Keys | Reason Unavailable Inside `InputCollectionModal` |
| --- | --- | --- |
| `TextArea` / `VimTextArea` editing & readline | `ctrl+a`, `ctrl+b`, `ctrl+c`, `ctrl+d`, `ctrl+e`, `ctrl+f`, `ctrl+k`, `ctrl+u`, `ctrl+v`, `ctrl+w`, `ctrl+x`, `ctrl+y`, `ctrl+z` | Bound to cursor motion, delete word/line, cut/copy/paste, undo/redo, or Vim NORMAL/VISUAL scroll/increment/decrement |
| Vim NORMAL-mode redo | `ctrl+r` | Redo in `VimNormalEditingMixin` (`_vim_normal_editing.py:63`) |
| Terminal control-code aliases | `ctrl+h` (BS), `ctrl+i` (Tab), `ctrl+j` (LF), `ctrl+m` (CR) | `ctrl+i` collides with `Tab` focus cycling across form fields (`tab_behavior="focus"`); `ctrl+j` is explicitly swallowed by `SingleLineVimTextArea` |
| Already bound in this modal / form | `ctrl+l`, `ctrl+t` | `ctrl+l` = Keep literal (`InputCollectionModal`); `ctrl+t` = Complete path (`_PathField`, and natural slot for future placeholder completion) |
| Terminal / OS hazard | `ctrl+q` | XON flow control / "quit" mental model |
| **Free, poor semantics** | `ctrl+n`, `ctrl+p` | Universally mean Next / Previous across SASE and Vim |
| **Free & genuinely viable** | **`ctrl+s`**, **`ctrl+o`**, **`ctrl+g`** | Unbound in `TextArea`, `VimTextArea`, `SingleLineVimTextArea`, `TypedInputForm`, and `InputCollectionModal`; app-level `toggle_node_panel` (`ctrl+s`) has `priority=False` and does not fire under a `ModalScreen` |

Modified-Enter chords (`alt+enter`, `ctrl+enter`, `shift+enter`) are also unattractive as primary bindings: SASE uses **zero** modified-Enter bindings anywhere in `src/sase/ace/tui/` because terminals without Kitty keyboard protocol (CSI u), tmux, and SSH sessions either collapse them into plain `Enter` or intercept `Alt+Enter` as window fullscreen.

### 4.2 Comparing the Three Viable In-Modal Candidates

| Key | Mnemonic | SASE Precedent | Pros | Cons / Risks |
| --- | --- | --- | --- | --- |
| **`Ctrl+S`** *(Recommended)* | **S**ubstitute / **S**ave to draft | Prompt Composer: stash active pane. `BeadEditorModal` / `ConfigEditModal` / `MemoryPanelAddModal`: save/submit. `PromptSubmitChoiceModal`: submit all (multi-pane). | Strongest mnemonic; matches user's natural instinct; proven safe in SASE's raw-mode TUI; creates a natural two-beat **`Ctrl+S` (apply to composer) → inspect → `Ctrl+S` (stash pane)** rhythm. | Overloaded with "Submit" in sibling modals (`PromptSubmitChoiceModal` right before it!) and "Stash" in `PromptInputBar` right behind it (accidental rapid double-tap would stash the pane—non-destructive and recoverable via `@@`, but surprising if unintended). |
| **`Ctrl+O`** *(Cleanest Runner-Up)* | **O**pen back in composer ("Edit here") | `MacroSelectModal` (`#@`): `ctrl+o` = `"Edit Here"` (load into composer without inserting/launching). | Zero confusion with "Submit" or "Stash"; zero double-tap stash risk; matches `#@`'s "stay in composer to edit" meaning. | Weak mnemonic for *substituting values* when the composer is already visible right behind the modal. |
| **`Ctrl+G`** | Edit first | `HistoryPane` / `HookHistoryModal`: `ctrl+g` = edit in `$EDITOR`; Prompt Composer: `^G` prefix / `$EDITOR`. | Free inside the modal. | Strongly means "`$EDITOR`" across SASE; landing in the TUI composer instead of `$EDITOR` violates user expectation. |

**Keymap Verdict (In-Modal):** **`Ctrl+S` wins**, provided its ambiguity with "Submit" is eliminated through explicit UI labeling:
- Footer hint: **`^s apply`** (never `^s save` or `^s submit`).
- Explicit button in `#button-row`: **`Apply`** (in launch mode, alongside `Launch N agent(s)` and `Cancel`) or **`Apply to prompt`** (in direct fill mode).
- If you strongly dislike any double-tap overlap with `PromptInputBar`'s `Ctrl+S` stash shortcut, **`Ctrl+O`** is the only clean alternative.

### 4.3 Direct Composer Entry Keymap (`g<` / `Ctrl+G <`)

Checking `_PROMPT_G_PREFIX_BINDINGS` (`_prompt_input_bar_g_prefix_dispatch.py:40-195`) and `_vim_normal_pending.py` (`gg`, `ge`/`gE`, `gu`/`gU`/`g~`, `g*`/`g#`):
- `gp` is awkward because `Ctrl+G p` is already **stashed prompts**.
- `gi` conflicts with standard Vim muscle memory ("insert at last insert spot").
- **`g<` (NORMAL) and `Ctrl+G <` (INSERT & NORMAL)** are **completely unclaimed** and follow SASE's exact symbolic `g`-prefix convention:
  - `g-` → add pane (mirrors `---`)
  - `g=` → toggle frontmatter panel (mirrors `key: value` properties)
  - **`g<`** → fill `<placeholders>` (mirrors `<...>` angle brackets!)
- Because `_PROMPT_G_PREFIX_BINDINGS` gates hint visibility via `availability_method_name`, `<  fill placeholders` will **only appear in the `g`/`Ctrl+G` hint bar when the current prompt actually contains at least one raw `<placeholder>`**—zero noise on normal prompts.

---

## 5. Alternative & Complementary Approaches Considered

| Approach | Summary | Verdict |
| --- | --- | --- |
| **A. Minimal: In-modal `Ctrl+S` on submit only** | User's literal request: add `Ctrl+S` inside launch-triggered `InputCollectionModal`. | **Insufficient alone.** Fixes mid-launch bailout, but forces pretend-to-launch friction, TODO-modal bypass, and accidental-launch risk for planned partial fills. |
| **B. Dual-entry: `g<` / `Ctrl+G <` direct fill + in-modal `Ctrl+S` bailout** | Reuse `InputCollectionModal` in two modes (`mode="launch"` and `mode="apply"`). | **Recommended.** Covers both planned partial-fill/re-stash workflows and unplanned mid-launch bailouts with one shared modal and one substitution path. |
| **C. Inline placeholder tabstops / multi-cursor edit in `PromptTextArea`** | Jump between `<...>` spans directly in the editor and edit inline (like snippet tabstops). | **Not a replacement.** `PromptTextArea` lacks cross-pane synchronized mirror-editing for repeated `<foo> ×3` tags, collapsed inactive panes hide tags in stacks, and it doesn't help mid-launch bailout. Better suited as a separate editor navigation enhancement later. |
| **D. In-place placeholder fill directly in the Stash tab** | Press a key on a highlighted Stash row in Prompts Overlay to open `InputCollectionModal(mode="apply")` and call `rewrite_prompt_stash` in place. | **High-value Phase 2 follow-up, not v1 replacement.** Great when you already have an unrelated prompt open in the composer or want to update a pinned stash without pop/re-stash churn, and it reuses the exact same `InputCollectionModal(mode="apply")` widget—but doesn't cover drafts already open in the composer or mid-launch bailout. |

### Companion UX Insight: Filename / Artifact-Ref Completion in `InputCollectionModal`

The user's motivating example specifically calls out **filenames decided by completed agents**. Today, `InputCollectionModal._build_placeholder_block` instantiates bare `SingleLineVimTextArea` (`input_collection_modal.py:130`), which has **no completion at all**—whereas `TypedInputForm`'s `_PathField` (`typed_input_form.py:95-140`) already gives `type: path` inputs `Ctrl+T` filesystem completion via `build_completion_candidates`.

Adding optional `Ctrl+T` path (and/or `@` artifact-ref) completion to raw placeholder fields is **orthogonal to apply-without-submit** and should not block v1, but it directly multiplies the daily ergonomics of the filename-filling workflow and preserves `ctrl+t` (which our collision audit deliberately kept free!).

---

## 6. Justified Requirement Adjustments (Explicitly Called Out)

| # | Adjustment | Change From Original Request | Justification | Scope |
| --- | --- | --- | --- | --- |
| **1** | **Add direct `g<` / `Ctrl+G <` composer entry** | Original request only added a keymap inside the submit-triggered modal. | Eliminates pretend-to-launch friction, avoids `PromptSubmitChoiceModal` & `TODO` warning dialogs, removes accidental-launch risk when 0 placeholders remain, and works even if `collect_raw_placeholders: false`. | **v1 (Recommended)** |
| **2** | **Allow partial fills (1..*N*) without requiring `_all_valid()`; block 0-value applies** | Explicitly specifies partial-fill & empty/literal edge behavior. | Core use case is filling 1 of *N* placeholders; unfilled tags remain `<tag>`. `Ctrl+L` (keep literal) is a launch-time bypass and should not mutate text or count as an applied value; 0 entered values shows a warning toast and keeps the modal open. | **v1 (Required)** |
| **3** | **Scope `Apply` to raw `<placeholder>` tags only (not frontmatter `input:` Jinja)** | Clarifies mixed and declared-only modal behavior. | `render_prompt_with_inputs` cannot partially render Jinja2 (`StrictUndefined`, `{% if %}`) and destructively strips `input:` frontmatter. Hide `Apply` on declared-only modals; on mixed modals, apply raw placeholders only and toast explicitly if declared fields also had typed text. | **v1 (Required)** |
| **4** | **Apply per-pane in-place via `_replace_via_keyboard` (never join-and-reparse)** | Implementation constraint not specified in prompt. | Preserves Vim single-step undo (`u`), cursor position, pane boundaries even if a value contains `---`, frontmatter, bound macro targets (`✎ #foo`), and auxiliary panes. | **v1 (Required)** |
| **5** | **Defer single-pane (`g<enter>` / `c`) removal until `_accept_resolved_launch`** | Fixes a pre-existing lifecycle bug in `_prompt_input_bar_submission_actions.py`. | Currently `self._stack.remove_selected()` runs *before* `InputCollectionModal` opens, making both `Esc` cancel and `Ctrl+S` apply lose the pane. Deferring removal (matching whole-bar unmount deferral) fixes both. | **v1 (Required)** |
| **6** | **Handle detached / bar-less launch origins by loading into the composer** | Covers `$EDITOR` return, History direct-submit, and bar-less launches. | Prevents overwriting/losing `$EDITOR` edits when the bar holds stale text, and makes `Ctrl+S` work uniformly regardless of how `InputCollectionModal` was reached. | **v1 (Recommended)** |
| **7** | **Record only newly substituted tags in the common-placeholder store** | Refines `record_prompt_placeholders` timing. | Prevents tags replaced before launch from never being learned, while avoiding inflating `use_count` and `prompt_count` across multiple partial applies. | **v1 (Recommended)** |
| **8** | **Defer Stash in-place fill & placeholder `Ctrl+T` completion to Phase 2** | Explicitly out-of-scope follow-ups. | Keeps v1 tight and low-risk while designing `InputCollectionModal(mode="apply")` so Phase 2 drops in cleanly. | **Phase 2 (Follow-up)** |

---

## 7. Recommended Solution & Implementation Blueprint

### 7.1 Modal Contract (`InputCollectionModal`)

Replace the narrow `ModalScreen[PromptInputValues | None]` return type with an explicit outcome dataclass and mode flag:

```python
@dataclass(frozen=True, slots=True)
class PromptInputOutcome:
    action: Literal["launch", "apply"]
    values: PromptInputValues
```

Add `mode: Literal["launch", "apply"] = "launch"` to `InputCollectionModal.__init__`:

- **Bindings:**
  - `mode="launch"`: `escape` (Cancel), `ctrl+l` (Keep literal), `ctrl+s` (Apply to prompt — active only when `bool(self._placeholders)`), `enter` (Next field / launch on last field).
  - `mode="apply"`: `escape` (Cancel), `ctrl+s` (Apply to prompt), `enter` (Next field / apply on last field). No `ctrl+l` needed since blank fields already stay `<placeholder>`.
- **Button Row & 58-Cell Width Budget** (`#input-collection-container` in `src/sase/ace/tui/styles.tcss:3771` has `width: 64`, giving 58 inner cells after border + padding):
  - `mode="launch"` with placeholders:
    - Buttons: `[ Launch N agent(s) ]` (primary, enabled iff `_all_valid()`) · `[ Apply ]` (default, enabled iff `_has_any_placeholder_value()`) · `[ Cancel ]` (~43–49 cells total; fits one row).
    - Hint (51 chars, fits 1 line): `<enter> next · ^s apply · ^l literal · <esc> cancel`
  - `mode="launch"` without placeholders (declared inputs only):
    - Unchanged: `[ Launch N agent(s) ]` · `[ Cancel ]` and `<enter> next field · <esc> cancel`.
  - `mode="apply"` (opened via `g<` / `Ctrl+G <`):
    - Title: `"Fill placeholders"`.
    - Buttons: `[ Apply to prompt ]` (primary, enabled iff `_has_any_placeholder_value()`) · `[ Cancel ]`.
    - Hint (38 chars, fits 1 line): `<enter> next · ^s apply · <esc> cancel`
- **Status Line (`#filled-status`):**
  - `mode="launch"`: unchanged (`"0 of 2 filled"` / `"all filled"`).
  - `mode="apply"`: `"{filled} of {total} to apply"` (counting only non-empty placeholder values).
- **`action_apply_to_prompt()` behavior:**
  - If `not self._placeholders`: no-op.
  - Collect `placeholder_values = {field.text: val for idx, field in enumerate(self._placeholders) if idx not in self._literal_indices and (val := self._field_value(idx)) != ""}`.
  - If `not placeholder_values`:
    - If `self._literal_indices`: notify `"No placeholder values entered — literal markers only apply on launch"` (`severity="warning"`).
    - Else if `self._declared_fields` and any declared field has text: notify `"Apply only substitutes <placeholders>; declared inputs render on launch"` (`severity="warning"`).
    - Else: notify `"Enter at least one placeholder value to apply"` (`severity="warning"`).
    - Stay open (do not dismiss).
  - Otherwise dismiss with `PromptInputOutcome(action="apply", values=PromptInputValues(placeholders=placeholder_values, declared={}))` (plus an optional `skipped_declared: bool` flag if the user also typed into any declared input field so the caller's toast can mention `"(declared inputs stay until launch)"`).

### 7.2 In-Place Per-Pane Substitution in `PromptInputBar`

Add a method `apply_raw_placeholder_values(values: Mapping[str, str], *, target_item_id: str | None = None) -> int` on `PromptInputBar`:

1. Validate `self._mode == "prompt"` and `values` is non-empty.
2. Sync widget state and clear transient completion / soft-completion / search highlights.
3. Determine target items:
   - If `target_item_id is not None`: only the matching agent item in `self._stack.agent_items` (never auxiliary panes).
   - Else: all items in `self._stack.agent_items`.
4. For each target item, resolve its mounted `PromptTextArea`, compute `new_text = substitute_raw_placeholders(text_area.text, values)`.
5. Skip panes where `new_text == text_area.text`.
6. For each changed pane, follow `_prompt_format.py:239-263`:
   - Temporarily unlock `read_only = False` if in NORMAL mode, call `text_area.history.checkpoint()` (if needed) and `text_area._replace_via_keyboard(new_text, (0, 0), document_end)`, then restore `read_only` and clamp cursor/selection.
   - This keeps the entire substitution as **one Vim undo step (`u`)** per pane, fires `TextArea.Changed` to refresh placeholder highlights / TODO pill / dispatch line / bar height, and preserves `self._stack.binding`, `self._stack.frontmatter`, and all pane boundaries even if `values` contains `---`.
7. Sync stack state, refresh title / dirty indicator (`✎ #foo ●`) / height, and refocus `self.active_text_area()`.
8. Return the number of replaced placeholders / remaining count for the toast:
   - e.g. `"Applied 1 placeholder (1 remaining)"` or `"Applied 2 placeholders to prompt"`.

### 7.3 Fixing Single-Pane (`g<enter>` / Chooser `c`) Submission Lifecycle

To eliminate the premature pane-removal bug cleanly:
- Add `origin_bar: PromptInputBar | None = None`, `origin_generation: int | None = None`, and `origin_item_id: str | None = None` to `PromptInputBar.Submitted` (mirroring `HistoryRequested` and `SnippetRequested` in `_prompt_input_bar_messages.py`).
- In `_prompt_input_bar_submission_actions.py:_commit_prepared_submission`:
  - For `shape == "drop_empty"`: keep removing immediately (nothing is launched).
  - For `shape == "selected_pane"`: do **not** call `self._stack.remove_selected()` yet; post `Submitted(..., keep_bar=True, origin_bar=self, origin_generation=self._generation, origin_item_id=prepared.selected_item_id)`.
- In `_launch_submission.py:_accept_resolved_launch`: when `keep_bar` is `True` and an `origin_item_id` was supplied, remove that pane from the live bar (`bar.remove_agent_item_by_id(origin_item_id)` + rebuild stack) at the exact same commit point where whole-bar launches call `_unmount_prompt_bar_after_submit()`.
- **Payoff:** Both `Esc` cancel and `Ctrl+S` apply during `g<enter>` / `c` leave the pane intact in place (and `Ctrl+S` substitutes into *only* that pane). *(Note: standalone widget-isolation tests in `tests/ace/tui/widgets/test_prompt_stack_submit_cancel.py` that assert synchronous pane removal on `CaptureApp` without an app launch handler will need their expectations updated to match the deferred-removal contract.)*

### 7.4 Routing Launch Origins & Direct `g<` Entry

1. **Direct composer trigger (`g<` / `Ctrl+G <`):**
   - Add a `_PromptGPrefixBinding("<", "request_fill_placeholders", "_g_prefix_label_fill_placeholders", "_g_prefix_available_fill_placeholders")` entry to `_PROMPT_G_PREFIX_BINDINGS`.
   - Availability checks `self._mode == "prompt"`, not on an auxiliary pane, and any agent pane has at least one raw placeholder (using the already-memoized `_placeholder_spans_for_document()` on the active pane / `raw_placeholder_fields` across agent panes so pressing `g` stays instantaneous).
   - Posts `PromptInputBar.FillPlaceholdersRequested(origin_bar=self, origin_generation=self._generation)`.
   - App handler scans raw placeholders across all agent panes (bypassing `collect_raw_placeholders: false` since the user invoked it explicitly), opens `InputCollectionModal(plan, mode="apply")`, and on `action == "apply"` verifies `origin_bar.is_mounted and origin_bar._generation == origin_generation` before calling `origin_bar.apply_raw_placeholder_values(...)`.
2. **Launch-mode `_finish_agent_launch` apply callback:**
   - **Live composer origin** (`origin_bar` mounted and `origin_generation` matches): calls `origin_bar.apply_raw_placeholder_values(outcome.values.placeholders, target_item_id=origin_item_id)`.
   - **Detached / bar-less origin** (`$EDITOR` return, History direct-submit, bar-less launch): substitutes into `prompt` via `substitute_raw_placeholders(body, outcome.values.placeholders)` (reattaching raw frontmatter verbatim), then loads the result into the Prompt Composer (`_load_editor_markdown_into_bar(substituted)` if a bar is mounted, or `_show_prompt_input_bar_for_home(initial_text=substituted, as_macro_markdown=True)` if bar-less).
3. **Common placeholder store (`src/sase/history/prompt_placeholders.py`):**
   - Add an optional `only: Collection[str] | None = None` parameter to `record_prompt_placeholders` so `Apply` records only the tags actually replaced right now (avoiding lost tags when the final launch has none left, without double-counting remaining tags across partial fills).

### 7.5 Files, Docs, and Test Surfaces to Update

- **Core TUI / modal / workflow files:**
  - `src/sase/ace/tui/modals/input_collection_modal.py` — `mode`, `PromptInputOutcome`, `ctrl+s` binding, `Apply` button, condensed hint, partial-fill & empty/declared guards.
  - `src/sase/ace/tui/actions/agent_workflow/_launch_prompt_inputs.py` — handle `PromptInputOutcome(action="apply")` for both live-composer and detached/bar-less origins; add handler for `FillPlaceholdersRequested`.
  - `src/sase/ace/tui/actions/agent_workflow/_prompt_bar_submit.py` & `_launch_submission.py` — thread `origin_bar` / `origin_generation` / `origin_item_id` and defer `keep_bar` pane removal to `_accept_resolved_launch`.
  - `src/sase/ace/tui/widgets/_prompt_input_bar_messages.py` — extend `Submitted`, add `FillPlaceholdersRequested`.
  - `src/sase/ace/tui/widgets/_prompt_input_bar_submission_actions.py` — defer `selected_pane` removal, emit origin metadata.
  - `src/sase/ace/tui/widgets/_prompt_input_bar_stack_macro.py` (or dedicated helper) — `apply_raw_placeholder_values` + `remove_agent_item_by_id`.
  - `src/sase/ace/tui/widgets/_prompt_input_bar_g_prefix_dispatch.py`, `_prompt_input_bar_g_prefix_panel_actions.py`, `_prompt_input_bar_g_prefix_hint_metadata.py` — `g<` / `Ctrl+G <` binding & availability gate.
  - `src/sase/history/prompt_placeholders.py` — `only=` filter for recording replaced tags on apply.
- **Help & Docs (per `sase/memory/ace.md`):**
  - `src/sase/ace/tui/modals/help_modal/binding_common.py` — add `Ctrl+S in panel` ("Apply placeholders without launch") and `g< / Ctrl+G <` ("Fill placeholders in prompt") to `PROMPT_INPUT_SECTION`.
  - `docs/reference/tui/prompt-input.md` & `docs/reference/tui/prompt-stacks.md` — document `Ctrl+S` in Prompt Inputs and `g<` / `Ctrl+G <`.
- **Tests & Visual Snapshots:**
  - `tests/ace/tui/modals/test_input_collection_modal.py` — partial apply, full apply, empty/literal-only warning, declared-only hidden, mixed warning, `mode="apply"` Enter & `Ctrl+S`.
  - `tests/ace/tui/test_prompt_input_collection_launch.py` — live single-pane, live multi-pane, `g<enter>` single-pane apply + cancel restoration, `$EDITOR`/bar-less apply loading into composer, Vim undo (`u`) after apply, placeholder containing `---`, `record_prompt_placeholders(only=...)`.
  - `tests/ace/tui/widgets/test_prompt_stack_submit_cancel.py` — update deferred-removal expectations for `selected_pane`.
  - `tests/ace/tui/visual/test_ace_png_snapshots_prompt_inputs.py` & `test_ace_png_snapshots_inputs.py` — update goldens for the new `Apply` button and condensed hint line.
