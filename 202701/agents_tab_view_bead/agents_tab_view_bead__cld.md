# Show a node's bead from the Agents tab

Research for bead `sase-2ba`, researcher `cld`, 2027-01-01. Code read at `d05da8e87e`.

## Short answer

Build it, but not through the `:` panel. Press **`O`** ("open bead") on any Agents-tab
node, and the existing bead card opens over the tab. Press `O` or `Esc` to close it.

Most of this already exists:

- A bead card, `BeadPreviewModal`, opens today only from `K` in the prompt.
- A resolver, `bead_for_row`, maps a turn, session or clan to its bead. It was built for
  `,n` (add note) in `sase-24c.1`.

The new work is the key, a slightly more generous resolver, and full notes on the card.
That is one medium plan, not an epic, and it needs no feature flag.

## Is this a good idea?

Yes. The bead says what an agent is supposed to be doing, and today no single key takes
you from a node to it.

| Way to see it today | Why it falls short |
| --- | --- |
| BEAD lane on the Context card | Folded at rest, and depends on the node's role |
| `v` hints | Cover beads the agent touched, and need a second pick |
| Artifacts → Beads pane | Leaves the Agents tab, and you must find the bead again |
| `K` in the prompt | You must type the bead ID first |
| `:` then `bead show <id>` | You must know the ID, and it is slow (see below) |

## Changes I made to the request

1. **Use the bead card, not the `:` panel.**
2. **Find the bead more generously than `,n` does.** With the `,n` rules unchanged, the
   feature would fail on most of the agents in this very swarm.
3. **Show all notes on the card.** It now shows a count and the first three lines of the
   latest note. You asked for the bead's contents, and notes are where progress goes.
4. **Include archived agents.** `,n` is blocked there because it writes. Reading is safe.
5. **Say where the bead came from** when it is not the node's own.

## Why not the `:` panel

`:` runs `sase` commands as separate processes. That suits acting on a bead, but not
glancing at one.

| | Bead card | `:` panel |
| --- | --- | --- |
| Keys | 1 | `:`, the command, the ID, `Enter` |
| Time to content | 23–180 ms median per bead | 20.5 s in one run (6.4 s of CPU) |
| Output | Structured; `1`–`9` opens a phase, `p` the parent | Terminal text in a transcript |
| Side effects | None | A durable proc and a history entry |
| Knows the selected node's bead | With this change | No; it suggests only agents and Patches |

How I measured: both ran on apollo at a load average of roughly 20–27. Card times are
`load_bead_preview` on five real beads, six loads each. They exclude finding the store
(47 ms median when looked up by project) and painting. The command was `sase bead read`,
because `sase bead show` refuses inside an agent. It also writes an audit record, so
treat 20.5 s as a rough upper figure.

Your idea still has a good use. An empty `:` line already suggests commands for the
selected agent. It could also suggest `bead show <id>` for that agent's bead. I would do
that later, as a separate small task.

## Which key

Every letter, upper and lower case, is bound somewhere in `default_config.yml`. What
matters is which ones do nothing on the Agents tab. I ran the app's own availability
check for the candidates.

| Key | On the Agents tab now | Verdict |
| --- | --- | --- |
| **`O`** | Nothing: both of its actions are switched off there | **Use this** |
| `b` | Continues every reboot-paused agent, when there are any | Best letter, but unsafe |
| `K` | Jumps to the previous open panel | Matches the prompt's `K`, but taken |
| `Enter` | Reviews a gate, opens a Patch, and more | Already overloaded |
| `S` | Nothing | Free, but no link to "bead" |
| `M`, `Y`, `C`, `c` | Still enabled; these are Patch actions | Not free |
| `,v` | Free, and sits well beside `,n` | Good fallback, one key longer |

`O` wins because it is one key, displaces nothing, and reads as "open". On the Beads pane
`O` already opens a bead's attachments, so the meaning carries over. Pressing it by
mistake only opens a read-only card.

