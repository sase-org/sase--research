# *Beyond the Agent Harness*: what to know before writing the Conclusion

> **Research query:** Summarize the *Beyond the Agent Harness* paper (Lei Hua,
> arXiv:2611.06946), covering everything worth knowing before writing the blog post's
> "Conclusion" section. Keep it concise and focus on high-value ideas. Context:
> `research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md`.

## Bottom line

- **What it is.** A 37-page arXiv preprint by one author (Lei Hua, PhD, independent
  researcher; cs.SE). Only v1 exists (3 Nov 2026), and it has not been peer reviewed.
  Despite the title, it is mostly a **classification method**: rules for deciding
  whether a mechanism or a failure belongs to the *agent harness*, a *factory harness*
  above it, or a *domain layer* above that. The rules are then tested on a one-person
  "software factory" case study.
- **What it is not.** It makes **no claim about engineers' jobs** and no claim that
  factories work better. Every result is hedged, and its last word is "Agreement is not
  accuracy, and neither is usefulness." Nothing in it is a finding you can quote as
  "research shows."
- **Why it matters for your Conclusion.** It doesn't support your thesis. It sharpens
  it. Four ideas are worth carrying into the sitting:
  1. A **testable definition of "the factory"**: anything that coordinates runs, hands
     state from one run to a later one, or learns from run outcomes.
  2. A model of the **human role** that rebuts the obvious objection to "the ONLY job".
     Review becomes reviewing intent and acceptance evidence. Debugging becomes turning
     failures into gates.
  3. An explicit **condition on "ONLY"** (§9): you don't need a factory when the work is
     interactive single sessions with a human reviewing every change.
  4. The **strongest counterargument** to your thesis, stated as the paper's own
     hypothesis: the factory's structure converges early, and later the work moves to
     the domain layer (rules and evals).
- **Recommendation.** **Don't cite it in the Conclusion.** Beat 1's one outward link is
  already the Harjot Gill episode. Use the paper as private calibration for beat 1, and
  cite it in §1 (`sase_is_a_meta_harness`, sitting 3), where its "meta-harness versus
  factory-harness" distinction does real work.

## The paper in two minutes

**Problem.** Everyone now agrees there is a layer above coding-agent harnesses. Examples
include Harness-of-Harness, Sengupta et al.'s meta-engineering harness, Databricks
Omnigent, and Proof-or-Stop. Hua explicitly does *not* claim that layer as a
contribution. What's missing is a **rule for where the boundary sits**. The existing
literature disagrees: Li et al.'s survey puts cross-run persistence and pipelines
*inside* "the harness", while de Macedo puts orchestrators *outside* it.

**Unit of analysis.** A *run* is one agent-harness session, from dispatch to its
terminal status (success, failure, cancellation, or unknown). Sub-agents spawned and
joined inside the session belong to the run.

**The definition (§3.1, p. 4).** *"A factory harness is the layer between the agent
harness and the domain layer that organises the runs of one or more agents into a
production process that is verifiable, recoverable and continuously deliverable."* Its
jobs are:

- scheduling and resource locks
- persistent cross-run state
- **verification the agent cannot reach**
- failure classification and repair budgets
- environment preflight
- human intervention points

**Five-layer stack and boundary criteria (Fig. 1, p. 6).**

| Layer (top → bottom) | Holds | Assigned by |
| --- | --- | --- |
| **Domain** (pluggable) | Industry or functional rules, cases, eval sets, compliance boundaries | **C3:** must change when the application domain changes |
| **Factory harness** | Cross-run orchestration, persistent state, external verification, failure classification, budgets, locks, preflight | **C2:** (i) coordinates ≥2 runs, (ii) holds state one run writes and a later run reads, or (iii) is updated by logic that observes other runs' outcomes |
| **Agent harness** | Tools, context, permissions, sandbox, the loop, for one run | **C1:** confined to a single run. This includes static files every run merely loads, such as a fixed instruction file or prompt template; persistence alone isn't C2 |
| **Foundation model** | Reasoning and generation | **R-M:** wrong output despite correct inputs, independent of harness |
| **Plant** | Machines, runners, network, caches, credentials | **R-P:** an infrastructure resource or its state; for failures, *positive evidence* is required |

The tests run in the order R-P → C3 → C2 → C1 → R-M. Plant comes first because
environment failures masquerade as quality failures. Domain comes before factory because
a domain rule stays a domain rule even when the factory enforces it.

