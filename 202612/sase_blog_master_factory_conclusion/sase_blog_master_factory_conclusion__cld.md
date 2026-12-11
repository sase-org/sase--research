# The SASE post's Conclusion, drafted end to end around the "master factory"

> **Research query:** Help me finish the "Conclusion" section of
> `~/bob/sase_blog_contents.md` by writing the full section (in a code block). The
> introduction will define a "master factory": an idealistic software factory that
> can be plugged into any domain or company, with plugins supplying the market and
> domain knowledge each business needs (inspired by Pedro Domingos's *The Master
> Algorithm*). I might also move the "Recursive SASE Improvement" record to the
> Introduction or "What is SASE?" section. Read the section's record notes, and if
> you don't use one, say why.

## Bottom line

1. **The full draft is [below](#the-draft).** It runs about 690 words in three
   beats, in the order your outline already uses: (1) the factory thesis, which now
   ends on your master-factory and "Product Engineer" paragraphs; (2) the tree
   shaker; (3) out of tokens, closing on the job ask. Your two existing paragraphs
   are still there, almost word for word. I built the section around them.
2. **The master factory gives the section a through-line it didn't have before.**
   The argument runs in five steps: building the factory is the only engineering job
   left → factories outgrow you fast, so build them to plug into anything → nobody
   will design the master factory; each factory builds a better one → once the
   master factory exists, only the knowledge that goes *into its plugins* keeps its
   value → that's product management, and "Product Engineer" is the honest title in
   between. "Whatever goes into the plugins" is the phrase that pays off your intro
   definition, and it only works if the intro definition mentions plugins. A
   [suggested intro sentence](#what-the-intro-needs-for-this-to-land) is below.
3. **Keep "Recursive SASE Improvement" in the Conclusion, but plant its evidence in
   "What is SASE?". Don't move it to the Introduction.** In the Conclusion it does
   structural work. It's the only step that explains *how* "building factories is
   the only job" turns into "once the master factory is completed". Without it, the
   master factory appears out of nowhere. The *fact* behind it, that SASE is built
   with SASE, belongs in §1. Nearly every commit since late June was made by an
   agent SASE launched: 7,991 of 8,291 commits, and all 700 since November 1. That
   fact explains how one person produced the intro's commit count, and it sets up
   the Conclusion's payoff. [Full reasoning below](#where-recursive-sase-improvement-should-live).
4. **I used all five close records.** I did depart from some of their cue-card
   guidance, mostly because your two new paragraphs (master factory, Product
   Engineer) postdate the cue cards. The biggest departures: beat 1 is about 465
   words, not 200–280; the recursive line is now the *bridge* to the master factory
   rather than beat 1's last sentence; the `cyan` link is dropped; and talking to
   users is treated as PM work, not as part of the factory, following your
   2026-12-11 note over the older cue card. [Record-by-record accounting below](#record-by-record-what-i-used-and-what-i-didnt).

## The draft

Paste-ready for the `## 6. Conclusion` heading of `sase_blog_contents.md`. The
footnote labels follow the post's existing `[^x]` style. Two footnotes carry `TODO`
reminders in the same style as `[^b]`.

```markdown
## 6. Conclusion

SASE started as my attempt to take back some control. What I got instead, about a year later, is a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: building the software factory is the ONLY job we have left.

Let me clarify. I'm not saying that we can stop talking to users or stop learning the market we work in. Those jobs never needed a Software Engineer, though (a good PM was always doing them too). I mean the work that used to need *us*: writing the code, reviewing it, debugging it, and shipping it. Agents write nearly all of my code now, and the rest is turning into parts of the factory. Code review, for example, is drifting away from reading diffs line by line and towards checking plans and outputs.[^gill] Somebody still has to build those checks, wire them together, and fix them when something slips through. That's the job. It's an interesting one. It just isn't the one I was so proud of.

The first thing building a factory taught me is how fast it outgrows you. Those commit counts in the intro came from a project with about one user. When agents write the code, even a one-person project reaches monorepo scale in months, and tools for merging, navigating, and reviewing huge codebases start to matter to teams that never thought they'd need them. If I were starting over, I'd plan for that scale from day one and keep the factory agnostic about everything it plugs into (the model, the VCS, the code host). A factory that only works with one of each can't be carried into a second company, let alone every company.

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already works this way: nearly every commit it has received since last summer was made by an agent that SASE launched.[^self] If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE.

Follow that chain far enough and you get the master factory. Once it exists, the only expertise that keeps its value may be whatever goes into the plugins: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That seems honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; other people turn it into something that keeps. I've spent the last year shaking a tree, and this post was my attempt at some jelly anyway. I hope it tasted good but, if not, I'm okay with that. I never claimed that SASE was ready for production use, and this post was never about that. It was about the interesting things that fell out of the tree. Take whichever ones you like. You don't need SASE to use them.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down; it's still how I write software every day. But a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose).

I'm still proud to call myself a Software Engineer, even if the job turned out to be building the factory. So, if this post rang true and your company needs help building its software factory, I'd be grateful for an introduction (my email is on my GitHub profile).

[^gill]: Harjot Gill on The Pragmatic Engineer: [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews). TODO: Confirm the "review plans and outputs, not every line" framing against the episode transcript before publishing!
[^self]: TODO: Re-derive on publish day! Last measured 2026-12-11: 7,991 of the 8,291 commits to the sase repo since 2026-06-27 (when agent commit trailers began) carry a `SASE_AGENT=` trailer, including all 700 since 2026-11-01. The rest are release-automation commits.
[^jackson]: Jackson used the line to describe himself by 1987. Beck credits him whenever he repeats it, including on [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software) (around 2:22:33).
```

Word counts (body only, excluding footnotes and the heading): beat 1 is about 465
words, beat 2 about 110, and beat 3 about 115, for a total of about 690. That's above the 350–550 target
from the 2026-12-09 cue-card report, which was set before the master-factory and
Product Engineer paragraphs existed. The [trim plan](#if-it-runs-long) gets it to
about 550 without losing the arc.

## Why it's shaped this way

### The argument, one step per paragraph

| ¶ | Job | What it pays off |
| --- | --- | --- |
| 1 | The thesis, stated once, in your words | The intro's "take back some control" line: you went looking for control and found a narrower job |
| 2 | Scope and the obvious objection, then the honest cost | Your 2026-12-11 note ("the jobs that a SWE was once needed for… Talking to users… does not count"). Review and debugging become parts of the factory. "It just isn't the one I was so proud of" is the cost, tied to the intro's first line |
| 3 | The lived lesson: scale and agnosticism | The intro's commit counts (pointed back to, not re-quoted) and your 2026-12-08 annotation ("emphasize the need to be VCS agnostic and think about scaling much sooner"). Its last line ("…let alone every company") sets up the master factory |
| 4 | The mechanism: factories build factories | "SASE's purpose is to build the next SASE", now tied to an outcome readers can use (judge a factory by how well it builds the next one) instead of sitting alone as an aphorism |
| 5 | The endpoint: master factory → plugin knowledge → PM → Product Engineer | Your intro definition. "Whatever goes into the plugins" is the hinge. Your paragraph about the title follows almost unchanged |
| 6 | Tree shaker: permission to borrow | Humble about the product, confident about the ideas. One clause on readiness, no re-arguing of §4 |
| 7–8 | Status, proof of life, issue link, job ask | The intro's first line ("proud to call myself a Software Engineer"), resolved: the pride survived, the job changed |

### Two structural choices worth defending

**The pride arc closes.** The post opens with "I've always been proud to call myself
a Software Engineer" and "my attempt to take back some control." The draft answers
both: ¶1 says the attempt produced a conclusion rather than control; ¶2 names the
cost ("it just isn't the one I was so proud of"); the last paragraph resolves it ("I'm
still proud to call myself a Software Engineer, even if the job turned out to be
building the factory"). That last sentence also sets up the job ask, as your
2026-12-11 cue asked ("one setup sentence, tie to 'proud to call myself a Software
Engineer'").

**The two "only"s don't contradict each other; they're two stages.** Your draft says
both "building the factory is the ONLY job we have left" and "once the master factory
has been completed, market and domain knowledge may be the only types of expertise
that continue to hold value." Read together they make a timeline: *now*, the only
engineering job is building factories; *later*, once the factories have built the
master factory, even that job is gone and only plugin knowledge remains. ¶4 (factories
build factories) is what connects the two stages. Without it, a careful reader will
ask "who completes the master factory, then?" The answer, *the factories do*, is also
the honest reason the conclusion is "somewhat depressing": the job that's left has an
expiration date.

### Master factory vs. the other factories readers will have heard of

"Software factory" is a crowded term by late 2026 (the 2026-12-11 *Beyond the Agent
Harness* brief lists Hua's factory harness, Dan Shapiro's "dark factory", Factory.com,
StrongDM, and Uber). The master factory is a different idea, and the distinction is
worth one clause in the **intro**, not the Conclusion:

- A **dark factory** is about *autonomy*: humans neither write nor review the code.
- A **master factory** is about *generality*: one factory, any company, with domain
  knowledge supplied by plugins.

That's the same move Domingos makes: one learner, any domain, with the data supplying
the specifics. It's also how the Conclusion can say "plugins" without explaining
anything. Hua's paper already separates an agent harness, a factory harness, and a
*domain layer* above them, so the master factory is a factory harness whose domain
layer is pluggable. That's a useful private sanity check, and per the prior brief,
it's a §1 citation, not a Conclusion one.

## What the intro needs for this to land

The Conclusion assumes the intro (a) names the master factory, (b) says the domain
knowledge comes in through **plugins**, and (c) admits nobody has built one. The
draft never re-defines it. A suggested intro sentence, for inspiration only (the
intro task `^define-master-factory` owns the real wording):

> In *The Master Algorithm*, Pedro Domingos argues that a single, universal learning
> algorithm could, in principle, derive all knowledge from data. I'll borrow his
> framing: a *master factory* is a software factory general enough to plug into any
> company, with plugins supplying the domain and market knowledge that company runs
> on. Nobody has built one yet, and SASE certainly isn't one. But I think it's where
> all of this is heading.

Two cautions:

- **Verify the Domingos wording against the book** before quoting it directly.
  Secondary sources render his hypothesis as a single algorithm that can derive "all
  knowledge in the world — past, present, and future — from data" (UW Q&A, 2015).
- **Avoid his "last thing we'll ever have to invent" line.** A strategy+business review
  attributes it to the book's final chapter. It is the obvious echo for "the master
  factory is the last factory anyone builds," but it reads like I.J. Good's
  "ultraintelligent machine" line. That pushes readers toward the AI-takeoff reading
  the recursive record's cue card warned against. The Conclusion gets the same effect
  more quietly with "the job that's left has an expiration date" (implied by ¶4–5).

## Where "Recursive SASE Improvement" should live

**Recommendation: split it.** Plant the fact in §1, keep the purpose in the
Conclusion, and leave it out of the Introduction.

| Option | For | Against | Verdict |
| --- | --- | --- | --- |
| **Introduction** | The purpose claim is memorable, and up front it frames SASE as a stepping stone, which pre-softens §4 | The intro is already the most crowded part of the post: pride paragraph, SASE definition, meta-harness footnote, stats, SASE-paper namesake, Richard Bach quote, factory definition, and now the master factory. Stated cold, "SASE's purpose is to build the next SASE" reads as either navel-gazing or an AI-takeoff claim before readers know what SASE is. It also promises something the body doesn't deliver (the body is a tour, not a v2 plan) | ✂️ No |
| **§1 "What is SASE?"** (the whole record) | It's a true, concrete fact about SASE. Self-hosting explains how ~1 user produced ~19K commits | As a *purpose* it's out of place in a "what is it" section. Moving all of it leaves the Conclusion with no bridge from "only job" to "master factory completed" | Partial: the fact only |
| **Conclusion** (where it is now) | It does structural work there (¶4 → ¶5). After the factory argument, it reads as engineering (a self-hosting compiler), not as a singularity claim | Without evidence it's just an aphorism, and the 2026-12-09 cue card said to cut it if it had no outward outcome | ✅ Keep the purpose here |

**What to put in §1:** one sentence, something like *"SASE is self-hosting: since
late June, nearly every commit to SASE was made by an agent SASE launched."* If you
plant it there, change ¶4 of the draft to point back instead of restating it:

> So where does this end? I don't think anyone sits down and designs the master
> factory. I think it gets bootstrapped, the way a compiler eventually compiles
> itself, with each factory's most important product being a slightly better
> factory. Remember that SASE is mostly built by SASE. If I'm honest about what SASE
> is for, it's this: SASE's purpose is to build the next SASE.

Then move the `[^self]` footnote to §1.

**If you still move the whole record to §1,** ¶4 becomes a callback
("…which is why I said SASE's real purpose is to build the next SASE") and keeps its
bridging job. The one version that fails is moving it out entirely and leaving ¶4
with nothing in its place.

**The rename tease** (your open 2026-11-22 question, "With a different name than
SASE?") stays in §4's opener, where you've already drafted it ("…At least in its
current form and name"). The Conclusion says "the next SASE" and nothing more. Readers
who read §4 will catch the echo, and the post teases the rename only once.

## Record by record: what I used and what I didn't

| Record | Used? | How | Departures from its notes, and why |
| --- | --- | --- | --- |
| **SWEs Only Build Factories Now** (⚓, beat 1) | ✅ Claim almost verbatim, opening the section | ¶1–2. The 2026-12-11 scope note drives ¶2 ("jobs that a PM traditionally was not assigned to") | **(a) Length:** about 465 words vs. the cue's 200–280, because your master-factory and Product Engineer paragraphs didn't exist when the cue was written and they're the best part of the beat. **(b) Objection:** the cue said talking to users "becomes part of the factory." Your later 12-11 note says talking to users isn't SWE work at all, so ¶2 gives it to the PM and folds only review and debugging into the factory. **(c) "Skip redefining the factory"** is honored: ¶5 *uses* the intro's definition and doesn't restate it |
| **Monorepo Tools are Trending** (📎 → factories) | ✅ ¶3 | The reworded 12-08 claim (one-person project → monorepo scale → VCS-agnostic, plan for scale from day one) points back to the intro's counts instead of re-quoting them | **(a)** I kept one clause of the tools forecast ("tools for merging, navigating, and reviewing… start to matter"), which the cue said to skip. It's the record's title, and you overrode its ✂️ Cut to keep it, so a half-sentence seemed fair. Cut it first if the section runs long. **(b) The Harjot Gill link** moved to ¶2's review sentence, where its point (review moves to plans and outputs) does more work. **(c) The `cyan` link is dropped:** sase-org/cyan is still a blocked `[?]` idea task. Linking an unbuilt repo from the last section of a launch post is a promise your time budget (beat 3) contradicts. **(d)** I generalized "VCS-agnostic" to "agnostic about everything it plugs into (the model, the VCS, the code host)" so the paragraph sets up the master factory's "plug into any company" |
| **Recursive SASE Improvement** (📎 → factories) | ✅ ¶4, claim verbatim | Tied to an outward outcome (factories are judged by the factory they build next; that's how the master factory gets made) and backed by a receipt (`[^self]`) | **(a) Position:** the cue wanted it as beat 1's *last* sentence. Your Product Engineer paragraph ("I bet it sticks") is a much better beat-1 ending, so the recursive line became the bridge *into* the master factory. **(b)** "Recursive self-improvement" never appears. The image is a self-hosting compiler, which engineers hear as engineering. **(c) Rename question:** resolved in favor of §4 owning it ([above](#where-recursive-sase-improvement-should-live)) |
| **Tree Shaker Not a Jelly Maker** (⚓, beat 2) | ✅ ¶6 | Jackson/Beck credit from the 2026-12-11 attribution note, a half-sentence gloss, past tense ("this post was my attempt at some jelly"), "(or even individual use)" removed | **Dropped "To the contrary, it likely never will be"**: §4's opener owns "might never be," and saying it twice is the "second apology" the cue warned against. Added "You don't need SASE to use them" to make the permission to borrow explicit |
| **Out of Tokens** (⚓, beat 3) | ✅ ¶7–8, the 2026-12-11 claim almost verbatim | Status → proof of life → issue link → job ask as the closer, with the proud-Software-Engineer setup sentence your 12-11 cue asked for | **(a)** Split into two short paragraphs so the job ask gets its own line. **(b)** Added "(my email is on my GitHub profile)" as plain text, not a second link, because a job ask with no route is a dead end. Confirm that's the route you want ([verify list](#facts-to-verify-before-publishing)). **(c)** "Shape v2" and "steal" stay out, per the 12-11 rewrite. Beat 2's "take whichever ones you like" covers borrowing |

I didn't use any of the four section-level hints that would have added content: polls,
dollar figures, speedup numbers, or the *Beyond the Agent Harness* citation. Polls are
dead (Discussions is off, and the chooser replaced them). Dollar figures and speedups
were ruled out by the cue cards. The paper has no claim about jobs, and its citation
home is §1.

## If it runs long

To get from about 690 to about 550 words, cut in this order:

1. ¶3's tools clause (", and tools for merging, navigating, and reviewing huge
   codebases start to matter…"). Saves about 20 words.
2. ¶2's last three sentences, keeping "That's the job." Saves about 15 words. This
   loses the explicit cost line, so keep it if the pride arc matters more to you than
   length (I think it does).
3. Merge ¶4 and ¶5: drop "So where does this end?" and the compiler clause, and start
   with "Each factory's most important product is a slightly better factory…". Saves
   about 30 words.
4. ¶6: drop "Some people knock the fruit loose; other people turn it into something
   that keeps." Saves about 15 words. Only do this if you add a gloss elsewhere, since
   the idiom isn't common.
5. ¶7: drop "To be clear, I'm not winding it down;" and keep "it's still how I write
   software every day". Saves about 10 words.
6. ¶2: drop the review example and its footnote ("Code review, for example, is
   drifting away… outputs.[^gill]"). Saves about 20 words. The Harjot Gill link then
   moves to ¶3, after "…start to matter to teams that never thought they'd need
   them", or is dropped.
7. ¶3: drop its last sentence ("A factory that only works with one of each…"). Saves
   about 15 words, but ¶5's "plug into any company" setup gets weaker.

Don't cut ¶4 entirely. It's the hinge between the two "only"s.

## Alternate lines to try out loud

- **¶1 opener, if "take back some control" lands too hard:** "I've recently come to a
  somewhat depressing conclusion." (This is the original claim's opener.)
- **The cost, ¶2, if "the one I was so proud of" is too sentimental:** "It's a good
  job. It just isn't the one I signed up for."
- **¶5 hinge, plainer:** "Once it exists, the only expertise left may be the stuff
  you'd write into its plugins: your users, your product, your market."
- **Last line, if you'd rather end on the intro's "control" thread than the job ask:**
  "I set out to take back some control. I'm not sure I got any. But I did figure out
  what the job is now, and I'd like to keep doing it." (This puts the ask before the
  last line and breaks your 12-11 rule that the job ask closes the section, so use it
  only if that rule bends.)
- **"Product Engineer" with a source**, if you want ¶5's "the industry seems to have
  taken a liking to" backed up: Boris Cherny's widely repeated remark that the
  "software engineer" title may give way to "builder" or "product manager," or
  Gartner's October 2026 note "Evolve Software Engineers Into the 'Product Engineer'
  Archetype". Both are unverified here (see below). My recommendation is no link: the
  paragraph is a hunch in your voice ("I bet it sticks"), and a citation makes it
  sound like a claim you have to defend.

## Facts to verify before publishing

| Fact in the draft | Status | Evidence |
| --- | --- | --- |
| Agent-trailer receipts in `[^self]` | ✅ Measured 2026-12-11. Re-derive on publish day | `git log` on the sase repo: 7,991 of 8,291 commits since 2026-06-27 09:19 −0400 carry `^SASE_AGENT=`, and 700 of 700 since 2026-11-01. A sample of the commits without a trailer were Release Please / `github-actions[bot]` commits |
| Harjot Gill: review moves from lines to plans and outputs | ⚠️ From the episode description and search summaries only | The Pragmatic Engineer #84, "Software factories and code reviews". Bryan's ref note marks it finished (2026-11-21), with no annotations. Check the transcript |
| Jackson line; Beck credits Jackson | ✅ Prior consolidated research (2026-12-11) | `research:202612/tree_shaker_quote_attribution/tree_shaker_quote_attribution.md`. Jackson in US press by 1987; Beck on The Pragmatic Engineer around 2:22:33 |
| Issue chooser at `/issues/new/choose` | ⚠️ Landed on master (`2cd570c338`); live check still pending | `sase_blog_launch.md` `^polls-preview` (verify from a non-collaborator account) |
| "My email is on my GitHub profile" | ⚠️ Confirm | 12-11 cue: "email already on Bryan's GitHub profile (or LinkedIn); confirm before publish" |
| "About a year later" / "the last year" | ✅ Close enough | The sase repo's first commit is 2026-02-14, and gai's history goes back further. The planned launch is 2027-01-12 |
| Domingos's hypothesis wording (intro only) | ⚠️ Secondary sources only | UW News Q&A (2015); strategy+business review. Check against the book |
| Cherny "builder / product manager" quote (optional) | ⚠️ Secondary sources only; the primary interview wasn't confirmed | CNN syndication (keyt.com, 2026-11-15); study-notes blog. The Digit article and the Gartner abstract both returned 403 |

## Sources

Vault and research (read-only):

- `~/bob/sase_blog_contents.md`: the spine, intro, and current Conclusion paragraphs
- `~/bob/sase_blog_zettel/{swes_only_build_factories_now,monorepo_tools_are_trending,recursive_sase_improvement,tree_shaker_not_a_jelly_maker,out_of_tokens,swes_build_the_software_factory,inspired_by_the_sase_paper,teach_to_learn_quote}.md`
- `~/bob/sase_blog.md` (`^first-myth`: "SASE's purpose: To build the next SASE from scratch") and `~/bob/sase_blog_v1_draft.md` (`^define-master-factory`, `^v1-conclusion`)
- Bryan's annotations on `ref/notes/sase_blog_zettel_section_close_261209__v3` and `…_261211` (via `bob ref show`)
- Prior consolidated research: `research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md`, `research:202612/beyond_the_agent_harness_paper_brief/beyond_the_agent_harness_paper_brief.md`, `research:202612/tree_shaker_quote_attribution/tree_shaker_quote_attribution.md`, `research:202612/out_of_tokens_issue_intake_and_job_ask/out_of_tokens_issue_intake_and_job_ask.md`
- The sase repo's `git log` (agent-trailer counts)

Web:

- [Software factories and code reviews (The Pragmatic Engineer)](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews)
- [How Kent Beck shapes the software engineering industry (The Pragmatic Engineer)](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software)
- [A Q&A with Pedro Domingos, author of 'The Master Algorithm' (UW News, 2015)](https://www.washington.edu/news/2015/09/17/a-q-a-with-pedro-domingos-author-of-the-master-algorithm/)
- [One Algorithm to Rule Them All (strategy+business)](https://strategy-business.com/blog/One-Algorithm-to-Rule-Them-All)
- [The Master Algorithm (Wikipedia)](https://en.wikipedia.org/wiki/The_Master_Algorithm)
- [Meet the miso-making engineer behind Anthropic's biggest hit (CNN via KEYT, 2026-11-15)](https://keyt.com/news/money-and-business/cnn-business-consumer/2026/11/15/meet-the-miso-making-engineer-behind-anthropics-biggest-hit/)
- [Evolve Software Engineers Into the "Product Engineer" Archetype (Gartner abstract; 403 to fetch)](https://www.gartner.com/en/documents/8453013)
- [How AI turns software engineers into product engineers (Atlassian)](https://www.atlassian.com/blog/artificial-intelligence/how-ai-turns-software-engineers-into-product-engineers)
