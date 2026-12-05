# The answer carries inputs — Gates zettel research (grk)

> **Research query:** Add another record to the `sase_blog_zettel` album's Gates
> section that builds on the last two (*A Gate Is an OR of ANDs*, *Plan Gates Have
> Five Outcomes*) by explaining how custom gate options work — coder options and
> plan decisions as the named examples — as simply as possible, and no simpler.
> Shared context: `research:202612/plan_gates_in_gate_algebra/plan_gates_in_gate_algebra.md`.

![Where does this extra question live?](where_does_the_question_live__grk.png)

*Figure: a question that should run a different command becomes an option in the
query. A value the same command needs becomes an input on that option. A look that
must not answer the gate becomes an action. mermaid-cli 12.0.0, PDF-mirroring
config; measured 713.1 × 562 px, fit 91.5%.*

## Bottom line

Mint **one** new seed record. The last two Gates records own the query: OR names
ways out, AND names the commands on one way, and the tale plan query has five
answers. This record owns the **next layer** — the values those commands read —
which the plan-gates consolidation parked as "typed inputs riding the branch."

Coder options and plan decisions are the same kind of thing. They are **inputs**,
not extra answers. A custom gate is the same two layers with you writing both.

**Recommended record:**

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "The Answer Carries Inputs"
status: seed
section: gate
claim: "The query picks which commands run. Inputs fill those commands in. Coder options and plan decisions ride the answer you already picked."
```

The claim is 22 words (live gate claims are 23, 23, 26, and 28; album median ~28),
has no backticks and no `|`, and names the two layers plus the two examples Bryan
asked for. Create it with `bob records new`; never hand-write the walk line:

```bash
bob records new sase_blog_zettel 'The Answer Carries Inputs' \
  -s status=seed -s section=gate \
  -s 'claim=The query picks which commands run. Inputs fill those commands in. Coder options and plan decisions ride the answer you already picked.'
