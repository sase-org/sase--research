# Which feature beads from the last 7 days are worth working?

> **Question:** Of the feature task beads that agents proposed in the last seven days,
> which are the most useful, and which should be worked first? This project's beads only.
>
> **Checked:** 2026-12-29, sase `6a93a0a226`, sase-bob `13843d7`.

## Short answer

Agents filed 13 feature beads. **Six are worth working, four can wait, and three can be
left alone.**

- **Start with sase-279**, the Bob dispatch tick. It is the best way to get the idle Mac
  under its CPU target, and its logs show a cheaper fix than the one the bead suggests.
- **Put sase-274 on the calendar for about January 4.** It is the second release made with
  the new process, and it cannot start today.
- Four of the 13 come from one piece of work, the idle CPU epic sase-26s.1. Work them one
  at a time and measure between them.

## Idle CPU: do sase-279 first

SASE used 72% of a core on the idle Mac, against a target of 60%. A bug fix that landed
today (sase-277) should remove up to 9 points. That still leaves about 63%.

![Idle CPU left after each fix, against the 60% target](useful_feature_beads_last_7_days_idle_cpu.png)

*Each bar assumes that a cost drops to zero, so these are best cases. Source: the
2026-12-29 sample in `docs/contribute/perf-runbook.md`.*

### The dispatch tick has one slow step

The bead suggests waking the tick only when a file changes. The Mac's own logs point
somewhere more specific.

![Median time of a dispatch tick that finds nothing, Dec 26 to Dec 29](useful_feature_beads_last_7_days_dispatch_tick.png)

- A tick that finds nothing took about 0.8 s until December 28, then about 8 s.
- In the bead's own 30-minute sample, checking for canceled tasks took 72% of the tick
  (7.1 s of 9.8 s, averaged over 26 ticks).
- That check returns at once when no Bob request is unfinished (`cancel.py:268` in
  sase-bob). So one unfinished request probably slows every tick. I did not prove this.

**What to tell the agent:** make the cancel check cheap first, then decide whether the file
trigger is still needed. sase-237 (a bug) covers the same tick when requests are in flight,
so plan the two together.

## The other beads I would work

- **sase-274: ship the second frozen-commit release.** Before 0.20.0, the last release on
  PyPI was from October 25. After a second release, the decision record lets you
  reconsider approving every publish by hand. It waits for a sase-core release that
  contains the pinned commit, and it should wait for the release tool fix in progress
  (sase-27v).
- **sase-25c: warn before a machine credential expires.** The link from athena to apollo
  was down for about 19 days and nobody noticed. The expiry date is already stored, and I
  confirmed that `sase doctor` never looks at it. The bead is sized large, but a doctor
  check plus a notification looks small to me.
- **sase-24u: name the agent that a cancel will stop.** Three ways to cancel a Bob task
  stop its agent without saying so first. The wording and the lookup already exist, so two
  of the three are display work. The third, Alt+[, needs a decision from you.
- **sase-27b: make triage and sidecar sync cheaper.** Together they use about 12% of a
  core. Triage averaged 17 s a run, and each pass skips about 840 beads.
- **sase-25k: split the notification gates page.** It is at exactly 6,000 of 6,000 allowed
  words, and 11 commits touched it in the last 30 days. Every addition now means cutting
  something else. It needs only your approval to split the page. sase-1rp asks for the same
  kind of split, so approve both together.

## What not to pick up

- **sase-236 is already done.** It asks for approved launches to start quickly. It was filed
  a few hours before this window, and commit `51d4d8e8c5` delivered it on December 25. The
  bead is still open and can probably be closed.
- **Bugs may matter more than any feature here.** Agents filed 58 bugs in the same week. In
  sase-27a, nearly all jobs on the Mac time out together for minutes at a time. I would
  explain that before starting sase-27d, because one suspect is the memory shortage that
  sase-27d is meant to ease.

## How I judged them

I ranked by how often the problem affects you, then by how strong the evidence is, then by
effort. None of the 13 has a +1 from another agent, so the order is my opinion.

I checked claims against the current code, this week's logs on the Mac, and PyPI. I did not
open bob-plugins, so sase-24u and sase-24j rest on what their beads say. I also did not check
athena's or apollo's logs.

## Ranked list

**Work these**

| Rank | Bead | What you get | Size | Start when |
| ---: | --- | --- | --- | --- |
| 1 | [sase-279][279] | Up to 12 points less idle CPU on the Mac | large | Now, together with sase-237 |
| 2 | [sase-274][274] | A repeatable weekly release | medium | About January 4, after sase-27v and a sase-core release |
| 3 | [sase-25c][25c] | A warning before a machine link dies | large | Now |
| 4 | [sase-24u][24u] | No surprise when a cancel stops an agent | medium | Now |
| 5 | [sase-27b][27b] | Up to 12 points less idle CPU | large | After sase-279 is measured |
| 6 | [sase-25k][25k] | Room to document gate changes | medium | When you approve the split |

**Later**

| Rank | Bead | Why it waits |
| ---: | --- | --- |
| 7 | [sase-23v][23v] | Turns on enforcement of bead changes. It is snoozed and comes back by itself on December 30 |
| 8 | [sase-27c][27c] | The TUI's own idle CPU. Nobody has profiled it, and today's sase-277 fix calls for a new sample first |
| 9 | [sase-24j][24j] | Editing a list item in place in Bob. Handy, but retyping works |
| 10 | [sase-27d][27d] | Up to 875 MiB of memory at stake, but it changes how routines are isolated. Explain sase-27a first |

**Leave alone for now**

| Bead | Why |
| --- | --- |
| [sase-23z][23z] | A how-to guide. Write it together with sase-1ro if you want either |
| [sase-23y][23y] | A question about GitHub issues, with no report of it causing trouble |
| [sase-23u][23u] | One more screenshot test for a page that unit tests already cover |

[279]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-279/README.md
[274]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-274/README.md
[25c]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-25c/README.md
[24u]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-24u/README.md
[27b]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-27b/README.md
[25k]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-25k/README.md
[23v]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-23v/README.md
[27c]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-27c/README.md
[24j]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-24j/README.md
[27d]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-27d/README.md
[23z]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-23z/README.md
[23y]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-23y/README.md
[23u]: https://github.com/sase-org/sase--beads/blob/main/pages/sase-23u/README.md
