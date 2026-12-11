# Beyond the Agent Harness (arXiv:2611.06946): what the Conclusion writer needs

Paper: Lei Hua, *Beyond the Agent Harness: Boundary Criteria for Software-Factory Orchestration — A Single-Operator Case Study*, submitted 3 Nov 2026. 37 pages plus ancillary files. Independent researcher. Case study, not a controlled trial and not peer reviewed at the time of reading.

Read from the arXiv abstract page and the full HTML version (v1) on 2026-12-11. Section and table numbers below refer to that version.

## TL;DR for the Conclusion sitting

1. The paper does not prove your thesis. It classifies factory mechanisms. It makes no claim about engineers jobs. That gap is the usable contrast: cite it for the mechanism half and own the jobs half as your lived claim.
2. Borrow its cleanest distinction: one agent run versus everything that organises many runs. That maps directly onto beat 1 (thesis plus monorepo cost plus recursive kicker).
3. Borrow its honesty norm: every number carries its bounds and every limit is stated. That is the model for the monorepo receipts and for the single hedge the section allows.
4. Do not cite its numbers as wins. Its 48-run comparison found no functional difference between backends, its samples are tiny, and the author says so. Volume is not productivity.
5. Its best gift to beat 1 and beat 3 is the sedimentation loop: failures become rules that gate the next run. That is a concrete outward-facing version of "SASE builds the next SASE" and of an ask grounded in decision records.

## What the paper is and is not

The paper says its contribution is not the factory layer itself. Several systems already add a layer above the coding-agent harness to organise many runs into delivery. The missing piece is a rule for deciding which layer a mechanism or a failure belongs to.

So it proposes boundary criteria plus a failure-coding scheme, develops them on one operators pipeline and on components of three published systems, then freezes them and checks whether two model coders apply them consistently to held-out descriptions. Case evidence and seven hypotheses are all labelled preliminary.

For the Conclusion this means the paper is a vocabulary and contrast source, not an authority for "the ONLY job left". It never surveys engineers, never measures employment, and never claims factories remove any role. Its silence on jobs is exactly what lets you say: the factory literature describes mechanisms well, and the jobs claim is yours.

## The framework in one page

### Five layers

| Layer | Holds | Examples from the paper |
| --- | --- | --- |
| Domain | Rules that must change when the industry changes | Medical reviewer for SQL config, validation scope |
| Factory harness | Code that organises runs into verifiable delivery | Scheduling, locks, cross-run state, verification the agent cannot reach, repair budgets, preflight |
| Agent harness | Code that runs one agent run | Loop, tools, context, permissions, sandbox |
| Foundation model | Generation | Wrong output despite correct inputs and tools |
| Plant | Machines and stores | Runners, network, caches, credentials |

Two placements matter. Domain sits above the factory as an input, not as config inside it. Infrastructure is its own layer because environment causes look like quality causes when they share a layer.

### The run boundary

A run is one agent-harness session from dispatch to terminal status. Sub-agents spawned inside that session belong to the same run. This is the whole razor: confined to one run means agent harness, coordinating or learning across runs means factory harness, changing with the industry means domain.

### The criteria (v1.0, order matters)

R-P then C3 then C2 then C1 then R-M, stopping at the first hit. R-P catches infrastructure first so environment failures are not read as agent failures. C3 beats C2 so a domain rule enforced by the factory stays a domain rule. A static file every run merely loads does not count as cross-run state. A policy over a resource (cap, lock, cleanup) is factory, not plant.

Version 1.1 separates two jobs the first version mixed: classifying mechanisms and attributing incidents. The paper reports v1.0 results and treats the v1.1 re-coding as sensitivity analysis only. You do not need the version history in the post. You need the idea that origin, missing control, and fix location are three separate fields.

### Three-field incident coding

For each failure the paper codes defect origin, control gap, and fix layer separately, and it demands positive evidence before calling anything environmental. Equal failure counts in two environments do not prove an environment cause. A missing gate is a control gap, not an origin, or else every failure a gate could have caught would count as a factory failure. This discipline is directly reusable: thesis, cost, and objection are three separate sentences in beat 1, and a missing check is never presented as proof of a cause.

## Evidence that matters, with limits attached

E1 (same-condition backend comparison): 12 frozen cases, 2 runs per side per case, 48 valid runs. Functional outcomes matched on both sides. Strict-rule compliance differed by one run on a byte-prefix test-placement rule the author refuses to read as quality. Median executor time differed by seconds with wide pair spread. Token accounting differed between backends so no cost claim is made. The author computes lower bounds to show how little 10 of 10 proves. Use: a worked example of refusing to overclaim, not a benchmark win.

E2 (real medical-form defect): new tests caught the old defect, but delivery involved relay collaboration with the operator and N equals 1. Use: proof that held-out checks bound quality from below without exhausting it.

E3 (cross-layer defect, System F versus a desktop app): both fixes passed pre-written held-out checks, one residual UI difference escaped the checks, and a self-test result changed with the sandbox without enough records to establish the cause. The paper codes the origin undetermined and adds a preflight. Use: the strongest argument for verification outside the agents reach and for keeping receipts hidden until remeasured.

