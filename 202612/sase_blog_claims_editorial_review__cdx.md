# SASE blog: independent critique of the claim collection

Researcher: cdx  
Review date: 2026-12-04  
Scope: 65 seed records in Bryan's `sase_blog_zettel` album, their claim fields and optional note bullets, selected SASE decisions and documentation, and targeted external source checks.

**Recommendation:** Build the first post around the lessons from making agent work survive individual model runs. Lead with a real incident, explain three or four consequential design choices, and show the costs and reversals. The collection contains enough material for a compelling engineering retrospective. Its main weakness is that a feature inventory, a personal story, a research agenda, and a prediction about the whole profession currently compete to be the organizing argument.

A possible central claim, offered as editorial wording:

> SASE is my experiment in coordinating coding agents across providers. The most useful lessons have been about making work survive a model run: preserving evidence, making handoffs explicit, and deciding which transitions belong in ordinary code.

That is supportable without proving SASE is faster, unique, production-ready, or the future of every engineer's job.

## Basis and limits of this review

I worked independently. I did not locate or consult the other swarm researchers' reports, transcripts, or findings. I made no changes to the Bob notes.

The Bob glossary defines an **album** as a schema-owning collection and a **record** as a durable item with typed fields and optional observations. I therefore treated these as candidate claims, not finished prose or immutable architecture decision records. `bob records show sase_blog_zettel` and a scoped `bob query` returned 65 records, all with `status: seed`, distributed over 15 section choices. The notes include reminders to gather screenshots, references, examples, and metrics; those reminders are not yet supporting evidence.

I read the `claim`, `section`, and `status` fields and indexed note bullets for all 65 records through Bob's read-only interfaces. I did not inspect the embedded screenshot, the complete parent blog draft, or the linked podcast transcript. Judgments about the article's intended reading order are inferred from the section schema. I assume the primary reader is an experienced developer who has used a coding agent and is curious about orchestrating more work; a launch announcement for prospective users would need a different emphasis.

Technical checks are a selected consistency review, not an implementation audit or benchmark. SASE documentation was examined at revision `394ad95ba2eddbe11e5f7ece599e68d20deeb60f`; the opened bob-cli checkout was at `b6c3fdbb303fc5b1d06f8ed4f2fe692b3a82c5c4`. Accepted decisions describe intended contracts. Documentation describes supported behavior but can lag implementation; neither alone proves an operational guarantee.

## What is already strong

**The separation between work and a live model run is the best explanatory thread.** `agents_are_single_turn`, `a_gate_never_blocks_an_agent`, `plan_mode_is_a_gate`, `host_owned_completion`, and `finalizers` describe related consequences of one choice. Put them together. A reader can understand the practical problem: an agent needs approval or a long command, its process ends, and the work must still have a reliable next step. The resulting distinction between an agent declaring completion and the host checking completion is substantive.

**The meta-harness idea provides a concise product identity.** `sase_is_a_meta_harness` explains the layer SASE occupies. Add the tradeoff immediately: wrapping CLIs gives access to provider tools and authentication flows, while also creating adapter maintenance and behavioral compatibility work. `decisions:adapters-normalize-harnesses` supplies a concrete example: SASE sometimes disables or constrains a provider's native background behavior to maintain its own lifecycle contract. “Inheriting every lab's harness velocity” is too frictionless a description of that relationship.

**Research swarms offer a workflow people can picture.** The sequence of independent investigations, critiques, and synthesis is easier to care about than a catalog of grouping nouns. Show one consequential disagreement and the decision it changed. Include an example where an extra reviewer contributed little, if available. This demonstrates why the extra coordination exists and respects the cost of running it.

**The admissions of complexity are potentially the most credible part.** `sase_is_too_complex`, `ai_slop`, `fighting_slop`, and `delete_stuff` can turn the article into an engineering account with useful negative results. Preserve the humor and personal voice, but accompany each diagnosis with a specific failure and a bounded lesson.

## Fix these claims before publication

### 1. Remove unsupported claims about other people and the whole profession

