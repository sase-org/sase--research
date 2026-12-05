# Plan gates as an application of the gate algebra

Independent research by **cdx**, 2026-12-05, for a new record in the **Gates** section of `sase_blog_zettel`.

## Recommendation

Write a new application record titled **A Tale Plan Gate Has Five Answers**. Its organizing insight should be that **starting implementation and committing the plan are independent choices within the same approval branch**. The five legal selections, and the continuation each selects, make the preceding algebra concrete.

Suggested record metadata, offered as writing material rather than an instruction to create the note:

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "A Tale Plan Gate Has Five Answers"
status: seed
section: gate
claim: "A tale plan gate separates starting implementation from committing the plan. I can choose either, both, rejection, or feedback that sends a new planner back to work."
```

Here “five answers” means **five option-selection shapes**. Typed inputs can distinguish many concrete submissions within a shape. That qualification belongs in the research notes, not necessarily in the title.

If a title covering both tiers is preferred, **Plan Gates Separate Saving from Running** is a reasonable alternative, but its body must immediately identify the separable controls as the **tale** contract. Epic gates have a different approval contract. Do not title the record “Every Plan Gate Has Five Answers.”

## Fit with the existing album

The supplied [gate algebra research](gate_algebra_record/gate_algebra_record.md) recommends the vocabulary this record should reuse: a **query**, mutually exclusive **OR branches**, independently selectable **AND members**, a non-empty **selection**, ordered command **execution**, and an outcome-dependent **continuation**. Its “choose, then run” distinction is essential. I read that shared prior research through `sase artifact read`; I did not consult any other researcher's report or findings from this swarm.

A read-only `bob query` against the live album confirmed three current records:

| Record | Existing claim territory | What the new record adds |
| --- | --- | --- |
| `a_gate_is_an_or_of_ands` — A Gate Is an OR of ANDs | The abstract selection and execution rule | A real instance where independent AND members are useful |
| `a_gate_never_blocks_an_agent` — A Gate Never Blocks an Agent | The host owns the human wait | Only a cross-link; avoid repeating the lifecycle argument |
| `plan_mode_is_a_gate` — Plan Mode is a Gate | Plan mode is an instance of a durable, command-backed primitive | Exactly which answers a plan gate accepts and what follows each |

The album uses `section: gate`, although the displayed section is “Gates.” The prior research reports section grouping followed by title sorting; I did not independently re-audit the album sorting implementation. Under that reported ordering, “A Tale…” follows the two “A Gate…” records and precedes “Plan Mode…”. Do not assume “new record” means last in the displayed walk.

The useful distinction from the existing plan-mode record is **instance mechanics**, rather than another definition of plan mode. The concrete save/run split carries the new claim.

## The tale query, translated into the previous vocabulary

The current implementation declares:

```text
(approve AND commit) OR reject OR feedback
```

The primary branch is `[approve, commit]`. Both members start checked, and its submit control is labeled **Tale**. The UI labels expose what the identifiers mean:

- `approve`: **Launch coder agent**.
- `commit`: **Commit plan file to the plans sidecar**.
- `reject`: **Reject**.
- `feedback`: **Send Feedback**.

These are authored option IDs; “Tale” is a group label, not a fifth option. The implementation has four options, three OR branches, and five valid option selections. [S1][S2]

For branches `B₁={approve,commit}`, `B₂={reject}`, and `B₃={feedback}`, the previous algebra gives:

```text
Answers = (P(B₁) − {∅}) ∪ (P(B₂) − {∅}) ∪ (P(B₃) − {∅})
        = {{approve}, {commit}, {approve,commit}, {reject}, {feedback}}
