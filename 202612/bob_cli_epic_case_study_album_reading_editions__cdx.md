# A bob-cli case study for “How I use SASE”: build the PDF used to review the post

Researcher: cdx · 2026-12-08

## Recommendation

Use **`bob-cli-ts`, Album reading editions**, as the main example. Tell the story of turning the scattered notes for this post into a complete, readable PDF, then discovering and repairing the defects that survived the implementation phases. Give tracks/subtracks a brief cameo, or reserve them for the alternative below.

The best alternative is **`bob-cli-uj`, Album subtracks**, with **`bob-cli-tz`, Album tracks**, supplying a short explanation of the existing feature. If you retain the proposed tracks/subtracks choice, narrow the story to one outcome: “I wanted the sections of this post to become actual chapters.” Do not narrate both epics phase by phase.

My selection favors a readily understood need, a visible result, a recoverable SASE execution trail, and an honest complication. The PDF epic combines these unusually well. Its most persuasive detail is that **the acceptance phase completed with a failed result, and the landing agent kept the product work open until the defects were repaired**. This gives the section an argument about how you work, beyond a tour of features. [S3–S6]

## What the new record needs to contribute

The live album currently defines a record’s `claim` as one sentence making an assertion a reader could dispute. Its section description for `how_i_use_sase` is “My own workflow, from research swarms to the kinds of tokens I spend.” The three existing records there are `research_swarms`, `types_of_tokens`, and `areas_of_responsibility`; all were `seed` when queried. A concrete feature story fills a different role from those general descriptions. There were 73 records in the whole album at inspection time. [S1]

The relevant vocabulary is small. An **album** owns a collection’s schema; a **record** is one durable item in that collection. A **track** is a generated page collecting records for a choice; **subtracks** make those choices hierarchical. For this post, translate that vocabulary to “collection of notes,” “one note,” and “chapter” until the precise terms become necessary. The new record belongs in the album’s record folder with `section: how_i_use_sase`; editing the generated track page would be the wrong writing surface. This research does not modify the vault. [S2]

The two prior editorial reports I read agree that the section needs an actual workflow with evidence and warts. *From album to v1* asks for one end-to-end bob-cli feature and warns against turning more planning into a prerequisite for writing. *Claims review* places the worked example early and asks for an outward-facing result rather than recursive SASE development alone. Their older counts and status observations are historical, not the current album state. This request explicitly authorizes selecting a new record despite those reports’ general recommendation to freeze capture. [S9]

The current `sase_blog.md#^tracks-subtracks` task names tracks/subtracks, but the older `^one-bob-e2e-feature` selection task also remains present. The tracks task depended on `^re-parent-bob-ref`, which is marked completed. That connection makes reference reparenting worth considering as another candidate; it does not oblige you to keep tracks as the example. [S1]

## Comparison of the strongest candidates inspected

This is a targeted comparison of primary plans, bead records, and source history, not an exhaustive census of every bob-cli epic. All epics below were closed when read. Closure alone did not determine the ranking.

| Rank | Epic(s) | Reader-visible outcome | Why use it; what holds it back |
| --- | --- | --- | --- |
| **1** | **`bob-cli-ts` — Album reading editions** | A clipped index-only PDF becomes a reading edition containing the collection’s actual notes, contents, and navigation. | Six phases; this post itself supplies the example; specific failed acceptance and repair evidence. Manual Highlights interaction remained a checklist at closeout, so keep the outcome claim to the verified PDF work. |
| **2** | **`bob-cli-uj` — Subtracks**, with `bob-cli-tz` as background | The post’s flat section list becomes a nested chapter outline used by navigation and PDFs. | Strong research provenance, decisions, live pilot, and real Obsidian acceptance. The pair has 10 + 12 top-level phases and many Bob concepts; narrating the whole pair would swamp the section. |
| **3** | **`bob-cli-vg` — Reference reparenting** | Moving a reading task also moves its reference’s ownership and managed embed consistently. | Very good small-pain-to-system-rule story, with CLI, Obsidian, and Mac interfaces. Seven top-level phases plus child epics. Requires explaining reference/task ownership; the lander explicitly left the particular live-vault incident repair to Bryan. |
| **4** | **`bob-cli-t1` — Capture latency** | Typing and previews stop repeatedly rebuilding the vault and discarding useful state. | Strongest quantitative engineering alternative, with benchmarks and regression guards. Fourteen top-level phases, repair epics, and different CLI/app/hardware measurements make it hard to summarize honestly. In-app signpost evidence was still owed in the decision record. |
| **5** | **`bob-cli-k3` — Original album notes** | Record schemas and collections move into the vault under the areas they serve. | Substantial migration with research and eleven top-level phases. Explaining old configuration, legacy note cleanup, schema migration, UI, and cutover introduces much more background than the PDF story needs. |

