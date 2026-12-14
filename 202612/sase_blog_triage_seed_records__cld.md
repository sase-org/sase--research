# Triage the last two seed zettels: both fold, and one quote needs fixing

> **Research query:** Work the `^triage-seed-records` task in `sase_blog_v1_draft.md`:
> pick a placement and an anchor/fold role for each 🌱 Seed record in the
> `sase_blog_zettel` album, set every frontmatter field the record needs, and add one
> excellent note bullet to each record that changes. Do the supporting research, then plan
> the changes.

_Researched 2026-12-14. The live vault was only read. The plan was tested on a throwaway
copy._

## Bottom line

Only **two** of the 76 records are still seeds, and both should be **📎 Fold**.

| | `teach_to_learn_quote` | `sase_v2_rewrite` |
| --- | --- | --- |
| **Status** | `to_write` | `to_write` |
| **Section** | `intro` (unchanged) | `not_ready` (unchanged) |
| **Role** | `fold` | `fold` |
| **Host** | **leave unset** (the intro has no anchor) | `[[sase_blog_zettel/ai_slop]]` |
| **Placement** | end the intro on humility: you're sharing what you're still learning, not teaching as an expert | close on your honest verdict, not a promise: you'd sooner rewrite SASE than dig the slop out |
| **Order** | last in the intro (bob writes `30`) | last under AI Slop, after Mentors (bob writes `30`) |
| **Claim** | **fix the quote:** Bach wrote "You teach best", not "We teach best" | keep as is |

Two findings matter beyond the fields:

1. **The seed misquotes Richard Bach.** The line is "You teach best what you most need to
   learn."
2. **The rewrite seed needs a catch, or it fights the rest of the post.** A rewrite fixes
   the code, not the missing policy for saying no to features. Without that sentence, the
   post blames a habit and then prescribes a rewrite.

The end state is 0 seeds, 68 to write, 5 placed, and 3 cut. On the copy, the records and
album checks came back with 0 errors and 0 warnings.

## Seed 1: Teach to Learn Quote

**Verdict: 📎 Fold, the last 1–2 sentences of the intro.** It's a quote plus a
disclaimer, so it can't carry a 100–300 word beat. You asked for it in the intro
(`^we-teach-best`), which rules out Later and Cut.

**Why no host.** In this album a fold may go without a host only in a section with no active
anchor, and the intro is that section. I tried the two wrong answers on the copy:

- Setting the host to SWEs Build the Software Factory is refused, because it "isn't an
  anchor".
- Making the quote an anchor is accepted, but then the other two intro folds each get a
  "fold with no host" warning.

**Why last.** The claim says "the topics discussed in this post", and the intro has to name
those topics first. The master factory definition (order 20) does that. The quote then hands
off to "What is SASE?".

### The quote, checked

