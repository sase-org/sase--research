# Revising the SASE blog conclusion from Bryan's annotations

Researcher: **cdx** · 2026-12-12 · Independent contribution to `research.6g`

I recommend accepting all ten annotations. The replacement below keeps the strong factory thesis, makes the scale paragraph explain the continuing need for engineering expertise, and closes with Bryan's suggested “one of the last” line followed by the job introduction request. I found no strong reason to reject an annotation.

This is a research deliverable for the lead's synthesis, with a complete replacement section. I have **not edited the Bob vault**. The current Conclusion still contains two prose paragraphs followed by five record links; the shared report's longer draft has not yet been installed. I did not consult any other researcher's report or findings from this swarm. The two older consolidated reports listed below are shared input and unrelated prior attribution research, respectively.

## Proposed replacement

Replace the body of `## 6. Conclusion`, including its five drafting links, with the following section. Keep the rest of `sase_blog_contents.md` intact. Footnote definitions can be collected with the article's other footnotes when the lead applies the final synthesis.

```markdown
## 6. Conclusion

After about a year of building SASE, I've come to a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: **building the software factory is the ONLY job we have left.**

Let me clarify what I mean by "only". I mean the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too), and knowing your market still matters as much as it ever did. But the work that used to need *us* is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

Building those factories still takes Software Engineering expertise, especially as agents push source control, testing, and code review beyond the scale their tools were designed for. Anthropic's Scion is a concrete example: its engineers used Claude to build a new source-control system for their monorepo, but still supplied the system-level understanding, design tradeoffs, and judgment about when to tell the model no.[^scion]

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already works this way: nearly every commit to SASE since late June has come through an agent SASE launched.[^self] If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😂).

If that chain ever produces the master factory, the only expertise that keeps its value may be whatever goes into the plugins: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That seems honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and this post was my attempt at making some jelly anyway. I hope it tasted good but, if not, I'm okay with that. This post was never about SASE being ready. It was about the interesting things that fell out of the tree. Take whichever ones you like. You don't need SASE to use them.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose).

I'm still proud to call myself a Software Engineer, even if I'm one of the last. If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction — my email is on [my GitHub profile](https://github.com/bbugyi200).

[^gill]: Gergely Orosz, [Software factories and code reviews with Harjot Gill](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews), November 18, 2026. See takeaway 6 on reviewing plans and finished work, and the discussion beginning around 25:37.
[^scion]: Anthropic, [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control), October 13, 2026, especially “What we learned building Scion.”
[^self]: Measured December 12, 2026, at sase revision `bb335110818623fc6f92cbaa5462c29d77c711b6`: 7,980 of 8,331 commits since June 27 carry a `SASE_AGENT=` marker, including 725 of 728 since November 1. These markers record agent provenance, not the absence of human direction. Refresh the measurement before publication.
[^jackson]: Beck explicitly credits Jackson in [Still Burning: Nobody Knows](https://stillburningpodcast.com/episodes/nobody-knows.html), at 37:14–37:20 in the [publisher's transcript](https://share.transistor.fm/s/32f34c78/transcript.txt).
```

The prose is deliberately close to the annotated draft. The revised section is substantially longer than the two paragraphs currently in the vault because it completes the five linked conclusion records; it is not a proposal to expand the rest of the article.

## Annotation-by-annotation accounting

The reference note contains ten commented highlights, from pages 3–4, in its 2026-12-12 annotation snapshot.