`b` is the tempting choice. But after a reboot, the same key would resume every paused
agent instead of showing a bead. A read key should never double as a bulk action.

If you prefer a leader key, use `,v`. Ship one or the other, not both.

## Which bead to show

`bead_for_row` is strict on purpose: a note sent to the wrong bead could stop another
agent's monitor. A read has no such risk, so it can go further, as long as it says so.

Most members of a research swarm record no `bead_id`. They record only
`launch_bead_id`. This agent is one: its metadata has `launch_bead_id: sase-2ba` and no
`bead_id`. I ran the resolver on rows shaped like this swarm. For such a member it
answers "follows no bead" and points to the clan.

I checked the 1,500 newest agent runs on apollo (2026-12-21 to 2027-01-01):

| Bead recorded on the run | Runs |
| --- | --- |
| Its own bead | 1,221 (81%) |
| Only the bead it was launched for | 161 (11%) |
| None, or only an epic ID | 118 (8%) |

In a second pass, 162 runs had only a launch bead. For 161 of them, the clan's single
bead was that same bead. So falling back to the clan fixes nearly all of them from data
already in memory. Of 68 clans, 64 had exactly one bead, 2 had several and 2 had none.

Try these in order:

1. **The strict answer** from `bead_for_row`, unchanged.
2. **The bead the agent was launched for** (`launch_bead_id`). List rows get this field
   only once their detail loads, so it cannot be the only fallback.
3. **The clan's one bead.**
4. **For an agent on another machine**, the bead ID in its name, read from this machine's
   copy. Drop this step first if the plan needs trimming.

Otherwise show a toast that says why. If a clan or session has several beads, name them:
`sase-2ba's agents have different beads: sase-1, sase-2. Select one agent.` With 2 clans
in 68 affected, a picker is not worth building.

Put this in a new function beside `bead_for_row`. Do not loosen `bead_for_row` itself,
because `,n` depends on it being strict.

## What you see

![The bead card as it renders today for sase-2ba](agents_tab_bead_keymap__cld_current_card.png)

*Today's card, rendered from the live `sase-2ba` bead. Only `K` in the prompt opens it.*

The proposed card, with new parts marked:

```text
┌──────────────────────────────────────────────────────────────────┐
│ ◆ TASK · bob  sase-2ba                                      sase │
│ Show Bead Keymap on Agents Tab                                   │
│ ◐ in progress   large   ◈ bob                                    │
│ from clan sase-2ba · sase-2ba.cld has no bead of its own   ← new │
│ ┌──────────────────────────────────────────────────────────────┐ │
│ │ Bob Task                                                     │ │
│ │ I need a way to show the contents of the current bead …      │ │
│ │                                                              │ │
│ │ Assignee  sase-2ba.plan                                      │ │
│ │ Created   2027-01-01 18:05 EST · 39m ago                     │ │
│ │                                                              │ │
│ │ NOTES (2)                                              ← new │ │
│ │ #1 · 20m ago · sase-2ba.cdx                                  │ │
│ │ The full text of the note, not three lines of it.            │ │
│ └──────────────────────────────────────────────────────────────┘ │
│        j/k │ y id │ ⏎ detail │ p parent │ r reload │ O/esc       │
└──────────────────────────────────────────────────────────────────┘
```

