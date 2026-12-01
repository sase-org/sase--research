---
create_time: 2026-12-01
updated_time: 2026-12-01
status: draft
researcher: grk
---

# Apply prompt placeholders without launching

**Question.** What is the best way to add a keymap that substitutes values
collected for raw `<placeholder>` tags in the prompt composer back into the
draft without launching any agents?

**Researcher.** grk (`research.78.grk`). Independent report. I did not read
peer reports from this swarm, their transcripts, or their contents.

Governing decisions: `decisions:rust-core-required` (reuse the existing
sase-core substitution binding; the new behavior is TUI presentation).
Glossary: `glossary:composer`, `glossary:stash`, `glossary:raw-prompt`.

## Bottom line

Build this. It is a small, real gap in a surface that already knows how to
collect unique raw tags.

The suggested `<ctrl+s>` binding is the right key **inside the Prompt Inputs
panel** and the wrong key **in the composer**. Composer `Ctrl+S` already
stashes the active pane. Reaching the panel only by submitting is also the
wrong exclusive entry: `Enter` currently means "I intend to launch," the
submit chooser sits in front of collection, and `Enter` on the last filled
field launches.

Recommended shape:

1. Composer opener: `gi` / `Ctrl+G i` opens the existing **Fill in this
   prompt** panel in **apply mode**.
2. Panel apply key: `Ctrl+S` writes filled raw-placeholder values into the
   mounted draft and dismisses the panel. No agents launch. The composer
   stays open.
3. Launch stays on the existing confirm path (`Launch N agents` / `Enter` on
   the last field when every required row is valid).
4. Apply is **partial**: filled tags are replaced, empty tags stay as
   `<label>`. That is the restash workflow.
5. Apply substitutes **raw `<label>` tags only**. Declared frontmatter
   `input:` values stay launch-time.

After apply, ordinary composer `Ctrl+S` / `gs` parks the filled draft. Same
chord, two contexts, both meaning "save progress, do not launch."

## Critique of the request

The motivating workflow is sound. Bryan currently stashes a draft that still
contains `<filename>` (or similar) because some running agent will decide the
value. When that agent finishes he restores the stash, hunts the tag, types
the path, and restashes. The Prompt Inputs panel already lists each distinct
live tag once, with a context snippet and an occurrence count. That unique-
tag-once UI is the right place to type the path. The panel's only confirm
today is launch.

Three problems with the request as stated.

**The composer already owns `Ctrl+S`.** In every vim mode of a prompt pane,
`Ctrl+S` is an active-pane stash (`_prompt_text_area_key_handling.py`,
comment: "`^S` is prompt-local in every vim mode"). Empty `Ctrl+S` opens the
Stash tab. `gs` / `Ctrl+G s` stashes the whole stack. Stealing that chord for
placeholder apply would break the exact follow-up the request wants
(restash). Glossary `glossary:composer` and `glossary:stash` document this
as canonical.

**Submit is a poor exclusive door.** Today's path to the panel is:

1. `Enter` opens the submit chooser (`ace.prompt_submission.confirm_on_enter`,
   default true).
2. `Enter` / `s` / `a` / `Ctrl+S` in that chooser commits a launch. Chooser
   `Ctrl+S` means "all panes," which **does** launch.
3. `_finish_agent_launch` in `_launch_prompt_inputs.py` builds a
   `PromptInputPlan`. If `needs_collection`, it pushes
   `InputCollectionModal` and launches only from the confirm callback.
4. `Enter` on the last valid field in that modal calls `_try_confirm`, which
   dismisses `PromptInputValues` and the callback launches.

A user who only wants to fill and restash has already said "launch" twice
before they can type a value, and one extra `Enter` after the last field
starts agents. The panel also requires every placeholder (or a `Ctrl+L`
literal mark) plus every required `input:` before confirm is enabled. The
restash case is often "I know one of three tags."