| Annotation | Treatment | Editorial reason |
| --- | --- | --- |
| The opening “I opened this post by admitting…” is not great. | Removed. | It explains the post's structure instead of advancing the ending. The new opening states the conclusion directly. |
| The “somewhat depressing conclusion” line is okay. | Kept the phrase and year-long perspective; removed the dangling “instead.” | Preserves the emotional turn without requiring the rejected sentence. |
| “building the software factory is the ONLY job we have left” should be bold. | Bolded the entire assertion. | Gives the thesis its intended prominence; retains “I think” as its framing. |
| Keep the highlighted PM/SWE paragraph and drop the rest. | Preserved the passage through the Gill citation, then stopped. | Removes the appended checks/wiring/job-description sentences and the unwanted “It just isn't the one I was so proud of” sentiment. |
| Drop the sentence about the introduction's counts coming from roughly one user. | Removed. | Avoids revisiting introductory statistics here. |
| Drop the starting-over/agnostic-factory advice; instead support the need for engineering expertise in scalable tools. | Replaced the paragraph with two sentences anchored in Scion. | Makes this paragraph serve the argument Bryan specified. |
| Append “RSI = Recursive SASE Improvement” and a laugh emoji. | Added the parenthetical with 😂. | Keeps the joke attached to its explanation and retains the recursive bridge in the Conclusion. |
| Replace “attempt at some” with “attempt at making some.” | Accepted verbatim. | Completes the jelly-making image naturally. |
| Replace the factory-job closing line; consider “even if I'm one of the last.” | Used Bryan's candidate. | Gives the pride callback a personal, bittersweet ending instead of repeating the thesis. |
| Link “my GitHub profile.” | Linked to `https://github.com/bbugyi200`. | Gives the introduction request a concrete contact route. Email visibility still needs the publication check described below. |

## Why this ending works

The strongest closing sentence is Bryan's own candidate: “I'm still proud to call myself a Software Engineer, even if I'm one of the last.” It answers the opening's pride in the profession while acknowledging the discomfort expressed in the conclusion. The original factory-job line merely restated an argument the reader had already understood.

“Even if” matters: this is a personal expression of uncertainty, not a sourced prediction that Bryan belongs to the final generation of engineers. I would not change it to “because I'm one of the last,” add an extinction forecast, or follow it with another joke. The RSI joke already supplies enough levity earlier.

Keep the introduction request immediately afterward. Ending the article on the pride sentence alone would bury the practical request; putting a new slogan after the request would weaken it. Removing the original “So” also lets the request stand on the work described in the post rather than making it sound like a consequence of the melancholy.

I would keep the paragraph about reduced time and resources separate. It answers whether SASE is being abandoned and where bugs belong. The last paragraph then has one clean task: connect Bryan's engineering identity to a relevant job introduction.

## Additional refinements and limits

These are adjustments to the older draft, **not disagreements with the annotations**:

- **Remove the remaining personal-scale generalization too.** “When agents write the code, even a one-person project reaches monorepo scale in months” is not established by a commit or line count. Repository organization and infrastructure pressure are different measurements. The replacement makes the paragraph about engineering work without claiming every solo project becomes a monorepo.
- **Keep the master factory hypothetical.** Replace “Follow that chain far enough and you reach the master factory” with “If that chain ever produces the master factory.” A self-hosting development loop does not establish inevitable convergence on a universal factory. This small change preserves the ambitious thesis and the transition to Product Engineer without presenting the imagined endpoint as a measured result.
- **Keep the categorical factory thesis in Bryan's voice.** I agree with the requested editorial emphasis. Neither cited example proves the exhaustive labor-market claim that no other engineering work remains. The existing “I think” and the retained explanation of “only” are therefore important; the report should not claim the sources establish that universal proposition.
- **Keep the recursive paragraph here.** It connects the work described in the article to the hypothetical future. There is no need to reopen the previous placement debate or move this material into another section while implementing the annotations.
- **Preserve the existing Product Engineer, borrowing-permission, and maintenance-status material.** These are part of what Bryan liked and they give the close its voice and practical purpose. Do not turn the new scale paragraph into a tooling catalog or a new SASE roadmap.

The introduction still needs to define the master factory and mention the plugins that carry company/domain knowledge. That dependency comes from the shared input; this research does not propose reworking the introduction or duplicating its definition in the Conclusion.

## Evidence and verification

