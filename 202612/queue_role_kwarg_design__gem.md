# Designing `role=<role>` on the `%queue` Directive

> **Research brief (`bead:sase-2a0`):** Design a `role=<role>` kwarg on `%queue` / `%q` to complement
> *Better Agent Roles* (`bead:sase-29t`, `plan:202612/worker_role_requests.md`) by targeting only a
> specific role (such as `worker`) for a session and any epic it creates — without distorting a
> planner's capacity when it calls `sase role request worker`. Critique the plan, call out
> justified requirement adjustments, and recommend the cleanest, non-hacky solution.

---

## Executive Summary & Verdict

**Yes — build it.** Adding `role=<role>` to `%queue` / `%q` fills a real orchestration gap that
*Better Agent Roles* (`sase-29t`) makes immediately obvious: once `roles.worker.capacity: 0.75x`
and `roles.worker.weight: 4` live in config, Bryan will routinely want per-task overrides for
**workers only** — throttling a background task's workers to `0.5x` or `p=20` without delaying its
lightweight planner, or boosting an urgent task's workers to `1x` / `1.25x` / `p=2` — across both
`%auto` tales and spawned epics.

Today, unscoped `%queue` cannot do this at all:
1. It throttles the planner immediately on Turn 1.
2. Its `capacity` and `priority` are **silently dropped** across almost every handoff (in-process
   coders, gate-turn coders, monitors, pipes, and approved epics — tracked in `sase-11g` and
   documented in `research:202612/session_wide_queue_capacity.md`).
3. Even manually typing `--capacity 0.5x` on `sase bead work` stamps `%queue(capacity=0.5x)` onto
   `large`/`xlarge` planning phases (throttling their planners) and still drops it before those
   phases' coders run.

### The Core Non-Hack Representation

Do **not** implement `role=<role>` by rewriting prompt text across hops or adding `if role_request:
ignore_kwarg()` exceptions. Model two clean, orthogonal domain concepts in `sase-core`
(`decisions:rust-core-required`):

1. **Layered Role Policy Overlay (`queue_role_overrides`):** `sase-29t` already models `roles` as a
   layered map (`default` < built-in role < project `sase/sase.yml` < user/machine `sase.yml`).
   `%queue(..., role=<r>)` is simply **one more layer on top of that exact map**, scoped to the
   launch's session and its spawned epics. Each role entry can override any subset of
   `{capacity | capacity_multiplier, priority, weight}`, resolved independently per field.
2. **Scheduling Role (`agent_role`) vs. Temporary Weight Grant (`role_grant`):** A turn has a
   **native scheduling role** (who the turn *is*: `planner`, `researcher`, `worker`, `default`, or
   custom) and an optional **temporary weight grant** (`sase role request <target>`).
   - **Admission policy (`capacity`, `priority`)** ALWAYS resolves from `scheduling_role`.
   - **Temporary elevation (`role_grant`)** borrows ONLY `weight` from the target role — never its
     `capacity` or `priority`.

Under this single rule, **both** `sase-29t`'s approved `request_limit = machine` decision **and**
Bryan's requirement that `%queue(..., role=worker)` not throttle a planner's `sase role request
worker` fall out **by construction, with zero special-case checks**.

---

## Critique of the Proposal & Alternatives Evaluated

### Is this a good idea?

**Yes — with targeted adjustments.** The underlying need is genuine and high-frequency:
- Every Bob `#agent` task, `#plan`, `%auto`, or `#research(plan=true)` launch starts with
  lightweight turns (weight 1) and later transitions into heavyweight `worker` turns (weight 4) —
  either as a tale coder or as an entire epic clan.
- Under `sase-29t`'s `roles.worker.capacity: 0.75x`, replay measurements on athena
  (`research:202612/worker_role_requests/worker_role_requests__final.md`) showed average worker
  wait times rising from 4 min to 53 min (p90 ≥ 2.6 h). That makes per-task worker overrides
  (`%q(1x, role=worker)` for urgent fixes; `%q(0.5x, p=20, role=worker)` or `%q(1, role=worker)` for
  background/heavy tasks) an everyday lever, especially for `%auto` workflows where no human opens
  Custom Approval.

### Alternatives considered and rejected

| Alternative | Why it falls short |
| --- | --- |
| **Overload `%role`: `%role(worker, capacity=0.5x)`** | `%role:<name>` (`sase-29t.1.2`) declares *who this turn is*. Putting `%role(worker, ...)` on a `#plan` prompt (`%role:planner`) collides with the single-role-per-turn invariant ("two different names stop the launch"). Keep `%role` = identity, `%queue` = scheduling policy. |
| **New directive: `%role_queue(...)`** | Splits queue admission across two directives, loses `%q(...)` muscle memory, and duplicates capacity/priority/weight parsing and editor completion. |
| **Role-named kwargs on `%queue`: `%q(worker=0.5x)`** (modeled on `%model(medium=opus)`) | `%model` maps each alias to a single scalar string; `%queue` has three orthogonal fields (`capacity`, `priority`, `weight`). Per-occurrence scoping (`%q(0.5x, p=20, role=worker)`) matches SASE's existing `%wait(a, target=turn) %wait(b, for_epic=false)` idiom cleanly. |
| **No new syntax — rely on Custom Approval + `sase bead work --capacity` + `sase-11g`** | Cannot express per-role policy upfront for `%auto` tales/epics or Bob tasks; unscoped `%queue` still blocks Turn 1 planners; `sase bead work --capacity` still hits large-phase planners and drops before their coders. |

### Five Hidden Traps Caught in the Existing Codebase

Inspecting the actual code at `sase@57add0caa5` and `sase-core@c8457d30` surfaced five traps that
a naive implementation would fall into:

1. **Swarm macros swallow leading directives into segment 0 (`cdx`), missing `.plan`.** Both
   `src/sase/bead/work_sase_swarm.py:397` (`pieces[0] = f"{before}{pieces[0]}{after}"`) and
   `src/sase/agent/macro_swarm.py:386-387` (`sub_segments[0] = ...`) attach leading directives ONLY
   to the first expanded segment. Writing `+sase %q(0.5x, role=worker) #research(plan=true)` would
   put `role=worker` on researcher `.cdx` and **never reach `.plan`**, where the coder or epic
   actually originates.
