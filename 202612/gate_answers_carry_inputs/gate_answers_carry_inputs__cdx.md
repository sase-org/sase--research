# Gate answers carry inputs: custom options after gate algebra

Independent research by **cdx**, 2026-12-05, for a new `sase_blog_zettel` record in the Gates section.

## Recommendation

The new record should teach one idea:

> **A gate answer selects work and supplies the values that work needs.**

The previous two records explain the menu: its OR/AND structure, then the five selections a tale plan gate permits. This record should explain what travels with a selection. Coder settings and Plan Decisions are two examples of **inputs attached to an answer**. They customize the work without enlarging the branch query.

Recommended title: **Gate Answers Carry Inputs**.

Suggested seed metadata, offered as draft material only:

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "Gate Answers Carry Inputs"
status: seed
section: gate
claim: "A gate answer selects work and supplies the values that work needs. Coder settings and Plan Decisions customize the answer without adding branches."
```

If the alphabetic walk should put this after *Plan Gates Have Five Outcomes*, **The Answer Carries the Details** is a readable alternate title. The conceptual progression matters more than the wording: **which selections are legal → what a selection does → what information accompanies it**.

## The album context, checked live

An audited read of the requested preceding report supplied the earlier research context. A separate read-only `bob query` against `[[sase_blog_zettel]]` found four Gates records:

| Record | Territory it already covers |
| --- | --- |
| `a_gate_is_an_or_of_ands` — *A Gate Is an OR of ANDs* | OR chooses a branch; AND permits independently selectable commands within it. |
| `a_gate_never_blocks_an_agent` — *A Gate Never Blocks an Agent* | The host owns the wait. |
| `plan_gates_have_five_outcomes` — *Plan Gates Have Five Outcomes* | The five selections of the tale plan gate. |
| `plan_mode_is_a_gate` — *Plan Mode is a Gate* | Planning uses the shared gate primitive. |

The live five-outcomes claim spells the query `(accept AND commit) OR reject OR feedback`. Current code spells it `(approve AND commit) OR reject OR feedback`. Use the album's **accept** in explanatory prose if desired, but label the translation once: **the code calls accept `approve`**. Never put `accept` in an executable example for the current built-in gate.

The preceding report's broad phrase “Decisions ride whichever branch you pick” needs a small qualification here: in a tale gate, Plan Decisions accompany **approve, commit, and feedback**. Reject has no decision inputs. This is exactly the kind of detail the new record can clarify without repeating the earlier algebra. [S1, S2]

## The smallest adequate model

Think of an option as **an operation with named blanks to fill in**. A submitted answer says both “do this” and “use these values.”

```text
answer = selected options + their input values
```

This is conceptual notation, not gate-query syntax. The OR/AND query still contains option names only.

| Part | Question it answers | Example |
| --- | --- | --- |
| Branch and selected options | Which work is selected? | Launch the coder and commit the plan. |
| Option inputs | What values should that work use? | Use the chosen model; add these instructions. |
| Plan Decisions | Which authored alternatives does this plan use? | Group the help overlay by keyboard mode. |
| Repeatable gate action | What can I do while reviewing? | Edit the plan, then keep reviewing. |

The last row is a separate concept: an action need not answer the gate. The other three describe the answer and its contents. [S1–S4]

“Which operation?” versus “With what values?” is more precise than “what versus how.” A Plan Decision can change the scope of what gets built. An epic launch-mode input can suppress a launch. Inputs have real consequences; their distinguishing property is that they are values consumed by an operation rather than additional option IDs in the query.

There is also a naming collision to defuse. “Custom options” in a user-facing conversation can mean configurable fields on an existing plan gate. The implementation's `kind: custom` is a particular gate kind. Coder settings and Plan Decisions belong to built-in plan gates and do not require a new custom gate.

### Why five selections remain five

Suppose I select **accept + commit**, then choose the coder's model and set `grouping = mode`. Those values refine that selection. They do not create a fourth OR branch or a third AND member.

This avoids a menu containing “approve with model A and pane grouping,” “approve with model A and mode grouping,” “approve with model B and pane grouping,” and every further combination. It also accommodates free text, which cannot sensibly be enumerated as buttons.

The precise qualification is **five selection shapes**, not five possible complete submissions. Two submissions can choose identical option IDs but supply different values. SASE's acceptance receipt includes an identity for the inputs as well as the selected options; changing the values can therefore change the decision being accepted. [S2, S5]

For a more formal reader, let `S` be a legal nonempty selection from one branch. A complete answer pairs `S` with a valid input assignment for its selected options. Do not describe this as an unrestricted Cartesian product: Plan Decision values shared across selected options must agree, and only options declaring a field can receive it. The simple equation above is sufficient for the record.

## Two examples, with different jobs

### Coder settings configure the next agent

The tale plan gate accepts `coder_model`, `coder_prompt`, and `wait` fields. The first two are enough for the record:

- **Model:** which model should implement the approved plan?
- **Additional instructions:** what else should that coder be told?

The prompt is appended as additional instructions; it does not replace the plan. Model selection has its own resolution rules, so the record need not promise a detailed precedence order. The coder still starts from the plan handoff. [S6]

These settings matter when the selection launches a coder. Selecting **commit alone** saves the plan and launches nobody. Supplying a coder setting cannot turn that selection into approval. Both tale AND members currently admit coder fields for compatibility with the shared-input path, but the response translation reads the coder values from `approve`. “Fields configure selected work” is the accurate abstraction; “typing a model selects a coder” is not. [S2, S6]

### Plan Decisions configure the plan's implementation

A plan author can expose a small set of explicit alternatives in `decisions:`. For example, this frontmatter fragment describes one choice:

```yaml
decisions:
  grouping:
    ask: How should the overlay group bindings?
    choices:
      pane: By pane
      mode: By keyboard mode
    default: pane
