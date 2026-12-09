# Make the conclusion notes a usable writing brief

Independent research by **cdx** · 2026-12-09

## Recommendation in brief

Proceed with the cleanup. Keep the five close records, preserve their three-anchor/two-fold arrangement, and give each exactly one visible, compact writing instruction. Retain old notes behind `#hide`, merge the factory anchor's two carry links into its active anchor bullet, and regenerate the track through Bob.

The important addition is **claim reconciliation**: hiding historical notes alone leaves contradictory claims prominently quoted in the generated track. Address those claims in the same editorial pass. Keep the deeper argument, alternatives, evidence limitations, and implementation rationale in the research report, away from the five visible bullets.

A small, sequential epic with three `xlarge` phases is sufficient. The size should buy careful judgment, not more generated prose. This report supplies an independent recommendation for the swarm lead; it does not launch a competing epic or edit the vault.

## Evidence and limits

I independently inspected:

- The five source records selected by `section = "close"`, through read-only `bob query` calls, including claims, status, note text, nesting, and links.
- The live album schema through `bob records show sase_blog_zettel -f json`.
- The intro, limitations, and future-work record claims, and the prose outline for `sase_blog_contents.md`.
- Bob's documented track and hidden-note contracts, renderer, and existing renderer tests at bob-cli commit `32c1ddc3b73e3b1a5011c2390c08477b5cc11efc`. The installed CLI reports `bob 0.8.0`.
- A read-only track-edition preview: `bob ref create sase_blog_zettel/tracks/section/close -d -f`. It reported five records, three anchors, two folds, five hidden notes, nine resolved links, zero unresolved links, and **writes: none**. The initial preview without `-f` refused because today's edition already exists; the second command only previewed a reread.

I did not inspect any sibling researcher's report, transcript, summary, or findings. I made no vault or application-code changes. The track preview establishes membership and rendering metadata; this was not a visual inspection of the stored page or its PDF. My prose recommendations are based on the source material and outline, not a complete line edit of a finished manuscript. The outline reports 626 words overall and 27 in Conclusion, so the available prose spine is still sparse.

Prior agents' measurements and descriptions are source-note evidence, not independently verified facts about current repository size, public issue settings, or Bryan's present finances. No recommendation here depends on accepting those measurements as established.

## What is actually in the close section

The current set is small enough for deliberate editing:

| Record stem | Status and relationship | All top-level Notes bullets | Already hidden | Currently visible |
| --- | --- | ---: | ---: | ---: |
| `swes_only_build_factories_now` | Anchor; carries the following two folds | 3 | 1 | 2 |
| `monorepo_tools_are_trending` | Fold into the factory anchor | 6 | 1 | 5 |
| `recursive_sase_improvement` | Fold into the factory anchor | 3 | 1 | 2 |
| `tree_shaker_not_a_jelly_maker` | Standalone anchor | 4 | 1 | 3 |
| `out_of_tokens` | Standalone anchor | 5 | 1 | 4 |
| **Total** | **3 anchors, 2 folds** | **21** | **5** | **16** |

These are root-bullet counts, not counts of nested list items or words. Preserving the current roots and editing the five active verdict bullets would leave **five visible roots and sixteen hidden roots**: eleven additional roots acquire `#hide`. Extra archival bullets, if deliberately added, would change the hidden total.

The problem is mostly conflicting purposes. Notes mix voting tallies, historical rationales, rejected hosts, reconciliation logs, unverified measurements, proposed prose, and instructions for the author. Much of that is useful archival material. It is poor material to keep re-reading while trying to write an ending.

The distinction between the older hidden `Rec:` recommendation and the later active anchor/fold verdict matters. A search for any line containing “Anchor” or “Fold” will select obsolete recommendations too. Choose one active verdict per record deliberately.

The schema already says an anchor earns its own 100–300-word beat and a fold contributes 1–3 sentences inside its host. It also says to pick the section served by the argument, and to give a fold its host's section. That supports keeping this as **three argumentative beats**, not five miniature essays.

## Critique: a good direction with two failure modes

The proposed cleanup is a useful form of progressive disclosure: display the material required for the writing task, and keep supporting history accessible from the source record. Nielsen Norman Group's guidance supports that separation and stresses that the route to secondary information must remain clear. Bob already provides the source-record link and hidden-note count. No new interface is necessary. [Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/)

However, “one bullet” is a structural constraint, not a quality guarantee. One 400-word bullet can be harder to use than four short notes. Set a working budget of **roughly 50–90 words per visible bullet**, with folds usually shorter, and no visible child bullets. Treat that as an editorial target rather than a brittle character limit.