```

**The mental model the record teaches** (every clause re-verified against sase
`master` at `05cb9970cf`, the same SHA the plan-gates consolidation pinned):

1. **A gate is two layers, not one.** The query names which pre-written commands
   run. Each of those commands can also ask for extra JSON values on stdin. The
   query is the skeleton; the inputs are the form that rides it.
2. **The authoring rule is three homes for a question.** Different command →
   option in the query. Same command, needs a value → input on that option. Look
   without answering → action. That is the whole custom-options story.
3. **Coder options and plan decisions are inputs.** `coder_prompt`, `coder_model`,
   and `wait` ride tale `approve`/`commit`. `decision_<id>` fields compile onto
   tale `approve`/`commit`/`feedback` (epic `approve`/`feedback`). They do not add
   a sixth answer to `(approve AND commit) OR reject OR feedback`.
4. **A custom gate is you writing both layers.** `sase gate create` authors a
   `kind: custom` query, hashed commands, declared `inputs` that compile to
   `input_schema`, and optional `operations`. Twelve registered kinds share this
   algebra; custom is the front door for a query the builtins do not already own.
5. **Follow-up keys are not inputs either.** Plan and epic-plan may key a next
   turn on every AND-subset (`approve`, `commit`, `approve+commit`). Custom gates
   may only declare the full compiled branch (`restart+verify`). An answered
   subset with no declared key inherits top-level `next`; an unanswered reserved
   key never does.

## The Gates section today and the hole this record fills

Live album `sase_blog_zettel`, queried 2026-12-05: 68 zettels, four `section: gate`
records. Walk is `walk_by: section`, then title order. There is no order field.

| Existing record | Sentence it owns | What it leaves open |
| --- | --- | --- |
| `a_gate_is_an_or_of_ands` | The shape: OR names ways out, AND names independently selectable commands; answer a non-empty subset of one branch in order. | Uses a non-plan example on purpose; parked "the rest" (inputs, actions, routing). |
| `a_gate_never_blocks_an_agent` | The lifecycle: the host owns the wait. | Says nothing about what is decided. |
| `plan_gates_have_five_outcomes` | The tale query has five answers. | The live claim writes `(accept AND commit)` — the code's option id is `approve`. It counts answers and stops. Typed inputs, coder options, and custom authoring are out of scope. |
| `plan_mode_is_a_gate` | Plan mode is one instance of the durable, command-backed primitive. | Names the instance; never writes the query or the form. |

The plan-gates consolidation already told the next author to mention Plan
Decisions only as "typed inputs riding the branch" and to leave `decisions:`
frontmatter to *Plans That Scale* (🎨 Artifacts). That parked sentence **is this
record**. Without it, a reader who just learned "five answers" looks at the plan
modal's Decisions panel and the `c` Custom Approval form and invents a sixth,
seventh, and eighth answer.

**Scope hygiene:**

- Cite *A Gate Is an OR of ANDs* for the grammar and the Σ formula; do not
  re-derive either.
- Cite *Plan Gates Have Five Outcomes* for the five answers; do not re-count
  them. Own the consequence: extra knobs on that modal are inputs, not answers.
- Leave turns, blocking, and runner slots to *A Gate Never Blocks an Agent*
  (governing decisions: `decisions:gates-never-block`, partly superseded by
  `decisions:handoffs-end-through-host-completion`).
- Leave `decisions:` frontmatter schema, callouts, and archive fields to *Plans
  That Scale*. This record only says how those decisions show up on the gate.
- Leave Edit plan, `%auto`, and the unanswered axis as one-line cross-links;
  the plan-gates record already owns the worked table.

## Walk placement

Title-sort of the recommended title lands **last** in 🚦 Gates:

1. *A Gate Is an OR of ANDs*
2. *A Gate Never Blocks an Agent*
3. *Plan Gates Have Five Outcomes*
4. *Plan Mode is a Gate*
5. **The Answer Carries Inputs** ← this record (`The` > `Plan`)

That order is the one the last two records set up: shape → lifecycle → five
answers → "plan mode is that gate" → **and the answer still carries a form**.
Detail increases through the section, and the draft's natural opening ("Five
answers, then extra knobs that are not answers…") presumes the reader has just
read the five-outcomes claim.

If Bryan wants the form record *before* the slogan, the clean rename is
*Plan Inputs Ride the Answer* (`Plan I` sorts after *Plan Gates Have Five
Outcomes* and before *Plan Mode is a Gate*). Do not add an order field.

Voice-forward title alternate that also sorts last: *What Rides the Answer*.

## The verified model

### Two layers

An option is "one command-bearing control referenced exactly once by a gate
query" (`GateOption` docstring, `model_options.py`). The executor validates
submitted values against that option's `input_schema` and feeds one JSON object
to the command on stdin (`execute_gate_selection`). Declaring neither `inputs`
nor `input_schema` means the command takes no input and compiles to
`additionalProperties: false`. `inputs` is the authoring vocabulary (closed
types: `word`, `line`, `text`, `path`, `agent`, `int`, `bool`, `float`,
`enum`); it compiles to `input_schema` at creation. The two may both be present
only when they agree.

Shared `input_data` sends the same JSON to every selected option. Per-option
`option_inputs` sends each selected option its own object. Supplying both fails
as `conflicting_input`. AND members that share a payload (tale `approve` and
`commit` both admit the coder fields "even though only approve consumes them")
cannot disagree; plan decisions with conflicting `decision_*` values across
selected options fail as `decision_conflict` before any receipt or command.

The reviewer's note is a special input: the executor injects it as
`input.feedback` for each selected option whose schema declares that property,
and an AND selection uses the strongest of `disabled` / `optional` / `required`.
Custom options default to `optional`. Secrets reach stdin unredacted and are
redacted only in durable `response.json`.

Actions (`operations`) are the third home. They are repeatable, never answer the
gate, and are how the reviewer *decides*. Edit plan (`e`) is the built-in; a
custom gate's `show_status` probe is the same idea.

### The authoring rule, with the named examples

| Question you want to ask | Home | Why | Built-in example |
| --- | --- | --- | --- |
| Should we archive the plan, launch a coder, or both? | Query (AND members) | Each tick runs a different command. | `approve` and `commit` |
| Reject, or send it back? | Query (OR branches) | Each branch is a different way out. | `reject`, `feedback` |
| Which model should the coder use? Extra prompt? Wait for whom? | Input | The approve command still runs. | `coder_prompt`, `coder_model`, `wait` on tale approve/commit |
| How should the overlay group bindings? | Input | The same approve/commit/feedback commands run; the plan body branches on the value. | `decision_grouping` compiled from `decisions:` |
| Launch the epic, detach it, or skip the launch? | Input | Epic approve always commits; launch mode is a value on that one option. | `epic_launch_mode` |
| What does the plan look like if I tweak it? | Action | Looking must not answer. | Edit plan |
| SQLite or PostgreSQL? | Input on a singleton option | A question gate's query is just `submit`. The questions *are* the form. | `kind: question` |
| Restart quick or full? | Input on a custom option | Same `restart` command, enum on stdin. | `/sase_gate` skill's `mode` field |
| Restart, or don't? | Query (OR) | Different commands. | `(restart AND verify) OR reject` |

The 2026-07-17 collapse of "choices + extras" into one option query
(`789cbfe5d7`) is why this rule exists: extras that used to sit beside the
query are now either AND members (when they run a command) or inputs (when they
fill one in). Putting a value in the query invents a fake command. Putting a
command in the inputs invents a fake form field.

Mandatory work belongs **inside** an option's command (epic approve hard-codes
the archive). Optional extra commands become AND members (tale `commit`).
Parameters become inputs.

### Coder options

`allow_coder_options=True` only on the approve-family record
(`plan_approval_choices.py`). The tale input schema admits `coder_prompt`,
`coder_model`, and `wait` on both AND members so a shared payload cannot split.
The protocol mapper copies those fields onto the runner response only when
`run_coder` is true (`plan_response_json_for_selection`). A commit-only answer
drops them: `test_plan_action_api_filters_coder_options_for_commit_preset`
selects `["commit"]` and the stored result has no coder fields.

The ACE `c` key opens `ApproveOptionsModal`, titled **Custom Approval**. It is a
form for those inputs plus a way to retoggle `commit_plan` / `run_coder` (which
maps back onto the same five answers). Keys: `m` model, `p` prompt, `w` wait,
`c` capacity (epic), `a`/`t`/`e` for approve/tale/epic aliases. This modal is
**not** a `kind: custom` gate. The TUI reused the word "custom" for "fill in
the extra fields."

Generic custom gates use the review-modal `i` key to open the input panel for
the focused option's declared fields. Enter opens that panel first when the
selection needs input (`notification-gates.md`). Plan Decisions are treated as
already collected in that panel; override them with
`sase gate answer --set decision_<id>=...`.

### Plan decisions

Authored in plan frontmatter (`docs/reference/work-units/plan-format.md`). Up to
five. A map of choices makes a choice; omitting `choices` makes a toggle. Gate
build freezes definitions into `payload.decisions` and compiles
`compile_input_properties` → `decision_<id>` as `{enum: keys}` or
`{type: boolean}` onto the options `_decision_options_for_input` names. They
are never required. `additionalProperties` stays false.

Reserved decision ids include the host option and input names: `approve`,
`commit`, `reject`, `feedback`, `coder_prompt`, `coder_model`, `wait`,
`epic_launch_mode`, `capacity`. That reservation is the namespace proof: decisions
occupy the **input** namespace, so they cannot collide with option ids or coder
fields.

Normalization runs once at the top of `execute_gate_selection`, before
`accept_gate_decision`. Omitted ids take their effective default. Approval
stamps answers plus `decided_by` / `decided_via` into the durable plan.
Feedback carries changed values to the replanner as provisional choices,
including a reminder that provisional memory choices are not authorization.
In-gate Edit plan may change prose and never anything under `decisions:`.

*Plans That Scale* already owns the frontmatter sentence (and currently has a
truncated "pla" in its claim). This Gates record only says: those decisions
show up on the gate as inputs that ride the branch you pick.

### Question gates: the extreme of the same rule

A question gate's query is the singleton `submit`. The actual questions live in
`payload.questions` and in that one option's `input_schema`. Answering a
question gate is always the same command. SQLite-versus-PostgreSQL is an input,
not an OR branch. This is the cleanest picture of "the form is not the query,"
and it is why `/sase_questions` exists beside `/sase_gate`: use questions when
no reviewed command should execute except "submit these answers."

### Custom gates

`kind: custom` is one of twelve registered kinds
(`plan`, `epic_plan`, `question`, `sudo`, `launch`, `hitl`, `task_triage`,
`bead_snooze`, `flag_triage`, `bead_stale_cleanup`, `plugins_required`,
`custom`). `sase gate create` is its front door. Creation requires
`presentation.title`, `presentation.icon`, and at least one non-blank notes
line (`missing_presentation` otherwise). Commands are hashed argv, `shell=False`,
`#!` or native, JSON in / JSON out matching `result_schema`.

