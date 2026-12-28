# Standing orders for agent work

Research report · 2026-12-27 · bead `sase-26h` · researcher grk

> **Question:** What should replace a scheduler routine that launches an agent on its own, and what should the first policies be?

## Recommendation

Build this. Keep the name **standing order** for the thing that lives until you close it, and **summons** for one piece of work it creates. Leave Bob's recurring tasks alone. They already mean something else, and they mean the opposite of what this bead wants.

A standing order states a condition that is either true or false. A probe job, with the cadence and guards it already has, tests that condition. An empty result stays silent. A non-empty result creates one ordinary Bob task, or refreshes the open one for the same key. That task is a summons. It receives `#agent` only when every required slot is filled and the order has been trusted. From there, today's `#agent` dispatch launches the agent. The scheduler does not.

Ship the mechanism for real, and migrate the two agent-launching jobs that already run on athena: `toobig_split` and `refresh_docs`. Both are born trusted, because they already launch with no question. Every new order is born asking. That is a safe launch of the whole design. It is not a pilot flag, and it is not a daily rewrite of those two jobs.

Defer journal summaries until you have used a summons and liked it. Defer the release order until the sase release train (`sase-264`) exists. The night agent repairs. The release steward publishes. An agent never edits a version or a changelog.

## Why this is a good idea

Athena already launches agent work from routines, and that work never becomes a task you can see, snooze, or stop from the vault.

- `toobig_split` (`bugyi_chop_toobig_split`) runs every 10 minutes on `sase`. It proposes at most one file, worst first, against limits 1000, 850, and 700. A `toobig-` clan guard blocks a second scan while a split is in flight. A content-hash cooldown stops a stubborn file after two attempts in 24 hours. An `%if` rechecks the 700-line floor at admission.
- `refresh_docs` (`sase_job_refresh_docs`) runs at most every three hours, and only after `git.commits_since` counts 100 commits since the last successful refresh. The checkpoint advances on success. It proposes an update agent and a polish agent that waits on the update. The allowlist is actstat, bob-cli, fleet, sase, and sase-spotify.

Both jobs are careful. Both are invisible as work. A standing order is the missing face: the law lives in the vault, each breach or due refresh is a task, and the agent still starts through the dispatch path you already trust (`settle`, exposure, the launch ledger, `#for` when a bead already exists).

Routines that do not launch agents stay routines. `bob_dispatch`, `ci_watch`, hook checks, and sidecar sync are clocks and sweeps. `ci_watch` is explicit that it never creates a launch proposal. Forcing those through a task would only add noise.

## Recurring task is the wrong name

Bob already has recurring tasks. `is_recurring_task_line` treats a line with `[repeat::]`, `(repeat::)`, or 🔁 as recurring. On a managed close, Bob carries the recipe forward, keeps the record on the closed occurrence, and chains selected occurrences (`decisions:bob-owns-recurring-occurrence-spawn`). A due occurrence walks every morning in the RECURRING tier until you answer it (`decisions:recurring-occurrences-walk-when-due`).

That is a checklist you want to see again when you finish it. A standing order is a law you want to forget while it holds. Putting both under one name will make the walk, the spawn-on-close engine, and this new silence fight each other.

Earlier notes on this same effort said **standing bug** (`sase-25r`, `sase-261`, and the nightly-release report). "Bug" is too small. Documentation refresh and a weekly summary are not bugs. **Standing order** keeps the word you were already using and drops the word that does not fit. **Summons** is the child: one calling of that order. The summons is an ordinary task. It does not need its own task type.

```mermaid
---
title: "Is this a recurring task or a standing order?"
accTitle: "Recurring task versus standing order"
accDescr: "A healthy day that must stay silent, and a parent that is not itself the work, routes to a standing order. A checklist that should return when finished stays a recurring task."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 16
    wrappingWidth: 220
---
flowchart TD
  Q1{{"`**Must a healthy day stay silent?**`"}}
  Q2{{"`**Is the parent the work?**`"}}
  REC["`**Recurring task**<br/>next occurrence on close`"]
  STAND["`**Standing order**<br/>summons only when false`"]
  Q1 -->|No| REC
  Q1 -->|Yes| Q2
  Q2 -->|Yes| REC
  Q2 -->|No| STAND
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  class Q1,Q2 decision
  class REC focus
  class STAND outcome
```

