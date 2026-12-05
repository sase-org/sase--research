# Plan gates as the algebra loaded — a new Gates zettel

**Date:** 2026-12-05
**Researcher:** grk
**Question:** What title, claim, and body should a new `sase_blog_zettel` Gates record carry so it expands `[[sase_blog_zettel/a_gate_is_an_or_of_ands]]` by explaining plan gates in that record's terminology?
**Task:** `^plan-or-and-record` in `~/bob/sase_blog.md` — *Explain how a plan gate works using the terminoligy introduced by [[sase_blog_zettel/a_gate_is_an_or_of_ands]]!*
**Snapshot:** album `sase_blog_zettel` (67 seed records; Gates 3); sase `05cb9970cff4`; live bundles on apollo 2026-12-05.

---

## Bottom line

Mint **one** new seed. The algebra record already owns the shape of a gate. The never-blocks record already owns the wait. `plan_mode_is_a_gate` already owns the slogan that plan mode is an instance of that primitive. The missing sentence is the **worked example**: the tale query is the algebra fully loaded, and its AND branch is why plan review is five answers rather than three buttons.

**Recommended `section`:** `gate` (label: 🚦 Gates)

**Recommended `title`:** A Plan Gate Is Five Answers

**Recommended `claim`:**

```
The tale AND branch is approve with optional commit; reject and feedback are the other ways out. Five answers, and commit-alone launches nobody.
```

24 words. Two short sentences. Present tense. Uses the previous record's words (`AND`, `branch`, `answers`) and names the surprise the algebra predicts: a non-empty subset of the AND branch may drop `approve`, and that answer still settles the gate. No backticks and no `|`.

