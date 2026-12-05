# Custom gate options — consolidated research (mus)

> **Research query:** Help write yet another `sase_blog_zettel` album record in the
> "Gates" section, building on the last two records, that explains how **custom gate
> options** work — e.g. coder options or Decisions on plans — abstractly, as simply
> as possible but no simpler.

## Bottom line

Mint **one** new seed record. The first two gate-algebra records established the
*shape* (`A Gate Is an OR of ANDs`) and the *worked example* (this morning's
`Plan Gates Have Five Outcomes`: `(accept AND commit) OR reject OR feedback`, five
answers). The missing third piece is the **third axis**: a gate option is not just a
button — it is a **command with blanks**, and the blanks are typed inputs the
reviewer fills in. The query picks *which* commands run; inputs say *how each one
runs*.

**Recommended record:**

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "Custom Gates Take Options, Not Just Answers"
status: seed
section: gate
claim: "A gate option is a command with blanks: the query picks which commands run, typed inputs say how. Each selected option gets its own values, fed to its command as JSON."
```

The claim is 31 words (album median ~28; the two live gate claims are 23 and 26 —
this one earns its extra clause the way the five-answers claim earned its routing
clause: the payoff *is* the routing of values). It has no backticks and no `|`
(both render badly in the `[!records]` callout). Create it with `bob records new`
or `@sase_blog_zettel/` capture; never hand-write the walk line. Title sorts third
in the section (`C` after the two `A Gate…` records, before the two `Plan…`
records), so the section reads shape → lifecycle → **options** → worked plan
example → instance slogan. That order is deliberate: the reader learns *inputs*
before meeting the plan gate's coder fields and Decisions as instances of them.

**The mental model the record teaches** (every clause verified against the
workspace checkout this turn — see [the verified model](#the-verified-model)):

1. **An option is a command with blanks.** Each option carries an `argv` command
   (hashed at creation) plus a declaration of what input that command needs.
2. **The query picks which commands run; inputs say how.** OR/AND selects a
   non-empty subset of exactly one branch; every selected option then receives
   its *own* JSON value on stdin.
3. **There are two ways to declare the blanks, and one enforcement layer.**
   Authors write either `inputs` (a closed vocabulary of 9 field types) or a raw
   `input_schema`; both compile to a single JSON Schema the executor validates
   against. Declaring both is an error unless they agree exactly.
4. **Reviewer text never touches the command line.** Input arrives as stdin JSON,
   never templated into `argv` — that is what keeps the hashed-command trust
   model intact. There is no "extra args" escape hatch.
5. **Plan Decisions and coder fields are instances, not exceptions.** `coder_prompt`
   / `coder_model` are ordinary typed inputs riding the tale approve branch;
   Plan Decisions are frozen `decision_<id>` inputs compiled from the plan's
   `decisions:` frontmatter. Nothing about them is special-case UI — they ride
   the same per-option submission path every custom gate uses.

## The Gates section today and the hole this record fills

The album now holds 68 zettels with **four** `section: gate` records (walk is
`walk_by: section`, then title order — no order field):

| Existing record | Sentence it owns | What it leaves open |
| --- | --- | --- |
| `a_gate_is_an_or_of_ands` | The shape: OR names ways out, AND names independently selectable commands; answer a non-empty subset of one branch in order. | Says options carry commands but never what a command *needs*. |
| `a_gate_never_blocks_an_agent` | The lifecycle: the host owns the wait. | Says nothing about what is decided or filled in. |
| `plan_gates_have_five_outcomes` | The worked plan example: `(accept AND commit) OR reject OR feedback`, five answers. | Names coder/decision behavior only by implication; never defines inputs. |
| `plan_mode_is_a_gate` | Plan mode is one *instance* of the primitive. | Names the primitive, not its parameterization. |

The missing record is the **parameterization card**: what an option needs, how the
reviewer supplies it, and where each value goes. It turns the plan gate's
"coder options" and "Decisions" from mysteries into instances ("oh — those are
just inputs on the approve option").

**Scope hygiene** (so five records don't repeat each other):

- Cite the algebra card for the query grammar and the Σ formula; don't re-derive.
- Cite the five-outcomes record for the tale/epic queries and route table; use
  them only as *examples* of inputs here.
- Don't talk about turns, blocking, or runner slots — the never-blocks card owns
  the lifecycle (governing decision `decisions:gates-never-block`; roster
  re-read this turn — it governs that neighbour's territory, not this claim).
- Leave the plan-file schema and `decisions:` authoring to *Plans That Scale*
  (🎨 Artifacts); mention Decisions only as "frozen typed inputs riding the
  branch."

## The verified model

Every load-bearing claim below was checked two ways this turn: read in source,
then confirmed by a second route (executed probe or the user-facing reference,
`docs/reference/automation/notification-gates.md`).

**Options are commands.** Each `GateOption` carries an argv command (`shell=False`),
hashed into the bundle at creation and fed reviewer values as JSON on stdin
(`src/sase/notification_gates/model_options.py`; docs: "the bytes the reviewer
reviews are the bytes that run"). Every command resource must start with a `#!`
interpreter line or be a native executable, else `sase gate create` rejects it
with `invalid_command`.