A policy that must stay silent on a healthy day, and whose parent is the law rather than the work, is a standing order. A checklist that should come back when you finish it stays a recurring task.

Rendered with Mermaid CLI 12.0.0 at 529×562 px, PDF fit 100%.

![Is this a recurring task or a standing order?](standing_orders_which__grk.png)

I would not implement this as any of the following:

- **A Bob recurring task with a smarter recipe.** Healthy days would still spawn an occurrence, and that occurrence would walk. Silence is the product.
- **An area or project note alone.** Those notes have no block id, no dispatch identity, and no `#agent` path. The order needs an id such as `^toobig-sase`.
- **A goal.** `decisions:goal-ledger` keeps goals out of the bead store because a person's outcome and an agent's work change for different reasons. A standing order is operational policy, not an outcome you mark done.
- **A forever task.** The forever-task note (`bob.md#^forever-tasks`) is water, pushups, and a walk, pulled in with `::`. `bob-cli-18s` already expects task templates to cover that. Mixing the two will produce a habit tracker that launches agents.
- **A new issue type in the first cut.** The bead store's issue types are `plan`, `phase`, and `task`. Flag already tried to be an issue type and came back as a task type. A task type `standing` matches that lesson. The schema change below is still required, because a task's `parent_id` is forced null today.

## Adjustments to the brief

These are deliberate changes to the requirements as written.

1. **Rename.** Glossary entries in bob-cli and sase use standing order, summons, and slot. "Recurring task" stays the 🔁 term. "Standing bug" becomes an alias that points at standing order, so older notes still resolve.
2. **Routines stay.** What ends is a *bound* job's `proposed_launches`. Unbound jobs launch as they do now. Binding is explicit, one job instance at a time.
3. **Do not rebuild toobig or docs refresh as daily crons.** The bead's "daily, and only when `just toobig` fails" and "daily, after X commits" are coarser than the jobs you already run. Migrate those jobs. Keep the 10-minute worst-file scan, the three limits, the clan guard, the hash cooldown, the 100-commit trigger, and `checkpoint: on_action_success`. Per-project X already exists as that trigger's threshold.
4. **One summons per probe firing, even when the script proposes a chain.** `refresh_docs` emits update-then-polish. That is one task whose `sase` block contains both agents and the wait. Two Bob tasks would put a polish task on the list that cannot start.
5. **Nest the open summons only.** Closed summons archive the way other done tasks do, and the order keeps a one-line log. A parent that indents every day for a year stops being readable. The bead link still remembers every summons.
6. **Slots are not task requirements.** A requirement is met when its owner closes (`decisions:task-reqs-are-met-with-their-task`). A slot is a value the summons must already have before `#agent` is added. Using requirements as a start gate would invert that decision.
7. **Do not wait on task templates (`bob-cli-18s`).** A standing order stores its own `sase` block template. When templates land, an order may cite one. The first cut inlines the block.
8. **Summaries are a second cut, and weekly comes before daily.** "Every past daily file" will summon a backlog. The useful order is: yesterday's weekly note, if it exists and has no summary, one summons, arm mode `ask`. Daily is the same shape for yesterday only, and only after a weekly summary is something you actually read.
9. **The release order waits for the train.** `decisions:bob-cli-releases-ride-a-daily-train` and sase-core's release-plz rule already forbid agents editing versions and changelogs. The nightly-release report's predicate is the right one: "PyPI has sase's newest fully tested commit." Summon only when that is false. The agent repairs `master` and the release branch. The steward merges and publishes. Routines have intervals, not a time of day, so that order also needs a small New York clock trigger (`at: "02:00"`, `America/New_York`). Build the trigger with the order, not before it.
10. **Team-level bugs stay out of this epic.** I did not find that zettel in bob-cli's docs. The nearby "four levels" passage is P1–P4 priority, which is a different ladder. The split here still leaves room: the standing order is the standard, the summons is one breach. A found bug filed during other work stays a normal task bead.
11. **Pause is part of the design.** Closing is permanent and manual. Pausing is how you stop a law for a week without losing its template, its dedupe keys, or its history.

## The model

Three layers, each with one job:

