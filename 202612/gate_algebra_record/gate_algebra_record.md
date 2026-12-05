# A new 🚦 Gates record: the gate algebra — consolidated research

> **Research query:** The "Gates" section of the `~/bob/sase_blog_zettel.md` album (see
> the bob-cli project for albums and records) doesn't have enough records. Research
> what gates are in an abstract sense, perhaps as a sequence of commands that are ANDed
> and ORed together, to help write an excellent new gate record that describes the full
> power of gates as simply (but not simpler) as possible.

![Infographic: a gate is an OR of ANDs. Choose one branch of (restart AND verify) OR reject before anything runs, run the checked commands in order and stop on failure, accepted is not completed, the outcome also routes, and one engine serves many decisions.](gate_algebra_record_infographic.png)

## Bottom line

Mint **one** new seed record. All four researchers converged on the same core finding:
Bryan's AND/OR instinct is the abstraction
[the code itself converged on](#history-of-the-abstraction), but it needs two
corrections before it goes in the blog, and those corrections *are* the record's
content.

**Recommended record:**

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "A Gate Is an OR of ANDs"
status: seed
section: gate
claim: "OR names mutually exclusive ways out; AND names the independently selectable commands on one way. Answering runs a non-empty subset of exactly one branch in order."
```

The title is cld's (echoed by mus); the claim is grk's 26-word pair of sentences, which
matches the album's register (the two live gate claims are 23 and 26 words; album
median 28). It has no backticks and no `|`, both of which render badly in the album's
`[!records]` callout. Create it with `bob records new` or `@sase_blog_zettel/` capture;
never hand-write the walk line — album sync owns it.

**The mental model the record teaches** (each clause verified in code, see
[where the AND-OR intuition is exactly right and where it would mislead](#where-the-and-or-intuition-is-exactly-right-and-where-it-would-mislead)):

1. **A gate is one flat query over pre-written commands** — e.g.
   `(restart AND verify) OR reject`. Every option is a hashed argv command, not prose.
2. **OR is a choice the reviewer makes *before anything runs*.** It is never a shell
   `||` fallback: a failed command does not fall through to another branch.
3. **AND is a group of checkboxes, ticked by default.** Any non-empty subset of one
   branch is a legal answer; AND never means "all of them are mandatory."
4. **Execution of the ticked subset *is* `&&`-like:** query order, one at a time,
   first failure stops the rest, then
   [resume / restart / cancel](#figure-partial-failure-recovery).
5. **The outcome routes:** a gate turn keys its follow-up agent on the selected ids —
   and "a gate that nobody answered never silently spawns an agent."

The shortest slogan that survives the evidence (cld): **OR is a button, AND is a
checkbox, and the button you press also picks the next agent.**

## The Gates section today and the hole this record fills

The album (`sase_blog_zettel`, 66 records, *"Topic-sized pieces of my SASE posts, one
claim per record, in my own voice"*) has exactly two `section: gate` records, and all
four researchers read them the same way:

| Existing record | Sentence it owns | What it leaves open |
| --- | --- | --- |
| `a_gate_never_blocks_an_agent` | *When* a gate fires, the host owns the wait; no live model or runner slot is held hostage. | Doesn't say what you are deciding among. |
| `plan_mode_is_a_gate` | Plan mode is one *instance* of a deeper, durable, command-backed primitive. | Names the primitive; never defines its shape. |

The missing record is the **definition card**: the shape of the primitive — the query,
the answering rule, and what execution means. grk's framing: the section should read
*shape → lifecycle → instance*.

**Walk placement (conflict resolved).** The album walks `walk_by: section`, then
title order within the section — there is no order field. Any title beginning "A Gate
I…" therefore sorts before "A Gate Never…" and "Plan Mode…", so the new record opens
the Gates section automatically. cld and grk independently confirmed this; mus's
suggestion to "keep `plan_mode_is_a_gate` first" is not achievable without renaming
records and should be ignored.

**Scope hygiene** (keep the three records from repeating each other):

- Don't restate "durable, command-backed … until a human or rule answers" — the plan
  record already owns that phrase.
- Don't talk about turns, blocking, or runner slots — the never-blocks record owns the
  lifecycle (governing decisions: `decisions:gates-never-block`, partly superseded by
  `decisions:handoffs-end-through-host-completion`; the lead re-read the decisions
  roster and found no other decision bearing on this record).
- Use a non-plan example in the record (`(restart AND verify) OR reject`, the
  `/sase_gate` skill's canonical example) and leave the plan query
  `(approve AND commit) OR reject OR feedback` as the cross-link payoff into
  *Plan Mode is a Gate*.

## The verified model

Every load-bearing claim below was made independently by at least two researchers
(cdx additionally ran a read-only probe through the live parser and selector) and
re-verified by the lead against the checkout at `25d7ede23f`.

**The query language is deliberately flat** (`src/sase/notification_gates/query.py`,
docstring verbatim):

```text
query  := branch ( OR branch )*
branch := option ( AND option )* | "(" option ( AND option )* ")"
option := [a-z][a-z0-9_-]*
```

`AND` binds tighter than `OR`. Parentheses may make an AND branch explicit but may not
nest or contain OR. Every option id appears exactly once, so the branches *partition*
the options: every query is a disjunctive normal form with no repeated literals, no
`NOT`, no nesting. The parser's refusals are the pedagogy: `(a OR b) AND c`,
`((a))`, `a OR a`, and shell operators like `a || b` are all rejected (cdx probed
these against the real parser).

**Options are commands.** Each option carries an argv command (`shell=False`), hashed
into the bundle at creation, fed JSON on stdin (reviewer values are never templated
into argv), and required to print one JSON value matching its `result_schema`. The
bytes the reviewer reviews are the bytes that run.

**Answering = a non-empty subset of exactly one branch**
(`selection.py: resolve_selection`): empty selections fail (`empty_selection`),
cross-branch selections fail (`selection_crosses_branches`), duplicates and unknown
ids fail. AND members are checkboxes with `default_selected: true` unless the option
says otherwise. The number of distinct answers is Σ(2^|branch| − 1): four for
`(restart AND verify) OR reject`, five for the tale plan query.

**Execution is sequential and fail-fast** (`executor.py: execute_gate_selection`
docstring): the ticked ids are normalized to query order and run one at a time; "an
AND branch runs its commands one at a time, and a later member may fail after earlier
members already took effect." Every attempt is journaled; after a partial failure the
reviewer chooses **resume** (replay recorded results, retry from the failure),
**restart** (fresh attempt over the whole branch), or cancel. Because restart is
always offered, **AND-branch commands must be idempotent**.
[The partial-failure recovery diagram](#figure-partial-failure-recovery) lays out the
reviewer's three recovery paths side by side: resume and retry from the failure,
restart the whole branch, or cancel.

<div id="figure-partial-failure-recovery">

```mermaid
---
title: "What happens after a partial gate failure?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  FAIL["`**Partial failure**<br/>Earlier commands took effect`"]
  Q{{"`**How should execution recover?**`"}}
  RESUME["`**Resume**<br/>Replay recorded results`"]
  RETRY["`**Retry**<br/>From the failure`"]
  RESTART["`**Restart**<br/>Fresh attempt over whole branch`"]
  CANCEL["`**Cancel**`"]
  FAIL -->|"Later commands stop"| Q
  Q -->|"Resume"| RESUME
  RESUME -->|"Then"| RETRY
  Q -->|"Restart"| RESTART
  Q -->|"Cancel"| CANCEL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class RESUME,RETRY,RESTART focus
  class Q decision
  class FAIL,CANCEL risk
```

_Resume reuses recorded results; restart begins a fresh attempt over the whole branch; cancel stops recovery. Failure never selects another OR branch._

</div>

**Accepted ≠ completed** (cdx's key caution): decision acceptance writes a receipt
and dismisses the notification *before* the slower command execution publishes the
terminal `response.json`. An identical resubmission replays the receipt; a conflicting
one is rejected. There is no atomic transaction and no generic rollback — the record
should never say commands run "exactly once."
[The acceptance-receipt diagram](#figure-acceptance-receipt) separates the receipt
written at acceptance from the later terminal response, and follows a resubmission to
replay or rejection.

<div id="figure-acceptance-receipt">

```mermaid
---
title: "What does a gate acceptance receipt prove?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  ACCEPT["`**Decision accepted**`"]
  RECEIPT["`**Receipt recorded**<br/>Notification dismissed`"]
  TERMINAL["`**Terminal response.json**<br/>Execution result`"]
  Q{{"`**Resubmission matches?**`"}}
  REPLAY["`**Same answer**<br/>Replay receipt`"]
  REJECT["`**Conflicting answer**<br/>Reject submission`"]
  ACCEPT -->|"Writes"| RECEIPT
  RECEIPT -->|"After command execution"| TERMINAL
  RECEIPT -.->|"If resubmitted"| Q
  Q -->|"Identical"| REPLAY
  Q -->|"Conflicting"| REJECT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class ACCEPT,RECEIPT,TERMINAL,REPLAY focus
  class Q decision
  class REJECT risk
```

_The receipt acknowledges acceptance before execution finishes; identical resubmissions replay it, while conflicting resubmissions are rejected._

</div>

**The outcome routes** (`gate_turn/followup_policy.py`, verified verbatim): a gate
with a `turn` block keys its follow-up on the selected ids joined with `+` in query
order, plus three reserved keys — `timeout`, `stopped`, `failed` (`lost` counts as
`failed`). Answered outcomes inherit the default `next` policy when their key declares
none; unanswered outcomes are explicit-only — in the code's words, "a gate that nobody
answered never silently spawns an agent." The tale plan gate declares eight routes
(approve+commit → coder, feedback → replanner, commit alone → no agent, …). Subset
route keys are reserved to `plan`/`epic_plan`
(`model_turn.py:35, SUBSET_BRANCH_GATE_KINDS`); a custom gate routes per whole branch.

**Anyone or anything can answer.** TUI, Telegram, mobile, and `sase gate answer` all
resolve the same durable bundle through one executor, and a `%auto` policy answers
through the *same* `execute_gate_selection` with `source="auto_resolution"`. The gate
doesn't care whether the evaluator is a human or a rule.

### What one gate query decides

Carried over from the cld report (source: `gate_or_of_ands_record__cld_figure.mmd` in
this directory; mermaid-cli 12.0.0, PDF-mirroring config; lead re-measured the SVG at
758.8 × 636 px, fit 86.0%).

**Reader question:** What does one gate query decide?

![What does one gate query decide?](gate_or_of_ands_record__cld_figure.png)

*Figure: one query does two jobs. The OR branch the reviewer presses, and which AND
members they tick, decide both which commands run (in order, stopping at the first
failure) and which agent, if any, runs next — and no answer launches nothing.*

grk's `figure_query.png` (also in this directory) answers the narrower question "how
does a reviewer answer a gate query?" if a second figure is ever wanted.

## Where the AND-OR intuition is exactly right and where it would mislead

This table merges cdx's, cld's, and grk's correction tables and resolves their one
real disagreement. cld wrote "AND behaves like the shell's `&&`"; grk wrote "AND is
not shell `&&`." Both are right about different halves, so the record should split the
reading into two phases: **choose, then run.**

| If a reader assumes… | Actually… |
| --- | --- |
| AND = a sequence of commands | ✅ For the *ticked subset*: query order, one at a time, first failure stops the rest — the `&&` half of the intuition. |
| AND = all of them must run | ❌ Checkboxes, ticked by default; any non-empty subset of the branch is legal. `test AND deploy` does not encode "deploy requires tests" — the reviewer may tick `deploy` alone. |
| OR = the shell's `\|\|` fallback | ❌ The most important correction. OR is an exclusive choice made *before anything runs*; a failed branch goes to resume/restart/cancel, never to another branch. |
| Queries nest arbitrarily | ❌ Exactly two levels, each option once. `a AND (b OR c)` cannot be written. The flatness is a design choice, and it is why every surface, the docs, and the journal see the same branches. |
| A gate is a Boolean *formula* to evaluate | ❌ No NOT, no nesting, nothing is "evaluated" — it is a menu in disjunctive normal form. Prefer "an OR of ANDs" or "a query of commands" over "Boolean logic" (grk, cdx converge; adjudicated against mus's "Boolean formula" framing). |
| A gate is just its commands | ❌ It is also a router: every outcome, including no answer, picks the next agent or none. |
| Buttons | ❌ The button is the projection. The object is hashed argv plus schemas; the TUI, Telegram, mobile, and CLI all project the same bundle. |

One honest sentence for the record that captures the split: *the query is a formula;
the sequence is what happens after the pick.*

## One algebra for every gate

The claim's power is not that every gate uses both operators — AND is rare on purpose.
It is that plan approval, sudo, questions, triage, and a homemade deploy check are all
**the same one-line query**. The authoritative kind list (lead-verified against
`adapter_registry.py`; cld's table omitted `hitl`, grk's was correct):

| Gate kind | Query | Uses AND? |
| --- | --- | --- |
| `plan` (tale) | `(approve AND commit) OR reject OR feedback` | yes |
| `epic_plan` | `approve OR reject OR feedback` | no |
| `question` | `submit` (power is in the typed inputs) | no |
| `sudo` | `approve OR deny` | no |
| `launch` | `approve OR reject` | no |
| `hitl` | accept-led menu (required option `accept`) | no |
| `task_triage` | `launch OR close OR snooze` | no |
| `bead_snooze` | `close OR ready OR snooze` | no |
| `flag_triage` | `remove OR extend OR keep OR close` | no |
| `bead_stale_cleanup` | `close` | no |
| `plugins_required` | `install OR dismiss` | no |
| `custom` (`sase gate create`, `/sase_gate`) | whatever the author writes | optional |

**The power ladder** (cld) — a good spine for the record's eventual `## Draft`:

1. `close` — one option is still a gate: an acknowledgement.
2. `approve OR deny` — the yes/no most harnesses stop at.
3. `launch OR close OR snooze` — a menu.
4. `submit` + typed inputs — a question is a one-option gate with a form.
5. `(approve AND commit) OR reject OR feedback` + an Edit action + `%auto` + eight
   routes — plan mode, fully loaded.
6. `(athena AND mac) OR reject` — anything invented on the fly with `/sase_gate`.

Live scale (dated snapshot, cld, apollo 2026-12-05, for a `## Notes` bullet only):
about 2,500 gate bundles — task_triage 1,339 · plan 655 · epic_plan 323 ·
bead_stale_cleanup 68 · question 51 · sudo 50 · custom 21 · bead_snooze 21 · launch 1.
Five of the 21 custom gates use an AND branch, e.g. `(athena AND mac) OR reject`
(deploy to each machine ticked) and a five-step release pipeline `OR reject`.

**Beyond the query** — real power, one line each, kept out of the claim:

- **Inputs:** typed form fields (word, int, enum, path, secret, …) compiled into each
  option's stdin schema — an option is a parameterized command, richer than yes/no.
- **Feedback:** per-option `disabled`/`optional`/`required`; an AND selection takes
  the strictest mode among its ticked members.
- **Actions:** repeatable operations (diff view, status probe, plan mode's
  *Edit plan*) that **never answer** the gate. Actions are how the reviewer *decides*;
  options are how the gate is *answered*.
- **Timeout:** expiry is just another route.
- **`%auto`:** an eligible gate can be answered by a configured policy through the
  same executor — but auto-approval is opt-in per gate, so don't imply every gate can
  self-answer.

## History of the abstraction

The abstraction was earned. Two findings give the record its origin-story material:

- **Bryan wrote the inverted formula first** (grk, from `~/bob/sase_gate.md`,
  2026-06): `(approve OR reject OR feedback) AND commit`. That formula is illegal in
  today's grammar — and would commit on reject. The live tale query
  `(approve AND commit) OR reject OR feedback` puts `commit` *inside* the approve
  branch, which is exactly what makes reject safe. The operators look swapped; they
  are a different, better algebra — the cleanest "simple, not simpler" paragraph
  available for the eventual draft.
- **The query replaced two special cases** (cld): until 2026-07-17 a gate had
  "choices" (one terminal decision) plus "extras" (independently selectable add-on
  commands). Commit `789cbfe5d7` (epic sase-6p) collapsed both into the option query:
  a choice became a singleton OR branch, extras became AND members. The AND/OR framing
  in Bryan's request is the framing the code converged on.

## Draft material for the record

### Claim-field alternates

In case the recommended pair reads too abstract:

| Alternate | Trade-off |
| --- | --- |
| Title *A Gate Is a Query of Commands* (grk), same claim | Names the actual `query` field; slightly drier hook. Equally correct. |
| Title *A Gate Is an Executable Decision* (cdx), claim "A gate is a durable, executable choice: OR separates alternatives, AND groups compatible options, and the selected commands run in order." | Most abstract; "executable decision" is a coined phrase, not SASE vocabulary. |
| cld's voice-forward one-sentence claim: "A gate is an OR of ANDs over pre-written commands: I pick one branch, tick any of its commands, and they run in order, stop at the first failure, and decide which agent, if any, runs next." | Puts routing in the blurb and is the most "in my own voice" — but at 2× the length of every other gate claim. Lead adjudication: keep routing in the body; the December claims that work are compact product sentences (grk's voice analysis). Reuse this sentence in `## Draft`. |

