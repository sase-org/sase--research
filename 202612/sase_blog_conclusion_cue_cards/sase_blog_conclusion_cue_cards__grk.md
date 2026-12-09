# Close-section teleprompter: hide the lab notes, keep one cue card, skip nested xlarge

> **Research query:** I am about to write the Conclusion. The generated track `~/bob/sase_blog_zettel/tracks/section/close.md` was useful and also too noisy. Should this swarm launch an epic, with all xlarge phases, that hides old note bullets, collapses fold/anchor lines, and writes solid dictation guidance onto each close record? Critique that plan, adjust it where it is wrong, and recommend how to implement it. Also give in-depth guidance for what the Conclusion itself should say.

**Date:** 2026-12-09 · **Researcher:** grk · Independent pass. I did not read the peer swarm reports (`__cdx`, `__cld`, `__mus`).

## Bottom line

Hiding the lab notes and leaving one fold-or-anchor cue card per close record is a **good idea**. Launching an epic whose every phase is literal `size: xlarge` is a **bad idea**. The five close records already share one sitting, one spine heading, and one three-beat arc. They are one work unit. Literal `xlarge` means each phase stops to author another epic (`sase_sizes.md`; `decisions:size-alias-effort-ladder`). The last blog epic already rejected that reading: it shipped `size: medium` with `model: '@xlarge'` so workers implemented directly.

This research swarm should **not** each launch an epic. Write the five cue cards here. The lead proposes **one tale, `size: medium`, `model: '@xlarge'`** that rewrites the five `## Notes` sections, tags every non-cue bullet `#hide`, and runs one `bob albums sync`. If a reviewer gate is wanted, the same work is an epic of **one or two medium phases**, still on `@xlarge`. Either way, agents still do not dictate prose.

The writing problem is larger than the track noise. A Conclusion that follows Not-ready and Future Work has to **land**, not recap. Keep the spine's three-beat order: factory thesis (with two folds woven in) → tree-shaker aftertaste → one GitHub ask. Target **about 350–500 words**, not three full 100–300 word anchors stacked end to end.

![Three-beat Conclusion: factory landing with two folds, tree-shaker tone, one GitHub ask](figure_three_beats.png)

**Caption.** Not-ready and Future Work already spent those beats. Beat 1 lands the factory thesis and weaves the monorepo proof and the next-factory aphorism. Beat 2 is the tree-shaker aftertaste. Beat 3 is one GitHub ask. Rendered with Mermaid CLI 12.0.0 under the Highlights PDF config (SVG 607.2 × 801 px, fit 100%).

## Verified desk (2026-12-09)

Re-derived from the live vault, the generated close track, bob-cli's hidden-note contract in the opened checkout, and the completed marking epic.

| Item | Value | Consequence |
| --- | ---: | --- |
| Album records | **74** (`20` ⚓ · `51` 📎 · `3` ✂️ · `0` 🌱) | Triage is done. This pass must not re-triage. |
| Close records | **5** (`3` ⚓ · `2` 📎) | Small enough for one sitting and one work unit. |
| Close note bullets | **21** roots (`16` visible · `5` already `#hide`) | The five hidden roots are the Dec 7 🤖 Recs. The noise is the other sixteen. |
| Close track | `tracks/section/close.md`, 89 lines, `5 hidden notes` | Recs are already stripped. Process notes, receipts, stale carries, and PROPOSED CLAIMs still print. |
| Spine heading | `## 6. Conclusion` is still `TODO` | The three-beat link tree is already right: factories (monorepo, recursive) → tree-shaker → out of tokens. |
| Live task | `sase_blog_v1_draft#^enrich-conclusion` is `[/]` | This swarm is research for that task, not a second album-wide marking epic. |
| Next-steps sitting 1 | Conclusion, energy-first | A nested-xlarge epic misses the sitting the calendar already assigned. |
| `bob records update` | Appends `-n` notes; envelope is `field.set` / `field.unset` only | There is **no CLI to add `#hide` to an existing bullet**. |