| Layer | What it is | Lifetime | Who writes it |
| --- | --- | --- | --- |
| Standing order | `#task #standing` in the vault, and a task bead of type `standing` | Until `bob standing close` | You edit the vault. sase-bob projects the bead. |
| Summons | An ordinary `#task`, nested under the order while open, and an ordinary task bead whose `parent_id` is the standing bead | One piece of work | Bob, called by the probe binder or by an approved `sase standing summon` |
| Agent run | The run bead that `works_on` the summons | One launch | Existing dispatch. `decisions:run-links-to-its-bead` stays as it is: the run is never a child of the order |

`#for` stays the way to attach a summons to a finite bead that already exists (`sase-25r`, `keep=true` when that bead should outlive the task). A summons does not `#for` the standing bead. A run that "delivers" the order would try to close the law.

The store constraint that makes this core work: a task bead's `parent_id` must be null today (`BEAD_SQLITE_SCHEMA` in sase-core). Phases must have a parent. Plans may. Allowing a task parent only when that parent has task type `standing` is a sase-core schema and mutation change (`decisions:rust-core-required`). Closing a summons must not close the parent. `close_on_delegated_child` is the opposite behavior (a done plan child can close its task parent). Standing beads force that flag off.

A standing bead is never ready, never triaged, and never launched. `is_ready_to_work` stays 0. Status `ready` is illegal for it. Approved launch ignores it.

### What the order looks like

On the project note it governs:

```markdown
- [ ] #task #standing Keep every Python file in sase at or under 700 lines ^toobig-sase
	```sase
	Split the file in slot `file` (slot `lines` lines) below the toobig floor.
	#plan
	```
```

The bytes stay a normal open checkbox. Bob already uses `[-]` for canceled (`note_tasks` treats that symbol as canceled), `[/]` for in progress, `[*]` for next, and `[?]` for blocked, so none of those can mean "a law at rest." An eternal empty box still reads as forgotten work. The epic includes a muted mark in the task-anatomy stroke family (a standing pillar, or a small ring) that replaces the checkbox in the UI while the source stays `[ ]`. `#standing` is also excluded from every walk tier, from decay, from the completion picker, and from `#agent` dispatch. The order carries no `[repeat::]` and no 🔁. The completion picker refusing it matters: a normal close would look like the law had been carried out.

The `sase` block on the order is the template for children. It is not a launch recipe for the order. Dispatch already ignores a block with no `#agent`. The exclusion is belt and braces.

Open summons sit under that line as normal subtasks. Each one, once armed, is a normal agent task. Bob remains the only writer of vault bytes. sase-bob calls `bob`. Signed agents still cannot edit a `sase` block (`decisions:task-owned-sase-blocks`, `decisions:machine-owns-agent-request`).

### What a probe returns

Bound jobs keep their scripts, their `run_every`, their `inhibit_if`, their `trigger`, and their `%if`. The result file gains a sibling of `proposed_launches`:

```json
{
  "schema_version": 1,
  "status": "ok",
  "summary": "toobig_split: summons=1",
  "proposed_summons": [
    {
      "dedupe_key": "sase:src/sase/foo.py:<hash>",
      "title": "Split src/sase/foo.py",
      "slots": { "file": "src/sase/foo.py", "lines": "940" },
      "sase_block": "Split src/sase/foo.py ..."
    }
  ]
}
```

An absent or empty `proposed_summons` records a calm probe and creates nothing. On a bound job, `proposed_launches` is a check error. The runner does not launch it and does not create a task. Fail closed, so a half-migrated script cannot start an agent beside the summons.

The binder lives in sase-bob, next to dispatch, because it is a vault write. It:

- drops the result when the order is paused or closed
- refreshes the open summons for that `dedupe_key` instead of creating a second task
- creates an unarmed task when a required slot is empty
- adds `#agent` only when the order is trusted and the slots are full
- sets the new task bead's `parent_id` to the standing bead
- collapses a proposal chain (`wait_on`) into that one block

The script keeps the domain cooldown. toobig's two-attempts-in-24-hours rule stays in `bugyi_chop_toobig_split`. The binder only adds the rule the script cannot see: an open summons suppresses a duplicate.