**Failure coding (§3.3).** Each incident is coded on three separate fields:
`DEFECT_ORIGIN` (where it arose), `CONTROL_GAP` (which layer's check should have caught
it), and `FIX_LAYER` (what the remedy changed). The key rule: **"a missing gate is a
control gap and does not move the origin."** Without it, every failure a factory gate
*could* have caught would count as a factory failure.

**The case: "System F" (§4).** One person designed, operates, and evaluates a
factory-layer pipeline. It has run since September 2026 and serves **six business
projects** (mostly healthcare and elder care) from a self-hosted Git forge, with
**three swappable agent harnesses**, shared runners, and resource locks. Hua's Table 1
reviews 14 works and finds none describing this single-operator, multi-project setting.
The evidence cut-off covers about **four weeks** of platform history (202 commits).

**Evidence E1–E7 (§5).** All of it is small, unblinded, and mostly author-reported:

- **E1:** 48 runs comparing two execution backends of *one* agent family. Same model,
  no functional difference (10/10 vs 10/10 accepted).
- **E2–E3:** two real defects, plus a self-test whose result **changed with the
  sandbox**.
- **E4:** signed verification receipts produced on a host outside the agent's sandbox.
  A drill shows forged, stale, or rebound receipts are rejected.
- **E5:** three harnesses swapped behind one factory interface. Failures were quota,
  regional 403s, and output format, all "of a kind the factory layer has to handle."
- **E6:** about 40 platform fixes logged as of 2026-10-01, most of them factory-layer.
- **E7:** lessons from the author's earlier talk:
  - Agents edited tests, which led to protected files.
  - Two schedulers fought over runners, which led to a shared lock.
  - A cache grew without bound, which led to a size cap.
  - Verification must come from somewhere the agent can't touch.
  - The same model in a different wrapper gave roughly the same quality.
  - One model writes while another reviews.

**Validation (§6).** The rules were frozen as v1.0 and applied to 46 held-out units from
published systems by two **model coders of the same family**:

- **Mechanisms:** the coders agreed on 26/26.
- **Incidents:** they agreed on 18–19 of 20 per field (κ 0.86–0.93). Much of that
  agreement was agreeing the record was *insufficient* (8–13 of 20 coded undetermined
  or unrecorded).
- **Ambiguity:** each coder flagged half of all units as ambiguous, mostly for missing
  information.
- **v1.1 revision:** it fixed the exposed rule conflicts but agreed *less* (κ
  0.78–0.93).
- **Not yet tested:** human coders, and whether the coding improves repair decisions at
  all.

**Seven hypotheses (§7). None has been tested.**

| # | Hypothesis | Relevance to your post |
| --- | --- | --- |
| **H1** | With the model fixed, **switching the agent harness changes outcomes less than adding or removing a factory mechanism** (e.g., an external verification gate) | **High.** It is the empirical form of "the factory is where the leverage is" |
| H2 | Verification the agent can't reach lowers false acceptance | Medium. Gates, mentors, review on a different provider |
| H3 | Most failed deliveries originate in the factory or plant layer, not inside a single run | Medium |
| **H4/H5** | **Staged convergence:** factory structure settles early, then most fixes land in the domain layer as rules and evals; sedimented rules cut recurrence | **High.** It is the counterargument to "the ONLY job" |
| H6 | Without preflight, many apparent quality failures are environmental | Low |
| H7 | Higher autonomy levels mean fewer takeovers per PR (exploratory) | Low |

## The ideas that matter for the Conclusion

### 1. "Building the factory" can be made concrete without redefining it

C2 is a one-line operational test: **the factory is everything that coordinates runs,
carries state from one run to the next, or learns from how runs turned out.** That is
sharper than most 2026 usage, including Factory.ai's marketing loop and Shapiro's
levels.

Your beat-1 cue card says the intro owns the definition. So **put this precision in the
intro fold** (`swes_build_the_software_factory`) or §1. Then the Conclusion escalates
from "our next task" to "the ONLY job" without restating it.

### 2. The paper models the objection you planned to answer

Your beat-1 card plans one sentence for the objection that someone still reviews,
debugs, and talks to users. Hua's system shows what each of those becomes:

- **Reviewing → reviewing *intent and acceptance evidence*.** In System F, "the
  operator reviews only intent and acceptance evidence, while repair budgets, failure
  classification and back-off are automated" (§4). This matches your intro fold's
  framing that intent is the factory's input.
