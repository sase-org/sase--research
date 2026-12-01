# In-place placeholder resolution in the prompt composer (`gi`, not `ctrl+s`)

- Swarm role: researcher `mus` (independent report; no peer report consulted).
- Date: 2026-12-01. Checkout: sase repo (workspace `sase_15`); research repo opened
  via `sase repo open research`.
- Request: a keymap (suggested `<ctrl+s>`) that fills the prompt composer's
  `<placeholder>` values **in place without submitting** (no agent launch), so a
  draft can be resolved and then re-stashed once asynchronously-arriving values
  (e.g. filenames decided by still-running agents) become known.

## 1. Recommendation (TL;DR)

**Do it, but not on `ctrl+s`, and not as a new collection UI.** The feature fills a
real gap, and ~80% of it already exists. Recommended shape:

1. **Reuse `InputCollectionModal`** (`src/sase/ace/tui/modals/input_collection_modal.py`)
   in a new **apply mode**: same one-page placeholder + declared-`input:` form, but
   the confirm button reads **"Apply"** and dismisses with the values instead of
   launching.
2. **Substitute with the existing pure logic** `apply_prompt_input_values`
   (`src/sase/agent/prompt_placeholder_inputs.py:95`) and **replace the composer
   text in place** as one atomic edit (single undo step). No submit, no history
   write, no launch.
3. **Bind it to `gi`** (prompt `g`-prefix + `i` for *inputs*), which is free,
   discoverable through the existing hint panel, and works in every vim mode via
   the shared prefix mixin. Optionally add `ctrl+enter` later as a speed chord
   after verifying Textual/terminal delivery; **do not ship on `ctrl+s`** — it is
   taken (see §3).
4. Scope v1 to: active draft as one unit (all panes + shared frontmatter, same as
   the submit path), all-or-nothing validation (same as submit), literal zones
   respected, toast no-op when there is nothing to fill.

Justification, alternatives, and the full requirement deltas are in §3–§5.
Implementation sketch is in §6.

## 2. How placeholders, collection, and stash work today

### 2.1 What counts as a placeholder

- **Raw `<placeholder>` tags** in the prompt *body* (frontmatter excluded) are
  parsed by the Rust core binding through `raw_placeholder_fields`
  (`src/sase/macro/raw_placeholders.py:28`). Literal zones (backticked, fenced)
  stay literal; substitution via `substitute_raw_placeholders`
  (`src/sase/macro/raw_placeholders.py:37`) leaves those spans untouched.
- **Declared `input:` frontmatter args** are parsed by `parse_prompt_input_request`
  (`src/sase/agent/prompt_inputs.py`, tested in `tests/test_prompt_inputs.py`).
  Rendering through `render_prompt_with_inputs` substitutes `{{ name }}` in
  **every** `---`-separated segment and consumes the `input:` block.
- The unified plan is `PromptInputPlan` / `PromptInputValues` with
  `build_prompt_input_plan` + `apply_prompt_input_values`
  (`src/sase/agent/prompt_placeholder_inputs.py:31-105`). Raw substitution runs
  first, declared-input rendering second. Collection is gated by
  `ace.prompt_inputs.collect_raw_placeholders` (default on).
- This module is deliberately pure logic with **no Rust change needed**: the
  bindings the feature needs already exist, so the Rust backend boundary
  (`sase_core` repo) is untouched and no `sase-core-revision.txt` pin move is
  required.

### 2.2 Submit-time collection (the UI to reuse)

- `_finish_agent_launch` (`src/sase/ace/tui/actions/agent_workflow/_launch_prompt_inputs.py:43`)
  builds the plan; when `plan.needs_collection`, it pushes `InputCollectionModal`
  and launches from the callback with substituted text. Cancel leaves the bar
  mounted and launches nothing.
- The modal (`src/sase/ace/tui/modals/input_collection_modal.py:41`):
  placeholders first (with `×n` occurrence counts and source context), declared
  inputs second via `TypedInputForm`; `enter` = next field, `ctrl+l` = keep
  literal, `escape` = cancel; confirm is disabled until **all** fields are valid;
  the confirm label is `Launch {N} agent(s)`.
