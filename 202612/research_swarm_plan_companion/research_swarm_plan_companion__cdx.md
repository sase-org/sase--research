# An optional planning stage for research swarms

Independent research by **cdx**, 2026-12-05. This report does not use the other researchers' reports, conversations, or findings.

**Recommendation:** Add opt-in `plan=true` and `plan_model=@xlarge` to the research plugin. Launch `research.<id>.plan` after `research.<id>.final`, using the lead's explicitly registered report as input. Run planning alongside optional publication work. Reuse `/sase_plan`, its validation, and the existing plan gate. Keep publication independent of planning and its eventual approval or implementation.

This is a useful automation of a recurring handoff. Its value is eliminating manual prompt construction and report lookup, not adding another independent researcher. The implementation can mostly be a plugin macro change. Its correctness depends on the report handoff, scope interpretation, and existing session semantics—not merely adding a segment separator.

## What the task actually asks for

I retrieved the `plans-in-research-swarms` task from the Bob `sase` note through a read-only query, then read its two attached example prompts through audited `sase artifact read` calls. The examples are `file/clip-20261205-072151-bob-cli.md` and `file/clip-20261205-072151-bob-cli-i-want-to-add-support-for-album.md` in the vault. These are shared input material, not this swarm's reports.

The examples establish a specific workflow:

1. Launch a research swarm for a proposed feature in the feature's project, requesting critique and a recommended solution.
2. Manually launch a new planning agent in that same project. It uses `@xlarge`, waits on the research lead's `.final` agent, and reads the lead's `__final.md` report.
3. The follow-up accepts the recommended requirements as its starting point but leaves planning and work decomposition to the planner. It preserves an exception for memory changes and includes the original feature-specific context and `#beau` instruction.
4. The follow-up ends with `#plan`; it is not a request for another research report.

The task does **not** establish that planning should be on by default, require a linker, wait for media, automatically approve a proposal, always make an epic, or immediately implement every recommendation. Those would be additional product decisions.

There is one important semantic difference between the manual and automated forms: the manual prompt can say that the user agrees with recommendations they have read. A future `plan=true` dispatch cannot truthfully claim that review already happened. It can authorize using the forthcoming recommendation as the proposed plan's baseline. Approval remains a separate step under the normal SASE policy.

## Findings from the current implementation

The inspected SASE revision is `25d7ede23fe53bb568283b7fb90f8b758c9ac304`; the research plugin revision is `50b479b23def0e633bd8be6fff4528ff008f3795`. Code links below pin these revisions.

| Existing behavior | Consequence for this feature |
| --- | --- |
| `#research_swarm` is packaged in `sase-research-artifacts`, with typed inputs, private `_queue` and `_report_records` helpers, and optional segments. | Add the orchestration in the plugin; no special scheduler primitive is needed. [Macro definition][macro] |
| Enabled independent researchers precede `.final`. `.image` and `.audio` wait on `.final`; `.linker` waits on the lead and enabled media producers. | `.plan` can use the same direct dependency on `.final`. [Macro stages][stages] |
| `run_linker = linker or run_visual or audio`. The lead writes `<name>__final.md` when that is true, otherwise `<name>.md`. | Planning must handle both names. Do not force linker execution merely to obtain the `__final` suffix. [Output selection][output-selection] |
| The lead's explicit registration step exists only inside `if run_linker`. The default-expansion test explicitly expects no registration command. | `plan=true` without media/linker needs an additional registration condition. This is a concrete prerequisite, not a hypothetical enhancement. [Lead handoff][lead-handoff], [default test][default-test] |
| Registered report records expose `wait_name`, `label`, `source_path`, `path`, and `ref` through deferred `wait.artifacts`. | Reuse that interface; select the source by producer and expected label shape rather than directory scans or latest-file heuristics. [Report records][report-records] |
| The linker must preserve the lead's claims and recommendations; it is forbidden from resolving open questions or adding research. | The lead is already the substantive planning input. Waiting for the linker adds presentation dependencies without adding authorized design decisions. [Linker role][linker-role] |
| Leading directives on a macro invocation attach to its first generated segment, while the leading project/VCS reference is propagated. | A leading `%auto` or `%m` is not automatically a planner override. Preserve the target project and document role-specific model configuration. [Swarm expansion][swarm-expansion] |
| `#plan` invokes `/sase_plan`; `sase plan propose` validates, archives, and stages host adoption. | Reuse this path rather than inventing a proposal file under the research directory or launching a coder directly. [Plan macro][plan-macro], [proposal handler][proposal-handler] |
| Plan gates inherit clan metadata and agent sessions can include subsequent code turns. | Adding a planner changes whole-clan completion semantics when review or implementation remains outstanding. [Gate metadata][gate-metadata], [session wait tests][session-tests] |

