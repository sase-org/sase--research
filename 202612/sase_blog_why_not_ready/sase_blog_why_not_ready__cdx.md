# Consolidating the “not_ready” records and writing the section

Independent research by **cdx**, 2026-12-12. Deliverable: proposed record-note additions, an exact hide manifest, and editorial guidance. **No Bob vault files were changed.** No other report or transcript from this research swarm was consulted.

## Recommendation

Keep the six records and their existing two-anchor/four-fold structure. Add the consolidated bullets below, then put `#hide` on the superseded **note bullets**, following the `close` examples. Do not hide the record files, their frontmatter, their claims, or the new summaries. I interpret “other records” in the request as “other note bullets on each record”: that is what the Conclusion precedent does.

Write two beats, in this order:

1. **SASE is Too Complex** — breadth created surface area; complexity management arrived late; deletion is part of the response.
2. **AI Slop** — name specific failure modes; use Mentors as the clearest warning; explain what the countermeasures can and cannot establish.

The strongest material is the gap between building something and finding that it deserves continued use. The records give two concrete examples: speculative memory machinery later deleted, and an automated-review subsystem Bryan stopped using. They do not yet supply a publishable incident for every slop category or every countermeasure.

## Current structure and lessons from the Conclusion

| Record | Current role | Relationship |
| --- | --- | --- |
| [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] | Anchor | Carries Breadth and Depth; Delete Stuff |
| [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]] | Fold | Folds into SASE is Too Complex |
| [[sase_blog_zettel/delete_stuff|Delete Stuff]] | Fold | Folds into SASE is Too Complex |
| [[sase_blog_zettel/ai_slop|AI Slop]] | Anchor | Carries Fighting Slop; Mentors |
| [[sase_blog_zettel/fighting_slop|Fighting Slop]] | Fold | Folds into AI Slop |
| [[sase_blog_zettel/mentors|Mentors]] | Fold | Folds into AI Slop; overrides the old Later recommendation |

These relationships agree in both directions: each current fold names its host, and each host's reconciled carry list names those folds. The older AI Slop recommendation carried only Fighting Slop; it predates Bryan's decision to include Mentors with a major warning. The old complexity recommendation says “What-is close beat”; the current section and later verdict place it in `not_ready`.

The Conclusion's useful pattern is a lead such as **⚓ Anchor · beat/role · Carries: …** or **📎 Fold → linked host**, followed by **Job / Say / Skip / Decide / Verify**. The summary gives a writing decision rather than another account of triage history. Older notes remain under `#hide`; later corrections stay visible.

Two precedents matter. [[sase_blog_zettel/out_of_tokens|Out of Tokens]] has a December 11 rewrite superseding its December 9 consolidation: honor the latest decision rather than merge contradictory recommendations. [[sase_blog_zettel/recursive_sase_improvement|Recursive SASE Improvement]] preserves an unresolved rename question and a conditional cut rule: open questions must survive hiding their source notes.

Do not copy “Conclusion beat 1 of 3” literally. The current `bob prose list` outline of [[sase_blog_contents|Why I built SASE]] already separates §6 “What's left for Software Engineers?” from §7 “Conclusion.” The relevant section remains §4 “Why SASE is still NOT ready?”, between the abstractions tour and Future work. Its reported 21 words indicate that its argument still needs drafting; the outline alone does not establish its full prose content.

## Proposed additions, ready for the final editor

Each item below is a **new record-note body**, not a replacement record file. Let `bob records update … -n …` generate the date and agent signature. These are proposals; none claims a frontmatter rewrite has already been applied.

### 1. `sase_is_too_complex`

