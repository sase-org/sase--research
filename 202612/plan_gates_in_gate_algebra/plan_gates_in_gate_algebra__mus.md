# Plan Gates: the Fully Loaded OR of ANDs — research for the next Gates record

> **Research query:** The `sase_blog_zettel` album's Gates section has three records
> after the gate-algebra record landed (`A Gate Is an OR of ANDs`,
> `A Gate Never Blocks an Agent`, `Plan Mode is a Gate`). Research plan gates —
> tale and epic — using the terminology and algebra introduced by the previous
> research (`gate_algebra_record.md` in this sidecar), so Bryan can write one
> excellent new record that expands the algebra record by showing the fully
> loaded instance: `(approve AND commit) OR reject OR feedback` plus Edit,
> `%auto`, and eight routes.

## Bottom line

Mint **one** new seed record right after the algebra record. The algebra record
defined the shape (OR names mutually exclusive ways out; AND names the
independently selectable commands on one way; answering runs a non-empty subset
of exactly one branch in order). The missing record is the **fully loaded
instance**: tale plan approval is the only built-in gate that uses AND, and it
uses *everything else* the algebra record deferred — subset routing, an Edit
action that never answers, `%auto` through the same executor, typed inputs, and
the unanswered axis.

**Recommended record:**

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "Plan Approval Is the Fully Loaded Gate"
status: seed
section: gate
claim: "Tale approval is (approve AND commit) OR reject OR feedback: approve alone runs the coder, commit alone saves the plan, and both together do both."
```

Claim word count is 25 (Tale·1 approval·2 is·3 (approve·4 AND·5 commit)·6
OR·7 reject·8 OR·9 feedback:·10 approve·11 alone·12 runs·13 the·14 coder,·15
commit·16 alone·17 saves·18 the·19 plan,·20 and·21 both·22 together·23 do·24
both·25), inside the album's 23–28 band for the two live gate claims (23, 26;
album median 28 per the algebra consolidation). No backticks, no `|` — both
render badly in the album's `[!records]` callout. Create with
`bob records new` or `@sase_blog_zettel/` capture; never hand-write the walk
line.

**Why this title.** Walk is `walk_by: section`, then title order — there is no
order field (`~/bob/sase_blog_zettel.md` frontmatter; walk lines on the three
live records confirm section-then-title adjacency). `Plan Approval …` sorts
after both `A Gate …` records and one slot *before* `Plan Mode is a Gate`
(`Approval < Mode`), so the section will read shape → lifecycle →
fully-loaded instance → generic instance. That inverts the ideal
generic-before-detail order by one slot; the alternative `Tale Approval …`
sorts after `Plan Mode …` (`T > P`) and preserves generic → detail, at the
cost of leading with tier jargon the album otherwise avoids. I recommend
clustering with `Plan …` over the one-slot inversion, with a cross-link in
the body paying off `Plan Mode is a Gate` either way. Title-case follows the
algebra record (`A Gate Is an OR of ANDs`); sentence-case `is` matches the
two older records.

**The mental model the record teaches** (every clause verified in code, see
below):

1. A plan gate is one flat query over pre-written hashed commands — tale
   `(approve AND commit) OR reject OR feedback`, epic `approve OR reject OR
   feedback` (`_plan_gate_metadata.py: plan_gate_query`).
2. OR is the choice made before anything runs; AND is checkboxes ticked by
   default; any non-empty subset of exactly one branch is a legal answer
   (`selection.py: resolve_selection`).
3. The tale AND branch has *three* meanings, not one: `approve+commit` runs
   the coder **and** commits the plan, `approve` alone runs the coder without
   committing, `commit` alone saves the plan and launches **no agent**
   (`plan_approval_choices.py: plan_approval_protocol_for_selection`,
   `plan_gate_turn/create.py: plan_gate_turn_block`).
4. Execution of the ticked subset is `&&`-like (query order, one at a time,
   first failure stops, resume/restart/cancel), and approval is not
   completion (`executor.py: execute_gate_selection` docstring).
5. The outcome routes: five answered tale outcomes plus timeout/stopped/failed
   make eight routes; epic has six (three answered plus three reserved), with
   approve launching the epic as a host side effect rather than a follow-up
   prompt (`plan_gate_turn/create.py`, `adapter_plan.py`).
6. Everything else — Edit plan, `%auto`, typed inputs, timeout — is the same
   gate machinery, fully loaded.

## The Gates section today and the hole this record fills

The album (`~/bob/sase_blog_zettel.md`, 67 zettels per the current
`[!records]` header; the consolidation counted 66 before this week's mint)
has three `section: gate` records:

| Existing record | Sentence it owns | What it leaves open |
| --- | --- | --- |
| `a_gate_is_an_or_of_ands` | *What* a gate is: OR names ways out, AND names commands on one way, answer a non-empty subset of one branch in order. | Names the shape; shows only the toy `(restart AND verify) OR reject` plus the plan query as a payoff line. |
| `a_gate_never_blocks_an_agent` | *When* a gate fires: the host owns the wait; no live model or runner slot is held hostage. | Lifecycle only; says nothing about what is decided. |
| `plan_mode_is_a_gate` | Plan mode is *one instance* of the primitive — durable, command-backed, pausing until a human or rule answers. | Names the instance; never writes out its query, its three AND meanings, its routes, or its Edit/`%auto` furniture. |

The missing record is the **worked example that proves the algebra scales**:
the one built-in gate that actually uses AND, with every optional feature
attached. Grk's framing from the consolidation holds — the section should
read *shape → lifecycle → instance* — and this record is the second half of
the instance: the fully loaded tale gate (plus the epic contrast that shows
what the same gate looks like with AND removed).

**Scope hygiene** (so the three records do not repeat each other):

- Do not restate the flat-grammar pedagogy (`query := branch (OR branch)*`,
  no nesting, each option once) — the algebra record owns it. Cite it in one
  clause and move on.
- Do not talk about turns, blocking, or runner slots — the never-blocks
  record owns the lifecycle (governing decisions `decisions:gates-never-block`,
  partly superseded by `decisions:handoffs-end-through-host-completion`).
- Do not re-explain OR-vs-`||` or AND-selects-vs-AND-runs — own the *plan*
  consequence of each (commit-without-coder, coder-without-commit) instead.
- Use the plan query as the *subject* here (it was the cross-link payoff
  there) and leave `(restart AND verify) OR reject` alone.

## The verified model

All claims below were verified against the checkout at `05cb9970cf`
(consolidation verified at `25d7ede23f`; both contain the same plan-gate
contract). Verification probes were run with `PYTHONPATH=src` under the
repo venv; observed outputs are quoted in Sources.

### The two queries

```python
# src/sase/_plan_gate_metadata.py
def plan_gate_query(tier: PlanGateTier) -> str:
    if tier == "epic":
        return "approve OR reject OR feedback"
    return "(approve AND commit) OR reject OR feedback"