The template already accommodates zero independent researchers. The planner should work after a solo `.final` run too. Provider gating must not leave dependencies on absent researchers, and a hard-disabled planner model should produce the normal model/launch diagnostic rather than silently omit the requested planning work.

## Why the separate planner is a good idea

Research and planning have different deliverables. The researcher asks what should be built and challenges the premise. The planner verifies the chosen direction against the current repository, defines a bounded implementation, and supplies acceptance criteria and dependencies. A separate agent makes that change of responsibility explicit and gives planning a fresh context window.

The proposal should remain opt-in because many research questions produce no implementation work. Even engineering research can conclude that the proposed feature should not be built. A mandatory planner creates cost and pressure to invent work simply to satisfy its role.

The closest useful general pattern is a fixed workflow with an artifact boundary between synthesis and planning. Anthropic distinguishes predefined workflows from agents that dynamically choose their own control flow, and recommends simple composition before more elaborate orchestration. Its prompt-chaining pattern explicitly uses one stage's result as the next stage's input. That supports using SASE's existing macro graph, rather than a new research controller. These are architectural comparisons, not evidence that this exact SASE feature improves quality. [Building effective agents][effective-agents]

Anthropic's account of its research system supports independent context windows and explicit task boundaries, but also reports substantially greater token use for multi-agent work and difficulties with tightly coupled coding tasks. That argues for one focused downstream planner, not another planning swarm or a mandatory critique loop. Its reported benchmark gains should not be extrapolated to this feature. [Multi-agent research system][multi-agent-research]

A fresh planner is not inherently an independent reviewer. It is deliberately conditioned on the synthesis and can inherit its mistakes. Require targeted verification of repository facts and unresolved assumptions. Do not describe an extra agent as a guarantee of correctness.

## Proposed contract and requirement adjustments

The following are deliberate clarifications or adjustments beyond the short task title.

**Opt-in and model selection.** Add `plan: bool = false` and `plan_model: model = "@xlarge"`. The latter matches the manual example and the plugin's existing role-model convention. Supplying `plan_model` alone must not enable the stage. Append inputs rather than inserting them among existing positional arguments. A future consistent redesign of all role-model inputs can migrate these together; this feature need not solve that larger API question.

**Planning follows synthesis.** The direct dependency is `.final`, even when `.linker` runs. `plan=true` must not imply image, diagrams, audio, or linker. No existing publication stage should acquire a wait on `.plan`. This retains the manual example's timing and prevents a review gate or failed planner from holding up the report.

**Registration becomes a producer obligation when planning needs it.** Require explicit registration of the lead report when `run_linker or plan` is true. Register only the completed lead report, once, with its actual `research:<repo-relative-path>` label and no `--move`. Registration failure means the lead has not completed the promised handoff.

There is a small but important implementation trap: the existing `if run_linker` block contains both the instruction forbidding the lead from creating `<name>.md` and the registration step. Do **not** simply widen that whole block to `if run_linker or plan`; it would tell the no-linker lead both to create and not to create `<name>.md`. Keep the publication restriction under `run_linker`, and separately guard registration with `run_linker or plan`.

**Use the recommendation as a proposed baseline.** The planner should preserve explicit user requirements and use the lead's recommended solution for the initial design. It must enumerate material requirement changes, rejected alternatives that matter, and remaining assumptions. It may depart from the recommendation when code inspection or stronger evidence warrants it, with reasons. It must not claim that the user has already endorsed a report generated after launch.

