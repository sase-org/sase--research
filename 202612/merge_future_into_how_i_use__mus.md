# Merge "Future Work" into "How I Use SASE": research and recommendation

- Date: 2026-12-14. Researcher: mus (independent swarm report).
- Task under review: `^merge-future-into-how-i-use` in `~/bob/sase_blog_v1_draft.md`:
  "Merge 'Future Work' section into 'How I Use SASE' section!
  Use a callout/admonition or something like that for these when I eventually write that section?
  This work should be performed in parallel (make sure we add notes to that bead if necessary) with the bob-cli-xs epic bead."

## 1. What the merge would actually move

Current post skeleton (`~/bob/sase_blog_contents.md`):

- Section 2, "How I use SASE": TODO body, one lead anchor
  (`sase_blog_zettel/research_swarms`, carrying `areas_of_responsibility`,
  `multi_provider_swarms`, `what_came_before`) plus one worked-example anchor
  (`sase_blog_zettel/example_bob_project_cancellation_fix`, the bob-cli-ux epic).
- Section 5, "Future work": TODO body, one anchor
  (`sase_blog_zettel/bob_task_events`) carrying three folds
  (`bead_lifecycle`, `files_not_tracked_by_a_vcs`, `goals`).

So the merge moves four beats (1 anchor + 3 folds) from section 5 into
section 2, and section 5 disappears, leaving six sections and renumbering
sections 6 and 7. The task text confirms the intended presentation: the moved
beats appear as callouts or admonitions inside the section-2 prose, and the
section-2 body itself is still unwritten ("when I eventually write that
section?"), so this is a structural decision now plus prose later.

## 2. Governing history: this reverses a decision landed four days ago

- The 2026-12-07 anchor/fold triage recommended folding `bob_task_events` (and
  `goals`) into Research Swarms. Every subsequent research pass rejected that
  host, and Bryan's 2026-12-08 annotations overrode it explicitly: bob_task_events
  is "a very important future direction that I think we should discuss" and
  folding into Research Swarms is "not appropriate".
- Plan `202612/sase_blog_anchor_fold_cut.md` settled
  `future_work_shape = promote_in_future`: bob_task_events anchors a lean
  section 5 (1 anchor + 3 folds) that "sets up Out of Tokens". The rationale
  recorded there: a generic "Future Work" container has no disputable claim,
  and the Conclusion keeps its 3-beat arc.
- Epic `sase-1wv` phase 7 ("Shape the Future Work beat") implemented exactly
  that and closed 2026-12-09.

The merge task (created 2026-12-13) therefore re-opens a question that was
decided with Bryan's direct involvement less than a week earlier. That does not
make it wrong, but it raises the bar: the report for the merge should show its
work against `future_work_shape = promote_in_future` rather than silently
dropping it.

## 3. Critique: is it a good idea?

### The case for merging

1. Section 5 is structurally the weakest. It is one anchor whose claim is
   "I want Bob tasks to become beads", plus three honestly-labelled wishes.
   A standalone section of pure aspiration sits awkwardly between "Why SASE is
   still NOT ready?" and "What's left for Software Engineers?", and it invites
   the vaporware reading Bryan already rejected once (no roadmap beat, Dec 6).
2. All four future beats are usage stories, not architecture. "Tag a Bob task
   `#sase` and an agent works it" is a claim about how Bryan wants to work,
   told next to "here is how I work today". A callout inside section 2 keeps
   the wish attached to the workflow it extends.
3. The 2026-12-08 fact-checks on these records already did the hard honesty
   work (mirroring ships / Bob-as-tracker missing; triage ships / auto-launch
   policy missing; explicit capture ships / automatic read-time capture
   missing; goal ledger ships / unused and unwired). That shipped-vs-wish
   discipline survives a move; it is a property of the prose, not the section.

### The case against merging

1. It weakens section 2's evidentiary contract. Section 2 says "this is my
   workflow, with receipts" (the bob-cli-ux anchor even carries measured
   hours and defect counts). Aspirational beats labelled as callouts are still
   aspirations; three or four of them in one section dilute the "I do this
   today" force that makes the section persuasive.
2. It spends a fresh decision for a cosmetic gain. `promote_in_future` was
   chosen partly to protect the Conclusion's arc and to give bob_task_events
   room as "the one future direction worth a full beat". Inside section 2 the
   same material becomes, at best, the third beat of a long section (swarms,
   worked example, future wishes) and risks reading as an appendix.
3. The question mark in the task ("or something like that ... ?") signals
   Bryan is unsure. Merging first and writing later locks the structure before
   the prose test: whether four callouts feel natural can only be judged with
   section-2 draft prose in hand.

### Verdict on the idea

Weakly in favor, with a condition: merge only if the moved beats keep full
anchor-class weight inside section 2 (their own beat, not sentences buried in
Research Swarms or the worked example), and only if each callout preserves the
shipped-vs-wish split from the 2026-12-08 fact-checks. If either condition
fails in draft, keep section 5. Do not re-litigate the December 7 proposal to
fold these beats into Research Swarms: that host was rejected by every pass
and by Bryan, and nothing in the merge task reopens it.

## 4. Alternatives considered

- **A. Keep section 5 as-is (status quo).** Cheapest, honors the landed
  decision, but leaves the thinnest section in the post standing alone.
