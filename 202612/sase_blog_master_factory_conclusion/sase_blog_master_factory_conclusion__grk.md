---
researcher: grk
date: 2026-12-11
query: Write the SASE blog Conclusion, place Recursive SASE Improvement, and define "master factory"
---

# SASE blog Conclusion: the master factory, and where recursive improvement lives

**Direct answer.** Keep `Recursive SASE Improvement` as a close-section fold. Steal one sentence of it for the introduction's master-factory definition. Do not move the record into "What is SASE?". The Conclusion below is a drop-in for §6 of `~/bob/sase_blog_contents.md`: it lands the "ONLY job" thesis, callbacks the master factory without redefining it, keeps the Product Engineer paragraph, spends the monorepo record as lived cost, kicks with "SASE's purpose is to build the next SASE," then tree-shakes and asks for an introduction.

## Recommendations

1. **Define "master factory" in the introduction**, next to the existing "SWEs Build the Software Factory" fold, as an *ideal*, named after Pedro Domingos's *The Master Algorithm* (2015). A suggested intro paragraph is in the second code block below. The Conclusion must not redefine the term.
2. **Split Recursive SASE Improvement; do not relocate it.** The record stays `section: close`, folded into "SWEs Only Build Factories Now," as beat 1's last sentence. The intro's master-factory definition should include the same property at a higher altitude ("one of its products is the next factory"). "What is SASE?" is the wrong home: that section describes the current system (meta-harness, Mayor vs Cockpit). Recursive improvement is a purpose claim, not an ontology claim.
3. **Tease a rename only in §4.** The 2026-11-22 note ("With a different name than SASE?") and §4's opener ("…in its current form and name") are one tease. The recursive kicker should not also hint at a rename.
4. **Dictate the Conclusion from the first code block.** It is written in the voice of the existing `sase_blog_contents.md` draft, with the 2026-12-11 "ONLY job" clarification applied, and with the three close anchors in album order.

**Reader question the figure answers:** Where should Recursive SASE Improvement live once the intro defines the master factory?

**Caption:** Split the claim. The introduction names the recursive property as part of the master-factory ideal; the Conclusion callbacks it as beat 1's last sentence; "What is SASE?" stays a description of the current tool.

![Where Recursive SASE Improvement should live](recursive_sase_improvement_placement__grk.png)

Rendered size: 674.4 × 674 px; fit scale: 96.8% (`@mermaid-js/mermaid-cli` 12.0.0). Source: `recursive_sase_improvement_placement__grk.mmd`.

## The Conclusion (drop-in)

Replace the current §6 body in `sase_blog_contents.md` with the following. Leave the zettel arrows under it as drafting scaffolding; strip them at publish. Word count is about 470, inside the album's 360–550 band.

```markdown
## 6. Conclusion

I've recently come to a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: building the software factory is the ONLY job we have left.

When I say "the only job," I mean the jobs a Software Engineer used to be needed for — the ones a Product Manager was never assigned. Writing the code. Reviewing it. Shepherding it through CI. Talking to users was never one of those jobs, and knowing the market still matters. Those stay. What collapses is everything that used to sit between a product idea and a running system. Once the master factory exists, market and domain knowledge — knowing your user and your product — may be the only kinds of expertise that continue to hold value.

That sounds a lot more like product management than engineering to me. We're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer." That seems honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

I didn't arrive at this by reading about factories. I arrived at it by watching agents write a one-person project up to monorepo scale in under a year. The commit and line counts in the introduction are the receipt. So build VCS-agnostic from day one, and plan for scale before you think you need it.

SASE is not the master factory. Its purpose is to build the next one.

Rev. Jesse Jackson used to say he was a tree shaker, not a jelly maker: he knocks the fruit loose; someone else turns it into something that lasts. Kent Beck borrowed the line for software, and I'm stealing it from him. For a year I've been shaking this tree. You've just eaten some of the jelly. I hope it tastes good. If it doesn't, I'm okay with that. I never claimed SASE was ready for production use. To the contrary, it likely never will be. This post was never about that. It was about the interesting things that fell out of the tree.

I'm running too low on time, money, and tokens to keep working on this project at the pace I have been. To be clear, I'm not winding SASE down — it's still how I write software every day — but about a week or two after this post goes up, most of my time will shift toward my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose). And if this post rang true, and your company needs help building its software factory, I'd be grateful for an introduction. I was proud to call myself a Software Engineer. I still am. The job just moved.
```