- On confirm the *pre-substitution* body is recorded into the common-placeholder
  store (`record_prompt_placeholders`) so the `<` completion menu keeps learning
  the tags the user wrote (`src/sase/history/prompt_placeholders.py:147`).

### 2.3 Composer, highlighting, completion, stash

- The composer is `PromptInputBar` with a **prompt stack** (one or more panes in
  launch order, split at top-level `---`, plus a shared `FrontmatterPanel`);
  glossary `prompt composer` documents `gj/gk` focus, `gJ/gK` reorder, `Enter`
  submit chooser, `g<enter>` single-pane launch (read via audited
  `sase memory read`).
- `PlaceholderHighlightMixin` (`src/sase/ace/tui/widgets/_placeholder_highlight.py`)
  overlays `<…>` spans; `placeholder_completion.py` + `history/prompt_placeholders.py`
  + `history/prompt_placeholder_ranking.py` feed the `<`-triggered menu (common
  tags by `count` desc / `last_used` desc, prompt-local tags first).
- Stash: `stash_active_pane` / `stash_all_panes`
  (`src/sase/ace/tui/widgets/_prompt_input_bar_stash_actions.py:113-…`) capture
  stripped pane text + shared frontmatter + cursor
  (`stash_cursor_for_stripped_text`) into the durable per-user stash; restore
  pops/keeps/deletes via `_prompt_bar_stash_restore_apply.py`. Glossary
  `prompt stash`: `Ctrl+S` stashes a pane, `gs` the stack; empty `Ctrl+S` opens
  the stash panel; `@`/`@@` restore from the Stash tab.

## 3. Keymap analysis: `ctrl+s` is taken — use `gi`

### 3.1 `ctrl+s` collides three ways

1. **Prompt-local (the exact context requested): `ctrl+s` = stash active pane.**
   Hardcoded in `PromptTextAreaKeyHandlingMixin._on_key`
   (`src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py:321-328`):
   *"Active-pane stash. `^S` is prompt-local in every vim mode."* Rebinding it
   would destroy the muscle memory behind the user's own stated workflow
   (resolve → **re-stash**) and contradict the glossary (`Ctrl+S` stashes).
2. **App-level: `ctrl+s` = `toggle_node_panel`**
   (`src/sase/default_config.yml:902`, `src/sase/ace/tui/bindings.py:308`).
3. **Gate modal: `ctrl+s` = `submit_branch`**
   (`src/sase/default_config.yml:694`). A user filling placeholders in a stashed
   plan-feedback or gate-adjacent draft would meet three meanings for one chord.

### 3.2 What is actually free in the prompt composer

Prompt-local `ctrl` chords already consumed (all in
`_prompt_text_area_key_handling.py`): `s` (stash), `c` (cancel), `k` (history),
`g` (prefix), `r` (file finder), `n`/`p` (completion/MRU/macro-arg cycle),
`t` (completion dispatch), `l` (ghost/soft-completion accept), `f` (accept when
menu open, else readline), `d` (delete candidate when supported), `j` (newline),
`y` (workflow YAML, via `BINDINGS`), `tab`/`shift+tab` (snippets/tabstops/lists),
`enter` (submit). Chords that fall through to readline/TextArea defaults
(`a` BOL, `e` EOL, `w` kill-word, `u`, `h`, `b`, `o`, `q`, `v`, `z`) are
unavailable in practice — stealing them breaks line editing.
The `g`-prefix table (`_prompt_input_bar_g_prefix_dispatch.py`, ~25 entries:
`d f G m D b enter ctrl+c j k J K - = s S t T w x X L p r`) still has free,
mnemonic letters — notably **`i`**. It is also the letter the gate modal
already uses for `open_inputs` (`default_config.yml:697`-adjacent), so `gi`
reads as *"g → inputs"* consistently across surfaces. The prefix mixin handles
both bare-`g` and `ctrl+g` arming, all vim modes, and the hint panel, so the
binding is self-documenting with no config-schema change (per-note gotcha: a
*configurable* key would additionally require a `default_config.yml` entry;
`gi` needs only a hint-metadata row in
`_prompt_input_bar_g_prefix_hint_metadata.py` plus a help-modal line).

### 3.3 Recommendation