`generic_form=True` (custom, sudo, and the bead kinds) means the review modal
renders declared inputs itself. Plan and question kinds have their own surfaces
(the plan modal, the questions UI) on top of the same option/input model.

Custom `turn.branches` keys are the full compiled branch only.
`SUBSET_BRANCH_GATE_KINDS = {plan, epic_plan}`. Probe at this SHA, query
`(restart AND verify) OR reject`:

| Selection | Custom declared keys | Follow-up |
| --- | --- | --- |
| `restart+verify` | `restart+verify` (allowed) | that branch's `next` |
| `restart` | rejected at creation (`invalid_shell` / `shell.branches.restart`) | at settlement, inherits top-level `next` |
| `reject` with `prompt: null` | allowed | nobody |
| `timeout` / `stopped` / `failed` undeclared | reserved keys exist | nobody — unanswered never inherits |

So: custom AND still *selects* in subsets (the algebra record's answering rule
is kind-agnostic). Custom AND does not get a *private follow-up per subset*
unless you split those subsets into their own OR branches. If every subset of
an AND branch should continue the same way, put that prompt on top-level
`next` and only override the full-branch key when the fully-ticked AND is
special.

`%auto` is opt-in per kind. Docs and the autonomy evaluator: only plan, epic
plan, and question can auto-resolve; no built-in profile auto-resolves
questions. Custom gates always wait for a human. Do not imply a custom gate
can press its own default branch.

