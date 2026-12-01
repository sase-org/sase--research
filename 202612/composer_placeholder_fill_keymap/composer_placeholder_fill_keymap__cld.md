# Filling Prompt Placeholders Without Launching — Keymap and Design Research

*Researcher: cld · 2026-12-01 · Scope: sase TUI prompt composer, Prompt Inputs panel, Prompt Stash*

## TL;DR

The idea is good. The problem is real (repeated `<tag>` replacement by hand), it costs
little, and nearly all the machinery already exists: the Prompt Inputs panel, the Rust
`substitute_raw_placeholders` binding, the whole-buffer rewrite helper that `gf`
already uses, and `rewrite_prompt_stash`. But adding the feature **only** as an extra key
inside the Prompt Inputs panel puts "fill" at the end of the *launch* path. To get there
you must first press Enter to submit. I would make **fill a first-class composer command**
and keep the in-panel key as a shortcut for the case where you already started a submit
and typed values.

Recommended keymaps:

| Where | Key | Action |
| --- | --- | --- |
| Prompt Inputs panel (opened by submit) | **`Ctrl+S`** | Write the typed values into the draft, launch nothing, return to the composer |
| Composer, NORMAL / INSERT | **`g<`** / **`Ctrl+G <`** | Open the same panel in *fill mode* (title "Fill placeholders"; Enter fills, never launches) |
| Prompts overlay → Stash tab (phase 2) | **`<`** | Fill placeholders in the highlighted stash row in place, without restoring it |

There are also two independent findings:

