# A new 🚦 Gates record: "A Gate Is an OR of ANDs"

> **Research query:** The Gates section of `~/bob/sase_blog_zettel.md` has only two
> records. What new record would explain what a gate *is*, in the abstract, building on
> the idea that a gate is a set of commands joined by AND and OR? It should show the
> full power of gates as simply as possible, but not more simply than is true.
>
> Researcher: cld (one of four). Date: 2026-12-05. Evidence comes from sase `master` at
> `25d7ede23f`, the bob-cli record-note glossary, the album and its two existing gate
> records, and the gate bundles stored on apollo.

## Bottom line

**Title:** `A Gate Is an OR of ANDs` · **section:** `gate` · **status:** `seed`

**Claim (recommended, two sentences, about 450 characters):**

```text
Every gate is one line of logic over pre-written commands, like (restart AND verify) OR reject: OR is a choice I make between branches, and AND lets me tick which of a branch's commands run, in order, stopping at the first failure. Whatever happens, whether I pick a branch or nobody answers in time, also decides which agent, if any, runs next, and SASE's plan approvals, sudo requests, questions, and bead triage are all just different one-line queries.
```

**One-sentence fallback** (meets the 🌱 Seed bar on its own):

```text
A gate is an OR of ANDs over pre-written commands: I pick one branch, tick any of its commands, and they run in order, stop at the first failure, and decide which agent, if any, runs next.
```

Your AND/OR instinct is the right abstraction, and it matches the real implementation
closely. The gate query language really is a flat OR of ANDs, and its parser calls itself
"deliberately flat." One half of the intuition needs a correction before it goes in the
blog:

- **AND behaves like the shell's `&&`.** The ticked commands run one at a time in query
  order, and the first failure stops the rest.
- **OR does *not* behave like the shell's `||`.** In a gate, OR is a choice a human
  makes *before anything runs*. It is never a fallback after a failure: a failed command
  does not fall through to the next branch. It stops and waits for me to resume,
  restart, or cancel.
- **AND does not mean "all of them."** Every member of an AND branch is a checkbox
  that starts ticked by default and can be unticked.

The shortest accurate mental model is **OR is a button, AND is a checkbox, and the
button you press also picks the next agent.**

## What the record has to be

From bob-cli's `glossary:record-note` and `glossary:album-note` strands and the album
note itself:

- A record is a durable note in the album's folder (`~/bob/sase_blog_zettel/<stem>.md`)
  with `type: "[[record]]"` and `parent: "[[sase_blog_zettel]]"`. Its schema fields hold
  facts, and its dated `## Notes` bullets hold observations (`dated_notes: true`).
  Create it with `bob records new` or `@sase_blog_zettel/` capture. Don't hand-write the
  walk line, because album sync owns it.
- The album's contract is *"Topic-sized pieces of my SASE posts, one claim per record,
  in my own voice."* `claim` and `section` are required, and `claim` is an index facet:
  it is the blurb readers see in the `[!records]` callout (`Title — 🌱 Seed · <claim>`).
- **Formatting hygiene:** the recommended claim has no backticks and no `|`. Both render
  badly in the callout (the Alternations claim needs `\|`). Parentheses render fine.

## Where it sits in the Gates section

`walk_by: section`, then title order. Today the 🚦 Gates walk is:

1. *A Gate Never Blocks an Agent*: the host owns the wait, so no live model or runner
   slot is held hostage.
2. *Plan Mode is a Gate*: plan mode is one instance of a deeper primitive.

The title **"A Gate Is an OR of ANDs" sorts first** ("A Gate I…" before "A Gate N…").
The section would then read **what a gate is → how it waits → its most famous
instance**. The two titles also pair nicely: *A Gate Is…* / *A Gate Never…*.

To keep the three records from repeating each other:

- **Don't restate "durable, command-backed … until a human or rule answers".** *Plan
  Mode is a Gate* already uses that phrase for the primitive. This record is the
  primitive's *shape*: the query, the selection, the execution order, and the routing.
- **Don't talk about blocking, turns, or runner slots.** That belongs to *A Gate Never
  Blocks an Agent*.