2. **Equal-weight role transitions skip `admit_inprocess_successor`.** In
   `sase-core:crates/sase_core/src/runner_capacity/role_weight.rs:254-275`, `resolve_turn_queue_weight`
   only returns `TurnClaimActionWire::Acquire` on a same-process handoff when `weight_increased` is
   true. In any project where `roles.worker.weight` is 1 (or when `%q(w=1, 0.5x, role=worker)` is
   authored), an `%auto` tale coder has the same weight as its planner, reuses the planner's claim,
   gets `run_started_at` stamped in `create_followup_artifacts`
   (`src/sase/axe/run_agent_helpers_artifacts.py:361`), and bypasses `wait_for_runner_slot`
   (`src/sase/axe/run_agent_successor_admission.py:69`) — silently ignoring `0.5x`!
3. **`set_prompt_queue` / `set_prompt_wait_and_queue` wipe all `%queue` occurrences.**
   `src/sase/macro/_directive_edit_wait.py:107,133` calls `set_prompt_directive(prompt, {"queue"},
   ...)`, which strips *every* `%queue` occurrence in the prompt. Editing a waiting planner's
   priority via `w` (or calling `set_prompt_queue_capacity` on a coder prompt) would silently delete
   `%q(0.5x, role=worker)`.
4. **Typed launch admission (`AgentUnitWire`) reconstructs prompts without unknown fields.**
   `sase-core:crates/sase_core/src/agent_launch/admission.rs:526` rebuilds the dispatched agent
   prompt from `AgentUnitWire` via `format_queue_directive`. Without carrying `queue_role_overrides`
   on `AgentUnitWire` and re-emitting role-scoped directives, launches routed through typed
   admission (`%hold`, `%if`, `/sase_run`) would silently drop `role=`.
5. **Clearing a queued agent's capacity via `w` reverts on the next poll (`bead:sase-25u`).**
   `marker_runner_condition_state` (`src/sase/axe/run_agent_wait_slot_state.py:25-48`) ignores
   `queue_capacity_explicit: false` in `waiting.json` and falls back to the launch directive. If
   Bryan presses `w` on a queued `role=worker` coder and clears its capacity to let it run under the
   machine limit, the next poll would re-apply `0.5x` unless `sase-25u` is fixed alongside this work.

---

## Justified Adjustments to the Requirements

| # | Original requirement / assumption | Recommended adjustment | Why |
| :---: | --- | --- | --- |
| 1 | Add `role=<role>` kwarg to `%queue` | Support `role=<role>` alongside **all three fields** (`capacity`, `priority`/`p`, `weight`/`w`) and allow **multiple `%queue` occurrences** for different scopes (e.g., `%q(p=5) %q(0.5x, p=20, role=worker)`). Do **not** add an `r=` alias. | Priority (`p=20, role=worker`) and weight (`w=2, role=worker`) are just as natural as capacity; per-occurrence scoping matches `%wait`; `r=` risks confusion with recently retired `runners=` and `%role` itself has no short alias. |
| 2 | Target session and/or created epic | **Also distribute leading `%queue(..., role=<r>)` to every segment of an expanded macro swarm / Bob declared task swarm** (e.g., `#research(plan=true)`). | Without this, `+sase %q(0.5x, role=worker) #research(plan=true)` attaches only to segment 0 (`.cdx`) and never reaches `.plan` — breaking Bryan's primary research-and-plan workflow. |
| 3 | "Shouldn't affect the capacity of a planner if it requests the worker role" | Separate `scheduling_role` from `role_grant` in `sase-core`: `capacity` and `priority` ALWAYS come from `scheduling_role`; `role_grant` borrows **only `weight`** from the effective role table. | Eliminates any special-case hack, unifies `sase-29t`'s `request_limit = machine` with `role=worker`, and keeps `%q(w=6, role=worker)` accurate if a task's commands genuinely weigh 6. |
| 4 | Unspecified validation for unknown roles | **Validate `role=<name>` against the target project's configured `roles` at launch time** (listing valid roles on error), matching `%role:<name>` in `sase-29t.1.2`. Refuse `role=` on `%proc` units. | A typo like `%q(0.5x, role=workr)` on a `#plan` prompt would otherwise sit silently dormant for hours and never trigger on the coder or epic. |
| 5 | Unspecified interaction with Custom Approval, Wait modal, and `sase bead work` | Show `role=worker` defaults with provenance in **Custom Approval**, display armed `for worker:` overrides in the **Agents tab `Queue:` field**, fix `sase-25u` live clearing, and add repeatable `-q/--queue` to **`sase bead work`**. | Makes armed overrides visible before approval, overrideable at approval or in queue, and cleanly transportable/resumable across epic launches. |
| 6 | Unspecified behavior on equal-weight role switch | In `resolve_turn_queue_weight`, when `starts_role` is true and the new role imposes a stricter or explicit capacity limit (from config or `role=`), require `TurnClaimActionWire::Acquire` even if `weight` did not increase. | Prevents an `%auto` coder in a weight-1 project (or `%q(w=1, 0.5x, role=worker)`) from bypassing `0.5x` by reusing the planner's claim. |

---

## Core Domain Model (Zero-Hack Representation)

### 1. Layered Role Policy Table

In `sase-29t.1.1`, every role resolves per field across four config layers:

```text
default  <  built-in role  <  project sase/sase.yml  <  user/machine ~/.config/sase/sase.yml
```

`%queue(..., role=<r>)` adds **Layer 5**: a session-and-epic-scoped overlay stored in
`agent_meta.json["queue_role_overrides"]`:

```json
{
  "queue_role_overrides": {
    "worker": {
      "capacity_multiplier": 0.5,
      "priority": 20
    }
  }
}
```

In Rust (`sase-core:crates/sase_core/src/queue_directive.rs`):

```rust
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize, Default)]
#[serde(deny_unknown_fields)]
pub struct RoleQueueOverrideWire {
    #[serde(default, alias = "capacity", skip_serializing_if = "Option::is_none")]
    pub queue_capacity: Option<u32>,
    #[serde(default, alias = "capacity_multiplier", skip_serializing_if = "Option::is_none")]
    pub queue_capacity_multiplier: Option<f64>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub priority: Option<i32>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub weight: Option<f64>,
}
```