Visible noise on the five records, counted from the source notes (the track is a projection of these):

| Record | Status | Visible bullets today | What the extras are |
| --- | --- | ---: | --- |
| `monorepo_tools_are_trending` | 📎 | 5 | 2026-11-21 link, fold verdict, receipts, VCS-agnostic audit, PROPOSED CLAIM |
| `out_of_tokens` | ⚓ | 4 | Anchor verdict, PROPOSED CLAIM, stale-carry essay, "Carries: none" |
| `recursive_sase_improvement` | 📎 | 2 | 2026-11-22 "different name?", fold verdict |
| `swes_only_build_factories_now` | ⚓ | 2 | Anchor verdict, separate Carries list |
| `tree_shaker_not_a_jelly_maker` | ⚓ | 3 | Anchor verdict, PROPOSED CLAIM, "Carries: none" |

The fold/anchor verdicts that already exist are the right *kind* of line. They are the wrong *content*. They narrate process ("Per the accepted 2026-12-07 Rec", "overrides Rec", "integration phase", "Differs from the 2026-12-07 Rec") instead of telling you what to *say*. That is why the track felt useful and also unhelpful.

## Critique of the proposed plan

The request has four parts. They are not equally good.

### 1. Hide old notes with `#hide` — do this

Bob already hides a record-note bullet whose marker line carries the whole token `#hide`, with its indented subtree, from stored album tracks and reading editions (`docs/records.md`, Hidden notes, in the opened bob-cli checkout). Matching is exact lowercase `#hide`. Rec notes already use it; that is why the close track reports `5 hidden notes` while still dumping receipts and carry essays. Extending the same tag to the rest of the lab notes is using the corpus you already have (`decisions:corpus-before-mechanism`). Do not invent a second hide mechanism, a Notes-section schema field, or a "teleprompter" album view.

### 2. One visible fold/anchor bullet with carries and guidance — do this, with a content rule

Keep exactly one unhidden agent note per close record: the ⚓ / 📎 line. Put carry wikilinks on that line when the record is an anchor. Reduce the line to: status mark, host or carry links, and **dictation guidance**. Guidance means what to speak, how long, what to refuse, and the spoken claim. It does not mean a history of how the verdict was reached. Process belongs on a `#hide` bullet, including the Rec, the stale-carry reconciliation, and "Carries: none" as a separate essay.

### 3. Launch an epic from this research swarm — do not

Four researchers launching four epics against the same five files is how you get four vault-lock collisions and four overlapping `bob albums sync`s. The lead synthesizes; one planner proposes. The live task is already `^enrich-conclusion`. An epic is optional packaging around that task, not a second source of truth.

### 4. All phases `size: xlarge` — refuse the literal reading

`sase_sizes.md`: `xlarge` is rare; use it when the worker is expected to author an epic. Tale plans cannot be `large` or `xlarge`. The completed marking epic `plan:202612/sase_blog_anchor_fold_cut.md` (`sase-1wv`, status `done`) already met this exact wording from `^anchor-fold-cut` ("one xlarge phase… and one xlarge for each other note") by setting `size: medium` and `model: '@xlarge'`. Its departure note is the governing precedent: literal `xlarge` would have been about ten serial nested planning gates for `bob records update` work. This job is five notes, not seventy-four.

Bryan's own grouping rule on that task still applies: related notes share a phase. These five records are the Conclusion sitting. They share a host (`swes_only_build_factories_now` carries both folds), a spine heading, and a three-beat arc the Future Work decision was written to protect (`future_work_shape = promote_in_future`, "future keeps the Conclusion's 3-beat arc").

![Work-unit choice: one tale on @xlarge, or one or two medium phases; literal xlarge nests planning](figure_work_unit.png)

**Caption.** The five close records share a sitting, so they share one work unit. Literal `size: xlarge` nests a planning gate per phase and misses the dictation sitting. `@xlarge` names the model. Prefer a medium tale; use a one- or two-phase epic only if you want a reviewer gate. Rendered with Mermaid CLI 12.0.0 (SVG 662.0 × 786 px, fit 98.6%).

