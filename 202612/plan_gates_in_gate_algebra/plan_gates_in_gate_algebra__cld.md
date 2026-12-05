# A 🚦 Gates record for the plan gate, written in gate algebra (cld)

> **Research query:** Add another new record to the `sase_blog_zettel` album, in the
> Gates section, that builds on the last one (*A Gate Is an OR of ANDs*) by explaining
> plan gates in the terms and algebra the previous research introduced
> (`202612/gate_algebra_record/gate_algebra_record.md`). Research enough to help write
> that record.

**Date:** 2026-12-05 · **Researcher:** cld · **Checkout:** sase `master` at `05cb9970cf`
· **Live data:** apollo, `~/.sase/interaction_requests/{plan,epic_plan}/` and
`sase gate list --all` (gate bundles retained from 2026-09-01 to 2026-12-05)

## Bottom line

The previous record defined the algebra. This one should **solve one query by hand**:
the tale plan gate. Each idea from the algebra record shows up in it in a form a reader
can count:

- **OR**: three ways out (approve-and/or-commit, reject, feedback).
- **AND**: two checkboxes, both ticked by default: *approve* launches a coder, *commit*
  saves the plan to the plans sidecar.
- **Non-empty subsets of one branch**: 3 + 1 + 1 = **five answers**. Add the three
  "nobody answered" outcomes and you get **eight routes**.
- **The outcome routes**: every answer names the next turn — a fresh coder, a replanner
  that continues the planner's session, or nobody.

**Recommended record**

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "The Plan Gate Has Five Answers"
status: seed
claim: "A plan gate is (approve AND commit) OR reject OR feedback: five answers, and each picks the next turn — a coder, a replanner, or nobody."
section: gate
```

- **Length and style:** the claim is 24 words, in line with the other two gate claims
  (23 and 26 words). It has no backticks and no `|`, both of which render badly in the
  album's `[!records]` callout.
- **Where it lands:** I dry-ran `bob records new` with this title. It comes **last in
  Gates**, after *Plan Mode is a Gate* and just before *Artifact Links*, so the section
  reads: shape → lifecycle → "plan mode is an instance" → this record, the instance
  worked out. The dry run reported no warnings and wrote nothing.
- **Why "plan gate" without "tale":** in code, the kind `plan` *is* the tale tier; epics
  are kind `epic_plan`. So the claim is literally true of the `plan` kind. The epic
  variant belongs in the body.

Create it with:

```bash
bob records new sase_blog_zettel 'The Plan Gate Has Five Answers' \
  -s status=seed -s section=gate \
  -s 'claim=A plan gate is (approve AND commit) OR reject OR feedback: five answers, and each picks the next turn — a coder, a replanner, or nobody.'
