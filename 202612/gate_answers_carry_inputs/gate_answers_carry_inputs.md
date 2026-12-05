# Gate answers carry inputs — consolidated research

> **Research query:** Help write a new record for the Gates section of the
> `sase_blog_zettel` album that builds on the last two by explaining how custom gate
> options work (for example, coder options or decisions on plans), with
> `plan_gates_in_gate_algebra.md` as context. Explain the concept abstractly and in the
> simplest terms possible, but not simpler.

![Infographic: one gate answer is a selection of options plus input values; the planner asks and the reviewer answers; reviewer values are schema-checked and reach a fixed, hashed command as JSON on stdin; and an extra question lives in one of three homes: option, input, or action](gate_answers_carry_inputs_infographic.png)

## Bottom line

Mint **one** new seed record. The thing the request calls "custom gate options" is
what the code calls **inputs**: typed values a reviewer fills in *alongside* the
branch they pick. Coder options and Plan Decisions are both instances — not extra
buttons, not a sixth answer. All four researchers converged on the same one-sentence
idea:

> **The query picks *which* commands run. Inputs say *how*.**
> An answer is a selection plus values — and the values never change the outcome count.

**Recommended record** (grk's title and claim, adjudicated under
[walk placement](#walk-placement-is-the-one-real-disagreement); cdx independently
proposed the near-identical *Gate Answers Carry Inputs*, and cld's gloss is the same
sentence):

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "The Answer Carries Inputs"
status: seed
section: gate
claim: "The query picks which commands run. Inputs fill those commands in. Coder options and plan decisions ride the answer you already picked."
```

The claim is 22 words (live gate claims run 22–28; album median ~28), has no backticks
and no `|` (both render badly in the `[!records]` callout), and names the two layers
plus the two examples the request named. Create it with `bob records new`; never
hand-write the walk line:

```bash
bob records new sase_blog_zettel 'The Answer Carries Inputs' \
  -s status=seed -s section=gate \
  -s 'claim=The query picks which commands run. Inputs fill those commands in. Coder options and plan decisions ride the answer you already picked.'
```

**The mental model the record teaches** (every load-bearing clause made independently
by at least two researchers and re-verified by the lead this turn at sase `master`
`05cb9970cf`, the SHA all four pinned):

1. **An option is a command with blanks** (mus's phrase). Each gate option carries a
   hashed argv command plus a declaration of the typed values that command reads. An
   answer = *which options* (the query) + *what values* (the form).
2. **Inputs never change the route; they configure it.** Follow-up turns key on
   selected option ids only, so the tale plan gate's five outcomes stay five no matter
   how many decisions the plan carries. Inputs multiply the *concrete submissions*,
   never the *outcomes* ([why inputs are not branches](#why-inputs-are-not-branches)).
3. **Values travel as JSON on stdin, never in argv.** The command was hashed at gate
   creation; the reviewer's values are validated against the option's schema *before*
   the answer is accepted. A prepared statement, not string concatenation
   ([values go on stdin](#values-go-on-stdin-and-never-into-argv)).
4. **Coder options and Plan Decisions are instances, not exceptions.** `coder_prompt`,
   `coder_model`, and `wait` ride tale `approve`/`commit` (only approve consumes
   them). `decision_<id>` fields compile onto tale `approve`/`commit`/`feedback`
   (epic `approve`/`feedback`) — never `reject`, never required
   ([which input rides which option](#which-input-rides-which-option)).
5. **There are three homes for a question** (the figure): a different command becomes
   an **option**; a value the same command needs becomes an **input**; a look that
   must not answer becomes an **action** (*Edit plan*). That triad is the whole
   custom-options story — and a `kind: custom` gate is just you writing the first two
   layers yourself.

![Where does this extra question live?](where_does_the_question_live__grk.png)

*Figure: the record's whole authoring rule in one tree. A question that should run a
different command becomes an option in the query. A value the same command needs
becomes an input on that option. A look that must not answer the gate becomes an
action. Carried from grk (`where_does_the_question_live__grk.mmd`, mermaid-cli 12.0.0,
PDF-mirroring config, 713.1 × 562 px, fit 91.5%); the lead re-reviewed the PNG and
re-traced every node to code this turn.*

The slogan that extends the algebra record's (cld): **OR is a button, AND is a
checkbox, an input is a form field — and only the buttons and checkboxes pick who runs
next.**

## Where the record fits in the Gates section

### The Gates section today and the hole this record fills

Live album, lead-requeried 2026-12-05 after the swarm ran: 68 zettels, four
`section: gate` records, walk `walk_by: section` then title order, no order field.

| Existing record | Sentence it owns | What it leaves open |
| --- | --- | --- |
| `a_gate_is_an_or_of_ands` | The shape: OR names ways out, AND the independently selectable commands on one way. | Says options carry commands but never what a command *needs*. |
| `a_gate_never_blocks_an_agent` | The lifecycle: the host owns the wait. | Says nothing about what is decided or filled in. |
| `plan_gates_have_five_outcomes` | The worked plan query and its five answers. | Live claim still spells `accept` (the option id is `approve`) and uses backticks; typed inputs are out of scope. |
| `plan_mode_is_a_gate` | Plan mode is one instance of the primitive. | Names the instance, not its parameterization. |

The plan-gates consolidation explicitly parked Plan Decisions as "typed inputs riding
the branch" for the next record. That parked sentence **is this record**. Without it,
a reader who just learned "five outcomes" looks at the Decisions panel and the `c`
coder-options form and invents a sixth, seventh, and eighth.

**Scope hygiene** (all four agreed):

- Cite the algebra card for the grammar and the Σ formula; cite the five-outcomes
  record for the plan query and count. Re-derive neither. Own the consequence: the
  extra knobs on that modal are inputs, not answers.
- Leave turns, blocking, and runner slots to *A Gate Never Blocks an Agent*
  (governing decisions `decisions:gates-never-block`, partly superseded by
  `decisions:handoffs-end-through-host-completion` — the lead re-read the roster this
  turn; no decision strand governs the input layer, so the code is the source of
  truth).
- Leave `decisions:` frontmatter authoring to *Plans That Scale* (🎨 Artifacts); this
  record only says how those decisions show up on the gate.

### Walk placement is the one real disagreement

| Proposal | Sorts | Problem or payoff |
| --- | --- | --- |
| grk: **The Answer Carries Inputs** | last (`The` > `Plan`) | Section reads shape → lifecycle → five outcomes → instance slogan → **and the answer still carries a form**. Detail increases monotonically. |
| cdx: *Gate Answers Carry Inputs* | third (`G` before `P`) | Same idea, but lands *before* the five-outcomes record it builds on. |
| cld: *Plan Gates Take Arguments* | fourth, directly after five-outcomes | Adjacent to the record it extends, but plan-scoped title for a universal mechanism, and "arguments" evokes argv — which the body must immediately disclaim. |
| mus: *Custom Gates Take Options, Not Just Answers* | third | Uses "options" to mean inputs — the exact terminology collision cld and grk both flag as the record's #1 trap. |

**Lead adjudication: grk's title, last slot.** The record generalizes past plan gates
(custom gates, question gates), so it works as the section's capstone; "builds on the
last two" only requires it to land *after* them, which slot five satisfies. mus's
abstraction-before-instance order contradicts the request's framing, and his title
teaches the collision instead of defusing it. If Bryan wants the record adjacent to
*Plan Gates Have Five Outcomes* instead, the clean rename is grk's alternate
**Plan Inputs Ride the Answer** (sorts between it and *Plan Mode is a Gate*); cld's
*Plan Gates Take Arguments* takes the same slot at the cost of the argv connotation.
Do not add an order field.

### Claim and title alternates

| Title | Slot | Trade-off |
| --- | --- | --- |
| **The Answer Carries Inputs** (recommended) | last | Capstone; generalizes past plans; `The` > `Plan`. |
| *Plan Inputs Ride the Answer* (grk alt) | 4th, after five-outcomes | Adjacent to the record it builds on; plan-scoped hook. |
| *Plan Gates Take Arguments* (cld) | 4th | Parallels the previous title; "arguments" needs an immediate argv disclaimer. |
| *Gate Answers Carry Inputs* (cdx) | 3rd | Same claim shape; lands before the record it builds on. |
| *What Rides the Answer* (grk alt) | last | Most Bryan-voice; "inputs" moves to the body. |

## The verified model

### An answer is a selection plus values — literally

- `accept_gate_decision` resolves the selection, resolves one input value **per
  selected option**, injects feedback, checks bounds, and validates every value
  against that option's `input_schema` — all **before** writing the acceptance
  receipt (`notification_gates/decision.py`; lead re-verified `input_identity` at
  ~L194–211).
- The receipt stores `input_identity`, a digest of the per-option values. An
  identical resubmission replays; the same branch with *different values* is a
  conflicting answer and is rejected. So the five outcomes are five **selection
  shapes**, not five possible complete submissions (cdx's qualification, carried
  from the five-outcomes research).
- The write-once `response.json` records `selected_option_ids` **and**
  `option_inputs`. A real tale approval from apollo (cld, trimmed):

```json
{
  "selected_option_ids": ["approve", "commit"],
  "option_inputs": {
    "approve": { "decision_copy_on_auto_merge": false, "decision_notify_on_quarantine": true },
    "commit":  { "decision_copy_on_auto_merge": false, "decision_notify_on_quarantine": true }
  },
  "source": "tui"
}
```

### Two authoring layers, one enforcement layer

| Layer | Who uses it | What it is |
| --- | --- | --- |
| `inputs:` | custom gates (`sase gate create`, `/sase_gate`), triage/snooze/stale-cleanup | Closed, declarative field list; compiles to `input_schema` at creation |
| raw `input_schema` | built-ins like plan, epic, question, sudo | Hand-written JSON Schema; the coder fields and `decision_<id>` properties live here |

Declaring both is an error unless identical; declaring neither means "this command
takes no input" (`additionalProperties: false`), not "anything goes". Every schema is
pinned to Draft 2020-12, the single enforcement layer.

The nine `inputs` field types (`word`, `line`, `text`, `path`, `agent`, `int`,
`bool`, `float`, `enum`, plus `required` / `default` / `secret` / `repeatable`) are
**the macro input type system**: `GateInputField.type` is
`sase.macro.models.InputType`, and gates accept every macro type except `code`
(lead-verified: `CODE` is in the enum, absent from the gate spelling table). A gate
option's form is spelled exactly like a macro's inputs — a ready cross-link to the
📜 macros section.

### Values go on stdin and never into argv

Every option command is an argv array, hashed at creation, executed without a shell
after its hash is re-verified. Reviewer values arrive as canonical JSON on stdin,
bounded (64 KiB canonical JSON, depth 16, 128 properties, 512 array items). The
gate-input epic's plan states the non-goal bluntly: "User input never flows into
`argv`… Do not add an 'extra args' box." The simplest correct analogy is a
**prepared statement**: the SQL text (argv) is fixed and reviewed; the parameters
(inputs) are bound separately and type-checked, so no value can change what the
statement *is*. That is what lets a gate ask for a secret — cld found live custom
gates on apollo whose `delete` option requires a TOTP and password — without the
value ever landing in an agent's context: `secret: true` reaches stdin unredacted but
is stored in `response.json` and the journal as `{"$redacted": true}`, and echoed
secrets are scrubbed from results.

### The gate fails closed at both ends

- **At creation:** SASE builds the richest value any surface could submit and checks
  the option's schema accepts it; a gate nobody could answer fails `sase gate create`
  with `unanswerable_option` instead of dying on first submit. A `default` no client
  could submit is likewise a creation error — and defaults are *explicitly resolved*
  by SASE, because JSON Schema's `default` annotates and never fills
  (cdx, citing the JSON Schema annotations reference).
- **At answer time:** a value that fails its schema is refused before acceptance and
  the gate stays pending.

### Per-option values, one rule for feedback, one executor for every surface

Submission is per option: `option_inputs` maps each selected option id to its own
JSON object (the legacy shared `input_data` remains supported; supplying both fails
as `conflicting_input` — lead-verified in `executor_inputs.py`). When two ticked AND
members declare the same field compatibly, the TUI collects it once ("also sent
to …") and delivers it to each.

The reviewer's free-text note is itself an input: injected as `input.feedback` for a
selected option **iff that option's schema declares a `feedback` property**
(lead-verified in `feedback_input.py`) — one rule for TUI, Telegram, mobile, and CLI
alike. The plan's `feedback` option *requires* it (`minLength: 1`);
approve/commit/reject disable it, which is why extra coder instructions need their
own `coder_prompt` input instead of "approve plus a note".

`%auto` answers through the same executor with no hand-typed values, so **every input
takes its default**. Only `plan`, `epic_plan`, and `question` kinds can auto-resolve
(lead-verified in `_GATE_STANDARD_REQUESTS`); a custom gate always waits for a human.

## The plan gate's inputs, worked

### Which input rides which option

Lead re-verified in `plan_gate.py: _plan_input_schema` / `_decision_options_for_input`:

| Option | Tale inputs | Epic inputs |
| --- | --- | --- |
| `approve` | `coder_prompt`, `coder_model`, `wait`, `decision_<id>`… | `epic_launch_mode` (`launch`/`detached`/`skip`), `wait`, `capacity`, `decision_<id>`… |
| `commit` | same as approve (only approve consumes the coder fields) | — (no commit option) |
| `reject` | **none** | **none** |
| `feedback` | `feedback` (required), `decision_<id>`… | `feedback` (required), `decision_<id>`… |

Reject carries nothing because a rejected plan has nothing left to configure. The
source comment states the shared-payload rationale verbatim: "Both AND-group members
therefore admit the coder fields even though only approve consumes them." A
commit-only answer drops the coder fields entirely
(`test_plan_action_api_filters_coder_options_for_commit_preset`), so typing a model
can never turn "save for later" into approval.

### Coder options are the reviewer writing the next prompt's first line

The three tale coder fields map one-to-one onto the coder's successor prompt
(`prepare_accepted_plan_successor`):

| Input | Becomes in the coder's prompt |
| --- | --- |
| `coder_model` | the `%model:` prefix (otherwise derived from the tale) |
| `coder_prompt` | an "Additional instructions:" paragraph — appended, never replacing the plan |
| `wait` | a `%wait` directive |

The ACE `c` key opens a modal titled **Custom Approval** — a form for these inputs on
a *plan* gate, not a `kind: custom` gate. Same `%model` / `%wait` vocabulary as the
macros section, filled in at the gate instead of the composer.

### Plan Decisions: the planner asks, the reviewer answers

The full round trip (verified across `plan_gate.py`, `sdd/plan_decisions_wire.py`,
`plan_gate_decisions.py`, `plan_gate_stamp.py`, `sdd/plan_decision_handoff.py`,
`axe/run_agent_exec_plan_accept.py`):

1. **The planner asks.** Up to five typed decisions in `decisions:` frontmatter; no
   `choices` = a toggle, 2–5 `choices` = a choice.
2. **The gate compiles and freezes.** Each becomes a `decision_<id>` input (toggles
   `{"type": "boolean"}`, choices `{"enum": [keys]}`) on the options tabulated above;
   never required; omitted = effective default — omitting a decision and explicitly
   supplying its default produce the *same* normalized input identity (cdx probe).
3. **The reviewer answers** in the Decisions panel, Telegram's keyboard, or
   `sase gate answer --set decision_<id>=…`. Disagreeing values across ticked AND
   members fail as `decision_conflict` before any receipt or command.
4. **The command echoes; the host stamps.** Approve results must include the resolved
   `decisions`; the host stamps each answer plus `decided_by` (reviewer/agent/auto)
   and `decided_via` (tui/telegram/mobile/cli) into the durable plan.
5. **The coder reads** a host-written **Reviewer decisions** block — a recorded
   instruction to implement the chosen branches. That is how a choice survives the
   handoff to a fresh coder.
6. **Feedback is different in kind:** changed decision values ride to the replanner
   as **provisional** suggestions. Feedback requests revision; it does not approve.

Three guardrails that make this "not simpler" than it looks:

- **One namespace.** Decision ids may not be `approve`, `commit`, `reject`,
  `feedback`, `coder_prompt`, `coder_model`, `wait`, `epic_launch_mode`, or
  `capacity` (lead-verified in plan-format docs, which also reserve the YAML 1.1
  words `y`/`n`/`yes`/`no`/`on`/`off`/`true`/`false`/`null`). Options, inputs, and
  decisions share one key space, so a decision can never shadow a branch.
- **Frozen questions.** *Edit plan* may change prose while the gate is pending;
  any change under `decisions:` is refused. Reviewers change *answers*; changing the
  *questions* needs feedback or a new proposal.
- **Memory decisions carry an authorization boundary** (cdx, verified in sase-core's
  `plan/decisions/resolver.rs`): an agent cannot switch on a memory decision whose
  effective default is off, and auto-taken defaults keep their own provenance. Not an
  example to lead with — an ordinary layout choice explains the shared mechanism
  without pulling memory policy into the record.

![What does one plan-gate answer carry to the coder?](gate_option_inputs_record__cld_figure.png)

*Figure: a tale approval is two things — the selection (approve + commit) picks which
commands run; the values (coder model, extra instructions, wait, decision answers)
say how. Values that fail the option's schema are refused and the gate stays pending;
accepted values reach the fixed, hashed command only as JSON on stdin, come back in
its result JSON, and the host turns them into a stamped plan and the coder's prompt.
Carried from cld (`gate_option_inputs_record__cld_figure.mmd`, mermaid-cli 12.0.0,
PDF-mirroring config, 633.7 × 1068 px, fit 83.6%); the lead re-reviewed the PNG and
re-verified every node against the code this turn.*

## Why inputs are not branches

**The design rule.** The algebra record's companion rule was "mandatory work belongs
inside an option; only optional work becomes a checkbox." This record adds the third
rung:

| Construct | Use it when | Plan example |
| --- | --- | --- |
| **OR** branch | the outcomes are mutually exclusive and route differently | approve… vs reject vs feedback |
| **AND** member | a step is optional and combinable on one way out | commit alongside approve |
| **input** | it changes *how* a chosen step runs, not *which* steps run or who runs next | coder model, instructions, wait, decision answers |

Two arguments, both one sentence each in the record:

- **Combinatorics** (cld, cdx): three yes/no decisions as branches would multiply
  every approving answer by eight; free text as branches is impossible. As inputs,
  the menu stays at five and the form absorbs the variety.
- **Routing** (cld, grk): follow-up policy keys on selected option ids, so anything
  that should pick *who runs next* must be an option; anything that only tunes *how*
  should be an input. The coder's model is the clean example: it configures the next
  agent without changing that the next agent is a coder.

**Honest edge case** (cld, cdx): the epic's `epic_launch_mode: skip` is an input that
suppresses the epic launch. It does not break the rule — epic approval has no
follow-up *route*; the launch is a host side effect — but it shows the line is a
design choice, not a law of nature. Inputs have real consequences; their
distinguishing property is that they are values consumed by an operation, not option
ids in the query.

**The extreme end of the ladder** (grk, cld): a question gate's query is the
singleton `submit` — the questions *are* the form. `bead_stale_cleanup` is one `close`
option with up to 50 per-bead enums. The query can degenerate to one button while the
inputs carry the entire decision; that is the cleanest proof that the form is not the
query. (In the apollo bundle store, every retained kind except `launch` declares
non-feedback inputs — this is one algebra, not a plan-gate curiosity.)

One boundary grk verified by probe that keeps "inputs never route" honest for custom
authors: custom gates may key follow-up turns only on the **full compiled branch**
(`SUBSET_BRANCH_GATE_KINDS` is `{plan, epic_plan}`; a subset key fails creation as
`invalid_shell`). An answered subset inherits the top-level `next`; an unanswered
reserved key (`timeout`/`stopped`/`failed`) never does.
[The custom follow-up boundary diagram](#figure-custom-follow-up-boundary) separates
the creation-time branch-key check from resolution, where an answered subset inherits
the top-level `next` and an unanswered reserved key never does.

<div id="figure-custom-follow-up-boundary">

```mermaid
---
title: "How do custom gates restrict follow-up routing?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  subgraph CREATE["At gate creation"]
    KEY{{"`**Follow-up key?**`"}}
    ALLOWED["`**Allowed key**<br/>Full compiled branch`"]
    REFUSED["`**Creation refused**<br/>invalid_shell`"]
    KEY -->|"Full compiled branch"| ALLOWED
    KEY -->|"Subset of a branch"| REFUSED
  end
  subgraph RESOLVE["When resolving the gate"]
    CASE{{"`**Outcome case?**`"}}
    INHERIT["`**Top-level next**<br/>Inherited`"]
    NOINHERIT["`**Top-level next**<br/>Never inherited`"]
    CASE -->|"Answered subset"| INHERIT
    CASE -->|"timeout / stopped / failed"| NOINHERIT
  end
  CREATE ~~~ RESOLVE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class KEY,CASE decision
  class ALLOWED,INHERIT outcome
  class REFUSED,NOINHERIT risk
  style CREATE fill:none,stroke:#C77C02
  style RESOLVE fill:none,stroke:#C77C02
```

_Custom follow-up keys name full branches; answered subsets inherit the default follow-up, while timeout, stopped, and failed never inherit it._

</div>

## Three names to defuse

The record should use **inputs** as the durable word (it is the schema's field name,
the skill's vocabulary, and the macros' type system) and defuse three collisions in
passing (grk's table, cld's trap list, cdx's boundary note):

| Phrase in the wild | What it actually is |
| --- | --- |
| "option" | Already taken: an atom of the query (`approve`, `commit`, …). Coder "options" are *inputs on* options. |
| "custom" | Three things: `kind: custom` (you write both layers); the ACE **Custom Approval** modal (`c` — a form on a *plan* gate); and this request's "custom gate options" (the input layer itself). |
| "arguments" | A fine plain-English gloss, immediately followed by "as JSON on stdin, never on the command line" — otherwise it suggests argv, exactly what the design forbids. |

Two live neighbour nits the lead re-confirmed in the album today: the five-outcomes
claim still spells `accept` (the option id is `approve`) and uses backticks, which
render badly in the `[!records]` callout; and the record should pick one noun for the
five (the live title says "outcomes", its claim says "answers").

## History: bespoke modals and smuggled strings became one form

Mirrors the "six buttons became one query" story of the five-outcomes record (cld's
archaeology):

- **From the start**, every option had an `input_schema` and the executor piped JSON
  to stdin — the transport existed; the collection layer did not.
- **2026-03-31** (`30bee2b882`): the plan gate's bespoke "approve with options" modal
  — today's coder options.
- **Until 2026-08-07**, the TUI hardcoded `{}` for custom gates: a custom gate
  declaring required input was accepted and then permanently unanswerable. Kinds that
  needed a value bought bespoke modals or **smuggled structured data through the
  free-text note and re-parsed it** (snooze, triage).
- **2026-08-07 → 08-11, epic `sase-h7`**: one feedback-to-input rule (`e184090563`);
  declarative per-option `inputs:` with `enum` added to the shared macro type system
  (`8e52e46386`, "so both gates and xprompts speak one type system"); fail-closed
  answerability at creation; per-option submission across TUI, mobile, Telegram, CLI.
- **2026-10-08** (`ab48f1904e`): Plan Decisions — compile, freeze, resolve, stamp —
  built directly on that input layer.

The record-worthy sentence: *before inputs, a gate could only ask "which?"; anything
else had to be smuggled through a free-text note.*

## How inputs are actually used

*Apollo snapshot, for `## Notes` only.* cld's tally over
`~/.sase/interaction_requests/` (2026-09-01 → 2026-12-05; recount before placing):

- **Plan Decisions are common**: since they shipped, 167 of 448 tale gates (37%) and
  156 of 229 epic gates (68%) carry decisions.
- **Humans do change them — epics far more than tales**: ~11% of human approving
  answers on decision-bearing tale gates moved at least one decision off its default;
  ~41% on epics. `%auto` answers never do, by construction.
- **Coder options are nearly unused**: in 645 answered tale gates, `coder_prompt` was
  set once; `coder_model` and `wait` never.

The honest punchline (cld): **the input that matters in practice is the one the agent
authors.** The planner's questions get answered — and on epics overridden two times
in five — while the reviewer-initiated knobs sit idle. The record may read better
leading with decisions and letting coder options be the second example.

## Draft material for the record

### Body draft

First person, ~210 words, assembled from cld's draft (strongest voice and payoff)
with cdx's commit-alone nuance and grk's triad close:

> [[plan_gates_have_five_outcomes|Plan gates have five outcomes]], but approving
> alone doesn't say which model should write the code, or how I settled the plan's
> open questions. Those aren't more branches. They're inputs.
>
> Every gate option is a command, and every command can declare a typed form —
> words, paths, numbers, enums, secrets, the same types my macros use. The query
> picks *which* commands run; the form says *how*. An answer is two things: the
> branch I pick and the values I fill in.
>
> On a plan gate, approve carries the coder options — model, extra instructions, a
> `%wait` — plus one field per Plan Decision: typed questions the planning agent
> wrote into the plan itself. I flip a decision, the value rides my approval, gets
> stamped into the plan, and the coder receives it as a *Reviewer decisions* block.
> Feedback carries the same values back to the replanner, as suggestions. Commit
> alone still launches nobody, whatever I typed in the form.
>
> If those were branches, three yes/no decisions would multiply every approval by
> eight. As inputs, the five outcomes stay five: inputs never change who runs next,
> only how they run. And my values never touch the command line — the command was
> hashed when the gate was created; what I type reaches it as JSON on stdin, checked
> against its schema before my answer is even accepted.
>
> Three homes, then: a different command is an option, a value for the same command
> is an input, and a look that must not answer — *Edit plan* — is an action.

### Suggested dated Notes bullets

- An answer is `selected_option_ids` + `option_inputs`; the receipt digests the
  values (`input_identity`), so the same branch with different values is a different
  answer. Five outcomes = five selection shapes, not five submissions.
- Inputs: `word`, `line`, `text`, `path`, `agent`, `int`, `bool`, `float`, `enum`
  (+ `required`/`default`/`secret`/`repeatable`) — the macro `InputType` system
  (everything but `code`), compiled to a Draft 2020-12 `input_schema`, the single
  enforcement layer.
- Values reach commands as stdin JSON, never argv; validated before acceptance;
  unanswerable gates fail at creation (`unanswerable_option`); `secret` values are
  `{"$redacted": true}` in `response.json` and the journal.
- Feedback is an input: injected iff the option's schema declares `feedback`;
  required on plan `feedback`, disabled on approve/commit/reject — extra coder
  instructions have their own field.
- Tale approve/commit admit `coder_prompt` → "Additional instructions",
  `coder_model` → `%model`, `wait` → `%wait`; only approve consumes them;
  commit-only drops them. Epic approve: `epic_launch_mode`, `wait`, `capacity`.
- Plan Decisions compile to `decision_<id>` on tale approve/commit/feedback (epic
  approve/feedback), never reject; never required; frozen at gate creation; stamped
  with `decided_by`/`decided_via`; conflicting values across ticked members fail as
  `decision_conflict` before anything runs; feedback carries them as provisional.
- Reserved decision ids are the option and input names (`approve`, `commit`,
  `coder_model`, …) plus the YAML 1.1 words: decisions share the input namespace, so
  they can never shadow a branch.
- Question gates are the extreme: query `submit`, the questions are the form.
  Custom follow-ups key the full compiled branch only (subset keys are reserved to
  plan kinds); `%auto` takes every default and never answers a custom gate.
- ACE's `c` **Custom Approval** modal is a form on a *plan* gate, not `kind: custom`.
- History: free-text smuggling until epic `sase-h7` (2026-08-07→11); Plan Decisions
  2026-10-08 (`ab48f1904e`).
- apollo snapshot (2026-09-01 → 12-05): decisions on 37% of tales, 68% of epics;
  human default-overrides ~11% tale / ~41% epic; coder options used once in 645
  answers.

### Optional neighbour notes

- On *Plan Gates Have Five Outcomes*: fix `accept` → `approve`, drop the claim's
  backticks, pick one noun (outcomes), and link forward: "each outcome also carries
  typed inputs — see the new record."
- On *A Gate Is an OR of ANDs*: one line — options can declare typed inputs; the
  query counts outcomes, inputs fill them in.
- On *Plans That Scale*: those `decisions:` become gate inputs; link here rather
  than restating the protocol (its live claim also truncates at "pla").
- Possible later record (cld): **actions** — *options answer, inputs configure,
  actions inform.* This record spends one sentence on actions; a dedicated record is
  out of scope.

## Accuracy traps for the eventual draft

Merged from all four; each verified this turn or in at least two reports:

| Tempting sentence | Why it's wrong | Say instead |
| --- | --- | --- |
| "Coder options are gate options." | They are inputs admitted on `approve`/`commit`; the query has four options. | "Coder options are inputs on approve." |
| "Decisions add outcomes/branches." | Routes key on selected ids; decisions are `decision_<id>` inputs. | "Decisions ride the branch; five outcomes stay five." |
| "My values are passed as arguments." | argv is fixed and hashed; values are JSON on stdin. | "Values reach the command on stdin." |
| "Reject records my decisions." | Reject declares no inputs at all. | "Approve, commit, and feedback carry decisions." |
| "Feedback with changed decisions approves them." | They ride as provisional suggestions for the replanner. | "Feedback sends my choices back as suggestions." |
| "I write the decisions." | The planner authors the questions, frozen at gate creation; the reviewer answers. | "The planner asks; I answer." |
| "Typing a model selects a coder." | Fields configure selected work; commit-only drops the coder fields. | "Commit alone still launches nobody." |
| "Extra instructions go in the feedback note." | Feedback is disabled on approve/commit; `coder_prompt` is its own input. | "Extra coder instructions have their own field." |
| "The Custom Approval modal is a custom gate." | It is a form on the plan gate; the kind stays `plan`. | "Press `c` to fill coder options on this plan gate." |
| "A question gate's choices are OR branches." | The query is `submit`; the choices are inputs on it. | "One command; the questions are the form." |
| "%auto picks the best decisions." | It submits nothing; every input takes its default; only plan/epic-plan/question kinds auto-resolve. | "%auto takes every default." |
| "Any value works; bad ones fail later." | Validated before acceptance; refused values leave the gate pending. | "A bad value is refused before anything runs." |
| "The default fills itself in (it's JSON Schema)." | JSON Schema `default` annotates; SASE explicitly resolves decision defaults. | "SASE resolves omitted decisions to their defaults." |
| "Approval proves execution finished." | The receipt lands before execution publishes. | "Accepted is not completed." |

## Disagreements the lead resolved

1. **Title and slot** — adjudicated grk's *The Answer Carries Inputs*, last slot
   (see [Walk placement](#walk-placement-is-the-one-real-disagreement)); mus's title
   rejected on the "options" collision all three others flag; cdx converged on the
   same claim language independently, which settled the framing.
2. **"Inputs on the approve option"** (cld's bottom-line shorthand) vs
   [the precise table](#which-input-rides-which-option): decisions ride tale approve,
   commit, *and* feedback — never reject — and coder fields are *admitted* on commit
   but *consumed* only by approve. The precise version goes in the record's
   supporting text; the shorthand is fine in a slogan.
3. **Which figure leads.** grk's three-homes tree carries the abstraction the record
   teaches, so it leads; cld's data-flow figure answers the separate question "what
   does one answer carry?" and sits with the worked plan section. Both carried; both
   re-reviewed against code this turn.
4. **"Arguments" vs "inputs".** cld's own open question, grk's recommendation, and
   mus's trap table agree: *inputs* is the durable word; "arguments" only as a gloss
   with the stdin disclaimer attached ([three names to defuse](#three-names-to-defuse)).
5. **Shared vs per-option submission.** grk described shared `input_data` as a live
   mechanism; cdx and mus call it legacy. The code marks it "the legacy shared-value
   contract" (lead-verified), with per-option `option_inputs` as the current path and
   `conflicting_input` when both are supplied. Consolidated accordingly.
6. **Lead with decisions or coder options?** [cld's usage data](#how-inputs-are-actually-used)
   (coder options used once in three months; epic decisions overridden 41% of the
   time) argues decisions are the living example. Kept both, decisions carrying the
   stamp/handoff payoff — final order left to Bryan
   ([open questions](#open-questions-for-bryan)).

## Open questions for Bryan

1. **Walk slot:** keep the capstone slot (*The Answer Carries Inputs*, last), or
   rename to *Plan Inputs Ride the Answer* to sit directly after *Plan Gates Have
   Five Outcomes*? (See [walk placement](#walk-placement-is-the-one-real-disagreement).)
2. **Lead example:** decisions first (the input agents actually author and humans
   actually override) with coder options second, or the request's order (coder
   options first)?
3. **The secret/TOTP example:** the most vivid proof of why stdin-not-argv matters,
   but the PyPI gates it comes from are still pending on apollo. One clause, or cut?
4. **Question gates:** one sentence as the "form without a query" extreme
   (recommended), or leave them out entirely?

## Sources and provenance

**Date:** 2026-12-05 · **Lead:** consolidation of four independent reports
(`gate_answers_carry_inputs__{cdx,cld,grk,mus}.md`, all in this directory) plus the
lead's own verification pass against sase `master` at
`05cb9970cff43782b557c3c6381e401bf8ab212a` (the SHA all four pinned; lead confirmed
the workspace checkout matches).

**The request as the lead restated it:**

> **Research query:** Help write yet another record for the `sase_blog_zettel` album's
> Gates section, one that builds on the last two (*A Gate Is an OR of ANDs*,
> *Plan Gates Have Five Outcomes*) by explaining how custom gate options work — e.g.
> coder options or Decisions on plans — abstractly and in the simplest terms possible,
> but NOT simpler. Context:
> `research:202612/plan_gates_in_gate_algebra/plan_gates_in_gate_algebra.md`.

- **The four swarm reports**, each with its own source ledger: cdx adds the
  normalization probes (default-identity digest, decision-conflict, build/notify
  per-option values), the JSON Schema default/annotation distinction, and the
  sase-core memory-decision resolver boundary; cld adds the apollo usage tally, the
  live `response.json` and `sase gate show` evidence, the kind survey, and the
  bespoke-modals→`sase-h7`→Plan Decisions archaeology; grk adds the custom
  branch-key probes, the question-gate extreme, the three-homes figure, and the
  "three customs" collision table; mus adds the fail-closed creation analysis, the
  field-type compilation table, and the shared-field collection detail.
- **Lead verification this turn** (read or grepped at the pinned SHA, not taken from
  the reports): `plan_gate.py: _plan_input_schema` / `_decision_options_for_input`
  (per-option field table, shared-payload comment, feedback required/disabled);
  `notification_gates/executor_inputs.py` (per-option `option_inputs`, legacy
  `input_data`, `conflicting_input`, `$redacted`);
  `notification_gates/decision.py` (`input_identity` digest before receipt);
  `notification_gates/feedback_input.py` (inject-iff-declared rule);
  `notification_gates/model_inputs.py` + `macro/models.py` (nine types = macro
  `InputType` minus `code`); `notification_gates/model_turn.py`
  (`SUBSET_BRANCH_GATE_KINDS = {plan, epic_plan}`, `invalid_shell` on unknown branch
  keys); `kind_validation/custom.py` (`unanswerable_option`);
  `autonomy/record.py: _GATE_STANDARD_REQUESTS` (plan/epic_plan/question only);
  `docs/reference/work-units/plan-format.md` (reserved decision ids, YAML 1.1
  words). Live album requeried via `bob query`: 68 zettels, four gate records, the
  five-outcomes claim still spelling `accept` with backticks.
- **Shared input**, read through `sase artifact read`:
  `research:202612/plan_gates_in_gate_algebra/plan_gates_in_gate_algebra.md` (the
  five-outcomes consolidation this record builds on, including its parked "typed
  inputs riding the branch" sentence and its accuracy traps).
- **Audited memory:** `roster:decisions` re-read this turn — no decision strand
  governs the gate-input layer; `decisions:gates-never-block` (partly superseded by
  `decisions:handoffs-end-through-host-completion`) governs the never-blocks
  neighbour's territory only.
- **Figures**, both carried with `/mermaid_diagrams` loaded, re-reviewed as PNGs and
  re-traced to code this turn: `where_does_the_question_live__grk.{mmd,svg,png}`
  (713.1 × 562 px, fit 91.5%) and
  `gate_option_inputs_record__cld_figure.{mmd,svg,png}` (633.7 × 1068 px, fit
  83.6%), both in this directory.