```mermaid
---
title: "What does a standing-order probe do?"
accTitle: "Standing order probe routing"
accDescr: "An empty probe stays quiet. A non-empty probe refreshes an open summons or creates one, and arms it only when required slots are filled and the order is trusted."
config:
  layout: dagre
  flowchart:
    rankSpacing: 12
    nodeSpacing: 10
    wrappingWidth: 180
---
flowchart TD
  JOB["`**Probe job**<br/>keeps cadence and guards`"]
  Q1{{"`**Result empty?**`"}}
  QUIET["`**Stay quiet**<br/>record the calm probe`"]
  Q2{{"`**Open summons?**`"}}
  KEEP["`**Refresh it**<br/>no second task`"]
  Q3{{"`**Slots filled?**`"}}
  DRAFT["`**Leave unarmed**<br/>no agent tag`"]
  Q4{{"`**Order trusted?**`"}}
  ASK["`**Wait for a person**<br/>to arm it`"]
  ARM["`**Arm the summons**<br/>ordinary dispatch`"]
  JOB ==> Q1
  Q1 -->|No| Q2
  Q1 -->|Yes| QUIET
  Q2 -->|No| Q3
  Q2 -->|Yes| KEEP
  Q3 -->|Yes| Q4
  Q3 -->|No| DRAFT
  Q4 -->|Yes| ARM
  Q4 -->|No| ASK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class JOB focus
  class Q1,Q2,Q3,Q4 decision
  class QUIET,KEEP,DRAFT,ASK muted
  class ARM outcome
```

An empty probe changes nothing a person can see. A non-empty probe creates or refreshes one summons, and arms it only when every required slot is filled and the order is trusted.

Rendered with Mermaid CLI 12.0.0 at 745×766 px, PDF fit 87.6%.

![What does a standing-order probe do?](standing_orders_probe__grk.png)

Trust is a property of the order, set by you, once. It means the binder may add `#agent`. It does not mean a new way around the launch ledger. A trusted summons still walks through dispatch, including approved launch and the batch gate. An asking order creates the task without the tag, so you arm it by adding `#agent` the way you arm any other task.

Job config remains the authority for cadence in this cut. The card displays that cadence. It does not become a second scheduler. `sase standing doctor` complains when the card and the job binding disagree.

Birth of an order is an explicit `sase standing bind <job-instance>`. The first tick must not invent vault cards by itself.

### Slots, and when a person fills one

Declare slots on the order. The probe fills mechanical ones in the same write that creates the summons: the path and the line count, the commit range, the note link, the CI URL. A required slot the probe left empty leaves the summons unarmed, and that summons walks, so you can fill it.

A person-filled required slot is for work the probe can notice and must not perform alone. The blocked follow-on "delete the 3 largest unused features every day" is that case. The order can list the three features. Arm mode stays `ask`, or a required `confirm` slot stays empty until you say so. toobig does not need a human slot. The file path is the exhibit, and the agent is already allowed to split.

### The command an agent actually runs

Requirement 3 is a gate, not a vault write. An agent that wants a child of an order runs:

```text
sase standing summon toobig-sase --slot file=src/sase/foo.py --reason "This file is still over the floor."
```

That stages a gate and ends the turn (`decisions:gates-never-block`). On approval, the host calls `bob standing summon`, which creates one summons from the order's template and refuses a title or a block the template does not allow. A probe job does not use this command. The binder does, and only the binder may skip the gate, and only for a trusted order.

The rest of the surface:

```text
sase standing list
sase standing show toobig-sase
sase standing bind toobig_split[sase]
sase standing trust toobig-sase
sase standing pause toobig-sase
sase standing close toobig-sase
```

`bob standing list -f json` is the vault contract sase-bob reads. `close` is manual, refuses while you only meant to pause, and leaves in-flight summons running.

## The first orders

| Order | Cut | Arm | Probe |
| --- | --- | --- | --- |
| Keep sase Python files within the toobig floors | First | Trusted | The existing `toobig_split` job, one file per firing |
| Refresh docs after 100 commits, per allowlisted project | First | Trusted | The existing `refresh_docs` job, update and polish in one summons |
| Summarize the weekly note that just ended | Second | Ask | The week note exists and has no summary |
| Summarize yesterday's daily note | Later, if the weekly one earns it | Ask | Yesterday's note exists and has no summary |
| Newest fully tested sase commit is on PyPI | After `sase-264` | Trusted for repair, steward for publish | False predicate, 2:00 America/New_York |
| Delete the three largest unused features | Separate, and asking | Ask | A list, never a delete, until you arm it |

Documentation "is up to date" is not a predicate. The current refresh prompt is a predicate with a fence around it: docs files only, code wins when they disagree, suspected code bugs are reported and not fixed. Keep that fence. A standing order titled "documentation is up to date" with no file fence will rewrite prose forever.

