# SASE blog `not_ready` records: consolidated bullets + §4 writing guidance

- status: research
- researcher: mus (independent swarm report; `__mus` suffix)
- date: 2026-12-12
- question: For each of the 6 `~/bob/sase_blog_zettel.md` album records in the
  `not_ready` section, propose new consolidated record-note bullet(s) — in the
  style of the `close`-section consolidation — that absorb all other notes on
  the record (fold/anchor heading, carry/fold links, recommended changes), so
  the other notes can then be hidden with `#hide`. Plus general guidance for
  writing §4 ("Why SASE is still NOT ready?").

## Method and sources (independent)

I did not look for or open any peer swarm report. Sources I read directly:

- All 6 `not_ready` record files under `~/bob/sase_blog_zettel/` (`ai_slop`,
  `sase_is_too_complex`, `breadth_and_depth`, `delete_stuff`,
  `fighting_slop`, `mentors`) and all 5 `close` record files, to extract the
  consolidation model.
- `~/bob/sase_blog_zettel.md` (album spine), `~/bob/sase_blog_contents.md`
  (§4 spine order), `~/bob/sase_blog_v1_draft.md` (open "Write v1 'Why SASE
  is NOT Ready?' section!" task).
- Generated tracks `sase_blog_zettel/tracks/section/not_ready.md` and
  `tracks/section/close.md` (the visible before/after of consolidation).
- `~/bob/lib/notes/sase_blog_zettel_261208.md` (Bryan's 2026-12-08
  annotations: empty for AI Slop / Fighting Slop / Too Complex / Delete
  Stuff; "major warning/disclaimer" for Mentors), `lib/chat/sase_blog_conclusion_cue_cards.md`,
  `lib/chat/sase_blog_master_factory_conclusion.md`, and the Dec-12 section
  snapshot in `.bob/ref-sources/notes/sase_blog_zettel_section_not_ready_261212--eb6304ed158b/`.
- Verified live: `sase memory read decisions:corpus-before-mechanism` —
  confirms the three deletions Delete Stuff cites (keyword-triggered dynamic
  memory built 2026-04-12, removed 2026-05-31 `e8c2f14bb`; episode recall
  built 2026-05-23, removed 2026-06-15 `37973b8b3`; memory `keywords:`
  metadata removed 2026-07-13 `21e1640ee`).

## What "done" looks like (the `close` model)

Each `close` record now carries exactly one visible consolidated bullet in
cue-card form — status + beat slot + carry list, then **Job:** / **Say:** /
**Skip:** (plus **Decide first:** / **Changed:** / [VERIFY] where needed) —
and every earlier bullet ends in `#hide`. Later Bryan-authored updates
(2026-12-11) stay visible beside it. Hidden bullets vanish from the
section tracks and reading editions (`bob albums sync` regenerates tracks;
edit the zettels, never the track files). The `not_ready` records have no
such bullet yet: their newest visible notes are the 2026-12-08 verdicts /
PROPOSED CLAIMs and the 2026-12-08/09 carry reconciliations. The proposals
below absorb all of those into one new 2026-12-12 bullet per record.

Beat order follows the §4 spine in `sase_blog_contents.md`: Too Complex
(with Breadth, Delete) first, AI Slop (with Fighting, Mentors) second. So:
**beat 1 of 2 = SASE is Too Complex, beat 2 of 2 = AI Slop.**

## Proposed bullets (copy-paste ready; no `#hide` on these)

Append ` #hide` to every other note bullet on each record. The carry lists
below match the reconciled 2026-12-08/09 carry notes, which stand unopposed
(Bryan left no annotation on five of the six records; his one Mentors
annotation is already absorbed in that record's verdict).

### 1. `ai_slop` (⚓ Anchor, 5 notes, 1 already hidden)

```markdown
- *2026-12-12* — ⚓ Anchor · Not-ready beat 2 of 2, the taxonomy · Carries: [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]]. — **Job:** the section's second counterweight: name the four failure modes and show each one left a mark on the tree, so the honesty lands as evidence, not throat-clearing. **Say:** the four categories in your voice (backward-compatibility cruft, unused features, duplicated logic, prompt debt) — apply the 2026-12-08 PROPOSED CLAIM to the claim field so the categories live in the beat's topic sentence. Then one caught example per category, reusing the Fighting Slop fold's one-example-per-tool discipline; the Mentors fold is the unused-features exhibit and the section's kicker. **Decide first:** whether "prompt debt" needs a half-sentence gloss (it isn't standard jargon). **Skip:** relitigating any one tool's design (§3 owns the tools), and the tools-market forecast (the Conclusion's Monorepo fold owns scale; point there, don't repeat). [VERIFY on publish: one real caught example per category; confirm the typo fix stuck.]
```

- Recommended changes: apply the 2026-12-08 PROPOSED CLAIM to the frontmatter
  `claim` (categories still live only in notes; the claim field still says
  "several different types"). Typo ("each of this") is already fixed in the
  claim field — the VERIFY just confirms it stuck.
- Hide the other 4 bullets (2026-12-04 categories note, 2026-12-07 Rec,
  2026-12-08 verdict, 2026-12-08 PROPOSED CLAIM, 2026-12-08 carry
  reconciliation — i.e. everything except this one).

### 2. `sase_is_too_complex` (⚓ Anchor, 4 notes, 1 already hidden)

```markdown
- *2026-12-12* — ⚓ Anchor · Not-ready beat 1 of 2, the confession · Carries: [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]], [[sase_blog_zettel/delete_stuff|Delete Stuff]]. — **Job:** the section's opening counterweight: the biggest failure, stated plainly, with a number and a deletion arc so it reads as accounting, not modesty. **Say:** the no-upfront-complexity-policy failure once, then the census (824 of 3,732 surfaces used — re-measure; the Dec 6 figure is stale) as the receipt, breadth-first exploration as the cause (Breadth fold), and corpus-before-mechanism deletions as the arc (Delete fold: keyword-triggered dynamic memory `e8c2f14bb`, episode recall `37973b8b3`, memory `keywords:` metadata `21e1640ee`, per decisions:corpus-before-mechanism, verified 2026-12-12). **Decide first:** your open 2026-11-18 question, "Maybe Fable 5.2 is ready to take on this role (the architect)?" — either give the architect-policy idea one sentence here or drop it; don't leave the question hanging in the notes. **Skip:** naming agent hijack as deletion bait (it folds into Agents Are Single-Turn as a feature — naming it here would clash), and the monorepo scale lesson (the Conclusion's Monorepo fold owns it). [VERIFY on publish: re-run the census; re-verify every deletion count.]
```

- Recommended changes: none to the claim field; the work is VERIFY + the
  Fable-5.2 decision.
- Hide the other 3 bullets (2026-11-18 Fable note, 2026-12-07 Rec,
  2026-12-08 verdict, 2026-12-09 carry reconciliation).

### 3. `breadth_and_depth` (📎 Fold, 2 notes, 1 already hidden)

```markdown
- *2026-12-12* — 📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, one sentence of cause right after the census — **Job:** explain part of the surface area: breadth-first building, each area explored because it was useful at the time. **Say:** one sentence in your voice; fix the "a little attention goes a long ways nowadays" phrasing (it reads as filler — say what you mean: attention spread thin, or each area got just enough to survive). **Skip:** the full tour of areas (§2/how-I-use owns the projects list).
```

- Recommended changes: polish the claim's second clause when the beat is
  dictated (folds don't need claim rewrites, but this clause will sound
  wrong read aloud).
- Hide the other 1 visible bullet (2026-12-08 verdict).

### 4. `delete_stuff` (📎 Fold, 3 notes, 1 already hidden)

```markdown
- *2026-12-12* — 📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, the arc's closing 1–2 sentences — **Job:** close the confession with motion: delete before you build. **Say:** the 2026-12-08 PROPOSED CLAIM (apply it to the claim field): SASE already built and then removed keyword-triggered dynamic memory and episode recall once no real corpus needed them, and more features deserve the same fate — cite decisions:corpus-before-mechanism with the three removal commits. **Skip:** agent hijack as the example (it folds into Agents Are Single-Turn as a feature, so naming it as deletion bait would clash). [VERIFY on publish: re-verify every count.]
```

- Recommended changes: apply the PROPOSED CLAIM to the claim field (the
  current "delete a bunch of features like agent hijacking" names exactly
  the example the verdict rejects).
- Hide the other 2 visible bullets (2026-12-08 verdict, 2026-12-08 PROPOSED
  CLAIM).

### 5. `fighting_slop` (📎 Fold, 3 notes, 1 already hidden)

```markdown
- *2026-12-12* — 📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, one caught example per tool, not a list — **Job:** give the taxonomy its forward-facing element: the arsenal readers can steal. **Say:** one concrete caught example each for feature flags, symvision, the toobig_split routine, and sase footprint — link each tool's docs. Mention bead triage, per your 2026-12-04 note (triage labels NEW/KNOWN/FLAKY/UNKNOWN are the process half of the arsenal). **Skip:** re-listing the four slop categories (the anchor's topic sentence owns them); keep each example to a clause.
```

- Recommended changes: none to the claim; the discipline change (examples,
  not a list) happens at dictation time.
- Hide the other 2 visible bullets (2026-12-04 bead-triage note, 2026-12-08
  verdict).

### 6. `mentors` (📎 Fold, 6 notes, 1 already hidden)

```markdown
- *2026-12-12* — 📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, the kicker that hands off to Future Work — **Job:** the post's major warning, per your 2026-12-08 annotation: a fully built subsystem you stopped using. The warning is the content. **Say:** mentors exist (background agents reviewing a commit, comments accepted/rejected one by one) and you don't recommend them — apply the 2026-12-08 PROPOSED CLAIM to the claim field. Then the receipts, compressed: ~10.8K lines (6,267 source + 4,543 test, 33 sase-core files mention mentors), zero configured profiles, zero MENTORS sections, zero recorded runs, profiles deleted 2026-08-09 (`21da671e2b`). Then the why: noise costs more when the author is an agent — link your Osmani highlight [[ref/blogs/solving_code_review_at_anthropic#^h-dcac62073a6d|How the Claude Code team does code review]]. **Skip:** presenting mentors as usable anywhere else (the rejected Everything-is-a-Plugin one-clause mention stays rejected: mentors are core code — `src/sase/ace/mentors/`, the `mentor_checks` axe job — not a plugin). [VERIFY on publish: re-measure every receipt; confirm profiles still absent from merged config.]
```

- Recommended changes: apply the PROPOSED CLAIM to the claim field (the
  current claim describes mentors neutrally, with no warning).
- Hide the other 5 visible bullets (verdict, receipts, diagnosis, PROPOSED
  CLAIM, alternative-not-taken). Alternative considered: keep the long
  receipts bullet visible as a second bullet alongside the cue-card bullet
  (precedent: `out_of_tokens` keeps two visible bullets). I recommend
  against it — the receipts compress to two sentences, and one visible
  bullet per record keeps the track readable — but it is the one record
  where two bullets would be defensible.

## General guidance for writing §4

1. **Two beats, ending on the warning.** Beat 1 (Too Complex + Breadth +
   Delete): the structural failure with a number and a deletion arc.
   Beat 2 (AI Slop + Fighting + Mentors): the symptom taxonomy, the
   stealable arsenal, and the mentors warning as the kicker. End beat 2 on
   mentors — it is the most memorable honest moment in the section and the
   natural bridge to §5 Future Work (bead lifecycle/triage as the process
   answer to slop) and to the Conclusion's borrowing permission.
2. **Scale: ~350–500 words total.** Extrapolated from the Conclusion cue
   cards (3 anchors at reduced beats ≈ 350–550 words for a 4,500–6,000-word
   post): beat 1 ~150–200 words with folds inside, beat 2 ~200–300 words.
   The mentors receipts must compress to one or two sentences — full numbers
   plus a link, not a ledger. Two anchors at the full 100–300-word playbook
   band each would read like a second article, same failure mode the
   Conclusion cue cards warn about.
3. **§4 owns "might never be ready" — say it here once.** The close
   guidance already assumes this (`tree_shaker` beat: "§4 owns 'might never
   be'"). Put the production-readiness disclaimer in the §4 opener in plain
   words, so the Conclusion never has to re-argue it.
4. **Decide the rename tease while drafting §4.** The Recursive fold's open
   question ("With a different name than SASE?") must resolve to exactly
   one place: either §4's opener ("…in its current form and name") or
   Conclusion beat 1 — not both, per that fold's guidance. My recommendation:
   §4's opener, where a name caveat reads as honesty; keep the Conclusion
   thesis clean.
5. **Give each downbeat one forward-facing element** (the cue-card philosophy
   applied to §4's two confessions): beat 1 → "delete before you build" plus
   census/footprint discipline; beat 2 → the slop-fighting arsenal readers can
   steal (flags, symvision, footprint, bead triage) plus mentors as
   what-not-to-build. Confession without a takeaway is throat-clearing.
6. **Respect the section boundaries already decided:** don't redefine the
   factory (intro owns it), don't relitigate any tool's design (§3 owns the
   tools), don't forecast the monorepo-tooling market (Conclusion beat 1
   owns the scale lesson — and symmetrically, that beat's "Skip §4's
   complexity confession" means §4 must not pre-tell the monorepo story),
   and don't drift into future-work promises (§5 owns bead lifecycle; the
   Delete fold already moved future→not_ready — don't move it back by
   accident).
7. **Dictate, then verify.** Anchors are dictated in the spine, never written
   here; folds are 1–3 sentences inside their host beats. Leave `[VERIFY]`
   tags in the manuscript for the fact-check lane: re-run the surface census
   and all mentor receipts on publish day (the Dec 6 / Dec 8 figures will be
   stale), and use a real LOC tool before quoting any line count (the hidden
   receipts are plain `wc -l`: comments, blanks, docs, and fixtures count).
   Point back to the intro's commit/line counts rather than re-quoting them.

## Risks and open questions (for the lead's synthesis)

- The census figure (824/3,732, Dec 6) appears only in the Too Complex Rec
  note; I did not find its source run. Treat as stale-until-re-measured.
- The 2026-11-18 "Fable 5.2 as architect" note is the only unresolved
  content question in the section; everything else converged. If Bryan wants
  the architect-policy idea kept, it needs one dictated sentence — otherwise
  delete the note's question by hiding it under the new bullet.
- Peer swarm reports may propose different beat orders (e.g. slop first).
  I chose complexity-first because it matches the §4 spine order in
  `sase_blog_contents.md`, which is the newer signal (Dec 12) versus the
  Rec's "What-is close beat" wording (Dec 7, superseded by the section
  moves).
