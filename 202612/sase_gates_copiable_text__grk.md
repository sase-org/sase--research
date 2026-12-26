# Copiable text for every SASE gate

Research for bead `sase-259` (Bob task `sase.md#^sase-gates-copiable`). Independent grk report. The question is how to let every SASE gate hand the reviewer an exact string to paste, the way question gates already do, and whether that request should be narrowed before anyone builds it.

## Recommendation

Build it. Reuse the question-copy contract that already lives in sase-core. Put one shared copy shelf on the TUI review modals. The custom-gate modal is the first and largest slice: it is the surface in the screenshot, and five other gate kinds already open that same modal.

Leave question gates on their current shelf. Leave plan and epic `y` / `Y` on path and document. Add the shelf beside those keys. Scan the short context the reviewer is reading. Keep declared `copy` items for values the scanner skips.

```mermaid
---
title: "Which gate surface should gain copiable text?"
accTitle: "Gate copy surface routing"
accDescr: "Three questions route each gate kind to an existing shelf, a plan modal that keeps its keys, a dedicated modal, or the shared custom-gate modal."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 200
---
flowchart TD
  Q1{{"`**Is it a question?**`"}}
  Q1 -->|Yes| HAVE["`**Question modal**<br/>Shelf already exists`"]
  Q1 -->|No| Q2{{"`**Plan or epic?**`"}}
  Q2 -->|Yes| PLAN["`**Plan modal**<br/>Keep path and document keys`"]
  Q2 -->|No| Q3{{"`**Sudo, launch, or HITL?**`"}}
  Q3 -->|Yes| OWN["`**Dedicated modal**<br/>Add the shared shelf`"]
  Q3 ==>|No| SHARED["`**Custom gate modal**<br/>Six kinds, one shelf`"]
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2,Q3 decision
  class SHARED focus
  class HAVE,PLAN,OWN outcome
```

Six generic-form kinds already share the custom-gate modal, so one shelf covers the screenshot plus task triage, snooze, flag triage, stale cleanup, and required plugins. Question gates keep the shelf they have. Plan gates keep path and document keys. Sudo, launch, and HITL get the same shelf on their own modals.

Rendered with Mermaid CLI 12.0.0. Measured SVG 725.078×760 px, fit 90.0%. The PNG was checked: the thick arrow is the custom-gate path, labels are readable, and the four outcomes match the registry routing below.

## What the screenshot is asking for

The Bob task is one sentence plus `image-1.png`. The shot is the TUI on athena, reviewing custom gate `custom-58372110-2502-4b96-b122-70762caffd7d` ("Is the MacBook ready to run agents for @mac tasks?"). A red box is drawn around this line of the Context section:

```text
`sase run '%m:@xlarge What is using the most memory on this Mac? Only read: use ps and vm_stat, change nothing, and answer in five lines.'`
```

That bundle is still on disk. `request.json` has no `copy` field. The command lives in `presentation.notes[3]` as inline code. The surrounding notes also backtick `claude auth status`, `claude auth login`, `sase tui`, and `sase agent list -a`. The prose tells the reviewer to run the long command in a terminal on the Mac. The TUI showing the gate is on athena. The gate's own action (`s`, "Show the Mac's memory and agents", operation `check_mac`) is a different command. Copy is the handoff to the other machine.

`CustomGateModal._notes` appends each note as raw text (`src/sase/ace/tui/modals/custom_gate_modal.py`). The backticks are visible. Nothing in that modal copies them. `%` copy mode is forwarded by `CopyModeForwardingMixin` and copies tab content, which is a different string.

## What question gates already do

The behavior to copy is the question copy contract, documented in `docs/reference/automation/notification-gates.md` ("Copy items in user questions") and `docs/reference/tui/notifications-modal.md` ("User-question copy panel").

Each question may carry a `copy` array. An entry is a string or `{text, label}`. Creation accepts at most 20 unique values, each at most 4 KiB, labels at most 48 characters, newline and tab only, bidi controls rejected, trailing newlines removed. The Rust implementation is `sase_core::question_copy` (`normalize_question_copy`, `display_question_copy`, `detect_question_copy_candidates`). Python calls it through `src/sase/core/question_copy_facade.py`. Question validation in `src/sase/notification_gates/kind_validation/question.py` requires the stored array to already be canonical.

Display adds a second source. `detect_question_copy_candidates` walks the question prose and returns at most five values, in source order, skipping anything already declared:

- fenced code blocks, content only
- inline code that is worth copying: at least 12 characters, or any whitespace, `/`, `://`, `=`, `--`, or an alphanumeric dot
- scheme URLs outside code
- syntactically valid artifact references outside code