The weakest sentence is in [multi_provider_swarms](/home/bryan/bob/sase_blog_zettel/multi_provider_swarms.md): the speculation that even people at frontier labs lack access to, or have not explored, cross-provider swarms. The records provide no evidence about those employees' access or internal work. The claim is also unnecessary to establish the workflow's value.

Suggested replacement:

> SASE lets me ask several providers the same question independently and then compare their reasoning. In one design review, that exposed [specific disagreement] and changed [specific decision].

The closing assertion in [swes_only_build_factories_now](/home/bryan/bob/sase_blog_zettel/swes_only_build_factories_now.md), that factory-building is the “ONLY job left,” makes a profession-wide prediction that the described personal experiment cannot establish. It also oversimplifies the work already visible in the notes: choosing goals, resolving tradeoffs, validating outcomes, understanding failures, and managing operational cost. Those remain engineering responsibilities in the proposed factory.

Keep the feeling as an autobiographical question if it matters to the essay: “More of my time now goes into the system that produces software. I am still working out how much of that is progress.” Similarly, change `what_came_before` from a standard progression followed by most engineers to **your** progression. Present permission settings in `research_swarms` as a personal workflow choice, not a general maturity ladder.

### 2. Make present behavior, design intent, and future work visibly different

The notes mix those categories even within one sentence. Use a compact availability marker beside retained feature claims, such as “used in my workflow,” “implemented; limited validation,” or “proposed.” Do not infer availability from a record's section alone.

| Record | What needs correction or verification |
| --- | --- |
| `a_gate_never_blocks_an_agent`, `agents_are_single_turn` | Current `decisions:handoffs-end-through-host-completion` says a handoff is staged, the root turn completes through finalizers, and the host then adopts it. Creating a gate does not itself instantly end the process. Preserve the no-live-model-wait principle and explain this sequence accurately. |
| `goals` | The inspected docs already describe a durable goal ledger; accepted decisions also specify host binding. The docs and decisions differ in how much binding is described as present. Separate the existing ledger from the proposed breadth of use and verify the actual publication version. |
| `agents_launch_agents` | A launch-request/approval interface is already documented in `docs/reference/cli/launch.md`. The remaining proposal may concern particular macro support or ergonomics. Name that gap instead of implying that agent-requested launches are wholly absent. |
| `files_not_tracked_by_a_vcs` | Explicit file snapshots already exist according to the artifact memory. The remaining problem may be automatic capture at read time, access policy, or associating a snapshot with a run. Define the missing behavior. |
| `agent_archive`, `the_fork_macro` | Inspection, restoration, restart, and provider-native continuation are distinct capabilities. Current archive docs explicitly expose missing prerequisites. “Any agent,” across users and machines, needs qualification or a clear future label. |
| `remote_machines` | The note is assigned to Future but describes a present-tense workflow. Distinguish demonstrated remote dispatch from the proposed idea of pooling machines. |
| `bead_lifecycle`, `repos_vs_directories` | These describe redesign questions. Put them in the short open-questions section, not in the current artifact walkthrough. |

For the gate family, a defensible short version is: “The agent stages a continuation and finishes its turn. Once finalization succeeds, the host owns the wait and the later continuation.” Also distinguish long, turn-ending waits from ordinary synchronous tool calls within a turn. A single turn can contain substantial work.

### 3. Narrow universal technical language to its actual contract

[every_command_is_a_record](/home/bryan/bob/sase_blog_zettel/every_command_is_a_record.md) has an excellent motivation and an overbroad title. ToolRuns record executions routed through `sase tool run`; recipe guards enforce selected paths, and the accepted recording policy includes fail-open cases. `decisions:guarded-recipes` expressly calls the guard a habit guardrail, and `decisions:explicit-handoff-fails-closed` distinguishes recording guarantees across execution modes. “Every expensive command” is stronger than the documented contract.