## Adjustments I would make (called out)

1. **Interpret "xlarge phases" as `model: '@xlarge'` with `size: medium` (or a medium tale), not `size: xlarge`.** Same reading the last blog epic already shipped. Literal `size: xlarge` is the adjustment I refuse.

2. **One work unit, not five phases.** Honor the "unless two or more have a clear relation" clause. If an epic is used anyway, cap it at two phases: `hide-and-collapse` then `write-guidance`, both medium, serial, one `bob albums sync` at the end. I would rather merge those into a single tale.

3. **Researchers do not launch.** This report supplies the cue-card text. The lead's planner copies it. Four parallel `sase plan propose` runs would fight over `~/bob`.

4. **Do not hide a PROPOSED CLAIM until its wording lives on the cue card.** The separate `PROPOSED CLAIM:` bullets are currently the best spoken English on the cards. Merge them into the visible ⚓ / 📎 line, then `#hide` the old bullet. Do not edit `claim:` (the marking epic's "PROPOSED CLAIM, don't overwrite" convention still holds).

5. **Do not drop Bryan's still-live instructions.** The 2026-11-22 "With a different name than SASE?" and the 2026-11-21 monorepo-tools link are human notes. Absorb them into the cue card (optional color; a pointer to `done/sase_blog_done#^monorepo-tools-zettel` as a `[VERIFY]` source), then hide the originals. Deleting them would lose the only author questions on those cards.

6. **Keep receipts on disk, hidden.** The LOC/commit counts and the VCS-agnostic plugin check are `[VERIFY on publish]` material. They are grab-bag in a Conclusion sitting and gold in the agent lane later. `#hide` them. Do not delete them.

7. **Do not change `status`, `section`, or `claim:`.** This is a teleprompter pass, not a second triage. Demotion of `tree_shaker_not_a_jelly_maker` stays a whole-read option, not this epic's job.

8. **Do not expand to other sections in this pass.** `how_i_use_sase.md` and `not_ready.md` have the same process-note problem. Prove the pattern on close (`decisions:corpus-before-mechanism`). A later tale can copy it if the Conclusion sitting actually gets quieter.

9. **Surgical rewrite of `## Notes` is in scope; a new bob-cli note-edit API is not.** `bob records update -n` can only append. The JSON envelope cannot rewrite note bytes. The marking epic banned raw vault edits because the CLI could do status+note. Here it cannot. The justified exception: rewrite the five records' `## Notes` sections in one guarded sitting (diff + `bob albums sync`), and do not start a bob-cli feature for five lines of `#hide`.

10. **Agents still do not draft `sase_blog_contents.md`.** Cue cards are talking points. The spine stays `TODO` until you dictate.

11. **Cancel or rewrite the launch-task polls rider.** `sase_blog_launch.md` still has "Create the conclusion's polls as `type:poll` GitHub issues." The accepted Rec and the PROPOSED CLAIM already killed polls. That rider will otherwise reintroduce a beat the close records no longer want. File it as follow-up after this swarm; do not have four researchers each create a task bead.

## What the Conclusion is for

The album's own close description is the job: "Where I land: software factories, tree shaking, and an open call to steal the ideas." The spine already sequences that as three beats. Future Work sits in its own section immediately above, by an accepted plan decision, so the Conclusion is not a roadmap and not a second Not-ready.

Map that onto ordinary conclusion craft (UNC Writing Center, "Conclusions"; not in your library — method only, no new reading):

- **So what?** The factory thesis. Building the software factory is the only SWE job left, and that is a depressing landing, not a slogan.
- **Synthesize, don't summarize.** Do not recap slop categories, complexity, or the Future Work list. The reader just heard those. Show how they fit: you spent a year building a factory, the factory's job is the next factory, and the jelly is on the table.
- **A course of action.** One answerable GitHub issue, not a poll farm.
- **Refuse the grab-bag.** Receipts, plugin-hook taxonomy, stale carry lists, and "maybe a different name than SASE?" as a subsection are extra facts that did not earn a beat. UNC names this failure mode. Folds exist so those facts can live as a clause inside beat 1 instead of as their own ending.

Other failure modes that this particular close is already tempted by:

- **"In conclusion."** You do not need the heading to announce itself in the first sentence. The factory sentence *is* the landing.
- **Sherlock Holmes.** Do not hide the factory thesis until the last page if the body already earned it. Intensify ("ONLY job") rather than unveil.
- **Three competing endings.** A manifesto, a humility card, and a CTA will fight if each one runs 250 words. Descend in length: thesis long, tone medium, ask short.
- **America the Beautiful.** "Steal the ideas" can go sentimental. The tree-shaker card is already the dry version. Keep it dry.
- **A second Not-ready.** "It likely never will be [ready for production]" belongs in beat 2 as tone, and only after you delete "or even individual use" as the Rec already asked.

Doto, *A System for Writing* (finished in your library): main notes are for thinking; writing for readers is a later, different pass. The close track is a **teleprompter**, not a draft. Translate the claim into spoken English in the spine. Do not paste the zettel. That is the same translate-don't-copy rule the album-to-v1 report already settled. The current visible notes fail that test because they are a lab notebook of how agents marked the album.

The playbook's four-part anchor (lived pain, SASE answer, one episode, one trade-off) still applies, but only to beat 1. Beat 2 is tone. Beat 3 is a door. Forcing four parts onto the tree-shaker and the ask is how you get two extra essays at the end of an essay.

## Dictation architecture (the sitting)

Open `sase_blog_contents.md` at `## 6. Conclusion` with `tracks/section/close.md` in a split pane. After this cleanup, that pane should show five claims and five cue cards.

**Beat 1 — `swes_only_build_factories_now` (150–250 words).**
Speak the depressing landing. The body of the post has been a tour of a factory. The close says the job *is* the factory. One concrete episode: you, one person, with agents, in under a year. One trade-off: you became the person who builds factories instead of the person who ships a ready product. Do not recap Not-ready. Do not preview Future Work (it already ran). Weave the two folds as you go.

**Fold — `monorepo_tools_are_trending` (2–3 sentences inside beat 1).**
First-person proof, not a tools forecast. Agent-written code hits monorepo scale fast, so build VCS-agnostic and plan for scale from day one. That is Bryan's 2026-12-08 annotation, taking his Conclusion option over Future Work. Drop the tools-are-about-to-become-popular claim as a forecast; keep it as a consequence of the scale you actually hit. Park the `wc -l` receipts behind `#hide` and drop `[VERIFY: commits/LOC]` rather than quoting a line count while speaking. The 2026-11-21 `^monorepo-tools-zettel` link is a source pointer, not a sentence.

**Fold — `recursive_sase_improvement` (one aphorism inside beat 1).**
The factory's job is to build the next factory. "SASE's purpose is to build the next SASE." The 2026-11-22 question (a different name than SASE?) is optional color: one clause if it lands in the mouth, gone if it does not. It is not a beat. The Rec's alt (cut if no outward outcome survives) is the demotion dial *during* dictation, not a pre-sitting re-triage.

**Beat 2 — `tree_shaker_not_a_jelly_maker` (80–150 words).**
Aftertaste, not a second manifesto. You shook a tree for a year; here is some jelly; you never claimed production-ready. Delete "or even individual use." Do not apologize at length; Not-ready already did the census. No folds. If this beat wants more than ~150 words, it is stealing from beat 1. Whole-read demotion to a closing paragraph of beat 1 stays legal; do not do that in this cleanup.

**Beat 3 — `out_of_tokens` (60–120 words).**
The door. One request, one venue: an issue on SASE's GitHub naming the design decision you got most wrong. Break it, steal the ideas, or help shape v2. No `type:poll` issues (they do not exist; the Rec already said so). No leftover Future Work questions as "hosts." Last sentence is the ask. `[VERIFY on publish: the repo is public and accepts issues.]`

**Word budget.** Three anchors at the playbook's 100–300 band would be 300–900 words of close, which is 8–20% of a 4,500–6,000 word essay and reads like a second article. 350–500 words total, folds included, is a landing. If the whole-read is over budget, shorten beat 2 before touching beat 1.

**After the sitting.** Mark the five cards `placed`. From then on, edit the spine. Do not return to the zettels for prose. Leave `[VERIFY]` tags in the manuscript for the agent lane.

## Cue cards to paste (the actual deliverable)

These are the five unhidden bullets I would leave. Everything else on those records gets `#hide` after any still-live instruction has been absorbed. Dates will be the worker's write-minute.

### `swes_only_build_factories_now` (⚓)

> ⚓ Anchor — Beat 1 of the Conclusion, the landing. Speak the factory thesis as the so-what of the whole essay: building the software factory is now the only SWE job, and say the honest cost. Do not recap Not-ready or Future Work. ~150–250 words: the lived shift, SASE as one factory you built, one trade-off (you became the factory builder). Carries: [[sase_blog_zettel/monorepo_tools_are_trending|Monorepo Tools are Trending]], [[sase_blog_zettel/recursive_sase_improvement|Recursive SASE Improvement]]. Spoken: "Building the software factory is the ONLY job left for us."

### `monorepo_tools_are_trending` (📎)

> 📎 Fold → [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]] — 2–3 sentences of first-person proof inside beat 1, not a tools forecast. Agent-written code grew a one-person project to monorepo scale in under a year, so build VCS-agnostic and plan for scale from day one (Bryan's 2026-12-08 annotation, Conclusion option). Drop `[VERIFY]` commit/LOC figures from the hidden receipts; do not list tools. Spoken: "When agents write the code, even a one-person project reaches monorepo scale fast. So build VCS-agnostic and plan for scale from day one."

### `recursive_sase_improvement` (📎)

> 📎 Fold → [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]] — one aphorism at the end of beat 1: the factory's job is to build the next factory. The 2026-11-22 question (a different name than SASE?) is optional color, one clause or cut while speaking. Spoken: "SASE's purpose is to build the next SASE."