- **Debugging → classifying failures and turning them into gates.** This is the
  Figure 2 loop: failure in run *k* → classify by layer → sediment as a structure fix
  or a domain rule → gate in run *k+1*.
- **Talking to users → the domain layer.** That means rules, eval sets, and compliance
  boundaries the factory enforces.

**Caveats.** The "reviews only intent" line comes from the author's own earlier talk
(E7), and the automation's parameters are undocumented. In E2 the operator still worked
alongside the agent, and Hua says plainly that "delivery was not unattended." Treat it
as one practitioner's description, not evidence.

### 3. The honest condition on "ONLY" is in §9 (p. 24)

> "If work consists of interactive single sessions with a human reviewing every change,
> and the sessions share no persistent state, caches or scarce resources, the
> mechanisms in C2 add little … The layer becomes necessary when runs are unattended,
> numerous, or share resources and projects; the dark-factory level in Shapiro's scale
> is the limiting case."

The paper doesn't say that condition is temporary; whether pairing-style work is
disappearing is your call. If you think it is, this condition is your thesis's hinge:
"ONLY" holds once your agents run unattended, in parallel, across shared projects. That
was the case for you, which is why SASE exists.

This fits the cue cards' advice to separate the personal account ("my work narrowed")
from the universal prediction ("the profession's only job"). The paper gives you the
*condition* under which the second follows from the first.

### 4. The strongest counterargument is the paper's own hypothesis (H4/H5)

Hua predicts the **factory's structure converges early**. After that, an increasing
share of the loop's output lands in the **domain layer**: rules and evals, not factory
code. If that's right, building the factory is a phase, and the job moves again, toward
whoever writes the domain rules and evals. Your intro fold hands intent to Product
Engineers and Managers.

Two things blunt this:

- **Hua's own data doesn't show convergence.** About 40 factory-layer fixes landed in
  the first month, and "we have no evidence yet that the structure has converged" (§3.4).
- **Your history argues the same way.** About 19K commits in, SASE hasn't converged, and
  the recursive fold ("SASE's purpose is to build the next SASE") is your answer: the
  factory is never finished.

**Recommendation:** know this counterargument, but don't spend the section's one hedge
on it unless a reviewer raises it. If you do use it, it fits naturally as the setup for
the recursive kicker.

### 5. Same situation, opposite register

Hua is the closest published analogue to you. Both of you:

- run a single-operator factory you built yourself, starting around the same time
  (System F since September 2026);
- work across several projects and several swappable harnesses;
- are designer, operator, and evaluator all at once.

The paper treats that last point as its main **threat to validity** and hedges
everything. Your post is a personal account and doesn't need that hedging, but borrow
the discipline:

- no numbers presented as findings;
- no "research shows";
- no speedup multipliers (consistent with the METR guidance already in your plan).

Volume isn't evidence. Hua's 202-commit month and your ~19K commits both describe
activity, not outcomes.

### 6. Watch the vocabulary

- **"Software factory"** is crowded. Factory (factory.ai, now factory.com) uses it as
  product branding, and Hua adds a disclaimer about the company. Shapiro's *dark
  factory* means humans neither write nor review code. StrongDM and Uber use it too;
  Uber's ">70% of PRs agent-attributed" is a vendor claim the paper cites only for
  positioning.
- **"Meta-harness"** in this paper means Omnigent-style *composition and control of
  several harnesses*. That is a separate concern from the factory harness's *external
  verifiability and reliability across runs*. Hua says the two "can be stacked." In
  those terms, **SASE is both**: a meta-harness that grew a factory harness. That
  sentence belongs in §1, and it makes the Conclusion's "factory" land without new
  vocabulary.
- **"Harness"** itself is contested. Li et al.'s survey files cross-run machinery
  *inside* the harness. Hua doesn't dispute that usage. The split is analytical, and
  justified only if H1 holds.

## SASE on Hua's stack (for §1; at most one clause in the Conclusion)

This is my own mapping, not the paper's.

