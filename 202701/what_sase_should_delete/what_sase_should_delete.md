# What SASE should delete: a critique of `sase_delete_things`

> **Research query:** Critique and flesh out the `sase_delete_things` project: what do you agree with, what do you
> disagree with, and what major open questions or concerns remain? Also, what other functionality, mainly user-facing,
> should probably go too?

![Infographic titled "What SASE should delete": 91% of Bryan's recorded use came from just 20 of 517 TUI actions, another 97 accounted for 9%, and the remaining 400 had no recorded use. Delete: start with %repeat and the two eval_* macros, then retire automatic Patch review, goals, and the Files and Agent panes. Protect: agent navigation, gate approvals, launch, kill and refresh, plus agent hijack. Check first: how Bryan monitors agents before retiring remote machines, and tracking for Plans and Research. Every new feature should name what it replaces.](what_sase_should_delete_infographic.png)

## Bottom line

- **Agree:** delete `%repeat`, goals, remote machines, and the Files and Agent panes. See
  [your seven tasks](#your-seven-tasks).
- **Disagree:** keep [agent hijack](#agent-hijack). Do not remove "ALL" unused [macros](#macros). Do not review
  Footprint's 1,400 rows one by one.
- **Biggest addition:** everything that reviews Patches automatically, which is mentors, Patch hooks and review
  comments. The last hook ran on Aug 12, but the scheduler still looks for more around the clock. It tops the list of
  [what else should go](#what-else-should-go).
- **Biggest concern:** your queue is still adding what this project removes. Task groups and named `%auto` profiles are
  both in Next. See [the queued work that conflicts](#queued-work-that-conflicts).
- **Start with** `%repeat` and the two `eval_*` macros. They are small and unused. The rest is in the
  [suggested order](#suggested-order).

Four [questions only you can answer](#questions-only-you-can-answer) are still open.

## How you use the TUI

![Grid of 517 TUI actions: 20 account for 91 percent of use, 97 for the other 9 percent, and 400 had no use by Bryan](what_sase_should_delete__final-actions.png)

**Takeaway:** the list is too short. Those 20 actions are mostly moving through finished agents, approving gates,
launching, killing and refreshing. That is the product to protect.

## Your seven tasks

| Task | Verdict | What I would change |
| --- | --- | --- |
| Remove `%repeat` | **Delete now** | I found none in 14,841 saved prompts since July. Its `STOP` variable goes too. |
| Obsolete goals | **Delete** | No goals exist on any machine. Drop "in favor of Bob": other people will not have Bob. Supersede `decisions:goal-ledger` and `decisions:goals-host-binds` in the same change. |
| Delete remote machines | **Delete, as its own epic** | Keep the mobile gateway, because Obsidian is paired with it on all three machines. Move the SSH helpers out first, because `sase sudo` and `sase screenshot` use them. |
| Artifacts sub-tabs | **Delete Files and Agent now** | Say "delete the Files pane" in the task. It is behind a beta flag, and normal flag removal would turn it on for good. Plans and Research are question 2 in [the questions below](#questions-only-you-can-answer). |
| Remove ALL unused macros | **Use a named list** | See [Macros](#macros). |
| First Footprint review | **Review features, not rows** | Use the tables here as the review. 59% of the rows are single command options. |
| Delete agent hijack | **Cancel** | You used it on 11 days, last on Dec 27. Bead interrupts only stop a monitor, not a running model. Reboot and bead cancel both import its code. |

### Agent hijack

Your hunch about hijack is half right. You press kill-and-edit 34 times as often (687 to 20), so hijack is a niche tool.
It is just not a replaceable one yet.

## What else should go

![Timeline of the last time each feature was used: keep and narrow features reach late December, and every delete feature stops by Nov 19 or has no use](what_sase_should_delete__final-last-use.png)

**Takeaway:** the delete group is safe to plan around. The narrow group needs
[one step first](#narrow-first-then-delete).

Ordered by how strongly I would push. Line counts are Python source only and approximate.

| Delete | Why | Lines |
| --- | --- | ---: |
| **Automatic Patch review:** mentors, hooks, fix-hook, review comments | No Patch record on any machine has a mentor or comment entry. Your own blog notes say you do not recommend mentors, yet a public guide still teaches them. Keep the check that notices merged PRs. | 14,900 |
| **Memory panel** | Used on one day since Nov 3. `sase_better_config` plans to move it. Delete it instead. | 19,000 |
| **Agent and Patch revert**, plus `sase restore` | No use by you. `git revert` and reopening the PR cover it. | 4,000 |
| **Snippets panel** | One key press. Keep "save as snippet", which you used on 13 days. | 4,000 |
| **`sase tmux-agent`** and **`sase repro`** | No use by you on any machine. | 6,300 |
| **Routine and bead editors** in the TUI | None of their dialogs opened since recording began. Keep adding bead notes. | 2,800 |
| **Saved queries** and **saved agent groups** | No saved query opened since recording began. The saved files show one group made by hand, on Jul 12. | 1,500 |
| **`%hide`, `%tab`** and the tribe dialog | `%hide` was last typed on Sep 13, and the other two show no use. Keep tribe tags, which automation still sets. | not sized |

### Narrow first then delete

- **The `:` console.** Two reports wanted it gone, but they only saw apollo. You opened it 13 times on athena. Since
  November its history holds two commands: `init -a` and `bead show`. Ship the planned Show Bead key, then delete the
  console.
- **Statistics tab.** You used it on 5 days, last on Dec 23. Keep `sase stats`, and decide on the tab after the
  Footprint review.
- **`sase migrate`.** Its help calls it temporary, but its epic (`sase-x7`) is still open. Close that first.

### Macros

- **Delete now:** `eval_ifs_loops` and `eval_parallel`.
- **Delete with [Patch review](#what-else-should-go):** `mentor`, `make_mentor_changes` and `fix_hook`.
- **Delete from your config:** 21 of the 25 personal macros in the
  [cld report's list](what_sase_should_delete__cld.md#the-macro-lists).
- **Keep the other four:** `codex`, `m_opus_codex`, `m_opus_sonnet` and `m_swarm`. The last three are the swarm-block
  shortcuts you were pointed to on Jan 1, and two of them use `codex`.
- **Keep `split_file`.** Your `toobig_split` routine still names it.

### Do not cut these on your usage alone

- **Editor support, the Qwen and OpenCode adapters, and the GitHub PR and issue mirror.** They serve other users, or
  Footprint cannot see their use.
- **`sase agent hold`.** Agents use it, even though nobody types `%hold`.
- **Sunset flags that are not due.** One report would retire all seven now. Five come due on Jan 10 and 11, one on
  Feb 10 and one on Mar 31.

## Concerns

1. **You are adding while deleting.** See [the table below](#queued-work-that-conflicts).
2. **It will not make SASE small.** Everything I would delete comes to about 85,000 Python lines. December alone added a
   net 178,000. Delete for clarity, and add a rule for new features: each new panel, directive or store names what it
   replaces.
3. **The finish line is vague.** "Delete all of the unused SASE things" never ends. Try "every row in this report is
   deleted or marked keep".
4. **Footprint misleads in both directions.** It counts the Files pane at every start and drops every Plans and Research
   open. It also counts keys that did nothing: you pressed save-group 12 times, and no dialog ever opened.

### Queued work that conflicts

These queued tasks pull against the project:

| Queued work | Problem | My call |
| --- | --- | --- |
| `sase#^task-groups` (Next) | The same kind of separate store as goals, which ended up empty | Hold until you can name three groups you would create today |
| `sase#^named-auto-profiles` (Next) | `%auto` is in 3 of your 637 saved December prompts on athena and apollo | Drop it, as your Dec 30 answer also advised |
| `sase#^vcs-tab` | A new top tab split from one you visited 40 times in 60 days | Cancel |
| `sase_remote`, `sase_goals` | 12 blocked tasks for features you are deleting | Close them with the deletion |

## Questions only you can answer

1. **Do you watch apollo's agents from athena?** Athena is the only machine with a remote enrolled, and looking leaves no
   record. If you do, decide what replaces it before the epic starts. Deleting also leaves two parts of
   `^replace-remote-machines` undone: one machine owning all notifications, and the jump to the right tmux tab.
2. **Do you browse Plans or Research in the Artifacts tab?** I lean toward your three-pane version. You opened files from
   an agent 419 times, against 40 visits to the whole Artifacts tab. Fix the counter, wait two weeks, then cut them if
   the count stays near zero.
3. **Which agents do you reveal with the `.` key?** You pressed it on 9 days, so I would not delete hidden agents yet.
4. **Can a feature nobody uses skip the sunset flag?** I say yes. The flag exists to give callers time to move, and these
   have none. A clear error message is enough.

## Suggested order

1. **Today:** `%repeat`, the two `eval_*` macros and the 21 personal [macros](#macros). Cancel the hijack task, and edit
   the four [conflicting queue items](#queued-work-that-conflicts).
2. **Before the blog post:** automatic Patch review, goals, and the Files and Agent panes. A reader could otherwise try
   them.
3. **One small task each:** revert, `tmux-agent`, `repro`, snippets, the editors, saved queries and groups.
4. **One epic each:** remote machines, then the Memory panel.
5. **After that:** one feature a week.

## How far to trust this

- **Checked by me:** usage and goals on all three machines, saved prompts, Patch records, line counts, and the code that
  depends on hijack and the SSH helpers.
- **"Used" means recorded as you** from Nov 3 to Jan 1, unless a date says otherwise. Live recording began on Oct 28, and
  prompt history starts on Jul 6. Some keys were counted correctly only from Dec 13.
- **Three of the four reports counted keys and commands only on apollo.** Where athena disagreed, I used athena.
- **Size estimates differ** because some reports add tests and Rust. Hijack is 20,000 lines or 54,000, depending on what
  you count.
- **Not checked:** use by anyone else, and whether Patch review can be removed without touching other scheduler jobs.

### Sources

_Lead report for `sase-2bb` · 2027-01-01 · sase at `b941cbebc3`. Merges four independent reports with my own check of
usage on athena, apollo and hypnos. It replaces the [interim highlights](../sase_delete_things_highlights.md)._

- The four reports: [cdx](what_sase_should_delete__cdx.md), [cld](what_sase_should_delete__cld.md),
  [grk](what_sase_should_delete__grk.md) and [gem](what_sase_should_delete__gem.md)
- Read-only data on each machine: Footprint ledgers, prompt history, project files, console history, saved agent groups
  and paired gateway devices
- Vault notes: `sase_delete_things`, `sase`, `sase_remote`, `sase_goals`, `sase_blog_zettel/mentors`
- Code: `src/sase/reboot/`, `src/sase/agent/bead_stop/`, `src/sase/monitor/interrupt.py`, `src/sase/sudo/`,
  `src/sase/screenshot/remote.py`, `src/sase/default_config.yml`
