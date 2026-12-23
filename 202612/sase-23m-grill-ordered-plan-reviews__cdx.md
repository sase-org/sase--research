# Ordered plan reviews and change notes for `#grill`

Independent design review for sase-23m · cdx · 2026-12-23

**Build this as a change to one personal macro.** Keep a single Astra review by default.
For an explicit list, run one review turn per entry in the order written.
Each reviewer edits the same draft, records its own short `grill_changes` note, and
either passes the draft on or proposes it. Only the final reviewer proposes. The
planning agent still owns drafting and initial validation.

The biggest payoff is being able to tell **what changed, why, and who changed it**
without opening every transcript. Extra reviews have a cost. A second model can spot
a missed dependency, but it can also undo a sound decision or add scope. Make the
second pass opt-in. A useful review should point to a requirement, source fact or
validation result that justifies each material edit. A clean review is a success.

## Where this belongs

I matched the active `sase macro show grill` definition and the loaded config entry to
[chezmoi’s source at b8e27faf](https://github.com/bbugyi200/dotfiles/blob/b8e27faf411ac709acaf0f79dc8cc8ed519f61fd/home/dot_config/sase/sase.yml#L116-L128).
The editable entry is `macros.grill` in `home/dot_config/sase/sase.yml`, lines
118–126, within a sorted block. It takes one optional `line` named `model_name`,
defaults to `codex/gpt-6.3-astra`, and delegates high-confidence edits and proposal
to the reviewer. Its introduction in `5281141a` already had that shape. The adjacent
`#codex` resolves to the same full ID. The nearby `m_*` macros select launch models
or create branches, which would change who drafts the plan.

The SASE checkout at `448bf2ebc848` provides the mechanisms. Its
[`#plan` definition](https://github.com/sase-org/sase/blob/448bf2ebc84819c1d3f0bf4478dd8218e55389b5/src/sase/default_config.yml#L2663-L2666)
directs the planner to validate and submit. Composing the two expansions leaves
both sets of instructions visible. Specifically defer that submission step while
keeping drafting, validation and the approval boundary intact. No bundled default,
generated skill, editor, Rust binding, CLI option or scheduler change is needed.

## Requirements I would clarify or change

| Decision | Rationale and consequence |
| --- | --- |
| Treat the inputs as an ordered sequence of review passes. | Explicit entries replace the default. Keep duplicates, so `(opus, opus)` requests two passes. A model pool or fallback would choose one candidate. Parallel editors would need reconciliation and a separate proposal owner. |
| Keep `model_name` and narrow `line` to the built-in `model` type. | **Compatibility change.** Existing valid positional, colon and named calls continue to work. Free text and unknown bare names that previously reached prose can now fail early. This buys model-aware input hints and checks every explicit entry. If free-form reviewer instructions are a real dependency, retain `line` and accept weaker validation. |
| Require one note even on a clean review. | Use the exact string `No changes`. Missing output now means the review lacks a recorded result. Never require a cosmetic edit. Only reviewers write these notes, including the proposer. |
| Bound execution by the existing session limit. | Accept any number of syntactically valid entries. Respect remaining pipe capacity. If a requested reviewer cannot be reached, report the pending list and preserve the draft. Silently skipping ahead would misrepresent who reviewed it. |
| Make this an instruction-level contract. | A macro can ask for one note and one proposal. It cannot guarantee model compliance, availability or exactly-once processing. A mandatory audit trail would be a separate host feature. |

Iteration has mixed evidence. [Madaan et al.](https://arxiv.org/abs/2303.17651) report
benefits from feedback and revision across seven tasks.
[Kamoi et al.](https://arxiv.org/abs/2406.01297) find reliable external feedback
especially important and call out evaluation weaknesses. Neither evaluates SASE
plans. The practical test here is whether later reviewers catch consequential
mistakes that survive into the accepted plan, weighed against elapsed time, cost
and reversals of earlier edits.

## Candidate configuration

Replace just the following entry under `macros:` in the chezmoi source. The one-model
branch keeps queue instructions out of the common case. The shared sentence gives
both branches the same review and note policy.

```yaml
grill:
  input:
    model_name:
      type: model
      default: codex/gpt-6.3-astra
      repeatable: true
      description: Reviewers in order, one pass per entry. Only the last proposes.
  content: >-
    {% set reviewers = [model_name] if model_name is string else model_name -%}
    {% if reviewers | length == 1 -%}
    Defer proposal. Send the draft path to `{{ reviewers[0] }}` via `/sase_handoff`.
    Ask the reviewer to
    {% else -%}
    Defer proposal. Use `/sase_handoff` for one review per entry, in order (`{{ reviewers | join('` → `') }}`).
    Each sender passes the draft path, these rules and only the models after the recipient.
    Each reviewer must
    {% endif -%}
    review the plan, make only high-confidence improvements, validate,
    and summarize edits and reasons (or "No changes") with `sase var set grill_changes --value '…'`
    {% if reviewers | length == 1 -%}
    before proposing via `/sase_plan`.
    {%- else -%}
    before handing off or proposing. Only the last reviewer proposes via `/sase_plan`.
    {%- endif %}
```

**Default expansion** — 41 whitespace-delimited words, equal to the current 41.
The rendered text grows from 244 to 299 characters. It now names the draft path,
handoff skill, validation, variable, no-edit result and submission skill.

> Defer proposal. Send the draft path to `codex/gpt-6.3-astra` via `/sase_handoff`.
> Ask the reviewer to review the plan, make only high-confidence improvements, validate,
> and summarize edits and reasons (or "No changes") with `sase var set grill_changes --value '…'`
> before proposing via `/sase_plan`.

**Two reviewers** — `#grill(opus, codex/gpt-6.3-astra)` renders 67 words.
Each additional single-token model adds its name and one arrow. The instruction
paragraph appears once.

> Defer proposal. Use `/sase_handoff` for one review per entry, in order
> (`opus` → `codex/gpt-6.3-astra`). Each sender passes the draft path, these rules and
> only the models after the recipient. Each reviewer must review the plan, make only
> high-confidence improvements, validate, and summarize edits and reasons (or "No changes")
> with `sase var set grill_changes --value '…'` before handing off or proposing.
> Only the last reviewer proposes via `/sase_plan`.

## What the input tests found

The decisive detail is in
[`bind_input_args`](https://github.com/sase-org/sase/blob/448bf2ebc84819c1d3f0bf4478dd8218e55389b5/src/sase/macro/input_binding.py#L69-L155).
A repeatable final positional receives a **list for explicit values** and the
**unchanged default for omission**. The same facility is used by
`src/sase/macros/fork.yml`. The three plausible defaults behave differently.

| Approach | Observed result |
| --- | --- |
| Scalar default followed by unconditional `join` | Bare use renders `c → o → d → e → x → / → …`. Indexing the same value gives just `c`. |
| YAML list default `[codex/gpt-6.3-astra]` | Python rendering and the config JSON schema accept it. The separate Rust-backed frontmatter validator reports `invalid_macro_frontmatter_input_default` and the structured catalog omits its default display. |
| Scalar default plus the inline `is string` normalization above | Both validation paths pass. The catalog reports `(model_name…?: model)` with the readable Astra default when string defaults are enabled. |

A null default plus a literal fallback list in the body also works in principle, but
hides the default from discovery. Avoid `_args`, ad hoc CSV splitting and numbered
inputs. They complicate named calls, quoting or arbitrary-length lists.

| Call to document or check | Observed behavior using a renamed test macro |
| --- | --- |
| `#grill`, `#grill()`, `#grill(null)` | One full Astra ID. Defaults bypass explicit argument conversion, so test the full ID as an explicit argument too. |
| `#grill(opus)`, `#grill:opus`, `#grill(model_name=opus)` | Identical one-review result with no implicit Astra. |
| `#grill(opus, codex/gpt-6.3-astra)`, `#grill:opus,codex/gpt-6.3-astra` | Identical ordered results. Prefer parentheses with spaces. A space immediately after the colon starts a single text argument. |
| `#grill(opus, @large, codex/gpt-6.3-astra@xhigh)` | Preserves the alias, effort and order. One alias occupies one slot even if its configuration selects from a pool. |
| `#grill(opus, #codex)` | Nested macro expanded with the space after the comma. Without the space the literal `#codex` failed model validation. Prefer explicit IDs in examples. |
| `#grill(opsu)`, `#grill(opus,opsu)`, `#grill(opus,,sonnet)` | Binding fails, including for an invalid later element. |
| `#grill(astra)`, `#grill(@astra)` | Both failed on this configuration. `astra` is a display shorthand. The full default and `gpt-6.3-astra` passed. |
| `#grill(opus,model_name=sonnet)` | Named value wins. Repeating the keyword also kept only the last. Document positionals for multiple reviewers. |

Two subtleties matter for test expectations. The current binder rejects leading
`null` followed by a model but ignored trailing `null` after a model. Leave mixed
nulls outside the supported examples. Also, the
[model classifier](https://github.com/sase-org/sase/blob/448bf2ebc84819c1d3f0bf4478dd8218e55389b5/docs/reference/providers/models.md#macro-model-inputs)
allows unknown IDs under known providers. A quoted provider-qualified comma string
can survive as **one** value. Validation checks routing, never provider availability.
Use separate values and pass each selected model as data to the handoff skill.

## How the handoffs and notes work

For a request with three entries A, B, C, the planner passes A the draft path, review
rules and pending list B, C. A updates that draft and records A’s note, then passes B
the path, rules and pending list C. B does the same for C with an empty list. C checks
the final file, records C’s note and submits with `/sase_plan`. The empty list means
**propose now**, even when C made no edits. Every sender should explicitly ask its
successor to continue this user-requested sequence. Never infer the current position
by searching for the reviewer’s own name, which is ambiguous with duplicates or aliases.

- **One handoff per turn.** Use `/sase_handoff` with the next entry as
  the `--model` argument to `sase pipe`, keep the same workspace and allow automatic member names.
  Include the actual draft path and essential constraints in the successor prompt.
  A fresh copy of the original macro would restart the sequence. Piped text is
  parsed again, so fence literal syntax and omit any live invocation of the macro.
  After staging, finish through `/sase_final`. The host starts the successor.
- **Capacity and failure.** The [pipe handler](https://github.com/sase-org/sase/blob/448bf2ebc84819c1d3f0bf4478dd8218e55389b5/src/sase/main/pipe_handler.py#L296-L312)
  checks current depth plus one. For initial depth D and N reviewers, budget D + N
  against `max_agent_pipe_chain`. I measured 40 in this environment and 8 in the
  shipped config. Rendering 41 entries worked, proving that expansion alone does
  not check capacity. A failed write or handoff needs correction or a visible
  incomplete result. Respect any host escalation at the proposal boundary.
- **Separate notes.** Each successor gets its own
  [run directory](https://github.com/sase-org/sase/blob/448bf2ebc84819c1d3f0bf4478dd8218e55389b5/src/sase/axe/run_agent_exec_pipe_staged.py#L96-L156).
  Write one short string after the last edit and validation, before staging either
  operation. For example, `sase var set grill_changes --value 'Added a rollback check because failed upgrades could strand old clients.'`
  or `sase var set grill_changes --value 'No changes'`. Replace the ellipsis with
  real text. No plan bodies or secrets. The string limit is 8 KiB, and notes are
  visible in the TUI and completion messages. A sentence usually fits the
  [session page’s 200-character inline display](https://github.com/sase-org/sase/blob/448bf2ebc84819c1d3f0bf4478dd8218e55389b5/src/sase/agents_sync/rendering_variables.py#L23-L25).
- **Finding the notes.** Inspect the reviewers’ output variables, or use
  `sase var list --agent 'example--*' --key grill_changes --limit 0` with the real session
  name. For one recorded member use `sase var get 'example--0.grill_changes' --format raw`.
  Unscoped selectors can pick the newest unrelated result. A repeated write to
  the same key in one turn replaces the prior value. A new turn retains its own
  value. Avoid a growing summary copied from reviewer to reviewer or relying on
  automatic `agents` context from a pipe. The draft carries the changes.
  See [output variable semantics](https://github.com/sase-org/sase/blob/448bf2ebc84819c1d3f0bf4478dd8218e55389b5/docs/reference/agents/output-variables.md).

This follows `decisions:single-turn-agents`, `decisions:helpers-return-roots-declare`,
`decisions:host-owned-completion` and `decisions:handoffs-end-through-host-completion`.
The last reviewer owns the normal proposal request. `decisions:escalation-floors`
still allows host intervention. If missed notes or dropped reviewers become common,
consider enforcing the sequence in the host under `decisions:rust-core-required`.
That would require a separate design for retries, interruptions and durable progress.

## Verification and rollout

I tested the YAML as an isolated, renamed entry with SASE’s `parse_macro_entries`
and `process_macro_references_with_catalog(..., raise_on_error=True)` using
`sase-core-rs` 0.46.14. I also checked the config schema, frontmatter validation,
catalog projections and composition with the built-in plan text. Two temporary
run directories exercised real `sase var set` and `get` calls. The session renderer
displayed both notes with their roles. Rewriting a key replaced its value locally and preserved
unrelated keys. The second reviewer’s write left the first note intact. All **64 tests passed** across `tests/test_macro_repeatable_inputs.py`,
`tests/test_macro_models.py`, `tests/axe/test_run_agent_exec_pipe.py` and
`tests/test_agent_output_variable_context.py`. These checks cover the mechanisms.
I did not change the deployed config, dispatch models or submit a plan.

For implementation, load the edited chezmoi YAML directly for the regression check.
An expansion against the installed config can accidentally test the old definition. Check the table above, one note instruction per expansion, exact order,
and absence of extra launch segments. After the change lands, follow chezmoi’s
post-commit apply procedure and confirm the live signature and default. In an
authorized disposable session, exercise a single clean review and a two-model
review with one known defect. Verify two distinct notes in the latter, the second
reviewer seeing the first edit, the corrected proposal appearing once and no
implementation before approval. A refusal should leave the pending work visible.

## Recommended solution

Ship the single chezmoi entry above. Keep Astra as the ordinary one-pass review,
use repeatable typed positional models for extra passes, and make each reviewer
publish one attributable `grill_changes` note before it relinquishes the draft.
Reserve more elaborate orchestration for demonstrated failures of this small
contract.