`queue_capacity` and `queue_capacity_multiplier` remain mutually exclusive (one logical `capacity`
field): setting an integer in a child override clears an inherited multiplier for that role, and
vice versa. Merging parent and child overrides (`merge_role_queue_overrides`) operates per
`(role, field)` with the child winning.

### 2. Scheduling Role vs. Weight Grant (`sase role request`)

Every LLM turn has two cleanly separated role relationships:

| Concept | Field / source | Governs |
| --- | --- | --- |
| **Scheduling role** (`scheduling_role`) | Host role (`worker` for coder/direct phase/lander) > `%role:<name>` > predecessor role > `"default"`. During a `role_grant`, this remains the **requester's** role (`role_grant.restore_role`, e.g., `"planner"`). | `capacity`, `priority`, and base `weight` |
| **Granted weight role** (`granted_weight_role`) | Present only while a `sase role request <target>` grant is active (immediate grow OR staged `--worker` turn). | Elevates `weight` to `max(base_weight, effective_role_weight(target))` for that single turn only |

Look at how clean the resolution function is in `sase-core`:

```text
effective_roles = overlay(config_roles, queue_role_overrides)

scheduling = effective_roles[turn.scheduling_role]
capacity   = live_edit > approval_override > turn_unscoped > scheduling.capacity  > machine_limit
priority   = live_edit >                     turn_unscoped > scheduling.priority  > 10
weight     = live_edit > approval_override > turn_unscoped > same_role_predecessor
                                                           > scheduling.weight    > 1.0

if let Some(grant_role) = turn.granted_weight_role:
    weight = max(weight, effective_roles[grant_role].weight)
    // capacity and priority are NEVER switched to grant_role
```

### 3. Complete Precedence Ladder (Per Field, Independently)

For turn $T$ with `scheduling_role = R`, each of `capacity`, `priority`, and `weight` resolves
independently through one deterministic Rust function:

| Priority | Source | Scope | Notes |
| :---: | --- | --- | --- |
| 1 | Live TUI edit (`w` key) on queued turn $T$ | Turn $T$ | Includes explicit clear (`sase-25u` fix) |
| 2 | Approval-modal / CLI explicit override (`Capacity`/`Weight` in Custom Approval, `sase bead work -c/-W`) | Approved coder or epic | Beats launch-time `role=` for the edited field(s) only |
| 3 | Turn $T$'s own unscoped `%queue(...)` | Turn $T$ | Directly authored on $T$'s prompt (no `role=`) |
| 4 | Active `queue_role_overrides[R]` | Session + spawned epics | From `%queue(..., role=R)` on $T$ or closest ancestor |
| 5 | Inherited unscoped `%queue(...)` from predecessor | Same session | Today: `weight` when staying in same role (`role_weight.rs`). Future (`sase-11g`): unscoped `capacity`/`priority` slots cleanly right here, **below** `queue_role_overrides[R]`, so `%q(p=5) %q(0.5x, p=20, role=worker)` gives planner `p=5` and worker `p=20`! |
| 6 | User / machine config `roles[R]` | Machine / user | `~/.config/sase/sase.yml` (user beats project per `sase-29t`) |
| 7 | Project config `roles[R]` | Project | `sase/sase.yml` |
| 8 | Built-in `roles[R]` → `roles.default` | Built-in | `weight: 1.0`, `capacity: machine_limit`, `priority: 10` |

### 4. End-to-End Behavior Matrix

Assume athena (`max_running_agents = 32`), `sase/sase.yml` has `roles.worker.weight: 4`, and
`~/.config/sase/sase.yml` has `roles.worker.capacity: 0.75x` (24 units).

| Authored on `#plan` prompt | Planner (Turn 1) | Planner `sase role request worker` (grow or staged) | Tale coder (`worker`) | Epic direct phase / lander (`worker`) | Epic `large` phase planner (`planner`) | Epic `large` phase coder (`worker`) |
| --- | --- | --- | --- | --- | --- | --- |
| *(none)* | w1, cap 32, p10 | w4, **cap 32**, p10 | w4, cap 24 (`0.75x`), p10 | w4, cap 24 (`0.75x`), p10 | w1, cap 32, p10 | w4, cap 24 (`0.75x`), p10 |
| `%q(0.5x, role=worker)` | w1, cap 32, p10 | w4, **cap 32**, p10 | w4, **cap 16 (`0.5x`)**, p10 | w4, **cap 16 (`0.5x`)**, p10 | w1, cap 32, p10 | w4, **cap 16 (`0.5x`)**, p10 |
| `%q(1x, role=worker)` | w1, cap 32, p10 | w4, **cap 32**, p10 | w4, **cap 32 (`1x`)**, p10 | w4, **cap 32 (`1x`)**, p10 | w1, cap 32, p10 | w4, **cap 32 (`1x`)**, p10 |
| `%q(1.25x, p=2, role=worker)` | w1, cap 32, p10 | w4, **cap 32**, p10 | w4, **cap 40 (`1.25x`), p2** | w4, **cap 40 (`1.25x`), p2** | w1, cap 32, p10 | w4, **cap 40 (`1.25x`), p2** |
| `%q(1, role=worker)` | w1, cap 32, p10 | w4, **cap 32**, p10 | w4, **cap 4 (run alone)**, p10 | w4, **cap 4 (run alone)**, p10 | w1, cap 32, p10 | w4, **cap 4 (run alone)**, p10 |
| `%q(p=5) %q(0.5x, p=20, role=worker)` | w1, cap 32, **p5** | w4, **cap 32**, p5* | w4, **cap 16 (`0.5x`), p20** | w4, **cap 16 (`0.5x`), p20** | w1, cap 32, p10 | w4, **cap 16 (`0.5x`), p20** |
| `%q(w=2, role=worker)` | w1, cap 32, p10 | **w2**, cap 32, p10 | **w2**, cap 24 (`0.75x`), p10 | **w2**, cap 24 (`0.75x`), p10 | w1, cap 32, p10 | **w2**, cap 24 (`0.75x`), p10 |
| `%q(0.5x, role=planner)` | w1, **cap 16 (`0.5x`)**, p10 | w4, **cap 16 (`0.5x`)**, p10 | w4, cap 24 (`0.75x`), p10 | w4, cap 24 (`0.75x`), p10 | w1, **cap 16 (`0.5x`)**, p10 | w4, cap 24 (`0.75x`), p10 |