**Preserve the memory exception.** Opting into planning is not a blanket authorization to modify durable memory. The planner must follow the applicable `/sase_memory_write` procedure before authoring any such part of its proposal, and retain the manual example's requirement for explicit approval where it applies. This research report does not propose changes to memory files.

**Plans belong to the normal plan lifecycle.** The planner writes a scratch `sase_plan_<name>.md`, selects tale versus epic using the current skill, validates, and proposes. It does not publish `<name>__plan.md` as an additional research report, assign an epic automatically, or implement source changes during the planning turn. The normal gate can launch implementation after the applicable approval.

**No automatic autonomy escalation.** `plan=true` enables producing a proposal; it does not synthesize `%auto`. Reuse the existing live approval policy. Do not invent a second consent system or silently override an explicitly configured policy. Document that a directive before the swarm does not necessarily reach `.plan`; test the actual planner launch metadata rather than relying on its placement in the raw prompt. A `plan_auto` parameter or generic role-selector syntax is unnecessary for the first implementation.

**Allow an honest no-plan outcome.** If the recommendation is to do nothing, the work is already done, or the request is informational, the planner should explain why no proposal is appropriate. If a material architectural choice remains unresolved, it should use the existing questions workflow. Missing or ambiguous report input is an input failure, not permission to synthesize a plan from memory or a neighboring report.

**Define what completion means.** With planning enabled, the research clan may remain awaiting review or active through a plan session even after the report is published. Preserve this truthful aggregate behavior. A consumer interested only in findings should wait on `.final`; a consumer interested in canonical presentation should wait on `.linker` when present. A wait on the planner's whole session can include subsequent implementation; it must not be documented as merely “proposal ready.” This is a compatibility/documentation point, not a reason to rewrite scheduler semantics.

## Implementation shape

The orchestration is small enough to keep in the existing plugin macro for the first version. A private helper for lengthy planner instructions is reasonable. A new public `#research/plan` API is optional future reuse, not a prerequisite.

An illustrative segment, using existing syntax, is:

```text
%if(should_run={{ plan }}) %id(plan, clan=research.{@1}) %m:{{ plan_model }}
%wait:research.{@1}.final #_queue

You are the implementation planner for this research request.
Read the registered lead report, inspect the target repository,
and create and propose the appropriate SASE plan.

Original research request, for goals and constraints:
{{ prompt }}

Lead report records:
#_report_records
```

This is a design sketch, not an applied patch. The real prompt needs the source-selection and scope rules below and an explicit instruction to use `/sase_plan` or the normal `#plan` expansion. Prefer invoking the existing skill over copying its schema and lifecycle rules into the plugin.

The planner should inherit the same target project as the other generated segments. `research` is the output sidecar, not the repository whose feature it must plan. Do not hardcode `+sase` or switch its primary project to the research repo. Preserve domain constraints and useful macro expansions from the original request, while making clear that research-stage instructions about writing an analysis are context and that this role's deliverable is a proposal.

Reuse `_queue` so priority, capacity, and the current quarter-weight convention apply consistently. Queue weight is an admission setting, not a measured promise that a planner costs a quarter as much as another task. Changing that convention should be justified separately.

The dependency graph should be:

| Stage | Waits for | Output |
| --- | --- | --- |
| Independent researchers | Existing external wait, if supplied | Independent reports |
| `.final` | Enabled researchers, or the existing solo path | Consolidated report and required snapshot |
| `.plan`, if enabled | `.final` | Validated proposal and normal plan gate, or explained no-plan outcome |
| `.image` / `.audio`, if enabled | `.final` | Existing optional media |
| `.linker`, if enabled | `.final` and existing enabled media | Existing canonical publication |

There is no arrow from `.plan` to the media or linker stages. A pending plan review must not become a publication barrier. Avoid making the planner a successor turn of `.final`: the plan gate would then extend the very session that media agents await.

### Exact report selection and provenance

