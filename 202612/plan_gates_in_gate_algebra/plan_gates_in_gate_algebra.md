# The plan gate in gate algebra — consolidated research

> **Research query:** Research to help write a new record for the `sase_blog_zettel`
> album's Gates section, one that expands on the previous record by explaining plan
> gates in the terminology and algebra introduced by the earlier gate-algebra research
> (`gate_algebra_record.md`).

![Infographic: The Plan Gate Has Five Answers — the tale query (approve AND commit) OR reject OR feedback, its five answers and eight routes, the epic gate dropping the AND, and what lives outside the query](plan_gates_in_gate_algebra_infographic.png)

## Bottom line

Mint **one** new seed record: the algebra record defined the shape, and this record
**solves one query by hand** — the tale plan gate, the only built-in that uses AND and
the one that uses everything else the algebra record deferred (subset routing, an Edit
action that never answers, `%auto`, typed inputs, the unanswered axis).

**Recommended record:**

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "The Plan Gate Has Five Answers"
status: seed
section: gate
claim: "A plan gate is (approve AND commit) OR reject OR feedback: five answers, and each picks the next turn — a coder, a replanner, or nobody."
```

The title and claim are cld's; [three of four researchers converged on a "five answers"
title](#walk-placement-is-the-one-real-disagreement). The claim is ~24 words (the two
live gate claims are 23 and 26; album median ~28), has no backticks and no `|` (both
render badly in the `[!records]` callout), and names the query, the count, and the
routing payoff in one breath. "Plan gate" without "tale" is literal: in code the kind
`plan` *is* the tale tier; epics are the separate kind `epic_plan` and live in the
body. Create it with `bob records new` or `@sase_blog_zettel/` capture; never
hand-write the walk line:

```bash
bob records new sase_blog_zettel 'The Plan Gate Has Five Answers' \
  -s status=seed -s section=gate \
  -s 'claim=A plan gate is (approve AND commit) OR reject OR feedback: five answers, and each picks the next turn — a coder, a replanner, or nobody.'