## Naming collision to defuse in the draft

Three different things get called "custom" today:

| Phrase | What it is |
| --- | --- |
| `kind: custom` / `sase gate create` | You write the query, commands, inputs, and actions. |
| ACE **Custom Approval** modal (`c`) | A form for coder options (and retoggling the tale AND) on a *plan* gate. |
| "Custom gate options" in this request | The input layer: coder options, plan decisions, and declared `inputs`. |

The record should pick **inputs** as the durable word (it is the field name in
the schema and the skill) and mention the TUI's "Custom Approval" only as a
Notes aside so readers are not sent looking for a second gate kind.

## Accuracy traps for the eventual draft

| Tempting sentence | Why it's wrong | Say instead |
| --- | --- | --- |
| "Decisions are extra options." | They compile to `decision_<id>` input properties. The five answers stay five. | "Decisions ride the branch you pick." |
| "Coder options are a sixth answer." | They fill `approve` (and are admitted on `commit` so the AND payload is shared). Commit-only drops them. | "Coder options fill the approve command." |
| "The Custom Approval modal is a custom gate." | It is a form on the plan gate. `kind` stays `plan` / `epic_plan`. | "Press `c` to fill coder options on this plan gate." |
| "A question gate's choices are OR branches." | The query is `submit`. The choices are inputs on that one option. | "A question gate has one command. The questions are the form." |
| "Custom AND subsets each get their own follow-up." | Creation rejects subset keys; settlement inherits `next`. | "Custom follow-ups key the full branch. Subsets inherit." |
| "Inputs change which command runs." | Selection does. Inputs are stdin for the already-selected commands. | "Inputs fill the commands you already picked." |
| "Approve commits the plan." | Still false; `commit` commits. Inherited from the five-outcomes traps. | "Approve launches a coder; commit saves the plan." |
| "The live five-outcomes claim is the query." | It writes `accept`. The option id is `approve` (`plan_gate_query`). | Use `approve`. Neighbour-edit that claim. |
| "%auto can answer a custom gate." | Custom always waits. | "%auto presses a plan gate's default branch." |
| "Edit plan is an option." | It is an operation. Unvalidated edits lock every submit control. | "Edit plan is how you look, not how you answer." |

## Draft material for the record

### Claim-field alternates

| Alternate | Trade-off |
| --- | --- |
| Title *What Rides the Answer*, same claim | More Bryan-voice; "inputs" moves to the body. Still sorts last. |
| Title *Plan Inputs Ride the Answer*, same claim | Puts the record between five-outcomes and plan-mode. Narrows the hook to plans even though custom gates are in the body. |
| Claim "Each option is a command that can ask for extra values. Those values ride the branch you pick." (18 words) | Drops the named examples. Use if the body will carry coder options / decisions in sentence one. |
| Claim "A gate option is a command plus the values that command reads. Coder options and plan decisions are those values." (20 words) | Names the examples; slightly more abstract on layer one. |

Lead recommendation stays the 22-word pair: it teaches the two layers and names
both examples without a "not."

