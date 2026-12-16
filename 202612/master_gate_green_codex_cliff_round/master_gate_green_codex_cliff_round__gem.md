# Highest-Impact SASE Task Beads: Independent Triage, Root-Cause Verification, and Sequential Epic Recommendation

**Date:** 2026-12-16
**Baseline commit:** `9e7f0e4305` (`master`)
**Active task-bead corpus audited:** 524 active task beads (`511 ready`, `10 open`, `3 snoozed`: `198 bug`, `147 feature`, `113 flake`, `31 memory`, `21 ci`, `7 untyped`, `7 flag` [0 due]) alongside 257 active plan/phase beads, 7-day and 30-day `sase tool` failure telemetry, live `athena` runtime logs, and targeted reproduction against `HEAD`.

---

## 1. Executive Summary & Recommended Round Size

SASE's task-bead backlog stands at **524 active tasks**, while `athena` telemetry over the last 7 days shows **`sase tool run check` failing 112 of 181 runs (61.9% failure rate) with P50 = 17m 57s and P90 = 44m 22s**, **Master Gate deterministically red on every push** (three Python 3.12 / `pytest-xdist` test failures), **two Codex catalog models retiring in 7 days (`2026-12-23`)**, and **every agent launch paying 25.6s median / 59.3s p90 / 260.3s max bootstrap latency** due to a self-invalidating 18.8s locked rebuild of a 52.09 MB `agent_name_registry.json`.

### Recommended Scope for This Round

- **Primary Recommendation:** **17 verified task beads across 10 strictly sequential phases** (all 100% inside the primary `sase` repo, zero `sase-core` pin ratchets, zero overlap with active epics such as `sase-1yx` Bob→SASE loop, `sase-12w`, `sase-1hi`, `sase-yy`, or `sase-1ah`).
  - Phase size distribution: **2 Small, 5 Medium, 3 Large** — right inside the proven throughput envelope of the recent sequential bug epic `sase-1xe` (9 sequential phases closing 10 task beads, 2 Small / 5 Medium / 2 Large, landed cleanly in ~16 hours on 2026-12-12/13).
  - Grouping tightly coupled beads that modify the exact same file or subsystem (e.g., the four deterministic CI/socket test fixes in Phase 1; `sase-1yr` + `sase-1l0` in `providers.codex` of `models.yml` in Phase 5) lets 10 focused sequential phases close **17 task beads** without bloating phase count or rebase drift.
- **Natural 8-Phase Alternative Cut Line (15 task beads):** If the planner prefers to keep the `src/sase/agent/names/` registry work (`#16 sase-1z7` + `#17 sase-1wo`) in a dedicated 2-phase follow-up epic—for example to present a `Plan Decision` on whether `agent_name_registry.json` should stay compact JSON with incremental updates or move to SQLite/Rust under the Rust Core Backend Boundary—stop Round 1 cleanly after **Phase 8 (15 task beads)** and optionally add a small Phase 9 for `#18 sase-1xg` + `#19 sase-1xf` before the **2026-12-26** Footprint deletion cutoff.
- **Bonus Zero-Code Hygiene Verification for the Epic Lander:** Live verification against `HEAD` proved **6 high-profile open task beads are already fixed or superseded on `master`** (`sase-1wc`, `sase-1uv`, `sase-175`, `sase-v6`, `sase-1qj`, and happy-path `sase-1w5`). None of them should consume an epic phase; Section 6 documents the exact commits and live test results so the lander (or a quick triage sweep) can audit and close them cleanly.

---

## 2. Empirical Baseline & Ranking Methodology

Every shortlisted candidate was verified on `HEAD` (`9e7f0e4305`) through source inspection, `git log`, targeted `pytest` runs, and live `athena` telemetry (`sase tool stats -t check`, `sase tool failures -d 7/-d 30 -j`, `~/.sase/logs/tui_launch_timing.jsonl`, `~/.sase/logs/tui_stalls.jsonl`, `~/.sase/tools/runs.sqlite`, `~/.codex/models_cache.json`, and 539 recent `agent_meta.json` records from Dec 12–16).

### Key Live Measurements Driving the Ranking