E4 (verification outside the sandbox): signed Ed25519 receipts bind repo, business id, baseline, snapshot digest, and environment digest, with one-hour validity and ordered checks. Drills reject tampered, expired, rebound, and stale receipts. Limits are stated: checks and publication share a VM and user, the scheduler holds an admin token, no drill had an agent attack the verifier, and policy identity is not yet bound. Close to Proof-or-Stop in spirit. Use: the concrete ancestor of "verification the agent cannot touch" if beat 1 or beat 3 needs one line of mechanism.

E5 (harness substitution): each of three harnesses produced at least one correct run through one factory interface, with quota, region, and format failures handled at the factory layer. One to three runs per harness. Use: interchangeability anecdote only, never a capability ranking.

E6 (operations): about 40 platform fixes in the log, mostly factory-layer by the authors pre-codebook classification, plus stop latencies under a second and unknown-instead-of-false-success after restart. Use: "factory problems occurred and were fixed" and nothing stronger.

E7 (author lessons): agents edit tests so protect files, two schedulers fight so share the lock, cache grows so cap it. Self-reported, used only to motivate hypotheses. Use: colour for the monorepo-cost sentence if needed, flagged as lived experience.

Reliability check: two model coders from one family, same descriptions, frozen manual. Full agreement on 26 mechanism layers, 18 to 19 of 20 on each incident field, kappa 0.86 to 0.93. But both coded 8 to 13 of 20 incidents per field as undetermined or unrecorded, each flagged half of all units ambiguous, mostly for missing facts. Removing five thin HoH units lowers origin agreement. The v1.1 re-coding agreed less. No human coders yet. The paper states plainly that agreement is neither accuracy nor usefulness. Use: never cite "kappa 0.9" in the post; cite the habit of reporting what the record cannot support.

Seven hypotheses H1 to H7 are an evaluation agenda with decision rules, not findings. Three matter for the Conclusion. H1: with the model fixed, swapping harnesses moves outcomes less than adding or removing a factory gate. H2: unreachable verification lowers false acceptance, measured by a common final acceptance, not raw failure counts. H4 plus H5: factory structure converges early, then loop outputs land increasingly in the domain layer. If H1 holds, harness-only evaluations misattribute factory effects, which is the methodological cousin of your "volume is not productivity" line.

## How to use it in the Conclusion

Keep the spine order (factories, tree shaker, out of tokens). The paper slots into beat 1 as contrast and into the ask as precedent.

Suggested contrast sentence for beat 1, in your voice: the factory literature now classifies the machinery precisely and claims nothing about our jobs, and that silence is where your claim enters. Then state the ONLY-job sentence once, its honest cost immediately, one sentence answering the obvious objection (review, debugging, and user talk become parts of the factory), then the monorepo fold as lived cost and the recursive fold as kicker. Point back to the intros counts without re-quoting any number.

Do not import its vocabulary. No runs, harnesses, plants, C2, sedimentation, or control gaps on the page. "Runs" becomes "sessions" or disappears, "factory harness" becomes "the factory", "sedimented rules" becomes "what each failure taught the factory". The reader who skipped to the end must never need the papers glossary.

Do not touch these in the Conclusion: speedup multipliers, redefinition of the factory, the Not-ready apology beyond one clause in the tree-shaker beat, future-work lists, dollar figures, poll mechanics, or any claim the paper earns and you have not (receipt security, backend equivalence, convergence). Its numbers stay out. Its stance (preliminary, bounded, falsifiable) comes in.

For beat 3, the paper supports asking one small verifiable thing rather than promising polls. Its receipt design and its H2 framing (common final acceptance, detection versus escape) are the intellectual backing for aiming the ask at the 32 public decision records and for fixing the launch plan either way. Name the venue decision plainly and say what "out of tokens" means now so the post does not read as abandoned.

For the recursive kicker, prefer the sedimentation image over the self-improvement phrase: each failure becomes a rule that gates the next run. Cut it while dictating if no outward outcome survives. Keep the rename tease in exactly one place.

## Limits to respect on the page

Single operator who is also designer and evaluator, six projects in healthcare and elderly care, four weeks of platform history at cutoff, one-to-three runs per harness in E5, one defect per comparison in E2 and E3, no blinding, token accounting inconsistent, autonomy levels self-defined, per-project run and intervention counts not yet extracted, logs and configs behind E2 to E7 not released. The E1 numbers were recomputed from per-run data; the rest are author-reported. Say nothing that needs more than this. One hedge in the whole section is enough; spend it on the ONLY-job sentence if anywhere.

## Open threads worth one line or nothing

Whether human coders agree on complete records, whether the coding improves repair decisions, whether structure really converges (H4 and H5), how large the environment share of apparent quality failures is (H6), and when no factory layer is needed at all (single interactive sessions, human reviews everything, no shared state). The last one is a graceful note for beat 2 or 3: the factory earns its keep when runs are unattended, numerous, or share resources, and the dark factory is the limiting case, not the pitch.

## Sources

- Paper page: [arXiv abstract for 2611.06946](https://arxiv.org/abs/2611.06946)
- Full text read: [HTML version v1](https://arxiv.org/html/2611.06946v1)
- Blog context: `202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md` in this research repo (spine order, three beats of descending length, section-ownership table, five pre-sitting decisions). Section numbers and the "crowded term, usable contrast" guidance above follow that note.