```

**The three non-obvious things the record should say**, each verified below:

1. **The AND branch replaced three buttons.** Before 2026-07-17 the tale gate had six
   choices (`approve, run, tale, commit, reject, feedback`) plus two add-on toggles, and
   `approve` and `run` did the same thing. The three non-empty subsets of
   `{approve, commit}` are exactly the three approval behaviours that actually differed.
   ([History](#history-six-buttons-became-one-query))
2. **Epics drop the AND because an epic must commit.** In
   `approve OR reject OR feedback` the commit is folded into approve, because an AND
   member is a checkbox and an epic's commit is not optional. Rule: *only optional work
   goes in an AND.* ([Epic](#the-epic-gate-why-the-and-disappears))
3. **Most of the plan gate is not in the query.** Plan Decisions are typed *inputs*
   that ride along with whichever branch you pick. *Edit plan* is an *action*, not an
   answer. `%auto` is a *rule that presses the default*. None of them adds a branch.
   ([Not in the query](#what-is-not-in-the-query))

One measured fact gives the record its honest punchline: on apollo, **641 of 645**
answered tale gates took the default `approve+commit`, and **71%** were answered by
`%auto`. The five-answer menu almost always collapses to one keystroke, or none.
([Usage](#how-the-plan-gate-is-actually-answered))

## The figure

**Reader question:** Where does each plan-gate answer go?

![Where does each plan-gate answer go?](plan_gate_algebra_record__cld_figure.png)

*Figure: every answer to `(approve AND commit) OR reject OR feedback` names its next
turn. Which of the two ticked boxes you leave ticked decides whether the plan is
committed and whether a coder launches. Feedback launches a replanner in the same
session. Reject, or no answer at all, launches nothing.*

Source: `plan_gate_algebra_record__cld_figure.mmd` (this directory). Rendered with
mermaid-cli 12.0.0 using the PDF-mirroring config (the no-sandbox Puppeteer fallback
was needed on apollo). The SVG measures 818.7 × 700 px, a fit of 79.7%. Every box and
edge comes from `src/sase/plan_gate_turn/create.py: plan_gate_turn_block` (statuses,
prompts, forks) and `src/sase/plan_approval_choices.py:
plan_approval_protocol_for_selection` (`commit_plan` = "commit" ticked, `run_coder` =
"approve" ticked).

## The tale plan gate, term by term

`src/sase/_plan_gate_metadata.py: plan_gate_query` holds the whole query:

```python
def plan_gate_query(tier: PlanGateTier) -> str:
    if tier == "epic":
        return "approve OR reject OR feedback"
    return "(approve AND commit) OR reject OR feedback"