The second failure mode is polished agent prose replacing the author's judgment. Instructions should identify a record's job, useful material, scope, and stopping condition. They should not make Bryan sound like a consensus of four models. Preserve his humor, personal stakes, and provisional ideas; distinguish those from claims about all software engineers.

The desired change is from “what previous agents decided” to “what this material helps the reader understand.” For example, “needs honest cost” is weak guidance. “Name one maintenance or verification burden that increased as generation got cheaper, then explain what that changed about your work” gives the author a usable writing move.

I would keep the epic bounded. Five source records do not justify a new notes schema, a generic classifier for agent-authored text, or a permanent migration framework. SASE's `decisions:corpus-before-mechanism` is consistent with using the existing corpus and tools before inventing machinery.

## What the conclusion should accomplish

The conclusion should leave the reader with one defensible change in perspective:

> My engineering effort moved toward designing and governing the process that produces software; SASE exposed both the possibilities and the costs of that shift.

This is a proposed organizing idea, not a claim that Bryan has already endorsed this wording.

Harvard's writing guidance suggests reconnecting the ending to the main argument, explaining its significance, and leaving the reader with an implication or action. It cautions against exhaustive repetition, substantial new counterarguments, and apologetic endings. Those principles fit this post; the specific sequence below is my editorial application. [Conclusions](https://writingcenter.fas.harvard.edu/conclusions)

### 1. Return to the factory idea with something learned

The intro record `swes_build_the_software_factory` already introduces engineers building and understanding the software factory. The conclusion should add what the experience changed, rather than repeat the metaphor.

The current closing claim goes much further: building the factory is the “ONLY job left for us.” That shifts from a personal account to a universal prediction about a profession. The inspected material does not establish that prediction. Keep it if Bryan deliberately wants a provocative thesis and has argued for it earlier; otherwise present it as an observation about his own work.

Specify what remains engineering: deciding what to build, choosing boundaries, recognizing failure, defining acceptable outcomes, and deciding what to keep. The factory metaphor becomes useful when it helps describe those responsibilities. It becomes empty when it merely means “agents write code now.”

The most interesting tension is that reducing the effort of producing code can increase the importance of maintaining and evaluating the resulting system. Let the conclusion resolve that tension into a lesson. Do not equate more commits or more lines with more value.

### 2. Use the folds to constrain that thesis

**Scale:** Bryan's recorded annotation explicitly favors discussing VCS independence and earlier attention to scale. Preserve that intent. Make this a lesson from one project, not a forecast that monorepo tools will inevitably dominate.

Separate three claims that the current notes blur:

- Large-codebase maintenance matters earlier.
- Tools benefit from working across repository/provider boundaries.
- A monorepo is the correct repository topology.

The first two do not establish the third. SASE's separate backend, plugins, and sidecars also make a simple monorepo prescription a poor fit. Prefer one concrete consequence of growth, already supported in the body, over a new statistics paragraph.

The historical “millions of lines” receipt counts blank lines, comments, docs, and fixtures. If a number is important, remeasure with a defined scope, method, and date and establish its meaning earlier in the article. Otherwise omit it. A large line count can illustrate maintenance pressure; it cannot demonstrate quality or useful output.

**Recursion:** “SASE's purpose is to build the next SASE” is memorable but risks endorsing endless infrastructure construction. Give it an outward success criterion: a simpler successor, less supervision for comparable useful work, or one concrete non-SASE outcome that the article actually demonstrates.

Aspirations are allowed. Distinguish “I want the next version to…” from a claim that recursive improvement is already autonomous or effective. If no useful consequence survives, omit this sentence from the eventual article while retaining its fold guidance in the notes. A record can be useful because it tells the author when to leave material out.

### 3. Keep tree shaking as permission to borrow

The tree/jelly metaphor contributes voice. Keep it short and attach it to a clear invitation to take useful ideas. Avoid letting it become an extended apology that cancels the value of everything the reader just read.

There is an important difference between experimental software, lack of production guarantees, and having no useful individual application. The article already has a “How I use SASE” section; “or even individual use” fights that section. The current proposed replacement removes that phrase, which is sensible, but still says SASE likely never will be ready for production. That is a forecast, not a necessary limit on the present claim.

Prefer an honest statement of current scope. The preceding “Why SASE is still NOT ready?” section already owns the detailed account of slop, complexity, and deletion. Refer to its consequence without repeating its catalog of defects. Humor should make the experiment approachable, not ask the reader to absolve it.

