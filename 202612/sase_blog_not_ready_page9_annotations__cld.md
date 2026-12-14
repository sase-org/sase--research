# The two page-9 annotations on the "not ready" report: a plan

> **Research query:** What is the best plan to address the actionable annotations (only
> page 9, Bryan thinks) on
> `research:202612/sase_blog_why_not_ready/sase_blog_why_not_ready.md`? The plan should
> update the `not_ready` records in `~/bob/sase_blog_zettel/` as necessary, by changing
> claims or by adding or modifying note bullets.

## Bottom line

**Build it as one small pass.** Page 9 has two actionable comments, and one idea answers
both: **SASE takes care of each piece and loses track of the whole.**

1. **Heading: yes, use it, but drop the "?".** Section 4 becomes
   "Why SASE falls short of the master factory". This needs two things: the intro must
   define "master factory" first, and §4's first sentence must still say SASE isn't
   ready.
2. **The quality contradiction: fix it in both sections, and don't use the report's
   suggested clause.** The report said to add that quality is for "what SASE is built to
   give *other* projects". That was my suggestion, and it's wrong. §5 says SASE's agents
   write nearly all of SASE, so SASE's slop is SASE's own output. Instead, §1 should
   say quality is what SASE *picks*, not what it always gets. §4 should explain the gap:
   checks look at one change at a time, and slop builds up between changes.

**What changes:** three of the six `not_ready` records get a new cue card, and two of
those three get a new claim. One §1 record gets both. The section label and the post's
heading change together. I ran the whole pass on a throwaway copy of the vault: 0 errors,
0 warnings, 6 visible cards, 28 hidden notes.

**When:** before `bob-cli-xs.12` starts migrating this album, or after it closes. Never
during it.

## What counts as actionable

You're right that it's only page 9.

| Page | Annotation | Actionable? |
| --- | --- | --- |
| 7 | "Address actionable annotations in this section!" | No. This is the task itself. |
| 8 | Four highlights, no comments | No. But see the note below. |
| 9 | Use "Why SASE falls short of the master factory?" as the heading? | **Yes** |
| 9 | "we need to figure something out to fix/address this contradiction" | **Yes** |

Two related details affect the same cards:

- **A page 8 highlight is out of date.** It says the file-size policy "existed from day
  2". The record was corrected on Dec 12: the cap came 19 days after the first prototype
  commit. The new card keeps the corrected version.
- **One card contradicts a later comment of yours.** On the not-ready PDF you wrote "Move
  line/commit counts here!" next to "~1 user". The Too Complex card still says to skip
  those counts. I'm rewriting that card anyway, so the new one fixes this.

## Annotation 1: the heading

### Why your heading is better

- **It answers "not ready for what?"** The old heading doesn't say.
- **It gives the master factory a job in the middle of the post.** Right now you plan to
  define it in the intro, and it doesn't appear again until late in §5. With this
  heading, the intro names it, §4 measures SASE against it, and §5 asks how anyone gets
  there.
- **It leads into §5.** "SASE isn't it" sets up "So where does this end?"

Drop the "?" because "Why SASE falls short…" is a statement. The old heading had the same
problem.

### What it costs, and how to cover it

- **It's a softer warning.** Every tool falls short of an ideal, so the heading alone can
  sound like a humblebrag. §4's first sentence has to carry the real warning: ~1 user, no
  security audit, permission prompts off.
- **The Conclusion depends on the word "ready".** It says "SASE still isn't jelly. But
  this post was never about SASE being ready." If neither the heading nor §4 says
  "ready", that line points at nothing. Keep "isn't ready" in the opener.
- **The term has to come first.** sase.sh shows a table of contents next to the post, so
  readers can see this heading before they read a word. Define the term in the intro, not
  in §1. Your open task `^define-master-factory` already says intro.

### Options

| Heading | Verdict |
| --- | --- |
| Why SASE falls short of the master factory | **Use this.** |
| Why SASE is still NOT ready | The fallback if the intro never defines the master factory. It's the clearest warning, but it connects to nothing else. |
| Why SASE isn't the master factory | Blunter, but nobody would think it was. |
| Why isn't SASE ready yet? | Correct grammar, but "yet" promises a roadmap that the Conclusion takes back. |

