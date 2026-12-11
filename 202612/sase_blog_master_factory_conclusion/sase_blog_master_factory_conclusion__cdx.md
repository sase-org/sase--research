---
title: "Ending the SASE post: the master factory and the engineer building it"
researcher: cdx
created: 2026-12-11
source_draft: "~/bob/sase_blog_contents.md"
---

I recommend ending on the tension that makes your introduction compelling: you built SASE partly to preserve your identity as an engineer, and the ambition behind it could change what that identity means. Let the master factory supply the horizon, SASE supply the experience, and your job search supply the concrete ending. The post does not need to settle the future of every software engineering job to make that tension worth reading.

Move the explanation of **Recursive SASE Improvement** to **“What is SASE?”**, after the reader understands what a meta-harness does. Keep a brief callback in the conclusion. Define **master factory** in the introduction as you propose; give the ending its consequences rather than another definition.

I read the complete current draft, all five conclusion records including their dated notes, and six supporting records. This report was written independently. I did not consult the other researchers’ reports or findings. The section below is proposed prose in your voice, not a claim that you have already endorsed every sentence.

```markdown
## 6. Conclusion

I began this post by admitting that SASE might have started as an attempt to protect my identity as a Software Engineer. Building it has left me with an uncomfortable bet: building the software factory may become the only distinctively engineering job left.

By that, I mean the work that traditionally required a software engineer rather than a product manager. Understanding users and deciding what deserves to exist were already essential. The change I’m betting on is that more of the expertise needed to turn those decisions into working software can become part of the machinery. Someone still has to understand why a change is wrong, how to detect it, and what would prevent it from happening again. Increasingly, I want that understanding to survive as something the next agent can use, instead of a correction I have to repeat.

If the master factory ever lives up to the definition I gave it, a company could bring its knowledge of its customers, market, and constraints without having to reinvent the machinery for producing software. Knowing what to build, and recognizing whether it actually helps, could then account for much more of the value we bring. That sounds a lot like product work. “Product Engineer” leaves enough room for both, and my ego appreciates that the second word survived.

Getting there is still an engineering problem. SASE has taught me how quickly one person can acquire a codebase that demands serious tools for understanding changes, reviewing them, and keeping the whole thing maintainable. I would think about that scale much earlier now, and keep the factory independent of any particular version-control provider. The ability to produce more software creates an obligation to understand what we’ve produced.

That also changes what I want from the next SASE. If this version helps me build its successor, I’d like the result to require less explanation, less supervision, and less machinery to do useful work. Building a more elaborate factory is easy to mistake for progress. The test is whether it makes the next useful thing easier to build and trust.

Kent Beck uses Jesse Jackson’s phrase, “a tree shaker, not a jelly maker.” I recognize myself in that: I’ve spent the last year trying things and seeing which ideas fall out. Some of those ideas may be useful to you long before SASE itself is. Take one, adapt it, or build something better with it. You don’t need to adopt my entire workshop to make this experiment worthwhile.

I’m running low on the time, money, and tokens needed to keep working on SASE at this pace. It’s still how I write software every day, but about a week or two after this post goes up, most of my time will shift toward my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose).

I’m still proud to call myself a Software Engineer. If this post rang true and your company could use help building its software factory, I’d be grateful for an introduction.
```

The first sentence deliberately returns to the introduction’s admission of pride. The last returns to the same identity after the reader has seen what the experiment cost and taught you. That gives the job request a reason to be here: the post has shown the kind of engineering you want to do next.

The strongest new sentence, to my ear, is **“The ability to produce more software creates an obligation to understand what we’ve produced.”** It connects the factory ambition with the scale problem without treating millions of lines or thousands of commits as proof of success. It also gives the reader something useful even if they disagree with your labor-market prediction.

Here is how I used each conclusion record. These choices follow the actual notes, including the December 11 updates, rather than only their frontmatter claims.

| Record | Treatment and reason |
| --- | --- |
| [SWEs Only Build Factories Now](/home/bryan/bob/sase_blog_zettel/swes_only_build_factories_now.md) | Kept the central claim and the December 11 clarification that you mean work traditionally assigned to engineers rather than PMs. Changed “is the ONLY job left” to “may become the only distinctively engineering job left,” explicitly introduced as your bet. The categorical present-tense claim is stronger than this personal case study can establish. The revision retains the unsettling possibility without asking the reader to accept it as an accomplished fact. |
| [Monorepo Tools are Trending](/home/bryan/bob/sase_blog_zettel/monorepo_tools_are_trending.md) | Kept the first-person scale lesson and VCS independence that your December 8 annotation specifically requested. Omitted the market forecast, repeated counts, and the extra monorepo-tool references. A conclusion should cash out the experience; it need not open a new discussion about which tooling market will grow. SASE’s separate repositories also make “large codebase” more precise here than calling it a monorepo. |
| [Recursive SASE Improvement](/home/bryan/bob/sase_blog_zettel/recursive_sase_improvement.md) | Relocated the explanation to “What is SASE?” and retained its payoff here as a hope for a successor that is easier to use. Did not repeat the exact aphorism “SASE’s purpose is to build the next SASE.” On its own, that makes improving the tool sound like the ultimate objective. The replacement gives the loop an external test: useful software should become easier to build and trust. No rename, rewrite, or v2 delivery is promised. |
| [Tree Shaker Not a Jelly Maker](/home/bryan/bob/sase_blog_zettel/tree_shaker_not_a_jelly_maker.md) | Kept the metaphor, a plain-language gloss, and permission to borrow ideas. Omitted “here’s some jelly,” “I’m okay with that,” and another production-readiness disclaimer. Combining the fruit, jelly, and tasting imagery would consume attention at the point where the reader should understand what to take away. The stronger version is confident that the experiment can be useful without apologizing again for the product. |
| [Out of Tokens](/home/bryan/bob/sase_blog_zettel/out_of_tokens.md) | Followed the December 11, 15:43 update: development pace changes, daily use continues, bugs/questions go to the issue chooser, and the final request is for an introduction. Deliberately rejected the older request to identify your worst design decision, the poll idea, and “help shape v2.” Those are superseded in the record and would compete with the current ending. Kept borrowing ideas in the preceding paragraph, where the latest note places it. |

