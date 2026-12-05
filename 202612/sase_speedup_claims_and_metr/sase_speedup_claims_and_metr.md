# Why the research keeps saying "don't claim SASE makes you faster"

> **Research query:** Why do researchers keep saying that speedup claims for SASE
> shouldn't be made? In particular, `sase_blog_from_album_to_v1.md` says the
> "METR-style literature" makes this case unwinnable.

## Bottom line

- **This is a point about evidence. It does not say SASE is slow.** "Unwinnable"
  means you have no way to produce a speedup number that holds up when a skeptical
  reader asks "compared with what?". Meanwhile, the skeptic can rebut it with a
  single link to METR. The person making the claim has to prove cause and effect;
  the critic only has to point at a well-known study.
- **You keep seeing it because one argument has been carried forward.** It first
  appeared in cdx's launch-post research on Oct 7. Every later blog round (Nov 25,
  then three reports on Dec 4) repeats the same two METR facts and the same fix. That
  makes it consistent advice. It is not six independent discoveries.
- **The strongest reason is the 2026 result, not the 2025 one.** METR now marks its
  famous "19% slower" result as out of date and says speedups now seem likely. What
  still holds, and what matters most for SASE, is METR's February 2026 finding: its
  estimates are "unreliable for the fraction of developers who use multiple AI agents
  concurrently." Running many agents at once is SASE's whole workflow.
- **Recommendation:** keep the no-speedup rule. Replace the speedup claim with the
  case study the reports already propose: take one real task, time it, and show
  everything that went wrong (`^one-bob-e2e-feature`). If you cite METR, give the
  date and lead with the 2026 measurement problem, not the 2025 slowdown.

## Where the warning comes from

Each later report quotes or credits the earlier ones, so the table reads as a single
lineage.

| Date | Report | What it says |
| --- | --- | --- |
| 2026-10-07 | `202610/sase_launch_post_introduction/…__cdx.md` | *"A reason to avoid performance promises… session counts and subjective excitement are inadequate evidence for a productivity claim."* |
| 2026-10-07 | `202610/sase_launch_post_outline/…outline.md` | *Present "optimal experience" "as a design priority, not a measured result."* |
| 2026-11-25 | `202611/sase_blog_zettel_album_additions/…additions.md` | *"cdx's METR grounding is the reason to do this **instead of any speedup claim**."* |
| 2026-12-04 | `202612/sase_blog_zettel_album_round2/…round2.md` | *The timed case study is "endorsed by mus/grk/gem as the alternative to any speedup claim."* |
| 2026-12-04 | `202612/sase_blog_zettel_album_last_call/…last_call.md` | *"Date any METR citations… a transparent case study beats a causal number."* |
| 2026-12-04 | `202612/sase_blog_from_album_to_v1/…__mus.md` | *Honest timing "sidesteps speedup claims the METR studies… make unwinnable."* |

Seeing the warning this often shows how long it has persisted. It says nothing on
its own about how strong the argument is. The strength depends on the evidence below.

## What METR actually measured

![Developers' sense of AI speedup versus METR's measurements, 2025 and 2026](feelings_vs_measurements.png)

**Caption.** In 2025, developers believed AI saved them about a fifth of their time,
yet the measurement showed it cost them about a fifth. In 2026 the measured effect
leans toward a speedup, but both confidence intervals include zero, and METR calls
the data "only very weak evidence." Reproduce the chart with
`feelings_vs_measurements.py`.

| Row | Change in task time with AI allowed (negative = faster) |
| --- | --- |
| 2025: developers' forecast | −24% (belief) |
| 2025: developers' estimate afterward | −20% (belief) |
| 2025: measured, 16 devs, 246 tasks | **+19%** (95% CI +2 to +39) |
| 2026: measured, returning devs | −18% (95% CI −38 to +9) |
| 2026: measured, new recruits | −4% (95% CI −15 to +9) |

Three things in the METR work matter for SASE:

1. **The perception gap.** The 2025 developers *felt* about 20% faster while they
   were *measured* about 19% slower. Your own sense of being faster is exactly the
   kind of evidence this study showed to be unreliable.
2. **The 2026 measurement broke down.** Developers refused to take part because
   "they do not wish to work without AI." Between 30% and 50% held back tasks they
   did not want to do without AI. METR also said the estimates were "unreliable" for
   developers who run several agents at the same time.
3. **Even careful studies end up inconclusive.** METR's Nov 30, 2026 note randomized
   14 developers across two models on one fixed task. The result was a 1.81× speedup,
   but the 95% confidence interval ran from 0.98× to 3.70×, which is "not
   statistically significant." A single user with no control group cannot do better
   than that.

## Why every route to a number fails

<div id="figure-why-speedup-claims-fail">