```

The options, from `src/sase/plan_gate.py: _plan_gate_option` and
`_plan_gate_metadata.py: plan_gate_option_label/icon`:

| Option | TUI label | Branch | Default | Typed input | What it means |
| --- | --- | --- | --- | --- | --- |
| `approve` 🚀 | "Launch coder agent" | AND member | ticked | `coder_prompt`, `coder_model`, `wait` (+ `decision_*`) | `run_coder = true` |
| `commit` 💾 | "Commit plan file to the plans sidecar" | AND member | ticked | same fields (both members receive the same input) | `commit_plan = true` |
| `reject` ❌ | "Reject" | singleton OR | — | none | `action: reject` |
| `feedback` 💬 | "Send Feedback" | singleton OR | — | `feedback` text, **required** (+ `decision_*`) | `action: reject` + feedback text |

How these pieces appear to the reviewer:

- **The primary branch.** The bundle names `primary_branch: [approve, commit]`, and
  the AND group's submit control is labelled **Tale** (`TALE_PLAN_SUBMIT_GROUP`). In the
  TUI, Space toggles the focused AND member and Enter submits the primary branch
  (docs: `docs/reference/automation/notification-gates.md`, key table). So the default
  answer is a single keystroke.
- **Every option is a command.** Each option's argv is `commands/<option_id>`, a hashed
  Python wrapper. Each approving command re-runs plan validation
  (`require_plan_approval_validation`) on the bundle's copy of the plan, so **a plan
  that fails `sase plan validate` cannot be approved**. Reject and feedback skip
  validation.
- **Feedback is a kind of reject.** Its result is `{"action": "reject", "feedback":
  ...}` (`_plan_approval_protocol.py: plan_response_json_for_selection`). Feedback
  never approves anything.
- **Where the side effects happen.** The commands only validate and emit a protocol
  fragment. The host does the real work (stamping decisions, archiving the plan into the
  plans sidecar) before it publishes the terminal response
  (`plan_approval_actions.py: prepare_plan_terminal_response`). At blog altitude,
  "commit saves the plan" is accurate. Just don't say the *command* itself performs the
  git commit.

## Five answers, eight routes

The route table is the gate turn's `turn.branches` block (`plan_gate_turn/create.py`),
read against the selection → protocol mapping (`plan_approval_choices.py`):

| Answer (route key) | Status shown | Plan committed? | Next turn | Fork |
| --- | --- | --- | --- | --- |
| `approve+commit` ★ default | TALE APPROVED | yes | coder (`<session>--code`, prompt "Implement the approved plan.") | `none`: fresh context |
| `approve` | PLAN APPROVED | no ("No SDD commit; run coder") | coder | `none` |
| `commit` | PLAN COMMITTED | yes | **nobody**, the plan is saved for later | — |
| `reject` | PLAN REJECTED | no | nobody | — |
| `feedback` | FEEDBACK | no | replanner (`<session>--plan-<n>`) | `session`: continues the planner's conversation |
| `timeout` (24 h default) | PLAN TIMED OUT | no | nobody | — |
| `stopped` | PLAN CANCELLED | no | nobody | — |
| `failed` (and `lost`) | PLAN FAILED | no | nobody | — |

The answer count follows the earlier record's formula Σ(2^|branch| − 1) = 3 + 1 + 1 =
5. The other three routes are the reserved unanswered keys
(`GATE_TURN_RESERVED_BRANCHES`), and `lost` settles as `failed`
(`gate_turn/followup_policy.py`).

What the table adds to the earlier record:

- **The plan gate is the only gate whose subsets route.** Route keys made from AND
  subsets are reserved to `plan` and `epic_plan` (`SUBSET_BRANCH_GATE_KINDS`,
  `notification_gates/model_turn.py:35`). A custom gate can only route on a whole
  branch. In the plan gate, `approve+commit`, `approve`, and `commit` are three
  different outcomes, and only the one that leaves `approve` ticked starts an agent.
- **A session reads like a transcript.** One plan cycle is three turns:
  `xx--plan` (agent) → `xx--gate` (the gate turn, "the human's move" in the glossary) →
  `xx--code` (agent). A real gate-turn record from `sase gate list`:
  `creator_agent: hn--plan`, `member_agent_name: hn--gate`,
  `followup_agent: hn--code`, `followup_outcome: launched`.
- **Feedback accumulates.** The replanner's prompt is rebuilt from the original
  planner prompt, *every* feedback bullet in the replan chain (oldest first), the Q&A
  rounds, and any changed decision values
  (`plan_gate_turn/followup.py: _feedback_next_action`). Feedback goes back into the
  same plan; it doesn't start a fresh one.
- **The coder starts clean; the replanner doesn't.** The coder branch uses `fork:
  none` and the feedback branch uses `fork: session`. That asymmetry is deliberate and
  worth one sentence: the planner's conversation is context for revising the plan, but
  the approved plan file is the *only* context for implementing it.

## The epic gate: why the AND disappears

| | Tale (`plan`) | Epic (`epic_plan`) |
| --- | --- | --- |
| Query | `(approve AND commit) OR reject OR feedback` | `approve OR reject OR feedback` |
| Answers | 5 | 3 |
| Routes | 8 | 6 |
| Approve label | 🚀 Launch coder agent | ✅ Epic |
| Approve means | `commit_plan` and `run_coder` from the ticked boxes | always `("epic", commit_plan=True, run_coder=True)` |
| What runs next | coder turn from the gate turn | **no follow-up agent** (`approve` branch has `prompt: None`); the host starts `sase bead work <plan> --yes` under a sase monitor, which launches the phase agents |
| Approve inputs | `coder_prompt`, `coder_model`, `wait` | `epic_launch_mode` (`launch` / `detached` / `skip`), `wait`, `capacity` |

The epic has no `commit` checkbox because an epic approval *always* commits
(`plan_approval_protocol_for_selection` hard-codes `commit_plan=True` for epics).
Making commit an AND member would let the reviewer untick something that must happen.
That makes a clean companion rule to "AND means *can be combined*, never *mandatory*":
**mandatory work belongs inside an option; only optional work becomes a checkbox.**
The epic's real variation moved out of the query and into typed inputs on its single
approve option.

Before 2026-07-17 the epic gate's choices were `("epic", "reject", "feedback")`. The
migration renamed `epic` to `approve` so both tiers share option ids.

## What is not in the query

These three are the plan gate's real power, and each lives *outside* the OR/AND menu.
Keeping them out is what keeps the menu five answers long.

**1. Plan Decisions are inputs, not branches.** A plan can declare typed `decisions:`
in its frontmatter (toggles and choices). At gate build they are frozen into
`payload.decisions` and compiled into `decision_<id>` input fields on the tale's
`approve`, `commit`, and `feedback` (the epic's `approve` and `feedback`)
(`plan_gate.py: _build_plan_gate_spec`; gate docs § Plan Decisions). They ride along
with whichever branch you pick:

- On approval, the answers plus `decided_by` / `decided_via` are stamped into the
  durable plan.
- On feedback, changed values reach the replanner as *provisional* choices.
- Disagreeing values across ticked options fail as `decision_conflict` before anything
  runs.
- Decision ids may not be `approve`, `commit`, `reject`, `feedback`, `coder_prompt`,
  `coder_model`, `wait`, `epic_launch_mode`, or `capacity`
  (`docs/reference/work-units/plan-format.md`). Options, inputs, and decisions share
  one namespace, so a decision can never shadow a branch.

**2. *Edit plan* is an action, not an answer.** Both tiers declare one repeatable
`edit_file` action (`edit_plan`, key `e`, `edit_target: "origin"`). It opens the durable
plan under `~/.sase/plans/` and accepts the edit only when `sase plan validate` passes.
Actions never write `response.json`. One sharp detail worth a clause: **while an
unaccepted edit exists, every submit control is disabled, reject included** (gate docs
§ Gate actions). The reviewer can't answer a gate about a plan they've half-changed.

**3. `%auto` is a rule that presses the default.** For `plan`, the auto selection is
`["approve", "commit"]`; for `epic_plan` it is `["approve"]`
(`autonomy/record.py: _GATE_STANDARD_REQUESTS`). It runs through the same executor
with `source: auto_resolution`. Its scope:

- `%auto:tale` covers tale plans only, `%auto:epic` covers epics only, and bare
  `%auto` covers both (`plan_auto_covers_tier`). A cross-tier argument parks the gate
  as manual.
- Only `plan`, `epic_plan`, and `question` can auto-resolve at all
  (`autonomy/gates.py: GATE_AUTO_CAPABILITIES`). Privileged kinds (launch, sudo,
  custom, triage) never do. Don't write "any gate can answer itself."

## How it looks: one query, every surface

`sase gate show` on a real, answered tale gate (trimmed; decision rows elided):

```text
Gate plan/00608afb-67aa-47f5-ad00-e9ac92643949 · answered
Query: (approve AND commit) OR reject OR feedback
Policy: ✋ tale plan waits for you · manual · manual
Branches
  ★ approve AND commit
    reject
    feedback