- ⚓ **Anchor · Not-ready beat 1 of 2 · Carries:** [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]], [[sase_blog_zettel/delete_stuff|Delete Stuff]]. **Job:** own the complexity failure and show a concrete response. **Say:** the current claim: I did not establish a policy for managing complexity early enough; `toobig_split` helped but was insufficient. Use Breadth and Depth to explain how useful local experiments accumulated surface area, then Delete Stuff to show the cost of building mechanisms before a demonstrated need. Close on the need for a smaller, more deliberately maintained tool. **Skip:** retelling the abstraction tour or presenting a better model as the complexity policy. Roughly 200–280 words, folds included.
- **Evidence / open decisions:** the old triage cites **824/3,732 surfaces used (2026-12-06)**; remeasure and explain what a surface is, what was instrumented, and the observation window before quoting it. Unrecorded use does not automatically mean an unnecessary feature. The November 18 “Maybe Fable 5.2 … the architect?” question remains unresolved; recommend omitting the model-specific prediction from this section, while retaining the question here. No claim or status change proposed. The old “What-is” placement is superseded by `not_ready`.

### 2. `breadth_and_depth`

- 📎 **Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1, its cause, 1–2 sentences.** **Job:** explain accumulated surface area without treating exploration itself as a mistake. **Say:** I followed the areas of agentic development I needed at the time; that breadth delivered useful pieces faster than I established a policy for their combined complexity. **Recommended claim:** “I explored SASE breadth-first, following whichever agentic workflows I needed at the time; the resulting surface area grew faster than my policy for managing its complexity.” This makes the causal role clearer than “a little attention goes a long ways.” **Skip:** a second feature tour or an unsupported promise that a little more attention will fix everything. Keep `fold` / `not_ready`; the move from `what` is complete.

### 3. `delete_stuff`

- 📎 **Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1, its response, 2–3 sentences.** **Job:** make deletion a demonstrated lesson. **Say:** SASE built and later removed keyword-triggered dynamic memory, episode recall, and the memory `keywords:` metadata supporting the dynamic mechanism. `decisions:corpus-before-mechanism` says to require an existing corpus demonstrating the need before building retrieval machinery. **Recommended claim:** “I should delete before I build: SASE already built and then removed keyword-triggered dynamic memory and episode recall once it was clear no real corpus needed them, and more features deserve the same scrutiny.” **Skip:** agent hijacking as the deletion example; the existing editorial decision treats it as a feature elsewhere, so the current claim points readers in two directions. Keep `fold` / `not_ready`; the move from `future` is complete.
- **Receipts / limit:** the decision records dynamic memory removed on 2026-05-31 (`e8c2f14bb`), episode recall on 2026-06-15 (`37973b8b3`), and `keywords:` metadata on 2026-07-13 (`21e1640ee`). This report re-read the decision on December 12; it did not independently replay those commits. The recall cleanup's reach—a command family, wire/facade layer, UI modal, doctor check, and docs page—may show the maintenance cost better than a line count. Verify any number before publishing. This is a scoped lesson about premature mechanisms, not a rule against all memory or retrieval features.

### 4. `ai_slop`

- ⚓ **Anchor · Not-ready beat 2 of 2 · Carries:** [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]]. **Job:** turn “slop” into specific failures SASE has experienced. **Recommended claim:** “I've noticed four kinds of AI slop—backward-compatibility cruft, unused features, duplicated logic, and prompt debt—and SASE has fallen victim to every one of them.” **Say:** explain the categories in ordinary language and support them with actual incidents; make Mentors the concrete unused-feature warning, then fold in Fighting Slop as a limited response. **Skip:** a second complexity confession, treating every compatibility provision as waste, or suggesting that tools prove the problem is solved. Roughly 250–300 words, folds included.
- **Evidence still needed:** the notes request a caught example for each category but provide none for backward-compatibility cruft, duplicated logic, or prompt debt. Preserve those as drafting requirements, not incidents this research verified. Mentors supplies an unused-feature example and Bryan's explanation of its review-noise problem. Prefer a few concrete episodes demonstrating several categories to four miniature essays. The December 8 reconciled carry list supersedes the earlier recommendation omitting Mentors.

### 5. `fighting_slop`