```

**The mental model the record teaches** (every clause re-verified by the lead against
sase `master` at `05cb9970cf`, the same SHA all four researchers pinned):

1. **The query:** `(approve AND commit) OR reject OR feedback` — three ways out, and
   the first is two checkboxes, both ticked by default. `approve` 🚀 is "Launch coder
   agent"; `commit` 💾 is "Commit plan file to the plans sidecar."
2. **The three meanings of the AND branch** — the one thing the algebra record's toy
   query could not show: `approve+commit` commits the plan *and* launches a coder;
   `approve` alone launches a coder without committing; `commit` alone saves the plan
   and launches **nobody**. AND means *can be combined*, never *mandatory*.
3. **[Five answers, eight routes](#the-verified-model):** Σ(2^|branch|−1) = 3+1+1 = 5
   answers, plus the three reserved unanswered keys (`timeout`, `stopped`, `failed`) =
   8 routes. Only the answers that keep `approve` ticked start an agent; feedback
   starts a replanner; everything else starts nobody.
4. **[Epic drops the AND](#the-epic-gate-and-why-the-and-disappears)**
   (`approve OR reject OR feedback`) because an epic approval *always* commits — the
   companion rule to the algebra card: **mandatory work belongs inside an option; only
   optional work becomes a checkbox.**
5. **[The rest is not in the query](#what-is-not-in-the-query):** Plan Decisions are
   typed inputs riding whichever branch you pick, *Edit plan* is a repeatable action
   that never answers, and `%auto` is a rule that presses the default branch through
   the same executor.

## Where each answer goes

**Reader question:** Where does each plan-gate answer go?

![Where does each plan-gate answer go?](plan_gate_algebra_record__cld_figure.png)

*Figure: every answer to `(approve AND commit) OR reject OR feedback` names its next
turn. Which of the two ticked boxes you leave ticked decides whether the plan is
committed and whether a coder launches. Feedback launches a replanner in the same
session. Reject, or no answer at all, launches nothing.*

Carried over from cld (`plan_gate_algebra_record__cld_figure.mmd` in this directory;
mermaid-cli 12.0.0, PDF-mirroring config). The lead re-measured the SVG at
818.7 × 700 px, fit 79.7%, and re-verified every node and edge against the live route
table this turn. grk's `plan_gate_five_answers__grk.png` (558.9 × 856 px, fit 100%)
answers the narrower question "what are the five answers of a tale plan gate?" if a
second figure is ever wanted — note it colors `commit` with the risk class, which
slightly miscues a perfectly good save-for-later answer.

## The Gates section today and the hole this record fills

The album now has 67 zettels and exactly three `section: gate` records; all four
researchers read them the same way:

| Existing record | Sentence it owns | What it leaves open |
| --- | --- | --- |
| `a_gate_is_an_or_of_ands` | The shape: OR names ways out, AND names the independently selectable commands on one way; answer a non-empty subset of one branch in order. | Uses a non-plan example on purpose; parked the plan query as a cross-link payoff. |
| `a_gate_never_blocks_an_agent` | The lifecycle: the host owns the wait. | Says nothing about what is decided. |
| `plan_mode_is_a_gate` | Plan mode is one *instance* of a durable, command-backed primitive. | Never writes the query, counts the answers, or explains what ticking `commit` alone does. |

The missing record is the **worked example**: the query written out, the five answers
counted, the routes named. It also supersedes the algebra consolidation's [optional
neighbour edit](#optional-neighbour-notes) ("add the query as a note to *Plan Mode is
a Gate*") — link from that record to this one instead of restating it.

**Scope hygiene** (so four records don't repeat each other):

- Cite the algebra card for the grammar and the Σ formula; don't re-derive either.
- Don't restate OR-vs-`||` or choose-then-run pedagogy — own the *plan* consequence of
  each (commit-without-coder, coder-without-commit) instead.
- Leave turns, blocking, and runner slots to the never-blocks card (governing
  decisions: `decisions:gates-never-block`, partly superseded by
  `decisions:handoffs-end-through-host-completion`; the lead re-read the decisions
  roster and the four gate-adjacent strands — they govern that neighbour's territory,
  not this claim).
- Leave the plan-file schema and `decisions:` frontmatter to *Plans That Scale*
  (🎨 Artifacts); mention Plan Decisions only as "typed inputs riding the branch."

## Walk placement is the one real disagreement

The album walks `walk_by: section`, then title order; there is no order field. The
four titles sort into two different slots relative to *Plan Mode is a Gate*:

| Proposal | Sorts | Section reads |
| --- | --- | --- |
| cld: **The Plan Gate Has Five Answers** | last (T > P; dry-run verified) | shape → lifecycle → "plan mode is an instance" → the instance worked out |
| grk: *A Plan Gate Is Five Answers* | third, before *Plan Mode* | shape → lifecycle → worked example → instance slogan as payoff |
| cdx: *A Tale Plan Gate Has Five Answers* | third | same as grk |
| mus: *Plan Approval Is the Fully Loaded Gate* | fourth, just before *Plan Mode* ("Approval" < "Mode") | mus himself called this a one-slot inversion of the ideal generic-before-detail order |

**Lead adjudication: after *Plan Mode is a Gate*** (cld's slot). The existing record
establishes *that* plan approval is a gate; this one says *which* gate, exactly — so
detail increases monotonically through the section, and the draft's natural opening
("Plan mode is a gate, so here it is in the algebra…") presumes the reader has just
read the slogan. mus's own reasoning favors this order even though his title didn't.
If Bryan prefers the worked example before the slogan, grk's *A Plan Gate Is Five
Answers* is the clean way to get slot three — rename, don't add an order field.

## The verified model

Every load-bearing claim was made independently by at least two researchers (cdx and
mus additionally ran read-only probes through the live parser, selector, and protocol
mapper) and re-verified by the lead this turn at `05cb9970cf` by executing
`plan_gate_turn_block`, `plan_approval_protocol_for_selection`, and
`_GATE_STANDARD_REQUESTS` directly.

**The query** (`src/sase/_plan_gate_metadata.py: plan_gate_query`, pinned by
`kind_validation/plan.py`):

```python
def plan_gate_query(tier: PlanGateTier) -> str:
    if tier == "epic":
        return "approve OR reject OR feedback"
    return "(approve AND commit) OR reject OR feedback"
