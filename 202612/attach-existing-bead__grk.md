# Attach an existing task bead to a Bob task

**Question.** How should an Obsidian task delegate to a sase task bead that already exists, and how should that primitive stay safe for the later standing-bug work?

**Answer.** Build `sase bob attach`. It files an ordinary `#agent` task through `bob capture`, and the next dispatch tick drafts a normal top-level `bob` bead for that task. The existing bead stays the record being finished. It is not the worker, and it is not a parent. For a one-shot attach, harvest snoozes it while the Bob bead runs and closes it when that Bob bead closes `done`. For a standing bug, the same command files an occurrence and leaves the standing bead open.

The nesting sketch is the right outcome and the wrong mechanism. A task bead cannot have a parent, and the close rollup that already exists fires only when a child plan closes.

## This is a good idea

Agent-filed beads never appear in the vault. Bryan's walks, today list, and `#agent` launch path cannot see them. Standing goals have the same hole from the other side: a sase routine that launches an agent directly leaves no task to edit, delay, or refuse.

One primitive covers both, if the two roles stay distinct:

| Role | When | What the agent works | What happens to the named bead |
| --- | --- | --- | --- |
| `delegate` | An existing task should become a vault task | A new `bob` bead | Snoozed, then closed if the Bob bead closes `done` |
| `occur` | A later routine files work under a standing bead | A new `bob` bead | Stays open. Never snoozed |

The vault task should look like every other agent task. Same tag, same today link, same lanes, same review chip. The only new sentence is which bead it continues.

## What already exists

sase-bob already turns one `#agent` task into one `bob` bead. Intake reserves the line, draft creates the bead with `external_ref: bob:req:<digest12>`, and claim binds the agent note. Adoption is only the crash retry of that same bead: one match, type `bob`, same digest, mode, and generation (`sase-bob` `src/bob_sase/draft.py`, `_adoptable`). A bug or feature bead an agent filed will not be adopted. A redo mints another `bob` bead and points `derives-from` at the previous one.

`close_on_delegated_child` is a create-time stamp on the **parent**, set from the task type's `close.delegated_parent_close`. The `bob` type sets it when plan mode is on. Rust applies it in `sase-core` `crates/sase_core/src/bead/mutation/close_remove.rs`: the closed row must be a **plan**, the parent must be a task with the stamp, every child must already be closed, and at least one child plan must be `done`. A missing return or answer withholds the parent and writes "Delegated close withheld". A canceled or superseded plan does not roll the parent up. An ordinary bug bead does not carry the stamp. sase-bob's real-sase plan suite already checks that.

The bead model forbids the other half of the sketch. `IssueWire::validate` rejects a task with `parent_id` (`sase-core` `crates/sase_core/src/bead/wire.rs`). Docs say the same thing: a task is an independent work item with no parent or tier (`sase` `docs/reference/work-units/beads.md`). A task may **own** a child plan. It may not **be** a child. `parent_id` is not on the update wire, so an existing bead cannot be reparented later either.

```mermaid
---
title: "Can the Bob bead sit under the existing task?"
accTitle: "Why a nested Bob task bead is refused"
accDescr: "Nesting is refused because a task bead cannot have a parent. Reusing plan rollup is refused because that close fires only for a child plan. The recommended path is a new top-level Bob bead whose done close lets harvest close the original."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 230
---
flowchart TD
  Q1{{"`**Make the Bob bead a child?**`"}}
  Q2{{"`**Reuse plan rollup?**`"}}
  NO1["`**Refused**<br/>A task cannot have a parent`"]
  NO2["`**Refused**<br/>Rollup needs a child plan`"]
  YES["`**New top-level Bob bead**<br/>Harvest closes the original`"]
  Q1 -->|Yes| NO1
  Q1 -->|No| Q2
  Q2 -->|Yes| NO2
  Q2 -->|No| YES
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q1,Q2 decision
  class YES outcome
  class NO1,NO2 risk
```

A task bead cannot sit under another task, and plan rollup cannot close that parent when a Bob task finishes. Attach creates a top-level Bob bead and lets harvest close the original. Rendered with mermaid-cli 12.0.0 at 704×562 px, fit 92.7%.

