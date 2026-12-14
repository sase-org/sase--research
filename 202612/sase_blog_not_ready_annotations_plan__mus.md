# Plan: address the actionable not_ready annotations (chat p.9)

- status: research (`__mus` swarm report)
- date: 2026-12-14
- question: Best plan to address the actionable annotations on the not_ready
  section — believed to be only page 9 — updating the `not_ready` records as
  necessary (claim updates or note-bullet adds/modifies).
- task: `sase_blog_v1_draft__address-actionable` ("Address actionable annotations
  in this section!", `[[ref/chat/sase_blog_why_not_ready#^h-80a10db41775|🔖]]`)

## Bottom line

**Verdict: two annotations, both on page 9 of
`lib/chat/sase_blog_why_not_ready.pdf` (`[[ref/chat/sase_blog_why_not_ready]]`),
both actionable, neither addressed yet.** Everything else in that transcript is
either the task pointer itself (p.7) or uncommented endorsement highlights
(p.8). The recommended plan is a small follow-up pass in the vault: three
record appends (two `not_ready` roll-forward cards plus one `what`-section
claim proposal), zero `#hide` tags beyond the roll-forward itself, no spine
prose, and one Bryan decision (the heading rename) that gates the opener
wording.

- **Annotation A (heading):** adopt the *framing*, not the *heading*. Keep the
  §4 heading a plain question ("Why isn't SASE ready yet?"); put the "master
  factory" callback in the section's last line as the handoff to §5. Record the
  decision on `sase_is_too_complex` with a roll-forward opener card.
- **Annotation B (§1 tension):** fix it at the source in §1. Scope the
  `optimal_experience_not_optimal_performance` claim to what SASE gives *other
  projects*, and mirror one disarming half-sentence in the `ai_slop` opener
  card. Both as appended note bullets; the claim rewrite itself stays a
  PROPOSED CLAIM until dictation.
- **End state stays:** one visible card per `not_ready` record (roll-forward
  cards replace, then hide, the superseded Dec-12 cue on the two touched
  records), `bob records check` / `bob albums check` clean.

## What "page 9" actually is (verified)

The task links highlight `h-80a10db41775`, which sits on **page 7** of
`[[ref/chat/sase_blog_why_not_ready]]` — the export of
`lib/chat/sase_blog_why_not_ready.pdf`, i.e. the Dec-12 consolidated
` sase_blog_why_not_ready` research (`research:202612/sase_blog_why_not_ready/
sase_blog_why_not_ready.md`). That transcript carries exactly 5 highlights:

| Page | Highlight | Comment | Action? |
| --- | --- | --- | --- |
| 7 | "5 How to write the section" | "#task Address actionable annotations in this section!" | This task itself — closed by this plan |
| 8 | file-size-policy / `toobig_split` sentence | none (endorsement) | No — already inside the Too Complex cue card |
| 8 | "Give each downbeat one forward-facing element" | none (endorsement) | No — already shapes both beats |
| 9 | "Why isn't SASE ready yet?" | Heading swap + Master Algorithm ref (Bryan) | **Yes — Annotation A** |
| 9 | §1 tension note (Optimal Experience vs slop) | "we need to figure something out" (Bryan) | **Yes — Annotation B** |

The user's memory is right: **only page 9 is actionable**. (Other page-9s
checked and ruled out: `sase_blog_zettel_261208` p.9 is Prompt Composer / Wait
Directive — different section, already triaged; the not_ready section PDF
`..._not_ready_261212__v2.pdf` is only 6 pages.)

## State of the records (verified 2026-12-14)

- The Dec-12 consolidation pass landed: all six `not_ready` records carry one
  visible 2026-12-12 cue card (`apollo.research.95.plan--code`) over hidden
  roots; the v2 section PDF reports `hidden_notes: 23`. One-visible-card-per-
  record is the invariant to preserve.
- Two Dec-13 fix-up notes (`apollo.research.98.plan--code`) already applied the
  "Future Work merged into How I Use SASE" renumbering on `sase_is_too_complex`
  ("monorepos (§6…)" → §5) and `fighting_slop` ("§3 and §5" → §3 and §2). New
  cards must use current numbering: §5 = "What's left for Software
  Engineers?", §2 = How I use SASE, §3 = abstractions.
- Live claims that matter here:
  - `sase_is_too_complex` (⚓): "…not designing a policy for managing code
    complexity up-front…" — already flagged attackable (file-size policy
    existed from day 2); Dec-12 card carries the "feature policy" reframe.
  - `ai_slop` (⚓): "…several different types of AI slop…" — Dec-8 PROPOSED
    CLAIM (four kinds named) still unadopted by design.
  - `optimal_experience_not_optimal_performance` (📎, section `what`,
    folds into Mayor vs Cockpit): "SASE explicitly chooses code quality,
    scalability, and token efficiency over speed…" — plus an unadopted Dec-8
    PROPOSED CLAIM ("…trades speed… for code quality…"). This is the §1 side
    of the contradiction and it is also still open.
