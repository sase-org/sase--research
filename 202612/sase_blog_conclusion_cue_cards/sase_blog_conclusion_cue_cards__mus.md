# Conclusion-section guidance: enriching the 5 close records and critiquing the proposed epic

Researcher: mus · 2026-12-09 · reason: help Bryan decide how to implement the
"one visible guidance bullet per close record" cleanup and what the Conclusion
should say.

Source track (generated, do not edit directly):
`~/bob/sase_blog_zettel/tracks/section/close.md` — 5 zettels, 3 anchors, 2 folds,
5 hidden notes at time of reading. Records: `monorepo_tools_are_trending` (fold),
`out_of_tokens` (anchor), `recursive_sase_improvement` (fold),
`swes_only_build_factories_now` (anchor), `tree_shaker_not_a_jelly_maker` (anchor).

I read the 5 record files and the generated close/future tracks directly. I did not
open any peer swarm report. Prior research in the research checkout was left alone
except for filename checks to avoid overwrite.

## TL;DR verdict

- The core idea is good: one visible agent bullet per record (anchor/fold verdict +
  links + drafting guidance), everything else `#hide`-hidden, carries owned by the
  anchor. It makes the track page readable again and preserves history instead of
  deleting it. Do it.
- The proposed vehicle is wrong: an epic with all-`xlarge` phases is the wrong size
  by an order of magnitude. Each record edit is a `small` (at most `medium`) edit;
  the whole close section fits in one `small`/`medium` task or, if an epic is wanted
  for process reasons, one epic with `small` phases. `xlarge` means "the worker will
  author its own epic plan" — 5 nested epics for 5 bullet edits, which burns the
  exact time/money/tokens the Conclusion says Bryan is out of.
- Adjust the requirements in 4 places (all called out in §3): (1) size the work
  `small`, not `xlarge`; (2) merge — don't just hide — Bryan's two human annotations;
  (3) let the visible bullet embed the PROPOSED CLAIM rather than pointing at a hidden
  one; (4) never touch `close.md`, and gate on `bob albums sync -d`.
- Recommended Conclusion shape (§5): ~3 beats, ~400–600 words. Factory thesis (with
  both folds inside it) → humility card → single ask. Details and draft claims below.

## 1. What the close section actually contains

From the record files (claims abbreviated):

1. `monorepo_tools_are_trending` — status `fold` → `swes_only_build_factories_now`.
   Lesson, not forecast: agent-written code took a one-person project to monorepo
   scale fast, so build VCS-agnostic and plan for scale from day one. Reverses its own
   Rec (`✂️ Cut`) at Bryan's 2026-12-08 request (Conclusion option over Future Work
   option). Carries hard receipts: ~17,379 commits / ~4.44M lines in `sase`,
   ~1,804 commits / ~749K lines in `sase-core`, ~19.2K commits combined, all under a
   year — flagged `wc -l`, VERIFY with a real LOC tool before publishing.
2. `out_of_tokens` — status `anchor`, standalone closing ask. Current claim promises
   `type:poll` GitHub issues that do not exist; the accepted Fix rewrites it to one
   answerable request at a real venue (an issue naming the most-wrong design
   decision), keeping the "break it / steal the ideas / shape v2" trio.
3. `recursive_sase_improvement` — status `fold` → `swes_only_build_factories_now`.
   One-line aphorism needing an outward outcome: the factory's job is to build the
   next factory. Alt kept: cut if no outward outcome survives dictation. Bryan's
   2026-11-22 question (a different name than SASE?) stays open.