## Suggested intro definition (not the Conclusion)

`sase_blog_v1_draft.md` already has an in-progress task to add this. Put it in the introduction, after the one-sentence software-factory definition from "SWEs Build the Software Factory," and before the body of the post. Do not also put it in §6.

```markdown
Pedro Domingos's *The Master Algorithm* imagined a single learner you could point at any domain: you would not rewrite the algorithm for medicine, then again for law; you would feed it data. I want the software analog of that. Call it a master factory: an idealistic software factory you can plug into any company, with plugins that inject the market and domain knowledge that company actually runs on. Intent goes in. Verified software comes out. One of its products is the next factory.

SASE is not that. It is one attempt at the control plane such a factory would need.
```

That last sentence is the intro-altitude version of "SASE's purpose is to build the next SASE." The Conclusion then *lands* the same claim after the reader has seen the year of work. Two altitudes, one claim. The record stays in the close track so beat 1 still has a kicker.

## Why this placement

"What is SASE?" is already carrying two anchors: SASE is a meta-harness around agent CLIs, and Mayor vs Cockpit (deterministic control plane, models reserved for judgment). Recursive improvement would compete with both. It would also make SASE sound like a self-improvement project rather than a tool. The Hassan et al. paper that named SASE is a vision of structured agentic SE (ACE/AEE, MRPs, CRPs), not a claim that a named implementation's purpose is to replace itself. Acknowledgements in this repo say the paper "inspired the project's name and overall direction." Keep that namesake in the intro; keep purpose-as-replacement for the close.

The master-factory definition *needs* the recursive property or it is just "a reusable factory with plugins." Domingos's hypothesis is that one learner derives knowledge from data without being rewritten per domain. The software analog is that one factory derives working systems from intent, and also derives the next factory from its own failures. Plugins are the injection port for domain knowledge, matching `decisions:plugin-commands` (separate packages, entry points, sase owns discovery) and the "Everything is a Plugin" beat in §3.7. That mechanism belongs in the body. The *ideal* belongs in the intro.

## Beat-by-beat, against the records

### Beat 1 — SWEs Only Build Factories Now (anchor), with two folds

**Used.** The strong claim, said once. The 2026-12-11 clarification: "ONLY" is the SWE-distinct work a PM was never assigned; talking to users is not in that set. The current contents draft treats "talking to users" as an objection to "ONLY"; that fights the later note. The draft above applies the note.

**Used, though the 2026-12-09 beat card skipped it.** The Product Engineer paragraph from the current contents draft. It is the social landing of the master factory: once domain knowledge is the remaining expertise, the honest title is closer to product than to classical engineering. The 2026-12-09 card said skip redefining the factory and skip recapping §4. Product Engineer is neither. It is the answer to the intro's pride paragraph ("I'm still an engineer!"). Keep it.

**Used, rewritten.** Monorepo Tools are Trending, as 2–3 sentences of first-person cost, not a tools-market forecast. Point back to the intro's commit and line counts instead of requoting `wc -l` receipts. The VCS-agnostic lesson stays, because core already ships only bare git and GitHub arrives as a plugin.

**Used as kicker, not as a relocated record.** Recursive SASE Improvement, last sentence of beat 1, handing off to the tree-shaker beat: "SASE is not the master factory. Its purpose is to build the next one." That is the album's "SASE's purpose is to build the next SASE" without the phrase "recursive self-improvement," which readers will hear as an AI-takeoff claim.

### Beat 2 — Tree Shaker Not a Jelly Maker (anchor)

