---
tier: tale
title: Triage the two remaining SASE blog seed records
goal: Give both seed records a validated placement, role, lifecycle status, order, and signed editorial note.
size: small
---

# Triage the two remaining SASE blog seeds: independent cdx research and proposed plan

Researcher: cdx (`research.9a.cdx`). Observed: 2026-12-14. Target: `sase_blog_v1_draft.md#^triage-seed-records` in the Bob vault.

This is an independent contribution for the swarm lead to synthesize. No peer report, peer transcript, or peer findings were consulted. No vault changes were applied. The implementation plan below is a proposal for the lead, not a separately launched implementation.

## Recommendation

Triage both remaining seeds as **folds**, with `status: to_write`:

| Record | Section | Host | Relative position | Purpose |
| --- | --- | --- | --- | --- |
| `teach_to_learn_quote` | `intro` | Intentionally absent | After `swes_build_the_software_factory` | Close the opening with a short statement about learning through explanation; credit Bach through Burkeman. |
| `sase_v2_rewrite` | `not_ready` | `[[sase_blog_zettel/ai_slop]]` | After `mentors` | End the slop discussion with the author's tentative thought about starting over, without announcing a rewrite. |

The expected implementation is a **small tale**: two record updates, Bob-managed ordering, and one signed, visible note bullet per updated record. No new anchor, album schema change, software change, or article rewrite is needed.

## What the task actually asks

The task says to select a placement and anchor/fold status for each seed, set all necessary frontmatter fields, and add an excellent note bullet to every updated record. Under the current schema, anchor/fold belongs in **`role`**, not `status`. A wanted idea whose prose is missing becomes `to_write`.

The live album contains 76 records: 2 seed, 66 to_write, 5 placed, and 3 cut. Its two seeds are exactly the two records above. Both already have `parent`, `type`, `title`, `created`, `claim`, and `section`; both lack `role`, `host`, `placement`, and `order`.

Three pieces of local evidence settle the main choices:

1. The quote record's 2026-12-11 note explicitly asks for credit to `[[book_four_thousand_weeks#^ch-01]]`.
2. The rewrite record's 2026-12-14 note explicitly says its phrase “legacy cruft” refers to `[[sase_blog_zettel/ai_slop|AI Slop]]`.
3. The current article contains neither seed's proposed prose. The intro has two substantive paragraphs and footnote TODOs; “Why SASE falls short of the master factory” is still TODO. A previously completed quote-insertion task does not demonstrate current coverage.

For the third finding, I read the article's kept version `2026-12-14_1124--c2e5f9a402d0` and compared it with live text using `bob prose diff sase_blog_contents -f json`. Every section was reported unchanged. This avoids treating an older reading copy or a completed task as the current article.

## Governing project decisions

These Bob decisions were read through `sase memory read` from the opened bob-cli checkout:

- **`decisions:placement-facts-live-on-the-record`**: role, host, cue, and order live on each record; status is independent. Bob manages order, using relative moves. Do not recreate the retired arrow lists in the article.
- **`decisions:prose-albums-bind-one-authored-note`**: the album points to the authored article; Bob's placement operations do not write into it. Coverage is not inferred automatically.
- **`decisions:prose-notes-are-owned-prose`**: the article remains author-owned writing.

The SASE decision **`decisions:corpus-before-mechanism`** supports the existing Delete Stuff evidence: speculative recall machinery was removed when no corpus justified it. It does not establish that a whole-project rewrite is superior. Failure-triage decisions govern a different subsystem and impose no editorial classification here.

`docs/records.md` in bob-cli adds two important contracts: `placement` is one line of at most 140 characters, and a hostless fold is valid when its section has no active anchor. The intro currently meets that exception. Inventing an intro anchor or linking the quote to the article through `host` would be unnecessary and, in the latter case, invalid.

## 1. Teach to Learn Quote

### Editorial decision

Use a hostless intro fold, after the factory-definition fold and just before “What is SASE?”. It earns one or two sentences, not a new 100–300-word beat. The personal opening already explains the author's motivation; a brief statement of learning can close it without delaying the essay again.

