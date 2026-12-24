---
title: "Add a bead note from the Agents tab"
author: grk
bead: sase-24c
date: 2026-12-23
decisions:
  - decisions:live-bead-not-snapshot
  - decisions:rust-core-required
  - decisions:single-turn-agents
  - decisions:gates-never-block
---

# Add a bead note from the Agents tab

**Recommendation.** Build it. On the Agents tab, `,n` opens the existing Add note dialog for the bead the selected node follows. The interrupt stays a choice inside that dialog, off until the person turns it on, and it calls the same code as `sase bead note -i`. Do not add a second editor, a bare interrupt key, or a new Rust API.

This is the write path for a conversation the Agents tab already shows. The bead row in `SASE CONTEXT` prints the newest note under the bead. The Beads pane can already append one with `N`, and that dialog already offers `Ctrl+R` to stop the monitor. The person who wants to redirect a running agent is looking at the agent, not at the Beads pane. `,k` (hijack) and `x` (kill) are the keys nearest to that urge, and both throw work away. A note keeps the run and, only when asked, stops the monitor and starts the agent again with the note.

## Verdict on the brief

The idea is right. The brief is too thin to implement as written.

It names the right capability and the right interrupt rule, and it correctly leaves the keymap open. It does not say which bead a node owns, and the helper that looks closest (`own_bead_ids_for_agent`) includes the epic bead. A note on an epic reaches the land agent, not the phase worker the person is watching (`docs/reference/work-units/bead-changes.md`). It also does not say that the interrupt UI already exists. A second interrupt control on the Agents tab would fork the contract `sase bead note -i` and the Beads pane already share.

Build the entry point. Keep the dialog, the authoring path, and `interrupt_choice` / `interrupt_for_note`.

## What already exists

| Surface | Today |
| --- | --- |
| CLI | `sase bead note <id> "<text>"` appends. `-i` stops the assigned agent's monitor and starts one follow-up with the note. People only, on the machine that runs the monitor. Epic launches are left running. |
| Beads pane | `N` opens `BeadNoteModal`. `Ctrl+S` saves. `Ctrl+R` toggles the interrupt checkbox, which stays hidden until `interrupt_choice` returns wording such as ``Stop `just check` now (8m)``. Default is off. |
| Agents tab | `N` is Edit Agent Tribe. The header shows the newest note. There is no write action. |
| Delivery | An ordinary note waits for the monitor to finish. The agent must read the bead before it can finish (`decisions:live-bead-not-snapshot`). A same-session change does not count. `sase monitor stop` starts no follow-up. |

`interrupt_choice` and `interrupt_for_note` live in `src/sase/bead/changes/interrupt.py`. The Beads pane calls them from `action_beads_add_note` after the note is saved (`src/sase/ace/tui/actions/_artifacts_beads_mutations.py`, `_submit_bead_interrupt` in `_artifacts_beads_common.py`). The bead-store mutation already refreshes the touch index (`_refresh_touch_index_after_mutation` in `src/sase/bead/cli_common.py`). The Agents header reads that index through a 0.5s identity cache (`src/sase/ace/tui/_bead_touches_loader.py`).

`N` is bound twice in `src/sase/ace/tui/bindings.py`: `beads_add_note` and `edit_agent_tribe`. Availability keeps the first one on the Beads pane only. It cannot grow a third meaning.

Leader `,` is the home for deliberate Agents actions. `,k` is hijack. The letter `n` is free inside leader mode (`LeaderModeKeymaps` in `src/sase/ace/tui/keymaps/mode_keymaps.py`). Bare `n` on the Agents tab is Rename, and it only fires when leader mode is not active.

## Requirement adjustments

These change the brief. Each one is required for the recommendation above.

1. **The key is `,n`, not `N`.** `N` edits the tribe on the Agents tab and adds a note on the Beads pane. Config key: `ace.keymaps.modes.leader_mode.keys.agents_add_bead_note`, default `n`. The resting Agents footer shows `,n note` only when the selected node has a followed bead. After `,`, the leader footer shows `n note` in that same case. The command palette name is "Add note to this agent's bead". Help text goes in the Agent Actions section of the Agents help modal. `src/sase/default_config.yml` and the `LeaderModeKeymaps` default both change; the gotcha on keymap edits requires the config file.

