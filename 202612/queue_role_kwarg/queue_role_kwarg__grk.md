# Scope `%queue` to one role, and leave a planner's request alone

> **Research query:** What is the best way to add `role=<role>` to `%queue`, so a session can aim a budget at the worker role of that session and of the epic it creates, without changing the capacity a planner gets when it asks to become a worker? Is the idea sound?

This complements the approved Better Agent Roles plan
(`plan:202612/worker_role_requests.md`, bead `sase-29t`). That plan is in progress:
role settings have landed (`sase-29t.1.1` is closed); `%role`, `sase role request`, and
the Agents tab work have not (`sase-29t.1.2` through `sase-29t.1.5` are still open).

## Answer

**Yes. Build it as a scope, not as a role.**

`%queue(role=worker, capacity=0.5x)` means "turns whose job is worker, in this session
and in the one epic this session creates, use this budget." It does not mean "this
launch is a worker." Naming a launch is `%role`, which Better Agent Roles is already
adding. A second spelling would be the hack to avoid.

A planner that runs `sase role request worker` does not consult this budget. The ask
stays a grant. The grant keeps the limit Better Agent Roles approves for requests. The
session's worker budget stays on agents whose identity is worker: coders, phases that
build directly, and landers.

Unscoped `%queue` does not change. `%q:20` is still this launch's own admission.

## Why this is worth building

Role settings are project-wide. In sase, bob-cli, and dev, a worker weighs 4, and
Bryan's user config holds workers to `0.75x` of the machine. That is the right default.
It is the wrong dial for one piece of work.

The other dials hit the wrong turns:

- An unscoped `%queue` on a planner prompt is the planner's own admission. A tale coder
  does not inherit it. `build_coder_successor_request` writes a queue directive only
  when the approval panel sets capacity or weight
  (`src/sase/axe/_run_agent_exec_plan_accept_coder.py`).
- `sase bead work --capacity` stamps one `%queue(capacity=...)` onto every phase and
  onto the lander (`src/sase/bead/work_queue_capacity.py`). A large phase plans first.
  That planner then waits under the same budget as the workers. The point of a worker
  cap is that light agents still start. A uniform epic cap throws the planner into the
  worker lane.

So the missing sentence is: "the heavy turns of this piece of work wait under this
budget; the planners do not."

## What I would not build

| Approach | Why it loses |
| --- | --- |
| `role=` as another way to say `%role:worker` | The host already forces coders, direct phases, and landers to `worker`. Two spellings will disagree. |
| Apply the kwarg to whatever `agent_role` happens to be at admission | A grant that is labeled worker, or a staged turn whose prompt still contains the directive, would inherit the epic's tight budget. That is the case Bryan wants excluded. |
| `scope=session\|epic\|both` | The note's "and/or" is uncertainty, not two features. One scope covers the real work. A second keyword can wait until session and epic actually need different numbers. |
| A new directive, `%for-role` | Cleaner in a grammar, worse in a prompt. Capacity already lives on `%queue`. The non-hack is the stored record, not a new sigil. |
| Treat the kwarg as a live `roles.worker` override | Role settings are re-read every poll and never exceed the machine. A number typed in a prompt is an explicit budget: frozen, and allowed to exceed the machine, same as `%q:100` today. |
| Count only worker units inside `0.5x` | The earlier role research rejected a second meaning of a multiplier. `0.5x` is still half of all occupied units. |

## Adjustments to the request

These replace the vague parts of the note. Each one is a change to what was asked.

