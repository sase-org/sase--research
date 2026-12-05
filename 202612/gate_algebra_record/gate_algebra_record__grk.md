# Claim and section for a new Gates zettel: the query of commands

**Date:** 2026-12-05
**Researcher:** grk
**Question:** What title, `claim`, and `section` should a new `~/bob/sase_blog_zettel/` record carry so the Gates section describes the full power of gates as simply as possible, with AND/OR of commands as the abstract model?
**Task:** `^gates-records` in `~/bob/sase_blog.md` — *Add new record(s) to "Gate" section!* (created 2026-12-05; work log: apollo research)
**Snapshot:** album `sase_blog_zettel` (66 seed records; Gates still 2); sase glossary and decisions as of this turn; bob-cli `glossary:record-note` / `glossary:album-note` / `glossary:record-card`.

---

## Bottom line

Gates already has two sentences. `plan_mode_is_a_gate` says plan mode is *an instance* of a deeper primitive. `a_gate_never_blocks_an_agent` says *when* that primitive fires, the host owns the wait. Neither says *what the primitive is*. The missing sentence is the option query: a deliberately flat formula of command-bearing options, written in disjunctive normal form.

The user's AND/OR intuition is the right focus and the wrong slogan. A gate is not a shell pipeline of commands glued with `&&` and `||`. It is one decision whose `query` names mutually exclusive ways out (`OR`) and, on a way out, independently selectable commands (`AND`). Answering picks a non-empty subset of exactly one branch and runs those commands in query order, once.

Mint **one** new seed. Do not mint a 12-kind product tour, a sudo card, or a "generative JIT" card in the same gesture. Those are notes on this record, or later records, and they steal this claim if they lead.

**Recommended `section`:** `gate` (label: 🚦 Gates)

**Recommended `title`:** A Gate Is a Query of Commands

**Recommended `claim`:**

```
OR names mutually exclusive ways out; AND names the independently selectable commands on one way. Answering runs a non-empty subset of exactly one branch in order.
```

26 words. Two short sentences. Present tense. Mechanism, then the answering rule. Does not repeat the title. Same length as `a_gate_never_blocks_an_agent`. Album median is 28.

YAML for the seed:

```yaml
title: A Gate Is a Query of Commands
status: seed
section: gate
claim: "OR names mutually exclusive ways out; AND names the independently selectable commands on one way. Answering runs a non-empty subset of exactly one branch in order."
```

Capture:

```
A Gate Is a Query of Commands @sase_blog_zettel/
- status:: seed
- section:: gate
- claim:: OR names mutually exclusive ways out; AND names the independently selectable commands on one way. Answering runs a non-empty subset of exactly one branch in order.
```

---

## What the `claim` field is for

bob-cli's glossary is the contract. A **Record Note** is a durable item in an **Album Note**'s folder, with `type: "[[record]]"` and `parent` pointing at the album. Schema-defined fields hold facts; optional dated `## Notes` hold observations. The album's generated `[!records]` index catalogs those facts. `bob records new|update` and capture write the same format; `bob records check` validates it. Record notes are not notebooks, references, or tasks.

This zettel *is* such a record. The parent album (`sase_blog_zettel.md`) states the unit rule in its summary: *Topic-sized pieces of my SASE posts, one claim per record, in my own voice.* `claim` is a required free-text field and an `index_facets` member. The generated callout prints `Title — status · claim`, so the sentence is the blurb under the title, not a hidden YAML note. `walk_by: section` and `index_group_by: section` put it in 🚦 Gates; there is no order field. Both existing gate records are walk-line-only seeds. This one should start the same way.

The drafting research (`lib/chat/sase_blog_drafting_in_records.md`) is stricter still: *one record per topic/claim, never one per outline section. The outline is explicitly unstable; claims are not. A section can draw on several records, and a record can feed one paragraph or nothing.* `sase_blog_contents.md` §1.5 is still `TODO` with two links. The album is the workbench.

The album guide (`lib/chat/sase_blog_zettel_album_guide.md`) says a 🌱 Seed is *a title and a real one-sentence claim.* Two short sentences that still read as one thesis are in band with the live gate blurbs (23 and 26 words). A spec list is not a claim. A catalog of kinds is not a claim.