- **It opens at once.** Show the frame with the ID and "Loading…", then fill it in.
- **`O` toggles.** macOS Quick Look works this way: the key that opens the preview also
  closes it ([Apple](https://support.apple.com/guide/mac-help/mh14119/mac)). k9s also
  gives the selected row a one-key "describe"
  ([k9s 0.14 docs](https://pkg.go.dev/github.com/derailed/k9s@v0.14.0)).
- **Notes come in full**, in the order the Beads pane uses, through its existing
  `note_markdown` helper. Past 20 notes, show the newest 20 and a line that points to
  `⏎ detail`.
- **The blank rows above the first heading go away.** They are visible in the image.
- **The footer shows `O bead` only when there is a bead**, as the footer rules require.

`K` in the prompt uses the same card, so it gets the same improvements.

## Would I take a different approach?

I considered a **Bead deck**: a panel next to Reply that follows the selection, opened
with `p` then `b`. It is the better tool if you want the bead visible while you move
through many agents. But it adds a sixth stop to `Ctrl+N`/`Ctrl+P` for everyone and much
more code, and the Context card already gives a standing summary. Start with the card. If
you often press `O` on one row after another, build the deck then.

I rejected **jumping to the Beads pane**, because you lose your place on the Agents tab.

## Recommended solution

One medium plan:

1. **Action.** Add `show_agent_bead`, bound to `O`, on the Agents tab only. Turn it off
   while the prompt or a modal has the keys. Register `O` as a shared key with
   `cycle_grouping_mode_reverse` and `beads_open_attachments`.
2. **Resolver.** Add the read-only function above to `models/row_bead.py`. It reads no
   files, because the footer calls it on every move.
3. **Store lookup.** The row already names its project, so look the store up by project,
   off the UI thread, inside the card. Going through every project's store took 0.9 s and
   3.7 s in my two cold runs.
4. **Card.** Add the source line, full notes, the `O` toggle and the spacing fix.
5. **Archive.** Use `resolve_agents_read_agent`, and leave the action out of
   `ARCHIVE_LIVE_ONLY_ACTIONS`.
6. **Everywhere keys are listed.** Default config, footer, `?` help, command palette,
   keymap docs, the `o`/`O` note in `agents-tab.md`, the footprint catalog and the
   screenshots.

### Tests that matter

- A turn, monitor, gate, session, workflow step and clan each open the right bead.
- A swarm member with only a launch bead opens the clan's bead and says so.
- `,n` still refuses every row it refuses today.
- No bead, several beads, and a focused group heading each give a clear toast.
- Archived rows work. Rows from two projects that started in the same second do not mix.
- Moving the selection or closing the card mid-load never shows the wrong bead.
- After a reboot, `b` still continues paused agents and `O` still opens the bead.

### Risks

| Risk | Answer |
| --- | --- |
| A fallback bead is mistaken for the agent's own | The source line, always shown for a fallback |
| The card goes stale while open | `r` reloads; automatic refresh can wait |
| Very long notes | The 20-note limit, plus `⏎ detail` |
| A personal config already uses `O` | I found no `keymaps` section in apollo's `~/.config/sase`; other machines unchecked |

## Decisions for you

1. **`O` or `,v`?** I recommend `O`.
2. **Should the card also add a note with `n`?** It is a natural next step, but I left it
   out to keep this change read-only.

## Worth a separate look

From reading the code, `M` (mail), `Y` (sync) and `C` (checkout) have no tab check. On
the Agents tab they appear to act on whichever Patch shares the selected row's number.
The availability check does report them as enabled there. I did not reproduce it in the
running app, so confirm it before filing a bug.

## Limits of this research

- Run and clan counts come from apollo only.
- The proposed card is a sketch. I built no prototype of `O`.
- The k9s source is an old version, used only as an example of the pattern.

## Sources

- Code: `src/sase/ace/tui/models/row_bead.py`, `modals/bead_preview_modal.py`,
  `modals/bead_preview_render.py`, `actions/agents/_bead_note.py`,
  `_app_action_availability_agents.py`, `keymaps/registry_app.py`,
  `command_line/extras.py`, `src/sase/agent/launch_bead.py`
- Related beads: `sase-24c.1` (`,n`), `sase-1sy` (`K` card), `sase-17x` (`:` panel)
- Decision: `decisions:project-labels-never-keys` (the card shows the project's name)
- [Apple: Quick Look](https://support.apple.com/guide/mac-help/mh14119/mac)
- [k9s 0.14 documentation](https://pkg.go.dev/github.com/derailed/k9s@v0.14.0)
