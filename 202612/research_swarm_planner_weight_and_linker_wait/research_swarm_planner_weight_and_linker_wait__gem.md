# Improving `#research_swarm`: Quarter-Weight `.plan` Without Coder Inheritance and Removing Redundant `.linker` Waits

## Bottom line

**Build — both changes are well-motivated, with two critical traps and four justified requirement adjustments.**

1. **`.plan` weight = `0.25` without leaking to the coder:** Today, the coder **does** inherit `0.25` from the planner across **five** layers spanning both `sase` (Python) and `sase-core` (Rust), including a non-obvious Rust lineage walk (`inherited_lineage_weight`) that silently re-applies `0.25` even if Python stops copying it. The clean, general fix is to treat `agent_session_role == "code"` as a **weight-inheritance boundary** in `sase-core` (using the `agent_session_role` field that `RunnerCapacityRecordWire` already carries — **no wire schema bump**) and in `sase`'s two Python metadata paths (`_add_agent_session_metadata` and `create_followup_artifacts`), plus handling the `%auto` in-process weight-increase edge case. Once released, `sase-research-artifacts` deletes `_plan_queue` and points `.plan` at `#_queue`.
2. **Dropping `%wait:research.{@1}.final` from `.linker` when a companion runs:** Naively removing `%wait:research.{@1}.final` **immediately breaks `.linker`**, because `wait.artifacts` only queries direct `%wait` targets and `#_report_records` renders empty. However, `sase artifact create` has automatically recorded every created artifact in `agents["<name>"].artifacts` since `sase 0.18.0`, and `launch_multi_prompt_agents` already passes `.final` to `.linker` in `SASE_AGENT_VAR_UPSTREAMS_JSON`. Reading `.final`'s report from `agents["research.{@1}.final"].artifacts` — backed by a `sase artifact list --agent research.{@1}.final --kind markdown --explicit --json` fallback for reruns/relaunches — makes dropping `%wait:research.{@1}.final` safe, clean, and compatible with `sase>=0.18.0`. This should apply symmetrically whenever **any** companion waiting on `.final` runs (`run_visual or audio`), not only `image=true`.

---

## Scope and context

Task `^improve-research` in `~/bob/sase.md` (lines 115–119) specifies two improvements to `#research_swarm` (defined in `sase-research-artifacts/src/sase_research_artifacts/xprompts/research_swarm.md`):

1. Give the `.plan` research swarm agent weight `0.25`, like the other agents in the swarm, while ensuring the post-approval coder agent does not inherit weight from the planner agent (adding generalized support if needed).
2. Stop making the `.linker` agent wait for the `.final` agent when an image agent is run (waiting for `.image` is enough).

### Governing decisions and baseline versions

- **`decisions:rust-core-required`** (`rust_core_backend_boundary.md`): Shared deterministic domain logic lives in `sase-core` with no Python fallback; changes crossing the boundary land in `sase-core` first, ratchet `sase-core-revision.txt` in `sase`, then update Python adapters.
- **`decisions:handoffs-end-through-host-completion`**: Plan proposals (`sase plan propose`) stage during the turn, complete through `/sase_final`, and are adopted by host-owned epilogues into gate turns.
- **`decisions:corpus-before-mechanism`**: Avoid inventing new generalized cross-agent retrieval namespaces ahead of a corpus that demonstrably needs them.
- **Current versions:** `sase` `0.19.0` (pinned to `sase-core-rs==0.44.2`); `sase-research-artifacts` `0.3.1` (floor `sase>=0.18.0`, `sase-core-rs>=0.35.0`).

---

## Part 1: `.plan` weight `0.25` and preventing planner-to-coder weight inheritance

### How `#research_swarm` behaves today

In `sase-research-artifacts/src/sase_research_artifacts/xprompts/research_swarm.md` (lines 159–168 and 660):

- Every non-planner member (`cdx`, `cld`, `grk`, `mus`, `gem`, `final`, `image`, `linker`, `audio`) uses local macro `#_queue`, which renders `%q(1.5x, w=0.25)` (or `%q(<runners>, w=0.25, priority=<p>)`).
- The `.plan` member (added in commit `e58ed97` on Dec 5, 2026) uses a separate `#_plan_queue` that keeps `1.5x` / `runners` / `priority` but **omits `w=0.25`**, explicitly because the Dec 5 design found that `w=0.25` would ride metadata inheritance into the coding session.

### Ground-truth audit: every leg of planner-to-coder weight inheritance

If `.plan` switches to `#_queue` (`w=0.25`) on today's `sase` + `sase-core`, **`0.25` leaks into the coder on BOTH execution paths** — and **five** code locations participate:

