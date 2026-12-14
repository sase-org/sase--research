# How should the two remaining SASE blog seed zettels be triaged?

> **Research query:** Work `sase_blog_v1_draft#^triage-seed-records`: select a placement and an
> anchor/fold role for each remaining `sase_blog_zettel` seed, set every necessary frontmatter
> field, and add an excellent new note bullet on each updated record.

**Researcher:** `apollo.research.9a.grk` · 2026-12-14

![Triage path for the two remaining SASE blog seed zettels](sase_blog_triage_seed_records__grk.png)

*Figure. Both remaining seeds stay in the v1 essay as folds: Teach to Learn Quote into the intro
preamble, SASE v2 Rewrite into the AI Slop beat after Mentors. Rendered with Mermaid CLI 12.0.0
under the Highlights PDF config (SVG 621.2 × 686 px, fit 100%).*

## Bottom line

Triage **both** remaining seeds into **fold / `to_write`**. Do not promote either to
anchor. Do not mark either `placed`: the quote is still missing from the current
`sase_blog_contents` preamble, and section 4 is still `TODO`.

| Stem | Role | Host | Placement (cue) | Status | Order |
| --- | --- | --- | --- | --- | --- |
| `teach_to_learn_quote` | 📎 fold | *(empty: intro-frame exception)* | one-line humility after the pride opening, before namesake and factory definitions | `to_write` | `--before inspired_by_the_sase_paper` |
| `sase_v2_rewrite` | 📎 fold | `[[sase_blog_zettel/ai_slop]]` | honest landing after Mentors: a rewrite may be cheaper than excavation, without promising one | `to_write` | `--after mentors` |

Write those fields and notes **only** through `bob records update` and `bob records reorder`.
Agents must not hand-edit record files. Dry-runs of both updates on 2026-12-14 returned
`status: planned`, `warnings: []`. Reorder refuses until `role` is set
(`order_move_no_role`), so apply the field+note update first, then move the beat.

After both records land, `bob albums sync` should leave **0 seeds**. The `^triage-seed-records`
task is then done. Dictation of the quote and the rewrite sentence still belongs to later
section sittings (`^define-master-factory` / intro polish, and `^v1-why-sase-not-ready`).

No SASE architectural decision governs this Bob-vault editorial pass. The governing prior
research is the 2026-12 playbook
(`202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook.md`), read against
the **live** album schema, which has since split `status` from `role`.

## What the task actually asks

The live task on `sase_blog_v1_draft.md`:

> Select a placement and "anchor"/"fold" status for each "seed" `sase_blog_zettel` record
> note. All necessary fields should be set in the frontmatter of these records and an
> excellent new note bullet should be added to each record that was updated.

Live album (`bob query` + `bob records check`, 2026-12-14):

- 76 zettels · **2 seed** · 66 to write · 5 placed · 3 cut
- Seeds: `teach_to_learn_quote` (intro) and `sase_v2_rewrite` (not_ready)
- Check: **0 errors, 0 warnings**. One INFO is pre-existing and out of scope: 14 of 71
  already-triaged beats still lack `placement`.

`seed` means "not yet triaged for this piece." Completing this task **must** move both
cards off `seed`.

## Schema: "anchor/fold status" is now `role`

The 2026-12 playbook still talks as if `status` itself were `anchor` / `fold` / `later` /
`cut`. That is stale. The live album (`bob records show zettel`) is:

| Field | Required | Job |
| --- | --- | --- |
| `status` | yes | `seed` → `to_write` (wanted, prose not in the piece) → `placed` (prose landed). `later` / `cut` park a card outside v1. |
| `role` | no, but this task requires it | `anchor` (100–300 word beat) or `fold` (1–3 sentences in a host). Album rule: **choose Fold when torn.** |
| `host` | no | Link to the same-section **anchor** whose beat a fold lives in. Empty on the intro-frame exception. |
| `placement` | no, but this task requires it | One line: the job this beat does where it lands. The section track prints it as `_Cue — …_`. |
| `order` | no | Story position among siblings. **Bob manages it.** Use `bob records reorder`, never `-s order=`. |
| `claim`, `section` | yes | Already set on both seeds. Leave them. |

The current ladder is `seed → to_write → placed`, with `role` chosen at the first hop.
The playbook's `bob records update --set status=fold` would be wrong on today's schema.