*\*`p5` once `sase-11g` inherits unscoped priority onto same-role continuations; `p10` before `sase-11g`.*

### 5. Subtlety: Lowered Machine Limit (`queue_capacity_from_role`) vs. Explicit Bursting

`sase-29t.1.1` added `queue_capacity_from_role: bool` (`runner_capacity/waiters.rs:155-160`) so
config's `roles.worker.capacity: 0.75x` never exceeds `max_running_agents` when Bryan lowers a
machine's limit below 4 (e.g. `max_running_agents = 2` to pause workers).

For prompt-authored `%q(..., role=worker)`, there are two opposing cases:
- **Intentional burst** (`%q(1.5x, role=worker)`, `%q(100, role=worker)`): MUST be allowed to exceed
  `max_running_agents`, matching unscoped `%q:1.5x` / `%q:100`.
- **Sub-1x throttle** (`%q(0.5x, role=worker)`, `%q(1x, role=worker)`): if Bryan temporarily lowers
  athena from `32` to `2` via `Ctrl+R` to pause all weight-4 workers, an uncapped lift of `0.5x * 2
  = 1` up to `weight = 4` would let a *throttled* `0.5x` worker start while normal `0.75x` workers
  stay paused!

**Recommended rule:** Treat `queue_role_overrides` capacity as **explicit** (`queue_capacity_from_role
= false`), EXCEPT when it is a **multiplier `<= 1.0`** (`0.5x`, `3/4`, `1x`): cap the lifted budget
at `effective_limit` (`min(max(budget, weight), effective_limit)`), OR keep pure explicit semantics
for total parity with unscoped `%q(0.5x)`. Capping `multiplier <= 1.0` for role overrides gives the
best of both worlds: `%q(1.5x, role=worker)` and `%q(4, role=worker)` burst, while `%q(0.5x,
role=worker)` and `%q(1x, role=worker)` respect a machine paused below worker weight. (Called out
explicitly in Open Questions below.)

---

## Grammar, Parsing & Validation Contract

### Syntax

- **Accepted keyword:** `role=<name>` (parenthesized form only: `%queue(...)` / `%q(...)`).
  - Colon form `%q:0.5x` remains positional capacity only (unchanged).
  - No `r=` alias (prevents confusion with retired `runners=` and matches `%role`, `target=`,
    `for_epic=`).
  - Positional capacity composes naturally: `%q(0.5x, role=worker)`, `%q(3/4, p=20, role=worker)`,
    `%q(1, role=worker)`.
- **Lexical rule (pure, in `sase-core::queue_directive`):**
  - `role=` value must match `^[a-z][a-z0-9_]*$` (same grammar as `roles:` config and `%role:<name>`
    in `sase-29t`). Error code: `invalid-queue-role`.
  - `role=` alone with no `capacity`, `priority`, or `weight` (e.g., `%q(role=worker)`) is an error
    (`empty-queue`: `"%queue(..., role=...) requires capacity, priority, and/or weight."`).
  - Repeated `role=` in the *same* occurrence (`%q(0.5x, role=worker, role=planner)`) is an error
    (`duplicate-queue-field`: write separate `%q(...)` occurrences).
- **Multi-occurrence scoping & duplicates:**
  - Each occurrence belongs to a scope key: `None` (unscoped) or `Some(role_name)`.
  - Within the **same scope key**, disjoint fields compose (`%q(0.5x, role=worker) %q(p=20,
    role=worker)` → `{worker: {0.5x, p20}}`), and duplicate canonical fields fail even when values
    match (`duplicate-queue-field`, naming the role when scoped).
  - Across **different scope keys**, fields are completely independent (`%q(p=5) %q(0.5x, p=20,
    role=worker) %q(0.9x, role=planner)` is valid).
  - **Same-turn unscoped vs. matching-role check:** If a single prompt explicitly sets the *same*
    field both unscoped (`%q(0.5x)`) and for its own Turn-1 role (`%role:worker %q(0.8x,
    role=worker)`), prefer deterministic precedence (Turn-1 unscoped wins on Turn 1; `role=worker`
    governs later worker turns / epic workers) — or warn in editor diagnostics — so macro-supplied
    unscoped `%queue` directives compose safely with user-supplied `role=` overrides.
- **Canonical formatting:**
  - Single occurrence: `%queue(capacity=0.5x, priority=20, weight=2, role=worker)` (`role=` last,
    omitting absent fields).
  - Multiple scopes: unscoped first, then role-scoped directives sorted alphabetically by role name,
    joined by space or newline.
- **Semantic validation (launch / preflight / `sase_block` / LSP):**
  - Unknown role name (not in `project_roles(target_project)`) stops the launch with an actionable
    error listing valid roles for that project (identical to `%role:<name>` in `sase-29t.1.2`).
  - `%queue(..., role=...)` on a `%proc` unit is refused in both `typed_units.rs` and
    `_directive_extract.py` (`queue-role-on-proc`: `"%queue(..., role=...) cannot be used on a
    stand-alone %proc unit."`).
  - `%dispatch` continues to reject `%queue` (existing v1 rule).
- **Editor / LSP (`sase-core:crates/sase_core/src/editor/directive/metadata.rs` & `sase_macro_lsp`):**
  - Add `role` to `QUEUE_BUDGET_KEYWORDS` with `DirectiveValueRole::Role` (reusing the role
    completion provider from `sase-29t.1.2`: built-in roles + configured custom roles).
  - Update `%queue` `argument_hint` to include `role=`.

---

## End-to-End Propagation Architecture