Bare paths in prose are left alone. Unsafe control characters are dropped. The TUI shows declared snippets on a Copy shelf (click or digit) and opens the rest with `y`. Copying does not change answers or submit the question. Digits `1`–`9` and `0` on the question form copy snippets. The panel reserves `a j k o q t y`.

That detector is in the pinned sase-core revision `5e4d03fb` (`crates/sase_core/src/question_copy/detect.rs`). The workspace venv's `sase_core_rs` wheel was stale and did not export `detect_question_copy_candidates`, so this report applied the Rust rules by hand to the bundle. The rules and the tests in `question_copy/tests.rs` are the evidence. A fresh wheel would be the execution check during implementation.

Applied to the joined Mac-gate notes, in order:

| Order | Span | Rule | Kept |
| --- | --- | --- | --- |
| 1 | `claude auth status` | inline code with whitespace | yes |
| 2 | `claude auth login` | inline code with whitespace | yes |
| 3 | the boxed `sase run '…'` command | inline code with whitespace | yes |
| 4 | `sase tui` | inline code with whitespace | yes |
| 5 | `sase agent list -a` | inline code with whitespace | yes |
| 6 | `mac` | three letters, no whitespace, slash, flag, or dotted name | dropped before the cap |

The boxed command is detected candidate 3. The clipboard value is the span with the wrapping backticks removed. No new heuristic, and no edit to that bundle, is required for this gate to become copiable.

## Where each gate is reviewed

`src/sase/notification_gates/adapter_registry.py` registers eleven kinds. `open_notification_action` routes them:

| Kind | Review surface | Copy today |
| --- | --- | --- |
| `question` | `UserQuestionModal` | shelf, `y` panel, form digits |
| `plan`, `epic_plan` | `PlanApprovalModal` | `y` copies the plan path, `Y` copies the file (`plan_approval_gate_data.py`) |
| `sudo` | `SudoRequestModal` | none; the command row truncates at 92 characters (`sudo_request_modal.py`) |
| `launch` | `LaunchApprovalModal` | none |
| `hitl` | `WorkflowHITLModal` | none |
| `custom`, `task_triage`, `bead_snooze`, `flag_triage`, `bead_stale_cleanup`, `plugins_required` | `CustomGateModal` | none |

Sudo is `generic_form` and still has its own handler, ahead of the generic branch. The other six `generic_form` kinds share `CustomGateModal`. That is why one shelf covers the screenshot and the bead and plugin gates together.

`presentation` on `GateSpec` is a free dict (`model_request.py`). Kind validators compare specific fields such as `notes` and `tags`. An optional `presentation.copy` key does not disturb those checks. The request hash covers the envelope, so a declared array is part of what was reviewed. Detection is derived from notes that are already hashed, so old bundles gain it with no migration.

The mobile notification detail returns question text and options and omits `copy` (`sase_gateway` test `notification_detail_returns_v3_user_question_items`). Question copy is a TUI behavior today. Telegram and a phone can select message text with the OS gesture. The failure in the screenshot is the TUI.

## Critique

The request is a good idea, and the screenshot is the right motivating case. Gates often contain a command, URL, or path the reviewer must paste somewhere the TUI cannot reach: another machine, a browser, a shell. Question gates grew an explicit contract because a Textual `Static` inside tmux does not give a reliable selection. Extending that contract is the right shape. A new clipboard subsystem would duplicate rules that already reject control characters, cap size, and ignore bare paths.

The one-sentence task over-reaches in four places, and those are the adjustments below. Implemented literally, "like question gates" would bind digits `1`–`9` to copy and steal them from branch submit, and it would retarget plan `y`, which copies the plan path today (`PLAN_GATE_STATIC_BINDINGS`). The question panel's Q&A export and option row are question-specific and would be noise on a sudo or triage gate.

Copy must stay a local TUI action. Glossary: a gate's declared actions are repeatable and never answer the gate. A `copy` option or operation would be eligible to run as a selected branch and could settle the gate. Plan `y` and the question shelf are the precedent: clipboard only, modal stays open.

`decisions:rust-core-required` puts normalization and detection in sase-core. The litmus test is any other frontend needing the same bytes. The TUI, a later mobile payload, and `sase gate show` should agree on which strings are safe. The shelf, keys, and styling stay in Python. Reuse the existing functions. A rename from `question_copy` to `gate_copy` is a binding break for no caller benefit.