```

Branches parse to `(('approve', 'commit'), ('reject',), ('feedback',))`. The bundle
names `primary_branch: [approve, commit]` (the TUI ★; acceptance never depends on it),
the AND group's submit control is labelled **Tale**, and every option is a hashed
`commands/<option_id>` wrapper fed JSON on stdin. Each approving command re-runs plan
validation, so **a plan that fails `sase plan validate` cannot be approved**; reject
and feedback skip validation.

**Five answers, eight routes** — the lead executed the turn block and got exactly this
table (statuses, forks, and prompts verbatim):

| Answer (route key) | Status | Plan committed? | Next turn | Fork |
| --- | --- | --- | --- | --- |
| `approve+commit` ★ default | TALE APPROVED | yes | coder ("Implement the approved plan.") | `none`: fresh context |
| `approve` | PLAN APPROVED | no | coder | `none` |
| `commit` | PLAN COMMITTED | yes | **nobody** — saved for later | — |
| `reject` | PLAN REJECTED | no | nobody | — |
| `feedback` | FEEDBACK | no | replanner ("Revise the plan using the reviewer feedback.") | `session`: continues the planner's conversation |
| `timeout` (24 h default) | PLAN TIMED OUT | no | nobody | — |
| `stopped` | PLAN CANCELLED | no | nobody | — |
| `failed` (and `lost`) | PLAN FAILED | no | nobody | — |

Protocol mapping (`plan_approval_choices.py`, lead-executed): `approve` in the
selection ⇒ `run_coder=True`; `commit` in the selection ⇒ `commit_plan=True`. The
five answers are **selection shapes**, not buttons or payloads — typed inputs can
distinguish many concrete submissions within one shape (cdx's qualification).

What the table adds to the algebra record:

- **The plan gate is the only gate whose subsets route.** Route keys made from AND
  subsets are reserved to `plan` and `epic_plan`
  (`SUBSET_BRANCH_GATE_KINDS`, `notification_gates/model_turn.py:35`; lead-verified).
  A custom gate routes per whole branch. Here `approve+commit`, `approve`, and
  `commit` are three different outcomes, and only the ones that keep `approve` ticked
  start an agent.
- **The coder starts clean; the replanner doesn't.** `fork: none` vs `fork: session`
  is deliberate and worth one sentence: the planner's conversation is context for
  *revising* the plan, but the approved plan file is the only context for
  *implementing* it. One plan cycle reads `xx--plan` → `xx--gate` → `xx--code`.
- **Feedback is a kind of reject.** Both option commands emit `action: "reject"`;
  feedback adds required text, and it is the **branch key**, not that JSON field,
  that launches the replanner. Feedback accumulates: the replanner's prompt is rebuilt
  from the original prompt plus every feedback bullet in the chain, oldest first.
- **Unanswered keys are explicit-only:** "a gate that nobody answered never silently
  spawns an agent" (`followup_policy.py`); the tale block sets all three to
  `prompt: None`.

**The execution staircase** (cdx) — why "save and run" and the generic ordered-execution
algebra agree, and the sequence the record must not scramble:

```text
choose {approve, commit}
→ record decision acceptance
→ execute selected option commands in query order
→ host archives the plan, publishes the terminal response
→ continue to the coder
```

The option commands only validate and emit protocol JSON; the **host** archives the
plan before the terminal response, and the **gate turn** launches the coder. Say
"answering commits the plan and launches the coder," never "the commands commit and
launch."

**Accepted is still not completed**, with one plan-specific softener: a tale selection
that includes `commit` probes the git remote credential **before** the decision is
accepted (`preflight_plan_archive_credential`, called from the adapter's
`preflight_decision`), so a known-dead credential refuses the answer while the gate is
still pending instead of failing it after acceptance. Only an explicit `denied`
refuses — an offline or unknowable remote does not block (lead-verified; grk's
finding). After acceptance the usual caveats hold: the receipt lands before execution
publishes, an archive can still fail (the archive-failure test keeps the receipt and
withholds the terminal response), there is no atomic transaction and no exactly-once
promise. [The plan-archive acceptance diagram](#figure-plan-archive-acceptance) traces
where a commit-selecting tale answer can fail before and after acceptance: a denied
credential leaves the gate pending, while a failed archive keeps the receipt.

<div id="figure-plan-archive-acceptance">

```mermaid
---
title: "Plan archive: pending or accepted?"
accTitle: "Credential refusal versus archive failure"
accDescr: "For a tale answer including commit, explicit credential denial refuses the answer before acceptance. Otherwise the answer can be accepted; later archive failure preserves the receipt and withholds the terminal response. This figure isolates those two failure boundaries."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 24
    wrappingWidth: 260