```mermaid
flowchart TD
  P["Prompt: +sase %q(0.5x, role=worker) #plan<br/>or #research(plan=true)"]
  SW["Swarm expander (macro_swarm / work_sase_swarm)<br/>copies role-scoped %q to all segments"]
  T1["Turn 1 · planner<br/>agent_role=planner · queue_role_overrides={worker: 0.5x}<br/>admitted at whole machine (w1)"]
  REQ["sase role request worker<br/>scheduling_role=planner, granted_weight_role=worker<br/>admitted at whole machine (w4) · preserves overrides"]
  CONT["Same-session turns<br/>questions · replans · monitors · pipes · retries<br/>inherit queue_role_overrides structurally"]
  TALE["Tale approved → coder<br/>agent_role=worker · inherits overrides<br/>admitted at 0.5x (w4)"]
  EPIC["Epic / Legend approved → sase bead work -q 'capacity=0.5x,role=worker'<br/>renders %queue(capacity=0.5x, role=worker) on every segment"]
  DP["Direct phase / Lander<br/>agent_role=worker → admitted at 0.5x (w4)"]
  LP["Large / XLarge phase<br/>agent_role=planner → admitted at whole machine (w1)<br/>carries overrides to its coder & child epics"]

  P -->|"if swarm"| SW --> T1
  P -->|"single prompt"| T1
  T1 --> REQ
  T1 --> CONT --> T1
  T1 -->|"tale"| TALE
  T1 -->|"epic / legend"| EPIC
  EPIC --> DP
  EPIC --> LP
  LP -->|"phase tale"| TALE
  LP -->|"legend child epic"| EPIC
```

### Complete Hop-by-Hop Ownership Map

| Transition / Surface | Current file(s) | Exact change |
| --- | --- | --- |
| **1. Directive parsing & formatting** | `sase-core:crates/sase_core/src/queue_directive.rs`, `sase_core_py/src/agent_launch/mod.rs`, `src/sase/macro/queue_directive.py`, `_directive_types.py`, `_directive_extract.py` | Parse `role=` per occurrence into `QueueFieldsWire.role_overrides`; validate lexical grammar; add `format_queue_directives` (and optional `role` on `format_queue_directive`); carry `queue_role_overrides` on `PromptDirectives` and `AgentInfo`. |
| **2. Typed launch plans** | `sase-core:crates/sase_core/src/agent_launch/{wires.rs, typed_units.rs, admission.rs, plan_resolution.rs}` | Add `queue_role_overrides` to `AgentUnitWire`; reject on `ProcUnitWire`; re-emit role-scoped `%queue` lines in `admission.rs` dispatch prompt reconstruction; show in approval preview. |
| **3. Swarm expansion** | `src/sase/agent/macro_swarm.py:386`, `src/sase/bead/work_sase_swarm.py:397` | Split leading/surrounding role-scoped `%queue(..., role=...)` directives from segment-0-only directives and prepend non-conflicting role overrides to **all** expanded swarm segments. |
| **4. Prompt directive edits** | `src/sase/macro/_directive_edit_wait.py` | Preserve role-scoped `%queue(..., role=...)` occurrences whenever `set_prompt_queue`, `set_prompt_wait_and_queue`, or `set_prompt_queue_capacity` rewrites unscoped `%queue` fields. |
| **5. Launch & turn metadata** | `src/sase/axe/run_agent_directive_metadata_build.py`, `run_agent_directive_metadata_preserved.py`, `run_agent_helpers_artifacts.py` | Validate role names against `project_roles(project)`; merge inherited `queue_role_overrides` (from session predecessor on attach/follow-up) with prompt's `queue_role_overrides`; persist on `agent_meta.json`; preserve on refresh re-exec. |
| **6. Gate & monitor turns** | `src/sase/gate_turn/member.py`, `src/sase/monitor/member.py`, `src/sase/main/plan_direct_approval_launch.py` | Add `"queue_role_overrides"` to `_GATE_INHERITED_METADATA_FIELDS` and `_MONITOR_INHERITED_METADATA_FIELDS`; pass through standalone direct-approval fallback when session attach fails. |
| **7. Restart / retry / hijack** | `src/sase/agent/relaunch_bead.py`, `src/sase/agent/_restart_execute.py`, `src/sase/agent/hijack/{_release_effects.py, recover_target.py}` | Carry `queue_role_overrides` across restarts, retries, and hijack recovery (just as `agent_role` is carried today). |
| **8. Role resolution & admission** | `sase-core:crates/sase_core/src/runner_capacity/role_weight.rs`, `src/sase/core/runner_slots/_queue_weight.py`, `src/sase/axe/run_agent_wait_slots.py`, `src/sase/axe/run_agent_wait_slot_state.py`, `src/sase/axe/run_agent_successor_admission.py` | Pass `role_overrides` + `scheduling_role` + `granted_weight_role` into `sase-core`; resolve `(weight, capacity, priority, capacity_source)` in one pure Rust function; trigger `Acquire` on `starts_role` with tighter/explicit role capacity; fix `sase-25u` live-clear precedence in `marker_runner_condition_state`. |
| **9. Plan & epic approval → `sase bead work`** | `src/sase/notification_gates/adapter_plan.py`, `src/sase/_plan_approval_epic.py`, `src/sase/bead/epic_launch.py`, `src/sase/main/parser_bead_lifecycle_work.py`, `src/sase/bead/work_queue_capacity.py`, `src/sase/bead/work_prompt.py`, `src/sase/bead/cli_work_handler_launch.py` | Read planner's `queue_role_overrides` at epic approval; pass repeatable `-q/--queue` into `build_epic_launch_argv` / `sase bead work` (stripping any field explicitly overridden by Custom Approval `-c`/`-W`); render `%queue(..., role=<r>)` on every phase & land segment; include `-q` in `resume_command` and `epic_launch_argv.json`. |
| **10. Scan projection & TUI / CLI** | `sase-core:crates/sase_core/src/agent_scan/{wire.rs, scanner.rs}`, `src/sase/ace/tui/modals/{approval_weight.py, approve_options_modal.py}`, `src/sase/ace/tui/widgets/prompt_panel/_agent_queue_field.py`, `src/sase/agents/cli_list.py` | Project `queue_role_overrides` through `AgentMetaWire` (zero extra file I/O); render `for <role>:` armed summary and `(role=<r>)` provenance in `Queue:`; show effective defaults in Custom Approval; expose in `sase agent list -j`. |