There are two substantive editorial judgments behind the rewrite.

First, the master factory is an ideal, and “can be adapted to any domain” does not by itself imply “all engineering expertise loses value.” Someone might still need deep technical knowledge to supply constraints, investigate failures, or tell whether the factory’s assurances are adequate. You can make the stronger prediction, but the article should identify it as a prediction. Your distinction between SWE work and PM work is clear in the newest note; the prose honors it instead of answering an objection you have already addressed about talking to users.

The concrete example of a correction that survives for the next agent is important here. Simply labeling every remaining engineering task “factory work” would make the thesis true by definition. Explaining how an intervention becomes reusable makes the claim about a change in how work is done. The article can then show whether that change is useful.

Second, the conclusion should let your present experience remain valuable even if no universal factory is ever completed. The direct claim supported by this draft is that building and operating these systems has taught you things worth sharing. The proposed ending does not require a timetable for the master factory, a prediction about which job title wins, or proof that the current SASE becomes the final platform.

For placement, I would use the three appearances this way:

| Location | Job of the idea |
| --- | --- |
| Introduction | Name the aspiration: the master factory is an ideal software factory adaptable to any company or domain, with plugins or another mechanism supplying the particular knowledge, tools, and constraints. Attribute the naming inspiration to Domingos here. Keep the personal opening ahead of the definition so the post starts with you. |
| What is SASE? | Explain the practical development loop once the reader knows what the tool is. SASE can help you build the machinery you use to build software. This is the natural place to explain what “the next SASE” means. |
| Conclusion | Judge that loop by its consequences: a successor should help someone accomplish useful work with less difficulty. Return to the master factory’s implications for your identity, then the real next step in your life. |

A possible short insertion into “What is SASE?” is:

> One of SASE’s jobs is to help me build the next SASE. Using it to write software gives me problems to work on; improving the machinery should make the next project easier. That is the loop I want to develop. Its value has to show up in the software it helps me build, including projects other than SASE.

I prefer this placement to the introduction because the opening already has your identity, the project description, the paper that inspired it, and the proposed master-factory definition to carry. Adding the development loop there risks making a compelling personal opening read like a stack of theses. The conclusion can retain the emotional return without teaching a new mechanism.

This recommendation is also consistent with the project’s accepted `decisions:corpus-before-mechanism` record, which I read through `sase memory read`. Its concrete lesson is to build mechanisms in response to demonstrated needs. I am applying that lesson editorially, not claiming the decision governs paragraph order: “build the next SASE” needs a purpose beyond producing another, larger SASE.

External checks and source limits:

- **Domingos analogy.** The author’s own prologue describes a hoped-for general learner that combines strengths of different approaches and explicitly treats its existence conditionally. That supports your use of “master factory” as an aspiration. It does not establish that a universal software factory is possible, that plugins are sufficient to build one, or that domain expertise will be the only valuable expertise. Those are your extension of the analogy. Cite the book in the introduction rather than explaining its machine-learning taxonomy in the conclusion. [Pedro Domingos, prologue to *The Master Algorithm*, pp. 4–5](https://homes.cs.washington.edu/~pedrod/Prologue.pdf).
- **Tree-shaker credit.** Jackson’s wording appears in 1987 reporting. [The Washington Post, December 27, 1987](https://www.washingtonpost.com/archive/politics/1987/12/27/jackson-playing-to-the-camera/93acb0c9-0119-40f9-8aad-18b113cc3432/).
- **Beck connection.** The episode’s published summary confirms Beck uses the metaphor. Your December 11 record supplies the specific “Jackson, quoted by Beck” chain and the 2:22:33 timestamp; the page’s visible summary does not itself show Beck saying Jackson’s name. Use the episode as the publication link for the line, and retain Jackson’s credit. Beck’s broader argument in this episode also differs from your factory thesis: borrowing his metaphor should not imply his endorsement of that thesis. [*The Pragmatic Engineer*, “How Kent Beck shapes the software engineering industry”](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software).
- **Issue/contact route.** I retained the issue chooser URL from the latest approved record. The web tool could not access that URL, so I have not independently verified its current public behavior. The record’s existing publication check still applies. I did not invent an email address or redirect professional introductions into GitHub issues; publish with your actual contact route available nearby.
- **Personal status and counts.** The time/money/tokens statement, daily use, and intended job-search timing come from your current record, not independent observation. The conclusion repeats no commit or LOC counts and makes no measured productivity claim. The manuscript’s introduction still has its own publication-day measurement TODO.

The principal local source was [sase_blog_contents.md](/home/bryan/bob/sase_blog_contents.md). In addition to the five records linked above, I read `swes_build_the_software_factory`, `mayor_vs_cockpit`, `everything_is_a_plugin`, `sase_is_too_complex`, `delete_stuff`, and `ai_slop` in `~/bob/sase_blog_zettel/`. These supplied the introduction’s scope, the distinction between a working tool and its ambition, the plugin context, and the existing discussion of complexity. I did not modify the draft or any Bob records.

The Bob reference-library lookups returned `not_found` for the *Master Algorithm* title and the Beck episode URL. That only describes the `ref/` index; it does not mean you have not read or heard either source. This is an editorial report, not a new reading list.