**Scion is the best primary citation for the new paragraph.** The article explicitly locates engineers' contribution in system understanding, tradeoffs, and rejecting unsuitable agent choices. Its workload is exceptional; it is evidence for continuing engineering work, not for universal Git replacement or a guaranteed employment future. [Anthropic's account](https://www.anthropic.com/research/redesigning-source-control)

**The likely buried podcast was found.** Bob identifies `ref/blogs/software_factories_and_code_reviews_with_harjot_gill.md` as finished on November 21, 2026, linked to the November 18 episode. Its storage under `blogs`, rather than `podcasts`, explains why a podcast-only lookup misses it. There are no saved annotations. The public episode page's takeaway 6 directly supports the plans/outputs review example; takeaways 1 and 3 also discuss replacing CI. I verified the published show notes, not the full episode transcript, so the footnote explicitly points to those notes. [Episode page](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews)

**The attribution is stronger with the publisher transcript.** The older attribution report identifies the direct Beck-to-Jackson credit. I independently fetched the publisher's text and confirmed Jackson is named at 37:14 and the quotation follows at 37:20. This avoids carrying forward an unnecessary assertion about a first-use year. The blog credits Jackson through Beck, without claiming Jackson invented the underlying metaphor. [Transcript](https://share.transistor.fm/s/32f34c78/transcript.txt)

**Self-hosting was remeasured, with a fixed revision.** On this checkout's recorded `origin/master`, revision `bb335110818623fc6f92cbaa5462c29d77c711b6`, counting commit messages containing `SASE_AGENT=` produced:

| Since, in the local command's timezone | All commits | Commits carrying the marker | Share |
| --- | ---: | ---: | ---: |
| 2026-06-27 00:00:00 | 8,331 | 7,980 | 95.8% |
| 2026-11-01 00:00:00 | 728 | 725 | 99.6% |

The three recent unmarked subjects concern release metadata. I did not independently prove their authorship, so the new footnote does not call them all release-bot commits. This is a measurement of the recorded revision, not a claim to have fetched the latest remote tip. It also does not measure correctness, productivity, or human effort.

**The profile is correct; public email visibility remains unconfirmed.** The public [GitHub profile](https://github.com/bbugyi200) identifies Bryan Bugyi and SASE. The unauthenticated page returned to the browser did not display an email address. I retained Bryan's requested wording and added the link, but the lead should check the contact route in the intended reader context before publishing. If no usable email is exposed, make it visible or replace the contact clause with an actual preferred route; do not route job inquiries to the issue tracker.

No current project decision in the audited decisions roster governs this prose edit. No source-code change or automated test run is needed for this research deliverable.

## Source record and application notes

- **Shared draft:** `research:202612/sase_blog_master_factory_conclusion/sase_blog_master_factory_conclusion.md`, read through `sase artifact read`.
- **Annotation authority:** `ref/chat/sase_blog_master_factory_conclusion.md`, read through `bob ref show ... -c -f markdown`; ten highlights and ten comments, snapshot `2026-12-12T12:34:35Z`.
- **Current target:** `sase_blog_contents.md`, Conclusion at lines 155–167 at inspection. Read through the read-only `bob prose extract ... -s Conclusion -f json` preview; no `--write` was used. The preview reported source SHA-256 `4e84642ac8a57addb3a4ade55dc98202ea6d693880da7a7d8c5012ebc40db54f`. Locate the heading again when applying rather than trusting these line numbers.
- **Record checks:** `bob records show` confirmed the existing factory thesis and the monorepo-tools record. The five drafting links are covered by the proposed prose; do not retain those links as reader-facing paragraphs in the finished section.
- **Prior attribution research:** `research:202612/tree_shaker_quote_attribution/tree_shaker_quote_attribution.md`, read through `sase artifact read`; no individual researcher report was opened.
- **Library check:** Scion is already finished in `ref/blogs/redesigning_source_control.md` (October 21). Gill is already finished as noted above. The Beck episode/transcript candidates were not found under `ref/`; that does not establish Bryan has never heard them. These are citation checks, not a proposed reading list.

Before applying, re-read the Conclusion in case the lead or Bryan has edited it. Replace that section only, resolve any article-wide footnote-label collisions, and keep the existing notes elsewhere intact. Before publication, refresh the self-hosting measurement, confirm the profile's email route, and confirm the relative job-search timing still reflects Bryan's intent.