### Scope Boundary: What Must *Not* Inherit

- **Unrelated launches (`/sase_run`, shell commands):** Never inherit `queue_role_overrides` (no
  ambient env var leak — transport inside a session is strictly via `agent_meta.json` and
  explicit `sase bead work -q` for epics).
- **Manual `---` multi-prompts:** Each manually separated segment keeps its own directives (only
  macro swarms / declared task swarms distribute a leading role-scoped `%queue` across their
  expanded segments).
- **`sase role request <role>`:** Never inherits `capacity` or `priority` from the requested role.

---

## UX Design: Intuitive & Beautiful Across Every Surface

### 1. Agents Tab: Rows & `Queue:` Detail Field

**Row badges stay strictly truthful to the current turn:**
- A planner running with `%q(0.5x, p=20, role=worker)` shows **NO `c0.5x` and NO `p20` badge** on
  its row — it is not constrained by them.
- A queued coder, direct epic phase, or lander governed by `%q(0.5x, p=20, role=worker)` renders
  the exact existing badges: `w4 c0.5x=16 (QUEUED #3/7 p20) name`.
- A planner queued for a staged `sase role request worker` turn renders `w4 (QUEUED #1/5) ↑worker
  name` — no `c0.5x`, no `p20`, immediately proving at a glance that the request uses the machine
  limit.

**Detail pane `Queue:` field tells the whole story with zero clutter:**

1. *Planner running (override armed for later workers):*
   ```text
   Queue: holds 1 of the machine's 32 units
          for worker: own limit 16 = 0.5x of 32 · priority 20
   ```
2. *Planner in a staged `sase role request worker` (queued at machine limit):*
   ```text
   Role:  worker · asked 14:02 · starts by itself when 4 units fit
          "Run cargo test to confirm the claim race, then finish the plan"
   Queue: #1 of 5 · 12s in queue
          waiting for 2 units to free up (needs 4, 30 in use, machine limit 32)
          for worker: own limit 16 = 0.5x of 32 · priority 20
   ```
3. *Queued worker (coder / epic phase / lander) governed by `%q(0.5x, p=20, role=worker)`:*
   ```text
   Queue: #3 of 7 · 4m in queue · priority 20
          waiting for 11 units to free up (needs 4, 23 in use, own limit 16)
          own limit 16 = 0.5x of 32 (role=worker)
   ```
4. *Done planner whose override applied to its coder/epic:*
   ```text
   Queue: for worker: own limit 0.5x · priority 20
   ```

The `for <role>:` sub-line appears **only** when `queue_role_overrides` contains at least one role
other than the current turn's active admission role (so ordinary agents without `role=` have zero
visual change, preserving all existing visual snapshots).

### 2. Custom Approval Modal (`PlanApproval` & `EpicApproval`)

In `src/sase/ace/tui/modals/approve_options_modal.py` and `approval_weight.py`, when the planner
carries `queue_role_overrides["worker"]`:
- `Capacity:` defaults to `Default · 0.5x (16 units now · from %q role=worker)` (instead of an
  opaque `Default`).
- `Weight:` defaults to `Default · 2 (from %q role=worker)` (for epics with large phases:
  `Default · 2 (from %q role=worker), large phases 1`).
- Pressing `c` or `W` overrides only that field for this approval (leaving other fields like
  `priority=20` from `role=worker` intact!).

### 3. Wait Modal (`w` Key)

- Opening `w` on a queued worker governed by `role=worker` prefills `Capacity` (`0.5x`) and
  `Priority` (`20`), showing a dim provenance note (`from %queue(role=worker)`).
- Editing either field writes an explicit turn-local override to `waiting.json` (Level 1, beats
  `role=worker`).
- Clearing `Capacity` to blank writes an explicit clear sentinel (`sase-25u` fix) so the turn
  immediately drops back to the machine limit instead of reverting to `0.5x` on the next poll.

### 4. `sase bead work` CLI (`cli_rules.md` Compliant)

Add repeatable `-q` / `--queue` (alphabetically placed between `-P/--no-push` and `-w/--wait`):

```bash
sase bead work ./epic_plan.md -q 'capacity=0.5x,priority=20,role=worker' --yes
sase bead work sase-99 -q '0.5x,role=worker' -q '0.9x,role=planner' --dry-run
```

- Parses each value with the shared Rust `collect_queue_fields` contract (by wrapping as
  `%queue(<val>)`), so it supports every spelling `%queue` does (`0.5x`, `3/4`, `20`, `p=20`,
  `w=2`, `role=worker`) with identical error messages.
- Dry-run summary (`cli_work_handler_launch.py`) prints one clean line per role override, e.g.:
  `  Queue (worker): 0.5x (16 units now) · priority 20`.
- Conflict checks with `-c/--capacity` and `-W/--weight`: if both `-c` and an *unscoped* `-q`
  supply capacity, reject with a clear error; `-c 1x` alongside `-q 'priority=20,role=worker'`
  composes cleanly.

---

## Wire Compatibility, Dependencies & Phased Implementation Plan

### Wire Compatibility (`sase-core`)

Every wire change is **strictly additive** (no breaking change, no schema version bump required for
old readers):
- `QueueFieldsWire`, `AgentUnitWire`, `AgentMetaWire`, `TurnQueueWeightRequestWire`: add
  `#[serde(default, skip_serializing_if = "BTreeMap::is_empty")] pub role_overrides` /
  `queue_role_overrides`. Empty maps omit the key completely, so serialized payloads for launches
  without `role=` are byte-identical to today.
- `format_queue_directive`: keep existing signature working; add optional `role` field on the input
  or a companion `format_queue_directives` binding for multi-scope formatting.
- Coordinate `sase-core` + `sase` commits and ratchet `sase-core-revision.txt` per
  `docs/rust_backend.md`.

### Dependency on In-Flight `sase-29t.1` Phases