YAML for the seed:

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "A Plan Gate Is Five Answers"
status: seed
section: gate
claim: "The tale AND branch is approve with optional commit; reject and feedback are the other ways out. Five answers, and commit-alone launches nobody."
```

Capture:

```
A Plan Gate Is Five Answers @sase_blog_zettel/
- status:: seed
- section:: gate
- claim:: The tale AND branch is approve with optional commit; reject and feedback are the other ways out. Five answers, and commit-alone launches nobody.
```

Create it with `bob records new` or `@sase_blog_zettel/` capture; album sync owns the walk line.

**Walk placement.** The album walks `walk_by: section`, then title order. `A Plan Gate…` sorts after both `A Gate…` records and before `Plan Mode is a Gate`, so the Gates section will read:

1. *A Gate Is an OR of ANDs* — shape
2. *A Gate Never Blocks an Agent* — lifecycle
3. *A Plan Gate Is Five Answers* — worked example
4. *Plan Mode is a Gate* — instance slogan

Keep `plan_mode_is_a_gate`. After this seed exists, that slogan is the payoff of the worked example, and it still owns the Claude-Code contrast ("plan mode is one instance of a deeper primitive").

---

## The hole this sentence fills

Gates today, live on disk 2026-12-05:

| Record | Sentence it owns | What it leaves open |
| --- | --- | --- |
| `a_gate_is_an_or_of_ands` | OR names mutually exclusive ways out; AND names the independently selectable commands on one way. Answering runs a non-empty subset of exactly one branch in order. | Uses a non-plan example on purpose. Names the algebra; never applies it. |
| `a_gate_never_blocks_an_agent` | Creating a gate ends the agent’s turn; the host owns the wait. | Owns *when*. |
| `plan_mode_is_a_gate` | Plan mode is one instance of a deeper primitive — a durable, command-backed gate that pauses work until a human or rule answers. | Names the instance. Never writes the query, never counts the answers, never says what ticking `commit` independently does. |

The algebra research (`research:202612/gate_algebra_record/gate_algebra_record.md`) parked the tale query as a cross-link payoff into *Plan Mode is a Gate*. Bryan's next task is a dedicated record instead. That is the right split: the algebra record stays the definition card; this record is the plan-gate lab notebook of the same algebra.

Neighbour records outside Gates that this claim must leave alone:

| Record | Section | Sentence it already owns |
| --- | --- | --- |
| `plans_that_scale` | `plan` (🎨 Artifacts) | Schema-validated tales/epics with `decisions:` frontmatter. |
| `agents_are_single_turn` | `turn` | Anything longer than one provider turn is a mechanical handoff. |
| `finalizers` | `turn` | The agent's last doors. |
| `host_owned_completion` | `project` | Host-owned completion as an asset. |

Plan Decisions, tale-vs-epic *plan format*, and host-owned commits stay on those cards. This card owns the **query, the five answers, and the routes**.

---

## The verified tale query

Every load-bearing claim below was checked against sase `05cb9970cff4` through the live parser, the trusted plan-gate contract, and the turn block.

**The query** (`src/sase/_plan_gate_metadata.py: plan_gate_query("tale")`, pinned by `kind_validation/plan.py`):

```text
(approve AND commit) OR reject OR feedback
```

Canonical parse (`notification_gates/query.py`):

```text
branches = (('approve', 'commit'), ('reject',), ('feedback',))
```

AND binds tighter than OR, so the same tree is accepted without the parentheses. Kind validation still requires the parenthesized canonical string.

**The algebra's answering rule applied.** A legal answer is a non-empty subset of exactly one branch. The count is Σ(2^|branch| − 1):

| Branch | Subsets | Answers |
| --- | --- | --- |
| `approve AND commit` | 2² − 1 = 3 | `approve+commit`, `approve`, `commit` |
| `reject` | 2¹ − 1 = 1 | `reject` |
| `feedback` | 2¹ − 1 = 1 | `feedback` |
| **Total** | | **5** |

Probed through `parse_gate_query` and `combinations` this turn; the five tuples are exactly those.

**What each AND tick means** (`plan_approval_choices.py: plan_approval_protocol_for_selection`):

| Selected ids | `commit_plan` | `run_coder` | Host-facing message | Gate-turn follow-up |
| --- | --- | --- | --- | --- |
| `approve+commit` | true | true | Tale approved | coder (`Implement the approved plan.`) |
| `approve` | false | true | Plan approved | coder |
| `commit` | true | false | Plan committed | nobody (`prompt: None`) |
| `reject` | — | — | Plan rejected | nobody |
| `feedback` | — | — | Feedback received | replanner (`Revise the plan using the reviewer feedback.`) |

Ticking `commit` archives the plan to the plans sidecar. Ticking `approve` launches a coder as the next session member. Both start ticked (`primary_branch: [approve, commit]`, group submit labeled **Tale**). The product labels are "Launch coder agent" and "Commit plan file to the plans sidecar".

This is the algebra's two-phase reading made concrete. **Choose:** checkboxes on the AND branch, any non-empty subset legal. **Run:** selected option commands in query order, fail-fast (`executor.py`: "An AND branch runs its commands one at a time"). **Route:** selected ids joined with `+` in query order.

**Subset routing is how those three AND answers get three different next-agents.** `SUBSET_BRANCH_GATE_KINDS = frozenset({"plan", "epic_plan"})` (`model_turn.py:35`). Only those kinds may declare follow-up keys for proper subsets of a query branch. Custom gates route on the whole branch key. The tale turn block therefore declares eight keys, and they match the parser's valid set exactly:

```text
approve+commit, approve, commit, reject, feedback, timeout, stopped, failed
```

Unanswered keys (`timeout`, `stopped`, `failed`; `lost` counts as `failed`) are explicit-only: "a gate that nobody answered never silently spawns an agent" (`followup_policy.py`). The tale block sets all three to `prompt: None`.

The TUI projects the same five answers as five controls: two AND toggles, the **Tale** submit, **Reject**, **Send Feedback**. ACE pins that layout as `plan_gate_tale_five_controls_120x40`.

<div id="figure-five-answers">

**Reader question:** What are the five answers of a tale plan gate?

![What are the five answers of a tale plan gate?](plan_gate_five_answers__grk.png)

*The tale query is three ways out. The AND branch fans into three of the five answers; reject and feedback are singleton buttons; commit-alone launches nobody. Rendered mermaid-cli 12.0.0, 558.9 × 856 px, fit 100%.*

</div>

---

## Epic drops the AND

Epic's query is `approve OR reject OR feedback` (`plan_gate_query("epic")`). Three singleton OR branches, three answers, six routes including the unanswered reserved keys. No submit group. Primary branch is `["approve"]`. Kind validation refuses any `groups` array.

Epic still uses the same three *ways out*. The AND is gone because launch is a **typed input on `approve`** (`epic_launch_mode`: `launch` / `detached` / `skip`), not a sibling checkbox. The approve command's follow-up `prompt` is `None`; the host launches the epic as a post-terminal side effect (`adapter_plan.py`) unless the reviewer chose `skip`. Feedback still launches a replanner. Reject still launches nobody.

`%auto` follows the same split (`autonomy/cli_shared.py: EXPLAIN_STANDARD_REQUESTS`):

- tale / `plan`: selected ids `["approve", "commit"]`, capability `approve_archive`
- epic / `epic_plan`: selected ids `["approve"]`, capability `approve`

Auto answers the **primary branch in full**. It never picks reject, feedback, or an AND subset. Bare `%auto` covers both tiers; `:tale`/`:plan` and `:epic`/`:epic_plan` cover one tier each (`plan_auto_covers_tier`).

Live scale on apollo 2026-12-05, for a `## Notes` bullet only: plan 655 · epic_plan 323 · (same order of magnitude as the algebra record's snapshot; plan remains the most common built-in AND).

