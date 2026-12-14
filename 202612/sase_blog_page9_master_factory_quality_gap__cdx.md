# Page 9 revisions: the master-factory frame and SASE's quality gap

Independent research by **cdx**, 2026-12-13. This is a recommendation for the lead researcher, with proposed record edits; no Bob records or article prose were changed. No other report from this swarm was consulted.

**Recommendation:** use **“Why SASE falls short of the master factory”** as the section heading, define Bryan's analogy earlier, and make the section demonstrate the gap between SASE's design priorities and its observed results. Correct the quality claim where it originates in “What is SASE?” and reinforce that correction in the `not_ready` anchors. Keep the existing complexity → slop structure.

The narrow implementation is four claim updates, five signed cue-card updates, a heading and album-label change, and regeneration of the album views. Three of those cards belong to `not_ready`. The other three `not_ready` records already supply the required examples and can retain their current cards. Optional claim cleanup for those three appears separately below.

## 1. What the annotations actually request

I read the requested [consolidated context report](sase_blog_why_not_ready/sase_blog_why_not_ready.md) through `sase artifact read`, retrieved the annotation snapshot through `bob ref show`, and independently inspected the PDF annotation objects in `~/bob/lib/chat/sase_blog_why_not_ready.pdf`.

| Page | Annotation | Action |
| --- | --- | --- |
| 7 | “#task Address actionable annotations in this section!” | Parent task covering the writing-guidance section. |
| 8 | Highlights about the missing feature policy and giving each downbeat a takeaway | Preserve these emphases. The live PDF also has one comment containing only `<`; it gives no usable editorial instruction. |
| 9 | “Use ‘Why SASE falls short of the master factory?’ heading instead?” plus an intention to reference *The Master Algorithm* in the intro or “What is SASE?” | Adopt the metaphor with an earlier definition; remove the question mark. |
| 9 | “Yeah, we need to figure something out to fix/address this contradiction.” On the contrast between the quality claim and SASE's own slop | Revise both the originating promise and the section that tests it. |

**Yes: page 9 contains the two substantive requests.** Page 7 supplies their task wrapper. Neither the page-8 highlights nor the report's unannotated suggestions justify turning this into a broader rewrite.

The Bob snapshot was stamped `2026-12-14T00:41:12Z`; the direct PDF inspection confirmed both page-9 comments. This avoids relying solely on a possibly stale Highlights snapshot.

## 2. The live material has already moved past the context report

The six records already have signed, consolidated cards from `2026-12-12 13:00 · apollo.research.95.plan--code`; their older notes are hidden. Do **not** rerun the original report's seventeen-note hide manifest or append another copy of its six cards.

Two later visible notes, dated `2026-12-13 19:46 · apollo.research.98.plan--code`, correct section numbering on Too Complex and Fighting Slop. The current article has:

- §1 “What is SASE?” and §4 still at `TODO`, with their record links intact.
- §5 “What's left for Software Engineers?” already containing the master-factory and bootstrapping discussion.
- §6 “Conclusion” containing the tree-shaker and reduced-development-pace ending.

That matters in three ways. The new heading can connect to an existing argument in §5. New cards should refer to section **names**, so another renumbering does not create more repair notes. And the intro currently says SASE did not start from a grand vision: introducing the book as a retrospective analogy should preserve that account of Bryan's motivation.

The older report also says the file-size policy started on the standalone repository's second day. The newer live card traces it to the earlier dotfiles prototype: October 20, 2025, followed by `pylimit` on November 8. I did not independently re-audit that linked repository history. The safe editorial wording for this pass is simply **“I capped file size early.”** Keep any exact chronology in a publish-time verification note.

## 3. Make the metaphor useful without weakening the warning

Use this heading in the spine:

```markdown
## 4. Why SASE falls short of the master factory
```

It is a declarative “Why …” heading, so it needs no question mark. “Why does SASE fall short of the master factory?” would also be grammatical, but the declarative version stays closest to Bryan's wording.