- Related live work (do not duplicate): `sase_blog_v1_draft__define-master-
  factory` (Master Algorithm reference for intro/§5) and the merged-future-work
  bead. The heading decision interacts with both.

## Annotation A — heading: "Why SASE falls short of the master factory?"

Bryan's comment on the proposed "Why isn't SASE ready yet?" heading: use "Why
SASE falls short of the master factory?" instead, with the "Master Algorithm"
book referenced in the intro or "What is SASE" section.

### Analysis

The heading itself lives in **no zettel record** — it lives in
`[[sase_blog_contents]]` §4 ("Why SASE is still NOT ready?"), the album's
`not_ready` section label, and eventually the v1 draft. But the Dec-12
` sase_is_too_complex` opener card's first job is "answer the heading for
someone deciding whether to install SASE", so a heading change rewrites the
opener's first line — that is why this annotation updates a `not_ready`
record even though the heading is not one.

Three options:

1. **Adopt the rename as the §4 heading.** Pro: tightest tie to the §5
   conclusion (master-factory bootstrapping) and to the planned Master
   Algorithm reference; turns the limitation section into thesis evidence.
   Con: §4 must stand alone for cold readers (the Dec-12 guidance: almost no
   SASE vocabulary, HN-proof) — "master factory" is unexplained until §5, so
   the heading would confuse exactly the skeptical reader the opener is
   written for. It also front-runs the conclusion's payoff.