```

- Tale: `plan_gate_option_ids("tale")` returns
  `("approve", "commit", "reject", "feedback")` in query order; epic returns
  `("approve", "reject", "feedback")` — no `commit` option exists on epic.
- Observed `parse_gate_query` canonicalization: tale input returns branches
  `(('approve', 'commit'), ('reject',), ('feedback',))`; epic returns three
  singletons. Both parse; the refusals the algebra record lists (`(a OR b)
  AND c`, `((a))`, `a OR a`, `a || b`) still reject with the same
  diagnostics (re-probed this turn).
- Flatness consequence for plans: the illegal 2026-06 sketch
  `(approve OR reject OR feedback) AND commit` (in `~/bob/sase_gate.md`,
  Notes) cannot be written today — and the grammar is right to refuse it,
  because it would commit on reject. The live tale query puts `commit`
  *inside* the approve branch, which is exactly what makes reject safe.
- Kind registry (`adapter_registry.py`): twelve kinds; only `plan` (tale)
  ships an AND branch among built-ins. `epic_plan` is the deliberate
  no-AND contrast; `custom` (`sase gate create`, `/sase_gate`) may declare
  its own AND.

### Answering = a non-empty subset of exactly one branch

`selection.py: resolve_selection` is the single rule for tale and epic:

- Empty selections fail (`empty_selection`); cross-branch selections fail
  (`selection_crosses_branches`); duplicates/unknowns fail.
- Probed against a tale-shaped envelope (`branches:
  [['approve','commit'],['reject'],['feedback']]`): `['approve','commit'] →
  ('approve','commit')`, `['approve'] → ('approve',)`, `['commit'] →
  ('commit',)`, `['reject']`, `['feedback']` each resolve; `[]` and
  `['approve','reject']` raise the expected `GateError`s.
- The algebra count applies directly: Σ(2^|branch|−1) distinct answers — tale
  3+1+1 = **5**, epic 1+1+1 = **3**. Plus the three reserved unanswered keys
  (`timeout`, `stopped`, `failed`; `lost` counts as `failed` in
  `followup_policy.py`) the tale gate has **eight** routes and epic **six**.
- AND members are checkboxes with `default_selected: true`
  (`plan_gate.py: _plan_gate_option` sets it for every plan option); the TUI
  renders the tale AND branch as one grouped `✅ Tale` submit plus per-member
  toggles (`gate_branch_layout.py: plan_branch_submit_text`,
  `plan_approval_gate_data.py: TALE_PLAN_SUBMIT_GROUP` with label `Tale`).
  Epic has no group (`groups=()`).
- `primary_branch` is `branches[0]`: tale `(approve, commit)`, epic
  `(approve,)` — the TUI star and the `submit_primary_branch` key. Primary
  never affects acceptance (`adapter.py` docstring: acceptance never depends
  on `primary_branch`).
- Feedback strictness is the max over ticked members
  (`normalize_feedback`): `approve`/`commit` are `disabled`, `feedback` is
  `required`, so `approve+commit` cannot carry feedback while `feedback`
  must. `reject` is `disabled`.

### The three meanings of the tale AND branch

This is the record's core payoff and the one thing the algebra record could
not show with its toy query:

```python
# src/sase/plan_approval_choices.py
def plan_approval_protocol_for_selection(selected, *, tier):
    # tale: ("approve","commit") -> (commit True, run True)
    #       ("approve",)         -> (commit False, run True)
    #       ("commit",)          -> (commit True, run False)