| `sase-29t.1` phase | Status | Relationship to `sase-2a0` |
| --- | --- | --- |
| `sase-29t.1.1` (roles config, `agent_role`, `resolve_turn_queue_weight`) | **Closed** (`4ccfd8195f` / `db0d2c65`) | Already landed — foundation we build directly on. |
| `sase-29t.1.2` (`%role`, `#plan` → `planner`, `sase role list`) | In progress | Needed for `role=planner` to match `#plan` turns (and shares `DirectiveValueRole::Role` completion in `sase-core`). Wait for `1.2` before landing `sase-2a0` Phase 1 or coordinate the shared `Role` completion enum. |
| `sase-29t.1.3` (`sase role request`, `role_grant`) | In progress | **Must land (or lock its `role_grant` schema) before `sase-2a0` Phase 2**, so `scheduling_role` (`role_grant.restore_role`) vs. `granted_weight_role` (`role_grant.role`) is wired once with zero conflict. |
| `sase-29t.1.4` (Agents tab `Role:` line) | In progress | `sase-2a0` Phase 4 layers cleanly onto the `Queue:` field right below `1.4`'s `Role:` field. |
| `sase-11g` (unscoped session capacity/priority inheritance) | Ready (unrelated open bug) | Independent! `sase-2a0` does **not** require `sase-11g`, and our 8-level precedence ladder leaves Level 5 cleanly ready for `sase-11g`. |
| `sase-25u` (clearing queued capacity reverts) | Ready (small bug) | Absorb directly into `sase-2a0` Phase 2 (or land first) so pressing `w` to clear a `role=worker` limit works reliably. |

### Recommended Implementation Plan (One Epic, 4 Phases)

1. **Phase 1 — Rust Core & Directive Contract (`sase-core` + `sase`):**
   - Extend `queue_directive.rs` with `RoleQueueOverrideWire`, per-scope collection & validation,
     canonical formatting, and `merge_role_queue_overrides`.
   - Extend `runner_capacity/role_weight.rs` to accept `role_overrides`, `scheduling_role`, and
     `granted_weight_role`, returning resolved `(weight, capacity, capacity_multiplier, priority,
     capacity_source, claim_action)` — including `Acquire` on `starts_role` when role capacity
     tightens.
   - Extend `agent_launch` (`AgentUnitWire`, `typed_units.rs` `%proc` refusal, `admission.rs`
     re-emission), `agent_scan` (`AgentMetaWire.queue_role_overrides`), and `editor/directive`
     (`role=` keyword metadata + `sase_macro_lsp` completion).
   - Expose bindings in `sase_core_py`; wire Python adapter (`queue_directive.py`,
     `_directive_types.py`, `_directive_extract.py`, `_directive_edit_wait.py` preservation) and
     launch-time unknown-role validation against `project_roles(project)`.
2. **Phase 2 — Session Inheritance, Swarm Distribution & Admission (`sase`):**
   - Persist and structurally inherit `queue_role_overrides` across `build_agent_meta`,
     `preserved_agent_metadata`, `create_followup_artifacts`, `gate_turn/member.py`,
     `monitor/member.py`, `plan_direct_approval_launch.py`, and restart/retry/hijack paths.
   - Distribute leading role-scoped `%queue(..., role=...)` across expanded segments in
     `macro_swarm.py` and `work_sase_swarm.py`.
   - Wire `run_agent_wait_slots.py` and `run_agent_successor_admission.py` to resolve capacity &
     priority from `scheduling_role` (leaving `role_grant` weight-only!), and fix `sase-25u` live
     clear precedence in `run_agent_wait_slot_state.py`.
3. **Phase 3 — Epic & Legend Propagation + `sase bead work -q` (`sase`):**
   - Add `-q`/`--queue` to `sase bead work` (`parser_bead_lifecycle_work.py`, `cli_work_entry.py`,
     `work_queue_capacity.py`, `work_prompt.py`, `cli_work_handler_launch.py`).
   - Wire `adapter_plan.py`, `_plan_approval_epic.py`, and `epic_launch.py` so both human and
     `%auto` epic/legend approvals carry the planner's `queue_role_overrides` (minus any field
     explicitly overridden in Custom Approval) into `build_epic_launch_argv`, `epic_launch_argv.json`,
     and `resume_command`.
   - Verify multi-hop propagation: root planner → epic → large phase planner (unthrottled) → large
     phase coder (throttled) and legend → child epic → child workers (throttled).
4. **Phase 4 — TUI, CLI & Docs (`sase`):**
   - Update `approval_weight.py` and `approve_options_modal.py` to show `(from %q role=worker)`
     default provenance.
   - Update `_agent_queue_field.py` to show the `for <role>:` armed summary on non-matching turns
     and `(role=<r>)` provenance on matching turns; prefill provenance in Wait Modal; expose
     `queue_role_overrides` in `sase agent list -j`.
   - Update `docs/reference/macros/directive-launch.md`, `docs/reference/runner-slots.md`,
     `docs/reference/work-units/bead-work.md`, and `sase/memory/macros.md` (with memory-edit
     authorization per `/sase_memory_write`).

### Release-Blocking Verification Matrix

1. **Planner + `sase role request worker` (grow & staged):** Launch `+sase #plan %q(0.5x, p=20,
   role=worker)`. Confirm planner runs at whole machine (`32`, `p10`); confirm both immediate grow
   and staged `--worker` request check machine limit (`32`, `p10`), NOT `0.5x` or `p20`; confirm
   subsequent tale coder queues at `0.5x` (`16`) and `p20` with weight `4`.
2. **Epic with mixed phase sizes:** Planner with `%q(0.5x, role=worker)` approves an epic with a
   `small` phase, a `large` phase, and a lander. Confirm `small` phase & lander queue at `0.5x`
   (`w4`); `large` phase planner starts at whole machine (`w1`); `large` phase's tale coder queues
   at `0.5x` (`w4`).
3. **Swarm (`#research(plan=true)`):** Compile `+sase %q(0.5x, role=worker) #research(plan=true)`
   through `work_sase_swarm.py` and confirm `.plan` receives `%queue(capacity=0.5x, role=worker)`.
4. **Multi-hop survival:** Planner with `%q(0.5x, role=worker)` goes through a Question gate, a
   Feedback replan, and a verify monitor before approving a tale — coder still gets `0.5x`.