`decisions:gates-never-block` (partly superseded by `decisions:handoffs-end-through-host-completion`) says a gate does not keep its creator waiting. Copy happens after the gate exists, on the review surface, and must not become a wait or a second answer path.

The bead is sized `large`. The implementation is one presenter, a creation check, and four modal call sites. Docs and tests belong in that change. It does not need a new protocol or a core pin move, provided CI's wheel matches pin `5e4d03fb`, which already contains the detector.

## Requirement adjustments

These narrow the Bob sentence. Each one is justified by the code above.

1. **TUI review modals first.** "All gates" means the eleven registered kinds on their TUI review surfaces. Telegram and mobile keep OS selection for prose. Shipping `copy` inside the mobile notification detail is a follow-up, because that payload does not return question `copy` today either.
2. **Question gates stay as they are.** They are the reference. Re-platforming them onto a shared widget can wait until the shared shelf has landed and the question tests still pass.
3. **Digits on a gate form keep submitting branches.** `build_gate_numbered_branch_bindings` binds `1`–`9` to `submit_numbered_branch`. The question form uses those digits to copy. On every other gate, snippet digits exist only inside the copy panel, which is a separate modal. Shelf cards on the gate form are clicked.
4. **Plan and epic `y` / `Y` stay.** `y` copies the plan path and `Y` copies the file. Snippets on a plan, when any exist, are an added shelf. They do not replace those keys.
5. **Scan the short context, keep the cap of five.** The source string is the joined `presentation.notes`, then the preview text if the modal has one. Declared items are passed in so detection skips them. Whole plan files stay on `Y`. A long preview can fill the five slots with early fences; declared `copy` is how an author pins the value that must survive the cap.
6. **Declared copy is optional `presentation.copy`, same contract.** Strings or `{text, label}`, canonicalized by `normalize_question_copy` before the request hash. Empty arrays are omitted. Invalid values fail creation with the existing error, retargeted at `presentation.copy`. Old bundles with no field still open, and detection covers them. The Mac gate needs no rewrite.
7. **Sudo contributes its full argv as a synthesized row**, labeled as the command under review. The on-screen row already truncates at 92 characters, so the shelf is how the reviewer sees the real command. Copying it does not approve or run it.
8. **Copy is not a gate option or operation**, and it is omitted from `turn.next.prompt`, matching the question rule that copy metadata stays out of the successor prompt.
9. **`keymaps.gate` in `default_config.yml` stays unchanged** if `y` is a static binding on the custom-gate modal, same as plan `y`. Author-declared action keys already consult `gate_modal_taken_keys`; `y` has to be in that set so an action cannot take it. A new keymap field is optional and would force every user config to learn it.

No adjustment removes the feature. The screenshot still becomes one click or one `y`-panel row.

## Alternatives considered

**Terminal text selection.** The red box in the screenshot is an annotation on the image, not a selection inside the TUI. `CustomGateModal` renders notes in a `Static`. Question gates exist in this shape because that widget plus tmux is a poor selection surface. Selection can remain an accident of the terminal. It is not the feature.

**A new "looks like a shell command" scanner.** The boxed command is already inline code. The existing filter keeps it and drops the bare `` `mac` ``. A second grammar would copy prose the author did not mark, including the single-quoted sentence around the command.

**Copy the whole Context with one key.** Plan `Y` is right for a document the reviewer wants to keep. The Mac gate's context is eight notes of instructions. The paste target is one command. The shelf is the smaller clipboard.

**Remote-dispatch the Mac command from the action key.** The prose says to run it in a terminal on the Mac and watch that machine. The gate action is a different local operation. Dispatch is a different product.

**A new Rust type named gate copy.** Same fields, same limits, a second binding, and a pin move. Callers can pass gate prose to `detect_question_copy_candidates` as it stands.

## Recommended solution

Add optional `presentation.copy` on every kind, canonicalized at creation with the existing question-copy normalizer, and show a shared TUI shelf of those items plus at most five detected candidates from the notes and preview.

### Creation

In the gate build path (`service_assembly.py` hashes the envelope after the spec is assembled), when `presentation.copy` is present:

- call `normalize_question_copy`
- store the canonical objects
- drop the key when the array is empty
- on `QuestionCopyValidationError`, raise `GateError` with target `presentation.copy` or `presentation.copy[i].…`

Authors may pass strings. The create path canonicalizes, the same way `sase questions` canonicalizes before the question spec is sealed. Kind validators keep comparing the fields they already name.