2. **Interrupt is the existing checkbox, default off.** There is no Agents-tab key that interrupts by itself. Saving with the box on calls `interrupt_for_note` after the note is stored, which is what `-i` does. Saving with the box off leaves the monitor running and shows the same "will see this when that finishes" reply the CLI prints. `Ctrl+R` remains `ace.keymaps.bead_note.toggle_interrupt`.

3. **The write target is the followed bead, one per agent row.** For each in-memory agent row:

   1. `phase_bead_id` when it is set. Do not also offer `epic_bead_id`.
   2. Otherwise `bead_id`.
   3. Otherwise `epic_bead_id`. This is how a lander, which has no phase bead, is reached.
   4. Otherwise the id derived from a `sase bead work` name (`derive_agent_bead_id_from_name`).

   A turn row, including a monitor turn and a gate turn, uses the enclosing sase agent's followed bead. The monitor row is the row where the interrupt matters. A gate row still notes the bead. The dialog subtitle on a gate row says "This notes the bead. Enter still answers the gate." Enter stays `act_on_agent`.

4. **A container with several followed beads asks first.** Collect followed beads from the selected row and, when that row is a session or clan container, from its member rows already in the agent list. Zero beads: hide `,n`. One bead: open the dialog. Two or more distinct beads: a short chooser, one row per bead (`member name`, bead id, status, and a title only when the touch preview already has it). Enter picks, Esc cancels. Default highlight is the member that is running or waiting, else the selected row. Either a single bead or a picked row opens the same dialog. The figure below is that rule.

5. **The dialog keeps one stable status row.** The checkbox appears only when `interrupt_choice` returns a label, and it occupies a row that is already reserved. While the lookup runs, that row reads "Looking for a monitor…". When there is nothing to stop, the same row shows the sentence the CLI already uses: no assigned agent, not waiting here, the monitor is on another machine, or the wait is an epic launch and will not be stopped. The dialog must not grow when the lookup returns. The Beads pane uses this same modal, so it gets the stable row too. Extend `src/sase/bead/changes/interrupt.py` with one public status helper next to `interrupt_choice` so the TUI does not copy those sentences. `interrupt_for_note` stays the only function that stops anything.

6. **After a successful note, the open header updates.** Drop the selected agent's bead-touch cache entry and rebuild the `BEAD` lane. The index file is refreshed by the existing mutation helper, but the header cache will keep the old preview until something re-reads it. Leaving the row looking unchanged makes a saved note look lost.

7. **Out of scope.** Editing or retracting notes, answering a gate, stopping a monitor on another machine, stopping an epic launch, and any new `sase-core` API. Remote rows may still save a note when this machine can read that project's bead. The interrupt row explains when it cannot stop the monitor. A missing bead is a toast, not an empty dialog.

Origin stays the existing resolver. A person-launched TUI is `human`, `person_is_acting` is true, and the checkbox can appear. An agent-marked process stays `agent`, the checkbox stays hidden, and a same-session note does not notify. Do not force `human`.

## Rejected approaches

- **Rebinding `N` on the Agents tab.** Breaks Edit Agent Tribe and collides with the Beads binding that already uses `N`.
- **Bare `b` for "bead".** `b` is Rebase and, on the Beads pane, Bead Issue Mode. Rebase's action does not refuse the Agents tab, so `b` can open the Patch parent picker while an agent is selected. `,n` is consumed by leader mode before Rename sees `n`.
- **Putting the note on Enter.** Enter reviews a gate, jumps to a Patch, or opens that chooser. The moment a gate is pending is a bad moment to bury "tell the agent something" behind it.
- **A new composer or chat box under the node.** Attachments, audience, paste-to-attach, and the interrupt choice already live in `BeadNoteModal`. A second editor will drift.
- **An interrupt key with no note.** `-i` is an option on a note. `sase monitor stop` is the command that stops a monitor and starts nobody. A one-key stop from the Agents tab is easy to hit and does not match the brief.
- **Hijack as the way to deliver the text.** `decisions:live-bead-not-snapshot` rejected hijack and a side channel. The bead is the live statement of the work. This feature is that decision on the tab where the person is already looking.
- **Noting every id `own_bead_ids_for_agent` returns.** That tuple is for the touch display. It includes the epic so the header can show both rows. Writing both would message the lander and the phase worker at once.