Use the same deferred `_report_records` helper already used by the linker. Its raw-protected runtime Jinja must remain deferred until dependency artifacts exist; evaluating `wait.artifacts` at initial macro rendering is too early.

Select exactly one Markdown record satisfying all of the following:

- Its `wait_name` is this dispatch's `research.<id>.final`.
- Its label is a `research:` reference.
- Its path shape matches the lead's chosen naming mode: `<YYYYMM>/<name>/<name>__final.md` with a linker, or `<YYYYMM>/<name>/<name>.md` without one.

Use the recorded `file:` snapshot reference for stable source bytes, read through `sase artifact read`, and retain the canonical label for semantic provenance. An implementation can also use the established canonical-read-with-snapshot-fallback convention, but it should make the selected source version explicit. Derive the directory from the label, never the current date. Never use another agent's absolute `source_path` as a cross-workspace edit target.

Do not fork the lead transcript by default. The report plus original task is a smaller, inspectable interface and avoids carrying over research-role instructions. Inspect primary code as necessary; consult supporting reports only if a specific unresolved issue requires them. Do not routinely restart synthesis over every independent report.

Record a deliberate derivation link in the plan's existing transient frontmatter inlet:

```yaml
links:
  - ref: research:<actual-relative-lead-report-path>
    relation: derives-from
    description: Converts the consolidated recommendation into implementation work
```

This inlet is consumed by `sase plan propose` and becomes a managed link. There is already a proposal test for exactly this relation to a research report. [Plan link inlet][link-inlet], [inlet test][inlet-test]

Although the current skill and macro text encourage audited reads for plan links, the inspected read-candidate code explicitly says a read is not automatically a derivation, and the document-derivation dispatcher does not infer arbitrary plan-to-research edges. Require the explicit inlet if that edge is part of the feature's contract; do not rely on incidental read logging. [Read candidates][read-candidates], [derivation dispatcher][derivation-dispatch]

The plan must contain enough requirements and acceptance criteria to implement it without relying on a long research document as an unstated specification. Link to the research for evidence and rationale, not as a substitute for a complete plan.

### Lifecycle and failure handling

After the planner calls `sase plan propose`, it waits only for that staging command to finish, then completes through `/sase_final`. The host adopts the gate after finalizers settle. It must not wait for approval, poll a response file, spawn a coder itself, or issue a second handoff. This follows `decisions:handoffs-end-through-host-completion`, with the no-blocking principles from `decisions:gates-never-block` and `decisions:single-turn-agents`.

A failed `.final` can leave its identity-dependent planner waiting under existing SASE behavior; this is not an automatic fallback to partial research. A successful lead with no valid artifact should cause an explicit source diagnostic if the planner is released. In both cases, no code implementation should start. Existing tests demonstrate that failed identity dependencies can remain waiting. [Failure wait test][failure-wait]

A planning failure must leave the research report useful and must not change the linker's dependencies. A publication failure must likewise not invalidate a proposal based on a valid lead snapshot. Treat report production, proposal creation, review, and implementation as distinct outcomes.

Use the normal plan session promotion and naming rules. `research.<id>.plan` is the visible agent identity; later gate and code turns may have host-managed `--...` names. Do not manually preallocate those turn names or conflate the dot-suffixed swarm role with a `--plan` session member.

## Alternatives and tradeoffs

| Approach | Benefit | Why I would or would not choose it |
| --- | --- | --- |
| Optional planner after `.final` | Matches the example; fresh context; independent of media latency | Recommended. Requires a reliable report handoff and explicit gate semantics. |
| Planner after `.linker` when present | Always consumes the reader-facing publication | Unnecessary default: the linker may not change the recommendation, and media failures become planning dependencies. Appropriate only if publication itself is a required input. |
| Lead both researches and proposes | Saves one model launch and reuses its context | Rejected as the default: mixes research and implementation responsibilities and risks extending `.final` into a session awaited by publication stages. |
| Linker creates the plan | Reuses a downstream agent | Violates its editorial contract and couples planning to an optional publishing step. |
| Human launches planning after reading | Preserves an explicit research-review checkpoint | Keep `plan=false` for exactly this use. It remains best when the question is whether to proceed at all. |
| Generic role indexing, callback, or arbitrary postprocessor system | Could support more future workflow variations | Too broad for this task. A single optional segment exercises existing capabilities and can supply evidence for later generalization. |