- **B. Merge with anchor-class beats + callouts (recommended, Section 6).**
  Kills the weak section, keeps the material prominent.
- **C. Merge by folding into existing section-2 anchors.** Rejected: repeats
  the already-rejected Research-Swarms host and would tangle the worked
  example's measured narrative with unwritten wishes.
- **D. Move the future beats into the Conclusion ("Out of Tokens" arc).**
  This was Bryan's original phrasing ("a 'Future Work' anchor record in the
  conclusion section"). The plan rejected it to protect the Conclusion's
  3-beat arc. If section 2 drafting shows the callouts dragging, D is the
  better fallback than C, because the Conclusion already talks about what
  comes next (job search, handing the factory to others).

## 5. The parallel-execution problem (bob-cli-xs) is the real risk

`bob-cli-xs` ("Prose Albums", in progress since 2026-12-13 18:15) migrates
`sase_blog_zettel` on the live vault: records gain `prose:` role/host/cue/order
fields, story order is computed into a beat plan, the 71 hand-kept arrow lines
in the post are retired, and sections 6/7 beats start as Placed. Consequences
for the merge:

1. **Do not hand-edit `sase_blog_contents.md` sections 2/5 while the
   migration runs.** The prose-binding phase reports heading alignment; deleting
   the section-5 heading while four beats still claim `section: future`
   breaks that alignment, and any hand-moved arrow lines are deleted work once
   `retire_arrow_lines` lands.
2. **Implement the merge as record-level operations, not markdown edits.**
   Re-host the four beats to section 2 and mark their cue as aspiration
   callouts through the album tooling (`bob records reorder` / Beats sheet,
   phases xs.10/xs.11) once those land, or hold the merge until xs.12 (live
   vault migration) completes. This dogfoods the epic instead of racing it.
3. **Add a note to `bob-cli-xs` now** (the task already anticipates this)
   asking for two things: (a) a first-class cue value for "aspiration
   callout" so merged future beats render distinctly from normal folds; and
   (b) confirmation that re-hosting beats across sections mid-migration is
   safe, or a stated order (migration first, merge second). The merge worker
   should not guess at (b).

## 6. Recommended solution

1. **Record the decision delta first.** Write a short decision note citing
   `decisions:<future-work>` (read the roster; the governing record is the
   `future_work_shape = promote_in_future` outcome): the merge supersedes it
   for layout only, keeps bob_task_events at anchor weight, and names the
   revert condition (callouts drag in draft -> restore section 5 or take
   fallback D).
2. **File the `bob-cli-xs` note before touching the post.** Request the
   aspiration-callout cue and the safe-ordering answer (Section 5, item 3).
   Do the merge after xs.12 lands, or through the Beats sheet, not as raw
   markdown edits against a migrating vault.
3. **Restructure by re-hosting, not rewriting.** Move the four beats'
   `section` to `how_i_use_sase`, keep bob_task_events as the section-2
   closing beat (after swarms, after the worked example: present, example,
   horizon), keep its three carries nested under it, delete the section-5
   heading, renumber 6/7. No prose changes to the records themselves; the
   TODO bodies stay TODO.
4. **Set the callout contract for whoever writes section 2.** Each future
   callout keeps the 2026-12-08 shipped-vs-wish split in one or two
   sentences (what ships today; what is missing), and each ends facing the
   same direction: "this is the next rung of the ladder in section 2's
   opening claim". That framing is what earns the merge: the future beats
   read as rung 5 of the personal ladder, not as a roadmap.
5. **Admonition syntax: defer to publish day.** This repo's docs enable the
   mkdocs-material `admonition` extension (`mkdocs.yml`), while Obsidian
   previews `> [!...]` callouts; the blog's publish path decides which
   survives. Author the draft with plain `> [!NOTE]`-style callouts (readable
   in both) and convert mechanically on publish day. Do not spend merge effort
   on syntax.
6. **Verify on publish day (carry over the existing VERIFY items).**
   Commit/line counts, the agent-provenance percentage footnote, the
   five-model swarm and builder/lander split counts, and the `@file:` privacy
   hedge (pooled copies publish to the public agents sidecar) all need
   re-measurement. The merge changes none of these facts but moves where two
   of them are claimed; re-check placement when the prose lands.

## 7. Adjustments to the requirements (called out)

- **"Merge into How I Use SASE" -> "re-host as the closing beat of section 2,
  at anchor weight."** Silent sentence-level folding (alternative C) is
  explicitly out of scope.
- **"Use a callout/admonition" -> callouts are the presentation of the beats,
  decided now; the prose is still later.** The task's question mark is
  resolved as: yes, callouts, with the contract in Section 6 item 4.
- **"Performed in parallel with bob-cli-xs" -> sequenced at the record
  level, parallel at the turn level.** Workers can proceed in parallel, but
  the merge's vault writes go through (or after) the epic's migration
  machinery; raw parallel markdown edits are disallowed (Section 5).
- **Added: revert condition.** If the section-2 draft shows the callouts
  dragging, restore section 5 (cheap: four beats re-host back) or take
  fallback D (Conclusion). The merge is reversible by construction, which is
  why doing it as record re-hosting rather than prose surgery matters.
