# SASE blog album: operational lessons and the remaining gaps

Independent research by **cdx**, 2026-12-04.

The album already covers most of SASE's mechanisms. The best remaining additions explain what building and operating those mechanisms taught you. I would consider **three new records now**, with **two optional records** about choosing and running swarms. Each should earn its place through a concrete example; none needs a new section.

The three strongest claims are: important rules eventually need executable enforcement; supporting multiple harnesses creates a continuing compatibility burden; and an engineering control surface must represent uncertainty honestly. These are useful to someone who never installs SASE, which makes them particularly suitable for an introductory essay.

This report ends with the ranked, capture-ready recommendations. Suggested first-person claims are proposed wording for Bryan to accept or rewrite, not quotations or claims about experiences I have independently observed.

## What I checked, and what changed

I inspected the album schema, all **65 record claims**, their indexed notes, and the relevant tasks and notes in `sase_blog.md` through Bob's read-only commands. There are **15 current section choices**, all populated, and all 65 records have status `seed`. This is 14 more records than the 51 counted by the supplied round-two report. I did not edit the vault.

I read the supplied [round-two research](sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md) through `sase artifact read`, and separately read Bryan's annotation snapshot through `bob ref show ref/chat/sase_blog_zettel_album_round2.md`. That reference is marked finished and has **13 highlights, zero comments**. Its annotation snapshot is dated 2026-12-04; this is a saved snapshot, not live PDF state.

The highlighted material includes the machine bottleneck, ToolRuns, the turn/session/clan/tribe vocabulary, commit attribution, different types of tokens, and an ordinary change followed end to end. The first five now have clear homes in the album:

| Earlier idea | Current home | Consequence for this round |
| --- | --- | --- |
| Compute limits | `the_machine_is_the_bottleneck` | The tools section is no longer empty. |
| Durable command records | `every_command_is_a_record` | Do not propose ToolRuns again under another title. |
| Agent hierarchy | `turn_session_clan_tribe` | The vocabulary gap is filled. |
| Commit attribution | `commit_tags` | Add a measured example here, not a second provenance record. |
| Different types of tokens | `types_of_tokens` | Expand the spending practice in this record. |
| One ordinary change | Task `sase_blog#^one-bob-e2e-feature` | The example already has an owner even though it has no record yet. |

`plans_that_scale`, `fighting_slop`, `alternations`, `mentors`, `agent_hijack`, and `the_wait_directive` are also present. A missing filename from the old report is therefore not sufficient evidence of a missing idea.

The Bob CLI example deserves particular care. Bryan has already highlighted it and created the task **“Select one bob-cli feature to showcase in ‘How I Use SASE?’ section!”** It is currently under Blocked. The appropriate next step is to complete that selection and let the actual feature supply the record's title and claim. I would not create another generic example-selection record alongside it.

My project evidence comes from SASE checkout **`394ad95ba2eddbe11e5f7ece599e68d20deeb60f`**, audited decision-memory reads, and selected documentation and tests. I inspected tests as evidence of intended contracts; I did not run a verification suite or conduct a new operational benchmark. I did not read any other researcher's report or transcript from this swarm.

## The filter for a worthwhile addition

For this round, I used four questions:

1. Does the claim answer a reader question that the current records leave substantially unanswered?
2. Is there a specific example or failure behind it, rather than another abstraction to define?
3. Can it stand on its own without repeating an existing claim or an already-owned task?
4. Can its paragraph distinguish implemented behavior, design intent, and unmeasured benefit?

This is an editorial filter, not a proposed change to the album schema. More records are useful only when they make the eventual writing easier. Several plausible ideas below are better as notes on existing records.

## Finding 1: SASE has a strong story about turning instructions into mechanisms

The current album has memory, skills, deterministic jobs, gates, finalizers, and tools. It has less explicit coverage of **how a repeated instruction graduates into something the software enforces**.