I would initially omit a `plan_prompt`, `plan_tier`, `plan_auto`, and status-manifest API. They are credible future additions, but the supplied example can be supported with the original task, report, existing plan decisions/questions, and a model override. If users repeatedly need planning-only constraints that must not influence research, add a typed `plan_prompt` then, with a clearly documented precedence rule.

A dedicated structured `planning` output variable could later help consumers distinguish proposed, declined, and failed. It is not needed to launch this pipeline because no publication consumer should depend on the planner. Existing proposal and gate records already carry the operative state.

## Verification and acceptance criteria

The implementation should extend the plugin's current macro tests, which already cover typed inputs, graph shape, queue settings, provider gating, and real artifact-create/query/render behavior. Avoid proving correctness only with assertions that a prompt contains `#plan`. [Existing macro tests][macro-tests]

1. **Default compatibility:** omitted `plan` and `plan=false` preserve current agents, filenames, waits, and default behavior. `plan_model` alone does not add an agent. Preserve existing positional argument bindings.
2. **Minimal planning run:** `plan=true` adds exactly one `.plan` agent, waiting only on `.final`; no extra linker is implied. The lead writes and registers `<name>.md` without receiving the linker-only prohibition against creating it.
3. **Companion combinations:** cover linker-only, image, diagrams-only, audio-only, and combined media with planning. The planner always consumes the lead; no publisher waits on it. Existing publication naming remains intact.
4. **Solo and provider cases:** zero independent researchers still produce a lead and planner; hard-disabled researcher providers leave no phantom waits. Model selection and disabled-model diagnostics work for the planner.
5. **Deferred artifact delivery:** register a temporary lead snapshot, query it through the real artifact-context API, and render the planner's runtime records. Cover both naming modes, unrelated Markdown, wrong producers, zero matches, and multiple matches.
6. **Dispatch and path isolation:** two swarms in one prompt produce distinct planner names and dependencies. Exercise a month rollover and a moved source file with an available snapshot. Never fall back to a glob for the newest report.
7. **Handoff lifecycle:** with fake providers, a valid proposal stages the normal gate, releases the planning turn, and permits publication while review remains pending. Verify clan membership and what session waits mean; do not run an expensive real swarm just to count agents.
8. **Approval policy:** `plan=true` alone never authors `%auto`. Verify default manual review and any explicitly activated live policy. A prefix directive is not assumed to configure every role.
9. **Provenance:** the proposed plan contains a `derives-from` edge to the selected lead report through the established inlet. Validate that this is not merely an audited-read event.
10. **Behavioral review:** use a small set of real examples: a straightforward feature, an architectural question, a no-change recommendation, and a request with a memory-change exception. Inspect scope changes, plan tier, acceptance criteria, clarification frequency, latency, and cost.

The plugin's wheel/resource contract should include the changed macro and any new private template. Run its guarded check through `sase tool run check` as required by its repository instructions. Run the appropriate core tests only if core code actually changes. A live lifecycle test may reveal a core defect, but that should not be presumed necessary up front.

**Verification performed for this research:** I inspected the source, governing decisions, example prompts, and existing tests. A direct source-template Jinja probe confirmed that the default and solo lead branches omit explicit registration while the linker branch includes it. This probe did not launch agents. An attempt to run the full workspace expansion API failed because its installed Rust binding lacks `plan_prompt_command_substitution`; I did not rebuild the environment or claim an end-to-end pass. No feature code was changed.

## Scope and confidence

High confidence: the plugin is the correct initial change location; the manual example waits on `.final`; registration is currently conditional on linker execution; the plan-gate and explicit link-inlet mechanisms already exist; leading directive propagation requires care.

Medium confidence: the recommended prompt contract will consistently produce better plans than the manual workflow. That is a quality hypothesis needing the example-based evaluation above. The exact clan/session behavior after plan approval should also be exercised through a real host test, rather than inferred only from metadata inheritance and session tests.