Counts are the top-level phase children shown by the audited bead reads, not numbers of agent turns or all descendant work items. `ts` is six phases, one of which performs acceptance; calling it “six implementation agents” would be inaccurate. [S3, S7, S8]

## The recommended episode, reconstructed

### 1. Start with a problem the reader can see

The original plan describes `bob#^fix-ref-album-notes`: every record should render in the PDF, and the SASE Blog Zettel edition should be regenerated. Before the epic, an album classified as an ordinary note. The PDF printed its stored index in an unbreakable box, clipping titles and omitting record content. That is a stronger opening than explaining an album’s schema or all of SASE’s agent relationships. [S4]

A useful first line of the eventual prose is: “I wanted to read the notes for this post as one document.” Then show the broken output or describe the missing content in one sentence.

### 2. Research constrained the design before implementation

The plan explicitly implements `research:202612/album_reading_editions/album_reading_editions__final.md` and records Bryan’s acceptance of its requirements. It reports two working research spikes demonstrating that the existing Pandoc/XeLaTeX profile could render the live albums. It chose one dated reading object, the album’s existing order, and one printed occurrence and bookmark per record. It reused the existing command rather than introducing another command family. [S4]

**Evidence boundary:** I verified this provenance in the approved plan. I did not independently reread that original bob-cli research report: its canonical reference did not resolve in this run’s cross-project artifact context. The two earlier SASE-blog editorial reports were successfully read. Do not quote the original spikes’ timing as a measurement independently reproduced by this report.

The recorded plan decisions also keep the human role visible: Bryan selected category ordering for the restaurant album and declined creating a new architecture decision record for this feature. “The system automated everything” would lose this useful distinction between choosing the result and carrying out the work. [S3]

### 3. Show the division of work in one compact sequence

The six phases were:

1. Repair the snapshot renderer’s page-breaking and escaping behavior.
2. Build the album edition model: membership, grouping, fields, and content.
3. Build the print layout.
4. Connect the model to the rendered document.
5. Integrate creation/overwrite and a coverage check.
6. Render the real albums and regenerate the blog edition if acceptance passed.

The dependency records show real structure: renderer repair precedes print layout; the album model and print layout precede projection; projection precedes integration; integration precedes acceptance. The first two phases were independent branches. This is sufficient to demonstrate planned parallelism without claiming that every phase ran simultaneously. [S5]

Git records independently corroborate implementation by multiple providers: Codex on renderer repair and projection, Muse on the model, typography, and integration, Claude on the initial landing fixes, and Muse on the final repair commit. These are actual commit attributions; they do not establish a provider ranking or prove that diversity caused the result. [S6]

### 4. Make the failed acceptance the central turn in the story

At `4a36fbfe`, the acceptance worker reported failure. Six album PDFs passed coverage for 214 records, and all 53 pages were visually inspected. Yet the source arrows linked back inside the PDF, restaurant fields printed raw wikilinks, headings became stranded at page bottoms, and the blog album itself could not be scratch-rendered because an existing capture collided with the gate’s identity handling. It also separated unrelated corpus failures and interference from concurrent vault writers. [S5]

The phase deliberately stopped before changing the restaurant grouping or regenerating the blog edition. It closed its **inspection work**, recorded a FAILED outcome and nine proposed follow-ups, and left successful acceptance for the lander. This distinction matters: the evidence does not show an agent falsely asserting a successful acceptance result. It shows why a completed work item is insufficient evidence that the complete product is ready.

The lander’s note is unusually explicit: all six phases were closed, but acceptance had failed, so the epic was incomplete. It separated defects caused by the epic from unrelated failures, repaired stale expectations, and created a bounded landing plan for the remaining work. [S3]

