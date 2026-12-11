---
title: Beyond the Agent Harness — what the Conclusion needs
researcher: research.92.grk
date: 2026-12-11
---

# Beyond the Agent Harness: what to know before writing the Conclusion

> **Researcher:** `research.92.grk` · **Date:** 2026-12-11 · Independent of this swarm's peer reports.
>
> **Query:** Excellent, concise summary of Lei Hua, *Beyond the Agent Harness: Boundary Criteria for Software-Factory Orchestration — A Single-Operator Case Study* (arXiv:2611.06946, 3 Nov 2026), aimed at writing the SASE blog post's Conclusion. Context: `research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md`.

## Bottom line

Hua's paper is a **layer-assignment rule** for software-factory machinery. It is silent on engineers' jobs, careers, and the profession. That silence is the usable fact for the Conclusion.

Use it as **private contrast**, not as a citation:

1. **Beat 1 (factories).** "Software factory" is already a crowded 2026 term (a vendor, a maturity scale, an orchestration layer). Hua's contribution is a *rule for which layer a mechanism belongs to*. Keep the spoken claim personal ("my work narrowed to building the factory"). The paper does not underwrite "the ONLY job left for us" as a prediction about the profession.
2. **Do not link the paper in the Conclusion.** The cue cards already spend the two outward-link slots (Harjot Gill in beat 1; the decisions link in beat 3). Naming arXiv:2611.06946 would be a third, and it would recap a literature the section does not own.
3. **The stealable idea, if any, is the run boundary** (one session, dispatch to terminal status) plus the split of a failure into origin / control gap / fix. That is what "steal the ideas" in beat 2 can mean. Leave System F, E1–E7 numbers, κ scores, and the seven hypotheses out of the post.

Library check: 1 of 1 candidates already in your library (0 finished). Queued since 2026-12-03 under `sase_blog#^ref-beyond-the-agent-harness`; Highlights snapshot shows 0 comments.

## Bibliographic identity

| Field | Value |
| --- | --- |
| Title | *Beyond the Agent Harness: Boundary Criteria for Software-Factory Orchestration — A Single-Operator Case Study* |
| Author | Lei Hua, independent researcher (PhD affiliation line; `lhua0420@gmail.com`) |
| Venue | arXiv:2611.06946v1 [cs.SE], submitted 3 Nov 2026; 37 pages, 3 figures; CC BY-style arXiv non-exclusive license |
| Case | "System F": one operator, six healthcare / elderly-care projects, three selectable agent harnesses, shared runners; platform history ~2026-09-06 to 2026-10-03 |
| SASE | Zero mentions. Hua did not study this project. |
| Naming note | "Factory" is also factory.com (formerly factory.ai). Hua disclaims affiliation and uses the word generically. |

The author's own one-sentence claim, from the abstract: the existence of a layer above the coding-agent harness is established; **what was missing is a rule for deciding which layer a mechanism or a failure belongs to.**

## The one idea that matters

A **run** is one agent-harness session, from dispatch of a task to that session's terminal status (success, failure, cancellation, or unknown). Sub-agents spawned and joined *inside* that session still belong to the run, so in-session orchestration is agent-harness machinery.

Given a mechanism (code, rule, config item, process step), tests fire in a **fixed order and stop at the first hit**:

1. **R-P (Plant).** An infrastructure resource or its state (machines, network, caches, credential stores). A *policy over* a resource — a cap, a lock, a cleanup rule — is factory, even though it talks about plant.
2. **C3 (Domain).** It must change when the application domain changes (an industry, or a functional domain such as payments). A medical project's named SQL-config reviewer is domain *even when the factory enforces it*.
3. **C2 (Factory harness).** It coordinates two or more runs; **or** it holds state that one run writes and a later run reads; **or** it is selected, parameterised, or updated from other runs' outcomes. A static artefact every run merely loads (harness code, tool definitions, a fixed instruction file) does **not** become factory by persistence alone.
4. **C1 (Agent harness).** It concerns only a single run: tools, context, permissions, sandbox, the loop.
5. **R-M (Foundation model).** Generated content is wrong although inputs and tools were correct, independently of the harness.

**Reader question:** Which layer does this mechanism belong to?