Live updates also assume the worker is a `bob` bead. While a run is in progress, title, requirements, and notes replace `bob_task` on that bead (`decisions:task-text-stays-live-on-its-bead`). Task type is immutable, and the `bob` sections are not fields of `bug` or `feature`. Making the existing bead the worker would drop the mirror, the redo lineage, and the plan rollup the bridge already has.

## Requirements adjustments

These replace the sketch in the Bob task. The goal (an Obsidian task that delegates to an existing bead, and a primitive standing bugs can call) stays.

1. **Do not nest the Bob bead under the existing task.** Task beads cannot have `parent_id`. Do not lift that rule for this feature. Child ids, triage, and close all assume tasks are top-level.
2. **Do not reuse `close_on_delegated_child`.** That stamp means "when my last child plan closes `done`, close me." It is create-time and type-scoped. An existing bug bead will never have it, and a Bob task child would not fire it.
3. **The agent works a new `bob` bead.** The existing bead is the record being completed (`delegate`) or the standing invariant being cited (`occur`). One checkbox in the vault. Two beads in sase, on purpose.
4. **Close the original only for `delegate`, and only from harvest, after the live Bob bead is already `done`.** Canceled and superseded generations leave the original open. `occur` never closes the named bead.
5. **v1 is a command, not a new capture token.** `sase bob attach` writes a normal `#agent` task. The delegation target lives in the dispatch ledger. A later `delegate:` line inside the one SASE fence can wait until the Rust block analyzer accepts it (`decisions:task-owned-sase-blocks`: one opaque fence per task; Bob does not interpret the payload).
6. **Do not make standing bugs into goals, and do not build their scheduler here.** A goal is its own store (`decisions:goal-ledger`), and the host binds every launch to one (`decisions:goals-host-binds`). A standing bug is a long-lived task bead that later occurrences cite. Recurrence grammar stays Bob's (`decisions:bob-owns-recurring-occurrence-spawn`), but the examples ("daily, only when `just toobig` fails") are conditions Bob cannot see. The later task should keep the check in a sase routine and call `sase bob attach --role occur`. The routine must not launch the agent itself.

## Recommended design

### The command

```text
sase bob attach sase-abc
sase bob attach sase-abc --note sase_bob --title "Ship the filed fix"
sase bob attach sase-standing --role occur --title "toobig failed · 2026-12-27"
```

`delegate` is the default. `--close` is implied for `delegate` and refused for `occur`. `--recipe` optionally sets the one SASE fence (`#plan`, a swarm, a model). Empty means a direct `#agent` task.

The note defaults to the Bob note stem whose `bob_sase.routes` entry is this bead's project. Zero matches or several matches refuse and name the candidates. `--note` picks one.

Block id is `b-` plus the bead id, sanitized to what Bob accepts. If that id is already on the note, the command refuses and prints the existing task. It does not invent a second id.

### What Bryan sees

On the project note, after capture, the task is a normal agent task. `#agent` links it into today (`decisions:agent-tasks-land-in-today`) and raises Ready to Next (`decisions:task-lanes-are-sticky`). No hand-edited checkbox.

```markdown
- [*] #task Ship the filed fix ^b-sase-abc
  - Continues bead `sase-abc`. The agent works the Bob bead for this task.
```

A recipe, when there is one, is the single Zone-3 fence. The "Continues bead" line is a note, for people. The ledger is what dispatch trusts. Editing the sentence does not retarget the bead. `sase bob doctor` warns when the sentence and the ledger disagree.

Dispatch then drafts the usual `bob` bead. Its worker rules add one line: read the named bead, and do not file a duplicate. Live updates keep flowing to `bob_task` on the new bead.

In the Beads pane the original shows snoozed, with the reason naming the Bob bead. The Bob bead shows a `related` link whose reason is `delegates sase-abc`. That link is a trail. The ledger column is the authority. `derives-from` stays reserved for redos, which already reject a second outgoing `derives-from`.

### Ledger

Under the same dispatch lock that intake uses, before `bob capture` returns:

- `delegate_bead_id`
- `role`: `delegate` or `occur`
- `close_target`: true only for `delegate`

Intake copies those onto the request when it reserves that block. Draft still creates one new `bob` bead with a fresh `bob:req:` external ref. It does not set `parent_id`. It writes the `related` link. If capture fails, the intent row is dropped.