The clearest evidence is `decisions:guarded-recipes`. It records that instruction-led routing of heavy checks through the tool wrapper plateaued near **90%**. The response was a small shell guard that rejects an incorrectly routed check and tells the caller how to run it correctly. This is unusually good introductory material: a specific failure, a modest intervention, and a general lesson.

The distinction matters. A memory entry can tell an agent to use the wrapper. A recipe guard can refuse the wrong invocation. A finalizer can independently check a completion postcondition. These mechanisms have different strengths and costs. The lesson is to move suitable invariants into the execution path, while leaving judgment in instructions and review.

Do not turn the 90% figure into a before/after performance result. The decision records an adoption plateau, not a controlled study or a measured universal improvement after the guard landed. The guard deliberately permits a reasoned bypass and is explicitly **not a security boundary**. Its value is reducing ordinary operational mistakes.

Evidence: audited `decisions:guarded-recipes`; [guarded recipe behavior in the checked-out documentation](https://github.com/sase-org/sase/blob/394ad95ba2eddbe11e5f7ece599e68d20deeb60f/docs/reference/automation/tools.md#guarded-recipes) (look for the guarded-recipes discussion if the generated anchor changes); `decisions:host-owned-completion` and `decisions:handoffs-end-through-host-completion`.

External context: Birgitta Böckeler separates guidance supplied before an agent acts from feedback that lets it correct its work, and distinguishes deterministic checks from model-based judgment. That vocabulary helps explain the SASE example without presenting SASE as the inventor of the general approach. [Harness engineering for coding agent users, 2026-04-02](https://martinfowler.com/articles/harness-engineering.html).

**Overlap test:** `fighting_slop` lists instruments; this proposed record explains when prose should become an instrument. `mayor_vs_cockpit` allocates responsibilities between code and models; this record shows one migration across that boundary. If the essay has room for only one paragraph, attach the guard story to `mayor_vs_cockpit` instead.

## Finding 2: model independence has an engineering cost worth showing

The album explains the upside of wrapping agent CLIs, choosing model pools, and running providers together. It should also explain why a common launch interface is only part of the work.

Two decision records supply concrete stories:

- `decisions:adapters-normalize-harnesses` describes a harness wait that was an invisible keep-alive rather than a true suspension. A prompt telling the model to use a SASE monitor could not, by itself, control a background decision made by the harness. The adapter had to normalize the behavior or detect and reject the violation.
- `decisions:instructions-per-invocation` records duplicate contract loads, missing home instructions, and instruction discovery differences across providers. This is a context-delivery problem, not a model-quality ranking.

Current documentation distinguishes explicit instruction delivery for Claude, Codex, Grok, and Muse from native discovery for Antigravity, Qwen, and OpenCode. It also explicitly says that rendering a bundle does not establish that a provider loaded it. Historical bundle inspection and observed-delivery verification answer different questions. [Instruction bundles](https://github.com/sase-org/sase/blob/394ad95ba2eddbe11e5f7ece599e68d20deeb60f/docs/reference/memory/instruction-bundles.md).

The codebase contains concrete contract tests: [Muse wait-claim guards](https://github.com/sase-org/sase/blob/394ad95ba2eddbe11e5f7ece599e68d20deeb60f/tests/llm_provider/test_muse_wait_guard.py) and [Grok/Muse instruction delivery](https://github.com/sase-org/sase/blob/394ad95ba2eddbe11e5f7ece599e68d20deeb60f/tests/llm_provider/test_explicit_instruction_providers.py). These are evidence of implementation and intended behavior, not proof that every current provider version conforms in production.

For the post, choose **one** story. The reader does not need provider flags, byte caps, or a transport matrix. The payoff is that keeping control above several vendors requires maintaining a common operational contract below the UI.

**Overlap test:** `sase_is_a_meta_harness` defines the architecture; `model_alias_pools` describes selection; this claim explains the ongoing cost of that architecture. Round two parked adapter normalization as a note. I would promote it only if you want the Agent CLIs section to contain a substantive engineering lesson alongside installation, retries, and cost display.

## Finding 3: the control surface has to admit what it cannot establish

SASE's docs contain a coherent principle that is not yet an explicit album claim:

| Observation | Honest representation |
| --- | --- |
| A metrics probe failed | Missing value with a reason, not zero |
| A command wrapper disappeared | `lost`, not a guessed exit code or duration |
| Failure evidence is insufficient | `UNKNOWN`, not an unsupported “pre-existing” claim |
| A failure has an independent witness | `KNOWN`, while preserving the original nonzero outcome |
| A goal ledger has not recently synced | A visible freshness state, not implied global currency |
| An instruction bundle was rendered | Intended context; delivery still needs separate evidence |

These examples come from [Tools: incomplete evidence and failure triage](https://github.com/sase-org/sase/blob/394ad95ba2eddbe11e5f7ece599e68d20deeb60f/docs/reference/automation/tools.md#incomplete-evidence), [Goals: freshness](https://github.com/sase-org/sase/blob/394ad95ba2eddbe11e5f7ece599e68d20deeb60f/docs/reference/work-units/goals.md#freshness), and the instruction-bundle documentation above. The governing decisions include `decisions:triage-annotates-does-not-change-exit-codes` and `decisions:receipts-prove-before-they-skip`.

This is more than collecting logs. It is a policy for what conclusions the system may draw from them. A person deciding whether to accept a result needs the distinction between absence of evidence and evidence of success.

A good paragraph could use a hypothetical agent reply, clearly labeled illustrative: “The tests failed, but those failures were already there.” Then explain what independent evidence would justify that sentence. Do not invent a real incident or claim the triage machinery proves semantic correctness. A known failure remains a failure; the system has learned something about attribution.

**Overlap test:** `every_command_is_a_record` owns durable execution history. This candidate owns the meaning and limits of that history across several surfaces. If you do not want a cross-cutting principle record, make this the second paragraph of the ToolRun record.

## Finding 4: explain the research method, not just the provider count

The current `multi_provider_swarms` claim emphasizes access to competing models. Its notes already ask for an example where different models contributed distinct design insights. `research_swarms` describes your progression toward research and requirements work. Neither claim yet spells out why the order of collaboration matters.

The prompt for **this investigation** supplies a concrete example: five researchers investigate independently, may use common source material, cannot read peers' current reports or indirectly acquire their findings, and write separate reports for a lead to synthesize afterward. This is a reproducible method the reader can understand without installing SASE.

The defensible claim is about a procedure intended to preserve different search paths. It is not proof that five providers are statistically independent, that agreement is correct, or that their errors are uncorrelated. In this run the separation is an instruction to the researchers; I have not established a mechanical access barrier.

Anthropic's research-system account describes separate context windows and independent exploration, while also identifying token cost and coordination limits. Its architecture is useful context, but its internal evaluation does not measure SASE and should not be borrowed as SASE's performance result. [How we built our multi-agent research system, 2025-06-13](https://www.anthropic.com/engineering/multi-agent-research-system).

A useful example in the eventual record would preserve one disagreement and show which source settled it. Count useful corrections or distinct evidence, not votes. If all the paragraph says is “different models have different perspectives,” it belongs in `multi_provider_swarms` rather than a new record.

## Finding 5: the smallest adequate workflow is part of operating the factory

The album is rich in ways to coordinate more work. A reader could reasonably ask when you use one agent, a sequential continuation, independent research, or a phased implementation. The `types_of_tokens` record addresses spending categories and `model_alias_pools` addresses routing, but neither explicitly owns **the choice of workflow size**.

This candidate is weaker than the first three because I did not measure your actual selection policy. It should be written as an emerging rule or tradeoff, not an established account of your daily behavior.

A small decision table could make the idea concrete:

| Shape of uncertainty | Candidate approach |
| --- | --- |
| Clear task, localized change | One agent |
| Work must cross waits or several bounded turns | A session with mechanical continuation |
| Several independent lines of inquiry could change the decision | Independent research followed by synthesis |
| Implementation has real dependencies | A phased plan that makes dependencies explicit |

This is a proposed editorial model, not a SASE dispatch algorithm. A deliberately modest example belongs beside it: a case where adding another agent would add coordination without adding useful evidence.

Anthropic's 2024 guidance recommends increasing agent-system complexity only when simpler approaches fall short. The page now warns that the tooling landscape has changed, so cite the durable design principle rather than treating its old implementation examples as current product advice. [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).

Do not substitute “more throughput” for a measured human benefit. METR's February 2026 update describes selection effects and unreliable task-level timing when people operate concurrent agents; it does not supply a SASE speedup estimate. That supports recording human effort, elapsed time, rework, and accepted outcome separately in the already-owned Bob CLI example. [METR's experiment-design update](https://metr.org/blog/2026-02-24-uplift-update/).

## Ideas I would preserve without adding another record now

- **“AI broccoli.”** `sase_blog.md` still contains “Add AI broccoli section to blog,” with an imported note dated 2026-09-10. I found no definition in the inspected blog material or a matching note title. This may be a valuable personal metaphor, but I cannot tell whether you meant maintenance work, high-quality AI output, or something else. Preserve it as a question for your own drafting; do not silently replace the intended meaning with an agent's invention.
- **Mechanism follows corpus.** The deletion history in `decisions:corpus-before-mechanism` is strong, but this was already proposed and not highlighted in the round-two snapshot. `memory` already carries your joke about implementing memory every wrong way. Add one precise failure-and-deletion story there before creating another memory record. A non-highlight is evidence of no recorded endorsement, not proof of rejection.
- **Handoffs must preserve unfinished work.** `decisions:handoffs-end-through-host-completion` records actual lost-work motivation for staging continuation until finalizers settle. It is a strong story for `host_owned_completion` or `agents_are_single_turn`; another standalone monitor/handoff record would likely duplicate them.
- **Supervise outcomes.** The current goal docs describe the ledger as shipped and binding/claims/attention surfaces as later work. Keep this distinction in `goals`. A decision stating the intended binding invariant does not, alone, prove the complete workflow is implemented.
- **Who still decides what is worth building?** Your `research_swarms` notes explicitly map the progression to shaping PRDs. That is a useful counterweight inside the factory introduction and conclusion: tests and completed work do not by themselves establish that the product was worth making. It does not need a second manifesto record.
- **Prototype limitations and permission boundaries.** Fold a concise, factual limitations paragraph into the existing personal framing, workspace, and gate records. Do not infer sandboxing from separate clones or imply that turning off provider prompts creates a security model.
- **Renames and the draft workflow.** `sase_blog#^merge-service-plugins`, `^reconcile-sase-blog-contents`, and `^plan-sase-blog-drafts` already own these changes. Use current schema keys for capture until the schema changes; do not add a new Configuration key merely because the task exists.

## Reading and evidence limits

No new reading is a prerequisite for capturing the first three ideas: SASE's own decisions and behavior provide the essential evidence. The external material is optional context for drafting and attribution.

I batch-checked five external sources in Bob:

| Source | Library result |
| --- | --- |
| Böckeler, *Harness engineering for coding agent users* | Not found under `ref/` |
| Anthropic, *Effective harnesses for long-running agents* | Already queued since 2026-03-15; legacy backlog; zero annotations |
| Anthropic, *How we built our multi-agent research system* | Not found under `ref/` |
| Anthropic, *Building effective agents* | Already started since 2025-10-27; legacy record; zero annotations |
| METR, experiment-design update | Not found under `ref/` |

The long-running-agent article explains incremental work, progress artifacts, and recovery across fresh contexts. It supports adding detail to existing turn and handoff records, rather than creating another one. [Anthropic, 2025-11-26](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). “Not found” means absent from the checked reference index, not that you have never read the source.

Library check: 2 of 5 candidates already in your library (0 finished).

## Ranked recommended new records

Ranking weighs distinctness, available evidence, and usefulness to an introductory reader. Capture the first three only if they feel like claims you want to own; the last two are optional and can be folded into existing swarm records.

1. **Rules Become Code** — `rules_become_code` · section `automation` · suggested status `seed`.

   **Proposed claim:** “When I keep giving agents the same operational instruction, I look for a way to enforce it in the tool or runtime. SASE's check-wrapper rule became a recipe guard after prompting alone stopped improving compliance.”

   **Why first:** It turns several SASE features into one transferable engineering lesson. **Evidence to attach:** `decisions:guarded-recipes`, including the roughly 90% plateau and the explicit bypass/security limitation. **Distinct from:** `fighting_slop` lists tools; this explains the move from advice to enforcement. **Smallest useful draft:** one failure, one rejected raw invocation, one tradeoff. **Merge fallback:** `mayor_vs_cockpit`.

2. **Model Independence Has a Maintenance Bill** — `model_independence_has_a_cost` · section `the_agent_cli` · suggested status `seed`.

   **Proposed claim:** “Choosing among agent CLIs means maintaining a common contract across different instruction loaders, waiting behavior, and completion semantics. Model independence is useful because SASE does that compatibility work, and costly because it keeps having to do it.”

   **Why second:** It makes the meta-harness argument concrete and candid. **Evidence to attach:** the Muse waiting decision or the instruction-delivery failures, plus a relevant adapter test. **Distinct from:** selecting a provider and defining a meta-harness. **Smallest useful draft:** one compatibility incident and its cost; avoid a provider matrix. **Merge fallback:** `sase_is_a_meta_harness`.

3. **Unknown Is a Real State** — `unknown_is_a_real_state` · section `tools` · suggested status `seed`.

   **Proposed claim:** “SASE should show me what it cannot establish: a missing measurement, a lost command, stale shared state, or a test failure without enough evidence to blame elsewhere. An honest unknown is more useful than a reassuring status inferred from incomplete evidence.”

   **Why third:** It answers how the operator can trust the display without promising that SASE makes agents correct. **Evidence to attach:** ToolRun incomplete-evidence rules and `decisions:triage-annotates-does-not-change-exit-codes`; use goal freshness only as a brief second example. **Distinct from:** recording execution versus deciding what the record warrants. **Smallest useful draft:** “pre-existing failure” versus witnessed `KNOWN`, with the exit code unchanged. **Merge fallback:** `every_command_is_a_record`.

4. **Independent Drafts Before Synthesis** — `independent_drafts_before_synthesis` · section `how_i_use_sase` · suggested status `seed` only if you want a method record.

   **Proposed claim:** “My research swarm first produces separate investigations from shared inputs, then brings the reports together. The order is deliberate: I want several search paths available before one answer starts shaping all the others.”

   **Why fourth:** This request itself supplies a concrete procedure, so the record can teach something beyond naming five models. **Evidence to attach:** the independence instruction and, later, one source-resolved disagreement from a completed investigation. **Distinct from:** provider diversity as a capability. **Limit:** separation is not proof of independent errors or increased accuracy. **Merge fallback:** `research_swarms` and the existing unique-insights note on `multi_provider_swarms`.

5. **Not Every Task Needs a Swarm** — `not_every_task_needs_a_swarm` · section `how_i_use_sase` · suggested status `later` until you have a personal example.

   **Proposed claim:** “Running the factory includes choosing how much coordination a task deserves. I want the smallest workflow that resolves the uncertainty: sometimes one agent, sometimes several independent investigations, sometimes a plan with dependent phases.”

   **Why fifth:** It provides a practical operating principle and keeps an introduction rich in orchestration from implying that maximal orchestration is always desirable. **Evidence to attach:** one actual choice to use fewer agents and what made additional coordination unnecessary. **Distinct from:** token categories and model-pool selection. **Limit:** this is a proposed rule, not a measured account of your present workflow. **Merge fallback:** a short decision table inside `research_swarms` or `types_of_tokens`.