**Caption:** Tests fire in a fixed order and stop at the first hit. "Cross-run" here is C2's three clauses (coordinate runs, hand state to a later run, or update from run outcomes). A policy over a plant resource still lands in the factory harness.

![Layer-assignment procedure: plant, domain, factory harness, agent harness, then foundation model](layer_assignment.png)

Rendered with `@mermaid-js/mermaid-cli` 12.0.0; measured 687.8 × 816 px, fit scale 94.9%.

Hua's definition of the factory harness (analytical, not lexical): the layer *between* the agent harness and the domain layer that organises runs into a production process that is verifiable, recoverable, and continuously deliverable. Responsibilities he lists: scheduling and resource locks, persistent state across runs, **verification the agent cannot reach**, failure classification and repair budgets, environment preflight, and human intervention points. Structure is meant to be domain-independent; rules and evaluations are hypothesised to drift toward the domain once that structure has converged (H4, H5 — untested).

The five-layer stack (Domain / Factory harness / Agent harness / Foundation model / Plant) is an **analytical layering for assignment**, not a call graph or a deployment topology. Domain sits *above* the factory as a pluggable input, not inside it as configuration. Plant is its own layer because a quality result in the case changed with the sandbox (E3), and an E1 calibration batch had to be thrown out when `HOME` differed across backends.

## Failures are three questions

For an incident, origin, missed control, and remedy often sit in different layers:

| Field | Question |
| --- | --- |
| `DEFECT_ORIGIN` | Earliest cause whose correction alone would have prevented the failure |
| `CONTROL_GAP` | Layer whose control should have caught it, or `NONE` if it was contained |
| `FIX_LAYER` | Layer whose artefact the remedy actually changed |

A missing gate is a **control gap**. It does not move the origin. Without that rule, every failure a factory gate *could* have caught would be counted as a factory failure, and H3 ("most failed deliveries originate in factory or plant") would be true by construction.

Plant origin requires **positive evidence**: the same code behaves differently when only the environment changes, or the record names the cause (quota, regional block, network, disk, missing binary). An unmodified baseline that fails the same way in the same environment shows only that the failure is not a new regression.

This split is the paper's second main contribution. It is also the cleanest private analog to SASE receipts and triage: a red `just check` can be plant, factory, agent-harness, or model, and "we should have had a gate" is a different sentence from "the gate is where the bug was."

## What "software factory" already means in this paper's neighborhood

Hua searched arXiv, OpenReview, vendor, and practitioner blogs through 2026-11-02 and compared 14 works. The Conclusion writer needs the crowding, not the table. In this one paper's citations, the same two words already mean:

| Speaker | What "factory" names |
| --- | --- |
| Hua | Cross-run orchestration layer, with an assignment rule |
| Pento | Informal precursor of C1/C2: a harness runs one agent; a factory runs many against a backlog |
| Bhanot; Worthington-Bodart | The harness "becomes" a factory; improve the system, not the output |
| Factory.com (Factory 2.0) | Vendor product: signal → delivery → monitoring → new signals |
| Shapiro | Maturity scale whose last rung is a "dark factory": humans neither write nor review code |
| StrongDM | Same two rules as Shapiro's last rung |
| Uber | Agent-*attributed* PRs (>70%) and skill executions; Hua flags this as attribution, not a share of code |
| Sengupta et al. | The whole production system is a "harness"; "factory" is reserved for the larger system plus accumulated assets |
| Li et al. (ETCLOVG survey) | Cross-run persistence, multi-agent orchestration, and issue-to-PR pipelines stay *inside* the harness |
| de Macedo | A constitutive test for whether a *system is* an agent harness; orchestrators sit outside it |

Hua does not dispute Li et al.'s usage. He names the cross-run part separately because he hypothesises it needs different evaluation (H1). If H1 fails, he says the case for separate naming weakens.

**When Hua says a factory layer is unnecessary:** interactive single sessions, a human reviewing every change, and no shared persistent state, caches, or scarce resources. Shared repositories, caches, or runners create factory concerns even with a human on every diff. The layer becomes necessary when runs are unattended, numerous, or share resources and projects. Shapiro's dark factory is the limiting case, not Hua's own deployment.

**Hua's own human role** (from a prior talk, used only to motivate hypotheses): the operator reviews intent and acceptance evidence; repair budgets, failure classification, and back-off are automated. The one real medical-form delivery in E2 still had the operator in a relay, so it was not unattended. That is closer to the cue card's objection-answer ("someone still reviews, debugs, and talks to users — those become parts of the factory") than to Shapiro's "no human review."