5. **Equal-weight `%auto` tale:** Project with `roles.worker.weight: 1` + `%auto %q(0.5x,
   role=worker)` — coder re-enters admission (`Acquire`) and waits for `0.5x` instead of reusing
   the planner's claim.
6. **Overrides & live edits:** Custom Approval `Capacity: 1x` beats `%q(0.5x, p=20, role=worker)`
   while preserving `p=20`; `w` live clear in TUI drops `0.5x` permanently (`sase-25u`); `w` edit
   on a waiting planner preserves `%q(0.5x, role=worker)` in its prompt.
7. **Rejections & parity:** Unknown role fails at launch listing valid roles; `%q(role=worker)`
   without fields fails; `%q(0.5x, role=worker)` on `%proc` fails; Rust `typed_units` and Python
   `_directive_extract` agree on every case; `AgentUnitWire` dispatch round-trips `role=`.

---

## Open Questions for Bryan

| # | Question | Recommended default |
| :---: | --- | --- |
| 1 | If you write `%q(0.5x, role=worker)` and later lower a machine's limit below 4 (e.g. `2` via `Ctrl+R`) to pause workers, should `0.5x` stay capped at the machine limit (blocking the worker) while `>1x` (`1.5x`) and fixed integers (`100`) still burst? | **Yes — cap sub-`1x` multipliers at `max_running_agents`, let `>1x` and fixed integers burst.** Prevents a throttled `0.5x` task from running on a paused machine while preserving intentional bursting. |
| 2 | If you explicitly override worker *weight* via `%q(w=2, role=worker)` (or `w=6`), should a planner calling `sase role request worker` borrow that session's overridden weight (`2`/`6`) or project config's weight (`4`)? | **Borrow the session's overridden weight (`2`/`6`).** Weight reflects how heavy this task's commands actually are; capacity and priority still never come from `role=worker`. |
| 3 | When manually re-running `sase bead work <epic-id>` later (without `-q`) to recover a dead epic whose planner had `%q(0.5x, role=worker)`, should the epic bead itself persist `queue_role_overrides` or is passing `-q` in `resume_command` + rendered phase prompts enough? | **Keep it in `resume_command`, `epic_launch_argv.json`, and rendered phase prompts first** (matches `--capacity`/`--weight` with zero bead-schema churn). Add bead-level persistence later only if re-arm recovery drops overrides in practice. |

---

## What I Checked

- **Codebase versions:** `sase` at `57add0caa5`, `sase-core` at `c8457d30` (read-only inspection; no
  product code modified).
- **Beads & prior artifacts read (audited):** `bead:sase-2a0`, `bead:sase-29t`, `bead:sase-29t.1`,
  `bead:sase-29t.1.2`, `bead:sase-29t.1.3`, `bead:sase-29y`, `bead:sase-11g`, `bead:sase-27w`,
  `bead:sase-25u`, `plan:202612/worker_role_requests.md`,
  `research:202612/worker_role_requests/worker_role_requests__final.md`,
  `research:202612/session_wide_queue_capacity.md`.
- **Governing decisions & memories consulted (audited):** `roster:decisions`,
  `decisions:rust-core-required`, `decisions:hold-pull-fail-open`, `decisions:single-turn-agents`,
  `decisions:handoffs-end-through-host-completion`, `decisions:below-floor-strands-escalate`,
  `sase_beads.md`, `macros.md`, `sase_artifacts.md`, `cli_rules.md`, `tui.md`, and
  `sase-core`'s `AGENTS.md`.
- **Source files verified directly:** `sase-core`: `queue_directive.rs`,
  `runner_capacity/{role_weight.rs, wire.rs, waiters.rs, candidate.rs, records.rs,
  tests/role_weight.rs}`, `agent_launch/{wires.rs, typed_units.rs, plan_resolution.rs,
  admission.rs}`, `agent_scan/{wire.rs, scanner.rs}`, `editor/directive/metadata.rs`. `sase`:
  `macro/{queue_directive.py, _directive_types.py, _directive_extract.py,
  _directive_collect_occurrences.py, _directive_edit_wait.py}`, `core/runner_slots/_queue_weight.py`,
  `axe/{queue_weight_stamp.py, run_agent_wait_slots.py, run_agent_wait_markers.py,
  run_agent_wait_slot_state.py, run_agent_directives_extract.py,
  run_agent_directive_metadata_build.py, run_agent_directive_metadata_preserved.py,
  run_agent_helpers_artifacts.py, _run_agent_exec_plan_accept_coder.py,
  run_agent_exec_plan_accept.py, run_agent_exec_plan.py, run_agent_exec_pipe_handoff.py,
  run_agent_exec_pipe_staged.py, run_agent_successor_inprocess.py,
  run_agent_successor_admission.py, _run_agent_runner_admission.py}`,
  `bead/{work_queue_capacity.py, epic_launch.py, work_prompt.py, cli_work_handler_launch.py,
  cli_work_from_plan.py, work_sase_block.py, work_sase_swarm.py}`, `agent/macro_swarm.py`,
  `gate_turn/{member.py, followup.py, followup_prompt.py}`, `monitor/{member.py, followup.py,
  continuation_delivery.py}`, `plan_gate_turn/{create.py, followup.py}`,
  `notification_gates/adapter_plan.py`, `_plan_approval_epic.py`, `plan_approval_actions.py`,
  `main/{plan_direct_approval_launch.py, parser_bead_lifecycle_work.py}`, and TUI
  `ace/tui/{modals/approval_weight.py, modals/approve_options_modal.py, modals/wait_modal_values.py,
  actions/agents/_wait_modal.py, actions/agents/_wait_runner.py,
  actions/agents/_directive_persistence_wait.py, widgets/prompt_panel/_agent_queue_field.py,
  widgets/prompt_panel/_queue_reason.py, widgets/prompt_panel/_agent_queue_section.py}`.
- **Read-only Bob vault query (`bob_query`):** Confirmed `^role-queue-kwarg` superseded
  `^worker-role-requirements` ("Configure 3/4 capacity! / Add `role` kwarg to `%queue` to target
  workers!") and verified historical context around `sase-27w` / `sase-11g`.