The two existing intro records are hostless folds: `inspired_by_the_sase_paper` at order 10 and `swes_build_the_software_factory` at order 20. The new fold fits after them. The future writer still owns the exact transition, and the existing task to add the factory definitions remains separate.

### Attribution research

The current claim uses a **We/we** version and mismatched closing punctuation. Public reproductions of Burkeman's chapter use **You/you**. [Melanie Richards's book highlights](https://highlights.melanie-richards.com/book/four-thousand-weeks/) locate that wording on page 33, and [an independent chapter-one reading note](https://www.justing.net/notes/2023/06/02/notes-from-four-thousand-weeks.html) agrees. These are secondary transcriptions, not an inspected original edition of Bach. Goodreads carries multiple variants and explicitly says community quotations are unverified; it cannot settle the original wording.

Recommend the wording below for consistency with the source Bryan actually named, with a short eventual footnote crediting **Richard Bach, quoted by Oliver Burkeman in Four Thousand Weeks, chapter 1**. Confirm against Bryan's edition before publishing; do not invent an Illusions page number or claim that this research verified Bach's original printing. Page 33 is an edition-dependent locator, not a required citation in the blog.

Bob confirms that Four Thousand Weeks is already in the library, started on 2026-12-10, with no synced highlights or comments. The album note supplies Bryan's explicit credit preference; the library state should not be represented as a finished reading.

### Exact field proposal

| Field | Proposed value |
| --- | --- |
| `status` | `to_write` |
| `section` | `intro` |
| `role` | `fold` |
| `host` | Absent; retain the supported intro exception. |
| `claim` | I do not claim to be an expert on these topics; as Richard Bach put it, “You teach best what you most need to learn.” |
| `placement` | Close the intro after the factory definitions with one learning-in-public sentence; credit Bach via Burkeman. |
| `order` | Move after `swes_build_the_software_factory`; the dry run produced 30. Do not hand-set 30. |

Preserve the identity fields and existing note. The claim edit repairs punctuation, aligns the quote with Burkeman's reproduced wording, and lightly shortens the surrounding disclaimer.

### Exact new note bullet

Pass this text as one `bob records update ... -n` argument. Let Bob add its timestamp and agent signature; do not manually supply either, and do not add `#hide`.

> 📎 Fold · Intro, its last 1–2 sentences before “What is SASE?” — Let the personal opening and factory definitions do their work first, then say that explaining SASE is part of learning how to build it. Use the Bach line once, with the wording in the claim; credit Richard Bach and add a short footnote saying you encountered it in Oliver Burkeman’s Four Thousand Weeks, chapter 1 ([[book_four_thousand_weeks#^ch-01]]). This is a modest statement of purpose, not another paragraph of apologies or a claim that teaching proves expertise. Keep it hostless while the intro has no anchor. It remains to_write because the current draft does not contain the quote.

## 2. SASE v2 Rewrite

### Editorial decision

Use a fold under **AI Slop**, after its existing folds `fighting_slop` and `mentors`. Keep it to one to three sentences at the end of that beat, retaining the existing approximate 200–280-word budget for the beat as a whole rather than adding a separate rewrite essay.

“SASE is Too Complex” is a plausible thematic alternative, but the author's explicit note points to AI Slop. That is the stronger evidence. It also preserves the complexity beat's existing ending: Delete Stuff describes deletions already made. An uncertain rewrite thought should not displace that concrete ending.

The new fold supplies a personal consequence of the accumulated failures. It must not claim a rewrite has been decided, that it will be cheaper, or that a new codebase will automatically solve feature growth. Keep the current tentative claim unchanged. The sample wording in the note is proposed author-facing language, not evidence that Bryan has already made additional decisions.

### Supporting research and its limits

[Joel Spolsky's 2000 rewrite essay](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/) argues that mature code contains hard-won bug fixes and behavior that wholesale replacement can lose. Its commercial-product examples are a useful objection, not a verdict on a solo experimental project.

[Martin Fowler's Strangler Fig discussion](https://martinfowler.com/bliki/StranglerFigApplication.html) gives a credible alternative: replace parts gradually, establish desired outcomes, and change the practices that produced the old system. That supports a crucial distinction for this fold: contemplating a smaller second system is understandable; promising that fresh code fixes the underlying selection policy is not justified.

Neither source compares SASE rewrite costs with cleanup costs. This research did not perform such an architecture or economics study, and the task does not need one. The article can honestly report the author's present doubt without deciding the engineering strategy. Keep these sources in research notes unless a later prose draft needs a citation; the fold should not become a detour through rewrite literature.

### Exact field proposal

| Field | Proposed value |
| --- | --- |
| `status` | `to_write` |
| `section` | `not_ready` |
| `role` | `fold` |
| `host` | `[[sase_blog_zettel/ai_slop]]` |
| `claim` | Preserve the existing tentative claim verbatim. |
| `placement` | After the AI Slop examples and responses, admit a smaller rewrite is tempting; keep it tentative, without a v2 promise. |
| `order` | Move after `mentors`; the dry run produced 30. Do not hand-set 30. |

### Exact new note bullet

Append this as one signed, visible bullet through Bob, retaining the author's existing “legacy cruft” note:

> 📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Final 1–3 sentences after the examples and existing responses — Your “legacy cruft” note points here. Say: “I’m starting to think a smaller SASE, rebuilt around the parts I actually use, might be easier to understand than this one. I haven’t decided whether starting over would be worth losing the lessons buried in the existing code.” Keep the thought personal and provisional: new code will not fix the missing policy for saying no to features. This adds the uncomfortable possibility left after the slop examples; it does not announce v2, promise a schedule, or repeat Delete Stuff’s evidence. Leave the claim’s uncertainty intact and keep the whole AI Slop beat near its existing length.

## Implementation plan for the lead

### Scope and prerequisites

Implement after the lead reconciles the independent research. The planned authored mutations are confined to these two existing records. Bob may regenerate album indexes or navigation as part of its normal write transaction. Leave all unrelated records and the authored article unchanged. There are no memory-note edits, code changes, new anchors, reading captures, or migrations in this plan.

Before applying, refresh the seed inventory with `bob prose cues sase_blog_contents -f json` and read both records with `bob records show zettel STEM -f json`. Recheck the article for coverage if it has changed. Additional seeds captured after this report need fresh triage; do not silently treat this report's count as permanent. If either target has already been triaged, compare its live fields and notes instead of overwriting it or appending a duplicate bullet.

### Step 1: Prepare one guarded field-and-order transaction

Create a local JSON envelope with `schema_version: 1`, `expect_records`, and `ops`. Obtain fresh fingerprints through `bob records show`, including both seeds and the records whose structure or order the proposal relies on:

- `inspired_by_the_sase_paper`
- `swes_build_the_software_factory`
- `ai_slop`
- `fighting_slop`
- `mentors`

For each field to change in the tables above, add one `field.set` operation with that seed's `stem`, the field name, and its typed value. The quote's host is already absent; do not give it an empty string or an article link. Leave the rewrite claim and both records' identity fields untouched. Add these operations last:

```json
[
  {"op": "order.move", "stem": "teach_to_learn_quote", "after": "swes_build_the_software_factory"},
  {"op": "order.move", "stem": "sase_v2_rewrite", "after": "mentors"}
]
```

Bob resolves the field changes before the relative moves, so activation, host assignment, and ordering can happen in the same transaction. Guarding an unchanged host or neighbor is supported. Preserve the inverse envelope returned by the write for recovery.

### Step 2: Preview, then apply the fields

```sh
bob records update zettel -i triage_seed_fields.json -d -f json
bob records update zettel -i triage_seed_fields.json -f json
```

Inspect the preview before applying. Expect exactly the intended two record edits, a hostless quote in Intro, and the rewrite nested under AI Slop. A stale fingerprint is a reason to re-read and reconcile, not to force a write. Use the user's existing authorization for implementation once the lead's plan is approved; this research report itself performs only the preview.

### Step 3: Add the two notes through the signed writer

Use `bob records update zettel teach_to_learn_quote -n <exact quote-note text>` and the equivalent command for `sase_v2_rewrite`, passing each note as one safely quoted argument. Preview with `-d` first. Prefer structured subprocess argument lists over hand-escaping prose into a shell.

The guarded envelope API currently supports field operations and relative order moves; it does not accept note append operations and cannot be combined with `--note`. Therefore the field transaction and the two note writes are separate operations. Read back after each write. If interrupted, resume only the missing note rather than replaying both. A fields-only result is incomplete for this task.

### Step 4: Verify completion

1. `bob records check zettel -f json`: no new errors or warnings.
2. `bob prose cues sase_blog_contents -f json`: both targets appear once in the intended places, no target remains seed, and no host/section attention item is introduced.
3. Read both records and confirm the actual fields, Bob-managed order, preserved old notes, and exactly one new visible signed bullet each.
4. Confirm `sase_blog_contents.md` is unchanged by these record operations, using `bob prose diff` against the same pre-implementation version. The article can still lack the prose: that is exactly why the records are `to_write`.
5. Only then treat `^triage-seed-records` as implemented. Do not mark the overall v1 draft complete or change the separate section-writing tasks.

With the observed inventory unchanged, the expected result is 76 total records, **0 seed / 68 to_write / 5 placed / 3 cut**, and 73 active beats. No new anchor is introduced.

## Verification already performed

- The proposal passed `sase plan validate` as a small tale with zero warnings. It is not submitted separately because this is a research-swarm contribution for lead synthesis.

- Installed Bob: `0.9.0+24.g2f5437d`; opened bob-cli source revision: `2f5437d2fa51433c25cc7135e6a34cecea8f7f19`.
- Baseline `bob records check zettel -f json`: **0 errors, 0 warnings**. There is one existing informational finding: 14 of 71 active beats lack placement text. Those other beats are outside this task.
- Both individual field-plus-note dry runs exited 0, returned no warnings, showed the expected signed bullet, and left the vault untouched.
- One combined, fingerprint-guarded field-and-order dry run returned **`ok: true`, `dry_run: true`, `error: null`, `warnings: []`**, with two edited records, 73 active / 5 placed, and no attention items.
- The preview preserved the complexity beat's two folds and produced the following groups:

```text
Intro (hostless folds):
  10 inspired_by_the_sase_paper
  20 swes_build_the_software_factory
  30 teach_to_learn_quote

AI Slop folds:
  10 fighting_slop
  20 mentors
  30 sase_v2_rewrite
```

No code tests are warranted for this proposed content-only operation. The meaningful checks are Bob's schema/structure validation, exact note previews, and prose preservation.

## Source ledger and limitations

Local sources were read through Bob's commands, not by scanning other researchers' outputs:

- Task: `sase_blog_v1_draft.md#^triage-seed-records`, queried through `bob query`; its immediate child specifies frontmatter and a new note bullet.
- Album schema: `bob records show sase_blog_zettel`.
- Seed inventory and neighboring placements: `bob prose cues sase_blog_contents -f json`.
- Target records: `bob records show zettel teach_to_learn_quote -f json` and `bob records show zettel sase_v2_rewrite -f json`; their note bullets were read with targeted Dataview queries.
- Neighboring record notes: `inspired_by_the_sase_paper`, `swes_build_the_software_factory`, `sase_is_too_complex`, `delete_stuff`, and `ai_slop`. These are shared input material, including earlier unrelated editorial history, not this swarm's reports.
- Article: `bob prose snapshots sase_blog_contents --print 2026-12-14_1124--c2e5f9a402d0`, checked against live with `bob prose diff`.
- Book provenance: `bob ref show ref/books/four_thousand_weeks.md -c -f markdown` and the target record's explicit credit note.
- Bob contract: opened bob-cli `docs/records.md`, especially “Beat fields”, “Writing beats”, “Story order”, and “Updating several records at once”; relevant decisions are cited above.
- External support: the linked Burkeman transcriptions, Spolsky's rewrite essay, and Fowler's incremental replacement account. No original Bach edition or SASE rewrite cost comparison was verified.

Dataview emitted unrelated ambiguous-link warnings for other vault names; the target records resolved unambiguously through `bob records show`. No report from this swarm was opened. This report preserves the source records as observed, proposes concrete changes, and leaves the final synthesis to the lead.

The source checks are supporting citations, not a new reading assignment. Four Thousand Weeks was confirmed as started; the other three checked items were absent from the `ref/` index, which does not prove they have never been read.

Library check: 1 of 4 candidates already in your library (0 finished).
