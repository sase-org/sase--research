---
create_time: 2026-12-12
updated_time: 2026-12-12
status: draft
researcher: grk
title: SASE blog Conclusion second proofread
---

# SASE blog Conclusion: second proofread and planner edit list

**Question.** After the friend's Conclusion proofread in
`~/bob/ref/notes/sase_blog_contents_261212.md`, which edits should the planner
apply to `~/bob/sase_blog_contents.md`, and which of those edits are risky
enough to hide behind plan decisions?

**Researcher.** grk (`research.94.grk`). Independent report. I did not read peer
reports from this swarm, their transcripts, or their filenames' contents. Prior
research folders in `202612/` that share the blog-conclusion topic were left
unread.

**Target file for the planner.** `/home/bryan/bob/sase_blog_contents.md`
(vault source note `[[sase_blog_contents]]`). Edit that file only. Leave the
highlights snapshot `~/bob/ref/notes/sase_blog_contents_261212.md` and the
zettel cards under `~/bob/sase_blog_zettel/` untouched.

**Recommended plan shape.** One tale, size `small`. Six plan decisions, listed
below in YAML the planner can paste. Copyedits in the auto-apply list are
researcher calls: implement them without asking.

No architectural decision record in `decisions:` governs this copyedit.
`docs_writing` does: this is an unpublished source note for `tools/blog_import`,
so the planner edits the source note rather than a dated published post.

## Bottom line

The friend's 15 notes are a real pass, and most of them should land. The
Conclusion is one H2 doing three jobs the zettel album already named: the
factory thesis, a tree-shaker palate cleanser, and a job-search ask. Beat 1
runs 436 words against a 200–280 budget. Several of the friend's cuts fix that
overweight. A few of the notes fight the beats those paragraphs were written
to perform.

Apply the local copyedits. Hold six choices for Bryan: whether to split out
Final thoughts, whether to hedge the ONLY-job thesis, how hard to push
self-hosting, how to recast the jelly line, where the introduction ask lives,
and how the last line lands.

Default bundle, in one sentence: keep the strong ONLY claim, split a Final
thoughts coda *after* the thesis, keep the agent-commit fact and drop the
compiler/RSI overclaim, make the jelly the post rather than SASE, keep the
introduction in the body, and close by echoing the lede's pride line with the
extinction clause gone.

## Sources

- Live spine: `/home/bryan/bob/sase_blog_contents.md` lines 155–186
  (`## 6. Conclusion` through the close zettel links). Read 2026-12-12.
- Friend's Highlights snapshot: `bob ref show sase_blog_contents_261212 -c`
  (`ref/notes/sase_blog_contents_261212.md`, 15 highlights / 15 comments,
  synced 2026-12-12T16:05:39Z). Marker ids `^h-cf06470b6bf9` through
  `^h-795ff66b9053`.
- Screenshot cited in the split note: `~/tmp/screenshots/20261212_105059.png`
  (PDF page 4, red box around the Kent Beck paragraph through the last line).
- Close-section zettel cards, used as the author's own beat sheet, not as peer
  research: `swes_only_build_factories_now.md`, `monorepo_tools_are_trending.md`,
  `recursive_sase_improvement.md`, `tree_shaker_not_a_jelly_maker.md`,
  `out_of_tokens.md`, `swes_build_the_software_factory.md`.
