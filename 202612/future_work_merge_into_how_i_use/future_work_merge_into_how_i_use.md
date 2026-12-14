# Merge "Future Work" into "How I use SASE": consolidated research

> **Research query:** What is the best way to implement the
> `^merge-future-into-how-i-use` task in the `~/bob/sase_blog_v1_draft.md` file? Is this
> plan a good idea in general, or would a different approach be better? Adjust the
> requirements where justified, clearly call out each adjustment, and end with a
> recommended solution.

![Infographic, "Put the future where the story needs it": verdict BUILD after the pre-flight checks. Five panels: Bob Task Events and its three folds move together from Future Work to just after the worked example in How I use SASE; the move puts the remaining manual handoffs between Bob/Obsidian and SASE beside the workflow that reveals them; a timing gate sends the move before phase .12 or, if a check fails, after phase .13 closes; prose by default with at most one open note after sase-1xw is fixed; structural completion is not prose completion](future_work_merge_into_how_i_use_infographic.png)

## Bottom line

**Verdict: BUILD, now.** All five researchers independently said merge (mus "weakly in
favor, with conditions"; the other four plainly in favor). The lead concurs. **Do the
structural merge immediately, in the currently-open window before `bob-cli-xs.12`
(`migrate_pilot`) touches the vault.** Prose stays TODO for Bryan's own dictation.

This is cheap and reversible today precisely because *neither* section has prose yet:
the merge moves four `→` arrow lines, re-sections four records, deletes one empty
heading, and renumbers two others. Every week of delay risks losing the pre-migration
window and makes the move more expensive.

- **What moves:** the anchor `bob_task_events` and its three folds,
  [together and with hosts untouched](#keep-bob-task-events-as-an-anchor), to just after
  the worked example.
- **When:** [before the migration](#merge-before-the-migration), behind a mandatory
  [pre-flight gate](#step-0---pre-flight-gate). If any check fails, use
  [fallback T2](#fallback-t2) and wait for `bob-cli-xs.13` to close.
- **How it reads:** [ordinary closing prose by default](#prose-by-default-with-one-optional-callout),
  decided finally at dictation. At most one open `[!note]` callout, and only after
  `sase-1xw` is fixed.
- **What changes in the task:** [eight adjustments](#adjustments-to-the-task-requirements),
  four to the task's own wording and four added.
- **How to do it:** follow the [recommended solution](#recommended-solution), Steps 0–6.

## What the merge moves

Four records move from section `future` to `how_i_use_sase`: anchor `bob_task_events`
carrying folds `bead_lifecycle`, `files_not_tracked_by_a_vcs`, and `goals`. They land
after `example_bob_project_cancellation_fix`, the worked example. The post's
`## 5. Future work` disappears; §6→§5, §7→§6; the spine becomes six numbered sections
(within the 8–10 heading band earlier research wanted).
[The before-and-after beat diagram](#figure-preserve-the-beat) traces the anchor and its
three folds from Future Work to How I use SASE, after the worked example, with their
grouping intact.

<div id="figure-preserve-the-beat">

```mermaid
---
title: "Proposed: keep the beat, change its section"
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 16
    wrappingWidth: 210
---
flowchart LR
  subgraph CURRENT["Current: Future Work"]
    direction TB
      OLD["`**Bob Task Events**<br/>Bead Lifecycle<br/>Files not tracked by version control<br/>Goals`"]
  end
  subgraph PROPOSED["Proposed: How I use SASE"]
    direction TB
    EXAMPLE["`**Worked example**<br/>Project cancellation fix`"]
      NEW["`**Bob Task Events**<br/>Bead Lifecycle<br/>Files not tracked by version control<br/>Goals`"]
    EXAMPLE -.->|"followed by, proposed"| NEW
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OLD,EXAMPLE focus
  class NEW outcome
  class NEW proposed
  style CURRENT fill:none,stroke:#3B78C2
  style PROPOSED fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Keep Bob Task Events and its three folds together, immediately after the worked example in How I use SASE._

</div>

The lead confirmed the current arrow layout on 2026-12-14: §5 holds exactly the four
movable lines, anchor unindented, three folds indented:

```markdown
→ [[sase_blog_zettel/bob_task_events|Bob Task Events]]
  → [[sase_blog_zettel/bead_lifecycle|Bead Lifecycle]]
  → [[sase_blog_zettel/files_not_tracked_by_a_vcs|Files Not Tracked by a VCS]]
  → [[sase_blog_zettel/goals|Goals]]
```

## Why the merge is right

### Converged reasons

Strongest first:

1. **The four records are one seam in the exact workflow §2 demonstrates** (gem's
   framing, echoed by all): *where Bryan is still the manual glue between Bob/Obsidian
   and SASE*. The worked example literally began with a hand-typed prompt pointing at a
   Bob task ("See the `^fix-project-cancel` task in `~/bob/bob.md`…"). The honest next
   sentence after the example is "the first step was still me."
2. **The habit is real and growing** (cld's unique measurement): apollo launches naming
   a `~/bob` note + `^task` went from ~0% (Oct) → 9% (Nov) → 27% (Dec 1–13) → 41%
   (last 7 days). One machine, simple text match — **re-measure, athena included,
   before quoting any number in prose.**
3. **§5 is the post's thinnest, worst-placed section**: an empty-TODO,
   academic-appendix genre heading parked between "Why SASE is still NOT ready?" and
   the drafted wind-down ("running too low on time, money, and tokens"). Pitching a
   roadmap three paragraphs before that is tonal whiplash; the Conclusion's cue cards
   already forbid re-listing Future Work.
4. **It completes an existing pattern**: at least five other once-`future` records
   already live as folds inside the beat they relate to.
5. **It honors, not reverses, the 2026-12-08 annotations.** Bryan rejected folding
   `bob_task_events` into *Research Swarms*; this merge changes where the beat lives,
   not its weight or grouping. (mus rightly insisted the decision delta be recorded —
   see [adjustment 5](#adjustments-to-the-task-requirements).)

### The case against and its mitigations

The counter-arguments come from mus:

- **§2's "I do this today, with receipts" force must not be diluted.** Cap the aside and
  label it future in plain words.
- **The task's question mark shows Bryan is unsure about callouts.** Structure now,
  presentation decided at dictation.
- **This is the records' third move.** Make it the last until the whole-draft read.

## Where the reports disagreed

### Keep Bob Task Events as an anchor

**Does `bob_task_events` stay an anchor? Yes (4 of 5; adopted).** Keep the anchor + its
3 folds, hosts untouched.

grk alone proposed demoting it to a fold of the worked example and flattening the three
folds onto that host. Rejected for three reasons:

- **Grouping.** The schema forbids fold-of-fold, so demotion forcibly flattens and loses
  the beat's grouping — and Bryan explicitly asked for the files record to sit beside Bob
  Task Events.
- **Migration conflicts.** **Zero host changes means zero `migrate_pilot` conflicts** —
  gem verified the epic's Step-3 conflict rule turns any record whose `📎 Fold →` history
  disagrees with arrow evidence into a hostless `seed` on a review list; four host
  rewrites right before `.12` is the worst possible timing.
- **Meaning.** It conflates a completed, verifiable epic (`bob-cli-ux`) with unbuilt
  wishes under one beat.

[The host-conflict diagram](#figure-host-conflict-path) contrasts the two paths: keeping
the anchor and its folds avoids host changes, while Fold history that disagrees with arrow
evidence leaves a hostless seed to review.

<div id="figure-host-conflict-path">

```mermaid
---
title: "Why keep the anchor and fold hosts unchanged?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 20
    wrappingWidth: 220
---
flowchart TD
  KEEP["`**Recommended: keep hosts**<br/>Anchor and three folds`"]
  SAFE["`**No host-change conflicts**<br/>During migration`"]
  REWRITE["`**Rejected: demote anchor**<br/>Flatten folds; rewrite hosts`"]
  MISMATCH{{"`**History disagrees with arrows?**`"}}
  REVIEW["`**Hostless seed**<br/>Migration review list`"]
  KEEP -->|"avoids these conflicts"| SAFE
  REWRITE -->|"migration checks host evidence"| MISMATCH
  MISMATCH -->|"Yes: conflict rule applies"| REVIEW
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class KEEP focus
  class SAFE outcome
  class REWRITE,MISMATCH,REVIEW risk
```

_Keep hosts unchanged: conflicting Fold history and arrow evidence would otherwise turn records into hostless seeds for migration review._

</div>

### Merge before the migration

**Merge before or after the `bob-cli-xs` migration? Before, with a gate (adopted).**

cld and gem argued "now, strictly pre-`.12`"; cdx, mus, and grk leaned "after, through
the new typed operations." The before-camp wins on evidence:

- Phases 1–11 are code work in `bob-cli`/`bob-plugins` and never mutate the vault;
  `.12` is gated on the daily release train, so a real window exists (the lead
  [re-verified it is open](#live-state-verification) on 2026-12-14).
- The migration reads arrow lines as its source of truth: merging first means
  `migrate_pilot` simply inventories the new layout, and is spared migrating a section
  that is about to be deleted. cld rehearsed the full merge in a scratch vault: totals
  unchanged (75 records / 20 anchors / 51 folds / 3 cut / 1 seed / 71 arrows / 49 fold
  verdicts / 0 conflicts).
- Waiting costs: the task blocks on 13 epic phases plus a multi-host rollout, the epic
  plan itself says "the post never waits on this epic", and §2 dictation (sitting 4)
  is imminent.

The after-camp's risk is real but belongs in a
**mandatory [pre-flight gate](#step-0---pre-flight-gate) plus strict mutual exclusion**,
not in sequencing the whole task after the epic: `.12` asserts byte-identity of
`sase_blog_contents.md` mid-run and `.13` halts on arrow/cue disagreement, so touching
`~/bob` *during* `.12`–`.13` is forbidden. If the gate fails, fall back to
[T2](#fallback-t2): wait for `.13` to close, then move the beat in one Beats-sheet
`m`-move / batch envelope (arrow lines will already be retired).

### Prose by default with one optional callout

**Callout or prose? Structure now, prose default, one optional callout (adopted).**

Reports split (cdx/cld prose-first; grk/mus callout-first; gem callout-as-cue with
prose fallback). Consolidated position:

- **The merge decides structure only.** Record the presentation question as a writing
  cue on `bob_task_events`; the read-aloud / `just blog-preview` visual test at
  dictation time decides.
- **Default: ordinary closing prose.** The beat is the moral of the story just told;
  boxes signal skippable side content (Google notice guidance, GOV.UK inset-text/
  details guidance, Material's own description), and Bryan called this direction very
  important.
- **If a box wins at preview: exactly ONE open `[!note]` callout** with a spoken-voice
  title ("Where I'm still the glue" / "The loop I still do by hand"). Never four boxes;
  never collapsed (`-`); never `[!summary]` or an invented type like `[!future]` (both
  are structural publish blockers); keep footnote definitions and `→` lines outside it.
- **Hard gate: fix `sase-1xw` before any callout ships.** cld and gem independently
  proved `tools/blog_import`'s default Prettier pass (`proseWrap: always`) collapses
  every converted admonition onto its `!!!`/`???` header while every check exits 0 and
  every test passes `prettier=False`. Verified fix: emit one blank line after the
  header (plus a `prettier=True` regression test). PDF proofs render callouts fine, so
  a proof will NOT reveal this — only the fixed importer or a built-site inspection
  will. `sase-1xw` is READY; it is a blocker for callout drafting/preview only, not for
  the structural merge.

[The callout blind-spot diagram](#figure-callout-publishing-blind-spot) splits the two
paths a callout takes: PDF proofs render it fine, while the default Prettier pass
collapses it and every check exits 0.

<div id="figure-callout-publishing-blind-spot">

```mermaid
---
title: "Why can a PDF proof miss broken callouts?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 16
    wrappingWidth: 210
---
flowchart TD
  CALLOUT["`**Callout content**<br/>Considered for the closing beat`"]
  subgraph PROOF["PDF proof"]
    PDF["`**Callouts render correctly**<br/>Does not reveal this bug`"]
  end
  subgraph PUBLISH["Default blog publishing, before the fix"]
    PRETTIER["`**Prettier formatting**<br/>proseWrap: always`"]
    BROKEN["`**Collapsed admonition**<br/>Content joins its header`"]
    CHECKS["`**Checks still pass**<br/>Bug is not caught`"]
    PRETTIER -->|"collapses converted content"| BROKEN
    BROKEN -->|"escapes existing checks"| CHECKS
  end
  CALLOUT -->|"rendered in proof"| PDF
  CALLOUT -->|"converted for publishing"| PRETTIER
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class CALLOUT,PRETTIER focus
  class PDF outcome
  class BROKEN,CHECKS risk
  style PROOF fill:none,stroke:#2E7D4F
  style PUBLISH fill:none,stroke:#C0392B
```

_A good PDF proof cannot validate website callouts: default publishing can collapse them while every check still passes._

</div>

## Adjustments to the task requirements

The task, `sase_blog_v1_draft#^merge-future-into-how-i-use`, reads:

> *"Merge 'Future Work' section into 'How I Use SASE' section! / Use a
> callout/admonition or something like that for these when I eventually write that
> section? / This work should be performed in parallel (make sure we add notes to that
> bead if necessary) with the bob-cli-xs epic bead."*

Each change to it is called out explicitly:

1. **"Merge the section" → move one beat and delete the heading.** The anchor and its
   three folds move together, identities, hosts, and dated notes preserved. No new
   record, no host rewrites, no reversal into Research Swarms.
2. **"Use a callout/admonition … for these" → at most one presentation unit, prose
   default, gated on `sase-1xw`** (see
   [the callout decision](#prose-by-default-with-one-optional-callout)). "These" must not
   become one box per record.
3. **"In parallel with bob-cli-xs" → parallel with phases 1–11 only; strict mutual
   exclusion with `.12`/`.13`; pre-flight gate mandatory.** Uncoordinated vault writes
   during the migration break fingerprint/byte-identity checks and trigger rollback.
4. **"Add notes to that bead if necessary" → it is necessary.** Concrete note text is in
   [Step 5](#step-5---coordination-notes), posted to `bob-cli-xs`, `.12`, and `.13`.
   Without it the migration's plan references ("§6"/"§7", 15 section choices) silently go
   stale; gem confirmed `prose_binding` matches headings by words not numbers, so code
   survives, but the phase agent needs the new baseline to avoid second-guessing.
5. **Added: record the decision delta.** `future_work_shape = promote_in_future`
   (accepted on `plan:202612/sase_blog_anchor_fold_cut.md`, 2026-12-08) is why §5
   exists. Supersede it explicitly — dated notes on the four records naming
   `merge_into_how_i_use` and pointing at this research — never silently violate it.
   Include the revert condition: if the aside drags when §2 prose exists, restore §5
   or (better fallback, per mus) move the beat to the Conclusion.
6. **Added: writing contract for the eventual prose.** ~130–180 words total (hard cap
   ~200), zero §3 jargon (no `TaskTriage`, bead-state names, `sase artifact create`,
   `@file:`; say "task", "work item", "my Launch click"), explicit future labeling in
   the first sentence, shipped-vs-wish split preserved per record (see
   [the fact table](#facts-the-eventual-prose-must-respect)). Role split:
   `bob_task_events` carries the experience; `bead_lifecycle` one sentence (importing a
   task ≠ permission to launch it); `files_not_tracked_by_a_vcs` one sentence (retain
   which private notes informed the work, with access control); `goals` one clause,
   **first to cut** (ledger shipped, 0 goals across all 10 projects — admit it).
7. **Added: hygiene bundle** (same envelope): fix the stale `how_i_use_sase` schema
   description ("…the kinds of tokens I spend" — `types_of_tokens` was cut Dec 8);
   fact-update the files record's privacy hedge (`sase-1wz` fixed 2026-12-12 via
   `sase-1xe.1`; real remaining gap = automatic read-time capture; `[VERIFY]` release
   on publish); fix §-number cue references in `fighting_slop.md` ("§3 and §5 own
   that") and `sase_is_too_complex.md` ("§6 owns them"); cancel the now-obsolete
   `sase_pre_blog` task "Review all post-blog tasks for the Future Work section" with a
   dated note; drop sitting 9 (the 2026-12-19 Future Work dictation — sitting 4
   absorbs it).
8. **Added: structural completion ≠ prose completion.** Do not mark any of the four
   records placed; §2's TODO stays; Bryan's voice writes the beat.

## Facts the eventual prose must respect

Condensed fact-check (gem re-verified Dec 13; cdx audited the code paths):

| Topic | Ships today | Still a wish |
| --- | --- | --- |
| Bob → SASE | GitHub-issue mirroring → `open` task beads | Any Bob/Obsidian awareness ("obsidian" absent from SASE's `src/` and `docs/`); `#sase` tag → bead → evidence back |
| Launch | Full triage lifecycle; human Launch click; direct `sase bead work` | A policy for which imported tasks may start an agent without a click |
| Files | Explicit artifact capture; launch-time `@file:` with CaptureGate (privacy bug fixed 2026-12-12, `[VERIFY]` release) | Automatic read-time snapshots of out-of-repo files, with access control |
| Goals | Rust goal ledger (`decisions:goal-ledger`); host-binding accepted (`decisions:goals-host-binds`) | Binding unbuilt; 0 goals in use; the wish is Obsidian goals, not a second store |

Never: present `bob-cli-xs` as the Bob integration (it is writing machinery); claim
snapshots don't exist; claim goals are unbuilt (built and unused); dollar figures or
speedup claims; re-list future work in the Conclusion.

## Live-state verification

The five reports were written 2026-12-13 evening. The lead re-verified the decisive facts
on 2026-12-14:

- **The pre-migration window is still open.** `~/bob/sase_blog_zettel.md` has no
  `prose:` binding; `## 5. Future work` still sits at `sase_blog_contents.md:146`; no
  `bob-cli-xs` agent is running (only an unrelated `bob-cli-xr` epic). `bob-cli-xs.12`
  depends on phases 3–6 plus multi-host binary currency via the daily release train, so
  it cannot have started. Caveat from cld, confirmed: **bead status is useless as a
  progress signal** — every `bob-cli-xs` phase has shown `IN_PROGRESS` since launch
  (preassigned), so the [pre-flight gate](#step-0---pre-flight-gate) must check the vault
  and the agent list, not bead status.
- **The callout publishing bug already has a bead: `sase-1xw`** (READY, small, bug),
  filed by researcher cld at 2026-12-13 19:03 EST, linked to `sase-1x2` (a related
  blog_import publish-gate gap). gem independently found and verified the same defect
  (its report has the fullest root-cause trace). **Do not file a second bead** —
  corroborate `sase-1xw` if anything, per `/sase_new_task` duplicate rules.
- **The `@file:` privacy-bug discrepancy between reports is resolved: both IDs are
  real.** `sase-1wz` is the bug bead (closed done 2026-12-13); `sase-1xe.1` is the epic
  phase that fixed it (CaptureGate, closed 2026-12-12). Follow-ups `sase-1xi` and
  `sase-1xj` remain open, and the fix is on master but not in a tagged release —
  carry a `[VERIFY on publish]` marker, not a present-tense "this is fixed" claim.
- **The current arrow layout is confirmed**, as shown in
  [what the merge moves](#what-the-merge-moves).

## Recommended solution

Run Steps 0–6 in order. Fallback T2 applies only if Step 0 fails.

### Step 0 - Pre-flight gate

Abort → [fallback T2](#fallback-t2) if any check fails.

- `grep '^prose:' ~/bob/sase_blog_zettel.md` prints nothing.
- `sase agent list -j` shows no `bob-cli-xs` agent.
- `bob albums sync -d` reports clean.

Do not trust bead statuses.

### Step 1 - Re-section the four records

Use `bob records update` (never hand-edit record YAML; dry-run first):
`-s section=how_i_use_sase` on `bob_task_events`, `bead_lifecycle`,
`files_not_tracked_by_a_vcs`, `goals`, each with a dated note carrying its writing cue
(gem's Step-1 notes and cld's cue cards are both good source text; merge: job, budget,
jargon ban, shipped-vs-wish facts, supersession of `future_work_shape`). Add the
fact-update note on the files record here.

### Step 2 - Album schema

In one `bob albums update` envelope: remove the `future` section choice; rewrite the
`how_i_use_sase` description (e.g. "My own workflow: research swarms, one real epic, and
the step I still do by hand."). Then `bob albums sync` — expect it to delete
`tracks/section/future.md` and rewrite the neighbor walk lines (gem verified zero authored
inbound links to the future track).

### Step 3 - Edit the contents file

Edit `~/bob/sase_blog_contents.md`, structure only:

- Move the four arrow lines verbatim (indentation intact — it encodes hosts) to under §2,
  after the `example_bob_project_cancellation_fix` line with a blank line between anchors.
- Delete `## 5. Future work` + its TODO.
- Renumber `## 6.`→`## 5.`, `## 7.`→`## 6.`.
- Run `bob prose format sase_blog_contents`.

No prose.

### Step 4 - Verify

- `bob albums check -f json` and `bob records check -f json` report 0 findings.
- `bob albums sync -d` is clean.
- `bob prose outline` shows 14 sections with drafted §5 (SWEs) and §6 (Conclusion).
- The post diff shows only moved lines, the removed heading, and two renumbered headings.

### Step 5 - Coordination notes

Post to `bob-cli-xs`, `bob-cli-xs.12`, `bob-cli-xs.13` (`-P bob-cli`), based on gem's
text:

- New baseline: 14 section choices (`future` removed; 15 again after `migrate_pilot` adds
  the SWEs choice), 75 records / 71 arrows / 49 verdicts / 0 host conflicts unchanged, the
  four records now ending `how_i_use_sase` with unchanged roles and hosts, `## 5./## 6.`
  renumbering.
- **Match drafted close sections by record id / heading words, not by number.**
- `retire_arrow_lines` should expect the four lines under §2 and none under a removed §5.
- Do not mark Future-Work records placed from a TODO heading.

### Step 6 - Cleanups

- Cancel the `sase_pre_blog` Future-Work review task (dated note).
- Update the two stale §-number cue notes in `not_ready` records.
- Drop sitting 9 from the drafting schedule.

`sase-1xw` proceeds on its own track (READY; possibly fixed together with `sase-1x2`) and
must land before any callout is drafted or previewed.

### Fallback T2

Only if [Step 0](#step-0---pre-flight-gate) fails: touch nothing in `~/bob` while
`.12`/`.13` are active; after `.13` closes, move the beat in one Beats-sheet `m` move or
one batch envelope (anchor + folds move together; arrows already retired), remove the
`future` choice, delete/renumber headings, same notes and cleanups.

## Open questions

Each has a recommended default:

| Question | Recommended default | Alternative |
| --- | --- | --- |
| Callout or prose in §2's closing beat? | Prose; decide finally at dictation via read-aloud + `just blog-preview` | One open `[!note]`, only after `sase-1xw` lands |
| Keep `goals` in the beat? | Yes, one clause, first to cut if over budget | Cut now, or move under `not_ready` after the epic |
| Keep `bead_lifecycle` beside the anchor? | Yes (host unchanged) | Move to §3.4's gate anchor — rejected: already the heaviest anchor (7 folds) |
| When to run? | Now, pre-`.12`, behind the Step-0 gate | T2 after `.13` closes |
| `sase_pre_blog` review task? | Cancel with dated note | Flag for Bryan only |
| Quote the launch-count trend in prose? | Not until re-measured on apollo + athena | Drop the stat entirely |
| Supersession form for `future_work_shape`? | Dated notes on the four records naming this research | A one-decision tale |

## Report provenance

**Date:** 2026-12-14 · **Lead:** consolidation of five independent reports (cdx, cld,
grk, mus, gem) plus the lead's own live-state verification.

- **cdx** — deepest code audit (mirroring, capture gate, goal ledger); stale-claims
  correction table; converter smoke test; post-migration record-state table.
- **cld** — launch-trend measurement; scratch-vault rehearsal of the full merge; found
  and filed `sase-1xw`; cue cards; the §6/§7-by-name coordination note; found the
  `sase_pre_blog` stale task and `sase-1wz` fix commit.
- **grk** — genre argument (essay vs IMRaD), spine word counts, `future_work_shape`
  supersession requirement, publish-pipeline allowed-types details, decision diagrams
  (in its report's PNGs).
- **mus** — the strongest case *against* (credibility dilution, third move in a week),
  the anchor-weight condition, and the Conclusion fallback + revert condition.
- **gem** — fullest verified ground state (counts, inbound links, `bob-cli-xs` phase
  mechanics, host-conflict rule), the Prettier root-cause trace, hygiene drift list,
  and the T1/T2 gate structure this report adopts.

Governing decisions consulted: `decisions:goal-ledger`, `decisions:goals-host-binds`,
`decisions:corpus-before-mechanism` (sase); `sections_six_seven`,
`retire_arrow_lines`, `decisions:prose-notes-are-owned-prose` (bob-cli, via reports).
The plan decision this task supersedes is `future_work_shape` on
`plan:202612/sase_blog_anchor_fold_cut.md`. Beads verified live by the lead:
`sase-1xw` (READY), `sase-1wz` (closed), `sase-1xe.1` (closed), `bob-cli-xs.12`
(preassigned, not started).