## Evidence you can ignore at the sitting

All of this is real in the paper and none of it belongs in a 350–550-word Conclusion.

- **E1.** 48 runs, two backends of one agent family, same model. No observed functional difference. Author refuses a speed or cost claim (token accounting differs; caches were not cleared). This is a *backend* switch, not a harness comparison.
- **E2.** One real medical-form defect; operator in the loop; N=1.
- **E3.** Both System F and a desktop agent app fixed a stale-clarification bug against held-out checks; a self-test result changed with the sandbox; origin left **undetermined** because the report lacked test-level results and the baseline's environment.
- **E4.** Signed receipts (Ed25519 / SSHSIG) on a host outside the agent sandbox, close to Proof-or-Stop (Huang et al., arXiv:2607.14890). Rejection matrix works on the drills. Trust model is weaker than SLSA Build L3: checks and publication share a VM and system user; the scheduler holds an administrator token. No production frequency, so no false-pass-rate claim.
- **E5.** Three harnesses invoked through one factory interface in disposable repos. Failures were quota, regional 403, output format — the *kind* of thing a factory layer has to handle. N is 1–3 per harness.
- **E6.** ~40 platform fixes in a 2026-10-01 log, classified as factory by the author *before* the codebook existed.
- **E7.** Author's earlier talk. Motivates hypotheses only.