The book connection is sound as an analogy. Pedro Domingos describes a proposed general learning algorithm that would derive knowledge from data; the author-hosted prologue explicitly treats its existence as conditional. It does not establish a software-factory architecture or prove a universal factory will emerge. Attribute the book's idea to Domingos and the factory analogy to Bryan. [Author's prologue, pp. 4–5](https://homes.cs.washington.edu/~pedrod/Prologue.pdf), [publisher description](https://www.hachettebookgroup.com/titles/pedro-domingos/the-master-algorithm/9780465061921/).

A candidate two-sentence setup, to adapt into Bryan's voice:

> Pedro Domingos's *The Master Algorithm* imagines a learner that could derive knowledge from data across domains. I think of the software equivalent as a “master factory”: a system that can turn intent and domain knowledge into dependable software across projects, including improvements to the factory itself.

Put that beside the existing software-factory definition carried by `swes_build_the_software_factory` in the intro. If the intro becomes crowded, the opening of “What is SASE?” is the existing alternative home. Define the term once, before §4; §5 then develops the idea instead of defining it retroactively.

The phrasing is a proposed definition, not evidence that SASE or any competing system meets it. It does not mean “one factory with every feature” or “no people involved.” The current article's human intent, domain expertise, and cockpit design remain compatible with the metaphor.

Keep a direct readiness statement at the start of §4. Falling short of a universal ideal alone says little about whether ordinary readers should install a tool. The existing warnings about an alpha with approximately one user, unaudited security, and agents launched with permission prompts disabled answer that separate, practical question. Retain them with publish-time verification. Do not replace them with a vague “not the master factory yet,” and do not imply a release timetable.

**Fallback if the early definition is cut:** use “Why SASE still falls short.” A heading should not require readers to know a book or wait until §5 for its meaning.

## 4. Resolve the quality contradiction through accountability

The current `optimal_experience_not_optimal_performance` claim says:

> SASE explicitly chooses code quality, scalability, and token efficiency over speed of implementation and/or response.

Its proposed replacement in the old notes still describes those benefits as what the waiting buys. That wording can easily be heard as an achieved outcome. The current evidence supports a design preference and some checks, plus substantial failures. It does not establish a general quality, scalability, or token-efficiency advantage.

The fix needs three connected statements:

| Statement | Owner | What it establishes |
| --- | --- | --- |
| I accept extra planning, review, and checking time in pursuit of maintainable software. | “What is SASE?” quality fold | A chosen workflow and its cost. |
| SASE's own development still produced excessive scope and several kinds of slop. | Too Complex and AI Slop | The observed shortfall against that same preference. |
| Individual checks catch some failures; deciding what should exist remains a separate problem. | Fighting Slop, supported by Delete Stuff and Mentors | Why the preference and the failure can coexist, with useful lessons. |

A short bridge for the eventual prose:

> Earlier I said I was willing to wait longer for better software. SASE's own code is where that ambition runs into its limits: I capped file sizes and added checks, yet kept building features I did not need and accumulated problems those checks did not catch.

This is a stronger admission than the context report's suggested “what SASE is built to give other projects.” SASE is developed through SASE, and the current §5 explicitly uses that as part of its bootstrapping argument. Exempting the factory from its own quality standard would make the contradiction easier to attack.

The account should also avoid claiming that more time guarantees better results, or that all of today's safeguards existed throughout the project's history. A preference is credible; a comparative benefit requires measurements. Leave token-efficiency and scalability claims out of this particular sentence unless they get their own evidence elsewhere.

## 5. Exact proposed claim updates

These are recommended record claims, not a finished replacement for Bryan's article prose. All four were accepted by the live `bob records update ... -d` command without writing anything.

| Record stem | Proposed `claim:` |
| --- | --- |
| `optimal_experience_not_optimal_performance` | SASE is designed to let me spend more time on planning, review, and checks in pursuit of maintainable software, even when that makes development slower. |
| `sase_is_too_complex` | My biggest failure was letting SASE's feature set outgrow my ability to decide what to reject or remove; a limit on each file's size could not control the size of the whole system. |
| `ai_slop` | Despite the checks I built, SASE accumulated obsolete compatibility code, unused features, duplicated logic, and stale instructions that agents kept following. |
| `fighting_slop` | I use feature flags, linters, bead triage, and usage tracking to find particular kinds of slop, but they leave gaps and still depend on my judgment about what deserves to exist. |

The complexity wording deliberately avoids “no policy ever existed.” The project now has the corpus-before-mechanism decision, and the early file-size rule was itself a policy. The problem described is inadequate control of feature scope, not an absence of all rules.

The slop wording names specific failures instead of condemning all compatibility work or all unused code. It also replaces the undefined “prompt debt” label with its intended meaning. The prose can introduce the label after explaining it.

### Optional adjacent cleanup, not needed to settle page 9

These three live claims still lag their existing cards. If the applying pass also aligns them, use the following; all three passed the same CLI dry-run. Preserve the substantive examples and warnings on their cards, and retire any “Recommended change” child that becomes obsolete through a signed replacement card rather than silently rewriting an earlier agent's authorship.

| Record stem | Proposed `claim:` |
| --- | --- |
| `breadth_and_depth` | I took a breadth-first approach with SASE, exploring whichever areas of agentic development I had use for at the time, and a little attention goes a long way nowadays. |
| `delete_stuff` | I learned to wait for a real need before building recall machinery after building and deleting two such systems in SASE. |
| `mentors` | I built SASE's automated code reviewers, stopped using them, and do not recommend them; a fully built review subsystem still failed to earn a place in my workflow. |

Default for a narrowly scoped application: apply the four primary claims and leave these three for the already-planned claim-alignment pass. In particular, the new page-9 work does not require another debate over Mentors' placement or a change to the two-beat structure.

## 6. Replacement cue cards for the required pass

Each block below is one `bob records update -n` argument. Bob supplies the date and agent signature. Use structured subprocess arguments; do not interpolate these blocks into shell commands. These replacements absorb the old card's useful guidance and the current section-number corrections.

### `sase_is_too_complex`

```text
⚓ Anchor · not_ready beat 1 of 2, the opener and diagnosis · Carries: [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]], [[sase_blog_zettel/delete_stuff|Delete Stuff]]. — **Job:** explain why SASE falls short of the master-factory ambition defined earlier, while answering whether a reader should depend on it today.
  - **Open with:** the existing practical warning, once: alpha software with about one user, no security audit, and agents launched with permission prompts off. It may never become something you recommend depending on. Verify those facts before publishing; a grander heading must not soften this warning.
  - **Connect:** [[sase_blog_zettel/optimal_experience_not_optimal_performance|Optimal Experience, Not Optimal Performance]] states the quality preference. SASE itself is evidence of how far that preference remains from dependable results. Accept responsibility for what you chose to build; do not excuse the factory as separate from the projects it builds.
  - **Say:** you capped file size early, but feature scope still outgrew your ability to reject or remove things. Breadth and Depth explains how exploration amplified the surface; Delete Stuff supplies a concrete correction already made. This is not proof that all complexity is slop or that more checks would solve scope decisions.
  - **Evidence:** at most one dated usage figure. The current card offers about 239 of 3,755 catalog surfaces used during Oct 27–Dec 12, 2026, or the clearer 241 of 570 commands never run in that window. These have different denominators; neither proves every unobserved feature is useless. Re-read research:202612/sase_footprint_two_machines before selecting one.
  - **Skip:** a model-as-architect detour, repeated intro totals, the monorepo argument in What's left for Software Engineers?, and a cleanup roadmap. Keep the beat around 200–280 words including its folds.
  - **[VERIFY on publish]:** usage coverage and dates, the practical warning, and any exact file-cap chronology. The newer note traces the cap to the 2025 prototype; do not repeat the older report's day-two origin claim as independently verified history.
```

### `ai_slop`

```text
⚓ Anchor · not_ready beat 2 of 2, evidence of the quality gap · Carries: [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]]. — **Job:** test the quality ambition against SASE's own failures. Link back to [[sase_blog_zettel/optimal_experience_not_optimal_performance|Optimal Experience, Not Optimal Performance]]; the checks and the slop belong to the same story.
  - **Say:** define slop here as avoidable maintenance burden from accumulated code or instructions, then show the four specific kinds in the claim. Examples: obsolete agent-sync import paths retained after their users disappeared; duplicated is_relative_to helpers; stale instructions that turned one completed dictation task into a repeated writing rule; and Mentors, a completed subsystem you stopped using.
  - **Interpret carefully:** these examples demonstrate failures to meet your standard. They do not prove SASE produces worse code than another workflow, that all compatibility code is waste, or that every historical defect survived today's checks.
  - **Weave in:** Fighting Slop shows what particular controls catch and what they miss. End with Mentors and the existing explicit warning. Preserve the attribution of the review-noise diagnosis to Addy Osmani and distinguish your experience from a universal claim about automated review.
  - **Skip:** another complexity argument, a tour of tool internals, and claims that the toolkit has solved the problem. Keep the beat around 200–280 words including both folds.
  - **[VERIFY on publish]:** importer deletion b5b3a984f2; the 13-helper count if used; ref/chat/why_agents_say_dictate; current mentor configuration and the August 2026 profile deletion. Exact counts are optional; the examples matter more.
```

### `fighting_slop`

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · not_ready beat 2 of 2, woven before Mentors — **Job:** explain what the quality preference buys in concrete checks, with clear limits.
  - **Say:** feature flags pair old code paths with deletion work; symvision catches specified unused-code problems; bead triage records stale instructions; usage tracking supplies evidence to investigate features. Tie a named catch to each tool you actually mention, rather than listing the whole toolkit.
  - **Separate evidence from promises:** the existing card reports 72 of 79 flags closed, 63 stale-instruction reports with about half closed, and a September symvision pass flagging 26 symbols. Recheck any numbers you use. The December 12 Footprint note reported tracking with a first deletion list due December 26; do not turn that scheduled date into an accomplished result.
  - **Admit the remaining work:** these checks did not control feature scope and the existing notes identify no dedicated duplicate-logic detector. Human decisions about keeping or deleting features still matter. Paying the cost of a check does not establish the quality of the whole system.
  - **Skip:** toobig_split here (Too Complex owns it), how beads work (SASE's Abstractions and How I use SASE own that), and any promise to add more machinery. End the fold in time for Mentors to supply the section's warning.
  - **[VERIFY on publish]:** flag and memory-task counts, the symvision catch at 47e281b7a0, and whether usage tracking has actually led to a deletion.
```

### Supporting card: `optimal_experience_not_optimal_performance`

```text
📎 Fold → [[sase_blog_zettel/mayor_vs_cockpit|Mayor vs Cockpit]] · What is SASE?, one design trade — **Job:** state a preference and the cost you accept. **Say:** you are willing to spend longer on planning, review, and checking in pursuit of maintainable software. The revised claim describes that choice; it does not establish measured gains in code quality, scalability, or token efficiency. **Foreshadow:** [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] and [[sase_blog_zettel/ai_slop|AI Slop]] show where SASE's own development fell short. Keep the standard applicable to SASE itself. **Skip:** defending the contradiction by promising quality only for other projects, or suggesting that waiting necessarily improves the result. The existing December 8 PROPOSED CLAIM is superseded by this qualification.
```

### Supporting card: `swes_build_the_software_factory`

```text
📎 Fold → intro frame of [[sase_blog_contents]] · Define the software factory once; alternative home is the opening of What is SASE? — **Job:** establish the vocabulary needed by Why SASE falls short of the master factory and What's left for Software Engineers? **Say:** a software factory takes intent and domain knowledge as inputs. Then introduce your master-factory analogy, crediting Pedro Domingos's The Master Algorithm for the idea of a universal learner, and marking the factory extension as yours. Candidate definition: a system that can turn intent and domain knowledge into dependable software across projects, including improvements to the factory itself. **Keep:** the opening's account of why you actually began SASE; present this as a way you now understand the project, not an invented original inspiration. **Skip:** a book summary, a prediction presented as established fact, or defining master factory as having every feature. Link the book's author-hosted prologue: https://homes.cs.washington.edu/~pedrod/Prologue.pdf. Define the term before the new section heading, and let the later bootstrapping passage develop it.
```

## 7. Application sequence and exact scope

One applying agent can perform this as a small editorial pass. This research report is not a staged SASE plan and does not launch an applying agent.

1. **Re-read the current source records and spine.** Match existing notes by date, signature, and lead text. Capture the record fingerprints returned by `bob records show ... -f json`; abort or rebase the edit if source content changes. Do not use ordinal positions to identify old notes.
2. **Apply the four primary claims and five cards.** Preview each using `bob records update sase_blog_zettel <stem> -s 'claim=…' -n '<card>' -d`, then run the corresponding structured-argument call without `-d`. The intro card has no claim change. Signed note additions must go through the CLI, as required by `obsidian.md`.
3. **Retire only the notes these cards replace.** After checking that the new signed cards exist and carry their predecessors' needed information, append ` #hide` to the matched old root lead lines. Preserve their children and historical text. The existing CLI supports appending notes but does not expose a hide-note operation; the context report documents this same narrow raw-tagging pattern.
4. **Update the two canonical heading surfaces.** Change the §4 heading in `~/bob/sase_blog_contents.md`. In `~/bob/sase_blog_zettel.md`, change `section.values.not_ready.label` to `🛑 Why SASE falls short of the master factory`. A suitable description is `Honest limits: complexity, slop, and the gap between the factory's ambitions and its results.` Preserve the enum key `not_ready` and the six records' section/status values.
5. **Regenerate and inspect.** Run `bob albums sync -d`, inspect the proposed changes, then `bob albums sync`, `bob records check`, and `bob albums check`. The generated index and `sase_blog_zettel/tracks/section/not_ready.md` must come from sync, not manual edits.
6. **Review the argument, not merely the syntax.** Confirm that the quality preference is qualified in its source record, §4 still answers the practical readiness question, and the intro card owns the metaphor definition. When drafting the actual prose, put the definition before the new heading. Both sections are still TODO, so the record pass alone does not finish the article or justify marking records `placed`.

Hide targets for the **required** pass:

| Record | Existing root(s) absorbed by the replacement |
| --- | --- |
| `sase_is_too_complex` | Dec 12 13:00 signed anchor card; Dec 13 19:46 note correcting “monorepos (§6 owns them)” to §5 |
| `ai_slop` | Dec 12 13:00 signed anchor card |
| `fighting_slop` | Dec 12 13:00 signed fold card; Dec 13 19:46 note correcting “§3 and §5 own that” |
| `optimal_experience_not_optimal_performance` | Dec 8 19:17 fold verdict; Dec 8 19:17 PROPOSED CLAIM |
| `swes_build_the_software_factory` | Dec 8 19:17 intro-frame fold verdict |

This is **eight old roots** across five records. Within `not_ready`, five old roots become hidden and three replacement cards appear; the other three records retain their existing card. With the inspected starting state, that restores exactly one visible card per `not_ready` record. If new human annotations or other notes have arrived, preserve them until explicitly absorbed; do not force the count by hiding everything else.

The unchanged folds retain their current jobs: Breadth explains the cause, Delete Stuff supplies a real correction, and Mentors closes with the warning. The heading's metaphor should not migrate into every fold or create a third beat.

## 8. Evidence boundaries and acceptance criteria

The recommended interpretation follows the user annotations and live writing material. It does not depend on rerunning every historical census, checking every source-code example, or asserting that SASE is objectively better or worse than another workflow.

**Verified in this investigation:** annotation pages and comments; the six live `not_ready` claims/cards; the source quality claim; intro and §5 placement; the album label's canonical location; current CLI support for field changes, signed appends, dry-runs, and generated-view sync; successful dry-runs of all seven candidate claims; the book analogy's basic attribution.

**Inherited, still publish-time checks:** feature/command counts, flag/task counts, helper counts, audit status, permission configuration, security claims, and historical deletion quantities. In particular, do not restore the older report's day-two chronology over the corrected live card. None of those uncertain numbers is needed to resolve page 9.

The governing SASE decision evidence reinforces the examples rather than dictating the prose:

- `decisions:corpus-before-mechanism`: real prior deletion of speculative retrieval machinery supports Delete Stuff. It does not establish that every unused feature deserves deletion.
- `decisions:agents-sync-publish-only`: the importer was removed after its users disappeared; the surviving publication path matters when describing this as obsolete compatibility machinery.

The editorial pass is accepted when:

- The new heading has an earlier definition scheduled in the owning record, with the book credited accurately and the factory analogy identified as Bryan's.
- The quality claim reads as a design preference, and the `not_ready` records hold SASE itself to that preference.
- The practical warning survives the more ambitious heading.
- Existing examples distinguish caught failures, remaining gaps, and proposed remedies.
- The six-record/two-beat structure and the Mentors warning survive.
- Superseded advice no longer competes visibly with the new cards, and Bob's checks pass.

For the eventual article, add one final reading test: read the quality sentence in §1 immediately followed by §4's opening and examples. They should form an honest admission of incomplete execution, without relying on an “other projects” exception or a claim that extra checking guarantees success.

## Sources and provenance

1. Requested context, audited read: `research:202612/sase_blog_why_not_ready/sase_blog_why_not_ready.md`.
2. Annotation source: `bob ref show ref/chat/sase_blog_why_not_ready.md -f markdown`, followed by direct read-only inspection of the known PDF's `/Annots` entries. PDF has twelve pages; substantive comments are on p.9.
3. Live vault files read on 2026-12-13: `sase_blog_contents.md`; `sase_blog_zettel.md`; all six `sase_blog_zettel/{sase_is_too_complex,breadth_and_depth,delete_stuff,ai_slop,fighting_slop,mentors}.md`; and `optimal_experience_not_optimal_performance.md`, `swes_build_the_software_factory.md`, `mayor_vs_cockpit.md`, `recursive_sase_improvement.md` in that record directory. A scoped `bob query` located the factory-related records.
4. Audited SASE memory reads: `obsidian.md`, `sase_artifacts.md`, `roster:decisions`, `decisions:corpus-before-mechanism`, `decisions:agents-sync-publish-only`.
5. Live CLI help: `bob records show`, `bob records update`, `bob albums sync`; seven field-only update dry-runs, all exit 0. No real record updates, sync writes, or article edits were performed.
6. Pedro Domingos, [author-hosted prologue to *The Master Algorithm*](https://homes.cs.washington.edu/~pedrod/Prologue.pdf), especially pp.4–5; [Basic Books / Hachette description](https://www.hachettebookgroup.com/titles/pedro-domingos/the-master-algorithm/9780465061921/). The library lookup for the book returned `not_found` in `ref/`, which says nothing about whether Bryan has read it. This is a citation for his requested analogy, not a reading recommendation.