**Used.** Jackson's self-description, glossed in half a sentence, credited through Kent Beck, past tense (the reader has just eaten the jelly), permission to borrow the ideas without adopting the tool. Humble about the product, confident about the ideas. Does not re-argue §4's "might never be."

### Beat 3 — Out of Tokens (anchor)

**Used, in the 2026-12-11 rewrite.** Daily driver, not a shutdown. Job search in a week or two. One hyperlink: the issue chooser. Conditional introduction ("if this post rang true"), not a hire ask. Callback to "proud to call myself a Software Engineer." No dollar figures, no Future Work recap, no "shape v2" (that implies a roadmap the time budget contradicts; beat 2 already owns borrowing).

A logged-out fetch of `https://github.com/sase-org/sase/issues/new/choose` returned 302 to GitHub login with that URL as `return_to`. That is consistent with a live chooser behind auth. Re-verify from a non-collaborator account before publish, as the record already asks.

## The Master Algorithm analogy (for the intro, not for §6)

Domingos's 2015 book, *The Master Algorithm: How the Quest for the Ultimate Learning Machine Will Remake Our World*, states a hypothesis: all knowledge can be derived from data by a single universal learning algorithm. He groups machine learning into five tribes (symbolists, connectionists, evolutionaries, Bayesians, analogizers), each with its own "master algorithm" (inverse deduction, backpropagation, genetic programming, probabilistic inference, kernel machines). The Master Algorithm is the unification you *plug data into* rather than rewriting the learner per domain. He is explicit that it only has to work in our world, not in every possible world, which is how he answers Wolpert's no-free-lunch theorem.

Map, tightly:

| Domingos | Master factory |
| --- | --- |
| Data | Domain and market knowledge |
| Universal learner | Domain-agnostic factory |
| Tribe-specific algorithms | Today's fragmented control planes (one lab's harness, one CI, one review bot) |
| Unification | Plugins that inject a company's knowledge into one factory |
| Ideal, not a shipped system | SASE is not the master factory |

Two cautions, both useful as humility in the intro:

- Ten years on, the grand unification did not arrive as advertised. Connectionism ate most of the field. Name the book as inspiration, not as a prediction that came true.
- *The Master Algorithm* is not in the Bob `ref/` library. Do not write as if the vault contains notes on it. The Hassan paper that named SASE *is* in the library (queued, blocked on the v1 draft). Hua's *Beyond the Agent Harness* (arXiv:2611.06946, 2026-11-03) is also queued. Hua gives an operational definition of a factory harness — the layer that organises agent runs into a verifiable, recoverable, continuously deliverable process — and a domain layer that must change with the industry. That is private calibration for the master-factory sentence. Do not cite Hua in the Conclusion. He classifies mechanisms and does not talk about engineers' jobs. His citation home, if any, is §1's meta-harness beat.

Harjot Gill, on *The Pragmatic Engineer* (2026-11-18, finished in the library), defines a software factory as the unattended loops — CI, flaky-test hunters, production health agents — as opposed to one-message-at-a-time "potter's wheel" chatting. Small teams now need the merge-queue and rollout sophistication that used to belong to Facebook-scale orgs. That is the same lived cost as the monorepo fold. The album asked for a Harjot link in beat 1. This draft skips it: beat 3 already spends the section's one hyperlink on issues, and first-person SASE scale is stronger than a podcast citation. Add Gill as a footnote if the intro's factory definition wants an outside voice.

## Record notes I read and did not use

I read every close-track record, the intro and what tracks, the current §6 draft, the v1-draft tasks, and the plugin / factory-adjacent records. I did not follow these notes, on purpose:

