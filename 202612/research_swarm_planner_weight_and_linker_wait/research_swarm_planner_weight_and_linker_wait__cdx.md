# Improving research swarm weights and artifact dependencies

Researcher: cdx. Date: 2026-12-08. Scope: the `^improve-research` task in Bryan's Bob vault, `sase.md`.

**Recommendation:** give the research planner weight `0.25`, but first make an accepted plan's coder explicitly request its own weight, defaulting to `1.0`. Preserve explicit coder overrides and ordinary continuation inheritance. Keep the linker's direct dependency on `.final` in the initial change: that edge currently supplies essential report metadata as well as enforcing order. Removing it offers no normal critical-path improvement and requires a replacement input contract. If a cleaner dependency graph is itself the desired outcome, remove the edge only together with exact-producer report resolution and tests of the real runtime context.

This is a good, small scheduling improvement when scoped to the planner/coder boundary. It is not a reason to redesign queue inheritance, introduce configurable weights for every agent role, or make every dependency transitively expose its ancestors' artifacts.

The principal requirement adjustment is explicit: I recommend **deferring the requested `.final` wait removal**, unless graph simplification is valuable enough to justify the accompanying artifact-input change. This report also gives the safe implementation alternative for that requirement.

I researched independently. I did not read any other report, transcript, or findings from this swarm. No application code or vault task was changed.

The task retrieved through `bob_query` contains two implementation requirements:

1. Give `.plan` weight `0.25`, like the other research swarm agents; ensure a subsequent coder does not inherit the planner's weight, adding generalized support if necessary.
2. When the image agent runs, stop making `.linker` wait directly for `.final`, since waiting for `.image` should suffice.

The source list entries were at zero-based lines 114–116 when queried. The neighboring task about changing plan/research weights to `1` and coder weights to `4` is separate and should not be folded into this work.

**What the current code establishes**

I inspected these revisions, through authorized local checkouts:

| Repository | Revision |
| --- | --- |
| `sase` | `af4254f9679bd933ae2e99fb7a21e24ca9b474f6` |
| `sase-research-artifacts` | `b59d7bfe7d70cbf24272a0cd4c5cf2e452a11d1c` |
| `sase-core` | `fa74d83e1ad1ad111c0eca7f994536052d5eb5e1` |

The executable probes used this workspace's Python source and the environment's installed `sase-core-rs 0.46.3`. I inspected the Rust checkout separately; I did not rebuild it or benchmark a live swarm. The runtime observations below therefore identify the installed binding version as well as the source revisions.