Decisions
  … four typed decisions with defaults …
Decision
  🚀 approve — Launch coder agent
  💾 commit — Commit plan file to the plans sidecar
  ❌ reject — Reject
  💬 feedback — Send Feedback · feedback required
Actions
  ✏️ [e] edit_plan — Edit plan · edit_file · edits origin
Gate Turn
  TALE → TALE APPROVED · workspace inherit
Gate Turn Runtime
  answered · TALE APPROVED · member cx--gate
  follow-up: cx--code (launched)
```

The same answer from a shell (from `docs/reference/work-units/plan-format.md`). The
algebra is visible in the flags: two `-o` flags tick the two AND members.

```bash
sase gate answer -k plan -i REQUEST_ID -o approve -o commit \
  --set decision_grouping=mode
```

## History: six buttons became one query

- **By 2026-07-10**, in `~/bob/sase_cmd.md` (later renamed `sase_gate.md`), Bryan
  wrote: *"Sase plan notifications are just a special type of sase cmd notification!
  `(approve OR reject OR feedback) AND commit`."* The formula is in the file's first
  git commit (`1b6b704b1`, 2026-07-10), beside notes dated as early as 2026-06-14. As
  the gate-algebra report noted, that grammar is illegal today and would commit on
  reject.
- **2026-07-16** (`763bf73edc`, sase-6e.6): plan approvals migrate onto notification
  gates.
- **Before 2026-07-17**, the tale gate's closed choice set was
  `("approve", "run", "tale", "commit", "reject", "feedback")`, plus two add-on
  "extras" (`commit_plan`, `run_coder`). The presets
  (`git show f072f8a824^:src/sase/plan_gate.py`, `plan_gate_preset_extra_ids`) were:
  `approve` → run coder, `run` → run coder (identical), `tale` → commit + run,
  `commit` → commit.
- **2026-07-17** (`789cbfe5d7` and `f072f8a824`, sase-6p.1 and sase-6p.3): the option
  query lands and the tale gate becomes `(approve AND commit) OR reject OR feedback`.
  Six choices and two extras collapse into four options. The duplicate button
  disappears because the three non-empty subsets of `{approve, commit}` are exactly
  tale, run, and commit. `plan_approval_selection_for_choice` still accepts `tale` and
  `run` as local aliases and maps them onto those subsets.
- **2026-08-07** (`0c971ff810`): operations become repeatable gate actions. *Edit
  plan* becomes something you can run as many times as you like without answering.
- **2026-08-27** (`32da1f3d2d` and `ba50cee207`): plan approval becomes a turn-backed
  handoff with the eight-route table, and subset route keys start settling correctly.

That gives the draft its "simple, not simpler" paragraph. Bryan's instinct put
`commit` *outside* the OR, so it would happen whatever you chose. The shipped query puts
it *inside* the approve branch as an optional checkbox. That is why reject is safe, and
why "save this plan, don't build it yet" became expressible.

## How the plan gate is actually answered

These are dated snapshots from apollo for `## Notes` only, not for the claim. The
bundles cover 2026-09-01 to 2026-12-05; older bundles were not retained, and other
machines were not checked.