1. **Pre-existing hazard (code-traced, not reproduced live):** after `g<enter>` (or the
   chooser's *current* choice) on a multi-pane stack, the submitted pane is removed from
   the stack *before* the Prompt Inputs panel opens. Cancelling the panel then appears to
   lose that pane's text. The in-panel `Ctrl+S` would hit the same path, so this needs
   fixing first, or the key needs to be disabled on that path.
2. **For your motivating case (filenames decided by still-running agents)**, SASE already
   has a structural fix that needs no stash at all: launch the dependent prompt now with
   `%wait:<producer>` and reference `{{ agents["<producer>"].plan_file }}`,
   `.artifacts[0].path`, or any `sase var set` value. Fill-without-launch remains the
   right tool when *you* decide the value, or when you want to review before launching.

---

## 1. What exists today

### 1.1 The Prompt Inputs panel ("Fill in this prompt")

- `src/sase/ace/tui/modals/input_collection_modal.py` — `InputCollectionModal`.
  - Bindings (`:48`): `escape` → cancel, `ctrl+l` → keep literal, `enter` → next field.
    No other modal-level keys.
  - The confirm button is labelled `Launch N agent(s)` (`:190`). `_all_valid()` (`:258`)
    requires **every** placeholder to be filled or marked literal, and every required
    declared input to be valid. **A partial fill is impossible today.**
  - `_try_confirm()` (`:360`) dismisses with `PromptInputValues(placeholders, declared)`.
  - Fields are `SingleLineVimTextArea`s, so vim mode applies inside each field.
- Reached **only** from the launch path:
  `LaunchPromptInputMixin._finish_agent_launch()` →
  `_collect_prompt_inputs_then_launch()`
  (`src/sase/ace/tui/actions/agent_workflow/_launch_prompt_inputs.py:43,110`). The
  `_after` callback (`:138`) either launches or, on `None`, toasts
  `Input collection cancelled` (`:146`).
- The plan and the substitution are pure logic in
  `src/sase/agent/prompt_placeholder_inputs.py`:
  - `build_prompt_input_plan()` (`:53`) collects raw placeholders through the Rust
    binding `raw_placeholder_fields` (body only; frontmatter is not scanned). It
    **returns none when `ace.prompt_inputs.collect_raw_placeholders` is false.**
  - `apply_prompt_input_values()` (`:95`) runs the Rust `substitute_raw_placeholders` on
    the body, **then** `render_prompt_with_inputs()`. That second step renders the
    *whole* body as Jinja and **strips the `input:` block from frontmatter**
    (`src/sase/agent/prompt_inputs.py:137`). It is a launch-time transform, and it would
    be destructive in a draft.
- Literal zones (inline code, fences, `%macros_enabled:false`) and exact-text matching
  live in sase-core (`src/sase/macro/raw_placeholders.py` is a typed facade over the
  bindings). Decision `decisions:rust-core-required` applies: any fill feature must call
  these bindings, not re-parse `<…>` in Python.

### 1.2 How submit reaches the panel

- Composer Enter → (with `ace.prompt_submission.confirm_on_enter: true`)
  `PromptSubmitChoiceModal`. Its bindings include **`ctrl+s` → "Submit all"**
  (`src/sase/ace/tui/modals/prompt_submit_choice_modal.py:72`).
- `_commit_prepared_submission()`
  (`src/sase/ace/tui/widgets/_prompt_input_bar_submission_actions.py:377`) calls
  `self._stack.remove_selected()` for the `selected_pane` shape **before** posting
  `Submitted(keep_bar=True)`. The app only then calls `_finish_agent_launch`, which may
  open the panel. The existing test
  `tests/ace/tui/widgets/test_prompt_stack_submit_cancel.py::test_g_enter_submits_selected_pane_and_keeps_bar`
  pins the removal half of this (`bar.all_prompt_texts() == ["first", "second"]` right
  after `g<enter>`). Nothing in `_after(None)` puts the pane back. **Inference:** if
  that pane held a `<placeholder>` and you press Esc in the panel, its text is gone from
  the composer. I found no history write on that path either. The whole-bar and
  whole-stack shapes do *not* have this problem: the bar stays mounted with the draft
  until launch acceptance.
- Other callers of `_finish_agent_launch` have no composer mounted: prompt-history edit,
  `%wait` relaunch (`_wait_relaunch.py:197`), mentor review, and `#workflow` quick
  launches. An in-panel "fill" has nowhere to write back on those paths.

### 1.3 Composer keys relevant to this feature

- `Ctrl+S` in the composer stashes the active pane, in every vim mode
  (`src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py:321`). `gs` stashes the
  whole stack, and `gS` overwrites a pinned stash row in place.
- The prompt `g`-prefix table
  (`src/sase/ace/tui/widgets/_prompt_input_bar_g_prefix_dispatch.py:40-195`) already
  claims `d f G m D b <enter> j k J K - = s S t T w x X L`. `Ctrl+G` alone claims
  `p r <ctrl+c>`. Vim's own `g` continuations that are implemented are `gg ge gE gu gU g~
  g* g#` (`_vim_normal_pending.py`). **`<` is unclaimed.** The second key resolves to
  the printable character for both bare `g` and `Ctrl+G`
  (`_prompt_text_area_key_g_prefix.py:39`), so a table entry `"<"` serves both.
- The table drives both dispatch and the hint panel, and has a per-entry availability
  gate. A new entry is self-documenting in the `g` hint panel.
- The `gf` formatter already does exactly the edit primitive a fill needs: a
  whole-buffer rewrite as **one undo checkpoint**, with cursor, selection, and visual
  range mapped through a character diff (`_apply_formatted_prompt`,
  `src/sase/ace/tui/widgets/_prompt_format.py:202`).
- The vim layer supports `<`/`>` text objects (`_vim_text_objects.py`), so today's
  manual baseline is `/<foo` → `ca<` → value → `Esc` → `n.` for every occurrence.
  Literal zones get no protection.

### 1.4 Prompt Stash

- Restore semantics (`docs/reference/tui/prompt-stacks.md`): an unpinned row is removed
  on restore, and a pinned row stays stashed. So with a *pinned* row, the
  "restore → fill → `Ctrl+S`" loop leaves a **duplicate** (you must remember `gS`
  instead). With an unpinned row, the re-stash creates a *new* row with a new creation
  time and position.
- `rewrite_prompt_stash(path, [updated_entry])`
  (`src/sase/core/prompt_stash_facade.py:96`) is already used by `gS`
  (`_prompt_bar_stash.py:321-344`) to overwrite one row in place. The previous text is
  archived as `overwritten`. An in-place stash fill needs **no sase-core change.**
- Stash tab bindings (`stash_messages.py:108`): `tab space a d D y ctrl+d ctrl+u` and
  `1-0`; the overlay adds `[ ] t @`. `<` is free.

### 1.5 Cross-agent output variables (the structural alternative)

`docs/reference/macros/multi-agent-prompts.md#cross-agent-output-variables` and
`docs/reference/agents/output-variables.md`: a consumer with `%wait:<producer>` can
render `{{ agents["<producer>"].<var> }}` after the producer completes. Planners get a
synthesized `plan_file`. Agents that run `sase artifact create` get an `artifacts` list
(`ref`, `label`, `path`, …). Any agent can `sase var set key=value`.

---

## 2. Critique of the proposal

### What's right

- The pain is real and specific. A tag like `<plan file>` that appears three times
  across two panes means three manual edits today, plus the risk of editing a backticked
  literal copy by mistake. The panel already de-duplicates by exact text, shows
  occurrence counts and context, and respects literal zones, all through Rust.
- The change is small and stays on the presentation side of the Rust boundary. Parsing
  and substitution are already in sase-core, and no new wire or API is needed.
- `Ctrl+S` matches your own mental model of "park this without launching" (see §4).

### What I'd change

1. **Don't make "submit" the only way in.** As proposed, the only door is
   Enter → chooser → (key) → panel → new key. That routes a non-launch action through a
   funnel whose every step means "launch", and its first modal binds `Ctrl+S` to *Submit
   all*. Fill should be a composer command you reach directly (`g<`). The in-panel key
   is still worth having for one specific moment: you hit Enter, typed two of three
   values, and realised you can't launch yet. Without it you would Esc and lose what you
   typed.
2. **Partial fill must be explicit.** The panel's current rule ("everything filled or
   literal") is a launch rule. For fill, an empty field must mean "leave this tag alone".
3. **Declared `input:` fields cannot be "filled" into a draft.** Applying them means
   rendering the whole body as Jinja and deleting `input:` from frontmatter
   (`render_prompt_with_inputs`), which turns a reusable draft into a launch artifact.
   Fill must touch raw `<placeholders>` only.
4. **Write-back needs a target.** It works for a mounted composer and for a stash row.
   It does not work for bar-less launches (history edit, `%wait` relaunch, mentor), so
   the in-panel key should be hidden there.
5. **The selected-pane path has to stop losing the pane** (§1.2) before the in-panel
   key ships on that path. Otherwise "fill" would write into a pane that no longer
   exists.
6. **Re-check the motivating case.** "Filenames decided by agents that are still
   running" is the case `%wait` + `agents[...]` was built for. If the producer has a
   stable `%id` and publishes the path (a planner's `plan_file`, a researcher's
   `artifacts`, or one `sase var set` line), you can launch the consumer immediately and
   never stash it. Caveats: it needs the producer's cooperation, it gives up the
   human review step before launch, and you should confirm that `%wait` on a
   *separately launched* agent populates `agents[...]` the same way the same-prompt
   examples do (the output-variables doc says waiters load the producer's stored values
   at start). The fill feature still covers every value that a human decides.

---

## 3. Requirement adjustments (explicitly called out)

| # | Adjustment | Why |
| --- | --- | --- |
| **R1** | **Partial fill is allowed.** A non-empty field replaces every live occurrence of its tag. An empty field leaves the tag untouched. Filling with zero values is a no-op toast. | That is what "the value(s) I have provided" implies; the current all-or-literal rule is launch-only. |
| **R2** | **Fill is a first-class composer command** (`g<` / `Ctrl+G <`) that opens the panel in *fill mode*. The in-panel `Ctrl+S` is a second entry into the same engine. | You shouldn't have to begin a launch to perform a non-launch. In fill mode, Enter on the last field fills, so it can never launch by muscle memory. |
| **R3** | **Raw placeholders only.** Fill mode hides the INPUTS section. If `Ctrl+S` is pressed from a submit-opened panel, declared-input values are discarded (the hint says they are collected at launch) and frontmatter is never touched. | `render_prompt_with_inputs` is destructive to a draft (§2.3). |
| **R4** | **Write back to every agent pane of the live stack, never to auxiliary (snippet/mini-macro) panes or frontmatter.** Each changed pane gets one undo checkpoint, with its cursor mapped. | Placeholders are de-duplicated across segments, so fill should be too. Auxiliary-pane `<tags>` have macro-arg semantics. `u` must revert a fill. |
| **R5** | **Fill never launches, never writes prompt history, and does not auto-stash.** Stashing stays an explicit `Ctrl+S` / `gS`, so the in-panel rhythm is `Ctrl+S` (fill) then `Ctrl+S` (stash). | Auto-stash would be ambiguous for stacks (active pane or all?) and for pinned rows (append or `gS`?), and it skips a review of the substituted text. The Stash-tab path (R7) is the true one-step "update my stashed prompt". |
| **R6** | **Restore the submitted pane when the panel is cancelled or fill is chosen on the `g<enter>` / chooser-current path.** If that slips, ship v1 with in-panel `Ctrl+S` disabled when `keep_bar=True`. | Pre-existing hazard (§1.2). The fill feature depends on it. |
| **R7** *(phase 2)* | **Stash-tab `<` fills a stash row in place** via `rewrite_prompt_stash`, keeping the id, pin, and position, with the old text archived as `overwritten`. | Your stated workflow is "update the stashed prompt". This is the only variant that does it without a restore/re-stash cycle, and it sidesteps the pinned-duplicate trap. |
| **R8** | `g<` **ignores** `ace.prompt_inputs.collect_raw_placeholders: false`. | That toggle governs *submit-time* collection. An explicit command should still work. (`build_prompt_input_plan` honours the toggle, so `g<` should call `raw_placeholder_fields` directly.) |

---

## 4. Keymap analysis

### 4.1 Inside the Prompt Inputs panel

The fields are Textual 8.0.1 `TextArea`s (verified in this workspace) and claim
`ctrl+a ctrl+e ctrl+w ctrl+d ctrl+f ctrl+x ctrl+c ctrl+v ctrl+u ctrl+k ctrl+z ctrl+y`.
The vim layer adds `ctrl+b ctrl+j ctrl+r`, and the modal claims `ctrl+l`. The only other
`ctrl+s` claimant is the app-level node-rail toggle (`src/sase/ace/tui/bindings.py:308`),
which a modal binding shadows.

| Candidate | Free? | Meaning elsewhere in sase | Verdict |
| --- | --- | --- | --- |
| **`ctrl+s`** | **Yes** | "Save / confirm without running" in ~20 modals (bead editor, issue edit, input-item, macro-item, config edit…); **"stash, don't launch"** in the composer; "Submit all" in the submit chooser; "submit branch" in gates | **Recommend** |
| `ctrl+o` | Yes | — | Fallback only; no mnemonic |
| `ctrl+f` ("fill") | No: TextArea delete-word-right | completion-accept in the command line | Reject |
| `ctrl+r` ("replace") | No: vim redo | history search | Reject |
| `ctrl+e` ("edit") | No: end-of-line | — | Reject |
| `ctrl+g` | Yes | composer's insert-mode `g` prefix | Reject; reads as a prefix |
| `shift+enter` / `ctrl+enter` | Unreliable without the kitty keyboard protocol | — | Reject |
| `alt+enter` | Usually works, but some terminals capture it | — | Reject |

**Why `Ctrl+S` is the intuitive choice here:**

- Across sase's modals, `Ctrl+S` means "commit what I typed in this dialog", and in most
  of them that commit is a save, not an execution.
- In the composer, `Ctrl+S` already means "put this away without launching". Your real
  goal is to fill and then re-stash, so `Ctrl+S` `Ctrl+S` becomes a memorable two-stroke
  sequence: fill, then stash.
- The one inconsistency is the submit chooser, where `Ctrl+S` = *Submit all*. Its
  failure mode is benign. A prompt that contains placeholders always stops at the Prompt
  Inputs panel before launching, so a `Ctrl+S` pressed in the chooser lands you in the
  panel, not in a launch. A `Ctrl+S` pressed in the panel *never* launches. Every misfire
  errs toward not launching. If you want to remove the inconsistency entirely, the
  chooser's `ctrl+s` alias of `a` could be dropped, but that is a separate change and not
  required.

Discoverability: add a third button, `Fill only ^S`, between **Launch** and **Cancel**,
and extend the hint to `<enter> next field · ^s fill without launching · ^l keep
literal · <esc> cancel`. Hide both the button and the hint when there is no write-back
target.

### 4.2 Composer entry point

| Candidate | Conflict | Verdict |
| --- | --- | --- |
| **`g<`** / **`Ctrl+G <`** | Vim's `g<` ("show last message") is meaningless in a text field. `<` *is* the placeholder glyph. Free in the prompt `g` table. | **Recommend** |
| `gi` ("inputs") | Vim's `gi` (resume insert) is real muscle memory | Reject |
| `gp` ("placeholders") | Vim paste-and-move. Also, `Ctrl+G p` already opens the stash, so `gp` and `^G p` would diverge | Reject |
| `gF` ("fill") | Adjacent to `gf` = *format*; easy to confuse | Weak |
| `ga` | No mnemonic | Weak |

Gate the `g` hint row on availability (prompt mode, non-auxiliary pane, and at least one
live raw placeholder in any agent pane), and label it `fill placeholders (N)`. To keep
the hint path cheap, short-circuit on `"<" not in text` before calling the binding. Read
`tui_perf.md` before wiring this into the hint panel.

### 4.3 Stash tab (phase 2)

Use `<`, mirroring `g<`, on the highlighted row. `f` is a fine alternative if `<` turns
out to be awkward to type on your layout.

### 4.4 Configurability

The panel's existing keys (`escape`, `ctrl+l`, `enter`) and the composer `g` table are
hard-coded, not in `src/sase/default_config.yml`. So no default-config change is *needed*
for consistency. If you want `Ctrl+S` rebindable, mirror the `gate:` section's pattern
(`submit_branch: "ctrl+s"`) with a new `ace.keymaps.prompt_inputs.fill_only: "ctrl+s"`.
In that case the code-conventions note about `default_config.yml` applies.

---

## 5. Implementation sketch

### 5.1 Pure logic (`src/sase/agent/prompt_placeholder_inputs.py`)

- Add `@dataclass(frozen=True) class PromptInputFill: placeholders: dict[str, str]`
  containing only non-empty, non-literal values.
- Add `fill_raw_placeholders(body: str, values: Mapping[str, str]) -> str`, a thin
  wrapper over Rust `substitute_raw_placeholders`. It works on frontmatter-free pane
  text. Composer panes already store frontmatter separately in `_stack.frontmatter`.
- Pane-by-pane application is equivalent to applying to the joined stack: top-level
  `---` splits never occur inside fences, so no literal zone spans two panes.

### 5.2 Modal (`InputCollectionModal`)

- Add new constructor params: `purpose: Literal["launch", "fill"] = "launch"`,
  `fill_enabled: bool = False`, and `initial_focus: str | None = None` (the tag under the
  composer cursor).
- **Launch purpose with `fill_enabled`:** add `Binding("ctrl+s", "fill_only", …)` and the
  `Fill only ^S` button. The action collects non-empty, non-literal placeholder values.
  If there are none, it notifies "Type at least one value to fill" and stays open.
  Otherwise it dismisses with `PromptInputFill`.
- **Fill purpose:** title "Fill placeholders"; subtitle
  `N placeholders · values replace tags in the draft; nothing launches`; no INPUTS
  section (pass a plan with `declared=None`); confirm button `Fill`, enabled when at
  least one value is typed. Enter on the last field and `Ctrl+S` both fill. Hide the
  literal toggle, since an empty field already means "keep".

### 5.3 Composer (`PromptInputBar`)

- Add a `"<"` `_PromptGPrefixBinding` →
  `request_fill_placeholders`, `_g_prefix_label_fill_placeholders`,
  `_g_prefix_available_fill_placeholders`.
- `request_fill_placeholders()`: run `_sync_state_from_widgets()`, then
  `raw_placeholder_fields(<agent pane bodies joined with \n---\n>)`. If there are no
  fields, toast `No placeholders to fill`. Otherwise push the modal in fill purpose,
  focused on the tag under the cursor if there is one.
- `apply_placeholder_fill(values)`: for each agent item, compute
  `new = fill_raw_placeholders(text, values)`. If it changed, apply it as one
  whole-buffer edit on that pane's `PromptTextArea`. Refactor `_apply_formatted_prompt`
  into a neutral `_apply_whole_buffer_rewrite(new_text)` that builds the
  `SequenceMatcher` opcodes, so `gf` and fill share it. Then re-sync, refocus the origin
  pane in NORMAL mode, and toast
  `Filled <a>, <b> · 1 placeholder left` or `All placeholders filled`.
- Staleness: substitution is keyed by tag text, so applying it to whatever the panes hold
  on return is safe. Abort with a toast only if the bar was unmounted while the modal was
  open (for example, a restart stash).

### 5.4 Launch path (`_launch_prompt_inputs.py`)

- Pass `fill_enabled=True` only when a `PromptInputBar` is mounted *and* the launch came
  from a composer submission.
- In `_after`, on `PromptInputFill`: if this was a `keep_bar` (selected-pane) submit,
  first restore the removed pane (R6), then call `bar.apply_placeholder_fill(values)`.
  Launch nothing and write no history.
- R6 mechanics: have the bar remember the removed `(index, item)` when it commits a
  `selected_pane` submission (`_PreparedSubmission` already carries `selected_index` and
  the pane texts). Expose `restore_last_submitted_pane()`, call it from `_after` on both
  cancel and fill, and clear the record on launch acceptance or the next stack mutation.
  This also fixes the cancel loss independently of the fill feature.

### 5.5 Common-placeholder store

`record_prompt_placeholders` currently runs only at launch confirm, on the pre-substitution
body. Filled tags vanish before launch, so they would never be learned. Recording the
whole pre-fill body at fill time double-counts the unfilled tags at their eventual
launch. Cleanest fix: add an optional `only: Collection[str]` filter and record just the
filled tags at fill time. This is low priority; skipping fill-time recording is an
acceptable v1.

### 5.6 Stash tab (phase 2)

On `<`, build fields from `entry.text`, push the fill-purpose modal, and on result call
`rewrite_prompt_stash(prompt_stash_path(), [replace(entry, text=new_text)])` under the
existing `_prompt_stash_write_lock()`. Then repaint the row and toast as above. Reuse
the snapshot-count refresh that `_write_pinned_update` already does.

### 5.7 Tests and docs

- Modal: partial fill dismisses with only the non-empty values; zero values stays open;
  in fill purpose, Enter on the last field fills; `Ctrl+S` is absent when
  `fill_enabled=False`.
- Composer: `g<` on a two-pane stack fills both panes, leaves backticked/fenced copies
  alone, is undoable per pane with `u`, preserves the cursor, and skips auxiliary panes
  and frontmatter.
- Launch path: in-panel `Ctrl+S` fills and launches nothing; the `g<enter>` + Esc
  regression restores the pane; the `g<enter>` + `Ctrl+S` path restores and fills.
- Docs: the *Raw Placeholder Inputs* section of `docs/reference/tui/prompt-input.md`,
  `docs/reference/macros/templating.md#raw-prompt-placeholders`, the `g`-prefix and
  Stash-tab key lists in `docs/reference/tui/prompt-stacks.md`, and
  `docs/reference/tui/keymaps.md`. Read the `docs_writing.md` and `lint_and_test.md`
  memories before landing.
- No sase-core change. No `sase-core-revision.txt` bump.

---

## 6. Alternatives considered

| Alternative | Assessment |
| --- | --- |
| Keep manual `ca<` editing | Works today, but it is O(occurrences), ignores literal zones, and is easy to get wrong across panes. This is exactly what the feature removes. |
| In-panel key only (the original proposal) | Lowest effort, but it requires starting a launch, collides with the chooser's `Ctrl+S` meaning one step earlier, and still needs R1, R3, and R6. A fine **subset** of the recommendation, not a substitute for it. |
| Fill + auto-stash in one key | Saves one keystroke but is ambiguous for stacks and pinned rows, and skips review. Rejected (R5); the Stash-tab path is the honest one-step version. |
| Inline "change this tag everywhere" (cursor on `<tag>`, prompt for one value) | Lighter, but duplicates the panel. The panel with `initial_focus` on the cursor's tag gives the same feel. |
| `]<` / `[<` jump-to-next-placeholder motions | Nice complement for manual edits, but orthogonal. Optional follow-up. |
| Composer border pill `‹› N` (like the `TODO N` pill) | Makes unresolved tags visible at a glance. Optional follow-up. |
| `sase prompt stash fill <id> tag=value` CLI (agents fill your stash when they finish) | Powerful but intrusive: agents mutating a human's draft pile. Premature; `%wait` + `agents[...]` already covers agent-produced values. |
| `%wait:<producer>` + `{{ agents[...] }}` | **Best fit for agent-produced values.** It needs a stable producer `%id` and a published value, and gives up pre-launch review. Recommended alongside this feature, not instead of it. |

---

## 7. Recommended solution

1. **Build one fill engine:** raw placeholders only, partial, through the Rust
   `substitute_raw_placeholders`, applied per agent pane as one undoable whole-buffer
   edit that reuses the `gf` rewrite helper. It never launches, never writes history,
   and never auto-stashes.
2. **Add the composer command `g<` / `Ctrl+G <`.** It opens the Prompt Inputs panel in
   *fill mode*: title "Fill placeholders", no INPUTS section, empty field = keep, and
   Enter or `Ctrl+S` fills. It focuses the tag under the cursor and appears in the `g`
   hint panel only when the stack has a live placeholder.
3. **Add `Ctrl+S` inside the submit-opened Prompt Inputs panel** as "fill without
   launching", with a visible `Fill only ^S` button. Enable it only when a composer is
   mounted, and **only after** the selected-pane pane-loss is fixed (or disable it on
   that path for v1). This is your original request, and `Ctrl+S` is the right key for
   it: free in the panel, "save, don't run" across sase's modals, and paired with the
   composer's `Ctrl+S` it gives the "fill, then stash" rhythm. Each misfire errs toward
   not launching.
4. **Fix the pre-existing `g<enter>`-then-Esc pane loss** as part of (3); it is worth
   fixing regardless.
5. **Phase 2: Stash-tab `<`** to fill a stashed row in place via `rewrite_prompt_stash`.
   It preserves id, pin, and position, archives the old text, and avoids the
   pinned-row duplicate trap.
6. **For placeholders that stand in for agent-produced filenames, prefer `%wait` +
   `{{ agents["<producer>"]… }}`** (`plan_file`, `artifacts[0].path`, `sase var set`),
   so those prompts never need to be stashed at all.

No sase-core or wire changes are needed. Everything stays on the TUI/glue side of the
Rust boundary.
