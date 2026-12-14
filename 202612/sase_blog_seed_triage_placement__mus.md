# Triage the two remaining `sase_blog_zettel` seeds — research and plan

**Date:** 2026-12-14 · **Researcher:** mus · **Task:** `sase_blog_v1_draft#^triage-seed-records`
**Question:** Select a placement and anchor/fold verdict for each `seed` record, set all
necessary frontmatter, and add one excellent note bullet to each updated record.

This report is independent. I did not open or consult any peer report from this swarm.
I used only the live vault, the spine, prior consolidated research in this repo, and
`bob` CLI help. Unrelated prior swarm reports (for example the anchor/fold playbook)
are cited as prior research, not as peer findings.

## Verified state

- Album contract in `[sase_blog_zettel](/home/bryan/bob/sase_blog_zettel.md)`:
  `status` (required: `seed`, `to_write`, `placed`, `later`, `cut`),
  `claim` (required, one disputable sentence),
  `section` (required; fold shares its host's section),
  `role` (`anchor` = own 100–300 word beat; `fold` = 1–3 sentences inside a host
  anchor's beat; choose Fold when torn),
  `host` (the anchor, same section, whose beat the fold lives in),
  `placement` (one line: the job this beat does where it lands),
  `order` (story position; bob manages it, move beats instead of typing it).
- Tally on the album page: 76 zettels · 2 seed · 66 to_write · 5 placed · 3 cut.
- The only two `seed` records (confirmed in
  `[tracks/status/seed](/home/bryan/bob/sase_blog_zettel/tracks/status/seed.md)`):
  1. `[teach_to_learn_quote](/home/bryan/bob/sase_blog_zettel/teach_to_learn_quote.md)` —
     `section: intro`, no `role`, no `host`, no `placement`, no `order`.
  2. `[sase_v2_rewrite](/home/bryan/bob/sase_blog_zettel/sase_v2_rewrite.md)` —
     `section: not_ready`, no `role`, no `host`, no `placement`, no `order`.
- Spine `[sase_blog_contents](/home/bryan/bob/sase_blog_contents.md)`: intro preamble is
  partially drafted (pride paragraph + meta-harness paragraph with `TODO` footnotes);
  sections 1–4 are `TODO`; sections 5–6 are drafted. The intro has no anchors.
- Intro track (`[tracks/section/intro](/home/bryan/bob/sase_blog_zettel/tracks/section/intro.md)`):
  `inspired_by_the_sase_paper` (to_write, fold, order 10, no host),
  `swes_build_the_software_factory` (to_write, fold, order 20, no host),
  `teach_to_learn_quote` (seed, no order). Both triaged intro folds point at the
  "intro frame of `sase_blog_contents`" with no `host` field. Intro is the accepted
  intro-frame exception to the homeless-fold rule.
- Not-ready anchors are settled and crowded:
  - `[sase_is_too_complex](/home/bryan/bob/sase_blog_zettel/sase_is_too_complex.md)` —
    anchor, order 10, carries `breadth_and_depth` (fold/host=too_complex, order 10)
    and `delete_stuff` (fold/host=too_complex, order 20). Beat job: warn the reader
    SASE isn't ready, own the no-saying-no failure, ~200–280 words with both folds.
  - `[ai_slop](/home/bryan/bob/sase_blog_zettel/ai_slop.md)` — anchor, order 20,
    carries `fighting_slop` (fold/host=ai_slop, order 10) and `mentors`
    (fold/host=ai_slop, order 20). Beat job: four slop kinds with one caught example
    each, ~200–280 words with both folds.
- Prior consolidated playbook
  (`202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook__final.md`):
  anchor = promise to spend one dictation beat (lived pain, SASE answer, one episode,
  one trade-off); fold = promise not to spend a sitting (1–3 sentences in a named
  host); triage pre-computes proportion; done = no card still `seed`/`anchor`/`fold`;
  anchor budget ~15–20 total; a fold with no host is untriaged (except the intro
  frame); a fold in a different section than its host misses its teleprompter.
- Related done tasks in `[sase_blog_v1_draft](/home/bryan/bob/sase_blog_v1_draft.md)`:
  `^we-teach-best` (done 2026-12-11, add the teach-best quote to the intro) and
  `^define-master-factory` (in-progress, intro must define both factories before the
  not-ready heading publishes).

## Seed 1: `teach_to_learn_quote` (intro)

Current frontmatter: `status: seed`, `section: intro`, claim attributes the line to
Richard Bach ("We teach best what we most need to learn"), one note bullet crediting
`book_four_thousand_weeks#^ch-01`. No `role`, `host`, `placement`, or `order`.

Evidence for Fold:

- The claim is a humility hedge / epigraph, not a disputable SASE claim that needs a
  100–300 word beat. It fails every anchor test: no lived episode stands behind it,
  no senior engineer pushes back on it, the post's promise does not rest on it, and
  nothing folds into it. It passes every fold test: sayable in one breath, strengthens
  the intro frame rather than standing alone.
- Intro already treats both triaged cards as host-less folds into the intro frame
  (`inspired_by_the_sase_paper`, order 10; `swes_build_the_software_factory`, order 20).
  A third intro anchor would create the section's first beat for its weakest claim and
  break the frame pattern the 2026-12-07/08 triage accepted.
- The `^we-teach-best` task already decided this line belongs in the intro, so `later`
  contradicts a done decision and `cut` discards a decided beat. `anchor` spends a
  sitting the section does not have (the intro frame is spoken, not headed).

Alternatives considered and rejected:

- Anchor: rejected. No proof to name in a pre-sitting note, no 1–3 paragraph argument
  to make, and it would become intro's only anchor for a borrowed aphorism.
- Later / Cut: rejected. Bryan asked for the line in the intro (`^we-teach-best`);
  parking it re-litigates a closed task. Cut only if the intro overflows after the
  master-factory definition lands — the escape hatch, not the triage verdict.
- Fold with a named host (for example the opening bridge of `sase_is_a_meta_harness`):
  kept as the Alt. The accepted intro pattern is host-less, and the line hedges the
  whole post, not one What-is beat. Use the Alt only if the intro frame gets too long
  to speak.

Recommendation: **Fold → intro frame, no host, order first.**

```yaml
status: to_write
section: intro            # unchanged
role: fold               # new
# no host: intro-frame exception, like both existing intro folds
placement: "open the intro with a humility hedge: not an expert, learning by teaching"
order: 5                 # before inspired_by_the_sase_paper (10); opener epigraph
```

Claim fix (verify before publish, do not guess in triage): the record says Bach,
the note says credit Four Thousand Weeks ch 1, and `^we-teach-best` says "what we
seek to learn" while the record says "what we most need to learn". The likely chain
is Bach via Burkeman, but `[book_four_thousand_weeks](/home/bryan/bob/book_four_thousand_weeks.md)`
currently holds only chapter tasks, no quotable text. Proposed claim edit:

> I do not claim to be an expert on any of the topics in this post but, as Richard
> Bach wrote, "We teach best what we most need to learn."

with a `[VERIFY]` that the exact wording is saved via `bob ref create` and checked
before publish, and the Four Thousand Weeks link kept only if Burkeman actually
quotes it. Do not present Burkeman as the origin.

Proposed note bullet to append (the excellent new bullet):

```text
- *2026-12-14* — 📎 Fold → intro frame of [[sase_blog_contents]] — humility hedge, spoken first — **Job:** open the intro with the disclaimer in one breath so the pride paragraph that follows reads as honest. **Say:** the Bach line once, then the post's stance (shaking the tree, not making jelly). **Skip:** Burkeman's argument, any claim to expertise, and repeating the hedge in the Conclusion (the tree-shaker close already owns it). **Alt:** the opening bridge of [[sase_blog_zettel/sase_is_a_meta_harness|SASE Is a Meta-Harness]] if the intro frame overflows after the master-factory definition lands. **[VERIFY on publish]:** exact Bach wording via `bob ref create`; drop the Four Thousand Weeks link if Burkeman does not quote it.
```

## Seed 2: `sase_v2_rewrite` (not_ready)

Current frontmatter: `status: seed`, `section: not_ready`, claim "it might make more
sense to rewrite SASE from scratch than to dig out all of the legacy cruft". One note
bullet: "legacy cruft" references `[ai_slop](/home/bryan/bob/sase_blog_zettel/ai_slop.md)`.
No `role`, `host`, `placement`, or `order`.

Evidence for Fold → `sase_is_too_complex`:

- One sentence, no lived rewrite episode, no 1–3 paragraph dispute to adjudicate. It
  is a judgment about cost, not a claim that carries its own proof. Anchor would make
  not-ready three beats (~600–840 words) for a section whose two-beat shape
  (diagnosis → evidence) is already cued and budgeted.
- The natural host is Too Complex, not AI Slop. The sentence answers "so what now?"
  after `delete_stuff` ("end the complexity beat on something you already did, not a
  promise"): the extreme alternative to incremental deletion is starting over. AI Slop
  already carries two folds and a four-example structure; adding a fifth idea there
  buries the punchline inside the evidence beat. The "legacy cruft" note links the
  vocabulary to AI Slop, but the job belongs to the diagnosis beat — cite the link in
  prose, file the card under the host.
- `later` (a v2 post) is the credible Alt, not the verdict: the sentence is about this
  post's honesty ("isn't ready, may never be"), and the section needs its closer now.
  `cut` is the escape hatch if saying it aloud feels like a promise of a rewrite.

Alternatives considered and rejected:

- Anchor (third not-ready beat): rejected. No proof to name, breaks the 2-beat
  section plan, spends ~200 words on a sentence that lands harder in two.
- Fold → `ai_slop`: rejected as filing. It would be the beat's third fold and fifth
  idea, after four slop kinds plus fighting plus the mentors warning. The sentence is
  a response to complexity, not a fifth slop kind.
- Later (v2 / plugin post): kept as Alt. If the Too Complex beat overflows past ~280
  words with three folds at the checkpoint, park this card first — it is the most
  detachable sentence in the beat.

Recommendation: **Fold → `sase_is_too_complex`, order last.**

```yaml
status: to_write
section: not_ready        # unchanged; matches host
role: fold               # new
host: "[[sase_blog_zettel/sase_is_too_complex]]"
placement: "close the complexity beat with the honest extreme: a rewrite might be cheaper than digging out — stated once, no promise"
order: 30                # after delete_stuff (20); the beat's last sentence
```

Claim: keep as-is. It already states one disputable assertion in the author's voice.
Do not harden "might" to "should" — the hedge is the honesty.

Proposed note bullet to append:

```text
- *2026-12-14* — 📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] — the beat's last sentence — **Job:** close the diagnosis with the extreme honest alternative, stated once, without promising a rewrite. **Say:** after Delete Stuff, one clause: at this point starting over might be cheaper than digging out. **Skip:** any rewrite plan, any promise to clean up, re-arguing the four slop kinds (AI Slop owns them), and monorepos (What's left owns them). **Alt:** ⏭️ Later to a v2 post if the beat overflows ~280 words at the checkpoint; cut before forcing it. **Pairs with:** [[sase_blog_zettel/ai_slop|AI Slop]] for the "legacy cruft" vocabulary.
```

## Plan (for the implementer of `^triage-seed-records`)

1. Dry-run both updates. Prefer one guarded envelope (`-i`) so both records move
   atomically; fall back to two `bob records update` calls.
   - `bob records update zettel teach_to_learn_quote -s status=to_write -s role=fold -s placement="open the intro with a humility hedge: not an expert, learning by teaching" -n "<bullet above>" -d`
   - `bob records update zettel sase_v2_rewrite -s status=to_write -s role=fold -s host="[[sase_blog_zettel/sase_is_too_complex]]" -s placement="close the complexity beat with the honest extreme: a rewrite might be cheaper than digging out — stated once, no promise" -n "<bullet above>" -d`
   - Order: use `order.move` in the envelope (teach quote before
     `inspired_by_the_sase_paper`; v2 rewrite after `delete_stuff`) rather than typing
     `order:` — the album owns positions.
2. Apply for real (same commands without `-d`), then `bob albums sync` to rebuild the
   generated tally, `tracks/status/seed.md`, and the intro / not_ready track pages.
3. Verify: `seed` count is 0; `tracks/status/seed.md` lists 0 zettels; intro track
   shows 3 folds (teach quote first); `sase_is_too_complex` carries three folds with
   v2 rewrite last; `bob albums check` is clean.
4. Claim verification (publish day, not triage day): Bach wording via `bob ref
   create`, Burkeman chain, and the intro's master-factory definition
   (`^define-master-factory`) before the not-ready heading publishes.
5. Close-out: mark `sase_blog_v1_draft#^triage-seed-records` done only when step 3
   passes. If either fold breaks flow when spoken during its sitting, flip that card
   to `later`/`cut` per the fold escape hatch rather than forcing a sentence.

## Risks and open items

- Teach-quote wording variants ("most need" vs "seek") must be resolved by a saved
  reference, not by triage vote. I did not create a `bob ref` in research; the plan
  leaves it as a publish-day verify.
- Order numbers above are intent (first / last). The implementer should confirm the
  actual `order.move` semantics in `docs/records.md` in the opened `bob-cli`
  checkout rather than hand-typing `order:`.
- No schema change is needed: `anchor`/`fold` already live in `role:`, and both seeds
  resolve to folds. Do not touch the album contract.

## Sources

- Live vault: `sase_blog_zettel.md` (schema + 76-record tally), `teach_to_learn_quote.md`,
  `sase_v2_rewrite.md`, `sase_is_too_complex.md`, `ai_slop.md`, `fighting_slop.md`,
  `mentors.md`, `breadth_and_depth.md`, `delete_stuff.md`, `inspired_by_the_sase_paper.md`,
  `swes_build_the_software_factory.md`, `sase_blog_contents.md`,
  `sase_blog_v1_draft.md` (`^triage-seed-records`, `^we-teach-best`,
  `^define-master-factory`), `tracks/section/intro.md`, `tracks/status/seed.md`,
  `book_four_thousand_weeks.md`, `gkeep_inbox.md` (`^we-teach-best` supersede chain).
- Prior research in this repo (not peer findings):
  `202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook__final.md`
  (anchor/fold mechanics, intro-frame exception, fold escape hatch, budget math).
- Tool contract: `bob records update --help`, `bob albums --help` (field-only updates,
  `-n` note append, `-i` guarded envelope with `order.move`, `albums sync` rebuilds
  tracks).