| Note | Why unused |
| --- | --- |
| 2026-12-09 beat 1: skip the Product Engineer landing | The contents draft already has it, and it is the honest social consequence of the master factory. The 2026-12-11 PM clarification makes it stronger, not weaker. |
| Move Recursive SASE Improvement wholesale into the introduction | Starves beat 1 of its kicker. Steal one sentence for the ideal; keep the record in close. |
| Move it into "What is SASE?" | Wrong section job. What-is is ontology (meta-harness, Mayor vs Cockpit). Recursive improvement is teleology. |
| Original Monorepo claim (tools will become popular) | Already overridden by the 2026-12-08 fold into first-person scale. A market forecast next to a polyrepo-plus-plugins design is the reason the first triage wanted it cut. |
| Link `sase-org/cyan` | A blocked post-blog project. Too inside-baseball for a close. |
| "Break it / steal it / shape v2" on Out of Tokens | Superseded by the 2026-12-11 rewrite. Beat 2 owns borrowing. "Shape v2" implies a roadmap the time budget contradicts. |
| Polls / `type:poll` issues | GitHub issues cannot hold polls; the 2026-12-11 rewrite already dropped them. |
| Redefine the factory in §6 | The intro now owns "master factory." §6 callbacks it. |
| Quote Hua, Shapiro, Factory.com, or Uber PR percentages | Mechanism papers and vendor marketing do not support a jobs claim. Volume is not productivity. |
| Speedup multipliers, feature lists, §4's not-ready census | Owned by earlier sections. The close should not recap them. |
| The phrase "recursive self-improvement" | Readers will hear an AI-takeoff claim. The draft says "purpose is to build the next one." |

## What I would change in the album, if you agree

- Add one sentence to `sase_blog_zettel/swes_build_the_software_factory.md` (or a new intro fold) that names the master factory and Domingos. That is the `^define-master-factory` task already in `sase_blog_v1_draft.md`.
- Add a note on `recursive_sase_improvement.md`: keep `section: close`; the intro may steal the property as one sentence of the ideal; do not retarget the record to `intro` or `what`.
- Leave the 2026-11-22 rename question to §4's opener only.

## Sources

- `~/bob/sase_blog_contents.md` — current §6 draft and pride opening.
- `~/bob/sase_blog_v1_draft.md` — `^define-master-factory` and `^v1-conclusion`.
- Close-track records: `swes_only_build_factories_now.md`, `monorepo_tools_are_trending.md`, `recursive_sase_improvement.md`, `tree_shaker_not_a_jelly_maker.md`, `out_of_tokens.md`, plus `tracks/section/close.md`.
- Intro / what tracks: `swes_build_the_software_factory.md`, `inspired_by_the_sase_paper.md`, `sase_is_a_meta_harness.md`, `everything_is_a_plugin.md`.
- Pedro Domingos, *The Master Algorithm* (Basic Books, 2015); MLconf 2015 abstract; KDnuggets 2015 Q&A on no-free-lunch. Not in `ref/`.
- Hassan et al., "Agentic Software Engineering: Foundational Pillars and a Research Roadmap," arXiv:2509.06216 — in library, queued. `docs/contribute/acknowledgements.md` for the namesake hedge.
- Lei Hua, "Beyond the Agent Harness: Boundary Criteria for Software-Factory Orchestration," arXiv:2611.06946 — in library, queued. Used as private calibration only.
- Harjot Gill on *The Pragmatic Engineer*, 2026-11-18, "Software factories and code reviews" — finished in the library. Factory definition at ~19:41–22:11 of the captured transcript.
- Tree-shaker attribution: Rev. Jesse Jackson in US press by 1987; Kent Beck repeating it, crediting Jackson. See `sase_blog_zettel/tree_shaker_not_a_jelly_maker.md` (2026-12-11 note) and the consolidated attribution report.
- `decisions:plugin-commands` — plugins as separately installed packages found by entry point.
- GitHub issue chooser: `https://github.com/sase-org/sase/issues/new/choose` (302 to login from a logged-out client; verify chooser from a non-collaborator account before publish).

Library check: 3 of 5 primary candidates already in your library (1 finished). *The Master Algorithm* is not in `ref/`. Hassan et al. and Hua are queued. The Harjot Gill episode is finished. The Kent Beck / Jesse Jackson chain is recorded as an agent-report plus a zettel note, not as a finished external reading.