| | Tale (`plan`) | Epic (`epic_plan`) |
| --- | --- | --- |
| Bundles | 655 | 323 |
| Answered | 645 | 322 |
| Default branch taken | **641** `approve+commit` (99.4%) | **319** `approve` (99.1%) |
| Other answers | 3 `reject`, 1 `commit`, 0 `approve`-only, 0 `feedback` | 3 `reject`, 0 `feedback` |
| Answered by `%auto` | 457 (70.9%) | 198 (61.5%) |
| Answered from the TUI | 188 (176 `tui` + 12 legacy `plan_response`) | 124 |
| Carrying Plan Decisions | 167 (25.5%) | 156 (48.3%) |
| Edit-plan action runs in journals | 0 | 0 |

The gate-turn records from `sase gate list --all --json`, which start with the
2026-08-27 handoff, agree: 340 TALE APPROVED, 1 PLAN COMMITTED, 1 PLAN REJECTED,
185 EPIC APPROVED, 2 EPIC REJECTED, and **no FEEDBACK** routes.

How to read it:

- **The defaults carry the load.** The AND branch's value isn't that Bryan picks
  subsets often. It lets the one common answer be a single keystroke or a `%auto` rule,
  while "save it for later" (`commit` alone) and "just build it" (`approve` alone)
  stay one Space-press away instead of being extra buttons.
- **Feedback was never chosen in this window.** That is worth a candid line, or a
  question back to Bryan (see below). Either plans rarely need a revision round, or
  revision happens another way: reject and re-prompt, hijack, or the Edit action
  (which the journals show unused).

## Placement and scope next to the neighbours