## Recommended behavior

### Opening

`,n` and the palette command are available on the Agents tab, including Archive, when the in-memory rule above finds at least one followed bead. The check reads agent fields and the in-memory member list only. It does not open the bead store. The store read runs on a worker after the target id is chosen, then the dialog opens. A slow read may show "Opening note…". A failure toasts "Couldn't read `<id>`" and does not open the dialog. A second `,n` while the dialog or chooser is open does nothing.

The worker uses the agent's project and that project's workspace as the attachment cwd, with the same fallback as the Beads pane (`Path.cwd()` when the workspace is unknown). The mutation group is the Beads pane's `beads-note-author:<project>:<bead id>` so the two entry points cannot append the same bead at once.

### Dialog

Same modal the Beads pane uses. From the Agents tab the title block is three lines:

```text
Add note · sase-24c.2
Return JSON from the exporter
research.sase-24c.gem · WAITING
```

The title is the bead id. The second line is the bead title when the load returned one. The third line is the agent name and the status word the row shows. The gate subtitle, when the row is a gate turn, sits under that.

The body, the `@<path>` hint, Tab completion, paste-to-attach, `@@`, and the audience cycle (`Ctrl+T`, automatic → private → public, public confirms on save) stay as they are. Buttons stay **Add note  Ctrl+S** and **Cancel  Esc**. An empty note is refused.

The reserved status row is the last line above the buttons. Actionable case: the checkbox, label from `interrupt_choice`, key hint `Ctrl+R`, value off. Non-actionable case: one dim sentence, no checkbox.

### Saving

Reuse the Beads pane's authoring and submit path. Extract that path so both callers share it. The sequence stays:

1. Author attachments off the UI thread.
2. Append the note, commit the bead store, queue attachment uploads.
3. Toast the saved line and the attachment audience lines.
4. If the checkbox was on, run `interrupt_for_note` on its own worker and toast its reply. The note is already safe if the stop fails.
5. If the checkbox was off, toast the watch reply ("will see this when that finishes", or the stronger line when no monitor is waiting).
6. Drop the touch cache for the selected agent and repaint the `BEAD` lane.

Public confirmation, sensitive-path refusal, and reopening the modal with the typed text on an authoring error stay as they are.

### What the person sees

| Situation | Dialog | After save |
| --- | --- | --- |
| Agent is working, no monitor | Status row: not waiting here. Box absent. | Note is saved. The agent is told on its next `sase` command. |
| Agent is waiting on `just check` here | Box off, label ``Stop `just check` now (8m)``. | Box off: note waits. Box on: monitor becomes **INTERRUPTED**, one follow-up starts in the same workspace, partial output is marked as proof of nothing. |
| Wait is an epic launch | Status row: not stopped, because it would leave the epic half launched. | Note is saved. The launch keeps running. |
| Agent is on another machine | Status row: run the interrupt there. | Note is saved when this store has the bead. Nothing is killed here. |
| Selected session has three phase beads | Chooser of three rows, then the dialog for the picked id. | Only that bead is noted. |
| Node has no followed bead | `,n` is absent from the footer. Palette explains "This node has no bead to note." | Nothing is written. |
| Done agent with a bead | Dialog opens. Box absent unless a monitor is actually waited on. | The note is an ordinary append. |

## Implementation map

Presentation stays in this repo. The litmus in `decisions:rust-core-required` does not pull this into `sase-core`: the CLI and the TUI already share `interrupt_for_note`, and the new code is which row opens that dialog. The status helper belongs beside `interrupt_choice` in `src/sase/bead/changes/interrupt.py`, which is already the shared reply text.

