# Copyable text in SASE gates

> **Research query:** What is the best way to add support for copiable text to all SASE gates, like question gates already have? Critique the plan in general (is it a good idea, and would you take a different approach?), clearly call out any justified changes to the requirements, and end with a recommended solution.

![Infographic: press y to open the copy panel and 3 to copy snippet 3 while the gate stays open; a bare 1 submits the first decision. It compares ordinary and priority bindings for y and lists what to build first.](gate_copy_panel_infographic.png)

## Bottom line

**Build it, but not as an exact copy of the question form.** On a question, pressing `1` copies snippet 1. On a custom gate, pressing `1` submits the first decision and runs its command. Gates should open the existing copy panel with `y`, and you pick the snippet there.

The [first slice](#phase-1-adds-the-copy-panel) fixes your screenshot by itself. The detector that question gates already use finds all five commands in that exact gate, and the one you circled is number 3. You would press `y` `3`, with no change to how the agent wrote the gate.

**One safety rule matters more than the rest: `y` must be a Textual _priority_ binding.** With an ordinary binding, a fast `y` `Enter` submitted the gate in all five runs of [the key test](#the-key-test). None of the four reports caught this, and one recommended the unsafe version.

## Is this a good idea

Yes. I ran the shipped detector over the context notes of every gate still stored on athena, going back to July:

| Gate kind | Gates | With something to copy | Copy support today |
| --- | ---: | ---: | --- |
| `custom` | 160 | 62 (39%); 31 have two or more | none |
| `task_triage` | 1,425 | 413 (29%) | none |
| `bead_snooze` | 32 | 12 | none |
| `bead_stale_cleanup` | 87 | 0 | none |
| `sudo` | 98 | 4 in the notes, but 292 of 676 commands are cut off on screen | none |
| `launch` | 64 | 0 in the notes; the prompt itself is worth copying | none |
| `plan`, `epic_plan` | 4,215 | 0 | `y` copies the path, `Y` the contents |

No `hitl`, `flag_triage` or `plugins_required` gates are stored, so there are no numbers for them. The counts show that copyable text is there, not that you wanted it.

**Selecting with the mouse does not cover this.** Selecting the notes inside the modal does give the wrapped command back as one line. But the gate modal replaces its key bindings and loses `Ctrl+C`, so in my test nothing reached the clipboard.

**Copying is still second best.** If SASE can run a command, the agent should offer it as a gate action. Copying is for steps only you can do, like the Keychain check in your screenshot. The `/sase_gate` skill should say so.

## Changes to your requirements

1. **Bare digits do not copy on gates.** They keep submitting decisions. Copy keys work only inside the `y` panel.
2. **"All gates" means a copy key on every gate, not the same panel everywhere.** Plan gates already have one and stay as they are. Launch and HITL gates show one document, so `y` copies it directly.
3. **Finding text automatically comes first; [declared snippets](#phase-3-lets-agents-declare-snippets) come second.** Agents often forget to declare: only 8 of the 27 question gates since 28 November did. Detection also covers gates that already exist.
4. **No Copy shelf at first.** Show one clickable line under Context instead, such as `Copy · 5 found · y`. At 120×40, a five-card shelf pushed nine more rows off screen, toward the decision buttons, and mostly repeated text already in Context. Adding it later is one of the [open questions](#open-questions-and-defaults).
5. **Added: show full `sudo` commands.** 43% are cut at 92 characters, so the panel also helps you review what you are approving.
6. **Added: fix a detector bug.** See [phase 2](#phase-2-fixes-the-detector).
7. **Left out:** the mobile app and remote-machine review. Neither carries copy data today, even for questions.

## Where the source reports disagreed

| Question | Decision | Why |
| --- | --- | --- |
| `y` or `Ctrl+Y`? | `y` | Questions, plans, gate debug and action output already use `y` for copying. |
| Priority binding? | Yes | Only version that was safe in the [key test below](#the-key-test). |
| Change `y` on plan gates? | No | `gem` wanted `y` to open the panel and `yy` to copy the path. No stored plan has copyable notes, so this adds a keypress for nothing. |
| Reserve `y` so gate actions cannot use it? | No | Listing `y` in the modal's own bindings already moves such an action to a free key. Adding it to `RESERVED_GATE_ACTION_KEYS` would stop older gates that use it from opening. No stored gate does. |
| Also search the preview document? | No; offer it as one row | Triage previews hit the five-item limit in 1,276 of 1,425 gates, which would fill the panel with noise. Only two custom gates have a preview. |
| Can every kind declare snippets? | Only `custom` | `task_triage`, `flag_triage` and `bead_snooze` reject any extra presentation field. SASE's own code writes those gates, so detection is enough. |
| Does Telegram already have this? | For questions, yes | `grk` said copying exists only in the TUI. Telegram has copy buttons for snippets declared on questions. |

## The key test

I sent keys to the real `CustomGateModal`, using your screenshot gate's notes in a test app. Each case ran five times with the same result.

| `y` is… | Slow `y` `1` | Fast `y` `1` | Slow `y` `Enter` | Fast `y` `Enter` |
| --- | --- | --- | --- | --- |
| not bound (today) | **submits Ready** | **submits Ready** | **submits Ready** | **submits Ready** |
| an ordinary binding | copies | panel opens, nothing copied | copies | **submits Ready** |
| a priority binding | copies | copies | copies | copies |

`Enter` is itself a priority key on gates, so it overtakes an ordinary `y`. Fast pairs are realistic over SSH and tmux, where two keys can arrive together.

## Recommended solution

The work splits into four phases. Phases 2 and 3 are independent of each other. Phase 4's buttons need phase 3. No feature flag is needed, because nothing existing changes meaning.

### Phase 1 adds the copy panel

The `y` panel is the useful core, all in `sase`. It needs no new gate field and no `sase-core` change.

**Six kinds share `CustomGateModal`:** `custom`, `task_triage`, `bead_snooze`, `flag_triage`, `bead_stale_cleanup` and `plugins_required`. One change covers them all.

| Key in the panel | Copies |
| --- | --- |
| `1`–`9`, `0`, then letters | declared snippets ([phase 3](#phase-3-lets-agents-declare-snippets)), then up to five found in the notes |
| `a` | all declared snippets, when there are two or more |
| `t` | the context notes |
| `p` | the preview document, when there is one |

- Reuse `CopyAsModal`, the question row builder and the current clipboard delivery. Move progress marks and delivery out of `UserQuestionCopyingMixin` into a shared mixin instead of copying them.
- Add the clickable line under Context and `y copy` in the footer. Style backtick text in the notes the way the question form does.
- As on questions, never preselect a detected command. Start on the first uncopied declared snippet, or on `t`.

**Other gates:**

- **`sudo`:** `y` opens the panel with one row per command, complete and shell-quoted. Say that a row is the command only; it does not carry the directory, environment or user.
- **`launch`:** `y` copies the launch preview.
- **`hitl`:** `y` copies the step output shown.
- **`plan`, `epic_plan`, `question`:** unchanged.

**Traps:**

- Make `y` a priority binding, but turn it off through `check_action` while `%` copy mode is active. On the `sudo` form, also turn it off while the feedback box has focus. Typing there still worked in my test, but the guard makes that explicit.
- Run detection in the worker that loads the gate, so the panel opens at once.
- Take `p` out of the snippet keys on gates; questions use it as one.
- Disable `p` when the preview was cut at 128 KiB or could not be read, and the same for `launch`. Never copy a cut or failed document as if it were complete.
- After an edit action, `p` must copy the new text. `render_reviewed_content` currently updates only the widget.

[The preview-shortcuts diagram](#figure-preview-shortcuts) shows the check that the proposed launch and panel shortcuts would share, a complete and readable preview, and where they split after it.

<div id="figure-preview-shortcuts">

```mermaid
---
title: "Which gate previews could you copy?"
accTitle: "Proposed checks for copying a gate preview"
accDescr: "Both shortcuts require a readable, complete preview. Launch uses y directly. The custom gate panel uses p and must copy the new text after edits."
config:
  flowchart:
    rankSpacing: 32
    nodeSpacing: 20
    wrappingWidth: 260
---
flowchart TD
  COMPLETE{{"`**Preview complete and readable?**`"}}
  STOP["`**Shortcut disabled**<br/>Prevent incomplete copies`"]
  KIND{{"`**Which gate?**`"}}
  DIRECT["`**Launch shortcut y**<br/>Copy the preview directly`"]
  PANEL["`**Panel shortcut p**<br/>Use new text after edits`"]
  COMPLETE -.->|"No · cut at 128 KiB<br/>or read failed"| STOP
  COMPLETE -.->|"Yes"| KIND
  KIND -.->|"Launch"| DIRECT
  KIND -.->|"Custom"| PANEL
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class COMPLETE,KIND decision
  class DIRECT,PANEL outcome
  class STOP risk
  class COMPLETE,KIND,DIRECT,PANEL,STOP proposed
```

_The proposed shortcuts require a complete, readable preview, and `p` must copy the latest edit._

</div>

### Phase 2 fixes the detector

In `sase-core`, `scan_artifact_refs` can start a match in the middle of a longer word. In triage notes, **636 of 898 detected references (71%) are fragments**, and in 379 gates a fragment is the only thing found. For example, `git@github.com:bobs-org/sase-bob.git` offers `com:bobs-org/sase-bob.git`, and `test_directive_edit.py:302` offers `py:302`.

Reject a reference when the character before it is `.`, `:`, `/` or `~`. Keep the `@plan:…` form. Some noise will remain, such as `clippy:` and `native:` matches. This also improves the question panel. It needs the `sase-core-revision.txt` pin moved, but phase 1 does not have to wait for it.

### Phase 3 lets agents declare snippets

Add an optional `presentation.copy` to custom gates, with the same rules as questions: at most 20 unique items, 4 KiB each, labels up to 48 characters.

```json
"presentation": {
  "notes": ["1. In a terminal on the Mac, run `claude auth status`."],
  "copy": [{ "label": "Check sign-in", "text": "claude auth status" }]
}
```

- Reuse the existing Rust functions through a thin Python wrapper. Do not rename them; `sase-telegram` imports the question facade by name.
- Clean up the list in `GateSpec.from_mapping`, check it again in `validate_gate_spec`, and report errors as `presentation.copy[1].text`. Reject the field on other kinds, and point question authors to their own `copy` field.
- Include these values in the password warning and in `sase gate show`. Keep them out of the notification store and the next agent's prompt.
- Update the `/sase_gate` skill last: declare exact values in paste order, prefer an action when SASE can run the command, and never include secrets.

[The snippet-destinations diagram](#figure-declared-snippet-destinations) separates where a declared snippet would appear, during review and on Telegram, from the two places that must exclude it.

<div id="figure-declared-snippet-destinations">

```mermaid
---
title: "Where would a declared snippet appear?"
accTitle: "Proposed destinations for a custom gate snippet"
accDescr: "The copy panel, password warning and gate inspection include the snippet. The notification store and next agent prompt exclude it. Telegram uses a button up to 256 characters and a code block for longer text."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 10
    wrappingWidth: 220
---
flowchart TD
  SOURCE["`**Custom gate snippet**<br/>Proposed declaration`"]
  SHOW["`**Included**<br/>Copy panel,<br/>password warning<br/>and sase gate show`"]
  EXCLUDE["`**Excluded**<br/>Notification store and<br/>next agent’s prompt`"]
  SIZE{{"`**256 characters<br/>or fewer?**`"}}
  BUTTON["`**Copy button**<br/>Below decisions`"]
  CODE["`**Code block**<br/>For longer text`"]
  SOURCE -.->|"During review"| SHOW
  SOURCE -.->|"On Telegram"| SIZE
  SOURCE -.->|"Keep out of both"| EXCLUDE
  SIZE -.->|"Yes"| BUTTON
  SIZE -.->|"No"| CODE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class SOURCE,SHOW,BUTTON,CODE focus
  class SIZE decision
  class EXCLUDE risk
  class SOURCE,SHOW,SIZE,BUTTON,CODE,EXCLUDE proposed
```

_Telegram would use copy buttons for up to 256 characters and code blocks for longer snippets._

</div>

### Phase 4 covers Telegram

Add copy buttons for declared snippets under the decision buttons, inside `render_gate_keyboard` so they survive a redraw. Telegram allows 256 characters per button; print longer values as code blocks. Also show backtick text in notes as code, because the backticks currently appear literally. That second part helps existing gates too.

## Tests that matter most

- The circled command arrives byte for byte, without backticks or line breaks.
- Fast and slow `y` `1` and `y` `Enter` copy and never submit. A bare `1` still submits.
- Copying keeps the highlighted decision, any typed note and the scroll position.
- A gate whose action uses `y` still opens, and the action gets another key.
- `%` copy mode still works, and typing `y` in the `sudo` feedback box types a letter.
- Plan `y` and `Y`, and every question key, behave as before.
- Every kind in `registered_gate_kinds()` has a chosen copy behavior, so a new kind forces a decision.

**How you can check it:** open a custom gate with a command in backticks, press `y` and its number, and paste. The gate should still be waiting, with the same decision highlighted.

## Open questions and defaults

1. **Digits or letters inside the panel?** After `y` `1`, you might press a bare `2` for the next snippet and submit decision 2. Letters would lower that risk but would not match the question panel. **Default: digits**, with keys shown as `y1`, `y2` wherever the gate itself mentions them.
2. **Add the Copy shelf later?** **Default: no**, unless the one-line cue proves easy to miss. A shelf would also need a version that does not scroll inside the gate's own scroll area.
3. **Raise the five-item limit?** Three custom gates exceed it. **Default: no**; declared snippets do not count toward it.

[The copy-or-submit diagram](#figure-copy-or-submit) traces how the proposed panel would return you to the waiting gate after each copy, where the next bare digit submits a decision.

<div id="figure-copy-or-submit">

```mermaid
---
title: "When does pressing 2 submit a decision?"
accTitle: "Proposed copy shortcut on a custom gate"
accDescr: "A bare 2 submits decision 2. Priority y opens the proposed panel. Copying returns to the waiting gate, so use y again before the next snippet number."
config:
  flowchart:
    rankSpacing: 30
    wrappingWidth: 260
    nodeSpacing: 32
---
flowchart TD
  GATE["`**Custom gate**<br/>Awaiting a choice`"]
  PANEL["`**Copy panel**<br/>Choose a snippet`"]
  COPY["`**Snippet copied**<br/>Note and scroll<br/>position kept`"]
  SUBMIT["`**Submit decision 2**<br/>Run its command`"]
  GATE -->|"Press 2 alone"| SUBMIT
  GATE -.->|"Press y (proposed)"| PANEL
  PANEL -.->|"Press a snippet<br/>number"| COPY
  COPY -.->|"Same decision<br/>highlighted"| GATE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class GATE,PANEL focus
  class COPY outcome
  class SUBMIT risk
  class PANEL,COPY proposed
```

_Under the proposal, press `y` again before the next snippet number because a bare `2` submits decision 2._

</div>

## Evidence and limits

- The lead report for `sase-259` is dated 2026-12-26 and merges the `cdx`, `cld`, `grk` and `gem` reports with new checks.
- Checked against `sase` `6e73fa58e3`, `sase-core` `4f919d85` and `sase-telegram` `8e6b3ae`.
- The key, selection and layout tests ran the real modal classes in a headless test app. They did not use a live gate, a real clipboard, or tmux and SSH.
- "Fragment" means the character before the match is `.`, `:`, `/` or `~`. I tested that rule against stored gates; the Rust change is not written.
- Shared copy rules stay in `sase-core` under `decisions:rust-core-required`. Copying never answers a gate or waits on one, which fits `decisions:gates-never-block`.
- Source reports: `gate_copy_panel__cdx.md`, `gate_copy_panel__cld.md`, `gate_copy_panel__grk.md` and `gate_copy_panel__gem.md`, in this directory.