| # | The note | Build this instead | Why |
| ---: | --- | --- | --- |
| 1 | A `role=` kwarg on `%queue` | `role=` scopes the other fields on that occurrence. It never sets identity. | Identity is `%role`. Scope is the new idea. |
| 2 | "the session and/or the epic" | One scope: this session's later worker turns, and the one epic this session creates, including that epic's phase coders and lander. A nested epic does not inherit. | Tale coders are workers of the session. Phase coders are workers of the epic. A commissioned child epic is a new piece of work and should keep the project default. |
| 3 | It should not affect a planner that requests worker | Make that an invariant, not a hope. A turn with `role_grant` never reads `role_queue`, even if its prompt still contains the directive and even if something sets `agent_role` to `worker`. | The approved plan's staged turn is named `--worker` and was described as starting as a worker. If that implementation sets `agent_role`, a lookup by role name would apply the epic budget to the grant. |
| 4 | Implied: capacity only | The occurrence may also set `weight` and `priority`. Omitted fields stay on today's rules. | A scope that silently dropped weight would be a partial override. The usual line sets capacity only, and the worker still weighs 4. |
| 5 | Not stated | Unscoped `%queue`, and a capacity typed on the approval panel or `sase bead work --capacity`, still win, and they stay uniform. | Those are the author looking at one launch and setting one number. The new kwarg is the default underneath them. |
| 6 | Not stated | `role=` with no capacity, priority, or weight is an error that names `%role`. An unknown role is an error that lists the project's roles. A `%proc` rejects `role=`. | An empty scope looks like `%role` and would do nothing. A proc has no identity role. |
| 7 | Not stated | Do not add a per-role box to the approval panel in this task. Show the inherited worker budget as the placeholder on the capacity row that already exists. | The panel's one number is the uniform override. A second control can wait until the directive has been used. |
| 8 | Not stated | This task does not choose the request limit. | The role research said a request checks the whole machine. The approved plan's opening says the same thing, and a later `request_limit = worker` callout says to use the role's capacity. Whichever `sase-29t.1.3` ships, it must not read `role_queue`. |

## The three facts

Keep three records. They answer different questions, and none is derived by overwriting another.

| Record | Question it answers | Example | Who reads it |
| --- | --- | --- | --- |
| `agent_role` | What job is this turn? | `planner`, `worker` | Weight and the configured role capacity, as today |
| `role_grant` | Did this light turn ask to hold worker weight for a while? | asked `worker`, weight 4, until this turn ends | Only `sase role request` and the Agents tab mark `↑worker` |
| `role_queue` | What explicit budget did the author set for a job in this piece of work? | `worker` → `capacity 0.5x` | The host, when it composes a later identity-worker prompt |

Admission already has one path. Do not add a second. When a worker should obey the
policy, write an ordinary `%queue(capacity=0.5x)` into that worker's prompt. The queue
math, the raise-to-weight rule, and the Queue field stay as they are.

`role_queue` on disk is how the host remembers the policy until those prompts are
composed. It is not an admission input.

```yaml
# authored
%role:planner
%queue(role=worker, capacity=0.5x)

# stored on the planner, not applied to the planner
role_queue:
  worker:
    capacity_multiplier: 0.5
  forward_to_turns: true
  forward_to_epic: true
```

A matching identity on the authoring turn does apply the fields to itself. A launch
that is already a worker, with `%role:worker` and `%q(role=worker, capacity=0.5x)`,
waits under `0.5x`. A planner does not.

## What the author sees

The line to write on the session that will plan, and maybe launch an epic:

```text
%queue(role=worker, capacity=0.5x)
#plan
Ship the queue scope.
```

The planner starts at weight 1 under the machine limit. Nothing in its Queue field
says `0.5x`. One recessive subline tells Bryan the policy is armed, so a quiet planner
row does not look like a dropped kwarg:

```text
Queue: workers in this session: own limit 0.5x
```

That subline is the only new pixels. Turns that received a stamped `%queue` use today's
"own limit" sentence. Grants keep the `↑worker` mark from Better Agent Roles. No new
status, color, or panel.

Several roles are several directives, because one occurrence has one scope:

```text
%queue(role=worker, capacity=0.5x)
%queue(role=planner, priority=20)
```

`%q:20 %q(role=worker, capacity=0.5x)` is legal. The launch admits under 20. Workers in
scope admit under `0.5x`. The same field for the same role twice is a duplicate, as
two unscoped capacities are today.

Format `role` first, then capacity, priority, weight, so the scope reads as a
qualifier: `%queue(role=worker, capacity=0.5x, priority=30)`.

## Where it lands