Implications:

- The sentence has to stand after the title *A Gate Is a Query of Commands* without defining "gate" or "query" again.
- Present tense, a concrete mechanism, a so-what. Kind names, TUI chords, schema versions, file paths, and `%auto` profiles belong in this report or in later `## Notes`.
- Do not steal a neighboring record's sentence. Do not mint a second gate zettel for sudo, questions, or JIT in this gesture.

---

## The hole this sentence fills

| Record | Section | Sentence it already owns | What it leaves for this one |
| --- | --- | --- | --- |
| `plan_mode_is_a_gate` | `gate` | Plan mode is one instance of a deeper primitive — a durable, command-backed gate. | Names the primitive. Never says its shape. "Gates grow into plans then epics" was dropped from this blurb on purpose; do not smuggle it back. |
| `a_gate_never_blocks_an_agent` | `gate` | Creating a gate ends the turn; the host owns the wait. | Owns *when*. Does not own *what you are deciding among*. |
| `agents_are_single_turn` | `turn` | Anything longer than one provider turn — waiting, monitoring, planning, a question — is a mechanical handoff. | Owns the handoff law. The gate is one handoff kind; this record owns the payload of that kind. |
| `finalizers` | `turn` | A guided choose-your-own-adventure of valid doors that ends the turn. | Adjacent metaphor. Finalizers are the agent's last doors. Gates are the human's. Do not reuse "doors." |
| `mayor_vs_cockpit` | `what` | SASE pushes waits, queues, gates, finalizers, triggers into boring code. | Names gates as boring code. Does not say how you *write* one. |
| `the_wait_directive` | `macros` | `%wait` parks the next agent until named work completes, fail-closed. Markdown with `---` is a pipeline. | Owns *agent* wait. A gate waits on a human. Sequence-of-commands language that sounds like a pipeline belongs here only as a trap to refuse. |
| `every_command_is_a_record` | `project` | Expensive commands are ToolRuns with owner, fingerprints, retained output. | ToolRuns are agent work. Gate option commands are hashed bundle argv, stdin JSON, write-once `response.json`. Same word, different object. |
| `sase_is_many_abstractions` | `what` | SASE is an aggregate of useful abstractions; subsections each describe one. | Parent. This record is the Gates subsection's definition card. |

Governing SASE decisions, read for this report: `decisions:gates-never-block`, `decisions:handoffs-end-through-host-completion`, `decisions:single-turn-agents`, `decisions:host-owned-completion`. They say a gate never holds a live model, a staged handoff completes through the host, a turn is one provider run, and completion is host-owned. They do not describe the option query. That is why this blurb can stay short: the lifecycle is already captured.

`sase_blog.md` `^gates-records` is today's open Next task. Contents §1.5 currently links only the two existing records. After this seed, the section reads as *what* (query) → *when* (never blocks) → *instance* (plan mode), or the reverse walk order the album already has. Walk order is title-within-section, not claim pedagogy; `sase_blog_contents.md` is the manuscript that can reorder.

**Reader question:** Which gate sentence does this zettel own?

**Caption:** Agent waits go to The Wait Directive. Lifecycle is never-blocks. Plan mode is one instance. The missing sentence is the AND/OR query of commands.

![Which gate sentence this zettel owns](figure_neighbors.png)

Rendered size: 705.071 × 736 px; fit scale 92.6%. Mermaid CLI 12.0.0, PDF-mirroring config.

```mermaid
---
title: "Which gate sentence does this zettel own?"
accTitle: "Gate zettel neighbor routing"
accDescr: "Human checkpoints go to Gates. Lifecycle is never-blocks. Plan mode is one instance. The missing sentence is the AND/OR query of commands."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Human checkpoint?**`"}}
  Q2{{"`**Lifecycle or shape?**`"}}
  Q3{{"`**Instance or algebra?**`"}}
  WAIT["`**macros**<br/>The Wait Directive`"]
  NEVER["`**gate**<br/>Never Blocks`"]
  PLAN["`**gate**<br/>Plan Mode is a Gate`"]
  QUERY["`**gate**<br/>Query of Commands`"]
  Q1 -->|agent or bead wait| WAIT
  Q1 -->|human| Q2
  Q2 -->|does not hold a model| NEVER
  Q2 -->|what the decision is| Q3
  Q3 -->|plan is one instance| PLAN
  Q3 -->|AND/OR of commands| QUERY
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2,Q3 decision
  class WAIT,NEVER,PLAN muted
  class QUERY outcome
