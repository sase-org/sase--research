# How you use sase on athena and apollo

> **Research query:** What can you tell me about my usage of sase (on this machine and my
> apollo machine) from the `sase footprint` command?

_Measured 2026-12-12 with `sase footprint` on both machines (same sase version, same
catalog of 3,755 features). Live recording started Oct 27–28, so this covers about 46 days._

![Five headline numbers: 239 of 3,755 features used by you; about 500 TUI actions a day; the top 10 actions are 78% of what you do in the TUI; 24 plan reviews a day against 4 questions; 283 agent commands for every command under your name](fig0_tiles.png)

## Short answer

- **You run sase like an inbox.** You jump to a finished agent, deal with it, mark the rest
  read, and start the next one. Ten actions cover 78% of what you do in the TUI.
- **Your activity has shifted to apollo.** athena fell 85% from its November peak, and last
  week apollo was the busier machine.
- **The machines have different jobs.** You lean on athena to approve work and on apollo to
  read results.
- **You barely touch the CLI; your agents run on it.** They ran 364,926 commands in 46 days,
  about one every 11 seconds.
- **Act before Dec 26.** That day Footprint's deletion list jumps from 0 to about 2,600
  features. Some are features you use, hidden by a recording bug.

## You triage agents, all day

![Ranked bars of your ten most-used TUI actions, split by machine. Jump to the next finished agent leads with 2,735 uses, then expand an entry, mark all read, fold panels, and start an agent](fig2_top_actions.png)

- **Daily rhythm:** about 60 jumps to a finished agent, 45 presses of `space` to start one,
  and 24 plan reviews.
- **You keep updating:** "Update everything" runs 16 times a day. 85% of your 786 TUI
  launches carry the flag the TUI adds when it restarts itself after an update.
- **You use the keyboard:** the mouse triggered 0.5% of your named actions, and you opened
  the command palette 14 times in all.

## athena went quiet; apollo held steady

![Daily TUI actions on each machine. athena averaged 813 a day on Nov 7–13 and 119 a day on Dec 5–11. apollo averaged 145 and then 178](fig1_daily.png)

| Oct 27 – Dec 12                   |  athena |  apollo |
| --------------------------------- | ------: | ------: |
| Features you used                 |     219 |     181 |
| Your named TUI actions            |  14,374 |   8,260 |
| Plan reviews opened               |     842 |     262 |
| Hours with a TUI open             |   1,420 |   1,062 |
| Commands your agents ran          | 259,899 | 105,027 |
| Agent commands a day, Nov 7–13    |  13,781 |   1,769 |
| Agent commands a day, last 7 days |   1,499 |   2,085 |

Your agents followed the same curve as you. The TUI hours add up to more than 24 a day on
athena because sessions overlap, so they show how long it was open, not your attention.

## Two machines, two jobs

![apollo's share of selected actions against its 36% share overall. Opening artifact files is 88% apollo, filling in prompt inputs 72%, browsing saved prompts 59%. Plan review is 24% and copying 20%](fig4_machine_lean.png)

This isn't just athena's November burst. Counting only Nov 14 – Dec 11, when the machines were
even (50%), apollo still had 94% of artifact-file opens and only 36% of plan reviews.

## You live in the TUI; your agents live in the CLI

![Share of each surface's features used by you, only by agents or automation, or by nobody. You used 71 of 188 TUI views and 95 of 512 TUI actions, but 28 of 570 CLI commands; agents or automation alone used another 301 commands](fig3_who_uses_what.png)

- **Your CLI use is mostly `sase tui`.** That's 786 of the 1,288 commands under your name.
  Another 248 are `sudo` and `bead work` commands that the TUI can launch for you.
- **Agents waste few commands, and mostly in one place.** 3.8% of their commands are usage
  errors. In the last two weeks, 57% of those came from `sase bead show`, which refuses agents
  and points them to `bead read`, and from bare `sase bead`.

## What to do before Dec 26

Footprint only flags a feature after 60 days in its catalog. For most features that's Dec 26,
so the **"0 candidates" it shows today doesn't mean there is nothing to cut.** I ran the same
query with that date: 2,612 candidates on athena and 2,711 on apollo.

1. **Fix three measurement bugs.** I filed them, and they're ready to launch:
   - `sase-1x7`: copy keys picked in the Copy-as palette are never counted. You opened it 210
     times, yet 77 of 78 copy keys look unused.
   - `sase-1x9`: plan-dialog keys are filed under the wrong name.
   - `sase-1x8`: `sase footprint show <area>` says "No evidence" for areas you use.
2. **Import apollo's data into athena** with `sase footprint export`, then `import`. Don't
   expect much: in my test it cleared only 34 false candidates, because exports leave out CLI
   options and the current week.
3. **Review about 690 features, not 2,600.** Skip settings you never changed (897), CLI
   options (862), copy keys, automation, and macros. Start with TUI actions and dialogs.

`sase-1p8`, your snoozed go/no-go on Footprint itself, wakes a day later, on Dec 27. One data
point for it: you have opened Footprint on just two days, Oct 28 and today.

## How far to trust this

- **"You" is a guess for some rows.** Commands the TUI runs in your terminal count as yours. So
  does any macro in a prompt with no parent agent, including scheduled ones. That makes macro
  counts unreliable, so I don't report how often you use them.
- **68% of your raw TUI hits have no name.** They land in `tui:~other`. In the last 8 days of raw
  records, about two-thirds of those were Backspace in text boxes. I count only named actions.
- **Movement and scrolling keys are never recorded.** I also left out the leader key itself, so
  `, j` counts once.
- **Days differ slightly.** apollo counts days in UTC and athena in Eastern time.

<details>
<summary>Method</summary>

- `sase footprint list` (map, hot, agent-only, friction, coverage, and cold lenses), `show`, and
  `status` on both machines, with the default 60-day window (Oct 14 – Dec 12).
- The hot lens stops at 50 rows, so I read full counts from each machine's ledger, read-only.
  They match the command's own totals on both machines (219 and 181 features for you, 745 and
  609 for agents).
- The 239 features are the union of both machines: 161 on both, 58 only on athena, 20 only on
  apollo. They include 10 settings you override.
- The Dec 26 counts assume usage stays as it is now. I tested the import on a throwaway copy of
  athena's ledger, so neither real ledger changed.
- Agent command counts leave out 19,066 calls to commands outside the catalog, almost all of
  them help requests.
- Figures: `figures.py`, drawn from `footprint_data.json`.

</details>