```

Observed this turn:

- `('approve','commit')` → `action='approve', commit_plan=True,
  run_coder=True` → message `Tale approved`.
- `('approve',)` → `commit_plan=False, run_coder=True` → `Plan approved`.
- `('commit',)` → `commit_plan=True, run_coder=False` → `Plan committed`.

In gate-algebra terms: AND means *can be combined*, never *mandatory* — and
here each subset has a distinct product meaning (coder + commit, coder
without commit, commit without coder). The shell-`case` picture from the
algebra record extends by one line (`commit)` saves without an agent):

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

### Execution, acceptance, and idempotence (plan flavor)

- `execute_gate_selection` docstring (unchanged): ticked ids normalized to
  query order, run one at a time; a later member may fail after earlier
  members took effect; every attempt journaled; identical resubmission over
  an incomplete attempt raises `partial_attempt`; reviewer chooses `resume`
  (replay recorded results, retry from failure) or `restart` (fresh attempt).
  Because restart exists, **AND-branch commands must be idempotent**.
- Plan flavor: each plan option command is a hashed `commands/<id>` Python
  wrapper (`plan_gate_command_script`) executed with JSON on stdin, never
  templated into argv. `execute_plan_gate_command` re-validates the plan
  file (`require_plan_approval_validation`), builds the runner protocol via
  `plan_response_json`, copies `decision_*` inputs into the result, and for
  epic approve stamps `epic_launch_owner: host`. A plan command failing
  validation fails the member like any command failure.
- Accepted ≠ completed holds for plans: decision acceptance writes a receipt
  and dismisses the notification before the slower command execution
  publishes the terminal `response.json`; identical resubmissions replay,
  conflicting ones are rejected. The record should repeat the one-line
  caution (never promise exactly-once) but keep the receipt/terminal
  diagrams in the algebra record by reference.

### Routing: the eight tale routes and the six epic routes

`plan_gate_turn/create.py: plan_gate_turn_block` is the authoritative route
table (verified verbatim this turn):

Tale (`plan_gate_turn_block("tale")["branches"]`):

| Branch key | Status | Follow-up | Meaning |
| --- | --- | --- | --- |
| `approve+commit` | TALE APPROVED | `Implement the approved plan.` → `--code`, `fork: none` | Coder + commit |
| `approve` | PLAN APPROVED | same coder prompt | Coder, no commit |
| `commit` | PLAN COMMITTED | `prompt: null`, `fork: none` | Saved, **no agent** |
| `reject` | PLAN REJECTED | none | Terminal |
| `feedback` | FEEDBACK | `Revise the plan using the reviewer feedback.` → `--plan-@`, `fork: session` | Replanner |
| `timeout` / `stopped` / `failed` | PLAN TIMED OUT / CANCELLED / FAILED | none | Nobody answered: nothing launches |

Epic (`plan_gate_turn_block("epic")["branches"]`): `approve` → EPIC
APPROVED with `prompt: null`, `fork: none` (no follow-up agent!);
`reject`/`feedback` as above; `timeout`/`stopped`/`failed` terminal. Epic
approve *launches* through a host side effect, not a follow-up prompt:
`adapter_plan.py: apply_plan_side_effects` calls `prepare_epic_launch`
unless `epic_launch_mode` is `skip` (modes `launch`/`detached`/`skip`) or the
bundle already recorded a launch. That asymmetry — tale approves *route to a
coder*, epic approves *launch as a side effect* — belongs in the record in
one sentence.

Subset routing is reserved to plan kinds:
`SUBSET_BRANCH_GATE_KINDS = frozenset({"epic_plan", "plan"})`
(`model_turn.py:35`); `subset_branches_allowed(kind)` gates whether
`shell.branches` may name `approve`, `commit`, and `approve+commit`
individually. A custom gate routes per whole branch. Answered outcomes
inherit top-level `next` when their key declares none; unanswered outcomes
are explicit-only — "a gate that nobody answered never silently spawns an
agent" (`followup_policy.py: resolve_gate_followup` docstring).

### Who can answer: TUI, CLI, Telegram, mobile, and `%auto`

- One bundle, many surfaces: TUI plan modal, `sase gate answer`, Telegram,
  mobile, and `%auto` all resolve through the same durable bundle and the
  same `execute_gate_selection` (`source="auto_resolution"` for auto).
- `%auto` tier coverage (`_plan_gate_metadata.py`): bare `%auto`
  (`None`/`""`) covers both tiers; `:tale`/`:plan` cover tale only;
  `:epic`/`:epic_plan` cover epic only; anything else raises
  `invalid_auto_argument`. A cross-tier argument parks as manual
  (`plan_auto_covers_tier` false → manual), and creation dims the pending
  display accordingly (`recorded_auto_covers_plan`). The record should say
  "opt-in per gate" and leave the full matrix to Notes.
- Plan `%auto` answers through the same executor, so auto-approval is a
  reviewer like any other — the gate does not care whether the evaluator is
  a human or a rule.

### Beyond the query (one line each, kept out of the claim)

- **Inputs:** typed form fields compiled into each option's stdin schema —
  `coder_prompt`/`coder_model`/`wait` on tale approve+commit members (both
  members admit them though only approve consumes them), `epic_launch_mode`
  (`launch`/`detached`/`skip`)/`wait`/`capacity` on epic approve,
  `decision_*` raw properties wherever the plan carries decisions, plus
  `feedback` (required) on the feedback option only
  (`plan_gate.py: _plan_input_schema`). An option is a parameterized
  command, richer than yes/no.
- **Edit plan action:** `edit_plan` (`plan_gate_edit_operation`): `kind:
  edit_file`, `target: plan.md`, `edit_target: origin` (the durable file
  under `~/.sase/plans/` that `sase plan propose` wrote, not the bundle
  copy), label `Edit plan` / `Edit epic plan`, key `e`, accepted only when
  `sase plan validate` passes. Repeatable, **never answers** — actions are
  how the reviewer *decides*; options are how the gate is *answered*. Edited
  decisions are frozen: changing them raises `decision-frozen`
  (`adapter_plan.py: validate_plan_edited_resource`).
- **Decisions:** when the plan carries decisions, `decision_*` inputs ride
  on approve/commit/feedback (tale) or approve/feedback (epic) and are
  validated against a frozen digest; auto-approval posts a quiet receipt
  (`_post_plan_auto_receipt_best_effort`).
- **Timeout:** expiry is just another route (`PLAN/EPIC TIMED OUT`, amber,
  no agent).
- **History in one line:** choices + extras collapsed into the option query
  by `789cbfe5d7` (2026-07-17, `feat(notification-gates)!: add option-query
  gate contract`); the old extras became AND members, choices became
  singleton OR branches.

## History of the plan abstraction (origin-story material)

Two findings give the record its "how we got here" paragraph; both were
established in the consolidation and re-verified here:

1. **The inverted formula.** `~/bob/sase_gate.md` (2026-06-22 project note)
   sketches `Sase plan notifications are just a special type of sase cmd
   notification! (approve OR reject OR feedback) AND commit`. That formula is
   illegal in today's grammar (`OR may not appear inside a parenthesized
   branch`) — and rightly so: AND binds tighter than OR and conjunction
   distributes, so the sketch would commit on reject. The live
   `(approve AND commit) OR reject OR feedback` puts `commit` inside the
   approve branch, which is exactly what makes reject safe. The operators
   look swapped; they are a different, better algebra.
2. **Choices + extras → query.** Until 2026-07-17 a gate had "choices" (one
   terminal decision) plus "extras" (independently selectable add-on
   commands). Commit `789cbfe5d7` collapsed both into the option query: a
   choice became a singleton OR branch, extras became AND members. Tale plan
   approval is the only built-in gate that kept both halves, which is why it
   is the fully loaded example.

## Draft material for the record

### Claim-field alternates

| Alternate | Trade-off |
| --- | --- |
| Title *Plan Approval Is the Fully Loaded Gate*, same claim (recommended) | Clusters with `Plan Mode …`; one-slot generic/detail inversion; no jargon. |
| Title *Tale Approval Is the Fully Loaded Gate*, claim swaps `Tale` for `Plan` throughout | Sorts after `Plan Mode …` (generic → detail); introduces tier jargon in the blurb. |
| Claim "Plan approval is one query with three answers on its first branch: both together launches the coder and saves the plan, either alone does half." (30 words) | Spells out the three meanings without symbols; 2 words over the band and drier. |
| Clamshell one-liner for `## Draft`: "OR picks the fate, AND ticks the chores, and the tale branch lets me pick both, either, or neither chore." | Voice-forward but cute; chores/fate is not SASE vocabulary — keep out of the claim. |