- **v1: `gi`.** Free, mnemonic, mode-safe, discoverable, zero terminal risk
  (`ctrl+i` ≡ `tab` in most terminals, so the superficially attractive `ctrl+i`
  is disqualified; `ctrl+enter`/`alt+enter` are terminal-dependent and should
  at most be a later accelerator after delivery testing).
- Explicit non-goals: no chord that shadows readline, no vim normal-mode bare
  letter (would fight motions), no reuse of `ctrl+s`.

## 4. Critique of the requested plan

**Is it a good idea? Yes, with the adjustments in §5.** The motivating case is
genuine: placeholder values genuinely arrive asynchronously (filenames decided
by running agents), and today the user must either submit prematurely or
hand-edit every occurrence — hand-editing is exactly what `<`-completion and
the `×n` occurrence display already admit is error-prone. Resolving in place
and re-stashing closes the loop the stash feature left open.

Weaknesses / risks in the plan as stated:

1. **Wrong key in the request.** `ctrl+s` feels like "save/apply" from other
   editors, but here it *is* stash. Shipping the request literally creates a
   mode error in the user's highest-frequency workflow.
2. **Scope ambiguity: what gets resolved.** Raw `<…>` only, or declared
   `input:` too? Resolving declared inputs *consumes shared frontmatter*,
   which is stack-global. A per-pane implementation would corrupt sibling
   panes' `{{ vars }}`. The only coherent unit is the **whole draft**
   (all panes + shared frontmatter), mirroring the submit path — this must be
   specified, not left to implementer intuition.
3. **A second collection UI would fork behavior.** Building any new prompt for
   values (rather than reusing `InputCollectionModal`) duplicates validation,
   literal-toggle, progress, and accessibility behavior, and the two will drift
   (cf. `decisions:corpus-before-mechanism` — reuse the existing corpus-backed
   mechanism). The modal needs an *apply mode*, not a sibling.
4. **Silent side effects to avoid:** recording prompt history on apply (must
   not — nothing launched); recording common-placeholder tags on apply (should
   not — the tags were recorded when first written; re-recording inflates
   counts); touching stash on apply (must not — the user's flow is explicitly
   resolve-then-*manually*-stash).
5. **Validation semantics need a decision.** Submit requires all-valid. For
   apply, partial application is tempting (fill the one known filename, leave
   the rest) but complicates the modal contract. v1 should keep all-or-nothing
   (with `ctrl+l` literal escape hatch already covering "leave this one");
   partial-fill is a named follow-up, not v1 scope.
6. **Discoverability.** A bare chord with no hint/help entry will be found by
   exactly one user. Registration in the `g`-hint panel + help modal is part
   of done.

What I would **not** do instead: auto-resolve on stash (surprising writes into
stashed drafts, violates least surprise, and fires when values are *least*
likely known); a macro/snippet wrapper (heavyweight for a two-step op, and
macros already have their own placeholder→`input:` conversion in
`_local_macro_conversion.py`); resolving in `$EDITOR` (out-of-band, loses
completion/ranking/validation).

## 5. Adjusted requirements (deltas from the request marked **[ADJ]**)

- R1. **[ADJ — key]** Binding is `gi` (prompt `g`-prefix), not `ctrl+s`.
  Documented in the `g`-hint panel and help modal.
- R2. Reuses `InputCollectionModal` in apply mode: identical fields, ordering,
  validation, and `ctrl+l` literal behavior; confirm button reads "Apply" (or
  "Apply values"); cancel leaves the composer byte-identical.
- R3. Applies via `apply_prompt_input_values` (raw first, declared second —
  same order as submit), replacing **the whole draft** (all panes +
  frontmatter, re-split at top-level `---`) as **one atomic edit** preserving
  an approximate cursor and comprising a single undo step.
- R4. Respects literal zones (backticked/fenced spans untouched — inherited
  from the Rust substitution) and the `collect_raw_placeholders` toggle: with
  the toggle off, only declared inputs are offered.
- R5. No-op with an informational toast when `plan.needs_collection` is false
  ("No placeholders to fill").
- R6. No side effects: no launch, no history write, no common-placeholder
  re-record, no stash write. (Only *newly typed* tags from future submits feed
  the store, as today.)
