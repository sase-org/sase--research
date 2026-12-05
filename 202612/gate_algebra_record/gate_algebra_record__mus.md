# Gates as Boolean Commands — research for a new `gate` zettel (independent research)

> **Research query:** The `Gates` section of the `~/bob/sase_blog_zettel.md` album
> feels thin (2 records). Research the full power of SASE gates — framed as
> "commands ANDed and ORed together" — so Bryan can write one excellent new gate
> record that says it all as simply (but not simpler) than possible.
> Prior peer reports in this swarm (`__cdx`, `__cld`, `__grk`) were not consulted;
> only filenames were listed to avoid overwrite.

**Date:** 2026-12-05 · **Researcher:** `mus` (independent swarm member)

## Scope and method

- Read the album note `~/bob/sase_blog_zettel.md` in full (frontmatter `record:` /
  `section:` schema, `walk_by: section`, `index_group_by: section`, and the
  `[!records]` tally: 66 zettels, **🚦 Gates · 2**).
- Read both existing gate records in full:
  `~/bob/sase_blog_zettel/a_gate_never_blocks_an_agent.md` and
  `~/bob/sase_blog_zettel/plan_mode_is_a_gate.md`, plus neighbor records
  `turn_session_clan_tribe.md` and `finalizers.md` for voice/walk-line shape.
- Read the album/record contract in the opened bob-cli checkout
  (`sase repo open bob-cli` → `.../repos/external/projects/bob-cli`):
  `docs/records.md` ("Albums and record notes").
- Read the live gate implementation in this workspace at SASE HEAD, centered on
  `src/sase/notification_gates/`: `query.py` (the AND/OR grammar), `model_options.py`
  (`GateOption`, `GateCommand`, `GateGroup`, `normalize_gate_structure`),
  `branches.py` (`GateBranchData`), `selection.py` (`resolve_selection`),
  `model_request.py` (`GateSpec`), `model_turn.py` (`GateTurnSpec`,
  `GateTurnBranchSpec`), `model_operations.py` (`GateOperation` actions),
  `executor.py` (`execute_gate_selection`), `decision.py` (fast acceptance receipt),
  `service_creation.py` (`create_gate`), plus the canonical example
  `src/sase/_plan_gate_metadata.py` (`plan_gate_query`) and the CLI reference
  `docs/reference/cli/gate.md` and glossary `docs/reference/glossary.md` (`Sase Gate`).
- Read audited memory: `sase memory read glossary:"sase gate"` and
  `sase memory read roster:decisions` + `decisions:gates-never-block`.
- No file under `research/202612/` was opened beyond directory listing except this
  report's own existence check.

## The Gates section today (the gap)

The album (`sase_blog_zettel.md`, lines 28–45) declares the record schema:

```yaml
record:
  noun: zettel
  label: Zettel
  dated_notes: true
  fields:
    status:
      required: true
      values:
        seed: 🌱 Seed
        draft: ✍️ Draft
        ready: ✅ Ready
        placed: 📌 Placed
        later: ⏭️ Later
        cut: ✂️ Cut
    claim:
      required: true
    section:
      values:
        gate: 🚦 Gates
        # …15 other sections…
      required: true
walk_by: section
index_group_by: section
```

So a new record needs `parent: "[[sase_blog_zettel]]"`, `type: "[[record]]"`,
`title:`, `status:` (both gate records are `seed`), a one-claim `claim:`, and
`section: gate`. The file lives at `~/bob/sase_blog_zettel/<stem>.md` with a walk
line (`‹ prev · ↑ index · next ›`); body prose is optional (`dated_notes: true`).

The two existing gate records (album lines 92–94) cover only two of gate-ness:

1. `a_gate_never_blocks_an_agent` — **lifecycle / ownership.**
   Claim: "Creating a gate ends the agent's turn; the host owns the wait, so a
   human checkpoint never holds a live model or a runner slot hostage."
   This is the user-visible consequence of `decisions:gates-never-block`
   (partly superseded by `decisions:handoffs-end-through-host-completion`:
   creating a gate now *stages a handoff* and the turn completes through
   `/sase_final`; the no-blocking principle stands).
2. `plan_mode_is_a_gate` — **one instance.**
   Claim: "Plan mode is one instance of a deeper primitive — a durable,
   command-backed gate that pauses work until a human or rule answers."
   True, but it names the primitive without defining its shape.

Neither record says what a gate *is* structurally — the thing Bryan's prompt
gestures at: a bundle of commands combined with AND and OR. That is the hole the
new record should fill. Natural walk order: keep `plan_mode_is_a_gate` first
(instance → tease), put the new abstract record second (the general form), keep
`a_gate_never_blocks_an_agent` last (the consequence). Or place the new record
between the two: instance → form → consequence. Either way it bridges them.

## What a gate is (abstract, grounded)

The glossary (`docs/reference/glossary.md`, `Sase Gate`) is the tightest
existing definition, and the code bears it out:

> A sase gate is a durable, command-backed request for one user decision,
> created when work must pause for the user.

