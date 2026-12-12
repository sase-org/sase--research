# SASE blog Conclusion: annotation pass on the master-factory draft

> **Research query:** Update the "Conclusion" section of `~/bob/sase_blog_contents.md`
> to reflect Bryan's Highlights annotations on
> `ref/chat/sase_blog_master_factory_conclusion.md` (the master-factory draft). Agree
> with those annotations unless there is a strong reason not to, and justify any
> disobedience. Produce a paste-ready replacement for `## 6. Conclusion`.

This is an independent researcher report (`__grk`). It does not consult sibling swarm
reports. Shared inputs are the consolidated master-factory draft, the ten Highlights
comments, the live vault spine and zettels, and prior research on the tree-shaker
quote, the Out of Tokens beat, and Scion.

![The annotated Conclusion runs from the factory thesis through a Scion existence proof, the next-SASE bootstrap, plugins, jelly, and a pride-plus-ask close](argument_rewrite__grk.png)

**Caption.** Keep the categorical factory thesis, scope "only" as SWE-exclusive work,
and replace the scale-from-day-one lesson with Anthropic's Scion as proof that
engineers still build the monorepo tools. Then bootstrap to the next SASE, pay off
plugins as Product Engineer, offer the jelly, and close proud — even if one of the
last — with a linked GitHub ask. Rendered size: 448.9 × 838 px; fit 100%. Mermaid CLI
`@mermaid-js/mermaid-cli@12.0.0`.

## Bottom line