```

---

## What a gate actually is

Glossary (`glossary:Sase Gate`): a durable, command-backed request for one user decision. The bundle under `~/.sase/interaction_requests/<kind>/<request-id>/` is the object; the notification row is transport. An option query such as `(approve AND commit) OR reject` names the mutually exclusive branches. Answering selects a non-empty subset of exactly one branch, runs those options' commands, and writes `response.json` once. Declared actions are repeatable and never answer it.

That paragraph is the spec. The blog sentence has to be shorter and still true.

### The query language is deliberately flat

From `src/sase/notification_gates/query.py`:

```
query  := branch ( OR branch )*
branch := option ( AND option )* | "(" option ( AND option )* ")"
option := [a-z][a-z0-9_-]*
```

AND binds tighter than OR. Parentheses may make an AND branch explicit. They may not nest and may not contain OR. Every option id appears exactly once. Canonical form of `approve AND commit OR reject OR feedback` is `(approve AND commit) OR reject OR feedback`.

This is disjunctive normal form, not a boolean expression language. There is no `NOT`, no nested `OR` inside `AND`, no XOR operator. The parser's refusals are the pedagogy: `(approve OR reject) AND commit` is illegal. `((approve))` is illegal. `approve OR approve` is illegal.

### OR is exclusive ways out

Each `OR` branch is a mutually exclusive way to resolve the gate. A singleton branch is one button that runs its option. Digit keys `1`–`9` submit top-level branches in query order. Enter submits the declared `primary_branch`.

OR is not shell `||`. The host does not try the next branch if the first command fails. The reviewer picks one way out.

### AND is a bundle you can thin

An `AND` branch is a group of independently selectable options with one submit button. The user may submit any **non-empty** subset. Members start `default_selected: true` unless an option says otherwise. Space toggles. The group's submit label can differ from its first option (`groups`).

AND is not shell `&&`. The host does not require every member. Tale plan's `(approve AND commit)` is why you can approve without committing, or (validly, if oddly) commit without approve: both ids live on one branch, and a non-empty subset of that branch is legal. `resolve_selection` (`notification_gates/selection.py`) is the invariant: *selected options must be a non-empty subset of exactly one branch*. Cross-branch selection fails as `selection_crosses_branches`.

### Sequence is execution, not the query

The query is a formula. The sequence is what happens after the pick. Selected commands run **in query order**, one at a time, argv without a shell, stdin JSON, stdout one JSON value matching `result_schema`. A later AND member may fail after earlier members already took effect. Restart must be tolerated, so option commands in an AND branch need to be idempotent (`execute_gate_selection` docstring). Decision acceptance writes `decision_receipt.json` first; `response.json` is the terminal execution record.

"A sequence of commands that are ANDed and ORed" is true of *execution after a choice*, and false as a description of the *query*. `%wait` is the pipeline primitive. A gate is a menu.

**Reader question:** How does a reviewer answer a gate query?

**Caption:** OR is exclusive ways out. AND is a bundle on one way. Answering picks a non-empty subset of exactly one branch and runs those commands in order.

![How a reviewer answers a gate query](figure_query.png)

Rendered size: 542.23 × 762 px; fit scale 100.0%. Mermaid CLI 12.0.0, PDF-mirroring config.

```mermaid
---
title: "How does a reviewer answer a gate query?"
accTitle: "Answering a gate query"
accDescr: "OR is exclusive ways out. AND is a bundle on one way. Answering picks a non-empty subset of exactly one branch and runs those commands in order."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Which way out?**`"}}
  AND["`**AND branch**<br/>independently selectable`"]
  REJ["`**reject**<br/>one command`"]
  FB["`**feedback**<br/>one command`"]
  Q2{{"`**Thin the bundle?**`"}}
  RUN["`**Run subset in order**`"]
  ONCE["`**One response.json**`"]
  Q1 -->|"approve AND commit"| AND
  Q1 -->|reject| REJ
  Q1 -->|feedback| FB
  AND --> Q2
  Q2 -->|"any non-empty subset"| RUN
  REJ --> RUN
  FB --> RUN
  RUN --> ONCE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2 decision
  class AND,REJ,FB focus
  class RUN,ONCE outcome
```