### Suggested body sketch

Assembled so the record stays far shorter than this report; each paragraph
uses the algebra terms without redefining them:

1. *Definition.* Tale plan approval is `(approve AND commit) OR reject OR
   feedback` over pre-written hashed commands; epic is the same gate with
   AND removed.
2. *The three AND meanings.* Both ticked launches the coder and commits the
   plan; `approve` alone runs the coder without committing; `commit` alone
   saves the plan and launches no agent. AND means *can combine*, never
   *must*.
3. *Execution.* Ticked commands run in query order, stop at the first
   failure, resume or restart (so keep them idempotent); acceptance is not
   completion.
4. *Routing.* Five answered outcomes plus nobody-answered make eight routes:
   both/approve → coder, commit → none, feedback → replanner,
   reject/timeout/stopped/failed → none. Epic approve launches the epic as a
   host side effect instead of a follow-up.
5. *Furniture.* Edit plan never answers (it is how you decide); `%auto`
   answers through the same executor; typed inputs (coder prompt, wait,
   capacity, launch mode, decisions) ride on the options; cross-link *A Gate
   Is an OR of ANDs* and *Plan Mode is a Gate*.

The `case` block above is the one code block worth keeping in the eventual
draft (the `&&` is real execution semantics; the `case` is the OR; `next` is
the gate turn).