### 4. Finish with an answerable invitation

“Out of tokens” is a good closing device if it still reflects Bryan's intended voice. It need not imply abandonment or become an unsupported statement about money.

Make the final action concrete: **name one design decision you would change, and describe the failure it would prevent**. That is more likely to produce useful input than a generic invitation to “help shape v2.” Put one actual destination next to it.

The source notes say the promised `type:poll` issues did not exist when prior triage checked. I did not verify their current existence. Remove an unfulfilled promise from the writing brief, or explicitly make venue verification a publication prerequisite. Do not create polls or public issues as a side effect of this note cleanup.

“Steal the ideas” can remain a welcoming sentiment; it need not become a second action checklist. End on the reader's agency rather than on the author's exhaustion.

### A starting shape, not a quota

Try about **350–500 words** for the complete conclusion: roughly 180–240 for the factory lesson including both folds, 100–150 for the experimental framing, and 70–110 for the closing invitation. These are initial pacing suggestions, not schema constraints. Revise against the actual manuscript.

The three anchors do not require three printed subheadings. The two folds do not require independent paragraphs. Mention one concrete cost and one useful consequence; avoid introducing a new framework, feature tour, roadmap, or dataset in the last few paragraphs.

## Proposed visible bullets for all five records

These are writing instructions, not final blog prose. Use the vault's normal date formatting when applying them. Carry and host links use source-record paths, not generated-track heading numbers.

### Factory anchor

`swes_only_build_factories_now.md`

- ⚓ Anchor — Carries: [[sase_blog_zettel/monorepo_tools_are_trending|Monorepo Tools are Trending]], [[sase_blog_zettel/recursive_sase_improvement|Recursive SASE Improvement]]. Open the conclusion by returning to the intro's factory idea and saying what building SASE changed about your own engineering work. Name one cost of producing code faster than you can understand or maintain it. Use the scale fold as a practical consequence and recursion as a test of whether the machinery earns its keep. Treat “the only job left” as a personal conviction unless the body supports the broader claim.

### Scale fold

`monorepo_tools_are_trending.md`

- 📎 Fold → [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]] — Add one or two sentences explaining why agent-written code made scale a concern earlier than you expected, even working alone. Preserve your lesson about VCS-independent tooling; distinguish large-codebase problems from choosing a monorepo. Use a concrete maintenance consequence already established in the body. Omit the industry forecast and raw line counts unless they are necessary and independently checked.

### Recursion fold

`recursive_sase_improvement.md`

- 📎 Fold → [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]] — Use “build the next SASE” only if the next sentence explains what improves for someone: a simpler successor, less supervision, or useful work beyond maintaining SASE itself. Present that outcome as an aspiration unless the body demonstrates it. Keep this to one or two sentences inside the factory beat; omit it from the article if it sounds like an excuse to build infrastructure forever. Leave the naming question in history.

### Tree-shaker anchor

`tree_shaker_not_a_jelly_maker.md`

- ⚓ Anchor — Follow the factory lesson with a short statement of what this experiment offers readers. Keep the tree/jelly joke if it sounds like you, then name the useful ideas they can take without adopting the whole system. Refer briefly to the limits already established in “Why SASE is still NOT ready?” Avoid a second defect inventory, “never individual use,” or a prediction that useful production software is impossible. End this beat with permission to borrow, not an apology.

### Closing-ask anchor

`out_of_tokens.md`

- ⚓ Anchor — End with one request: name a SASE design decision you would change and the failure that change would prevent. Link to one venue readers can actually use; check its availability before publication. Keep the “out of tokens” line if it still expresses your situation, but let the final sentence point outward. Remove the promise of polls unless they exist. Do not revive old interface or memory carry lists, or turn this ending into a second future-work section.

The two standalone anchors need no “Carries: none” clause. Empty carry statements add process detail without helping the author.

## Explicit adjustments to the requested requirements

1. **Reconcile claims as part of the cleanup.** The track quotes a featured schema field; the current `claim` values survive every Notes edit. At minimum fix the polls promise and individual-use contradiction. Review the universal factory claim and scale forecast as editorial decisions. Archive original wording through the versioned change record; do not silently present an agent's reinterpretation as Bryan's settled position.

2. **Hide old note roots and their subtrees.** Bob hides the entire indented subtree when its root carries exact lowercase `#hide`. Tagging every child is unnecessary. This is a deliberate implementation adjustment to the literal “all bullets” wording, preserving the intended visible result with a smaller diff.