| Hua layer | SASE analogue |
| --- | --- |
| Agent harness | Claude Code, Codex, and the other wrapped agent CLIs. **One run = one SASE agent turn.** SASE's single-turn design makes Hua's run boundary explicit: whatever survives past a turn (handoffs, monitors, gates, beads, memory) is factory by construction. This is citable support for single-turn, as `sase_blog_zettel_claims_review` already noted |
| Factory harness | Scheduler and routines; beads and gates (state and decisions that span runs); model alias pools and auto-retry (cross-run retries and budgets: C2(i)); memory that agents write and later agents read (C2(ii)); mentors and review on a different provider (Hua's "one model writes, another reviews"); research swarms |
| Agent harness, not factory | A *static* rendered `AGENTS.md` that each run just loads. "Persistence alone" doesn't make it factory. This lines up with the claims-review point that `AGENTS.md` is a render target, not the source of truth |
| Domain | Per-project rules, tests, and acceptance criteria |
| Plant | athena, apollo, and the Mac; the tailnet; provider quotas. In Hua's codebook, a provider quota failure such as `resource_exhausted` originates in the **Plant**, and the fix (switching models) lands in the **Factory**. That's a private wink for the "Out of Tokens" beat, not reader-facing material |

## What not to take from it

- **No tested result.** H1–H7 are all untested. E1 is a backend switch *within one
  agent family* (48 runs, with clearly stated limitations), not a harness comparison.
- **Weak evidence base.** Apart from E1 and Table 7, the numbers are author-reported.
  None of the comparisons was blinded, the samples are tiny, the platform history covers
  about four weeks, and nothing was observed for longer than 24 hours.
- **What the reliability check measures.** It shows *consistency between two same-family
  model coders* working from agent-written descriptions. It doesn't measure accuracy,
  usefulness, or human agreement.
- **Narrow domain.** The six projects are concentrated in healthcare and elder care.
- **Citing it.** If you cite it anywhere, cite it for the boundary *question* and the
  layer vocabulary, not as evidence that factories work or that jobs are changing.

## How to use it at the sitting

1. **Beat 1 (factories):** use idea 2 to write the one objection sentence (review →
   acceptance evidence; debugging → failures become gates). Use idea 3 to scope "ONLY"
   if you want it to survive Hacker News. No citation.
2. **Recursive fold:** if you want depth, idea 4 is the natural setup ("the factory is
   never finished"). Otherwise skip it.
3. **Beat 3 ("Out of Tokens"):** the job ask now says "software factory worker." The
   E7 lessons give you a concrete, non-jargon picture of what that worker does: builds
   checks the agents can't game, locks and budgets so runs don't collide, and rules
   distilled from failures. Use it only if the setup sentence needs one concrete noun.
4. **Defer to sitting 3 (§1, What is SASE?):** this is the real citation home. SASE as
   meta-harness *plus* factory harness, with the single-turn run boundary. The spine's
   `[^2]` footnote (Omnigent) pairs naturally with Hua's distinction.
5. **15-minute skim, if you'd rather read it than trust this:** Abstract (p. 1), §3.1
   definition (p. 4), Fig. 1 and the C1–C3 box (p. 6), the System F "Human role"
   paragraph (p. 9), §9's last paragraph (p. 24), and §10 (p. 24). Skip §6 and the
   appendices.

## About this report

Written by researcher `cld`, 2026-12-11, for a four-researcher swarm. I read the full
paper text (all 37 pages, including Appendices B–C) from the PDF in your library. The
arXiv abstract page confirms that v1 (3 Nov 2026) is the only version.

Library status: queued since 2026-12-03, reading task
`sase_blog.md#^ref-beyond-the-agent-harness`. The current annotation snapshot shows 0
highlights and 0 comments. Your Dec 4 `sase listen render` of the paper failed at the
script-writing step (Gemini 404), so no audio edition exists.

Vault context read (read-only): the 🏁 Conclusion track (`tracks/section/close.md`,
including today's rewrite of `out_of_tokens` into the job ask),
`swes_only_build_factories_now`, `swes_build_the_software_factory`, the
`sase_is_a_meta_harness` 2026-12-03 note ("Reference Omnigent and
beyond_the_agent_harness!"), the spine (`sase_blog_contents.md`; §6 is still `TODO`),
and `sase_blog_v1_draft.md#^summarize-beyond-agent-harness`.

## Sources

- Lei Hua, *Beyond the Agent Harness: Boundary Criteria for Software-Factory
  Orchestration — A Single-Operator Case Study*, arXiv:2611.06946v1 [cs.SE], 3 Nov 2026,
  <https://arxiv.org/abs/2611.06946> (local copy: `~/bob/lib/papers/beyond_the_agent_harness.pdf`).
- `research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md`:
  the section brief and per-record cue cards this report calibrates against.
- `research:202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review.md`
  (prior note that Hua's run boundary supports single-turn) and
  `research:202612/sase_blog_next_steps/sase_blog_next_steps.md` (sitting schedule).