This is the SASE lesson worth the paragraph: a durable handoff preserved the failed experiment, its evidence, and ownership of the unfinished outcome.

### 5. End with what was actually delivered

The final landing record reports:

- The album-only gate passed for seven live albums, with no render failures or the listed glyph, overfull-box, Type 3 font, or raw-residue findings.
- The blog’s `sase_blog_zettel_261203` edition was regenerated and spot-checked as a 16-page PDF.
- Source arrows, field links, generated clutter, headings, and row spacing were repaired. Restaurant output went from 21 pages to 15, and TV from four to two; those are layout observations, not productivity measures.
- A manual Mac/Highlights checklist remained with Bryan: selecting and annotating text, following links, and letting annotations sync back. [S3]

Source history confirms a substantial repair commit, `5c3d17eb`, touching rendering, integration, the corpus gate, tests, and fixtures. Current source at `dd6c0f4a1321eda89deee8507b3e90ba70ab5483` still contains `check_album_coverage`, called after rendering and before installation. It checks expected record destinations in the PDF. That is a useful deterministic guard, but the original acceptance failure demonstrates why destination coverage alone cannot establish good links, pagination, or usability. [S6]

Do not say the whole test suite was green: the historical closeout names known failures outside the album acceptance scope. Do not say the full Highlights round trip was verified: that checklist was still pending in the record examined. Neither limitation invalidates the narrower, checkable outcome.

### 6. Use one time figure only if it helps

The epic was created at **2026-12-03 15:56:53 UTC** and closed at **2026-12-04 01:30:33 UTC**: **9 hours, 33 minutes, 40 seconds** between those ledger events. The final code commit followed at 01:32:12 UTC. These are different events; keep them distinct. [S3, S6]

That interval excludes the preceding research and is not active engineering time, human effort, billed compute, or evidence of speedup. I did not reconstruct cost, token use, or peak concurrency. The story is already useful without those numbers; their absence should not delay this record.

## Why not simply use tracks and subtracks?

Your initial choice is defensible. Subtracks has perhaps the best literal demonstration of specification becoming structure: the post said “sub-sections,” while its data model could only represent flat siblings. `bob-cli-uj` changed that, preserved flat record values, and gave the outline to chapter pages, walks, indexes, PDFs, and pickers. Its accepted decision records the costs as well: moved paths can break handwritten links, parent pages duplicate descendant content, and hosts need compatible schema support. [S2, S7]

It also has a strong complication. Real Obsidian acceptance initially failed because the plugin’s header parser rejected the new parent-chapter wording. The lander fixed that mismatch; the final note reports 72/72 acceptance checks in light and dark themes. This is much more compelling than a screenshot of a bead tree. [S7]

What makes it second choice is **explanation cost**, not weak engineering. A newcomer must understand the collection, records, fields, choices, generated tracks, nested choices, and several navigation surfaces. The PDF story needs only “my notes were scattered, and the exported document omitted them.” It reaches the same lesson about research, delegated work, and final acceptance faster.

If you prefer subtracks, use `uj` as the episode and `tz` as one sentence of setup. Show a tiny before/after outline, the actual failed integration check, and the resulting chapter. Leave later description, numbering, and schema-card epics outside its boundary. The current output includes those later changes; do not attribute the entire December 8 appearance to `uj`.

Reference reparenting is the fallback if you want a less self-referential product story. Its lander records a green `just check`, real Obsidian acceptance, exact deployed plugin evidence, and the shared ownership rule. It is especially close to the blog’s recent work, but the specific incident repair was explicitly Bryan’s action; the epic closeout cannot prove when he performed it. [S8]

## Suggested record and prose treatment

Suggested title: **“From scattered notes to a reading edition”**.
Suggested stem: `from_scattered_notes_to_a_reading_edition`.
Suggested fields: `section: how_i_use_sase`, `status: seed` pending Bryan’s triage. This is a recommendation, not a record creation.

Aim for one 200–300 word anchor: need → research/design choice → phased work → failed acceptance → repaired PDF. Link the detailed execution trail rather than reproducing its jargon. The `research_swarms` record can supply the general workflow description; this record supplies its concrete outcome.

The most useful evidence package is small:

- A historical broken PDF page and a corrected page, if the preserved acceptance bundle contains both; label any recreated image as a reconstruction. This report has not inspected the bundle’s images.
- The acceptance phase’s FAILED note beside the epic’s final acceptance note.
- A short link to the plan and the final implementation commit.

An optional outline screenshot belongs to the subtracks alternative. There is no need to build a new feature, stage an artificial run, or collect another broad research round to draft this beat.

## Sources and verification scope

All inspection was independent. No report, transcript, summary, or findings from the other members of this research swarm were consulted. No vault notes or implementation files were modified. Historical test results below are recorded execution evidence, not tests rerun during this research.

**S1 — Live vault, December 8.** Requested `sase_blog.md` anchors `^tracks-subtracks`, `^one-bob-e2e-feature`, and `^re-parent-bob-ref`; `sase_blog_zettel.md` schema; `bob records show sase_blog_zettel`; read-only `bob query` of `how_i_use_sase` records. Paths: `~/bob/sase_blog.md`, `~/bob/sase_blog_zettel.md`.

**S2 — Audited bob-cli memory.** `glossary:album-note`, `glossary:record-note`, `glossary:album-track`, `glossary:album-subtrack`; `roster:decisions`; `decisions:album-tracks-are-stored-projections`; `decisions:album-subtracks-nest-by-choice-parent`; `decisions:capture-keystrokes-have-latency-budgets`. Read using `sase memory read` in the opened bob-cli checkout. SASE’s own decisions roster and Obsidian/artifact/bead reference memories were also reviewed.

**S3 — Album editions epic.** Audited `sase bead read bob-cli-ts`, especially notes 5–6, reviewer decisions, phase list, and timestamps. [Epic record](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-ts/README.md).

**S4 — Album editions design.** Audited `sase artifact read plan:202612/album_reading_editions.md`. [Plan](https://github.com/bobs-org/bob-cli--plans/blob/main/202612/album_reading_editions.md). The original research provenance is recorded by this plan; its report body was not successfully resolved in this run.

**S5 — Phase and failed acceptance evidence.** Audited reads of `bob-cli-ts.1` through `.6`; the `.6` notes name `file:explicit:b05d15cc3220927de2274567` (acceptance report) and `file:explicit:19978c059c2eab41098448cf` (raw bundle). Those attachment contents were not independently opened. [Acceptance phase](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-ts/bob-cli-ts.6.md).

**S6 — Independent source/history corroboration.** Local bob-cli checkout opened with `sase repo open bob-cli`. Commits `d467a4c4`, `f8f88e6e`, `8ac1c663`, `3eb3e17e`, `4a36fbfe`, `b21a8995`, and [final repair `5c3d17eb`](https://github.com/bobs-org/bob-cli/commit/5c3d17eb). Current `src/native/highlights_ref/create.rs`, especially `check_album_coverage` and its call sites, at inspected HEAD `dd6c0f4a1321eda89deee8507b3e90ba70ab5483`.

**S7 — Tracks/subtracks.** Audited `sase bead read bob-cli-tz bob-cli-uj`; audited `plan:202612/album_tracks.md` and `plan:202612/album_subtracks.md`; local Git history for subtrack changes. [Tracks epic](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-tz/README.md), [subtracks epic](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-uj/README.md). The latter’s notes 3–4 record the failed and repaired real-app acceptance.

**S8 — Alternatives.** Audited reads of `bob-cli-vg` (including final notes), `bob-cli-t1`, `bob-cli-k3`; audited `plan:202611/album_and_record_notes.md`; capture-latency decision in S2; local reparent commits `3fb73444` and `54e5f56f`. [Reparent epic](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-vg/README.md), [latency epic](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-t1/README.md), [original albums epic](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-k3/README.md).

**S9 — Prior editorial research, successfully read through `sase artifact read`.** `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1__final.md`, especially its worked-example and section-drafting recommendations; `research:202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review__final.md`, especially the centerpiece and evidence recommendations. These are earlier, unrelated swarms, used for editorial context rather than candidate ranking.

## Recommended claim

```text
I use SASE to turn everyday friction into working tools through research, phased implementation, and a separate acceptance pass—the PDF edition of this post’s notes needed all three before it was ready to read.
```