| Source | Wording |
| --- | --- |
| [Wikiquote](https://en.wikiquote.org/wiki/Richard_Bach), under _Illusions_ (1977) | "You teach best what you most need to learn." |
| Burkeman, _Four Thousand Weeks_, p. 33, per [one reader's notes](https://planspace.org/20250921-four_thousand_weeks_by_burkeman/) | "You teach best what you most need to learn." |
| Same passage in [two](https://highlights.melanie-richards.com/book/four-thousand-weeks/) [other](https://chengnie.com/notes/four-thousand-weeks) readers' notes | "You teach best what you most need to learn." |
| The seed's claim | "We teach best what we most need to learn." |

- I didn't see a page of either book, but four separate transcriptions agree. One loose
  [plain-text copy](https://www.cs.cornell.edu/info/people/sharma/illusions.txt) drops the
  word "most". Your audiobook settles it if you want to be certain.
- Burkeman introduces the line with: "I wrote this book for myself, as much as for anyone
  else, putting my faith in the words of the author Richard Bach." Avoid that setup in the
  post, or credit him for it. It's the sentence you'd be most likely to echo by accident.
- The seed also opens with a curly quote and closes with a straight one. The new claim fixes
  that.

### One change to suggest, not make

"I do not claim to be an expert on **any** of the topics" is too broad. Later, the
post argues that building the software factory may be the only job left, and the Conclusion
asks for an introduction to a company that needs help building one. A full
disclaimer up front weakens both. This keeps the humility and loses the damage:

> I'm not an expert on building software factories, and I'm not sure anyone is yet. But as
> Richard Bach once wrote, "You teach best what you most need to learn."

That's your call, so the plan puts it in the note and leaves the rest of the claim alone.

## Seed 2: SASE v2 Rewrite

**Verdict: 📎 Fold → AI Slop, the last 2–3 sentences of the section.**

| Option | Verdict | Why |
| --- | --- | --- |
| **Fold → AI Slop, last** | ✅ **Pick** | Your own note says "legacy cruft" means AI Slop, so the reader needs the four kinds first. It also ends the section on a verdict instead of on Mentors. |
| Fold → SASE is Too Complex | ❌ | Slop hasn't been introduced yet. It would also land on Delete Stuff, whose job is to end on "something you already did, not a promise". You highlighted that line today. |
| Anchor, a third beat | ❌ | It passes one of the playbook's four anchor tests (a skeptic would push back) and needs two. Nothing folds into it, and the post doesn't depend on it. The schema says to choose Fold when torn. |
| Later or Cut | ❌ | You added it today, on purpose, for this section. |

It also sets up the next section, which already says SASE is for "building the next SASE".
An older note on Recursive SASE Improvement says to tease a rewrite in one place only. This
becomes that place.

### Does the evidence support the claim?

**Partly. It supports "digging isn't keeping up". It doesn't show that a rewrite would be
easier.**

I measured `*.py` in the sase repo at `534c897997`, tests included:

| | Lines |
| --- | ---: |
| Added since 2026-02-14 | 5,509,219 |
| Deleted since 2026-02-14 | 2,022,113 |
| Size on 2026-03-01 | 108,296 |
| Size on 2026-07-01 | 671,884 |
| Size on 2026-10-01 | 2,599,785 |
| Size on 2026-12-14 | 3,487,123 |

- **It has grown every month.** Since July, agents have added about three lines for every
  one they deleted.
- **The two big cleanups the section brags about are small next to that.** Removing episode
  recall (20,653 lines) and the old importer (15,439 lines) comes to about 1% of today's
  Python.
- **What this doesn't prove:** most of that growth is new features, so it points at the
  habit more than at how hard cleanup is. Code that moved between files counts as both added
  and deleted, so true deletions are lower.

### What a skeptic will say

- **"Never rewrite from scratch."** Joel Spolsky called it
  ["the single worst strategic mistake that any software company can make"](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/)
  (2000), for two reasons. You hand years to your competitors, and you throw away bug fixes
  hidden in ugly code. With ~1 user, the first barely applies. The second still does.
- **"Agents changed that."** A
  [2026-10-14 InfoWorld column](https://www.infoworld.com/article/4234581/its-time-to-rewrite-all-that-old-code.html)
  says exactly this, and goes as far as calling it irresponsible not to rewrite. It's an
  opinion piece with no data.
- **"Agents didn't make it easy."** LaunchDarkly
  [rewrote 66,000 lines of React with agents](https://launchdarkly.com/blog/building-a-software-factory-on-our-scariest-code/).
  They planned six weeks and missed it. What saved them was using the old code as the spec.
  SASE's Python is about 50 times that size.
- **"You'll just build it again."** An engineer quoted by
  [HackerNoon](https://hackernoon.com/modernizing-ai-written-codebases-without-a-rewrite)
  says a rewrite "turns a mess people understand into something nice nobody does yet". This
  is the objection that lands, because the section has just said the root cause is a missing
  policy. Better that the post says it first.

### Three lines it must not cross

1. **No roadmap.** The Conclusion says time, money, and tokens are running out, and that SASE
   isn't being wound down. On 2026-12-11 "shape v2" was removed from that record because it
   "implies a roadmap the time budget contradicts". So the prose should skip "v2", dates, and
   plans. The record's title can stay.
2. **No claim of a past rewrite.** Your 2026-12-12 comment: "SASE has never built a v2 of
   itself from scratch."
3. **No second warning.** SASE is Too Complex already says SASE isn't ready.

How it could sound, as an illustration only:

> Honestly, if I were choosing today, I'd rewrite SASE before I'd try to dig all of this out.
> I know you're [never supposed to do that](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/),
> but I only have about one user to lose. The real risk is ending up right back here,
> because a rewrite would give me clean code, not a way to say no.

## The plan

Five steps, two records. No schema, prose, or task edits.

1. **Check that nothing moved.** The vault is live: the album schema and the draft both
   changed while I was working. Run `git -C ~/bob status --short`, then
   `bob records show zettel <stem>` for both seeds. If Bryan has already set a field or
   added a note, keep it and adjust.
2. **Save the two cards below** to `teach.note` and `rewrite.note`, exactly as written. Pass
   each one as a single `-n` argument. bob adds the date and the agent's signature.
3. **Preview, then apply.** Add `-d` to each `update` to preview it. Run each `reorder`
   after its `update`, because `--last` needs the role and host in place.

   ```bash
   bob records update zettel teach_to_learn_quote \
     -s 'claim=I do not claim to be an expert on any of the topics discussed in this post but, as Richard Bach once wrote, “You teach best what you most need to learn.”' \
     -s status=to_write -s role=fold \
     -s "placement=end the intro on humility: you're sharing what you're still learning, not teaching as an expert" \
     -n "$(cat teach.note)"
   bob records reorder zettel teach_to_learn_quote --last

   bob records update zettel sase_v2_rewrite \
     -s status=to_write -s role=fold -s 'host=[[sase_blog_zettel/ai_slop]]' \
     -s "placement=close on your honest verdict, not a promise: you'd sooner rewrite SASE than dig the slop out" \
     -n "$(cat rewrite.note)"
   bob records reorder zettel sase_v2_rewrite --last
   ```

4. **Sync and check.** Run `bob albums sync`, `bob records check zettel`, and
   `bob albums check`. Expect 0 errors, 0 warnings, and the existing info line about beats
   with no placement (14 now). `bob prose cues sase_blog_contents` should show the quote last
   in the intro and the rewrite last under AI Slop.
5. **Leave the rest alone.** Don't push; vault sync does that. Don't hide Bryan's own notes
   on the two records. Let Bryan close `^triage-seed-records`.

### Card for `teach_to_learn_quote`

```text
📎 Fold → intro of [[sase_blog_contents]] · its last 1–2 sentences, right before What is SASE? · no host, because the intro has no anchor — **Job:** end the intro on humility: you're sharing what you're still learning, not teaching as an expert.
  - **Say:** you're not an expert on this, then the quote. Keep it last, because "the topics discussed in this post" only means something once the intro has named them.
  - **Quote it exactly:** "You teach best what you most need to learn." It's "You", not "We"; the claim above is now fixed. The line comes from Richard Bach's novel _Illusions_ (1977).
  - **Credit:** one footnote with both books: Bach's _Illusions_, found through Oliver Burkeman's [[ref/books/four_thousand_weeks|Four Thousand Weeks]] (your 2026-12-11 note).
  - **Recommended change:** narrow the disclaimer. "Not an expert on any of the topics" undercuts the Conclusion, where you ask for an introduction to a company that needs help building its software factory. Try: "I'm not an expert on building software factories, and I'm not sure anyone is yet. But as Richard Bach once wrote, “You teach best what you most need to learn.”"
  - **Skip:** "I wrote this as much for myself as for you" (Burkeman introduces the quote that way), a second confession (the pride paragraph already has one), and "SASE isn't ready" ([[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] says it).
```

### Card for `sase_v2_rewrite`

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, the 2–3 sentences that now end the section, right after [[sase_blog_zettel/mentors|Mentors]] — **Job:** close on your honest verdict: you'd sooner rewrite SASE than dig the slop out. It's an opinion, not a promise.
  - **Say:** you have been digging, and it isn't keeping up. SASE's Python has grown every month since February: about 5.5 million lines added and 2 million deleted. If you were choosing today, you'd start over. The next section picks that up with "building the next SASE".
  - **What readers can steal:** a rewrite fixes the code, not the habit. Without a way to say no to a feature, the next SASE grows the same slop. This brings back the failure [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] opened with.
  - **Expect the objection:** Joel Spolsky called rewriting from scratch [the "single worst strategic mistake"](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/) a software company can make. Half of his case is the market you'd hand to competitors, and you have ~1 user. The other half still counts: old code is full of bug fixes you'd have to find again. One clause is plenty.
  - **Skip:** "v2", a date, or a plan (the Conclusion says you're low on time, money, and tokens, and that you aren't winding SASE down). Don't claim a rewrite would be faster either; nobody has measured that. And don't hint that SASE has been rewritten before (your 2026-12-12 comment says it never has).
  - **Length:** 2–3 sentences, ~40–70 words. **[VERIFY on publish]:** the line counts. They cover `*.py` in the sase repo, tests included, from its first commit (2026-02-14) to `534c897997` (2026-12-14). Code that moved between files counts as both added and deleted.
```

### Left alone on purpose

- **`mentors`.** Its visible card still says it ends the section. The new card says it now
  comes right before the end, and the generated page shows the order, so a second bullet
  would be clutter. If the lead disagrees, add one line to `mentors`; don't edit the old card.
- **`ai_slop`.** Its "Carries" list won't name the new fold. The host field is the real
  list, and the generated page shows the fold under it. Expect the beat to run ~50 words
  over its 200–280 target.
- **The word "cruft" in the claim.** AI Slop uses "cruft" for just one of its four kinds. If
  the sentence survives into the prose, "slop" is clearer.

## Questions for Bryan

1. **Is the rewrite a belief or a plan?** I assumed a belief. If it's a plan, the Conclusion
   has to change too.
2. **Narrow "any of the topics"?** I'd say yes, for the job ask. The plan only suggests it.

## How this was checked

- **Records read in full:** both seeds, the six other `not_ready` records, both other intro
  records, Recursive SASE Improvement, Out of Tokens, Bead Lifecycle, and Interfaces. Also
  the current prose and Bryan's Dec 12 and Dec 14 annotations.
- **Prior research used:** `sase_blog_anchor_fold_playbook` (the anchor tests) and
  `sase_blog_page9_heading_and_contradiction` (the current `not_ready` cards). None of the 33
  SASE decisions covers blog prose.
- **Rules:** bob-cli's `docs/records.md`, "Prose albums" and "Writing beats".
- **Trial run:** the exact commands and cards above, on a Markdown-only copy of the vault
  with its own local git remote. All four writes succeeded, sync rebuilt five track pages, and
  both checks came back clean.
- **Line counts:** `git log --no-merges --numstat -- '*.py'`. I cross-checked them by counting
  lines at the first of each month, and every month was larger than the last.
