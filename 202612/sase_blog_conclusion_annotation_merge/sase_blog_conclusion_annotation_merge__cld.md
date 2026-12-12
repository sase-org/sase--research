# SASE blog Conclusion: the revision your annotations ask for

> **Research query:** I finished reviewing the Conclusion recommended in
> `sase_blog_master_factory_conclusion.md`, and my annotations are in
> `ref/chat/sase_blog_master_factory_conclusion.md`. Help me update the "Conclusion"
> section of `~/bob/sase_blog_contents.md` to reflect the intent of those annotations.
> I like a lot of what was recommended, but several changes are needed. Make sure you
> agree with my annotations. You can disobey one for a strong reason, but justify it.

## Bottom line

1. **The [revised section](#the-revised-section) is ready to paste.** It follows all
   ten annotations. Text you didn't mark is unchanged, except where items 2 and 3 say
   otherwise.
2. **I agree with all ten annotations.** Three of them leave a gap if you apply them
   literally, so I repaired the sentence next to each one:
   - "What I got **instead**" has nothing to point back to once the sentence before it
     is gone.
   - "**So** if this post rang true…" followed from "the job turned out to be building
     the factory." It doesn't follow from "even if I'm one of the last."
   - The dropped review sentences were the only place that said engineers still build
     the factory's parts. The monorepo paragraph now has to say it, which is the job
     your annotation gives it.
3. **I went further than you asked in three places.** All are easy to undo.
   - I moved "even if I'm one of the last" to the very end of the post.
   - I changed "reaches monorepo scale" to "runs into monorepo problems," because the
     sentence now sits next to Anthropic's real monorepo.
   - I added one sentence to the closing paragraph: "The good news is that there are
     plenty of factories left to build."
4. **I found the podcast you half-remembered.** It's the Harjot Gill episode of The
   Pragmatic Engineer, at 18:44. Use it *and* the Scion post, because
   [each one supports a different half](#the-monorepo-paragraph) of the paragraph.
5. **Two things in the last report need correcting.** Its commit-count footnote was
   wrong about the leftover commits. Also, your GitHub email doesn't appear to people
   who are logged out. [Details](#corrections-and-open-checks).

I did not edit `~/bob/sase_blog_contents.md`. Four researchers are working on this
request at once, and your work log says a planner makes the edit.

## The revised section

This replaces the two prose paragraphs under `## 6. Conclusion`. Keep the heading and
the `→ [[sase_blog_zettel/…]]` links below them.

```markdown
What I got, after about a year of building SASE, is a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: **Building the software factory is the ONLY job we have left.**

Let me clarify what I mean by "only". I mean the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too), and knowing your market still matters as much as it ever did. But the work that used to need *us* is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

The first thing building a factory taught me is how fast it outgrows you. When agents write the code, even a one-person project runs into monorepo problems in months. Small teams are about to need the kind of tooling that companies like Netflix and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The team of seven that [built Anthropic's in-house replacement for git](https://www.anthropic.com/engineering/redesigning-source-control) in five months admits that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude "no".

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already works this way: nearly every commit it has received since last summer was made by an agent that SASE launched.[^self] If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😂).

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be whatever goes into the plugins: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That seems honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and this post was my attempt at making some jelly anyway. I hope it tasted good but, if not, I'm okay with that. This post was never about SASE being ready. It was about the interesting things that fell out of the tree. Take whichever ones you like. You don't need SASE to use them.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose).

The good news is that there are plenty of factories left to build. If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)). I'm still proud to call myself a Software Engineer, even if I'm one of the last.

[^gill]: Harjot Gill on The Pragmatic Engineer: [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews). His short version (around 25:15) is that human *code* review is dead, but human review isn't.
[^scale]: Harjot Gill again, around 18:44 in the same episode. In October 2026, Anthropic's source control team also wrote: "we anticipate that this class of problems will become more commonplace over the next six to 12 months."
[^self]: TODO: Re-derive on publish day! Last measured 2026-12-12: 7,980 of the 8,331 commits to the sase repo since 2026-06-27 (96%) carry a `SASE_AGENT=` marker, including 725 of the 728 since 2026-11-01.
[^jackson]: Jackson used the line to describe himself by 1987. Beck credits him whenever he repeats it, including on [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software) (around 2:22:33).
```

## Each annotation, and what I did

| # | Your annotation | Agree? | What changed, and why |
| --- | --- | --- | --- |
| 1 | "I opened this post by admitting…" isn't great | ✅ Yes | **Dropped.** It narrates the post instead of making a point. It also spent the intro callback eight paragraphs early, and your 12-11 note on `out_of_tokens` allows at most one. The last line now does that job alone. |
| 2 | "What I got instead…" is okay | ✅ Yes, with a repair | **Kept and repaired.** "Instead" and "later" both leaned on the sentence you cut. "What I got, after about a year of building SASE, is…" keeps your wording and stands on its own, including for a reader who skipped to the end. |
| 3 | Bold the "ONLY job" line | ✅ Yes | **Bolded,** with the capital "B" you already used in the contents file. It's the only bold in the section. |
| 4 | Keep the first part of the "only" paragraph, drop the rest | ✅ Yes | **Cut after "plans and outputs."** The last cut sentence, "It just isn't the one I was so proud of," also contradicted your closing "I'm still proud." |
| 5 | Drop "The commit and line counts…" | ✅ Yes | **Dropped.** The intro already makes the "~1 user" joke. |
| 6 | Drop "If I were starting over…"; cite Scion or the podcast instead; the point is that SWE expertise is still needed | ✅ Yes | **Replaced with two sentences and both sources.** [Reasoning below](#the-monorepo-paragraph). This also brings back the claim your record actually makes, that monorepo tools are about to matter to more people. |
| 7 | Append "(RSI = Recursive SASE Improvement 😂)" | ✅ Yes | **Appended, before the period.** An older cue said never to write "recursive self-improvement" because readers would hear an AI-takeoff claim. The joke never spells that phrase out, and it shows you know how the line sounds. |
| 8 | "attempt at making some"? | ✅ Yes | **Changed.** "Attempt at some jelly" reads like a missing word. |
| 9 | Not in love with "the job turned out to be building the factory"; maybe "even if I'm one of the last." | ✅ Yes, and moved | **Your line is now the last sentence of the post.** [Reasoning below](#the-closing-paragraph). |
| 10 | Link the GitHub profile | ✅ Yes | **Linked** to `https://github.com/bbugyi200`, which loads. See the [email caveat](#corrections-and-open-checks). |

## The monorepo paragraph

You named two possible sources. Both are in your library, both marked read:

- **The Scion post:** [Redesigning source control at Anthropic](https://www.anthropic.com/engineering/redesigning-source-control),
  2026-10-13 (`ref/blogs/redesigning_source_control.md`, 18 highlights).
- **The podcast:** [Software factories and code reviews with Harjot Gill](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews),
  2026-11-18 (`ref/blogs/software_factories_and_code_reviews_with_harjot_gill.md`, no
  highlights). Your `^monorepo-tools-zettel` task from 2026-11-21 links it to the
  monorepo record, so I'm confident it's the one you meant.

The paragraph needs two things to be true, and neither source covers both:

| Claim | Best source | What it says |
| --- | --- | --- |
| Small teams will soon need big-company tooling | **Gill, 18:44** | The tooling Netflix and Facebook needed "to ship at scale is something that small teams are going to need now with AI." |
| Building that tooling still takes engineers | **Scion post, p. 13** | "Very often, we found that the role of the engineers was to tell Claude 'no.'" Engineers "still supplied the invaluable understanding of the high-level inter-system components and the design-level tradeoffs." |

**Don't cite Gill for the second claim.** At 43:00 in the same episode he argues close to
the opposite: distributed systems are "now far easier to build," don't need "much
handholding," and are "super cheap now." A reader who knows the episode could use that
against you.

**The Scion post is a good fit because it concedes your point first.** All of its
engineers "would now rate Claude as better at writing code than them." That matches your
previous paragraph, where writing the code is no longer our job, and then shows what's
left.

Choices I made in the wording:

- **I left the name "Scion" out.** Google open-sourced a different
  [Scion](https://github.com/GoogleCloudPlatform/scion) in April 2026, and it runs Claude
  Code and Gemini CLI agents in parallel. Readers of a post about a meta-harness may well
  know that one. "Anthropic's in-house replacement for git" avoids the mix-up. If you want
  the name, write "Anthropic's Scion, its in-house version control system."
- **"Runs into monorepo problems," not "reaches monorepo scale."** You didn't mark this
  phrase, so this is my change. The Scion post describes 30,000 merges a day and says its
  ideas only make sense for "truly enormous monorepos." Earlier research in this repo
  (`202610/agent_factory_merge_discipline_reading_list`) put SASE at 43 merges a day,
  "nowhere near the monorepo's regime." With that link one sentence away, "scale" invites
  an easy correction. "Problems" is something you can defend from experience.
- **The old advice to be agnostic about model, VCS and code host is gone,** as you asked.
  The intro already calls SASE model-agnostic, and §3.7 covers plugins.

One caution: I'm a Claude model recommending a post by Anthropic that praises Claude. You
named the source before I did, and the quotes above let you check the fit yourself. If
naming Claude feels off in a model-agnostic post, "admits that their agents write better
code than they do, but…" works too.

## The closing paragraph

Your line is better than the one it replaces, for three reasons:

- **It finishes the post's first sentence.** The post opens "I've always been proud to
  call myself a Software Engineer." It now ends "I'm still proud to call myself a Software
  Engineer, even if I'm one of the last." The last word of the essay is "last."
- **It adds something.** "The job turned out to be building the factory" repeats the bold
  line from paragraph 1. "One of the last" says what that thesis means for you.
- **It's conditional.** "Even if" makes it a feeling, not a forecast you'd have to defend.

The problem is where it goes. These are the versions I compared:

| Version | Verdict |
| --- | --- |
| **A. Straight swap:** "…even if I'm one of the last. So if this post rang true…" | ❌ "So" no longer follows. The post's final words are still "(my email is on my GitHub profile)." |
| **B. Ask first, your line last** | ✅ **Recommended.** The ask still gets the closing paragraph, and the strongest sentence gets the last position. |
| **C. Your line, a bridge, then the ask:** "…even if I'm one of the last. But there are plenty of factories left to build before then. If this post rang true…" | 🟡 **The fallback** if you want the ask to be the last thing read. |
| **D. "…even if I turn out to be one of the last."** | ❌ Safer, but the rhythm is weaker. |

Version B bends one earlier rule. Your 12-11 note says "the job ask as closer," and here
the ask is one sentence short of the end. I think that's worth it. The ask is still the
only request in the paragraph, and a post should not end on a parenthetical about where to
find an email address.

I also added one sentence: **"The good news is that there are plenty of factories left to
build."** It does three jobs:

- It answers "a somewhat depressing conclusion" from the section's first line.
- It gives the reader a reason for the ask: if factories are the only job left, companies
  need people to build them.
- It supplies the forward-looking note you highlighted on page 12 of the cue-card report.
  The section otherwise stacks three downbeats.

If it feels too cheerful, cut it. The paragraph still works starting at "If this post rang
true."

## Corrections and open checks

**Corrections to the last report**

- **The commit footnote was misleading.** It said the commits without a `SASE_AGENT=`
  marker were "release-automation commits." That's true of the 3 since November 1. But 316
  of the 351 since June 27 are ordinary commits, such as "chore: Format with prettier." I
  removed the claim and re-measured on 2026-12-12. "Nearly every commit" still holds: it's
  96% since June 27, and 99% or more in October, November and December.
- **The review footnote's TODO is resolved.** In the transcript (25:15), Gill says "human
  code review is dead, but the human review is not dead." The newsletter's own summary says
  engineers will "spend more time reviewing the planning and final asset." That supports
  "checking plans and outputs," so the footnote no longer needs a TODO.

**Still to check before publishing**

| Item | Status |
| --- | --- |
| Email on your GitHub profile | ⚠️ **Set, but it doesn't appear on the logged-out page.** An engineer who is signed in will see it. A recruiter without a GitHub account won't. Consider adding an email or LinkedIn link at your profile's website, or linking LinkedIn next to GitHub. |
| "Master factory" definition in the intro | ⚠️ **Still open** (`^define-master-factory`). Paragraphs 4 and 5 don't work without it, and it has to mention plugins. |
| The post's first sentence | ⚠️ **Keep "I've always been proud to call myself a Software Engineer"** when you rewrite the intro (`^intro-v1`). The new last line depends on it. |
| `[^self]` counts | ⚠️ Re-derive on publish day. |
| Podcast timestamps | ⚠️ They come from the Spotify transcript in your vault, which was machine-generated. Listen at 18:44 and 25:15 once. The draft only paraphrases Gill, so nothing depends on exact words. |
| Issue link | 🟡 The repo is public with issues on. Logged-out visitors get sent to a login page first. |
| Scion quote in `[^scale]` | ✅ Matches your saved PDF (p. 16) and the live page. |

**Length:** about 650 words, down from about 685. That's still above the 350–550 you
highlighted in the cue-card report, but that range came before the master-factory and
Product Engineer paragraphs. If you want to cut more, drop "Some people knock the fruit
loose; others turn it into something that keeps." first, then the "good news" sentence.

## Notes for whoever makes the edit

- Replace the text from "It is not enough to say…" through "I bet it sticks." Leave
  everything from `→ [[sase_blog_zettel/swes_only_build_factories_now|…]]` down.
- I tested this on a scratch copy of the note as of 2026-12-12 (`4e84642a…`). All eight
  footnotes have exactly one definition each, and the new labels don't collide with `[^1]`,
  `[^2]`, `[^a]` or `[^b]`.
- 🎉 was missing from the text of your PDF export of the last report, so 😂 may be too. It's
  fine in Markdown.
- No accepted SASE decision governs blog prose. I checked the full decisions roster.

## Sources

- **Your annotations:** `~/bob/ref/chat/sase_blog_master_factory_conclusion.md` (10
  highlights, synced 2026-12-12), and the report they annotate,
  `research:202612/sase_blog_master_factory_conclusion/sase_blog_master_factory_conclusion.md`.
- **Your notes:** `~/bob/sase_blog_contents.md`, `sase_blog_v1_draft.md`, the five close
  records in `sase_blog_zettel/`, `done/sase_blog_done.md#^monorepo-tools-zettel`, and your
  highlights in `ref/chat/sase_blog_conclusion_cue_cards.md`.
- **Scion post:** quotes checked against `lib/blogs/redesigning_source_control.pdf`. The
  live page loads without a login and matches.
- **Gill episode:** the full transcript saved in your vault, plus the newsletter page's
  summary.
- **Google's Scion:** [InfoQ, April 2026](https://infoq.com/news/2026/04/google-agent-testbed-scion)
  and [DevOps.com](https://devops.com/googles-scion-gives-developers-a-smarter-way-to-run-ai-agents-in-parallel/),
  read as search summaries only.
- **Commit counts:** `git log origin/master` in the sase repo at `bb33511081`.
- **GitHub checks:** the public profile page and repo settings, 2026-12-12.

Library check: 2 of 2 cited references already in your library (2 finished).