### `tree_shaker_not_a_jelly_maker` (⚓)

> ⚓ Anchor — Beat 2, tone card after the thesis. 80–150 words. Frame the jelly: this post was never a product launch; it is what fell out of a year of tree-shaking. Delete "never individual use." Do not reopen Not-ready. Carries: none. This is the aftertaste, not a second manifesto. Spoken: "I'm a tree shaker, not a jelly maker. With that said, here's some jelly. I never claimed that SASE is ready for production use. To the contrary, it likely never will be. This post was never about that."

### `out_of_tokens` (⚓)

> ⚓ Anchor — Beat 3, the door. 60–120 words. One request at a real venue: an issue on SASE's GitHub asking which design decision you got most wrong. No `type:poll` issues. Do not host leftover Future Work questions. Carries: none. Last sentence is the ask. Spoken: "I'm just about out of time, money, and tokens to spend on SASE, so I'll end with one request: tell me, in an issue on SASE's GitHub repo, which design decision you think I got most wrong. Break it, steal the ideas, or help shape v2." `[VERIFY on publish: the repo is public and accepts issues.]`

## How to implement (the tale, or the small epic)

**Scope.** The five files under `~/bob/sase_blog_zettel/{monorepo_tools_are_trending,out_of_tokens,recursive_sase_improvement,swes_only_build_factories_now,tree_shaker_not_a_jelly_maker}.md`, then one `bob albums sync` so `tracks/section/close.md` and the reading edition regenerate. No spine edits. No status/section/claim edits. No other sections. No bob-cli source changes.