The planner exception is deliberate. In `research_swarm.md`, `_queue` emits `%q(1.5x, w=0.25)` by default, preserving optional capacity and priority overrides. `_plan_queue` omits weight and documents why: weight currently survives plan review into the coder. The planner uses `_plan_queue`; the research, visual, audio, and linker segments use `_queue`. Existing tests explicitly assert that the planner has no authored weight and defaults to `1.0`. This is a known coupling to remove, not simply an overlooked macro argument. [Swarm queue definitions](https://github.com/sase-org/sase-research-artifacts/blob/b59d7bfe7d70cbf24272a0cd4c5cf2e452a11d1c/src/sase_research_artifacts/xprompts/research_swarm.md#L158), [planner contract tests](https://github.com/sase-org/sase-research-artifacts/blob/b59d7bfe7d70cbf24272a0cd4c5cf2e452a11d1c/tests/test_macro_loading.py#L752).

The accepted-plan path already treats some coder settings independently. `prepare_accepted_plan_successor` builds a fresh implementation prompt and resolves the coder model. `plan_followup_base_meta` drops inherited reasoning effort, but leaves queue weight. Follow-up metadata and session attachment call `inheritable_queue_weight`, which preserves positive weights while making their inherited provenance implicit. Thus a planner's explicit `0.25` becomes an implicit `0.25` on an ordinary successor. [Coder preparation](https://github.com/sase-org/sase/blob/af4254f9679bd933ae2e99fb7a21e24ca9b474f6/src/sase/axe/run_agent_exec_plan_accept.py#L552), [follow-up metadata](https://github.com/sase-org/sase/blob/af4254f9679bd933ae2e99fb7a21e24ca9b474f6/src/sase/axe/run_agent_exec_plan_accept_models.py#L120), [inheritance helper](https://github.com/sase-org/sase/blob/af4254f9679bd933ae2e99fb7a21e24ca9b474f6/src/sase/core/runner_slots/_queue_weight.py#L36).

There is a second inheritance layer in Rust. Runner admission can derive a successor's effective weight from its lineage even after the parent is no longer live. Merely deleting Python metadata fields, or setting `queue_weight=1.0` with `queue_weight_explicit=false`, does not establish an independent coder request. An explicit weight overrides released-lineage inheritance. However, requesting a different explicit weight while the lineage still owns an active claim produces `active-claim-weight-conflict`. Those rules protect capacity accounting and should remain intact. [Candidate admission](https://github.com/sase-org/sase-core/blob/fa74d83e1ad1ad111c0eca7f994536052d5eb5e1/crates/sase_core/src/runner_capacity/candidate.rs#L20), [existing admission tests](https://github.com/sase-org/sase-core/blob/fa74d83e1ad1ad111c0eca7f994536052d5eb5e1/crates/sase_core/src/runner_capacity/tests/candidate.rs#L6).

The current dependency pattern is compact enough to state directly:

| Consumer | Direct predecessors relevant here |
| --- | --- |
| `.final` | Independent researchers |
| `.image` | `.final` |
| `.audio` | `.final` |
| `.plan` | `.final` |
| `.linker` | `.final`, plus `.image` when visual work runs, plus `.audio` when audio runs |

The visual predicate is `run_visual = image or run_diagrams`; `diagrams` follows `image` when omitted. Consequently, `image=false, diagrams=true` still creates `.image`. Any revised linker rule must use `run_visual`, not merely the public `image` input. The planner remains separate from publication and must not wait for the linker. [Visual predicates and dependency declarations](https://github.com/sase-org/sase-research-artifacts/blob/b59d7bfe7d70cbf24272a0cd4c5cf2e452a11d1c/src/sase_research_artifacts/xprompts/research_swarm.md#L184).

The linker's current instructions require exactly one report record whose `wait_name` is the dispatch's `.final` and whose label is `research:<YYYYMM>/<name>/<name>__final.md`. `_report_records` obtains that entry from `wait.artifacts`. The Python runtime resolves the explicitly waited names into producer groups; the Rust query matches exact producer artifact directories. It does not traverse the producers' own dependencies. Waiting for `.image` therefore does not implicitly supply `.final`'s registered report. [Linker input contract](https://github.com/sase-org/sase-research-artifacts/blob/b59d7bfe7d70cbf24272a0cd4c5cf2e452a11d1c/src/sase_research_artifacts/xprompts/research_swarm.md#L342), [runtime wait namespace](https://github.com/sase-org/sase/blob/af4254f9679bd933ae2e99fb7a21e24ca9b474f6/src/sase/axe/run_agent_refs.py#L45), [exact-producer artifact query](https://github.com/sase-org/sase-core/blob/fa74d83e1ad1ad111c0eca7f994536052d5eb5e1/crates/sase_core/src/artifact_file/context.rs#L1).

**Small experiments that distinguish the alternatives**

I ran isolated probes with synthetic producer paths and a temporary artifact index; they did not consult real research reports or launch agents.

| Probe | Observed result |
| --- | --- |
| Seed coder metadata from a planner with explicit weight `0.25` | Seed retains `0.25`; inheritance helper returns `(0.25, false)` |
| Released parent `0.25`; coder requests implicit `1.0` | Admission uses effective weight `0.25` |
| Released parent `0.25`; coder requests explicit `1.0` | Admission uses effective weight `1.0`; acquires capacity |
| Live parent holding `0.25`; coder requests explicit `1.0` | Admission rejects with `active-claim-weight-conflict` |
| Artifact index contains only a synthetic lead report; query `.image`'s producer directory | No report returned |
| Same index; query both `.final` and `.image` producer directories | Lead report returned |

These observations support two negative findings: clearing inherited metadata is insufficient, and deleting the linker's direct wait is insufficient. They do not prove a complete proposed implementation. In particular, a real plan approval test must still verify the ordering of claim release, metadata construction, and coder admission.

**Why the planner change is worthwhile**

Assigning different capacity costs to different workloads is conventional. Airflow pools, for example, charge tasks different numbers of slots and queue work when the pool lacks capacity. That supports charging planning and implementation separately, but does not establish that SASE's correct ratio is exactly four to one. [Airflow pool slots](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html).

`0.25` is a reasonable local default because it aligns with the existing research workflow. It should be described as a capacity-accounting choice, not as a measured claim that planning uses one quarter of every resource. Research/planning still use memory, network requests, provider capacity, and sometimes substantial repository analysis. They simply tend to avoid implementation's compile/test workload. I collected no utilization data that validates the exact ratio.

With a fixed budget, reducing this planner from `1.0` to `0.25` frees `0.75` accounted capacity while it runs. That is the concrete benefit. It neither reduces model token prices nor changes queue priority. Leave priority, the swarm's `1.5x` capacity multiplier, and unrelated role defaults alone.

The clean boundary is the transition from approved planning into implementation. It is not the agent's display name, model provider, or the presence of a substring such as `research.*.plan`. A coder launched after another kind of lightweight planner has the same accounting problem.

**Recommended weight contract and implementation location**

Use this precedence for an accepted plan's coder:

1. A valid explicit weight in the coder's own final launch instructions wins.
2. Otherwise, the host supplies coder weight `1.0` as an explicit queue request, preventing lineage from restoring the planner weight.
3. Planning feedback, question continuations, and ordinary same-work continuations keep their current inheritance behavior. Once a coder runs at its selected weight, its normal continuations inherit that weight.

Here, “explicit” is the existing admission bit. A host-authored default needs that bit to cross the inheritance boundary even though the human did not type the default. Do not claim that the human chose it. If existing presentation distinguishes authorship from scheduling explicitness, retain that distinction; a new provenance taxonomy is unnecessary for this task.

This intentionally changes approved coder defaults beyond research swarms: an explicit weight authored only on the planner no longer automatically selects the coder's weight. Preserve a user override authored for the coder itself. That is a justified requirement clarification and a compatibility change to document, especially for users who intentionally assigned a large weight to an entire plan/coder session.

A small deterministic policy in `sase_core`, exposed through a binding, should select the accepted-coder weight from its own authored queue fields. Python should integrate that result at accepted successor construction, using existing directive parsing/editing rather than string substitution. The Rust backend boundary requires shared scheduling policy to live in the core; the present Python inheritance helper is not permission to add another independent Python policy. Governing decision: `decisions:rust-core-required`.

The integration point is the common accepted-plan successor preparation used both by the runner and the plan gate reconstruction. Put the chosen weight in the actual successor launch prompt or authoritative launch payload before admission. A metadata-only fix is especially weak here: the gate rebuild calls `prepare_accepted_plan_successor` and returns its prompt, while later session attachment can inherit queue metadata again. [Gate reconstruction](https://github.com/sase-org/sase/blob/af4254f9679bd933ae2e99fb7a21e24ca9b474f6/src/sase/plan_gate_turn/followup.py#L197), [session attachment inheritance](https://github.com/sase-org/sase/blob/af4254f9679bd933ae2e99fb7a21e24ca9b474f6/src/sase/axe/run_agent_directive_metadata_build.py#L370).

Use the existing queue editor to produce one valid queue directive, preserving any coder-authored capacity and priority. Do not unconditionally prepend `%q(w=1)` when the custom coder prompt already contains a weight: duplicate authored queue fields are not a precedence mechanism. Parsing and validation must happen before default injection. Preserve explicit zero where existing policy permits it; absence and zero are different states.

Keep the scheduler's active-claim conflict check. The handoff must complete through host finalization and release the prior runner capacity claim before the changed-weight coder acquires capacity. A workspace claim is a different resource and can legitimately remain attached to the session. Test the real transition rather than assuming a gate's workspace transfer proves capacity release. Governing decision: `decisions:handoffs-end-through-host-completion`.

Only after that contract is available should the plugin replace the planner's `#_plan_queue` use with `#_queue` and remove the now-unnecessary helper. Update the planner tests and plugin documentation that currently explain the exception. If a new binding is added, update SASE's core revision pin and publish dependency floors before publishing the plugin's changed default. Do not ship a plugin that silently gives its coder `0.25` on an older host.

An accepted epic follows a separate host-owned launch path rather than this ordinary tale-coder branch. Verify that phase workers retain their own existing defaults; do not claim the tale fix covers epics or alter the epic launch monitor's intentional zero-weight override. The work should not expand into changing every phase's weight.

If rollout retains the old inheritance branch for compatibility, use the project's required sunset-flag process and test both states. A permanent global `inherit_weight` configuration switch is unnecessary. There is no flag or migration to create during this research turn.

**Why I would retain the linker dependency initially**

For successful ordinary execution, `.final` finishes before `.image` can start. The linker waiting for both is already eligible with respect to those dependencies as soon as `.image` completes. Removing the `.final` edge does not allow the linker to overlap the image agent, does not avoid an LLM turn, and does not shorten that critical path. This is graph reasoning, not a benchmark claim; unusual recovery/session behavior could differ and needs tests.

The edge nevertheless has present semantic value: it declares that publication consumes the lead report and makes that report available to the linker. Retaining a data dependency that is redundant for ordering is a sensible design. A general DAG simplifier must not erase dependencies that also select inputs.

The current linker test manually injects both lead and image artifacts into runtime context. If someone deletes the wait and leaves that fixture unchanged, the test could continue passing while a real launch loses its report. A useful regression test must derive producer groups from the actual expanded wait list. [Current linker rendering test](https://github.com/sase-org/sase-research-artifacts/blob/b59d7bfe7d70cbf24272a0cd4c5cf2e452a11d1c/tests/test_macro_loading.py#L2476).

There is also a distinction between a companion that successfully reports “no diagram” and a crashed agent. The existing prompts permit publication without some media outputs, but that does not imply all scheduler failure states should satisfy a dependency. Other workflow systems make this distinction explicit: Argo separates succeeded, failed, errored, skipped, and omitted dependencies. Preserve SASE's current failure semantics rather than changing them incidentally while removing an edge. [Argo dependency results](https://argo-workflows.readthedocs.io/en/latest/enhanced-depends-logic/).

**Safe alternative if removing the edge is important**

Make report selection independent of the wait list, then change the graph. Use the already known dispatch-specific lead identity to resolve exact producer directories at linker runtime, and reuse the existing artifact-context query. Require exactly one explicit Markdown report with the expected `research:` label and `__final.md` basename. Read its registered snapshot through `sase artifact read`; retain original producer identity, label, and immutable `file:` reference. Do not relabel the lead's report as an image output.

This can be a narrow plugin/runtime integration around existing producer resolution. It need not introduce transitive artifact propagation, filesystem guessing, or a generic workflow manifest service. Perform lookup after dependencies settle, not during early swarm expansion while `.final` has not run. Resolve a lead that has become a multi-turn session using existing session membership machinery, rather than matching names by prefix.

An existing CLI can help with a strictly one-turn lead:

```sh
sase artifact list --agent <exact-producer-name> --explicit --kind markdown --limit 0 --json
```

But its agent filter is exact string equality; it is not the session-aware producer resolution used by `wait.artifacts`. Therefore this command alone is not a fully equivalent replacement for the current contract. Do not recover a zero-result query by searching all recent reports or picking the newest file. [Exact agent-name filter](https://github.com/sase-org/sase-core/blob/fa74d83e1ad1ad111c0eca7f994536052d5eb5e1/crates/sase_core/src/artifact_file.rs#L268).

Once input resolution is independent, the requested direct waits should be:

| Visual companion runs | Audio runs | Linker's direct waits |
| --- | --- | --- |
| No | No | `.final` |
| Yes | No | `.image` |
| No | Yes | `.final`, `.audio` |
| Yes | Yes | `.image`, `.audio` |

Keep the audio-only rule unchanged to respect the task's stated scope. Although audio also follows `.final`, removing that edge is another policy choice, not a necessary consequence of this change. The report source remains `.final` in all four cases. A diagrams-only run belongs in the “visual companion runs” rows.

Missing or ambiguous lead reports must prevent publication. Missing optional media must follow the existing graceful-degradation rules. An image failure must never cause the linker to silently select another dispatch's report. These conditions matter more than saving one dependency edge.

I prefer retaining the current edge because this replacement adds real maintenance work without demonstrated runtime benefit. The governing `decisions:corpus-before-mechanism` concerns memory retrieval rather than this feature directly, but its caution against speculative machinery is relevant: solve the concrete handoff, not an imagined future dependency platform.

**Acceptance evidence to require before implementation lands**

For weights, test the expanded typed planner launch, a real accepted-plan successor prompt, and admission together. Required cases are planner `0.25` to coder default `1.0`; explicit coder overrides including zero; planner feedback retaining `0.25`; coder continuation retaining its own selected weight; manual and automatic approval; and a coder blocked when available capacity is less than its new weight. Check claim release and preserve rejection of conflicting active-claim reweights. Include an epic regression proving phase-worker defaults remain independent.

For plugin rendering, preserve `runners` and `priority` inputs, the default `1.5x` multiplier, provider gating, solo-lead mode, and the independence of `plan=true` from image/audio/linker flags. Existing tests should change from expecting absent planner weight to expecting explicit `0.25`.

If the linker edge is removed, test all four rows above, `diagrams=true,image=false`, a lead promoted into a session, missing/duplicate registrations, a moved source with a valid immutable snapshot, and optional media with no generated output. Build runtime artifact context from actual dependencies; do not manually smuggle the removed predecessor back into a fixture. No predecessor chat should be required for source selection.

These are proposed acceptance tests, not tests claimed to have passed in this research turn. The executed probes establish the current behavior; a live approval-to-coder integration and load measurements remain unperformed. Run each edited repository's required checks through its documented `sase tool run` workflow during implementation. No code checks were required here because only this report was authored.

The remaining choices have recommended defaults: coder weight `1.0`; explicit coder override wins; feedback retains planner weight; all approved tale coders share the boundary rule; phase-worker defaults stay unchanged; `.final` stays in the linker's waits unless graph simplification is itself required. No new configuration surface or broad scheduler redesign is justified by the evidence collected.

**Recommended solution:** implement the accepted-plan coder weight boundary in shared host/core behavior, verify it through both approval paths, and then change the research planner to the common `0.25` queue helper. Retain the linker's direct `.final` dependency in this first implementation. If the original edge-removal requirement is retained, make exact-producer lead-report resolution an inseparable part of that change, preserve the `.audio` wait, and test real runtime inputs before removing the edge. Never ship either of the two tempting partial fixes—lowering planner weight without independent coder admission, or removing the lead wait without replacing report delivery.