Hold the lock across the capture and the intent write so a tick cannot draft a second, unlinked `bob` bead for the same new task.

### Who may be named

Refuse, and write nothing, when:

- the bead is missing, closed, or not a task
- the type is `bob` or `flag` (it already has a dispatch life, or a removal life)
- `delegate` and any child plan is still open (this bead is already sponsoring work; closing it would be refused)
- `delegate` and the bead is `in_progress` with an assignee (someone is already on it)
- another live delegation already names it
- the bead's project is not the project the chosen note routes to

`occur` allows a standing bead that already has closed or open child plans. It does not snooze that bead.

### Close, snooze, and failure

For `delegate`, after the Bob bead exists, snooze the original for 90 days. Reason: `Delegated to <bob-bead>`. Harvest renews the snooze if it wakes while that Bob bead is still open, so a `+1` or a short snooze cannot hand the original to TaskTriage in the middle of the run.

When the **live** generation's Bob bead closes `done` and the ledger has no newer open generation for that task:

1. If the original requires a return, record one first. Summary and verify come from the Bob return. Evidence is that return's evidence. If there is nothing to record, withhold.
2. Close the original `done` with reason `delegated work landed`. Close already clears a snooze.
3. If close is refused (return, answer, or an open descendant that appeared later), cancel the snooze, append `Delegated close withheld` plus the refusal, and leave the bead open.

A canceled or superseded Bob bead cancels the snooze, notes the failure, and does not close the original. A redo's new Bob bead keeps the same `delegate_bead_id`. Closing an older generation must not close the original. The planner should confirm, against current redo code, that a replaced generation is not itself closed `done`.

`occur` skips this whole section. The standing bead stays open across every occurrence. Each occurrence is its own `bob` bead with its own plan rollup, so a `#plan` occurrence still closes **its** Bob bead when its child plan lands. That existing rollup is unchanged.

Vault completion stays on the path harvest and `bob agents accept` already use. Attach does not flip a checkbox. Lanes stay Bob's.

### Failure the user can see

| What went wrong | What they see |
| --- | --- |
| Named bead cannot be attached | The command prints the reason and writes no task |
| Capture worked, draft has not run | The task is in the vault; `sase bob dispatch` shows the intent; the Bob bead appears on the next tick |
| Original cannot be closed | It wakes, with a withheld note, and the Bob task still goes to review |
| Bob bead canceled | The original wakes, with a note, and stays open |
| Standing occurrence finishes | Only that occurrence's Bob bead closes |

## Where the work goes

| Repo | v1 change |
| --- | --- |
| `sase-bob` | `sase bob attach`, ledger columns, draft link, harvest snooze/close. Calls `bob capture` and the existing bead API. Does not open vault files. |
| `sase` | No bead-model change. Docs for the command once sase-bob's command page lands. Workers need the new rule line in the drafted description. |
| `sase-core` | No `parent_id` change and no new rollup. Close and snooze stay the Rust API (`decisions:rust-core-required`). A later `delegate:` fence token would be an analyzer change, not v1. |
| `bob-cli` | No grammar and no queue type in v1. `bob capture` on a server still writes directly (`decisions:servers-queue-note-writes`, claim 5) and sync merges block by block. |

A dedicated `delegates` artifact relation would read more clearly than `related` on the bead page. It costs a closed-registry change in sase-core. Ship `related` plus the ledger first. Add the relation only if the page is hard to read.

## Standing bugs, and nothing more

The later task ("Agents launched via routines should require a standing bug") should call:

```text
sase bob attach <standing-bead> --role occur --title "<why this run>" --recipe "<launch>"
```

when its condition is true. The routine stops at filing the task. Dispatch launches the agent, the same way it launches any `#agent` task. The standing bead is the invariant ("Keep Python files at most 700 lines"). It is not a goal record and not a parent.

Do not build in this feature: the condition checks, the schedule, team-level bug tiers, or a second occurrence spawner. Bob already spawns the next occurrence when a **recurring** task is closed through a managed path. That trigger is "the previous one finished," which is the wrong trigger for "daily, and only when the check fails." If someone later models a standing bug as a Bob recurring task anyway, they must check whether the SASE fence and the continues-bead note are in the traveling recipe. The decision names reqs, drawers other than Notes, and open subtasks. It does not name the fence.

