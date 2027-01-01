# Show the selected agent's bead from the Agents tab

> **Question:** What is the best way to show the bead that the selected Agents-tab
> turn, session, or clan follows, and is the command-line panel (`:`) the right
> surface?

## Short answer

Yes, build it. The gap is real: `,n` can write a note to that bead, and nothing
on the Agents tab can open the same bead in one gesture.

No, do not use `:`. That key is the global Command Line, a shell for `sase`
commands. The reading surface already exists. `K` on a bead id in the prompt
opens a bead card (`BeadPreviewModal`): identity, status, sections, description,
relations, and `Enter` for the full pager. Open that same card for the bead
`bead_for_row` already resolves, on leader `,v`.

`,v` is free. `,b` is reboot details, and there is no spare app-level letter
worth stealing. The command palette (`;`, then "bead") is how you find it
without memorizing the chord.

## Is this a good idea?

Yes. Three Agents-tab surfaces already mention beads, and none of them is
"the bead this row follows":

| Surface | What it answers | What it is not |
| --- | --- | --- |
| `SASE CONTEXT / BEAD` | Phase or task summary for an epic phase worker or a task worker. Fold level 1 truncates notes, evidence, and task-type sections. | Not shown for a plain turn, a monitor, a gate, a session container, or a clan. |
| `SASE CONTEXT / ARTIFACTS` → `Beads` | Every bead the agent touched, read, viewed, or was assigned, newest five on screen. A hint number opens `sase bead show` in the pager. | A log, not "the" bead. Read, created, and launched beads are included on purpose. |
| `V` metadata pager | A `BEAD` section inside the agent's own metadata, when that section is non-empty. | Agent metadata. `V` is already taken. |

`,n` (Add note) already implements the missing identity, in
`src/sase/ace/tui/models/row_bead.py`. It is memory-only, which is required:
the leader footer asks while a key is down. The rules, also written in the sase doc `docs/reference/tui/agents-tab-modes.md`:

- A turn uses its recorded bead (`phase_bead_id`, else `bead_id`).
- A monitor, a gate, and any other turn of a session use that session's bead.
- A workflow step uses its parent.
- A clan uses the epic its phases belong to, or else the one bead its agents share.
- A bead the agent only read, created, or launched does not count. A planner's
  `epic_bead_id` does not count either: that id is also written on the planner
  that launched the epic, and a note would land on the land agent's work.
- Several beads, an unloaded parent, a remote row, or a group heading: a toast,
  and nothing opens. Marks are ignored.

The feature is the read half of that pair. Writing without a way to read is
the bug.

I would not take a different product approach. I would refuse the proposed
surface, reuse the card, and keep the resolver. A new viewer, a new deck card,
or a jump to Artifacts → Beads would each be a worse version of something the
TUI already does.

## Why `:` is the wrong surface

Pressing `:` from any tab opens the Command Line
(`ace.keymaps.app.open_command_line`). It is documented in the sase doc `docs/reference/tui/global-controls.md`, and
it is load-bearing:

- The `sase` prefix is implicit. You type `bead show sase-2ba`, not a document.
- The panel is a transcript of procs tagged `command-line`, with NORMAL and
  INSERT, history, completion, and a hop back to the palette on `;`.
- An empty command-palette filter treats `:` as "go to the shell". A filter
  with no match offers to run that text as a command.
- Its own `j` / `k` move command blocks, `v` pages a block, `o` expands one.
  Those keys already mean something inside the panel.
- The frame is 96% wide (at most 200 columns) and 80% tall, centered, with
  `Ctrl+T` for full height. It is a workplace, not a spare pane.

Putting a bead in that panel fails in every shape I can see:

1. **Replace the transcript.** `:` stops being a shell on the Agents tab and
   stays a shell everywhere else. That is the worst kind of context-sensitive
   key, and it throws away command history.
2. **Drop the bead in as a fake command block.** It looks like output, it
   enters the 50-proc retention bucket, and `r` would try to rerun it.
3. **Prefill `bead show <id>` and wait for Enter.** Two gestures, a proc, and
   either plain text or a second pager. The designed card is skipped. History
   fills with peeks.

The instinct behind the proposal is right: reuse a surface that is already
good at reading, because app-level keys are gone. The surface that matches
the instinct is the bead card, not the shell.

## Which key

App-level letters on the Agents tab are taken (`j`/`k` move, `Enter` acts,
`V` is metadata, `d` is the header, `.` is the jump panel, `:` and `;` are
the shell and the palette). Leader mode is the namespace that still has
letters. These lowercase leader keys are unused in
`ace.keymaps.modes.leader_mode.keys`: `d e f g i o p q s t v w z`.

| Candidate | Verdict |
| --- | --- |
| `,v` | Use this. `v` means view across the TUI (files, command blocks). It sits next to `,n`. |
| `,s` | Readable as "show", and weaker. `s` is already "save marked agents" at app level. |
| `,b` | The mnemonic everyone wants. Taken: reboot details. |
| `,n` | Keep as the write. Do not overload it. |
| `V` | Agent metadata pager, including a partial `BEAD` section. Leave it. |
| `K` | Previous agent panel. In the prompt, `K` already opens this card. A third meaning is how the keymap rots. |
| `b` | Continue paused agents on this tab. Bead issue mode (`b` then `v`) exists on Artifacts, not here. |
| `Enter` | Act on the agent: gate, patch, or the action chooser. |
| `:` / `;` | Shell and palette. Leave both. |