**Per record.**

1. Rewrite the existing ⚓ / 📎 bullet to the cue card above (or append a new dated cue card and `#hide` the old verdict, if keeping the write-minute audit trail matters more than a single line).
2. Move carry wikilinks onto that anchor line. `#hide` the separate "Carries:" bullet.
3. Merge PROPOSED CLAIM wording into the cue card, then `#hide` the PROPOSED CLAIM bullet.
4. Add `#hide` to every remaining root note bullet, including Recs (already tagged), receipts, VCS audits, stale-carry essays, and absorbed human notes. Subtrees hide with their root. Exact token `#hide`, not `#Hide` or `#hidden`.
5. Confirm the record still has **exactly one** unhidden note bullet, and that it is the fold/anchor line.

**Why a file rewrite is allowed here.** `bob records update -n` appends. It cannot tag an old bullet. A new bob-cli `note.edit` op would be mechanism ahead of this five-file corpus. Rewrite `## Notes` on these five records, keep a diff, then sync.

**Sync and check.**

- `bob albums sync` once, at the end.
- `tracks/section/close.md` should list five records, each with one visible Notes bullet, and a larger hidden-note count (today 5; after this, on the order of 16 hidden roots plus the five Recs that are already hidden — some Recs stay, so expect **~16 hidden notes** on the track lede if each old visible root is tagged).
- `bob ref create sase_blog_zettel/tracks/section/close` should match that quieter page. `bob ref create … -U` still shows the lab notes.
- `bob records/albums check` stays clean.