1. **Paste the [draft below](#the-annotated-draft) into `## 6. Conclusion`.** About 580
   words plus footnotes. It keeps the parts Bryan marked as good, applies every
   requested edit, and rewrites only what those edits force (the orphaned "What I got
   instead" opener, and the whole monorepo paragraph whose *job* he changed). The
   vault file is **not** edited from this report; four researchers would race. The
   zettel map under the prose stays.
2. **All ten annotations are taken.** Two are implemented by rewriting rather than by
   surgery, because deleting the marked sentences would leave a broken paragraph. Those
   rewrites are [called out](#annotation-by-annotation) as consequences of his intent,
   not disagreements with it. No annotation is refused.
3. **The closing line is Bryan's candidate.** After comparing it with the factory
   draft's "even if the job turned out to be building the factory" and with tighter
   variants, **"I'm still proud to call myself a Software Engineer, even if I'm one of
   the last"** is the better last setup sentence: it answers the intro's pride
   paragraph, pays off "somewhat depressing," and lets the job ask be the actual last
   sentence. Do not over-explain what "the last" modifies.
4. **The buried podcast is Harjot Gill.** It is already the `[^gill]` citation on the
   review-drift sentence Bryan liked. The new paragraph cites Anthropic's Scion post
   instead of citing Gill twice. Do not link `sase-org/cyan` (blocked, unbuilt; the
   time budget in the next beat contradicts the promise).
5. **Keep Recursive SASE Improvement in the Conclusion.** Appending
   `(RSI = Recursive SASE Improvement 😄)` is itself evidence it stays. The 2026-12-09
   cue's ban on the phrase "recursive self-improvement" still holds: the joke names
   *SASE* improvement, which defuses the FOOM reading rather than inviting it.

Governing decision used as editorial calibration only:
`decisions:corpus-before-mechanism` (do not advertise cyan, an unbuilt VCS, from a
launch-post close). No accepted decision governs blog prose.

## The annotated draft

Paste-ready replacement for the `## 6. Conclusion` body of `sase_blog_contents.md`.
Footnote labels follow the post's existing `[^x]` style. Wiki-links after the prose
match the live spine; they are album navigation, not published copy.

```markdown
## 6. Conclusion

A year later, I've come to a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: **building the software factory is the ONLY job we have left.**

Let me clarify what I mean by "only". I mean the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too), and knowing your market still matters as much as it ever did. But the work that used to need *us* is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

The factory parts still have to be built, and that is still engineering. Anthropic's Scion replaced git for a monorepo written by swarms of agents; a seven-person team shipped the VCS, the review surface, and the rest of that stack in five months.[^scion]

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already works this way: nearly every commit it has received since last summer was made by an agent that SASE launched.[^self] If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😄).

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be whatever goes into the plugins: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That seems honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and this post was my attempt at making some jelly anyway. I hope it tasted good but, if not, I'm okay with that. This post was never about SASE being ready. It was about the interesting things that fell out of the tree. Take whichever ones you like. You don't need SASE to use them.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose).

I'm still proud to call myself a Software Engineer, even if I'm one of the last. If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on my [GitHub profile](https://github.com/bbugyi200)).

→ [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]]
  → [[sase_blog_zettel/monorepo_tools_are_trending|Monorepo Tools are Trending]]
  → [[sase_blog_zettel/recursive_sase_improvement|Recursive SASE Improvement]]

→ [[sase_blog_zettel/tree_shaker_not_a_jelly_maker|Tree Shaker Not a Jelly Maker]]

→ [[sase_blog_zettel/out_of_tokens|Out of Tokens]]

[^gill]: Harjot Gill on The Pragmatic Engineer: [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews) (2026-11-18; also the [Spotify episode](https://open.spotify.com/episode/4UgVFWty2I8hGAgSvT7pjC)). Transcript: "human code review is dead, but the human review is not dead"; humans review "higher order abstraction" and, at CodeRabbit, releases rather than PR diffs. The body sentence is a compression of that drift, not a quotation.
[^scion]: Anthropic, [Redesigning source control](https://www.anthropic.com/engineering/redesigning-source-control) (2026-10-13). A team of seven built Scion (in-house VCS) and Antique (code review), plus related systems, and migrated the monorepo off git in five months. They write that the design "really only make[s] sense for truly enormous monorepos, with either tens of thousands of engineers or swarms of agents prolifically writing code," and that "the role of the engineers was to tell Claude 'no'" on design-level tradeoffs. Finished in `ref/` as [[ref/blogs/redesigning_source_control]].
[^self]: TODO: Re-derive on publish day! Last measured 2026-12-12: 7,980 of the 8,311 commits to the sase repo since 2026-06-27 carry a `SASE_AGENT=` marker, including 725 of the 728 since 2026-11-01; the unmarked recent ones are Release Please / release-metadata commits.
[^jackson]: Jackson used the line as a self-description in US press by 1987. Beck credits him whenever he repeats it: 00:37:14–00:37:20 of [*Still Burning* S1E1 "Nobody Knows"](https://stillburningpodcast.com/episodes/nobody-knows.html) (publisher transcript) and around 2:22:33 of [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software). See `research:202612/tree_shaker_quote_attribution/tree_shaker_quote_attribution.md`.
```

Prose word count (heading, wiki-links, and footnotes excluded): **581**.

## Annotation-by-annotation

Ten Highlights comments, snapshot 2026-12-12T12:34:35Z, on
`ref/chat/sase_blog_master_factory_conclusion.md`. Each row is the comment, the
action, and whether this report agrees.

| # | Annotation | Action | Agree? |
| --- | --- | --- | --- |
| 1 | Opening "I opened this post by admitting that SASE may have been my attempt to take back some control" isn't great | Drop it | **Yes.** It recaps the intro's most vulnerable sentence from a distance ("admitting") and spends the Conclusion's first breath on a callback instead of a claim. |
| 2 | "What I got instead, about a year later, is a somewhat depressing conclusion" is okay | Keep the *content* | **Yes**, with a forced rewrite of the *syntax*. "What I got instead" needs the dropped sentence as its antecedent. New opener: "A year later, I've come to a somewhat depressing conclusion." That keeps "about a year later" and "somewhat depressing conclusion" and matches the zettel's own "I've recently come to a somewhat depressing conclusion." |
| 3 | "building the software factory is the ONLY job we have left" should be bold | Bold the claim after the colon | **Yes.** The live spine already did this; the factory draft had lost the bold. |
| 4 | Likes the "only" clarification through the Gill sentence; drop the rest of that paragraph | Keep through `[^gill]`; drop "Somebody still has to build those checks… It just isn't the one I was so proud of." | **Yes.** Those dropped sentences did two jobs: (a) assert that SWE still build the machinery, (b) spend the pride-cost early. (a) is now the Scion paragraph, with evidence. (b) belongs at the close. Keeping both would say the same thing twice, once as assertion and once as proof. The liked sentences are copied verbatim. |
| 5 | Drop "The commit and line counts in the introduction came from a project with roughly one user." | Drop | **Yes.** The intro already carries `~1 user` and `[^b]`. Pointing back at them is a recap, and this paragraph's job is no longer "personal scale cost." |
| 6 | Drop the "If I were starting over… agnostic about everything it plugs into…" sentences. Add a sentence or two citing Scion or the buried podcast. This paragraph is about SWE expertise still being needed to build monorepo/scalable tools. | Rewrite the paragraph around that purpose | **Yes**, including rewriting the un-highlighted leftover sentences ("The first thing building a factory taught me…", "When agents write the code…"). They belong to the old purpose (plan for scale; stay VCS-agnostic). The new purpose is existence proof that engineers still build the tools. Two sentences, Scion as the citation. Gill is the buried podcast and already carries `[^gill]`. |
| 7 | Append " (RSI = Recursive SASE Improvement \<laugh_emoji\>)" to "SASE's purpose is to build the next SASE." | Append, emoji = 😄 | **Yes.** The 2026-12-09 cue forbids the phrase "recursive self-improvement" because readers hear takeoff. "Recursive *SASE* Improvement" is a different expansion; the laugh marks it as a joke and is on-brand with 🤑 and 🎉. Fallback if a whole-read makes it feel cheap: move the parenthetical to a footnote. Do not drop it in v1. |
| 8 | Replace "attempt at some" with "attempt at making some"? | Replace | **Yes.** "Attempt at making some jelly" is the idiom; the question mark is caution, not doubt about the fix. |
| 9 | Doesn't love "the job turned out to be building the factory." Maybe "even if I'm one of the last." Think hard; the closing paragraph needs to be excellent. | Adopt his candidate | **Yes**, after the comparison in [The close](#the-close). |
| 10 | Link the GitHub profile on "my email is on my GitHub profile" | Link `https://github.com/bbugyi200` | **Yes.** Do not paste the address into the post; the annotation asks for a profile link. Confirmed 2026-12-12 via the GitHub API as the authenticated user: public email `bryanbugyi34@gmail.com`, bio "Open to SWE roles." An unauthenticated HTML fetch does not surface the address, so confirm in a private window before publish that visitors can see it. |

### Why the monorepo paragraph is a rewrite

Annotation 6 names a new *job* for the paragraph. Surgical deletion of the two
highlighted sentences would leave:

> The first thing building a factory taught me is how fast it outgrows you. When
> agents write the code, even a one-person project reaches monorepo scale in months.

That is still the old lesson (scale, then implied VCS-agnosticism). Bryan's comment
says the paragraph "is meant to address the fact that Software Engineering expertise
will still be needed to build these monorepo/scalable tools." Honoring that means
replacing the leftover sentences too.

The hinge from the previous paragraph is "parts of the factory." The new paragraph
answers: those parts still have to be built, and that is still engineering. Scion is
the receipt.

Claims checked against [[ref/blogs/redesigning_source_control]] (finished 2026-10-21;
18 highlights, 8 of Bryan's comments):

- In-house VCS named Scion; migrated the monorepo off git in five months, in the same
  window as Antique (code review), code search, and IAM.
- "A team of seven people built both Scion and Antique, not to mention half a dozen
  related systems, and fully migrated to them in five months."
- The design "really only make[s] sense for truly enormous monorepos, with either
  tens of thousands of engineers or swarms of agents prolifically writing code."
- Engineers "still supplied the invaluable understanding of the high-level
  inter-system components and the design-level tradeoffs"; "Very often, we found that
  the role of the engineers was to tell Claude 'no.'"

The last line is the best single-sentence support for Bryan's purpose. It lives in
`[^scion]`, not the body, so the body stays two sentences as requested.

**Not used:** `sase-org/cyan` (the 2026-12-09 cue asked to link it; the factory draft
already dropped it, correctly). It is a blocked task inspired by this post. Linking it
from the close of a launch post whose next paragraph says he is out of time would
promise work the time budget contradicts. `decisions:corpus-before-mechanism`.
Bryan's annotation asked for Scion or the podcast, not cyan.

**Gill as the buried podcast.** The 2026-11-21 note on
`sase_blog_zettel/monorepo_tools_are_trending.md` is "Link to references mentioned in
[[done/sase_blog_done#^monorepo-tools-zettel]]" — Gill plus cyan. Gill is a finished
`ref/` podcast (`ref/blogs/software_factories_and_code_reviews_with_harjot_gill.md`,
Spotify `4UgVFWty2I8hGAgSvT7pjC`, captured the same day as that zettel). He already
carries the review-drift sentence. Citing him again in the next paragraph would be
two footnotes for one guest. Scion is the new supporting material.

The body sentence Bryan liked — "checking plans and outputs" — is a compression, not
a quotation. The transcript says human *code* review is dead, human review of
"higher order abstraction" is not, and at CodeRabbit the reviewed unit is a release.
The footnote now records that, so the earlier "TODO: confirm against the transcript"
can close.

## The close

The factory draft ended:

> I'm still proud to call myself a Software Engineer, even if the job turned out to
> be building the factory. So if this post rang true…

Bryan does not love the first sentence's tail and offers "even if I'm one of the
last." He also says think hard.

**What the last paragraph has to do**

1. Callback the post's first sentence: proud to call himself a Software Engineer.
2. Land "somewhat depressing" without restating the thesis.
3. Leave the job ask as the actual last sentence (2026-12-11 Out of Tokens rewrite:
   ask as closer; one setup sentence tied to that pride line).
4. Sound proud, not pitiful.

**"Even if the job turned out to be building the factory"** does (1) and a version of
(3), and fails (2): it repeats the ONLY-job claim at the moment the reader should
feel the cost. It is also slightly at odds with "we're not there yet" two paragraphs
up.

**"Even if I'm one of the last"** does (1), (2), and (4) in six words. The hanging
"last" is the point. The reader has just been told the SWE-exclusive job is becoming
factory-building, and that even that job expires once the master factory exists.
"One of the last" completes both clocks. Specifying "last Software Engineer" or
"last person building the factory" would over-explain it and reintroduce the restated
thesis.

**Rejected variants**

- "I'm still proud to call myself a Software Engineer. Even if I'm one of the last."
  Two sentences, more dramatic, a little martyry.
- "…even if I'm one of the last people building the factory." Safer, flatter, and it
  brings "building the factory" back.
- "The job just moved." as a coda after the ask. Puts the punch after the CTA; the
  2026-12-11 cue puts the ask last.
- Ending the post on the pride line, with the ask above it. Same cue conflict.

**Adopted close**

> I'm still proud to call myself a Software Engineer, even if I'm one of the last.
> If this post rang true and your company could use help building its software
> factory, I'd be grateful for an introduction (my email is on my
> [GitHub profile](https://github.com/bbugyi200)).

The excellent line gets its own sentence. The ask is still the last sentence, still
conditional, still an introduction rather than a hire. "So if" is dropped so the
pride line is not a runway into a sales turn. The 2026-12-11 "one hyperlink" budget
for this beat is superseded by annotation 10: the issue link and the profile link
do different jobs (bugs vs. introductions). Keep both.

Fallback if a whole-read makes "one of the last" sound like a eulogy for the entire
profession (the Product Engineer paragraph says "I bet it sticks"): "even if I'm one
of the last to mean it the old way." Do not lead with the fallback.

## Record-by-record accounting

| Record | Used? | How, relative to its notes and the factory draft |
| --- | --- | --- |
| **SWEs Only Build Factories Now** (⚓ beat 1) | ✅ | Claim in ¶1, now bold, opened with the zettel's "somewhat depressing." ¶2 is the 2026-12-11 scope note (only = SWE-exclusive work; talking to users never counted) verbatim from the factory draft. The 2026-12-09 cue's "talking to users becomes part of the factory" stays superseded. |
| **Monorepo Tools are Trending** (📎 fold) | ✅, purpose changed | No longer the first-person "plan for scale / VCS-agnostic" lesson. Now the existence proof that monorepo/agent-scale tools still need engineers, cited to Scion. The original tools-market forecast stays out. Cyan stays out. Gill stays on the review sentence, not this fold. |
| **Recursive SASE Improvement** (📎 fold) | ✅ as kicker | Claim verbatim, plus the RSI parenthetical. Still the bridge from "only job now" to "master factory later." Rename tease stays in §4, nowhere in §6. Phrase "recursive self-improvement" still never appears. |
| **Tree Shaker Not a Jelly Maker** (⚓ beat 2) | ✅ | Jackson-via-Beck credit, half-sentence gloss, past tense, "attempt at making some jelly." Still skips the second readiness apology (§4 owns "might never be"). |
| **Out of Tokens** (⚓ beat 3) | ✅ | Status → proof of life → issue chooser → conditional introduction ask. Profile is now a link. Issue URL kept at `/issues/new/choose` (live zettel and factory draft; templates now exist on master: `1-bug.yml`, `2-feature.yml`, `3-question.yml`, `config.yml`). |

Unannotated factory-draft material that stays: the compiler/bootstrap paragraph, the
plugin hinge ("whatever goes into the plugins"), the Product Engineer paragraph, "You
don't need SASE to use them," the self-hosting receipt. Bryan said he liked a lot of
what was recommended; silence on these is treated as keep.

## If it runs long

The factory draft's trim ladder assumed ~620 words. This pass is already ~580. If a
whole-read still wants cuts, this order:

1. The RSI parenthetical (~8 words) — last resort; he asked for it. Footnote it
   before deleting it.
2. "Git was never going to do that on its own" is already gone; do not add it back.
3. ¶5's "I bet it sticks." (~4 words) — only if the ego aside already landed.
4. Never cut "even if I'm one of the last" or the Scion sentence.

## Verify before publishing

| Item | Status (2026-12-12) |
| --- | --- |
| `[^self]` agent-commit counts | ✅ Re-measured on this workspace's `master`: 7,980/8,311 since 2026-06-27; 725/728 since 2026-11-01. Unmarked recent commits are `chore(master): release` / `chore: sync release metadata`. Re-derive on publish day. |
| Gill "plans and outputs" framing | ✅ Transcript read. Body sentence kept because Bryan liked it; footnote now states the actual wording. Newsletter URL returns HTTP 200. |
| Scion facts (seven people, five months, swarms of agents, "tell Claude no") | ✅ From Bryan's own highlights on [[ref/blogs/redesigning_source_control]]. Canonical URL returns HTTP 308 (page exists). |
| Email on GitHub profile | ⚠️ API-as-user shows `bryanbugyi34@gmail.com` public; unauthenticated HTML scrape did not find it. Confirm in a logged-out / private window. Bio already says "Open to SWE roles." |
| Issue chooser at `/issues/new/choose` | ⚠️ Templates are on master in this checkout. Logged-out fetch 302s to login (expected). Verify the three-card chooser from a **non-collaborator** account. |
| Jackson/Beck attribution | ✅ Prior consolidated research `research:202612/tree_shaker_quote_attribution/…`. Still Burning 00:37:14–00:37:20 is the timestamped publisher transcript; PE ~2:22:33 is the likely place Bryan heard it. |
| Intro defines "master factory" **with plugins** | ⚠️ Still required. The plugin hinge in ¶5 only pays off if the intro said domain knowledge arrives as plugins. That is the intro task, not this one. |
| Intro `[^b]` counts | Existing TODO stands; use a real LOC tool, not `wc -l`. |
| Vault file updated | ❌ Not in this report. Paste after the lead synthesizes. |

## What this report does not do

- It does not edit `~/bob/sase_blog_contents.md` or any other vault file (`bob ref`
  is read-only from this path; a four-researcher swarm would also race).
- It does not move Recursive SASE Improvement to the Introduction or to "What is
  SASE?" Bryan's RSI append is a vote to keep it in §6.
- It does not redefine the master factory. The intro still owns that.
- It does not consult `__cdx` / `__cld` / `__mus` reports from this swarm.

## Sources

- `research:202612/sase_blog_master_factory_conclusion/sase_blog_master_factory_conclusion.md`
  — the recommended Conclusion Bryan annotated (audited read).
- `ref/chat/sase_blog_master_factory_conclusion.md` and
  `lib/chat/sase_blog_master_factory_conclusion.md` — ten comments, via
  `bob ref show … -c`.
- `~/bob/sase_blog_contents.md` — live §6 (two paragraphs) and the intro pride
  opening.
- `~/bob/sase_blog_zettel/{swes_only_build_factories_now,monorepo_tools_are_trending,recursive_sase_improvement,tree_shaker_not_a_jelly_maker,out_of_tokens,swes_build_the_software_factory}.md`
- `~/bob/sase_post_blog.md` `^cyan` — blocked; not linked.
- [[ref/blogs/redesigning_source_control]] —
  <https://www.anthropic.com/engineering/redesigning-source-control> (finished
  2026-10-21).
- [[ref/blogs/software_factories_and_code_reviews_with_harjot_gill]] — Spotify
  `4UgVFWty2I8hGAgSvT7pjC` / PE newsletter (finished; transcript read for this
  report).
- `research:202612/tree_shaker_quote_attribution/tree_shaker_quote_attribution.md`
- `research:202612/out_of_tokens_issue_intake_and_job_ask/out_of_tokens_issue_intake_and_job_ask.md`
- sase `master` `git log` for `SASE_AGENT=` (2026-12-12).
- GitHub API `users/bbugyi200`; `https://github.com/bbugyi200`.
- SASE `roster:decisions` (audited). `corpus-before-mechanism` used as calibration
  for cyan; no decision governs blog prose.

Library check: 2 of 4 named external candidates already in the library (2 finished:
Scion, Gill). The Beck *Pragmatic Engineer* episode and *The Master Algorithm* are
`not_found` in `ref/`; absence is not proof they were unread.

## About this report

Researcher `grk` in the 4-researcher annotation-pass swarm, 2026-12-12. Independent
conclusions from the annotations, the vault, Scion, the Gill transcript, and the
cited prior research. Figure source: `argument_rewrite__grk.mmd` (also `figure.mmd`).