- **Use a non-plan example query in the claim.** I recommend `(restart AND verify) OR
  reject`, the canonical example in the `/sase_gate` skill. It explains itself, and it
  leaves the plan query `(approve AND commit) OR reject OR feedback` as the reveal for
  *Plan Mode is a Gate* (see [suggested edits](#optional-edits-to-neighbouring-records)).
- **Optional cross-link:** *Finalizers* (🔁 section) calls finalizers a "choose your own
  adventure" of valid doors for the *agent*. A gate is the same idea for the *human*. That
  makes a good `## Notes` bullet, but keep it out of the claim.

## The model, verified

Six facts make up the whole abstraction, and each one is checked against code. The first
four are the "AND/OR" story. The last two are what make it more than a confirm dialog.

### 1. Options are commands

Each option is an argv command stored in the gate's bundle. It has a `#!` script or a
native executable, runs without a shell, reads JSON on stdin, and must print exactly one
JSON value that satisfies its `result_schema`. The request and its command resources are
hashed at creation. Reviewer-supplied values go in through validated stdin JSON and are
never templated into `argv`, so the bytes I review are the bytes that run
(`docs/reference/automation/notification-gates.md`, "Gate inputs").

### 2. The query is a flat OR of ANDs

```text
query  := branch ( OR branch )*
branch := option ( AND option )* | "(" option ( AND option )* ")"
```

- `AND` binds tighter than `OR`. Parentheses may only make an AND branch explicit. They
  can't nest or contain `OR` (`src/sase/notification_gates/query.py:1-10`).
- **Every option id appears exactly once** (`query.py`, `_parse_option`). The branches
  therefore *partition* the options, so the query is a disjunctive normal form with no
  repeated literals.
- The parser canonicalizes input: `a AND b OR c` becomes `(a AND b) OR c`.

### 3. Answering is "one branch, any non-empty subset of it"

A valid answer is a non-empty subset of **exactly one** branch. A selection that spans
two branches fails with `selection_crosses_branches`
(`src/sase/notification_gates/selection.py`, `resolve_selection`). AND members default to
ticked (`default_selected: true`), and each one can be unticked
(`src/sase/macros/skills/sase_gate.md:40`).

The number of distinct answers is therefore **Σ (2^|branch| − 1)**:

| Query | Answers |
|---|---|
| `approve OR deny` (sudo) | 2 |
| `(restart AND verify) OR reject` | 3 + 1 = 4 |
| `(approve AND commit) OR reject OR feedback` (tale plan) | 3 + 1 + 1 = 5 |
| a five-step AND branch `OR reject` (a real custom gate of mine) | 31 + 1 = 32 |

### 4. Execution: AND is `&&` over the ticked subset

The selected ids are normalized to query order. The executor then runs them **one at a
time**, and **the first failure stops the rest**. A command fails if it exits non-zero
(`attempts.py:192`) or if its output doesn't match the result schema. The executor
docstring says: *"An AND branch runs its commands one at a time, and a later member may
fail after earlier members already took effect"* (`executor.py:133`). Each step is
journaled, and the reviewer then chooses **resume** (skip the commands that already
finished), **restart** (rerun the whole branch), or **cancel**. Because restart is always
available, AND-branch commands must be idempotent (`executor.py:145`).

### 5. Routing: the outcome picks the next agent

A gate with a `turn` block keys its follow-up by the selected ids joined with `+` in
query order. Three reserved keys cover the cases where no branch was selected:
`timeout`, `stopped`, and `failed` (`lost` counts as `failed`)
(`src/sase/gate_turn/followup_policy.py:65-130`). Each key can set its own prompt, model,
fork mode, status label, and colour, or `prompt: null` for no follow-up.

There is one deliberate asymmetry. **Answered outcomes inherit the default `next`
policy, but unanswered outcomes never do.** In the code's words, "a gate that nobody
answered never silently spawns an agent."

The tale plan gate is the fullest example. It declares **eight routes**: five answers and
three non-answers (`src/sase/plan_gate_turn/create.py:57-71`):

| Route key | Status | Next |
|---|---|---|
| `approve+commit` | TALE APPROVED | coder agent ("Implement the approved plan.") |
| `approve` | PLAN APPROVED | coder agent |
| `commit` | PLAN COMMITTED | none (plan saved to the plans sidecar) |
| `reject` | PLAN REJECTED | none |
| `feedback` | FEEDBACK | replanner ("Revise the plan using the reviewer feedback.") |
| `timeout` / `stopped` / `failed` | TIMED OUT / CANCELLED / FAILED | none |

Only `plan` and `epic_plan` gates may key routes by a *partial* AND subset
(`model_turn.py:34-35`, `SUBSET_BRANCH_GATE_KINDS`). A custom gate routes per whole
branch, and a partial selection falls back to the default `next`.

### 6. Anyone (or anything) can answer, and the result is the same

The TUI, Telegram, mobile, and `sase gate answer` all answer the same bundle through one
executor. A `%auto` policy resolves a gate by calling the *same*
`execute_gate_selection` with `source="auto_resolution"`
(`service_creation.py:465-505`). "Manual and automatic selections use the same hash,
input, result, and write-once response validation" (gate reference doc). The evaluator
can be me or a rule; the gate doesn't care which.

### The extras (real power, but keep them out of the claim)

- **Inputs:** typed form fields (`word`, `int`, `enum`, `path`, `secret`, …) are compiled
  into each option's input schema, which makes an option a parameterized command.
- **Feedback:** `disabled` / `optional` / `required` per option. An AND selection takes
  the strictest mode among its members.
- **Actions:** repeatable commands that **never answer** the gate, such as a diff view, a
  status probe, or the plan gate's *Edit plan* (`_plan_gate_metadata.py:21-37`). They are
  how I *decide*; options are how I *answer*.
- **Timeout:** `gate_timeout_seconds`. Expiry is a route like any other.

## Where the AND/OR intuition is exactly right, and where it would mislead

| If a reader assumes… | Actually… | Why it matters for the record |
|---|---|---|
| AND = a sequence of commands | ✅ Yes: query order, one at a time, first failure stops the rest | This is the `&&` half of your idea; say it plainly |
| AND = all of them must run | ❌ Any non-empty subset; members are checkboxes, ticked by default | "tick" is the right verb |
| OR = the shell's `\|\|` fallback | ❌ OR is an exclusive human choice made *before* anything runs; failure goes to resume/restart/cancel, not to the next branch | Most important correction; "a choice I make" in the claim handles it |
| Queries nest arbitrarily | ❌ Exactly two levels, each option once. `a AND (b OR c)` can't be written without splitting `a` into two options | "simple, not simpler": flatness is a design choice (`query.py:1`) |
| A gate is just its commands | ❌ It is also a router: every outcome, including no answer, picks the next agent (or none) | This is what turns a confirm dialog into agent control flow |
| Actions are options | ❌ Actions are repeatable and never answer | Keep out of the claim; good `## Notes` bullet |

## The shell picture (for `## Draft`)

If the blog wants one code block, this one is accurate. It is the tale plan gate written
as a `case` statement whose input is me:

```sh
case "$(ask_me '(approve AND commit) OR reject OR feedback')" in
  approve+commit) approve && commit; next coder ;;
  approve)        approve;           next coder ;;
  commit)         commit ;;                      # plan saved, no agent
  reject)         reject ;;
  feedback)       feedback;          next replanner ;;
  timeout|stopped|failed) ;;                     # nobody answered: nothing launches
esac
```

The `&&` is real execution semantics. The `case` is the OR. `next` is the gate turn's
follow-up. Nothing else is needed to explain the core.

![What does one gate query decide?](gate_or_of_ands_record__cld_figure.png)

*Figure: one query does two jobs. The OR branch I press, and which AND members I tick,
decide both which commands run (in order, stopping at the first failure) and which
agent, if any, runs next. Source: `gate_or_of_ands_record__cld_figure.mmd`, rendered
with mermaid-cli 12.0.0 at 759 × 636 px (86% PDF fit).*

## Every gate in SASE is a one-line query

This table is the proof behind the claim's last clause. Every built-in front door
validates a fixed query (`src/sase/notification_gates/kind_validation/*.py`,
`src/sase/bead/_*_gate_spec.py`, `src/sase/plugins/_required_gate_spec.py`):

| Gate kind (front door) | Query | Count on apollo, 2026-12-05 |
|---|---|---|
| `bead_stale_cleanup` (AXE job) | `close` (one button: an acknowledgement) | 68 |
| `question` (`sase questions`) | `submit` (one option, plus a typed form) | 51 |
| `sudo` (`sase sudo request`) | `approve OR deny` | 50 |
| `launch` (`sase launch request`) | `approve OR reject` | 1 |
| `plugins_required` (AXE job) | `install OR dismiss` | — |
| `task_triage` (AXE job) | `launch OR close OR snooze` | 1,339 |
| `bead_snooze` (AXE job) | `close OR ready OR snooze` | 21 |
| `flag_triage` (AXE job) | `remove OR extend OR keep OR close` | — |
| `epic_plan` (`sase plan propose`) | `approve OR reject OR feedback` | 323 |
| `plan` (tale, `sase plan propose`) | `(approve AND commit) OR reject OR feedback` | 655 |
| `custom` (`sase gate create`) | anything | 21 |

About 2,500 gate bundles exist on apollo alone. The counts are a dated snapshot of
`~/.sase/interaction_requests/<kind>/`; put them in `## Notes`, not in the claim.

My own custom gates (names generalized where they named people) show the AND branch
doing real work:

- `(athena AND mac) OR reject`: deploy to each machine I tick.
- `(merge_listen AND merge_artifacts) OR defer`: merge either repo, or both.
- `(invite_<a> AND invite_<b>) OR hold`: one checkbox per person.
- a five-step rename-and-release pipeline `OR reject`: tick the steps, and they run as
  an `&&` chain.
- `delete OR already_deleted OR reject` and `granted OR still_failing`: three-way and
  "tell me what happened" menus that still run a command on every answer.

Five of the 21 custom gates use an AND branch.

### The power ladder: simplest to fullest

This makes a good spine for `## Draft`:

1. **`close`**: one option is a gate too, here an acknowledgement.
2. **`approve OR deny`**: the yes/no that most harnesses stop at.
3. **`launch OR close OR snooze`**: a menu.
4. **`submit` + typed inputs**: a question is a one-option gate with a form.
5. **`(approve AND commit) OR reject OR feedback`** with an Edit action, typed plan
   decisions, `%auto`, and eight routes: plan mode, fully loaded.
6. **`(athena AND mac) OR reject`**: anything I or an agent invents on the fly with
   `/sase_gate`.

## A bit of history worth a dated note

Until **2026-07-17**, a gate had a list of **choices** (one terminal decision) plus
optional **extras** ("independently selectable add-on commands"). Epic `sase-6p`'s
`789cbfe5d7 feat(notification-gates)!: add option-query gate contract` replaced both
with the query. A choice became a singleton OR branch, and extras became AND members.
The commit message reads: "Execute selected options in query order." It is a nice
example of two special cases collapsing into two operators. It also shows the
abstraction was *earned*, not designed up front: the AND/OR framing in your request is
the framing the code converged on.

## Alternatives considered

| # | Title / claim | Verdict |
|---|---|---|
| **A** | *A Gate Is an OR of ANDs*: the recommended claim above | **Recommend.** Sorts first in the walk, defines the primitive, uses your AND/OR framing exactly, and corrects the `\|\|` trap inside the claim ("a choice I make"). |
| B | *OR Is a Button, AND Is a Checkbox*: "Every gate (plan approval, sudo, a question, my own deploy check) is one flat query over pre-written commands, and the branch I press decides both what runs and which agent comes next." | Strongest **hook**, the most "in my own voice." But it loses the execution order and fail-fast semantics, and the title sorts after "A Gate…" (fine, just not first). Good line to reuse in `## Draft`. |
| C | *A Gate Is a Case Statement I Evaluate*: "A gate is a shell case statement whose input is me: each branch runs its commands with &&, and each outcome, even silence, chooses the next agent." | Accurate and memorable for programmers, but it drops AND-as-checkbox and is a bit too clever for a section opener. Keep the code block for `## Draft`. |
| D | *Gates Are Agent Control Flow*: "Gates are the human-evaluated if-statements of agent control flow: …" | It overlaps *Agent Control Flow* (📜 section) and leans on that record's wording. Better as a cross-link note. |
| E | A claim that counts kinds or bundles ("ten built-in gate kinds, 2,500 gates on apollo…") | Counts go stale. Use dated `## Notes` instead. |

## Suggested seed `## Notes` bullets

Each bullet is dated per the album's `dated_notes: true`. Wording is a starting point.

- **2026-12-05**: Grammar: `query := branch (OR branch)*`, `branch := option (AND
  option)*`, with no nesting and each option exactly once. The parser calls it
  "deliberately flat" (`notification_gates/query.py`).
- **2026-12-05**: An answer is any non-empty subset of one branch, which gives
  Σ(2^|branch|−1) answers. The tale plan gate has 5 answers plus timeout, stopped, and
  failed, for 8 routes, each with its own status and next agent.
- **2026-12-05**: AND executes like `&&`: query order, one at a time, stopping at the
  first failure, then resume, restart, or cancel. Commands must be idempotent because
  restart is always offered.
- **2026-12-05**: OR is *not* `||`. Failure never falls through to another branch.
- **2026-12-05**: Unanswered outcomes never inherit the default follow-up: "a gate that
  nobody answered never silently spawns an agent."
- **2026-12-05**: `%auto` answers through the same executor as a human (`source:
  auto_resolution`). The gate doesn't care who evaluates it.
- **2026-12-05**: Actions (e.g. *Edit plan*, a status probe) are repeatable and never
  answer. They help me decide; options answer.
- **2026-12-05**: Snapshot of apollo: about 2,500 gate bundles: task_triage 1,339 · plan
  655 · epic_plan 323 · bead_stale_cleanup 68 · question 51 · sudo 50 · custom 21 ·
  bead_snooze 21 · launch 1.
- **2026-12-05**: History: on 2026-07-17 (`789cbfe5d7`, epic sase-6p), "choices +
  extras" collapsed into the option query.
- **2026-12-05**: Sibling idea: *Finalizers* give the agent a menu of valid doors, and
  gates give me one.

## Optional edits to neighbouring records

These are suggestions only; I did not change any vault file.

- **Plan Mode is a Gate**: add a note that plan mode is literally the query
  `(approve AND commit) OR reject OR feedback` plus an *Edit plan* action. That makes it
  the concrete payoff of this record's abstraction, so the two records link in both
  directions.
- **A Gate Never Blocks an Agent**: no change needed. With the new record first, that
  claim reads as "and here is how the wait is owned."

## For contrast: what other human-in-the-loop systems offer

These points are general knowledge and were *not* re-verified for this report. Treat them
as leads for the Draft, not as facts to publish.

- Claude Code's tool-permission prompt is effectively a three-way OR (*yes*, *yes and
  don't ask again*, *no, and tell Claude what to do differently*). It is ephemeral and
  lives inside one process, with no AND and no routing.
- GitHub Actions environment reviewers approve or reject a pending deployment job: one
  `approve OR reject` per job.
- LangGraph's `interrupt()` pauses a graph and resumes with an arbitrary value. The
  "menu" and the routing live in the graph code rather than in a declared, reviewable
  query.

The SASE-specific combination to highlight: a **declared** menu, made of **pre-written,
hashed commands**, with **checkbox composition**, **fail-fast ordering**, and
**per-outcome routing to the next agent**, answerable from any surface or by a rule.

## Verified facts the recommendation rests on

| Fact | Source |
|---|---|
| Flat grammar, AND tighter than OR, no nesting, each option once | `src/sase/notification_gates/query.py:1-10`, `_parse_option` |
| Answer = non-empty subset of exactly one branch, normalized to query order | `src/sase/notification_gates/selection.py` (`resolve_selection`) |
| AND members run one at a time, first failure stops, resume/restart, idempotency | `src/sase/notification_gates/executor.py:133-145`, loop at `executor.py:415`; `attempts.py:192` |
| Feedback mode across an AND selection = strictest | `selection.py` (`normalize_feedback`) |
| Route key = selected ids joined by `+`; reserved `timeout`/`stopped`/`failed`; unanswered never inherits | `src/sase/gate_turn/followup_policy.py:65-130`; `notification_gates/model_turn.py:34-35` |
| Subset route keys only for `plan`/`epic_plan` | `model_turn.py:35`, `_valid_branch_keys` |
| Tale plan gate's 8 routes and their next prompts | `src/sase/plan_gate_turn/create.py:57-71`, `_coder_branch`, `_feedback_branch` |
| Plan queries and *Edit plan* action | `src/sase/_plan_gate_metadata.py:21-44` |
| Fixed queries for every built-in kind | `notification_gates/kind_validation/{plan,launch,sudo,question}.py`; `bead/_task_gate_spec.py`, `_snooze_gate_spec.py`, `_flag_gate_spec.py`, `_stale_cleanup_gate_spec.py`; `plugins/_required_gate_spec.py` |
| `%auto` uses the same executor | `notification_gates/service_creation.py:465-505` |
| Surfaces, fast acceptance, failure recovery, actions | `docs/reference/automation/notification-gates.md`; `src/sase/macros/skills/sase_gate.md` |
| Query contract introduced 2026-07-17, replacing choices + extras | commits `789cbfe5d7`, `e3a1b4a8a5` |
| Gate counts and custom query shapes | `~/.sase/interaction_requests/*/` on apollo, read 2026-12-05 |
| Gate vocabulary (gate, gate turn, settlement states) | `sase memory read glossary:gate "glossary:gate turn"`; `decisions:gates-never-block`, `decisions:handoffs-end-through-host-completion` |

## Caveats

- The counts are one machine at one moment. They are fine for a dated note, but don't
  use them in the claim.
- Some of my custom gate option ids named real people. They are generalized above
  because this research repo is public.
- "Pre-written commands" is accurate: commands are fixed and hashed at creation, and the
  reviewer sees them. I avoided "reviewed" in the claim, because the review happens at
  answer time, and `%auto` may answer with no human review at all.