### Suggested body sketch

Stay far shorter than this report. Four short paragraphs:

1. *The leftover layer.* A gate is an OR of ANDs over commands — and each of
   those commands can ask for extra values. The query picks the commands.
   Inputs fill them in. That is all "custom options" means.
2. *The authoring rule.* Different command → option. Same command, needs a
   value → input. Look without answering → action. (The figure.)
3. *The two examples.* Coder options (`c`, model / prompt / wait) fill the
   approve command. Plan decisions (`decisions:` in the plan file) compile to
   `decision_*` fields on the branch you pick. Neither adds a sixth answer.
   A question gate is the same idea taken all the way: one `submit` command,
   and the questions are the form.
4. *You can write both layers.* `sase gate create` authors a query and a form.
   Cross-link *A Gate Is an OR of ANDs*, *Plan Gates Have Five Outcomes*, and
   *Plans That Scale*.

A compact `case` is still the algebra record's picture. This record's code
block, if it keeps one, should show **stdin**, not another `case`:

```sh
# The query already picked the commands. Each one reads JSON on stdin.
# approve+commit still runs exactly those two commands.
# The extra fields do not add a third command.
read_json <<'JSON'
{"coder_model": "opus", "decision_grouping": "pane"}
JSON
```

Even shorter, in the record's voice: "I pick `approve+commit`. The coder still
launches. The model name and the grouping decision are in the bag it carries."

### Suggested dated Notes bullets

- Inputs compile from the `inputs` vocabulary (`word`/`line`/`text`/`path`/
  `agent`/`int`/`bool`/`float`/`enum`) into `input_schema`; the executor
  validates against the schema and writes one JSON object on stdin.
- Tale coder fields: `coder_prompt`, `coder_model`, `wait` on `approve` and
  `commit`. Only `run_coder` consumes them. ACE `c` is **Custom Approval**, a
  form on the plan gate, not `kind: custom`.
- Plan decisions freeze into `payload.decisions` and compile to `decision_<id>`
  on tale `approve`/`commit`/`feedback` (epic `approve`/`feedback`). Conflicting
  values across ticked AND members fail as `decision_conflict` before
  acceptance. Feedback carries them as provisional.
- Reserved decision ids are the host option and input names (`approve`,
  `commit`, `coder_model`, …): decisions share the input namespace.
- Question gates: query `submit`, questions are inputs. `/sase_questions` when
  no reviewed command should run except submit.
- Custom follow-up keys are the full compiled branch only
  (`SUBSET_BRANCH_GATE_KINDS` = plan, epic_plan). Answered subsets inherit
  `next`. Unanswered reserved keys never inherit.
- Custom creation requires `presentation.title`, `icon`, and notes. Commands
  are hashed argv. `%auto` never answers a custom gate.
- Actions (`operations`) never answer. Edit plan is the built-in; a health
  probe is the custom equivalent.
- History pointer: 2026-07-17 `789cbfe5d7` collapsed choices + extras into the
  option query, which is why values that are not commands had to become
  inputs rather than a third operator.
- Live neighbour: *Plan Gates Have Five Outcomes* currently claims
  `(accept AND commit)`; the option id is `approve`.

### Optional neighbour notes

Small, after the seed exists:

- On *Plan Gates Have Five Outcomes*: fix `accept` → `approve`, drop the
  backticks from the claim (they render badly in `[!records]`), and add a
  one-line "the extra knobs on this modal are inputs; see the new record."
- On *A Gate Is an OR of ANDs*: the fully loaded built-in AND is the tale
  query; the fully loaded *form* is this record.
- On *Plans That Scale*: those `decisions:` become gate inputs; link here
  rather than restating the protocol. (Also: the live claim currently truncates
  "pla".)

## Open questions for Bryan

1. **Walk slot.** Keep the form record last (*The Answer Carries Inputs*,
   recommended) or rename to *Plan Inputs Ride the Answer* to sit between five
   outcomes and *Plan Mode is a Gate*?
2. **Question gates in the body?** They are the cleanest "the form is not the
   query" picture (query is `submit`). The request named coder options and plan
   decisions. Recommended: one sentence in paragraph 3, not the claim.
3. **The word "custom."** Use "inputs" in the title/claim (recommended) and
   mention ACE's "Custom Approval" only in Notes, or lean into Bryan's phrasing
   "custom gate options" and teach the collision in sentence one?