The footer already grows a `n bead note` chip only when `can_add_bead_note`
is true (`src/sase/ace/tui/widgets/_keybinding_modes.py`). Add `v bead` the
same way, whenever the row resolves, including in the Archive. People who
never learn the chord find it with `;` and the word "bead".

## Recommended solution

Press `,v` on an Agents-tab row. The bead card opens on the bead that row
follows. `Esc` or `q` returns to the same row. Nothing else about Agents
navigation changes.

### What you see

Reuse `BeadPreviewModal` as it is. The prompt already specifies the look, in
the sase doc `docs/reference/tui/prompt-completion-panels.md` under "Bead IDs":

- The card fills 90% of the height and 90% of the width, up to 160 columns,
  with a thick primary border on `$surface`.
- It opens immediately on `◌ <id>`, then fills off the UI thread.
- The identity row is the glyph and kind (epic, tale, legend, phase,
  `TASK · bob`, flag), status and size chips, and the project **label** on
  the right. Labels, never directory keys
  (`decisions:project-labels-never-keys`). The card already does this through
  `BeadStoreRef.project_label`.
- The body is the task-type sections (a Bob task's "Bob Task" section leads),
  then the description. An empty body stays the existing italic
  "No description."
- The meta grid is project, plan, people, times, and notes. Notes are the
  count plus the latest note's first three lines, not the whole log.
- Related rows keep status glyphs. An epic lists numbered phases; `1`–`9`
  open a phase in the same card, `p` opens the parent, `Backspace` returns.
  That walk is why a clan epic belongs in this card and not in a plain dump.
- `y` copies the id. `r` reloads. `Enter` pushes the pager (`sase bead show`)
  on top of the card and closes back to it. Plan file keys (`Y`, `o`, `Z`)
  stay as they are.

One addition, and only when Agents opened the card: a dim association on the
footer, before the existing hints. Examples: `this turn`, `its session`,
`clan epic`, `shared by this clan`, `from its name`. The prompt's `K` card
passes nothing and looks unchanged. The line exists because the touch list
and the phase lane can show a different id, and a surprising id needs one
clause of why.

Do not dump every note into the card. `Enter` is the full document. A bead
with a long note log should stay a card.

### Which bead

Call `bead_for_row` and stop. Do not consult the touch list, the phase lane,
or `epic_bead_id` on a non-phase row. Those three disagree with the note
target on purpose.

| Row | Card |
| --- | --- |
| Turn with `phase_bead_id` or `bead_id` | That bead. |
| Monitor, gate, or later session turn | The session's bead. |
| Workflow step | The parent's bead. |
| Clan whose phases share an epic | That epic. Digits walk the phases. |
| Clan whose agents share one other bead | That bead. |
| Planner that only launched an epic | No card. Toast tells you to select the clan. |
| Turns that disagree | No card. Toast: select one turn. |
| Remote row | No card. Toast names the machine and `sase bead show <id>` there. |
| Archive row | The card. Reading is allowed. `,n` stays refused. |
| Marked set, group heading, no selection | No card. Marks are ignored, as they are for notes. |

The card reads the live store when it opens and when you press `r`. It does
not keep a launch-time snapshot. That matches the human side of
`decisions:live-bead-not-snapshot`: a note added while the agent runs is
visible on the next open or reload. Do not subscribe the open card to `j`/`k`.
Selection can move underneath a modal and then be stale. Close and press
`,v` again for a different row.

### What the key handler is allowed to do

The key handler is read-only and instant (`sase/memory/tui_perf.md`):

1. `bead_for_row(selected, loaded rows)`. No disk, no subprocess.
2. On `NoRowBead`, toast and return. Do not push a screen.
3. On `RowBead`, push the modal immediately with the id. Resolving
   `BeadStoreRef` and calling `load_bead_preview` happen inside the modal's
   existing off-thread load, the same place prompt `K` already loads.
4. Never call `load_bead_store_directory` or `canonical_beads_dir_for_project`
   on the key path. A cold directory is the worker's problem. An unavailable
   store toasts `<project> beads are unavailable: <reason>` and does not leave
   an empty card up, matching prompt `K`.

A missing bead stays in the card with the existing red error and `r` to
retry.

### Keys, palette, help

- `ace.keymaps.modes.leader_mode.keys.view_bead: "v"` in
  `src/sase/default_config.yml`, with a comment next to `add_bead_note`.
- The same default in `src/sase/ace/tui/keymaps/mode_keymaps.py`.
- Palette id `leader.view_bead`, label `Show bead`, category Leader.
  Available only on the Agents tab when the row resolves, Archive included.
  Hidden on other tabs. Pressing it there does nothing and does not toast.
- Footer chip `v bead` under the same condition. In the Archive the note chip
  stays hidden and this one shows.
- Help row in `src/sase/ace/tui/modals/help_modal/agents_mode_sections.py`:
  "Show the bead this row follows".
- `docs/reference/tui/keymaps.md` is generated. Do not hand-edit it.
- One short subsection beside "Adding a bead note" in
  `docs/reference/tui/agents-tab-modes.md`. Cross-link the prompt card so the
  two gestures are obviously the same object.

No feature flag. There is no old behavior to keep reachable. The key does
nothing today.

No sase-core change. The identity is a function of loaded TUI rows, and the
store read already goes through `show_issue_detail` on the bead read facade.
A second identity implementation would drift from `,n`.

### Copy that must change, and copy that must not

`NoRowBead.reason` is written for notes. Two sentences are wrong for a peek:

- Remote: `To add a note, run sase bead note <id> "<note>" there.`
- Clan redirect: `Select its clan to add a note to <id>.`

Keep `,n` saying those sentences. Give the view action its own lines:

- Remote: `<name> is on <machine>. To read it, run sase bead show <id> there.`
- Clan redirect: `Select its clan to open <id>.`
- Everything else: reuse the existing reason (`follows no bead`, `select one
  turn`, `not loaded`, `Select an agent first`).

Do not "fix" the planner case by showing `epic_bead_id`. The comment in
`bead_for_row` is the requirement.

### Tests that earn the design

- A session turn, a monitor under it, and a clan open the id `bead_for_row`
  returns, and the modal is `BeadPreviewModal`.
- A planner with only `epic_bead_id` toasts and pushes nothing.
- Disagreeing turns toast and push nothing.
- An Archive row opens the card. `,n` still does not.
- A remote row toasts `sase bead show`, not `sase bead note`.
- The key handler does not call `load_bead_store_directory` or
  `canonical_beads_dir_for_project` (spy).
- After `Esc`, the same Agents row is still selected.
- Prompt `K` snapshots stay valid because the association line is absent
  unless Agents passed one. Add one Agents-opened snapshot only if a visual
  test is cheap beside the existing bead-preview PNGs. Do not restyle the card.

## Requirement adjustments

These are changes to the bead as written. Each one is intentional.

1. **Surface.** Do not use the command-line panel. Use the existing bead card.
   `:` stays the shell on every tab, including Agents.
2. **Key.** `,v`, plus a palette entry `Show bead`. Not a new app-level
   binding, and not `K` or `V`.
3. **Identity.** The bead is `bead_for_row`, the note target. Not the touch
   list, not the phase-lane summary, not a planner's epic id.
4. **Archive.** Viewing works on archived rows. Noting still does not. The
   bead asked for "if any" and did not mention the Archive; refusing a read
   there would copy a mutation guard onto a read.
5. **Remote copy.** The view toast names `sase bead show`, not `sase bead note`.
   `,n` keeps its current sentence.
6. **Association line.** One dim footer clause for why this id, only on the
   Agents-opened card. The bead did not ask for it. Without it, the touch
   list and this card look like a bug when they differ.
7. **No picker.** When turns or clan members disagree, toast and stop. The
   touch list remains the browser for many beads.
8. **No live follow.** The open card does not track selection. `r` rereads
   the bead. The bead did not ask for a live pane, and a modal that tracks
   `j`/`k` is a deck card in disguise.
9. **Notes stay summarized.** Latest note, three lines, plus `Enter` for the
   pager. "Contents" means the card body (sections and description) and the
   pager behind `Enter`, not a second `sase bead show` transcript.
10. **Scope.** Agents tab only. On Artifacts → Beads, `Enter` already opens
    the detail. Do not bind `,v` there.

## What not to build

- A command-line mode, a built-in `:bead`, or a prefilled `bead show`.
- A new modal, a new color scheme, or a new Markdown renderer.
- A Main-deck "Bead" card that loads on every `j`/`k`. The hot path is
  already the expensive one. The phase lane is the summary for the rows that
  have one, and it already says `resolving…` while a store read is in flight.
  A full preview (ancestors, children, dependencies, plan headline, standing
  detail) is heavier than that lane, and most rows have no bead.
- A jump that switches to Artifacts → Beads. That loses the agent, and it
  answers a different question.
- A disambiguation picker, a marked-set viewer, or a remote fetch.
- A feature flag, a sase-core API, or a second copy of `bead_for_row`.

## How this was checked

Read-only inspection of the TUI keymap (`src/sase/default_config.yml`,
generated `docs/reference/tui/keymaps.md`), the Agents deck and leader-mode
docs, `bead_for_row` and its tests' home (`src/sase/ace/tui/models/row_bead.py`,
`src/sase/ace/tui/actions/agents/_bead_note.py`), the bead card
(`src/sase/ace/tui/modals/bead_preview_modal.py` and its render and styles),
and the prompt `K` path (`src/sase/ace/tui/widgets/_prompt_bead_preview.py`).
Governing decisions read for this recommendation:
`decisions:project-labels-never-keys`, `decisions:live-bead-not-snapshot`.
Performance constraints from `sase/memory/tui_perf.md`. No TUI was driven, and
no other researcher's report was opened.