| Record | Owns | This record must not repeat |
| --- | --- | --- |
| *A Gate Is an OR of ANDs* | the grammar, the answering rule, choose-then-run, partial failure | the grammar and the Σ formula itself (cite it; don't re-derive it) |
| *A Gate Never Blocks an Agent* | the lifecycle: the host owns the wait | turns ending, runner slots |
| *Plan Mode is a Gate* | *why*: plan mode is one instance of a general primitive | "durable, command-backed … until a human or rule answers" |
| **The Plan Gate Has Five Answers** (new) | *exactly which* gate: the query, five answers, eight routes, the epic contrast, inputs vs actions vs `%auto` | — |
| *Plans That Scale* (🎨 Artifacts) | tales/epics as schema-validated plans with `decisions:` | plan-file schema details. Mention Decisions only as "inputs riding a branch" and link there |

The earlier report's optional neighbour edit (add a note to *Plan Mode is a Gate* that
plan mode is literally `(approve AND commit) OR reject OR feedback`) is now
**superseded by this record**. Link to the new record from *Plan Mode is a Gate*
instead of restating it.

Governing decisions: I read the decisions roster. Only `decisions:gates-never-block`
(partly superseded by `decisions:handoffs-end-through-host-completion`) bears on plan
gates, and it governs the neighbour record's lifecycle territory, not this claim. The
glossary entries **Gate Turn**, **Sase Gate**, **Sase Monitor**, and **Sase Agent
Session** were checked for vocabulary; "a gate turn is the human's move" comes from
the **Sase Turn** entry.

## Draft material

### Claim alternates

| Title | Claim | Trade-off |
| --- | --- | --- |
| **The Plan Gate Has Five Answers** (recommended) | "A plan gate is (approve AND commit) OR reject OR feedback: five answers, and each picks the next turn — a coder, a replanner, or nobody." | Counts something, so it pays off the algebra. 24 words. Sorts last in Gates. |
| *Three Doors, Two Checkboxes* | "Approving a plan is three doors and two checkboxes: approve launches a coder, commit saves the plan, and both start ticked, so Enter or %auto does both." | Most in-voice, and echoes *Finalizers*' "valid doors". 26 words. Never names the query, so it relies on the body. Sorts last. |
| *A Plan Gate Has Five Answers* | same claim as the recommendation | Sorts *between* *A Gate Never Blocks an Agent* and *Plan Mode is a Gate*. Use it if Bryan wants the worked instance before the "why it's an instance" record. |
| *Plan Gates in Gate Algebra* | "Plan approval is the query (approve AND commit) OR reject OR feedback; epics drop the AND because an epic must always commit." | Leads with the epic contrast instead of routing. Sorts before *Plan Mode is a Gate*. |

### Body draft (first person, for the record's `## Draft`)

> Plan mode is a gate, so here it is in the algebra from [[A Gate Is an OR of ANDs]]:
>
> `(approve AND commit) OR reject OR feedback`
>
> Three ways out. The first is two checkboxes: **approve** launches a coder agent, and
> **commit** saves the plan file to my plans sidecar. Both start ticked, so Enter (or
> `%auto`) does both. Untick commit and the coder builds a plan nobody archives. Untick
> approve and the plan is saved for later with no agent at all. That's 3 + 1 + 1 = five
> answers. Before the query existed, saying the same thing took six buttons and two
> toggles, and two of those buttons did exactly the same thing.
>
> Every answer picks the next turn. Approve hands the plan to a fresh coder. Feedback
> hands every note I've written so far to a replanner that continues the planner's
> conversation. Reject, a timeout, or a cancel launches nothing.
>
> Epics drop the AND. An epic always commits, so commit lives inside approve: mandatory
> work can't be a checkbox. What varies instead are typed inputs, like whether to launch
> the epic's agents now.
>
> The best parts aren't in the query at all. Plan Decisions are typed inputs that ride
> whichever branch I pick. *Edit plan* is an action, which I can run as often as I like
> and which never answers the gate. While my edit fails `sase plan validate`, every
> button is locked, even Reject.

The shell picture from the gate-algebra report fits *this* record better than its
original target, because its `case` arms are this gate's route table:

```sh
case "$(ask_me '(approve AND commit) OR reject OR feedback')" in
  approve+commit) commit_plan; next coder ;;     # TALE APPROVED (the default)
  approve)        next coder ;;                  # PLAN APPROVED: plan not archived
  commit)         commit_plan ;;                 # PLAN COMMITTED: no agent
  reject)         ;;                             # PLAN REJECTED
  feedback)       next replanner ;;              # same session, all feedback so far
  timeout|stopped|failed) ;;                     # nobody answered: nothing launches
esac
```

### `## Notes` bullets (the album dates them)

- Query lives in `_plan_gate_metadata.py: plan_gate_query`. Tale:
  `(approve AND commit) OR reject OR feedback`. Epic: `approve OR reject OR feedback`.
- Five answers plus timeout/stopped/failed = eight routes (tale). Three answers plus
  three = six (epic). Only plan kinds may route on AND subsets (`SUBSET_BRANCH_GATE_KINDS`).
- `approve` = run coder, `commit` = archive the plan. `commit` alone = PLAN COMMITTED
  with no agent. `approve` alone = coder without archiving.
- The coder starts fresh (`fork: none`). The feedback replanner continues the planner
  session (`fork: session`) with every feedback bullet in the chain.
- Epic approve hard-codes the commit; the host starts `sase bead work <plan> --yes`
  under a sase monitor. Launch mode, `wait`, and `capacity` are inputs, not branches.
- Plan Decisions compile to `decision_<id>` inputs on approve/commit/feedback. They are
  inputs, not branches, and conflicting values fail before anything runs.
- *Edit plan* is a repeatable action (key `e`) on the origin file. Unvalidated edits
  lock every submit control, reject included.
- `%auto` presses the primary branch through the same executor. Only plan, epic plan,
  and question gates can auto-resolve.
- History: 2026-07-10 inverted formula in `sase_cmd.md`. 2026-07-17 the six tale choices
  (`approve`, `run`, `tale`, `commit`, `reject`, `feedback`) plus two extras became four
  options. 2026-08-07 Edit became an action. 2026-08-27 the eight-route handoff.
- apollo snapshot (2026-09-01 → 2026-12-05): 641/645 tale answers `approve+commit`,
  71% by `%auto`. 319/322 epic answers `approve`, 62% by `%auto`. Zero feedback routes.

## Accuracy traps for the eventual draft

| Tempting sentence | Why it's wrong | Say instead |
| --- | --- | --- |
| "Approve commits the plan." | `commit` commits; `approve` only launches the coder. | "Approve launches a coder; commit saves the plan." |
| "Feedback is a soft approve." | Feedback's protocol is `action: reject` with text. Its decision values are provisional. | "Feedback sends the plan back with notes." |
| "The epic gate has a commit option." | It doesn't. The commit is hard-coded into epic approve. | "An epic always commits." |
| "The gate's commands commit and launch." | The commands validate and emit protocol JSON. The host archives the plan and the gate turn launches the coder. | "Answering commits the plan and launches the coder." |
| "%auto approves gates." | Only plan, epic plan, and question kinds, and only with a covering `%auto` argument. | "%auto presses a plan gate's default branch." |
| "Eight answers." | Five answers. The other three routes are *unanswered* outcomes. | "Five answers, eight routes." |
| "Decisions are extra options." | They're typed inputs on the chosen branch. | "Decisions ride the branch you pick." |

## Open questions for Bryan

1. **Feedback is unused on apollo since September.** Is that because plans are good
   enough, or because you revise some other way (reject and re-prompt, hijack, or a
   fresh `/sase_plan`)? Your answer is a better closing line than any statistic.
2. **Should the record mention `approve` alone at all?** It has never been chosen in
   the retained data. Keep it for the algebra's sake (five answers), or present the
   menu as "the default, save-for-later, reject, or feedback"?
3. **Walk order:** worked instance *after* *Plan Mode is a Gate* (recommended title),
   or before it (*A Plan Gate Has Five Answers*)?

## Sources and provenance