---

## Actions, inputs, and acceptance — the algebra's "beyond the query" applied

These belong in the record body or `## Notes`. They stay out of the claim.

**Edit is an action, never an answer** (`model_operations.py`, `plan_gate_edit_operation`). Both tiers declare one `edit_file` action, key `e`, `edit_target: "origin"`: it opens the durable file under `~/.sase/plans/` that `sase plan propose` wrote. Acceptance requires `sase plan validate`. An unaccepted origin edit disables every submit control, including reject. Actions never write `response.json`.

**Feedback vs reject share a command protocol and differ as routes.** Both option commands emit `action: "reject"`; feedback requires a note. The gate-turn **branch key** is what launches a replanner. Teach the OR as the router.

**Plan Decisions ride on the options** (`notification-gates.md` § Plan Decisions). Frozen `decision_<id>` properties compile onto tale `approve`, `commit`, and `feedback` (epic `approve` and `feedback`). Reject carries none. They are never required. Disagreeing values across selected AND members fail as `decision_conflict` before any receipt. Cross-link *Plans That Scale* for the frontmatter; this record only needs "the AND members share a form."

**Accepted is still not completed.** Tale `commit` preflights the git credential *before* the receipt (`adapter.preflight_decision` → `preflight_plan_archive_credential`). Epic approve does not. `TALE APPROVED` is the receipt; `PLAN COMMITTED` waits on the archive. A later AND member may fail after an earlier one took effect; resume / restart / cancel still apply, so the option scripts stay idempotent.

**Both AND members receive the same stdin** even though only `approve` consumes `coder_prompt` / `coder_model` (`plan_gate.py` comment at the input schema). A notes bullet, not a claim.

---

## History the record can tell in one paragraph

Bryan wrote the inverted formula first (`~/bob/sase_gate.md`, 2026-06):

```text
(approve OR reject OR feedback) AND commit
```

The live parser rejects it (`OR may not appear inside a parenthesized branch`). The unparenthesized spelling `approve OR reject OR feedback AND commit` *does* parse, because AND binds tighter, as `approve OR reject OR (feedback AND commit)` — commit glued to feedback. The live tale query puts `commit` **inside the approve branch**. That is what makes reject safe, and what makes commit-alone a first-class answer.

The query language itself landed as `789cbfe5d7` (2026-07-17, epic sase-6p): choices (one terminal decision) plus extras (add-on commands) collapsed into one option query. A tale plan gate is the surviving built-in that still needs the extras half — archive *and* launch — so it is the AND that survived.

---

## Neighbour hygiene and section order

**Own:** the tale query as an OR of ANDs; the five answers; commit-alone launches nobody; epic as the same three ways out with the AND removed; Edit as a non-answering action; eight routes including nobody.

**Leave to neighbours:**

- Algebra card: the grammar, the choose-then-run split, "OR is a button / AND is a checkbox" as a general slogan, the twelve-kind ladder.
- Never-blocks card: turns, runner slots, host-owned wait.
- Plan-mode card: "durable, command-backed … until a human or rule answers"; the Claude-Code contrast.
- Plans-that-scale card: schema, `decisions:` frontmatter, why tales and epics exist as *plans*.

**Optional neighbour notes** (small, after this seed exists):