### What the intro's definition has to say

The definition is your task, not part of this pass. §4 and §5 need three things from it:

1. Any company or domain can plug into it. §4's first beat tests SASE against this.
2. What you bring arrives as **plugins**. §5 pays this off.
3. Nobody has built it, and SASE isn't it.

Here's a draft to react to. It reuses §5's own words ("your users, your product, and your
market"):

> In *The Master Algorithm*, Pedro Domingos goes looking for a single algorithm that could
> learn anything from data. I've started to think about software factories the same way.
> The master factory would be one factory that any company could plug into, where all you
> bring is what you know about your users, your product, and your market, as plugins.
> Nobody has built it. SASE isn't it either, and I'll get to why.

If you'd rather quote the book, its central claim is: "All knowledge—past, present, and
future—can be derived from data by a single, universal learning algorithm." I confirmed
that wording in [Ernest Davis's review](https://cs.nyu.edu/~ed1/papers/OldReviews/MasterAlgorithm.pdf),
not in the book, so check your copy first. The book isn't in your Bob library.

## Annotation 2: the contradiction

§1's record says "SASE explicitly chooses code quality… over speed". §4 says SASE's own
code has every kind of slop. A reader will ask which one is true.

### Why the suggested fix makes it worse

- §5 already says nearly every commit to SASE since June was made by an agent SASE
  launched. I measured 96% again today (9,461 of 9,893).
- So SASE's biggest project is SASE. "The quality is for other projects" invites the reply
  "then why is the one you mostly use it on sloppy?"
- Nothing I found measures whether other projects come out cleaner. The line would be a
  claim you can't back up.

### What's actually going on

Both statements are true, but about different things. Quality work in SASE (plans, gates,
checks) mostly happens **one change at a time**. Slop builds up **between changes**.

Your own best example proves it. The 13 copies of `is_relative_to` arrived in **13
separate commits, one copy each**, from 2026-05-23 to 2026-10-11. No commit ever added
two. Each change looked small and reasonable, and nothing counted the copies.

The other three kinds fit too:

- **Compatibility cruft:** each old path was kept to be careful.
- **Unused features:** Mentors was fully built, with about 4,500 lines of tests, and then
  nobody used it.
- **Prompt debt:** one instruction that was right for one task got repeated for months.

Beat 1 has the same shape. Every file stayed small while the feature list kept growing.
That's why one sentence can carry the whole section.

### The fix, on both sides

| Section | Now | After |
| --- | --- | --- |
| §1 | SASE chooses code quality over speed. | Quality is what SASE picks when it has to choose. It costs waiting, and SASE's own code still has slop. |
| §4, beat 2 | Lists four kinds of slop. | Opens with the contradiction, says slop builds up between changes, then shows the four kinds. |

Admitting it in §1 matters. It turns §4 from a "gotcha" into an answer the reader was
waiting for.

**Alternatives I'd skip:** cutting "code quality" from §1 (the intro still says SASE is an
attempt at "high-quality software", so the question comes back), and fixing only §4 (the
§1 claim would still overpromise).

## The plan

1. **Check the timing.** Run `sase bead read bob-cli-xs.12 -r "<why>"` and
   `sase agent list`. At 21:30 on Dec 13 it was waiting on `.3` and `.5`. If it's running,
   wait for it to close. Its check compares every record's notes with a saved copy, so
   edits made during the migration would break it.
2. **Re-read the four records.** If anything changed after 2026-12-13 21:19, work it into
   the cards first.
3. **Rename the section, label and heading together.**
   - Label: one `bob albums update sase_blog_zettel` with
     `{"op":"choice.set","field":"section","value":"not_ready","set":{"label":"Why SASE falls short of the master factory"}}`.
     Leave out `emoji` and the 🛑 stays. Keep the key `not_ready` and the description.
   - Heading: in `sase_blog_contents.md`, change line 139 to
     `## 4. Why SASE falls short of the master factory`. Change nothing else in the post.
   - The migration matches labels to headings by their words, so changing only one would
     add a missing-heading finding.
4. **Update the four records** with `bob records update sase_blog_zettel <stem> -s
   claim='…' -n '<card>'`, using [the text below](#the-new-text). Preview each with `-d`.
   Pass the text from a script as one argument, because it has backticks and quotes.
5. **Hide what the new cards replace.** Add ` #hide` to the end of these seven lead lines,
   matched by date and text:

   | Record | Hide |
   | --- | --- |
   | `sase_is_too_complex` | 12-12 13:00 card; 12-13 19:46 note |
   | `ai_slop` | 12-12 13:00 card |
   | `fighting_slop` | 12-12 13:00 card; 12-13 19:46 note |
   | `optimal_experience_not_optimal_performance` | 12-08 19:17 fold verdict; 12-08 19:17 PROPOSED CLAIM |

6. **Sync and check.** Run `bob albums sync`, `bob records check`, and `bob albums check`.
   Expect 6 zettels, 28 hidden notes, one visible card per record, and no errors.
7. **Leave two notes.**
   - On `bob-cli-xs.12` and `.13`: §4's label and heading changed, and the new cards'
     `Job:` lines are the source for `placement`. All four are under the 140-character
     limit.
   - Under `^define-master-factory`: §4's heading now depends on this definition, plus the
     three things it has to say.

If the migration has already finished, the same steps work, but also set `placement` on
each record from its new `Job:` line.

## The new text

### `sase_is_too_complex`

**Claim.** The old one says there was no complexity policy "up-front", but the early
file-size cap was one.

```text
My biggest failure in building SASE was never designing a policy for saying no to a feature. The `toobig_split` routine keeps my files small, but nothing kept the number of features small.
```

**Card:**

```text
⚓ Anchor · Beat 1 of 2, the opener and the diagnosis · Carries: [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]], [[sase_blog_zettel/delete_stuff|Delete Stuff]]. — **Job:** say plainly that SASE isn't ready, then own the failure behind it: I never had a policy for saying no to a feature.
  - **Open with:** the heading's answer. A master factory plugs into any company; SASE has ~1 user, nobody has audited its security, it launches agents with their permission prompts turned off, and it may never be ready. Use the words "isn't ready" here: the heading no longer says them, and the Conclusion's "this post was never about SASE being ready" points back to them. That's the only hedge the section needs.
  - **Counts:** the commit and line totals move here from the intro, next to "~1 user" (your comment on the 2026-12-12 not-ready PDF). Their footnote moves with them.
  - **Thread for both beats:** SASE takes care of each piece and loses track of the whole. In this beat, every file stayed small while the feature list kept growing. [[sase_blog_zettel/ai_slop|AI Slop]] picks the thread up.
  - **Say:** you capped file size early (19 days after the first prototype commit), and `toobig_split` still enforces that cap. But you never had a policy for saying no to a _feature_. Give one dated number: you used about 239 of the 3,755 features in SASE's own catalog from Oct 27 to Dec 12. Then Breadth and Depth as the cause, and Delete Stuff as the fix already under way.
  - **If you want a number that's harder to argue with:** SASE has 570 commands, and 241 of them were never run in those 46 days, by you or by any agent.
  - **Skip:** how the master factory gets built, or who builds it (§5 owns that), monorepos (§5 too), whether Fable 5.2 could be the architect, and any promise to clean up.
  - **Length:** ~200–280 words with both folds. **[VERIFY on publish]:** the intro defines "master factory" before this heading; both usage numbers (research:202612/sase_footprint_two_machines); the security line (if your security-audit task has run by then, say "only my own agents have audited its security"); and the cap's history (first prototype commit 2025-10-20, `pylimit` added 2025-11-08, both in your dotfiles repo).
```

### `ai_slop`

**Claim.** This is the sentence that resolves the contradiction.

```text
SASE works hard on the quality of each change, but slop builds up between changes. I've noticed four kinds (backward-compatibility cruft, unused features, duplicated logic, and prompt debt), and SASE has fallen victim to every one of them.
```

**Card:**

```text
⚓ Anchor · Beat 2 of 2, the evidence · Carries: [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]]. — **Job:** answer "if SASE picks quality over speed, why is its own code sloppy?", then show four kinds of slop.
  - **Open with:** the contradiction, before a reader finds it. You said earlier that SASE picks quality over speed. It does, one change at a time. Slop builds up _between_ changes, where few of SASE's checks look. Define AI slop in the same breath.
  - **Say:** the four kinds from your 2026-12-04 note, one example each. Start with the one that proves the point:
    - **Duplicated logic:** 13 copies of one small helper, `is_relative_to`, which Python's standard library already has. They arrived one at a time, in 13 separate commits from May to October 2026. No commit ever added two.
    - **Backward-compatibility cruft:** the import half of agent syncing. Two generations of it were kept working for no remaining users until you deleted it on 2026-09-05 (about 15,000 lines).
    - **Prompt debt:** explain the term first (stale instructions that agents keep obeying). Your best example is this post: one task you finished by dictating in June became a "dictation is non-negotiable" rule that research agents kept repeating for months ([[ref/chat/why_agents_say_dictate|Why research agents keep telling you to dictate]]).
    - **Unused features:** Mentors, saved for last.
  - **Skip:** "SASE's quality is for _other_ projects" (the 2026-12-12 report's suggestion). §5 says SASE's agents write nearly all of SASE, so that line makes the contradiction worse. Also skip arguing complexity again (beat 1 owns it), other people's slop, and how any tool works (§3 owns that).
  - **Pairs with:** [[sase_blog_zettel/optimal_experience_not_optimal_performance|Optimal Experience, Not Optimal Performance]], which admits the slop in one clause so this beat reads as the answer. Point back with "earlier", not a section number; publishing strips the numbers.
  - **Length:** ~200–280 words with both folds. **[VERIFY on publish]:** the importer deletion (`b5b3a984f2`; 15,439 lines, tests included), the 13 copies (`git grep -nE 'def _?is_relative_to\(' -- src` in sase), and their one-per-commit history (`git log -G'def _?is_relative_to\(' -- src`).
```

### `fighting_slop`

**Claim:** no change. **Card:** the same catches as before, with a point: these tools look
at the whole codebase. It also gives beat 2 a takeaway, which is the advice you
highlighted on page 8.

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Beat 2 of 2, 2–4 sentences woven into the examples, before Mentors — **Job:** answer "so what are you doing about it?" without sounding like it's handled.
  - **Say:** these tools look at the whole codebase instead of one change, which is where the slop builds up. That's the part readers can steal: check the whole, not just the diff. Pair each with the slop it catches, then admit the gap:
    - **Feature flags → compatibility cruft.** Every flag comes with a task to delete the old path. 72 of 79 are closed, including the one behind the old importer.
    - **Bead triage → prompt debt.** Agents have filed 63 reports of out-of-date instructions, and about half are closed. (This is your 2026-12-04 "Mention bead triage!" note.)
    - **`symvision` → unused code.** It fails the check when nothing uses a public function. One pass in September flagged 26.
    - **`sase footprint` → unused features.** So far it only tracks them; its first deletion list is due Dec 26. Claim tracking, not results.
    - **The gap:** nothing you've built looks across the codebase for duplicated logic, which is how 13 copies got in.
  - **Recommended change:** in the claim, swap `toobig_split` (beat 1 uses it) for bead triage. Try: "Feature flags, custom linters (e.g. `symvision`), bead triage, and feature usage tracking (e.g. `sase footprint`) are useful tools in our “slop fighting” arsenal."
  - **Skip:** a list of tools with no catches, and how beads work (§2 and §3 own that).
  - **[VERIFY on publish]:** flag and report counts (`sase bead list -T flag -s all -n 0`, then `-T memory`), `47e281b7a0` for the 26, and whether Footprint has led to a deletion by then.
```

### `optimal_experience_not_optimal_performance`

This one is in §1, not `not_ready`, but it's half of the contradiction. Whoever drafts §1
will read this record, not §4's.

**Claim:**

```text
When SASE has to choose, it picks code quality, scalability, and token efficiency over speed, both of implementation and of response. That's a priority, not a guarantee: I pay for it in waiting, and SASE's own code still has slop in it.
```

**Card:**

```text
📎 Fold → [[sase_blog_zettel/mayor_vs_cockpit|Mayor vs Cockpit]] — **Job:** name one trade, speed for quality, and admit that picking quality isn't the same as always getting it.
  - **Why this changed:** "SASE chooses code quality" contradicted [[sase_blog_zettel/ai_slop|AI Slop]], which says SASE's own code has slop (your comment on the 2026-12-12 not-ready report). The claim now says what SASE picks when it has to choose, and what that costs you.
  - **Say:** the trade, the waiting, and one clause admitting SASE's own code still has slop. Stop there; AI Slop explains why.
  - **Skip:** "for other projects". SASE is mostly built by SASE.
```

## What stays the same

- **`breadth_and_depth`, `delete_stuff`, and `mentors`.** Neither comment changes what they
  say.
- **The other recommended claim changes** (those three, plus `fighting_slop`). They're
  still waiting on you, and page 9 doesn't need them.
- **The post's prose.** Moving the commit and line counts out of the intro is already on
  your `^v1-why-sase-not-ready` task.
- **The `summary:` line at the top of the post** ("why it still isn't ready"). It keeps the
  plain warning in search results and link previews.
- **Old PDF titles and reference notes** that use the old heading. They're history.

## Questions for you

| Question | My default |
| --- | --- |
| Use the new heading without the "?"? | Yes |
| Change the §1 claim too, even though it's outside `not_ready`? | Yes. Without it, only half the contradiction is fixed. |
| Apply the claim changes directly, or leave them as proposals? | Directly. You asked for claim updates, and the old wording stays in the vault's history. |
| Who writes the intro definition? | You, from the draft above. |

**What would change my mind:** if the master factory gets cut from the intro, go back to
"Why SASE is still NOT ready", also without the "?".

**One more spot to watch:** §1 also says SASE chooses "token efficiency", and the
Conclusion says you're running low on tokens. It isn't a real conflict, but a reader could
make the joke before you do.

## What I checked

All on 2026-12-13.

- **The annotations:** read from the vault's reference note and the PDF's highlights file,
  synced at 19:41.
- **The 13 copies:** `git log -G'def _?is_relative_to\(' -- src`, comparing the count before
  and after each commit. Thirteen commits added exactly one copy each. This is at sase
  `cbbcdae59a`.
- **Self-hosting share:** 9,461 of 9,893 commits since 2026-06-01 carry an agent marker.
  The post's footnote says 9,498 of 9,931. Both round to 96%.
- **Flags:** 72 of 79 closed, the same as the card says.
- **The trial run:** all seven hides, four record updates, the rename, and the sync, on a
  scratch copy with its own throwaway remote. I reworded two sentences in the cards
  afterward and only previewed those against the live vault. The live vault wasn't
  changed.
- **Publishing:** `tools/blog_import` strips section numbers from headings, so the post
  should say "earlier", not "§1".
- **Not rechecked:** the 239 of 3,755 and 570/241 usage numbers, the 63 stale-instruction
  reports, and the file-size cap's dates. They come from the existing cards and keep their
  `[VERIFY on publish]` tags.

## Sources

- `research:202612/sase_blog_why_not_ready/sase_blog_why_not_ready.md`, the annotated
  report.
- `research:202612/sase_blog_master_factory_conclusion/sase_blog_master_factory_conclusion.md`,
  for the earlier intro suggestion.
- `plan:202612/prose_albums.md` (bob-cli) and beads `bob-cli-xs`, `.12`, and `.13`, for the
  migration.
- `~/bob`: `sase_blog_contents.md`, `sase_blog_zettel.md`, the six `not_ready` records, the
  §1 and intro records, and `sase_blog_v1_draft.md`.
- bob-cli `docs/records.md`, for the rename operation, heading matching, and signed notes.
- SASE memory: `obsidian.md` and `roster:decisions`. No decision governs the post's
  wording.
- Ernest Davis,
  [review of *The Master Algorithm*](https://cs.nyu.edu/~ed1/papers/OldReviews/MasterAlgorithm.pdf).