### Suggested dated Notes bullets

Merged and deduped; each fits the record's `## Notes` register:

- Tale query `(approve AND commit) OR reject OR feedback` (epic `approve OR
  reject OR feedback`); five tale answers, three epic; eight tale routes,
  six epic, plus `timeout`/`stopped`/`failed` never spawn.
- `approve+commit` → coder + commit; `approve` → coder only; `commit` →
  saved, no agent; `feedback` → replanner (`--plan-@`); `reject` terminal.
- Epic `approve` has no follow-up prompt — the epic launches as a host side
  effect (`prepare_epic_launch`; `skip` launches nothing).
- Subset branch keys reserved to `plan`/`epic_plan`
  (`SUBSET_BRANCH_GATE_KINDS`); custom gates route per whole branch.
- Edit plan (`e`, `edit_target: origin`) is repeatable and never answers;
  accepted only when `sase plan validate` passes; decisions frozen.
- `%auto`: bare covers tale + epic; `:tale`/`:plan` tale-only;
  `:epic`/`:epic_plan` epic-only; cross-tier parks manual; same executor,
  `source: auto_resolution`.
- Inputs: `coder_prompt`/`coder_model`/`wait` (tale), `epic_launch_mode`
  (`launch`/`detached`/`skip`) + `capacity` (epic), `decision_*` where the
  plan carries decisions; feedback required only on `feedback`.
