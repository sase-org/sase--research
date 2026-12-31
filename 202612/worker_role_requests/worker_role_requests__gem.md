# Better Agent Roles: Architecture, Critique, and Agents-Tab UX Design

> **Task:** `sase-29t` ("Better Agent Roles")
> **Researcher:** `gem`
> **Codebase verified at:** `sase` `fe07150ea6` (with linked `sase-core`, `sase-research-artifacts`, `sase-bob`, `chezmoi`, and external projects `bob-cli` and `dev`)
> **Prior research & governing context:** `research:202612/generic_agent_roles.md` (`sase-28c`), `research:202612/auto_directive_roles_and_remaining_work.md` (`sase-29b`), `plan:202612/role_queue_weights.md` (`sase-286.1`), open bug `sase-11g`, and ADRs `decisions:handoffs-end-through-host-completion`, `decisions:single-turn-agents`, `decisions:gates-never-block`, `decisions:host-owned-completion`, `decisions:rust-core-required`, `decisions:guarded-recipes`, `decisions:hold-pull-fail-open`, `decisions:helpers-return-roots-declare`.

---

## Executive Summary & Verdict

**Yes — this is a strong, high-leverage design direction, and it fixes three real gaps left immediately after `sase-286.1`:**

1. **Global 4x role weights over-charge lightweight projects.** Putting `queue.role_weights: { coder: 4, epic_phase: 4, epic_land: 4 }` in `~/.config/sase/sase.yml` forces note-taking and lightweight projects (`gtd`, `body`, `cash`, `love`, `job`, `fleet`, etc.) to claim 4 units even though only heavy build/test repositories (`sase`, `bob-cli`, `dev`) actually consume 4x host resources.
2. **Planners and researchers lack a safe escape hatch for heavy commands.** Right now, a planner reproducing a test failure or a researcher running a benchmark silently executes heavy work while charged only `1` unit (causing silent 4x oversubscription) — or avoids verification altogether.
3. **Hard-coded role names duplicate the same heavy profile.** `coder`, `epic_phase`, and `epic_land` all share the same heavy resource footprint, yet must be configured three separate times for weights — and would have to be configured three more times for capacities.

**However, implementing the brief literally without architectural adjustments will hit five serious traps** (verified directly in the codebase):

1. **Config precedence is currently inverted** (`src/sase/config/loading.py`): project-local `sase/sase.yml` merges *last* (overriding `user` and `sase_<machine>.yml`), AND `sase tui` + the service host disable local config altogether (`set_include_local_config(False)`).
2. **Flat roles break your 1-line config goal:** without single-parent role inheritance (`extends`), setting `worker.capacity: 0.75x` in user config and `worker.weight: 4` in `sase`/`bob-cli`/`dev` will not automatically govern `coder`, `epic_phase`, and `epic_land` — while deleting those sub-role names would break `autonomy.roles` (`epic_phase` vs `epic_land`).
3. **Sub-unity multiplier lifts bypass `Ctrl+R` throttling** (`crates/sase_core/src/queue_directive.rs:199-203`): `lift_authored_budget(0.75 * global_limit, weight)` currently lifts above `global_limit` when `weight > global_limit`, meaning a `worker` with `0.75x` and `weight: 4` would still start when you throttle a machine to `max_running_agents = 2`!
4. **Naive immediate in-place grants enable queue-jumping** (at `occupied = 21/32` with `0.75x = 24`, a running weight-1 planner upgrades `21 - 1 + 4 = 24 <= 24` right in front of a weight-4 coder that has been queued for 30 minutes at `21 + 4 = 25 > 24`).
5. **Instruction-only compliance plateaus (~90%)** (`decisions:guarded-recipes`), and vague prose causes both silent under-requesting on real builds and defensive over-requesting on trivial checks.

**Recommended Solution in One Paragraph:**
Introduce a first-class, inheritable **`roles:`** policy table in `sase-core` (with single-parent `extends`, `default < plugin < project < user < machine overlay < user per-project` precedence, and project-targeted config loading across TUI/CLI/runtime). Make **`worker`** the canonical heavy base role (`coder`, `epic_phase`, `epic_land` extend `worker`; `planner`, `researcher` extend `default`), so your user config is literally one key (`roles.worker.capacity: 0.75x`) and each heavy project is one key (`roles.worker.weight: 4`). Add a single-command **check-or-stage** upgrade primitive **`sase role request worker -r "<why>"`** (plus zero-cost `sase role release` and a `/sase_role` skill) backed by an atomic Rust admission predicate under `runner_slots.lock`: if capacity fits *and* no same/higher-priority waiter is unfairly jumped, upgrade the turn in-place (`1 -> 4`, zero new turn, live TUI update); otherwise automatically stage a `fresh: false` (`#fork`) pipe handoff (`<name>--worker`) that finishes via `/sase_final`, releases the 1-unit claim, and queues cleanly under `0.75x` until admitted. Backstop prompt instructions with optional `requires_role: worker` guards on project `tools:` entries (`just check`, `just test`, etc.), and surface the entire lifecycle on the Agents tab using a restrained teal `↑worker` vocabulary across list rows, the 2-row sticky header, the expanded `Role:`/`Queue:`/`Turns:`/`Timestamps:` fields, inline Reply dividers, the `QUEUE` ladder, and `sase agent load`.

---

## 1. Critique & Justified Adjustments to the Requirements

Before detailing the architecture, here is a candid critique of the brief and six concrete requirement adjustments justified by the existing codebase and ADRs.

### 1.1 What the Brief Gets Completely Right

- **Immediate in-place grant vs. turn-ending queue split.** This is an unusually thoughtful requirement. Because SASE agents are strictly single-turn (`decisions:single-turn-agents`), forcing a turn boundary when the machine has plenty of headroom would waste 30k–100k tokens re-hydrating context and break agent momentum. Conversely, blocking inside a tool call when the machine is full would hold a process, workspace claim, and `1` capacity unit indefinitely (risking deadlock and violating `decisions:gates-never-block`). The dual fast-path / staged-handoff split gives the best of both worlds.
- **Automatic grants without human gates.** Heavy-command capacity is a host-resource scheduling concern, not a judgment call. Keeping grants fully automatic avoids human alert fatigue and Telegram spam while still giving Bryan full visibility and override power (`w` Wait modal, `Ctrl+R` cap override, `k` kill) on the Agents tab.
- **Separating project resource weight from user capacity headroom.** Weight (`4` vs `1`) is a property of *what the repository's build/test toolchain costs*, so it naturally lives in `<project>/sase/sase.yml`. Capacity headroom (`0.75x`) is a property of *how aggressively the machine owner wants workers to share the host with planners/researchers*, so it naturally lives in `~/.config/sase/sase.yml` (or per-machine overlays).
- **Keeping roles abstract enough to grow without overbuilding.** Prior research (`research:202612/generic_agent_roles.md`) documented the July 6–16, 2026 `sase-5g` experiment, where YAML-defined session roles tried to own prompts, model routing, and plan-to-code transitions and were deleted after 10 days (~4,700 lines removed). Keeping roles strictly as **named policy profiles** (scheduling + governance attributes) — never prompt templates or workflow state machines — preserves abstraction without repeating `sase-5g`.

### 1.2 Six Justified Adjustments to the Requirements