- On *A Gate Is an OR of ANDs*: the fully loaded built-in AND is the tale plan query; see *A Plan Gate Is Five Answers*.
- On *Plan Mode is a Gate*: the instance is `(approve AND commit) OR reject OR feedback` plus an Edit-plan action.

Do not retitle or recut `plan_mode_is_a_gate` in this gesture. Its claim is still a different sentence.

---

## Draft material for the record

### Claim-field alternates

| Alternate | Trade-off |
| --- | --- |
| Title *A Plan Gate Is Five Answers*, claim as recommended (24 words) | Walks into the right slot. "Five" is tale-centric; epic's three answers live in the body. |
| Title *A Tale Plan Is Five Answers*, same claim | More precise; sorts after `A Plan…` would, still before `Plan Mode`. Slightly hides that epic is in scope. |
| Title *Approve AND Commit*, claim "Ticking commit archives the plan; ticking approve launches a coder. Together they are the tale AND branch, and commit-alone launches nobody." | Names the AND. Walks between the `A Gate…` pair and `Plan Mode`. Drops the "five answers" count from the title. |
| Title *Commit Lives Inside Approve*, claim "The tale query puts commit inside the approve branch, so reject is safe and commit-alone is a real answer." | Best origin-story hook. Weaker as a definition of *how a plan gate works*. |

Lead recommendation: keep **A Plan Gate Is Five Answers**. The count *is* the algebra applied (Σ(2^n−1)), and the walk order is the section's new spine.

### Suggested body sketch

The record itself should stay far shorter than this report. Five beats:

1. *The query.* A tale plan gate is `(approve AND commit) OR reject OR feedback`. Same algebra as the previous card: OR is the way out, AND is the checkboxes on one way.
2. *Five answers.* Default both ticked (archive and launch a coder). Untick commit to launch without archiving. Untick approve to archive without launching anyone. Reject and feedback are the other two buttons; feedback requires a note and launches a replanner.
3. *Eight routes.* The selected ids join with `+` and pick the next agent — or nobody. Timeout, stopped, and failed launch nobody. Edit-plan is an action: it never answers.
4. *Epic drops the AND.* `approve OR reject OR feedback`. Launch mode is a field on approve, not a sibling checkbox. Auto-approve ticks the whole primary branch.
5. *Payoff.* Cross-link *A Gate Is an OR of ANDs* (the algebra), *A Gate Never Blocks an Agent* (the wait), *Plan Mode is a Gate* (the slogan), *Plans That Scale* (the document).

The shell `case` the algebra research reserved for the plan query belongs **here**:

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

The `&&` is command order on the ticked subset. The `case` is the OR plus the AND-subsets. `next` is the gate turn. The option commands themselves emit JSON; the coder is the follow-up agent, the archive is a host side effect. The `case` is the pedagogy, not the process table.

### Suggested dated Notes bullets

- Grammar of this instance: `(approve AND commit) OR reject OR feedback`; branches `(approve, commit) | reject | feedback`; five answers = 3 + 1 + 1.
- Turn keys, tale: `approve+commit`, `approve`, `commit`, `reject`, `feedback`, plus `timeout` / `stopped` / `failed`. Subset keys are reserved to `plan` and `epic_plan`.
- Protocol: `approve` in the selection ⇒ `run_coder`; `commit` in the selection ⇒ `commit_plan`. Epic approve ⇒ `action=epic`, launch is a host side effect.
- `%auto` selects `["approve", "commit"]` for tale (`approve_archive`) and `["approve"]` for epic.
- Edit-plan: `operations[0]`, `edit_target: origin`, validates on save, never answers; unaccepted origin edits block submit, including reject.
- Feedback command result is `action: reject` plus a required note; the branch key, not that JSON field, launches the replanner.
- Preflight: tale selections that include `commit` probe the git credential before the receipt; epic approve does not.
- History: 2026-06 inverted formula `(approve OR reject OR feedback) AND commit` (illegal today); 2026-07-17 `789cbfe5d7` collapsed choices + extras into the option query.
- Snapshot apollo 2026-12-05: 655 `plan` bundles, 323 `epic_plan`.

---

## Choices I made

