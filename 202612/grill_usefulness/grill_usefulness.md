# Is `#grill` worth it? One week of plan reviews

> **Research query:** Review the SASE agent sessions from the last week that used the
> `#grill` macro, and analyze how useful it is.

![Four figures for the week: 36 of 36 reviews changed the plan, 62 of 327 notes fixed something wrong, a median 32% of the approved plan's words came from the reviewer, and each review added a median 8.5 minutes](grill_usefulness_glance.png)

## Bottom line

**Yes. Keep `#grill` on every task that gets a plan.** For about 8 minutes per plan, it
finds real mistakes that would otherwise reach the coder.

- **It finds real problems.** 29 of the 36 reviews fixed at least one thing that was
  wrong in the plan. I retested three of the reviewers' technical claims, and all three
  were true.
- **The fixes get built.** I traced 10 reviewer edits into the landed code. All 10 were
  there.
- **It is often the only full second read.** All 35 plans were approved the first time. In
  28 of the 34 I could check, approval came sooner than a full read would take at 240
  words a minute.
- **What I can't show:** that grilled plans end up with fewer bugs. The week has no fair
  comparison group.

## What the reviewer catches

`#grill` hands a finished plan to a second model, GPT-6.3 Astra by default. It edits the
plan, records what it changed in `grill_notes`, and proposes the plan for approval. All 35
plans were written by Opus.

![Bar chart of 327 notes: 123 filled a gap, 77 strengthened a test, 62 fixed something wrong, 44 fixed the process, 21 narrowed the scope](grill_usefulness_kinds.png)

Five catches that I followed from the reviewer's note to the landed code:

| Plan | What the draft got wrong or missed | Where the fix landed |
| --- | --- | --- |
| `bob-cli-189` | The install repair ran `cargo clean` with the compiler wrapper still on. If the wrapper is broken, the repair fails too. I got the same exit code, 101, and 0 with the wrapper off. | bob-cli `3cb1463a` |
| `bob-cli-1aw` | A zero-minute session ending at 13:15 would push a late start from 13:10 to 13:15. | bob-cli `e013df26` |
| `dev-4w` | Machines that failed to report were left out, so a partial total looked like the whole fleet. | bob-mac-capture `bd7e3b80` |
| `dev-4p` | 11.995 of 12 could round up and mark a machine full when it isn't. | bob-mac-capture `02962796` |
| `bob-cli-1ak` | The new syntax check could have run plugin code without any test noticing. | bob-plugins `c0f05ee8` |

The edits are not cosmetic. In the typical plan, about a third of the approved words were
new since the planner's draft, and the plan grew 15%.

![Bar chart of the share of each approved plan's words that came from the reviewer, for 29 plans, from 57% down to 9%, with a median of 32%](grill_usefulness_rewrite.png)

## What it costs

![Bar chart of median minutes per stage: planner 12, grill reviewer 7.6, waiting for approval 2.3, coder 47](grill_usefulness_time.png)

- **Time:** a median 8.5 minutes across all 35 plans, and 5.6 hours for the whole week. In
  single-plan sessions, that is about 11% of the agents' working time.
- **Tokens:** a median 14,000 output tokens per review, against 46,000 for the planner.
  Both reread about 4 million cached tokens.
- **Your effort:** one word in the prompt.

## Where it falls short

- **It never says a plan is fine.** No review came back empty, so a note count tells you
  nothing about how good the plan was.
- **The important notes are buried.** A review leaves 9 notes on average, and about 1 in 5
  fixes something wrong. They aren't ranked, and I found nothing in the SASE code that
  shows them on the approval screen.
- **It doesn't judge looks.** The `dev-4w` plan was grilled and built. About three hours
  after it launched, you asked for the same indicator to "look much nicer"
  (`bob-cli-1br`).
- **The reviewer can be wrong.** Only one plan got two reviewers. The second, Gemini,
  replaced a cleanup check that Astra had just added, because it missed many finished
  runs. That second review took 13 minutes.

## What I would change

1. **Keep it on for every planned task.** You already do this for most of them. Of the 43
   tasks you sent straight to a planner that reached approval this week, 35 were grilled.
   Small plans cost less too: the shortest one took 3 minutes.
2. **Rank the notes.** In the `grill` macro, after `(`[]` if nothing)`, add:

   > Put the most important first, and start each with `wrong:`, `gap:`, `test:` or
   > `polish:`.

3. **Show the `wrong:` notes on the approval screen.** That is where they could change your
   decision. This needs a SASE change. The
   [December 23 report](../grill_reviewer_notes_and_model_chain/grill_reviewer_notes_and_model_chain.md)
   suggested it too.
4. **Use two reviewers only when a mistake is hard to undo,** such as deleting files,
   renaming things everywhere, or changing live machines:
   `#grill:codex/gpt-6.3-astra,gemini-4-neon-xhigh`. One session is thin evidence, so
   treat this as a trial.
5. **Measure what gets through.** Have the coder record a `plan_misses` list of what the
   plan got wrong, with and without `#grill`. After a few weeks, that would answer the
   question this report can't.

## How sure I am

| Claim | Confidence | Why |
| --- | --- | --- |
| Reviews find real mistakes | High | Three claims retested, 10 edits traced to code |
| The cost is small | High | Measured from run records |
| About 1 in 5 notes fixes something wrong | Medium | I sorted all 327 notes alone, by their text |
| Fewer bugs reach you | Unknown | No fair comparison, and most of this code is days old |

- **Sessions:** 39 launched with `#grill` between 15:25 on December 24 and 15:25 on
  December 31 (New York time). 35 were reviewed. One found its work already done, two were
  stopped before they started, and one was still running.
- **Retested claims:** `cargo clean` failing with a broken wrapper, a plan title losing its
  ending `##` when read as YAML, and 11.995 being stored slightly low.
- **Traced edits:** I picked edits with text I could search for, so they are not a random
  sample. For several others the search was too vague to tell either way.
- **Missed bugs:** I searched the week's beads for bugs that a grilled plan should have
  prevented and found none. Most linked bugs were older problems that the agents ran into.
- **Why not compare with ungrilled plans?** 28 other plans reached approval that week, but
  most came from research swarms or were follow-up plans that finish an epic.
- **Plan edits:** I rebuilt the planner's draft from the reviewer's session log. Six of the
  35 drafts could not be rebuilt reliably.

<details>
<summary>All 35 sessions</summary>

"Wrong" counts the notes that fixed something wrong. "Rewritten" is the share of the
approved plan's words that came from the reviewer. "Approval" is the time from the plan
being submitted to your answer. Private repos are not named.

| Session | Started | Kind | Notes | Wrong | Rewritten | Review (min) | Approval (min) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| `bob-cli-16i` | Dec 25 | Single plan | 8 | 0 | 27% | 8 | 1 |
| `bob-cli-16k` | Dec 25 | Epic | 12 | 3 | 44% | 15 | 2 |
| `bob-cli-17w` | Dec 26 | Single plan | 9 | 0 | 36% | 13 | 1 |
| `dev-29` | Dec 26 | Epic | 13 | 3 | 36% | 13 | 3 |
| `bob-cli-189` | Dec 27 | Single plan | 7 | 3 | 37% | 8 | 4 |
| `bob-cli-18v` | Dec 27 | Single plan | 8 | 1 | 27% | 8 | 4 |
| private-1 | Dec 27 | Epic | 11 | 0 | 32% | 7 | 1 |
| private-2 | Dec 27 | Single plan | 10 | 1 | 21% | 7 | 1 |
| `dev-2v` | Dec 27 | Single plan | 8 | 2 | 54% | 12 | 2 |
| `bob-cli-192` | Dec 27 | Single plan | 7 | 2 | 14% | 4 | 12 |
| `bob-cli-19i` | Dec 28 | Epic | 10 | 2 | 23% | 12 | 21 |
| `bob-cli-19o` | Dec 28 | Epic | 9 | 1 | n/a | 18 | 1 |
| private-3 | Dec 28 | Single plan | 12 | 4 | 14% | 9 | 317 |
| private-4 | Dec 29 | Single plan | 8 | 2 | 26% | 6 | 11 |
| private-5 | Dec 29 | Single plan | 13 | 1 | 33% | 7 | 7 |
| private-6 | Dec 29 | Single plan | 8 | 1 | 49% | 10 | 2 |
| private-7 | Dec 29 | Epic | 10 | 1 | n/a | 18 | 4 |
| `bob-cli-1a4` | Dec 29 | Single plan | 10 | 0 | 49% | 13 | 12 |
| private-8 | Dec 29 | Single plan | 11 | 5 | n/a | 22 | 8 |
| `bob-cli-1ag` | Dec 29 | Single plan | 17 | 4 | 21% | 7 | 8 |
| `bob-cli-1ak` | Dec 29 | Single plan | 4 | 0 | 9% | 3 | 5 |
| `bob-cli-1am` | Dec 29 | Single plan | 8 | 1 | 24% | 7 | 7 |
| `bob-cli-1al` | Dec 29 | Single plan | 9 | 1 | 47% | 11 | 1 |
| `bob-cli-1aq` | Dec 29 | Epic | 12 | 3 | 32% | 11 | 14 |
| `bob-cli-1au` | Dec 29 | Epic | 11 | 2 | 26% | 8 | 2 |
| `bob-cli-1av` | Dec 29 | Single plan | 8 | 0 | n/a | 8 | 0 |
| `bob-cli-1aw` | Dec 29 | Single plan | 8 | 1 | 57% | 12 | 6 |
| `dev-4p` | Dec 30 | Single plan | 9 | 2 | 20% | 4 | 2 |
| `bob-cli-1b7` | Dec 30 | Single plan | 6 | 1 | 16% | 5 | 2 |
| `sase-29q` | Dec 30 | Single plan | 9 | 3 | 45% | 8 | 1 |
| `bob-cli-1ba` | Dec 30 | Single plan | 6 | 2 | n/a | 5 | 2 |
| `dev-4w` | Dec 31 | Single plan | 6 | 0 | n/a | 7 | 1 |
| `bob-cli-1bp` | Dec 31 | Single plan | 11 | 5 | 52% | 13 | 5 |
| `bob-cli-1br` | Dec 31 | Single plan | 7 | 1 | 36% | 6 | 2 |
| `dev-4z` | Dec 31 | Single plan | 12 | 4 | 29% | 9 | 1 |

</details>