The playbook's **decision tests** still hold. Mark a card **anchor** when at least two of
these are true:

1. Only you could say it (episode, number, screenshot).
2. A skeptical senior engineer would push back, so the claim needs paragraphs.
3. The post's promise rests on it; remove it and a section loses its reason to exist.
4. Other cards lean on it (hosts are anchors).

Otherwise it is a fold, later, or cut. A fold you cannot name a host for is not triaged
yet, with one established exception: **intro has no anchor and must not grow a synthetic
one.** `inspired_by_the_sase_paper` and `swes_build_the_software_factory` already fold
into "the intro frame of `sase_blog_contents`" with `host` empty. The album maps
`intro` → the contents **preamble** (`prose.sections.intro: preamble`).

The "excellent new note" this task wants is the visible 2026-12-13 writing-cue shape
used on the not_ready and intro tracks, not a hidden `🤖 **Rec:`** leftover:

```text
📎 Fold → <host or intro frame> · <beat position> — **Job:** <placement>
  - **Say:** …
  - **Skip:** …
  - **Alt:** …          # when torn
  - **[VERIFY on publish]:** …
```

`bob records update -n` stamps the date and signs the lead with the writing agent's
name (`dated_notes: true`). Do not hand-type the timestamp. Nested children work by
passing a multi-line `-n` with two-space-indented `- ` lines (verified again this
turn). Leave the new cue **visible** (no `#hide`) so the section track can project it.

## Teach to Learn Quote

**Live record:** `sase_blog_zettel/teach_to_learn_quote.md`

- `status: seed`, `section: intro`, no `role` / `host` / `placement` / `order`
- Claim: *I do not claim to be an expert on any of the topics discussed in this post
  but, as Richard Bach once wrote, “We teach best what we most need to learn."*
- Existing note (2026-12-11): *Give credit to `book_four_thousand_weeks#^ch-01` for this
  quote!*
- Walk position: 3 of 76, last among the three intro cards, unnumbered on the intro
  track (`_Not in this draft_`)

**Verdict: 📎 Fold → intro frame of `sase_blog_contents`. Status `to_write`.**