```text
authoring turn
  stores role_queue
  applies it to itself only when its identity matches and it has no role_grant
        |
        +-- later turn in this session, identity worker
        |     (tale coder, or the coder after a large phase)
        |     panel capacity empty → stamp %queue(capacity=0.5x)
        |     panel capacity set   → stamp that, and ignore the policy
        |
        +-- the one epic this session launches
              direct phase, lander → stamp %queue into the segment
              large phase (plans first) → do not stamp the planner segment
              copy role_queue onto that planner with forward_to_epic false
              its coder is then the "later turn" case above
              a nested epic sees forward_to_epic false and keeps project defaults
```

The copy onto a phase planner has to be written into the live `agent_meta.json` and
preserved when the runner writes its own copy back. Better Agent Roles already has this
bug for grants: the runner keeps a stale meta and would erase a field that lives only
in memory. `create_followup_artifacts` also copies an allowlist, which is why auto
keys travel through `relationships` (`src/sase/axe/agent_meta.py`). `role_queue` needs
the same treatment. Reading the in-memory snapshot at coder-build time is not enough;
read the live file.

`forward_to_epic: false` on the copy is what stops a nested epic. The phase coder still
runs, because `forward_to_turns` stays true. One hop, plus the workers of that hop.

## The grant

`sase role request worker` keeps doing what `sase-29t` decides. Two extra rules, so the
implementation cannot "helpfully" share code with the stamp:

1. The grant composer does not call the stamp helper and does not copy `role_queue`
   into the staged prompt.
2. If a staged prompt still contains `%queue(role=worker, ...)`, the parser stores the
   policy for descendants and does not apply it to a turn that has `role_grant`.

Ask `sase-29t.1.3` to keep `agent_role` as the job (`planner` stays `planner`) and to
store the ask only in `role_grant`. The Agents tab can still say `↑worker`. If that
phase has already set `agent_role` to `worker`, rule 2 still holds. This feature does
not need that phase to finish first, but it does need the invariant in place before
both land.

## Precedence, per field

For a turn whose identity is worker and that has no grant:

| Order | Capacity | Weight | Priority |
| ---: | --- | --- | --- |
| 1 | Unscoped `%queue` on this turn's prompt, or the approval panel / `--capacity` | Panel, then unscoped `%q(w=)` | Unscoped `%q(p=)` |
| 2 | `role_queue` for this identity, stamped as an ordinary `%queue` | `role_queue` weight, if the author set one | `role_queue` priority, if the author set one |
| 3 | Configured `roles.worker.capacity`, live, capped at the machine | Configured role weight, or the previous turn when the role did not change | Default 10 |

Order 2 is an explicit budget. It is not marked `queue_capacity_from_role`, so a later
poll does not replace it when `roles.worker.capacity` changes. It may exceed the
machine limit. An integer budget below the worker's weight is still raised to that
weight, so `%q(role=worker, capacity=1)` on a weight-4 worker means "run alone," the
same as `%q(1, w=4)` today. On a 32-unit machine, `0.5x` is 16, which is above 4, so
the usual line does not get raised.

A multiplier still counts every occupied unit. It does not count workers only.

## Parser

The contract lives in `sase-core` (`decisions:rust-core-required`), beside
`collect_queue_fields` in `crates/sase_core/src/queue_directive.rs`. Python keeps the
thin adapter in `src/sase/macro/queue_directive.py`.

- Parentheses only. `%q:worker` stays a capacity parse and fails as it does today.
- `role` is not an alias of anything. One `role` per occurrence.
- The name matches the role grammar that already shipped: `[a-z][a-z0-9_]*`, and it
  must be a role the project defines, including `default`, `worker`, `planner`, and
  `researcher`. Reuse the `%role` error text once `sase-29t.1.2` has it, so the two
  directives list the same names.
- Fields on a `role=` occurrence go into `role_queue[role]`, not into the launch's
  `queue_capacity`, unless this launch's identity is that role and the launch has no
  `role_grant` and no unscoped value for that field.
- Editor completion offers `role=` next to `capacity=`, `priority=`, `p=`, `weight=`,
  and `w=`, with the project's role names as values
  (`crates/sase_core/src/editor/directive/metadata.rs`).

## Tests that should block the build