3. **One visible note includes no visible child-note backlog.** It is exactly one active top-level anchor/fold bullet per record, containing role, relevant relationship links, and compact guidance. Do not comply by nesting the old discussion under the survivor.

4. **Hide the old standalone carry bullets after migrating the real relationships.** Keeping a separate visible carry line would contradict the one-note requirement. Keep its history hidden; keep its live links in the anchor.

5. **Acknowledge the visibility scope.** `#hide` applies to this source record's other tracks and normal record/album/track reading editions too. It does not affect only the close track, and it does not remove source material. Preserve the normal source-link recovery path.

6. **Keep author notes as history, too, where the request covers them.** The old “With a different name than SASE?” note and the reminder to link references should survive unchanged except for hiding. Hiding a question does not resolve it. Do not delete those ideas or invent answers.

7. **Keep status, section membership, and titles stable initially.** A more useful claim need not trigger a retitling or another triage project. Any later status change must follow an actual editorial decision. Writing better guidance does not make an anchor “placed.”

8. **Keep the conclusion's length and voice flexible.** The word budgets and sample instructions are recommendations. Do not force identical prose lengths, require every fold to appear, or prescribe dictation as the writing method.

Possible claim directions to evaluate in the first epic phase:

| Record | Proposed direction, not an already accepted replacement |
| --- | --- |
| Factory | Building SASE shifted my work toward designing and governing the process that produces software. |
| Scale | Agent-written code made large-codebase maintenance and VCS-independent tooling matter earlier in my project. |
| Recursion | The next SASE should apply this one's lessons to deliver useful work with less machinery. |
| Tree shaker | SASE is an experiment whose useful ideas can be borrowed without treating its current implementation as production-ready. |
| Out of tokens | The most useful next contribution is one design decision you would change, and why. |

## Implementation findings

**The mechanism exists.** bob-cli's `docs/records.md`, “Album tracks” and “Hidden notes,” documents the complete behavior. `projected_member_body` in `src/native/albums/track_render.rs:913` calls `hide_record_notes` before stripping empty Notes sections. The existing `hidden_notes_hide_subtrees_and_count_on_page_and_cards` test at line 3459 covers nested hiding, counts, and visible survivors. I inspected that test; I did not run a test suite for this research-only turn.

**The generated page is not the edit target.** Bob's `decisions:album-tracks-are-stored-projections` gives `bob albums sync` sole ownership. Edit the source records, then regenerate. Body-only edits do not trigger immediate refresh. Hand-edited track pages can be classified as edited and are deliberately left intact.

**Use Bob's actual hiding rules.** Exact lowercase `#hide` must be on the list item's marker line as real text. Code, escapes, comments, and link interiors are excluded. Checkboxes, `#task` lines, and a subtree containing a task are protected from hiding; headings and paragraphs are not hidden. The inspected close notes are ordinary note bullets, but the implementation should confirm that remains true before changing them.

**Do not append the replacement blindly.** `bob records update --note` appends; it does not replace the earlier verdict. Its guarded field operations can help with claim changes, but the inspected CLI does not expose a note-replacement operation. A narrowly scoped edit of the five source documents is more appropriate than inventing a general API for this one cleanup. Preserve original bytes, check that the source has not changed, and refuse ambiguous active-verdict selection.

**Sync is broader than one track.** The inspected `bob albums sync --help` exposes no album selector. It repairs indexes, walks, catalogs, and tracks, with a vault lock and guarded writes. Preview with `bob albums sync -d -f json`, inspect the planned scope, and account for other stale generated pages before a real run. Do not assume a fictitious `--album` switch, manually edit the close track, or remove its ownership trailer.

The recommended change does not need new Bob or SASE backend behavior. If implementation discovers an actual renderer defect, separate that software work from the editorial task rather than expanding this cleanup preemptively.

## Suggested epic structure: three xlarge phases

This is a research recommendation for the lead's later implementation plan, not a submitted SASE plan or a newly created bead.

| Phase | Size | Deliverable and completion condition |
| --- | --- | --- |
| 1. Settle the editorial brief | xlarge | Read current source records and relevant manuscript context; identify the five active verdicts; settle the argument, claim changes, links, and exact replacement bullets. Record before-state fingerprints and preserve author intent. Finish with a concrete five-record change specification and a section-level brief. |
| 2. Apply the source cleanup | xlarge | One writer updates the five source records, tags historical roots, merges carry links, and applies the agreed claim corrections. Preview and run the existing regeneration path with the scope understood. Preserve unrelated authored material and provide a before/after diff. |
| 3. Verify the writing experience | xlarge | Independently read the regenerated close track against the manuscript context and compare to the source baseline. Verify the structural, link, claim, and editorial conditions below; repair defects within scope. Finish with the usable track and a concise handoff identifying any publication checks. |