### Suggested body sketch

Assembled from the strongest pieces; the record itself should stay far shorter than
this report:

1. *Definition.* A gate packages a decision with the commands that carry it out:
   one flat query like `(restart AND verify) OR reject` over pre-written, hashed
   commands.
2. *The two operators.* OR separates the ways out; you pick exactly one. AND groups
   commands you can tick together — ticked by default, any non-empty subset legal.
   AND means *can be combined*, never *mandatory*.
3. *Execution.* The ticked commands run in query order and stop at the first failure;
   approval and completed execution are separate facts, and a later command can fail
   after an earlier one took effect (resume or restart, so write them idempotent).
4. *Routing.* The outcome — including nobody answering — decides which agent, if any,
   runs next; an unanswered gate never silently spawns one.
5. *Payoff.* Plan approvals, sudo, questions, and bead triage are all one-line
   queries; cross-link *Plan Mode is a Gate* and *A Gate Never Blocks an Agent*.

cld's shell `case` picture is the one code block worth keeping in the eventual draft
(the `&&` is real execution semantics; the `case` is the OR; `next` is the gate turn):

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

### Suggested dated Notes bullets

For the record's `## Notes` section, merged and deduped from cld and grk, with cdx's
caution added:

- Grammar: `query := branch (OR branch)*`, `branch := option (AND option)*`; no
  nesting, each option exactly once; the parser calls itself "deliberately flat."
