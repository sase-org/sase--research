# Mentors zettel: consolidated claim and section recommendation

> **Research query:** What is the best possible claim (one to four sentences) and section
> for the new `~/bob/sase_blog_zettel/` record note planned in the `^record-mentors` task
> of `~/bob/sase_blog.md`, read in light of the bob-cli project's "record note" glossary
> strand? End with a recommended claim and section.

![Infographic on SASE mentors: what they do, why review noise costs more in an agent loop, how the feature shipped and was then turned off, and the recommended not_ready section with project as runner-up](mentors_zettel_record_infographic.png)

## Bottom line

- **Title / stem / status:** `Mentors` / `mentors.md` / `seed`
- **Section:** `not_ready` (🛑 Why SASE is still NOT ready?) — runner-up `project`
  (💾 VCS) only if §1.7 should carry the review lesson beside commit mechanics; see
  [choosing the section](#choosing-the-section).
- **Claim (2 sentences, ~61 words; see [choosing the claim](#choosing-the-claim)):**

```text
Mentors are SASE's automated code reviewers — profile-matched background agents that leave structured review comments for me to accept or reject one by one — and I eventually turned them off. Review noise costs more in an agentic loop: a person waves off a nit in seconds, but a noisy AI reviewer burns triage time or spins agents into extra commits and fresh rounds of review.
```

Ready-to-capture payload:

```text
Mentors @sase_blog_zettel/^mentors
- status:: seed
- section:: not_ready
- claim:: Mentors are SASE's automated code reviewers — profile-matched background agents that leave structured review comments for me to accept or reject one by one — and I eventually turned them off. Review noise costs more in an agentic loop: a person waves off a nit in seconds, but a noisy AI reviewer burns triage time or spins agents into extra commits and fresh rounds of review.
```

## Choosing the claim

**Disagreement 1: capability pitch vs. honest lesson.** The swarm split two ways on
framing:

| Framing | Reports | Verdict |
| --- | --- | --- |
| Live capability ("I define which changes trigger review…", present tense) | cdx, grk (first sentence) | **Rejected as the headline.** Factually hazardous: zero configured profiles, zero recorded uses, profiles deleted four months ago. A straight-faced capability claim misrepresents what SASE actively does today — the exact trap cdx itself flagged ("capability is not adoption") without having found the dormancy evidence. |
| Definition + honest lesson | mus, gem, cld (variant) | **Adopted.** It is what the spark highlight, Bryan's annotation, and the dormancy receipts all point at, and it is the framing the November research and two independent December researchers converged on. |

cdx's report remains the best mechanism reference (and its wording hazards hold:
`PASSED` ≠ proven correct; hook-ready ≠ all tests passed; a review-only prompt is not a
sandbox; GitHub's own multi-reviewer aggregation makes any novelty claim untenable).
But its claim, like grk's first sentence, presents a turned-off feature as a working
one. grk's *second* sentence — the paraphrased noise lesson — survives into the
recommendation.

**gem's accuracy trap, honored.** November's draft ("an agent fixes every nit") is
false for v2, where nothing applies without Bryan's `Space`. The recommended claim's
"burns triage time **or** spins agents into extra commits and fresh rounds of review"
stays faithful to both generations: v2 noise taxed human triage and each accepted batch
re-triggered review; v1 (and any auto-apply loop) literally chased nits into commits.
[The v2 approval-and-noise diagram](#figure-v2-approval-and-noise) traces the v2 loop:
every comment costs a human triage decision, rejected comments apply no edit, and each
accepted batch re-enters review.

<div id="figure-v2-approval-and-noise">

```mermaid
---
title: "Why can v2 review noise still create work?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 24
    wrappingWidth: 220
---
flowchart TD
  COMMENTS["`**Review comments**<br/>Mentors only review`"]
  TRIAGE{{"`**Human triage**<br/>Accept this comment?`"}}
  REJECTED["`**Rejected comment**<br/>No edit applied`"]
  APPLY["`**Apply accepted batch**<br/>One changes agent`"]
  COMMIT["`**Extra commit**<br/>Re-triggers review`"]
  COMMENTS -->|Inspect each comment| TRIAGE
  TRIAGE -->|No| REJECTED
  TRIAGE -->|Yes: add to batch| APPLY
  APPLY -->|Creates| COMMIT
  COMMIT -->|Fresh review| COMMENTS
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class COMMENTS,APPLY,COMMIT focus
  class TRIAGE decision
  class REJECTED muted
```

_SASE's v2 mentors require human approval, yet triage still costs time and accepted batches re-trigger review._

</div>

**cld's paper inversion, demoted to Notes.** The observation that SASE's mentors invert
the paper's mentorship-as-code (rules consumed *after* the commit instead of *before*
the turn, with the surviving rules now living in SASE memory) is the most original
insight in the swarm and excellent `## Notes` / `## Draft` material. It does not carry
the headline claim because its key phrases rest on inference ("named after", "the rules
worth keeping now live in memory" — verified for only two of the five `gotchas` focus
areas) and because it buries what a mentor *is*.

### Claim craft

The recommended claim merges mus's two-beat structure (minimal true definition → lesson
in Bryan's voice) with gem's turned-off honesty and grk's hygiene rules:

- **"profile-matched background agents … accept or reject one by one"** — the minimal
  true v2 mechanism, no undefined jargon (no record in the 61-zettel album introduces
  *Patch* or *stitch*, so neither word appears).
- **"and I eventually turned them off"** — the honest hinge; grounded in the 2026-08-09
  config deletion and the [footprint zeros](#verified-evidence). If Bryan deletes the
  feature outright before publishing (his `delete_stuff` record), strengthen to "and
  then deleted them".
- **Sentence 2** — Bryan's endorsed Anthropic lesson, paraphrased (no quote, no
  attribution in the blurb; citation goes in [Notes](#notes-seeds-for-the-record) per
  grk).
- One-line YAML string, no embedded double quotes or backticks, no volatile counts
  (line counts and footprint numbers live in Notes and get re-verified on publish day).

Rejected single-report claims, in brief: cdx (capability-only — misleading at HEAD);
grk (live mechanism in sentence 1 — same problem, though closest in craft); cld (paper
inversion — great Notes, inference-heavy headline, and never defines the feature); gem
Option A (strong, but its third sentence imports Anthropic's fix list — verifier
filtering, round caps, evals — which is Notes material, and 79 words crowds the index).

## Choosing the section

**Disagreement 2: `not_ready` over `project`.** Four-way split: `project` (cdx, mus),
`memory` (cld), `automation` (grk), `not_ready` (gem). With the lesson framing settled,
the section question becomes: *where does an honest built-it-then-turned-it-off record
read best?*

**Recommended: `not_ready`** (gem's case, strengthened by [my verification](#verified-evidence)):

1. §3 is the confession section, and this is a confession. Its three records —
   `sase_is_too_complex` ("My biggest failure…"), `ai_slop`, `fighting_slop` — are
   exactly the register of the recommended claim. Mentors are Exhibit A of `ai_slop`'s
   "unused features" category *and* of `fighting_slop`'s `sase footprint`: a
   measured-unused subsystem (14 surfaces, 0 uses) found by the very tool that record
   celebrates. The cross-links write themselves.
2. Placing a turned-off feature inside §1 *What is SASE?* (`project` lives under §1.7
   VCS) invites the reader to assume it is part of the live stack. §1.7's four records
   are active trunk/workspace mechanics, and no album record introduces Patches — the
   ChangeSpec later post owns that tour. In §3 the record needs no Patch detour.
3. It honors the spark: Bryan highlighted a failure-story title, then broadened the
   name but not (on any evidence) the thesis.
4. It upgrades `not_ready` from "my code got messy" to a concrete, externally
   corroborated systems lesson: low-noise automated review at agent velocity is an
   unsolved problem SASE has not cracked.

**Runner-up: `project` (💾 VCS).** Two of five researchers and the November research put the lesson
here, review is a change-lifecycle story, and Bryan places honest caveats inside §1
subsections elsewhere (`skills_should_be_procedural_memories`, `the_prompt_composer`).
Choose it only if, during spine assembly, §1.7 should pair commit mechanics with the
review lesson — and only with the turned-off sentence kept intact.

**Rejected:**

- `automation` (grk): the scheduler job is the least interesting thing about mentors
  once the framing is the lesson; Services holds one record and an active PLAN task
  (`^merge-service-plugins`, verified open) is about to dissolve the section into
  "Configuration". Don't file a new record into a section being restructured away.
- `memory` (cld): makes the record about the memory thesis rather than about Mentors;
  a reader finding "Mentors" in 🧠 Memory gets the review feature explained nowhere
  near review. The inversion belongs in this record's Notes and as a link to
  `memory.md` ("AGENTS.md Files are Not Enough").
- `gate`, `how_i_use_sase`, `future`, `plan`, `tools`, `plugins`: ruled out across
  multiple reports for the same reasons — not a gate (`decisions:gates-never-block`),
  not used today (0 profiles), not hypothetical (234 commits shipped), not an
  artifact/tooling/plugin story.

## Verified evidence

Re-checked 2026-12-04 by the lead researcher. The decisive facts, each independently
re-verified today:

1. **The spark is the failure story.** The morning he created `^record-mentors`
   (2026-12-04), Bryan bare-highlighted **"My Reviewers Were Too Noisy"**
   (`^h-517e79b7d331`) while finishing the November album-additions research chat ref —
   the proposed record whose claim was the noise lesson, slotted in `project`.
2. **The section was left open on purpose.** Of the four sibling record tasks created
   in the same batch, the other three each name a section (`^wait-record` and
   `^record-alternations` → "Prompt Macros", `^agent-hijack-record` → "turns").
   `^record-mentors` alone names none — and widens the title from "My Reviewers Were
   Too Noisy" to "Mentors". Bryan wants the feature-named record, with the placement
   genuinely undecided.
3. **Mentors are dormant, with receipts.** `sase config show -k mentor_profiles` →
   `Key not found` (configured nowhere); Bryan deleted his `gotchas` and `complete`
   profiles on 2026-08-09 (`21da671e2b`, "Remove obsolete / old … mentor_profiles").
   Direct query of the Footprint ledger (recording since 2026-07-06): **14 mentor
   feature IDs in the catalog** (CLI, TUI actions, views, macros, config leaves, the
   `auto:axe.hooks.mentor_checks` job) with **0 recorded uses** by any actor, and no
   imported usage packs from other machines. `~/.sase/mentors/` is absent; archived
   Patches carry `HOOKS:` but zero `MENTORS:` entries (cld/gem, spot-confirmed).
4. **The code still ships.** At HEAD, `src/sase/config/mentor.py` still parses
   `mentor_profiles`, `mentor_checks` is still registered in the default scheduler
   config, and gem counts ~5.4K lines of mentor code plus ~4.5K of tests. Commit
   history: 139 mentor commits in March 2026 (the `better_mentors` v2 redesign), 55 in
   April, then a cliff — ~234 total.
5. **Lineage.** The name and trigger design trace to the SASE paper's ATME pillar
   ("mentorship-as-code" / MentorScript): `sase_ideas.md` 2025-12-19, *"Replace QA
   agents with parallel MentorScript agents that run after ANY change based on
   triggers"* (cld, corroborated by gem).
6. **Governing decisions.** The decisions roster (32 records) was read; none
   prescribes a blog section. `gates-never-block` rules out `gate`;
   `corpus-before-mechanism` cautions against mechanism-tour framing generally.

## Where the five reports agreed

All five researchers converged on the facts; none disputed another's evidence, only its
weighting.

- **The deliverable.** bob-cli's `glossary:record-note` strand plus
  `~/bob/sase_blog_zettel.md` fix the shape: a record note with required `claim` (free
  text, rendered as the blurb in the `[!records]` index, the `.base` table, and the
  section track page) and required `section` (one of 16 closed keys; `walk_by` and
  `index_group_by` are both `section`). The claim must be a single clean one-line YAML
  string in Bryan's first-person voice, self-contained for a first-time reader, with no
  volatile counts. Recent December records legitimately run 2–3 sentences
  (`glossary_and_decisions_memory_webs` is 3 sentences / ~71 words), so a two-sentence
  claim is in-band.
- **What mentors are.** Automated AI code-review agents for Patches
  (`docs/reference/automation/mentors.md`). `mentor_profiles` entries match a Patch's
  regular commits by `file_globs`, `diff_regexes`, `amend_note_regexes`, or
  `first_commit` (OR-combined); each mentor has a `role` and typed `focus_areas`. The
  scheduler's `mentor_checks` job waits for hooks on the latest regular commit, then
  spawns background review agents (tribe `@review`) that emit structured JSON comments
  (`error` / `warning` / `suggestion` with file, line, description). The TUI modal
  (`,C`) lets Bryan accept comments individually (`Space`) before one
  `make_mentor_changes` agent applies the accepted batch; a newer commit kills stale
  mentors. In v2 mentors are review-only; v1 (Jan–Feb 2026) directly edited files into
  proposals.
- **Bryan's own diagnosis.** On 2026-10-23, in Addy Osmani's *How the Claude Code team
  does code review* (`ref/blogs/solving_code_review_at_anthropic`), Bryan highlighted
  *"Noise costs more when the author is an agent. A person can wave off a nit in
  seconds. An agent fixes it, which means another commit and another round of review"*
  and commented: **"This feels like the problem I was having with mentors."**
  (Verified verbatim, `^h-dcac62073a6d`.)
- **Not a gate.** `decisions:gates-never-block`: mentor review never ends an agent's
  turn, so `gate` is wrong (grk's correction of November's "mentors are gates" idea;
  confirmed against the decisions roster).
- **Scope boundary.** `sase_blog.md` → Later Posts reserves *ChangeSpec → Hooks,
  Mentors, Reviewer Comments* for a follow-up post, so this launch-post record must not
  become the Patch-schema tour. Profile YAML, keybindings, and status names belong in
  `## Notes` or the later post.

## Notes seeds for the record

Seeds for the record's `## Notes` section (dated; Bryan to rewrite):

- **Citation:** `[[ref/blogs/solving_code_review_at_anthropic]]` (read 2026-10-23) —
  the "noise costs more when the author is an agent" highlight plus the comment "This
  feels like the problem I was having with mentors." Anthropic's mitigations SASE never
  built: verifier voting, A/B-tested nit filters, 3-round cap, diff-only re-review, no
  repeat findings, `REVIEW.md` rubrics, incident-grown reviewer evals.
- **Receipts (re-verify on publish day):** profiles (`gotchas`, `complete`) deleted
  2026-08-09 (`21da671e2b`); 0 configured profiles, 0 files in `~/.sase/mentors/`, 0
  `MENTORS:` entries in archived Patches, 0 uses across all 14 mentor surfaces in
  `sase footprint` since 2026-07-06 (athena ledger; no imported packs). ~10K LOC still
  at HEAD; 139 mentor commits in March 2026 alone.
- **Lineage and inversion (cld):** named for the SASE paper's ATME
  "mentorship-as-code" (`sase_ideas.md` 2025-12-19, MentorScript), but built backwards —
  the paper codifies rules agents consume *before* they work; mentors critiqued commits
  *after*. The `gotchas` profile's keymap rule survives today as the *Code Conventions
  and Gotchas* core memory. Link `[[sase_blog_zettel/memory]]` and
  `[[sase_blog_zettel/inspired_by_the_sase_paper]]`.
- **Compounding workflow shift (gem):** mentors only trigger on Ready/Mailed Patches;
  SASE development moved to direct trunk commits, so the review surface vanished —
  the pendulum swung from too-noisy PR review to no automated review at all.
- **v1 vs v2:** v1 directly edited files into proposals; v2 (`better_mentors`,
  2026-03) switched to read-only JSON comments plus the `,C` accept/reject modal —
  a partial noise mitigation that still didn't earn its keep.
- **Boundaries:** mechanics stay in the ChangeSpec later post
  (`docs/blog/posts/changespecs-in-practice.md`); cross-link `[[sase_blog_zettel/ai_slop]]`,
  `[[sase_blog_zettel/fighting_slop]]`, `[[sase_blog_zettel/delete_stuff]]`.
- **External corroboration (optional):** GitHub's 2026-11-30 multi-reviewer
  aggregation post (cdx — why no novelty claim); Chowdhury et al. MSR 2026 agent-only
  PR merge-rate gap and Bainbridge's *Ironies of Automation* (gem).

## Caveats

- Dormancy evidence is athena-local (footprint ledger plus local Patch files, with no
  imported packs). Mentors demonstrably ran in the Google/`gai` era and early 2026;
  "turned them off" describes today, not the feature's whole history.
- Footprint began recording 2026-07-06; earlier non-use is inferred from config and
  Patch-file evidence.
- The claim's "I eventually turned them off" should be re-checked against HEAD on
  publish day — if the `delete_stuff` purge lands first, the stronger past-tense
  wording applies, and the LOC/zero-use numbers in Notes will shift.
- `section` is cheap to change later (`bob records update`); the spine
  (`sase_blog_contents.md`) remains the final authority on heading order, so the
  [`not_ready` vs `project` call](#choosing-the-section) can be revisited at assembly
  time without rework.

## Research inputs

> **Research question:** What are the best `claim` (1–4 sentences) and `section` for the
> new `Mentors` record note planned for `~/bob/sase_blog_zettel/` (task
> `^record-mentors` in `~/bob/sase_blog.md`, context in bob-cli's
> `glossary:record-note` strand)?
>
> **Consolidates:** five independent reports (`__cdx`, `__cld`, `__grk`, `__mus`,
> `__gem`, in this directory) plus the lead researcher's own verification on
> 2026-12-04.