| # | Original Requirement | Justified Adjustment | Why It Is Necessary |
| :-: | --- | --- | --- |
| **A1** | Name the heavy role `"worker"` and configure weight/capacity per role | **Add single-parent `extends` inheritance** (`coder`, `epic_phase`, `epic_land` extend `worker`; `planner`, `researcher` extend `default`) | Without `extends`, setting `worker.capacity: 0.75x` in user config and `worker.weight: 4` in `sase`/`bob-cli`/`dev` would either miss `coder`/`epic_phase`/`epic_land` or force deleting them and breaking `autonomy.roles` (`epic_phase` vs `epic_land`). |
| **A2** | Project configures default role capacity/weight; user config overrides it | **Invert merge precedence specifically for `roles:`** (`default < plugin < project < user < overlay < user projects.<name>.roles`), enforce **tighten-only** for `autonomy`, cap project-authored `capacity <= 1.0x`, and **load target-project config explicitly** in TUI/CLI/service paths | SASE's generic `merge_config_sources` puts `local` *after* `user` and `overlay` (`src/sase/config/loading.py:397-427`), and `sase tui` + service host call `set_include_local_config(False)` (`ace_handler.py:272`, `host_lifecycle.py:32`). Without both fixes, user config would be clobbered by project config and TUI approval modals would show the wrong project defaults (`generic_agent_roles.md` Blocker 3). |
| **A3** | Instruct planners/researchers to request `worker` if they need heavy commands | **Backstop instructions with structural `requires_role: worker` guards on project `tools:` entries** (refusing with exit 2 and the exact `sase role request worker` command), plus crisp thresholds for ad-hoc commands | `decisions:guarded-recipes` showed instruction-only compliance plateaus near ~90%, while vague instructions trigger defensive upfront requests that waste 4x capacity during read-only planning. |
| **A4** | Grant immediately when requested capacity is available | **Add a Rust FIFO-fairness predicate** on immediate grants AND **cap sub-unity (`<= 1.0x`) multiplier lifts at `global_limit`** in `sase-core` | Without fairness checking, running weight-1 planners jump ahead of long-queued weight-4 coders at `occupied = 21/32`. Without capping `<= 1.0x` lifts at `global_limit`, `worker.capacity: 0.75x` with `weight: 4` bypasses `Ctrl+R` throttling to `max_running_agents = 2` (`queue_directive.rs:199-203`). |
| **A5** | End turn and queue next turn when not immediately granted | **Make `sase role request` a single "check-or-stage" command** that auto-stages a `fresh: false` (`#fork`) pipe (`--worker`) on miss (agent writes findings + next steps in its final response before `/sase_final`), **add optional zero-cost `sase role release`**, and **scope ad-hoc `worker` upgrades so prose-only plan feedback rounds don't stay stuck at weight 4** | Avoids wasting tokens writing a handoff prompt on the ~80% immediate-grant fast path, guarantees lossless context on the slow path, complies strictly with `decisions:handoffs-end-through-host-completion` and `decisions:helpers-return-roots-declare`, and lets planners/researchers return 3 units once a brief test finishes. |
| **A6** | Role configures both `capacity` and `weight` | **Generalize `resolve_turn_queue_weight` into `resolve_turn_role_policy`** (`role`, `weight`, `capacity`, `priority`) and persist/carry role capacity across continuations (`admit_inprocess_successor`, gates, monitors, pipes), while preserving explicit human `%q(capacity=...)` overrides (e.g. `%q:1`, `%q:1.5x`) | Today `admit_inprocess_successor` (`run_agent_successor_admission.py:90-98`) reads capacity only from the successor's prompt, and `sase-11g` notes capacity does not carry across continuations. Without this, a coder or upgraded worker loses `0.75x` after any question gate or `-w 0` monitor — and an urgent `%q:1.5x` or run-alone `%q:1` human launch would be silently downgraded to `0.75x`. |

---

## 2. Role Domain Model & Configuration Architecture

### 2.1 The Unified `roles:` Schema (Abstract, Composable, Non-Bloated)

Following the lesson of `sase-5g` (roles must **not** bundle prompts, model selection, or workflow orchestration), a role is strictly a **named runtime policy profile** stored under top-level `roles:`.

```yaml
# src/sase/default_config.yml (shipped defaults)
roles:
  # Implicit base role for turns with no declared or lifecycle role.
  default:
    description: "Standard lightweight agent turn (reading, exploration, coordination)."
    weight: 1
    capacity: null        # null => use machine's effective max_running_agents (1.0x)
    priority: null        # null => default queue priority (10)
    autonomy: null        # null => prompt %auto or manual

  planner:
    extends: default
    description: "Planning turns (#plan, large/xlarge epic phases, #research/plan)."

  researcher:
    extends: default
    description: "Research investigation and synthesis turns (#research, #research_swarm)."

  worker:
    extends: default
    description: "Heavy execution turns (builds, test suites, compilation, code edits)."
    weight: 1             # Safe lightweight global default; heavy repos override to 4
    capacity: null        # User config overrides (e.g. 0.75x)

  coder:
    extends: worker
    description: "Implementation coder turns launched from approved plans."

  epic_phase:
    extends: worker
    description: "Direct-implementing epic phase turns (small/medium phases)."
    autonomy: standard

  epic_land:
    extends: worker
    description: "Epic landing and integration turns."
    autonomy: standard
```

#### Your Exact Target Configuration (Zero Repetition!)

With `extends` inheritance and inverted `roles:` layer precedence, your entire target setup across all machines and projects collapses to **one-line declarations**:

```yaml
# ~/.config/sase/sase.yml (chezmoi user config — replaces queue.role_weights)
roles:
  worker:
    capacity: 0.75x
```

```yaml
# sase/sase.yml, bob-cli/sase/sase.yml, and dev/sase/sase.yml (project configs)
roles:
  worker:
    weight: 4
```

