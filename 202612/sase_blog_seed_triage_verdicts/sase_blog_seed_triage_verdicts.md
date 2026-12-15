# Triage the last two SASE blog seeds: both fold, one claim needs its quote fixed

> **Research query:** Work the `^triage-seed-records` task in `~/bob/sase_blog_v1_draft.md`:
> do the supporting research, then plan the appropriate changes.

![Infographic summarizing the triage verdicts for the last two SASE blog seed records](sase_blog_seed_triage_verdicts_infographic.png)

## Bottom line

**Verdict: build.** Implement the triage now, as a small content-only pass through the `bob` CLI. No code,
schema, article-prose, or memory changes are needed. All five researchers and the lead's
own live-vault check agree on the core: exactly **two** of the album's 76 records are
still `seed`, and both should become **📎 folds** with `status: to_write`. Dry runs of the
[exact writes](#implementation-plan) were verified independently by three researchers (and once end-to-end on a
throwaway vault copy by cld) with zero errors and zero warnings.

| | [`teach_to_learn_quote`](#seed-1-hostless-fold-last-in-the-intro) | [`sase_v2_rewrite`](#seed-2-fold-under-ai-slop-after-mentors) |
| --- | --- | --- |
| **status** | `to_write` | `to_write` |
| **section** | `intro` (unchanged) | `not_ready` (unchanged) |
| **role** | `fold` | `fold` |
| **host** | **leave unset** ([intro-frame exception](#schema-contract)) | `[[sase_blog_zettel/ai_slop]]` |
| **claim** | **fix the quote**: "We teach best what we most need to learn." → "You teach best what you most need to learn." (and match the quote marks) | keep verbatim |
| **placement** | `close the intro on curiosity, not authority: no expert pose, just learning in public` | `close the slop beat honestly: starting clean may beat digging out a year of slop, without promising v2` |
| **order** | last in intro — `bob records reorder zettel teach_to_learn_quote --after swes_build_the_software_factory` (bob writes 30) | last under AI Slop — `bob records reorder zettel sase_v2_rewrite --after mentors` (bob writes 30) |
| **new note** | the cue card in "[Card 1](#card-1)" below, via `-n` | the cue card in "[Card 2](#card-2)" below, via `-n` |

Expected end state: 76 records · **0 seed** · 68 to_write · 5 placed · 3 cut;
`bob records check zettel` still 0 errors / 0 warnings (the pre-existing INFO about 14
other beats missing `placement` is out of scope); intro track shows 3 hostless folds;
not_ready track shows SASE v2 Rewrite nested under AI Slop after Mentors.

## Seed 1 hostless fold last in the intro

Record: `teach_to_learn_quote`.

**Agreed by all five:** fold, `to_write`, hostless, in `intro`. A borrowed aphorism plus
a disclaimer fails the playbook's anchor tests (no episode, no pushback needing
paragraphs, nothing leans on it), and the intro deliberately has [no anchor to host it](#schema-contract).
`later`/`cut` would re-litigate the done `^we-teach-best` task (2026-12-11) that put the
line in the intro.

**Disputed — position. Resolved: last (order 30), after
`swes_build_the_software_factory`.** grk and mus wanted it first (humility before the
definitions); cdx, cld, and gem wanted it last. Last wins on the text itself, verified
against the live preamble:

1. The claim says "the topics discussed in this post" — meaningless until the intro has
   named the topics. The namesake note (order 10) and the factory definitions (order 20,
   still owed by `^define-master-factory`) do that naming.
2. The preamble opens on pride ("it may have just been my pride…"). Opening instead
   with "I'm not an expert" blunts the hook and reads defensive; closing with it
   balances the pride paragraph and hands cleanly into "What is SASE?".

**Disputed — fix the claim's quote? Resolved: yes, "We" → "You", with a verify-on-publish
flag.** cdx, cld, and gem said fix; grk and mus said keep until the book is in hand. The
lead's own check settles it in favor of fixing:
[The quote-correction diagram](#figure-quote-correction-and-verification) separates the
Keep-capture drift and four unanimous Burkeman transcriptions that favor "You" from the Bach
wording variants and uncertain location that keep the verify-on-publish flag.

<div id="figure-quote-correction-and-verification">

```mermaid
---
title: "Why fix Bach's quote and still verify it?"
accTitle: "Quote correction evidence and remaining uncertainty"
accDescr: "Capture drift and four Burkeman transcriptions support the proposed We-to-You correction. Variant Bach wording and uncertain Burkeman location support checking the Audible edition before publication. All incoming evidence contributes to its recommendation."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 190
---
flowchart TD
  subgraph FIXNOW["Proposed correction now — both reasons support it"]
    KEEP["`**Google Keep capture**<br/>Unsourced wording drift`"]
    READERS["`**Four Burkeman transcriptions**<br/>All use You`"]
    FIX["`**Proposed claim fix**<br/>We becomes You`"]
    KEEP -.->|"supports correction"| FIX
    READERS -.->|"supports wording"| FIX
  end
  subgraph CHECKLATER["Publication check — both uncertainties remain"]
    BACH["`**Bach secondary sources**<br/>We and You variants`"]
    PLACE["`**Burkeman location**<br/>Introduction or chapter 1?`"]
    VERIFY["`**Verify on publish**<br/>Check the Audible edition`"]
    BACH -.->|"check wording"| VERIFY
    PLACE -.->|"check location"| VERIFY
  end
  FIXNOW ~~~ CHECKLATER
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class KEEP,READERS focus
  class BACH,PLACE decision
  class FIX,VERIFY outcome
  class FIX,VERIFY proposed
  style FIXNOW fill:none,stroke:#3B78C2
  style CHECKLATER fill:none,stroke:#C77C02
```

_Correct “We” to “You” now; verify wording and location against Burkeman’s Audible edition before publication._

</div>

- The "We" variant traces to Bryan's own Google Keep capture ("We teach best what we
  most seek to learn"), which already drifted once ("seek" → "need" was fixed when the
  zettel was created). It is memory drift, not a sourced wording.
- Bryan's credit chain is **Burkeman**, not a Bach edition: his note says credit
  `[[book_four_thousand_weeks#^ch-01]]`. Every located transcription of Burkeman's
  sentence (four independent readers' notes, ~p. 33: melanie-richards.com,
  planspace.org, chengnie.com, justing.net) is unanimous: *"I wrote this book for
  myself, as much as for anyone else, putting my faith in the words of the author
  Richard Bach: 'You teach best what you most need to learn.'"*
- Bach's own *Illusions* (1977) wording is less settled across secondary sources
  (Wikiquote/AZQuotes/BrainyQuote: "You…"; Goodreads' unverified community quote: "We…";
  one loose transcription drops "most") — which is exactly why the footnote should cite
  the chain (Bach, quoted by Burkeman) rather than claim an inspected Bach edition, and
  why the card keeps a `[VERIFY on publish]`. Bryan has the Audible edition (started
  2026-12-10; Introduction finished 2026-12-11, ch-01 still open), so he can confirm by
  ear. Do not invent a page or chapter number: sources disagree on whether the line ends
  the Introduction or opens chapter 1.
- Independent of wording, the current claim pairs a curly opening quote with a straight
  closing quote; it needs an edit anyway.

**Suggest, don't apply (cld):** "not an expert on **any** of the topics" arguably
undercuts the Conclusion's ask for an introduction to a company that needs help building
a software factory. The card carries the narrowing suggestion; the claim edit itself
changes only the quote and its marks, preserving Bryan's voice.

### Card 1

New note for `teach_to_learn_quote` (one `-n` argument; bob adds date + signature):

```text
📎 Fold → intro frame of [[sase_blog_contents]] · the intro's last 1–2 sentences, right before What is SASE? · no host, because the intro has no anchor — **Job:** close the intro on curiosity, not authority: no expert pose, just learning in public.
  - **Say:** after the pride paragraph and the namesake + factory definitions, one plain disclaimer of expertise, then the Bach line once: "You teach best what you most need to learn." Keep it last — "the topics discussed in this post" only means something once the intro has named them.
  - **Claim fixed:** "We teach best what we most need to learn" → "You teach best what you most need to learn" (and matched the quote marks). The "We" came from your Keep capture, which had already drifted once ("seek" → "need"); every transcription of Burkeman's reproduction reads "You … most need".
  - **Credit:** one footnote with the chain — Richard Bach, _Illusions: The Adventures of a Reluctant Messiah_ (1977), quoted by Oliver Burkeman in [[book_four_thousand_weeks#^ch-01|Four Thousand Weeks]] (your 2026-12-11 note). Don't echo Burkeman's own setup line ("I wrote this book for myself…") without crediting it.
  - **Consider:** narrowing "any of the topics" to building software factories — the Conclusion asks for an introduction to a company that needs help building one, and a blanket disclaimer weakens that ask. Your call; the claim otherwise keeps your wording.
  - **Skip:** a second confession (the pride paragraph has one), summarizing Burkeman, and "SASE isn't ready" ([[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] owns it).
  - **Alt:** the opening bridge of [[sase_blog_zettel/sase_is_a_meta_harness|SASE Is a Meta-Harness]] if the intro overflows once the factory definitions land; Cut before forcing it.
  - **[VERIFY on publish]:** exact wording and location against your Audible edition — sources disagree whether Burkeman's line ends the Introduction or opens ch. 1, and Goodreads carries a "We" variant for _Illusions_, though Burkeman transcriptions are unanimous on "You".
```

## Seed 2 fold under AI Slop after Mentors

Record: `sase_v2_rewrite`.

**Agreed by all five:** fold, `to_write`, in `not_ready`, claim kept verbatim (the
hedge "I think it might" is the honesty; do not harden it). Anchor fails the playbook
bar — at most one of four tests passes ("a skeptic would push back"), nothing folds into
it, the section's two-beat spine (diagnosis → evidence) is already cued, and the album
sits at 20 anchors against a 15–20 budget.

**Disputed — host. Resolved: `ai_slop`, ordered after `mentors`.** mus alone argued for
`sase_is_too_complex` after `delete_stuff` ("the extreme answer to 'so what now?'").
Four researchers chose `ai_slop`, and the live vault supports them twice over:

1. Bryan's own 2026-12-14 note on the record says "legacy cruft" **means AI Slop**. The
   reader needs the four slop kinds before the verdict makes sense.
2. `delete_stuff`'s live placement cue (verified in frontmatter) is "end the complexity
   beat on something you already did, **not a promise**" — a line Bryan highlighted on
   2026-12-14. Parking a tempting-rewrite thought right after it fights a cue Bryan
   has already accepted.

Within AI Slop, it lands **after** `mentors` (currently the section's last fold), so the
verdict arrives after all four slop exhibits and ends the section — and tees up §5,
which already says SASE's purpose is "building the next SASE".

**Guardrails (strong cross-report agreement, all grounded in live records):**

- **No roadmap, date, or "v2" in prose.** The Conclusion's `out_of_tokens` (placed) says
  time/money/tokens are running out and SASE is not being wound down; "shape v2" was
  explicitly cut from that record on 2026-12-11 because it implied a roadmap the time
  budget contradicts. The record's *title* may keep "v2"; the prose should not.
- **No claim SASE was ever rewritten before.** Bryan's 2026-12-12 comment: "SASE has
  never built a v2 of itself from scratch."
- **Say "all of this slop", not "legacy cruft".** Inside the AI Slop beat, "cruft" names
  only one of the four kinds (backward-compatibility cruft); Bryan's note says the claim
  means all of it.
- **Keep it a belief with a catch, not a prescription.** The strongest objection (cld,
  gem) is that a rewrite fixes the code, not the missing policy for saying no to
  features — without that sentence the post blames a habit and prescribes a rewrite.
  Spolsky's "never rewrite from scratch" deserves one disarming clause at most: half his
  case (handing the market to competitors) barely applies at ~1 user; the other half
  (bug fixes buried in old code) still does.
- **Optional receipts, not for the card:** cld measured sase-repo Python churn
  (≈5.5M lines added / 2.0M deleted since 2026-02; monthly size monotonically growing;
  the two celebrated deletions ≈1% of today's Python). Keep these in research notes; a
  1–3 sentence fold has no room, the numbers are move-inflated, and every number in the
  post already carries its own `[VERIFY on publish]`.

### Card 2

New note for `sase_v2_rewrite` (one `-n` argument; bob adds date + signature):

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, the closing 1–3 sentences after Mentors — **Job:** close the slop beat honestly: starting clean may beat digging out a year of slop, without promising v2.
  - **Say:** step back from the four slop kinds and the unused 10K-line Mentors subsystem: at this point, starting over with what you've learned might yield better results than digging all of this slop out. Say "all of this slop", not "legacy cruft" — your 2026-12-14 note says cruft here means [[sase_blog_zettel/ai_slop|AI Slop]], and "cruft" alone names only one of the four kinds.
  - **What readers can steal:** a rewrite fixes the code, not the missing policy for saying no to features — without one, the next SASE grows the same slop. Saying this first disarms the obvious objection.
  - **Expect the objection:** Joel Spolsky's "never rewrite from scratch". Half his case is the market you'd hand to competitors, and you have ~1 user; the other half — bug fixes buried in old code — still counts. One clause is plenty.
  - **Skip:** "v2", a date, or a roadmap ([[sase_blog_zettel/out_of_tokens|Out of Tokens]] owns "not winding down", and "shape v2" was already cut from it), any promise to clean up ([[sase_blog_zettel/delete_stuff|Delete Stuff]] owns "already did, not a promise"), any hint SASE was rewritten before (your 2026-12-12 comment: it never has been), and re-arguing the Rust core split.
  - **Hands into:** What's left for Software Engineers? ("SASE's purpose is to build the next SASE") — this fold is the one place the post tees that up.
  - **Alt:** ⚓ a third not-ready anchor if a whole-read later needs a closer — rejected now (only one of the four anchor tests clearly passes, and the album already has 20 anchors against a 15–20 budget). Cut if ending on Mentors' warning reads sharper aloud.
  - **Needed by:** [[sase_blog_v1_draft#^v1-why-sase-not-ready]]. After this lands, Mentors is penultimate, not the section closer.
```

## Companion alignment on AI Slop and Mentors

Records: `ai_slop` and `mentors` (recommended: yes).

cld said leave them alone; grk and gem said refresh them. **Refresh them.** The lead
verified both live cards: `ai_slop`'s visible 2026-12-13 card says "Carries: Fighting
Slop, Mentors … ~200–280 words with both folds", and `mentors`' says it is "the 2–3
sentences that **end the section**". Both become false the moment the rewrite fold
lands, and these track pages are the teleprompter Bryan reads next for
`^v1-why-sase-not-ready`. The album also has a consistent, lead-verified precedent: each
superseding cue card is appended via `-n` and the superseded card's root line gets a
trailing ` #hide` (the 2026-12-12 cards were hidden when the 2026-12-13 cards landed;
even Bryan's own 2026-12-04 category note on `ai_slop` is hidden). Use gem's two
drop-in replacement cards (in `sase_blog_seed_triage_verdicts__gem.md`, "Drop-in
Companion Cards"), which are minimal diffs of the current 2026-12-13 cards:
`ai_slop` adds SASE v2 Rewrite to Carries and bumps length to ~220–300 words with all
three folds; `mentors` reslots itself as "the final slop exhibit, right before SASE v2
Rewrite closes the section".

If the implementer is strictly scoped to the two seed records, skipping this step still
passes every check — but the not_ready teleprompter will lie until
`^v1-why-sase-not-ready` rewrites those cues.

## Schema contract

Settled; trust `role`, not the stale playbook `status` values.

From the live album schema and bob-cli `docs/records.md`, confirmed by all five reports:

- `status` ladder is `seed → to_write → placed`, with `later`/`cut` parking a card
  outside v1. The task phrase "anchor/fold **status**" is satisfied by the **`role`**
  field (`anchor` | `fold`) — the 2026-12 playbook's `status=fold` idiom predates the
  split and now fails with `record_invalid_value`.
- `host` must point to an active **anchor in the same section**. A hostless fold is
  valid only in a section with no active anchor — the intro is exactly that (both
  existing intro cards, `inspired_by_the_sase_paper` order 10 and
  `swes_build_the_software_factory` order 20, are hostless folds). cld verified the two
  wrong alternatives fail: hosting on another fold is refused ("isn't an anchor"), and
  promoting the quote to anchor makes the other two intro folds warn "fold with no host".
- `placement` is one line, at most 140 characters (both proposed values fit: 85 and
  103 chars).
- `order` is bob-managed: never `-s order=` or hand-typed frontmatter; use
  `bob records reorder … --after <sibling>`. Reorder refuses with `order_move_no_role`
  until `role` is set, so update first, reorder second.
- Notes are appended only through `bob records update -n` (obsidian memory: bob stamps
  the date and signs the agent; never hand-type either, never `#hide` the new card).
  Multi-line `-n` with two-space-indented `- ` children renders correctly (verified by
  grk and gem).
- Do not re-add `→ [[…]]` link lines to `sase_blog_contents.md`: the retired-arrow
  migration made beat fields the sole source of story order.

## Live state verified by the lead

_2026-12-14, after all five reports._

- Both records are still `seed` with empty `role`/`host`/`placement`/`order`
  (`bob records show zettel <stem> -f json`). Each carries exactly one author note:
  the quote record's 2026-12-11 "Give credit to `[[book_four_thousand_weeks#^ch-01]]`"
  and the rewrite record's 2026-12-14 ""legacy cruft" is a reference to
  `[[sase_blog_zettel/ai_slop|AI Slop]]`".
- `bob records check zettel -f json`: 0 errors, 0 warnings, 1 pre-existing INFO
  (`album_prose_placement_missing`, 14 of 71 beats — out of scope).
- The task `^triage-seed-records` is `[/]` in-progress in `sase_blog_v1_draft.md` with a
  2026-12-14 18:32 "apollo research" work-log line. Done tasks in that file use
  `- [x] … [completion:: YYYY-MM-DD]`.
- The article's intro preamble still lacks the Bach quote (pride paragraph +
  meta-harness paragraph with TODO footnotes), and sections 1–4 are `TODO` — so both
  records are `to_write`, not `placed`.
- Record **fingerprints have changed** since gem's snapshot (content is unchanged;
  likely regenerated nav lines). Implementers using guarded envelopes must fetch fresh
  fingerprints at apply time, and any implementer must re-run the [preflight](#implementation-plan) below —
  the vault is live and changed under researchers mid-swarm.

## Implementation plan

All writes through the `bob` CLI from `~/bob` (any cwd works); never hand-edit record
frontmatter or track pages; never `git push` the vault (`bob-vault-sync.service` owns
sync). Preview **every** mutating command with `-d` first and inspect the diff.

1. **Preflight (read-only).** `bob records check zettel -f json`;
   `bob records show zettel teach_to_learn_quote -f json` and
   `… sase_v2_rewrite -f json`. Both must still be `seed` with empty
   `role`/`placement`; if another agent or Bryan already triaged one, or new notes
   landed, reconcile instead of stacking a duplicate cue. Re-check that
   `sase_blog_contents.md` still lacks the quote (keeps `to_write` honest).
2. **Update `teach_to_learn_quote`** (fields + claim fix + [Card 1](#card-1) note in one command),
   then reorder:

   ```bash
   bob records update zettel teach_to_learn_quote \
     -s status=to_write \
     -s role=fold \
     -s 'placement=close the intro on curiosity, not authority: no expert pose, just learning in public' \
     -s 'claim=I do not claim to be an expert on any of the topics discussed in this post but, as Richard Bach once wrote, "You teach best what you most need to learn."' \
     -n "$CARD_1"
   bob records reorder zettel teach_to_learn_quote --after swes_build_the_software_factory
   ```

   Leave `host` unset (do not pass an empty string). Pass the card as one argv element
   with embedded newlines (prefer a structured subprocess argument list over shell
   escaping). Dry-run first; require `warnings: []`.
3. **Update `sase_v2_rewrite`**, then reorder:

   ```bash
   bob records update zettel sase_v2_rewrite \
     -s status=to_write \
     -s role=fold \
     -s 'host=[[sase_blog_zettel/ai_slop]]' \
     -s 'placement=close the slop beat honestly: starting clean may beat digging out a year of slop, without promising v2' \
     -n "$CARD_2"
   bob records reorder zettel sase_v2_rewrite --after mentors
   ```

   Reorder refuses (`order_move_no_role`) if run before the update — that ordering is
   intentional. (Alternative mechanics: cdx verified a single guarded `-i` envelope with
   `field.set` + `order.move` ops works for the fields and moves atomically with
   fingerprint guards; notes still need separate `-n` writes either way. Use it if
   atomicity is wanted; fetch fresh fingerprints first.)
4. **Companion alignment (recommended, skippable):** append [gem's drop-in cards](#companion-alignment-on-ai-slop-and-mentors) via
   `bob records update zettel ai_slop -n "$AI_SLOP_CARD"` and
   `… mentors -n "$MENTORS_CARD"` (dry-run first).
5. **Hide superseded notes (follows album precedent; the only raw edits in this pass).**
   Append exactly ` #hide` (lowercase, one leading space) to the end of each root lead
   line, never altering other text: the quote record's 2026-12-11 credit note and the
   rewrite record's 2026-12-14 cruft note (both absorbed verbatim into the new cards);
   plus, only if step 4 ran, the 2026-12-13 23:25 cards on `ai_slop` and `mentors`.
   Children ride along automatically. If the implementing workflow prefers zero raw
   edits, skip this step and leave the old bullets visible — checks still pass.
6. **Sync and verify.**

   ```bash
   bob albums sync -d && bob albums sync
   bob records check zettel -f json      # expect 0 errors, 0 warnings, same 1 INFO
   bob albums check -f json
   bob prose cues sase_blog_contents -f json
   ```

   Expect: 0 seeds (album tally 68 to_write / 5 placed / 3 cut;
   `tracks/status/seed.md` empty); intro track shows Teach to Learn Quote as fold #3
   with its cue line; not_ready track shows SASE v2 Rewrite under AI Slop after Mentors;
   `attention: []`; `sase_blog_contents.md` untouched by this pass.
7. **Close out.** Mark `^triage-seed-records` done in `sase_blog_v1_draft.md`
   (`[/]` → `[x]` plus `[completion:: 2026-12-14]`-style annotation, matching the
   file's done-task convention) only after step 6 passes. Do **not** mark
   `^v1-why-sase-not-ready` or `^define-master-factory` done — those sittings still
   have to write the sentences this triage only budgets. Do not run `bob vault-sync`,
   regenerate PDFs, or create `bob ref` entries unless asked.

## Open questions with recommended defaults

1. **Fix the claim's "We" → "You"?** Default **yes** (3-of-5 majority + [lead
   verification](#figure-quote-correction-and-verification) that "We" is Keep-capture drift and Burkeman transcriptions are
   unanimous), keeping the `[VERIFY on publish]` against the Audible edition.
   Alternative: leave the claim and put the correction only in the card (grk/mus).
2. **Narrow "any of the topics" in the claim?** Default **no** — carry it as the
   **Consider** line in [Card 1](#card-1) and let Bryan decide; it is a voice/positioning call,
   not a factual fix.
3. **Refresh `ai_slop` + `mentors` cue cards ([step 4](#implementation-plan))?** Default **yes** — the
   teleprompter for the very next writing task would otherwise contradict the new fold;
   gem's cards are minimal diffs. Alternative: strict two-record scope (cld).
4. **Hide absorbed/superseded notes (step 5)?** Default **yes**, per the album's
   verified one-visible-card convention and precedent (including Bryan's own absorbed
   notes). Alternative: no raw edits at all; accept two visible bullets per touched
   record.
5. **Who marks `^triage-seed-records` done?** Default: the implementer, after
   verification (grk, gem) — matching the file's existing done-task convention.
   Alternative: leave `[/]` and let Bryan close it (cld).
6. **Mechanics: per-record update+reorder vs guarded envelope?** Default: the simple
   [four-command flow](#implementation-plan) above with `-d` previews (three reports converged on it); the
   cdx envelope is the alternative when atomic fields+order with fingerprint guards is
   preferred.

## Disagreement ledger

How each conflict was resolved:

| Question | Positions | Resolution |
| --- | --- | --- |
| Quote fold's intro position | first (grk, mus) vs last (cdx, cld, gem) | **Last.** The claim's "topics discussed in this post" needs the namesake + factory definitions (orders 10, 20) first; opening on a disclaimer blunts the pride hook. |
| Rewrite fold's host | `sase_is_too_complex` (mus) vs `ai_slop` (cdx, cld, grk, gem) | **`ai_slop`.** Bryan's own note defines "legacy cruft" as AI Slop; `delete_stuff`'s accepted cue ("already did, not a promise") forbids ending the complexity beat on a rewrite thought. |
| Fix "We" → "You" in claim | fix (cdx, cld, gem) vs keep until verified (grk, mus) | **Fix, with VERIFY.** "We" is documented Keep-capture drift; Burkeman (Bryan's named source) is transcribed unanimously as "You"; the claim needs a punctuation edit regardless. |
| Companion card refresh | no (cld) vs yes (grk, gem; cdx/mus silent) | **Yes** (default), because the stale cards would mislead the imminent `^v1-why-sase-not-ready` sitting; skippable under strict scope. |
| Where Burkeman's line sits (Introduction vs ch. 1, p. 33) | gem found sources disagree | **Unresolved by design** — footnote the Bach-via-Burkeman chain without a chapter/page; `[VERIFY on publish]` by ear against the Audible edition. |

## Request and inputs

> **Research request:** Work the `^triage-seed-records` task in `~/bob/sase_blog_v1_draft.md`:
> select a placement and an "anchor"/"fold" status for each 🌱 Seed record in the
> `sase_blog_zettel` album, set every frontmatter field those records need, and add an
> excellent new note bullet to each updated record. Do the supporting research, then plan
> the changes.

**Lead researcher:** `research.9a` lead · 2026-12-14 · Consolidates five independent
reports (cdx, cld, grk, mus, gem, filed beside this report) plus the lead's own
verification against the live vault on 2026-12-14 evening.

## Sources

- **Peer reports** (filed beside this file): `sase_blog_seed_triage_verdicts__{cdx,cld,grk,mus,gem}.md`
  (grk's figure files `sase_blog_triage_seed_records__grk.{mmd,png,svg}` kept their
  original names so grk's image link resolves).
- **Lead's live-vault verification (2026-12-14):** `bob records show zettel
  teach_to_learn_quote|sase_v2_rewrite -f json`; `bob records check zettel -f json`;
  `bob prose cues sase_blog_contents -f json`; direct reads of
  `~/bob/sase_blog_v1_draft.md` (task text, work log, done-task convention),
  `~/bob/sase_blog_contents.md` (preamble; no quote; §1–4 TODO), and the records
  `teach_to_learn_quote`, `sase_v2_rewrite`, `ai_slop`, `mentors`, `delete_stuff`,
  `inspired_by_the_sase_paper`, `swes_build_the_software_factory` (live cue cards,
  `#hide` precedent, placement cues).
- **SASE memory:** `obsidian.md` (signed-note rule, sync ownership) and
  `roster:decisions` (no SASE decision governs blog prose; `corpus-before-mechanism`
  and `rust-core-required` appear only as content inside existing cue cards).
- **External:** Richard Bach, *Illusions* (1977) wording variants via Wikiquote,
  AZQuotes (p. 48 Delta), Goodreads (unverified "We" variant), and a loose Cornell
  transcription; Oliver Burkeman, *Four Thousand Weeks* reproduction ("You teach best
  what you most need to learn") via four independent readers' transcriptions
  (melanie-richards.com, planspace.org, chengnie.com, justing.net); Joel Spolsky,
  "Things You Should Never Do, Part I" (2000); Martin Fowler, "Strangler Fig
  Application"; LaunchDarkly's agent-assisted 66K-line rewrite postmortem (cld);
  cld's sase-repo Python churn measurements at `534c897997` (marked VERIFY-on-use).