- **sase `05cb9970cf`** (this workspace):
  - `src/sase/_plan_gate_metadata.py`: `plan_gate_query`, `plan_gate_option_ids`,
    `plan_gate_edit_operation`, labels and icons, `plan_auto_covers_tier`.
  - `src/sase/_plan_gate_shared.py`: option ids, `TALE_PLAN_SUBMIT_GROUP`.
  - `src/sase/plan_gate.py`: `_build_plan_gate_spec` (primary branch, groups,
    operations, resources, decisions), `_plan_gate_option`, `_plan_input_schema`,
    `_plan_result_schema`.
  - `src/sase/_plan_gate_command.py`: `execute_plan_gate_command` (re-validation,
    epic launch modes).
  - `src/sase/_plan_gate_envelope.py`: `translate_plan_gate_response`, `decided_by` /
    `decided_via`.
  - `src/sase/plan_approval_choices.py`: `plan_approval_protocol_for_selection`,
    `plan_approval_selection_for_choice`, consequence text.
  - `src/sase/_plan_approval_protocol.py`: `plan_response_json_for_selection`.
  - `src/sase/plan_approval_actions.py`: `prepare_plan_terminal_response` (host
    archive).
  - `src/sase/plan_gate_turn/create.py`: `plan_gate_turn_block` (all routes),
    `_coder_branch`, `_feedback_branch`.
  - `src/sase/plan_gate_turn/followup.py`: `plan_next_action`,
    `_feedback_next_action`.
  - `src/sase/notification_gates/model_turn.py`: `SUBSET_BRANCH_GATE_KINDS`,
    `_valid_branch_keys`, `GATE_TURN_RESERVED_BRANCHES`, 24 h default timeout.
  - `src/sase/gate_turn/followup_policy.py`: `_settlement_branch_key`, `lost` →
    `failed`.
  - `src/sase/gate_turn/followup.py`: `_fork_target`.
  - `src/sase/autonomy/record.py`: `_GATE_STANDARD_REQUESTS`.
  - `src/sase/autonomy/gates.py`: `GATE_AUTO_CAPABILITIES`.
  - `src/sase/_plan_approval_epic.py`: `prepare_epic_launch`.
  - `src/sase/bead/epic_launch.py`: `build_epic_launch_argv`.
  - `docs/reference/automation/notification-gates.md`: key table, Plan Decisions, Gate
    actions, front doors.
  - `docs/reference/work-units/plan-format.md`: reserved decision ids,
    `sase gate answer` example.
- **sase history:** `763bf73edc` (2026-07-16), `789cbfe5d7` and `f072f8a824`
  (2026-07-17, including the pre-image `f072f8a824^:src/sase/plan_gate.py`),
  `0c971ff810` (2026-08-07), `32da1f3d2d` and `ba50cee207` (2026-08-27).
- **bob vault:**
  - The album itself: `~/bob/sase_blog_zettel.md` and the three Gates records.
  - `~/bob/sase_gate.md`, formerly `sase_cmd.md`; first commit `1b6b704b1`,
    2026-07-10.
  - `bob records new … -d`, a dry run only. Nothing was written to the vault.
- **Live data (apollo):**
  - A read-only tally of `request.json`, `response.json`, and `journal.jsonl` across
    655 `plan` and 323 `epic_plan` bundles.
  - `sase gate list --all --json` (617 gate turns, 529 of them plan or epic).
  - `sase gate show -k plan -i 00608afb-67aa-47f5-ad00-e9ac92643949`.
- **Memory:** `roster:decisions`, and glossary entries for Gate Turn, Sase Gate, Sase
  Monitor, Sase Agent Session, and Sase Turn (audited reads).
- **Prior research:** `202612/gate_algebra_record/gate_algebra_record.md` (the
  consolidated gate-algebra report this record builds on).
- **Figure:** `plan_gate_algebra_record__cld_figure.{mmd,svg,png}` in this directory.