**Optional user per-project escape hatch** (for third-party repos you don't own, or machine-specific overrides in `sase_hypnos.yml`):

```yaml
# Optional in ~/.config/sase/sase.yml (user-only `projects:` section)
projects:
  third-party-rust-repo:
    repo: gh:org/heavy-crate
    roles:
      worker:
        weight: 4
```

#### What Your Three Machines Actually Run Under This Config

Let's verify the exact math on `athena` (`max_running_agents: 32`), `apollo` (`20`), and `hypnos` (`4`) across heavy projects (`sase`, `bob-cli`, `dev`: `worker.weight = 4`) and lightweight projects (`gtd`, `body`, `cash`, `love`, `job`, `fleet`, `actstat`, `roost`, `snipstop`, `sase-spotify`: `worker.weight = 1`):

| Machine (`limit`) | Heavy project `worker`/`coder`/`epic_phase`/`epic_land` (`w=4`, `cap=0.75x`) | Lightweight project `worker`/`coder` (`w=1`, `cap=0.75x`) | `planner` / `researcher` / `default` (`w=1`, `cap=1.0x`) | Reserved headroom for planners/researchers when workers saturate |
| --- | --- | --- | --- | --- |
| **`athena` (32)** | Budget `0.75 × 32 = 24` → **6 concurrent workers** (`24/32` units) | Budget `24` → **24 concurrent** (`24/32` units) | Budget `32` → up to **32 concurrent** | **8 units** (up to 8 planners/researchers start immediately even when 6 heavy workers are running!) |
| **`apollo` (20)** | Budget `0.75 × 20 = 15` → **3 concurrent workers** (`12/20` units; 4th needs `16 > 15`) | Budget `15` → **15 concurrent** (`15/20` units) | Budget `20` → up to **20 concurrent** | **8 units** when 3 heavy workers run (`12/20`), or **5 units** at `15/20` |
| **`hypnos` (4)** | `0.75 × 4 = 3` → lifted to `min(weight=4, limit=4) = 4` → **1 worker alone** | Budget `3` → **3 concurrent** (`3/4` units) | Budget `4` → **4 concurrent** | 1 worker runs alone; **1 unit** stays free during lightweight workers |
| **Any host throttled via `Ctrl+R` to `2`** | `0.75 × 2 = 1.5` → capped lift `min(4, 2) = 2 < 4` → **`weight-exceeds-limit` (blocked)** | Budget `1.5` → **1 concurrent** (`1/2`) | Budget `2` → **2 concurrent** | **Throttle is honored!** No heavy worker starts while cap is `2` |

Notice how cleanly `apollo` and `athena` behave: previously on `athena`, 8 coders could fill `32/32` units and stall every planner and research swarm behind long build turns. With `worker.capacity: 0.75x`, heavy workers cap at `24/32` (6 heavy workers) and **always leave 8 units of fast-lane capacity open for planners, researchers, and interactive tasks**.

### 2.2 Fixing Config Layer Precedence & Project-Scoped Resolution

This is the single most important config design detail. Today `src/sase/config/loading.py` merges layers in this order:

```text
default  →  plugin  →  user (sase.yml)  →  overlay (sase_<host>.yml)  →  local (<project>/sase/sase.yml)
```

For `roles:`, **project config must act as project defaults below user and machine overrides**, with field-level merging so user config can override `capacity` without wiping project `weight`:

```text
1. default_config.yml              (bundled built-in roles & defaults)
2. plugin default_config.yml       (plugin-contributed roles, e.g. sase-research-artifacts)
3. project local (<proj>/sase/sase.yml)  [project defaults; cannot exceed 1.0x capacity; tighten-only autonomy]
4. user (~/.config/sase/sase.yml)        [user-wide overrides, e.g. worker.capacity: 0.75x]
5. machine overlay (sase_<host>.yml)     [host-specific overrides, e.g. hypnos tuning]
6. user projects.<name>.roles            [optional per-project user override for specific repos]
```

**Why this belongs in `sase-core` (`resolve_role_catalog`):**
Just as `src/sase/config/loading.py:_with_rust_normalized_axe` already passes raw `layer_inputs` to Rust (`axe_config_compose`) so `sase-core` computes the canonical `axe` subtree with domain-specific rules, `merge_config_sources` should pass `layer_inputs` (plus project name) to a new Rust composer **`roles_config_compose`**!

Key properties enforced deterministically in `sase-core`:
- **Field-by-field merge across layers, then `extends` resolution:** First merge each role's explicit fields across layers (`default < plugin < project < user < overlay < user_project`), ignoring `null`/omitted fields when a lower layer didn't intend to clear (use explicit `inherit` or `null` semantics: `capacity: null` in `user` resets a project capacity back to machine default `1.0x`, while *omitting* `weight` in `user` leaves the project's `weight: 4` intact!). *Crucial:* distinguish **omitted key** (preserve lower layer) from **explicit `null`** (explicitly clear to unset/default).
- **Acyclic `extends` resolution:** Detect cycles (`a -> b -> a`) and unknown parents at config-load / `sase doctor` time with clear diagnostics naming the layer.
- **Safety invariants on untrusted/cloned project configs:**
  - `roles:` contains no executable commands, so it does not require `local_config_command_trust` approval.
  - **Capacity ceiling:** A project layer (`local`) may only tighten capacity (`<= 1.0x` or `<= effective_limit` as a conservative cap), never set `capacity: 5x` to over-commit the user's host (warn in `sase doctor` and clamp to `1.0x` unless set in user/overlay).
  - **Autonomy tighten-only:** Following `research:202612/auto_directive_roles_and_remaining_work.md`, a project layer may only *narrow* an `autonomy` profile relative to user/overlay (`standard -> tale/epic -> manual`), never widen `manual` into `standard`.
- **Target-project loading everywhere (`load_merged_config_for_local_path`):**
  Every surface that resolves a role for a project must pass that project's `sase/sase.yml` path (never rely on process `cwd` or global `load_merged_config()` when `include_local_config` is `False`):
  - Agent launch (`build_agent_meta`) — uses the launch target project's config;
  - `sase role request` / `sase role release` — uses the current turn's owning project from `agent_meta.json` / workspace root (works even if the agent `cd`'d into `/tmp` or a linked repo like `sase-core`!);
  - TUI `ApproveOptionsModal` (`approval_weight.py`) — uses the plan's target project (fixes `generic_agent_roles.md` Blocker 3);
  - `sase bead work` (`work_queue_capacity.py`) — uses the bead's project;
  - `sase role list -p <project>` / `sase role show <role> -p <project>` — lets Bryan verify effective config and layer provenance for any project from anywhere.

### 2.3 Backward Compatibility & Deprecation Path

- `queue.role_weights.{coder,epic_phase,epic_land}`: normalize in `config/layers.py` into `roles.<name>.weight` during layer normalization (same pattern as `DEPRECATED_TOP_LEVEL_KEYS`), surface a non-fatal migration hint in `sase config layers` and `sase doctor`, and update `chezmoi/home/dot_config/sase/sase.yml` to the new `roles:` block.
- `autonomy.roles.{epic_phase,epic_land}`: keep working seamlessly as a compatibility alias into `roles.<name>.autonomy` (with `sase autonomy list` reading the resolved role catalog so both commands always agree!).
- `with_coder_weight(prompt)` in `src/sase/chops/sdk.py` (used by `refresh_docs`, `toobig_split`): simplify to prefix `%role:worker` (or `%role:coder`) so scheduled job agents dynamically inherit project weight + user capacity rather than freezing a numeric `%queue(weight=4)` at chop-proposal time!

### 2.4 Future Extensibility: What Roles Should (and Should Not) Become

Bryan's note asks that roles be abstract enough to support future uses. Designing `RoleSpecWire` cleanly in `sase-core` now makes future extensions purely additive without schema churn:

- **Belongs in `roles.<name>` (policy & resource envelope):**
  - *Now:* `extends`, `description`, `weight`, `capacity`, `priority`, `autonomy` (compat-bridged).
  - *Easy future additions:* `upgradeable_to` / `allow_request` (bool, default `true`, so a company could mark sensitive roles non-self-requestable), `tool_admission` (role-specific tool concurrency / caps), `scope_limits` (systemd memory/CPU quota hints for `agent_scope`), `max_runtime`, `default_finalizers`, or `read_only` / capability guardrails.
- **Does NOT belong in `roles.<name>` (learned from `sase-5g`):**
  - Prompt bodies or system-prompt prose → stays in **macros** and **SASE memory/skills**.
  - Model selection → stays in **size aliases** (`@small`/`@medium`/`@large`/`@xlarge`) and plan frontmatter.
  - Approval / plan-to-code lifecycle graphs → stays in **plan tiers** (`tale`/`epic`/`legend`).

---

## 3. How Every Turn Acquires Its Role (and How Precedence Works)

### 3.1 Four Clean Role-Assignment Sources

1. **Host-assigned lifecycle roles:**
   - Plan coder (`--code`) → `coder`
   - Direct-implementing epic phase (`small`/`medium`) → `epic_phase`
   - Planning-first epic phase (`large`/`xlarge`) → `planner`
   - Epic lander (`.land`) → `epic_land`
   - Unspecified turn → `default`
2. **Macro frontmatter `role:` field** (validated in `sase-core`'s `frontmatter_field_schema` + macro LSP, and supported in YAML `macros:` entries):
   - `#plan` (`default_config.yml`) → `role: planner`
   - `#research`, `#research_swarm` segments (`sase-research-artifacts`) → `role: researcher`
   - `#research/plan` (`sase-research-artifacts`) → `role: planner`
   - Any user/company/project custom macro → `role: <custom_role>`
   - *Conflict rule:* If a prompt invokes two macros declaring *different* roles (and neither extends the other), fail fast at prompt validation with an actionable error telling the caller to pass `%role:<name>` to disambiguate. (Note: `bd/work_phase_bead` leaves `role:` unset because the host already distinguishes direct phases `epic_phase` from large phases that compose `#plan` → `planner`.)
3. **Explicit prompt directive `%role:<name>`** (no 1-letter alias because `%r` is already `%repeat:<k>`):
   - Overrides any macro-declared role for that launch segment.
   - Useful for human one-offs (`+sase %role:worker Run the full benchmark suite`), custom macros, and chops (`sase_chop_refresh_docs` emitting `%role:worker`).
   - Unknown role names fail fast at launch validation (preventing silent typos).
4. **Runtime role upgrade / release (`sase role request <role>`, `sase role release`):**
   - Explicitly transitions a live turn (or stages a successor turn) into a requested role.

### 3.2 Unified Scheduling Precedence in `sase-core` (`resolve_turn_role_policy`)

Generalize `crates/sase_core/src/runner_capacity/role_weight.rs` (`resolve_turn_queue_weight`) into **`resolve_turn_role_policy`** so `weight`, `capacity`, and `priority` follow one deterministic Rust rule across CLI, TUI, gateway, and runner admission:

| Precedence | `weight` | `capacity` (integer or `<M>x`) | `priority` |
| :-: | --- | --- | --- |
| **1 (Highest)** | Approval-panel Weight override | Approval-panel Capacity override | Approval-panel Priority override |
| **2** | Turn's own prompt `%q(w=...)` | Turn's own prompt `%q(capacity=...)` | Turn's own prompt `%q(p=...)` |
| **3** | **Role config** (`roles.<role>.weight`) when entering/starting a role | **Predecessor explicit human `%q(capacity=...)`** if present (preserves `%q:1` run-alone and `%q:1.5x` urgent overrides!), else **Role config** (`roles.<role>.capacity`) | **Predecessor explicit human `%q(p=...)`** if present, else **Role config** (`roles.<role>.priority`) |
| **4** | Predecessor inheritable weight | Predecessor inheritable capacity | Predecessor inheritable priority |
| **5 (Fallback)** | `1.0` | `null` (machine `max_running_agents`) | `10` (`DEFAULT_WAIT_PRIORITY`) |

**Why `capacity` and `priority` put explicit human predecessor `%q(...)` ahead of a new role's default while `weight` does not:**
- **Weight is physical resource cost:** if a human launched a planner with `%q(w=2)` on a slow laptop, its `coder` still needs `4` units (already established by `sase-286.1`).
- **Explicit human capacity/priority is session scheduling intent:** if a human launched `%q:1 #plan` (run-alone barrier) or `%q(1.5x, p=1) #plan` (urgent over-limit), transitioning to `coder` or upgrading to `worker` must **not** silently drop the run-alone barrier or downgrade `1.5x` to `0.75x`. On the 99% of launches with no authored `%q(capacity=...)`, the predecessor's capacity source is `default`, so `worker.capacity = 0.75x` applies cleanly!
- **Continuation survival (`sase-11g`):** Persist `role`, `queue_capacity_source` (`panel | prompt | role | default`), `queue_capacity`, `queue_capacity_multiplier`, and `wait_priority` on `agent_meta.json`, and read them in `admit_inprocess_successor`, gate follow-ups, monitor follow-ups, and pipe successors. That guarantees a `worker` or `coder` never silently loses `0.75x` after a `/sase_questions` pause or `-w 0` wait monitor!

---

## 4. Dynamic `worker` Role Request Protocol (Fast Path vs. Queued Path)

### 4.1 CLI & Skill Surface

Provide a clean top-level **`sase role`** command group (compliant with `cli_rules.md`: alphabetical subcommands, bare `sase role` delegates to `sase role list`, every long flag has a short alias, rich colored output + `-j/--json`):

```bash
# Human inspection & diagnostics
sase role                             # delegates to `sase role list`
sase role list [-p <project>] [-j]    # table of resolved roles, extends chain, weight, cap, source
sase role show <name> [-p <proj>] [-j]# full layer-by-layer provenance for one role
sase role status [-j]                 # current agent turn's role, weight, cap, transitions

# Agent runtime transitions (bundled as /sase_role skill)
sase role request <role> -r "<reason>" [-n "<next-instructions>"] [-j]
sase role release [-r "<reason>"] [-j]
```

*(Alternative placement: `sase agent role ...`. Top-level `sase role` is recommended because roles span config, macros, `sase bead work`, `sase autonomy`, and `sase tool`, matching `sase autonomy` and `sase tool`, and is shorter for agents and humans alike.)*

### 4.2 Exact Mechanics of `sase role request worker -r "<reason>"`

#### Pre-flight Guards
1. **Root-agent guard** (same `handoff_guard()` as `sase agent escalate` / `sase pipe`, per `decisions:helpers-return-roots-declare`): refuses native subagent helpers with exit `2` and an actionable message ("Native helper cannot request roles; return to the root agent").
2. **Project-aware role resolution:** Resolves `"worker"` against the current turn's owning project (from `agent_meta.json` / workspace root, never ambient `cwd`). Rejects unknown roles or roles with `allow_request: false` with exit `2`.
3. **Idempotency check:** If this turn already holds `worker` (or a role extending `worker`, e.g., `coder`, `epic_phase`, `epic_land`), return exit `0` immediately with `outcome: "already_held"` and mutate nothing.

#### Atomic Core Evaluation Under `runner_slots.lock`
Acquire `runner_slot_admission_lock()` (`src/sase/core/runner_slots/_admission_lock.py`), read the live capacity scan + active holds, and call a new pure Rust function **`evaluate_role_upgrade`** in `sase_core::runner_capacity`:

- Let `my_charge` be this turn's current charged weight (typically `1.0`), `new_weight` be the target role's resolved weight (e.g., `4.0`), and `new_limit` be the target role's effective admission limit (e.g., `0.75x` of `effective_limit`, with sub-unity lift capped at `effective_limit`).
- Compute `projected_occupied = occupied_capacity - my_charge + new_weight`.
- **Grant immediately (`grant_immediately`) if and only if ALL hold:**
  1. `snapshot.accounting_valid` is `true` (fail closed on corrupt snapshot, matching `wait_for_runner_slot`);
  2. No active hold in `agent_holds` matches this agent under the new role;
  3. `new_weight <= new_limit` and `projected_occupied <= new_limit` (using Rust's existing `compensated_sum` + `capacity_fits` ULP tolerance);
  4. **FIFO fairness predicate:**
     - No `QUEUED` waiter with `priority <= my_priority` is currently `eligible` (about to claim those units on its next poll); AND
     - No `QUEUED` waiter with `priority <= my_priority` is blocked by `insufficient-capacity` where releasing my current claim would let it start (`occupied_capacity - my_charge + waiter.requested_weight <= waiter.admission_limit`).

#### Path 1: Immediate In-Place Grant (~80% Fast Path)
Still under `runner_slots.lock`:
1. Atomically update this turn's `agent_meta.json`:
   - Preserve `initial_role` (if not already set, record the role before transition, e.g. `"planner"`).
   - Set `role = "worker"`, `queue_weight = new_weight`, `queue_weight_explicit = true`, `queue_weight_role = "worker"`.
   - Set `queue_capacity` / `queue_capacity_multiplier` from role policy (unless human-authored on this turn).
   - Append to `role_transitions` (capped array of immutable transition objects):
     ```json
     {
       "from_role": "planner",
       "to_role": "worker",
       "from_weight": 1.0,
       "to_weight": 4.0,
       "capacity_multiplier": 0.75,
       "admission_limit": 24.0,
       "reason": "Run pytest on runner_capacity tests to reproduce the deadlock",
       "mode": "in_place",
       "requested_at": "2026-12-30T14:22:08-05:00",
       "granted_at": "2026-12-30T14:22:08-05:00"
     }
     ```
2. Call `notify_runner_slot_state_changed()` (wakes capacity watchers and bumps the TUI's capacity feed token immediately).
3. Release `runner_slots.lock`.
4. Print concise confirmation and exit `0`:
   ```text
   Granted immediately: role upgraded planner -> worker (4 units, cap 0.75x=24; machine 13/32 in use).
   Continue this turn and run the commands you need.
   ```
   **No new turn is launched.** The agent keeps its entire context window and runs its heavy command on the very next tool call.

> **Important implementation guard:** Audit `run_agent_exec.py` and `run_agent_runner_finalize.py` to ensure no post-turn metadata write overwrites `agent_meta.json` from a stale in-memory `ctx.agent_meta` copy (always use read-modify-write `update_meta_fields`, as `queue_weight_stamp.py:current_turn_record` already recommends).

#### Path 2: Deferred Queued Upgrade (Staged Handoff)
When `evaluate_role_upgrade` returns `defer_to_queue` (with structured blocker reason: `insufficient-capacity`, `hold-barrier`, `queue-fairness`, or `weight-exceeds-limit`):
1. **Release `runner_slots.lock` first** (strictly honoring lock order in `_admission_lock.py`).
2. **Stage a pipe handoff** reusing SASE's proven `build_pipe_staged_record` (`kind = "pipe"`, identical to how `sase agent escalate` works in `src/sase/agent/escalation_voluntary.py`!):
   - `name_token: "worker"` → successor named `<session>--worker` (or `<session>--worker-2` if upgraded twice).
   - `fresh: false` → `build_pipe_successor_prompt` automatically prepends `#fork:<parent_name>`, so the successor receives the prior turn's complete transcript + final summary!
   - `role_upgrade: { from_role, to_role: "worker", reason, requested_at, blocker_summary, from_weight, to_weight, capacity_multiplier }`.
   - Default continuation prompt (used if `-n/--next` was omitted): *"Your `worker` role upgrade has been granted (reason: `<reason>`). Continue the work from the forked prior turn, run the heavy command(s) described in its handoff summary, and complete the original assignment."*
   - Wait — mark the staging status clearly on the origin turn's `agent_meta.json` (`pending_role_upgrade: { to_role: "worker", reason, requested_at }`) so the Agents tab can even display `↑worker…` while `/sase_final` runs!
3. Print crisp instructions and exit `0` with `Staged` wording (matching `/sase_final`'s `Handoff Commands` contract):
   ```text
   Staged role upgrade: planner -> worker (needs 4 units under 0.75x=24; 23/32 in use).
   Do NOT run the heavy command in this turn.
   In your final response, summarize your findings so far and the exact command(s) and
   remaining steps for the worker turn, then finish via /sase_final.
   The next turn (<name>--worker) will queue automatically until capacity is available.
   ```
4. **Post-`/sase_final` Host Adoption (`run_agent_exec_pipe_handoff.py`):**
   - Dirty repos carry uncommitted by default (`omitted_submission_default: carry`, per `decisions:handoffs-end-through-host-completion`) — or commit if the agent explicitly declares a commit.
   - Host finalizes turn 1 as `handoff` (releasing its `1`-unit claim!).
   - `create_followup_artifacts` receives `turn_role = "worker"`, resolves `weight = 4`, `capacity_multiplier = 0.75`, `acquires_claim = True`, persists `role_transitions` with `mode: "queued"` and `granted_at: null`, and omits `run_started_at`.
   - Next iteration of `run_execution_loop` calls `admit_inprocess_successor(ctx, state)` → `wait_for_runner_slot(...)` with `queue_weight = 4` AND `queue_capacity_multiplier = 0.75`!
   - The successor sits visibly as **`QUEUED`** on the Agents tab.
   - The instant capacity opens up, `claim()` under `runner_slots.lock` atomically stamps `granted_at` on `role_transitions` + `run_started_at`, and starts the provider turn!

#### Why Reusing `kind = "pipe"` Is Far Better Than a Bespoke 6th Staged Handoff Kind
- Inherits crash/reboot reconciliation (`staged_handoff_reconcile.py`), hijack replay latches, finalizer `carry` semantics, commit-expectation tracking, `#fork:<parent>` transcript continuity, and `agent_session_base` matching automatically.
- **Verified `#research_swarm` safety:** In `src/sase/agent/_host_completion_research.py:239`, report discovery checks `agent_session_base(owner) == target_agent`, so `sase-29t.gem--worker` is recognized as `sase-29t.gem` by `sase-29t.final` and `%wait:sase-29t.gem` stays waiting until the entire session (including `--worker`) completes!
- **Verified `/sase_plan` safety:** In `src/sase/axe/run_agent_exec_staged_adopters.py:_is_current_in_process_member`, proposing a plan from `<session>--worker` attaches `<session>--code` to `<session>` (not `<session>--worker--code`).
- **Pipe-depth exemption:** Role-upgrade pipes should not be rejected by `max_agent_pipe_chain` (or have their own generous guard, e.g. max 3 role upgrades per session to prevent pathological loops).

### 4.3 Optional `sase role release` & Role Scoping Across Later Turns

- **`sase role release [-r "<reason>"]`** (optional, zero-cost, always succeeds immediately):
  - Drops an upgraded turn's weight back to its `initial_role` (`4 -> 1`) atomically under `runner_slots.lock`, appends a `"mode": "released"` entry to `role_transitions`, and calls `notify_runner_slot_state_changed()` (immediately waking queued waiters!).
  - Great for planners/researchers that run a 30-second test and then spend 10+ minutes writing a detailed epic plan or research report.
- **Feedback-round scoping:** When a planner that upgraded to `worker` proposes a plan and later receives human feedback (`--2`, `--3` plan-feedback rounds), those prose-revision turns re-enter `planner` (`weight: 1`) rather than leaking `weight: 4` into pure plan editing (and can call `sase role request worker` again if feedback asks them to re-run tests). By contrast, questions, custom gates, pipes, and monitors *within* the worker turn keep `worker`.

### 4.4 Instructing Planners & Researchers + `sase tool run` Structural Backstop

Two complementary layers eliminate both under-requesting and over-requesting:

1. **Structural Backstop in `sase/sase.yml` `tools:` (Closes the ~10% Compliance Gap):**
   - Add optional `requires_role: worker` to named tool entries in project `sase/sase.yml` (e.g. `check`, `check-full`, `test`, `test-visual`, `install-venv` in `sase`; `check` in `bob-cli`).
   - In `sase tool run` (before spawning), check if the calling SASE agent's current role satisfies `requires_role` (i.e., `current_role == required` or `current_role` extends `required`, or `current_weight >= required_role.weight`).
   - If NOT satisfied (and `SASE_ROLE_BYPASS` is not set), **refuse cleanly with exit `2`** (never silently hijack or end the turn, honoring `decisions:guarded-recipes`):
     ```text
     Refused: tool 'check' requires the 'worker' role (current role: 'planner', weight 1; worker weight: 4).
     Run: sase role request worker -r "Run sase tool run check"
     (Or bypass for trivial/read-only probes with SASE_ROLE_BYPASS="<reason>".)
     ```
   - Human runs outside `SASE_AGENT` and CI runs are completely unaffected!

2. **Crisp Skill & Prompt Guidance (`/sase_role` + `#plan` / `#research` / `sase_plan.md`):**
   - Add a concise generated skill `/sase_role` (`src/sase/macros/skills/sase_role.md`) and a 3-line pointer in planner/researcher macros (`#plan`, `#research`, `#research_swarm`, `sase_plan.md`):
     - **Request `worker` BEFORE:** running test suites (`just test`, `pytest`, `cargo test`), full linters/typecheckers/builds (`just check`, `cargo check/build`, `mypy`), browser/visual rendering (`Playwright`, `test-visual`), or heavy benchmarks/scripts expected to consume multiple cores, >1 GiB RAM, or >15s of compute.
     - **Do NOT request `worker` for:** reading files, `rg`/`grep`, `git status`/`git log`/`git show`, `sase bead`/`sase artifact`/`sase memory`, small Python one-liners, or quick read-only CLI queries.
     - **Wait until you actually need it:** do not request `worker` upfront "just in case". Call `sase role request worker -r "<why>"` right before the heavy command; if granted immediately, continue; if `Staged`, summarize findings + next commands in your reply and finish via `/sase_final`. Optionally run `sase role release` once heavy commands are done if significant writing remains.

---

## 5. Agents Tab UX Design

Bryan specifically asked for *excellent, intuitive, reliable, and beautiful* representation of role requests and grants on the **Agents tab**.

### 5.1 UX Design Principles (Matched to SASE's Existing TUI Craft)

1. **Silence for the common case; high signal for transitions.** Normal turns in their expected initial role (`planner`, `researcher`, `coder`, `epic_phase`, `epic_land`) must **not** add noisy role pills to every list row — the row's `▰4` / `w4 c0.75x=24` badges already communicate heavy load. Reserve list-row role chips strictly for **role upgrades** (requested, staging, queued, or granted).
2. **One source of truth for numbers (`Queue:`), one home for identity/history (`Role:`).** Commit `91bc5342ac` (`sase-299`) eliminated five conflicting capacity lines in favor of one unified `Queue:` field. Keep `Queue:` as the sole owner of units, own limits, rank, and blocker math, and add a sibling `Role:` field in the expanded header for role name, inheritance, and upgrade provenance (`↳ <reason>`).
3. **Unmistakable, non-colliding glyph and color language.**
   - Model escalation (`agent_escalation_presentation.py`) owns hollow up-arrow **`⇧`** + bold amber **`#FFAF00`** (`⇧ ESCALATED → @xlarge`).
   - Occupancy marks (`_queue_weight_badge.py`) own **`▰N`** / **`▱`** (dim).
   - Role upgrades use crisp single-cell **`↑`** (U+2191, zero emoji presentation, verified unused in `_queue_weight_badge.py:25-27`) + **cool teal `#5FD7AF`** (active/granted) / **queued sky-blue `#87D7FF`** (queued waiting for grant) / **dim `#5FD7AF`** (settled audit or staging).
   - **Color semantics at a glance:** Amber `⇧` = *brain upgrade (model)*; Teal `↑` = *muscle upgrade (role/capacity)*.
4. **Zero-I/O first paint & pure Node Rail.** Every list-row and compact-header role chip reads exclusively from fields already parsed into `Agent` from `agent_meta.json` during background enrichment — zero disk reads on the Textual event loop (obeying `tui_perf.md`). The collapsed Node Rail (`Ctrl+S`) stays pure (no badges/emoji; full expanded text appears on hover tooltip).

### 5.2 Visual Vocabulary Across Every State

| Lifecycle State | List Row Chip (after status parens) | Collapsed Header Chip (Row 1 / Row 2) | Expanded `Role:` Field |
| --- | --- | --- | --- |
| **Normal turn** (no upgrade, e.g. `coder`) | *(none — `▰4` or `w4 c0.75x=24` already shows)* | *(none on Row 1; Row 2 shows Queue chip if queued)* | `Role: coder (via worker)` |
| **Staging upgrade** (called `request`, finishing `/sase_final`) | `↑worker…` *(dim `#5FD7AF`)* | Row 1: `↑worker…` *(dim `#5FD7AF`)* | `Role: planner → worker (staging handoff)` + `↳ <reason>` |
| **Queued for upgrade** (`<name>--worker` waiting in queue) | `w4 c0.75x=24 (QUEUED #2/5) ↑worker` *(`#87D7FF`)* | Row 1: `↑worker` *(`#87D7FF`)* · Row 2: `Queue #2/5 · waiting for 3 units` | `Role: worker (requested from planner · queued)` + `↳ <reason>` |
| **Granted in-place (running)** | `▰4 (RUNNING) ↑worker` *(bold `#5FD7AF`)* | Row 1: `↑worker` *(bold `#5FD7AF`)* | `Role: worker (↑ from planner at 14:22 · immediate)` + `↳ <reason>` |
| **Granted after queue (running)** | `▰4 (RUNNING) ↑worker` *(bold `#5FD7AF`)* | Row 1: `↑worker` *(bold `#5FD7AF`)* | `Role: worker (↑ from planner · queued 1m48s, granted 14:23)` + `↳ <reason>` |
| **Released back (`4 → 1`, running)** | *(chip clears; `▰1` reflects live charge)* | *(clears from Row 1)* | `Role: planner (held worker 14:22–14:25 · released)` |
| **Settled (`DONE` / `FAILED`)** | `↑worker` *(dim `#5FD7AF` — quiet audit trail)* | Row 1: `↑worker` *(dim `#5FD7AF`)* | `Role: worker (↑ from planner · immediate / queued 1m48s)` + `↳ <reason>` |

### 5.3 Concrete Terminal Mockups

#### Surface 1: Agent List Panel (Left Column)

```text
╭─ Research · 4 running · 1 queued ────────────────────────────────────────────╮
│ ▸ sase ▰1 (RUNNING) sase-29t.cdx                                        3m12s│
│   sase ▰4 (RUNNING) ↑worker sase-29t.gem                                4m05s│  ← in-place grant (1→4)
│   sase ▰1 (FINALIZING) ↑worker… sase-29t.cld                            2m41s│  ← just staged handoff
│ ▾ sase w4 c0.75x=24 (QUEUED #2/5) ↑worker ×2 sase-29t.grk                 42s│  ← queued session (collapsed or expanded)
│   ├─ sase (DONE) sase-29t.grk                                           1m55s│  ← turn 1 (planner/researcher)
│   └─ sase w4 c0.75x=24 (QUEUED #2/5) ↑worker sase-29t.grk--worker         42s│  ← turn 2 (waiting for worker cap)
│   sase ▰4 (RUNNING) sase-286.1.land--code                               8m19s│  ← normal coder (no noisy chip!)
╰──────────────────────────────────────────────────────────────────────────────╯
```

Look how scannable that is:
- You can tell in **<200 ms** why `sase-29t.gem` holds `▰4` while its sibling `sase-29t.cdx` holds `▰1`.
- You can see `sase-29t.grk` waiting at `#2/5` *specifically* for a `↑worker` upgrade under `c0.75x=24`.
- Normal coders (`sase-286.1.land--code`) stay completely uncluttered.

#### Surface 2: Sticky Identity Header Panel — Collapsed (2-Row Chip Bar)

**Case A — In-place grant (currently running):**
```text
╭─ AGENT TURN ─────────────────────────────────────────────────────────────────╮
│ sase-29t.gem · AGY(gemini-4-neon) @ xhigh · ↑worker                          │
│ ▣ #research · ⚒ check 14s                                                    │
│ ╭ RAW PROMPT ──────────────────────────────────────────────────────────────╮ │
│ ▎ You are researcher gem in a 4-researcher swarm...                        │ │
╰─────────────────────────────────────────────────────── +18 lines · ▾ d more ─╯
```

**Case B — Queued role upgrade (session container selected):**
```text
╭─ SESSION ────────────────────────────────────────────────────────────────────╮
│ sase-29t.grk · 2 turns · ↑worker                                             │
│ Queue #2/5 · waiting for 3 units · ▣ #research · ◐ 1/3                       │
│ Models: GROK(grok-4)                                                         │
╰─────────────────────────────────────────────────────── +12 lines · ▾ d more ─╯
```

Notice how `↑worker` sits on Row 1 right after the model/turn count (never truncated by long macro names on Row 2!), while Row 2's existing `Queue #2/5 · waiting for 3 units` chip immediately explains why it is parked.

#### Surface 3: Sticky Identity Header Panel — Expanded (`d`)

**Case A — In-place grant:**
```text
╭─ AGENT TURN ─────────────────────────────────────────────────────────────────╮
│ Name:       sase-29t.gem                                                     │
│ Role:       worker  (↑ from researcher at 14:22:08 · granted immediately)    │
│             ↳ Run runner_capacity benchmark to verify contention math        │
│ Queue:      holds 4 of the machine's 32 units · own limit 24 = 0.75x (worker)│
│ Model:      AGY(gemini-4-neon) @ xhigh                                       │
│ Project:    sase                                                             │
│ Workspace:  #27                                                              │
│ Timestamps: WAIT 14:18:01 | BEGIN 14:18:03 | ROLE 14:22:08 | ...             │
╰────────────────────────────────────────────────────────────────── ▴ d less ──╯
```

**Case B — Queued upgrade on a Session Container (including `Turns:` lane!):**
```text
╭─ SESSION ────────────────────────────────────────────────────────────────────╮
│ Name:       sase-29t.grk                                                     │
│ Role:       worker  (↑ requested from researcher · queued for capacity)      │
│             ↳ Run cargo test in sase-core to verify multiplier lift edge case│
│ Queue:      #2 of 5 · 42s in queue                                           │
│             waiting for 3 units to free up (needs 4, 23 in use,              │
│             own limit 24 = 0.75x of 32 · worker)                             │
│ Models:     GROK(grok-4)                                                     │
│ Turns:      root   · GROK(grok-4)  [researcher · 1u]                         │
│             worker · GROK(grok-4)  [↑worker · 4u · queued #2/5]              │
│               ↳ Run cargo test in sase-core to verify multiplier lift edge   │
│ Project:    sase                                                             │
│ Workspace:  #19                                                              │
╰────────────────────────────────────────────────────────────────── ▴ d less ──╯
```

Notice how the `Turns:` lane reuses the exact `↳` continuation-reason pattern already used by `_append_monitor_lane` in `src/sase/ace/tui/widgets/prompt_panel/_agent_turn_section.py`!

#### Surface 4: Consolidated Reply Card (`AGENT REPLY`)

**Case A — In-place grant (inline chronological event divider merged with `live_reply_timestamps.jsonl`):**
```text
─── 14:21:44 ──────────────────────────────────────
I found the lift function in `queue_directive.rs`. Let me run the Rust test
suite to verify the behavior under a throttled global limit.

─── ↑ ROLE GRANTED · researcher → worker (1→4 units) · 14:22:08 ───
  ↳ Run cargo test in sase-core to verify multiplier lift edge case

─── 14:22:11 ──────────────────────────────────────
Running `sase tool run check`...
```

**Case B — Queued upgrade (session turn divider in `_agent_display_content.py`):**
```text
─── AGENT (research) ─── 14:18:03 ─────────────────
...findings from turn 1 and handoff summary...

─── AGENT (worker · ↑ from researcher · queued 1m48s) ─── 14:23:56 ───
  ↳ Run cargo test in sase-core to verify multiplier lift edge case

Running `cargo test -p sase_core runner_capacity`...
```

#### Surface 5: `QUEUE` Ladder & Capacity Inspector (`l` / `sase agent load`)

In `sase agent load` and the `l` Capacity Inspector modal (`_capacity_view_rows.py`), replace the current catch-all `worker` KIND string with the actual resolved role name (and mark runtime upgrades with `↑`):

```text
Using capacity (22 of 32 units · 6 active)
  NAME                 MODEL                  ROLE           UNITS   OWN LIMIT
  sase-286.1.land      CLAUDE(opus)@xhigh     epic_land          4   0.75x=24
  sase-29t.gem         AGY(neon)@xhigh        worker ↑           4   0.75x=24
  sase-29t.cdx         CODEX(gpt-6.3)@xhigh   researcher         1   —

Queued for capacity (2 waiting · 2 blocked)
  #1  sase-29z--code       CLAUDE(opus)       coder              4   0.75x=24  waiting for 2 units
  #2  sase-29t.grk--worker GROK(grok-4)       worker ↑           4   0.75x=24  waiting for 2 units
```

And in the Agents-tab `QUEUE` ladder (`_agent_queue_section.py`), keep the row compact with an optional `↑worker` marker right after the existing `w4 c0.75x=24` badges so you can immediately distinguish an upgraded planner/researcher from a newly approved coder.

#### Surface 6: Custom Approval Modal (`ApproveOptionsModal`)

Fix `generic_agent_roles.md` Blocker 3 in `src/sase/ace/tui/modals/approval_weight.py`:
- Resolve role defaults using `load_merged_config_for_local_path` for the **plan's target project**!
- Preview both resolved **Weight** AND **Capacity** with provenance:
  - In `sase` / `bob-cli` / `dev`: `Default · 4 units, cap 0.75x=24 (coder → worker · sase + user)`
  - In `gtd` / `body` / `cash`: `Default · 1 unit, cap 0.75x=24 (coder → worker · default + user)`
- Let the reviewer override Capacity (including `<M>x` multipliers) and Weight independently in Custom Approval, just as Weight overrides already work today.

#### Surface 7: Live TUI Refresh for In-Place Grants

When `sase role request worker` grants an upgrade in-place from a subprocess while the turn is running:
1. It writes `agent_meta.json` atomically (`role`, `queue_weight`, `queue_weight_role`, `queue_capacity_multiplier`, `role_transitions`) and calls `notify_runner_slot_state_changed()`.
2. The TUI's `_auto_refresh_capacity.py` sees the bumped state token on its probe tick, recomputes `machine_capacity_report()` (which immediately reflects `charged_weight: 4.0` and updated `occupied_capacity`), detects the estimate/report delta for that `artifact_dir`, and triggers an exact-delta reload of that row's `agent_meta.json`.
3. Result: within one refresh cycle, the header gauge (`cap 13/32`), the row mark (`▰1 → ▰4`), the `↑worker` chip, the expanded `Role:`/`Queue:` fields, and the Reply divider all update cleanly with zero full-roster thrash!

---

## 6. Comparison of Architectural Alternatives

| Dimension | Option A: Minimal Patch (`queue.role_weights` + `role_capacities` + prompt prose) | Option B: Flat Roles + Dedicated `role_upgrade` Staged Handoff Kind | **Option C (Recommended): Unified Inheritable `roles:` + Check-or-Stage Pipe + `sase tool` Guard + Full Agents-Tab UX** |
| --- | --- | --- | --- |
| **Bryan's 1-line user & project configs** | **No** — must repeat `coder`, `epic_phase`, `epic_land`, `worker` across two separate tables | **No** — flat roles still require repeating config across `coder`/`epic_phase`/`epic_land`/`worker` (or breaking `autonomy.roles`) | **Yes** — 1 line in user config (`worker.capacity: 0.75x`), 1 line per heavy project (`worker.weight: 4`) |
| **User overrides project config** | **Broken** unless custom precedence is bolted onto two separate keys | Needs custom precedence anyway | **Cleanly solved once** in `sase-core` (`roles_config_compose`) with tighten-only `autonomy` and `<= 1.0x` project cap bound |
| **Fast-path vs. queued upgrade** | Requires bespoke handoff plumbing | Duplicates ~600+ lines of staged-handoff adoption, reconcile, and carry code | **Reuses proven `kind = "pipe"` (`#fork`, `carry`, reconcile, `%wait` compatibility)** with atomic Rust fast path |
| **Compliance on heavy commands** | ~85–90% (instruction-only; easy to forget or over-request) | ~85–90% | **Structural (`requires_role: worker` in `tools:`) + clear instructions** for ad-hoc commands |
| **Future extensibility** | Poor — fragmented across `queue.*` and `autonomy.*` | Moderate — flat map gets verbose as attributes grow | **High** — single abstract `RoleSpec` with `extends`, cleanly scoped away from prompts/models (`sase-5g` lesson) |
| **Implementation complexity** | Low initially, high long-term debt | Medium-high (duplicate staged-handoff state machine) | **Medium** — disciplined, modular, zero duplicated state machines, fits existing `sase-core` + `sase` boundaries |

---

## 7. Recommended Phased Implementation Roadmap

Because this work crosses `sase-core` (Rust domain rules + PyO3 bindings), `sase` (config, macros, runtime CLI, `sase tool`, TUI), `sase-research-artifacts` (research macros), `chezmoi` (user config), and `bob-cli`/`dev` (project configs), it naturally decomposes into **five clean phases** (matching SASE epic structure and `decisions:rust-core-required`):

### Phase 1: Rust Core Role Catalog, Precedence & Admission Policy (`sase-core` + `sase-core-revision.txt` ratchet)
- Add `crates/sase_core/src/roles/` (or expand `runner_capacity`):
  - `roles_config_compose`: layer merging (`default < plugin < project < user < overlay < user_project`), acyclic `extends` inheritance, explicit-`null` vs omitted-key handling, `<= 1.0x` project capacity safety bound, tighten-only `autonomy` merge, compatibility normalization from `queue.role_weights` and `autonomy.roles`.
  - `resolve_turn_role_policy`: generalized replacement for `resolve_turn_queue_weight` covering `role`, `weight`, `capacity`, `priority`, and `claim_action` (preserving explicit human `%q(capacity=...)` / `%q(p=...)` overrides).
  - `evaluate_role_upgrade`: pure atomic decision (`already_held | grant_immediately | defer_to_queue | invalid`) with live snapshot, holds, and FIFO fairness predicate.
  - Fix sub-unity (`<= 1.0x`) multiplier lift in `queue_directive.rs` so `lift_authored_budget` caps at `global_limit` (honoring `Ctrl+R` throttling while preserving `hypnos` 4-unit behavior).
  - Add macro frontmatter schema support for `role:` in `sase_core`'s editor/frontmatter validator.
- Expose PyO3 bindings in `sase_core_py` with full unit & round-trip tests; ratchet `sase-core-revision.txt`.

### Phase 2: SASE Config Layering, Role Assignment, Continuation Survival & CLI (`sase`)
- Wire `roles_config_compose` into `src/sase/config/loading.py` + project-targeted role lookup (`roles_for_project(project_name)` via `load_merged_config_for_local_path`).
- Add built-in `roles:` definitions (`default`, `planner`, `researcher`, `worker`, `coder`, `epic_phase`, `epic_land`) to `src/sase/default_config.yml` and `sase.schema.json`, with deprecation notices for `queue.role_weights`.
- Support `%role:<name>` directive, macro `role:` metadata (`#plan` → `planner`), and update `with_coder_weight` in `src/sase/chops/sdk.py` to emit `%role:worker`.
- Persist `role`, `initial_role`, `role_transitions`, and role-derived `capacity`/`priority` in `build_agent_meta`, `create_followup_artifacts`, `admit_inprocess_successor`, `late_role_weight_fields`, and continuation paths (gates, monitors, pipes).
- Add `sase role list|show|status` CLI subcommands.

### Phase 3: Runtime Role Request/Release, Staged Handoff & `sase tool` Backstop (`sase` + `sase-research-artifacts`)
- Implement `sase role request <role> -r "<why>" [-n "<next>"] [-j]` and `sase role release [-r "<why>"] [-j]`:
  - Fast path under `runner_slots.lock`: atomic `agent_meta.json` update + `notify_runner_slot_state_changed()`.
  - Slow path: stage `kind = "pipe"` record with `role_upgrade` payload, `name_token = "<role>"`, `fresh = false` (`#fork`), and `granted_at` stamping inside `admit_inprocess_successor`'s `claim()`.
  - Ensure feedback rounds (`--2`, `--3`) after a plan proposal reset an ad-hoc `worker` upgrade back to `planner`.
- Add optional `requires_role:` to `tools:` entries in `sase/sase.yml` (`check`, `check-full`, `test`, `test-visual`, `install-venv`) and enforce in `src/sase/tool/executor_entry.py` (refusing non-worker agents with exit `2` + exact `sase role request worker` command, bypassable via `SASE_ROLE_BYPASS`).
- Ship `/sase_role` generated skill (`src/sase/macros/skills/sase_role.md`), update `sase_plan.md` / `#plan`, and update `#research` / `#research_swarm` / `#research/plan` in `sase-research-artifacts` to declare `role: researcher` / `role: planner` and reference `/sase_role`.

### Phase 4: Agents Tab UX & Modal Polish (`sase`)
- Model & loader plumbing: expose `role`, `initial_role`, `role_transitions`, and `pending_role_upgrade` on `Agent` from `agent_meta.json` (zero-I/O on UI thread).
- Render the full visual system designed in Section 5:
  - List rows (`_agent_list_render_agent_status.py`): teal `↑worker` (active/granted), sky-blue `↑worker` (queued), dim `↑worker…` (staging), dim `↑worker` (settled); zero noise for normal turns; Node Rail unchanged.
  - Collapsed header (`_identity_header_compact.py`): `↑worker` chip on Row 1.
  - Expanded header (`_agent_display_header_metadata_identity.py`, `_agent_queue_field.py`, `_agent_turn_section.py`, `agent.py`): `Role:` field with `↳ <reason>`, `(worker)` provenance on `Queue:` own-limit text, per-turn role/weight annotations + `↳` reason in `Turns:`, and `ROLE` milestone in `Timestamps:`.
  - Reply card (`_agent_display_content.py`): inline chronological `↑ ROLE GRANTED` divider for in-place upgrades and `AGENT (worker · ↑ from <role> · queued <dur>)` phase divider for queued upgrades.
  - Capacity surfaces (`_capacity_view_rows.py`, `_agent_queue_section.py`): real role names (`planner`, `researcher`, `coder`, `worker ↑`) in `sase agent load` / Capacity Inspector (`l`) and `QUEUE` ladder.
  - `ApproveOptionsModal` (`approval_weight.py`): project-scoped config lookup showing both default weight and capacity.
- Visual PNG snapshot tests covering in-place grant, queued upgrade, and expanded session header.

### Phase 5: Rollout Across Bryan's Configs (`chezmoi`, `sase`, `bob-cli`, `dev`)
- `chezmoi`: replace `queue.role_weights: { coder: 4, epic_phase: 4, epic_land: 4 }` in `home/dot_config/sase/sase.yml` with `roles: { worker: { capacity: 0.75x } }` (remembering `chezmoi update -a --force` after commit!).
- `sase/sase.yml`: add `roles: { worker: { weight: 4 } }` and `requires_role: worker` on heavy `tools:`.
- `bob-cli/sase/sase.yml`: add `roles: { worker: { weight: 4 } }` and `requires_role: worker` on `tools.check`.
- `dev/sase/sase.yml`: add `roles: { worker: { weight: 4 } }`.
- Update `docs/reference/runner-slots.md`, `docs/reference/tui/agents-main-deck.md`, and `docs/reference/config/agents-and-runners.md`.

---

## 8. Open Decisions for Bryan (With Recommended Defaults)

| # | Decision | Recommended Default | Alternative |
| :-: | --- | --- | --- |
| **1** | **Should `sase tool run` structurally enforce `requires_role: worker` on heavy named tools (`check`, `test`, etc.)?** | **Yes (exit 2 with exact `sase role request worker` command + `SASE_ROLE_BYPASS`).** Closes the ~10% instruction-only gap cleanly without silently ending turns. | Instructions only (softer, but lets planners silently run `just check` at weight 1). |
| **2** | **Should `sase role release` be supported, and should plan-feedback rounds (`--2`) revert an ad-hoc `worker` upgrade back to `planner`?** | **Yes to both.** Releasing is trivial/always-succeeds and prevents 15-minute prose-writing turns from hogging 4 units. | Keep `worker` sticky for the entire session (simpler, but wastes capacity on prose feedback rounds). |
| **3** | **Should immediate in-place grants enforce strict FIFO fairness against queued waiters?** | **Yes.** Deny immediate grant (stage `--worker` instead) if releasing our 1 unit would allow a same/higher-priority queued waiter to start. Prevents running planners from starving queued coders under load. | Allow in-place grant whenever `occupied - 1 + 4 <= limit` (slightly higher fast-path rate at the cost of coder starvation). |
| **4** | **Should top-level CLI be `sase role ...` or `sase agent role ...`?** | **`sase role` (`list`, `show`, `status`, `request`, `release`).** Matches `sase autonomy` and `sase tool` because roles span config, macros, and runtime. | `sase agent role ...` (groups runtime requests with `sase agent escalate`/`hold`, slightly more verbose for config inspection). |
| **5** | **Should `autonomy.roles` fold into `roles.<name>.autonomy` in this epic, or stay separate with shared names?** | **Accept `roles.<name>.autonomy` in the Rust schema + keep `autonomy.roles` as a supported alias (with tighten-only project enforcement).** Unifies the data model immediately without breaking any existing config or CLI. | Defer `autonomy` integration to a follow-up epic (smaller initial diff, leaves two role config trees temporarily). |

---

## What I Checked

- **Codebase:** `sase` at `fe07150ea6`, linked `sase-core`, `sase-research-artifacts`, `sase-bob`, `chezmoi`, and external projects `bob-cli` and `dev`. No code or config files were edited.
- **Rust core:** `crates/sase_core/src/runner_capacity/{role_weight,waiters,candidate,claims,accounting,records,snapshot,wire}.rs` and `crates/sase_core/src/queue_directive.rs` (verifying `normalize_persisted_queue_capacity_with_multiplier` and `lift_authored_budget`).
- **Config & precedence:** `src/sase/config/{core,layers,loading,_sources,local_trust_enforcement_evaluation}.py`, `src/sase/default_config.yml`, `src/sase/main/ace_handler.py`, `src/sase/service/host_lifecycle.py`, plus live configs in `chezmoi/home/dot_config/sase/{sase,sase_athena,sase_apollo,sase_hypnos}.yml`, `sase/sase.yml`, `bob-cli/sase/sase.yml`, and `dev/sase/sase.yml`.
- **Runtime admission, handoffs & tools:** `src/sase/axe/{queue_weight_stamp,run_agent_wait_slots,run_agent_successor_admission,run_agent_exec,run_agent_exec_pipe_handoff,run_agent_exec_pipe_staged,_run_agent_exec_pipe_shared,run_agent_exec_staged_adopters,run_agent_helpers_artifacts,run_agent_directive_metadata_build}.py`, `src/sase/agents/cli_escalate.py`, `src/sase/agent/{escalation_voluntary,_host_completion_research}.py`, `src/sase/core/runner_slots/{_queue_weight,_admission_lock,_capacity_view_rows}.py`, `src/sase/tool/admission.py`, `src/sase/bead/work_queue_capacity.py`, `src/sase/chops/sdk.py`.
- **Agents tab TUI:** `src/sase/ace/tui/widgets/prompt_panel/{_agent_queue_field,_agent_queue_section,_queue_reason,_identity_header,_identity_header_compact,_agent_display_header_metadata_identity,_agent_display_header_metadata_sections,_agent_display_header_finish,_agent_turn_section,_agent_display_content}.py`, `src/sase/ace/tui/widgets/{agent_header_panel,_queue_weight_badge,_agent_list_render_agent,_agent_list_render_agent_status}.py`, `src/sase/ace/tui/models/{agent_escalation_presentation,_agent_runner_slot_capacity,_agent_runner_slot_types}.py`, `src/sase/ace/tui/modals/{approval_weight,approve_options_modal}.py`, and `src/sase/ace/tui/actions/event_refresh/_auto_refresh_capacity.py`.
- **Prior research, beads & ADRs:** `sase-29t` (including snapshots `linked-generic-roles.md` and `linked-project-cap-config.md`), `sase-28c` (`research:202612/generic_agent_roles.md`), `sase-29b` (`research:202612/auto_directive_roles_and_remaining_work.md`), `sase-286`, `sase-281`, `sase-11g`, `roster:decisions` and all governing decision records, `cli_rules.md`, `macros.md`, `tui.md`, `ace.md`, and `sase_artifacts.md`.