- `primary_branch` is `branches[0]` (TUI ★); acceptance never depends on it.
- History: 2026-06 inverted `(approve OR reject OR feedback) AND commit`
  (illegal today — would commit on reject); 2026-07-17 `789cbfe5d7`
  collapsed choices + extras into the query.
- Live scale pointer (dated snapshot from consolidation, apollo 2026-12-05):
  ~2,500 gate bundles; plan 655 · epic_plan 323. Recount before placing.

### Optional neighbour edit

Add one sentence to *Plan Mode is a Gate* noting the tale query literally,
so the instance record pays off this record's abstraction (carried over from
the consolidation's neighbour-edit proposal).

## Open questions for the lead (not decisions)

1. Title sort: `Plan Approval …` (clusters, one-slot inversion) vs `Tale
   Approval …` (generic → detail, tier jargon)? Recommendation above is the
   former; either is defensible.
2. Whether to recount gate-bundle scale on apollo before placing (the
   consolidation's 655/323 snapshot is dated 2026-12-05 and will drift).
3. Whether the epic side-effect asymmetry (follow-up vs host launch)
   deserves a second figure or one sentence suffices — I recommend one
   sentence; the tale `case` block carries the visual weight.

## Sources and provenance

**Date:** 2026-12-05 · **Researcher:** mus (independent swarm report; peer
`__cdx`/`__cld`/`__grk` reports for this prompt were not located, opened, or
read) · **Checkout:** sase at `05cb9970cf` (consolidation at `25d7ede23f`).

- Shared input: `202612/gate_algebra_record/gate_algebra_record.md`
  (consolidation; the OR-of-ANDs claim, grammar, routing, history, and the
  tale/epic kind table it contains).
- Album: `~/bob/sase_blog_zettel.md` (frontmatter `walk_by: section`,
  `index_group_by: section`; `[!records]` header currently 67 zettels);
  live Gates records `sase_blog_zettel/a_gate_is_an_or_of_ands.md`,
  `a_gate_never_blocks_an_agent.md`, `plan_mode_is_a_gate.md` (titles,
  claims, walk lines quoted above).
- Origin sketch: `~/bob/sase_gate.md` Notes —
  `(approve OR reject OR feedback) AND commit` (line 40).
- Code (all paths repo-relative to the sase checkout):
  `src/sase/notification_gates/query.py` (grammar docstring, `parse_gate_query`,
  `GateQueryError` diagnostics); `selection.py: resolve_selection`,
  `normalize_feedback`; `executor.py: execute_gate_selection` docstring
  (query order, fail-fast, journal, `partial_attempt`, resume/restart,
  idempotence); `model_turn.py:35` (`SUBSET_BRANCH_GATE_KINDS`),
  `subset_branches_allowed`; `adapter_registry.py` (twelve kinds incl.
  `hitl`); `gate_turn/followup_policy.py: resolve_gate_followup`
  (answered-inherits vs unanswered-explicit-only);
  `src/sase/_plan_gate_metadata.py: plan_gate_query`,
  `plan_gate_option_ids`, `plan_gate_edit_operation`,
  `plan_gate_option_label/icon`, `plan_auto_covers_tier`,
  `validate_plan_auto_argument`; `src/sase/_plan_gate_shared.py`
  (`TALE_PLAN_SUBMIT_GROUP`, option ids, `PLAN_RESOURCE_PATH`);
  `src/sase/plan_gate.py: build_plan_approval_gate_spec`,
  `_plan_gate_option`, `_plan_input_schema`, `_plan_result_schema`;
  `src/sase/_plan_gate_command.py: execute_plan_gate_command`;
  `src/sase/_plan_gate_envelope.py: translate_plan_gate_response`;
  `src/sase/notification_gates/adapter_plan.py`
  (`apply_plan_side_effects`, `prepare_epic_launch`, `decision-frozen`);
  `src/sase/plan_approval_choices.py:
  plan_approval_protocol_for_selection`,
  `plan_approval_response_message_for_selection`;
  `src/sase/plan_gate_turn/create.py: plan_gate_turn_block`
  (tale eight-branch and epic six-branch tables quoted above);
  `src/sase/plan_gate_turn/followup.py: plan_next_action`;
  `src/sase/ace/tui/modals/plan_approval_gate_data.py`,
  `gate_branch_layout.py: plan_branch_submit_text`, `gate_primary_footer.py`
  (TUI Tale group, ★ primary, submit labels); `src/sase/macros/skills/sase_gate.md`
  (canonical `(restart AND verify) OR reject` example, per consolidation).
- History: `git show --stat 789cbfe5d7`
  (`feat(notification-gates)!: add option-query gate contract`, 13 files,
  choices/extras removed, query added).
- Verification probes run this turn (repo venv, `PYTHONPATH=src`),
  observed outputs:
  - `parse_gate_query('(approve AND commit) OR reject OR feedback') →
    query '(approve AND commit) OR reject OR feedback',
    branches (('approve','commit'),('reject',),('feedback',))`;
    epic input → three singletons.
  - Refusals re-probed: `(a OR b) AND c → OR may not appear inside a
    parenthesized branch`; `((a)) → Expected an option`; `a OR a → appears
    more than once`; `a || b → Unexpected character '|'`.
  - `resolve_selection` on tale-shaped envelope: `['approve','commit'] →
    ('approve','commit')`; `['approve']`, `['commit']`, `['reject']`,
    `['feedback']` resolve; `[] → empty_selection`;
    `['approve','reject'] → selection_crosses_branches`.
  - `plan_approval_protocol_for_selection` (tale): `(approve,commit) →
    commit True/run True (Tale approved)`; `(approve,) → commit False/run
    True (Plan approved)`; `(commit,) → commit True/run False (Plan
    committed)`.
  - `plan_gate_query('tale')/(option ids)` and `('epic')` as quoted above;
    `plan_gate_turn_block('tale'/'epic')['branches']` JSON as tabulated
    above; `plan_gate_edit_operation('tale'/'epic')` (`edit_plan`,
    `edit_file`, `target plan.md`, `edit_target origin`, key `e`,
    `sase plan validate` gate) as observed.
- Audited memory: no new memory reads were required beyond the album and
  code; governing decisions are those the consolidation already adjudicated
  (`decisions:gates-never-block`,
  `decisions:handoffs-end-through-host-completion` own the neighbour
  record's territory, not this claim).