If those routine-created tasks start showing up in the sync conflict journal as often as claims once did, that reopens `decisions:servers-queue-note-writes`. The follow-up then is an `insert_task` queue record. v1 should not add a server writer besides `bob capture`.

## Rejected alternatives

| Approach | Why it loses |
| --- | --- |
| Bob bead nested under the existing task, auto-close on child close | Illegal `parent_id` on a task. The current rollup would not see a task child. A standing parent would close when its last child closed. |
| Adopt the existing bead as the worker and skip the new `bob` bead | Type is immutable, so there is no `bob_task` mirror, no live update field, and no plan rollup. Redos already mint a new bead. |
| Stamp `external_ref: bob:req:…` onto the existing bead | One ref cannot represent many occurrences, and a redo's new ref would stop matching. |
| Generalize Rust rollup to "any child task closes the parent" | Standing bugs that later gained a legal parent link would close themselves. The plan path is load-bearing today. |
| Store the target only in the SASE fence in v1 | The analyzer does not know `delegate:` yet. An unknown payload can refuse the whole task. The ledger is enough. |
| Represent the standing bug as a goal | Goals are a separate store and a separate lifecycle. This feature would couple them for no launch-binding gain. |
| Let the sase routine keep launching the agent, and only add a vault note | That keeps the thing the standing-bug task wants to retire: an agent start with no `#agent` task to edit or refuse. |

## Risks

- **Two beads for one piece of work.** The snooze and the worker line are what keep TaskTriage off the original. If snooze renewal fails open, a second agent can start. Harvest should treat a woken delegate target as a bug and re-snooze it in the same pass.
- **Return copy.** Recording the original's return from the Bob return is new policy. It should refuse when the Bob return is missing, not invent a summary.
- **Redo timing.** Key the target close off the live generation in the ledger. Do not scan "any Bob bead with this link closed `done`."
- **Server capture volume.** Legal today. Worth watching once standing bugs file tasks every day.
- **Block id collision.** Refusing is better than a silent suffix. The command prints the task that already holds `^b-<bead-id>`.

## How to check

1. `sase bob attach <open bug bead>` creates one `#agent` task on the routed note, with a continues-bead note, and no second block id if that id exists.
2. The next tick drafts one `bob` bead whose `related` link names the bug, and the bug is snoozed.
3. Closing that Bob bead `done`, with its return recorded, closes the bug `done` with reason `delegated work landed`.
4. Closing the Bob bead `canceled` wakes the bug and leaves it open.
5. `sase bob attach <standing> --role occur` twice files two tasks and two Bob beads. The standing bead stays open and unsnoozed after both occurrences close.
6. A `#plan` occurrence still closes its own Bob bead through the existing child-plan rollup, and still does not close the standing bead.
7. Attach refuses a closed bead, a `bob` bead, a bead with an open child plan in `delegate` role, and an ambiguous route.

## Sources

- Bead `sase-25r` and the linked standing-bug snapshot (context only).
- `sase-core` `crates/sase_core/src/bead/wire.rs` (`Task issues cannot have a parent_id`) and `crates/sase_core/src/bead/mutation/close_remove.rs` (plan-only delegated rollup).
- `sase` `docs/reference/work-units/beads.md` (task beads have no parent; delegated rollup contract) and `tests/test_bead/test_delegated_task_close.py`.
- `sase-bob` `src/bob_sase/draft.py`, `src/bob_sase/task_types.py`, `src/bob_sase/sase_api.py` (`draft_in_store` create has no `parent_id`), and `docs/dispatch.md` (draft, claim, plan rollup, live updates).
- `bob-cli` `docs/capture.md` (agent home, `%sase:`), `docs/agents.md` (claim stores the bead on the agent note), `docs/vault-git-sync.md` (note queue types).
- Decisions: `decisions:goal-ledger`, `decisions:goals-host-binds`, `decisions:rust-core-required`, `decisions:task-owned-sase-blocks`, `decisions:task-text-stays-live-on-its-bead`, `decisions:agent-tasks-land-in-today`, `decisions:task-lanes-are-sticky`, `decisions:servers-queue-note-writes`, `decisions:bob-owns-recurring-occurrence-spawn`.
