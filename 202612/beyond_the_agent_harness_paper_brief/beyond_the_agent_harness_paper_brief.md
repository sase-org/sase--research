# *Beyond the Agent Harness*: everything worth knowing before the Conclusion sitting

> **Research query:** What should I know about the "Beyond the Agent Harness" paper
> before writing the "Conclusion" section of the blog post? Summarize it concisely,
> focusing on high-value ideas, with the `sase_blog_conclusion_cue_cards.md` file in the
> research sidecar repo as context.

![Infographic: Beyond the Agent Harness as a map of responsibilities, failures, and limits — find the run boundary, keep three failure fields separate, know when factories matter, picture what the work becomes, and write with the evidence in view](beyond_the_agent_harness_paper_brief_infographic.png)

## Bottom line

1. **What it is.** Despite the title, the paper is a
   **[classification method](#the-paper-in-one-page)**: a rule for deciding which layer
   a mechanism or a failure belongs to — agent harness, factory harness above it,
   domain above that — plus a three-field failure-coding scheme, developed on the
   author's own one-person "software factory" (System F) and
   [checked only for *consistency* between two model coders](#evidence-and-limits).
   Hua explicitly does not claim the factory layer itself as a contribution; several
   systems already have one.
2. **What it is not.** It makes **no claim about engineers' jobs** (the word "job"
   doesn't appear; "engineer" is almost always "harness engineering"), no claim that
   factories outperform anything, and no tested result: all seven hypotheses are an
   evaluation agenda. Its own last words: *"Agreement is not accuracy, and neither is
   usefulness."* Nothing in it can be [quoted as "research shows."](#traps)
3. **Why it still matters for the Conclusion.** It doesn't support the thesis — it
   *sharpens* it. It gives you: a one-line operational definition of "the factory"; a
   model of what reviewing/debugging/user-talk become inside one;
   [the honest condition under which "ONLY" holds](#beat-1---factories---the-landing);
   the strongest counterargument (as the paper's own untested hypothesis); and a
   published mirror of your exact situation written in the opposite register —
   maximal hedging. The usable fact is its **silence on jobs**: the mechanism half is
   now described precisely by the literature, and the jobs half is yours to own as a
   lived claim.
4. **Don't cite it in the Conclusion**
   ([lead resolution](#researcher-disagreements-and-resolutions); 3 of 4 researchers,
   and the cue cards' link budget, agree). Beat 1's one outward link is the Harjot Gill
   episode; [beat 3](#beat-3---out-of-tokens---now-the-job-ask)'s is the issues link.
   Use the paper as private calibration at the sitting. Its real citation home is §1
   (`sase_is_a_meta_harness`, sitting 3), where the
   [meta-harness vs. factory-harness distinction](#private-sase-mapping) does actual
   work.

## The paper in one page

Paper: Lei Hua, *Beyond the Agent Harness: Boundary Criteria for Software-Factory
Orchestration — A Single-Operator Case Study*,
[arXiv:2611.06946v1 [cs.SE]](https://arxiv.org/abs/2611.06946), 3 Nov 2026. 37 pages,
single author (independent researcher), v1 only, not peer reviewed. Zero mentions of
SASE. Local copy: `~/bob/lib/papers/beyond_the_agent_harness.pdf` (queued in the
library since Dec 3, 0 highlights; the Dec 4 `sase listen` render failed, so there is
no audio edition — the [15-minute skim](#the-15-minute-skim) below is the fallback).

**The run.** A *run* is one agent-harness session, from dispatch to terminal status
(success, failure, cancellation, unknown). Sub-agents spawned and joined *inside* the
session belong to the run — so in-session orchestration is agent-harness machinery.
This is the whole razor: confined to one run = agent harness; coordinating or learning
across runs = factory; changes with the industry = domain.

**The factory harness (§3.1):** "the layer between the agent harness and the domain
layer that organises the runs of one or more agents into a production process that is
verifiable, recoverable and continuously deliverable." Its responsibilities:
scheduling and resource locks, persistent cross-run state, **verification the agent
cannot reach**, failure classification and repair budgets, environment preflight, and
human intervention points.

**Layer assignment.** Five tests fire in a fixed order and stop at the first hit:

![Layer-assignment procedure: plant, domain, factory harness, agent harness, then foundation model](layer_assignment.png)

*Tests fire in a fixed order and stop at the first hit. "Cross-run" is C2's three
clauses: coordinates ≥2 runs, holds state one run writes and a later run reads, or is
updated by logic that observes other runs' outcomes.* (Figure carried over from the
grk report; rendered with `@mermaid-js/mermaid-cli` 12.0.0, 687.8 × 816 px, fit 94.9%.)

Order rationale: Plant first because environment failures masquerade as quality
failures; Domain before Factory because a domain rule stays a domain rule even when
the factory enforces it. Two boundary rules matter most:

- **Persistence alone isn't factory.** A static artifact every run merely loads (a
  fixed instruction file, a prompt template, harness code) stays agent-harness. But a
  controller that *updates* that file from run outcomes is factory machinery.
- **A policy over a plant resource is factory.** A cache cap, a lock, a cleanup rule
  land in the factory even though they talk about plant.

**Failure coding (§3.3).** Each incident gets three *separate* fields:
`DEFECT_ORIGIN` (earliest cause whose correction alone would have prevented it),
`CONTROL_GAP` (which layer's check should have caught it, or NONE), and `FIX_LAYER`
(what the remedy actually changed). The load-bearing rule: **"a missing gate is a
control gap and does not move the origin"** — otherwise every failure a factory gate
*could* have caught counts as a factory failure, and the factory thesis becomes true
by construction. A factory fix does not establish a factory cause. Plant origin
requires *positive evidence* (same code, different environment, different behavior; or
a named cause like quota/403/disk) — equal failure counts in two environments prove
nothing.

## Evidence and limits

All of it stays out of the post.

**The case.** System F: one person is designer, operator, *and* evaluator (the paper's
own main threat to validity); six projects, concentrated in healthcare/elder care;
three swappable agent harnesses behind one factory interface; running since
September 2026; evidence cut-off covers about four weeks (202 commits).

| Item | What it shows | What it doesn't |
| --- | --- | --- |
| E1: 48 runs (12 frozen cases × 2 backends × 2) | Backend switch within one agent family, same model: no functional difference (10/10 both) | Not a harness comparison; no speed/cost claim (token accounting differed, caches not cleared) |
| E2–E3: two real defects | Held-out checks bound quality from below; a self-test result changed with the sandbox | N=1 each; operator in the loop ("delivery was not unattended"); E3 origin coded *undetermined* |
| E4: signed receipts (Ed25519) on a host outside the sandbox | Drills reject forged/stale/rebound receipts | No production false-pass rate; checks and publication share a VM; scheduler holds an admin token |
| E5: three harnesses swapped | Failures were quota, regional 403s, output format — "of a kind the factory layer has to handle" | 1–3 runs per harness; never a capability ranking |
| E6: ~40 platform fixes in the first month, mostly factory-layer | Factory problems occurred and were fixed | Classified by the author *before* the codebook existed |
| E7: lessons from the author's earlier talk | Agents edited tests → protected files; two schedulers fought → shared lock; cache grew → cap; one model writes, another reviews | Self-reported; motivates hypotheses only |

**Reliability check (§6).** Two model coders *of the same family* applied the frozen
v1.0 manual to 46 held-out units: 26/26 agreement on mechanism layers, 18–19/20 per
incident field (κ 0.86–0.93) — but 8–13 of 20 incident fields per coder were
"undetermined/unrecorded," each coder flagged about half of all units as ambiguous,
and the v1.1 revision that fixed exposed rule conflicts agreed *less* (κ 0.78–0.93).
Untested: human coders, accuracy, and whether the coding improves repair decisions at
all.

**Seven hypotheses (§7), none tested.** The two that matter:

- **H1:** with the model fixed, switching the agent harness changes outcomes *less*
  than adding or removing a factory mechanism (e.g., an external verification gate).
  This is the empirical form of "the factory is where the leverage is" — private
  confidence-stiffener, never the spoken sentence. If H1 fails, Hua says the case for
  naming the layer separately weakens.
- **H4/H5:** factory structure converges early, then the loop's output drifts to the
  domain layer (rules and evals). See the
  [counterargument below](#beat-1---factories---the-landing).

## What it changes about each beat

The cue cards' frame holds: spine order, ~350–550 words, no SASE vocabulary, one hedge
total, nothing the paper earns and you haven't. None of the paper's vocabulary goes on
the page — "runs," "C2," "plant," and "control gap" stay here.

### Beat 1 - factories - the landing

- **Disambiguate in half a sentence, no more.** "Software factory" is crowded by late
  2026: Hua's object (cross-run orchestration), Shapiro's *dark factory* (humans
  neither write nor review), Factory.com (a product), StrongDM, Uber. You mean the
  compounding job of organizing many agent runs so their work stays verifiable. The
  intro fold owns the definition; the Conclusion escalates "our next task" → "the
  ONLY job."
- **The objection sentence is modeled for you.** In System F: reviewing becomes
  reviewing *intent and acceptance evidence*; debugging becomes *classifying failures
  and turning them into gates* for the next run; talking to users becomes *the domain
  layer* (rules, eval sets, compliance boundaries). Caveat: the "reviews only intent"
  line comes from Hua's own earlier talk, and in his one real delivery the operator
  was still in the loop. Treat it as one practitioner's description that happens to
  match yours — not evidence.
- **The honest condition on "ONLY" (§9):** the factory layer adds little when work is
  interactive single sessions with a human reviewing every change and no shared state,
  caches, or scarce resources; it becomes necessary "when runs are unattended,
  numerous, or share resources and projects" (dark factory is the limiting case).
  That's the hinge: "ONLY" holds once your agents run unattended, in parallel, across
  shared projects — which was your case, which is why SASE exists. It also keeps the
  personal account ("my work narrowed") cleanly separated from the universal
  prediction, exactly as the cue cards ask.
- **Know the strongest counterargument; don't spend the hedge on it.** H4/H5 predict
  the factory's structure converges and the job moves again — to whoever writes domain
  rules and evals. Two rebuttals you own: Hua's own data shows no convergence (~40
  factory fixes in month one; "no evidence yet that the structure has converged"), and
  ~19K commits in, neither does SASE. If you use it at all, it's the natural setup for
  the [recursive kicker](#the-recursive-fold): *the factory is never finished.*
- **Keep it first-person.** "My work narrowed to building the factory" is a report.
  "The profession's only remaining job is building factories" is a prediction Hua
  does not make and the album does not prove. If "ONLY" stays, own it as your thesis —
  a citation cannot do that work.

### Beat 2 - tree shaker

No real work for the paper here, and this beat shortens first if the section runs
long. One register note: if any of Hua's ideas is worth stealing *for yourself*, it's
the run boundary plus three-field incident coding — a way to stop arguing about
whether something "is a harness," and a clean private analog to receipts and triage
("we should have had a gate" is a different sentence from "the gate is where the bug
was").

### Beat 3 - out of tokens - now the job ask

**Update since the cue cards** (lead-verified today): the `out_of_tokens` record was
rewritten into the job-ask closer — not abandoned + issue intake at
`sase-org/sase/issues/new` (the Bug/Feature/Question chooser landed on master today) +
"if your company is hiring another **software factory worker**, I'd be grateful for an
introduction." grk's beat-3 guidance (decision-records ask) reflects the older state;
follow the job-ask report instead.

This makes the paper *more* relevant here than any single researcher assumed:
[E7](#evidence-and-limits) is the concrete, non-jargon picture of what a software
factory worker does — builds checks the agents can't game, locks and budgets so runs
don't collide, rules distilled from failures into gates on the next run. Use at most
one concrete noun of it if the job-ask sentence needs grounding. The paper is silent on
venues, pauses, and v2.

### The recursive fold

Prefer the sedimentation image over "self-improvement" phrasing (readers hear an
AI-takeoff claim): each failure becomes a rule that gates the next run; the factory is
never finished. That is Figure 2 of the paper and the lived shape of SASE's history.

## Traps

- **Citing the paper as support for the jobs claim** — it classifies mechanisms and
  never mentions jobs. Also: no link in the Conclusion at all (budget spent).
- **"Research shows" / numbers as findings** — κ scores, 10/10, E-counts all stay out.
  The κ agreement is same-family model coders being consistent, not validation; Hua
  says so himself.
- **Collapsing Hua, Shapiro, and Factory.com.** Dark factory = no human write *and* no
  review; Hua's own case still reviews intent and acceptance; Factory.com is a
  company. Pick which claim "ONLY" makes — the body supports the personal narrowing,
  not the dark-factory rung.
- **Quoting Uber's ">70% agent-attributed PRs" as productivity** — Hua flags it as
  attribution, not share of code. Volume isn't productivity: his 202-commit month and
  your ~19K commits both describe activity, not outcomes (consistent with the METR
  guidance already in the plan).
- **Recapping the five-layer stack in prose** — one disambiguating clause is the
  budget; the stack is a second article.
- **Using H1 as the thesis** — it's an untested mechanism-effectiveness hypothesis,
  not a claim about the profession.
- **Claiming System F is SASE-like evidence** — different operator, domain, trust
  model; zero mentions.

## Private SASE mapping

Keep out of the post. The Conclusion forbids SASE vocabulary; this is so the spoken
factory sentence describes the object the body actually built. My merge of the cld and
grk mappings — ours, not the paper's:

| Hua layer | SASE analogue | Governing decisions |
| --- | --- | --- |
| Agent harness (C1) | One provider turn: tools, sandbox, the loop, in-turn sub-agents; a *static* rendered `AGENTS.md` each run merely loads (persistence alone ≠ factory — it's a render target, not the source of truth) | `decisions:adapters-normalize-harnesses`, `decisions:instructions-per-invocation` |
| Factory harness (C2) | Scheduler/routines, monitors, gates, sessions, beads, host-owned completion, ToolRun receipts, model alias pools and auto-retry, memory agents write and later agents read, mentors/review on a different provider ("one model writes, another reviews"), research swarms | `decisions:single-turn-agents`, `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`, `decisions:receipts-prove-before-they-skip` |
| Domain (C3) | Per-project rules, tests, acceptance criteria, compliance boundaries | — |
| Plant (R-P) | athena, apollo, the Mac, the tailnet, provider quotas (a quota failure originates in Plant; the model-switch fix lands in Factory — a private wink for beat 3) | — |
| Model (R-M) | Wrong generation despite correct inputs and tools | — |

Two citable bonuses for §1, not the Conclusion: SASE's single-turn contract makes
Hua's run boundary *explicit* — whatever survives a turn (handoffs, monitors, gates,
beads, memory) is factory by construction, which is published support for single-turn
(as `sase_blog_zettel_claims_review` already noted). And Hua's "meta-harness"
(Omnigent-style composition of several harnesses) vs. "factory harness" (cross-run
verifiability and reliability) "can be stacked" — in those terms **SASE is both**,
which pairs with the spine's Omnigent footnote.

## Researcher disagreements and resolutions

1. **Cite in the Conclusion?** cdx allowed "one brief reference in the factory
   discussion"; cld and grk said no (link budget; the recap trap); mus suggested a
   contrast sentence. **Resolution:** no link in the Conclusion. The contrast can be
   *spoken* without a citation ("the factory literature now classifies the machinery
   precisely and says nothing about our jobs — that silence is where my claim
   enters"); the paper's citation home is §1 at sitting 3, which also satisfies cdx's
   "factory discussion."
2. **[Beat 3](#beat-3---out-of-tokens---now-the-job-ask) state.** grk described the
   decision-records ask; cld described today's job-ask rewrite. **Resolution:** cld is
   current — lead-verified against the consolidated job-ask report and today's
   issue-chooser commit on master.
3. **Emphasis on H4/H5.** Only cld framed convergence as the thesis's strongest
   counterargument; mus listed it; grk and cdx treated the hypotheses as ignorable.
   **Resolution:** keep it — it is the one objection a sharp reader can build from the
   paper itself, and both rebuttals (Hua's non-convergence, SASE's history) are
   already in hand.

No factual conflicts beyond these: the four reports agree, independently and in
detail, on the framework, the evidence, the reliability results, and the paper's
silence on jobs.

## The 15-minute skim

If you'd rather read it than trust this: Abstract (p. 1) → §3.1 definition (p. 4) →
Fig. 1 and the C1–C3 box (p. 6) → System F "Human role" paragraph (p. 9) → §9's last
paragraph (p. 24) → §10 (p. 24). Skip §6 and the appendices.

## About this report

Consolidated by the lead researcher, 2026-12-11, merging independent reports by `cdx`,
`cld`, `grk`, and `mus` (filed alongside as
`beyond_the_agent_harness_paper_brief__{cdx,cld,grk,mus}.md`; the layer-assignment
figure is grk's, review-carried by the lead) plus the lead's own verification: the
beat-3 job-ask state, the decisions roster read backing the mapping table, and the
figure render review.

The lead's restatement of the request: Create an excellent summary of the "Beyond the
Agent Harness" paper with the goal of understanding everything worth knowing before
writing the blog post's "Conclusion" section — concise, high-value ideas only. Context:
`research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md`.

## Sources

- Lei Hua, *Beyond the Agent Harness: Boundary Criteria for Software-Factory
  Orchestration — A Single-Operator Case Study*, arXiv:2611.06946v1 [cs.SE], 3 Nov
  2026 — read in full by cld (PDF, incl. appendices), grk, and mus (HTML), cdx (HTML +
  ancillary codebook v1.1).
- `research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md` —
  section brief this report calibrates against (audited read).
- `research:202612/out_of_tokens_issue_intake_and_job_ask/out_of_tokens_issue_intake_and_job_ask.md`
  — beat-3 job-ask rewrite and issue-intake verdict (audited read).
- SASE memory: `roster:decisions` (audited read, this turn); decision records named in
  the mapping table per grk's audited reads.
- Via cld (not re-verified): vault state as of today — close track incl. the
  `out_of_tokens` rewrite, spine §6 `TODO`, library/audio status;
  `research:202612/sase_blog_zettel_claims_review/...` (single-turn support note).
