# Copyable text in SASE gates

Lead report for `sase-259` · 2026-12-26 · merges the `cdx`, `cld`, `grk` and `gem` reports with new checks

## Verdict

**Build it, but not as an exact copy of the question form.** On a question, pressing `1` copies snippet 1. On a custom gate, pressing `1` submits the first decision and runs its command. Gates should open the existing copy panel with `y`, and you pick the snippet there.

The first slice fixes your screenshot by itself. The detector that question gates already use finds all five commands in that exact gate, and the one you circled is number 3. You would press `y` `3`, with no change to how the agent wrote the gate.

**One safety rule matters more than the rest: `y` must be a Textual _priority_ binding.** With an ordinary binding, a fast `y` `Enter` submitted the gate in all five test runs. None of the four reports caught this, and one recommended the unsafe version.

## Is it a good idea?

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
3. **Finding text automatically comes first; declared snippets come second.** Agents often forget to declare: only 8 of the 27 question gates since 28 November did. Detection also covers gates that already exist.
4. **No Copy shelf at first.** Show one clickable line under Context instead, such as `Copy · 5 found · y`. At 120×40, a five-card shelf pushed nine more rows off screen, toward the decision buttons, and mostly repeated text already in Context.
5. **Added: show full `sudo` commands.** 43% are cut at 92 characters, so the panel also helps you review what you are approving.
6. **Added: fix a detector bug.** See [phase 2](#phase-2-fix-the-detector).
7. **Left out:** the mobile app and remote-machine review. Neither carries copy data today, even for questions.

## Where the reports disagreed

| Question | Decision | Why |
| --- | --- | --- |
| `y` or `Ctrl+Y`? | `y` | Questions, plans, gate debug and action output already use `y` for copying. |
| Priority binding? | Yes | Only version that was safe in the key test below. |
| Change `y` on plan gates? | No | `gem` wanted `y` to open the panel and `yy` to copy the path. No stored plan has copyable notes, so this adds a keypress for nothing. |
| Reserve `y` so gate actions cannot use it? | No | Listing `y` in the modal's own bindings already moves such an action to a free key. Adding it to `RESERVED_GATE_ACTION_KEYS` would stop older gates that use it from opening. No stored gate does. |
| Also search the preview document? | No; offer it as one row | Triage previews hit the five-item limit in 1,276 of 1,425 gates, which would fill the panel with noise. Only two custom gates have a preview. |
| Can every kind declare snippets? | Only `custom` | `task_triage`, `flag_triage` and `bead_snooze` reject any extra presentation field. SASE's own code writes those gates, so detection is enough. |
| Does Telegram already have this? | For questions, yes | `grk` said copying exists only in the TUI. Telegram has copy buttons for snippets declared on questions. |

### The key test

I sent keys to the real `CustomGateModal`, using your screenshot gate's notes in a test app. Each case ran five times with the same result.

| `y` is… | Slow `y` `1` | Fast `y` `1` | Slow `y` `Enter` | Fast `y` `Enter` |
| --- | --- | --- | --- | --- |
| not bound (today) | **submits Ready** | **submits Ready** | **submits Ready** | **submits Ready** |
| an ordinary binding | copies | panel opens, nothing copied | copies | **submits Ready** |
| a priority binding | copies | copies | copies | copies |

`Enter` is itself a priority key on gates, so it overtakes an ordinary `y`. Fast pairs are realistic over SSH and tmux, where two keys can arrive together.

## Recommended solution

### Phase 1: the `y` panel

This is the useful core, all in `sase`. It needs no new gate field and no `sase-core` change.

**Six kinds share `CustomGateModal`:** `custom`, `task_triage`, `bead_snooze`, `flag_triage`, `bead_stale_cleanup` and `plugins_required`. One change covers them all.

| Key in the panel | Copies |
| --- | --- |
| `1`–`9`, `0`, then letters | declared snippets (phase 3), then up to five found in the notes |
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

### Phase 2: fix the detector

In `sase-core`, `scan_artifact_refs` can start a match in the middle of a longer word. In triage notes, **636 of 898 detected references (71%) are fragments**, and in 379 gates a fragment is the only thing found. For example, `git@github.com:bobs-org/sase-bob.git` offers `com:bobs-org/sase-bob.git`, and `test_directive_edit.py:302` offers `py:302`.

Reject a reference when the character before it is `.`, `:`, `/` or `~`. Keep the `@plan:…` form. Some noise will remain, such as `clippy:` and `native:` matches. This also improves the question panel. It needs the `sase-core-revision.txt` pin moved, but phase 1 does not have to wait for it.

### Phase 3: let agents declare snippets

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

### Phase 4: Telegram

Add copy buttons for declared snippets under the decision buttons, inside `render_gate_keyboard` so they survive a redraw. Telegram allows 256 characters per button; print longer values as code blocks. Also show backtick text in notes as code, because the backticks currently appear literally. That second part helps existing gates too.

Phases 2 and 3 are independent of each other. Phase 4's buttons need phase 3. No feature flag is needed, because nothing existing changes meaning.

## Tests that matter most

- The circled command arrives byte for byte, without backticks or line breaks.
- Fast and slow `y` `1` and `y` `Enter` copy and never submit. A bare `1` still submits.
- Copying keeps the highlighted decision, any typed note and the scroll position.
- A gate whose action uses `y` still opens, and the action gets another key.
- `%` copy mode still works, and typing `y` in the `sudo` feedback box types a letter.
- Plan `y` and `Y`, and every question key, behave as before.
- Every kind in `registered_gate_kinds()` has a chosen copy behavior, so a new kind forces a decision.

**How you can check it:** open a custom gate with a command in backticks, press `y` and its number, and paste. The gate should still be waiting, with the same decision highlighted.

## Open questions, with defaults

1. **Digits or letters inside the panel?** After `y` `1`, you might press a bare `2` for the next snippet and submit decision 2. Letters would lower that risk but would not match the question panel. **Default: digits**, with keys shown as `y1`, `y2` wherever the gate itself mentions them.
2. **Add the Copy shelf later?** **Default: no**, unless the one-line cue proves easy to miss. A shelf would also need a version that does not scroll inside the gate's own scroll area.
3. **Raise the five-item limit?** Three custom gates exceed it. **Default: no**; declared snippets do not count toward it.

## Evidence and limits

- Checked against `sase` `6e73fa58e3`, `sase-core` `4f919d85` and `sase-telegram` `8e6b3ae`.
- The key, selection and layout tests ran the real modal classes in a headless test app. They did not use a live gate, a real clipboard, or tmux and SSH.
- "Fragment" means the character before the match is `.`, `:`, `/` or `~`. I tested that rule against stored gates; the Rust change is not written.
- Shared copy rules stay in `sase-core` under `decisions:rust-core-required`. Copying never answers a gate or waits on one, which fits `decisions:gates-never-block`.
- Source reports: `gate_copy_panel__cdx.md`, `gate_copy_panel__cld.md`, `gate_copy_panel__grk.md` and `gate_copy_panel__gem.md`, in this directory.