| # | Layer / File | What happens today |
|---|---|---|
| 1 | `sase`: `src/sase/gate_turn/member.py:10-17` & `src/sase/turns/member.py:38-69` | `create_gate_turn_member` creates the plan gate turn via `create_followup_artifacts` (which copies `inheritable_queue_weight`) and then overlays `_GATE_INHERITED_METADATA_FIELDS` (`queue_weight`, `queue_weight_explicit`, `runner_claim_owner_key`). The gate turn holds `0.25` while executing approval commands (`src/sase/gate_turn/log.py:126-216`), then `settle_gate_turn` writes `done.json` (`src/sase/gate_turn/settlement.py:220`) **before** launching the coder (`settlement.py:250`), releasing that claim. |
| 2 | `sase`: `src/sase/axe/run_agent_directive_metadata_build.py:370-376` | Post-gate, `launch_gate_followup_agent` spawns the coder via `spawn_turn_agent_session_successor(..., suffix="--code", agent_session_role="code")` (`src/sase/plan_gate_turn/create.py:253-263`). At boot, `_add_agent_session_metadata` checks `if agent_meta.get("queue_weight_explicit") is not True:` and copies `_parent_queue_weight(agent_session_attach_plan)` -> `(0.25, False)` into the coder's `agent_meta.json`. |
| 3 | `sase`: `src/sase/axe/run_agent_helpers_artifacts.py:289-292` | On the `%auto` / `%auto:tale` (and detached staged-successor) path, `create_followup_artifacts` unconditionally copies `inheritable_queue_weight(base_meta)` -> `(0.25, False)` and `runner_claim_owner_key` into the coder's `followup_meta`, even when `resolved_role == "code"` (lines 320–322). |
| 4 | `sase`: `src/sase/axe/run_agent_exec.py:451-454` & `src/sase/axe/run_agent_exec_plan.py:196-206` | When `%auto` resolves a tale plan synchronously (`not creation.should_handoff`), `continue_as_inprocess_successor` loops straight into turn 2 (`while True: ... continue`) inside the same runner process **without re-entering `wait_for_runner_slot`**. Even if `followup_meta` is updated to `1.0`, the transition from `0.25` to `1.0` bypasses admission gating unless re-gated or detached. |
| 5 | `sase-core`: `crates/sase_core/src/runner_capacity/claims.rs:222-283`, `candidate.rs:28-39`, `snapshot.rs:150-180` | **Hidden trap:** Even if Python stops writing `0.25` into the coder's `agent_meta.json` (leaving `queue_weight = 1.0, queue_weight_explicit = false`), Rust's `build_candidate_decision` and `candidate_record_with_effective_weight` call `inherited_lineage_weight(candidate, &index)` whenever `!candidate.queue_weight_explicit`. That walks `parent_timestamp` (and falls back to scanning all records sharing `runner_claim_owner_key`) and **pulls `0.25` right back from the planner** (`explicit_weight_compatibility = "inherited-released-lineage"`). Worse, `lineage_record_weight_inner` (`claims.rs:265-282`) walks past any non-explicit ancestor, so a coder's later question/monitor follow-up would walk right past the coder back to the planner and resurrect `0.25` unless the walk stops at `role == "code"`. |

### What does NOT leak today (verified)

- **`queue_capacity`, `queue_capacity_multiplier` (`1.5x`), and `wait_priority`:** None of these are copied in `create_followup_artifacts`, `_GATE_INHERITED_METADATA_FIELDS`, or `_add_agent_session_metadata`. Only monitor continuations inherit them (`src/sase/monitor/continuation_delivery.py:275-315`). So `#_queue`'s `1.5x` multiplier and swarm `priority` stay on `.plan` and do **not** leak into the coder.
- **Epic approvals:** Approved epics launch through `start_epic_launch_monitor(..., queue_weight_override=0.0)` (`src/sase/bead/epic_launch.py:232`), which runs `sase bead work`. Phase and land agents already default to `1.0` (`tests/test_capacity_gate_to_admission.py`).
- **Plan feedback rounds (`--plan-0`, `--plan-1`, role `"feedback"`) and planning-phase questions:** These are still read-only planning turns, so keeping `0.25` inheritance for them is desirable.

### Critique of Requirement 1

**Verdict: Strong yes — this is the right architectural fix, not a `#research_swarm`-only tweak.**