- An answer is a non-empty subset of exactly one branch — Σ(2^|branch|−1) answers;
  the tale plan gate has 5 answers plus timeout/stopped/failed, for 8 routes.
- AND executes like `&&` (query order, fail-fast, resume/restart, idempotent members);
  AND *selects* like checkboxes. OR is not `||`: failure never falls through.
- Accepted is not completed: the decision receipt lands before execution publishes;
  no atomic transaction, no generic rollback.
- "A gate that nobody answered never silently spawns an agent" (followup policy).
- `%auto` answers through the same executor (`source: auto_resolution`); the gate
  doesn't care who evaluates it.
- Actions (Edit plan, a diff, a probe) are repeatable and never answer — they're how
  you decide, not how you answer.
- Twelve kinds, one algebra; AND is rare on purpose (tale plan is the canonical
  built-in AND). Snapshot of apollo 2026-12-05: ~2,500 bundles.
- History: 2026-06 inverted formula `(approve OR reject OR feedback) AND commit`
  (illegal today — would commit on reject); 2026-07-17 `789cbfe5d7` collapsed
  choices + extras into the option query.
- Sibling metaphor: finalizers are the agent's menu of valid doors; a gate is the
  human's.

### Optional neighbour edit

From cld: add a note to *Plan Mode is a Gate* that plan mode is literally
`(approve AND commit) OR reject OR feedback` plus an *Edit plan* action, so the
instance record pays off this record's abstraction.