**The request names the wrong exclusive surface.** "When the prompt composer
prompts me for placeholder values" is the Prompt Inputs panel
(`InputCollectionModal`, title **Fill in this prompt**). That is the right
place for the apply chord. It is not enough by itself. There needs to be a
composer action that opens the same panel **without** going through submit.

The idea is still a good idea. I would take the same approach with those
three corrections, not a different product. In-composer tabstops, stash-
overlay fill, and `%wait` templating are complementary, not replacements.

## Requirement adjustments

Call-outs. These change the request; they are justified by the code that
already exists.

1. **Do not bind composer `Ctrl+S` to apply.** Keep stash. Bind `Ctrl+S` on
   the Prompt Inputs panel, where it is currently unused.
2. **Add a composer opener** `gi` / `Ctrl+G i` that opens the panel in apply
   mode. Availability: prompt mode, non-auxiliary pane, at least one live
   raw tag in the stack (same scan as launch collection). No live tags:
   toast and stay in the composer.
3. **Partial apply is required.** Launch confirm stays all-or-nothing.
   Apply writes every non-empty, non-literal raw value and leaves the rest
   as tags. A restash waiting on two running agents cannot wait for both
   names.
4. **Raw tags only.** `apply_prompt_input_values` also runs
   `render_prompt_with_inputs`, which substitutes Jinja `{{ name }}` and
   **drops** the `input:` / `inputs` frontmatter keys. That is correct for
   launch and destructive for a draft the user still wants to restash as a
   template. Apply-to-draft calls `substitute_raw_placeholders` per agent
   pane. Declared `input:` rows stay hidden in apply mode and are ignored if
   the launch-mode panel is dismissed with apply.
5. **Do not auto-stash after apply.** The user reviews the substituted text,
   can undo, then stashes with the ordinary chord. Auto-stash would hide
   mistakes and skip the "I have the value, let me look at it" beat.
6. **Do not write prompt history.** History records submitted prompts. Apply
   is a draft edit. Do record the pre-substitution body in the common-
   placeholder store, matching launch confirm (`record_prompt_placeholders`
   on the body before substitution) so `<` completion still learns the tags.
