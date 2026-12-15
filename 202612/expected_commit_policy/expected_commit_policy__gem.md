---
title: "Requiring Commit-Expected Agents to Commit or Set NO_COMMIT_REASON"
date: 2026-12-15
author: researcher-gem
task_ref: "~/bob/sase.md#^coders-must-commit-or-var"
status: research
---

# Requiring Commit-Expected Agents to Commit or Set `NO_COMMIT_REASON`

## 1. Executive Summary & Verdict

**Verdict: Strongly worth doing — with six targeted architectural and requirement adjustments.**

The core pain point behind `^coders-must-commit-or-var` is real and structural in SASE today. `builtin@commit` only activates when a checkout is dirty (`trigger: "dirty_repository"`). When an agent expected to produce code exits with a clean tree — whether because it gave up on an obstacle, thought the task was already done, edited an unscanned path, or quietly bailed out — the run completes as green (`DONE` in ACE, `✅ Complete` in Telegram, silent `success` in `finalizer_result.json`). Worse, in an epic, a phase worker with zero code commits can still run `sase bead close`, which records a `"method": "sdd_commit"` entry in `commit_results.json` and unblocks downstream phases without anyone noticing until landing (or never).

Your instinct to use **a host-owned finalizer** fits SASE's architecture (`decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`) far better than ad-hoc prompt rules or runner hooks. However, a naive implementation ("add a finalizer checking `commit_results.json` or `NO_COMMIT_REASON` on every coder turn") would run straight into five SASE-specific traps discovered in the codebase:

1. **The `sdd_commit` false negative:** `sase bead close` writes `"method": "sdd_commit"` entries to `commit_results.json`. Any naive "did `commit_results.json` record a commit?" check would be trivially defeated by closing the bead.
2. **Staged handoffs break single-turn enforcement:** Under `decisions:handoffs-end-through-host-completion`, staging a `/sase_gate`, `/sase_questions`, `sase monitor start`, `/sase_handoff`, or `sase plan propose` still runs finalizers before adoption (fail-closed). Enforcing commit-or-var on a handoff turn would *break* your own requirement that coders stage a gate instead of quitting with zero commits.
3. **Multi-turn session blindness & missing `%final` inheritance:** Turn follow-ups (`monitor/followup.py`, `gate_turn/followup.py`, `turns/prompt.py`, `run_agent_helpers_artifacts.py`) do **not** currently inherit `%final` directives, and a post-commit monitor/gate follow-up legitimately makes zero new commits in Turn 2 after Turn 1 already landed code.
4. **The visibility gap for *explained* zero-commits:** Today, `OUTPUT VARIABLES` renders only inside the ACE detail pane (not on the Agents list row) and below the fold in Telegram (`✅ Complete` still looks green). Requiring `NO_COMMIT_REASON` catches *unexplained* zero-commits loudly, but leaves *explained* zero-commits easy to skim past unless ACE TUI, Telegram, and `bd/land_epic` surface them explicitly.
5. **The `failed_close_recovery` gap:** `src/sase/finalizers/failed_close_recovery.py` currently skips reopening closed beads when a run had zero dirty repository obligations. Without extending it, a phase worker that closes its bead with zero code commits and fails the new finalizer would leave its bead **closed**.

**Recommended solution (summary):** Implement a new non-default built-in finalizer provider **`builtin@expect_commit`** (configured as instance `expect_commit` with `after: [commit]`), selected via `%final:expect_commit` on commit-expected launches (tale coders, epic phases unless `expect_commit: false`, standalone task workers, `#coder`, `#fix_hook`, `#make_mentor_changes`, and optionally rollover macros). Pair it with:

- a **live pre-exit check** in `sase final context -f json` (mirroring `unscanned_writes` in `/sase_final` Step 2) so agents see an unsatisfied expectation *while still alive* and can edit or stage a gate;
- **fail-closed enforcement without an edit-forbidden recovery turn** (so agents cannot be coerced into fabricating an after-the-fact excuse), wired into `failed_close_recovery` to reopen run-owned bead closes;
- **session-wide commit checking & `%final` inheritance** across staged handoff follow-ups;
- an **`expect_commit: false` frontmatter & bead field** (in `sase-core`, matching `size`/`model`) for both epic phases and tales; and
- **first-class no-commit surfacing** in ACE TUI (amber row chip), Telegram (`⚠️ No commit:` header/callout), and epic landing (`NO COMMIT:` bead note + `bd/land_epic` audit).

---

## 2. Codebase Grounding: Why Zero-Commit Coders Are Invisible Today

Inspection of `sase`, `sase-core`, and `sase-telegram` shows five concrete places where zero-commit coder completions currently slip past silently:

| Layer | Current Code Location | What Happens on a Zero-Commit Coder Run Today |
|---|---|---|
| **Finalizer context & execution** | `src/sase/finalizers/declaration_store.py:284-313`, `src/sase/finalizers/commit_execution.py:640-658` | Clean worktrees yield `trigger="not_triggered"` and `submission_required=False`. `builtin@commit` returns `status="success"` with empty attempts/evidence. |
| **Commit ledger (`commit_results.json`)** | `src/sase/workflows/commit/commit_tracking.py:307-350`, `src/sase/sdd/_commit_store.py:371-374` | `sase bead close` and SDD auto-commits call `record_sdd_commit_result_marker(...)`, appending `"method": "sdd_commit"` to `commit_results.json` even when zero product code changed. |
| **ACE TUI Agents list row** | `src/sase/ace/tui/models/finalizer_row_state.py:29-35,167-185`, `src/sase/ace/tui/widgets/_agent_list_render_agent.py:400` | `success` and `warning` diagnostics produce **no `⊛` row chip** (`_CHIP_SEVERITY` only includes `failed`, `refused`, `interrupted`, `deferred`, `running`). The only row difference is the *absence* of `✏️`. `OUTPUT VARIABLES` renders only in the right-hand prompt panel (`_agent_output_variables.py`), which may be folded. |
| **Telegram completion message** | `sase-telegram/src/sase_telegram/formatting.py:2113-2152` | Header shows `✅ *<Model> Complete*` (omitting `✏️`, which is easy to miss). Output variables appear under `📤 *Output Variables:*` only after notes and PR links. |
| **Failed-close bead recovery** | `src/sase/finalizers/failed_close_recovery.py:18-26`, `_failed_close_recovery_assess.py:111-180` | Eligibility explicitly requires *"the run has repository obligations (clean/no-code completion skips)"*. A clean-tree failure never reopens a run-owned `sase bead close`. |

Additionally, checking all turn-continuation builders confirms that `%final` directives do **not** survive handoffs today:

- `src/sase/turns/prompt.py:13-31` (`turn_routing_prefix`) only emits `#fork:`, `%model:`, and `%effort:`.
- `src/sase/gate_turn/followup_prompt.py:147`, `src/sase/monitor/followup_prompt.py:105`, and `src/sase/axe/_run_agent_exec_pipe_shared.py:27-42` do not re-emit `%final`.
- `src/sase/axe/run_agent_helpers_artifacts.py:263-292` (`create_followup_artifacts`) copies `bead_id`, `sdd_plan_path`, `epic_bead_id`, `phase_bead_id`, `workspace_dir`, `queue_weight`, and `autonomy` — but not `finalizers`.

---

## 3. Governing Architectural Decisions

Per `sase memory read roster:decisions`, eight accepted decisions govern this design:

1. **`decisions:host-owned-completion`**: A turn completes only when host-owned selected finalizers are satisfied; enforcement must live in the host finalizer protocol, never in ad-hoc provider hooks or trusting agent prose.
2. **`decisions:handoffs-end-through-host-completion`**: Every turn-ending handoff (`plan`, `questions`, `pipe`, `gate`, `monitor`, `sudo`, `launch`) is staged while the agent is alive, runs `/sase_final` and host finalizers, and only adopts the handoff if finalizers settle cleanly (fail-closed). Any commit-expectation finalizer **must** understand `context.handoff`.
3. **`decisions:single-turn-agents` & `decisions:gates-never-block`**: When a coder needs human approval to fix a blocker, it stages a gate shell and ends its turn immediately; continuation happens in a follow-up turn. Enforcement must span that multi-turn session.
4. **`decisions:helpers-return-roots-declare`**: Only the root agent runs `/sase_final` and owns the turn's commit expectation; native subagents never declare or satisfy it directly.
5. **`decisions:rust-core-required`**: Deterministic shared schema validation and domain state (plan frontmatter validation in `sase_core::plan::validate`, bead `IssueWire` and `build_epic_work_plan` in `sase_core::bead`, finalizer plan selection in `sase_core::finalizer`) live in `sase-core` with no Python fallback, and any binding addition moves `sase-core-revision.txt`.
6. **`decisions:escalation-floors`**: Eligible unclosed/stranded beads from below-floor models can receive one bounded escalation recovery turn at the capability floor — which pairs cleanly with failing `expect_commit` + reopening the bead via `failed_close_recovery`.
7. **`decisions:goals-host-binds`**: Goals are bound per turn by the host; keeping commit-expectation enforcement in the finalizer/session layer preserves goal-turn attribution without conflating goals and commits.

---

## 4. Critique of the Original Plan & Justified Requirement Adjustments

The original task in `~/bob/sase.md` has the right goal and the right instinct ("finalizer + `NO_COMMIT_REASON` + per-phase opt-out + prefer fixing/gating"). Below are **six critiques** and **explicitly called-out adjustments** to the requirements.

### Adjustment 1: Close the Visibility Gap When `NO_COMMIT_REASON` *Is* Set
- **Critique:** Requiring `NO_COMMIT_REASON` solves half of *"Make it much more obvious when an agent that was probably supposed to commit do not do so"* — it turns *unexplained* zero-commits into hard failures. But when an agent *does* set `NO_COMMIT_REASON`, it still finishes `DONE` / `✅ Complete` with no list-row indicator in ACE and only a generic entry inside `📤 Output Variables:` in Telegram. In a busy epic clan or Telegram feed, an explained zero-commit will still blend in with normal completed agents.
- **Justified adjustment:** Treat a commit-expected run that settles via `NO_COMMIT_REASON` as a **distinct visible outcome** across surfaces (still `completed`, not `failed`, because zero commits can be genuinely right):
  - **ACE TUI:** Render an amber row chip (e.g., `⊘ no-commit` or `⊛⚠ no-commit`) on the agent/session row, plus the reason in the `⊛ FINAL` receipt and `OUTPUT VARIABLES` panel.
  - **Telegram:** Replace plain `✅` with `✅⚠️` (or prepend a prominent `⚠️ *No commit:* <reason>` note right under the header, matching how `_deferred_commit_notes` highlights deferrals in `run_agent_runner_finalize.py:268-289`).
  - **Epics:** Automatically append a `NO COMMIT (<agent>): <reason>` note to the assigned bead (when `SASE_BEAD_ID` is set) and instruct `bd/land_epic` to explicitly audit every no-commit phase before closing the epic.