**Out of scope for the worker.** Dictation. Spine edits. Launch-task poll rewrite (report it). Copying this pattern to `how_i_use_sase` / `not_ready`. Building hide UI.

## Recommended solution

1. Treat this swarm's reports as the writing brief. Do not wait for another research round.
2. Lead proposes **one tale**: `size: medium`, `model: '@xlarge'`, scoped to the five close records, with the five cue cards above as the spec. If you want a gate, make it an epic of **one** medium `@xlarge` phase (two only if you split hide from rewrite).
3. Do **not** set `size: xlarge` on any phase.
4. Worker rewrites `## Notes`, tags old bullets `#hide`, syncs tracks, stops.
5. You dictate the Conclusion in one sitting from the cleaned track, in the three-beat order the spine already has, ~350–500 words, agents off the prose.
6. After the sitting, if the quieter track actually helped, copy the pattern to other section tracks with a second small tale — not as a hidden extra phase of this one.

The hide-and-guide pass is real work and worth doing. It is not seventy-four-record epic work, and it is not nested planning work. It is five cue cards so you can talk.

## Sources

- Live vault, 2026-12-09: `~/bob/sase_blog_zettel/tracks/section/close.md` and the five record notes; `how_i_use_sase.md` / `not_ready.md` as the same-noise control; `sase_blog_contents.md` §6; `sase_blog_v1_draft.md` (`^enrich-conclusion`, completed `^anchor-fold-cut`); `sase_blog_launch.md` polls rider; `sase_blog.md` ("I need your help. I'm out of tokens."; original `type:poll` idea); album frontmatter close description.
- bob-cli opened with `sase repo open`: `docs/records.md` (track projection, Hidden notes, `bob records update` envelope limits); `src/native/markdown/hidden_notes.rs`; glossary strand `note-bullet`.
- Plans sidecar: `plan:202612/sase_blog_anchor_fold_cut.md` (done; medium + `@xlarge`; 3-beat close; "PROPOSED CLAIM, don't overwrite"; grouping rule).
- Audited research: `research:202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook.md`; `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`; `research:202612/sase_blog_next_steps/sase_blog_next_steps.md`.
- SASE memory: `roster:decisions`; `decisions:corpus-before-mechanism`; `decisions:size-alias-effort-ladder`; `sase_sizes.md`; `sase_beads.md`; `obsidian.md`.
- Method: UNC Writing Center, "Conclusions" (synthesize, so-what, grab-bag, no "in conclusion"); Doto, *A System for Writing*, already finished in the library (writing-for-readers as a later pass). No new reading assigned.

Library check: 1 of 14 candidates already in your library (1 finished: Doto). Ahrens, Graham, Zinsser, McPhee, and the UNC/Harvard URLs were `not_found` in `ref/` (absence is not proof they were unread).