**Reliability check (the paper's own caution, §6 and §10):** two model coders of the same family, same descriptions, frozen manual v1.0, 46 held-out units. They agreed on all 26 mechanism layers and on 18–19 of 20 incident fields (κ 0.86–0.93), and they also agreed that 8–13 of 20 incident fields were undetermined or unrecorded. Each flagged about half of all units as ambiguous, mostly for missing information. A v1.1 revision that separates mechanism classification from incident attribution removed the conflicts it targeted and **agreed less** on a sensitivity re-coding (κ 0.78–0.93). Hua's own last words: agreement is neither accuracy nor usefulness; human coders have not been tested; utility (better repair decisions) is untested.

**H1**, the nearest scientific neighbor of the factory thesis: with the model fixed, switching the agent harness changes functional outcomes *less* than adding or removing a factory mechanism such as an external verification gate. E1 is consistent with the first half only. HoH reports outer-loop gains over fixed harness–model pairs, with extra compute, and does not hold the harness fixed while toggling a gate. H1 is a **mechanism-effectiveness** hypothesis. It is not a claim about what job software engineers have left.

## Private SASE mapping (keep out of the post)

The Conclusion forbids SASE vocabulary. This mapping is so the spoken factory sentence does not accidentally describe a different object than the one the body built.

| Hua layer | SASE mechanisms that satisfy the test | Governing decisions |
| --- | --- | --- |
| Agent harness (C1) | One provider turn: tools, sandbox, the loop; in-turn sub-agents; static instruction bundles every run merely loads | `decisions:adapters-normalize-harnesses`, `decisions:instructions-per-invocation` |
| Factory harness (C2) | Monitors, gates, sessions, host-owned completion, ToolRun receipts, numbered workspace clones, scheduler, beads — anything that coordinates runs or hands state to a later run | `decisions:single-turn-agents`, `decisions:host-owned-completion`, `decisions:receipts-prove-before-they-skip` |
| Domain (C3) | Project memory, domain tests, compliance rules that would change if the product domain changed | — |
| Plant (R-P) | Machines, runners, network, caches | — |
| Model (R-M) | Wrong generation with correct inputs and tools | — |

SASE's single-turn contract is C1 for the *occupying process* and C2 for *continuation*: the successor run is a later run, so monitors and handoffs are factory mechanisms in Hua's sense. That is why "building the factory" is a fair private gloss of what SASE actually is. It is still a gloss of a *system*, not of a profession.

## Beat-by-beat use

From the cue cards: three beats, spine order, ~350–550 words; no SASE vocabulary; synthesis over summary; last line written first.

### Beat 1 — factories (~200–280 words, including the two folds)

The cue card's spoken core: "Building the software factory is the ONLY job left for us," with the cost immediately, one sentence for the obvious objection, then monorepo as lived cost and recursive improvement as kicker.

Hua changes three things about how that sentence can be said:

- **"Software factory" will be heard as Hua's object** (cross-run orchestration), Shapiro's object (dark factory), or Factory.com's object (a product). A half-sentence of disambiguation is enough: you mean the compounding job of organising many agent runs so their work stays verifiable. Skip the five-layer stack.
- **Tighten "ONLY."** Hua's System F still has a human on intent and acceptance. The cue card's objection-answer (review, debugging, user conversation become parts of the factory) matches that deployment. Shapiro's last rung (humans neither write nor review) is a different, stronger claim. Pick one. The body supports the personal narrowing; it does not support the dark-factory rung.
- **Keep it first-person.** "My work narrowed to building the factory" is a report. "The profession's only remaining job is building factories" is a prediction Hua does not make and the album does not prove.

Skip: redefining the factory (the intro owns it), feature lists, speedup multipliers, Uber's 70% attribution figure, E1 times, "Not ready" recap.

### Beat 2 — tree shaker (~80–150 words)

Permission to borrow. The jelly is ideas, not the tool.

If this paper is in the room at all, the borrowable idea is the **run boundary plus three-field incidents** — a way to stop arguing about whether something "is a harness." It is not System F, not signed receipts, not the κ scores. Hua's own "steal" list is empty; he offers criteria and an evaluation agenda.

Shorten this beat first if the section runs long. Its "steal the ideas" overlaps beat 3.

### Beat 3 — out of tokens (~80–120 words)

No work for this paper. The ask is one GitHub issue aimed at the public decision records (recommended default). Hua is silent on venues, pauses, and v2.

## Traps

- **Citing the paper as support for the jobs claim.** It classifies mechanisms. The word "job" does not appear. "Engineer" is almost always "harness engineering."
- **Linking arXiv:2611.06946 in the Conclusion.** The two outward-link slots are already assigned.
- **Recapping the five-layer stack or C1–C3 in prose.** That is a second article. One disambiguating clause is the budget.
- **Collapsing Hua, Shapiro, and Factory.com.** Dark factory = no human write *and* no human review. Hua's case still reviews intent and acceptance. Factory.com is a company.
- **Quoting Uber >70% agent-attributed PRs as productivity.** Hua already flags it as attribution, not share of code. Volume is not productivity; the cue cards already ban speedup multipliers.
- **Treating model-coder κ as validation.** Hua says the opposite in his own conclusion.
- **Claiming SASE appears in the paper, or that System F is SASE.** Zero mentions; different operator, domain, and trust model.
- **Using H1 as the thesis.** H1 is "factory gates move outcomes more than harness swaps, model held fixed." That can privately stiffen your confidence that the outer layer is the leverage. It cannot be the spoken "ONLY job" sentence.

## Open questions that stay off the page

These are real in Hua and in the cue cards. They are sitting decisions, not Conclusion sentences.

- Personal narrowing versus universal prediction (cue card: the body supports the first).
- Review-as-part-of-the-factory versus Shapiro's no-review rung.
- What "out of tokens" means operationally (paused, maintenance-only, still the daily driver).
- Rename/rewrite tease: recursive fold or §4 opener, once.

## Sources

- Lei Hua, *Beyond the Agent Harness: Boundary Criteria for Software-Factory Orchestration — A Single-Operator Case Study*, arXiv:2611.06946v1 [cs.SE], 3 Nov 2026. HTML full text at `https://arxiv.org/html/2611.06946v1`; PDF at `https://arxiv.org/pdf/2611.06946`. Read for this report: abstract, §§1–10, Table 1, the E1–E7 writeups, the H1–H7 protocol, and the threats. Ancillary codebooks and coder JSON were listed, not re-run.
- Cue-card context (audited): `sase artifact read research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md`.
- SASE decisions (audited): `decisions:adapters-normalize-harnesses`, `decisions:single-turn-agents`, `decisions:instructions-per-invocation`; roster scan of `decisions:host-owned-completion` and `decisions:receipts-prove-before-they-skip` as named from those records.
- Library: `bob ref find` on `https://arxiv.org/abs/2611.06946` → `ref/papers/beyond_the_agent_harness.md`, queued, parent `sase_blog`. `bob ref show -c` returned 0 highlights and 0 comments as of 2026-12-11.