This proposal follows `decisions:rust-core-required`: macro composition can stay in the plugin, while any genuinely new shared scheduling, identity, or artifact-selection domain logic would belong in `sase-core` with corresponding bindings and the SASE revision pin. It also follows `decisions:machine-link-writes-off-primary`: use the supported plan-link inlet instead of manually editing generated link tables or another checkout. There is no demonstrated need here for a new Rust API, new scheduler state, or a replacement approval system.

The consulted external sources explain general tradeoffs only. They are not measurements of SASE and are not a reason to add more agents than the workflow needs.

## Recommended solution

Implement **one opt-in, artifact-fed planning agent in `sase-research-artifacts`**. Add `plan=false` and `plan_model=@xlarge`, place `.plan` after `.final`, and require the lead's explicit snapshot whenever planning is enabled. Keep the lead's existing filename rule and keep linker/media dependencies unchanged. Have the planner preserve the original task, verify the recommended design against current code, identify material scope changes, and submit a validated tale or epic through the normal SASE plan gate, with an explicit derivation link to its research source.

Preserve `plan=false` for research that must be reviewed before any planning starts. Preserve existing approval policy for implementation. Ship the small plugin extension with artifact and lifecycle tests before considering generic role overrides, more planning agents, or new workflow machinery.

[macro]: https://github.com/sase-org/sase-research-artifacts/blob/50b479b23def0e633bd8be6fff4528ff008f3795/src/sase_research_artifacts/xprompts/research_swarm.md
[stages]: https://github.com/sase-org/sase-research-artifacts/blob/50b479b23def0e633bd8be6fff4528ff008f3795/src/sase_research_artifacts/xprompts/research_swarm.md#L299-L324
[output-selection]: https://github.com/sase-org/sase-research-artifacts/blob/50b479b23def0e633bd8be6fff4528ff008f3795/src/sase_research_artifacts/xprompts/research_swarm.md#L163-L171
[lead-handoff]: https://github.com/sase-org/sase-research-artifacts/blob/50b479b23def0e633bd8be6fff4528ff008f3795/src/sase_research_artifacts/xprompts/research_swarm.md#L278-L292
[default-test]: https://github.com/sase-org/sase-research-artifacts/blob/50b479b23def0e633bd8be6fff4528ff008f3795/tests/test_macro_loading.py#L734-L747
[report-records]: https://github.com/sase-org/sase-research-artifacts/blob/50b479b23def0e633bd8be6fff4528ff008f3795/src/sase_research_artifacts/xprompts/research_swarm.md#L143-L154
[linker-role]: https://github.com/sase-org/sase-research-artifacts/blob/50b479b23def0e633bd8be6fff4528ff008f3795/src/sase_research_artifacts/xprompts/research_swarm.md#L314-L324
[swarm-expansion]: https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/agent/macro_swarm.py#L175-L187
[plan-macro]: https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/default_config.yml#L2583-L2586
[proposal-handler]: https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/main/plan_propose_handler.py#L170-L217
[gate-metadata]: https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/gate_turn/member.py#L10-L17
[session-tests]: https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/tests/test_axe_chop_wait_checks_plan_agent_sessions_identity.py#L43-L110
[link-inlet]: https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/sdd/artifact_link_inlet.py#L93-L170
[inlet-test]: https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/tests/test_plan_command_handler_metadata.py#L239-L321
[read-candidates]: https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/artifact_links/read_candidates.py#L1-L8
[derivation-dispatch]: https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/artifact_links/derive/_entry.py#L14-L46
[failure-wait]: https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/tests/test_run_agent_wait_blocking.py#L210-L257
[macro-tests]: https://github.com/sase-org/sase-research-artifacts/blob/50b479b23def0e633bd8be6fff4528ff008f3795/tests/test_macro_loading.py
[effective-agents]: https://www.anthropic.com/research/building-effective-agents
[multi-agent-research]: https://www.anthropic.com/research/multi-agent-research-system