1. A planner prompt with only `%q(role=worker, capacity=0.5x)` admits at weight 1
   under the machine limit, and its meta holds `role_queue`.
2. That session's tale coder, panel capacity empty, receives
   `%queue(capacity=0.5x)`. Panel capacity 20 wins.
3. A custom coder prompt that already has a capacity is left alone.
4. An epic from that session stamps `0.5x` onto direct phases and the lander, and not
   onto a large phase's planner segment. That phase's coder gets `0.5x`.
5. An epic launched by that phase does not inherit.
6. A worker-identity launch with the same directive waits under `0.5x` itself.
7. `sase role request worker` on that planner uses the request limit from `sase-29t`,
   and neither the granted turn nor the staged prompt is under `0.5x`. A prompt that
   still contains the directive does not change this.
8. `%q(role=worker)` alone, an unknown role, a duplicate worker capacity, and `role=`
   on a `%proc` all fail at launch with the messages above.
9. `%q:20 %q(role=worker, capacity=0.5x)` keeps both.
10. The runner rewriting `agent_meta.json` does not drop `role_queue`.

## Docs

Reference only, in the pages that already describe this machinery:

- `%queue` in `docs/reference/macros/directive-launch.md`
- the role lookup in `docs/reference/config/agents-and-runners.md`
- "Which weight a turn claims" in `docs/reference/runner-slots.md`
- one new row-note in `sase/memory/macros.md`, then `sase memory init`

No feature flag. Absent `role=`, every launch admits as it does today.

## Recommended solution

Add `role=` to `%queue` as a scope on capacity, priority, and weight. Store it as
`role_queue`, separate from `agent_role` and from `role_grant`. Apply it by stamping a
normal `%queue` into the prompts of identity workers in this session and in the one
epic this session creates. Do not stamp planners. Do not let a grant read it. Let an
unscoped budget and the approval panel win.

The line Bryan writes is `%queue(role=worker, capacity=0.5x)` on the planning session.
The planner stays light. The workers of that session and of its epic wait under half
the machine. A planner that then asks for worker weight gets the request limit, not
that half.

Build the parser and the record in `sase-core`, and the stamp in the two composers
that already write worker budgets: the tale and phase coder
(`build_coder_successor_request`) and the epic segments
(`resolve_epic_queue_capacities`). Preserve `role_queue` across the runner's meta
rewrite. Sequence the grant invariant with `sase-29t.1.3`, and share `%role`'s name
check with `sase-29t.1.2` once that phase has one.

## What I checked

I read the live queue contract, not a sketch of it. I changed no SASE code or settings.

- `%queue` parsing and the keyword list: `sase-core` `crates/sase_core/src/queue_directive.rs`, editor metadata beside it, and `src/sase/macro/queue_directive.py`.
- Role weight and capacity resolution: `crates/sase_core/src/runner_capacity/role_weight.rs` and `src/sase/core/runner_slots/_queue_weight.py`. A role capacity is re-read on each poll and marked `queue_capacity_from_role` (`src/sase/axe/run_agent_wait_slots.py`). An explicit prompt capacity wins over it.
- Epic stamping: `src/sase/bead/work_queue_capacity.py` and `src/sase/bead/work_prompt.py`. `--capacity` is uniform across planners and workers. The segment's role is used to estimate weight, not to decide who receives the budget.
- Tale coder stamping: `src/sase/axe/_run_agent_exec_plan_accept_coder.py`. The coder prompt gets a queue directive only from the panel.
- Successor meta is allowlisted: `src/sase/axe/agent_meta.py`.
- Shipped role config: `roles` in `src/sase/default_config.yml` and `sase/sase.yml` (`worker` weight 4). Docs in `docs/reference/config/agents-and-runners.md` and `docs/reference/runner-slots.md`.
- Bead state: `sase-2a0` is this request. `sase-29t` is in progress with approved plan `plan:202612/worker_role_requests.md`. Phase `sase-29t.1.1` is closed. Phases `sase-29t.1.2` through `sase-29t.1.5` are open. The plan's research is `research:202612/worker_role_requests/worker_role_requests__final.md`.
- I did not read the other reports from this swarm.