Count   = (2² − 1) + (2¹ − 1) + (2¹ − 1) = 5
```

This is a counting model for selections, not a Boolean evaluation of command success. Commands later execute in query order. The selector rejects empty choices, unknown or duplicate IDs, and combinations crossing branches. For example, `{approve,reject}` and `{approve,feedback}` are invalid. A submitted `[commit,approve]` is normalized to `[approve,commit]`. [S3]

### The five answers and their consequences

The table describes successful execution of the standard tale gate:

| Selected IDs | Commit approved plan into the SDD plans store? | Normal continuation | Useful reading |
| --- | --- | --- | --- |
| `approve` | No | Coder | Implement this without committing an SDD plan |
| `commit` | Yes | None | Preserve the approved plan for later work |
| `approve, commit` | Yes | Coder | Preserve the plan and implement it; the default selection |
| `reject` | No | None | End this proposal without implementation |
| `feedback` | No | New planner | Revise using the required feedback, then propose again |

The protocol derives `run_coder` from membership of `approve`, and `commit_plan` from membership of `commit`. The route table then maps `approve` and `approve+commit` to the coder, `feedback` to a replanner, and `commit` and `reject` to no successor. [S4][S5]

“Commit” here refers to the **plan document**. It does not mean implementing the plan, committing the future code changes, merging a PR, or deploying anything. Conversely, omitting `commit` does not make the gate or its reviewed proposal ephemeral: it omits the SDD plan archive/commit operation, while the gate and durable proposal still exist. The approve-only execution test explicitly verifies that the SDD archive is not called. [S2][S6]

The save-only answer is the strongest example of the algebra's practical value: approving a useful design need not start an implementation agent. Run-only demonstrates the opposite direction. Both make sense because AND means “these choices can be combined,” not “all must be selected.”

## What the query does not explain by itself

### Option commands and the coder are different execution stages

It would be misleading to expand the query as “start the coder, then save the plan.” The option named `approve` invokes an adapter command that validates and returns structured protocol data. The coder is a subsequent agent launched by the continuation mechanism. When `commit` is selected, the host prepares the required plan archive before publishing the terminal response that enables continuation. [S5][S6][S7]

A more accurate teaching sequence for the default tale answer is:

```text
choose {approve, commit}
→ record decision acceptance
→ execute selected adapter commands in query order
→ finish required plan archiving and terminal response
→ continue to the coder
```

This explains why the generic ordered-execution algebra and the user-facing “save and run” promise agree. It also avoids implying that a coder can race ahead of a failed plan archive.

Acceptance is still not completion. `decision_receipt.json` records the accepted decision earlier than `response.json` records terminal execution. A selected command or archive can fail. The archive-failure test preserves the acceptance receipt while withholding the terminal response and recording the error. Do not promise an atomic transaction, rollback, or exactly-once side effects. [S6][S8]

### Editing, replanning, and implementation instructions are different

| Reviewer intent | Mechanism | Does it answer the gate? |
| --- | --- | --- |
| Make a direct correction to the reviewed plan | Repeatable `edit_plan` action | No; review remains pending |
| Ask an agent to revise the plan | `feedback` option with required text | Yes; a new planner follows |
| Supply extra instructions for implementation | `coder_prompt` input on approval | Part of the approval submission; does not select the feedback branch |

Both tiers declare the edit action. It targets the durable origin plan and accepts edits only when plan validation succeeds. Decision definitions in `decisions:` are frozen for a pending gate; editing prose does not authorize changing those definitions. [S1][S2][S9]

An important correction to generic-gate intuition: current plan options set generic feedback to **required only for `feedback` and disabled for the other options**. Do not present plan approval as “Approve plus an optional generic feedback note.” Extra coder instructions have their own input field. Some older/local response APIs translate rejection with feedback into the `feedback` selection; teach the explicit gate IDs to avoid that ambiguity. [S2][S10]

### Typed Plan Decisions are inputs, not extra OR branches

Plans may carry typed decisions such as a toggle or choice. Their resolved values accompany approval; feedback can carry provisional values to the replanner. Those fields parameterize an answer rather than create new gate options. This is why the five-answer count is about selection shapes. A plan with a toggle still has the same three OR branches, while its response payload can vary. [S2][S9]

For the record, one sentence about inputs is enough. The full decision-freezing and authorization rules deserve their own material rather than expanding this note into a reference manual.

## Epic comparison: the same grammar, a different option contract

The epic query is:

```text
approve OR reject OR feedback
```

It has three singleton branches and therefore three structural selections. There is **no independent `commit` option**. The normal `approve` path represents the epic archive-and-launch workflow, with the host arranging bead-based execution. The plan-gate turn's `approve` route itself has no ordinary coder follow-up prompt: epic launch happens through the host's plan adapter. Thus “every approval launches one coder” is false. Feedback still routes to a planner. [S1][S4][S5][S11]

The bundled meaning of epic approval does not contradict the algebra. A query governs which **options** can be selected together; it does not require each option's implementation to have only one effect.

Keep the comparison to a short paragraph in the record. A research-level qualification: epic approval accepts an `epic_launch_mode` input with `launch`, `detached`, and `skip`; the adapter suppresses the launch for `skip`. Therefore the absence of a separate commit checkbox must not become a claim that the API can never approve an epic without launching it. “The normal epic approval path bundles archiving and launch” is precise. [S2][S11]

## Continuation and lifecycle boundaries

The tale turn explicitly declares eight route keys: its five answered selections plus `timeout`, `stopped`, and `failed`. The latter three have no successor prompt. Lost turns use the failed route. These are lifecycle outcomes, not three additional selectable answers. [S5][S12]

The creating planner stages the plan handoff, completes its turn through host finalization, and the host then adopts the gate. The old claim that gate creation immediately kills the agent was superseded. The gate contains no waiting model. Cite the existing never-blocks record here instead of retelling its argument. Governing audited decisions:

- `decisions:handoffs-end-through-host-completion` — current stage, finalize, adopt sequence.
- `decisions:gates-never-block` — no live agent waits; its immediate-kill clause is superseded.
- `decisions:single-turn-agents` — continuation is mechanical.

The current public documentation also confirms both tier queries and the primary tale group's default selection, consistent with the pinned local implementation. [Command-backed interaction gates](https://sase.sh/reference/automation/notification-gates/)

## Suggested record draft

The following is original draft material, intentionally much shorter than the evidence above.

### A Tale Plan Gate Has Five Answers

My tale plan gate is a concrete instance of [[a_gate_is_an_or_of_ands|the gate algebra]]:

```text
(approve AND commit) OR reject OR feedback
```

The approval branch contains two checkboxes. `approve` means “launch a coder”; `commit` means “commit this plan to the plans store.” Both start checked, but I can select either one on its own.

That gives me five answers:

| I select | What happens next |
| --- | --- |
| Approve | A coder implements the plan without an SDD plan commit |
| Commit | The approved plan is saved; no coder starts |
| Both | The plan is saved, then a coder implements it |
| Reject | This proposal ends |
| Feedback | A new planner revises the proposal using my feedback |

This is what AND buys me: saving the design and starting implementation are independent choices. I can preserve a plan I want to use later, or start work without adding an SDD plan. OR keeps those choices separate from rejection and revision. I cannot approve and reject the same gate.

I can also edit the plan directly while reviewing it. Edit is an action, so it leaves the decision open. Send Feedback answers this gate and hands the next turn to a planner. Those are two different ways to improve a proposal.

An epic uses the same algebra with a smaller menu: `approve OR reject OR feedback`. Its normal approval bundles the epic archive-and-launch workflow into one option; it does not expose the tale's separate commit checkbox.

The selected answer determines both the approved work and the continuation. Acceptance records my decision; execution can still fail before that continuation starts. The host owns the wait, as in [[a_gate_never_blocks_an_agent|A Gate Never Blocks an Agent]].

## Writing cautions and scope

- Use **tale** wherever the five-answer count or independent commit control matters.
- Count **five selections**, not five buttons, five options, five branches, or five arbitrary input payloads.
- Explain the default as “both checked,” not “AND requires both.”
- Describe `commit` as committing the plan; avoid letting readers infer code commits or publication.
- Keep query order distinct from downstream agent launch. Avoid illustrative shell code that runs a real coder before committing the plan.
- Keep feedback and direct editing distinct; only the former resolves the gate and requests a replanner.
- Avoid reviving the earlier inverted expression `(approve OR reject OR feedback) AND commit`; it is outside today's flat grammar.
- Do not claim that failures select another OR branch, that every outcome starts an agent, or that approval proves execution completed.
- Treat `approve` as an option ID in the main explanation. Product-facing aliases and CLI defaults may expand it into a combined selection; those compatibility details distract from the algebra. [S4][S10]

## Verification and source ledger

**Implementation snapshot:** local SASE checkout `05cb9970cff43782b557c3c6381e401bf8ab212a`. Links below pin that commit. These repository files were read locally; no external repository file fetch was used.

**Independent check performed:** a read-only Python probe imported the local parser, selector, plan protocol mapper, and turn-block builder. It enumerated all non-empty subsets for both tiers and confirmed exactly five legal tale selections and three epic selections. It also verified empty/cross-branch refusals, query-order normalization, the three tale approval bit pairs, and successor/no-successor route declarations. It did not create a gate or run option commands. Existing execution tests were inspected as supporting evidence, not claimed as newly executed end-to-end tests.

**Live album check:** `bob query` with `section = "gate"` and parent containing `sase_blog_zettel`, returning the three records listed above. The query emitted unrelated ambiguous-link warnings but returned the requested rows. No vault content was changed.

**Shared input:** audited `research:202612/gate_algebra_record/gate_algebra_record.md`. Its previous-swarm synthesis is supplied context, not evidence from any peer in this swarm. Its historical/live-count claims were not carried into the new draft.

**Audited memory:** `sase_artifacts.md`, `roster:decisions`, the three decision strands listed above, `glossary:gate`, `glossary:gate-turn`, `glossary:agent-turn`, `glossary:agent-session`, and `obsidian.md`.

| ID | Pinned source | What it establishes |
| --- | --- | --- |
| S1 | [`_plan_gate_metadata.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/_plan_gate_metadata.py) | Tier queries, option IDs/labels, edit action |
| S2 | [`plan_gate.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/plan_gate.py) and [`_plan_gate_shared.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/_plan_gate_shared.py) | Request shape, defaults, Tale group, feedback modes, inputs and results |
| S3 | [`query.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/notification_gates/query.py) and [`selection.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/notification_gates/selection.py) | Flat grammar, exactly one branch, non-empty subset, query order |
| S4 | [`plan_approval_choices.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/plan_approval_choices.py) | Selected-set protocol mapping and product-facing aliases |
| S5 | [`plan_gate_turn/create.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/plan_gate_turn/create.py) | Five tale answer routes, epic routing, feedback prompts, terminal routes |
| S6 | [`plan_approval_actions.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/plan_approval_actions.py) and [`test_plan_gates_execution.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/tests/test_plan_gates_execution.py) | Required archive before terminal response; approve-only/no archive; archive failure evidence |
| S7 | [`_plan_gate_command.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/_plan_gate_command.py) | Adapter commands validate and emit structured results; they are not coder processes |
| S8 | [`decision.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/notification_gates/decision.py) and [`executor.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/notification_gates/executor.py) | Durable acceptance and later terminal execution |
| S9 | [`notification-gates.md`, Plan Decisions](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/docs/reference/automation/notification-gates.md#plan-decisions) | Frozen definitions, approval values, provisional feedback choices |
| S10 | [`_plan_approval_response.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/_plan_approval_response.py) | Explicit selected-set translation and reject-with-feedback compatibility |
| S11 | [`adapter_plan.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/notification_gates/adapter_plan.py) | Host-owned epic launch after terminal persistence; skip-mode check |
| S12 | [`gate_turn/followup_policy.py`](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/gate_turn/followup_policy.py) | Selected-ID route keys, reserved outcomes, lost-to-failed routing |

**Deliverable scope:** research and suggested record wording only. The album and existing records were not modified. No peer report from the current swarm was read, and no peer was contacted.