```mermaid
---
title: "Why can't 'SASE makes me N× faster' be defended?"
accTitle: "Every evidence route for a SASE speedup claim fails"
accDescr: "A claim that SASE makes Bryan N times faster needs evidence. Self-report, before-and-after timing, agent output counts, and a controlled study each fail for a documented reason, so readers argue about the number instead of the ideas."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 10
    wrappingWidth: 135
---
flowchart TD
  Q{{"`**What backs the number?**`"}}
  FEEL["`**My own sense of speed**<br/>METR devs felt 20% faster; were 19% slower`"]
  HIST["`**Before vs. after SASE**<br/>Models improved in the same months`"]
  COUNT["`**Agent output counts**<br/>Tests passing ≠ mergeable work`"]
  RCT["`**A controlled study**<br/>N = 1; METR: parallel-agent timing unreliable`"]
  LOSE["`**Readers argue the number**<br/>One METR link rebuts it; the ideas get ignored`"]
  Q -->|"self-report"| FEEL
  Q -->|"history"| HIST
  Q -->|"throughput"| COUNT
  Q -->|"experiment"| RCT
  FEEL -->|"fails"| LOSE
  HIST -->|"fails"| LOSE
  COUNT -->|"fails"| LOSE
  RCT -->|"fails"| LOSE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q decision
  class FEEL,HIST,COUNT,RCT,LOSE risk
```

_Each of the four kinds of evidence fails on its own, and any one failure is enough to
move the discussion from SASE's ideas to arguing about the number._ Rendered size:
804 × 796 px; fit 81.2%. Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`. Rendered
copies: `why_speedup_claims_fail.svg` / `.png`.

</div>

- **Self-report** is ruled out by the perception gap above.
- **Before vs. after** confounds the tool with the models. All of SASE's development
  overlaps fast model progress. METR's long-task measure has doubled roughly every
  seven months, so a before-and-after comparison cannot tell how much came from the
  tool and how much from the models.
- **Output counts** such as beads closed, PRs, or commits measure activity, not
  value. In METR's review of 15 agent PRs on real issues, none was mergeable as-is,
  and each needed about 42 minutes of fix-up. Its March 2026 note found that
  automated graders rate agent PRs about 24 points higher than maintainers' merge
  decisions do.
- **A real experiment** needs many users and a control condition. SASE has one user,
  and METR says the parallel-agent mode is the part it cannot yet time reliably.

## What "unwinnable" does *not* mean

- **It does not mean SASE slows you down.** The 2025 slowdown measured Cursor with
  Claude 3.5/3.7 Sonnet in early 2025, in a single-agent IDE workflow. METR now calls
  that result out of date.
- **It does not mean you can't talk about benefits.** Specific, first-person,
  checkable statements are safe. Causal rates are not.
- **There is a small correction for later drafts.** Several reports present "19%
  slowdown" as if it were the headline fact. If you cite it, date it and note METR's
  out-of-date banner. The last-call report already asks you to date METR citations.

## What to say instead

| Instead of… | Say… | Why it holds |
| --- | --- | --- |
| "SASE makes me N× faster" | "Here is one real task: X human minutes, Y elapsed, and the step that broke." | The reader can audit it, and no comparison is implied. |
| "I ship far more now" | "My day moved from typing code to reviewing what agents produce." | It describes a change, not a measured rate. |
| "Parallel agents multiply my output" | "SASE is *designed* so many agents can run without me watching each one." | A design goal stated as a goal (the Oct 7 outline's rule). |
| "N commits in M months" | The same numbers, re-derived on publish day and framed as scale, not speed. | They are facts about the project, not a productivity claim. |

## Sources

**Date:** 2026-12-05. **Method:** searched the research repo for METR and speedup
mentions, read the passages through audited `sase artifact read`, and checked every
METR figure against the primary METR pages.

- **Research reports (this repo):** the six reports in the
  [lineage table](#where-the-warning-comes-from);
  `202610/sase_launch_post_reading_list/sase_launch_post_reading_list.md` (verified
  METR long-task doubling time of about 7 months);
  `202610/evals_through_goals_reading_list/evals_through_goals_reading_list.md`
  (0 of 15 mergeable; 42 minutes average fix).
- **METR (primary):**
  [Early-2025 AI experienced OS dev study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
  (2025-07-10; now marked out of date) ·
  [We are changing our developer productivity experiment design](https://metr.org/blog/2026-02-24-uplift-update/)
  (2026-02-24) ·
  [Algorithmic vs. holistic evaluation](https://metr.org/blog/2025-08-12-research-update-towards-reconciling-slowdown-with-time-horizons)
  (2025-08-13) ·
  [Many SWE-bench-passing PRs would not be merged](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/)
  (2026-03-10) ·
  [Measuring AI uplift on a fixed research task](https://metr.org/notes/2026-11-30-measuring-ai-uplift-on-a-fixed-research-task/)
  (2026-11-30; compares Fable 5 with Opus 4.6, not AI with no AI).
- **SASE memory:** `roster:decisions` was checked, and no decision governs public
  productivity claims.