**The query is flat.** Grammar (`src/sase/notification_gates/query.py`):

```text
query  := branch ( OR branch )*
branch := option ( AND option )* | "(" option ( AND option )* ")"
```

`AND` binds tighter than `OR`; parentheses may make one AND branch explicit but
may not nest or contain OR; every option id appears exactly once. Executed probe
this turn (via `src/`, `parse_gate_query`):

```text
'(approve AND commit) OR reject OR feedback' (('approve', 'commit'), ('reject',), ('feedback',))
'approve OR reject OR feedback' (('approve',), ('reject',), ('feedback',))
'(restart AND verify) OR reject' (('restart', 'verify'),)
```

**Answering = a non-empty subset of exactly one branch** (`selection.py`:
`empty_selection`, `selection_crosses_branches`). AND members are checkboxes
(`default_selected: true` unless the option says otherwise); distinct answers =
Σ(2^|branch| − 1) — four for `(restart AND verify) OR reject`, five for the tale
plan query.

**Inputs: two authoring shapes, one enforcement layer.** An option declares what
its command needs under `inputs` — a closed vocabulary that compiles into the
option's `input_schema` at creation — or as a raw `input_schema`. The executor
validates the submitted value against the compiled schema, so a reader that
knows nothing about `inputs` still enforces correctly. `inputs` and raw
`input_schema` are mutually exclusive per option unless the raw schema exactly
equals what `inputs` would compile to. Declaring neither means "takes no input"
(`{"type": "object", "additionalProperties": false}`); only an explicit
`"input_schema": {}` is permissive. Every schema is pinned to Draft 2020-12.

The nine `inputs` field types (`model_inputs.py`, docs "Gate inputs" table):

| `type` | Compiles to |
| --- | --- |
| `word` | Non-empty string, no whitespace |
| `line` | String, no newlines |
| `text` | Any string |
| `path` | Non-empty single-line string |
| `agent` | Same as `word` |
| `int` | Integer |
| `bool` | Boolean |
| `float` | Number |
| `enum` | One of a declared non-empty `choices` list |

Each field has `id` (`^[a-z][a-z0-9_]*$`), `label`, `type`; optional `required`,
`default` (validated against its own fragment at creation — a default no client
could submit is a creation error), `choices`, `placeholder`, `help`,
`secret: true`, `repeatable: true` (wraps the fragment in an array). `secret`
reaches the command's stdin unredacted but is stored in `response.json` and the
journal as `{"$redacted": true}` — including inside echoed command results.