Run these phases sequentially. The notes are too interdependent to benefit from five concurrent writers, especially where the host and folds must agree. The final reviewer may be independent of the writer without adding another round of competing visible recommendations.

All phases remain `xlarge`, honoring the request. This is not an argument that tagging five records requires three large coding efforts. The work is editorial judgment, safe application, and an independent reading of the result. SASE's `decisions:size-alias-effort-ladder` governs model-size aliases; it does not require large outputs.

The formal planner should cite Bob's `decisions:album-tracks-are-stored-projections`, and consult the governing decision rosters in its actual execution context. This report neither adds memory instructions nor changes an agent skill.

## Acceptance conditions that establish usefulness

- **Membership:** all five current close records remain, with three anchors and two folds, unless an explicit later editorial decision changes that.
- **Visible Notes:** each record and its generated representation has exactly one visible anchor/fold instruction and no visible child notes.
- **History:** previous non-active note text and links remain intact apart from `#hide`; active-verdict rewrites have a recoverable before-state.
- **Relationships:** both folds name the factory anchor; the factory anchor links back to exactly those two folds. Verify active incoming fold relationships across the album instead of inferring from old `Rec:` text. No separate visible carry bullet survives.
- **Claims:** the quoted claims and the active guidance agree. The track cannot simultaneously promise polls and instruct the author not to promise them.
- **Projection:** source edits drive the result; the existing renderer owns generated bytes. The track is current, not silently held or left edited. A repeat preview produces no additional changes attributable to this cleanup.
- **Readability:** the author can identify each record's role, its contribution, and what to leave out without opening historical notes. The five instructions should occupy a few hundred words, not reproduce this report.
- **Evidence:** every factual claim retained for publication is either supported or identified for checking. Historical code-volume counts are not treated as output-quality evidence.
- **Preservation:** unrelated authored records, statuses, and prose remain intact; affected projections outside close are expected and reviewed.
- **Completion:** implementation status distinguishes a finished writing brief from a finished blog conclusion. The epic does not claim the article was written merely because the guidance is cleaner.

For this content-only change, source diffs, a render check, link checks, and an independent editorial read are the meaningful validation. Existing Bob tests establish the mechanism. A new generic testing framework would add little.

## Sources and reproducibility

Primary vault inputs, inspected via Bob:

- `sase_blog_zettel/{swes_only_build_factories_now,monorepo_tools_are_trending,recursive_sase_improvement,tree_shaker_not_a_jelly_maker,out_of_tokens}.md`
- `sase_blog_zettel.md` schema via `bob records show`.
- Intro, not-ready, and future records selected by their `section` field.
- `sase_blog_contents.md` outline via `bob prose list -f json`.
- The close track's source-derived preview via `bob ref create sase_blog_zettel/tracks/section/close -d -f`.

A compact membership query is:

```sh
bob query -f json -q 'TABLE WITHOUT ID file.path AS Path, claim, status FROM "sase_blog_zettel" WHERE section = "close"'
```

The native query scanner excludes generated track files; an empty query result under `tracks/` is not evidence that the track is missing. Use the dedicated track path/preview and source membership.

Technical sources in the opened bob-cli checkout: `docs/records.md` (“Album tracks,” “Hidden notes”), `src/native/albums/track_render.rs`, and `bob albums sync --help` / `bob records update --help`. These were read locally, not fetched from repository URLs. Relevant memory was read through audited `sase memory read` calls.

External sources: [Harvard College Writing Center: Conclusions](https://writingcenter.fas.harvard.edu/conclusions) and [Nielsen Norman Group: Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/). They support the general writing and information-design principles; the five-record diagnosis, proposed bullets, budgets, and epic structure are my judgments.

## Recommended solution

**Launch one bounded, three-phase, all-xlarge editorial epic after the swarm's synthesis.** Keep the current five-record structure; replace each active anchor/fold note with one compact, specific instruction; move actual carry links into the factory anchor; hide the remaining historical note roots; reconcile the displayed claims; and regenerate through Bob.

Write the conclusion around the lesson earned by building the factory, the costs that constrain that lesson, and one useful request to the reader. Keep tree shaking as voice and permission to borrow. Keep recursion only when it points to a worthwhile outcome. The result should make it easier for Bryan to write his own ending, without requiring him to reconstruct earlier agents' deliberations.