- **Workload classes differ fundamentally:** Planners perform read-only research and markdown authoring; coders compile, edit, and run tests. Charging `.plan` `1.0` in a `0.25` swarm was strictly a Dec 5 workaround for missing coder-boundary isolation.
- **Consistency with existing planner -> coder resets:** The planner -> coder boundary already resets every other execution parameter: fresh context window (`fork: "none"`), size-derived worker model (`_resolve_followup_model`), dropped `reasoning_effort` (`plan_followup_base_meta`), and uninherited `queue_capacity` / `queue_capacity_multiplier` / `wait_priority`. `queue_weight` was the sole holdover.
- **Foundation for `^plan-coder-weights`:** Task `^plan-coder-weights` in `~/bob/sase.md:507` proposes configurable distinct weights for plan/research vs. coder/phase agents. Breaking planner-to-coder weight inheritance at the `"code"` role boundary is a strict prerequisite for that work, without prematurely adding per-project role-weight config today.
- **Trade-off to accept knowingly:** If a user manually runs `+sase %q(w=2) #plan ...` or `+sase %q(w=0) #plan ...`, resetting weight at the coder boundary means the coder starts at default `1.0` rather than inheriting `2.0` or `0.0`. Users who want a custom coder weight can pass `%q(w=...)` in `coder_prompt` during plan approval. This is the right default because planner weight describes planning load, not build/test load.

### Design options for Part 1

#### Option 1A: Inject `%q(w=1)` into the coder prompt (Python-only workaround)

Have `prepare_accepted_plan_successor` (`src/sase/axe/run_agent_exec_plan_accept.py`) prepend `%q(w=1)` to `successor_prompt` unless `coder_prompt` already sets a weight. Because `queue_weight_explicit=True` bypasses `inherited_lineage_weight` in Rust (`candidate.rs:35`) and `format_queue_weight_badge_value(1.0, explicit=True)` suppresses `w1` badges (`_agent_runner_slot_types.py:93-96`), it avoids touching `sase-core`.

- **Why reject:**
  1. Lies about provenance in `sase agent load`: `accounting.rs:188-192` reports `weight_source = "explicit"` when nobody authored `%q(w=1)`.
  2. Does not cover `%auto` in-process coders (`create_followup_artifacts` does not parse `%q` from `request.prompt`).
  3. Pollutes stored `"Full coder prompt"` artifacts with synthetic directives and risks colliding with `%q(...)` in `coder_prompt` or `embedded_refs` (duplicate canonical `%queue` fields are a launch error).
  4. Violates `decisions:rust-core-required` by working around a Rust capacity-policy rule in Python prompt text.

#### Option 1B (Recommended): Role-boundary weight reset in `sase-core` + `sase`

Treat `agent_session_role == "code"` as an explicit **weight-inheritance boundary** in the Rust capacity engine and Python metadata assembly.

Crucially, `RunnerCapacityRecordWire` (`crates/sase_core/src/runner_capacity/wire.rs:71`) **already carries `pub agent_session_role: Option<String>`**, and Python already populates it in `capacity_record_from_scan` (`_admission_capacity_records.py:250`) and `enrich_candidate_from_records` (`run_agent_wait_slot_candidate.py:402-404`). **No wire schema version bump is required** (`RUNNER_CAPACITY_POLICY_SCHEMA_VERSION` remains `8`).

Exact changes across the three repos:

1. **`sase-core` (`crates/sase_core/src/runner_capacity/`):**
   - Add `pub(super) fn breaks_lineage_weight_inheritance(record: &RunnerCapacityRecordWire) -> bool` returning `record.agent_session_role.as_deref() == Some("code")`.
   - **`claims.rs` (`inherited_lineage_weight` & `lineage_record_weight_inner`):**
     - If `breaks_lineage_weight_inheritance(record)` is true on the candidate, return `Ok(None)` immediately so the coder never pulls weight from its planner/gate parent or earlier `owner_key` records.
     - In `lineage_record_weight_inner`, stop walking `parent_timestamp` if `breaks_lineage_weight_inheritance(record)` is true on an ancestor and return `effective_weight(record)` — so a coder's own later follow-ups (question gates, verify monitors, retries) inherit the **coder's** `1.0` (or explicit custom coder weight) instead of walking past the coder back to the planner's `0.25`.
     - In the `owner_key` fallback scan (when `parent_timestamp` was pruned from a `capacity_only` scan), ignore pre-boundary records if any `breaks_lineage_weight_inheritance` record exists in the owner group (or prefer the newest post-boundary record).
   - **`candidate.rs` (`build_candidate_decision`) & `snapshot.rs` (`candidate_record_with_effective_weight`):**
     - When `breaks_lineage_weight_inheritance(candidate)` is true and no reusable active claim exists (the normal post-gate case, since `settle_gate_turn` writes `done.json` before spawning the coder), `inherited_weight` is `None`, `effective_weight` is `requested_weight` (`1.0` default or explicit `coder_prompt` weight), and `explicit_weight_compatibility` is `"default"` (or `"authored"`). `accounting.rs` accurately reports `weight_source = "default"`.
     - **Defensive active-claim check:** If a live reusable claim *does* still exist for `owner_key` when a `"code"` candidate arrives and `requested_weight > claim.occupied_capacity`, do not silently reuse a lighter `0.25` claim for free and do not crash with `active-claim-weight-conflict`; wait/acquire against the delta or treat the claim as non-reusable for that role transition.
   - Add unit tests in `runner_capacity/tests/candidate.rs` and `tests/claims.rs` covering:
     - Released `0.25` planner -> `"code"` candidate -> `acquire_capacity` at `1.0` (`weight_source = "default"`).
     - Released `0.25` planner -> `"code"` (`1.0`, non-explicit) -> coder's question/monitor follow-up -> inherits `1.0` (never walks past `"code"` to `0.25`).
     - Released `2.0` planner -> `"code"` candidate -> `acquire_capacity` at `1.0` (works symmetrically for heavier planners too).
     - Released `0.25` planner -> `"feedback"` candidate -> still inherits `0.25`.
     - `"code"` candidate with explicit `%q(w=2)` in `coder_prompt` -> `acquire_capacity` at `2.0` (`"authored"`).

