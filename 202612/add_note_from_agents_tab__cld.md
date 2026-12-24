# Adding a bead note from the Agents tab

Research report · researcher cld · 2026-12-23 · bead `sase-24c`

## Short answer

**Yes, build it.** Select an agent, press `N`, type, `Ctrl+S`. It opens the Add note dialog that the Beads pane already has, including its choice to stop the agent's monitor. Most of the work is finding the right bead and making the dialog safe to use at speed.

My changes to the request:

1. **`N` means "add note" on both tabs.** On Agents, `N` edits the tribe today. Move that to `,t`. You have no recorded use of `N` on Agents in 57 days.
2. **"Interrupt the agent" becomes "stop its monitor".** That is all `-i` does. When the agent is working, there is no monitor to stop, so the dialog should say when the agent will see the note.
3. **Fix two bugs in the dialog first.** It can lose a note, and it can stop the wrong monitor. I reproduced both.
4. **Never redirect a note silently.** Most members of a research swarm follow no bead. `N` on one should say so and point to the clan row.
5. **Leave out for now:** noting several marked agents at once, agents on other machines, and archived agents.

## Is it a good idea?

The usage counts on athena since October 28 say yes:

| What you did | Times | Days used |
| --- | --- | --- |
| `Enter` on an agent | 1,494 | 57 of 57 |
| `,x` kill and edit an agent | 436 | 54 |
| `sase bead note` command | 37 | 10 |
| `sase bead note -i` command | 2 | 1 (it shipped today) |
| `,k` hijack an agent | 17 | 9 |
| `N` add note, Beads pane | 0 | 0 |
| `N` edit tribe, Agents tab | 0 | 0 |

You work in the Agents tab, but you write notes with the command, never the dialog. The counts don't say why you used `,x`, but some of those were probably corrections that a note could have delivered without losing the agent's work.

It also fits the decision that a running agent follows its live bead (`decisions:live-bead-not-snapshot`). The note goes on the bead, so there is no second message channel.

These counts cover one machine, and keys the recorder doesn't recognize are lumped together. `N` is in its catalog for both tabs, so I trust those zeros.

## What already exists

- **The dialog** (`bead_note_modal.py`): text, `@path` attachments, attachment audience, and a "Stop `just check` now (8m so far)" checkbox on `Ctrl+R`. The checkbox is off by default and shows only when there is a monitor to stop.
- **The interrupt** (`bead/changes/interrupt.py`): the CLI and the dialog already share it, so requirement 1 needs no new interrupt logic.
- **The reply** (`bead/changes/outlook.py`): one sentence saying when the agent will see a note. Today it appears only after you save.

Two things are missing. The flow is tied to the Beads pane: it takes its project folder from that pane and refreshes only that pane. And an Agents-tab row doesn't always know its bead.

## Which key

| Option | For | Against |
| --- | --- | --- |
| **`N`, tribe moves to `,t`** | Same action and key on both tabs, like `y` for copy reference. `,t` is free and fits "tribe & tab". | Moves a default key |
| `b` for "bead" | Moves nothing | On Beads, `b` opens issue actions and `N` adds notes, so the same action gets two keys |
| `,n` | Moves nothing | Two keys for something you want quickly; it used to mean "go to Patch" |
| A choice in the `Enter` menu | Easy to find | `Enter` would stop opening a lone gate directly, and that is your most-used key |

**Pick `N`.** If you would rather not move the tribe key, use `b`. In that case, first block the Patch "rebase" action on the Agents tab. Today `b` reaches it there and acts on an unrelated Patch. `M`, `C`, and `Y` have the same problem, so I filed it separately as `sase-24d`.

The footer should show `N note` only on rows that have a bead. That replaces `N edit tribe`, which shows on nearly every agent row now.

## Which bead

| Selected row | Where the note goes |
| --- | --- |
| Agent or session | Its assigned bead |
| A turn, monitor, or gate inside a session | The session's bead |
| Epic clan | The epic bead. The dialog says that usually only the land agent reads it. |
| Swarm clan | The one bead its members are assigned |
| Swarm member with no bead | Nowhere: "`research.sase-24c.cdx` follows no bead. Select its clan to add a note to `sase-24c`." |
| Finished agent | Its bead, with a warning that the agent will not see the note |
| Agent on another machine | Not yet; the message names the `sase bead note` command to use |

I checked these rules against the newest 6,000 agent turns:

- **One bead per session is safe.** None of the 1,425 sessions with a bead had two.
- **Resolve by session, not by turn.** In 301 of those sessions, at least one turn records no bead.
- **Today's lookup misses the agents Bob tasks rely on.** Rows know a phase bead or guess from the agent's name. That matches the recorded bead for 2,696 of 2,729 turns. The 33 misses are swarm planners and leads such as `research.sase-24c.plan` (15), automatically named agents (14), and escalation agents (4).

The fix is one added field. `agent_meta.json` has `bead_id`, but the compact row data from `sase-core` drops it (`agent_scan/list/project.rs`). Add it there and to the TUI's `Agent`. This also fixes the `:` command line, which already looks for `agent.bead_id` and never finds it.

Use the same rule as the change tracker: `phase_bead_id`, then `bead_id`. Don't reuse `_agent_bead_id` in `agent_associated_plan.py`. It prefers an epic the agent launched, so the note would go to a different agent.

## The dialog

