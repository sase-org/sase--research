# Beyond the Agent Harness: what matters for the SASE conclusion

Independent research by **cdx**, 2026-12-11.

Paper: Lei Hua, *Beyond the Agent Harness: Boundary Criteria for Software-Factory Orchestration — A Single-Operator Case Study*, [arXiv:2611.06946v1](https://arxiv.org/abs/2611.06946v1), November 3, 2026.

**The contribution.** Explicit boundaries for mechanisms and failure attribution. Hua does not introduce software factories; he makes competing uses of “harness” operationally distinguishable. [§§1, 9](https://arxiv.org/html/2611.06946v1#S1)

**The useful vocabulary**, following the revised coding manual, v1.1:

| Layer | Responsibility |
| --- | --- |
| Model | Generation and reasoning. |
| Agent harness | Tools, context, permissions and execution within one session. |
| Factory harness | Coordination between runs: scheduling, state, budgets, recovery, verification decisions. |
| Domain | Business requirements, rules and evaluations. |
| Plant | Infrastructure: machines, networks, caches, provider quotas. |

A run ends at its session's terminal status; joined sub-agents belong to that run. Static instructions do not become factory machinery merely by persisting. A controller learning from earlier outcomes is factory machinery; the prompt it adjusts can remain an agent-harness component. [Manual, Part A](https://arxiv.org/src/2611.06946v1/anc/reliability/codebook_v1_1.md)

**Two distinctions worth keeping.** Record failures' **origin, missed control, and remedy** separately. A factory fix does not establish a factory cause. An identical baseline failure establishes non-regression, not an infrastructure cause. Wrong provisioning differs from infrastructure failing its contract.

**Verification authority is separate from layer:** can the agent alter checks or forge results? One factory component does not establish that the whole system is a factory. [Manual, Parts A–B](https://arxiv.org/src/2611.06946v1/anc/reliability/codebook_v1_1.md)

**Evidence and limits.** System F serves six projects under one designer/operator/evaluator. Its 48-run comparison switched backends within one agent family; both achieved 10/10 functional acceptance on write tasks. This does not establish harness equivalence. Receipt drills demonstrate rejection logic, not fewer production false passes. [§§4–5](https://arxiv.org/html/2611.06946v1#S5)

Two same-family model coders agreed on 26/26 mechanisms, but many incident agreements were indeterminate. Human reliability, accuracy and diagnostic usefulness remain untested; extracted descriptions were not fidelity-checked. Revised v1.1 reduced agreement and was rechecked on the same material, not newly validated. [§6](https://arxiv.org/html/2611.06946v1#S6)

Factory dominance over harness choice, structural convergence, and reduced recurrence through accumulated rules remain hypotheses. The paper makes no labor-market claim. [§§7–10](https://arxiv.org/html/2611.06946v1#S7)

**How I would use this in your conclusion.** The [cue cards](sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md) identify the central risk: personal experience becoming a universal prediction. Keep the strongest claim grounded in what building SASE changed about *your* work. If you retain “the ONLY job left,” explicitly own it as your thesis; citing this paper cannot do that argumentative work for you.

For the factory beat, sharpen the engineering question: what must be made dependable between attempts? Then return immediately to your lived cost and the outward benefit you want from building the next SASE. Do not insert the table, experimental counts, or a literature review into the ending.

For the recursive-improvement fold, name a concrete benefit to someone using the resulting software. For the tree-shaker beat, offer the design ideas for reuse. Let the last ask invite readers to challenge one consequential design choice. These are editorial recommendations based on your cue cards, not findings about SASE established by this study.

**Citation footprint:** one brief reference in the factory discussion is enough. The paper supplies conceptual precision; your experience must supply the conclusion's emotional and practical force.