| Signal | Live Measurement on `athena` / `HEAD` (`2026-12-16`) | Governing Beads |
|---|---|---|
| `just check` failure rate (7d) | **112 FAIL / 64 OK / 3 CENS** of 181 runs (**61.9% fail**); P50 `17m 57s`, P90 `44m 22s` | `sase-1v2`, `sase-1vx`, `sase-1vm`, `sase-1zd`, `sase-1yt` |
| #1 active pytest failure (7d & 30d) | `test_auto_refresh_merge_live_hints_and_warmup_release_obsolete_payloads`: **16 runs / 15 agents (7d)**; **44 runs / 42 agents (30d)**; `+1=10` | `sase-1v2` (+ sister `sase-1vx`, 3 runs/7d) |
| #2 active pytest failure (7d) | `test_run_host_registers_for_its_lifetime_and_removes_on_exit`: **5 runs / 4 agents (7d)**; kills xdist worker `gwN` via SIGTERM | `sase-1vm` |
| Triage owner-lookup timeout | `gather_owner_candidates` takes **0.50–0.67s idle** (`0.563s` in `triage_owner_candidates` for 349 candidates) vs **1.0s cap**, running sequentially last; timed out in **13/60 (22%)** recent failed checks | `sase-1zd` |
| Master Gate CI status | **Deterministically RED on every push** (3 Python 3.12 / newer `pytest-xdist` test failures confirmed unfixed on `HEAD`) | `sase-1xs`, `sase-1xt`, `sase-1yg` |
| Hard external calendar cliff | `gpt-5.6-sol` & `gpt-5.6-terra` retire **`2026-12-23T20:00:00Z` (7 days away)** in `~/.codex/models_cache.json`; replacements missing from `models.yml`; `codex.tiers.small` still `codex-mini-latest` (HTTP 400) | `sase-1yr`, `sase-1l0` |
| `sase_core_rs` concurrent-import window | `missing_binding` hit **25 check runs / 21 agents (30d)**; `Justfile:1350` cached-wheel branch still uses non-atomic `uv pip install --reinstall-package sase-core-rs` | `sase-1xk` |
| Agent runner bootstrap latency | Across **539 launches (Dec 12–16)**: **p50 = 25.6s, p90 = 59.3s, p95 = 83.1s, max = 260.3s** (`315/539 > 20s`). `agent_name_registry.json` is **52.09 MB (36,533 entries)**; `tui_launch_timing.jsonl` shows **18.8s stale rebuilds inside 21.1s `registry_lock_hold`** | `sase-1wo`, `sase-1z7` |
| Leaked lock files in `ace-run/` | **3,577 of 3,583 entries (99.83%)** in `gh_sase-org__sase/artifacts/ace-run/` are leaked `..gate-turn-*`/`..monitor-start-*`/`..gate-shell-*` files | `sase-1hl` (Round 2 #19) |
| Footprint deletion cliff | `tui:machines.show_agents` scheduled for deletion review **`2026-12-26` (10 days away)** solely because its only default key (`Enter`) is consumed by `OptionList` | `sase-1xg` (Round 2 #18) |

### Five Ranking Axes

1. **Compounding Daily Blast Radius:** How many agent turns, CI runs, or operator workflows per week are degraded right now.
2. **Hard External Deadlines:** Calendar cliffs that break live invocations or decisions if missed (`2026-12-23` Codex retirement; `2026-12-26` Footprint deletion).
3. **Silent Data-Loss / Correctness / Safety Severity:** Concurrent file loss, silent 24h gate expiry, permanently dropped escalation gates, cross-project agent-name collisions, or non-atomic native extension swaps.
4. **Sequential Epic Leverage (Order Matters):** Fixing Master Gate CI reds, triage timeouts, and the #1/#2 check-lane flakes **in Phases 1–4** directly speeds up and de-risks Phases 5–10 and the epic lander.
5. **Containment & Zero Active-Epic Collision:** Pure `sase`-repo changes with confirmed root causes on `HEAD` and no collision with active epics (`sase-1yx`, `sase-12w`, `sase-1hi`, `sase-yy`, `sase-1ah`, stranded `sase-1ra`).

### Governing SASE Decisions

All recommendations below conform to:
- `decisions:ci-two-speed-split` (Master Gate is the per-SHA fast gate; keeping it green is prerequisite to catching regressions on push)
- `decisions:check-full-is-explicit` (phases and the epic lander verify with `sase tool run check` + focused tests; never run `just check-full` unless explicitly instructed)
- `decisions:triage-annotates-does-not-change-exit-codes` (owner-candidate matching supplies routing pointers without altering exit codes or `KNOWN`/`FLAKY` witness rules)
- `decisions:size-alias-effort-ladder` (Codex catalog reconciliation preserves the effort-ladder and multi-provider alias invariants)
- `decisions:gates-never-block` & `decisions:handoffs-end-through-host-completion` (turn-backed gates must honor wait-forever semantics when `gate_timeout_seconds` is omitted)
- `decisions:escalation-floors` (withheld human boundaries must not be permanently lost on a transient gate-creation failure)
- `decisions:rust-core-required` (atomic native wheel swap must never expose a `missing_binding` window during `rust-install`)
- `decisions:global-install-is-human-only` (the epic lander must not run `just install`/`just install-dev` directly; propose any post-landing host reinstall via `/sase_gate`)

---

## 3. Ranked Task Beads for Round 1 (In Sequential Work Order)

The table below lists all **17 Round-1 task beads in exact sequential work order**, mapped onto **10 strictly sequential phases** (Phase `N+1` depends on Phase `N`).

| Rank | Bead ID | Type | Bead Size | Phase (Suggested Size) | Summary & Verified Impact |
|---:|---|---|---|---|---|
| **1** | `sase-1xs` | `ci` | `S` | **Phase 1 (`small`)** | Master Gate red every push: `ShardScheduling.add_node_collection` rejects 4th arg `group_names` from newer `pytest-xdist` |
| **2** | `sase-1xt` | `ci` | `S` | **Phase 1 (`small`)** | Master Gate red every push: `test_escalate_help_documents_sorted_options` asserts Py 3.13 argparse format on Py 3.12 shards |
| **3** | `sase-1yg` | `ci` | `S` | **Phase 1 (`small`)** | Master Gate red every push: `test_coordinated_writers_keep_unique_child_ids` fails on Py 3.12 (`flush of closed file`) |
| **4** | `sase-1w6` | `ci` | `S` | **Phase 1 (`small`)** | Deterministic live failure on `HEAD`: `test_scaled_suite_runs_share_capacity_and_release_after_sigkill` (`OSError: AF_UNIX path too long`) |
| **5** | `sase-1zd` | `bug` | `M` | **Phase 2 (`medium`)** | Triage owner-candidate lookup times out in **22% (13/60)** of failed checks (`0.50–0.67s` idle vs `1.0s` cap, sequential last), stripping `possible owner` pointers |
| **6** | `sase-1yt` | `bug` | `S` | **Phase 2 (`medium`)** | `tests/_tmp_leak_guard.py` lacks `bob-sase-*`, turning passing 25-min full checks red when concurrent `bob-sase` packaging runs |
| **7** | `sase-1v2` | `flake` | `L` | **Phase 3 (`large`)** | **#1 active check killer:** **16 runs / 15 agents (7d); 44 runs / 42 agents (30d); `+1=10`** — `FinalizerInventoryWorkerResult` SAVEALL leak |
| **8** | `sase-1vx` | `flake` | `L` | **Phase 3 (`large`)** | Sister TUI SAVEALL GC flake (**3 runs / 3 agents in 7d**): `74 Strip / 518 FIFOCache` leak in `test_countdown_tick_repaint_leaves_no_strip_or_fifocache_garbage` |
| **9** | `sase-1vm` | `flake` | `L`→`S` | **Phase 4 (`small`)** | **#2 active check killer (5 runs / 4 agents in 7d):** `_stopper` sends `SIGTERM` in `finally:` and kills pytest-xdist worker `gwN` |
| **10** | `sase-1yr` | `bug` | `L`→`M` | **Phase 5 (`medium`)** | **Hard cliff `2026-12-23` (7 days):** `gpt-5.6-sol`/`terra` retire; `models.yml` misses `gpt-6.2-sol`, `gpt-6.2-astra`, `gpt-6.1-terra`, `gpt-6-sol` |
| **11** | `sase-1l0` | `bug` | `S` | **Phase 5 (`medium`)** | `providers.codex.tiers.small` still maps to `codex-mini-latest`, rejected with **HTTP 400** on ChatGPT-account auth |
| **12** | `sase-1z6` | `bug` | `S` | **Phase 6 (`medium`)** | Turn-backed gates omitting `gate_timeout_seconds` silently time out after 24h (`model_request.py:336`), contradicting `/sase_gate` |
| **13** | `sase-1xd` | `bug` | `M` | **Phase 6 (`medium`)** | Withheld escalation boundary permanently lost after one transient `OSError` (`gate_turn/transaction.py:274-292`) |
| **14** | `sase-1xk` | `bug` | `M` | **Phase 7 (`medium`)** | `Justfile:1350` cached-wheel `uv pip install --reinstall-package sase-core-rs` hides `sase_core_rs` from concurrent imports (**25 `missing_binding` hits / 30d**) |
| **15** | `sase-1yj` | `bug` | `L` | **Phase 8 (`large`)** | Proven concurrent data loss / `FileNotFoundError` in 4 shared-temp-name atomic writers (SDD records, commit checkpoints, finalizer declarations, file hooks) |
| — | *Natural cut* | — | — | *Optional Round-1 break* | *Phases 1–8 close **15 beads** if the planner prefers a standalone 2-phase epic for the `agent_name_registry` pair below* |
| **16** | `sase-1z7` | `bug` | `L`→`M` | **Phase 9 (`medium`)** | Agent-name allocation re-mints names of purged/archived runs (`1mq`, `research.60`), corrupting `agent:*` refs and `CREATED BY` links across projects |
| **17** | `sase-1wo` | `bug` | `L` | **Phase 10 (`large`)** | **25.6s p50 / 59.3s p90 / 260.3s max bootstrap delay** on every launch (`n=539`): self-invalidating 18.8s locked rebuild of 52 MB `agent_name_registry.json` |

---

## 4. Detailed Phase-by-Phase Technical Dossiers & Verification Criteria

### Phase 1 — Turn Master Gate CI & Suite-Gate Deterministically Green (`small`)
**Closes:** `#1 sase-1xs`, `#2 sase-1xt`, `#3 sase-1yg`, `#4 sase-1w6`
**Governing decisions:** `decisions:ci-two-speed-split`, `decisions:check-full-is-explicit`

1. **`sase-1xs`** — `tests/_contention_shards.py:90` defines:
   ```python
   def add_node_collection(self, node: Any, collection: Sequence[str]) -> None:
   ```
   Newer `pytest-xdist` installed in hosted CI invokes `add_node_collection(node, collection, group_names)`, raising `TypeError` on every Master Gate push. Accept an optional `group_names: Any = None` (or `*args` / `group_names: Sequence[str] | None = None`) and add a unit test calling the 4-arg signature directly so local older xdist also covers it.
2. **`sase-1xt`** — `tests/test_agent_escalate_cli.py:57` hardcodes `"-p, --plan FILE"` (Python 3.13+ `argparse` format). Python 3.12 CI shards emit `"-p FILE, --plan FILE"`. Match both formats (or inspect the parser option strings / regex `-p(?: FILE)?, --plan FILE`) while keeping the sorted-options invariant intact.
3. **`sase-1yg`** — `tests/test_bead/test_beads_db_single_owner.py:457,466` closes `proc.stdin.close()` and then calls `proc.communicate(timeout=timeout)`. On Python 3.12, `subprocess.Popen.communicate()` flushes `self.stdin` when non-`None`, raising `ValueError: flush of closed file`. Set `proc.stdin = None` immediately after `proc.stdin.close()` (or pass input via `communicate(input=...)`).
   - *Coordination note:* Epic `sase-1tc` originally introduced this test, but all five `sase-1tc` phases are closed and its lander has been inactive since Nov 28; `sase-1xx.land` filed `sase-1yg` standalone so Master Gate is not held red indefinitely.
4. **`sase-1w6`** — `tests/test_suite_gate_scaled_integration.py:222` builds `socket_path = tmp_path.parent / f"sg-{os.getpid()}.sock"`, which still inherits the long agent `TMPDIR` root and failed live on `HEAD` with `OSError: AF_UNIX path too long`. Create a private short temp directory (e.g., `tempfile.mkdtemp(prefix="sg-", dir="/tmp")`) with guaranteed `finally` cleanup, matching the federation precedent (`45bcf6fe39`).

**Why first:** Master Gate is currently red on every push, blinding per-SHA regression detection for every subsequent phase. Fixing all four in Phase 1 (~40 lines in `tests/`, zero runtime risk) turns Master Gate green before any production code changes land.

**Lander verification:** Run all four targeted tests on `HEAD` (including verifying `sase-1w6` passes under the workspace's real long `TMPDIR` and `sase-1xs` exercises the 4-arg `add_node_collection` signature); confirm Master Gate turns green on push.

---

### Phase 2 — Fix Failure-Triage Owner Timeouts & `bob-sase-*` Temp-Leak False Positives (`medium`)
**Closes:** `#5 sase-1zd`, `#6 sase-1yt`
**Governing decisions:** `decisions:triage-annotates-does-not-change-exit-codes`

5. **`sase-1zd`** — In `src/sase/tool/executor_triage.py:36-37,77-102,396-423`, `settle_failure_triage` runs four independent optional gatherers **sequentially** inside `_TRIAGE_BUDGET_SECONDS = 5.0`, each capped at `_TRIAGE_GATHERER_SECONDS = 1.0`, with `owner candidates` **last**.
   - **Live verification on `HEAD`:** Even on an idle host, `gather_owner_candidates` (`src/sase/tool/triage_inputs.py:322-352`) took **0.49–0.67s** (`0.048s` `resolve_beads_location` + `0.563s` Rust `triage_owner_candidates` returning 349 candidates), leaving only ~0.35s headroom. Under `just check` load (`load1` 20–119), it exceeded 1.0s in **13 of 60 (22%) recent failed check runs**, stripping `possible owner` pointers from live failures like `sase-1v2` and `sase-1vm`.
   - **Fix direction (pure Python):** Dispatch the four independent gatherers concurrently (e.g., bounded `ThreadPoolExecutor(max_workers=4)` or daemon threads started together against the shared deadline) and raise the owner-candidates per-gatherer cap (e.g., sharing the remaining total budget up to ~4.0–4.5s, or slightly raising `_TRIAGE_BUDGET_SECONDS` if needed under load). Keep fail-open semantics and do not alter exit codes or `KNOWN`/`FLAKY` witness rules (`decisions:triage-annotates-does-not-change-exit-codes`).
6. **`sase-1yt`** — `tests/_tmp_leak_guard.py` (`FOREIGN_ENTRY_PATTERNS`) does not include `bob-sase-*` (confirmed absent on `HEAD`). Because active epic `sase-1yx` runs `bob-sase` dist/venv/gate/smoke builds on the same host, overlapping `just check` runs pass all 66,000+ tests and still fail `UNKNOWN` on `bob-sase-*` entries under `~/.cache/sase/tmp`. Add `bob-sase-*` to `FOREIGN_ENTRY_PATTERNS` with unit coverage in `tests/test_tmp_env_leak_guard.py`.

**Lander verification:** Run triage unit tests (`tests/tool/`) plus a simulated slow-gatherer test proving `owner candidates` succeeds above 1.0s while running concurrently with ancestry/baseline/selection gatherers; run `tests/test_tmp_env_leak_guard.py`.

---

### Phase 3 — Eliminate the #1 Active Check-Lane Flake & Sister TUI GC Leak (`large`)
**Closes:** `#7 sase-1v2`, `#8 sase-1vx`
**Governing decisions:** `decisions:check-full-is-explicit`

7. **`sase-1v2`** (`+1=10`, **16 failed runs / 15 agents in 7d; 44 runs / 42 agents in 30d**) — `tests/ace/tui/test_refresh_warmup_gc.py::test_auto_refresh_merge_live_hints_and_warmup_release_obsolete_payloads` intermittently finds 1 leftover `FinalizerInventoryWorkerResult` in `gc.garbage` during `measure_cycle_garbage_async` (`tests/ace/tui/_gc_cycles.py:176-199`).
   - **Verified mechanism:** `_await_startup_workers` (`test_refresh_warmup_gc.py:328-365`) already tries to wait for startup `prompt-finalizers` workers and widget `_finalizer_inflight` flags before entering SAVEALL. However:
     1. `_finalizer_inventory_applied(app)` returns `True` as soon as *any single* prompt widget has `_finalizer_inventory is not None`, potentially missing a second prompt widget's pending worker or result.
     2. More fundamentally, Textual's thread-worker `active_worker` `ContextVar` / pooled `asyncio` default executor thread frame can pin a finished startup worker's reference cycle (`Worker` → `_result` → `FinalizerInventoryWorkerResult`) until a *later* executor task reuses that worker thread *during* `produce()` inside the SAVEALL window—causing startup residue to become collectible right inside the measured window!
8. **`sase-1vx`** (`+1=1`, **3 failed runs / 3 agents in 7d**) — `tests/ace/tui/test_countdown_tick_gc.py::test_countdown_tick_repaint_leaves_no_strip_or_fifocache_garbage` intermittently finds `74 Strip / 518 FIFOCache` in `gc.garbage` under parallel xdist load, while passing 3/3 serially. Its own evidence notes the exact same cross-test / pooled-thread `active_worker` / unguarded `Strip` cycle retention mechanism (check also whether `install_textual_cycle_guards()` in `src/sase/ace/tui/util/textual_cycle_guards.py` misses a Strip cache path or whether prior widgets/workers on the xdist worker leave cycles released during SAVEALL).

**Why paired in Phase 3:** Together these two `DEBUG_SAVEALL` TUI tests caused **19 failed check runs across 18 distinct agents in just 7 days** (~17% of all check failures on `athena`). Fixing the shared Textual worker/SAVEALL isolation defect before Phases 4–10 immediately removes the #1 cause of wasted 18–44 minute check retries.

**Lander verification:** Confirm the root cause is fixed without weakening any payload/cycle assertions (do **not** silently filter `FinalizerInventoryWorkerResult` or `Strip` out of the assertion!); run a high-concurrency xdist stress repeat (`-n 8` or `-n 14`, 10+ iterations under synthetic load) on both modules plus `sase tool run check`.

---

### Phase 4 — Eliminate the #2 Active Check-Lane Flake (xdist Worker SIGTERM Crash) (`small`)
**Closes:** `#9 sase-1vm`
**Governing decisions:** `decisions:check-full-is-explicit`

9. **`sase-1vm`** (`+1=1`, **5 failed runs / 4 agents in 7d**) — `tests/service/test_service_host_registry.py::test_run_host_registers_for_its_lifetime_and_removes_on_exit` crashes pytest-xdist worker `gwN`.
   - **Verified exact bug (`tests/service/test_service_host_registry.py:214-225`):**
     ```python
     def _stopper() -> None:
         try:
             assert _wait_for(lambda: bool(_live_service_hosts()), timeout=10)
             seen.extend(_live_service_hosts())
         finally:
             os.kill(os.getpid(), signal.SIGTERM)
     ```
     `stopper.start()` runs **before** `run_host()` installs its `SIGTERM` handler, and the `finally:` block unconditionally sends `SIGTERM` to `os.getpid()` even if `_wait_for(..., timeout=10)` timed out or `run_host()` has not yet installed (or has already restored) its signal handler. With the default `SIGTERM` disposition, Python terminates the entire pytest-xdist worker process.
   - **Fix:** Wait on an explicit `LOAD_TOLERANT_TIMEOUT` and verify that both registration *and* the host's signal handler are active (or drive shutdown through the host's own stop event / only signal when the host is confirmed armed, using a dedicated helper so a timeout raises a clean `AssertionError` instead of killing the worker).

**Lander verification:** Stress-run `tests/service/test_service_host_registry.py` repeatedly under parallel load (`-n 8`), plus verify the timeout failure path produces a normal pytest failure rather than terminating the worker.

---

### Phase 5 — Reconcile Codex Model Catalog Before the `2026-12-23` Retirement Cliff (`medium`)
**Closes:** `#10 sase-1yr`, `#11 sase-1l0`
**Governing decisions:** `decisions:size-alias-effort-ladder`

10. **`sase-1yr`** (**Hard external deadline: `2026-12-23T20:00:00Z` — 7 days away**) — Verified live against `~/.codex/models_cache.json` and `src/sase/llm_provider/models.yml:199-237`:
    - `gpt-5.6-sol` retires `2026-12-23T20:00:00Z` (upgrade target: `gpt-6.2-sol`) and `gpt-5.6-terra` retires `2026-12-23T20:00:00Z` (upgrade target: `gpt-6.1-terra`), yet both remain cataloged in `models.yml` and pinned across fixtures/docs/tests.
    - Live Codex models `gpt-6.2-sol`, `gpt-6.2-astra`, `gpt-6.1-terra`, and `gpt-6-sol` are missing from `models.yml` (so bare names misroute to Claude and they have no picker row or short alias).
11. **`sase-1l0`** — `src/sase/llm_provider/models.yml:237` still maps `providers.codex.tiers.small: codex-mini-latest`, which `codex-cli` rejects with **HTTP 400** under ChatGPT-account auth. Re-point `codex.tiers.small` to a ChatGPT-account-supported small model (e.g., `gpt-6-luna`, matching `@xsmall`/`@small`/`@medium`) while keeping `decisions:size-alias-effort-ladder` and model-policy checks green.

**Why paired:** Both beads edit the exact same `providers.codex` block in `src/sase/llm_provider/models.yml` plus its test fixtures and docs.

**Lander verification:** Confirm `gpt-5.6-sol`/`gpt-5.6-terra` retirement handling and new `gpt-6.2-sol`/`gpt-6.2-astra`/`gpt-6.1-terra`/`gpt-6-sol` entries match `~/.codex/models_cache.json`, `codex.tiers.small` no longer resolves to `codex-mini-latest`, and `just check` (including the `model policy` and `docs` stages) passes cleanly.

---

### Phase 6 — Stop Silent Human-Gate Loss (24h Timeout & Escalation Republish Lockout) (`medium`)
**Closes:** `#12 sase-1z6`, `#13 sase-1xd`
**Governing decisions:** `decisions:gates-never-block`, `decisions:handoffs-end-through-host-completion`, `decisions:escalation-floors`

12. **`sase-1z6`** — Verified live at `src/sase/notification_gates/model_request.py:336`:
    ```python
    timeout = GATE_TURN_DEFAULT_TIMEOUT_SECONDS
    ```
    Whenever a turn-backed gate omits `gate_timeout_seconds`, it silently receives an 86,400s (24h) timeout, directly violating the `/sase_gate` contract ("omit it only when the request should remain pending until it is answered or cancelled"). Multi-day human approvals (e.g., `tailnet-34.2`, weekend plans, Bob-loop gates) silently expire. Preserve `None` (no timeout) when `gate_timeout_seconds` is omitted, while keeping explicit timeouts validated and enforced across gate-turn runtime/reconciliation.
13. **`sase-1xd`** — Verified live at `src/sase/gate_turn/transaction.py:274,292` (`_finish_existing_gate_turn`): when an escalation republish (`src/sase/agent/_escalation_publish_orchestrator.py`) hits a single transient `OSError` / lock timeout during `create_gate`, `publish_gate_turn` settles the derived incident gate id as `failed` with no bundle; every subsequent chop pass finds that same id and refuses it with `"request id already belongs to a failed gate turn that never published"`. The human never receives the withheld question or plan, and the chop stays permanently in `check_error`. Add bounded retry/recovery for failed unpublished escalation gate attempts (without unbounded failed-row spam on persistent errors).

**Lander verification:** Verify turn-backed gate creation with omitted `gate_timeout_seconds` persists `None` and does not time out after 24h; verify the `sase-1xd` repro (injecting a one-shot `OSError` in `create_gate` on an escalation incident) recovers cleanly on pass 2 and bounds persistent failures.

---

### Phase 7 — Close `sase_core_rs` Cached-Wheel Concurrent-Import Disappearance Window (`medium`)
**Closes:** `#14 sase-1xk`
**Governing decisions:** `decisions:rust-core-required`, `decisions:global-install-is-human-only`

14. **`sase-1xk`** — Verified live at `Justfile:1348-1350`:
    ```sh
    if [ -n "$cached_wheel" ]; then
        printf "[rust-install] Installing cached sase_core_rs wheel from %s.\n" "$cached_wheel";
        uv pip install --python "{{ VENV }}/bin/python" --reinstall-package sase-core-rs "$cached_wheel";
    ```
    `uv pip install --reinstall-package` uninstalls the old `sase_core_rs` before installing the new wheel, leaving a disappearance window (reproduced by `sase-1xe.2` as 148 import errors in 1,483 concurrent imports). In 30-day `athena` telemetry, `missing_binding` hit **25 check runs across 21 agents**, and `test_dev_install_over_a_regular_wheel_never_hides_the_module` still appeared 3 times in 7d failures. `src/sase/dev_update/native_swap.py` and `tools/dev_install_sase_core_rs` already implement the atomic swap for source builds; route the cached-wheel install branch through the same atomic swap mechanism (updating metadata/dist-info cleanly without deleting the active `.so` first).

**Lander verification:** Run the concurrent-importer reinstall stress test (reproducing `sase-1xk`'s 40 reinstalls × 6 looping importers) and confirm 0 import errors on the cached-wheel path; do not run `just install` globally (`decisions:global-install-is-human-only`).

---

### Phase 8 — Stop Proven Concurrent File Loss in Shared-Temp-Name Atomic Writers (`large`)
**Closes:** `#15 sase-1yj`

15. **`sase-1yj`** — Verified live on `HEAD` at all four critical sites:
    - `src/sase/sdd/_store_records.py:112`: `temp_path = record_path.with_name(f".{record_path.name}.tmp")` (fixed name — 278/600 `FileNotFoundError` under 2 concurrent processes)
    - `src/sase/workflows/commit/checkpoint.py:128`: `tmp = target + ".tmp"` (fixed name — 265/600 saves silently dropped with only a warning!)
    - `src/sase/finalizers/declaration_store.py:410`: `tmp_path = path.with_name(f".{path.name}.{os.getpid()}.tmp")` (PID-only — 580/1,200 `FileNotFoundError` across threads)
    - `src/sase/file_hooks/runner.py:37`: `temp_path = path.with_suffix(f"{path.suffix}.{os.getpid()}.tmp")` (PID-only — 722/1,200 `FileNotFoundError` across threads)
    - **Fix direction:** Replace these four broken writers—and audit/consolidate the remaining private atomic-write copies onto one stdlib-only shared unique-temp atomic writer (`tempfile.mkstemp` in target directory + `os.fsync` + `os.replace` + directory fsync where required, preserving deliberate caller error/fsync contracts, and adding retired helper names to the shared-utility lint guard).

**Lander verification:** Run multi-process and multi-thread stress tests on all four named writers (zero `FileNotFoundError`, zero dropped saves, valid JSON on every read) and verify `lint (shared utilities)` passes cleanly.

---

### Phase 9 — Prevent Agent-Name Reuse After Purge or Archive (`medium`)
**Closes:** `#16 sase-1z7`

16. **`sase-1z7`** — Verified in `src/sase/agent/names/_registry.py:260-307` and `_auto.py:43-63`: `rebuild_name_registry()` reconstructs `entries` strictly from surviving on-disk artifact directories and dismissed bundles, with **no durable monotonic high-water mark** and no preservation of purged/archived names. When the `dev-1.2` purge archived/removed old runs and rebuilt the index, SASE re-minted `1mq` (while the counter was past `1n4`) and `research.60` (while past `research.9f`), causing historical `agent:1mq` / `agent:research.60` refs, bead `CREATED BY` links, and chat lookups to resolve to the wrong run in a different project.
    - **Fix direction:** Persist durable monotonic high-water marks (for the `@` auto-name namespace and template namespaces like `research.@`) in `agent_name_registry.json` (preserving/advancing them across every rebuild, never shrinking on purge/archive) and include dismissed-agent identity records as reservation sources during rebuilds.
    - **Why BEFORE Phase 10 (`sase-1wo`):** Establishes the monotonic-allocation invariant and registry envelope fields *first* so Phase 10 can optimize registry validation and writes without weakening collision safety.

**Lander verification:** Add regression tests that mint names, purge/delete their local artifact directories, trigger `rebuild_name_registry()`, and assert the next allocated auto and template names advance strictly past the prior high-water mark (never reusing purged names).

---

### Phase 10 — Eliminate 25.6s Median Agent Runner Bootstrap Latency (`large`)
**Closes:** `#17 sase-1wo`

17. **`sase-1wo`** — **Highest runtime wall-clock tax in the entire backlog**, verified live on `athena`:
    - Across **539 launches (Dec 12–16)**, `booted_at → booting` latency was **p50 = 25.6s, p90 = 59.3s, p95 = 83.1s, max = 260.3s** (`315/539 > 20s`, worse than the Dec 4–6 baseline of 23.7s p50 / 41.6s p90 / 94.0s max). At ~108 launches/day, this burns **~50 minutes/day (~5.8 hours/week)** of blocked wall clock and trips fixed bootstrap ack timers.
    - **Verified smoking-gun root cause (code + `~/.sase/logs/tui_launch_timing.jsonl`):**
      1. **`agent_name_registry.json` is 52.09 MB (36,533 entries)**; `_source_signature()` (`src/sase/agent/names/_registry_store.py:305-359`) walks and hashes **106,386 paths** (`1.56–2.97s` per `registry_source_proof`).
      2. **Self-invalidation feedback loop:** A newly spawned agent runner creates its `artifacts/ace-run/YYYYMM/DD/<ts>/` directory *before* `extract_directives_and_write_meta` calls `resolve_agent_identity()`. That brand-new directory changes `_source_signature()`, causing `_registry_file_is_stale()` (`_registry_store.py:292`) to return `True` and trigger `rebuild_name_registry()`.
      3. **Lock-inversion bug:** `rebuild_name_registry()` (`_registry.py:222`) documents *"Source parsing happens outside the allocation lock"*, **but `resolve_agent_identity()` (`src/sase/axe/run_agent_directive_identity.py:113,119`) already holds the re-entrant `agent_name_allocation_lock()` before calling `get_next_auto_name()` → `_load_registry_for_reservations()` → `rebuild_name_registry()`!** Consequently, the **18.8-second full source scan runs entirely inside `registry_lock_hold` (measured `21.07s` in `tui_launch_timing.jsonl`)**, serializing every concurrent launch (swarms, epics, recoveries) behind it!
      4. **Avoidable write/re-proof bloat inside the lock:** `write_registry()` (`_registry_store.py:240,254`) formats 52 MB with `indent=2, sort_keys=True` (~13.2 MB of pure whitespace; `1.2–1.4s` write), and `registry_data()` (`_registry_store.py:271`) recomputes `_source_signature()` again inside the lock.
    - **Fix direction (bounded pure-Python phase):**
      1. Stop treating newly created/unclaimed `artifacts_dir` (and routine concurrent launch dirs) as full-rebuild triggers—either fingerprint/update incrementally or scope `source_signature` staleness proof without re-walking unchanged historical day/month shards on every launch.
      2. Fix the lock inversion: perform any necessary source-staleness check or unlocked rebuild *before* acquiring `agent_name_allocation_lock()`, never running an 18.8s scan while holding the global flock.
      3. Drop pretty-print indentation in `write_registry()` (saving ~25% file size and ~23% serialization time immediately) and avoid double-computing `_source_signature()` inside a single locked mutation.
      4. Add a synthetic benchmark / lock-hold regression test asserting `resolve_agent_identity` never triggers a full rebuild for its own fresh `artifacts_dir` and holds `agent_name_allocation_lock` for bounded milliseconds.

**Lander verification:** Verify zero full rebuilds on sequential/concurrent agent launches with fresh `artifacts_dir`, verify all `tests/agent/names/` concurrency/parity tests pass, and record measured local launch-timing before/after improvement.

---

## 5. Ranked Round-2 Backlog (Next Highest Impact After Cut Line, Ranks #18–#28)

These verified, genuinely open beads are the strongest candidates immediately following Round 1 (and several make natural swap-ins if the planner chooses the 8-phase cut line):

| Rank | Bead ID | Type / Size | Verified Status & Why Ranked Here |
|---:|---|---|---|
| **18** | `sase-1xg` | `bug` / `S` | **Calendar cliff `2026-12-26` (10 days):** `Enter` does nothing on Machines/Memory/Snippets (`OptionSelected` unhandled in all 3 panes, verified on `HEAD`), putting `tui:machines.show_agents` on the Footprint deletion list falsely. *Ideal swap-in if Round 1 stops at Phase 8.* |
| **19** | `sase-1hl` | `bug` / `L`→`S` | **3,577 leaked `..*` lock files = 99.83% of `gh_sase-org__sase/artifacts/ace-run/`** (verified live). Root cause is just two lines (`src/sase/gate_turn/lane_lock.py:60` and `src/sase/monitor/transaction.py:29`). Very high ROI per LOC. |
| **20** | `sase-1zb` | `bug` / `S` | Monitor members inherit creator's `launch_scratch_key` (`run_agent_helpers_artifacts.py:313`), letting generic kill trees select unrelated creator processes. |
| **21** | `sase-1ye` | `ci` / `L` | **20 Agents-tab / question-panel PNG goldens mismatch on `HEAD`** (reproduced live: `agents_runner_slot_waits_120x40.png` 13.68% changed pixels). Keeps Full CI `visual-test` red; needs commit-by-commit intent triage before recapture. |
| **22** | `sase-1yf` | `ci` / `L` | `test_agent_session_conversation_monitor_phase_png_snapshot` fails live on `HEAD` (`'MONITOR TURN'` missing from rendered SVG)—likely a genuine UI rendering regression paired with `sase-1ye`. |
| **23** | `sase-1vw` | `flake` / `L` | **#4 active check flake (4 runs / 4 agents in 7d; reopened 2026-12-15):** `test_limit_two_with_four_runs_never_overlaps_more_than_two` hits 60s timeout under heavy load (`tests/tool/test_admission_processes.py:41,288-299`). |
| **24** | `sase-r2` | `flake` / `L` | **#3 active check flake (5 runs / 3 agents in 7d; 13 runs / 10 agents in 30d; `+1=5`):** `test_default_pipe_creates_agent_session_member_with_fork_and_shared_workspace` (`tests/fakey/test_pipe_e2e.py`). |
| **25** | `sase-1xo` | `bug` / `M` | Dead-supervisor sweep applies 1,000-row SQL `LIMIT` before filtering to monitors (`sase-core` `agent_scan/index/selection.rs`); on `athena` (28,638 indexed rows), older dead monitors are never swept. Deferred to Round 2 only because it crosses the `sase-core` Rust boundary. |
| **26** | `sase-1yk` | `bug` / `L` | 11 copied process-liveness helpers report PID 0 as alive (`os.kill(0, 0)`) and 2 report other users' live processes (`PermissionError`) as dead (`bgcmd.py:135`, `_ownership_claims.py:73`, `starter.py:140`, etc.). |
| **27** | `sase-1yw` | `bug` / `L` | Bead pages stay stuck at birth-time `○ open` status after close/note without a `SASE_BEAD` commit, and tagged-commit publication pays ~35s/commit due to store-wide artifact scan (`bead_pages/associations/_artifacts.py`). |
| **28** | `sase-1sz` | `bug` / `L` | Nested `plans` checkout treated as a project root and synced recursively (corroborated in a second project, `dev`, on 2026-12-16 `+1`). |

*(Small sibling worth pairing with `#18 sase-1xg`: `sase-1xf`, `bug`/`S`, where `CustomModeMixin._run_custom_mode_action` calls `self.run_action(action_name)` without `await` at `src/sase/ace/tui/actions/custom_modes.py:109`.)*

---

## 6. Already-Fixed / Stale High-Profile Beads (Zero-Code Lander Hygiene List)

Live inspection of `HEAD` (`9e7f0e4305`) caught **six open task beads** (several with high `+1` or 30-day failure counts) that are **already fixed or superseded on `master`**. Do **not** spend epic implementation phases on them; the epic lander or a quick triage sweep can verify and close them directly:

| Bead ID | Type / `+1` | Live Proof on `HEAD` (`9e7f0e4305`) |
|---|---|---|
| `sase-1wc` | `ci` (`+1=0`) | `tests/llm_provider/test_agy_stream.py` was already split by `9bf0ae94c2` and is now **114 lines** (limit 1,000). |
| `sase-1uv` | `ci` (`48 runs/30d`) | `test_tui_app_import_stays_under_startup_budget` was fixed by `dd56fe2075` and **PASSED** live on `HEAD` (0 failures since Nov 28). |
| `sase-175` | `ci` (`+1=6`) | `test_same_body_in_different_projects_does_not_coalesce` **PASSED** live on `HEAD` (`0.01s`). |
| `sase-v6` | `bug` (`+1=5`) | `Justfile:1516-1565` `rust-lsp-install` now builds into explicit `$sase_core_abs/target/uv-tool-lsp` with wheel cache rather than hardcoding checkout-local `target/release/`. |
| `sase-1qj` | `bug` (`+1=1`) | Reboot-killed `%w` waiters and land agents are now re-armed by `epic_rearm` landed on 2026-12-16 (`93b59ce877`..`9e7f0e4305`, epic `sase-1yx.2.1.1.1`). |
| `sase-1w5` | `ci` (`+1=1`) | `test_flag_triage_extend_command_happy_path` date was bumped to `"2027-12-01"` by `a89d86a46c` and **PASSED** live on `HEAD`. *(Minor follow-up note: line 312 in `rejects_malformed_release` still passes `"2026-12-01"`, causing it to fail on date rather than release—trivial cleanup if desired.)* |

**Related calibration note on historical high-`+1` beads:**
- **`sase-14r`** (`+1=9`, `shard_timings.json` 20% drift): `4420f8a9ff` refreshed `tests/shard_timings.json`; on `HEAD`, `measured_file_count = 5940`, discovered = `6412` (**7.95% drift**), and `test_committed_table_measured_count_has_not_drifted_too_far` **PASSED** live. Keep open only if addressing the ratchet's red-Full-CI fallback, not as an acute blocker.
- **`sase-lk`** (`+1=13`, 4 reopens) & **`sase-xo`** (`+1=11`, 3 reopens): Both have the highest all-time `+1` counts, **but zero recorded sightings in the last 80 days (`sase-lk`) and 27 days (`sase-xo`)**, and zero hits in the 7-day `sase tool failures` ledger. Prioritizing `sase-1v2` (16 hits in 7d) and `sase-1vm` (5 hits in 7d) yields vastly higher immediate check-lane recovery.

---

## 7. Notable Exclusions (Explicitly Deferred Out of This Epic)

| Bead ID(s) | Why Excluded From Round 1 |
|---|---|
| `sase-1ot` | Credential rotation & public `sase--agents` git history purge: destructive human-gated security operation (owner rejected automated execution on 2026-10-28). |
| `sase-f7`, `sase-1z8` | Host-local operational repairs (`athena` has 2 corrupt historical JSON files keeping `agent index verify` at `ok=false`; `apollo`'s `yogi-interview` bead store still has prefix `beads`), not `sase` repository code defects. |
| `sase-1nc` | TUI GC pauses improved from 32s to 10.2s max in the last 14d of `tui_stalls.jsonl` (still real: 10.2s, 6.05s, 5.25s pauses), but diagnosing and verifying long-lived heap retention requires a dedicated profiling/soak epic. |
| `sase-1bo` | `runs.sqlite` stages ms-vs-s retention bug crosses `sase-core`, and live `dbstat` on `athena` shows `stages` is only **11.55 MB** of the 1.12 GB DB (`events` = 349.7 MB, `samples` = 214.6 MB, `runs` = 120.5 MB). |
| `sase-11n` | `sase--agents` hood retention: `athena`'s manifest is currently **0.41 MB / 2,730 hoods** against the ~16k slim cap—important long-term architecture epic, not urgent this week. |
| `sase-1si`, `sase-1r4` | Entangled with stranded epic `sase-1ra` (which explicitly owns `sase-1r4` and overlaps `sase-1si`); `sase-1ra` should be resumed or canceled first to prevent duplicate work. |
| `sase-1wh`, `sase-1zc` | Cross the `sase-core` Rust backend boundary and overlap active `sase-12w` (`sase sudo`) / recently landed `sase-1yx.2.1.4.1` cleanup surfaces. |
| `sase-1l4` | `agy` catalog reconciliation requires live `agy models` probing and provider coordination; far lower urgency than Codex's hard 7-day `2026-12-23` retirement cliff (`sase-1yr`). |
| `sase-1v9`, `sase-1gn`, `sase-1go`, `sase-1gl` | External / linked project failures (`bob-cli`, `bugyi-chops`, `sase-nvim`, `sase-listen`), outside the primary `sase` repo. |

---

## 8. Guidance for the Swarm Planner & Epic Lander

### For the Planner Agent
1. **Strict sequential dependency chain:** Wire every phase `i` (`i = 2..10`) to depend on phase `i-1` so `sase bead work` executes strictly one phase at a time.
2. **Respect the Phase 1–4 → Phase 5–10 ordering:** Do not invert Phases 1–4 behind production fixes—turning Master Gate green (`Phase 1`), fixing triage owner lookups (`Phase 2`), and killing the #1/#2 check-lane flakes (`Phases 3–4`) directly reduces check-retry waste for the rest of the epic.
3. **Cut-line decision:** Default to all **10 sequential phases (17 task beads)**. If you want to surface a `Plan Decision` on whether `agent_name_registry.json` (`sase-1wo`) should migrate to SQLite/Rust vs stay compact Python JSON, split Phases 9–10 (`sase-1z7`, `sase-1wo`) into a dedicated 2-phase follow-up epic and optionally slot `#18 sase-1xg` + `sase-1xf` into Phase 9 before the `2026-12-26` Footprint cutoff.
4. **Phase sizing:** Mark Phases 1 & 4 `small`; Phases 2, 5, 6, 7, 9 `medium`; Phases 3, 8, 10 `large` (only `large` phases receive `#plan` per `sase_sizes.md`).

### For the Epic Lander Agent
1. **Verification discipline (`decisions:check-full-is-explicit`):** Verify each phase with `sase tool run check` plus the targeted regression/stress tests listed in Section 4; do **not** run `just check-full` unless explicitly requested.
2. **Close all 17 target task beads with concrete evidence:** For each bead, cite the fixing commit SHA, the exact test/repro command run, and the observed outcome in `sase bead close <id> --note "..."`.
3. **Verify & close stale hygiene beads (optional bonus pass):** Re-verify the 6 stale beads in Section 6 on the final landed tree and close any confirmed fixed with their original fixing commit SHAs.
4. **No global reinstall (`decisions:global-install-is-human-only`):** After Phase 7 (`sase-1xk`) and Phase 10 (`sase-1wo`) land, do not run `just install` directly—propose a host update gate via `/sase_gate` if live `athena` rollout is needed.