```

The reviewer can keep `pane` or choose `mode`. The gate compiles this into a typed `decision_grouping` input. A decision without `choices` is a boolean toggle; a decision with `choices` selects one named alternative. Current authoring allows up to five decisions, with two to five alternatives for each choice. Those limits belong in research notes, not the seed claim. [S3, S7]

A single normalized answer might contain:

```json
{
  "selected_option_ids": ["approve", "commit"],
  "option_inputs": {
    "approve": {
      "coder_prompt": "Keep the current keyboard bindings.",
      "decision_grouping": "mode"
    },
    "commit": {
      "decision_grouping": "mode"
    }
  }
}
```

This illustrates the answer data, not a complete create-gate specification. The query is unchanged. The coder instruction belongs to the launch; the same plan choice accompanies both approval options.

The durable payoff is stronger than “a form remembers my setting.” On approval, SASE stamps each accepted `answer` and reviewer provenance into the durable plan. The host supplies the implementer with a **Reviewer decisions** block naming the selected alternatives. That is how a choice survives the transition to a fresh coder. It is a recorded instruction to implement the chosen branches, not a guarantee that an LLM will execute them correctly. [S8]

The same value has a different status on **feedback**: changed decisions are passed to the replanner as **provisional choices**. Feedback requests revision; it does not approve implementation. This contrast earns one sentence in the record. [S7]

## How custom fields work underneath

The generic mechanism has four steps:

1. **Declare.** An option declares named inputs, labels, types, and any defaults or required fields. Generic gates can use `inputs:`; specialized producers such as plan gates may construct `input_schema` directly.
2. **Collect.** A client renders the fields and submits values for the selected options. Plans have specialized coder controls and a Decisions panel; a generic gate can use the general input panel. Presentation differs while the underlying validation contract is shared.
3. **Check and accept.** The host resolves plan defaults, rejects conflicting decisions, validates values against the selected options' schemas, and records the accepted selection and input identities.
4. **Execute and carry forward.** Selected commands receive their own JSON input on standard input. Plan-specific handling records accepted choices and supplies the continuation with the relevant values. [S1, S4, S5, S7, S8]

A useful generic example is a `build` option taking `target`, paired with a `notify` option taking `channel`. Selecting both does not force either command to accept the other's fields:

```json
{
  "build": {"target": "docs"},
  "notify": {"channel": "review"}
}
```

That is the per-option `option_inputs` map. A legacy shared-value submission remains supported, but it is not the best general explanation. When selected options declare the same generic field compatibly, collection can show it once and distribute its value to each declaring option. Plan Decisions additionally normalize one common decision vector and refuse disagreement. [S4, S7]

The values are **data supplied to a fixed command**. SASE does not interpolate reviewer values into the command's argv. The request and command resources are hashed, while input values are separately validated. This is the technical reason the function-parameter analogy fits, although literal CLI “extra arguments” would be the wrong implementation description. [S1, S4]

## Boundaries that keep the explanation honest

| Tempting simplification | More accurate statement |
| --- | --- |
| “A Plan Decision adds an AND checkbox.” | It adds a typed value on eligible options. The query and its five selection shapes remain unchanged. |
| “Every option is optional.” | Option selection and field requiredness are different. A selected command can require input. |
| “Every branch receives the plan choices.” | Tale approve, commit, and feedback do; reject does not. |
| “All selected commands get the same data.” | Per-option inputs may differ. Shared Plan Decisions must resolve consistently. |
| “Changing a field answers the gate.” | Submission accepts a selection with values. An unsent draft is not an answer. A panel's submit control can perform that submission. |
| “The default fills itself in because it is JSON Schema.” | SASE explicitly resolves Plan Decision defaults. JSON Schema validation alone does not populate missing values. |
| “Approval proves execution finished.” | Decision acceptance precedes command execution and final publication; execution may fail. |
| “Auto-approval means a human chose every default.” | Automatic choices retain their own provenance; the implementer block can explicitly say that no human reviewed them. |

The JSON Schema distinction is supported by its [annotations documentation](https://json-schema.org/understanding-json-schema/reference/annotations): `default` describes a value but does not insert it during validation. Schema properties are also optional unless required, and `additionalProperties: false` excludes undeclared fields; see the [object reference](https://json-schema.org/understanding-json-schema/reference/object). SASE supplies the additional policy and normalization behavior described here. [S4, S5, S7]

Three plan-specific integrity details are useful background, but would overload the main record:

- **Defaults are resolved before acceptance.** Omitting a Plan Decision and explicitly supplying its effective default produce the same normalized input identity. Conflicting values on approve and commit fail before any option command runs.
- **The questions are frozen for a pending gate.** Reviewers change answers. Changing `decisions:` definitions requires a new proposal. Review revisions, when supplied by a client, detect a stale view; clients omitting a revision are not universally protected by that check.
- **Memory decisions have an additional authorization boundary.** An agent cannot switch on a memory decision whose effective default is off. Verified prior requests, corrections, and inherited authorization affect the effective default. This is not an example to lead with: an ordinary layout choice explains the shared mechanism without pulling memory policy into the record. [S3, S7, S9]

## A compact draft record

> The five answers in [[plan_gates_have_five_outcomes|Plan Gates Have Five Outcomes]] describe which work I select. An answer also carries the values that work should use.
>
> If I accept and commit a plan, I can choose the coder's model and add an instruction such as “keep the current keyboard bindings.” I still selected accept and commit. The extra fields tell that work what values to use.
>
> Plan Decisions use the same idea for choices inside the plan. A planner might ask whether a help overlay should group shortcuts by pane or by keyboard mode. I choose mode, then approve. SASE records that answer in the plan and gives it to the coder, so the choice survives the handoff.
>
> This keeps the gate small. I don't need a separate approval button for every model, instruction, and design choice. The OR/AND query describes the legal selections; the inputs describe a particular use of one selection.
>
> The option and its inputs have different jobs. Commit alone still launches nobody, even if I entered coder settings. Feedback can carry changed Plan Decisions back to the planner, but those choices remain provisional until approval.
>
> **A gate answer is a selection with data attached.** The gate checks both before accepting it.

This draft deliberately leaves the full lifecycle to *A Gate Never Blocks an Agent*, the five-way enumeration to the plan-gate record, and the authoring schema to plan-format documentation. Optional dated Notes can preserve the wire names `approve`, `coder_prompt`, `coder_model`, `decision_<id>`, and `option_inputs`.

## Evidence and reproducibility

**Independence.** I used the user-designated preceding consolidated report as shared input, source code, current documentation, the live album query, and official JSON Schema documentation. I did not consult any report, transcript, summary, or findings from the other researchers in this swarm.

**Version scope.** SASE checkout: `05cb9970cff43782b557c3c6381e401bf8ab212a`. Opened sase-core checkout: `9311bc4b1bff8dad8cc013484d2d988ae19ea163`. SASE's core CI pin: `616c5d5644fcc7bfd0c3070f2f15866bb0a8dc9a`. The inspected `crates/sase_core/src/plan/decisions` subtree has no diff between that pin and the opened core HEAD. Python probes used this SASE checkout through `PYTHONPATH=src` and the installed SASE interpreter/binding; I did not independently establish the installed wheel's build SHA.

**Executed read-only probes.** I validated a synthetic tale containing the two-choice `grouping` decision, constructed its in-memory gate specification, parsed the query, and called the real normalization functions. No gate was published or answered and no option command ran. Results:

```text
query: (approve AND commit) OR reject OR feedback
selection shapes: 5
approve fields: coder_prompt, coder_model, wait, decision_grouping
commit fields: coder_prompt, coder_model, wait, decision_grouping
reject fields: none
feedback fields: feedback, decision_grouping
omitted versus explicit default: identical input digest
one grouping override: propagated to approve and commit
disagreeing grouping values: decision_conflict
build/notify inputs: each retained its own distinct value
```

I also inspected existing tests covering schema compilation, distinct per-option submissions, decision defaults/conflicts, frozen definitions, provisional feedback, and the coder decision block. I did not run the test suite; this task changed only this research report.

**Source ledger.** Paths below are repository-relative and links pin the inspected code. These are sufficient to recheck the claims without relying on another researcher's conclusions.

- **S1 — Shared context and current gate contract.** Audited input: `research:202612/plan_gates_in_gate_algebra/plan_gates_in_gate_algebra.md`. [Gate documentation](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/docs/reference/automation/notification-gates.md), especially “Plan Decisions,” “Fast decision acceptance,” and “Gate inputs.”
- **S2 — Exact menu and option schemas.** [plan_gate.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/plan_gate.py#L341), `_plan_gate_option`, `_plan_input_schema`, `_decision_options_for_input`; [plan_approval_choices.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/plan_approval_choices.py), `plan_approval_protocol_for_selection`.
- **S3 — Authoring and review contract.** [Plan format, Plan Decisions](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/docs/reference/work-units/plan-format.md#plan-decisions).
- **S4 — Generic input mechanism.** [model_inputs.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/notification_gates/model_inputs.py), `compile_gate_input_schema`; [input_collection.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/notification_gates/input_collection.py); [executor_inputs.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/notification_gates/executor_inputs.py), `resolve_option_inputs`.
- **S5 — Acceptance includes values.** [decision.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/notification_gates/decision.py#L135), `accept_gate_decision`; [executor.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/notification_gates/executor.py), normalization before acceptance and execution.
- **S6 — Coder controls and consumption.** [plan_approval_footer.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/ace/tui/modals/plan_approval_footer.py), Coder options control; [_plan_gate_envelope.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/_plan_gate_envelope.py), `translate_plan_gate_response`; [run_agent_exec_plan_accept.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/axe/run_agent_exec_plan_accept.py#L552), model selection and additional instructions.
- **S7 — Decision normalization and feedback.** [plan_gate_decisions.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/plan_gate_decisions.py), `normalize_plan_option_inputs` and `_feedback_decision_rows`; [test_plan_decisions_gate.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/tests/test_plan_decisions_gate.py), default identity, conflicts, freeze, provisional feedback.
- **S8 — Durable handoff.** [plan_gate_stamp.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/plan_gate_stamp.py#L117), `stamp_durable_plan`; [plan_decision_handoff.py](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/src/sase/sdd/plan_decision_handoff.py#L216), `coder_decisions_block`; [coder handoff tests](https://github.com/sase-org/sase/blob/05cb9970cff43782b557c3c6381e401bf8ab212a/tests/test_plan_decisions_handoff_coder.py#L109).
- **S9 — Core resolver.** [resolver.rs](https://github.com/sase-org/sase-core/blob/9311bc4b1bff8dad8cc013484d2d988ae19ea163/crates/sase_core/src/plan/decisions/resolver.rs), `plan_decisions_payload`, `plan_decisions_resolve`, and their unit tests. Covers effective defaults, invalid input, automatic choices, and the memory authorization boundary.

Audited governing memory: `roster:decisions`, `decisions:gates-never-block`, `decisions:single-turn-agents`, `decisions:handoffs-end-through-host-completion`, `glossary:Sase Gate`, and `glossary:Gate Turn`. The current staged-handoff decision supersedes older wording about immediately killing the creator; this report does not propose a lifecycle change.
