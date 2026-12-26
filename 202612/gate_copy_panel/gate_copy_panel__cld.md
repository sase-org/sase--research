# Copyable text in every SASE gate

**Research for sase-259 · cld · 26 December 2026**

**Build it, with one change: digits must not copy from the gate itself.** On a question form, a bare `1` copies
snippet 1. On a custom gate, a bare `1` submits the first decision and runs its command. Gates should reuse the
question copy panel behind `y`, find copyable text on their own, and accept an optional `copy` list from the agent.

I ran the gate in your screenshot through the current code:

- The detector already shipped for questions finds all five commands in it. The one you circled is the third, so it
  would be `y` `3`, with no change to how the agent wrote the gate.
- Pressing `y` then `1` on that gate today submits **Ready**. `y` does nothing there and `1` decides. Anyone with the
  question-form habit can already trip on this.

## Is it a good idea?

Yes. I ran the shipped detector over the `notes` of every gate bundle retained on athena:

| Gate kind | Gates | Copyable text in notes | Copy support today |
| --- | ---: | ---: | --- |
| `custom` | 160 | 62 (39%); 31 have two or more | none |
| `task_triage` | 1,422 | 413 (29%) | none |
| `bead_snooze` | 31 | 12 | none |
| `bead_stale_cleanup` | 87 | 0 | none |
| `plan` and `epic_plan` | 4,214 | 0 | `y` copies the path, `Y` the contents |
| `sudo` | 98 | 4 | none; commands are cut at 92 characters |
| `launch` | 64 | 0 | none |

