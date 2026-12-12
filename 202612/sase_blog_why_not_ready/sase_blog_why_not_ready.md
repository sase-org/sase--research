# Why SASE is still NOT ready: consolidated cue cards and section guidance

> **Research query:** Add one or more new note bullets to each `~/bob/sase_blog_zettel.md`
> album record in the "not_ready" section that consolidate the guidance of that record's
> other notes (fold/anchor heading, links to carries/folds, recommended changes if any,
> and anything else useful), then hide those other notes with a `#hide` tag, using the
> "close" (aka "Conclusion") section's records as context and inspiration. Also, how
> should I approach writing the "Why SASE is NOT ready?" section?

![Infographic recommending that the not-ready notes be consolidated. Panel one: 17 visible older notes (6 already hidden) become 6 visible cue cards with 23 hidden notes preserved. Panel two: write two connected beats, Complexity (Too Complex, carrying Breadth and Depth and Delete Stuff) and AI Slop (carrying Fighting Slop and Mentors). Panel three: open plainly, show receipts, leave a takeaway, in a 40-60-word opener and about 400-600 words total.](sase_blog_why_not_ready_infographic.png)

## Bottom line

**Verdict: build.** Apply the consolidation now, before the dictation sitting for §4,
"Why SASE is still NOT ready?". All four researchers independently converged on the same
move, the same six-record inventory, and the same 17-root hide manifest; the lead
[re-verified](#what-the-lead-verified) the records, the close-section pattern, the §4
spine, and the CLI mechanics against the live vault on 2026-12-12.

- **The pass:** one applying agent, six `bob records update -n` appends
  ([the six cue cards](#the-six-cue-cards)), seventeen ` #hide` tags
  ([the hide manifest](#hide-manifest)), one `bob albums sync`
  ([the steps](#mechanics-for-the-applying-agent)).
- **Not in the pass:** no epic, no `claim:` edits, no status or section changes, no spine
  prose.
- **End state:** **6 visible cue cards, 23 hidden notes**, exactly one visible card per
  record.
- **Writing §4:** a 40–60-word opener plus two beats, ~400–600 words total. Complexity is
  *why* SASE is unready; slop is *how that shows up*.
  [The writing guidance](#how-to-write-the-section) covers the shape, the evidence, and
  what to leave to the neighboring sections.
- **Where the researchers split:** each split has a recommended default in
  [the disagreements table](#disagreements-resolved); the rest are in
  [the open questions](#open-questions-with-recommended-defaults).

## The six cue cards

Paste each block as **one** `-n` argument (preview with `-d` first). Bob adds the date
and agent signature; do not include a leading `- ` or a timestamp. Pass each card as a
structured subprocess argument — they contain backticks and apostrophes.

### Too Complex card

Card 1: `sase_is_too_complex` (⚓, beat 1 of 2).

```text
⚓ Anchor · Not-ready beat 1 of 2, the diagnosis and section opener · Carries: [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]], [[sase_blog_zettel/delete_stuff|Delete Stuff]]. — **Job:** answer the heading for a reader deciding whether to install SASE, then own the structural failure. **Open with** the warning no other card holds (once — the section's only hedge): SASE is an unaudited alpha with ~1 user that runs agents with permission prompts off, and it may never be ready. **Say:** the failure precisely: I capped the size of every file from the repo's second day (`pylimit`/`pyvision`, 2026-02-15; `toobig_split` still enforces it) but never designed a policy for saying no to a feature, so the surface grew faster than any routine could cut it. One census number, dated: I used 239 of 3,755 catalog features (2026-12-12, athena + apollo). Then the Breadth fold as cause, the Delete fold as the remedy already in motion. **Recommended claim change (at dictation):** drop "up-front" — the file-size policy existed from day 2; the missing policy was feature-level. **Skip:** Fable 5.2 as the architect (a stronger model is not a complexity policy; that answers the 2026-11-18 question), the intro's commit/LOC totals, "monorepo" (Conclusion owns it), any cleanup roadmap. ~200–280 words, folds included. [VERIFY on publish: census, audit status, permission-bypass flags, day-2 commit `8b16865255`.]
```

### Breadth card

Card 2: `breadth_and_depth` (📎, into beat 1).

```text
📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, 1–2 sentences of cause right after the failure sentence — **Job:** explain how one person ends up with this much software, without treating exploration as a mistake. **Say:** you built breadth-first, exploring whichever areas of agentic development you had use for at the time, and with agents a little attention is enough to grow a whole subsystem. **Recommended claim polish (at dictation):** "but a little attention" → "and a little attention" (it is the cause, not a contrast); "a long ways" → "a long way". **Skip:** a second tour of the areas (§3 owns it), a productivity brag, and the hidden Rec's 824/3,732 census (stale — the anchor carries the 2026-12-12 figure).
```

### Delete Stuff card

Card 3: `delete_stuff` (📎, into beat 1).

```text
📎 Fold → [[sase_blog_zettel/sase_is_too_complex|SASE is Too Complex]] · Not-ready beat 1 of 2, its closing 2–3 sentences — **Job:** end the complexity beat on something already done, not a promise. **Say:** the PROPOSED CLAIM: delete before you build — SASE built and then removed keyword-triggered dynamic memory (about seven weeks, `e8c2f14bb`) and episode recall (about three weeks and ~20K lines, `37973b8b3`) once it was clear no real corpus needed them (decisions:corpus-before-mechanism), and more features deserve the same fate. §3's "every memory wrong way possible" joke sets this story up — tell it only here. **Recommended claim change (at dictation):** adopt the PROPOSED CLAIM; the live claim still names agent hijacking, which folds into [[sase_blog_zettel/agents_are_single_turn|Agents Are Single-Turn]] as a feature and would clash. **Skip:** "corpus" and "dynamic memory" jargon in prose; naming what gets deleted next. [VERIFY on publish: commits `e8c2f14bb6`, `37973b8b3f`, `21e1640ee`; line counts are plain `wc -l`.]
```

### AI Slop card

Card 4: `ai_slop` (⚓, beat 2 of 2).

```text
⚓ Anchor · Not-ready beat 2 of 2, the exhibits · Carries: [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]]. — **Job:** make "not ready" concrete: define AI slop in one sentence, then four named kinds, each with one caught example, so the confession is evidence, not mood. **Say:** the PROPOSED CLAIM (typo fixed): backward-compatibility cruft, unused features, duplicated logic, and prompt debt — SASE has fallen victim to every one. Candidate catches: (1) compat cruft — the agents-sync import leg, two generations deleted with no users left (decisions:agents-sync-publish-only); (2) unused features — Mentors, the beat's major warning; (3) duplicated logic — 13 hand-written copies of `is_relative_to` that Python already ships; (4) prompt debt — gloss the term first (it is not standard jargon), e.g. the "you must dictate this post" echo that propagated through agent reports. Weave Fighting Slop in as the toolkit; end the beat (and the section) on Mentors. **Recommended claim change (at dictation):** adopt the PROPOSED CLAIM so the categories live in the topic sentence. **Skip:** re-arguing complexity (beat 1 owns it), other people's slop, relitigating any tool's design (§3 owns the tools). ~200–280 words, folds included. [VERIFY on publish: every example; the 13 copies; importer deletion date and scale.]
```

### Fighting Slop card

Card 5: `fighting_slop` (📎, into beat 2).

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, 2–4 sentences of caught examples, woven mid-beat — **Job:** answer "so what are you doing about it?" without sounding like it is handled. **Say:** match each tool to a real catch, not an arsenal list: feature flags give old code paths a removal date (72 of 79 flags already closed); `symvision` fails the check on dead symbols and private misuse; bead triage is where agents report stale instructions (your 2026-12-04 note). Hedge `sase footprint`: its first deletion candidates are due Dec 26, so claim tracking, not results, yet. Then admit the gap: nothing built catches duplicated logic. **Skip:** `toobig_split` (beat 1 owns it as the insufficient policy); re-listing the four slop categories (the anchor's topic sentence owns them); how beads work (§3/§5 own that). [VERIFY on publish: flag counts; a named symvision catch; whether Footprint has produced a deletion.]
```

### Mentors card

Card 6: `mentors` (📎, into beat 2 — ends the section).

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, 2–3 sentences, the major warning that ends the section — **Job:** the post's one "don't use this": a fully built subsystem you stopped using; the warning is the content (per your 2026-12-08 annotation). **Say:** what mentors are in half a sentence (background agents that review a commit and leave comments to accept or reject one by one — v2 applies nothing until you press Space), that they are fully built, that you deleted your last profiles in August 2026 (`21da671e2b`), and that you don't recommend them. The why is noise, credited: the "a person can wave off a nit in seconds; an agent fixes it…" line is Addy Osmani's — quote or footnote [[ref/blogs/solving_code_review_at_anthropic#^h-dcac62073a6d|How the Claude Code team does code review]]; your 2026-10-23 annotation ("This feels like the problem I was having with mentors") is the part that is yours. **Recommended claim change (at dictation):** adopt the PROPOSED CLAIM — the live claim reads like an ad — but keep the noise mechanism as your experience, not current SASE behavior. **Skip:** receipts as spoken numbers (they stay hidden below; re-measure on publish); presenting mentors as a plugin or usable (core code: `src/sase/ace/mentors/`, the `mentor_checks` axe job); importing Anthropic's mitigations as if SASE had them. Also fix: `docs/guides/get-automated-code-review.md` still pitches mentors with no warning. [VERIFY on publish: profiles still absent; every receipt re-measured.]
```

## Hide manifest

After the six appends land and are checked, append ` #hide` (exact lowercase, end of
the root lead line) to these **17 visible roots**. Children ride along; the six Dec 7
Recs are already tagged; never tag the new cards, frontmatter, or the index entry.
Three of the 17 are Bryan's own notes (the Fable question, the slop categories,
"Mention bead triage!") — each is absorbed into a card above, so nothing is lost.

| Record | Roots to hide (match by date + lead text, not position) | Count |
| --- | --- | ---: |
| `sase_is_too_complex` | 11-18 Fable question; 12-08 19:17 verdict; 12-09 11:54 Carries | 3 |
| `breadth_and_depth` | 12-08 19:17 verdict | 1 |
| `delete_stuff` | 12-08 19:17 verdict; 12-08 19:17 PROPOSED CLAIM | 2 |
| `ai_slop` | 12-04 categories; 12-08 19:17 verdict; 12-08 19:17 PROPOSED CLAIM; 12-08 20:22 Carries | 4 |
| `fighting_slop` | 12-04 "Mention bead triage!"; 12-08 19:17 verdict | 2 |
| `mentors` | 12-08 19:54 fold verdict; Receipts subtree; Osmani diagnosis; PROPOSED CLAIM; Alternative not taken | 5 |
| **Total** | | **17** |

## Mechanics for the applying agent

1. Re-read the six record files first. If any changed after 2026-12-12, re-absorb new
   notes before hiding anything. Match hide targets by date and lead text, never "all
   but the last N".
2. Append each [card](#the-six-cue-cards):
   `bob records update sase_blog_zettel <stem> -n '<card>' -d` to preview, then without
   `-d`. Signed notes **must** go through the CLI (obsidian.md memory); pass card text as
   a single structured argument from a script.
3. Raw-edit each record file to append ` #hide` to the 17 root lead lines in
   [the hide manifest](#hide-manifest) — the close-pass precedent; no CLI verb exists.
   Per the `obsidian.md` memory, only note *additions* must go through the signed CLI;
   tagging an existing root is not adding a note. Do not touch `claim:`, `status:`,
   `section:`, children, or the generated track files (`bob albums sync` owns
   `~/bob/sase_blog_zettel/tracks/section/not_ready.md`).
4. Run `bob albums sync`, then `bob records check` and `bob albums check` (cld's
   throwaway-copy run of this exact pass passed both with zero errors). The not-ready
   track should show exactly one bullet per record and report 23 hidden notes.
5. `git -C ~/bob status` should be clean of surprises; vault sync is automatic
   (`bob-vault-sync.service`), no manual push.

Out of scope for this pass: spine prose, `claim:` rewrites, status/section changes,
other sections' records, inventing a `--hide-note` CLI verb.

## How to write the section

This is the general guidance for §4, "Why SASE is still NOT ready?".

**Shape: a 40–60-word opener plus two beats, ~400–600 words total** (beat 1 ~150–250,
beat 2 ~200–280, folds inside their hosts, never as subheadings). Spine order is right:
complexity is *why* it is unready; slop is *how that shows up*.

### Answer the reader first, then confess

The heading asks "should I depend on this?" — no record held that answer until now. The
opener says it plainly: unaudited alpha, ~1 user, permission prompts bypassed, may never
be ready (said once, here; the Conclusion's tree-shaker beat points back instead of
repeating). This is the section's only hedge — it is allowed to be bleak, not vague, and
never apologizes twice.

### Evidence over mood

"SASE is messy" is a blog comment; "I used 239 of 3,755 features" is a sentence a
skeptical engineer can argue with. One number per beat (the intro already spent the big
totals — a ratio or census is new information, re-quoted LOC is not), one joke per beat,
every number dated with `[VERIFY]` left in the manuscript for the fact-check lane.

### Make the confession survive contact

Name the obvious objection and answer it:
of course a year-old solo tool is messy; the failure is the missing *feature*
policy, not a missing weekend — the file-size policy existed from day 2 and
`toobig_split` enforces it; it just was not enough.
[The feature-growth diagram](#figure-file-policy-feature-growth) shows two separate
paths: the file-size policy constrains files, while breadth-first exploration and the
missing feature policy both explain the surface's growth.

<div id="figure-file-policy-feature-growth">

```mermaid
---
title: "Why did file-size limits leave feature growth uncontrolled?"
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 20
    wrappingWidth: 180
---
flowchart TB
  subgraph FILES["File-level control existed"]
    direction TB
    LIMIT["`**File-size policy**<br/>Existed from day two`"]
    CAP["`**File size**<br/>Capped by policy`"]
    LIMIT -->|constrains| CAP
  end
  subgraph FEATURES["Feature-level control was missing"]
    direction TB
    BREADTH["`**Breadth-first exploration**<br/>Agents grow whole subsystems`"]
    MISSING["`**No feature policy**<br/>No rule for saying no`"]
    SURFACE["`**Feature surface**<br/>Outgrew routine cuts`"]
    BREADTH -->|grows| SURFACE
    MISSING -.->|leaves growth unconstrained| SURFACE
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class LIMIT,BREADTH focus
  class CAP outcome
  class MISSING,SURFACE risk
  style FILES fill:none,stroke:#3B78C2
  style FEATURES fill:none,stroke:#C0392B
```

_File-size limits constrained files; both breadth-first exploration and the missing feature policy allowed the surface to outgrow routine cuts._

</div>

Keep observation, interpretation, and remedy distinct (Mentors supports "I stopped using
them and here is my diagnosis", not "automated review is ineffective"; Footprint zeroes
are leads, not deletion orders; a tool named is not a catch demonstrated).

### Give each downbeat one forward-facing element

Do this because confession without a takeaway is throat-clearing:

- Beat 1 → the deletion lesson is stealable (`decisions:corpus-before-mechanism` works
  without SASE).
- Beat 2 → the slop-fighting toolkit is stealable (flags, a linter, usage tracking, bead
  triage).

Then end on the [Mentors warning](#mentors-card) and stop.

### Do not repeat the neighbors

- Intro owns the totals and "prototype gone wild".
- §3 owns every tool's design.
- §5 owns futures (a limitation is not a roadmap — no cleanup promises, which would also
  contradict the Conclusion's job-search turn).
- Conclusion owns the monorepo/scale turn and the permission to steal.
- §4 owns "might never be ready" and both confessions.

Rename tease: skip (stays on `recursive_sase_improvement`). Fable 5.2: skip. Almost no
SASE vocabulary — HN quotes whatever sounds like a limitation, and this section must
stand alone.

### Write it like the Conclusion was written

Cue cards in a split pane, dictate or type your own rough beats first (start with Mentors
or the deletion story — both already have a beginning and an end; leave the opener for
last), then an agent suggestion round you annotate, then a proofread. Mark covered
records `placed` on the way out; from then on the spine owns the wording. Leave the
`→ [[…]]` link lines under the heading — they strip at publish time.

### Optional small fixes

Default: defer to Bryan, separate from this pass.

- Heading grammar: "Why SASE is still NOT ready?" is not a question — drop the "?" or
  use "Why isn't SASE ready yet?" (cld).
- §1 tension: "Optimal Experience, Not Optimal Performance" says SASE chooses code
  quality; §4 says SASE's own code has slop. One clause in §1 ("what SASE is built to
  give *other* projects") disarms the obvious comment (cld).
- `docs/guides/get-automated-code-review.md` still pitches mentors with no warning —
  file a sase docs follow-up when the post lands (cld; carried on
  [the mentors card](#mentors-card)).
- Two old `sase_blog.md` notes the opener could use: "Create list of limitations!"
  (2026-06-07, now satisfied) and "the agents tab is the buggiest part of the TUI"
  (2026-06-18, a concrete opener detail if still true) (cld).

## Disagreements resolved

cdx, cld, grk, and mus are the four swarm reports listed under
[Question and sources](#question-and-sources).

| Question | Split | Resolution (recommended default) |
| --- | --- | --- |
| Census number | mus kept 824/3,732 (stale); cld/grk: 239/3,755; cld also offers 570 CLI commands / 241 unused | **239 of 3,755 catalog features used (2026-12-12, athena+apollo union), `[VERIFY on publish]`. Never 824/3,732** — it predates the key-recording fix and mixes agent use. If a single hard-to-dispute figure is wanted at dictation, cld's CLI-command number (570 exist; 241 unran in 46 days) is the checkable fallback. |
| Beat-2 fold order | cdx/cld: Mentors mid-beat, Fighting Slop closes; grk/mus: Mentors ends the beat | **Keep the spine order (Fighting Slop woven mid-beat, Mentors ends the section)** — it matches the current `sase_blog_contents.md` links and the reconciled carry list, needs no spine edit, and ends on the post's most memorable honest sentence. If Bryan prefers ending forward-facing, cld's swap (Fighting Slop closes, handing to §5) is the one-line spine edit to make instead. |
| Edit `claim:` now? | mus: apply the three PROPOSED CLAIMs; cdx/cld/grk: no | **No claim edits in this pass.** The cards embed the operative wording; lift `ai_slop`, `delete_stuff`, and `mentors` claims after dictation if the spoken sentences stick. |
| Bullets per record | mus floats two for `mentors`; all recommend one | **Exactly one visible card per record.** The mentors receipts stay on disk, hidden. (The close track re-cluttered after dictation; add extras later if ever, not now.) |
| Too Complex claim wording | cld: drop "up-front" (day-2 lint verified); others keep "no up-front policy" | **Adopt cld's reframe on the card** (lead-verified): the failure is the missing *feature* policy, not a missing file-size policy. |
| Four slop examples | cdx: gap, no examples for 3 of 4; cld supplies all four; grk offers canonical-only cutover | **Use cld's set** (importer deletion / Mentors / 13 `is_relative_to` copies / dictation prompt-debt echo), every one `[VERIFY on publish]`; grk's canonical-only-cutover note is the backup compat example. |
| Fable 5.2 "architect" question | all: skip in prose; mus: answer it explicitly | **Skip in prose; the card answers it** ("a stronger model is not a complexity policy") so hiding the 2026-11-18 note loses nothing. No model names in §4 — they date fast. |
| Rename/rewrite tease | grk/cld/cdx: skip in §4; mus: put in §4 opener | **Skip.** Say "may never be ready" once; leave the rename question on `recursive_sase_improvement`. |
| `toobig_split` ownership | mus's beat-2 card lists it; cdx/cld/grk: beat 1 only | **Name it once, in beat 1,** as the policy that wasn't enough. |
| Credit `sase footprint` as a catch? | grk: yes, hedged; cld: not yet | **Not yet as a catch.** Its first deletion candidates are due Dec 26; claim tracking, not results. (Self-deprecating aside available: Bryan has opened it on two days.) |

## Open questions with recommended defaults

Every disagreement default is in [the table above](#disagreements-resolved). Remaining:

| Question | Recommended default |
| --- | --- |
| Apply now or wait for Bryan's go-ahead? | Apply now — reversible (hides, not deletions; the originals stay on disk) and the sitting is blocked on a readable track. |
| Who applies? | One agent, one pass, in the vault via `bob` CLI (the vault is not a SASE-linked repo; no `/sase_repo`). |
| Hide the three Bryan-authored roots too? | Yes — each is absorbed into a card; the close pass set the precedent of hiding author notes once carried. |
| Mark anything `placed`? | No — `placed` is reserved for claims covered in article prose, which does not exist yet. |
| Roll the one-card format out to other section tracks? | After the §4 sitting proves it twice, add "one live agent bullet per record; hide what you supersede" to the album note (grk) — a separate, Bryan-approved pass. |
| Embed grk's Mermaid figures anywhere? | Leave them beside the reports (`figure_two_beats.png`, `figure_hide_workflow.png`); the cards and manifest carry the same content as text. |

## What the lead verified

All checks are dated 2026-12-12.

- **The six records are exactly as the researchers describe.** Visible roots: Too
  Complex 3, Breadth 1, Delete 2, AI Slop 4, Fighting Slop 2, Mentors 5 — **17 visible,
  6 already-hidden Dec 7 🤖 Recs**. End state after this pass: **6 visible cue cards,
  23 hidden notes**.
- **The close precedent is real and specific.** `tree_shaker_not_a_jelly_maker` shows
  the exact pattern: one visible cue card (`⚓/📎 · beat slot · Carries/host link —
  **Job:** / **Say:** / **Skip:**` plus word budget and `[VERIFY]`), every older root
  ending in ` #hide` on its lead line (children ride along), and later Bryan-voice
  corrections (the Dec 11 quote credit) staying visible beside the card.
- **§4 spine order** in `sase_blog_contents.md` (`## 4`, still `TODO`): Too Complex
  (Breadth, Delete) → AI Slop (Fighting Slop, Mentors). Mentors is last.
- **Mechanics.** `bob records update` supports repeated `-n` notes and `-d/--dry-run`;
  there is **no** CLI verb to tag an existing note `#hide`. The close pass set the
  precedent: append the signed card via `-n`, then raw-edit ` #hide` onto the older
  root lead lines. cld verified on a throwaway vault copy that the full pass leaves
  `bob records check` and `bob albums check` at zero errors.
  [The steps](#mechanics-for-the-applying-agent) follow from this.
- **cld's day-2 policy finding holds.** `pylimit` (file-size lint) and `pyvision`
  (unused-code lint) landed in the sase Justfile and stop hook on **2026-02-15, the
  repo's second day** (commit `8b16865255`; repo init 2026-02-14). The current Too
  Complex claim ("no complexity policy up-front") is therefore attackable: the file-size
  policy existed from the start; what never existed was a policy for saying no to a
  *feature*. The cards carry this reframe.
- **The backward-compat slop example holds.** `decisions:agents-sync-publish-only`
  confirms the agents-sync import leg (v1, v2, and the ACE import UI) was fully deleted
  with no remaining users — cld's candidate "backward-compatibility cruft" catch is
  sound. Governing decisions read this pass: `decisions:corpus-before-mechanism` (the
  deletion arc) and `decisions:agents-sync-publish-only` (the compat-cruft catch).

## Question and sources

- status: consolidated research (lead synthesis of `__cdx`, `__cld`, `__grk`, `__mus`
  plus the lead's own verification)
- date: 2026-12-12
- question: Add new consolidated note bullet(s) to each of the six `not_ready` records
  in `~/bob/sase_blog_zettel.md` (fold/anchor heading, carry/fold links, recommended
  changes), then hide the superseded notes with `#hide`, following the `close`-section
  precedent. Plus general guidance for writing §4, "Why SASE is still NOT ready?".

Sources:

- The four swarm reports in this directory (`__cdx`, `__cld`, `__grk`, `__mus`), each
  read through its registered artifact reference.
- Lead verification, 2026-12-12: the six `not_ready` record files and
  `tree_shaker_not_a_jelly_maker.md` (close pattern) in `~/bob/sase_blog_zettel/`;
  `~/bob/sase_blog_zettel.md` (section schema); `~/bob/sase_blog_contents.md` §4;
  `bob records update --help`; sase git history (`8b16865255`, 2026-02-15 pylimit/
  pyvision; repo init 2026-02-14).
- SASE memory, audited: `obsidian.md` (signed-note rule), `roster:decisions`,
  `decisions:agents-sync-publish-only`. `decisions:corpus-before-mechanism` was
  re-read by cdx/grk this swarm; its claims matched the roster and the Delete Stuff
  notes, so the lead did not re-read it.
- Unverified-by-lead numbers inherited from single reports are marked `[VERIFY on
  publish]` on the cards: cld's measurements (4.2× `src/` growth, 20,653/2,437/15,439
  deleted lines, 13 `is_relative_to` copies, 570/241 CLI commands, 79/72 flags,
  file-split samples) and the 239/3,755 census (cld + grk, both citing
  `research:202612/sase_footprint_two_machines`).