Playbook tests: this is a quote, which the playbook names as a fold move ("opener /
aphorism", 1–3 sentences). It fails tests 1, 3, and 4. The pride paragraph already in
the preamble is doing the humility work; the quote is one line inside that opening, not
a 100–300 word beat. Inventing an intro anchor would break the intro-frame exception
the other two intro cards already rely on.

**Status is `to_write`, not `placed`.** `sase_blog_v1_draft#^we-teach-best` ("Add the
quote to intro") is marked done as of 2026-12-11, the same day this zettel was created.
The current `sase_blog_contents` preamble has the pride paragraph and the meta-harness
census, and **does not contain the quote**. Completing the inbox task created the
zettel; it did not land the sentence. `placed` would freeze a cue that has nowhere to
point.

**Order:** first among the three intro zettels (`--before inspired_by_the_sase_paper`).
Spoken order of the preamble then becomes: pride + Bach line, namesake/acronym,
software-factory and master-factory definitions (the last of those is still required by
`^define-master-factory` before publish).

**Attribution, verified this turn:**

- Richard Bach, *Illusions: The Adventures of a Reluctant Messiah* (1977). Wikiquote's
  canonical wording is *You teach best what you most need to learn.* The zettel uses the
  common *We teach best…* variant. Keep the claim's wording until the book is in hand.
- Oliver Burkeman, *Four Thousand Weeks*, is where Bryan asked to credit the line.
  Library check: `ref/books/four_thousand_weeks` is **in_library / started** (intro
  chapter finished 2026-12-11; ch-01 "The Limit-Embracing Life" is still Todo). The
  vault PDF is the Audible landing page (158 KB), so the chapter cannot be verified
  from disk. Peter Attia (*The Drive* #265, 2023-08-07) recalls Burkeman using
  "something to the effect of 'We teach what we most need to learn'" and naming Bach.
- The Google Keep / task titles ("seek to learn", "most seek to learn") are **wrong**.
  Do not put them in the post.

**Keep the claim.** A proposed-claim pass is unnecessary. The VERIFY line on the new
note is the remaining work: exact Bach wording, exact Burkeman wording, and the chapter
Bryan actually met it in (`#^ch-01` is unread; the Introduction was finished the same
day as `^we-teach-best`).

**Rejected alternatives**

- **Anchor.** A quote does not earn a sitting. The intro already has zero anchors on
  purpose.
- **`placed`.** The sentence is not in the current preamble.
- **Fold into `sase_is_a_meta_harness`.** Keep this as `Alt:` on the note, matching the
  other two intro folds, if the preamble gets too long. Default is the intro frame.
- **Cut / later.** Bryan filed it for this piece and finished a task to put it in the
  intro.

### Planned note (`-n` body; bob stamps the lead)

```text
📎 Fold → intro frame of [[sase_blog_contents]] · preamble, after the pride opening — **Job:** one-line humility after the pride opening, before namesake and factory definitions.
  - **Say:** you are not an expert on these topics. Then the Bach line, worded as in the claim: “We teach best what we most need to learn.”
  - **Credit:** Richard Bach wrote it in _Illusions_ (1977). You met it in [[book_four_thousand_weeks#^ch-01|Four Thousand Weeks]]. Peter Attia recalls Burkeman using the line and naming Bach.
  - **Skip:** a fourth intro paragraph, summarizing Burkeman, the Keep/task wording (“seek to learn”), and any claim that the quote is already in [[sase_blog_contents]] (the 2026-12-11 ^we-teach-best task is done; the current preamble is not).
  - **Alt:** the opening bridge of [[sase_blog_zettel/sase_is_a_meta_harness|SASE Is a Meta-Harness]], if the preamble gets too long.
  - **[VERIFY on publish]:** exact wording in Bach and in Burkeman; the chapter you actually met it in (ch-01 is still unread; the Introduction was finished the same day as ^we-teach-best).
```

## SASE v2 Rewrite

**Live record:** `sase_blog_zettel/sase_v2_rewrite.md`

- Created 2026-12-14 18:23 by the completed task
  `sase_blog_v1_draft#^not-ready-rewrite-record` ("Add a not_ready record that says I'm
  starting to think a rewrite would yield better results")
- `status: seed`, `section: not_ready`, no `role` / `host` / `placement` / `order`
- Claim: *I think it might make more sense to rewrite SASE from scratch than to attempt
  to dig out all of the legacy cruft at this point.*
- Existing note: *"legacy cruft" is a reference to `sase_blog_zettel/ai_slop`*
- Walk position: 71 of 76, between Too Complex and Monorepo Tools on the walk; on the
  not_ready track it sits unnumbered after Mentors (`_Not in this draft_`)

**Verdict: 📎 Fold → `[[sase_blog_zettel/ai_slop]]`. Status `to_write`. After Mentors.**

Playbook tests applied to the live not_ready spine (already **beat 1 of 2 / beat 2 of
2**):

1. Only you could say it: **weak.** No episode, commit, or count. A judgment.
2. Skeptical engineer would push back: **yes.** "Rewrite from scratch" is disputable.
3. The section's reason to exist: **no.** Complexity and slop already carry the heading.
4. Other cards lean on it: **no.** Nothing would fold into a rewrite beat.

That is **one** clear yes. Hosts are anchors; this card is not a host. The album already
has **20 anchors**, at the top of the playbook's 15–20 budget. Adding a 21st would also
force a rewrite of every not_ready cue that currently says "beat 1 of 2 / beat 2 of 2".
Album rule: choose Fold when torn.

**Host is AI Slop, not Too Complex.** Two independent constraints:

- The record's own first note already points at AI Slop. "Legacy cruft" is slop
  (backward-compatibility cruft is one of the four named kinds).
- Too Complex's closer is Delete Stuff, whose job is to "end the complexity beat on
  **something you already did, not a promise**" (Bryan highlighted that line on
  `ref/notes/sase_blog_zettel_section_not_ready_261214#^h-f4da1d7fa5e3`). A rewrite is a
  promise. Putting it in beat 1 fights the cue Bryan already accepted.

Inside AI Slop, Mentors currently "end the section" as the unused-features exhibit.
The rewrite is the honest landing **after** that warning: the leftover cruft is the
same four kinds of slop, and digging it out may cost more than starting over. One or
two sentences. Keep the claim's hedge ("I think it might"); do not turn it into a
roadmap.

**Do not contradict the Conclusion.** `out_of_tokens` (placed) says SASE is not being
wound down and is still how Bryan writes software every day. A rewrite of the codebase
while continuing to use it is compatible. A sentence that sounds like abandonment is
not. Fighting Slop already answers "so what are you doing about it?" without sounding
like it is handled; the rewrite must stay a judgment, not a plan.

**Keep the claim.** Strengthening it to "Rewriting would cost less than excavation"
would over-claim relative to the task that created the record ("I'm starting to think").

**Rejected alternatives**

- **Third not_ready anchor (order 30).** Only one playbook test is a clear yes; the
  section's two-beat spine is already written; 20 anchors is already the budget cap.
  Keep this as `Alt:` on the note if a whole-read later needs a closer.
- **Fold into Too Complex.** Fights Delete Stuff's "already did, not a promise."
- **`later` / a v2 post.** Bryan created this record *for* the not_ready section today.
- **`placed`.** Section 4 of `sase_blog_contents` is still `TODO`.
- **Cut.** The completed `^not-ready-rewrite-record` task is an instruction to keep it.

### Planned note (`-n` body; bob stamps the lead)

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, 1–2 sentences after Mentors — **Job:** honest landing after Mentors: a rewrite may be cheaper than excavation, without promising one.
  - **Say:** the leftover cruft is the same four kinds of slop, and digging it out may cost more than starting over. Keep it first-person and tentative, matching the claim.
  - **Skip:** a rewrite roadmap, a third not-ready beat, any promise to clean up ([[sase_blog_zettel/delete_stuff|Delete Stuff]] owns “already did”), and any hint that SASE is being abandoned ([[sase_blog_zettel/out_of_tokens|Out of Tokens]] owns “not winding down”).
  - **Alt:** ⚓ third not-ready anchor if a whole-read needs a closer. Rejected here: only the “skeptical engineer would push back” playbook test is a clear yes, the section already has two beats, and the album already has 20 anchors against a 15–20 budget.
  - **Needed by:** [[sase_blog_v1_draft#^v1-why-sase-not-ready]]. After this fold lands, Mentors is penultimate, not the section closer.
```

## Implementation plan

All writes go through `bob records`. Obsidian memory: agents add notes to album records
only through `bob records update -n`, `bob records new`, or `bob capture`.

### 0. Preflight (read-only)

```bash
bob records check sase_blog_zettel
bob records show zettel teach_to_learn_quote
bob records show zettel sase_v2_rewrite
```

Expect 0 errors. Confirm both still `seed` with empty `role` / `placement`. If another
agent already triaged one, stop and corroborate; do not stack a second cue.

### 1. Teach to Learn Quote — fields and note, then order

Dry-run first (`-d -f json`). Require `warnings: []` and `changed` of
`status`, `role`, `placement`.

```bash
bob records update zettel teach_to_learn_quote \
  -s status=to_write \
  -s role=fold \
  -s 'placement=one-line humility after the pride opening, before namesake and factory definitions' \
  -n "$QUOTE_NOTE"

bob records reorder zettel teach_to_learn_quote --before inspired_by_the_sase_paper
```

Leave `host` unset. A fold with no host is the intro-frame exception; the 2026-12-14
dry-run accepted it with `warnings: []`.

`QUOTE_NOTE` is the planned note body in the previous section, passed as **one** argv
element with embedded newlines and two-space children. Do not `-s order=`.

### 2. SASE v2 Rewrite — fields and note, then order

```bash
bob records update zettel sase_v2_rewrite \
  -s status=to_write \
  -s role=fold \
  -s 'host=[[sase_blog_zettel/ai_slop]]' \
  -s 'placement=honest landing after Mentors: a rewrite may be cheaper than excavation, without promising one' \
  -n "$REWRITE_NOTE"

bob records reorder zettel sase_v2_rewrite --after mentors
```

Dry-run this turn: `changed` of `status`, `role`, `host`, `placement`; `warnings: []`;
host display `ai_slop`. Reorder against live files will fail with `order_move_no_role`
until step 2's update has actually been applied.

### 3. Same-sitting follow-through on the host cues (recommended)

The letter of `^triage-seed-records` only names the seed records. After step 2, two
already-triaged notes become stale:

- `ai_slop`'s 2026-12-13 cue still says it carries Fighting Slop and Mentors.
- `mentors`'s 2026-12-13 cue still says it is "the 2–3 sentences that **end the
  section**".

Append one visible note to each, through `bob records update -n` only:

**`ai_slop`:** Carries: Fighting Slop, Mentors, and now
`[[sase_blog_zettel/sase_v2_rewrite|SASE v2 Rewrite]]` as the 1–2 sentence closer.

**`mentors`:** Penultimate in not-ready beat 2 of 2. The section closer is now
`[[sase_blog_zettel/sase_v2_rewrite|SASE v2 Rewrite]]`.

Skip this pair only if the implementer is strictly scoped to the two seeds; the
not_ready teleprompter will then lie until `^v1-why-sase-not-ready` rewrites those
cues anyway.

### 4. Verify, sync, close the task

```bash
bob records check sase_blog_zettel
bob records show zettel teach_to_learn_quote
bob records show zettel sase_v2_rewrite
bob albums sync -d    # inspect; this pre-syncs more than this album
bob albums sync
```

Expect:

- 0 seeds on `sase_blog_zettel.md` and on `tracks/status/seed.md`
- Intro track: Teach to Learn Quote numbered, Fold, cue line matching `placement`
- Not-ready track: SASE v2 Rewrite nested under AI Slop as 2.3, after Mentors
- Check still 0 errors. The INFO about other beats missing `placement` is unchanged.

Then mark `sase_blog_v1_draft#^triage-seed-records` done. Do not mark
`^v1-why-sase-not-ready` or `^define-master-factory` done: those sittings still have to
*speak* the sentences this triage only budgets.

Do not run `bob vault-sync` unless Bryan asked. Do not create a SASE plan bead; this is
vault editorial work, not a `sase plan`.

## What this pass must not do

- Hand-edit `sase_blog_zettel/*.md`. The writer is `bob records update`.
- Set `status=fold` or `status=anchor` (stale playbook keys).
- Type `order:` into frontmatter.
- Invent an intro anchor to give the quote a `host`.
- Mark either card `placed`.
- Put a rewrite promise in the Too Complex beat.
- Quote Burkeman until `bob ref create` has the line and the wording is checked (the
  same rule the factory-definition cue already uses for *The Master Algorithm*).
- Touch the other 14 beats that `bob records check` reports as missing `placement`.

## Sources

Live vault, 2026-12-14:

- `sase_blog_v1_draft.md` · `^triage-seed-records`, `^we-teach-best`,
  `^not-ready-rewrite-record`, `^v1-why-sase-not-ready`, `^define-master-factory`
- `sase_blog_zettel.md` album schema and generated index
- `sase_blog_zettel/teach_to_learn_quote.md`, `sase_blog_zettel/sase_v2_rewrite.md`
- Intro and not_ready neighbors: `inspired_by_the_sase_paper`,
  `swes_build_the_software_factory`, `sase_is_too_complex`, `delete_stuff`, `ai_slop`,
  `fighting_slop`, `mentors`
- `sase_blog_contents.md` preamble (no Bach quote; section 4 still TODO)
- `sase_blog_zettel/tracks/section/intro.md`, `…/not_ready.md`, `tracks/status/seed.md`
- `book_four_thousand_weeks.md` (intro finished 2026-12-11; ch-01 still Todo)
- `ref/notes/sase_blog_zettel_section_not_ready_261214.md` (Delete Stuff highlight)

Commands:

- `bob records show zettel`, `bob records check sase_blog_zettel`
- `bob records update … -d -f json` on both stems (planned, `warnings: []`)
- `bob records reorder … -d` on both stems (refused with `order_move_no_role` until
  `role` is set, which is the intended sequence)

Prior research (opened research checkout; `sase artifact read` reported these files
missing from the artifact index, so they were read from the checkout):

- `202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook.md`
- `sase_blog_zettel_rec_note_pass` (writer facts for `-n` nested children)

External:

- Richard Bach, *Illusions* (1977), via Wikiquote: "You teach best what you most need
  to learn."
- Peter Attia, *The Drive* #265 with Oliver Burkeman (2023-08-07): Burkeman uses the
  Bach line in *Four Thousand Weeks*.

Library check: 1 of 4 title candidates already in the library (0 finished). *Four
Thousand Weeks* is started. Bach's *Illusions*, the quote as a title, and *The Master
Algorithm* were `not_found` in `ref/`.
