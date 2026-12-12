# Cue cards for "Why SASE is NOT ready": one visible note per record, and how to write the section

> **Research query:** Add one or more new note bullets to each record in the
> `not_ready` section of `~/bob/sase_blog_zettel.md` that consolidate that record's other
> notes (fold/anchor heading, carry and fold links, recommended changes), then tag the
> other notes `#hide`, the way the Conclusion records were done. Include general guidance
> on writing the "Why SASE is NOT ready?" section.

_Measured 2026-12-12 on apollo at sase `79ade3e406`. Independent report by `cld`._

## Short answer

- **The six bullets are [below](#the-six-bullets), ready to paste.** One per record, in
  the Conclusion format. I have **not** written them to your vault: four researchers are
  answering this request, and four sets of notes would be worse than none. I applied
  them to a throwaway copy instead. The track went from 17 visible notes to 6, with 23
  hidden, and `bob records check` and `bob albums check` both passed with zero errors.
- **The section has a hole.** All six records are about the state of your code. None
  answers what the heading asks: should I install this? The opener has to say that SASE
  is alpha, has about one user, hasn't had a security audit, and runs every agent CLI
  with permission prompts turned off. I put that on the first card.
- **Your strongest line is one you haven't written down.** You capped the size of files,
  never the number of features. `toobig_split` works, yet `src/` is 4.2× bigger than in
  mid-July.
- **Four things in the current notes shouldn't reach the post as written.** They're
  listed in [What to correct](#what-to-correct).

## How to write the section

### Answer the reader first, then confess

Write 400–550 words in two beats with a short opener, in the order your draft already
links them.

| Part | Words | What it does | Records |
| --- | ---: | --- | --- |
| Opener | 40–60 | Tells the reader plainly not to depend on SASE, and why | (none; on the Too Complex card) |
| Beat 1: too complex | 150–200 | One cause, one number, one thing you deleted | Too Complex ← Breadth, Delete |
| Beat 2: slop | 200–280 | Four kinds, one caught example each, then what still gets through | AI Slop ← Mentors, Fighting Slop |

In the draft, swap the two AI Slop folds so Mentors comes first. It's one of the four
examples, and Fighting Slop is the ending.

### Be specific instead of sorry

- **Give every weakness a second half:** what it taught you, what you deleted, or what
  still isn't solved. Persuasion research points the same way. In Allen's 1991
  meta-analysis, messages that raised a weakness and answered it beat one-sided ones,
  while messages that raised it and moved on did worse. (I read summaries, not the full
  paper.)
- **Use one number per beat.** The intro already spent the big totals. A ratio ("4× since
  mid-July") is new information; "4.2 million lines" again is not.
- **Keep to one joke per beat.** The best candidate is true: you built a tool to find
  features you don't use, and you've opened it on two days.
- **Don't promise a cleanup.** The Conclusion says your time is moving to a job search,
  so a roadmap here would contradict it. End on something you already did.

Gas Town is a useful contrast, since §1 already compares the two. Its launch post warned
readers off too, but the warning about the code was "I've never seen the code, and I never
care to." Yours can name exactly what's wrong, which is the more convincing version.

### Don't repeat the neighbors

The end of the post changed on Dec 11–12, after these notes were written.

| Topic | Who owns it now | What §4 does |
| --- | --- | --- |
| Commit and line totals, "~1 user" | Intro | Uses only the growth ratio |
| "Monorepo problems", factories that outgrow you | §6 | Gives the lived example, without the word "monorepo" |
| "SASE still isn't jelly" | §7 | Explains why, so §7 doesn't have to |
| "It likely never will be" ready | Nobody; it was cut from §7 | Says it once, or it goes unsaid |
| "Every memory wrong way possible" joke | §3.2 | Pays it off with the deletion story |
| No evals | §3.1 | Nothing |
| Beads that launch agents | §5 | Names bead triage in one clause |

**One conflict to settle in §1.** "Optimal Experience, Not Optimal Performance" says SASE
"explicitly chooses code quality." Later, this section says SASE's own code is
full of slop. Say in §1 that this is what SASE is built to give *other* projects, or a
commenter will line the two up for you.

### Decide these before you start

1. **Will you say SASE may never be ready?** I'd say it once, as the section's last line
   or in the opener. It's honest, and nothing else in the post says it anymore.
2. **Does the "strong model as architect" idea go in?** I'd leave it out, or make it one
   closing question without naming a model, since a model name will date quickly.
3. **Does the rename or rewrite tease go here?** Your Recursive card says to use it in
   either the Conclusion or this opener, and the current Conclusion doesn't have it. I'd
   skip it.
4. **Which prompt-debt example?** The dictation one is funny and documented, but it
   happened in your notes, not in SASE's code. If you have one from a code review, use
   that.

### How to get it written

Write it the way you wrote the Conclusion: your own rough version first, then a round of
agent suggestions you annotate, then a friend's proofread. Start with Mentors or the
deletion story, since both already have a beginning and an end, and leave the opener for
last. Type it or say it, whichever you like.

## The six bullets

These are in beat order. The track page sorts them alphabetically, so each card says
which beat it belongs to. Text below is exactly what I tested.

### SASE is Too Complex

`sase_is_too_complex` · anchor, beat 1

```markdown
⚓ Anchor · Not-ready beat 1 of 2, the section opener · Carries: [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]], [[sase_blog_zettel/delete_stuff|Delete Stuff]]. — **Job:** answer the heading for someone about to install SASE, then own the biggest cause. **Open with** the warning no other card holds: SASE is alpha, has about one user, hasn't had a security audit, and runs agents with permission prompts off. **Then say:** you capped the size of files, never the number of features. `toobig_split` worked (a file in `src/` rarely stays over 700 lines for a day), yet `src/` is about 4× bigger than in mid-July. **Change the claim:** drop "up-front"; this repo had a line limit on its second day. What it lacked was a rule for saying no to a feature. **Decide first:** (1) say SASE may never be ready? The Conclusion no longer does. (2) Does your 2026-11-18 idea, a strong model as architect, get one closing question? **Skip:** the intro's totals, "monorepo" (§6 owns it), and any cleanup roadmap. ~180–250 words, folds included. [VERIFY on publish: both `src/` numbers, audit status, permission flags.]
```

### Breadth and Depth

`breadth_and_depth` · fold, beat 1

```markdown
📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, the cause, 1–2 sentences right after the file-size proof — **Job:** explain how one person ends up with this much software. **Say:** you built breadth-first, adding whatever you needed that week, and with agents a little attention is enough to get a whole subsystem. **Change the claim:** "but a little attention" → "and a little attention" (it's the cause, not a contrast); "a long ways" → "a long way". **One number, if you want it:** SASE has 570 CLI commands, and in 46 days neither you nor your agents ran 241 of them. Don't use the older "824 of 3,732" from the hidden notes. **Skip:** selling the breadth; §1 and §3 already do. [VERIFY on publish: re-run `sase footprint` on athena and apollo.]
```

### Delete Stuff

`delete_stuff` · fold, beat 1

```markdown
📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, its last 2–3 sentences — **Job:** end the complexity beat on something you already did, not a promise. **Say:** in late May you built a system for recalling past agent sessions, and about three weeks later you deleted it: one commit, about 20,000 lines. An earlier one, which added memories to a prompt when a keyword matched, lasted seven weeks. **Change the claim:** drop agent hijacking (you asked for a different example, and §3.3 presents it as a feature). Suggested: "I should delete before I build. SASE has already built and deleted two systems for recalling memories automatically, and more features deserve the same fate." **Skip:** "corpus", "dynamic memory", and naming what goes next. Memory's "every wrong way possible" joke (§3.2) sets this story up, so tell it only here. [VERIFY on publish: commits `37973b8b3f`, `e8c2f14bb6`.]
```

### AI Slop

`ai_slop` · anchor, beat 2

```markdown
⚓ Anchor · Not-ready beat 2 of 2 · Carries: [[sase_blog_zettel/mentors|Mentors]], [[sase_blog_zettel/fighting_slop|Fighting Slop]]. — **Job:** show that you can spot slop in your own code. **Say:** one sentence on what you mean by AI slop (your 2026-06-16 note asked for a definition), then one caught example of each kind. (1) **Needless backward compatibility:** two generations of an importer for other machines' agent history, deleted in September with no users left. (2) **Unused features:** Mentors, the longest of the four. (3) **Duplicated logic:** 13 hand-written versions of `is_relative_to`, which Python already ships. (4) **Prompt debt:** define it, since readers won't know the term (yours: alignment that degrades through bad prompting or bad code review). Candidate: one July report said you must dictate this post, and later reports kept repeating it. **Change the claim:** name the kinds: "I've noticed four kinds of AI slop (backward-compatibility cruft, unused features, duplicated logic, and prompt debt), and SASE has fallen victim to every one of them." **Skip:** complexity (beat 1 owns it) and other people's slop. ~200–280 words, folds included. [VERIFY on publish: the 13.]
```

### Mentors

`mentors` · fold, beat 2

```markdown
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, the unused-features example, 2–3 sentences — **Job:** the post's one "don't use this" warning. **Say:** what Mentors are in half a sentence (background agents that review a commit and leave comments you accept or reject), that they're fully built, and that you don't use or recommend them. Then why: noise. An agent fixes every nit a reviewer raises, so each one costs another commit and another review. That point is Addy Osmani's, so credit [[ref/blogs/solving_code_review_at_anthropic#^h-dcac62073a6d|How the Claude Code team does code review]]. You deleted your last mentor profiles in August 2026. **Change the claim:** today's reads like an ad. Suggested: "Mentors are SASE's automated code reviewers. They're fully built, and I don't recommend them." **One number, if you want it:** about 6,300 lines of source, zero profiles configured. **Also fix:** the docs still have a how-to guide for Mentors with no warning. **Skip:** how profiles work. [VERIFY on publish: still zero profiles and runs.]
```

### Fighting Slop

`fighting_slop` · fold, beat 2

```markdown
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, its closing 2–3 sentences, handing off to Future Work — **Job:** answer "so what are you doing about it?" without sounding like it's handled. **Say:** match each tool to the slop it catches: feature flags give old code paths a removal date; `symvision` fails the check on dead functions; bead triage (your 2026-12-04 note) is where agents report stale instructions. Then admit the gap: nothing you've built catches duplicated logic. **Change the claim:** cut `toobig_split` (beat 1 owns it), and don't credit `sase footprint` yet: its first list of unused features isn't due until Dec 26. You've also opened it on only two days, which is a good joke at your own expense. Suggested: "Feature flags, a custom linter, and bead triage each catch one kind of slop. Nothing I've built catches duplicated logic." **Skip:** how beads work (§3.4 and §5 own that). [VERIFY on publish: whether Footprint has led to a deletion.]
```

## What to correct

Four things in the existing notes and claims would be wrong or risky in print.

1. **"824 of 3,732 surfaces used" is out of date.** It's in the hidden note on Too
   Complex. Today's catalog has 3,755 features: you used 239 in 46 days, agents or
   automation alone used 850, and nobody used 2,666. Even those undercount your TUI use,
   because a key-recording bug was only fixed today. CLI commands are the safer number:
   570 exist, and neither you nor your agents ran 241 of them on athena or apollo.
2. **You did have a complexity policy up front.** This repo got a 1,000-line file limit
   and an unused-code linter on its second day (2026-02-15), and a file-splitting
   workflow on 2026-02-27. The truer failure is that you never had a rule for features.
   Suggested claim: *"My biggest failure in building SASE was never deciding how it would
   say no to a new feature. I limited the size of every file, and the `toobig_split`
   routine still enforces that, but the number of features kept growing."*
3. **Footprint hasn't helped fight slop yet.** Its first list of unused features isn't
   due until Dec 26, and whether to keep Footprint at all is a question snoozed until
   Dec 27.
4. **The Mentors explanation borrows Addy Osmani's wording.** The existing proposed claim
   reuses "another commit and another round of review" without credit. Quote it or link
   it. The point that it matches your own experience is yours.

The Mentors docs need a fix too. `docs/guides/get-automated-code-review.md` walks readers
through setting them up, with no warning. A reader who clicks from "I don't recommend
them" to that guide will be confused.

## The evidence, checked today

| Claim on a card | What I found | Caveat |
| --- | --- | --- |
| `src/` is about 4× bigger | 379,025 Python lines in 1,798 files on Jul 13 → 1,592,857 in 6,841 files today (4.2×) | `wc -l`, so comments and blanks count; excludes tests and Rust |
| A file rarely stays over 700 lines for a day | None over on 8 of 9 days sampled since Nov 1. This morning 4 files were over, the longest 1,085 lines; all were split within hours | A sample, not every commit |
| Permission prompts are off | All seven provider pages show the bypass flag | Muse has an opt-in sandbox |
| No security audit | Your audit task in `sase_pre_blog` is still blocked; the repo has no security policy | Reword if you do the audit |
| Memory recall: three weeks, about 20,000 lines | Code landed May 26, removed Jun 15 in `37973b8b3f`: 20,653 lines deleted, 14,566 of them source | The decision record calls this system "smaller"; it was the bigger deletion |
| Keyword memory: seven weeks | Apr 12 → May 31, `e8c2f14bb6`: 2,437 lines deleted | |
| Importer deleted in September | `decisions:agents-sync-publish-only`; the main commit deleted 15,439 lines | |
| 13 versions of `is_relative_to` | Defined in 13 files; 10 match Python's built-in, 3 differ slightly; 38 other lines already use the built-in | Exact copies are only about 0.3% of `src/`, so don't call duplication widespread |
| Mentors unused | Zero profiles, no output folder; 6,267 source lines and 4,543 test lines | I didn't repeat the Dec 8 check of agent records |
| Flags get removed | 79 flags created, 72 closed, 7 live | |
| Stale instructions get reported | 63 `memory` beads, 32 closed | 454 task beads of all types are waiting for triage, so don't call the backlog handled |

**A spare number for beat 1:** 1,191 of the 7,458 commits since Jul 13 (16%) came from the
file-splitting agents. About one commit in six exists to keep files short.

## Applying the bullets

1. Check that the six records haven't changed since this report. If they have, re-read
   the new notes before hiding anything.
2. Add each bullet with `bob records update sase_blog_zettel <record> -n '<bullet>'`, and
   preview with `-d` first. Bob signs the note with the name of the agent that runs it.
   The bullets contain backticks and apostrophes, so pass each one as a single argument
   from a script rather than pasting it into a shell.
3. Add ` #hide` to the end of each older top-level note. Sub-bullets hide with their
   parent. That's 17 notes:

   | Record | Notes to hide | Hidden after |
   | --- | ---: | ---: |
   | `ai_slop` | 4 | 5 |
   | `breadth_and_depth` | 1 | 2 |
   | `delete_stuff` | 2 | 3 |
   | `fighting_slop` | 2 | 3 |
   | `mentors` | 5 | 6 |
   | `sase_is_too_complex` | 3 | 4 |

4. Run `bob albums sync`, then `bob records check` and `bob albums check`. The track should
   say "23 hidden notes" and show six bullets.

**Three of the 17 are notes you wrote yourself:** the slop categories, "Mention bead
triage!", and the architect question. Each one is carried into a card, so nothing is lost
by hiding it.

**Leave the `claim:` fields alone** until you approve the new wording. The cards carry the
suggestions.

### Small fixes outside the records

- **Heading:** "Why SASE is still NOT ready?" isn't a question. Drop the question mark, or
  use "Why isn't SASE ready?" to match §6's heading.
- **Album schema:** the Anchor description in `sase_blog_zettel.md` still says "dictate it
  in the spine." Change it to "write it." That line is the prompt debt this section
  describes.
- **Draft links:** swap Mentors above Fighting Slop in `sase_blog_contents.md`.

### Older notes of yours that no record carries

From `sase_blog.md`, in case you want them here:

- "Create list of limitations!" (2026-06-07). The opener now does this job.
- "Mention that the agents tab is the buggiest part of the TUI!" (2026-06-18). It would
  make a good specific detail in the opener, if it's still true six months later.

## Sources

- **Vault** (read-only): the six `not_ready` records, the five Conclusion records,
  `sase_blog_contents.md`, `sase_blog.md`, `sase_blog_v1_draft.md`, `sase_pre_blog.md`.
- **Earlier research:** `202612/sase_blog_conclusion_cue_cards` (the format),
  `202612/sase_footprint_two_machines` (usage counts),
  `202612/sase_blog_zettel_anchor_fold_triage`, `202612/sase_blog_next_steps`, and
  `202612/why_agents_say_dictate`.
- **SASE:** git history, provider docs, and the bead store at `79ade3e406`;
  `decisions:corpus-before-mechanism` and `decisions:agents-sync-publish-only`.
- **Web:**
  [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/)
  (Addy Osmani, 2026-10-15, read through your highlights);
  [a mirror of "Welcome to Gas Town"](https://drss.io/feed/npub1na2ppcvpx7m7dg4d2rqelpq4xdj9z40cxu3avh4qcdq8dtupdcmqahmfge/welcome-to-gas-town)
  (Steve Yegge; check the quote against the Medium original before using it);
  [Allen 1991 on one- and two-sided messages](https://typeset.io/pdf/meta-analysis-comparing-the-persuasiveness-of-one-sided-and-5eu4zgv7mi.pdf)
  (search summary only).
