# Anchor and Fold: what you actually do next with a SASE blog record

Independent research by **cdx**, 2026-12-06.

**Recommendation:** Treat **Anchor** as “develop this point in the article” and **Fold** as “use this material inside another point's development.” Both are instructions for the next writing session. They are alternatives, not successive levels of polish. Their purpose is to turn a collection of claims into a selective, connected explanation for a reader.

Your proposed replacement of **Draft → Anchor** and **Ready → Fold** makes sense **if you are deliberately replacing the old per-record production process**. Changing only the labels would leave contradictory instructions behind. The important change is that you will write a section in `sase_blog_contents.md`, drawing on several records together, rather than write and polish a miniature article inside every record.

## What the earlier recommendation leaves implicit

The [December 4 report](sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md#triage-all-65-cards) defines an anchor as a substantial subsection beat, approximately 100–300 words, and a fold as 1–3 sentences inside a sibling's paragraph. Elsewhere it recommends drafting **sections**, directly in the article, and marking records `placed` as their material lands. Read together, those instructions describe editorial selection followed by composition. They do not prescribe another note-writing pipeline.

Two necessary connections are easy to miss:

1. **An anchor needs a reader-facing purpose.** “This is important” does not yet tell you what to write. “This helps the reader understand why coordination belongs in the prompt” does.
2. **A fold needs a destination and a function.** “This is a smaller idea” does not tell you what to do with it. “Use this as the concrete example in the control-flow passage” does.

The terminology is a local editorial convention. The sources below support organizing notes, developing claims, and revising an argument; they do not establish Anchor/Fold as a standard system or validate particular word quotas.

## What is actually in the album now

I inspected the live album through read-only Bob commands on December 6, rather than assuming the earlier report's snapshot was still current:

| Observation | Current evidence | Consequence |
| --- | --- | --- |
| Album size | `bob records show sase_blog_zettel -f json`: **70 records**, all labeled `seed`; zero in the other five statuses | This is a change to how you will use the records, not a migration of an existing queue of Draft and Ready records. Status alone does not prove that every record body is empty. |
| Current status instructions | Seed → Draft → Ready → Placed; Later/Cut are parking | The field currently describes progress through per-record drafting. |
| Draft's current definition | At least 150 unedited words in the record's Draft section | Merely relabeling it Anchor would preserve the very per-record obligation the earlier report proposes removing. |
| Ready's current definition | Revised, checked against current SASE, and links resolved | Fold cannot mean this. A fold may still need writing and verification. |
| Placed's current definition | Pasted into the article spine; subsequent edits happen in the article | Keep the single editing destination, but change “pasted” to “incorporated”: the exact source wording need not survive. |
| Article outline | `bob prose outline sase_blog_contents`: **593 words, 13 numbered sections, 0 TODOs reported**, plus the preamble | The article has an organizing frame. The tool's zero-TODO count is not evidence of a finished draft; individual section counts are only 8–36 words. |

The old report's 65-record count and older outline description are historical evidence, not the current inventory. I did not inspect any other report from this research swarm.

## The concrete contract for each choice

| Choice | Decision you are making | What you do next | Observable result |
| --- | --- | --- | --- |
| **Anchor** | The reader needs this point developed to understand the post's argument, experience, or conclusion. | Put it in a specific section; write or dictate enough context, explanation, example, and consequence to make it work for that reader. | A developed passage in the article that earns its space. |
| **Fold** | The material helps a selected point, but does not need an independent development. | Identify the receiving passage; use the record as an example, qualification, definition, transition, or supporting detail while writing that passage. | Its useful contribution is incorporated where the reader needs it. |
| **Later** | This material belongs outside the present post but might support another one. | Preserve it and remove it from the present writing obligation. | A deliberately narrower post; no promise that a sequel must be written. |
| **Cut** | This material contributes too little to this post, duplicates another point, or no longer holds up. | Exclude it from the manuscript while retaining the record. | An explicit exclusion, not a deleted note. |

**Anchor is not a synonym for “good,” and Fold is not a synonym for “less valuable.”** A two-sentence limitation can be essential to an honest post. A fascinating subsystem can still belong in Later. These are roles **in this particular essay**, relative to its audience and promise.

An anchor also need not become a heading. Several anchors may form one section; one anchor may require several paragraphs. A fold can occupy part of a sentence, a few sentences, or a brief example. The earlier report's lengths are useful pressure against over-expansion, not acceptance criteria.

## What you do with an Anchor record

Suppose you select `agent_control_flow`. Its current claim argues that agent coordination should be expressible deterministically in the prompts that launch agents.

Before composing, answer three questions in scratch notes or aloud:

- **Reader question:** What difficulty does this point help the reader understand?
- **Development:** What experience, example, or reasoning makes the assertion convincing?
- **Payoff:** What should the reader understand afterward that they did not understand before?

Then write the passage **in the article**. The existing `claim` gives you something to argue; it does not supply the entire argument. Explain the problem, make the design choice intelligible, show one example, and state the consequence or limitation. The record's existing wording can change substantially during that work.

Harvard's writing guidance distinguishes a paragraph's claim, its evidence, and the analysis that connects them. That distinction helps explain why a claim field alone is not a finished paragraph. Applying it here is an editorial adaptation for a technical blog, not a requirement to make the blog sound academic. [Harvard College Writing Center, “Anatomy of a Body Paragraph”](https://writingcenter.fas.harvard.edu/anatomy-body-paragraph)

**Mark it Placed when the reader-facing development exists in the article.** An outline link or pasted claim awaiting explanation does not satisfy that contract. Placed still allows rough phrasing and explicit verification markers; it is not a publication approval.

## What you do with a Fold record

Suppose you select `the_wait_directive`. Its claim describes delaying an agent launch until named work completes. In a passage explaining control flow, this can serve as a concrete example. It does not automatically need its own introduction, motivation, explanation, and conclusion.

The indispensable instruction is:

> Fold into **[receiving passage]**, to do **[specific job]**.

For example, this could be a temporary bullet beside the relevant outline links:

> Fold `the_wait_directive` into the `agent_control_flow` passage as the dependency example.

That line can live in existing Notes or in the article's temporary outline. No new schema field is required. The shared `section: macros` value narrows the neighborhood, but does not specify the exact relationship.

When you write the receiving passage, bring in only what makes that passage better. Explain a term at first use, add the decisive example, or qualify the main assertion. **Fold the idea into the manuscript; do not merge or delete the source record.** You need not finish a separate Draft section first, and you need not preserve every detail or the original wording.

**Mark it Placed when that contribution is actually present.** A destination link by itself is not placement. If the receiving passage works better without any distinct contribution from the record, choose Cut or Later instead of treating an unused note as consumed.

An orphan Fold is an unfinished editorial decision. If you cannot name its destination, either find the missing main point, reconsider it as an anchor, or defer/exclude it. Do not create an anchor solely to rescue an interesting detail.

## A worked example using three of your real records

The following is an **illustrative selection**, not a claim that you have approved these roles. The descriptions summarize live claim fields, not independently verified product behavior. Concrete syntax and mechanics still belong in the article's factual review.

| Actual record | Illustrative role | Its job in one passage |
| --- | --- | --- |
| `agent_control_flow` | Anchor | Develop the case for expressing coordination alongside the agent's instructions. |
| `the_wait_directive` | Fold into that anchor | Supply one dependency example. |
| `alternations` | Fold into that anchor | Supply one contrasting branching example. |

Your writing session is then one coherent act:

1. Describe a real situation in which several pieces of agent work had to be coordinated.
2. Explain the design choice expressed by the anchor.
3. Use the waiting example where the reader needs to understand dependencies.
4. Use the branching example if it clarifies a distinct part of the same argument.
5. Explain what the combination buys you, and one cost or boundary you have actually encountered.

This is a writing scaffold, not proposed blog prose. You supply the experience and sentences. If the branching example instead develops into a substantial story about comparing models, promote it to an anchor or use it in the research-swarms passage. Its correct role depends on the draft you are writing.

At the end, one developed passage may account for three records. It does not need three headings, three repeated explanations of the background, or three separate 150-word drafts. Both the anchor and its folds become Placed once their contributions exist.

A second possible relationship shows why section membership is only a starting point: `sase_is_a_meta_harness` could carry a substantial explanation of what SASE wraps, while `sase_is_many_abstractions` might contribute only a transition into the tour. The transition's brevity does not make it useless, and being a record does not entitle it to a standalone subsection.

## Why this makes a finished post more likely

The album and the post solve different problems. The album preserves ideas so they can be found and considered. The post needs to guide someone through a selected sequence, with sufficient explanation and evidence, at a tolerable length.

Anchor/Fold decisions help at four specific points:

1. **Selection:** choosing anchors identifies the developments the post is committing to deliver. Later and Cut remove claims from the completion requirement.
2. **Organization:** attaching folds to destinations turns a flat inventory into relationships between main points and supporting material.
3. **Composition:** writing the group together lets you introduce shared context once, explain the main point, and place its details at useful moments.
4. **Closure:** Placed records tell you which source material has been incorporated, while the manuscript becomes the authority for further editing.

For scale, the live schema's minimum of 150 words applied separately to 70 records would mean **at least 10,500 words of record drafts**, before any additional connective writing. That is arithmetic, not a forecast or a requirement of the old schema to retain every card. It illustrates the cost of treating every captured idea as an equally sized writing assignment.

Andy Matuschak's directed note-to-writing strategy likewise connects an outline with relevant notes, then assembles and rewrites a manuscript. The useful lesson here is the move from notes to an organized composition. Copying claim fields together can expose gaps, but does not replace the explanatory prose that this album still needs. [Matuschak, “Executable strategy for writing”](https://notes.andymatuschak.org/zCknixwETdFm1MWdWPwMcXs)

Labeling by itself produces none of that prose. The system only earns its keep when a selection immediately supplies the next section-writing session.

## How I would interpret your proposed status replacement

For this one-post album, using one field is a reasonable economy. It combines a temporary editorial decision with an incorporation state, and loses the Anchor/Fold distinction once a card becomes Placed. That is acceptable if your question is “what remains to be used?” You do not need a separate role field just to retain that history.

The intended routes are:

| Starting point | Choice | Next outcome |
| --- | --- | --- |
| Seed / untriaged | Anchor | Placed after developing the point in the article |
| Seed / untriaged | Fold, with a named destination | Placed after incorporating its contribution |
| Seed / untriaged | Later or Cut | No obligation in the current draft |

**There is no required Anchor → Fold step.** Either decision can change when the emerging article gives you a better reason. If revision removes a placed contribution entirely, reclassify it instead of leaving Placed as a historical fiction.

Suggested descriptions, if you later implement the change:

- **Seed:** Captured claim; role in this post not yet decided.
- **Anchor:** Develop this point in the article, using supporting records as needed.
- **Fold:** Incorporate this material into a named passage; no independent development is planned.
- **Placed:** The contribution is incorporated into the article; continue editing there.
- **Later:** Outside this post; retained as possible future material.
- **Cut:** Excluded from this post; retained on record.

The field-level description should describe those branches, replacing “Climb Seed → Draft → Ready → Placed.” If the stored values change as well as their display labels, any filters or instructions using `draft` and `ready` must agree with the new meanings. Existing Draft boxes may remain scratch space; filling them is no longer a prerequisite.

Removing Ready from this record workflow **does not remove revision or fact-checking**. Those become manuscript-level work, where claims can be checked in the context and wording readers will actually encounter. This report makes no schema or vault changes.

## The smallest useful next writing session

Try the method on **one section** before spending a whole session classifying all 70 records:

1. State the section's reader question.
2. Select one provisional anchor and one or two useful folds; name the destination for each fold.
3. Write or dictate directly into that section of `sase_blog_contents.md`, using the records as prompts. Keep factual uncertainties visible as verification notes.
4. Read the result without the cards. Does the main point make sense? Do the details help? Mark only incorporated contributions Placed.

This trial tests whether the choices produce prose, and gives you a concrete standard for the rest of the triage. It is not another project to build before writing. The earlier report invokes `decisions:corpus-before-mechanism`; the actual decision governs SASE retrieval machinery, not essay structure, so I treat its warning against speculative infrastructure as an analogy rather than a binding writing rule.

After several sections exist, use a reverse outline: summarize each paragraph's point and inspect the sequence for repetition, gaps, and material that no longer serves the post. UW–Madison explicitly describes this as a way to examine the structure actually written, including partial drafts. This is the check that a well-labeled collection cannot provide. [UW–Madison Writing Center, “Creating a Reverse Outline”](https://writing.wisc.edu/handbook/processandstructure/reverseoutlines/)

A complete first draft means the retained reader promises have continuous prose behind them; unselected records can remain Later/Cut. A publishable post additionally needs revision, verified claims and links, and your approval of its voice. Neither a completely sorted album nor an all-Placed album establishes that on its own.

## Evidence and limits

- **Shared input:** the December 4 consolidated report, read through `sase artifact read research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`. I used its recommendation as the subject of this investigation, not as evidence that any specific selection is objectively correct.
- **Live local evidence, December 6:** read-only `bob records show sase_blog_zettel`, its JSON schema/counts, a scoped `bob query` of record claims, individual record inspection, and `bob prose outline sase_blog_contents`. No vault content was modified. The outline command measures structure and words, not editorial completeness.
- **External method evidence:** the three primary practitioner/writing-center sources linked at their points of use. These provide reasoned writing methods, not experimental proof that this specific labeling scheme improves completion rates.
- **Decision context:** audited `roster:decisions` and `decisions:corpus-before-mechanism`; its actual scope is distinguished above from the writing analogy.
- **Independent conclusions:** the destination requirement, revised status contracts, worked example, and one-section trial are my synthesis. No peer report, peer transcript, or indirect peer findings from this swarm were consulted. No new reading is required before trying the writing session.
