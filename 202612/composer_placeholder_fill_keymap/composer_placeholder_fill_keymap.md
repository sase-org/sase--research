# Fill composer placeholders without launching: consolidated research

> **Research query:** What is the most intuitive keymap (perhaps `<ctrl+s>`) and the best way to implement it so that, when the prompt composer prompts for placeholder values (e.g. `<foo>`), the provided values replace the placeholders without submitting the prompt or launching agents — for example, to re-stash a prompt once a placeholder filename decided by a still-running agent is known? Is this a good idea, would a different approach be better, which requirement adjustments are justified, and what solution is recommended?

![Infographic summarizing the recommendation: Ctrl+S inside the Prompt Inputs panel applies typed raw-placeholder values to the composer draft without launching agents, and g< opens the panel in fill mode from the composer](composer_placeholder_fill_keymap_infographic.png)

## Bottom line

**Build it.** All five researchers independently concluded the feature is a real,
cheap win: the Prompt Inputs panel already deduplicates raw `<tag>` occurrences,
shows counts and context, and the Rust substitution engine already supports exactly
the partial, literal-zone-respecting replacement this feature needs. Nothing in the
tree does this today, so it is new behavior, not a duplicate.

**Recommended solution (dual entry, one engine):**

1. **In the Prompt Inputs panel: `Ctrl+S` = "Apply to draft"** (plus a visible
   `Apply` button and footer hint `^s apply`). It writes every non-empty,
   non-literal raw-placeholder value back into the mounted composer draft and
   launches nothing. Partial fills are allowed; empty fields leave their tags
   untouched. This is [the keymap the request asked for](#in-the-panel), on the
   surface the request described — and `Ctrl+S` is confirmed unbound inside the
   modal.
2. **In the composer: [`g<` / `Ctrl+G <`](#in-the-composer)** opens the same panel
   in a dedicated **fill mode** (no submit chooser, no TODO warning, `Enter` on the
   last field applies instead of launching, declared-`input:` section hidden). The
   hint row appears only when the stack has at least one live raw tag.
3. **Raw `<...>` tags only; never declared `input:` frontmatter.** Substitution
   goes through the existing Rust binding (`substitute_raw_placeholders`); no
   sase-core change, no `sase-core-revision.txt` bump.
4. **Fix the pre-existing selected-pane data-loss bug first**
   ([implementation blueprint](#implementation-blueprint)): today, `g<enter>` on a
   multi-pane stack removes the pane *before* the panel opens, so even Esc silently
   loses it. Defer removal until launch acceptance.
5. **No auto-stash, no history write, no launch-side effects.** After applying,
   the ordinary `Ctrl+S` / `gs` stash chords park the filled draft — the two-beat
   `Ctrl+S` (apply) → `Ctrl+S` (stash) rhythm is the motivating workflow.

```mermaid
---
title: "How does a value reach the draft without launching?"
accTitle: "Fill placeholders without launching agents"
accDescr: "Two doors reach the same Prompt Inputs panel: a direct composer fill-mode opener and the existing submit path. Ctrl+S applies typed raw-tag values to the mounted draft; launching stays a separate explicit confirm."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 20
    wrappingWidth: 260
---
flowchart TD
  DRAFT["`**Composer draft**<br/>live raw tags like &lt;plan file&gt;`"]
  Q1{{"`**Launching now?**`"}}
  FILLDOOR["`**g&lt; / Ctrl+G &lt;**<br/>opens panel in fill mode`"]
  SUBMITDOOR["`**Enter submit path**<br/>opens panel in launch mode`"]
  PANEL["`**Prompt Inputs panel**<br/>one row per unique tag`"]
  APPLY["`**Ctrl+S or Apply button**<br/>partial fill, raw tags only`"]
  LAUNCH["`**Launch confirm**<br/>launch mode only; all rows valid`"]
  UPDATED["`**Draft updated in place**<br/>undoable; unanswered tags remain`"]
  STASH["`**Ctrl+S / gs**<br/>re-stash the filled draft`"]
  DRAFT --> Q1
  Q1 -->|No| FILLDOOR
  Q1 -->|Yes| SUBMITDOOR
  FILLDOOR --> PANEL
  SUBMITDOOR --> PANEL
  PANEL -->|"typed values,<br/>no launch"| APPLY
  PANEL -->|"explicit launch"| LAUNCH
  APPLY ==> UPDATED
  UPDATED --> STASH
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1 decision
  class DRAFT,FILLDOOR,SUBMITDOOR,PANEL focus
  class APPLY,UPDATED,STASH,LAUNCH outcome
```

**Figure 1.** Both doors reach the same Prompt Inputs panel; `Ctrl+S` applies typed
raw-tag values back into the mounted draft without launching, and launch stays its
own explicit confirm. (Rendered 610×1012 px, fit 88.2% under the PDF config.)

## Critique of the original plan

The idea is good and the motivating workflow (stash a draft whose `<filename>`
tags await still-running agents; fill them as agents finish; re-stash) is exactly
what the panel's dedup/occurrence-count UI was built to edit — manual `ca<`-style
editing is O(occurrences), cross-pane, and unprotected in literal zones. But the
request as literally stated has three flaws the swarm unanimously identified:

1. **`Ctrl+S` cannot be the composer chord** — it is stash, which is the very
   follow-up action the workflow needs. It *is* the right chord inside the panel.
2. **Submit cannot be the only door.** Reaching the panel today requires declaring
   launch intent twice (Enter, then chooser), possibly overriding a TODO launch
   warning, and one `Enter` too many on the last field launches agents. If no
   live placeholder remains (already filled, tag in backticks, or collection
   toggled off), the "pretend launch" becomes a real, accidental launch.
3. **"Prompts me for placeholder values" needs a write-back target.** Several
   launch paths reach the panel with no composer mounted (prompt-history submit,
   `$EDITOR` return with stale bar text, `%wait` relaunch, mentor review). Apply
   must be scoped to live composer-origin submissions and hidden elsewhere.

[The submit-only risk diagram](#figure-submit-only-risk) traces both accidental-launch
branches of today's submit path: no live placeholder left to collect, or one `Enter`
too many on the last field.

<div id="figure-submit-only-risk">

```mermaid
---
title: "Why is submit-only access risky for filling?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  SUBMIT["`**Submit confirmed**<br/>Raw-tag-only prompt`"]
  LIVE{{"`**Live tags collected?**`"}}
  PANEL["`**Prompt Inputs panel**<br/>Fields shown`"]
  LAUNCH["`**Agents launch**<br/>Despite editing intent`"]
  SUBMIT -->|"follow current submit path"| LIVE
  LIVE -->|"Yes"| PANEL
  LIVE -->|"No: filled, literal,<br/>or collection off"| LAUNCH
  PANEL -->|"all valid + extra Enter<br/>on last field"| LAUNCH
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class SUBMIT,PANEL focus
  class LIVE decision
  class LAUNCH risk
```

_Submit-only access risks an immediate launch with no collected tags, or a launch after an extra Enter when all rows are valid._

</div>

## Keymap decision

### In the panel

**`Ctrl+S`** (4 of 5 researchers agree).

gem's 26-letter audit and cld's independent audit both conclude `Ctrl+S` is one of
only ~3 viable control chords inside the panel (fields are `SingleLineVimTextArea`s:
letters type, most ctrl chords are readline/vim editing, `ctrl+l` and `ctrl+t` are
taken, `ctrl+r` is vim redo, modified-Enter is unreliable without the kitty
protocol — SASE uses zero modified-Enter bindings anywhere). `Ctrl+S` also matches
SASE's own convention: ~20 form modals use it as "commit this form without running
anything", and in the composer it already means "park this, don't launch". mus's
rejection conflated the composer-level binding with the modal's scope — the modal
shadows the composer, so no collision exists. Runner-up if the overload ever
bothers you: `Ctrl+O` ("open back in composer", precedent in `MacroSelectModal`).

Two deliberate consequences:

- **Retire the submit chooser's `ctrl+s` → "Submit all" alias** (keep `a` and
  `Enter`). It is the one place in this flow where `Ctrl+S` means *launch*, and
  with no live placeholders it launches immediately. cdx is right that this is a
  small, explicit compatibility change, not a side effect to slip in; cld's "the
  misfire is benign" holds only when a live placeholder exists to intercept it.
- A rapid double-tap (`Ctrl+S` in panel, panel closes, `Ctrl+S` again) stashes the
  filled pane — which is the desired workflow, and stash is recoverable via `@@`.
  Do not let one keypress propagate through dismissal.

### In the composer

**`g<` / `Ctrl+G <`** (lead pick between the swarm's two camps).

The reports split 2–2 (`g<`: cld, gem; `gi`: grk, mus; cdx proposed a submit-chooser
`p` entry instead, which is redundant once a direct opener exists). The lead
verified both keys are free and dispatchable. **`g<` wins** on three grounds:

- It follows the table's existing symbolic convention: `g-` adds a pane (mirrors
  `---`), `g=` toggles frontmatter (mirrors `key: value`), `g<` fills
  `<placeholders>` (mirrors the tag glyph itself).
- Vim's `g<` ("show last command output") is meaningless in a text field, while
  vim's `gi` (resume insert at last insert point) is real muscle memory for a vim
  user; claiming it blocks ever implementing it.
- The hint row is availability-gated (shown only when a live raw tag exists), so
  the "noisy glyph" objection costs nothing in practice.

`gi` remains a fine fallback if `<` proves awkward to type. Both resolve
identically for bare-`g` (NORMAL) and `Ctrl+G` (INSERT and NORMAL). Hardcode both
new keys for v1, like `ctrl+l` and the rest of the `g` table — no
`default_config.yml` or keymap-scope change (the `gotchas` rule applies only if a
configurable key is added; a typed `ace.keymaps.prompt_inputs` scope is a possible
follow-up, per cdx).

## Requirement adjustments explicitly called out

These change the request as written; each was independently justified by at least
three reports:

| # | Adjustment | Why |
| --- | --- | --- |
| A1 | **Partial fill is required**, not optional. Non-empty field → replace every live occurrence across agent panes; empty field → leave the tag. Zero typed values → warning toast, panel stays open. `Ctrl+L` literal marks stay a launch-time instruction and are never consumed by apply. | The motivating case is "I know one of three values". mus's all-or-nothing v1 would defeat it. Omit unanswered keys entirely — an explicit `""` deletes the tag in Rust. |
| A2 | **Raw `<...>` tags only.** Fill mode hides the declared-`input:` section; from a launch-mode panel, apply substitutes raw values only and toasts that declared inputs render at launch (warn if declared fields held typed text). Frontmatter is never touched. | `render_prompt_with_inputs` is all-or-nothing Jinja and strips `input:` — destructive to a re-stashable draft (mus's whole-plan apply is rejected on cdx's probe evidence). Partial Jinja evaluation is a different, much larger feature. |
| A3 | **Add the direct composer opener** (`g<`); the in-panel key alone is a subset, not a solution. | Pretend-to-launch friction, TODO-modal interception, and the zero-placeholders accidental launch ([critique](#critique-of-the-original-plan)). The opener also bypasses `collect_raw_placeholders: false`, which is a submit-time gate. |
| A4 | **Write back per-pane, in place, undoably** — never join-and-reparse the stack. One undo step per changed pane via the `gf` `_replace_via_keyboard` pattern; auxiliary (snippet/mini-macro) panes and frontmatter untouched; a value containing `---` must not split panes. | Reparsing reassigns pane ids and loses cursor/history; `load_text()` clears history. Stack-wide atomic undo would need a new editor primitive — out of scope. |
| A5 | **Fix the selected-pane lifecycle first**: defer `remove_selected()` until launch acceptance (`_accept_resolved_launch`), threading origin bar/generation/item-id through `Submitted` the way `HistoryRequested` already does. | Pre-existing Esc data loss ([ground truth](#ground-truth-the-swarm-converged-on-and-the-lead-re-verified)); apply needs the origin pane to exist. Deferral (gem/cdx) is cleaner than cld's restore-on-cancel since it fixes cancel too, at the cost of updating tests that pin the current removal order. If the fix slips, ship v1 with apply disabled on that path. |
| A6 | **No side effects**: no launch, no pending-launch record, no prompt-history write, no auto-stash, no dispatch/hold/prediction recording. Apply is an editor operation; stash afterwards stays explicit. | Unanimous. Auto-stash hides the result, is ambiguous for stacks/pinned rows, and skips the review beat. |
| A7 | **Make intent explicit in the modal contract**: a tagged result (`action: "launch" | "apply"` + values), never inferred from completeness or focus. Guard apply with an origin-generation check; on a stale origin keep the typed values recoverable instead of silently dropping them. | The launch mixin currently treats any non-`None` result as launch intent. |
| A8 | Common-placeholder store: optionally record **only the tags actually applied** (an `only=` filter on `record_prompt_placeholders`); skipping fill-time recording entirely is acceptable v1. | grk's record-whole-body double-counts remaining tags; mus's never-record loses learning for tags that vanish before launch. Low priority. |
| A9 | **Scope**: agent panes of the live prompt stack only. Plan Feedback / Coder Prompt reuse and bar-less launch origins hide the apply affordance in v1 (gem's "load result into the composer" for detached origins is a possible later extension, but the `$EDITOR`-return stale-bar hazard makes it risky now). | [Critique, point 3](#critique-of-the-original-plan). |

## Condensed behavior contract

- Apply with some values → replace those names everywhere in agent panes, keep the
  rest, return focus to the origin pane (cursor on the next remaining live tag is
  the least surprising landing), toast e.g. `Applied 2 placeholders (1 remaining)`.
- Apply with all values → same; completeness never turns apply into launch.
- Cancel → draft byte-identical (after A5, including the selected-pane path).
- Launch → existing behavior, untouched: all-valid rule, literal marks, full
  render including declared inputs, history, substitution recording.
- Values that themselves contain `<other>` are not re-scanned (Rust guarantee);
  they surface on the next collection visit.
- Unicode/whitespace in values preserved verbatim; no `.strip()` normalization.
- Substitution is a cheap Rust call on prompt-sized text — run it synchronously on
  the UI thread (`tui_perf` rule: no thread hop on an explicit command); gate the
  `g<` hint cheaply (short-circuit on `"<" not in text`).

## Implementation blueprint

All presentation-side, in this repo. Likely surfaces (union of the reports,
deduplicated):

- `src/sase/ace/tui/modals/input_collection_modal.py` — `mode` param, tagged
  result dataclass, `ctrl+s` binding + `Apply` button + condensed footer
  (`<enter> next · ^s apply · ^l literal · <esc> cancel`), partial-fill
  validation, empty/declared guards, fill-mode title "Fill placeholders".
- `src/sase/ace/tui/actions/agent_workflow/_launch_prompt_inputs.py` (and
  `_launch_submission.py`, `_prompt_bar_submit.py`) — branch on result intent;
  apply path bypasses `_launch_resolved_prompt` / `_accept_resolved_launch`
  entirely; thread origin metadata; deferred selected-pane removal (A5).
- `src/sase/ace/tui/widgets/_prompt_input_bar_submission_actions.py`,
  `_prompt_input_bar_messages.py` — origin-carrying `Submitted`, new
  fill-request message.
- `src/sase/ace/tui/widgets/` g-prefix dispatch/hint files — `"<"` entry with
  availability gate + label `fill placeholders (N)`.
- A shared whole-buffer rewrite helper refactored out of `_prompt_format.py` so
  `gf` and apply use one primitive.
- Help modal `PROMPT_INPUT_SECTION`; docs: `docs/reference/tui/prompt-input.md`
  (home for the new keys), `prompt-stacks.md` key list, templating reference
  one-liner. Read `docs_writing.md` and `lint_and_test.md` memories before
  landing; expect visual-snapshot golden updates for the panel footer/buttons.

[The selected-pane lifecycle diagram](#figure-selected-pane-lifecycle) contrasts
today's removal before the panel opens with the A5 deferral until launch acceptance,
which keeps the origin pane mounted for cancel and apply.

<div id="figure-selected-pane-lifecycle">

```mermaid
---
title: "When may a selected pane be removed?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 170
---
flowchart TB
  subgraph PROPOSAL["Proposed: defer pane removal"]
    INPUTS["`**Prompt Inputs panel**<br/>Origin pane mounted`"]
    KEEP["`**Keep selected pane**<br/>Cancel unchanged; apply edits`"]
    ACCEPT["`**Remove selected pane**<br/>After launch acceptance`"]
    INPUTS -.->|"Cancel or Apply"| KEEP
    INPUTS -.->|"Launch accepted"| ACCEPT
  end
  subgraph TODAY["Today: selected-pane submission"]
    REMOVE["`**Remove selected pane**<br/>Before inputs open`"]
    PANEL["`**Prompt Inputs panel**<br/>Origin pane gone`"]
    LOST["`**Cancel**<br/>Pane stays missing`"]
    REMOVE -->|"then open"| PANEL
    PANEL -->|"Esc"| LOST
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class PANEL,INPUTS focus
  class REMOVE,LOST risk
  class KEEP,ACCEPT outcome
  class INPUTS,KEEP,ACCEPT proposed
  style TODAY fill:none,stroke:#C0392B
  style PROPOSAL fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Keeping the selected pane until launch acceptance preserves Cancel and Apply; today's early removal loses cancelled work._

</div>

Test plan (merge of the five; the high-risk areas are lifecycle and launch
isolation, not substitution syntax):

1. Modal: partial apply returns only non-empty keys; zero values stays open;
   fill-mode Enter on last field applies; `ctrl+s` absent/disabled without a
   write-back target; literal rows excluded.
2. Launch mixin: apply creates no launch task, pending launch, history row, or
   prediction signal; launch branch unchanged; literal tags not re-prompted.
3. Multi-pane integration: `g<enter>` + Esc restores the pane (regression for the
   pre-existing bug); `g<enter>` + apply fills only the origin pane; whole-stack
   apply fills matching tags across panes, preserves order/ids/frontmatter/
   auxiliary panes; sibling panes never clobbered.
4. Editor semantics: one `u` per changed pane restores its tags; older undo
   history survives; backticked/fenced copies untouched; a value containing
   `---` does not split panes; cursor lands sanely.
5. End-to-end workflow: restore stash → fill one of two tags → apply → `Ctrl+S`
   stash → restore → only the remaining tag is collected; pinned-stash rows not
   silently overwritten.

## Ground truth the swarm converged on and the lead re-verified

Every report traced the same pipeline; the lead re-read the load-bearing lines in
this workspace. These facts constrain the design:

| Fact | Evidence |
| --- | --- |
| Composer `Ctrl+S` is already **stash active pane**, in every vim mode; `gs` stashes the stack; empty `Ctrl+S` opens the Stash tab. The original request's chord is taken *in the composer* — but free *inside the panel*. | `src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py:321`; `glossary:composer`, `glossary:stash` |
| `InputCollectionModal` ("Fill in this prompt") binds only `escape`, `ctrl+l` (keep literal), `enter` (next field); its sole confirm is `Launch N agent(s)`, disabled until **every** row is valid. Result type is `PromptInputValues | None` — any non-`None` result means launch. | `src/sase/ace/tui/modals/input_collection_modal.py:41-52,258` |
| The panel is reachable **only** by submitting: `Enter` → submit chooser → (possibly a TODO confirmation modal) → panel. The chooser itself binds **`ctrl+s` → "Submit all"**. | `src/sase/ace/tui/modals/prompt_submit_choice_modal.py:72`; `_launch_prompt_inputs.py` |
| Rust `substitute_raw_placeholders` already does partial, single-pass replacement: unmapped tags survive, literal zones (inline code, fences, `%macros_enabled:false`) survive, inserted values are not re-scanned. An explicitly supplied empty string **deletes** a tag, so apply must omit unanswered keys rather than send `""`. | `src/sase/macro/raw_placeholders.py:28,37`; `crates/sase_core/src/editor/placeholder.rs`; cdx's runtime probes |
| `apply_prompt_input_values` also runs `render_prompt_with_inputs`, which renders the whole body as Jinja (`StrictUndefined`) and **strips the `input:` frontmatter**. Correct at launch, destructive to a reusable draft; cdx's probe confirmed a lone raw value raises `PromptInputError` when a declared input exists. | `src/sase/agent/prompt_placeholder_inputs.py:95`; `src/sase/agent/prompt_inputs.py:137` |
| **Pre-existing data-loss bug:** a selected-pane submission (`g<enter>` / chooser `c`) calls `self._stack.remove_selected()` and rebuilds the stack *before* the panel opens; cancelling the panel never restores the pane. | `src/sase/ace/tui/widgets/_prompt_input_bar_submission_actions.py:377-389` (lead re-read) |
| The prompt `g`-prefix table claims `d f G m D b <enter> j k J K - = s S t T w x X L` (+ `Ctrl+G`-only `p r ctrl+c`); **both `i` and `<` are free**, and the dispatcher resolves the second key to any printable character, so punctuation works. Vim `gi`/`g<` are unimplemented in the vim layer. | `_prompt_input_bar_g_prefix_dispatch.py:40-195`; `_prompt_text_area_key_g_prefix.py:39-44`; `_vim_normal_pending.py` (lead grep) |
| The `gf` formatter already implements the exact write-back primitive needed: a whole-buffer `_replace_via_keyboard` rewrite that is one vim undo step with cursor/selection mapped through a character diff. | `src/sase/ace/tui/widgets/_prompt_format.py:202+` |
| Raw collection is gated by `ace.prompt_inputs.collect_raw_placeholders` (default `true`); `rewrite_prompt_stash` already overwrites one stash row in place (used by `gS`). | `src/sase/default_config.yml:650`; `src/sase/core/prompt_stash_facade.py:96` |

Governing decision: `decisions:rust-core-required` — parsing/substitution stays on
the existing sase-core bindings; everything new here is presentation-side Python.
All five reports agree **no Rust change is needed**.

## Where the researchers disagreed, and the resolution

| Question | Positions | Resolution |
| --- | --- | --- |
| Composer opener key | `g<` (cld, gem) vs `gi` (grk, mus) vs chooser-`p` only (cdx) | **`g<`** ([keymap decision](#keymap-decision)); `gi` documented fallback; chooser entry unnecessary. |
| Partial fill in v1 | Required (cdx, cld, grk, gem) vs all-or-nothing (mus) | **Partial** — the request's own wording and the motivating case demand it; the mechanics are trivial (send only non-empty keys). |
| Apply declared inputs too | Raw-only (cdx, cld, grk, gem) vs whole plan (mus) | **Raw-only** — probe-verified destructive renderer (A2). |
| Pane-loss fix | Defer removal (cdx, gem) vs remember-and-restore (cld) vs disable on that path (fallback) | **Defer removal** — fixes cancel and apply with one lifecycle, matching how whole-bar submissions already defer unmounting. |
| Chooser `ctrl+s` alias | Retire deliberately (cdx) vs benign, leave it (cld) | **Retire** (keep `a`), as its own small compatibility change — its failure mode is an instant launch exactly when the user's model says "don't launch". |
| Fill-time placeholder learning | Record body (grk) vs never (mus) vs `only=` filter (cld, gem) | **`only=` filter, or skip in v1** (A8). |
| In-panel key | `Ctrl+S` (4) vs rejected (mus) | **`Ctrl+S`** — mus's collision claim was out of scope for a modal binding. |

## Alternatives and complements not in v1

- **`%wait:<producer>` + `{{ agents["<producer>"].plan_file / .artifacts[0].path }}`
  / `sase var set`** — the structural answer for *agent-produced* filenames: the
  consumer launches immediately and never needs stashing. It requires a stable
  producer `%id`, producer cooperation, and gives up the human-review-before-launch
  beat, so it complements rather than replaces the fill feature (which covers every
  value a human decides or notices). Worth one docs paragraph next to the new keys.
- **Phase 2 — Stash-tab in-place fill** (`<` on a highlighted stash row → same
  fill-mode panel → `rewrite_prompt_stash` keeps id/pin/position, archives the old
  text as `overwritten`). The only variant that updates a stashed prompt without a
  restore/re-stash cycle, and it sidesteps the pinned-row duplicate trap. The
  facade already exists; design the fill-mode modal so this drops in.
- **Phase 2 — `Ctrl+T` path (or artifact-ref) completion in placeholder fields**
  (gem): raw rows are bare editors today while `type: path` declared inputs already
  complete; this directly multiplies the filename workflow's ergonomics.
- **Later** — `]<` / `[<` jump-to-next-tag motions; a composer `‹› N` unresolved-tag
  pill; apply-and-stash as a third chord once usage proves the need.
- **Rejected** — storing an unresolved template plus typed bindings in the stash
  (second representation, serialization, invalidation — the need is met by editing
  text); auto-resolve on stash; converting tags to macros (`gX`) for one-shot
  values; a new collection UI (fork of validation/literal/display behavior —
  reuse the modal; cf. `decisions:corpus-before-mechanism`).

## Open questions for Bryan

1. `g<` vs `gi` — [the lead picked `g<`](#in-the-composer); veto if `<` is awkward
   on your layout.
2. OK to retire the submit chooser's `ctrl+s` ("Submit all") alias in the same
   series (as its own commit)?
3. Priority of the [Phase-2 stash-tab in-place fill](#alternatives-and-complements-not-in-v1)
   — it is the true one-step version of "update my stashed prompt" and is cheap
   once fill mode exists.

## Inputs

*Lead consolidation of five independent swarm reports (`__cdx`, `__cld`, `__grk`,
`__mus`, `__gem` in this directory) plus the lead's own code verification.
2026-12-01. Verified against the sase checkout at workspace `sase_12`
(master, `034684b79e`).*

The five swarm reports in this directory (each independently sourced from the
sase/sase-core checkouts, audited memory reads — decisions roster,
`rust-core-required`, `tui.md`/`tui_perf.md`, `ace.md`, glossary composer/stash —
and, for cdx, isolated runtime probes of the Rust bindings and Textual 8.0.1).
Lead verification re-read the binding tables, modal contract, submission commit
path, g-prefix dispatcher, config gate, and stash facade in workspace `sase_12`
at `034684b79e`.