- R7. v1 keeps all-or-nothing validation; partial application is explicitly
  deferred (filed as follow-up, not silently added).
- R8. Multi-pane: operates stack-wide (see §4.2); single-pane drafts
  (Plan Feedback / Coder Prompt, no stack panel) work identically on their one
  pane.
- R9. Non-goals v1: no configurable key (hardcoded prompt-local like `ctrl+s`
  stash, so no `default_config.yml`/schema change), no `ctrl+enter`
  accelerator, no auto-apply hooks, no Rust changes.

## 6. Implementation sketch (for the implementing agent)

1. `input_collection_modal.py`: add `mode: Literal["launch","apply"]`
   (default `"launch"`); confirm label "Apply" in apply mode; dismiss with
   `PromptInputValues` in both modes (launch behavior unchanged).
2. New mixin or extension beside `_launch_prompt_inputs.py`, e.g.
   `_apply_prompt_inputs.py`: `build_prompt_input_plan(text)` on the current
   draft (whole-stack text + shared frontmatter, mirroring submit's assembly);
   if `needs_collection`, push modal in apply mode; on values, run
   `apply_prompt_input_values`, re-split panes at top-level `---`, restore
   focus/cursor via the existing `stash_cursor_for_stripped_text` pattern.
3. `PromptTextArea` stacking: apply-mode entry as the `gi` continuation —
   new `_PromptGPrefixBinding("i", …)` + availability/label rows +
   `_prompt_input_bar_g_prefix_hint_metadata.py` entry; dispatch calls the
   mixin. No `default_config.yml` change (prompt-local hardcoded, like the
   `ctrl+s` stash above it); add help-modal coverage where `gs`/`Ctrl+S` are
   listed.
4. Edge cases to handle explicitly: empty draft (open stash panel? No —
   toast, since there is nothing to fill; do not overload empty-`ctrl+s`
   semantics); auxiliary (snippet/mini-macro) panes focused (no-op, like
   stash); frontmatter-only drafts; `×n` multi-occurrence tags (already
   handled by substitution).
5. Tests: pure-logic cases alongside `tests/test_prompt_inputs.py` (apply
   whole-stack text incl. `---` re-split; literal zones untouched; toggle-off
   only-declared; no-op detection); TUI-level test for `gi` dispatch →
   modal-in-apply-mode → composer text replaced, bar still mounted, no launch
   recorded. Gate: `just check` (per `lint_and_test.md`; `just check-full`
   only if explicitly instructed).

## 7. Verification of this research (not of an implementation)

- Code facts above were read directly from the checkout (`sase_15`), not
  inferred: key handling (`_prompt_text_area_key_handling.py:304-341`),
  stash mixin (`_prompt_input_bar_stash_actions.py:113-148`), submit/collection
  flow (`_launch_prompt_inputs.py:43-166`), modal
  (`input_collection_modal.py:41-120` + confirm/validation sections),
  pure logic (`prompt_placeholder_inputs.py:31-105`), Rust facade
  (`macro/raw_placeholders.py`), completion/highlight/ranking modules, and
  `default_config.yml` bindings (`ctrl+s` at lines 694/902).
- Memory reads were audited: `tui.md`, `lint_and_test.md`,
  `glossary:prompt stash`, `glossary:prompt composer`, `glossary:artifact`,
  `decisions:single-turn-agents`, `decisions:corpus-before-mechanism`,
  `roster:decisions`.
- No peer-report files were located, opened, or consulted (existence check
  only on the target directory to pick a non-colliding stem, per instructions).
- Independent probe verdict: nothing in the tree already resolves placeholders
  without submitting — `_local_macro_conversion.py` is macro-definition
  conversion, not draft resolution — so this is new behavior, not a duplicate.

## 8. Open questions for the lead (not blockers)

1. Should a later `ctrl+enter` accelerator be added after terminal-delivery
   testing, or is `gi` sufficient permanently?
2. Should apply-mode eventually allow partial fill (confirm with empties left
   as tags), or stay all-or-nothing to match submit?
3. Should the stash panel gain a per-row "fill placeholders" action later, or
   is composer-only the right permanent scope? (Composer-only recommended;
   stash rows restore into the composer where `gi` already works.)
