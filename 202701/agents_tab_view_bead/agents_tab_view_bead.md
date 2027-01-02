# View the selected agent's bead from the Agents tab

> **Research query:** What is the best way to show the contents of the current bead
> associated with the agent turn, session or clan node selected on the "Agents" tab (if any),
> which keymap should it use, and would the command-mode panel (`:`) work for this? Design it
> to be intuitive, reliable and beautiful, critique the plan in general (is it a good idea,
> and would you take a different approach?), call out any justified changes to the
> requirements, and end with a recommended solution.

![Infographic of the proposal. Select a row on the Agents tab and press comma, then v, to open the bead card, which says why this bead opened and shows the full text of the latest 20 notes. The bead is the first match of three: the one used by comma-n, the launch bead, then the clan's only bead. The card loads in a median 44 ms, against 1.2–1.5 s just to start sase in the command panel. The current preview hides text on 63% of beads with notes. The comma-n rule matches 263 of 395 rows and the proposed rule matches all 395.](agents_tab_view_bead_infographic.png)

## Bottom line

**Build it, but not in the `:` panel.**

Press **`,v`** on any Agents-tab row. The bead card that `K` already opens from the prompt
appears over the tab, now with every note in full. `Esc` takes you back to the same row.

This is [one medium plan](#what-to-build). It needs no feature flag and no `sase-core` change.

- **Why a card:** it is [much faster than the `:` panel](#why-not-the-command-panel) and
  leaves no command history.
- **Why `,v`:** it [pairs with `,n`](#why-comma-v), and no existing key moves.
- **Which bead:** the one `,n` finds, then the launch bead, then the clan's bead. See
  [which bead opens](#which-bead-opens).
- **Still yours to decide:** a few [open questions](#open-questions-and-defaults), each with a
  default.

![Proposed bead card for sase-24c.1. Under the status chips, a new line says sase-24c.1.land works on this bead. Below the phases and facts, a new Notes section shows the notes in full.](agents_tab_view_bead__final-card.png)

*Prototype, rendered from the live bead `sase-24c.1`. Yellow marks what is new. The owner
row is left out of the picture.*

## Is it a good idea

Yes. `,n` already writes a note to the selected row's bead, but nothing opens that bead to
read it first. Today you find its ID yourself, or pick it out of a list of every bead the
agent touched.

Keep it small, though. On apollo, over 67 days, SASE's usage log shows the `K` card opened
11 times, `,n` used 5 times, and the Beads pane opened once. That supports a shortcut to a
card you already have. It does not support a new deck or panel.

## What changed from your request

| You asked for | I recommend | Why |
| --- | --- | --- |
| The `:` panel | The bead card | [Much faster](#why-not-the-command-panel), and it leaves no command history |
| "Contents" of the bead | All notes, not a preview | Today's card hides note text on 5,199 of the 8,283 beads that have notes |
| The associated bead | Also the bead a swarm member was launched for | Otherwise [a third of today's rows](#which-bead-opens) would say "no bead" |
| *(not mentioned)* | A [line saying why this bead opened](#wording-of-the-why-line) | The bead may be the clan's, not the agent's own |
| *(not mentioned)* | Works in the Archive | `,n` is blocked there because it writes; reading is safe |

## Why not the command panel

`:` runs a `sase` command as a separate process and shows its output in a transcript. That
suits acting on a bead, not glancing at one.

| Way to show the bead | Time to content |
| --- | --- |
| **Bead card** | **44 ms** median, 67 ms worst (5 beads, 30 loads) |
| Full pager (`Enter` from the card) | 1.1–1.5 s, 4.2 s the first time |
| `:` panel | 1.2–1.5 s just to start `sase`, before it reads anything |

One report estimated 6–8 s for the whole `:` trip. Another timed the command alone at 20.5 s
on a busy machine. I did not repeat either. `:` would also add each look to your command
history. The usage log shows no use of `:` on apollo so far.

## Why comma-v

![The leader footer on the Agents tab. It lists n bead note, and v view bead is added in the last column.](agents_tab_view_bead__final-footer.png)

*Prototype of the footer after pressing `,`. The `v view bead` hint shows only when the row
has a bead.*

- **You made this choice nine days ago.** The plan for `,n` offered a leader key or a bare
  `N` that would have moved another key. You shipped the leader key.
- **Your fingers know the comma.** It is the most-used key in that log: about 3,600 presses
  in 67 days.
- **`,n` writes the bead and `,v` views it.** Bare `v` already means "view".
- **Nothing moves.** `,v` is unused everywhere.
- **It costs nothing while you move around.** Finding the bead takes up to 3.8 ms per row. A
  key in the main footer would pay that on every `j`/`k`; a leader key pays only after `,`.

| Other key | Verdict |
| --- | --- |
| `b` | Best letter and a true single press, but it continues paused agents after a reboot. You would have to move that to `c`. |
| `O` | Free, but Shift+O is two presses as well, and `o` beside it means grouping |
| `S` | Free, but nothing connects it to beads |
| `M`, `Y`, `C` | **Not free.** In a test app, each one fired on a Patch from the Agents tab. Already filed as `sase-24d`. |
| `,b` | Reboot details |

## Which bead opens

Try these in order and stop at the first answer:

1. **What `,n` finds.** Same function, unchanged.
2. **The bead this work was launched for** (`launch_bead_id`), from the row or its parents.
3. **The one bead its clan works on.**

If none fits, a [toast](#wording-of-the-toasts) says why.

A planner that only launched an epic does not get that epic. Neither does a bead the agent
merely read.

### How many rows each rule covers

I ran this on the 395 rows loaded on apollo:

| Row | Rows | `,n` rule alone | With steps 2 and 3 |
| --- | ---: | ---: | ---: |
| Clans | 8 | 8 | 8 |
| Agents and turns | 92 | 64 | 92 |
| Workflow steps | 271 | 172 | 271 |
| Monitors and gates | 24 | 19 | 24 |
| **All** | **395** | **263 (67%)** | **395 (100%)** |

Step 3 did all of the extra work here. List rows do not carry `launch_bead_id` until their
detail loads. Step 2 is for scheduled runs, which have no other bead.

These counts come from one machine at one moment; see [the limits](#limits).

### Why the wider rule is safe

SASE already counts a swarm member as a follower of its launch bead and makes it read changes
to that bead. Ten of this swarm's 11 runs record `sase-2ba` only that way. But `,n` must stay
strict, because a note on the wrong bead can stop another agent's monitor. So this needs its
own function next to `bead_for_row`, not a looser version of it.

**One rule to test:** whenever `,n` has a bead, `,v` opens the same one.

## What to build

1. **Find the bead.** Add a read-only function beside `bead_for_row` in
   `models/row_bead.py`. It returns the project, the bead and the reason. It reads no files.
2. **Add the key.** `view_bead: "v"` in `default_config.yml` and `mode_keymaps.py`, Agents tab
   only. Add the footer hint, `?` help, the `;` palette entry ("View bead", also found by
   "show bead"), the docs and the usage catalog. Commit `f36370b4f3` did the same for `,n`
   and shows every place to touch.
3. **Open at once.** The card currently needs its bead store before it can open, and that
   lookup took up to 304 ms the first time. Pass the project instead, and look the store up
   in the card's background load.
4. **Improve the card.** Add the ["why" line](#wording-of-the-why-line). Put notes last, using
   the Beads pane's `note_markdown`, so the existing `G` key jumps to the newest. Shorten the
   Notes row to a count. Remove the blank line above the text. `K` gets all of this too.
5. **Archive.** Use `archive_read_target` and only that run's own record. Never mix in rows
   from the Inbox behind it.

### Wording of the why line

The "why" line has three forms, one for each step in [which bead opens](#which-bead-opens):

| Found by | Line |
| --- | --- |
| Step 1 | `↳ sase-24c.1.land works on this bead` |
| Step 2 | `↳ sase-2ba.cld was launched for this bead` |
| Step 3 | `↳ sase-2ba.cld is in clan sase-2ba, which works on this bead` |

### Wording of the toasts

Two toasts need new words, because today's tell you to add a note:

- **For an agent on another machine:** `<name> is on <machine>. Run sase bead show <id> there.`
- **For an unclear row:** keep the current reason and drop the "to add a note" ending.

### Tests that matter

- A turn, session, monitor, gate, workflow step and clan each open the right bead.
- A swarm member opens its clan's bead and the line says so. `,n` still refuses that row.
- Two projects with agents started in the same second never mix.
- No bead, several beads, another machine and a group heading each give a clear toast.
- Closing the card or going to another bead mid-load never shows the wrong bead.
- An archived row works while a different Inbox row is parked behind it.
- The key press itself reads no files.
- Snapshots: the card with several notes in both themes, and the footer with and without a
  bead.

## Where the reports disagreed

| Question | Positions | Ruling |
| --- | --- | --- |
| Card or full pager? | cdx: pager, because the card cuts notes. Others: card. | **Card with full notes.** That removes cdx's objection and keeps the speed. |
| Full notes? | cld, gem: yes. grk: keep the three-line preview. | **Yes.** The preview hides text on 63% of beads that have notes. |
| Strict or wider bead rule? | cdx, grk: strict. cld, gem: wider. | **[Wider](#why-the-wider-rule-is-safe)**, in its own function, with the "why" line. |
| Key? | cdx, grk: `,v`. cld: `O`. gem: `b`. | **[`,v`](#why-comma-v)**, which was also the fallback for cld and gem. |
| Change `sase-core`? | gem: yes, to put `launch_bead_id` on every row. | **No.** The [clan step](#which-bead-opens) already covers it. |

The four reports are linked under [Sources](#sources).

## Open questions and defaults

| Question | Default |
| --- | --- |
| `,v`, or a single key? | `,v`. If you want one press, take `b` and move "continue paused agents" to `c`. |
| Add a note from inside the card with `n`? | Not in this version. It is the best next step. |
| A clan or session with several beads? | Toast. One report found this in 2 of 68 clans, too few for a picker. |
| Agents on another machine? | [Toast](#wording-of-the-toasts) with the command to run there |
| Note order? | Oldest first, like the Beads pane |
| Very long note logs? | Show the newest 20, then point to `Enter`. Only 14 of 9,983 beads have more. |
| Suggest the selected row's bead when you type in `:`? | Separate small task. It is the useful part of your original idea. |

## Limits

- Row counts, timings and usage come from apollo only. Usage on your other machines may
  differ.
- At the moment [the rows were counted](#how-many-rows-each-rule-covers), every loaded row
  belonged to bead work. Agents with no bead will still get the toast.
- The pictures are throwaway prototypes. The key, the new function and the background lookup
  are not built.

## Sources

This is the lead report for `sase-2ba`, 2 January 2027. It merges four independent reports
with my own checks. Code read at `b941cbebc3`.

- **Reports:** [cdx](agents_tab_view_bead__cdx.md), [cld](agents_tab_view_bead__cld.md),
  [grk](agents_tab_view_bead__grk.md), [gem](agents_tab_view_bead__gem.md)
- **Code:** `src/sase/ace/tui/models/row_bead.py`, `actions/agents/_bead_note.py`,
  `modals/bead_preview_modal.py`, `modals/bead_preview_render.py`,
  `src/sase/agent/launch_bead.py`, `src/sase/assigned_bead.py`
- **Earlier work:** `plan:202612/agents_tab_bead_notes.md` (the `,n` key choice),
  `sase-24c.1`, `sase-24d`
- **Decisions:** `decisions:project-labels-never-keys` (show the project's name),
  `decisions:live-bead-not-snapshot` (your reading never counts as the agent's),
  `decisions:run-links-to-its-bead` (never swap in the bead a run works on),
  `decisions:rust-core-required` (this rule uses only loaded TUI rows, so it stays in Python)
