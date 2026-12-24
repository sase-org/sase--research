# Adding a bead note from the Agents tab

> **Research query:** What is the best way to allow adding a note to the bead attached to a node from the "Agents" tab, with the ability to choose to interrupt the agent using the same logic as the `sase bead note` command's `-i` option? Find the best keymap and UX, and make the feature intuitive, reliable, and beautiful. Critique the plan in general (is this a good idea, or would you take a different approach?), clearly call out any justified adjustments to the requirements, and end with a recommended solution.

![Design proposal infographic: select an agent, press comma then n, and write the note. A mock Add note dialog for sase-23i shows the delivery line, an unticked stop box, and the Add note and Cancel buttons, above short panels on which bead is used, what can stop, and safe saves.](agents_tab_bead_notes_infographic.png)

## Bottom line

**[Build it](#recommended-solution).** On the Agents tab, select a row, press **`,n`**, type, and press **`Ctrl+S`**. This opens the Add note dialog that the Beads pane already has, including its choice to stop the agent's monitor.

The interrupt already exists and needs no new logic. The real work is in three places: [finding the right bead for a row](#which-bead-gets-the-note), [fixing bugs in the dialog](#bugs-to-fix-first), and [making the dialog say what will happen](#the-dialog).

All four reports say to build it. You work in the Agents tab all day, yet you have written your 37 recorded notes from the command line and none from the Beads pane. A note also corrects an agent without throwing away its work, which `,x` and `,k` can do.

## Changes to your requirements

1. **"Interrupt the agent" becomes "stop its monitor".** That is all `sase bead note -i` does. It cannot break into a working model turn; `,k` (hijack) does that. [The dialog must say so](#the-delivery-line), or the missing choice will look like a bug.
2. **Fix the dialog's bugs as part of this work.** It can [drop a note, and it can stop the wrong monitor](#bugs-to-fix-first). A faster entry point makes both more likely.
3. **"The bead attached to the node" means the bead the agent is assigned.** It does not mean a bead the agent read, created or launched. A note on one of those reaches a different agent.
4. **Left out of the first version:** [archived agents, agents on other machines](#open-questions-with-defaults), and one note for several marked agents.

## Which key opens it

Use **`,n`**. The reports split three ways: `,n` (cdx, grk), `N` (cld) and `b` (gem).

| Key | For | Against |
| --- | --- | --- |
| **`,n`** | Free. Sits beside `,k` and `,x`, the other ways to correct an agent. Moves nothing. | Two keys |
| `N` | Same key as the Beads pane | Takes `N` from the tribe editor |
| `b` | One key | On Beads, `b` opens issue actions. On Agents today it starts a rebase of an unrelated Patch (`sase-24d`). |

**Your own usage settles it.** You pressed the leader key 5,659 times in 57 days, about 100 times a day, so a leader chord costs you little. The case for `N` is matching the Beads pane, but you have no recorded use of `N` there, so there is no habit to match.

### Where the key works and appears

- **Make `,n` work on the Beads pane too.** This is my addition. It gives one chord for "add bead note" in both places, and `N` keeps working there. Drop it if it adds more than a small branch.
- **Show `n bead note` in the footer after `,`,** only when the row has a bead. `,k` works this way. Leave it out of the normal footer, which shows no leader chords today.
- **Add it to `?` help and the command palette.**
- `,n` meant "go to Patch" until September 22, so update that line in the upgrade notes.

## Which bead gets the note

| Selected row | Bead |
| --- | --- |
| Agent, session, or any turn inside a session (including monitor and gate turns) | The session's assigned bead |
| Clan whose members share one bead, such as a research swarm | That bead |
| Epic clan | The epic bead, which its land agent reads |
| Swarm member with no bead | None. Say: "`research.sase-24c.cdx` follows no bead. Select its clan to add a note to `sase-24c`." |
| Finished agent | Its bead, with a warning that the agent will not see the note |
| Archived or remote agent | None. Explain why; for a remote agent, name the `sase bead note` command. |
| Several marked rows | The highlighted row only |

**Rule:** use `phase_bead_id`, then `bead_id`, from any turn in the session. For old rows with neither, use the bead in the agent's name. The interrupt code uses the same first two fields. [The session-lookup diagram](#figure-session-bead) traces the proposed order: every turn is checked for a phase bead, then an assigned bead, before an old row's name is used.

<div id="figure-session-bead">

```mermaid
---
title: "Which bead would a session note reach?"
accTitle: "Proposed lookup for an agent session"
accDescr: "Check all turns for a phase bead, then a bead. For old rows, use the name if possible. An epic the agent launched does not establish assignment."
config:
  flowchart:
    rankSpacing: 15
    nodeSpacing: 14
    wrappingWidth: 230
---
flowchart TD
  SESSION["`**Proposed lookup**<br/>Check all session turns`"]
  PHASE{{"`**Any phase_bead_id?**`"}}
  BEAD{{"`**Any bead_id?**`"}}
  LEGACY{{"`**Old name contains bead?**`"}}
  USEPHASE["`**Target**<br/>Phase bead`"]
  USEBEAD["`**Target**<br/>Assigned bead`"]
  USENAME["`**Target**<br/>Bead in name`"]
  NONE["`**No assignment**<br/>Skip launched epics`"]
  SESSION -.-> PHASE
  PHASE -.->|Yes| USEPHASE
  PHASE -.->|No| BEAD
  BEAD -.->|Yes| USEBEAD
  BEAD -.->|No| LEGACY
  LEGACY -.->|Yes| USENAME
  LEGACY -.->|No| NONE
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class SESSION,NONE muted
  class PHASE,BEAD,LEGACY decision
  class USEPHASE,USEBEAD,USENAME outcome
  class SESSION,NONE,PHASE,BEAD,LEGACY,USEPHASE,USEBEAD,USENAME proposed
```

_SASE would check the whole session because a turn can omit its bead and a launched epic can belong to another agent._

</div>

### Three disputes settled by checking

- **Never fall back to `epic_bead_id`,** as grk and gem propose. SASE also writes that field onto planners after they *launch* an epic, so the note would go to the epic's land agent instead. Of the 37 turns I found with only that field, 24 were not the epic's land agent. The other 13 were old land agents, whose names already give the epic. Newer land agents record the epic as their own `bead_id`.
- **Look across the whole session.** cdx looks only at the selected turn, which can miss the bead. In my sample of 370 sessions with a bead, 63 had a turn that records none, and no session had two different beads. cld found the same pattern in 1,425 sessions. That also makes grk's chooser unnecessary.
- **`sase-core` does need a small change,** despite gem's "zero changes". The compact row data drops `bead_id` (`agent_scan/list/project.rs:117`). gem cites a different record. Add the optional field there, in the Python row type and on the TUI's `Agent`, then move `sase-core-revision.txt`. Unknown fields are already ignored, so old and new versions can mix.

cdx's alternative reads the agent's file in the background and avoids the core change. The field is better because the footer needs the answer at once, for every row.

## The dialog

```text
╭──────────────────────────────────────────────────────────────────────╮
│                        Add note · ◆ sase-23i                         │
│                    Return JSON from the exporter                     │
│ ╭──────────────────────────────────────────────────────────────────╮ │
│ │ Stop. Use tests/fixtures/new instead.                            │ │
│ │                                                                  │ │
│ ╰──────────────────────────────────────────────────────────────────╯ │
│ @path attaches a file · Tab completes · @@ types a plain @           │
│ Attachments: automatic                                        Ctrl+T │
│                                                                      │
│ ◷ sase-23i sees this when its monitor finishes.                      │
│ [ ] Stop `just check` now (8m so far)                         Ctrl+R │
│                                                                      │
│             [   Add note  Ctrl+S   ]   [ Cancel  Esc ]               │
╰──────────────────────────────────────────────────────────────────────╯
```

### The delivery line

**Add one line that says who will read the note, and when.** SASE already works this out, but shows it only after you save. Naming the agent also exposes a bead that has moved to someone else, whose monitor is the one that would stop.

| State | Line | Stop choice |
| --- | --- | --- |
| Waiting on a monitor | `<agent>` sees this when its monitor finishes. | Yes |
| Working | `<agent>` sees this after its next sase command. | No |
| Waiting for you | `<agent>` sees this when you answer it. | No |
| Between turns | `<agent>` sees this when its next turn starts. | No |
| Finished | `<agent>` has finished and will not see this. | No |
| No agent | No agent is working on this bead. | No |

Put this wording beside the existing sentences in `bead/changes/outlook.py`, and keep its "SASE is not tracking what it reads" case.

### Stopping the monitor

**Ticking the box changes three things:** the line becomes "Stops the monitor and restarts `<agent>`.", the line and box turn amber, and the button reads **Add note & stop**. The box always starts off, even on a monitor row. [The monitor-stop diagram](#figure-monitor-choice) follows the proposed choice from its default of off to the save, where a ticked box stops only the monitor that was offered.

<div id="figure-monitor-choice">

```mermaid
---
title: "When would a note stop a monitor?"
accTitle: "Proposed stop checks for a note"
accDescr: "The stop box starts off. If selected, the dialog warns of a restart. If the offered monitor has changed at save, the note saves without a stop."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 22
    wrappingWidth: 228
---
flowchart TD
  OFFER["`**Proposed dialog**<br/>Remember the offered monitor’s ID`"]
  CHECK{{"`**Stop box checked?**`"}}
  KEEP["`**Add note**<br/>Let the monitor finish`"]
  WARN["`**Add note & stop**<br/>Show the restart warning`"]
  MATCH{{"`**Same monitor at save?**`"}}
  STOP["`**Save and stop**<br/>Restart the agent`"]
  CHANGED["`**Save the note**<br/>Report that nothing stopped`"]
  OFFER -.-> CHECK
  CHECK -.->|No, the default| KEEP
  CHECK -.->|Yes| WARN
  WARN -.-> MATCH
  MATCH -.->|Yes| STOP
  MATCH -.->|No, monitor changed| CHANGED
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OFFER,KEEP focus
  class CHECK,MATCH,WARN decision
  class STOP,CHANGED outcome
  class OFFER,KEEP,CHECK,MATCH,WARN,STOP,CHANGED proposed
```

_If the monitor changes before you save, the dialog would save the note and report that it stopped nothing._

</div>

### Visual fixes

- **The box looks ticked when it is off.** It draws an `X` either way and changes only the colour. The "off" `X` has a contrast of 1.4 to 1. Use `[ ]` and `[✓]`.
- **Hint text is as bright as your note.** Mute it, and right-align the key names.
- **Reserve both status lines from the start** so the buttons never move while the lookup runs. In my test the first lookup took about 0.65 s and later ones about 2 ms, so run it in the background.
- **Keep it to 21 rows.** To fit the new lines at 80×24, the hint must be one line, and an error must replace the hint. Below 24 rows, shrink the editor and remove the padding. Today the Save button is cut off at 65×20.

I built a throwaway prototype of this layout. It fit at 120×40, 80×24 and 65×20 in five states, and the buttons did not move when the box was ticked. Shorten long agent names in the middle; at 65 columns the prototype cut the sentence off instead.

## Bugs to fix first

| Bug | Evidence | Fix |
| --- | --- | --- |
| **A quick second note is lost.** While the first one saves, SASE refuses the second, and the dialog has already closed. Your notes take 8.8 s on average to save. | Reproduced by cld and me | Let each note save separately; the store's write lock already makes them take turns. Keep the text as a draft for that bead until it is saved, and reopen the dialog if saving fails. |
| **The box can stop a different monitor** if the agent moves on while you type. | Reproduced by cdx and cld | Remember the offered monitor's ID. If it has changed, save the note, stop nothing, and say so. |
| **A hidden tick still counts.** If the dialog reopens with the box ticked and you save before the lookup returns, the stop is requested while the box is invisible. | Reproduced by cdx and me | When restoring a tick, hold Save until the lookup returns. |
| **`Ctrl+T` does nothing over the Agents tab.** Its action is allowed only on the Beads pane. | Reproduced by cdx; I confirmed the check in code | Make it an action of the dialog itself. |
| **The new note can take 30 to 60 s to appear** in the Agents tab. | Cache lifetimes in code | Drop that bead's cached entries after saving. |

One known limit stays: a process that leaves the monitor's process group can survive the stop (`sase-23x`). The command line has the same limit, so it should not block this.

## Alternatives I rejected

- **Message the agent directly.** This splits its instructions across two places, which `decisions:live-bead-not-snapshot` already ruled out.
- **Let the box stop a working agent too.** That is a hijack, and `,k` already handles its risks.
- **Put it on `Enter`.** `Enter` would stop opening a lone gate directly, and you use it about 26 times a day.
- **Build a smaller dialog for Agents.** The two would drift apart.

## Recommended solution

One epic with three phases. No feature flag: nothing existing is removed.

1. **Make the note flow shared and safe (medium).** Move it out of the Beads pane into a module that takes a project, a bead and a refresh callback. Read the bead fresh when the dialog opens. [Fix the bugs above](#bugs-to-fix-first). Save through the project's own bead store, never the agent's workspace, which can be reused while you type.
2. **Add `,n` (medium).** Add the `bead_id` row field in `sase-core`, [the row rules](#which-bead-gets-the-note), [the key, the leader footer, help, palette](#where-the-key-works-and-appears), Archive guard and docs.
3. **Improve the dialog (small).** Add the title, [the delivery line](#the-delivery-line), [the amber stop state](#stopping-the-monitor) and [the compact layout](#visual-fixes).

[The shared-save diagram](#figure-shared-note-save) shows how either pane would open the same dialog, which would read the bead afresh and reopen with the draft if saving failed.

<div id="figure-shared-note-save">

```mermaid
---
title: "How would either pane save a note?"
accTitle: "Proposed shared note flow"
accDescr: "Either pane opens the same dialog. It reads the bead fresh and saves through the project's bead store. A failed save reopens the draft. A successful one clears cached entries for the bead."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 26
    wrappingWidth: 246
---
flowchart TD
  AGENTS["`**Agents tab**<br/>Press comma, then n`"]
  BEADS["`**Beads pane**<br/>Press N`"]
  DIALOG["`**Proposed shared dialog**<br/>Read the bead afresh`"]
  STORE["`**Project’s bead store**<br/>Save the note`"]
  RETRY["`**Draft retained**<br/>Reopen the dialog`"]
  CLEAR["`**Note saved**<br/>Clear this bead’s cache`"]
  DIALOG -.->|Ctrl+S| STORE
  STORE -.->|Write fails| RETRY
  STORE -.->|Write succeeds| CLEAR
  AGENTS -.->|Open| DIALOG
  BEADS -.->|Open| DIALOG
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class AGENTS,BEADS,DIALOG,STORE focus
  class RETRY risk
  class CLEAR outcome
  class AGENTS,BEADS,DIALOG,STORE,RETRY,CLEAR proposed
```

_Either pane would save through the project’s bead store and keep your draft if the write fails._

</div>

Phases 2 and 3 can run side by side after phase 1.

### Tests that matter most

- A second note sent during a slow save is stored, and a failed save reopens with its text.
- A monitor that changes while you type keeps running.
- Each row type reaches the right bead, including a swarm planner, a monitor turn, and a planner that launched an epic.
- `,n` works before the Beads pane has ever been opened, and does nothing while a prompt has focus.
- `,,` reopens a blank dialog for the current row and never repeats the text or the stop.
- Screenshots cover the ticked, unticked, working and finished states at 120×40 and 80×24.

### Good follow-up

Show **Saved / Shown / Read** beside notes in the Agents tab, as the Beads pane does. "Did it see my note?" is the next question you will ask.

## Open questions with defaults

| Question | Default |
| --- | --- |
| Is `,n` [the right key](#which-key-opens-it)? | Yes. It is configurable, so changing your mind later is cheap. |
| Allow notes on archived agents? (gem and grk say yes) | No. The Archive is read-only today, and a finished agent will not read the note. |
| Allow notes on agents on other machines? (gem and grk say yes) | Not yet. Nobody tested how those rows behave. |
| Does `Esc` keep what you typed? | Yes, as a draft for that bead until SASE restarts. Never restore the stop choice with it. |

## How sure I am

- **Measured on athena:** key usage, how sessions map to beads, lookup times, contrast and layout fit. Usage covers one machine, and the recorder lumps unrecognized keys together.
- **Smaller sample than cld's:** I checked 1,076 agent turns; cld checked 6,000. Both agree.
- **Not tested:** the finished feature, and stopping a real monitor from the Agents tab. The prototype checked layout only.

### Sources

Consolidated report · 2026-12-23 · bead `sase-24c`

Four independent reports in this folder (`__cdx`, `__cld`, `__grk`, `__gem`) plus my own checks against sase `5325477262` and sase-core `a6d7a306`.
