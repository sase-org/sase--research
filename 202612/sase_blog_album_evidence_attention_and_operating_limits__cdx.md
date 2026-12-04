# Beyond the feature inventory: new records for the SASE launch album

Independent research by **cdx**, 2026-12-04.

The album now needs a few records about **evidence, human attention, and the limits of delegation** more than it needs additional feature descriptions. My strongest recommendation is to capture the first four items in the ranked list below, then decide whether the remaining candidates earn space in this introduction. The list is a set of proposed claims to rewrite in your voice, not a claim that you already believe every sentence.

I inspected the current album schema and all 51 record claims through `bob records show` and `bob query`, the project note's requirements and outline bullets, selected records' dated notes, the requested November research, current SASE documentation and source, and external primary sources. I did not read or solicit any current-swarm peer report, transcript, or findings. The November consolidated report was expressly supplied background; its references to that earlier swarm are historical input. I made no changes to the vault.

**What changed since the supplied research.** The [November 25 consolidation](../202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions.md), read through `sase artifact read`, described 29 records and eight empty sections. The current schema has **51 records, all with `status: seed`, across 16 allowed sections; only `tools` is empty**. There are no longer separate `fleet` or `demos` section values. The current records already cover gates, single-turn agents, meta-harnesses, workspaces, deterministic jobs, plugins, research swarms, glossary/decision memory, and the closing request for help. Recommending those again would largely repeat completed capture work. These are metadata observations, not an assertion that every record's prose is unwritten.

The album describes its unit as “Topic-sized pieces of my SASE posts, one claim per record, in my own voice.” I therefore distinguish a new claim from supporting evidence for an existing claim. Empty sections do not automatically deserve filler. Conversely, Tools + Compute deserves a record because its evidence story is independently interesting, not merely because its chip is empty.

**The missing reader journey.** The inventory explains many parts of SASE, but a first reader still needs to learn: What changes in my day? What evidence can I inspect? What do I still have to decide? When is the coordination overhead worth paying? An ordinary example can connect these questions without requiring the reader to memorize the entire vocabulary. These are editorial judgments drawn from the current claims, not measurements of SASE's effectiveness.

**Evidence and source boundaries.** Local implementation references below are pinned to SASE commit `a083c109c0a3fe6612537e252b88299eca8f5e68` (2026-12-03). Links point to that revision; I read the local checkout, not repository files fetched from the web. Documentation establishes documented behavior, with a source check for the human-only goal operations. I did not run a product demonstration, evaluate SASE, or measure its historical task throughput. Proposed demonstrations below are evidence to collect before publication.

| Source | What it establishes for this report |
| --- | --- |
| `~/bob/sase_blog_zettel.md`, its 51 record claims, and `~/bob/sase_blog.md`, via Bob's read-only commands | Current schema, duplicate boundaries, author requirements, and dated notes. The Dec. 3 `research_swarms` note connects the workflow to the progression from implementing changes to shaping product requirements. |
| [Named tools and ToolRuns][tools] and [receipt internals][receipts] | Command evidence, failure classifications, missing observations, retained output, exact-state receipt limits, and machine-local admission queues. |
| [Notifications][notifications] and [interaction gates][gates] | Durable decisions, snooze/mute behavior, revision-aware review, and the distinction between answering a request and manipulating an inbox row. |
| [Review and land a change][review] and [plan a multi-agent change][planning] | Review of actual results; explicit advice to use one agent when the task fits; schema-validated phases and dependencies for larger work. |
| [Instruction bundles][instructions] | Archived intended context, provider-specific delivery, and verification of observed delivery; generating a bundle does not prove it was loaded. |
| [Goals][goals] and [goal CLI source][goalcode] | The implemented ledger and human-only mutation boundary; the docs separately identify later work for agent binding, claims, and attention. |
| Audited decisions `guarded-recipes`, `triage-annotates-does-not-change-exit-codes`, `receipts-prove-before-they-skip`, `check-full-is-explicit`, `ci-two-speed-split`, `goal-ledger`, `goals-host-binds`, and `handoffs-end-through-host-completion` | Design rationale and accepted costs. An accepted decision alone is not proof that every planned surface is implemented. |

[tools]: https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/docs/reference/automation/tools.md
[receipts]: https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/docs/contribute/tool-run-receipts.md
[notifications]: https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/docs/reference/automation/notifications.md
[gates]: https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/docs/reference/automation/notification-gates.md
[review]: https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/docs/guides/review-and-land-change.md
[planning]: https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/docs/guides/plan-multi-agent-change.md
[instructions]: https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/docs/reference/memory/instruction-bundles.md
[goals]: https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/docs/reference/work-units/goals.md
[goalcode]: https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/src/sase/goals/cli.py