Unpacked into the five facts a record-writer needs:

1. **Durable bundle, not a message.** `create_gate`
   (`src/sase/notification_gates/service_creation.py`) writes a bundle under
   `~/.sase/interaction_requests/<kind>/<request-id>/` holding the hashed
   request, the reviewed content, and the argv commands. The notification row
   (TUI, Telegram, mobile, `sase gate`) is only the transport projection — every
   surface answers the same bundle. Creation is idempotent by request id.
2. **One question, answered once.** Answering writes `response.json` exactly once
   (`executor.py: execute_gate_selection`); a fast-acceptance receipt
   (`decision.py: accept_gate_decision` → `decision_receipt.json` under its own
   `.acceptance.lock`) makes the decision visible and dismisses the notification
   before slow command/archive/launch work finishes. Resubmitting the identical
   selection replays the receipt; naming a different decision conflicts.
3. **Options are commands.** Each `GateOption` (`model_options.py`) carries an
   `id`, a `label`, and a shell-free `GateCommand` (`argv`, no shell) plus a
   typed `input_schema` (JSON delivered on stdin, never as argv), an optional
   `result_schema`, `feedback` (`disabled|optional|required`), `requires_tty`,
   and per-option `inputs`. Answering runs commands; there is no "message-only"
   gate.
4. **The query is Boolean logic over those commands.** This is the AND/OR core
   (next section) — `query.py: parse_gate_query`, `model_options.py:
   normalize_gate_structure`, `selection.py: resolve_selection`.