- 📎 **Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2, its response, normally 1–3 sentences.** **Job:** explain a demonstrated intervention rather than enumerate tools. **Preserve the full candidate set:** feature flags, `symvision`, the `toobig_split` routine, `sase footprint`, **and bead triage** (Bryan's December 4 reminder). The earlier notes request one caught example per tool; this record supplies no such receipts. Gather the example before naming a tool as successful. Explain what it detected or helped change, and its limit. **Skip:** repeating `toobig_split` material owned by [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]], and implying that tracking or triage automatically removes bad features.
- **Recommended tightening:** retain the full evidence queue here, but use the strongest one or two verified interventions in the article and link supporting detail. Four tool examples plus bead triage would crowd a 1–3-sentence fold and its host's 100–300-word beat. This is a proposed reduction in the earlier “one example per tool” writing requirement, not an already-approved change. Until examples are selected, no frontmatter claim rewrite is needed.

### 6. `mentors`

- 📎 **Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2, its major warning / unused-feature exhibit, 2–3 sentences.** **Job:** state plainly that a fully built subsystem is not necessarily worth using. **Say:** mentors are SASE's automated code reviewers; I stopped using them and do not recommend them. Bryan's diagnosis is review noise: when an agent author responds to every nit, low-value comments can cause more commits and repeated review. **Recommended claim:** “Mentors are SASE's automated code reviewers. I stopped using them and don't recommend them: in hindsight, the review noise could cost more than the useful findings.” Keep the timeline and receipts in the evidence note. **Placement:** this implements Bryan's December 8 request and supersedes “Later / park for a plugin post.” Mentors are core code, not a plugin; do not present them as a usable plugin in [[sase_blog_zettel/everything_is_a_plugin|Everything is a Plugin]].
- **Receipts [historical snapshot, 2026-12-08, apollo; VERIFY before publishing]:** the earlier audit counted 6,267 source lines in 24 mentor-named files and 4,543 test lines in 18, with 33 `sase-core` files mentioning mentors. It found no configured `mentor_profiles`, no `MENTORS:` sections across 14 project files including archive, no mentor-output directory, no mentor runs among 10,296 indexed agents, and zero uses on 14 Footprint surfaces recorded since August 30. Footprint itself marked these too new to judge. These are scoped observations and corroboration, not proof that nobody ever used mentors. The note cites `21da671e2b` (2026-08-09) deleting the last `gotchas` / `complete` profiles from `sase/sase.yml`; confirm before presenting the date as independently verified. Prefer the personal account plus one legible receipt over a wall of numbers.
- **Source / interpretation:** [[ref/blogs/solving_code_review_at_anthropic#^h-dcac62073a6d|How the Claude Code team does code review]] is already read in Bryan's library. His October 23 annotation says, “This feels like the problem I was having with mentors.” This supports his retrospective interpretation, not a measured SASE experiment establishing causality. Soften the earlier universal “an agent author fixes every nit” to “can,” or keep it explicitly within his experience. Do not revive “zero runs in 98 days” without a defined, rechecked window.

## Exact hide manifest

Apply only **after** the new notes have been appended and checked. These are all currently visible older top-level note bullets in the six records. Add one `#hide` to each listed lead line, preserving its timestamp, wording, links, and indented children. Leave the six already-hidden December 7 recommendations unchanged. Tagging the parent lead rather than each nested receipt matches the Conclusion examples.

| Record | Visible older bullets to hide: timestamp and distinguishing lead | Count |
| --- | --- | ---: |
| `sase_is_too_complex` | Nov 18 00:00 “Maybe Fable 5.2…”; Dec 8 19:17 “⚓ Anchor — the Not-ready…”; Dec 9 11:54 “Carries…” | 3 |
| `breadth_and_depth` | Dec 8 19:17 “📎 Fold → …” | 1 |
| `delete_stuff` | Dec 8 19:17 “📎 Fold → …”; Dec 8 19:17 “PROPOSED CLAIM…” | 2 |
| `ai_slop` | Dec 4 08:08 “Categories…”; Dec 8 19:17 “⚓ Anchor…”; Dec 8 19:17 “PROPOSED CLAIM…”; Dec 8 20:22 “Carries…” | 4 |
| `fighting_slop` | Dec 4 06:54 “Mention bead triage!”; Dec 8 19:17 “📎 Fold → …” | 2 |
| `mentors` | Dec 8 19:54 “📎 Fold → …”; “Receipts…”; “My own diagnosis…”; “PROPOSED CLAIM…”; “Alternative not taken…” | 5 |
| **Total** | **17 newly hidden; 6 previously hidden; 23 older note bullets retained** | **17** |

The additions above total **12 visible new note bullets**. These are snapshot checks, not instructions to hide a future note someone adds. Re-read the six records before applying; match dates and lead text rather than “all bullets except the last N.” Do not tag the file's frontmatter or its index entry.

### Applying and checking the additions

The inspected CLI supports repeated `-n` arguments and a no-write preview:

```text
bob records update sase_blog_zettel <stem> --dry-run -n '<first note body>' -n '<second note body>'
bob records update sase_blog_zettel <stem> -n '<first note body>' -n '<second note body>'
```

These are syntax templates. Pass actual prose as structured subprocess arguments; do not paste apostrophe-containing text into this shell template. Omit the leading Markdown `- ` and let Bob add the date and agent signature. Keep proposed claims in notes until the final editor chooses to apply a separate `-s claim=…` operation.

**Implementation limit:** the `bob records update` help inspected here exposes field edits and note appends; its guarded JSON envelope advertises `field.set` / `field.unset`. It does not document tagging an existing note bullet. This report supplies the exact hide edit, not an invented flag. Use the established note-hiding editor action or a separately verified supported mutation path. New agent-authored record notes must go through Bob's signed-note commands, per SASE's Obsidian memory; do not bypass that rule with a whole-file rewrite.

After application, check: all six records remain in `not_ready`; statuses remain two anchors and four folds; reciprocal relationships agree; the 17 targeted bullets gained exactly one tag; nested text remains; all 12 new notes are visible. Check the actual record view as well as the Markdown. A consolidation does **not** qualify a record for `placed`: the album reserves that for claims covered in article prose.

## How to write “Why SASE is still NOT ready?”

### Establish what “ready” means

Open briefly with the distinction between Bryan's daily use and what he is willing to recommend to someone else. The latest Out of Tokens claim explicitly says SASE remains his daily driver; implying it is unusable would contradict that account. Name the dependence on the author's knowledge, maintenance effort, or judgment that he can actually substantiate. This research did not measure installation failures, security defects, adoption, or reliability.

Possible framing, to adapt in Bryan's voice: “I use SASE every day. That gives me evidence that it helps me, but it doesn't establish that I've made a tool I can confidently recommend to someone else. Two problems still make me hesitate: the complexity I've accumulated and the work I still need to do to keep generated output useful.” This is proposed prose, not a new technical finding.

The existing `still` and `NOT` heading can stay; define the scope in the body. If “might never be ready in its current form” survives, explain it here once; the Conclusion should not repeat the apology. Do not promise a rewrite or rename merely because an older note raises that possibility.

### Give the anchors different arguments

**Complexity** is accumulated design and maintenance burden. **Slop** is concrete low-value or misleading output that can worsen that burden. Mentors connects them, but should not be narrated in full twice.

For complexity: ownership of the missing policy → breadth as a cause → concrete deletion → the evidence now required before adding machinery. The corpus decision supplies a story with real cleanup costs and a condition for reopening the decision. The lesson is more useful than “delete more”: demonstrated need should justify the mechanism and its ongoing burden.

For slop: briefly name the four categories, then give Mentors the most space. Define “prompt debt” using Bryan's actual example before expecting readers to understand it. Explain why review noise mattered, then show one or two verified interventions. End with the remaining judgment or uncertainty. Listing controls does not establish readiness.

A working budget is a 40–60-word opener, 200–280 words for complexity, and 250–300 for slop, folds included. Link detailed receipts. If four category incidents and five tool examples do not fit, resolve the scope explicitly instead of expanding into a second abstraction tour.

### Keep observation, interpretation, and remedy distinct

| Material | Supports | Does not yet support |
| --- | --- | --- |
| Bryan stopped using mentors and recognized review noise in his annotation | Personal account and retrospective diagnosis | A general claim that automated review is ineffective |
| December 8 empty configuration / output / index observations | No recorded use in audited locations then | No use anywhere, ever; a fresh December 12 measurement |
| Footprint zeroes and 824/3,732 | A lead for usage investigation | A percentage of the codebase that should be deleted |
| `decisions:corpus-before-mechanism` | A documented deletion lesson with named changes | Proof that every current retrieval feature lacks a use case |
| A flag, linter, routine, tracker, or triage process | A candidate countermeasure | A caught incident or demonstrated improvement |

Do not equate compatibility with cruft, large files with bad architecture, or a missing usage event with dispensability. Precision strengthens the criticism.

### Resolve the actual publication gaps

1. Choose real examples for compatibility cruft, duplicated logic, and prompt debt—or narrow the four-category promise if they cannot be substantiated.
2. Choose which Fighting Slop tools earn space through actual outcomes. Preserve bead triage in the evidence queue even if its article mention is short.
3. Recheck only quantitative receipts selected for publication, recording date, scope, definitions, and caveats. Omit numbers that do not improve the paragraph rather than launching a new census project.
4. Keep the Mentors warning prominent enough to satisfy Bryan's request, with review noise framed as his diagnosis.
5. Leave Future work's possibilities and the Conclusion's personal status / job introduction ask in their own sections. This section supplies present constraints and lessons.

An effective ending states what evidence would change Bryan's confidence—perhaps a smaller maintained surface or demonstrated improvement in review signal—without inventing a release date or new commitment. The section earns trust by showing what changed his mind and what remains unresolved.

## Sources and limits

This is an editorial synthesis, not a new implementation or production-readiness audit.

- Album schema: `bob records show sase_blog_zettel -f json` and `bob props show sase_blog_zettel -f json`. Anchors are 100–300-word beats; folds are 1–3 sentences inside a named host; `placed` requires article prose coverage.
- All six target record bodies, including hidden recommendations and nested receipts, read with `bob records update sase_blog_zettel <stem> --dry-run --format json` and no mutation arguments.
- All five `close` record bodies read by that no-write method: `monorepo_tools_are_trending`, `out_of_tokens`, `recursive_sase_improvement`, `swes_only_build_factories_now`, and `tree_shaker_not_a_jelly_maker`. These are shared historical examples, not peer output from this swarm.
- Current article outline: `bob prose list -f json`, identifying `sase_blog_contents.md`. Full article prose was not read; section order and word counts are outline evidence only.
- Audited SASE memory: `obsidian.md`, `sase_artifacts.md`, `roster:decisions`, and **`decisions:corpus-before-mechanism`**, the governing decision for the deletion lesson. No policy change is proposed.
- Existing reference annotations: `bob ref show ref/blogs/solving_code_review_at_anthropic -c -f markdown`, confirming finished reading state, the October 23 comment, and the review-noise passage. Use the vault link above for the personal annotation. The library records the source as [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/); its live web page was not fetched or used as a separate source.
- Current `bob records update`, `bob capture`, and `sase artifact create` help, consulted for mutation and registration behavior. No vault content, claims, hidden tags, or source code were changed.

The mentor and census numbers remain dated evidence from the existing notes, not remeasurements. The corpus decision itself was re-read, but its commits were not independently audited. Preserve these distinctions when applying the consolidation.