The custom and triage counts leave out wrong matches described under [Fix the detector first](#1-fix-the-detector-first).
The custom rate is close to the 35% that justified the question panel (`research:202611/question_copy_items/question_copy_items.md`).
No `flag_triage`, `plugins_required` or `hitl` bundles were retained, so I have no numbers for them.

**Copying is still second best.** If SASE can run the command, the agent should make it a gate action or an option
command. Copy is for steps only you can do, such as the Keychain check in the screenshot. The skill should say so.

## Changes to the requirements

1. **"Like question gates" excludes bare digits.** Gate digits `1`–`9` submit a branch at once unless it needs input.
   Show the keys as `y1`, `y2`. The shelf already has this mode (`shelf_pill_text(key, direct=False)`).
2. **"All gates" means every gate with something to copy.** Leave `y` and `Y` alone on plan gates. They copy the right
   things in one press, and none of the 4,214 had copyable notes.
3. **Detection is part of the feature, not an extra.** Only 8 of the 27 question gates created since 28 November
   declared `copy`. A declared-only version would miss most gates, including every existing one.
4. **Added: fix the detector before gates rely on it.**
5. **Added: Telegram.** Custom gates are answered there too, and it already has copy buttons for questions.

## Options considered

| Option | Verdict |
| --- | --- |
| Detection only | Fixes the screenshot. No labels, misses values outside code or URLs, stops at five. Three custom gates exceed five. |
| Declared `copy` only | Exact and labelled, but depends on agents remembering. |
| **Both, in the existing panel** | **Recommended.** Same behavior as questions, mostly existing code. |
| Bare digits copy, decisions move to other keys | Rejected. Breaks a documented key on every gate to save one keypress. |
| Inline markup in `notes` | Rejected for questions already. It would leak into Telegram, mobile and notification rows. |
| Mouse selection | Works as a stopgap. Selecting the notes in the real modal returned the wrapped command as one exact line. I did not test it through tmux and SSH from the Mac. |

## Recommended solution

### 1. Fix the detector first

In sase-core, `question_copy/detect.rs::scan_artifact_refs` can start a match in the middle of a longer token. In triage
notes, **634 of 896 detected refs (71%) are fragments**; in custom gates, 11 of 31. Real examples:

| Text | Offered for copying |
| --- | --- |
| `git@github.com:bobs-org/sase-bob.git` | `com:bobs-org/sase-bob.git` |
| `test_directive_edit.py:302` | `py:302` |
| `file:explicit:c841…` | the correct ref, plus a wrong `explicit:c841…` |

Reject a ref when the character before it is `.`, `:`, `/` or `~`. Keep the deliberate `@plan:…` form. This also cleans
up the question panel. It is the only core change needed: the normalizer, tolerant reader and limits take a bare `copy`
value and work for gates as they are. Do not rename them; sase-telegram imports the facade by name.

### 2. Accept `presentation.copy`

```json
"presentation": {
  "title": "Is the MacBook ready to run agents?",
  "icon": "💻",
  "notes": ["1. Run `claude auth status` …", "3. Start one small read-only agent …"],
  "copy": [
    { "label": "Check sign-in", "text": "claude auth status" },
    { "label": "Start test agent", "text": "sase run '%m:@xlarge What is using …'" }
  ]
}
```

- Use the question rules unchanged: at most 20 unique items, 4 KiB each, labels up to 48 characters, no control
  characters except newline and tab.
- Normalize in `GateSpec.from_mapping`, so string shorthand works and staged gates round-trip. Report errors as
  `presentation.copy[3].text: …`.
- Refuse it on `question` gates, which already have `copy` per question.
- `presentation` is the right home. Older versions ignore unknown keys there, so new gates still open on them.
  A top-level `copy` is rejected outright.

### 3. Open the panel with `y`

**Generic gates** (`custom`, `task_triage`, `bead_snooze`, `flag_triage`, `bead_stale_cleanup`, `plugins_required`) all
use `CustomGateModal`, so one change covers six kinds.

| Key in the panel | Copies |
| --- | --- |
| `1`–`9`, `0`, then letters | declared snippets, then values found in the notes |
| `a` | all declared snippets, when there are two or more |
| `t` | the context notes |
| `p` | the preview document, when there is one |
| `y` | the whole gate as Markdown |

- Declared items also appear on a clickable Copy shelf under Context. Detected items appear only in the panel, as for
  questions. The footer gains `y Copy…`.
- `y` `Enter` copies the next uncopied snippet, so a multi-step paste never needs a digit.
- The panel closes after each copy. Staying open would hide the instructions you are following.

**Other gates:**

- **`sudo`:** `y` opens the panel with each reviewed command in full, shell-quoted. Label it as the command only; it
  does not carry the working directory, environment or user.
- **`launch`:** `y` copies the launch preview directly, as `y` already does in the gate debug and action-output views.
- **`plan`, `epic_plan`:** unchanged.
- **`hitl`:** leave out until one shows a need.

### 4. Avoid these traps

- **Do not add `y` to `RESERVED_GATE_ACTION_KEYS`.** Stored gates are re-validated when opened. I tried it: a gate whose
  action declares `y` then fails to load. Add `y` to the modal's static bindings, which moves such an action to a free
  key. No retained gate uses `y`.
- **Open the panel synchronously.** Run detection in the worker that already loads the gate. If `y` waits on anything,
  a quick `1` lands on the gate and submits it.
- **Never copy a shortened preview as if it were complete.** The loader cuts previews at 128 KiB and appends a marker.
  Disable `p` in that case, and when the preview could not be read.
- **Take `p` out of the snippet key pool for gates.** The question pool currently assigns it.
- **Include copy values in the password warning.** `_password_warning_texts` scans notes, labels and previews only.

### 5. Telegram, then agent guidance

- **Telegram:** add copy buttons below the decision buttons, inside `render_gate_keyboard`, because it redraws after
  every toggle. Buttons hold 256 characters; print longer values as code blocks. Also render backtick text in notes as
  code. Today the backticks are escaped and shown literally.
- **`sase gate show`:** include the copy items, so authors can check them.
- **`/sase_gate` skill and docs, last:** declare exact values the user must paste, in paste order; prefer an action when
  SASE can run the command; never put secrets in `copy`.

### Delivery

| Phase | Repo | Size |
| --- | --- | --- |
| Detector fix | sase-core, plus the pin in sase | small |
| `presentation.copy`, shared copy mixin, generic, sudo and launch modals | sase | medium |
| Telegram buttons | sase-telegram | small |
| Skill and docs | sase | small |

Move progress tracking, delivery and check marks out of `UserQuestionCopyingMixin` into a shared mixin. Do not make a
second copy. Question screenshots should stay identical. No feature flag: the change is additive and agents learn about
it last.

The tests that matter most:

- `y` then `1` copies and never submits; `1` alone still submits.
- A quick `y1` never reaches the gate.
- Copying keeps the selection, note and scroll position.
- The screenshot's command arrives byte for byte.
- An old gate with a `y` action still opens.

## Remaining risk, and one choice for you

After copying with `y` `1`, someone may press a bare `2` expecting the next snippet, and submit branch 2. The `y2` labels
and `y` `Enter` reduce this but do not remove it. **I would keep digits**, because the panel then matches the question
panel. To remove the risk, use letters only in gate panels, so a forgotten `y` cannot decide anything. The cost is a
different set of keys from questions.

## Evidence and limits

- Read at sase `6e73fa58e3` and sase-core `4f919d85`, plus sase-telegram, plan `202611/question_copy_panel.md` and epic
  sase-1vd.
- Main sources: `ace/tui/modals/{custom_gate_modal,sudo_request_modal,launch_approval_modal,plan_approval_gate_data,gate_action_runner}.py`,
  `ace/tui/modals/question_copy_{items,shelf}.py`, `notification_gates/{action_keys,model_operations,model_request,validation}.py`.
- Counts come from one machine and show that copyable text is present, not that you wanted to copy it.
- The "fragment" test checks the preceding character. Some remaining refs may still be noise, such as `swift:6.0`.
- The `y` then `1` result came from the real `CustomGateModal` in a test app with the screenshot gate's notes.
- Decisions that apply: `decisions:rust-core-required` (shared rules stay in core) and `decisions:gates-never-block`
  (copying must never answer).