---

## Bryan already wrote the inverted formula

`~/bob/sase_gate.md`, Future Work, from the original `/sase_gate` project (2026-06):

> Support multi-command /sase_gate requests using the AND/OR types!
>
> Sase plan notifications are just a special type of sase cmd notification!
> `(approve OR reject OR feedback) AND commit`
>
> Sase questions are just a special case of prompting the user for sase cmd inputs!

Two of those three sentences landed. The middle one did not, and the reason is the whole "not simpler" lesson.

| Formula | What it would mean | Status |
| --- | --- | --- |
| `(approve OR reject OR feedback) AND commit` | Always commit, and also pick a verdict. Reject would commit. The grammar forbids OR inside a parenthesized AND. | Original note; illegal today |
| `(approve AND commit) OR reject OR feedback` | Commit lives only on the approve way out. Reject and feedback cannot commit. Approve can drop commit. | Tale plan, live |

The operators look swapped. They are not a typo of the same algebra. The original is "verdict ⊗ always-commit." The implementation is "approve-bundle / reject / feedback." Putting `commit` on the approve branch is what makes reject safe. That is why DNF, and why AND binds tighter.

Questions really are the degenerate query: `submit`, with the power in `inputs` (typed stdin JSON: word, line, text, path, agent, int, bool, float, enum; `secret`, `repeatable`, `required`). The original note is still the right so-what for a draft paragraph: a question is a command that needs values, not a different object.

---

## The full power, ranked so the claim can stay small

The "full power" is real. Putting it in the blurb would make a reference card. Rank it so the seed stays one thesis.

### In the claim (the algebra)

1. One decision, written as a query of commands.
2. `OR` = mutually exclusive ways out.
3. `AND` = independently selectable commands on one way.
4. Answer = non-empty subset of exactly one branch, run in order, one `response.json`.

### In `## Draft` / `## Notes` (the rest of the power)

These are true, demoable, and they explode the index line if they lead.

**Kinds are frozen queries, not extra primitives.** Twelve adapters, one algebra:

| Kind | Query | Uses AND? |
| --- | --- | --- |
| `plan` (tale) | `(approve AND commit) OR reject OR feedback` | yes |
| `epic_plan` | `approve OR reject OR feedback` | no |
| `question` | `submit` | no |
| `sudo` | `approve OR deny` | no |
| `launch` | `approve OR reject` | no |
| `hitl` | `accept OR [edit] OR [feedback\|rerun] OR reject` | no |
| `task_triage` | `launch OR close OR snooze` | no |
| `bead_snooze` | `close OR ready OR snooze` | no |
| `flag_triage` | `remove OR extend OR keep OR close` | no |
| `bead_stale_cleanup` | `close` | no |
| `plugins_required` | `install OR dismiss` | no |
| `custom` | whatever the author writes | optional |