```text
╭───────────────── Add note · sase-23i ─────────────────╮
│            Return JSON from the exporter              │
│                                                       │
│ ◷ Its agent is waiting on a monitor (just check, 8m   │
│   so far) and will see this when that finishes.       │
│ ╭───────────────────────────────────────────────────╮ │
│ │ Stop. Use tests/fixtures/new.                     │ │
│ ╰───────────────────────────────────────────────────╯ │
│ [ ] Stop `just check` now (8m so far)          Ctrl+R │
│                                                       │
│ @path attaches a file · Tab completes                 │
│ Attachments: automatic                         Ctrl+T │
│                                                       │
│        [ Add note  Ctrl+S ]   [ Cancel  Esc ]         │
╰───────────────────────────────────────────────────────╯
```

**New: a delivery line above the text.** It uses the existing sentences, shown before you save. It answers "will this reach the agent?" in every state, not only when a monitor is running.

| The agent is | The line says it will see the note | Stop choice |
| --- | --- | --- |
| Waiting on a monitor | when the monitor finishes | Yes |
| Working | after its next `sase` command; `,k` hijacks it | No |
| Waiting for your answer | when it continues | No |
| Between turns | when its next turn starts | No |
| Finished | never (amber); `F` forks it | No |

**Ticking the box changes two things.** The line becomes "Stops `just check` now. The agent starts again with your note." The button becomes **Add note & stop**. The box stays off by default, even when you opened the dialog from the monitor's own row.

**Nothing jumps or blocks.** The dialog opens at once with space reserved for the line and the checkbox, then fills them from a background thread. The lookups took 1–6 ms warm and about 0.7 s the first time, so the line can refresh every few seconds while you type.

After you save, keep today's message, which matches the CLI reply.

## Two bugs to fix first

I reproduced both with this checkout's code, using stand-in workers and monitors.

**1. A quick second note is lost.** While the first note is still saving, a second note on the same bead is refused with "A bead-note proc is already running". The dialog has closed by then, so your text is gone. Your `sase bead note` commands averaged 8.8 seconds each, so this window is easy to hit. `Esc` and a failed save also discard the text.

*Fix:* keep the text as a draft for that bead until the note is saved. Queue a second note behind the first. If a save fails, reopen the dialog with the text.

**2. The checkbox can stop a different monitor.** The dialog looks up the monitor when it opens and again when you save, without comparing them. In my test it offered to stop `just check`, the agent moved on while I "typed", and saving stopped `deploy prod`.

*Fix:* remember the monitor's ID with the offer. If it has changed, save the note, stop nothing, and say what the agent is waiting on now.

There is a smaller gap too. The Beads pane looks for the monitor using its last loaded copy of the bead, so it can miss an agent that has just claimed it. Read the bead fresh when the dialog opens.

## Alternatives I rejected

- **Message the agent directly, without the bead.** This splits the scope across two places, which the live-bead decision already ruled out.
- **Let the checkbox stop a working agent too.** That throws away the turn's progress, needs hijack's workspace handling, and isn't what `-i` does. `,k` already covers it.
- **A new, smaller dialog for Agents.** Two dialogs would drift apart. Share one.
- **Do nothing and use `:`.** The command line can already run `sase bead note`. It is a fine stopgap, but you must quote the text, and it doesn't show when the agent will see it. I did not test `-i` there.

## Recommended solution

One plan with three phases. No feature flag is needed: each phase is complete by itself, and earlier key moves only needed an upgrade note.

1. **Make the shared flow safe (medium).** Move the note flow out of the Beads pane into a module that takes a bead, a project, and a refresh callback. Add drafts, queueing, the monitor ID check, and the fresh read. The Beads pane benefits right away.
2. **Add `N` to the Agents tab (medium).** Add `bead_id` to the `sase-core` row data and move sase's core revision pin. Add the row-to-bead rules and the `N` action, and move the tribe editor to `,t`. Update the footer, help, command palette, archive guard, and docs, including the TUI upgrade notes.
3. **Finish the dialog (small).** Add the bead title, the delivery line, the reserved space, and the button that changes with the checkbox.

Save the note through the same project folder the Beads pane uses, not the agent's own workspace, which can be released and reused while you type.

**Tests that matter most:**

- A second note sent during a slow save is stored, and a failed save reopens with the text.
- A monitor that changes while you type is left running.
- Each row type goes to the right bead, including a swarm planner and an unassigned swarm member.
- `N` does nothing while a prompt is open, and explains itself in the Archive.
- Screenshots of the working, monitoring, ticked, and finished states at 120 and 90 columns.

**Good follow-ups, not required:**

- Show **Saved / Shown / Read** beside notes in the Agents tab's BEAD section. The Beads pane has this, and "did it see my note?" is the next question you will ask.
- Offer "Add a note and restart instead" when you press `x` on a running monitor. `x` stops the monitor without restarting its agent. The kill dialog already offers "Hijack instead" the same way.

## Decision for you

**May the tribe editor move from `N` to `,t`?** I recommend yes. If not, use `b` for notes, and nothing else in this design changes.

## How sure I am

- **Measured on athena:** the usage counts, the bead matching, and the lookup times.
- **Reproduced:** both bugs, in memory, without the full app or a real monitor.
- **From reading the code only:** how rows on other machines behave. I did not check the `Services` tab for the stray `b`, `M`, `C`, and `Y` keys. On the Agents tab I pressed all four in an isolated app, and all four Patch actions ran.
- **Not tested:** the new layout. Nothing here has been prototyped.