The release order is desirable and it is not this epic's first cut. The nightly-release report measured 15 nights and argued for building the night agent without waiting for standing bugs. I agree the train should not wait on this epic. I want the night agent's *launch* to wait, so we do not add a third path (`proposed_launches` at 2 AM) that this design then has to rip out. If the train lands first, bind its job when standing orders exist. Until then the train's own steward and repair loop can stand.

I could not read `dev-30`'s registered report. `research:202612/standing_tasks_for_routine_agents.md` is missing from this research checkout, and the artifact read resolved `missing`. The bead note says that report was registered. I did not import its claims. The nightly-release report is in the checkout; I agree with its predicate, its "the steward publishes" rule, and its warning that routines cannot start at 2:00. I do not agree with launching that agent as an unbound routine.

## What the epic contains

1. Glossary strands in bob-cli and sase for standing order, summons, and slot, plus the `standing` task type. Standing bug is an alias.
2. sase-core: a task may name a parent only when that parent is a standing task. A summons close never closes that parent. A standing bead cannot be ready, claimed for launch, or triaged.
3. bob-cli: `#standing` excluded from walks, decay, the completion picker, recurrence, and dispatch. `bob standing` list, show, summon, pause, and close. Slot check before `#agent`. Open summons nested. The muted mark.
4. sase-bob: project one standing bead per order. Bind a job. Apply `proposed_summons`. Refuse `proposed_launches` on a bound job. `sase standing summon` as a gate.
5. Migrate `toobig_split` and `refresh_docs` in the same epic, trusted, with a recorded rehearsal: a dry run's summons matches the proposal the old script would have launched, and an empty tree creates no task.

Landing evidence for the rehearsal is a saved job result and the Bob task it produced, for one oversized file and for one docs project, plus a quiet run that writes no task. That is the evidence this launch should carry. A week of "maybe" afterward is optional taste, not a gate on the mechanism.

## Glossary drafts

**Standing order** (bob-cli and sase). A `#task` tagged `#standing` that states a durable condition, names the probe job that tests it, and holds the `sase` block used as the template for a summons. It has no `[repeat::]` and no 🔁. Walks, decay, the completion picker, and `#agent` dispatch ignore it. It lives until `bob standing close`. Pause stops new summons and leaves the order in place. Alias: standing bug. Not a recurring task, a forever task, a goal, or an area note.

**Summons** (bob-cli and sase). One ordinary task created from a standing order when its probe returns a non-empty result, or when an approved `sase standing summon` asks for one. Open summons are nested under the order. Closing one does not close the order. It carries `#agent` only when its required slots are filled and the order is trusted. Its task bead's parent is the standing bead. The agent run works on the summons and is not a child of the order.

**Slot** (bob-cli and sase). A named value declared on a standing order. A required slot must be filled before the summons is armed. The probe fills mechanical slots in the creating write. An empty required slot leaves an unarmed task that walks. A slot is not a task requirement.

## Sources

- Bead `sase-26h`, plus `sase-25r` (closed, `#for` / attach an existing bead), `bob-cli-18s` (task templates, in progress), `sase-264` (release train, in progress), `sase-261` (closed question on a night agent), `dev-30` (closed question; its report file is not in this checkout).
- Bob decisions: `bob-owns-recurring-occurrence-spawn`, `recurring-occurrences-walk-when-due`, `task-reqs-are-met-with-their-task`, `task-owned-sase-blocks`, `machine-owns-agent-request`, `bob-cli-releases-ride-a-daily-train`.
- SASE decisions: `goal-ledger`, `run-links-to-its-bead`, `rust-core-required`, `gates-never-block`.
- sase-core `IssueTypeWire` (`plan`, `phase`, `task`) and the task `parent_id IS NULL` check.
- sase-bob dispatch: `#agent` becomes one bead and one launch; `#for(keep=true)` leaves a bead open across runs.
- Athena `sase.yml`: routines `toobig_split` and `refresh_docs`. `src/sase/scripts/sase_chop_refresh_docs.py` for the two-proposal chain and the docs-only fence.
- `research/202612/nightly_release_agent/nightly_release_agent.md` for the release predicate. The artifact id recorded on `sase-261` did not resolve; the file in this checkout did.