AND is rare on purpose. Tale plan is the canonical built-in AND. Custom gates such as `(restart AND verify) OR reject` (the `/sase_gate` skill's worked example) are the authoring form. Most of the product is OR-only menus. The full power is that plan, sudo, triage, and a homemade restart are the same query, not that every gate uses both operators.

**Actions are not in the query.** Repeatable `operations` (diff, health, edit-plan `e`) never write `response.json`. They are how the reviewer *decides*, not how the gate *answers*. Confusing them with AND members is the other oversimplification.

**Inputs decorate a command.** Stdin JSON, never argv templating (hashed-command trust). Feedback is per-option (`disabled` / `optional` / `required`); an AND selection uses the strongest mode among the selected options.

**`%auto` picks a branch without a human.** Bare `%auto` approves and archives a tale, including commit. Custom gates that exist to get a human decision must not enable `auto` to skip the reviewer. Bryan's 2026-06 note already required every distinct `/sase_gate` to register `%auto` behavior. That is a later zettel if Gates still feels thin after this one — not this claim.

**A gate turn is the session member that owns the wait.** Creating one stages a handoff; `/sase_final` completes the creator; the host adopts. Already owned by `a_gate_never_blocks_an_agent`. Mention in draft only as "this query is what that turn carries."

**Surfaces share the bundle.** TUI, Telegram, mobile, `sase gate answer`. Presentation (`title`, `icon`, `notes`, option labels) *is* the reviewer's view. That is the JIT-interface observation (`sase_completion.md` `^generative-jit-ux`, scheduled 2026-12-06). It is a different claim: *how the UI is generated*, not *what the decision is*. Keep it off this blurb. If it earns a record later, it should not re-explain AND/OR.

---

## As simple as possible, but not simpler

Einstein's clause is the editorial test for this seed.

| Oversimplification | Why it is simpler than true | What to write instead |
| --- | --- | --- |
| "Commands ANDed and ORed together" | Sounds like `cmd1 && cmd2 \|\| cmd3`. OR would mean fallback. AND would mean all must succeed. | OR is exclusive ways out. AND is a bundle you can thin. Failure of a later AND member does not run another branch. |
| "A sequence of commands" | Sounds like `%wait` / Markdown `---` pipelines. | The query is a formula. Sequence is execution order after the pick. |
| "AND means run all of them" | Tale plan would then force commit on every approve. | Non-empty subset. Independently selectable. Defaults start on. |
| "`(approve OR reject OR feedback) AND commit`" | Bryan's 2026-06 formula. Would commit on reject. Illegal in the grammar. | `(approve AND commit) OR reject OR feedback` |
| "A gate is a yes/no prompt" | Sudo and launch look like that. Tale, triage, custom, HITL do not. | A query of commands. Yes/no is the singleton-OR special case. |
| "Twelve kinds of gate" | Product tour. Two records already exist; a third that lists adapters is a manual page. | One algebra; kinds are frozen queries. Table in notes. |
| "Generative just-in-time interfaces" | True of presentation, scheduled as its own completion task, and it would steal this claim if it led. | A dated note, or a later seed, after this algebra exists. |
| "Buttons" | The TUI renders buttons. The object is hashed argv plus schemas. | Commands. The button is the projection. |

The recommended claim keeps four facts and drops the rest. That is the Einstein cut: without "independently selectable" and "non-empty subset of exactly one branch," AND/OR collapses back into shell operators.

---

## Section: keep `gate`

The task already says the Gate section. The album key is `gate: 🚦 Gates`. Contents §1.5 is the heading this blurb can become.

Why `gate` wins:

1. It is the definition card the section lacks. `plan_mode_is_a_gate` assumes a primitive; this record is that primitive.
2. Putting it in `turn` would collide with `finalizers` (agent doors) and `agents_are_single_turn` (handoff law).
3. Putting it in `macros` would collide with `%wait` (agent pipeline) and `%auto` (a directive that *resolves* a gate, not the gate).
4. Putting it in `what` would collide with `mayor_vs_cockpit` (gates as boring code) and `sase_is_many_abstractions` (the parent).
5. Do not add a schema value. Two records plus this one is a normal Gates load; the album already treats two-record sections as legal.

Walk placement: with `walk_by: section`, new `gate` records join the Gates group in title order. "A Gate Is a Query of Commands" sorts before "A Gate Never Blocks an Agent" and "Plan Mode is a Gate." That happens to be the pedagogical order (algebra → lifecycle → instance). Do not add an order field to get it; title sort already does.

---

## Voice

The album asks for Bryan's own voice. That is not a standing invitation to first person. The December claims that already work as index blurbs are product sentences in his register: present tense, a semicolon, a mechanism, a consequence.

- Gate: *Creating a gate ends the agent's turn; the host owns the wait, so a human checkpoint never holds a live model or a runner slot hostage.*
- Plan: *Plan mode is one instance of a deeper primitive — a durable, command-backed gate that pauses work until a human or rule answers.*
- Single-turn: *A SASE agent run is exactly one provider turn; anything longer — waiting, monitoring, planning, asking me a question — is a mechanical handoff to a new turn, never an agent promising to resume.*

The recommended claim is built on that template. Semicolon between the two operators, then a second sentence that is the answering rule. First person is right for `the_prompt_composer` and `agent_hijack`. This record is a mechanism that exists and works.

"Independently selectable" is SASE English from the `/sase_gate` skill and `notification-gates.md`. "Non-empty subset of exactly one branch" is the executor error string, compressed. "Ways out" is plainer than "mutually exclusive branches" and still true.

The canonical example `(approve AND commit) OR reject` can lead a `## Draft` paragraph. It should not be the title: titles that *are* the example go stale when the reader has not seen a tale plan, and they hide that sudo, triage, and custom share the same sentence.

---

## Rejected claim shapes

**Title echo.** *A gate is a query of commands.* The index would read the title twice.

**Instance reprise.** *Plan mode is one instance of a deeper primitive.* `plan_mode_is_a_gate` already spent that bullet.

**Lifecycle steal.** *Creating a gate ends the agent's turn; the host owns the wait.* `a_gate_never_blocks_an_agent`.

**Mayor steal.** *SASE pushes gates into boring code.* True, already captured.

**Pipeline steal.** *A gate is a sequence of commands, then the next agent runs.* That is `%wait`. Mixing them is how this record would smear the Wait Directive.

**Shell steal.** *Options are ANDed and ORed like `&&` / `||`.* The oversimplification this report exists to block.

**Kind dump.** *SASE has twelve gate kinds: plan, epic, question, sudo, launch, HITL, triage, snooze, flag, stale cleanup, plugins, custom.* True, unusable as a blog blurb, and it answers "how many adapters" instead of "what is a gate."

**JIT steal.** *Gates are generative just-in-time interfaces.* Bryan's phrase (`^generative-jit-ux`). A different thesis: presentation is generated at the moment of the decision. It does not explain AND/OR.

**Sudo showcase.** *`/sase_sudo` is the coolest specialized gate.* Fine as a draft example of `approve OR deny`. Weak as the section's definition card.

**Finalizer smear.** *Gates are choose-your-own-adventure doors for the human.* Steals `finalizers`' metaphor and blurs agent-ending vs human-answering.

**Spec dump.** *schema_version 3, primary_branch, groups, inputs, result_schema, operations, turn block.* Evidence for this report; trivia in the album.

**First-person origin.** *I wanted multi-command `/sase_gate` with AND/OR types, and then plans and questions fell out of that.* True (`sase_gate.md`). Fine later in `## Draft`. Weaker as the index blurb.

**"Buttons run commands."** Half-true. Loses exclusive-OR and thinable-AND, which are the new information.

---

## Runners-up

If the recommended pair feels abstract, these keep the same facts.

**Tale-query first, 31 words (more tactile, more plan-specific):**

```
`(approve AND commit) OR reject` is the whole trick: OR is exclusive ways out, AND is a bundle I can thin, and answering runs the chosen commands in order.
```

Use this if the Gates section will always open on plan mode. As the album stands, `plan_mode_is_a_gate` already owns that opening, so the definition card should not also be a plan example.

**One sentence, 24 words (drop the answering rule):**

```
OR names mutually exclusive ways out; AND names the independently selectable commands on one way out.
```

Use this if `## Draft` will immediately show the answering figure. The answering rule is the so-what that stops shell-operator readings; keep it unless the draft is guaranteed to sit next to the blurb.

**Commands-not-buttons, 28 words (loses AND/OR names):**

```
Every option is a hashed command. The query is how those commands combine: exclusive ways out, and on one way, a bundle I can thin.
```

True, and it fights the "buttons" reading. It hides the words AND and OR, which this task asked to focus on.

**Runner-up title:** *Commands Combined with AND and OR.* Matches the user's phrasing. Weaker than *A Gate Is a Query of Commands* because it invites the shell-operator reading the claim then has to undo, and because it does not name the `query` field.

**Do not use:** *Gates Are Generative Just-in-Time Interfaces.* Right phrase, wrong record.

---

## One record, not a handful

`^gates-records` says "record(s)." Resist the plural.

| Candidate | Verdict |
| --- | --- |
| Query of commands (this) | Mint now. The definition the section lacks. |
| `%auto` / graduated autonomy | Later, if Gates still feels thin. Different claim: when the host answers for you. |
| Generative JIT | Later, tied to `^generative-jit-ux` (scheduled 2026-12-06). Presentation, not algebra. |
| `/sase_sudo` | Example in this record's draft, not its own seed. `approve OR deny` is the singleton-OR special case. |
| Questions-are-inputs | Note on this record. The original 2026-06 insight. A second seed would split the degenerate case from the algebra. |
| Actions / operations | Note. Repeatable probes that never answer. |

Three gate records after this seed: algebra, lifecycle, instance. That is a complete Gates section for v1. A fourth should wait until one of those three is placed and still feels thin.

---

## Suggested `## Notes` (not the claim)

Dated bullets the seed can grow without changing the blurb:

- Canonical query: `(approve AND commit) OR reject OR feedback` (tale). Epic drops AND: `approve OR reject OR feedback`. Custom skill example: `(restart AND verify) OR reject`.
- 2026-06 inverted formula in `sase_gate.md`: `(approve OR reject OR feedback) AND commit` — illegal, and would commit on reject. Teaching paragraph.
- AND is independently selectable, non-empty subset, query-order execution, idempotent members. OR is exclusive, not fallback.
- Actions (`operations`) never answer. Inputs are stdin JSON. `%auto` picks a branch; custom human gates must not auto-skip the reviewer.
- Kind table (twelve adapters, AND rare). Surfaces share the bundle.
- Distinct from `%wait` (agent pipeline), finalizers (agent doors), ToolRuns (agent commands), mentors (not a gate).
- JIT / `^generative-jit-ux` is a later sentence about presentation.
- Sibling records own lifecycle (`a_gate_never_blocks_an_agent`) and instance (`plan_mode_is_a_gate`). This one owns shape.

---

## Recommended claim and section

**Section:** `gate` — 🚦 Gates. Feeds contents §1.5. Confirms `^gates-records`. Do not move it to `turn` to sit next to finalizers, or to `macros` to sit next to `%auto`.

**Title:** A Gate Is a Query of Commands

**Claim (26 words):**

OR names mutually exclusive ways out; AND names the independently selectable commands on one way. Answering runs a non-empty subset of exactly one branch in order.

After the title, the new information is *OR vs AND*, *independently selectable*, and *non-empty subset of exactly one branch in order*. The title already supplied "query of commands." The instance record already supplied "plan mode is one of these." The lifecycle record already supplied "the host owns the wait." This one names the algebra and the answering rule.

That is the full power, as simply as it still is.

---

## Sources

- `~/bob/sase_blog.md` `^gates-records`
- `~/bob/sase_blog_zettel.md` album schema (`section.gate`) and generated index (Gates · 2)
- `~/bob/sase_blog_contents.md` §1.5
- `~/bob/sase_blog_zettel/{a_gate_never_blocks_an_agent,plan_mode_is_a_gate,agents_are_single_turn,finalizers,mayor_vs_cockpit,the_wait_directive,every_command_is_a_record}.md`
- `~/bob/sase_gate.md` (original AND/OR note; plans as cmd notifications; questions as cmd inputs)
- `~/bob/sase_completion.md` `^generative-jit-ux`
- bob-cli `glossary:record-note`, `glossary:album-note`, `glossary:record-card`; `docs/records.md`
- `lib/chat/sase_blog_drafting_in_records.md`, `lib/chat/sase_blog_zettel_album_guide.md`
- sase `glossary:` Sase Gate, Gate Turn, Sase Turn, Sase Monitor, Agent Turn
- sase `decisions:` `gates-never-block`, `handoffs-end-through-host-completion`, `single-turn-agents`, `host-owned-completion`
- `src/sase/macros/skills/sase_gate.md`; `src/sase/notification_gates/{query.py,selection.py,executor.py,model_options.py,adapter_registry.py}`
- `src/sase/_plan_gate_metadata.py` (`plan_gate_query`); bead/sudo/launch/HITL/plugins query constants
- `docs/reference/automation/notification-gates.md`
- `docs/blog/posts/{structured-agentic-software-engineering,why-coding-agents-need-orchestration,macros-in-depth}.md`
- Prior unrelated research used only as album-craft context: `research:202612/the_wait_directive_record/` (claim-field bar and neighbor split)