**External research that changes the recommendations.** These sources supply useful distinctions and counterarguments; none evaluates SASE.

| Source | Relevant finding and limit |
| --- | --- |
| Birgitta Böckeler, [Harness engineering for coding agent users](https://martinfowler.com/articles/harness-engineering.html), April 2, 2026 | Distinguishes the provider's harness from the user's surrounding harness, and guidance from feedback. This gives the enforcement record a useful vocabulary. It is a conceptual engineering article, not evidence of a SASE productivity gain. |
| Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system), June 13, 2025 | Reports strong fit for breadth-first, independently investigable questions and substantial token costs; tightly dependent work is less suitable. Its approximate 15× token figure compares its multi-agent system with chat, not with a single agent. I would omit that number from the introduction and explain the tradeoff concretely. |
| Khatua et al., [CooperBench](https://arxiv.org/abs/2601.13295), January 2026, v2 | Two agents implementing potentially conflicting features underperform the single-agent comparison in the benchmark. This motivates asking when to split work. It does not establish that every multi-agent workflow fails, nor that SASE resolves the measured problems. |
| Li et al., [Beyond Final Accuracy: Auditing Communication in LLM Multi-Agent Systems](https://arxiv.org/abs/2610.01042), October 1, 2026 | Separates independent reasoning from communication and revision. On four reasoning benchmarks, richer reasoning messages improve correction while also damaging preservation of correct answers. This supports retaining pre-discussion reports; it is not a coding benchmark or a validation of cross-provider swarms. I reviewed the abstract, not a replication. |
| METR, [We are Changing our Developer Productivity Experiment Design](https://metr.org/blog/2026-02-24-uplift-update/), February 24, 2026 | Selection effects and concurrent-agent time accounting made the follow-up experiment an unreliable estimate of current productivity effects. This strengthens the case for a transparent workflow example with separate human effort and elapsed time, without a causal speedup claim. |
| Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps), March 24, 2026 | Describes structured handoffs and separating generation from evaluation, while acknowledging that evaluators can also be too generous. Useful supporting context for the case study and disagreement records, not a prescription to add reviewer agents to every task. |

All six URLs were checked together with `bob ref find`. The long-running application article is **already in your library**, queued since **2026-03-28**, in the legacy backlog at `ref/ai/claude_code_ref/harness_design_long_run.md`. The other five returned `not_found` in `ref/`; this does not mean you have never read them, and intake was not checked. This is optional source material, not a six-item prerequisite for writing the post.

Library check: 1 of 6 candidates already in your library (0 finished).

**Useful additions that should go into existing records.** These would improve the post but do not earn another record on the evidence available.

| Existing record | Suggested addition |
| --- | --- |
| `goals` | Add the distinction between an agent finishing and a person accepting an outcome. Separate the existing ledger/human-only operations from planned binding and claim workflows. The `goals-host-binds` decision states the desired invariant; the current [reference][goals] still calls binding and claims later work. Do not turn the decision into a shipped-feature claim. |
| `one_workspace_per_agent` | Explain that separate clones prevent working-tree collisions but do not prove independently produced changes integrate correctly or provide a security sandbox. Use a concrete interface conflict if you have one. CooperBench motivates the integration question, not a claim about SASE's performance. |
| `multi_provider_swarms` | Replace the unverified claim about what frontier labs have explored with the directly observable fact that you run multiple providers. Distinguish different models from statistically independent evidence. Record #5 below owns the separate epistemic claim. |
| `evals` and `optimal_experience_not_optimal_performance` | Define what a better experience would mean: human review time, corrections, accepted outcomes, abandoned work, and recoverability. Token efficiency and code quality are currently stated preferences, not demonstrated comparative advantages. Keep elapsed time separate from active human effort. |
| `memory` and `audited_artifact_reads` | Add instruction provenance: what was rendered, what was delivered, what was subsequently read. The [bundle docs][instructions] explicitly distinguish intent from observation. This is a strong paragraph and screenshot, but not yet a necessary fourth memory record. |
| `plan_mode_is_a_gate` | Add that a decision refers to particular reviewed material. The [gate docs][gates] specify resource hashes and `stale_review` rejection when a submitted review revision mismatches. Qualify this: absent revisions are unchecked for older clients. Avoid claiming universal stale-approval protection. |
| `ai_slop`, `sase_is_too_complex`, and `delete_stuff` | Turn “prompt debt,” unused features, and unnecessary compatibility into one concrete before/after deletion story. The project note already names these categories; another generic record about technical debt would duplicate them. |
| `agents_are_single_turn` and `a_gate_never_blocks_an_agent` | Show one monitor handoff or delayed human answer. Explain that the host adopts staged work after finalizers settle. The primitive is already captured; another record called “waiting without a model” is optional depth. |

I would not revive the removed fleet/demos sections or the previously cut illustrations merely to increase coverage. Nor would I expand the introduction into a competitor feature matrix. Current provider behavior changes quickly, and the album already has a comparison record. Its safest useful content is a specific workflow difference you can demonstrate.

**Ranked recommended new records.** Ranking weighs distinctness from the current 51 claims, value to a first reader, available evidence, and the cost of making the claim publishable. “Retained” means an uncaptured recommendation from the supplied November report; “new angle” means a distinct emphasis from this investigation. Suggested titles are working titles, not attributed quotations. Start with #1–4; #5–6 are strong if you can supply real examples; #7–10 can stay `later` until assembly needs them.

1. **Checks Are Evidence, Not Reassurance** — `checks_are_evidence` · `section: tools` · proposed `status: seed` · retained, sharpened.

   **Claim:** “When an agent says a check passed—or that a failure was already there—I want a record of what ran and the evidence behind that conclusion.”

   This fills the largest remaining substantive gap. [ToolRuns][tools] retain identity, outcomes, stages, and fingerprints; failure triage requires an independent witness for `KNOWN`, preserves insufficient evidence as `UNKNOWN`, and never changes the child's exit code. These details answer a reader's trust question in ordinary terms.

   Show one genuine run with a known failure and its witness, or a failure correctly left unknown. Explain that [receipts][receipts] have bounded coverage and do not skip execution. Do not generalize this to “every command is recorded”: raw calls and recording failures exist. Its distinct job is **evidence about execution**, while the existing finalizer record explains how work is completed.

2. **I Need an Attention Queue** — `i_need_an_attention_queue` · `section: what` · proposed `status: seed` · new angle.

   **Claim:** “The useful question when I have several agents running is which decision needs me next.”

   This gives the introduction a human-centered reason for the orchestration layer. `why_a_tui` explains your interface choice; `subagents_are_not_enough` explains coordination needs; neither currently owns this operator-level claim. [Notifications][notifications] provide concrete material: durable decision requests, mute/snooze, and remote request revisions. Scope any dismissal example carefully because different gate kinds have different semantics.

   Capture one screen and narrate one decision: what needed judgment, what evidence you opened, and what resumed afterward. A screenshot proves the interaction exists, not that interruptions decreased. Phrase reduced cognitive overhead as your experience or intended outcome unless measured. If the finished `why_a_tui` draft already makes this argument fully, merge it there instead.

3. **One Ordinary Change, End to End** — `one_ordinary_change_end_to_end` · `section: how_i_use_sase` · proposed `status: seed` · retained, still missing.

   **Claim:** “The clearest way to explain SASE is to follow one ordinary change from my request to a result I have inspected and accepted.”

   The present `research_swarms` claim describes your progression as a user. It does not give a newcomer a complete operational example. Pick a modest real change, ideally outside SASE's own orchestration internals. Show the request, resulting diff, relevant check evidence, one correction if there was one, and your final disposition. The [review guide][review] supplies the documented workflow.

   Record active human minutes, elapsed time, agent turns, and whether cost data is available. Mark absent measurements explicitly. Include the inconvenient step; it is often the most instructive one. This is an illustrative case, not a benchmark or a causal speedup estimate. No task should be invented or rerun solely to manufacture a clean success story.

4. **Instructions Eventually Need Enforcement** — `instructions_eventually_need_enforcement` · `section: what` · proposed `status: seed` · new angle.

   **Claim:** “When a workflow rule has to hold reliably, I try to move it from a sentence the agent should remember into a check the surrounding software performs.”

   `mayor_vs_cockpit` explains deterministic coordination; this record explains the boundary between advice and an enforced contract. The audited `guarded-recipes` decision supplies a concrete example: instruction-led routing plateaued near 90% in the historical measurement, then a small shell guard began refusing raw agent invocations of guarded recipes. Name that figure as the decision's historical observation, not a freshly measured compliance rate.

   Pair a short instruction with the corresponding refusal and correction. Explicitly say this guard is bypassable and is not a security boundary. Böckeler's guidance/feedback distinction supplies context, but the example should remain yours. Other useful examples are plan validation and the human-only [goal verbs][goalcode]; avoid listing every validator in the system.

5. **Research Needs Preserved Disagreement** — `research_needs_preserved_disagreement` · `section: how_i_use_sase` · proposed `status: seed` · new angle.

   **Claim:** “I want research agents to form their own answers first, and I want the synthesis to preserve important disagreements instead of merely producing a smoother consensus.”

   This swarm's explicit no-peer-reading rule is direct evidence of the first half of the workflow. Your current `research_swarms` record covers personal progression; `multi_provider_swarms` covers provider breadth. This claim concerns what makes the resulting research useful. The communication study above gives a reason to distinguish corrections from answers made worse by social influence.

   Keep the original reports and ask the lead to trace consequential disagreements to their sources, assumptions, or tradeoffs. Use one real disagreement from an already completed, unrelated investigation as the blog example. I have not inspected this swarm's peer findings. Provider diversity and procedural separation do not establish statistical independence or truth; the synthesis and the human reader still have to evaluate evidence.

6. **When One Agent Is Enough** — `when_one_agent_is_enough` · `section: how_i_use_sase` · proposed `status: seed` · new angle.

   **Claim:** “I use a swarm when different investigations can add independent value; for a small, tightly coupled change, coordination can cost more than it buys.”

   This supplies the operating boundary missing from the story of progression toward larger agent workflows. SASE's own [planning guide][planning] says to run work directly when it fits one agent. Anthropic's research-system account and CooperBench give different, limited reasons to take decomposition costs seriously.

   Show three task shapes: one localized edit; independent research questions; implementation phases with an explicit shared interface. State how you choose among them today, rather than declaring a universal agent-count rule. This is distinct from #5: #5 concerns the quality of multiple answers; #6 concerns whether to request multiple answers at all. If space is tight, make it the closing paragraph of `research_swarms`.

7. **Agents Share a Machine, Too** — `agents_share_a_machine_too` · `section: tools` · proposed `status: later` · new angle.

   **Claim:** “Parallel agents still compete for the same CPUs, memory, and test capacity, so an orchestration system needs to manage that work as well as model usage.”

   This complements `usage_limits_and_api_costs`, which concerns provider capacity. The [tool documentation][tools] describes per-tool queues, queue-position reporting, and separation of queue wait from command duration. The `check-full-is-explicit` and `ci-two-speed-split` decisions explain why verification policy changed in response to capacity constraints.

   Use one real queued-check example, with waiting and execution shown separately. Say that admission shapes load and has fail-open/max-wait escape paths; it is not a strict resource guarantee or correctness check. Prefer this operational lesson to a tour of configuration keys. Promote it if “Tools + Compute” gets more than one paragraph; otherwise add it to #1's notes.

8. **Who Should Try This Prototype?** — `who_should_try_this_prototype` · `section: not_ready` · proposed `status: seed` if the launch includes an adoption invitation · retained, reframed.

   **Claim:** “SASE currently fits someone who already uses coding-agent CLIs and is willing to trade setup and sharp edges for a more explicit way to supervise their work.”

   `ai_slop` and `sase_is_too_complex` describe internal problems. A prospective user also needs a concrete fit boundary. The current [README](https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/README.md) identifies alpha status, POSIX support, authenticated agent-CLI prerequisites, and opinionated git/workspace workflows.

   Give one positive-fit example and one situation where the extra layer is unnecessary. Link to Getting Started; keep installation instructions out of the essay. Recheck launch-day limitations rather than repeating the November report's specific bug list. This can be short, but it should survive editing if the close asks people to try the software.

9. **A Failed Run Should Leave Me Somewhere to Start** — `failure_should_leave_a_starting_point` · `section: turn` · proposed `status: later` · new angle.

   **Claim:** “When an agent or its finalizer fails, I should be able to see what happened, what survived, and what action can continue the work.”

   The existing retry record covers predictable provider failures. This broader claim concerns recovery after failure, including finalization, and gives durable records a practical payoff. The [review guide][review] tells readers to inspect finalizer failure separately; the [recovery guide](https://github.com/sase-org/sase/blob/a083c109c0a3fe6612537e252b88299eca8f5e68/docs/guides/recover-interrupted-agent.md) documents the restricted automatic-restart path and manual retry/revival.

   Find a real interrupted run and show the evidence and next action. Do not stage a destructive failure. Distinguish configurable provider retries from restart-after-live-update behavior; neither means universal crash recovery. If no clear episode is available, keep the claim as supporting material for `host_owned_completion` instead of another record.

10. **A Plan Is Something the Next Agent Can Use** — `a_plan_the_next_agent_can_use` · `section: plan` · proposed `status: later` · retained, narrowed.

   **Claim:** “A useful plan carries the decisions, boundaries, dependencies, and acceptance criteria that let another agent continue without reconstructing the conversation.”

   The Artifacts section has five records about links, reads, beads, and storage, but no claim explaining the plan's substantive role. `plan_mode_is_a_gate` owns approval; this record owns the approved material. The [planning guide][planning] shows schema validation, phase dependencies, and reviewed decisions. The long-running application article supplies external context about structured handoffs.

   Show a small real plan beside one resulting change. Identify one decision or dependency that mattered; don't treat schema validity as proof the plan was good. Fold it into the end-to-end example if it cannot carry a separate paragraph. It earns a new record only if this post actually explains plans, rather than merely mentioning their existence.
