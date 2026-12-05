# Gate inputs: what an answer carries besides its branch (cld)

> **Research query:** Help write another `sase_blog_zettel` record in the 🚦 Gates
> section that builds on the last two (*A Gate Is an OR of ANDs* and *Plan Gates Have
> Five Outcomes*) by explaining how custom gate options work — e.g. the coder options or
> the decisions on plans — abstractly and in the simplest terms possible, but not
> simpler. Context: `research:202612/plan_gates_in_gate_algebra/plan_gates_in_gate_algebra.md`.

**Date:** 2026-12-05 · **Researcher:** cld · **Pinned:** sase `master` at `05cb9970cf`;
live bundles under `~/.sase/interaction_requests/` on apollo.

## Bottom line

The thing Bryan is calling "custom gate options" is what the code calls **inputs**: typed
values a reviewer fills in *alongside* the branch they pick. The coder options (TUI key
`c`) and the Plan Decisions panel are both just inputs on the plan gate's `approve`
option. That gives the record one clean idea to teach:

> **The query picks *which* commands run. Inputs say *how*.**
> An answer is a selection plus values — and the values never change the outcome count.

**Recommended record** (title dry-run verified to sort directly after *Plan Gates Have
Five Outcomes*, see [placement](#where-the-record-sits)):

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "Plan Gates Take Arguments"
status: seed
section: gate
claim: "The query picks which commands run; typed inputs tell them how. Coder options and plan decisions are inputs riding the chosen branch, so a plan gate still has exactly five outcomes."
```

31 words (album median ~28; the four existing gate claims run 22–26), no backticks or
`|` (both render badly in the `[!records]` callout). Create it with:

```bash
bob records new sase_blog_zettel 'Plan Gates Take Arguments' \
  -s status=seed -s section=gate \
  -s 'claim=The query picks which commands run; typed inputs tell them how. Coder options and plan decisions are inputs riding the chosen branch, so a plan gate still has exactly five outcomes.'
```

**The mental model, in five steps** (each verified in code, below):

1. **An option is a command with a form.** Each gate option may declare typed input
   fields (`word`, `line`, `text`, `path`, `agent`, `int`, `bool`, `float`, `enum`, plus
   `required` / `default` / `secret` / `repeatable`). An answer = *which options* (the
   query) + *what values* (the forms).
2. **Inputs never change the route; they configure it.** A gate turn keys its follow-up
   on the selected option ids only. So the five plan outcomes stay five no matter how
   many decisions a plan carries — inputs multiply the *concrete* answers, not the
   *outcomes*.
3. **Values travel on stdin, never in argv.** The command was hashed when the gate was
   created; the reviewer's values arrive as JSON on stdin, validated against the
   option's schema *before* the answer is even accepted. It is a **prepared statement,
   not string concatenation**.
4. **Results carry values forward.** A command prints result JSON; that (not the raw
   input) is what reaches the next turn. The plan's approve command echoes the coder
   model, extra instructions, wait, and decision answers, which the host turns into the
   coder's `%model`, `%wait`, "Additional instructions", and a Reviewer decisions block.
   Secrets go in but are redacted on the way out.
5. **Plan Decisions are agent-authored inputs.** The *planning agent* writes typed
   questions into the plan's `decisions:` frontmatter; the gate compiles each into a
   `decision_<id>` input; the reviewer answers; the host stamps the answer into the plan
   and hands it to the coder. The agent asks structured questions through the artifact
   it wants approved.

The slogan that extends the algebra record's: **OR is a button, AND is a checkbox, an
input is a form field — and only the buttons and checkboxes pick who runs next.**

## The one-figure version

**Reader question:** What does one plan-gate answer carry to the coder?

![What does one plan-gate answer carry to the coder?](gate_option_inputs_record__cld_figure.png)

*Figure: a tale approval is two things — the selection (approve + commit) picks which
commands run, and the values (coder model, extra instructions, wait, decision answers)
say how. Values that do not fit the option's schema are refused and the gate stays
pending; accepted values reach the fixed, hashed command only as JSON on stdin, come
back in its result JSON, and the host turns them into a stamped plan and the coder's
prompt.*

Source: `gate_option_inputs_record__cld_figure.mmd` beside this report; mermaid-cli
12.0.0 with the PDF-mirroring config; measured 633.7 × 1068 px, fit 83.6%. Every node
traces to code: validation-before-acceptance (`notification_gates/decision.py:
accept_gate_decision`), the approve command (`_plan_gate_command.py:
execute_plan_gate_command`), the echoed result (`plan_gate.py: _plan_result_schema`),
the stamp (`plan_gate_decisions.recover_plan_stamp_from_response`, docs "Archive
fields"), and the successor prompt (`axe/run_agent_exec_plan_accept.py:
prepare_accepted_plan_successor`, lines ~588–628).

## Terminology trap: "option" is already taken

In the algebra records, an **option** is an atom of the query — `approve`, `commit`,
`reject`, `feedback`. The TUI's **"Coder options"** footer hint (key `c`, the
`ApproveOptionsModal`) is *not* more of those atoms; it edits three **inputs** on the
`approve` option. If the new record calls coder options or decisions "options", a reader
who just learned the algebra will try to place them in the query and get a wrong count.

Recommendation: say **inputs** (the code's word, also used by macros) and use
**arguments** only as the plain-English gloss, immediately followed by "on stdin, never
on the command line" — because "arguments" otherwise suggests argv, which is exactly
what the design forbids.

Two smaller naming nits on the existing record *Plan Gates Have Five Outcomes*: its
claim spells the option `accept`, but the option id (and `sase gate answer -o approve`)
is **`approve`**; and it calls the five "answers" while the title says "outcomes". The
new record should pick one spelling — `approve` — and one noun for the five (outcomes)
so "inputs never add outcomes" reads cleanly.

## The verified model

### An answer is a selection plus values — literally

The executor and receipt treat the values as part of the answer's identity, not as
decoration:

- `accept_gate_decision` resolves the selection, resolves one input value **per
  selected option**, injects feedback, checks bounds, and validates every value against
  that option's `input_schema` — all **before** writing the acceptance receipt
  (`notification_gates/decision.py` ~L176–192).
- The receipt stores `input_identity`, a digest of `{option_id: value}` for the
  selection (`decision.py` ~L194). An identical resubmission replays; the same branch
  with *different values* is a conflicting answer and is rejected.
- The write-once `response.json` records `selected_option_ids` **and**
  `option_inputs`. A real tale approval from apollo (trimmed; two of its four
  decisions shown):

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

`GateOption` (`notification_gates/model_options.py`) carries `input_schema` — a JSON
Schema (Draft 2020-12) that is "the single enforcement layer". Authors reach it two ways:

| Layer | Who uses it | What it is |
| --- | --- | --- |
| `inputs:` | custom gates (`sase gate create`, `/sase_gate`), triage/snooze/stale-cleanup | Closed, declarative field list; compiles to `input_schema` at creation (`model_inputs.py: compile_gate_input_schema`) |
| raw `input_schema` | built-ins like plan, epic, question, sudo | Hand-written schema; the plan gate's coder fields and `decision_<id>` properties live here (`plan_gate.py: _plan_input_schema`) |

Declaring both is an error unless they are identical; declaring neither means "this
command takes no input" (`additionalProperties: false`), not "anything goes".

The field types are **the same type system as macro inputs**: `GateInputField.type` is
`sase.macro.models.InputType`. Commit `8e52e46386` added `enum` to that shared
vocabulary explicitly "so both gates and xprompts speak one type system". (Gates accept
every macro input type except `code`.) That is a nice cross-link into the 📜 macros
section: a gate option's form is spelled exactly like a macro's inputs.

Field rules worth one clause each in the record's Notes:

| Field property | Effect |
| --- | --- |
| `required` | listed in the compiled schema's `required` |
| `default` | pre-filled; validated at creation against the field's own type, so an unsubmittable default is a creation error |
| `secret` | reaches stdin unredacted; written to `response.json` and the journal as `{"$redacted": true}`; any result string containing the secret is replaced whole |
| `repeatable` | wraps the type in a JSON array |
| `enum` + `choices` | strings or `{value, label}` |

### Feedback is just another input

The reviewer's free-text note is injected as `input.feedback` for a selected option
**iff that option's schema declares a `feedback` property** (`feedback_input.py`, one
rule for every surface since `e184090563`). A custom option whose feedback mode is not
`disabled` gets a `feedback` property compiled in automatically
(`compile_gate_input_schema`). The plan's `feedback` option *requires* it
(`minLength: 1`); `approve`/`commit`/`reject` disable it — which is why extra coder
instructions need their own input (`coder_prompt`) instead of "approve plus a note".

### Values go on stdin, never into argv

Every option command is an argv array, hashed into the bundle at creation, executed
without a shell after its hash is re-verified. The reviewer's values arrive as canonical
JSON on stdin. The gate-input epic's plan states the non-goal bluntly: "User input never
flows into `argv`… Stdin JSON is the channel. Do not add an 'extra args' box."

The simplest correct analogy for an engineering audience is a **prepared statement**:
the SQL text (argv) is fixed and reviewed; the parameters (inputs) are bound separately
and type-checked; so no value can change what the statement *is*. That is what makes a
gate safe for dangerous commands even when the reviewer is typing into it.

### The gate fails closed at both ends

- **At creation:** SASE builds the richest value any surface could submit (defaults +
  feedback when allowed) and checks the schema accepts it; a gate nobody could answer
  fails `sase gate create` with `unanswerable_option` instead of dying on first submit.
  Values are bounded: 64 KiB canonical JSON, depth 16, 128 properties, 512 array items.
- **At answer time:** a value that fails its schema is refused before acceptance, the
  failure is recorded in the bundle's error log, and the gate stays pending.

### AND members each get their own values

Submission is per option (`option_inputs`), so in `(approve AND commit)` each ticked
member receives its own JSON object. When two selected members declare the same field
compatibly, the TUI collects it once ("also sent to …"). For Plan Decisions the values
must agree across ticked members, or the answer fails as `decision_conflict` before any
receipt or command. (Legacy: the plan schema still lets `commit` *accept* the coder
fields "even though only approve consumes them" — a leftover from the older
one-shared-value contract.)

### Every surface fills the same form

TUI: a generic input panel (`i`, or automatically when a selection needs input) for
custom gates; host-specific collectors for plan gates (`c` coder options, the Decisions
panel). Telegram: step flow / decision keyboard. Mobile: `option_inputs` on the bridge.
CLI: `sase gate answer --set field=value` (typed by its declaration),
`--option-input opt=@file.json`, or legacy `--input`. `sase gate show` prints each
option's declared input fields, so an author can check the form they wrote.

### Defaults are what a rule would say

`%auto` answers through the same executor with no hand-typed values, so every input
takes its default — for plans, "auto-approved: every decision takes its default" is
printed at propose time. Only plan, epic plan, and question kinds can auto-resolve;
custom gates always wait for a human.

## The plan gate's inputs, worked

`sase gate show` on a real tale gate (apollo, 2026-12-05; decision text trimmed):

```text
Query: (approve AND commit) OR reject OR feedback
Decisions
☑️ restore_october_task  Also restore the Oct 23 highlight task … as an open task?
☑️ notify_on_quarantine  Send a desktop notification when a conflict still falls back …?
⬜ copy_on_auto_merge    Also write a _conflicts/ copy … when a conflict is auto-merged?
☑️ memory_obsidian_conflicts  Update obsidian.md's Conflicts bullet …?   🧠 corrects note
Decision
  🚀 approve — Launch coder agent
      input: raw schema: coder_model, coder_prompt, wait
  💾 commit — Commit plan file to the plans sidecar
      input: raw schema: coder_model, coder_prompt, wait
  ❌ reject — Reject
  💬 feedback — Send Feedback · feedback required
      input: raw schema: feedback* (* required)
```

(`show` prints the decisions in their own **Decisions** section and hides the
`decision_*` properties from each option's schema line — `cli_show.py`,
`hide_decision_schema`; the TUI likewise treats the `decision_` prefix as
host-collected, `HOST_COLLECTED_PROPERTIES`.)

### Which input rides which option

Verified in `plan_gate.py: _plan_input_schema` and `_decision_options_for_input`:

| Option | Tale inputs | Epic inputs |
| --- | --- | --- |
| `approve` | `coder_prompt`, `coder_model`, `wait`, `decision_<id>`… | `epic_launch_mode` (`launch`/`detached`/`skip`), `wait`, `capacity`, `decision_<id>`… |
| `commit` | same as approve (only approve consumes the coder fields) | — (no commit option) |
| `reject` | **none** | **none** |
| `feedback` | `feedback` (required), `decision_<id>`… | `feedback` (required), `decision_<id>`… |

Reject carries nothing because a rejected plan has nothing left to configure. Feedback
carries decision values, but only as **provisional** suggestions for the replanner, with
an explicit reminder that provisional memory choices are not authorization.

### Coder options are prompt directives the reviewer fills in

The three tale coder fields map one-to-one onto the coder's successor prompt
(`prepare_accepted_plan_successor`):

| Input | Becomes in the coder's prompt |
| --- | --- |
| `coder_model` | the model prefix (`%model:`) — otherwise the follow-up model is derived from the tale |
| `coder_prompt` | an `Additional instructions:` paragraph after "Implement it now." |
| `wait` | a `%wait` directive (agents, beads, hoods, turn targets) |

So "coder options" are the reviewer's chance to write the first line of the next
agent's prompt — the same `%model` / `%wait` vocabulary as the 📜 macros section, filled
in at the gate instead of the composer.

### Plan Decisions: questions the agent writes, answers the reviewer gives

The full round trip (plan-format docs + `notification-gates.md#plan-decisions`, verified
in `plan_gate.py`, `sdd/plan_decisions_wire.py`, `_plan_gate_command.py`,
`axe/run_agent_exec_plan_accept.py`):

1. **The planner asks.** Up to five decisions in `decisions:` frontmatter, each with an
   `ask` and a `default`; no `choices` = a toggle, 2–5 `choices` = a choice; optional
   `why`; a memory decision is a toggle naming memory selectors.
2. **The gate compiles.** Gate build freezes the definitions (into `payload.decisions`
   and `<plan>.plan-decisions.json`) and compiles each to a `decision_<id>` input —
   toggles to `{"type": "boolean"}`, choices to `{"enum": [keys]}` — on tale
   approve/commit/feedback (epic approve/feedback). Never required; omitted = effective
   default.
3. **The reviewer answers** in the Decisions panel, Telegram's keyboard, or
   `sase gate answer --set decision_<id>=…` (the gateless `sase plan approve -D id=value`
   takes the same values). Submissions carry
   the displayed review revision; a stale one fails before any side effect.
4. **The command echoes.** Approve and commit results must include a `decisions`
   object with the resolved values (`_plan_result_schema`).
5. **The host stamps** each `decisions.<id>.answer` plus `decided_by` (reviewer / agent
   / auto) and `decided_via` (tui / telegram / mobile / cli) into the durable plan.
6. **The coder reads** a host-written *Reviewer decisions* block — literal text; macros
   and file refs inside an `ask` are never expanded.

Two guardrails that show this is "not simpler" than it looks:

- **One namespace.** Decision ids may not be `approve`, `commit`, `reject`, `feedback`,
  `coder_prompt`, `coder_model`, `wait`, `epic_launch_mode`, or `capacity` — options,
  inputs, and decisions share one key space, so a decision can never shadow a branch.
- **Frozen questions.** *Edit plan* can change prose while the gate is pending, but any
  change under `decisions:` is refused; changing the *questions* needs feedback or a new
  proposal. An agent also cannot switch a memory decision on unless its effective
  default is already true (`memory_decision_requires_human`).

## Why inputs are not branches (the design rule)

The algebra record's companion rule was *"mandatory work belongs inside an option; only
optional work becomes a checkbox."* This record adds the third rung:

| Construct | Use it when | Plan example |
| --- | --- | --- |
| **OR** branch | the outcomes are mutually exclusive and route differently | approve… vs reject vs feedback |
| **AND** member | a step is optional and combinable on one way out | commit alongside approve |
| **input** | it changes *how* a chosen step runs, not *which* steps run or who runs next | coder model, extra instructions, wait, decision answers |

Two arguments for the rule, both easy to state in the record:

- **Combinatorics.** Three yes/no decisions as branches would multiply every approving
  answer by eight; a free-text `coder_prompt` as branches is impossible. As inputs, the
  menu stays at five and the form absorbs the variety.
- **Routing.** The follow-up policy keys on selected option ids
  (`gate_turn/followup_policy.py`), so anything that should pick *who runs next* must be
  an option; anything that only tunes *how they run* should be an input. The coder's
  model is the clean example: it configures the next agent without changing that the
  next agent is a coder.

Honest edge case: the epic's `epic_launch_mode: skip` is an input that suppresses the
epic launch. It does not contradict the rule — epic approval has no follow-up *route*
(`prompt: None`); the launch is a host side effect — but it shows the line is a design
choice, not a law of nature.

## One algebra, many forms

Inputs are not a plan-gate curiosity. In the apollo bundle store (snapshot 2026-12-05,
~2,500 bundles), every kind present except `launch` declares non-feedback inputs
(`hitl`, `flag_triage`, and `plugins_required` have no retained bundles there):

| Kind | Query | Inputs (beyond feedback) | Bundles |
| --- | --- | --- | ---: |
| `task_triage` | `launch OR close OR snooze` | `snooze.duration` (line) | 1,338 |
| `plan` | `(approve AND commit) OR reject OR feedback` | coder fields; `decision_*` on 167 | 655 |
| `epic_plan` | `approve OR reject OR feedback` | launch mode, wait, capacity; `decision_*` on 156 | 323 |
| `bead_stale_cleanup` | `close` | up to **50** `bead_N` enums (close/keep, default close) | 68 |
| `question` | `submit` | `answers`, `global_note` | 51 |
| `sudo` | `approve OR deny` | `command_ids`, `receipt` | 50 |
| `bead_snooze` | `close OR ready OR snooze` | `snooze.duration` | 21 |
| `custom` | anything | declared on 5 of 21 | 21 |

Two shapes stand out for the record:

- **`bead_stale_cleanup` is a one-option gate whose entire decision lives in its form**:
  query `close`, one enum per stale bead ("Close selected"). Like `question` (`submit`
  + a form), it shows the extreme end of the ladder — the query degenerates to one
  button and the inputs carry everything.
- **Custom gates use inputs for things an agent must not hold.** Real examples on
  apollo: `delete OR reject` for deleting old `sase-core-rs` releases on PyPI declares a
  required **secret** TOTP (`word`) and password (`line`) on `delete`;
  `(invite_colton AND invite_derrick) OR hold` puts a required `username` input on one
  AND member; `unarchive OR skip` puts the same `notification_seen` enum
  (yes/no/unsure) on *both* branches, so an observation rides whichever way out is
  chosen — exactly the Plan Decisions pattern, hand-written. (The three PyPI gates are
  still pending, so redaction there is attested by code and docs, not by a live
  response.)

## History: bespoke modals and smuggled strings became one form

This mirrors the "six buttons became one query" story of the plan-gate record:

- **From the start**, every option had an `input_schema` and the executor piped one
  JSON value to stdin. The prior research's finding: "the transport … already exists
  and is sound; the collection layer does not exist."
- **2026-03-31** (`30bee2b882`): the plan gate got its bespoke "approve with options"
  modal — today's coder options.
- **Until 2026-08-07**, the TUI hardcoded `{}` for custom gates, so a custom gate that
  declared required input was accepted and then **permanently unanswerable**, silently.
  Kinds that needed a value bought it with a bespoke modal (plan, question's 654-line
  form, HITL), invented an option whose only job was carrying a string (launch), or
  **smuggled structured data through the free-text note and re-parsed it** (snooze,
  triage). Three surfaces disagreed on whether the note reached the command at all.
- **2026-08-07 → 08-11, epic `sase-h7`** (12 phases): one feedback-to-input rule
  (`e184090563`); declarative per-option `inputs:` and per-option submission, with
  `enum` added to the shared macro type system (`8e52e46386`); fail-closed
  answerability at creation; repeatable non-terminal actions (*Edit plan*); generic TUI
  input panel (`76ac5bbc61`, 08-18); mobile/Telegram/CLI collection; "retire free-text
  smuggling from snooze, triage, and launch".
- **2026-10-08** (`ab48f1904e`): Plan Decisions — compile, resolve, freeze, and stamp
  decisions in the plan gate — built directly on that input layer.

The record-worthy sentence: *before inputs, a gate could only ask "which?"; anything
else had to be smuggled through a free-text note.*

## How inputs are actually used (apollo snapshot, for `## Notes` only)

Counted from `request.json` / `response.json` under `~/.sase/interaction_requests/`
(bundles retained 2026-09-01 → 2026-12-05). Recount before placing.

- **Plan Decisions are common.** Since they shipped (2026-10-08): 167 of 448 tale gates
  (37%) and 156 of 229 epic gates (68%) carry decisions. Tale: 94 with one decision, 38
  two, 27 three, 5 four, 3 five; 200 choices vs 86 toggles. Epic: 295 toggles vs 119
  choices.
- **Humans do change them — epics far more than tales.** Of 103 human approving answers
  on tale gates with decisions, 11 (~11%) set at least one decision away from its
  authored default; on epics, 42 of 103 (~41%). `%auto` answers (59 tale, 50 epic)
  never do, by construction.
- **Coder options are nearly unused.** In 645 answered tale gates: `coder_prompt` set
  once; `coder_model` and `wait` never. (Plausible reason: the follow-up model is
  already derived from the tale's `size`/`model` frontmatter, so the override is rarely
  needed.)

The honest punchline: **the input that matters in practice is the one the agent
authors.** The planner's questions get answered — and on epics, overridden two times in
five — while the reviewer-initiated knobs sit idle.

## Draft material for the record

### Claim and title alternates

| Title | Claim | Slot (dry-run) | Trade-off |
| --- | --- | --- | --- |
| **Plan Gates Take Arguments** (recommended) | as above | 4th: right after *Plan Gates Have Five Outcomes* | Parallels the previous title; builds on it in walk order; title is plan-scoped though the mechanism is universal (the body's custom-gate line fixes that). |
| *Gate Options Take Arguments* | "Every gate option is a command with a typed form. The query picks which commands run; the form's values reach them as JSON on stdin, never as command-line arguments." | 3rd: before the plan records | Most general; but its plan examples would appear before the reader has seen the plan query. |
| *The Query Says What, Inputs Say How* | "A gate answer is a branch plus values. Typed inputs — a coder's model, a plan's decisions, a one-time code — configure the chosen commands without ever changing who runs next." | last, after *Plan Mode is a Gate* | Most slogan-like; separates the record from the plan pair by the slogan record. |

### Body draft (first person, ~230 words)

> [[sase_blog_zettel/plan_gates_have_five_outcomes|Plan gates have five outcomes]], but
> "approve" alone doesn't say which model should write the code, or how I settled the
> plan's open questions. Those aren't more branches. They're inputs.
>
> Every gate option is a command, and every command can declare a typed form — words,
> paths, numbers, enums, secrets, the same types my macros use. The query picks *which*
> commands run; the form says *how*. An answer is two things: the branch I pick and the
> values I fill in.
>
> On a plan gate, approve carries the coder options — model, extra instructions, a
> `%wait` — plus one field per Plan Decision: typed questions the planning agent wrote
> into the plan's frontmatter. I flip a decision, the value rides my approval, gets
> stamped into the plan, and the coder receives it as a *Reviewer decisions* block.
> Feedback carries the same values back to the replanner, as suggestions.
>
> If those were branches, three yes/no decisions would multiply every approval by
> eight. As inputs, the five outcomes stay five: inputs never change who runs next, only
> how they run.
>
> And the values never touch the command line. The command was hashed when the gate was
> created; my values reach it as JSON on stdin, checked against its schema before my
> answer is even accepted. It's a prepared statement, not string concatenation — which
> is how a gate can ask me for a PyPI one-time code without that code ever landing in
> the agent's context.

### Suggested dated Notes bullets

- An answer is `selected_option_ids` + `option_inputs`; the decision receipt digests the
  values (`input_identity`), so the same branch with different values is a different
  answer.
- Inputs: `word`, `line`, `text`, `path`, `agent`, `int`, `bool`, `float`, `enum`
  (+ `required`, `default`, `secret`, `repeatable`) — the macro input type system
  (`InputType`), compiled to a JSON Schema `input_schema`, the single enforcement layer.
- Values reach commands as stdin JSON, never argv; validated before acceptance;
  unanswerable gates fail at creation (`unanswerable_option`).
- Feedback is an input: injected iff the option's schema declares `feedback`.
- Tale approve inputs: `coder_prompt` → "Additional instructions", `coder_model` →
  `%model`, `wait` → `%wait`. Epic approve: `epic_launch_mode`, `wait`, `capacity`.
- Plan Decisions compile to `decision_<id>` on approve/commit/feedback (epic
  approve/feedback), never reject; frozen at gate creation; stamped with
  `decided_by`/`decided_via`; conflicting values across ticked members fail before
  anything runs.
- `secret` inputs are redacted in `response.json` and the journal; echoed secrets are
  scrubbed from results.
- History: bespoke modals + free-text smuggling until epic `sase-h7` (2026-08-07→11,
  `8e52e46386`); Plan Decisions 2026-10-08 (`ab48f1904e`).
- apollo snapshot (2026-10-08 → 12-05): decisions on 37% of tales, 68% of epics; humans
  overrode a default on ~11% of tale and ~41% of epic approvals; coder options used
  once in 645 tale answers.

### Optional neighbour notes

- On *Plan Gates Have Five Outcomes*: fix `accept` → `approve`, and link forward: "each
  outcome also carries typed inputs — see *Plan Gates Take Arguments*."
- On *A Gate Is an OR of ANDs*: one line — "options can declare typed inputs; the query
  counts outcomes, inputs fill them in."
- A possible later record, out of scope here: **actions** (*Edit plan*, a diff, a
  probe) — repeatable, never answer. The three-word taxonomy if it is ever wanted:
  *options answer, inputs configure, actions inform.*

## Accuracy traps for the draft

| Tempting sentence | Why it's wrong | Say instead |
| --- | --- | --- |
| "Coder options are gate options." | They are inputs on the `approve` option; the query has four options. | "Coder options are inputs on approve." |
| "Decisions add outcomes / branches." | Route keys are selected ids only; decisions are `decision_<id>` inputs. | "Decisions ride the branch; five outcomes stay five." |
| "My values are passed to the command as arguments." | argv is fixed and hashed; values are JSON on stdin. | "Values reach the command on stdin." |
| "Reject records my decisions." | Reject declares no decision fields. | "Approve, commit, and feedback carry decisions." |
| "Feedback with changed decisions approves them." | They are provisional for the replanner. | "Feedback sends my choices back as suggestions." |
| "I write the decisions." | The planning agent authors the questions; the reviewer answers; definitions are frozen at gate creation. | "The planner asks; I answer." |
| "The next agent sees everything I typed." | The next turn sees command results and the stamped plan; secrets are redacted. | "Results carry values forward; secrets don't." |
| "%auto picks the best decisions." | It submits nothing, so every input takes its default. | "%auto takes every default." |
| "Any value works; bad ones fail later." | Validated before acceptance; refused values leave the gate pending. | "A bad value is refused before anything runs." |
| "Extra instructions go in the feedback note." | Feedback is disabled on approve/commit; `coder_prompt` is its own input. | "Extra coder instructions have their own field." |

## Open questions for Bryan

1. **Title scope and slot.** *Plan Gates Take Arguments* (4th, right after the record it
   builds on) vs *Gate Options Take Arguments* (3rd, generic) vs *The Query Says What,
   Inputs Say How* (last). All three were dry-run with `bob records new -d`.
2. **"Arguments" or "inputs"?** "Arguments" is the simplest word but evokes argv, which
   the record must then immediately disclaim. "Plan Gates Take Inputs" is more literal
   and less memorable.
3. **Lead with decisions, not coder options?** Coder options were used once in three
   months; decisions are on most epics and overridden 41% of the time. The record may
   read better with decisions first and coder options as the second example.
4. **Include the secret/TOTP example?** It is the most vivid proof of why stdin-not-argv
   matters, but those PyPI gates are still pending on apollo.

## Sources and provenance

- **Code (sase `05cb9970cf`, this workspace):**
  `src/sase/notification_gates/model_inputs.py` (field vocabulary, compile, default
  checks), `model_options.py` (`GateOption`, single enforcement layer),
  `decision.py: accept_gate_decision` (validation before receipt, `input_identity`),
  `executor.py: execute_gate_selection` (docstring; decision normalization before
  acceptance), `executor_inputs.py` (per-option resolution, secret redaction),
  `feedback_input.py`; `src/sase/plan_gate.py` (`_plan_gate_option`,
  `_plan_input_schema`, `_plan_result_schema`, decision compilation call),
  `src/sase/_plan_gate_command.py: execute_plan_gate_command`,
  `src/sase/_plan_gate_metadata.py` (query, labels), `_plan_gate_envelope.py:
  translate_plan_gate_response`, `src/sase/sdd/plan_decisions_wire.py:
  compile_input_properties`, `src/sase/sdd/plan_decision_handoff.py:
  coder_decisions_block`, `src/sase/axe/run_agent_exec_plan_accept.py:
  prepare_accepted_plan_successor`, `src/sase/gate_turn/followup_prompt.py` (results to
  the next turn), `src/sase/ace/tui/modals/plan_approval_gate_data.py`
  (`HOST_COLLECTED_PROPERTIES`), `plan_approval_footer.py` (`c` = Coder options),
  `src/sase/macro/models.py: InputType`.
- **Docs:** `docs/reference/automation/notification-gates.md` (#gate-inputs,
  #plan-decisions, #gate-actions), `docs/reference/automation/notification-cli.md`,
  `docs/reference/work-units/plan-format.md#plan-decisions`,
  `src/sase/macros/skills/sase_gate.md` ("Declare Inputs And Actions").
- **History:** `git log` on the files above; `sase bead read sase-h7` (epic, 12 phases,
  closed 2026-08-11); `sase artifact read plan:202608/gate_input_collection.md`; prior
  research `research:202608/gate_input_collection/gate_input_collection.md`.
- **Live data (read-only, apollo 2026-12-05):** Python tallies over
  `~/.sase/interaction_requests/*/*/request.json|response.json`; `sase gate show -k plan
  -i 00608afb-67aa-47f5-ad00-e9ac92643949`.
- **Album:** `~/bob/sase_blog_zettel.md` and the four `section: gate` records; walk
  slots verified with `bob records new sase_blog_zettel '<title>' -d`.
- **Shared input:** `research:202612/plan_gates_in_gate_algebra/plan_gates_in_gate_algebra.md`
  and `research:202612/gate_algebra_record/gate_algebra_record.md` (terminology and
  the five-outcomes model this record extends).
- **Audited memory:** `roster:decisions` — no decision governs gate inputs;
  `decisions:gates-never-block` covers the lifecycle neighbour only.
  `glossary:gate`, `glossary:gate_turn`.
- **Figure:** `gate_option_inputs_record__cld_figure.{mmd,svg,png}` (mermaid-cli 12.0.0,
  PDF-mirroring config; 633.7 × 1068 px, fit 83.6%; two revision rounds).