- Spot-checks: Anthropic
  [Redesigning source control](https://www.anthropic.com/research/redesigning-source-control)
  (team of seven, five-month git → Scion migration, "tell Claude no",
  six-to-twelve-month forecast); Gill on The Pragmatic Engineer (2026-11-18);
  Beck quoting Jackson on *Still Burning* S1E1 and The Pragmatic Engineer.

Library check: 1 of 1 annotation notes already in the library (0 finished).

## How this Conclusion is built

The live `## 6. Conclusion` is 650 words in nine paragraphs. The zettel album
already assigned it three beats:

| Beat | Live paragraphs | Zettel job | Live words | Budget |
| --- | --- | --- | ---: | ---: |
| 1. Thesis | P1–P5 (lines 157–165) | Strong ONLY-job claim, one objection, monorepo cost, recursive kicker | 436 | 200–280 |
| 2. Palate cleanser | P6 (line 167) | Jackson/Beck jelly line; permission to borrow the ideas without the tool | 100 | 80–150 |
| 3. Ask | P7–P9 (lines 169–173) | Pace change, issue venue, introduction, one pride callback | 114 | 80–120 |

The friend's screenshot boxes P6–P9. That box is beats 2 and 3, the personal
close. The factory argument sits above the box on the same PDF page.

Two author constraints from those cards matter more than any one comment:

- Beat 1 is supposed to *say the strong claim once*
  ("Building the software factory is the ONLY job left for us"), then define
  "only" as the jobs a SWE was once needed for and a PM was not.
- Beat 2 is supposed to give permission to borrow. Beat 3's last words are the
  introduction ask plus at most one pride callback to the lede
  ("I've always been proud to call myself a Software Engineer.").
- `recursive_sase_improvement` already told the closer to skip the phrase
  "recursive self-improvement" because readers hear an AI-takeoff claim. The
  live draft still has `(RSI = Recursive SASE Improvement 😄)`.

## Adjudication of the 15 notes

Each row is one Highlights comment. Verdicts: **apply** (planner does it),
**decision** (plan decision, default stated), **leave** (planner leaves the
live text).

| # | Marker | Highlight | Friend's note | Verdict | Why |
| --- | --- | --- | --- | --- | --- |
| 1 | `^h-cf06470b6bf9` | `Conclusion` | Split out a Final Thoughts H2 that comes *before* Conclusion; screenshot shows what would be *left of* Conclusion | **decision** `section_split` | The screenshot boxes P6–P9. The comment's order and names fight that box. See decision 1. |
| 2 | `^h-e8dfc9764a6d` | `In my search for control and meaning,` | Remove again? | **apply** | The lede already owns control and pride. The zettel claim never had this phrase. "Meaning" is new and grand. |
| 3 | `^h-9a6d6105290f` | `is the` | Change to "may be the"? | **decision** `hedge_only` | Hedging the thesis. Default: keep "is the ONLY". The next paragraph already bounds "only". |
| 4 | `^h-5ec2056ed373` | `what I mean by "only".` | Remove? | **apply** the throat-clearing sentence; **keep** the rest of P2 | The highlight is the throat-clearing, not Bryan's 2026-12-11 definition of "only". Cutting the whole paragraph would leave ONLY undefined. |
| 5 | `^h-82b6f47428c5` | `and knowing your market still matters as much as it ever did.` | Remove this? | **apply** | The market triad belongs in P5 once that sentence names domain knowledge. Cutting it here is the word-budget win P2 needs. |
| 6 | `^h-8727005b510c` | `us` | Deemphasize? | **apply** | Drop the italics on `_us_`. Leave the pronoun. |
| 7 | `^h-06995ac87a79` | `The first thing building` | Add "but there's a silver lining"? Maybe move the paragraph down one or two. | **leave** | Friend is already unsure. The monorepo paragraph *is* the honest cost, not a consolation. Zettel order is thesis → objection → cost → kicker. |
| 8 | `^h-fb80ade25cf7` | `it outgrows you` | Replace with "it can outgrow you"? | **leave** | "Taught me how fast it outgrows you" is an observed lesson. "Can" turns it into a hypothetical. |
| 9 | `^h-814e3148958e` | `SASE already works this way: nearly every commit…` | SASE has never built a v2 of itself from scratch. Remove this? | **decision** `self_host_claim` | The friend's objection hits the compiler analogy, not the 96% agent-commit footnote. Default: keep the commit fact, drop the self-hosting overclaim. |
| 10 | `^h-c667f78b6c52` | `If I'm honest about what SASE is for, it's this` | Improve this wording | **apply** | Triple announcement before the aphorism. Lead with "SASE's purpose is to build the next SASE." |
| 11 | `^h-f67eac95c47e` | `whatever goes into the plugins: knowing your users, your product, and your market` | Replace with "domain knowledge, implemented via plugins that hook into this factory." | **apply**, keeping the triad after the colon | The friend's phrase is more precise. The triad is the concrete gloss. |
| 12 | `^h-7f2a0e273258` | jelly / "I hope it tasted good" | Rethink. SASE is not jelly because it is not ready; if the post is jelly, hoping it tasted good is odd. | **decision** `jelly_recast` | The zettel *is* this metaphor, with the post as jelly. Default: keep it and make the referent unmistakable. |
| 13 | `^h-8015514a3d6b` | `Take whichever ones you like. You don't need SASE to use them.` | Remove? | **decision** `borrow_line` (bundled with `jelly_recast` as `drop_borrow`) | That sentence *is* beat 2's job. Default: keep it. |
| 14 | `^h-e529ea00be04` | introduction / GitHub profile | Maybe a footnote? | **decision** `job_ask_placement` | Beat 3's job is this ask. Footnotes in this post are citations. Default: keep in the body, merged into the tokens paragraph. |
| 15 | `^h-795ff66b9053` | `I'm still proud to call myself a Software Engineer, even if I'm one of the last.` | Too bleak; contradicts the earlier hint that the title may change. Last line or two needs to be killer. | **decision** `closing_line` | The extinction clause fights both the Product Engineer paragraph and the lede. Default: keep the pride callback, drop "even if I'm one of the last." |

## Independent findings (not in the friend's notes)

1. **Beat 1 is almost 2× its budget.** P1–P5 are 436 words. The auto-apply cuts
   (search-for-meaning, throat-clearing, market clause, RSI parenthetical,
   "If I'm honest" windup) are also a length pass. After those cuts beat 1
   should land near ~340 words. That is still high. I would not cut the
   Anthropic sentence or the Product Engineer paragraph to chase the 280-word
   card; both earn their space. A further squeeze is a voice risk, so it stays
   out of the auto list.

2. **The RSI joke should go even if the self-hosting sentence stays.** The
   recursive-SASE card already says to skip "recursive self-improvement"
   because readers hear takeoff. `(RSI = Recursive SASE Improvement 😄)` is
   that phrase with a wink. Cut it as a copyedit. The aphorism "SASE's purpose
   is to build the next SASE" stays.

3. **The compiler analogy overclaims.** "the way a compiler eventually compiles
   itself" plus "SASE already works this way" is the v2-from-scratch claim the
   friend objected to. `[^self]` measures agent-marked commits since last
   summer (7,980 of 8,331, 96% at revision `bb33511081`), and the footnote
   already says the markers record provenance, not the absence of human
   direction. Keep the number; drop the compiler.

4. **The last line fights two earlier sentences.** Line 10: "I've always been
   proud to call myself a Software Engineer." Line 165: Product Engineer "seems
   honest enough… I bet it sticks." Line 173: "even if I'm one of the last."
   The ring composition the close needs is the pride line in the present tense.
   "Still" does the work. The extinction clause undoes it.

5. **The Anthropic sentence is factually fine.** Scion was a seven-person,
   five-month in-house replacement for git; the authors say Claude writes
   better code than they do and that their job was often to tell Claude "no";
   they forecast this class of problem in six to twelve months. Leave the
   sentence. Leave `[^gill]` and `[^scale]`.

6. **Quote style in the Conclusion is already straight ASCII `"`.** No
   curly-quote pass needed there. Em dashes are already used in P7. Match that.

7. **Zettel links after the body should follow the H2 split** when
   `section_split` is not `keep_one`. Thesis cards stay under Conclusion:
   `swes_only_build_factories_now`, `monorepo_tools_are_trending`,
   `recursive_sase_improvement`. Close cards move under Final thoughts:
   `tree_shaker_not_a_jelly_maker`, `out_of_tokens`.

## Auto-apply edits

Implement these against `~/bob/sase_blog_contents.md` with no plan decision.
Each patch is unique in the live file.

### E1. Open P1 without the search-for-meaning clause

**Line 157, first sentence.**

Before:

```markdown
In my search for control and meaning, what I got after about a year of building SASE is a somewhat depressing conclusion.
```

After:

```markdown
After a year of building SASE, I have a somewhat depressing conclusion.
```

Keep the next two sentences of P1, including the bold ONLY claim, unless
`hedge_only` says otherwise.

### E2. Cut P2's throat-clearing sentence

**Line 159, first sentence only.** Delete:

```markdown
Let me clarify what I mean by "only".
```

Keep the definition that follows. After E2 and E3, P2 should read as in the
default-bundle draft below.

### E3. Cut the market clause from P2

Delete this clause, including the comma that currently precedes it:

```markdown
, and knowing your market still matters as much as it ever did
```

The triad returns in P5 via E8.

### E4. Drop italics on `us`

**Line 159.**

Before: `the work that used to need _us_ is turning`

After: `the work that used to need us is turning`

### E5. Leave the monorepo paragraph in place

No "silver lining" prefix. No move down. No "can outgrow you". This is an
explicit no-op so a later agent does not "helpfully" take the friend's unsure
suggestions.

### E6. Tighten the aphorism lead-in and drop RSI

**Line 163, from "SASE already works this way" through the RSI parenthetical.**
The exact replacement depends on `self_host_claim`. Under the default
(`keep_commits_drop_compiler`):

Before:

```markdown
I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already works this way: nearly every commit it has received since last summer was made by an agent that SASE launched.[^self] If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😄).
```

After:

```markdown
I think it gets bootstrapped, with each factory's most important product being a slightly better factory. Nearly every commit SASE has received since last summer was made by an agent it launched.[^self] SASE's purpose is to build the next SASE.
```

Always drop the RSI parenthetical, even if `self_host_claim` is `keep_all`.
Always drop "If I'm honest about what SASE is for, it's this:".

### E7. Domain-knowledge rewrite in P5

**Line 165.**

Before:

```markdown
the only expertise that keeps its value may be whatever goes into the plugins: knowing your users, your product, and your market.
```

After:

```markdown
the only expertise that keeps its value may be domain knowledge, implemented via plugins that hook into this factory: knowing your users, your product, and your market.
```

### E8. Mechanical follow-through

- Do not retitle sections 1–5.
- Do not edit footnotes `[^gill]`, `[^scale]`, `[^self]`, `[^jackson]`, and do
  not "fix" the `[^self]` publish-day TODO.
- Do not touch the lede, sections 1–5, or zettel files.
- Match existing straight double quotes and em dashes.
- If `section_split` adds an H2, regroup the five close-section zettel links as
  in the default-bundle draft.

## Plan decisions

Paste this block into the tale plan's frontmatter. Order is importance. Each
`ask` is written so the planner can implement every branch. Defaults are the
choices I would defend.

```yaml
decisions:
  section_split:
    ask: How should the Conclusion be sectioned?
    choices:
      coda: Keep "## 6. Conclusion" as the factory thesis (P1–P5). Add an unnumbered "## Final thoughts" after it for the screenshot box (P6–P9).
      friend_order: Add "## 6. Final thoughts" for the factory thesis and retitle the screenshot box "## 7. Conclusion" (literal reading of the comment).
      keep_one: Keep a single "## 6. Conclusion" covering P1–P9.
    default: coda
    why: The screenshot groups the personal close; "Conclusion" should still hold the thesis; "Final thoughts" is the right name for a coda.
  hedge_only:
    ask: Should the ONLY-job thesis be hedged?
    choices:
      keep_strong: Keep "Building the software factory is the ONLY job we have left."
      hedge: Write "Building the software factory may be the ONLY job we have left."
    default: keep_strong
    why: The zettel job is to say the strong claim once; P2 already defines the scope of "only".
  self_host_claim:
    ask: How should the self-hosting / agent-commit sentence read?
    choices:
      keep_commits_drop_compiler: Keep the agent-commit fact and the aphorism; drop the compiler analogy, "already works this way", and the RSI joke.
      remove_sentence: Drop the agent-commit sentence as well as the compiler analogy, leaving the aphorism.
      keep_all: Leave the compiler analogy and "SASE already works this way"; still drop only the RSI parenthetical (E6 minimum).
    default: keep_commits_drop_compiler
    why: The 96% agent-commit footnote is true; "SASE already compiled itself" is not.
  jelly_recast:
    ask: How should the tree-shaker / jelly close read?
    choices:
      clarify_referent: Keep Beck/Jackson and the gloss. Make this post the jelly and the year of building the tree. Keep "Take whichever ones you like. You don't need SASE to use them."
      rewrite_away: Keep Beck/Jackson. Drop taste/jelly language. Keep the borrow-permission sentence.
      drop_borrow: Keep Beck/Jackson. Drop taste/jelly language and drop "Take whichever ones you like. You don't need SASE to use them."
    default: clarify_referent
    why: Beat 2's job is permission to borrow; the friend's real objection is the referent, which "this post" fixes.
  job_ask_placement:
    ask: Where should the introduction ask live?
    choices:
      keep_body: Keep it in the body, merged into the tokens paragraph as the last sentence.
      footnote: Move the introduction sentence to a new footnote and leave P7 as status plus the issue link.
    default: keep_body
    why: Beat 3's job is this ask; the other footnotes are citations.
  closing_line:
    ask: How should the last line read?
    choices:
      pride_callback: "I'm still proud to call myself a Software Engineer."
      factory_need: "I'm still proud to call myself a Software Engineer. Building the factory is enough."
      keep_bleak: Keep "even if I'm one of the last."
    default: pride_callback
    why: One present-tense callback to the lede; "still" carries the year; the extinction clause fights Product Engineer.
```

> [!decision] section_split = coda
> Thesis stays `## 6. Conclusion`. Personal close becomes `## Final thoughts`
> immediately after P5. Numbered argument remains 1–6.

> [!decision] hedge_only = keep_strong
> P1 keeps the bold ALL-CAPS ONLY claim.

> [!decision] self_host_claim = keep_commits_drop_compiler
> P4 uses the E6 default replacement.

> [!decision] jelly_recast = clarify_referent
> P6 uses the default-bundle jelly paragraph.

> [!decision] job_ask_placement = keep_body
> Introduction stays in the body, last sentence of the tokens paragraph.

> [!decision] closing_line = pride_callback
> Last line is the pride callback with the extinction clause gone.

### Branch notes the planner needs

**`section_split = friend_order`.** Rename. The factory thesis (P1–P5, after
copyedits) becomes `## 6. Final thoughts`. The screenshot box becomes
`## 7. Conclusion`. This matches the comment's "Final Thoughts comes before
Conclusion" plus "screenshot = what is left of Conclusion". I think the names
are backwards, which is why it is not the default.

**`section_split = keep_one`.** No new H2. Zettel links stay in the live order.

**`hedge_only = hedge`.** In P1, replace `is the ONLY job` with
`may be the ONLY job`. Leave the rest of the bold span.

**`self_host_claim = remove_sentence`.** From the E6 "After" text, also delete
`Nearly every commit SASE has received since last summer was made by an agent it launched.[^self]`
Keep `SASE's purpose is to build the next SASE.` Keep footnote `[^self]` in the
footnote block even if the body citation disappears, or delete the unused
footnote if no other citation remains. After this branch, no body citation to
`[^self]` remains, so delete the `[^self]` footnote definition too.

**`self_host_claim = keep_all`.** Restore the compiler clause and
"SASE already works this way:" plus the original agent-commit sentence. Still
replace `If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😄).`
with `SASE's purpose is to build the next SASE.`

**`jelly_recast = rewrite_away`.** After the Jackson gloss sentence, write:

```markdown
I've spent the last year shaking this tree. This post is the interesting things that fell out of it. Take whichever ones you like. You don't need SASE to use them.
```

**`jelly_recast = drop_borrow`.** Same as `rewrite_away`, without the last two
sentences.

**`job_ask_placement = footnote`.** Move the live P8 sentence to a new footnote
`[^intro]` (or the next free letter) on the tokens paragraph. Footnote text:

```markdown
[^intro]: If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).
```

**`closing_line = factory_need`.** Last line becomes the two-sentence factory
variant in the YAML. **`keep_bleak`** leaves line 173 unchanged.

## Default-bundle draft

This is the Conclusion the planner should write when every decision stays on
its default. Footnote definitions are unchanged.

```markdown
## 6. Conclusion

After a year of building SASE, I have a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: **Building the software factory is the ONLY job we have left.**

I mean the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too). But the work that used to need us is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

The first thing building a factory taught me is how fast it outgrows you. When agents write the code, even a one-person project runs into monorepo problems in months. Small teams are about to need the kind of tooling that companies like Netflix and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The team of seven that [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months admits that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude "no".

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, with each factory's most important product being a slightly better factory. Nearly every commit SASE has received since last summer was made by an agent it launched.[^self] SASE's purpose is to build the next SASE.

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be domain knowledge, implemented via plugins that hook into this factory: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That seems honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

## Final thoughts

Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and this post was my attempt at making some jelly from what fell. I hope it tasted good but, if not, I'm okay with that. This post was never about SASE being ready. It was about the interesting things that fell out of the tree. Take whichever ones you like. You don't need SASE to use them.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).

I'm still proud to call myself a Software Engineer.

[^gill]: Harjot Gill on The Pragmatic Engineer: [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews) (2026-11-18). His short version (around 25:15): "human code review is dead, but the human review is not dead."
[^scale]: Harjot Gill again, around 18:44 in the same episode: the tooling Netflix and Facebook needed to ship at scale "is something that small teams are going to need now with AI." Anthropic's source control team agrees: "we anticipate that this class of problems will become more commonplace over the next six to 12 months."
[^self]: TODO: Re-derive on publish day! Last measured 2026-12-12 at sase revision `bb33511081`: 7,980 of the 8,331 commits since 2026-06-27 (96%) carry a `SASE_AGENT=` marker, including 725 of the 728 since 2026-11-01. The markers record agent provenance, not the absence of human direction.
[^jackson]: Beck credits Jackson whenever he repeats the line: at 37:14–37:20 of [_Still Burning_ S1E1 "Nobody Knows"](https://stillburningpodcast.com/episodes/nobody-knows.html) ([publisher transcript](https://share.transistor.fm/s/32f34c78/transcript.txt)) and around 2:22:33 of [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software).

→ [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]]
  → [[sase_blog_zettel/monorepo_tools_are_trending|Monorepo Tools are Trending]]
  → [[sase_blog_zettel/recursive_sase_improvement|Recursive SASE Improvement]]

→ [[sase_blog_zettel/tree_shaker_not_a_jelly_maker|Tree Shaker Not a Jelly Maker]]

→ [[sase_blog_zettel/out_of_tokens|Out of Tokens]]
```

P2 in that draft keeps Bryan's 2026-12-11 definition almost verbatim, minus the
throat-clearing sentence, the market clause, and the `_us_` italics. I did not
rewrite the PM parenthetical; that is voice, and the friend did not mark it.

## What the planner should leave alone

- Lede and sections 1–5, including their TODOs.
- The `[^self]` publish-day re-measure TODO, unless `self_host_claim` deletes
  the citation.
- The Product Engineer parenthetical and celebration emoji.
- "I'm not winding it down — it's still how I write software every day".
- The issue-chooser URL and the GitHub profile URL.
- The Anthropic Scion sentence and both Gill footnotes.
- Zettel card files. A spine proofread is not a claim-card sync.
- `~/bob/ref/notes/sase_blog_contents_261212.md`. That is a Highlights
  snapshot, not the source.

## Planner execution notes

Bryan asked the planner to apply these edits in `~/bob/sase_blog_contents.md`.
That path is inside the Bob vault. The usual `bob ref` "never write to the
vault" rule yields here because this request names the file and the write.

Suggested tale title: `sase blog conclusion proofread edits`. Size `small`.
One file, six decisions, no tests. After the write, re-read
`## 6. Conclusion` through the zettel links and confirm every auto-apply
landed and every decision branch matches the chosen keys.

I did not edit the vault in this research turn.