---
flowchart TD
  SELECT["`**Tale answer**<br/>Includes commit`"]
  CHECK{{"`**Credential explicitly denied?**`"}}
  PENDING["`**Gate stays pending**<br/>Answer refused`"]
  ACCEPT["`**Decision accepted**<br/>Receipt recorded`"]
  ARCHIVE{{"`**Host archive succeeds?**`"}}
  FAILED["`**Archive failed**<br/>Receipt kept; terminal response withheld`"]
  PUBLISH["`**Terminal response**<br/>Published by host`"]
  SELECT -->|Credential preflight| CHECK
  CHECK -->|Yes| PENDING
  CHECK -->|No; other checks pass| ACCEPT
  ACCEPT -->|After option commands| ARCHIVE
  ARCHIVE -->|No| FAILED
  ARCHIVE -->|Yes| PUBLISH
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class SELECT,ACCEPT,PUBLISH focus
  class CHECK,ARCHIVE decision
  class PENDING,FAILED risk
```

_For tale answers selecting commit, explicit credential denial precedes acceptance; later archive failure retains the receipt and withholds the terminal response._

</div>

## The epic gate and why the AND disappears

| | Tale (`plan`) | Epic (`epic_plan`) |
| --- | --- | --- |
| Query | `(approve AND commit) OR reject OR feedback` | `approve OR reject OR feedback` |
| Answers / routes | 5 / 8 | 3 / 6 |
| Approve label | 🚀 Launch coder agent | ✅ Epic |
| Approve means | `commit_plan`, `run_coder` from the ticked boxes | hard-coded `("epic", commit_plan=True, run_coder=True)` |
| What runs next | coder turn from the gate turn | **no follow-up agent** (`prompt: None`, lead-verified); the host launches the epic as a post-terminal side effect (`adapter_plan.py: prepare_epic_launch`) |
| Approve inputs | `coder_prompt`, `coder_model`, `wait` | `epic_launch_mode` (`launch` / `detached` / `skip`), `wait`, `capacity` |

The epic has no `commit` checkbox because an epic approval *always* commits — the
protocol hard-codes it (lead-executed: epic `('approve',)` →
`action='epic', commit_plan=True, run_coder=True`). Making commit an AND member would
let the reviewer untick something that must happen. That is the record's companion
rule: **mandatory work belongs inside an option; only optional work becomes a
checkbox.** The epic's real variation moved into typed inputs on its single approve
option — and cdx's caution stands: because `epic_launch_mode: skip` suppresses the
launch, say "the normal epic approval path bundles archiving and launch," not "the API
can never approve an epic without launching it."

The tale/epic approve asymmetry — tale approvals *route to* a coder, epic approvals
*launch as a host side effect* — deserves exactly one sentence in the record (mus's
adjudication; no second figure).

## What is not in the query

The plan gate's remaining power lives outside the OR/AND menu, which is what keeps the
menu five answers long (cld's framing, corroborated by all three others):

1. **Plan Decisions are inputs, not branches.** Typed `decisions:` from the plan's
   frontmatter are frozen into the bundle and compiled into `decision_<id>` fields on
   tale `approve`/`commit`/`feedback` (epic `approve`/`feedback`). They ride along
   with whichever branch you pick: stamped into the durable plan on approval,
   provisional for the replanner on feedback. Disagreeing values across ticked AND
   members fail as `decision_conflict` before anything runs; options, inputs, and
   decisions share one namespace, so a decision can never shadow a branch.
2. ***Edit plan* is an action, not an answer.** One repeatable `edit_file` action
   (key `e`, `edit_target: origin` — the durable file under `~/.sase/plans/`),
   accepted only when `sase plan validate` passes. Actions never write
   `response.json`. The sharp detail worth a clause: **while an unaccepted edit
   exists, every submit control is disabled, reject included** — you can't answer a
   gate about a plan you've half-changed. Decision definitions are frozen for a
   pending gate; editing prose does not authorize changing them (`decision-frozen`).
3. **`%auto` is a rule that presses the default.** For `plan` the auto selection is
   `["approve", "commit"]`; for `epic_plan` it is `["approve"]` (lead-verified in
   `_GATE_STANDARD_REQUESTS`). It runs through the same executor with
   `source: auto_resolution`, never picks reject, feedback, or an AND subset, and only
   `plan`, `epic_plan`, and `question` kinds can auto-resolve at all. `%auto:tale`
   covers tales, `%auto:epic` covers epics, bare `%auto` covers both; a cross-tier
   argument parks the gate as manual.

Also worth one Notes line each: generic feedback is **required on `feedback` and
disabled on the other options** (strictness is the max over ticked members), so don't
present plan approval as "approve plus an optional note" — extra coder instructions
have their own `coder_prompt` input; and both AND members receive the same stdin even
though only `approve` consumes `coder_prompt`/`coder_model`.

## History of how six buttons became one query

The origin-story paragraph, assembled from cld (commit archaeology) and grk (grammar
probes), both consistent with the algebra record:

- **2026-06 / 2026-07-10:** Bryan's note (`~/bob/sase_gate.md`, formerly
  `sase_cmd.md`) sketched `(approve OR reject OR feedback) AND commit`. Today's parser
  rejects that spelling (`OR may not appear inside a parenthesized branch`) — and the
  unparenthesized spelling parses as `approve OR reject OR (feedback AND commit)`,
  commit glued to feedback, since AND binds tighter. Either way commit escapes the
  approve branch; the sketch would commit on reject.
- **Before 2026-07-17** the tale gate had six choices
  (`approve, run, tale, commit, reject, feedback`) plus two add-on "extras", and
  `approve` and `run` did the same thing.
- **2026-07-17** (`789cbfe5d7`, `f072f8a824`): the option query landed. The three
  non-empty subsets of `{approve, commit}` are exactly the three approval behaviours
  that actually differed (tale, run, commit), so six buttons and two toggles collapsed
  into four options — and `tale`/`run` survive only as compatibility aliases.
- **2026-08-07** (`0c971ff810`): *Edit plan* became a repeatable action.
  **2026-08-27** (`32da1f3d2d`, `ba50cee207`): plan approval became a turn-backed
  handoff with the eight-route table.

The shipped query puts `commit` *inside* the approve branch as an optional checkbox.
That is why reject is safe, and why "save this plan, don't build it yet" became
expressible. The operators in the 2026-06 sketch look swapped; the live query is a
different, better algebra — still the record's best "simple, not simpler" paragraph.

## How the plan gate is actually answered

cld's dated snapshot (apollo, bundles retained 2026-09-01 → 2026-12-05; for `## Notes`
only, recount before placing):