2. **Keep the plain-question heading; put the factory frame in the closer.**
   (Recommended.) §4 keeps "Why isn't SASE ready yet?" (cld's grammar fix,
   already the standing recommendation), and the section's *last* line —
   owned by the Mentors fold, per the spine — hands to §5 with one
   master-factory callback ("…still falls short of the factory that could
   build the next one — which is §5's subject"). The intro/What-is-SASE
   Master Algorithm reference (define-master-factory task) then pays off
   twice: once going in, once going out.
3. **Do both (question heading + factory subhead).** Con: subheads inside a
   400–600-word two-beat section break the beat structure the Dec-12 pass
   just built; skip.

### Recommended record updates

- `sase_is_too_complex` — append one roll-forward opener card (new signed
  note via `bob records update -n`), carrying forward the Dec-12 card's
  Job/Say/Skip/word-budget/`[VERIFY]` blocks unchanged, with two deltas:
  (a) the heading decision ("§4 heading stays 'Why isn't SASE ready yet?';
  do not re-litigate in prose"); (b) the closer handoff ("end the section on
  Mentors, then one factory callback handing to §5 — the rename proposal
  lives here, not in the heading"). Then raw-edit ` #hide` onto the Dec-12
  card's lead line so the record keeps exactly one visible card.
- `recursive_sase_improvement` (close) — append one short note: "§4 closer
  hands to §5 with a master-factory callback (per 2026-12-1x heading
  decision); if the rename question reopens, decide here and in the §4
  opener — never in both." No hide; that record's cue stands.
- No `claim:`/`status:`/`section:` edits anywhere in this item.

## Annotation B — §1 tension: "Optimal Experience" vs "SASE's own slop"

Bryan on cld's tension note: "Yeah, we need to figure something out to
fix/address this contradiction." The contradiction is real and checkable
today: the `what`-section claim promises code quality; the `not_ready`
section confesses slop in SASE's own codebase.

### Analysis

Three options:

1. **Fix in §1 only.** Scope the Optimal Experience claim to SASE's *output
   for other projects* (cld's one-clause default). Pro: single-point fix,
   no `not_ready` churn. Con: a hostile reader who jumps straight to §4
   never sees the disarmer.
2. **Fix in §1, mirror half a sentence in §4.** (Recommended.) The §1 claim
   scoping does the real work; the `ai_slop` opener carries one
   half-sentence ("the slop below is in SASE's own codebase — the factory's
   product, not what it promises other projects") so the confession reads
   as honest rather than contradictory. Costs one clause, no new beat.
3. **Reframe as a feature ("SASE eats its own slop-fighting tools").** Skip:
   the Dec-12 guidance already rules this out — confession without sounding
   handled, tools named only with caught examples.

### Recommended record updates

- `optimal_experience_not_optimal_performance` — append one note with an
  amended PROPOSED CLAIM in the Dec-8 pattern, e.g.: "SASE deliberately
  trades speed, both of implementation and of response, for the code
  quality, scalability, and token efficiency it is built to give *other
  projects* — its own codebase is the counterexample §4 confesses." Do not
  adopt into `claim:` in this pass (Dec-12 precedent: claims change at
  dictation, when the spoken sentence sticks).
- `ai_slop` — append one roll-forward opener card: Dec-12 card carried
  forward unchanged plus the disarmer half-sentence in its **Say** block
  (first sentence, right after the one-sentence AI-slop definition), then
  ` #hide` the Dec-12 card. One visible card preserved.
- `fighting_slop`, `breadth_and_depth`, `delete_stuff`, `mentors` — no
  changes; explicitly note "no change" in the applying agent's work log so
  a later reader does not mistake omission for oversight.

## Mechanics for the applying agent

1. Re-read first: the six `not_ready` records, `optimal_experience_not_
   optimal_performance`, `recursive_sase_improvement`, contents §§1/4/5
   headings, and the standing `sase_blog_why_not_ready` guidance. If any
   record gained notes after 2026-12-13, re-absorb before writing.
2. Confirm Annotation A's heading decision with Bryan before editing prose
   (it is phrased as a question and changes published framing); everything
   else below is reversible hides-and-appends and can go now. If Bryan
   picks option 1 (rename), swap the opener/closer placement: rename in
   contents + album label, factory callback becomes redundant, drop it.
3. Append via `bob records update <stem> -n '<card>'` with `-d` preview
   first; card text goes as a single structured subprocess argument
   (backticks, apostrophes). Signed notes **must** go through the CLI
   (obsidian rule); raw file edits are only for the two ` #hide` tags.
4. Raw-edit ` #hide` onto exactly the two superseded Dec-12 card lead lines
   (`sase_is_too_complex`, `ai_slop`) — match by date + lead text, never
   "all but the last N". Do not touch `claim:`, `status:`, `section:`,
   children, or track files.
5. Run `bob records check` and `bob albums check` (expect zero errors), then
   `git -C ~/bob status` (expect no surprises; vault sync is automatic).
   The not_ready track must still show exactly one bullet per record; the
   `what` track gains one visible PROPOSED-CLAIM note on Optimal
   Experience, which is correct there (different track, claim pending at
   dictation).
6. Log "no change" for the four untouched `not_ready` records on the
   `sase_blog_v1_draft__address-actionable` bead's work log, and leave that
   bead open until dictation adopts or rejects the two PROPOSED CLAIMs.

## Open questions (with recommended defaults)

| Question | Recommended default |
| --- | --- |
| Heading rename or closer callback? | Closer callback (§4 heading stays a plain question); needs Bryan's nod since he proposed the rename |
| Where does the Master Algorithm reference live? | Intro or What-is-SASE (define-master-factory task), plus §5 — never §4 prose |
| Adopt either PROPOSED CLAIM now? | No — notes only; adopt at dictation if the spoken sentences stick |
| Second visible bullet instead of roll-forward? | No — one visible card per `not_ready` record stands; the `what`-section note is the only additive bullet |
| Page-8 endorsement highlights | No action; already inside the cards |
| `docs/guides/get-automated-code-review.md` mentors warning | Separate docs follow-up when the post lands (already carried on the Mentors card) |

## Sources

- `[[ref/chat/sase_blog_why_not_ready]]` pp.7–9 (the five highlights; the two
  p.9 Bryan comments are the entire actionable set) — read 2026-12-14.
- `research:202612/sase_blog_why_not_ready/sase_blog_why_not_ready.md`
  (Dec-12 consolidated guidance: cue cards, hide manifest, disagreements,
  verification) — read via audited artifact read 2026-12-14.
- Live vault state 2026-12-14: the six `not_ready` records (Dec-12 cue
  cards + Dec-13 §-renumbering fix-ups),
  `optimal_experience_not_optimal_performance.md` (live claim + Dec-8
  PROPOSED CLAIM), `recursive_sase_improvement.md`,
  `[[sase_blog_contents]]` §§1/4/5, `[[sase_blog_v1_draft]]`
  (`address-actionable`, `define-master-factory`, `merge-future-into-
  how-i-use` tasks).
- Memory: `sase/memory/obsidian.md` (signed-note rule) via `sase memory read
  obsidian.md`; `roster:decisions` consulted for governing decisions
  (`decisions:corpus-before-mechanism`, `decisions:agents-sync-publish-only`
  already verified by the Dec-12 lead and unchanged since — not re-read).
- Deliberately not consulted: this swarm's peer reports (`__cdx`, `__cld`,
  `__grk`, `__gem`) and prior-swarm peer cards beyond the consolidated
  `sase_blog_why_not_ready.md` input.