Document the field next to the question `copy` section in `docs/reference/automation/notification-gates.md`, and mention it on `docs/reference/cli/gate.md`. Gate authors who need a bare path, or a value that would lose the five-candidate race, put it in `presentation.copy`. Authors who backtick a command get detection for free. The Mac gate is the second case.

### Display

One pure helper, beside `question_copy_items.py`, builds the shelf and the `CopyAs` panel:

- declared items from `display_question_copy` on `presentation.copy`, read from the verified envelope inside the modal loader (the loader already calls `load_and_verify_bundle`)
- detected items from `detect_question_copy_candidates` on the joined notes, then the preview text, with declared texts excluded
- caller-supplied extra rows: sudo argv, and on plan gates the path and the file contents if those rows are useful inside the panel

The panel sections are snippets and found-in-text. Question, option, and Q&A rows stay in the question modal.

Render note text with the code-span cues in `question_pane_cues.py` so inline code looks like the question pane. The clipboard still receives the exact span.

`y` on `CustomGateModal` opens the panel. Add it to `_CUSTOM_GATE_STATIC_BINDINGS`. Digits `1`–`9` remain branch submit. Inside the panel, the existing snippet key pool applies. A click on a shelf card copies and leaves the gate open. Copy progress can follow the question rule (same text shares a check for the life of the TUI process). Empty shelf means the section is absent, so a gate with no snippets and no detections looks as it does today.

Then call the same helper from:

- `SudoRequestModal`, with one extra row per command, full `shlex.join(argv)`, label "command under review"
- `LaunchApprovalModal`, detecting in the preview it already shows
- `WorkflowHITLModal`, detecting in the step text it already shows
- `PlanApprovalModal`, shelf only, `y` and `Y` untouched

`UserQuestionModal` stays on `UserQuestionCopyingMixin`.

### What stays out

- No new sase-core API and no `sase-core-revision.txt` move, unless implementation finds the pinned wheel missing a binding CI already builds. The source at `5e4d03fb` has the three functions.
- No gate option, operation, or follow-up prompt text for copy.
- No mobile or Telegram payload change in this bead.
- No snapshot golden unless an existing custom-gate visual test renders the new shelf and fails.

### Tests

- Creation accepts a string entry, stores the canonical object, rejects a duplicate, a control character, and a 21st entry, and still accepts a gate that omits `copy`.
- A fixture of the Mac-gate notes yields the `sase run` command as a detected code candidate and drops `mac`.
- Opening `CustomGateModal` on that fixture shows the shelf. Activating the row copies the command without the backticks and does not dismiss the modal.
- Digit `1` on that modal still submits branch 1 while the shelf is visible.
- Plan `y` still copies the path.
- A sudo command longer than 92 characters is truncated in the list and complete on the shelf. Copying it does not select approve.

### How to check the result

Open a custom gate whose notes backtick a command, such as the Mac-ready gate shape above. The Context section shows a Copy shelf containing that command. Click the card, or press `y` and choose the row. The clipboard is the command without backticks. The gate is still pending. Press `1` and the first branch submits as it does today. Repeat on a task-triage gate (same modal) and on a sudo gate (full argv on the shelf, list still truncated). On a plan gate, `y` still copies the path.

## Sources

- Bead `sase-259`, Bob block `sase.md#^sase-gates-copiable`, attachment `image-1.png`.
- Bundle `~/.sase/interaction_requests/custom/custom-58372110-2502-4b96-b122-70762caffd7d/request.json`, notes and the absence of `copy`. Read only.
- `src/sase/core/question_copy_facade.py`
- `sase-core` `crates/sase_core/src/question_copy/{normalize,detect,wire,tests}.rs` at pin `5e4d03fb` (`sase-core-revision.txt`)
- `src/sase/notification_gates/adapter_registry.py`, `validation.py`, `kind_validation/question.py`, `service_assembly.py`, `model_request.py`
- `src/sase/ace/tui/actions/agents/_notification_dispatch.py`, `_notification_custom_gate.py`
- `src/sase/ace/tui/modals/custom_gate_modal.py`, `user_question_modal.py`, `question_copy_items.py`, `question_pane_cues.py`, `plan_approval_gate_data.py`, `sudo_request_modal.py`, `launch_approval_modal.py`, `workflow_hitl_modal.py`
- `src/sase/ace/tui/keymaps/bindings.py` (`_GATE_NUMBERED_BRANCH_KEYS`)
- `docs/reference/tui/notifications-modal.md`, `docs/reference/automation/notification-gates.md`
- `sase_gateway` `notification_detail_returns_v3_user_question_items`
- `decisions:rust-core-required`, `decisions:gates-never-block`