2. **`sase` (Python):**
   - Ratchet `sase-core-revision.txt` past the `sase-core` commit.
   - `src/sase/axe/run_agent_directive_metadata_build.py:370-376` (`_add_agent_session_metadata`): Skip copying `_parent_queue_weight` when `agent_session_attach_plan.agent_session_role == "code"`. (Keep `agent_meta["queue_weight"] = 1.0`, `queue_weight_explicit = False` unless the coder prompt authored `%q(w=...)`.)
   - `src/sase/axe/run_agent_helpers_artifacts.py:289-292` (`create_followup_artifacts`): Compute `resolved_role` before the weight-inheritance lines; when `resolved_role == "code"`, set `followup_meta["queue_weight"] = DEFAULT_QUEUE_WEIGHT` (`1.0`) and `followup_meta["queue_weight_explicit"] = False` instead of calling `inheritable_queue_weight(base_meta)`.
   - `src/sase/core/runner_slots/_admission_capacity_records.py:353-360` (`_synthetic_capacity_record` / `runner_slot_candidate_record`): Pass `agent_session_role` from `agent_meta` into the initial synthetic candidate too (not only via `enrich_candidate_from_records`) so even if a candidate isn't in the scan yet, Rust sees `agent_session_role == "code"`.
   - **Handling `%auto` in-process coder weight increase (`0.25 -> 1.0`):**
     - **Recommended:** In `run_agent_exec_plan.py` / `handle_accepted_plan`, when `not creation.should_handoff` (synchronous `%auto` approval of a tale) AND `coder_weight > current_planner_weight` (e.g., `1.0 > 0.25`), hand off to the coder via the detached staged-successor / post-turn path (closing the planner's `0.25` turn first so the coder passes through `wait_for_runner_slot` at `1.0`) rather than continuing in-process without admission.
     - **Acceptable simpler fallback (if `%auto` detaching is deferred):** Keep in-process continuation with `followup_meta["queue_weight"] = 1.0`. `claims.rs` immediately charges `max(0.25, 1.0) = 1.0` in `sase agent load` and blocks new arrivals until load drops; the only trade-off is a single `%auto` coder stepping from `0.25` to `1.0` without re-queuing if the machine was within `0.75` of `max_running_agents`. (Note: `#research_swarm(plan=true)` does not set `%auto` by default, so this only triggers when a user explicitly adds `%auto` or toggles `A`.)
   - Add integration tests in `tests/test_axe_run_agent_helpers_artifacts.py`, `tests/test_run_agent_directive_metadata.py`, and `tests/fakey/test_gate_capacity_plan_e2e.py` verifying a `w=0.25` planner -> plan gate -> coder runs at `1.0`, while a `w=0.25` planner -> feedback replanner keeps `0.25`.

3. **`sase-research-artifacts` (after `sase-core` + `sase` release):**
   - Delete `_plan_queue` in `src/sase_research_artifacts/xprompts/research_swarm.md:163-168` and change line 660 from `#_plan_queue` to `#_queue`.
   - Update `docs/macros.md:351-358, 416-420`, `tests/test_macro_loading.py:812`, and raise the `sase>=...` / `sase-core-rs>=...` floors in `pyproject.toml` so old `sase` installs cannot silently run coders at `0.25`.

#### Option 1C: Add `%q(w=0.25, inherit=false)` directive flag

- **Why reject:** Wrong granularity. Disabling inheritance on the planner breaks inheritance for **same-role** continuations (feedback rounds `--plan-0`, planning-phase question gates, and in-process retries), all of which *should* stay at `0.25`. It also adds permanent directive syntax to the parser, LSP, and docs for behavior that should be the default domain rule.

---

## Part 2: Removing `%wait:research.{@1}.final` from `.linker` when a companion runs

### Why this change is appealing (and why it surfaced on Dec 8)

In `research_swarm.md:343`, `.linker` currently declares:

```jinja2
%wait:research.{@1}.final {% if run_visual %}%wait:research.{@1}.image {% endif %}{% if audio %}%wait:research.{@1}.audio {% endif %}#_queue
```

Meanwhile, `.image` (line 331) and `.audio` (line 655) **both** already wait on `.final` (`%wait:research.{@1}.final #fork:research.{@1}.final`).

With commits `91865a9da9` and `4653a6811f` landing on Dec 7 (`sase-1wr`):

- `_single_agent_wait_target` (`src/sase/ace/tui/widgets/_agent_list_render_agent_status.py:199-222`) displays the waited target's name directly on the agent list row **only when `len(targets) == 1`**. When `.linker` waits on both `.final` and `.image`, `len(targets) == 2`, so the row collapses to an opaque count (`2 waiting`) instead of showing `research.<id>.image`.
- The new `WAITING ON` / `WAITED ON BY` jump rosters (`_agent_display_wait_roster.py`) list `.final` and `.image` on `.linker`, and list `.linker` as waiting directly on `.final`, obscuring the actual linear pipeline `.final -> .image -> .linker`.

### The critical hidden trap: `wait.artifacts` breaks if `%wait:.final` is naively removed

In SASE, `%wait:<name>` currently conflates **execution ordering** with **artifact context injection**:

- `resolve_wait_context(wait_names)` (`src/sase/axe/run_agent_refs.py:85-140`) only resolves the exact names in `wait_names`.
- `query_artifact_context` (`src/sase/core/artifact_context_query_facade.py:47-85`, Rust `crates/sase_core/src/artifact_file/context.rs:63-124`) matches only those exact producers' `agent_artifacts_dir`s.
- Neither `.image` nor `.audio` registers `research:<YYYYMM>/<name>/<name>__final.md`.
- `.linker` expands `#_report_records` (`for a in wait.artifacts if a.kind == "markdown" and a.label and a.label.startswith("research:")`, line 367), and Step 1 (lines 397–400) explicitly fails closed: *"find exactly one entry with `wait_name` `research.{@1}.final` ... If there is not exactly one such entry, stop and report the missing or ambiguous input instead of guessing."*

**Therefore, removing `%wait:research.{@1}.final` without replacing how `.linker` receives `.final`'s report will fail 100% of `image=true` / `diagrams=true` / `audio=true` swarms.**

### What ALREADY exists in SASE to replace that data channel

A deep check of the codebase reveals an already-shipped, mechanical channel that works on `sase>=0.18.0`:

1. **`sase artifact create` auto-records the `artifacts` output variable** (`src/sase/artifact_cli/create.py:84-89`, `src/sase/core/created_artifacts_variable.py:33-50`, shipped in `v0.18.0` via commit `69a4431521`): every `sase artifact create` call merges `{ref, label, kind, path, source_path}` into the producer agent's `artifacts` output variable — the exact five fields `#_report_records` prints.
2. **Multi-prompt launches already pass earlier segments in `SASE_AGENT_VAR_UPSTREAMS_JSON`** (`src/sase/agent/multi_prompt_launch_execution.py:214, 393, 514-536`):
   - `agent_name_keys.py` substitutes `{@1}` -> concrete `<id>` (e.g. `69`) before `launch_multi_prompt_agents` runs, so `.final`'s `%id:research.69.final` is a concrete static name (`extract_static_name_directive` returns `"research.69.final"`).
   - Because `.final` (segment 2) precedes `.linker` (segment 4), `.linker` receives `SASE_AGENT_VAR_UPSTREAMS_JSON` containing `{name: "research.69.final", agent_key: "research.69.final", artifacts_dir: <final's dir>}`.
   - `run_agent_lean_wait.py:562` preserves `os.environ` across lean-wait `execve`, so `SASE_AGENT_VAR_UPSTREAMS_JSON` survives waiting for `.image` / `.audio`.
   - `build_agent_output_variable_context` (`src/sase/agent/output_variable_context.py:147-156`) loads `.final`'s `artifacts` variable into `agents["research.69.final"].artifacts` **without needing `%wait:research.69.final`**.
3. **Transitive failure notices already work:** `src/sase/scripts/_chop_wait_checks_root_notice.py:1-25, 117-121` traces transitive wait chains and emits one root-blocker notice for a failed `.final` listing `Waiter: research.<id>.linker (via research.<id>.image)`.

### Three edge cases where `agents["research.<id>.final"].artifacts` alone is NOT enough

Relying *solely* on `SASE_AGENT_VAR_UPSTREAMS_JSON` introduces three real edge cases compared to `wait.artifacts`:

1. **Relaunching / rerunning `.linker`:** `SASE_AGENT_VAR_UPSTREAMS_JSON` is injected only by `multi_prompt_launch_execution.py` and is **not persisted in `agent_meta.json`**; manually relaunching `.linker` from the TUI starts with an empty `upstreams_json`.
2. **Rerunning / out-of-process retrying / hijack-recovering `.final`:** `SASE_AGENT_VAR_UPSTREAMS_JSON` hardcodes `.final`'s **launch-time `artifacts_dir`**. If `.final` crashes and is rerun or recovered into a new `artifacts_dir` (and `.image` succeeds against the new `.final`), `.linker`'s `upstreams_json` still points at `.final`'s dead initial directory.
3. **Best-effort write:** `_record_artifacts_output_variable` (`create.py:105`) is explicitly best-effort (warns on stderr rather than failing `sase artifact create`), whereas the artifact index is authoritative.

All three are cleanly closed by **either (or both)**:

- **In `research_swarm.md` Step 1 (works immediately on `sase>=0.18.0`):** Render `.final`'s report from `agents.get("research.{@1}.final", {}).get("artifacts", [])` at launch time, and instruct `.linker` that if no `.final` report record appears above (rerun/relaunch/recovery case), it runs:
  `sase artifact list --agent research.{@1}.final --kind markdown --explicit --json`
  and selects the newest `research:<YYYYMM>/<name>/<name>__final.md` entry (still failing closed if zero match).
- **Optional hardening in `sase` (recommended alongside Part 1):** In `output_variable_context.py`, when an `upstreams_json` entry's `artifacts_dir` has no successful `done.json` (or no variables), fall back to `resolve_resume_agent_name(upstream["name"])`; and persist `agent_var_upstreams` into `agent_meta.json` (or `preserved_agent_metadata`) so relaunches keep `agents[...]` intact across all swarms.

### Comparing all approaches for Part 2

| Approach | Removes redundant `%wait:.final`? | Works on `sase>=0.18.0`? | Survives `.final` rerun & `.linker` relaunch? | Critique |
|---|---|---|---|---|
| **2A: Keep `%wait:.final`; add TUI transitive-wait display reduction** | No (raw prompt still redundant) | Needs new `sase` TUI code | Yes (`wait.artifacts`) | Useful general TUI feature for arbitrary DAGs, but does not literally fulfill Requirement 2 and leaves redundant edges in prompts and `wait_for`. |
| **2B: Make `wait.artifacts` transitive in `sase`** | Yes | Needs new `sase` code | Yes | **Dangerous.** Walking `.image -> .final -> .cdx/.cld/...` would flood `.linker` (and `.image`'s `#research/diagrams`) with researcher drafts, violating exact-producer semantics and `decisions:corpus-before-mechanism`. |
| **2C (Recommended): Drop `%wait:.final` when `run_visual or audio`; read `agents["research.{@1}.final"].artifacts` + `sase artifact list --agent` fallback (+ optional `sase` upstream-refresh hardening)** | **Yes** | **Yes** (plugin part works today; `sase` hardening is additive) | **Yes** (via fallback + optional `sase` hardening) | Honest DAG, immediate single-target TUI wait badge (`WAITING · research.<id>.image` or `.audio`), zero extra LLM calls on the happy path, zero changes to `#research/image` or `#research/audio`. |
| **2D: Have `.image` / `.audio` forward `.final`'s ref via `sase var set`** | Yes | Yes | Fragile | Adds LLM tool-call burden and failure modes to `@image` / `@audio` models and couples standalone `#research/image` / `#research/audio` macros to swarm plumbing. |

### Critique of Requirement 2

**Verdict: Good idea once paired with the data-channel fix — and worth extending symmetrically to `audio=true`.**

- Removing the transitive edge makes the swarm DAG strictly faithful to execution order and immediately gives `.linker` the clean single-target TUI wait presentation (`WAITING · research.<id>.image` for `image=true` or `diagrams=true`; `WAITING · research.<id>.audio` for `audio=true` alone).
- **One minor residual edge case to note:** If a user manually force-runs or edits `.image` to remove its `%wait:.final` while `.final` is still running, `.linker` no longer independently gates on `.final`. In practice `.image` also uses `#fork:research.{@1}.final`, which cannot even resolve until `.final` completes, making this risk negligible.
- **Keep `%wait:research.{@1}.final` only when bare `linker=true`** (`not run_visual and not audio`), where no companion sits between `.final` and `.linker`.

---

## Explicit requirement adjustments called out

| # | Original requirement | Recommended adjustment | Justification |
|---|---|---|---|
| **A1** | "Make sure that coder agent does not inherit weight from planner agent (this may already be the case, or we may need to add generalized support for this)" | Implement the boundary in **both `sase-core` (`runner_capacity`) and `sase` (Python)** keyed on `agent_session_role == "code"`, stopping ancestor weight walks at `"code"` too. | Code audit proved coder **does** inherit `0.25` today, and Rust's `inherited_lineage_weight` + `lineage_record_weight_inner` re-impose `0.25` (including onto coder follow-ups!) if only Python is changed. Satisfies `decisions:rust-core-required` with no wire schema bump. |
| **A2** | *(Implicit in Part 1)* | Address the **`%auto` synchronous tale-approval path** explicitly (recommended: detach/re-gate through `wait_for_runner_slot` whenever `coder_weight > planner_weight`; minimum: reset `followup_meta` weight to `1.0` and document bounded overshoot). | Today `%auto` continues in-process without re-entering `wait_for_runner_slot`, which would step from `0.25` to `1.0` without capacity admission. |
| **A3** | "Stop making the `.linker` agent wait for the `.final` agent when an image agent is run (waiting for `.image` is enough)!" | Generalize the condition from `image=true` to **`run_visual or audio`** (covering `image=true`, `diagrams=true`, and `audio=true`), keeping `%wait:.final` only for bare `linker=true`. | Both `diagrams=true` (runs `.image`) and `audio=true` (runs `.audio` with `%wait:research.{@1}.final`) have the exact same transitive edge (`final -> companion -> linker`). |
| **A4** | *(Not mentioned in task)* | Replace `.linker`'s `#_report_records` data source with **`agents["research.{@1}.final"].artifacts`** whenever `run_visual or audio`, plus a fail-closed `sase artifact list --agent research.{@1}.final --kind markdown --explicit --json` fallback in Step 1 (and optional `sase` hardening for `SASE_AGENT_VAR_UPSTREAMS_JSON`). | Without this, removing `%wait:research.{@1}.final` empties `wait.artifacts` and immediately breaks `.linker` on every companion run; the fallback covers reruns and relaunches. |

---

## Recommended solution and rollout plan

### Execution order (load-bearing)

Because `sase-research-artifacts` is an independently packaged plugin, **never switch `.plan` to `#_queue` until `sase-core` and `sase` ship the coder non-inheritance fix** — otherwise live coders will run at `0.25`. (Part 2 in `sase-research-artifacts` has no new `sase` runtime prerequisite and can ship either together with Part 1 or ahead of it.)

#### Phase 1 — `sase-core`: `"code"` role weight-inheritance boundary

1. In `crates/sase_core/src/runner_capacity/claims.rs`:
   - Add `breaks_lineage_weight_inheritance(record)` (`record.agent_session_role.as_deref() == Some("code")`).
   - Return `Ok(None)` from `inherited_lineage_weight` when `breaks_lineage_weight_inheritance(record)` is true.
   - Stop `lineage_record_weight_inner` when encountering a `breaks_lineage_weight_inheritance` ancestor and return `effective_weight(ancestor)`.
   - Guard the `owner_key` fallback loop so pre-boundary planner weights cannot override a post-boundary coder weight.
2. In `crates/sase_core/src/runner_capacity/candidate.rs` and `snapshot.rs`:
   - Ensure `"code"` candidates with no explicit weight evaluate with `effective_weight = DEFAULT_QUEUE_WEIGHT` (`1.0`), `inherited_weight = None`, and `explicit_weight_compatibility = "default"`, and handle any defensive active-claim weight mismatch cleanly.
3. Add Rust unit tests covering released `0.25` and `2.0` planners -> `"code"` (`1.0`), `"feedback"` (keeps planner weight), `"code"` -> monitor/question follow-up (keeps `1.0`), and explicit custom coder weight (`%q(w=2)`).
4. Release `sase-core` (no wire schema bump needed).

#### Phase 2 — `sase`: Python metadata boundary, `%auto` weight-increase handling, and upstream hardening

1. Ratchet `sase-core-revision.txt` past Phase 1's commit.
2. Update `src/sase/axe/run_agent_directive_metadata_build.py` (`_add_agent_session_metadata`) to skip `_parent_queue_weight` when `agent_session_attach_plan.agent_session_role == "code"`.
3. Update `src/sase/axe/run_agent_helpers_artifacts.py` (`create_followup_artifacts`) to resolve `resolved_role` first and write default `(1.0, False)` instead of inheriting `base_meta`'s weight when `resolved_role == "code"`.
4. Forward `agent_session_role` in `runner_slot_candidate_record` (`_admission_capacity_records.py` / `run_agent_wait_slots.py`) so the synthetic candidate always carries the role.
5. For `%auto` synchronous tale approvals where `coder_weight > planner_weight`, hand off via detached staged-successor / post-turn admission so the `1.0` coder passes through `wait_for_runner_slot` rather than overcommitting in-process.
6. *(Recommended companion hardening)* In `src/sase/agent/output_variable_context.py`, fall back to `resolve_resume_agent_name(upstream["name"])` if an `upstreams_json` entry's `artifacts_dir` did not finish successfully, and preserve `agent_var_upstreams` across relaunches.
7. Add Python unit + fakey E2E tests (`test_axe_run_agent_helpers_artifacts.py`, `test_run_agent_directive_metadata.py`, `tests/fakey/test_gate_capacity_plan_e2e.py`) and release `sase`.

#### Phase 3 — `sase-research-artifacts`: update `#research_swarm`

1. **Part 1 (`.plan` weight):**
   - Delete `_plan_queue` from `src/sase_research_artifacts/xprompts/research_swarm.md:163-168` and update `.plan` (line 660) to `#_queue`.
   - Bump `sase>=...` and `sase-core-rs>=...` floors in `pyproject.toml` to the releases containing Phases 1–2.
2. **Part 2 (`.linker` wait & report handoff):**
   - Change line 343 of `research_swarm.md` to:
     `{% if not run_visual and not audio %}%wait:research.{@1}.final {% endif %}{% if run_visual %}%wait:research.{@1}.image {% endif %}{% if audio %}%wait:research.{@1}.audio {% endif %}#_queue`
   - In `.linker`'s `"The lead researcher's registered report:"` block (lines 365–367):
     - When `not run_visual and not audio`: keep `#_report_records` (`wait.artifacts`).
     - When `run_visual or audio`: render `.final`'s report from `agents`:
       ```jinja2
       {% raw %}{% if agents is defined %}{% for a in agents.get({% endraw %}"research.{@1}.final"{% raw %}, {}).get("artifacts", []) if a.kind == "markdown" and a.label and a.label.startswith("research:") %}
       - agent={% endraw %}research.{@1}.final{% raw %} label={{ a.label }} source_path={{ a.source_path }} path={{ a.path }} ref={{ a.ref }}
       {% endfor %}{% endif %}{% endraw %}
       ```
   - Update `.linker` Step 1 (lines 397–405) to match the rendered `.final` entry (whether via `wait_name` or `agent`) and add the rerun/relaunch fallback: if no `.final` report record is listed above, run `sase artifact list --agent research.{@1}.final --kind markdown --explicit --json` and take the newest `research:<YYYYMM>/<name>/<name>__final.md` entry (still stopping if zero match).
3. Update `docs/macros.md` (`.plan` queue weight and `.linker` wait/discovery documentation) and `tests/test_macro_loading.py` (update `_plan_queue` assertions, linker wait assertions across `linker=true` / `image=true` / `diagrams=true` / `audio=true` / `image=true,audio=true`, and add a launch-time render test verifying `.linker` renders `.final`'s report from `agents["research.m.final"].artifacts` without `.final` in `wait.artifacts`).

---

## Open questions (with recommended defaults)

1. **On `%auto` synchronous tale approval from a lighter planner (`0.25 -> 1.0`), should Phase 2 detach/re-gate the coder through `wait_for_runner_slot` now, or accept bounded in-process overshoot while fixing accounting?**
   - *Recommended default:* Detach/re-gate whenever `coder_weight > planner_weight` (guarantees `max_running_agents` is never exceeded and keeps `%auto` admission semantics identical to human-approved gates).
2. **Should `.linker` also drop `%wait:research.{@1}.final` when `audio=true` alone (without `image`/`diagrams`), or only when `run_visual` is true?**
   - *Recommended default:* Drop it whenever `run_visual or audio` — identical transitive graph and identical TUI single-target benefit for `audio=true`.
3. **Should Phase 2 include persisting/refreshing `SASE_AGENT_VAR_UPSTREAMS_JSON` on rerun/relaunch, or rely solely on the `sase artifact list --agent` prompt fallback in `.linker`?**
   - *Recommended default:* Do both — the prompt fallback makes `sase-research-artifacts` immediately resilient on `sase>=0.18.0`, while `sase`-side upstream refresh fixes `agents[...]` across all swarms on rerun/recovery.