**Submission is per option** (`executor_inputs.py: resolve_option_inputs`).
Surfaces submit `option_inputs`, a mapping of selected option id to that
option's own JSON value; a two-member AND branch hands each member a different
value without either schema tolerating the other's fields. The legacy
shared-value contract (`input_data`, one value for every selected option) still
works for old bundles; supplying both is a `conflicting_input` error.
`response.json` always records `option_inputs`. When two selected AND options
declare the same field id compatibly, the TUI collects it once (rendered in the
first option's section, annotated `also sent to …`) but still delivers it under
every declaring option; an incompatible duplicate blocks submit.

**Feedback is one rule everywhere.** The reviewer's note is injected as
`input.feedback` for a selected option **iff that option's effective
`input_schema` declares a `feedback` property** — an option with no `feedback`
property is left alone. The same rule runs in the shared executor for sase's
TUI, mobile, Telegram, and `sase gate answer` alike. (Plan `feedback` options
use feedback mode `required`; everything else on a plan gate is `disabled`.)

**Unanswerable gates fail at creation, not at first answer**
(`kind_validation/custom.py: validate_custom_spec`). SASE builds the richest
value a client could submit and validates it against the option's own schema:
for `inputs` options, defaults plus `feedback` when allowed; for raw-schema
options, one representative value per declared `properties` entry (reviewers
type into a YAML editor). A `required` name nothing renders a control for —
absent from `properties`, or `feedback` on a `feedback: disabled` option —
fails `sase gate create` with `unanswerable_option` naming the property.

**The plan gate's "coder options" are ordinary inputs.** Executed probe this
turn (`plan_gate.py: _plan_input_schema`):

- tale `approve` / `commit` accept exactly `coder_prompt`, `coder_model`, `wait`
  (both AND members admit the coder fields even though only `approve` consumes
  them — same stdin goes to every selected option);
- epic `approve` accepts `epic_launch_mode`, `wait`, `capacity`;
- `feedback` requires `feedback` (plus `decision_*` only when the plan declares
  Decisions).

**Plan Decisions are frozen inputs riding the branch** (docs "Plan Decisions";
`plan_gate.py`). A tale/epic plan may declare typed Decisions in `decisions:`
frontmatter; the gate build freezes them into `payload.decisions` and compiles
`decision_<id>` raw properties onto tale `approve`/`commit`/`feedback` (epic:
`approve`/`feedback`). Toggles compile to `{"type": "boolean"}`, choices to
`{"enum": [...]}`; never required; `additionalProperties` stays `false`.
Disagreeing `decision_*` values across ticked AND members fail as
`decision_conflict` before any receipt or command. Approval stamps the resolved
answers plus reviewer provenance into the durable plan; feedback carries changed
values to the next planner as *provisional* choices. In-gate edits may change
prose but never anything under `decisions:` (digest-compared; refused with the
Decisions-panel message).

**Actions, answers, and inputs are three different things** (docs "Gate
actions"). An action (declared in the request's `operations` array) is a control
the reviewer may run any number of times that **never answers the gate** —
`edit_file` (opens `$EDITOR`; plan gates use `edit_target: "origin"`, and while
an unaccepted origin edit exists every submit control is disabled, reject
included) or `run_command` (shows output; may rewrite only listed `targets`).
The query decides *whether/what*; inputs say *how*; actions let the reviewer
*iterate toward* the decision. The record needs one sentence for this triad or
readers will file *Edit plan* under "a sixth answer."

**Turn routing rides on top, unchanged.** A custom handoff passes `--turn` to
`sase gate create`; `--next` supplies the default answered-branch prompt, with
`--next-fork` / `--next-model` / `--next-output` controlling context, model,
and output channels. Selected option ids joined with `+` in query order form
the answered branch key; `timeout`/`stopped`/`failed`/`lost` never inherit the
answered default — they launch only when explicitly configured. Custom gates
route per whole branch: only `plan`/`epic_plan` kinds get AND-subset route keys
(`SUBSET_BRANCH_GATE_KINDS`, `model_turn.py:35`).

## Draft material for the record

### Claim-field alternates

| Alternate | Trade-off |
| --- | --- |
| Title *A Gate Option Is a Command With Blanks*, claim "An option pairs one hashed command with the typed blanks it needs. The query picks which commands run; each selected option's own JSON answers how." | Sharpest abstraction, but "blanks" twice; title sorts first in the section, ahead of the shape card — wrong slot for a third record. |
| Title *Options Say How, the Query Says Which*, claim "OR and AND pick which commands run; typed inputs say how each runs. A custom gate is a menu of commands with blanks the reviewer fills in." | Slogan-like and symmetric; "menu" slightly undersells the command-backed trust model. |
| Title *Plan Decisions Are Just Gate Inputs*, claim "Coder fields and plan Decisions ride the approve option like any custom input: each selected option gets its own JSON, validated against its own schema." | Leads with the familiar instance instead of the abstraction — good second paragraph, weak record claim (over-specific, and the record must cover custom gates generally). |

Recommended title stays *Custom Gates Take Options, Not Just Answers*: it names
the audience (custom-gate authors), the surprise (options carry inputs), and
sorts third.

### Body draft

First person, assembled for Bryan's voice:

> A gate is an OR of ANDs — but each option is more than a button. It's a
> command with blanks.
>
> The query picks which commands run: `(restart AND verify) OR reject`. The
> blanks say how each one runs: which environment, how many seconds to wait,
> whose token. I fill them in when I answer, and each selected option gets its
> own values — approve and commit can each carry different ones — fed to its
> command as JSON. My words never touch the command line, so the bytes I
> reviewed are the bytes that run.
>
> The plan gate works the same way. Its "coder options" are just inputs riding
> the approve branch: extra instructions, a model override. Its Decisions are
> frozen inputs compiled from the plan itself — I can override them per answer,
> but I can't change what they are without changing the plan. Approval stamps
> my answers into the plan; feedback carries them to the replanner as
> provisional.
>
> Three things, three jobs: the query decides what runs, inputs say how, and
> actions — Edit plan, dry runs — let me iterate without answering anything.

### Suggested dated Notes bullets

- An option = one hashed argv command + `input_schema`; stdin JSON, never argv
  (`model_options.py`; docs "Gate inputs").
- `inputs` (9 types: word/line/text/path/agent/int/bool/float/enum) compiles to
  `input_schema`; raw schema is the escape hatch; both declared = error unless
  identical; neither = takes-no-input; `{}` = permissive.
- Per-option submission: `option_inputs` maps option id → own JSON value;
  shared `input_data` is legacy; both = `conflicting_input`.
- Same field id on two AND members: collected once, delivered to both;
  incompatible duplicate blocks submit.
- Feedback arrives as `input.feedback` iff the schema declares it; plan
  feedback is `required`, everything else on a plan gate is `disabled`.
- Creation-time `unanswerable_option` names the required property no surface
  could fill; `secret: true` redacts to `{"$redacted": true}` in audit data.
- Tale approve/commit take `coder_prompt`, `coder_model`, `wait`; epic approve
  takes `epic_launch_mode`, `wait`, `capacity` (executed probe this turn).
- Decisions freeze into `payload.decisions`, compile to `decision_<id>` on
  approve/commit/feedback; conflicts fail before any receipt; approval stamps,
  feedback carries provisional.
- Query decides what, inputs say how, actions iterate without answering;
  custom gates route per whole branch (subset keys reserved to plan kinds).

## Accuracy traps for the eventual draft

| Tempting sentence | Why it's wrong | Say instead |
| --- | --- | --- |
| "Inputs are extra buttons." | Inputs never answer; only branch selection answers. | "Inputs ride the branch you pick." |
| "The gate passes my text as arguments." | Reviewer values are never templated into argv; stdin JSON only. | "Each command reads its own JSON on stdin." |
| "Approve and commit share one form." | Per-option submission gives each its own value. | "Each selected option gets its own values." |
| "Coder options are plan-specific magic." | They are ordinary typed inputs on the approve option. | "Coder fields ride approve like any input." |
| "Decisions are extra options." | They are frozen `decision_*` inputs on existing options. | "Decisions ride the branch you pick." |
| "Feedback is a note field on every gate." | It arrives iff the option's schema declares `feedback`. | "Feedback reaches the command only where declared." |
| "Actions answer the gate." | Actions never write `response.json`. | "Actions iterate; only the query answers." |
| "Custom gates get subset routing." | Subset route keys are reserved to `plan`/`epic_plan`. | "Custom gates route per whole branch." |
| "Approval means it ran." | The receipt lands before execution publishes; archives can fail after acceptance. | "Accepted is not completed." |

## Open questions for Bryan

1. **Title slot check:** *Custom Gates Take Options, Not Just Answers* sorts
   third (after the two `A Gate…` records, before the two `Plan…` records).
   If you want the options card *after* the plan worked-example instead, the
   fallback title is *Options Say How, the Query Says Which* (sorts last) —
   say the word and the draft re-slots with no content change.
2. **Figure:** the record could reuse the plan `option_inputs` flow (one
   selection → two different JSON values → two commands) as its figure, or ship
   text-only like the five-outcomes record did. One figure recommended; none is
   defensible.
3. **Depth on secrets:** the `secret: true` redaction path (stdin unredacted,
   audit redacted, echoed-result scrubbing) is the record's best
   trust-model payoff, but it may belong to a later security-adjacent record.
   Default here: one clause, no more.