7. **Do not mark unfilled tags literal as a prerequisite for apply.**
   `Ctrl+L` remains the launch escape hatch ("keep this tag in the launched
   prompt"). For apply, an empty row already means "leave the tag."
8. **No feature flag and no new `ace.keymaps` scope for v1.** The modal's
   `Ctrl+L` is hardcoded `BINDINGS`. Composer `g` continuations live in
   `_PROMPT_G_PREFIX_BINDINGS`, not `default_config.yml`. Match that.
   Document in `docs/reference/tui/prompt-input.md`. `just fix` regenerates
   keymap reference only if a config key is added; v1 adds none.
9. **Plan Feedback and Coder Prompt are out of scope.** Those reuse
   `PromptInputBar` as a single pane without a stack (`glossary:composer`).
   Apply is an agent-prompt drafting action.
10. **Keep `ace.prompt_inputs.collect_raw_placeholders` as a submit-only
    gate.** When false, launch skips the panel. `gi` still opens apply mode.
    Filling a draft is independent of whether submit collects.

## What exists today

Raw `<label>` tags are a first-class TUI input, not an ad-hoc convention.

Classification and substitution live in sase-core and are consumed through
`sase.macro.raw_placeholders`. A label is nonempty, has no leading or
trailing whitespace, and is at most 100 characters. Repeated tags with the
same exact inner text are one logical field. Tags inside inline code, fenced
code, or `%macros_enabled:false` regions stay literal. Classification is
syntactic: `<div>` outside a code zone is a placeholder. Values are not
scanned again after substitution (`tests/macro/test_raw_placeholders.py`:
substituting `x` with `<y>` does not then consume `y` from that value).
Unmapped tags stay in the text, which is exactly the partial-apply contract.

Launch-time collection is already unified. `build_prompt_input_plan` in
`src/sase/agent/prompt_placeholder_inputs.py` scans the body (not YAML
frontmatter) for raw fields and reuses the declared `input:` parser. The
TUI mixin `_finish_agent_launch` opens `InputCollectionModal` when
`plan.needs_collection`, then on confirm records tags, calls
`apply_prompt_input_values`, and launches. Cancel leaves the bar mounted.
`sase run` does not collect raw placeholders.

The panel (`src/sase/ace/tui/modals/input_collection_modal.py`) is a
`ModalScreen["PromptInputValues | None"]`. Current bindings:

| Key | Action |
| --- | --- |
| `Enter` | Next field; on the last valid field, confirm (launch) |
| `Ctrl+L` | Keep the focused tag literal, or mark every empty tag literal |
| `Esc` | Cancel; launch mixin toasts "Input collection cancelled" |
| Confirm button | `Launch N agents`; disabled until `_all_valid()` |

Footer today: `<enter> next field · ^l keep literal · <esc> cancel`. There is
no apply / write-back path. Dismiss payload is `PromptInputValues` or
`None`. The launch callback treats any `PromptInputValues` as "launch this."

The composer already has adjacent tools that are easy to confuse with this
feature:

- Placeholder **completion** (`<` + `Ctrl+T`) inserts tag spellings. It does
  not collect values.
- `gX` / `gL` / fresh `gx` **convert** live tags into required Jinja `text`
  inputs when `ace.prompt_inputs.macro_placeholder_args` is on. That mints a
  macro, which is the wrong permanence for a one-shot stash.
- Snippet **tabstops** (`$1`, `$2`) are a different lifecycle, owned by the
  snippet engine.
- Prompt search (`/` `?` `n` `N`) can jump to a tag the user remembers.
- `gf` formats a pane with an undoable whole-buffer replace
  (`_replace_via_keyboard` plus cursor mapping). That is the write-back
  pattern apply should copy.

Stash already preserves pane order, frontmatter, cursor, and pin. Restore
puts the user back in INSERT on the saved pane. After apply, the existing
stash chords are the restash path. No stash-format change is required.

## Keymap recommendation

### Inside the Prompt Inputs panel: `Ctrl+S`

This is the chord the request asked for, on the surface the request
described.

SASE form modals already use `Ctrl+S` as "commit this form": bead create /
edit / note, macro item, input item, issue edit, artifact link, memory
strand add, memory publish, models panel write, frontmatter row save. The
Prompt Inputs panel is a form. Launch is the **primary** confirm (button +
`Enter` on the last field). Apply is the **secondary** confirm: write the
form into the draft.

`Ctrl+S` is unused in `InputCollectionModal.BINDINGS`. The composer is
underneath and does not receive the key while the modal is focused, so
stash is not stolen.

INSERT-safe is mandatory: placeholder rows are `SingleLineVimTextArea`.
Letter keys type. `a`, `w`, `s` are unusable as apply keys while a field is
focused. Control chords that already mean something in those editors:

- `Ctrl+A` / `Ctrl+E` — line motion (composer; the single-line editors may
  inherit some of this)
- `Ctrl+L` — keep literal (taken)
- `Ctrl+C` / `Esc` — cancel
- `Enter` — next / launch

`Ctrl+S` is the open, INSERT-safe, form-conventional chord.

**Rejected panel chords.** `Ctrl+W` collides with "close pane" intuition in
terminals. `Ctrl+Enter` is too close to "submit." `Ctrl+Shift+S` is Save As
in desktop apps and is harder to type. `Ctrl+G s` is already whole-stack
stash in the composer and is a heavy chord for a focused form.

Footer becomes:
`<enter> next field · ^s apply to draft · ^l keep literal · <esc> cancel`.

In apply mode the confirm button reads **Apply to draft**, and `Enter` on
the last field applies. In launch mode the button stays **Launch N agents**,
`Enter` on the last field still launches, and `Ctrl+S` applies.

### In the composer: `gi` / `Ctrl+G i`

This is the requirement adjustment. The fill panel has to be reachable
without a launch intent.

The prompt-local `g` / `Ctrl+G` table in
`_prompt_input_bar_g_prefix_dispatch.py` is the established place for
prompt-only actions (`gf` format, `gs` stash all, `gL` local macro, `gX`
save as, `g=` frontmatter, `g<enter>` launch this pane). `i` is free in that
table. Unknown `g` continuations fall through to vim (`gg`, `ge`/`gE`,
`gu`/`gU`/`g~`, `g*`/`g#`). Bare `gi` is currently a no-op: vim `gi` (resume
insert at last insert position) is unimplemented.

SASE already claims several vim `g` chords for prompt-local work (`gf` is
format here, not "goto file"; `gs` is stash all, not sleep). `gi` for
"inputs" matches `ace.prompt_inputs`, the panel name **Prompt Inputs**, and
the help row "Collect raw `<...>` on submit." INSERT users type `Ctrl+G i`.
NORMAL users type `gi` or `Ctrl+G i`. Hint label: `fill placeholders…`.

**Why not `g<`.** Cute (the tags are `<>`), but `<` is the dedent operator
and a noisy hint glyph. **Why not `gI`.** Vim `gI` is also unimplemented;
`i` reads as "inputs" more clearly than `I`. **Why not composer `Ctrl+S`.**
Stash. **Why not `Ctrl+I`.** The inline history-load path already uses
`Ctrl+I` (`load_prompt_into_pane` docstring).

Make `gi` a real `g` continuation (not `ctrl_g_only`) so NORMAL `gi` works
without holding Ctrl. Document that this claims vim `gi` on prompt panes.

```mermaid
---
title: "How does a placeholder value get into the draft without launching?"
accTitle: "Fill placeholders without launch"
accDescr: "Open Prompt Inputs from the composer or from launch collection. Ctrl+S writes filled raw tags into the mounted draft. Launch remains a separate confirm."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Panel already open?**`"}}
  OPEN["`**gi / Ctrl+G i**<br/>Apply-mode panel`"]
  PANEL["`**Prompt Inputs**<br/>One row per unique tag`"]
  Q2{{"`**Launch now?**`"}}
  APPLY["`**Ctrl+S**<br/>Apply to draft`"]
  LAUNCH["`**Enter / Launch**<br/>Start agents`"]
  DRAFT["`**Composer**<br/>Filled draft stays mounted`"]
  STASH["`**Ctrl+S / gs**<br/>Stash the draft`"]
  Q1 -->|No| OPEN
  Q1 -->|Yes| PANEL
  OPEN --> PANEL
  PANEL --> Q2
  Q2 -->|No| APPLY
  Q2 -->|Yes| LAUNCH
  APPLY --> DRAFT
  DRAFT --> STASH
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2 decision
  class OPEN,PANEL,APPLY,DRAFT focus
  class LAUNCH,STASH outcome
```

**Figure 1.** Open the existing Prompt Inputs panel from the composer or from
launch-time collection. `Ctrl+S` writes filled raw tags into the mounted
draft. Launch remains a separate confirm. Ordinary composer `Ctrl+S` then
stashes.

## Implementation design

Presentation-only TUI work in this repo. Substitution stays on the existing
Rust binding (`decisions:rust-core-required`). Do not add a Python
reimplementation. Do not open sase-core for this feature: unmapped tags
already survive, literal zones already survive, values are already not
rescanned.

### Result type

Change `InputCollectionModal` from `ModalScreen["PromptInputValues | None"]`
to a small tagged result:

```python
@dataclass(frozen=True)
class PromptInputCollectionResult:
    values: PromptInputValues
    intent: Literal["launch", "apply"]
```

`None` remains cancel. The launch mixin today treats every
`PromptInputValues` as launch; a third outcome has to be explicit. Keep
`PromptInputValues` as the value payload so `apply_prompt_input_values`
callers stay typed.

Constructor flag `intent: Literal["launch", "apply"] = "launch"`:

- **launch** (submit path): confirm button `Launch N agents`; `_try_confirm`
  dismisses `intent="launch"`; `Ctrl+S` dismisses `intent="apply"` and
  allows partial raw values.
- **apply** (`gi` path): hide the declared-input section; confirm button
  `Apply to draft`; `_try_confirm` and `Ctrl+S` both dismiss
  `intent="apply"`; `_all_valid` for the button means "at least one
  non-empty raw value," not "every row filled."

### Launch mixin

`_collect_prompt_inputs_then_launch` callback:

- `None` — existing cancel.
- `intent == "launch"` — existing `record_prompt_placeholders` +
  `apply_prompt_input_values` + `_launch_resolved_prompt`.
- `intent == "apply"` — record tags from the pre-substitution body, apply
  raw values onto the mounted stack, toast, refocus the origin pane.
  Launch nothing. Do not unmount. Do not clear `_prompt_context`.

Refuse apply when `prompt_session_is_live` is false or the stacked texts no
longer match the snapshot used to build the plan (same stale-guard idea as
`PromptSubmitChoiceModal`). Toast that the draft changed and leave it
untouched.

### Write-back

Do **not** `join()` + `apply_prompt_input_values` + `from_text()`.
`PromptStackState.join()` drops empty panes. `from_text()` re-splits,
reassigns pane ids, and forgets cursor, auxiliary panes, and binding dirt.
`apply_prompt_input_values` also renders declared inputs.

Per agent pane:

1. `_sync_state_from_widgets()`.
2. `filled = {k: v for k, v in values.placeholders.items() if v}`.
3. `new = substitute_raw_placeholders(item.text, filled)`.
4. If `new != item.text`, replace that pane's buffer with the `gf` pattern:
   `_replace_via_keyboard` from `(0, 0)` to document end so `u` undoes the
   substitution. Map the cursor through a `SequenceMatcher` the way
   `_apply_formatted_prompt` does, or land on the first remaining live tag
   in stack order (prefer the latter: it sets up the next fill).
5. Leave snippet / mini-macro auxiliary panes untouched.
6. Leave YAML frontmatter untouched.

One undo checkpoint per changed pane is acceptable. A stack-wide atomic undo
would need a new editor primitive; skip it for v1.

Substitution is a Rust call on prompt-sized text. Run it on the UI thread.
Do not `asyncio.to_thread` a keystroke path (`tui_perf.md` rule 11:
keystroke paths are read-only and prompt-free; this path is an explicit
command, still cheap enough to stay synchronous). Do not rebuild the agent
list. Do not unmount the bar.

### Composer opener

Add a `_PROMPT_G_PREFIX_BINDINGS` row:

- key `i`
- action `request_apply_placeholders`
- availability: prompt mode, active pane is not auxiliary, and
  `raw_placeholder_fields` on the joined agent bodies (or per-pane scan
  union) is non-empty
- label `fill placeholders…`

`request_apply_placeholders` syncs widgets, builds `build_prompt_input_plan`
from `stack.join()`, and if `plan.placeholders` is empty toasts `No live
<placeholder> tags` (mention backticks / fences if useful). Otherwise push
`InputCollectionModal(plan, agent_count=..., intent="apply")` with a
callback that only handles apply / cancel. Pass `agent_count` for
consistency but do not show a launch label.

Reuse `build_prompt_input_plan` so `collect_raw_placeholders: false` still
yields empty `placeholders` on that helper. For `gi`, scan with
`raw_placeholder_fields` on the body **directly** so apply mode does not
honor the submit-only flag. Keep that split documented.

### Stale generation and keep_bar

Single-pane submit from a multi-pane stack sets `keep_bar=True`. Apply from
that launch-mode panel must write back into the still-mounted stack, not
into a joined snapshot that drops the unsubmitted panes. Per-pane
substitution on the live `_stack` handles this. The launch path's
`prompt` string is the submitted shape (one pane, or the whole stack). Apply
from launch-mode should substitute against **currently mounted agent
panes**, using the collected label→value map, rather than replacing the
entire bar with the submitted `prompt` rendered. Otherwise a current-pane
submit plus apply would clobber sibling panes.

That is a subtle bug waiting to happen. Spec it: apply always mutates the
mounted agent panes in place, keyed by placeholder label globally (the same
label in pane 2 is filled too, matching launch's "replace every matching
occurrence across all segments").

### Help, docs, snapshots

- `PROMPT_INPUT_SECTION` in `help_modal/binding_common.py`: add
  `gi / Ctrl+G i` fill placeholders, and `Ctrl+S in panel` apply to draft.
- `docs/reference/tui/prompt-input.md` **Raw Placeholder Inputs** and the
  INSERT-mode key table.
- `docs/reference/macros/templating.md` **Raw Prompt Placeholders** (one
  sentence: TUI apply-to-draft exists and does not launch).
- `docs/reference/tui/prompt-stacks.md` only if the INSERT table is
  duplicated there; prefer the prompt-input page as the home.
- Visual goldens in `tests/ace/tui/visual/test_ace_png_snapshots_prompt_inputs.py`
  will change when the footer and button label change. Budget a snapshot
  update. Add one apply-mode snapshot.

`docs_writing.md`: this is a new user-visible capability on an existing
reference page. Update the Raw Placeholder Inputs section. Do not start a
new guide. A "guide candidate" follow-up is unnecessary; the restash
workflow is one paragraph on that reference section.

## Alternatives considered

| Approach | Verdict |
| --- | --- |
| Composer `Ctrl+S` applies | Conflicts with stash, which is the follow-up. |
| Apply exists only on the launch-time panel | Leaves the "I am not launching" user on a launch path with an `Enter`-to-launch footgun. Keep it as a safety net, not the only door. |
| In-composer tabstops over live `<tags>` | Nice for a single occurrence under the cursor. Repeated tags need the unique-tag-once panel. Complementary follow-up: `]<` / `[<` jump to next / previous live tag. |
| Fill from the Stash overlay without restoring | Bigger feature (stash schema, overlay editor). Restore + `gi` is enough. |
| Auto-stash after apply | Hides the substitution. Two `Ctrl+S`s in a row (panel, then composer) is the mnemonic. |
| Convert to a macro (`gL` / `gX`) and fill inputs later | Permanent helper with Jinja names. Wrong for a one-shot filename. |
| `%wait:planner` plus `{{ agents["planner"].plan_file }}` | Best **when** the producing agent is named and the follow-up will launch. Useless when the user is parking a draft until they *notice* a filename in the TUI. Mention in docs as the structured alternative, do not substitute this feature for it. |
| `sase run` grows raw-placeholder flags | CLI already errors on missing declared inputs and leaves raw tags literal. Out of scope. Editor users type over tags. The keymap is TUI presentation; the substitution engine is already shared. |
| Apply declared `input:` values into the draft | Strips `input:` and renders Jinja. Fine for launch, bad for a restashable template. Revisit only if someone asks to "preview the launched prompt" as a distinct action. |
| New `ace.keymaps.prompt_inputs` scope | Matches `ace.keymaps.gate`. Extra config surface for one chord. v1 hardcoded, like `Ctrl+L`. |
| Feature flag | Additive, local, easy to leave unbound by not documenting. No flag bead. |

```mermaid
---
title: "What does apply-to-draft change, and what stays launch-only?"
accTitle: "Apply versus launch substitution"
accDescr: "Apply rewrites live raw tags in mounted agent panes. Launch still collects declared inputs, records history, and starts agents."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TB
  subgraph APPLY["Apply to draft"]
    direction TB
    A1["`**Filled raw tags**`"]
    A2["`**Mounted panes**`"]
    A3["`**Composer stays up**`"]
    A1 --> A2 --> A3
  end
  subgraph LAUNCH["Launch"]
    direction TB
    L1["`**Raw tags plus input:**`"]
    L2["`**History and stash rules**`"]
    L3["`**sase run**`"]
    L1 --> L2 --> L3
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class A1,A2,A3 focus
  class L1,L2,L3 outcome
  style APPLY fill:none,stroke:#3B78C2
  style LAUNCH fill:none,stroke:#2E7D4F
```

**Figure 2.** Apply rewrites live raw tags in the mounted agent panes and
leaves the composer up. Launch still collects declared `input:` values,
records history, and starts agents.

## Risks

- **`Enter` still launches in launch mode.** Users who open the panel via
  submit and then change their mind can muscle-memory `Enter` on the last
  field. Mitigation: `gi` as the restash door; footer lists `^s apply`;
  confirm button stays explicitly "Launch." Do not silently make `Enter`
  apply in launch mode.
- **Partial apply in a mixed panel.** A user fills a declared `input:` and
  hits `Ctrl+S`. Those typed input values are discarded. Toast:
  `Applied N placeholders. Frontmatter inputs apply on launch.` Hide the
  INPUTS section in apply mode so `gi` users never see this.
- **Cursor after a short tag becomes a long path.** Mapped offsets can land
  mid-path. Landing on the next remaining live tag is less surprising.
- **Undo is per pane.** A three-pane apply needs three `u`s. Document in the
  toast when more than one pane changed: `Applied 2 placeholders in 3 panes`.
- **Visual snapshots.** Footer and button copy are snapshotted. Expect
  golden updates.
- **Vim `gi`.** Claiming it on prompt panes blocks a later "resume last
  insert" command there. Acceptable; SASE's `g` table is already
  prompt-local.

## Test plan

Existing coverage to extend:

- `tests/ace/tui/modals/test_input_collection_modal.py` — confirm disabled
  until required filled; `Ctrl+L`; mixed placeholders and inputs.
- `tests/ace/tui/test_prompt_input_collection_launch.py` — cancel does not
  launch; raw placeholder confirm launches substituted text and records the
  pre-substitution body; multi-segment tags apply to both segments.

Add:

1. Modal `Ctrl+S` with one of two placeholders filled dismisses
   `intent="apply"` with only the filled key.
2. Modal confirm in `intent="apply"` does not require empty rows or
   `Ctrl+L`.
3. Launch mixin `intent="apply"` leaves `launch_tasks` empty, bar mounted,
   context preserved.
4. Apply from a current-pane submit (`keep_bar=True`) fills the matching
   tag in sibling panes and does not drop them.
5. `gi` with no live tags toasts and pushes no screen.
6. `gi` with a backticked-only `<div>` toasts (literal zone).
7. Apply does not call `render_prompt_with_inputs` (declared `{{ service }}`
   survives).
8. Pre-substitution body is recorded; prompt history is not.
9. `u` in a pane restores that pane's tags.
10. Visual: apply-mode title/button/footer; launch-mode footer includes `^s`.

## Recommended solution

Ship a TUI-only apply path on top of the existing Prompt Inputs panel and
the existing sase-core `substitute_raw_placeholders` binding.

**Keys.** Panel `Ctrl+S` applies. Composer `gi` / `Ctrl+G i` opens the panel
in apply mode. Composer `Ctrl+S` remains stash. Launch confirm remains
launch.

**Semantics.** Partial, raw-tag-only, in-place, undoable, no history row, no
auto-stash, no agent launch. Repeated tags with the same inner text fill
together across every agent pane, matching launch. Literal zones stay
literal. Frontmatter `input:` stays launch-only.

**Code.** Tagged modal result; launch mixin branches on `intent`; per-pane
`_replace_via_keyboard`; new `g` continuation; help + `prompt-input.md`.
No sase-core PR. No `default_config.yml` keymap scope in v1. No feature
flag.

**Follow-ups, not v1.** Jump-to-next-live-tag (`]<` / `[<`). Apply-and-stash
as a third chord. Stash-overlay fill. A "preview launched prompt" action
that *does* run `apply_prompt_input_values` including declared inputs.
Editor / CLI collection.

This matches the restash-while-agents-run workflow, keeps stash and launch
chords intact, and reuses a panel operators already see on submit.