1. **A new record, and keep `plan_mode_is_a_gate`.** The task is to explain *how* a plan gate works in the algebra's words. The existing instance slogan still owns *that* plan mode is a gate. Absorbing it would mix a Claude-Code contrast with a five-answer lab notebook.
2. **Tale-first claim, epic in the body.** Five answers is the AND. Epic's three answers are the control that shows AND is optional. Putting epic in the blurb either overclaims "five" or dilutes the surprise.
3. **Routing in the body, commit-alone in the claim.** The algebra card kept routing out of its 26-word blurb. This card's surprise *is* a routing fact (commit-alone launches nobody), so the claim earns one routing clause. The eight-route table stays in the body.
4. **The plan `case` statement moves here.** The algebra research used a non-plan example so this payoff would have somewhere to land. Land it.

---

## Sources and provenance

**Date:** 2026-12-05 · **Researcher:** grk · independent pass (did not read this swarm's other reports).

**Request:** Add a Gates zettel that expands *A Gate Is an OR of ANDs* by explaining plan gates in that terminology. Bob task `sase_blog#^plan-or-and-record`. Shared input: `research:202612/gate_algebra_record/gate_algebra_record.md`.

- Album, live: `~/bob/sase_blog_zettel.md` (67 zettels, `walk_by: section`); `sase_blog_zettel/{a_gate_is_an_or_of_ands,a_gate_never_blocks_an_agent,plan_mode_is_a_gate,plans_that_scale}.md`; `tracks/section/gate.md`. Claim word counts this turn: algebra 27, never-blocks 27, plan-mode 23; album median 29.
- Bob task and origin formula: `~/bob/sase_blog.md` (`^plan-or-and-record`, `^gates-records`); `~/bob/sase_gate.md` (2026-06, `(approve OR reject OR feedback) AND commit`).
- sase `05cb9970cff4`, this workspace: `src/sase/_plan_gate_metadata.py` (`plan_gate_query`, labels, `%auto` coverage); `src/sase/_plan_gate_shared.py` (`TALE_PLAN_SUBMIT_GROUP`); `src/sase/plan_gate.py` (spec, option schemas, `default_selected: True`); `src/sase/plan_gate_turn/create.py` (`plan_gate_turn_block`, eight tale keys, epic `prompt: None` on approve); `src/sase/plan_approval_choices.py` (`plan_approval_protocol_for_selection`); `src/sase/notification_gates/query.py`; `selection.py: resolve_selection`; `executor.py: execute_gate_selection` (query order, AND fail-fast, idempotent restart); `model_turn.py: SUBSET_BRANCH_GATE_KINDS`; `gate_turn/followup_policy.py`; `kind_validation/plan.py`; `adapter_plan.py`; `adapter.py: preflight_decision`; `autonomy/gates.py` and `autonomy/cli_shared.py` (`approve_archive` / `approve`); `model_operations.py` (actions never answer); `docs/reference/automation/notification-gates.md` (tale/epic queries, Plan Decisions, gate actions, accepted vs committed).
- Read-only probe this turn (`.venv/bin/python`): live `parse_gate_query` on both tier queries; five tale subsets; eight valid subset keys matching the declared turn block; inverted parenthesized formula rejected; unparenthesized inverted formula parses as `approve OR reject OR (feedback AND commit)`.
- Tests as corroboration: `tests/test_plan_gates.py` (pinned queries and primary branches); `tests/test_plan_gates_execution.py` (selection → `commit_plan`/`run_coder`); `tests/ace/tui/visual/test_ace_png_snapshots_plan_gate.py` (`plan_gate_tale_five_controls_120x40`).
- Audited memory: `sase_artifacts.md`; `glossary:gate` / `glossary:sase-gate`; `glossary:receipt`; `glossary:sase-turn`; `decisions:gates-never-block`; `decisions:handoffs-end-through-host-completion`; `decisions:single-turn-agents`; `decisions:host-owned-completion`. Those decisions govern the never-blocks neighbour, not this claim.
- Figure: `plan_gate_five_answers__grk.{mmd,svg,png}` in this directory; mermaid-cli 12.0.0, PDF-mirroring config, 558.9 × 856 px, fit 100.0%.

Prior shared research used: the consolidated gate-algebra report only, as named input. This report's recommended title, claim, and neighbour split are independent of that consolidation's parked "add a note to Plan Mode is a Gate" option.