### Adjustment 2: Enforce Over the *Coder Session Span*, Not Single Turns (and Exempt Staged Handoffs)
- **Critique:** Single-turn enforcement breaks two routine SASE workflows:
  1. **Pre-edit handoffs:** A coder that obeys your instruction to stage a `/sase_gate` (or `/sase_questions`, `/sase_handoff`, `/sase_escalate`, `sase monitor start`, or `sase plan propose` for a `large`/`xlarge` phase) ends its turn with zero commits and an active `context.handoff`. Failing that turn prevents the handoff from adopting!
  2. **Post-commit follow-ups:** A coder that commits in Turn 1, stages a CI/verification monitor (or service-restart gate), and closes the bead in Turn 2 makes zero new commits in Turn 2. Failing Turn 2 would be a constant false positive.
  Conversely, because follow-up turns do **not** currently inherit `%final`, a Turn 1 gate that the human *rejects* would silently lose the `expect_commit` check in Turn 2!
- **Justified adjustment:**
  1. Exempt any turn that has an active staged handoff (`context.handoff is not None`).
  2. Propagate active `%final` selection (`expect_commit`) onto all inheriting handoff successors (`questions`, `gate`, `monitor`, `pipe`/escalation, retry).
  3. Credit qualifying non-SDD commits made in **earlier turns of the same commit-expected session span** (walking `parent_timestamp` backward across non-LLM `monitor`/`gate` shells and LLM turns whose sealed `finalizer_plan.json` included `expect_commit`, stopping at any turn without `expect_commit` — critically preventing a *planner* turn's incidental commit from crediting a *tale coder*!).

### Adjustment 3: Give Live Pre-Exit Feedback in `sase final context` — Do *Not* Run an Edit-Forbidden Recovery Turn
- **Critique:** If `expect_commit` only checks after the agent exits, the agent runs `sase final context -f json`, sees `submission_required: false`, obeys `/sase_final` ("return after reading it"), and then gets blind-sided by a post-turn failure. On the flip side, triggering `ensure_final_declaration_or_recover` (`declaration_recovery.py:135-136`) would be **worse**: declaration-recovery turns explicitly forbid repository edits (`"make no new repository edits"`), so the recovery turn could *only* rationalize an excuse for `NO_COMMIT_REASON`, turning real forgotten-edit bugs into green runs!
- **Justified adjustment:**
  1. Surface a top-level `commit_expectation` object in `sase final context -f json` (just like `unscanned_writes` in `_declaration_context.py:345`) whenever `expect_commit` is selected, telling the **still-live** agent whether the expectation is satisfied and what to do if not. Update `/sase_final` Step 2 to inspect it before exiting.
  2. If the agent *still* ends its turn with zero qualifying commits and no substantive `NO_COMMIT_REASON`, **fail closed immediately** (`expected_commit_missing`) — do **not** open an edit-forbidden recovery turn to solicit an excuse.

### Adjustment 4: Refine the "Prefer to Fix or Use a Gate" Guidance Into an Anti-Gaming Ladder
- **Critique:** Two behavioral risks appear when you combine "must commit or explain" with "prefer to fix or use a gate":
  1. **Goodhart's Law / cosmetic commit gaming:** Models pressured to commit sometimes add trivial comments, touch whitespace, or make unnecessary edits just to pass the check.
  2. **Gate/Question conflation & approval fatigue:** In SASE (`src/sase/macros/skills/sase_gate.md:12-16`), `/sase_gate` is specifically for *command-backed confirmation* (risky/irreversible commands, host mutations, `just install`, `/sase_sudo`), whereas `/sase_questions` is for *design/scope ambiguity* where no command executes. Telling coders generically to "use a gate to request approval to fix the issue" will generate awkward no-op command gates for ordinary questions.
- **Justified adjustment:** Replace generic "fix or gate" wording with an explicit **3-rung priority ladder**:
  1. **Fix safely yourself** when within scope and safe in your workspace (including resolving local build/test/env issues you can safely repair).
  2. **Hand off for human unblocking** when blocked: use `/sase_gate` (or `/sase_sudo`) when a *command* needs approval, or `/sase_questions` when a *requirement/scope/design decision* blocks you.
  3. **Set `NO_COMMIT_REASON` honestly** only when genuinely no repository change is warranted (e.g., already fixed on base, cannot reproduce, upstream blocker filed as a bead, or human rejected the gate). **Never** make a cosmetic or fabricated commit merely to satisfy the check, and never write placeholder text (`"none"`, `"n/a"`, `"no changes"`).

### Adjustment 5: Support `expect_commit: false` on Both Epic Phases and Tales (and Avoid the Name `no_commit`)
- **Critique:** Two small refinements to the opt-out requirement:
  1. **Tales can also be operational/verification-only** (e.g., running a live rehearsal, checking telemetry, executing a one-off migration script). Restricting the opt-out exclusively to `phases[]` creates an avoidable asymmetry.
  2. **Naming collision:** Naming the field `no_commit: true` collides with existing CLI flags (`sase init --no-commit`, `sase memory init --no-commit`) and reads ambiguously to LLMs as *"forbid this phase from committing"* rather than *"a commit is not required."*
- **Justified adjustment:** Add optional **`expect_commit: bool` (default `true`)** to both `phases[]` in epic frontmatter and top-level tale frontmatter in `sase-core`, persist it on phase beads (`IssueWire` + `PhaseAssignmentWire`, matching `size` and `model`) so `sase bead work <epic-id>` resume works identically, and allow ad-hoc prompt override via `%final:!expect_commit`.

### Adjustment 6: Wire `failed_close_recovery` + Define Explicit Rules for Deferrals, `sdd_commit`, and `%repeat`/`STOP`
- **Critique:** Three edge cases must be specified up front so enforcement neither leaks nor false-positives:
  1. **Premature bead close:** If a phase/task worker runs `sase bead close` with zero code commits and no `NO_COMMIT_REASON`, `expect_commit` fails — **`failed_close_recovery` must reopen that run-owned close** (relaxing its current *"clean/no-code completion skips"* guard specifically for `expected_commit_missing`).
  2. **Upheld commit deferrals:** If a coder edited code, submitted a valid `sase final defer` (`protected_paths`, `foreign_work`, `unsafe_content`, `belongs_to_another_turn`), and the host upheld it (`builtin@commit` status `deferred`), `expect_commit` must **pass** — the deferral is already loudly surfaced, and failing on top of it breaks `refusal: defer`.
  3. **SDD sidecar commits vs. real commits:** Only `sase stitch create` markers (`method in {"create_commit", "create_proposal", "create_pull_request"}`, `pushed is not False`, excluding `beads` sidecar) count. `method == "sdd_commit"` (bead closes/notes, auto-committed plan flips) **must never count**.
  4. **`%repeat` + `STOP`:** If `#commit` / `#propose` / `#pr` opts into `expect_commit`, a `%repeat` iteration that discovers no remaining work and calls `sase var set STOP=1` should either automatically exempt `expect_commit` (when `STOP` is truthy) or require `NO_COMMIT_REASON` alongside `STOP`. Exempting truthy `STOP` avoids breaking existing repeat loops while still allowing agents to set `NO_COMMIT_REASON` if desired.

---

## 5. Design Space Comparison: Four Implementation Architectures

| Dimension | Option A (Recommended): `builtin@expect_commit` (`after: [commit]`) + `sase var` + live `sase final context` check | Option B: Submission-bearing `builtin@expect_commit` (`no_commit_reason` in `sase final submit`, mirrored to `sase var`) | Option C: Extend `builtin@commit` via config (second `commit_required` instance) | Option D: Runner post-loop check / `commit.yml` post-step |
|---|---|---|---|---|
| **Fits `decisions:host-owned-completion`** | Yes — first-class host finalizer | Yes — first-class host finalizer | Yes, awkwardly | **No** — bypasses finalizer pipeline |
| **Happy-path overhead (when coder commits)** | Zero extra ceremony; `sase final submit` unchanged | Zero extra ceremony when dirty | Zero extra ceremony | Zero |
| **Pre-exit feedback while agent is alive** | Yes — `commit_expectation` block in `sase final context` + `/sase_final` Step 2 | Yes — `submission_required: true` in `sase final context` | Yes (via `commit` context) | **No** — only fails after turn ends |
| **Risk of excuse-fabrication in recovery turn** | **None** — fails closed without edit-forbidden recovery | **High** unless `declaration_recovery` adds special-case bypass for `expect_commit` | High if tied to `submission_required` | None |
| **Rust finalizer wire churn (`sase-core`)** | **None** for finalizer wire (`Always`, `submission_required: false` already exists); only plan/bead schema touched | Medium — new trigger or payload validation path + digest impact | Medium — config schema + second commit instance | None |
| **Prepared monitor (`no_model`) compatibility** | **Native** — `builtin@expect_commit` is in `BUILTIN_PROVIDER_REFS`, runs after `commit` in `no_model` mode | Harder — requires ensuring `no_model` accepts omitted payload once `commit` lands | Native | Broken / disconnected |
| **Composability with `%final` & custom configs** | **Excellent** — `%final:expect_commit` / `%final:!expect_commit` stacks cleanly on any `commit` instance | Excellent | **Poor** — must swap `%final:!commit,commit_required`; `%final` forbids kwargs | Poor — no `%final` control |
| **ACE `⊛ FINAL` & row chip clarity** | **Crystal clear** — `⊛✗ expect_commit` immediately distinct from git/stitch `⊛✗ commit` | Crystal clear | Ambiguous (`⊛✗ commit` conflates git failures and zero-commit runs) | No `⊛ FINAL` integration |
| **Consistency with `sase var` (`STOP`)** | **Exact match** to `STOP` precedent and Bryan's task spec | Hybrid (manifest writes var) | Needs separate mechanism | Partial |

### Why Option A Beats Option B (and Where Option B Has Real Appeal)

Option B's genuine advantage is **single-surface ergonomics**: an agent already finishing through `sase final submit` never has to remember the exact variable name `NO_COMMIT_REASON` or call a second CLI (`sase var set`), and `submission_required: true` grabs weaker models' attention more reliably than an advisory field.

However, Option B carries three real costs in SASE's current codebase:
1. It collides with `declaration_recovery.py` (which fires on any `submission_required: true` omission and explicitly forbids edits — turning a forgotten edit into a forced excuse unless you special-case the controller).
2. If an agent *does* set `sase var set NO_COMMIT_REASON=...` during its turn (as Bryan's spec and `sase_var` encourage), Option B must *still* check `NO_COMMIT_REASON` to avoid forcing duplicate submission — re-introducing Option A's var-reading logic anyway.
3. `FinalizerTriggerKindWire` in `sase-core/crates/sase_core/src/finalizer/wire.rs:158` is a closed enum (`NotTriggered`, `Always`, `DirtyRepository`, `ProviderRequested`), and `no_model` prepared monitor completion (`controller_run.py:506`) rejects missing submissions when `submission_required: true` before `builtin@commit` runs.

**Option A avoids all three problems** while retaining Option B's pre-exit awareness via the exact `unscanned_writes` pattern already established in `sase final context` + `/sase_final` Step 2. And notably, Option A does **not** close the door on Option B: if real-run telemetry later shows weaker models frequently missing `commit_expectation` in `sase final context` because `submission_required` is `false`, adding an optional `no_commit_reason` field to `sase final submit` that mirrors into `output_variables["NO_COMMIT_REASON"]` is a backward-compatible additive step.

---

## 6. Recommended Solution: Detailed Design

### 6.1 Which Agents Expect Commits (Complete Launch Census)

`expect_commit` is configured in `src/sase/default_config.yml` under `finalizers.instances`, **not** in `finalizers.defaults` (so Q&A, research, planning, review, and landing agents are never affected):

```yaml
finalizers:
  defaults: [commit]
  required: []
  instances:
    commit:
      use: builtin@commit
      after: []
      max_attempts: 2
      refusal: defer
    expect_commit:
      use: builtin@expect_commit
      after: [commit]
      max_attempts: 1
      refusal: fail
```

Because `sase_core::finalizer::selection::resolve_finalizer_plan` (`selection.rs:178-188`) transitively pulls in every `after` dependency, selecting `%final:expect_commit` guarantees `[commit, expect_commit]` in topological order, while `%final:!expect_commit` removes only `expect_commit` and `%final:none` clears both.

| Launch Path | Code Site | Emit `%final:expect_commit`? | Notes |
|---|---|---|---|
| **Approved tale coder** | `src/sase/axe/run_agent_exec_plan_accept.py:604-609` | **Yes** (unless tale frontmatter has `expect_commit: false`) | Fresh coder prompt implementing an approved `tier: tale` plan. |
| **Epic phase worker** (`xsmall`/`small`/`medium` & `large`/`xlarge`) | `src/sase/bead/work_prompt.py:175-219` (`render_multi_prompt`) | **Yes** (unless phase has `expect_commit: false`) | For `large`/`xlarge` phases (`#plan` appended), staging `plan` exempts the planner turn cleanly; if the planner bails with *neither* a plan *nor* a commit *nor* a reason, it is caught! |
| **Standalone task bead worker** | `src/sase/bead/work_prompt.py:73-101` (`render_task_prompt`) | **Yes** (same staged-`plan` exemption for `large`/`xlarge` tasks) | If a task turns out already fixed or unreproducible, `NO_COMMIT_REASON` makes that explicit. |
| **Manual `#coder:<plan>` macro** | `src/sase/macros/coder.md` | **Yes** | Explicit plan implementation macro. |
| **`#make_mentor_changes` / `#fix_hook`** | `src/sase/macros/make_mentor_changes.yml`, `fix_hook.md` | **Yes** | Explicitly asks agent to modify files and commit/propose. |
| **Rollover macros (`#commit`, `#propose`, `#pr`)** | `src/sase/macros/{commit,propose,pr}.yml` | **Recommended Yes** (with `STOP` exemption for `%repeat`; opt-out via `%final:!expect_commit`) | User explicitly declared a code-changing task. *(Flagged as Open Question #1 in case Bryan prefers limiting v1 to structured work units.)* |
| **Epic land agent (`bd/land_epic`)** | `src/sase/bead/work_prompt.py:221-252` | **No** | Clean epics routinely land with zero primary-repo commits (only bead close + plan `status: done`). |
| **Planners (`#plan`, `#epic`), research, reviews, Q&A** | Ad-hoc / macros | **No** | Analytical / non-coding agents. |

### 6.2 Adjudication Logic for `builtin@expect_commit`

`builtin@expect_commit` runs after `builtin@commit` has settled (`after: [commit]`), including during `no_model` prepared-monitor host completion (`BUILTIN_PROVIDER_REFS` adds `builtin@expect_commit`). Its evaluation order is strictly:

1. **Active staged handoff (`context.handoff is not None`):**
   - Return `status="success"` with evidence `kind="expect_commit_exempt"`, `value="staged_handoff:<kind>"`.
   - The obligation transfers to the successor turn via `%final` inheritance (§6.4).
2. **Upheld commit deferral (`commit` result status is `"deferred"`):**
   - Return `status="success"` with evidence `kind="expect_commit_exempt"`, `value="commit_deferred"`.
3. **Truthy `%repeat` stop (`STOP` output variable is truthy on a repeat slot):**
   - If the run is a `%repeat` iteration (`SASE_REPEAT_INDEX` / repeat metadata) and `is_truthy_stop_value(output_variables.get("STOP"))` is true -> return `status="success"` with evidence `kind="expect_commit_exempt"`, `value="repeat_stop"`. *(Optional — see Open Question #2.)*
4. **Qualifying commit exists in this turn or an ancestor turn of the commit-expected session span:**
   - A marker in `commit_results.json` qualifies iff:
     - `method` in `{"create_commit", "create_proposal", "create_pull_request"}` (strictly **excluding** `method == "sdd_commit"`),
     - `pushed is not False`,
     - not marked `superseded_by` without a settled successor, and
     - `repo_name != "beads"` (defensive guard against bead-sidecar-only commits).
   - **Session walk:** Start at `artifacts_dir`. If no qualifying marker is found on the current turn, follow `agent_meta.json["parent_timestamp"]` up to 32 hops within the same `agent_session` directory:
     - Pass *through* non-LLM turn shells (`turn_kind in {"monitor", "gate"}`, which carry no `finalizer_plan.json`).
     - Stop *before* any LLM turn whose `finalizer_plan.json` did **not** include `expect_commit` (ensuring a planner turn's commits never satisfy a tale coder's expectation).
   - If any qualifying commit is found -> return `status="success"` with evidence `kind="commit_verified"`, `value="<sha_or_result>"`.
5. **Substantive `NO_COMMIT_REASON` output variable exists (on current turn or within the same commit-expected span):**
   - Validate value:
     - Must be a `str` (reject booleans/ints/empty containers/null).
     - Stripped length ≥ 10 characters and not in a small boilerplate blocklist (case-insensitive: `none`, `n/a`, `na`, `nothing`, `no changes`, `no commit`, `done`, `ok`, `skipped`).
   - If valid:
     - Return `status="success"` with:
       - evidence `kind="no_commit_reason"`, `value=<reason>`,
       - a `warning` diagnostic `code="no_commit_with_reason"`, `message="No code commit was made; NO_COMMIT_REASON: <reason>"`.
     - If `SASE_BEAD_ID` is set (e.g., epic phase or task bead), best-effort append a bead note `NO COMMIT (<agent_name>): <reason>` so `bd/land_epic` and `sase bead read` always see it.
6. **Otherwise -> Fail Closed:**
   - Return `status="failed"` with `code="expected_commit_missing"` and an actionable error message naming how to resolve (either make & verify the fix, stage a `/sase_gate` or `/sase_questions`, or set `NO_COMMIT_REASON` if no change is truly warranted).
   - **Wired into `failed_close_recovery`:** Extend `src/sase/finalizers/_failed_close_recovery_assess.py` so a terminal failure with code `expected_commit_missing` is eligible for failed-close recovery even when `obligated` repositories are empty — reopening any run-owned `done` bead close with a clear `NO COMMIT FAILED:` / `STITCH FAILED:` note so downstream epic phases stay blocked and strand-escalation can kick in.

Decision ladder summary:

```text
builtin@commit settles (after: [commit])
  ├─ 1. Active staged handoff (gate / questions / monitor / pipe / plan)?
  │       └─ YES → PASS (staged_handoff_exempt; successor inherits %final:expect_commit)
  ├─ 2. builtin@commit settled as `deferred`?
  │       └─ YES → PASS (commit_deferred_exempt; deferral notice already surfaced)
  ├─ 3. Repeat slot with truthy `STOP`?
  │       └─ YES → PASS (repeat_stop_exempt)
  ├─ 4. ≥1 qualifying non-SDD commit in this turn or commit-expected session span?
  │       └─ YES → PASS (clean)
  ├─ 5. Substantive `NO_COMMIT_REASON` string in `output_variables`?
  │       └─ YES → PASS + warning diagnostic `no_commit_with_reason`
  │                + amber ACE row chip + Telegram ⚠️ callout + bead note
  └─ 6. Otherwise
          └─ FAIL (`expected_commit_missing`, no edit-forbidden recovery turn)
             + `failed_close_recovery` reopens any run-owned bead close
```

### 6.3 Live Pre-Exit Feedback in `sase final context` & `/sase_final`

In `src/sase/finalizers/_declaration_context.py` (`_context_payload`), whenever `expect_commit` is selected in `plan.entries`, emit a top-level `commit_expectation` field (outside `FinalizerContextWire`, mirroring `unscanned_writes` so `context_digest` and the Rust finalizer wire remain untouched):

```json
"commit_expectation": {
  "expected": true,
  "satisfied": false,
  "reason": "no_changes_or_prior_commits",
  "instruction": "This run expects at least one code commit, but no dirty repositories or prior session commits were found and NO_COMMIT_REASON is not set. Prefer fixing the issue safely yourself, or hand off via /sase_gate (for command approval) or /sase_questions (for ambiguity). Only if genuinely no code change should be made (never make cosmetic commits), run `sase var set NO_COMMIT_REASON=\"<specific reason>\"` and rerun `sase final context`."
}
```

When dirty repositories exist (`dirty_state.repos` has any non-SDD repo), OR a staged handoff is active, OR a prior session commit exists, OR a valid `NO_COMMIT_REASON` is already set, `commit_expectation` reports `"satisfied": true` with the corresponding `"reason"` (`"dirty_repository_pending"`, `"staged_handoff"`, `"prior_session_commit"`, `"no_commit_reason_set"`).

In `src/sase/macros/skills/sase_final.md` Step 2, add one check right alongside `unscanned_writes`:

> If `commit_expectation` is present with `satisfied: false`, follow its `instruction` (fix the issue, stage a gate/question, or set `NO_COMMIT_REASON` if no change is genuinely warranted), then repeat step 1.

Because every root turn executes `/sase_final` before returning, the live agent gets immediate feedback *before* losing tool access — while an agent that ignores `/sase_final` or refuses to explain still fails closed after the turn without an edit-forbidden excuse turn.

### 6.4 Propagating `%final` Across Multi-Turn Session Follow-Ups

To keep enforcement intact across gates, questions, monitors, pipes, escalations, and retries:

1. **Persist inherited finalizer ops in `agent_meta.json`** (`finalizers.raw_operations` is already persisted by `_invoke_setup.py:114-118`!).
2. **Copy/inherit in `create_followup_artifacts`** (`src/sase/axe/run_agent_helpers_artifacts.py`) and **re-emit in `turn_routing_prefix`** (`src/sase/turns/prompt.py`) and `build_pipe_successor_prompt` (`src/sase/axe/_run_agent_exec_pipe_shared.py`) whenever a continuation inherits the starter's work lane (`monitor`, `gate`, `questions`, `pipe`, retry, escalation) — specifically **not** across `planner -> tale coder` (which sets its own `%final:expect_commit` from the approved tale's `expect_commit` frontmatter).
3. Any explicit `%final:...` authored on the follow-up prompt replays *after* inherited operations (standard left-to-right semantics), so a human or escalation prompt can still override with `%final:!expect_commit`.

### 6.5 Per-Phase (and Tale) Opt-Out Schema in `sase-core` and `sase`

Following `decisions:rust-core-required` and the exact pattern used for `size` and `model`:

1. **`sase-core/crates/sase_core/src/plan/validate.rs`:**
   - Add `"expect_commit"` to `PHASE_FIELDS` (`phases[].expect_commit`) and `TALE_FIELDS` (top-level `expect_commit`).
   - Type: optional YAML boolean, defaulting to `true` when omitted. Non-boolean values emit a validation error (`phase-expect-commit-invalid` / `tale-expect-commit-invalid`).
   - Add a clear description to `plan_frontmatter_schema` (shown by `sase plan validate --explain`):
     *"Whether this phase is expected to produce at least one code commit (default `true`). Set `expect_commit: false` only for verification, observation, or command-only phases that do not edit repositories."*
   - Expose `expect_commit: bool` on `PlanPhaseWire` and `ValidatedPlanWire` (default `true`).
2. **`sase-core/crates/sase_core/src/bead/{wire.rs,mutation/*,work.rs}`:**
   - Add `#[serde(default = "true_for_phase_or_none")] pub expect_commit: Option<bool>` on `IssueWire` (valid on `IssueType::Phase`, rejected on `Plan`/`Task` or allowed on `Task` too — allowing on `Phase` and optionally `Task` is cleanest; absent means `true` for full backward compatibility with historical bead events!).
   - Forward `expect_commit: bool` (default `true`) on `PhaseAssignmentWire` in `build_epic_work_plan_from_issues`.
   - Support optional `--no-expect-commit` / `--expect-commit` on `sase bead create` and `sase bead update` (check `cli_rules.md` before finalizing CLI flag spelling).
3. **Python adapters in `sase`:**
   - `src/sase/sdd/plan_validate.py`: add `expect_commit: bool = True` to `ValidatedPlanPhase` and `_ValidatedPlan`.
   - `src/sase/bead/model.py`, `epic_from_plan.py`, `work_plan.py`, `work_prompt.py`: carry `expect_commit` from plan frontmatter -> phase bead -> `_PhaseAssignment` -> `render_multi_prompt` (emitting `%final:expect_commit` iff `assignment.expect_commit` is true).
   - `src/sase/axe/run_agent_exec_plan_accept.py`: read the tale plan's `expect_commit` (default `true`) and emit `%final:expect_commit` on the coder successor prompt iff true.
   - Move `sase-core-revision.txt` past the `sase-core` commit per `docs/rust_backend.md`.

### 6.6 Where Agent Instructions Should Live

Avoid bloating always-loaded core memory (`AGENTS.md`) with niche rules. Place each instruction at the exact decision point where agents act:

1. **Plan authoring (when to set `expect_commit: false`):**
   - `sase-core/crates/sase_core/src/plan/validate.rs` — authoritative schema description printed by `sase plan validate --explain` (guaranteed to be seen by every planner!).
   - `src/sase/macros/skills/sase_plan.md` (Step 3) — one bullet explaining `expect_commit: false` for verification/observation/command-only epic phases (and operational tales).
   - `sase/memory/sase_sizes.md` — under `xsmall` (which already cites observation-only phases), add one sentence noting `expect_commit: false`.
   - `docs/reference/work-units/plan-format.md` — document the field.
2. **Commit-expected agent behavior (priority ladder + `NO_COMMIT_REASON`):**
   - **Dynamic per-turn injection (DRY & authoritative):** When `finalizer_plan.json` selects `expect_commit`, inject a concise 5-line contract note into the turn's instruction bundle (via `src/sase/instructions/`) AND echo the guidance in `sase final context`'s `commit_expectation` object. This covers tale coders, epic phases, task workers, `#coder`, `#commit`, and any ad-hoc `%final:expect_commit` run from one single source of truth — without duplicating prose across six macros!
   - `src/sase/macros/skills/sase_final.md` (Step 2) — handle `commit_expectation.satisfied == false`.
   - `src/sase/macros/skills/sase_var.md` + `docs/reference/agents/output-variables.md` — document `NO_COMMIT_REASON` as a reserved output variable right next to `STOP`.
   - `src/sase/default_config.yml` (`bd/land_epic`, step 1 Verify) — add one sentence telling the land agent to specifically inspect any child phase that closed with a `NO COMMIT:` note / `NO_COMMIT_REASON` to confirm no required implementation was skipped.

### 6.7 Surfacing in ACE TUI and Telegram

To directly fulfill *"The Goal: Make it much more obvious when an agent that was probably supposed to commit do not do so"*:

1. **ACE TUI (`src/sase/ace/tui/models/finalizer_row_state.py`, `src/sase/finalizers/status_summary.py`):**
   - Propagate a compact boolean/reason hint in `FinalizerStatusSummaryWire` (e.g., when an instance settles with diagnostic code `no_commit_with_reason`, set its `headline` to `"no commit: <reason>"` and expose a low-severity glance chip below `deferred` — e.g., `no_commit` severity `1.5`, amber `WARNING_COLOR` `#FFAF5F`, rendering `⊛⊘ no-commit` on the Agents list row!).
   - On failure (`expected_commit_missing`), existing `_CHIP_SEVERITY["failed"] = 5` automatically renders red `⊛✗ expect_commit` on both the row and failed-clan cause chip!
   - Keep `OUTPUT VARIABLES` showing the full `NO_COMMIT_REASON` text in the detail header, and `⊛ FINAL` deck showing the full diagnostic and evidence.
2. **Telegram (`src/sase/axe/run_agent_runner_finalize.py`, `sase-telegram/src/sase_telegram/formatting.py`):**
   - In `run_agent_runner_finalize.py`, mirror `_deferred_commit_notes`: when `NO_COMMIT_REASON` is present (or `finalizer_result.json` has `no_commit_with_reason`), add a concise `no_commit_reason` field to `action_data` (or a structured note) so Telegram renders `✅⚠️ *<Model> Complete*` with `⚠️ *No commit:* <reason>` prominently near the top (and avoids duplicating it verbatim under generic `📤 Output Variables:`, just like `STOP` is popped at `formatting.py:1997`).
   - On `expected_commit_missing` failure, Telegram already sends the loud `❌ Failed` error notification with the reason.

### 6.8 Suggested Phased Rollout

This work splits cleanly into a 3-phase epic:
1. **Phase 1 (`sase-core` + `sase` schema & finalizer):** Add `expect_commit` to plan validation, bead wire/work plan, and `builtin@expect_commit` finalizer + `sase final context` pre-exit check + `failed_close_recovery` hook + unit/integration tests.
2. **Phase 2 (Launch wiring, session inheritance, and skills/instructions):** Wire `%final:expect_commit` into tale coders, epic phases, task beads, `#coder`/`#fix_hook`/`#make_mentor_changes` (and rollover macros if desired), propagate `%final` across inheriting follow-up turns, and update `sase_plan`, `sase_final`, `sase_var`, `sase_sizes.md`, and `bd/land_epic`.
3. **Phase 3 (TUI & Telegram surfacing):** Add amber `no-commit` chip in ACE TUI (`finalizer_row_state.py` / `status_summary.py`) and `✅⚠️` / `⚠️ No commit:` callout in `sase-telegram` + visual snapshot updates.

---

## 7. Open Decisions for Bryan

Before writing an implementation plan, four crisp design choices merit your confirmation:

1. **Should `#commit` / `#propose` / `#pr` rollover macros also enable `%final:expect_commit` by default?**
   - *Recommendation:* **Yes** (with `STOP` exemption on `%repeat` and `%final:!expect_commit` opt-out). Anyone typing `#commit` or `#pr:foo` explicitly intends a code change, and staged handoffs (`#plan #commit`) are automatically exempt until the coder runs.
   - *Alternative:* Restrict v1 to structured work units only (tale coders, epic phases, task beads, `#coder`, `#fix_hook`, `#make_mentor_changes`) and expand to `#commit`/`#propose`/`#pr` after observing soak.
2. **On `%repeat` chains, should a truthy `STOP` satisfy `expect_commit` automatically, or still require `NO_COMMIT_REASON`?**
   - *Recommendation:* Truthy `STOP` satisfies `expect_commit` automatically so existing repeat loops don't break, while still permitting `NO_COMMIT_REASON` when helpful.
3. **Should `NO_COMMIT_REASON` be set exclusively via `sase var set NO_COMMIT_REASON=...` (Option A), or also accepted directly inside `sase final submit` (Option B hybrid)?**
   - *Recommendation:* **Option A** first (zero Rust finalizer wire churn, no `declaration_recovery` excuse-coercion trap, clean `sase final context` live check). Revisit Option B only if telemetry shows models frequently ignoring `commit_expectation` when `submission_required: false`.
4. **Should `builtin@expect_commit` automatically append a `NO COMMIT (<agent>): <reason>` note to `SASE_BEAD_ID` when an assigned-bead agent settles via `NO_COMMIT_REASON`?**
   - *Recommendation:* **Yes** — it guarantees `bd/land_epic` and `sase bead read` always see zero-commit phases without relying on the phase worker remembering to duplicate the reason into its close note.