## Sources and provenance

**Date:** 2026-12-05 · **Researcher:** `research.7x.grk` · Independent swarm
report. Did not read peer `__cdx` / `__cld` / `__mus` reports for this topic.

**Request, as restated:** Add a Gates-section record that builds on the last two
by explaining custom gate options (coder options, decisions on plans) abstractly
and simply.

Pinned sase `master` at `05cb9970cff43782b557c3c6381e401bf8ab212a`.

- Shared input, read through `sase artifact read`:
  `research:202612/plan_gates_in_gate_algebra/plan_gates_in_gate_algebra.md`
  (parked "typed inputs riding the branch") and
  `research:202612/gate_algebra_record/gate_algebra_record.md` (the query this
  record must not re-derive).
- Live album, `bob query` 2026-12-05: four `section: gate` records as tabulated;
  walk `walk_by: section`. Bodies of
  `~/bob/sase_blog_zettel/{a_gate_is_an_or_of_ands,a_gate_never_blocks_an_agent,plan_gates_have_five_outcomes,plan_mode_is_a_gate,plans_that_scale}.md`
  and the album file `~/bob/sase_blog_zettel.md` (68 zettels).
- Audited memory: `glossary:Sase Gate`, `roster:decisions`, and
  `decisions:{gates-never-block,handoffs-end-through-host-completion,single-turn-agents,host-owned-completion}`
  — they govern the never-blocks neighbour, not this claim.
- Code, executed or read at the pinned SHA:
  `notification_gates/query.py` (flat grammar);
  `selection.py: resolve_selection`;
  `model_options.py: GateOption` (command + inputs + schema);
  `model_inputs.py` (authoring vocabulary and compile);
  `executor.py: execute_gate_selection` (stdin JSON, shared vs per-option,
  decision normalization before acceptance);
  `model_turn.py: SUBSET_BRANCH_GATE_KINDS`, `_valid_branch_keys`;
  `gate_turn/followup_policy.py: resolve_gate_followup` (answered inherits
  `next`; unanswered does not);
  `adapter_registry.py` (twelve kinds, `custom` last);
  `_plan_gate_metadata.py: plan_gate_query` →
  `(approve AND commit) OR reject OR feedback`;
  `plan_gate.py: _plan_input_schema`, `_decision_options_for_input`;
  `plan_approval_choices.py: allow_coder_options`;
  `_plan_approval_protocol.py: plan_response_json_for_selection`;
  `plan_gate_decisions.py: normalize_plan_option_inputs` / `decision_conflict`;
  `sdd/plan_decisions_wire.py: compile_input_properties`;
  `ace/.../plan_approval_decisions.py` and `approve_options_modal.py` (`c` /
  Custom Approval);
  `plan_gate_turn/create.py: plan_gate_turn_block` (eight tale routes);
  `_user_question_actions_payload.py` (query `submit`);
  `kind_validation/question.py`;
  `tests/gate_turn/test_model_turn.py: test_shell_rejects_unknown_branch_keys`;
  `tests/test_plan_gates_action_api.py:
  test_plan_action_api_filters_coder_options_for_commit_preset`.
- Probe this turn (venv Python, not just a read): custom subset key
  `restart` rejected as `invalid_shell`; full key `restart+verify` accepted;
  answered `restart`-only inherited top-level `next`; `reject` with
  `prompt: null` spawned nobody; reserved unanswered keys spawned nobody;
  `compile_input_properties` produced `decision_store` enum and
  `decision_strict` boolean.
- Docs: `docs/reference/automation/notification-gates.md` (Plan Decisions
  protocol, `i` / Enter input panel, kind table),
  `notification-cli.md` (custom example, `%auto` kinds, `primary_branch`),
  `docs/reference/work-units/plan-format.md` (frontmatter, reserved ids,
  `--set decision_<id>`).
- Skill: `/sase_gate` (`(restart AND verify) OR reject`, `inputs` example,
  operations, `turn.branches`).
- Figure: `where_does_the_question_live__grk.{mmd,svg,png}` in this directory;
  mermaid-cli 12.0.0, PDF-mirroring config, 713.1 × 562 px, fit 91.5%.
  `/mermaid_diagrams` loaded.

Governing decisions cited as `decisions:gates-never-block` and
`decisions:handoffs-end-through-host-completion` only to keep this record off
their territory. No decision strand governs the input layer; the code is the
source of truth.