5. **Two halves: gate vs. gate turn.** A gate with no `turn` block settles only
   as answered/cancelled/timed-out and is for non-agent callers (`sase gate wait`
   — "an agent observes a gate turn through the session it hands off to, never
   by waiting"). A gate carrying a `turn` block (`model_turn.py: GateTurnSpec`)
   is a **gate turn**: it owns the decision, outlives its creator, runs the
   selected commands, and hands the typed outcome to a recorded follow-up
   (`GateTurnNext`: `prompt`/`output`/`fork`/`model`/`suffix`/`role`), settling
   as `completed|failed|timeout|stopped|lost`. Members are named
   `<session>--gate`, `--gate-0`, … Inspect with `sase gate list/show`.

Two further power features worth knowing (record probably *excludes* them, Notes
may keep one):

- **Actions are repeatable and never answer.** `GateOperation`
  (`model_operations.py`): `edit_file` (iterate on the reviewed content, incl.
  `edit_target: "origin"`) and `run_command` (dry-run / inspect with declared
  `targets`). "It exists so a reviewer can iterate toward a decision … instead
  of being forced to answer or cancel." `sase gate act` runs them.
- **Automatic gates.** The `auto` block (`model_request.py: _GateAuto`) lets a
  rule (`%auto` + autonomy record) resolve the gate with no human. Tale/epic
  plan gates demonstrate it (`_plan_gate_metadata.py: plan_auto_covers_tier`).
  Typed kinds (`plan`, `epic_plan`, `question`, `launch`, task triage) have
  front doors; `sase gate create` builds a `custom` one.

## The AND/OR core (what "commands ANDed and ORed together" means literally)

The query language (`src/sase/notification_gates/query.py`, module docstring) is
deliberately flat:

```text
query  := branch ( OR branch )*
branch := option ( AND option )* | "(" option ( AND option )* ")"
option := [a-z][a-z0-9_-]*
```

`AND` binds tighter than `OR`. Parentheses may make an AND branch explicit but
may not nest or contain OR. So **every gate query is in disjunctive normal
form: an OR of ANDs.** Canonical rendering joins branches with ` OR ` and wraps
multi-option branches as `(a AND b)`.

Semantics, verified across `normalize_gate_structure`, `branches.py:
GateBranchData.from_envelope`, and `selection.py: resolve_selection`:

- **OR = the reviewer's exclusive choice.** Branches are mutually exclusive
  alternatives. The envelope invariant (`branches.py`) is that flattened
  branches partition the option ids exactly (each option appears in exactly one
  branch), and every multi-option branch has a matching display `GateGroup`
  (submit control label/icon).
- **AND = commands that run together, in query order, when jointly selected.**
  `execute_gate_selection` normalizes submitted ids to query order, then runs
  the selected options' commands sequentially. "An AND branch runs its commands
  one at a time, and a later member may fail after earlier members already took
  effect" — hence the journal, `partial_attempt`, `retry: resume|restart`, and
  the rule that **AND-branch commands must be idempotent** (`executor.py`
  docstring).
- **Answering = picking a non-empty subset of exactly one branch.**
  `resolve_selection` rejects empty, duplicate, unknown, and cross-branch
  selections (`selection_crosses_branches`); a subset of one branch is accepted
  and only the selected subset's commands run. So in `(approve AND commit)` the
  reviewer can take both (the canonical path, and the required
  `primary_branch`) or a subset — the AND lists what *may run together*, not a
  forced all-or-nothing.
- **`primary_branch` = the canonical happy path.** `normalize_primary_branch`
  requires it to exactly match one complete branch in canonical order. Surfaces
  (e.g. plan approval) present it as the default submit.

The canonical real-world example is the tale plan gate
(`src/sase/_plan_gate_metadata.py: plan_gate_query`):

```text
tale plan:  (approve AND commit) OR reject OR feedback
epic plan:  approve OR reject OR feedback
```

Three branches, one AND. Approving a tale plan runs two commands (approve the
plan, then commit/publish it — `kind_validation/plan.py:
_validate_plan_options` pins `commands/approve`, `commands/commit`); rejecting
or requesting feedback runs one. The epic tier shows the degenerate case: pure
OR over singletons. `sase gate show` prints exactly this (branches, per-option
inputs, actions) so an author can check the gate "asks for what you intended"
(`docs/reference/cli/gate.md`).

Mental model for the record: **a gate is a Boolean formula whose atoms are
shell-free commands with typed inputs.** OR is the human's decision; AND is the
machine's transaction. The formula is small on purpose (flat DNF, no nesting) —
that flatness *is* the power: every gate in every surface (TUI, Telegram,
mobile, CLI, `%auto`) answers through the same `resolve_selection` +
`execute_gate_selection` path, so the reviewer, the docs, and the audit journal
all see the same branches.

## What to leave out (simply, not simpler)

A one-claim zettel cannot carry all of §2–§3. Recommended cuts:

- Bundle paths, hashes, locks, `response.json`/`decision_receipt.json`, journal
  and retry mechanics — docs-level durability detail.
- `input_schema`/`result_schema`, `requires_tty`, resources, per-kind front
  doors, `auto` policy evaluation — real power, but second-record material (an
  "inputs" or "auto" zettel) or `## Notes`.
- Gate-turn follow-up fields (`fork`/`output`/`model`/`suffix`/`role`,
  per-terminal-branch overrides in `GateTurnBranchSpec`, workspace
  `inherit|release`) — belongs to the existing `a_gate_never_blocks_an_agent`
  record's territory; the new record should nod at "hands off" at most.
- `edit_file`/`run_command` actions — tempting ("a gate you can argue with
  before you answer"), but a separate crisp claim; at most a Notes pointer via
  `sase gate act`.

## Draft material for the new record

Filename suggestion: `~/bob/sase_blog_zettel/gates_are_boolean_commands.md`
(any stem; must satisfy the album's `record.noun: zettel` folder convention).

Frontmatter skeleton (matches both existing gate records):

```yaml
---
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "<pick>"
status: seed
claim: "<one of below>"
section: gate
created: <timestamp>
---
```

Candidate titles: "Gates Are Boolean Commands", "A Gate Is a Choice of Commands",
"A Gate Is an OR of ANDs".

Candidate claims (in Bryan's voice; pick one, keep the rest as Notes):

1. (Recommended — the AND/OR frame, still plain English:)
   "A gate is a choice between commands: each option runs a command, AND groups
   commands that run together, and OR lists the mutually exclusive branches the
   reviewer picks from — one question, answered once, with every surface
   answering the same bundle."
2. (Shorter, punchier, slightly lossier — drops the durability half:)
   "A gate is a Boolean formula over commands: OR is the reviewer's decision,
   AND is the machine's transaction."
3. (Most complete, longest — closest to the glossary, risks overstuffing:)
   "A gate is a durable, command-backed question whose answers are Boolean
   branches over commands — AND runs a branch's commands in order, OR picks
   exactly one branch — asked once, answered once, and continued by handoff,
   never by waiting."

Why option 1: it lands all four load-bearing facts — (a) atoms are commands,
(b) AND vs OR roles, (c) single durable question ("answered once … same
bundle" implies `response.json` + transport projection without naming them),
(d) "every surface answering the same bundle" covers TUI/Telegram/mobile/CLI —
in one breath, and it bridges the two existing records (generalizes
`plan_mode_is_a_gate`'s "command-backed" tease; sets up
`a_gate_never_blocks_an_agent`'s handoff consequence). The formal grammar
(flat DNF, subset selection, `primary_branch`, idempotent AND commands) belongs
in `## Notes` or the linked docs, not the claim.

Suggested walk placement: between `plan_mode_is_a_gate` and
`a_gate_never_blocks_an_agent` — instance → form → consequence.

## Gaps and uncertainties

- Subset-of-AND selection (`resolve_selection` accepts a non-empty subset of one
  branch) was verified in code, but no tale-plan UX test was run to confirm the
  TUI surfaces subset picking vs. whole-branch submit; the record wording above
  ("groups commands that run together") is safe under either surfacing.
- `bob records show sase_blog_zettel` / `bob albums check` were not run (vault
  lint is Bryan's nightly path); the frontmatter skeleton follows the two live
  gate records verbatim, so schema risk is low.
- Decisions roster was read; no gate-governing decision beyond
  `gates-never-block` (and its `handoffs-end-through-host-completion` successor)
  bears on the claim's wording.