Prefer “I route expensive agent commands through a recorded execution path.” Explain that a failed command remains failed after triage; KNOWN requires an independent witness, and insufficient evidence is UNKNOWN. That detail, supported by `decisions:triage-annotates-does-not-change-exit-codes`, is more persuasive than just listing four labels. Do not let readers infer that a receipt automatically skips a test run: `decisions:receipts-prove-before-they-skip` explicitly forbids that inference.

In `one_workspace_per_agent`, specify the kind of isolation. Git worktrees already have separate working trees and per-worktree state, while sharing other repository data. Separate clones change that sharing boundary. They do not by themselves establish process or credential isolation. Explain the exact Git-state interference the clone policy prevents and the disk, setup, and synchronization costs. [Git's worktree documentation](https://git-scm.com/docs/git-worktree) supports the sharing distinction.

Other useful refinements:

- `commit_tags`: scope “every commit” to SASE-produced commits and show the actual metadata format.
- `auto_retry_agent_failure`: distinguish recognizing an error from predicting it in advance; say what is deterministic about the retry policy and what is preserved between attempts.
- `agent_control_flow`: deterministic parsing and scheduling do not make model outputs deterministic.
- `everything_is_a_plugin`: “Integrations are plugins” is supported by the examples; the title suggests the core itself is entirely pluggable.
- `types_of_tokens`: research/build/fix/refactor are purposes for spending tokens, not tokenizer or billing categories.
- `turn_session_clan_tribe`: the section label `Turn < Session < Clan < Tribe` implies a simple containment chain. The glossary describes several relations: sequence, parallel grouping, name prefix, and cross-cutting label. Use plain language first and introduce only the relations the example needs.

### 4. Replace superiority claims with measured dimensions

`plans_that_scale` needs a definition of scale: more phases, more concurrent workers, fewer lost decisions, easier revision, less human effort, or better outcomes? Schema validation establishes structure, not plan quality. A workable claim is: “SASE turns plans into validated work definitions with explicit decisions and phases.” A stronger comparative claim needs comparable tasks and a documented baseline.

`subagents_are_not_enough` should list the exact needs that prompted SASE: cross-provider operation, durable independent lifecycles, visibility, or coordination outside one parent run. Avoid treating all subagent systems as one fixed capability set.

`alternations` is useful for exploratory comparisons. Calling them “vibe evals” is fine if the limitations are explicit. One attractive output from one stochastic run is weak evidence of model superiority; equal prompts are also not equal cost or effort across providers. Multiple alternation groups multiply the number of launches, so show a small fan-out example and its cost implication.

`optimal_experience_not_optimal_performance` currently lists competing objectives without specifying what is measured. Say these are design priorities. Token efficiency, code quality, scalability, and human experience require different evidence, and can conflict.

`the_machine_is_the_bottleneck` should be a workload observation: “At [measured concurrency] on [hardware], test execution became my limiting resource.” It can coexist with `out_of_tokens` if one describes local throughput and the other describes a monthly budget. As currently phrased, the two appear to contradict each other.

## External checks that change the framing

**The SASE paper is an intellectual source, not validation of this implementation.** Hassan and colleagues describe a conceptual framework with human and agent workbenches, structured artifacts, and two-way collaboration. They explicitly frame it as a research scaffold rather than a definitive solution. Attribute the name and influence early, identify the version that originally influenced you, and explain which parts your project explores. The current arXiv page is v4, revised 2026-11-02; the first submission was 2025-09-07. Do not imply affiliation or full implementation of the paper's vision. [Agentic Software Engineering: Foundational Pillars and a Research Roadmap](https://arxiv.org/abs/2509.06216)

**The Gas Town comparison needs a specific boundary and date.** Yegge's launch essay describes a Mayor that initiates work, but also a daemon, durable workflow records, gates, and workers that disappear while waiting and later return. That prevents a clean “their system uses models; ours uses code” characterization. State SASE's choice positively and, if retaining the comparison, specify which scheduling or recovery decision each system assigns to a model. The essay is a description of the launch design, not an audit of today's code. [Welcome to Gas Town](https://yegge.ai/essays/welcome-to-gas-town/)

**The memory research supports evaluation, not a claim that one representation solves documentation.** Gloaguen and colleagues' current abstract reports that context files did not generally improve success in their studied settings and increased inference cost by more than 20% on average; it also recognizes their use for nonstandard practices. That does not establish that documentation replaces instruction files everywhere, or that unifying docs and memory prevents staleness. For `memory_and_docs_are_the_same`, specify the hypothesis and compare policies on your own tasks. The exact research intended by the note was not identified, so this is relevant external evidence, not an attribution to the note's unnamed source. [Evaluating AGENTS.md, v3](https://arxiv.org/abs/2602.11988v3)

Two citation tasks remain unresolved: the exact Microsoft podcast quotation/timestamp and the monorepo prediction's supporting references. The notes point to older Bob task blocks, which I did not inspect. Omit those claims from the first draft unless their sources earn their space. The executive quotation could provide color, but cannot demonstrate that SASE's architecture performs better. Likewise, the Codex-app note's filename implies historical priority while its claim describes a layout resemblance; either substantiate chronology or drop the priority framing. I did not audit the current Codex interface.

## The most useful additions are evidence and reversals

There are two particularly strong stories already present in SASE's accepted decisions that are only weakly represented in the 65 records.

**Memory machinery built ahead of need.** `decisions:corpus-before-mechanism` records three removals of speculative retrieval-related mechanisms and describes the cleanup cost. That gives `memory`, `skills_should_be_procedural_memories`, and `sase_is_too_complex` a concrete arc: what problem you assumed, what you built, what actual use failed to justify, and what simpler rule survived. Distinguish removing unnecessary machinery from demonstrating that the remaining memory system improves agent performance.

**An optimization the measurements did not justify.** `decisions:receipts-prove-before-they-skip` reports zero already-passing `check` repeats in an opportunity recount of 527 fingerprinted runs. The decision is to retain receipts as evidence while withholding automatic reuse until opportunity and correctness conditions are met. This is unusually good material for an article about building an engineering system with agents: the evidence changed what you chose to implement. I verified the decision text, not the underlying run corpus; inspect the original measurement before quoting its numbers publicly.

These stories also help distinguish several meanings of “slop.” Unneeded compatibility branches, unused features, duplicate logic, and prompt debt have different causes and remedies. Backward compatibility itself is not a defect; an unsupported compatibility branch with no user or removal condition may be. Splitting large files does not necessarily reduce architectural complexity. Feature flags and automated routines can add maintenance work as well as remove it. Show one result and one residual failure for any mitigation you recommend.

For audited reads, separate **knowing that a read occurred** from knowing that the agent understood the material, followed it, or used an immutable version. Snapshot capture, content identity, policy enforcement, and comprehension are different questions. This distinction joins the memory, artifact, and completion stories without adding more nouns.

## A workable article shape

I would aim initially for roughly 2,500–3,500 words, with a linked reference page or later posts for the rest. This is an editorial constraint, not an empirical optimum.

| Sequence | Reader question | Material to use |
| --- | --- | --- |
| 1. A real failure and its recovery | Why did you build another layer? | One lost handoff, approval wait, verification mistake, or research disagreement; a brief personal setup. |
| 2. What SASE owns | What does it add around the CLI I already use? | Meta-harness definition; one compact boundary table showing provider responsibilities and SASE responsibilities. |
| 3. Work survives a model run | How can work continue when the process ends? | Single turns, gates, finalizers, host completion, and the evidence that links them. Explain through the opening case. |
| 4. One workflow in practice | Does the machinery improve an actual decision? | A research swarm with one independently produced insight, one critique, and the final human choice. |
| 5. The cost of the machinery | Which ideas failed or cost too much? | Memory reversal, withheld reuse, complexity, and measured or explicitly unmeasured overhead. |
| 6. What is worth taking away | What can I apply or respond to? | Three design lessons and two or three specific open questions. |

A real trace would be enough for the first visual: the same work item appearing before a gate, after handoff, and at verified completion. Add a small evidence table explaining what each screen proves. A screenshot of a terminal command proves less than a linked output, artifact, and resulting decision. Avoid making the reader learn turn/session/clan/hood/tribe before seeing a useful workflow.

If the initial anecdote is unavailable, use an explicitly labeled conceptual example and gather a real trace before making claims about observed reliability. Do not invent a production incident for narrative convenience.

Keep “tree shaker” once if it sounds like you. The present conclusion repeatedly lowers expectations after asking for attention. Replace “likely never ready even for individual use” with a bounded description of who has actually used it, what remains rough, and which ideas can be reused. “SASE's purpose is to build the next SASE” also needs one outward-facing outcome; otherwise the experiment appears to measure success by producing more of itself.

A possible final invitation: “The questions I most want feedback on are [specific lifecycle tradeoff] and [specific complexity tradeoff]. Here are the examples that made me uncertain.” Link the actual issues only after they exist. Running out of time or money can be honest context, but the reader needs a concrete, finite way to help.

## Evidence to collect before stronger claims

Do not turn this into a new benchmarking project just to publish a personal retrospective. Label observations honestly now; gather comparative evidence before advertising measured gains.

| Intended claim | Smallest useful evidence package | What it would not prove |
| --- | --- | --- |
| Handoffs preserve work | One complete trace with versions, pre-handoff edits, finalization result, later continuation, and a refusal/recovery case if available. | All failures recover automatically. |
| Mixed-provider critiques improve decisions | Original question, independent outputs, the novel supported finding, the critique, final decision, human time, and total usage. | Diversity always beats one strong model or repeated runs of it. |
| Memory is efficient | Task examples comparing concise baseline instructions with the audited memory policy; include outcome quality, reads, tokens, and rule adherence. | Reduced prompt size alone means reduced total cost. |
| Scheduling solves a bottleneck | Machine specification, concurrency, queue time, CPU/RAM pressure, command duration, and completed useful work. | More simultaneous runs means higher useful throughput. |
| Quality tooling pays off | Before/after defect or maintenance example, false positives, human intervention, and residual complexity. | More lint rules or passing tests guarantee better design. |

For a later comparative swarm study, compare a single strong model, repeated runs of that model, and mixed-provider runs under a stated total budget. Have a human assess correctness and usefulness without provider labels where practical; record disagreements and synthesis errors. Independence protects against one report steering the others, but shared training, sources, and task assumptions can still produce correlated mistakes. This is a suggested study design, not a claim that an evaluation was conducted here.

## Disposition of all 65 records

Stems below refer to `~/bob/sase_blog_zettel/<stem>.md`. “Keep” means it deserves space after the corrections above; it does not mean its current wording has been verified. “Appendix” includes later articles or a product reference page. This table is an editorial proposal; no record status was changed.

| Record stem | Proposed disposition and principal edit |
| --- | --- |
| `a_gate_never_blocks_an_agent` | Keep with lifecycle story; correct staging/finalization sequence. |
| `agent_archive` | Appendix; distinguish view, restore, restart, and cross-user portability. |
| `agent_cli_installs_and_updates` | Appendix; state supported scope and separate detection from applying updates. |
| `agent_control_flow` | Keep one example; explain which control decisions are parsed mechanically. |
| `agent_hijack` | Optional recovery example; reconcile with the proposal to delete it. |
| `agents_are_single_turn` | Keep; explain why and show continuation, not merely a rule. |
| `agents_launch_agents` | Roadmap after checking the existing launch-request interface. |
| `ai_slop` | Keep; use distinct failure categories with examples. |
| `alternations` | Keep one small example; label exploratory comparison and show fan-out. |
| `artifact_links` | Merge into evidence trace; explain what a link lets the reader recover. |
| `audited_artifact_reads` | Keep; show provenance value and limits of a read log. |
| `auto_retry_agent_failure` | Appendix or one recovery example; recognition, policy, and preserved state. |
| `bead_lifecycle` | Short open question; identify the actual lifecycle defect. |
| `beads_and_birds` | Cut unless followed immediately by a concrete distinction; the analogy alone explains little. |
| `bob_task_events` | Later article; too much new task-system context for the first post. |
| `breadth_and_depth` | Merge into personal history and complexity cost. |
| `commit_tags` | One evidence example; scope to SASE-generated commits. |
| `delete_stuff` | Keep as a concrete simplification decision with a criterion. |
| `evals` | Keep as a limitation; name which claims remain unevaluated. |
| `every_command_is_a_record` | Keep; narrow coverage and distinguish triage from success. |
| `everything_is_a_plugin` | Appendix or one short paragraph; rename around integrations. |
| `fighting_slop` | Keep one successful intervention and one limitation; avoid a tool roll call. |
| `files_not_tracked_by_a_vcs` | Define the gap beyond existing explicit snapshots; later detail. |
| `finalizers` | Merge with host completion; explain verified postconditions before metaphor. |
| `glossary_and_decisions_memory_webs` | Keep one term and one decision example; avoid promising perfect compliance. |
| `goals` | Refresh present/future status and distinguish person outcomes from agent work. |
| `host_owned_completion` | Promote to central mechanism; show failure it prevents and its overhead. |
| `implemented_before_the_codex_app` | Cut priority framing; retain a UI comparison only if it teaches a useful difference. |
| `inspired_by_the_sase_paper` | Keep brief attribution, exact version, and scope of influence. |
| `jobs_are_deterministic` | Keep as a boundary choice; say where models still make judgments. |
| `layers_of_prompt_management` | Condense to one growing example; full taxonomy belongs in reference material. |
| `mayor_vs_cockpit` | Rewrite around a precise, dated responsibility comparison. |
| `memory` | Keep with a specific recurring failure and actual retrieval policy. |
| `memory_and_docs_are_the_same` | Open hypothesis; evaluation and freshness policy remain unresolved. |
| `mentors` | Optional example; show a useful review finding and human acceptance work. |
| `microsoft_ceo_thinks_model_agnostic_architecture_is_good` | Cut from core argument; exact sourced quote only if it adds independent value. |
| `model_alias_pools` | Appendix; distinguish explicit selection from pool policy and fallback. |
| `monorepo_tools_are_trending` | Cut from first post; external forecast distracts from observed SASE lessons. |
| `multi_provider_swarms` | Keep workflow, delete lab-access speculation, supply a design-changing example. |
| `one_workspace_per_agent` | Brief tradeoff; define repository-state isolation and real resource costs. |
| `optimal_experience_not_optimal_performance` | Rewrite as explicit priorities with costs and measurement limits. |
| `out_of_tokens` | Optional personal context; end with a specific request the reader can act on. |
| `plan_mode_is_a_gate` | Keep within lifecycle example; show why one general primitive helps. |
| `plans_that_scale` | Keep mechanism; remove superiority until scale and baseline are defined. |
| `recursive_sase_improvement` | Short reflection; pair with an outcome outside SASE itself. |
| `remote_machines` | Appendix; distinguish operational dispatch from proposed machine pooling. |
| `repos_vs_directories` | Roadmap; express the user problem before storage alternatives. |
| `research_swarms` | Promote to worked example; make progression personal rather than normative. |
| `sase_is_a_meta_harness` | Keep near opening; add adapter tradeoffs. |
| `sase_is_many_abstractions` | Cut as organizing thesis; group mechanisms by problems they solve. |
| `sase_is_too_complex` | Keep; show maintenance cost and a meaningful deletion. |
| `skills_should_be_procedural_memories` | Rewrite; title promises a proposal the claim has not yet explained. |
| `subagents_are_not_enough` | Narrow to identified lifecycle, provider, and visibility requirements. |
| `swes_build_the_software_factory` | Optional framing after concrete example; preserve problem definition and validation roles. |
| `swes_only_build_factories_now` | Remove profession-wide certainty; retain personal uncertainty if useful. |
| `the_fork_macro` | Appendix; distinguish provider continuation from restart or reconstruction. |
| `the_machine_is_the_bottleneck` | Keep only as a scoped observation with hardware/workload context. |
| `the_prompt_composer` | Appendix or one screenshot; describe a user benefit, not time invested. |
| `the_wait_directive` | Keep within workflow example; explain the completion condition and failure behavior. |
| `tree_shaker_not_a_jelly_maker` | Keep one line of voice; replace repeated disclaimers with a clear audience and invitation. |
| `turn_session_clan_tribe` | Appendix; introduce sequence, grouping, and labels only as needed. |
| `types_of_tokens` | Rename as work categories or spending allocation; use measured shares if available. |
| `usage_limits_and_api_costs` | Brief usability requirement; distinguish quota estimates from billed cost. |
| `what_came_before` | Short personal story anchored in one frustration; avoid claiming universal stages. |
| `why_a_tui` | One paragraph about personal constraints; local access alone does not require a TUI. |

## Source trail

Primary input: Bob album schema and all 65 record claims/sections/statuses, plus their indexed note bullets, retrieved with `bob records show sase_blog_zettel`, `bob records show zettel host_owned_completion -f json`, and scoped `bob query` calls. Bob terminology was read through `sase memory read glossary:album-note glossary:record-note` in the opened bob-cli repository.

SASE context was read through audited memory commands: `roster:decisions`; `decisions:adapters-normalize-harnesses`, `host-owned-completion`, `handoffs-end-through-host-completion`, `corpus-before-mechanism`, `receipts-prove-before-they-skip`, `goal-ledger`, `goals-host-binds`, `triage-annotates-does-not-change-exit-codes`, `guarded-recipes`, and `explicit-handoff-fails-closed`; the turn/session/clan/hood/tribe/workspace/tool-run/goal glossary strands; and `sase_artifacts.md`. The bob-cli decision roster was also consulted for the record workflow context.

Selected local documentation checks at the SASE revision above: `docs/reference/automation/tools.md` (recording and triage), `docs/reference/tui/filtering.md` (archive capability distinctions), `docs/reference/work-units/goals.md` (goal ledger and lifecycle), and `docs/reference/cli/launch.md` (launch requests). These are source paths for reproduction, not claims of independently tested implementation behavior.

External sources are linked beside the claims they support. No external source establishes SASE's performance advantage. The review did not run live swarms, compare model quality, inspect competitors' source trees, or verify the underlying internal measurement datasets.

## Ranked next steps

1. **Choose the reader and one thesis.** Use the durable-work/lifecycle argument as the default. Decide whether this is an engineering retrospective or an invitation to use a product; make the opening and closing serve the same purpose.
2. **Correct the credibility hazards before drafting.** Remove lab-access speculation and “only job left” certainty; refresh present/future status; narrow “every,” “any,” “better,” and “deterministic” to demonstrated contracts.
3. **Gather one complete real example.** Choose a handoff/recovery or research decision, collect the prompt, artifacts, human intervention, and outcome, and build the article around it.
4. **Choose roughly 12–18 records for the main narrative.** Merge the lifecycle family, retain one research workflow and one memory lesson, and move the feature catalog and most future work to later material. This is an editorial target, not a required quota.
5. **Add a failure that changed the design.** Verify the corpus-before-mechanism or receipt-reuse history and show what was deleted, deferred, or simplified because of evidence.
6. **Attach evidence and uncertainty to the remaining claims.** Use existing record note bullets for source, example, counterexample, availability, and confidence. No schema expansion is needed to start. Label design aims separately from measured results.
7. **Resolve the ending.** Keep the personal voice, name concrete limitations, and offer two or three finite questions readers can answer. Remove the competing profession-wide conclusion.
8. **Draft, then test comprehension with an unfamiliar developer.** Ask them to explain what SASE owns, why the lifecycle matters, what has actually been demonstrated, and which idea they could reuse. Use their confusion to cut terminology before doing sentence-level polish.