## Disagreements the lead resolved

These are the lead's adjudications:

1. **Is AND the shell's `&&`?** cld said yes (execution), grk said no (selection).
   Both verified true of their half. Resolution: teach it in
   [two phases](#where-the-and-or-intuition-is-exactly-right-and-where-it-would-mislead)
   — *choose* (checkboxes within one branch) then *run* (`&&`-like fail-fast over the
   ticked subset). The record must carry both or it misleads.
2. **Routing in the claim?** cld's claim includes "decides which agent runs next";
   grk/mus/cdx keep the claim on the algebra. Resolution: algebra-only claim (album
   register: live gate claims are 23–26 words), routing as
   [body paragraph 4](#suggested-body-sketch) and
   [the figure](#what-one-gate-query-decides) — it is too much of the gate's real
   power to omit from the *record*, just not from the *blurb*.
3. **[Walk placement](#the-gates-section-today-and-the-hole-this-record-fills).**
   mus proposed orders that title-sort cannot produce. cld and grk verified `walk_by: section` + title order; any "A Gate I…" title opens the
   section. No order field exists; don't add one.
4. **Kind inventory.** cld's table omitted `hitl`; lead verified the registry: twelve
   kinds including `hitl` (required option `accept`). Use the
   [kind table](#one-algebra-for-every-gate).
5. **"Boolean formula" framing** (mus's title candidate *Gates Are Boolean
   Commands*). Rejected: no NOT, no nesting, nothing evaluated — "Boolean" invites
   exactly the shell-operator reading the record exists to correct. "An OR of ANDs"
   keeps Bryan's framing without the baggage.
6. **Example choice.** cdx invented an export example; grk warned the plan query
   belongs to the plan record's opening. Resolution: lead with
   `(restart AND verify) OR reject` (the `/sase_gate` skill's canonical example);
   use the plan query as the cross-link payoff.

## Sources and provenance

**Date:** 2026-12-05 · **Lead:** consolidation of four independent reports
(`__cdx`, `__cld`, `__grk`, `__mus`, all in this directory) plus the lead's own
verification pass against sase `master` at `25d7ede23f`.

**Request:** The Gates section of the `~/bob/sase_blog_zettel.md` album has only two
records. Research what a gate *is* in the abstract — Bryan's instinct: "a sequence of
commands that are ANDed and ORed together" — so he can write one excellent new record
that shows the full power of gates as simply (but not simpler) as possible.

- The four swarm reports in this directory, each with its own source ledger:
  `gate_algebra_record__{cdx,cld,grk,mus}.md`. cdx pins sase `25d7ede23f`,
  sase-core `9311bc4b`, bob-cli `2c83b5b7`, plus a read-only parser/selector probe;
  cld adds gate-bundle counts from `~/.sase/interaction_requests/` on apollo and the
  `789cbfe5d7` history; grk adds the bob-cli record/album contract, `~/bob/sase_gate.md`
  history, and neighbour-record analysis; mus adds the album schema read and the
  instance → form → consequence framing.
- Lead verification at sase `25d7ede23f` (this workspace):
  `src/sase/notification_gates/query.py` (grammar docstring),
  `selection.py: resolve_selection`, `executor.py: execute_gate_selection` docstring,
  `src/sase/gate_turn/followup_policy.py: resolve_gate_followup` docstring,
  `src/sase/_plan_gate_metadata.py: plan_gate_query`,
  `src/sase/notification_gates/model_turn.py:35` (`SUBSET_BRANCH_GATE_KINDS`),
  `adapter_registry.py` (twelve registered kinds, incl. `hitl`),
  `src/sase/macros/skills/sase_gate.md` (`(restart AND verify) OR reject`,
  `default_selected` default).
- Audited memory: `roster:decisions` (re-read by the lead; `gates-never-block` and
  `handoffs-end-through-host-completion` are the only decisions bearing on gates, and
  they govern the *neighbour* record's territory, not this claim).
- Figure: `gate_or_of_ands_record__cld_figure.{mmd,svg,png}` (carried over;
  re-measured 758.8 × 636 px, fit 86.0%); `figure_query.*` and `figure_neighbors.*`
  from grk remain available.
