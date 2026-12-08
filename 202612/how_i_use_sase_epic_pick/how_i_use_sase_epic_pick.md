# Which bob-cli epic should anchor the new `how_i_use_sase` record?

> **Research query:** Which bob-cli epic(s) would make the best example for a new record
> in the `how_i_use_sase` section of the `~/bob/sase_blog_zettel.md` album note? The
> `^tracks-subtracks` task in `~/bob/sase_blog.md` names tracks/subtracks, but confidence
> in that pick is very low; end with a recommended claim for the new record.

![Infographic summarizing the bob-cli epic pick for the new how_i_use_sase record](how_i_use_sase_epic_pick_infographic.png)

## Bottom line

**Lead with `bob-cli-ux` — *Project cancel takes its work* (Sunday 2026-12-06) — as the
[worked example](#the-recommended-episode). Keep tracks/subtracks as the record's
one-sentence visible exhibit, not its subject.** Your unconfidence in tracks/subtracks is
vindicated by [three of five researchers](#how-the-swarm-split-and-how-it-resolves) on
structural grounds (jargon tax, five-epic sprawl, still-moving machinery), and the two who
kept it only made it work by heavily reframing it. `bob-cli-ux` is the tightest,
lowest-jargon, best-evidenced single-epic loop in the corpus, it is the pick the
2026-12-06 anchor/fold triage already made, and re-verification shows it is *stronger*
than that triage knew.

The new record closes both `sase_blog#^one-bob-e2e-feature` (priority high, scheduled
2026-12-10) and `sase_blog#^tracks-subtracks` (the latter satisfied by the
[fold sentence](#record-blueprint), or reworded/canceled). Recommended claim is at the
[end](#recommended-claim).

[Ranked alternatives](#the-candidate-field) if you reject the primary:

2. **`bob-cli-uj` (Album subtracks)**, with `bob-cli-tz` (tracks) as a one-clause
   prequel — best if reader-visibility is paramount: the post's nested outline *is* its
   output.
3. **`bob-cli-ts` (Album reading editions)** — best if you want the
   failed-acceptance-then-repair story and a PDF payoff.
4. **`bob-cli-s8` (Gap Time)** — best if you want a non-meta, four-repo/four-language
   greenfield feature.

## How the swarm split and how it resolves

| Researcher | Primary pick | Core argument |
| --- | --- | --- |
| gem | `bob-cli-ux` | Census of all 367 bob-cli epics; ux is the cleanest ~250-word loop, zero Bob jargon, 6 swarm design forks incl. a 1-vs-4 minority win, 5 lander-caught defects, self-closing payoff |
| mus | project-cancel chain | Only candidate that is a complete workflow story, a self-hosting verification, and reader-relatable; triage evidence already converges on it |
| cld | `bob-cli-uj` (tz prequel, ux fold) | The post's nested outline is the epic's output; one Saturday, 13 agents, 4 providers, 3 repos; failed-then-fixed acceptance |
| grk | `bob-cli-tz` + `bob-cli-uj` pair (ux fold) | Claim the factory loop, not the feature; the reader is standing on the generated pages |
| cdx | `bob-cli-ts` (uj runner-up) | Simplest motivation ("read my notes as one document"); failed acceptance kept the epic open until repaired |

So: two for project-cancel, two for tracks/subtracks (both reframed), one for reading
editions. The lead resolves for project-cancel because:

1. **It is what the section needs.** Three prior swarms (claims review 12-04,
   from-album-to-v1, anchor/fold triage 12-06) agree `how_i_use_sase` is the post's
   missing concrete centerpiece and set the guardrails: a real end-to-end feature, told
   with timings and warts, never staged; **center a swarm disagreement that changed the
   design**, not "five models agreed"; include the "deterministic coordination ≠
   deterministic correctness" counterweight. ux satisfies all three better than any
   rival, and its swarm-fork evidence ([below](#the-recommended-episode)) is the single
   best "why swarms" artifact in the corpus.
2. **Lowest reader-comprehension tax.** A project with 35 stale tasks that should die
   when the project dies needs zero Bob vocabulary. Tracks/subtracks needs five Bob nouns
   (album → record → choices field → track → subtrack) before the first SASE noun, in a
   post that already spends a strict jargon budget on SASE's own terms (gem's strongest
   argument; cld and grk both implicitly concede it by translating every noun away).
3. **Tightest honest boundary.** ux is one epic, one Sunday, 7.3 hours, 11 code commits
   across two repos, shipped in bob-cli v0.8.0 the next day. uj honestly told requires
   acknowledging the five-epic arc around it (`tz` → `uc` → `uj` → `v5` → `va` plus a
   Dec-8 bugfix), and its parent Track Card still fails to absorb the stored header on
   live pages as of 12-08 — a screenshot risk this week. `ts` left a manual Highlights
   checklist unverified at closeout.
4. **The triage override loop closes cleanly.** The 12-06 triage recommended exactly this
   chain at `status: anchor`; your highlight comment overriding it created
   `^tracks-subtracks`; you are now unconfident in the override. Re-verification upgraded
   the triage's case (four build providers, not two; six documented design forks; five
   lander-caught defects), while three independent researchers found structural faults in
   the override. The evidence moved toward the triage pick.

**What survives from tracks/subtracks:** its genuinely unique asset — the reader of the
post is looking at its output — fits in one [fold sentence](#record-blueprint) on the new
record ("the nested, numbered outline of this post came off the same line: two more epics,
two days later"). Optionally, its sprawl becomes an honest aside for `not_ready` (gem:
"turning my blog-zettel album into nested, numbered chapter views took five back-to-back
epics and a sixth bugfix in five days").

## The recommended episode

**`bob-cli-ux`, verified.** All timestamps EST, Sunday 2026-12-06 (gem's timeline,
corroborated by mus from the vault and spot-checked by the lead):

1. **Pain.** Retiring `sase_blog_drafts` (35 rotted draft-or-cut tasks blocking
   `^v1-draft`) hit a documented Bob bug: canceling a project's `^prj` resurrected dead
   tasks as Ticklers and stranded the rest. Bryan had hand-canceled residents across all
   8 previously canceled projects.
2. **Swarm (~08:00–08:19).** Five providers researched `project_cancel_takes_its_work`.
   They split on **six real design forks**; the two that argue for swarms in one breath:
   rejecting a new `#prj_is_canceled` tag in favor of Cancel-Log provenance, and a
   **1-vs-4 minority win** — Bryan's own task guessed the backstop belonged in
   `bob task reconcile`, four models agreed with the guess, and one model plus lead
   source-verification proved `bob projects sync` owns the lifecycle edge.
3. **Plan gate (09:02).** 873-line, 9-phase DAG citing 16 existing decision records.
   Bryan set `live_cancel: bryan` (agents rehearse on a vault clone; only he cancels
   live) and overrode `decision_record: false → true`.
4. **Epic (09:02–14:18).** Three providers (codex, muse, grok) built the Rust + Obsidian-
   plugin fix in parallel waves; phase 9 rehearsed cancel/reopen round trips on a
   disposable vault clone and left the live vault untouched.
5. **Land (14:18–16:22).** The claude/opus landing agent caught and fixed **five real
   defects** the phases left: reopen forgot to re-derive `#prj_is_blocked`; cross-surface
   copy drift; two CLI tests red since phase 5; lint/dead-code residue; and an expanded
   decision record that was never committed. It verified 14,684 Rust + 11,447 plugin
   tests and triaged four out-of-scope items into task beads (`bob-cli-v6`–`v9`,
   including Mac Capture rendering).
6. **Payoff (21:16).** Bryan canceled `sase_blog_drafts#^prj` in Obsidian: all **35**
   tasks closed with one reversible gesture and a shared Cancel-Log stamp (verified: the
   note is `status: canceled` with 35 "project canceled" receipts today), unblocking the
   post this record belongs to. The breaking change shipped in bob-cli v0.8.0 on 12-07.

[The project-cancel before-and-after diagram](#figure-project-cancel-before-after) shows
the old cancel splitting into dead tasks resurrected as Ticklers and the rest stranded,
against the fixed cancel closing all 35 under a shared Cancel-Log stamp.

<div id="figure-project-cancel-before-after">

```mermaid
---
title: "What changed when a project was canceled?"
accTitle: "Project cancellation before and after the fix"
accDescr: "Before the fix, canceling a project resurrected dead tasks as Ticklers and stranded the rest. After the fix, Bryan canceled a project and all 35 tasks closed with a shared Cancel-Log stamp."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 16
    wrappingWidth: 170
---
flowchart TB
  subgraph AFTER["After the fix: live use"]
    direction TB
    NEW["`**Cancel project**<br/>Bryan, 21:16 EST`"]
    CLOSED["`**35 tasks closed**<br/>Shared Cancel-Log stamp`"]
    NEW -->|closed together| CLOSED
  end
  subgraph BEFORE["Before the fix"]
    direction TB
    OLD["`**Cancel project**`"]
    DEAD["`**Dead tasks**<br/>Resurrected as Ticklers`"]
    REST["`**Remaining tasks**<br/>Stranded`"]
    OLD -->|caused| DEAD
    OLD -->|left| REST
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class OLD,NEW focus
  class DEAD,REST risk
  class CLOSED outcome
  style BEFORE fill:none,stroke:#C0392B
  style AFTER fill:none,stroke:#2E7D4F
```

_Bob's fixed project cancellation closed 35 tasks with a shared Cancel-Log stamp, replacing the documented resurrection and stranding failures._

</div>

Every stage of the loop the record wants to show — task → swarm with a disagreement that
changed the design → human plan gate → multi-provider epic → landing agent honesty →
verifiable real-world payoff — sits on one Sunday with receipts.

**Caveats to respect in prose** (mus, gem): the feature left two residual follow-ups
(auto-reverse on reopen; per-child "why canceled" copy) — frame it as "cascade landed and
dogfooded," not "project lifecycle finished." Don't print minutes-of-attention or
approval counts you can't verify. Avoid speedup multipliers entirely (METR-style readers
will attack pace claims; use clock times only).

## The candidate field

Condensed from all five reports; commit counts independently re-verified by the lead from
`SASE_BEAD` trailers on bob-cli master (see [Facts checked](#facts-checked-and-reconciled)).

| Epic | When | Shape | Providers (bob-cli commits) | Signature strength | Fatal weakness as anchor |
| --- | --- | --- | --- | --- | --- |
| **`bob-cli-ux` project cancel** | Sun 12-06, 7.3 h | 9 phases, 2 repos (Rust, JS), 11 code commits | codex 3, muse 2, grok 1, claude 1 (+4 bob-plugins) | 6 swarm forks incl. 1-vs-4 minority win; `live_cancel: bryan` gate; 5 lander-caught defects; live cancel of 35 tasks at 21:16 unblocked this post; shipped v0.8.0 | Result is a punchline, not a page the reader can open |
| **`bob-cli-uj` subtracks** (+`tz` prequel) | Sat 12-05, ~9 h (tz: 12-03/04) | 12 phases, 3 repos (Rust, JS, Swift), 18 commits | codex 5, muse 4, grok 2, claude 1 (tz: codex 7, muse 2, claude 1) | The post's nested outline is the output; failed-then-fixed real-Obsidian acceptance (72/72 after lander fix); lead rejected a researcher's false claims | 5-Bob-noun jargon tax; sits in a 5-epic/5-day arc; parent Track Card bug still open 12-08 |
| **`bob-cli-ts` reading editions** | 12-03→04, ~9.5 h | 6 phases, 1 repo visible in trailers, 7 commits | codex 2, muse 4, claude 1 | Acceptance phase recorded FAILED; lander kept epic open until defects repaired; 16-page regenerated blog edition | Single-sourced (cdx only); 3 providers; Highlights round trip unverified; PDF payoff less striking |
| `bob-cli-s8` Gap Time | 11-30→12-01, 24 h | 12 phases, 4 repos/4 languages, 31+2 commits | all four + Gemini research | 5-for-5 naming catch; negative-gap math bug caught pre-code; lander refused to touch the Mac behind a gate | Non-blog; larger surface; needs ~50–80 extra words of setup |
| `bob-cli-vg` ref reparent | 12-06→07 | 7+ phases, 3 repos | all four | 5-for-5 architectural inversion | 33/47 commits were lander debug churn; medium jargon |
| `bob-cli-kd` Bank | 11-11→12 | 2 repos | all four | 4-of-5 vetoed Bryan's architecture | Older; best as a one-sentence fold inside `research_swarms` |
| `bob-cli-s9` (Mac perf), `bob-cli-q5` (snoozed) | Nov–Dec | 169 h / 72.7 h | — | Striking stats | Belong in `sase_is_too_complex` / `not_ready` (q5's `BRYAN DIRECTIVE` gate-fatigue episode), not here |

## What the record must be

*Verified against the live vault, 12-08.*

- **Album contract** (`~/bob/sase_blog_zettel.md` + audited bob-cli glossary reads of
  `album-note`, `record-note`, `album-track`, `album-subtrack`): one topic-sized claim
  per record, in Bryan's voice; `claim` is "the one sentence this zettel argues, stated
  as an assertion a reader could dispute"; `status` and `section` required; evidence goes
  in dated `## Notes` bullets; prose is dictated into `sase_blog_contents.md`, never into
  the zettel. Track pages are Bob-owned and read-only — the record file is the only
  writing surface.
- **Correction to gem:** the claim contract does *not* forbid backticks or quotes in
  practice — the live `research_swarms` claim contains `` `--dangerously-skip-permissions` ``
  and `types_of_tokens` contains escaped quotes. Treat "single plain sentence" as style
  guidance, not a validation rule.
- **Section state:** `how_i_use_sase` ("My own workflow, from research swarms to the
  kinds of tokens I spend") holds exactly three `seed` records. The 12-07 triage notes
  embedded on them say: `research_swarms` → **Anchor** (the ladder, rungs 0–4);
  `areas_of_responsibility` → **Fold** into Research Swarms or the worked example;
  `types_of_tokens` → **Fold or Cut**. The new record is the *instance* of the ladder's
  top rungs; `research_swarms` keeps the ladder itself. Division of labor with other
  records: `plans_that_scale` keeps the `decisions:` schema, `multi_provider_swarms`
  keeps the lab-access argument, `commit_tags` can borrow ux's trailer exhibit.
- **Task state:** `^tracks-subtracks` is `[/]` in progress (created 12-06 from the triage
  highlight, dependsOn `^re-parent-bob-ref` which completed 12-07);
  `^one-bob-e2e-feature` is `[?]`, `type: PLAN`, `priority: high`,
  `scheduled: 2026-12-10`. No SASE decision governs this editorial choice (lead read the
  32-record sase decisions roster; grk confirmed).

## Record blueprint

- **File:** `~/bob/sase_blog_zettel/one_feature_end_to_end.md` (gem's slug; alternatives:
  `canceling_the_project_that_blocked_this_post`)
- **Title:** *One Feature, End to End* (or *Canceling the Project That Blocked This
  Post*)
- **Frontmatter:** `section: how_i_use_sase`; `status: seed` (promote to `anchor` at
  triage — the 12-06 triage already recommends anchor for exactly this episode; creating
  at `anchor` directly is defensible if you accept that recommendation now)
- **Dated `## Notes` seeds:**
  - The [six-step timeline](#the-recommended-episode) above, with bead `bob-cli-ux`,
    `plan:202612/project_cancel_takes_its_work.md`, the swarm's consolidated report, and
    commits `55c2f49f` (`feat!`), `01e231ad` (land), `60619a61` (plugins land).
  - The six swarm forks, especially the 1-vs-4 `projects sync` minority win and the
    Cancel-Log provenance call — this is the "why five models beat one prompt" paragraph.
  - The five lander-caught defects — this is the "deterministic coordination ≠
    deterministic correctness" host.
  - **Visible-exhibit fold:** the nested, numbered outline of this post came off the same
    line — `bob-cli-tz` (tracks, 12-03/04) then `bob-cli-uj` (subtracks, 12-05), decisions
    `album-tracks-are-stored-projections` and `album-subtracks-nest-by-choice-parent`.
    One sentence; don't praise the Track Card until its header bug lands.
  - Residual limits: reopen auto-reverse and per-child copy follow-ups; Mac Capture
    deferred to `bob-cli-v9`.
  - Fold candidates onto this host: `areas_of_responsibility` (per triage), optionally
    the `types_of_tokens` clause.
  - Bookkeeping: closes `^one-bob-e2e-feature`; satisfies `^tracks-subtracks` via the
    fold sentence (rewrite or cancel that task accordingly).
- **Dictation shape** (for `sase_blog_contents.md`, later): gem's four-part ~240-word
  outline — pain (2 sentences), swarm + gate (3), epic + lander honesty (3), payoff +
  limit (2).

### Alternative claims if you overrule the primary

Subtracks as subject (cld, trimmed; grk's factory variant also works):

> The nested outline of this post was itself a SASE epic: one Saturday morning I wrote a
> six-bullet task asking my notes app to let sections nest, and by dinner thirteen agents
> from four providers had landed twelve phases across a Rust CLI, its Obsidian plugins,
> and a Swift Mac app — including the acceptance failure the landing agent caught.

Reading editions as subject (cdx):

> I use SASE to turn everyday friction into working tools through research, phased
> implementation, and a separate acceptance pass — the PDF edition of this post's notes
> needed all three before it was ready to read.

## Facts checked and reconciled

Lead's independent verification resolved the reports' apparent conflicts:

- **ux commit counts.** grk's 7 and gem's 11 are both right: 7 bob-cli commits
  (lead-verified from `SASE_BEAD=[bob-cli-ux…]` trailers: codex 3, muse 2, grok 1,
  claude 1) plus 4 bob-plugins commits (gem's ledger). Phase *builders* were three
  providers; claude's commits are the land commits — say "three rival providers built,
  a fourth landed," not "four built."
- **uj/tz/ts bob-cli trailer counts** (lead-verified): uj 12 (codex 5, muse 4, grok 2,
  claude 1); tz 10 (codex 7, muse 2, claude 1); ts 7 (codex 2, muse 4, claude 1). cld's
  larger totals add bob-plugins/bob-mac-capture commits; both framings are consistent.
- **mus's 96/62 commit figures** are `git log --grep` keyword approximations over
  overlapping ranges, not bead-scoped counts — superseded by the trailer counts above.
  mus's vault-verified 35-task retirement stands and is the right quantitative anchor.
- **Claim-contract strictness:** backticks/quotes do appear in live claims (see
  [above](#what-the-record-must-be)); gem's "plain text only" rule is style preference,
  not schema.
- **Subtrack count drift:** the uj pilot nested 8 sections; the live `what/` tree holds
  9 (🎮 TUI added 12-06). `tracks/section/what.md` reads "50 zettels · 6 here, 44 in
  subtracks" today. Avoid hard-coding either number in a claim.
- **Track Card bug:** parent Track Cards still fail to absorb the stored header on live
  pages (grk, 12-08) — any tracks screenshot should be Source mode/GitHub/PDF until the
  `uj_land_parent_track_headers` tale's fix fully lands.
- **No governing decision:** the sase project's 32-record decisions roster contains
  nothing editorial about the blog; the bob-cli decisions that matter are cited as
  evidence (`project-cancel-takes-its-work`, `album-tracks-are-stored-projections`,
  `album-subtracks-nest-by-choice-parent`), not as constraints on this choice.

## Sources

**Date:** 2026-12-08 · **Consolidated by:** lead researcher, merging five independent
reports (`__cdx`, `__cld`, `__grk`, `__mus`, `__gem`, in this directory) plus the lead's
own verification pass.

**Request:** Add a new record to the `how_i_use_sase` section of the
`~/bob/sase_blog_zettel.md` album. The `sase_blog#^tracks-subtracks` task names
tracks/subtracks as the example, but confidence in that pick is very low. Find the best
bob-cli epic(s) to use as the example, and end with a recommended claim.

- **This swarm:** the five sibling reports in this directory and their source ledgers
  (vault notes, bob-cli/bob-plugins/bob-mac-capture checkouts, bob-cli--beads and
  bob-cli--plans sidecars, bob-cli--research, audited memory reads). gem's census covered
  all 367 bob-cli epic beads; cdx, cld, grk each independently audited the candidate
  beads, plans, and decisions.
- **Prior research (read by swarm members via `sase artifact read`):**
  `research:202612/sase_blog_zettel_claims_review/…__final.md`,
  `research:202612/sase_blog_from_album_to_v1/…__final.md`,
  `research:202612/sase_blog_zettel_album_last_call/….md`, plus the vault ref
  `ref/chat/sase_blog_zettel_anchor_fold_triage` (highlight `^h-77736fa39e33`).
- **Lead verification (2026-12-08):** audited reads of the five swarm reports; sase
  `roster:decisions`; bob-cli glossary strands `album-note`, `record-note`,
  `album-track`, `album-subtrack` (via the opened bob-cli checkout); vault reads of
  `sase_blog.md` (both task anchors), `sase_blog_zettel.md` (schema and claim contract),
  the three live `how_i_use_sase` records with embedded triage notes,
  `sase_blog_drafts.md` (status + 35 receipts), `tracks/section/what.md`; `SASE_BEAD`
  trailer counts and model splits for `bob-cli-ux/uj/tz/ts` on bob-cli master, including
  commit `55c2f49f`'s full trailer block.

## Recommended claim

```text
Retiring the 35 stalled tasks that blocked this post took boring coordination machinery, not a clever prompt: a five-model research swarm caught the design traps, a plan gate set my boundaries, three rival providers built the fix in seven hours, and a fourth landed it by fixing the five defects they left behind.
```