| | Tale (`plan`) | Epic (`epic_plan`) |
| --- | --- | --- |
| Bundles / answered | 655 / 645 | 323 / 322 |
| Default branch taken | **641** `approve+commit` (99.4%) | **319** `approve` (99.1%) |
| Other answers | 3 reject, 1 commit, 0 approve-only, **0 feedback** | 3 reject, 0 feedback |
| Answered by `%auto` | 457 (70.9%) | 198 (61.5%) |
| Edit-plan runs in journals | 0 | 0 |

The honest punchline: **the five-answer menu almost always collapses to one keystroke,
or none.** The AND branch's value is not that subsets are picked often — it is that
the common answer is a single Enter (or a `%auto` rule) while "save it for later" and
"just build it" stay one Space-press away instead of being extra buttons. Zero
feedback routes in three months is worth either a candid line or a question back to
Bryan ([below](#open-questions-for-bryan)).

## Draft material for the record

### Claim-field alternates

| Alternate | Trade-off |
| --- | --- |
| grk: title *A Plan Gate Is Five Answers*, claim "The tale AND branch is approve with optional commit; reject and feedback are the other ways out. Five answers, and commit-alone launches nobody." | Sharpest surprise ("commit-alone launches nobody") and tale-explicit; sorts before *Plan Mode*. The safe pick if "A plan gate is…" feels like it overclaims for epics. |
| mus: claim "Tale approval is (approve AND commit) OR reject OR feedback: approve alone runs the coder, commit alone saves the plan, and both together do both." | Spells all three AND meanings in the blurb; drops the five-answer count and the routing payoff. |
| cdx: title *A Tale Plan Gate Has Five Answers*, claim "A tale plan gate separates starting implementation from committing the plan. I can choose either, both, rejection, or feedback that sends a new planner back to work." | Most precise and most prose-like; never names the query, so the body must carry it. |

### Body draft

First person, assembled from cld's draft with cdx's accuracy constraints:

> Plan mode is a gate, so here it is in the algebra from
> [[a_gate_is_an_or_of_ands|A Gate Is an OR of ANDs]]:
>
> `(approve AND commit) OR reject OR feedback`
>
> Three ways out. The first is two checkboxes: **approve** launches a coder agent, and
> **commit** saves the plan file to my plans sidecar. Both start ticked, so Enter (or
> `%auto`) does both. Untick commit and a coder builds from a plan nobody archives.
> Untick approve and the plan is saved for later with no agent at all. That's
> 3 + 1 + 1 = five answers. Before the query existed, saying the same thing took six
> buttons and two toggles, and two of those buttons did exactly the same thing.
>
> Every answer picks the next turn. Approve hands the plan to a fresh coder. Feedback
> hands every note I've written so far to a replanner that continues the planner's
> conversation. Reject, a timeout, or a cancel launches nothing.
>
> Epics drop the AND. An epic always commits, so commit lives inside approve:
> mandatory work can't be a checkbox. What varies instead are typed inputs, like
> whether to launch the epic's agents now.
>
> The best parts aren't in the query at all. Plan Decisions are typed inputs that ride
> whichever branch I pick. *Edit plan* is an action I can run as often as I like, and
> it never answers the gate — while my edit fails `sase plan validate`, every button
> is locked, even Reject.

The shell `case` the algebra research reserved for the plan query lands **here**
(cld's arms, whose comments are the real statuses; the `case` is the OR plus the AND
subsets, `next` is the gate turn — pedagogy, not the process table):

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

### Suggested dated Notes bullets

- Query lives in `_plan_gate_metadata.py: plan_gate_query`. Tale:
  `(approve AND commit) OR reject OR feedback`; epic: `approve OR reject OR feedback`.
- Five answers plus timeout/stopped/failed = eight routes (tale); three plus three =
  six (epic). Subset route keys are reserved to `plan`/`epic_plan`
  (`SUBSET_BRANCH_GATE_KINDS`); custom gates route per whole branch.
- `approve` = run coder, `commit` = archive the plan. Commit alone = PLAN COMMITTED,
  no agent. Approve alone = coder without archiving (the test verifies no SDD archive).
- The coder starts fresh (`fork: none`); the feedback replanner continues the planner
  session (`fork: session`) with every feedback bullet in the chain, oldest first.
- Feedback's command protocol is `action: reject` plus a required note; the branch
  key, not that JSON field, launches the replanner.
- Epic approve hard-codes the commit; the launch is a host side effect
  (`prepare_epic_launch`; `epic_launch_mode: skip` launches nothing). Launch mode,
  `wait`, and `capacity` are inputs, not branches.
- Plan Decisions compile to `decision_<id>` inputs on approve/commit/feedback;
  conflicting values across ticked members fail before anything runs.
- *Edit plan* is a repeatable action (key `e`) on the origin file; unvalidated edits
  lock every submit control, reject included; decision definitions stay frozen.
- A commit-selecting answer preflights the git credential *before* acceptance, so a
  dead credential leaves the gate pending; only an explicit denial refuses.
- `%auto` presses the primary branch (`approve+commit` / `approve`) through the same
  executor; only plan, epic plan, and question gates can auto-resolve.
- History: 2026-06 inverted formula `(approve OR reject OR feedback) AND commit`
  (illegal today — would commit on reject); 2026-07-17 `789cbfe5d7` collapsed six
  choices + two extras into four options; 2026-08-27 the eight-route handoff.
- apollo snapshot (2026-09-01 → 2026-12-05): 641/645 tale answers `approve+commit`,
  71% by `%auto`; 319/322 epic answers `approve`; zero feedback routes; zero edit-plan
  runs.

### Optional neighbour notes

Small, after the seed exists:

- On *Plan Mode is a Gate*: link to the new record instead of restating the query
  (this supersedes the algebra consolidation's "add the query as a note" option).
- On *A Gate Is an OR of ANDs*: the fully loaded built-in AND is the tale plan query;
  see the new record.

## Accuracy traps for the eventual draft

| Tempting sentence | Why it's wrong | Say instead |
| --- | --- | --- |
| "Approve commits the plan." | `commit` commits; `approve` only launches the coder. | "Approve launches a coder; commit saves the plan." |
| "Commit saves my code." | `commit` archives the **plan document** to the plans sidecar — not code, a PR, or a deploy. | "Commit saves the plan file." |
| "The gate's commands commit and launch." | The commands validate and emit protocol JSON; the host archives, the gate turn launches. | "Answering commits the plan and launches the coder." |
| "Feedback is a soft approve." | Its protocol is `action: reject` plus required text; decision values ride as provisional. | "Feedback sends the plan back with notes." |
| "Approve, plus an optional feedback note." | Generic feedback is disabled on approve/commit and required on feedback. | "Extra coder instructions have their own input field." |
| "Eight answers." | Five answers; the other three routes are *unanswered* outcomes. | "Five answers, eight routes." |
| "The epic gate has a commit option." | It doesn't; commit is hard-coded into epic approve. | "An epic always commits." |
| "%auto approves gates." | Only plan, epic plan, and question kinds, only with a covering argument, always the full primary branch. | "%auto presses a plan gate's default branch." |
| "Decisions are extra options." | They're typed inputs on the chosen branch. | "Decisions ride the branch you pick." |
| "Approval means it ran." | The receipt lands before execution publishes; archives can fail after acceptance. | "Accepted is not completed." |

## Disagreements the lead resolved

1. **Walk slot** — before or after *Plan Mode is a Gate*: adjudicated **after**
   (see [Walk placement](#walk-placement-is-the-one-real-disagreement)); grk's title is
   the named alternate for slot three.
2. **"Tale" in the title/claim?** cdx insisted on "tale"; cld showed the kind `plan`
   *is* the tale tier, so "The Plan Gate Has Five Answers" is literally true with the
   epic contrast in the body. Adjudication: cld's title, with cdx's warning kept —
   never "Every Plan Gate Has Five Answers," and keep the epic paragraph early so
   "five" is never read as universal.
3. **Routing in the claim?** The algebra record kept routing out of its claim; grk
   argued this record's surprise *is* a routing fact. All three "five answers" claims
   include a routing clause. Adjudication: yes — "each picks the next turn — a coder,
   a replanner, or nobody" earns its words here.
4. **Five answers vs five controls.** grk noted the TUI happens to render five
   controls (two toggles, Tale submit, Reject, Send Feedback; ACE pins
   `plan_gate_tale_five_controls_120x40`); cdx warned against counting buttons.
   Adjudication: count **selection shapes** in the record; the TUI coincidence is at
   most a Notes aside.
5. **The `case` block's approve arm.** grk carried `approve && commit; next coder`
   from the algebra record; cld rewrote the arms so commands that don't exist
   (`approve` as a shell step launching the coder) disappear and the comments carry
   the statuses. Adjudication: cld's arms, which also honor cdx's caution that the
   coder must not appear to race ahead of the plan archive.
6. **Epic "always commits" vs "can skip".** No real conflict: commit is hard-coded
   (cld, lead-verified) and `skip` suppresses only the *launch* (cdx, mus). The record
   says "an epic always commits"; the research notes keep the skip-mode qualification
   about launching.

## Open questions for Bryan

1. **Feedback has never been chosen on apollo since September.** Good plans, or does
   revision happen another way (reject and re-prompt, hijack, Edit)? The answer is a
   better closing line for the record than any statistic.
2. **Walk order:** keep the worked instance after *Plan Mode is a Gate* (recommended
   title) or rename to *A Plan Gate Is Five Answers* to put it before? (See [walk
   placement](#walk-placement-is-the-one-real-disagreement).)
3. **Mention `approve` alone?** Never chosen in retained data — keep it for the
   algebra's completeness (recommended: it is one of the five), or fold the menu to
   "the default, save-for-later, reject, or feedback"?

## Sources and provenance

**Request, as the lead restated it:** Add another new record to the
`sase_blog_zettel` album's Gates section that expands the last one (*A Gate Is an OR
of ANDs*) by explaining plan gates using the terminology/algebra that research
introduced (see `202612/gate_algebra_record/gate_algebra_record.md`).

**Date:** 2026-12-05 · **Lead:** consolidation of four independent reports
(`plan_gates_in_gate_algebra__{cdx,cld,grk,mus}.md`, all in this directory) plus the
lead's own verification pass against sase `master` at
`05cb9970cff43782b557c3c6381e401bf8ab212a` (the SHA all four pinned).

- The four swarm reports, each with its own source ledger: cdx pins the same SHA plus
  a read-only parser/selector/protocol probe and a live `bob query` of the album; cld
  adds the apollo bundle tally, `sase gate list/show` evidence, and the
  six-buttons→one-query commit archaeology (`763bf73edc`, `789cbfe5d7`, `f072f8a824`,
  `0c971ff810`, `32da1f3d2d`, `ba50cee207`); grk adds the bob task context
  (`sase_blog#^plan-or-and-record`), the grammar probes of the 2026-06 formula, the
  credential preflight, and the ACE five-controls snapshot; mus adds the word-count
  discipline, `primary_branch`/feedback-strictness details, and the title-sort
  analysis.
- Lead verification this turn (executed, not just read): `plan_gate_query` and option
  labels/icons (`src/sase/_plan_gate_metadata.py`);
  `plan_gate_turn_block("tale"/"epic")` full route tables — eight and six keys,
  statuses, forks, prompts as tabulated;
  `plan_approval_protocol_for_selection` for all three tale subsets and epic approve
  (`src/sase/plan_approval_choices.py`); `_GATE_STANDARD_REQUESTS`
  (`src/sase/autonomy/record.py`); `SUBSET_BRANCH_GATE_KINDS`
  (`src/sase/notification_gates/model_turn.py:35`);
  `preflight_plan_archive_credential` and its pre-acceptance call site
  (`src/sase/_plan_approval_side_effects.py`,
  `src/sase/notification_gates/adapter.py`).
- Shared input, read through `sase artifact read`:
  `research:202612/gate_algebra_record/gate_algebra_record.md` (the algebra
  consolidation this record expands).
- Audited memory: `roster:decisions` plus `decisions:gates-never-block`,
  `decisions:handoffs-end-through-host-completion`, `decisions:single-turn-agents`,
  `decisions:host-owned-completion` — all govern the never-blocks neighbour's
  territory, not this claim.
- Figures: `plan_gate_algebra_record__cld_figure.{mmd,svg,png}` (carried as primary;
  lead re-measured 818.7 × 700 px, fit 79.7%, and re-verified against the executed
  route table) and `plan_gate_five_answers__grk.{mmd,svg,png}` (alternate;
  558.9 × 856 px, fit 100%), both in this directory; `/mermaid_diagrams` loaded for
  the carry-over review.