4. `swes_only_build_factories_now` — status `anchor`, the Conclusion's factory
   thesis with its honest cost ("the ONLY job left"). Carries both folds above
   (reconciled 2026-12-08 from the folds' own verdict notes). Alt kept: demotion dial
   if the whole-read runs thin on factory talk.
5. `tree_shaker_not_a_jelly_maker` — status `anchor`, standalone tone card. Fix:
   delete "never individual use" per annotation (Bryan uses it himself); keep "likely
   never production". Carries none (checked 2026-12-09 against every fold verdict).

Narrative roles are already assigned and I would keep them: SWEs = thesis,
tree-shaker = humility frame, out-of-tokens = call to action. The two folds both
belong inside the SWEs beat — monorepo as lived evidence, recursive as the kicker.

## 2. Is the plan a good idea?

Yes, with the sizing caveat that dominates §3.

Hiding old agent bullets instead of deleting them is the right call. The vault's
`#hide` contract (confirmed in `docs/records.md` of the bob-cli checkout: exact
lowercase whole-token `#hide`, list item not checkbox, hides the bullet plus its
indented subtree, counted as `N hidden notes` on the track) keeps provenance while
restoring readability. The track page is generated — `bob albums sync` repairs the
index, walk lines, and catalogs in one guarded commit, and hand-edited track pages
are never overwritten — so the current clutter (every Rec, Fix, receipt, and
reconciliation note rendered inline) is exactly what `#hide` exists to fix. The
Future Work track shows the same disease: 4 records still carry separate visible
verdict / facts / PROPOSED CLAIM / carries bullets. Collapsing close to one visible
bullet per record sets the pattern the other sections should eventually follow.

Owning carries on the anchor (derived from the folds' verdict notes, never from the
anchor's own stale Rec text) is also right, and the out-of-tokens record is the
proof: its 2026-12-07 Rec text still says "hosts interfaces,
memory_and_docs_are_the_same" while the 2026-12-08 reconciliation correctly records
carries-none, because Interfaces was cut and Memory-and-Docs folds elsewhere. Any
plan that copies carry lists from anchor Rec text reintroduces that staleness.

## 3. Critique and required adjustments

### 3.1 Kill the all-`xlarge` epic — the plan's one load-bearing mistake

Per the project's own size scale (`sase memory read sase_sizes.md`): `xlarge` is
rare and means the worker will author its own epic plan; only `large` and `xlarge`
receive `#plan` at all. A record edit that adds one bullet and appends `#hide` to
4–6 old bullets is textbook `small` (focused work implemented directly), `medium` at
the outside. Five `xlarge` phases means five workers each planning their own epic
to do five bullet edits — slow, expensive, and hard to review, and ironic given the
section's own "out of time, money, and tokens" beat.

Adjustment: do the whole close section as **one `small` task** (single worker,
direct implementation, dry-run diff reviewed before sync), or — only if a plan-file
paper trail is wanted — **one epic with `small` phases** (one phase per record, or
two phases total: one for the 2 folds, one for the 3 anchors). Record the existing
`enrich-conclusion` task in `sase_blog_v1_draft.md` as the home for this work instead
of opening a competing epic; the `carry-fold-links` and `anchor-fold-cut` tasks are
already complete, so the new work must build on their output, not redo it.

### 3.2 Don't blindly hide Bryan's own words

"Add `#hide` to all old note bullets except fold/anchor lines" read literally would
hide two human annotations: the 2026-11-21 link pointer on monorepo
("Link to references mentioned in done/sase_blog_done") and the 2026-11-22 naming
question on recursive ("With a different name than SASE?"). Agent Rec bullets are
safe to hide wholesale. Human annotations are not: they are Bryan's voice and
sometimes the only record of an open decision.

Adjustment: merge, don't just hide. Fold the monorepo link pointer into the visible
guidance bullet as a "see also" line (or verify the references are already linked
and then hide it with a pointer). Fold the naming question into the recursive
guidance bullet explicitly ("Bryan's open question: rename? still open at write
time") and then hide the original. Default: no human-authored bullet ends hidden
without its content surviving somewhere visible.

### 3.3 Let the visible bullet carry the claim, not point at a hidden one

Today the draftable text lives in separate `PROPOSED CLAIM:` bullets (monorepo,
out-of-tokens, tree-shaker). If those stay visible, the "one visible bullet" goal
fails; if they are hidden and the guidance bullet merely says "see hidden claim",
the track reader (Bryan drafting the post) has to click through to every record to
draft. The Future Work section has exactly this problem.

Adjustment: the single visible bullet embeds (a) the verdict (`⚓ Anchor` /
`📎 Fold → host`), (b) the carry list (anchors only), (c) a 2–4 sentence drafting
brief *including the claim's operative wording*, and (d) any `[VERIFY on publish]`
pointer. Keep the full receipts/measurements hidden but referenced ("receipts hidden
below, re-measured 2026-12-08, `wc -l` — rerun a real LOC tool"). One bullet, but
self-sufficient for drafting.

### 3.4 Protect the generated page and make the change reviewable

Adjustment: state explicitly in the task that `tracks/section/close.md` is never
hand-edited; edits go to the 5 record files, then `bob albums sync -d` is reviewed,
then `bob albums sync` writes the single `albums: sync (N notes)` commit. Expected
end state is checkable: each close record renders exactly 1 non-hidden note bullet
on the track, and the track title line's hidden-note count equals the number of
`#hide` roots added. Also restate the `#hide` mechanics in the task so workers get
them right: exact lowercase whole-token tag on a list item (never a checkbox or
`#task` line), tag on the bullet's marker line, children ride along, one root =
one hidden note.

## 4. Recommended implementation (the adjusted task)

1. For each of the 5 records, draft the replacement visible bullet first (wording
   proposals in §5.3), reusing the accepted 2026-12-08 verdicts — do not relitigate
   anchor/fold/cut.
2. Anchor bullets take the shape:
   `* <date> — ⚓ Anchor — <role in the Conclusion>. Carries: <links or "none">.
   <2–4 sentences of drafting guidance incl. operative claim wording>. [VERIFY …]`
   Fold bullets take the shape:
   `* <date> — 📎 Fold → [[host]] — <one lesson, first-person>. <1–2 sentences on
   placement inside the host beat + what to cut>.`
3. Append `#hide` to every other note bullet root in the record (agent Recs,
   superseded verdicts, receipts, old PROPOSED CLAIMs once merged, stale-carry
   notes), leaving checkboxes/`#task` lines alone. Merge the two human annotations
   per §3.2 before hiding them.
4. Reconcile carries top-down: read each fold's verdict, write the carry list on the
   anchor, and delete-or-hide any carry claim sourced from an anchor's own Rec text.
   For close this is already done (SWEs carries both folds; the other two anchors
   carry none) — the worker verifies, not reinvents.
5. Run `bob albums sync -d`, review the diff (5 records changed, track regenerated,
   nothing else), then sync. Verify on the track page: 1 visible note per record,
   hidden-note counts incremented, no `#task` line hidden, no hand edit to
   `close.md`.

## 5. What the Conclusion should actually say

### 5.1 Arc and budget

Three beats, in this order, ~400–600 words total. Shorter than the body sections;
the Conclusion lands the argument, it does not re-argue it.

1. **Thesis with receipts** (SWEs anchor + both folds, ~200–250 words). Restate the
   depressing version plainly, then earn it with the monorepo lesson, then close the
   beat with the recursive kicker.
2. **Humility card** (tree-shaker anchor, ~100 words). Standalone paragraph(s) that
   give the reader permission to take the ideas without buying the tool.
3. **One ask** (out-of-tokens anchor, ~80–120 words). A single answerable request at
   a real venue. No polls, no menu of options.

Why this order: it follows the classic close (claim → limits → call to action) and
matches the roles the triage already assigned. The live alternative — tree-shaker
first as a disclaimer, then thesis, then ask — is defensible but weaker: opening
with self-deprecation spends the reader's last attention dip on apology instead of
the one idea the post wants remembered (factories). Keep tree-shaker as the palate
cleanser between the big claim and the ask.

### 5.2 Beat-by-beat guidance (paste-ready intent, not final prose)

- **SWEs Only Build Factories Now (anchor).** Say the strong version once ("the ONLY
  job left"), then immediately pay the honesty cost the anchor note demands — what
  this concedes about day-to-day coding. Use the demotion dial if the full read
  already feels factory-heavy: soften to "the highest-leverage job" rather than
  cutting the beat. End the beat pointing forward (factories that build factories),
  which hands off to the recursive fold.
- **Monorepo fold (inside SWEs, 2–3 sentences, not a standalone section).** Lead
  with the lived lesson, never the forecast. Cut or demote the original claim's
  "tools will become popular" framing; the publishable sentence is the PROPOSED
  CLAIM: even a one-person project hit monorepo scale fast (~19K commits, millions
  of lines in under a year), so build VCS-agnostic and plan for scale from day one.
  Name the mechanism once (`sase_vcs`/`sase_workspace` provider hooks; bare git in
  core, GitHub as a plugin) as proof SASE lives the lesson. Caveat the numbers in
  prose ("line counts include tests and fixtures") and re-measure with a real LOC
  tool before quoting a figure — the hidden receipts are `wc -l` and say so.
- **Recursive fold (inside SWEs, 1–2 sentences, the beat's kicker).** One aphorism
  tied to an outward outcome: the factory's job is to build the next factory. Keep
  Bryan's naming question open only if there is room for a parenthetical; otherwise
  cut it per the kept alt (cut if no outward outcome survives dictation — the
  outward outcome is the factory-building-factories line, so it survives).
- **Tree shaker (anchor, standalone).** Keep the voice exactly: jelly metaphor,
  "I hope it tastes good," the explicit non-promise ("never claimed production
  readiness; likely never will be"), and the reframe ("pointing out interesting
  things that fell out of the tree"). Apply the accepted Fix: drop "or even
  individual use" — Bryan does use it, and the stronger disclaimer undermines the
  post. Do not expand this into a second thesis; its job is tone and permission.
- **Out of tokens (anchor, last).** One request, one venue: an issue on the SASE
  GitHub repo naming the design decision the reader thinks is most wrong. Keep the
  three verbs (break / steal / shape v2) as parallel color, but ask only the one
  question. Delete every trace of `type:poll` issues (they do not exist). Verify on
  publish that the repo is public and accepts issues, and link the venue directly.

### 5.3 Proposed visible bullets (worker starting point)

- SWEs: `⚓ Anchor — the Conclusion's factory thesis, with its honest cost. Carries:
  monorepo_tools_are_trending, recursive_sase_improvement. Draft as the opening
  beat: strong claim once, honest cost immediately, monorepo lesson as evidence
  (VCS-agnostic + scale-from-day-one, receipts hidden below — re-measure before
  quoting), recursive line as kicker. Demotion dial available if the whole-read
  runs thin.`
- Monorepo: `📎 Fold → swes_only_build_factories_now — one first-person lesson
  inside the factory thesis (VCS-agnostic, scale from day one). Draft as 2–3
  sentences of evidence, not a forecast; lead with the lived scale, name the
  provider-hook mechanism once.`
- Recursive: `📎 Fold → swes_only_build_factories_now — one aphorism as the beat's
  kicker (the factory builds the next factory), tied to that outward outcome.
  Bryan's rename question stays open only as a parenthetical, else cut.`
- Tree-shaker: `⚓ Anchor — standalone tone card between thesis and ask. Draft as
  ~100 words in Bryan's voice; apply the Fix (drop "never individual use"); keep
  the non-promise and the tree/fell-out framing. Carries: none.`
- Out-of-tokens: `⚓ Anchor — the closing ask: one answerable request at a real
  venue, no polls. Draft as ~100 words ending on the single question (most-wrong
  decision, filed as a GitHub issue); keep break/steal/shape-v2 as color. VERIFY on
  publish: repo public and accepting issues. Carries: none.`

## 6. Risks and open questions

- Numbers risk: the monorepo receipts are the section's most quotable and most
  fragile asset (`wc -l`, comments/blanks/fixtures included, `gai` history
  excluded). Either re-measure before launch or downgrade to orders of magnitude.
- Scope risk: the all-`xlarge` epic, if launched as written, also invites scope
  creep (re-litigating anchor/fold verdicts Bryan already accepted). The task must
  say the verdicts are inputs, not questions — disagreements become noted decisions,
  not re-triage.
- Staleness risk: carry lists rot (the out-of-tokens example). The "carries live on
  the anchor, reconciled from fold verdicts" rule needs to survive this cleanup as
  the standing convention, or the next section cleanup will re-break it.