| Piece | Where |
| --- | --- |
| Leader key `n` | `src/sase/default_config.yml`, `LeaderModeKeymaps`, leader dispatch in `src/sase/ace/tui/actions/agent_workflow/_leader_mode.py` |
| Footer chip | Resting Agents footer in `src/sase/ace/tui/widgets/_keybinding_bindings_agents.py`, and `_update_leader_footer` |
| Help | `src/sase/ace/tui/modals/help_modal/agents_main_sections.py` |
| Followed-bead rule | A pure function over in-memory agent rows. Test it without the TUI. |
| Chooser | A small modal in the existing modal family. |
| Dialog context and stable row | `src/sase/ace/tui/modals/bead_note_modal.py` |
| Shared save | Extract from `action_beads_add_note` / `_submit_bead_interrupt`. Both callers use it. |
| Header refresh | Drop the cache in `src/sase/ace/tui/_bead_touches_loader.py` for the selected agent after success. |
| Docs | `docs/reference/work-units/bead-attachments.md` (a "From the Agents tab" section), one sentence in `docs/reference/work-units/bead-changes.md`, and `docs/reference/tui/keymaps.md`. |
| Key-to-paint | The key handler and the footer check stay off the bead store. The issue load and `interrupt_choice` stay on a worker. Read `tui_perf` before editing the live path. |

Tests to add, beside the ones that already cover the modal and `-i`:

- A phase worker with both `phase_bead_id` and `epic_bead_id` notes the phase bead only.
- A lander with only `epic_bead_id` notes that epic.
- A session with two phase beads opens the chooser and notes only the picked id.
- A named proc or a workflow step with no bead hides the footer chip.
- `N` still edits the tribe. Beads-pane `N` still opens the dialog.
- The checkbox follows `interrupt_choice`. A ticked save calls `interrupt_for_note`. An unticked save does not.
- The status row does not change the dialog's height when the lookup returns.
- A gate row keeps Enter on the gate and shows the subtitle.
- After save, the touch cache for that agent is dropped.
- A remote assignee gets the "run this there" row and no stop call.

The stable row changes the Add note dialog's pixels. Update `tests/ace/tui/visual/test_ace_png_snapshots_bead_note_modal.py` with the snapshot, and read the TUI screenshot note before capturing it.

## Figure

**Reader question:** Which bead does the Agents-tab note write?

![Which bead does the Agents-tab note write?](agents_tab_bead_note_target__grk.png)

**Caption.** The note is written to the bead that agent follows. Zero followed beads hides `,n`. One opens the Add note dialog. Several open a chooser, and the picked row opens the same dialog. Either path into the dialog is enough.

A followed bead is the row's phase bead, otherwise its assigned bead id, otherwise its epic bead, otherwise the id derived from a `sase bead work` name. A phase bead suppresses the epic bead on that row. Rendered with Mermaid CLI 12.0.0 at 529×714 px, fit 100%.

```mermaid
---
title: "Which bead does the Agents-tab note write?"
accTitle: "Agents tab note target"
accDescr: "A node with no followed bead hides the note key. One followed bead opens the note dialog. Several open a chooser, and the picked row opens the same dialog."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 24
    wrappingWidth: 220
---
flowchart TD
  Q1{{"`**Any followed bead?**`"}}
  Q2{{"`**More than one?**`"}}
  HIDE["`**Hide ,n**<br/>No bead on this node`"]
  OPEN["`**Open the note dialog**<br/>That one bead`"]
  PICK["`**Chooser first**<br/>One row per bead`"]
  Q1 -->|No| HIDE
  Q1 -->|Yes| Q2
  Q2 -->|No| OPEN
  Q2 -->|Yes| PICK
  PICK -->|picked row| OPEN
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1,Q2 decision
  class OPEN,HIDE outcome
  class PICK muted
```

## Sources

- Bead `sase-24c`, Bob task "Allow adding note to bead attached to node from the Agents tab".
- `docs/reference/work-units/bead-changes.md` — who a note reaches, and what `-i` stops.
- `docs/reference/work-units/bead-attachments.md` — the Beads-pane Add note dialog.
- `docs/reference/tui/keymaps.md` and `src/sase/default_config.yml` — `N` is tribe on Agents and note on Beads; leader `n` is unused.
- `src/sase/bead/changes/interrupt.py` — `interrupt_choice`, `interrupt_for_note`, people only, local monitor only, epic launches left alone.
- `src/sase/assigned_bead.py` — phase bead, then assigned bead id.
- `src/sase/ace/tui/_bead_touches_merge.py` — `own_bead_ids_for_agent` is the display tuple, and it includes the epic.
- `src/sase/ace/tui/modals/bead_note_modal.py` — checkbox hidden until a choice exists, default off.
- `decisions:live-bead-not-snapshot`, `decisions:rust-core-required`, `decisions:single-turn-agents`, `decisions:gates-never-block`.
