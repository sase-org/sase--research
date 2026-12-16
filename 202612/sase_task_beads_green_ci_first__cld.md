# Highest-impact sase task beads: green CI first, then the flakes that tax every agent

> **Research query:** Identify the highest-impact sase task beads for this project, rank
> them in the order they should be worked, and size the round so that the swarm's
> planner can turn the list into one strictly sequential epic. The epic's land agent
> verifies the fixes and closes the beads.
>
> **Researcher:** `research.6x.cld` (claude/opus), 2026-12-16, sase `master` @
> `9e7f0e4305`.

## Scope note: which project

The launching prompt began with the project-tag cluster `+bob-cli +sase`. Per
`glossary:project-tag`, a cluster "runs the prompt once per project." This swarm
(`research.6x.*`) is the **sase** instance. A sibling swarm (`research.61.*`) runs the
same prompt in bob-cli. The body text "for this project (bob-cli)" is shared verbatim
across both instances. This swarm's bead store, plans sidecar, research sidecar, planner
and land agent are all sase's, so this report ranks **sase task beads**. It does not
cover bob-cli's beads.

## Bottom line

**Verdict: build one epic, 12 beads in 8 strictly sequential phases. Two more beads
close only if verified (14 possible closes).**

- **Master is red on every push.** Master Gate failed on **199 of the last 200** master
  pushes. The only exception was one cancelled run, and the window reaches back to
  2026-11-27.
  - Three deterministic tests fail on **45 of 45** recent runs: sase-1yg, sase-1xs,
    sase-1xt.
  - All three are small, and each has a root cause I verified in source.
  - Full CI is also red on every scheduled run since at least 2026-12-07. It adds two
    deterministic visual failures: sase-1yf and sase-1ye.
- **Red CI blocks the release.** `decisions:ci-two-speed-split` makes a green Master Gate
  on the commit plus a recent green Full CI run release prerequisites (`ci_watch`).
  - sase v0.19.0 has been a **draft since 2026-11-11**. The last published release is
    v0.18.1 from 2026-10-25.
  - The release steward reports "active train is not yet publishable."
  - The shard-timings ratchet also copies only from a *successful* Full CI run. So red
    Full CI is why sase-14r keeps coming back.
- **The biggest agent tax is one flake.** sase-1v2 failed local `check` runs for **42
  agents in 30 days** (17 in the last 10). It has 10 +1s and about 26 audited "is this
  mine?" bead reads, and it reddens about 11% of Master Gate runs.
  - Its mechanism is already proven in the bead.
- **A small gate bug threatens in-flight work.** sase-1z6: turn-backed gates that omit
  `gate_timeout_seconds` silently expire after 24 h, although `/sase_gate` promises they
  wait forever.
  - The in-flight Rails install-gate phase (sase-1yx.2.1.8) is told to omit the timeout
    so the gate "waits however long Bryan is away."
- **This research filed three new beads.** Each is ready, with corrections recorded as
  notes:
  - **sase-1zd:** triage's owner lookup times out in 13 of 60 failed checks.
  - **sase-1zf:** an unowned Master Gate flake, 5 of 45 runs.
  - **sase-1ze:** an unowned Master Gate flake, 3 of 45 runs. Substitute only.
- **Re-check before approval.** Run `sase bead read <id>` on each bead immediately
  before plan approval. A bead that closed in the interim is dropped, and the top
  [substitute](#substitutes-in-order) is promoted.

## How impact was measured

A plain +1 count alone misranks this backlog: 521 active task beads, 508 of them
`ready`. Many high +1 counts are stale. sase-lk has 13 +1s but none since 2026-09-26.
I ranked on six independent signals, newest first:

1. **Hosted CI census.**
   - `gh run list` / `--log-failed` over the last 200 Master Gate runs, plus a per-node
     failure census of the last 45.
   - The last 4 Full CI runs, also per node.
2. **Local `check` failure signatures.**
   - `sase tool failures -d 30` and `-d 10` give distinct agents, runs, first and last
     seen, triage class, and owner per failure signature.
   - 60 failed `check` ToolRuns inspected individually with `sase tool show`.
3. **Agent friction.** Audited `read` links on each bead, i.e. how many agents had to
   stop and read the bead to triage a failure, and +1 evidence timestamps in the last
   30 days.
4. **Severity and contract breaks.** Data loss, silent expiry, broken release path.
5. **Source verification.** I read each candidate's cited code on current `master` (see
   the fix notes below).
6. **Ownership screen.**
   - Every candidate was grepped across the plans sidecar.
   - I checked the 133 in-progress plan beads; most are stale.
   - Beads that a live or stalled epic owns are excluded and listed under
     [exclusions](#excluded-and-why).

The prior round (`research:202612/ready_bug_beads_sequential_fix_epic/...`, epic
sase-1xe) closed all ten of its beads. None of them reappear here.

## Ranked list

Rank is the order to work in. Phase numbers refer to the
[sequential phase plan](#sequential-phase-plan).

| Rank | Bead | Type | Size | Phase | Why it ranks here (measured) |
| ---: | ------------ | ----- | ------ | ----: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 | **sase-1yg** | ci | small | 1 | `test_coordinated_writers_keep_unique_child_ids` fails **45/45** Master Gate runs, red since at least 2026-11-28; Py 3.12 `communicate()` flushes a stdin the test already closed |
| 2 | **sase-1xs** | ci | small | 1 | `test_contention_shards` fails **45/45** Master Gate runs and all 3 Full CI Python legs; pytest-xdist 3.9.0 passes `group_names` and `ShardScheduling` rejects it |
| 3 | **sase-1xt** | ci | small | 1 | `test_escalate_help_documents_sorted_options` fails **45/45**; asserts 3.13+ argparse help format, but CI runs 3.12 |
| 4 | **sase-1z6** | bug | small | 2 | Turn-backed (and sudo) gates silently get a 24 h timeout when it is omitted, contradicting `/sase_gate`; the in-flight Rails install gate relies on "wait forever" |
| 5 | **sase-1v2** | flake | large | 3 | #1 local false-red: **42 agents / 30 d**, 17 / 10 d, 10 +1s, about 26 audited reads; **5/45** Master Gate runs; mechanism proven (Textual `active_worker` context var) |
| 6 | **sase-1zf** | flake | large | 4 | *New.* `test_matrix_closed_epic_via_links_panel` fails **5/45** Master Gate runs over 3 days; no prior bead |
| 7 | **sase-1yf** | ci | large | 5 | Monitor-phase PNG test fails deterministically on all 3 Full CI Python legs ("MONITOR TURN" not on page) |
| 8 | **sase-1ye** | ci | large | 5 | 20 Agents-tab/question-panel goldens drift; keeps Full CI `visual-test` red on every run, hiding real screenshot regressions |
| 9 | **sase-1zd** | bug | medium | 6 | *New.* Triage's owner-candidate lookup times out in **13/60** failed `check` runs. Known flakes then show "NEW … no owner", and agents search beads by hand |
| 10 | **sase-1vm** | flake | large | 7 | 2nd-most-hit local flake: **7 agents / 10 d**; test SIGTERMs its own process; an xdist worker crash also takes down that worker's other tests |
| 11 | **sase-1xk** | bug | medium | 8 | `rust-install` cached-wheel path: uv uninstall-then-install window; 148 import errors in 1,483 concurrent imports; hits `install-venv` and `rust-install-uv-tool` |
| 12 | **sase-1xu** | flake | small | 8 | The visible flake from the same `sase_core_rs` replace window (3 agents / 10 d; 1/45 Master Gate) |

**Close only if verified (no extra phase):**

- **sase-1vx** (countdown-tick GC flake, 3 agents / 10 d): close in phase 3 only if the
  sase-1v2 fix also removes its Strip/FIFOCache residue. The bead itself calls the shared
  mechanism unproven.
- **sase-14r** (shard-timings drift): close in phase 5 only once a green Full CI run
  exists and the ratchet can see it (details below).

## Sequential phase plan

Encode these as **real phase dependencies**. Markdown order is not a dependency. Each
phase starts only after its predecessor lands.

| Phase | Slug | Beads | Size | Exit condition the land agent verifies |
| ---: | ------------------------- | -------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------- |
| 1 | `master-gate-reds` | sase-1yg, sase-1xs, sase-1xt | small | The exact-SHA Master Gate run for the landed commit has none of the three nodes failing, on Python 3.12 and xdist 3.9.0 |
| 2 | `gate-timeout-contract` | sase-1z6 | small | An omitted `gate_timeout_seconds` on a turn-backed custom gate stores no timeout (or the documented one); tests cover custom and sudo |
| 3 | `warmup-gc-worker-pin` | sase-1v2 (+ sase-1vx if proven) | medium-large | Repeated loaded parallel runs show zero leaked `FinalizerInventoryWorkerResult` objects |
| 4 | `links-panel-closed-epic` | sase-1zf | large | Root cause named; a deterministic or high-repeat reproduction passes after the fix |
| 5 | `full-ci-visual-green` | sase-1yf, sase-1ye (+ sase-14r if proven) | large | `just test-visual` is clean locally, and a dispatched Full CI `visual-test` job is green |
| 6 | `triage-owner-budget` | sase-1zd | medium | A slow earlier gatherer cannot starve owner matching; the sase-1v2-class node shows its possible owner under load |
| 7 | `service-host-sigterm` | sase-1vm | medium | The test cannot deliver a default-disposition SIGTERM to the pytest worker; a repeated loaded run has no worker crash |
| 8 | `core-rs-swap-window` | sase-1xk, sase-1xu | medium | Stress harness: zero import failures during a cached-wheel `rust-install` and during a `rust-dev-install` over a regular wheel |

Why this order:

- **CI first.** Phase 1 turns 45/45-red into green-except-flakes, and every later phase's
  land agent can then read the exact-SHA gate as real evidence.
- **Small, time-sensitive fix second.** Phase 2 protects multi-day gates for the in-flight
  Bob → SASE umbrella (sase-1yx).
- **Then the two flakes that keep Master Gate red.** Phases 3–4 are each about 11% of
  runs.
- **Then Full CI.** Phase 5 re-enables the shard ratchet and supplies the other release
  prerequisite.
- **Then agent-tax items.** Phases 6–8, ordered by measured hits.

Do not run these as a parallel clan wave:

- Phases 3 and 5 both touch TUI tests.
- Phases 1, 7 and 8 all touch test harness or install machinery.

## Fix notes by bead

### sase-1yg — closed stdin flushed by Python 3.12 `communicate()`

- **Cause.** `tests/test_bead/test_beads_db_single_owner.py`:
  - line 457 calls `proc.stdin.close()`;
  - line 466 later calls `proc.communicate(timeout=…)`.
  - On 3.12, `communicate()` calls `stdin.flush()` and raises `ValueError: flush of
    closed file`.
  - CI traceback: `subprocess.py:1209` → `:2067`. Python 3.13+ tolerates the closed
    stdin, so it passes on athena (3.14).
- **Fix.** Set `proc.stdin = None` after closing it. Alternatively, collect output with
  `proc.wait()` plus the existing stdout buffers instead of `communicate()`.
- **Acceptance.** Green on 3.12.
  - athena has no 3.12 interpreter (`uv python list --only-installed`).
  - Treat the exact-SHA Master Gate as the authority, or test in a throwaway
    `uv python install 3.12` venv.

### sase-1xs — `ShardScheduling.add_node_collection` vs pytest-xdist 3.9.0

- **Cause.**
  - `tests/_contention_shards.py:90` overrides `add_node_collection(self, node,
    collection)`.
  - xdist 3.9.0 changed the signature to `(node, collection, group_names=None)`, and
    `dsession.py` calls `self.sched.add_node_collection(node, ids, group_names)`
    positionally. I verified this in the 3.9.0 wheel.
- **Why only CI sees it.**
  - `_install-venv` runs `uv pip install -e ".[dev]"`, an unlocked resolve. So CI gets
    3.9.0, while `uv.lock` pins 3.8.0.
  - All 34 local `sase_*` workspace venvs still hold 3.8.0, installed in October.
  - Any freshly built venv will hit this too, and so will the real sharded contention
    lane, which uses the same scheduler.
- **Fix.**
  - Accept `group_names: Sequence[str | None] | None = None` and forward it to `super()`
    only when not `None`, so both 3.8 and 3.9 work.
  - Cover both call shapes in a unit test.
  - Optionally raise the dev floor to `pytest-xdist>=3.9` so local and CI converge.

### sase-1xt — argparse help format differs on 3.12

- **Cause.** `tests/test_agent_escalate_cli.py:57` asserts `"-p, --plan FILE"`. That is
  the 3.13+ argparse rendering; 3.12 prints `-p FILE, --plan FILE`.
- **Fix.** Assert the order-independent facts: both option strings present and sorted.
  Do not change the CLI.

### sase-1z6 — omitted gate timeout silently becomes 24 h

- **Cause.**
  - `src/sase/notification_gates/model_request.py:336` sets `timeout =
    GATE_TURN_DEFAULT_TIMEOUT_SECONDS` whenever a `turn` block is present and the
    timeout is omitted.
  - That constant is `24 * 60 * 60.0` (`model_turn.py:21`).
  - Sudo applies the same default (`src/sase/sudo/models.py:281`).
  - `/sase_gate` says: omit the timeout "only when the request should remain pending
    until it is answered or cancelled."
- **Decision for the phase.** I recommend the following default:
  - honor the documented contract for custom turn-backed gates (omitted means no
    timeout);
  - keep an explicit bounded default for **sudo**, since privileged requests should
    expire;
  - document both in `/sase_gate` and the gate docs.

  If the owner prefers keeping 24 h for custom gates too, the minimum fix is to document
  it and show the expiry in the gate text.
- **Do now, outside the epic.** Until this lands, any gate that must wait for days
  should pass an explicit long timeout. That covers sase-1yx.2.1.8's install gate, which
  per plan `202612/rails_reboot_and_gate_fixes.md` omits the field. tailnet-34
  already used 30 days as a stand-in.

### sase-1v2 (+ sase-1vx) — finished thread workers pinned by `active_worker`

- **Cause.** The sase-1vb land agent proved it, and the +1 evidence on the bead records
  the referrer chain:
  - Textual's `Worker._run` does `active_worker.set(self)` and discards the token.
    Textual 8.0.1 in the venv still does this.
  - For thread workers, the set lands in the pooled `asyncio_N` executor thread's
    persistent context.
  - That pins the finished `Worker → _result` until another worker overwrites it. Under
    SAVEALL that shows up as one leftover `FinalizerInventoryWorkerResult`.
- **Fix.**
  - Add an in-repo shim that resets `active_worker` (token reset) after thread-worker
    completion; nothing in `src/sase` touches `active_worker` today.
  - Or upstream a Textual fix and pin it.
  - Prefer the shim plus a regression test that runs many thread workers on a small pool
    and asserts no `Worker` survives a `gc.collect()`.
- **sase-1vx.** Re-run its Strip/FIFOCache SAVEALL test under load after the shim. Close
  it only if the residue is gone; otherwise leave it open with a note.

### sase-1zf (new) — Links-panel closed-epic follow lands on the open query

- **Evidence.** `test_link_follow_entry_points.py:357`: `'id:alpha-open' ==
  'id:alpha-1 id:alpha-1.*'` failed in 5 of 45 Master Gate runs (12-14 → 12-16). It
  passes isolated locally.
- **Approach.**
  1. Reproduce with that shard's ordering, using `SASE_TEST_SHARD` and the committed
     shard table.
  2. Look for bead-store or selection state shared between tests in a worker.
  3. Fix the leak, not the assertion.
- Old epic sase-w3 ("Artifact link-follow reliability") is still marked in progress but
  dates from September. I found no causal link, so I filed a task rather than a
  `DISCOVERED ISSUE` note.

### sase-1yf + sase-1ye — Full CI visual lane

- **sase-1yf.** The monitor-phase snapshot stops at a text assertion. The page shows
  `MONITOR` but not the block heading `MONITOR TURN` from `_agent_monitor_section.py`.
  Find out whether the reply card stopped landing on the monitor block or the heading
  stopped rendering, then fix the code or update the test deliberately.
- **sase-1ye.**
  - Twenty goldens drift identically on athena and partly in hosted CI.
  - The bead requires naming the commit that changed each group, and confirming the new
    look is intended, **before** updating any golden.
  - One +1 already traces `agents_runner_slot_waits*` to a wider agent-list pane.
- **Verification.**
  - `just check` does not run PNG tests, so the phase must explicitly run `just
    fix-tui-screenshots` / `just test-visual`.
  - `decisions:check-full-is-explicit` requires the plan to name these commands.
  - Then dispatch Full CI (`full.yml` has `workflow_dispatch`) and watch it with
    `/sase_monitor`.
- **sase-14r (conditional).**
  - The table was hand-refreshed on 2026-12-12 (`4420f8a9ff`): measured 5,940 files
    against 6,412 now, about 7.9% drift, under the ratchet's 10% trigger.
  - The structural cause is that `shard-timings-ratchet.yml` copies only from a
    successful Full CI run.
  - Close sase-14r only after a green Full CI run exists, with a note that the 10-27
    ratchet fix is intact. Otherwise note the dependency and leave it open.

### sase-1zd (new) — owner-candidate triage starved by a shared 5 s budget

- **Cause.**
  - `src/sase/tool/executor_triage.py:36-37` sets a total triage budget of 5.0 s and a
    per-gatherer cap of 1.0 s.
  - The four gatherers run serially, and owner candidates run last.
  - The gatherer takes 0.47–0.63 s on an idle host, and overruns under the loaded lanes
    where flakes fire.
- **Effect.** 13 of the last 60 failed `check` runs show `DIAG triage owner candidates
  timed out`.
  - Per `decisions:triage-annotates-does-not-change-exit-codes`, ownership is only a
    "possible owner" pointer: the class stays NEW either way, and exit codes are
    unaffected.
  - The cost is that each agent hunts for the owner by hand. sase-1v2 and sase-1vm both
    show "no owner" in `sase tool failures` even though exact-node beads exist.
- **Fix.** Use one of these:
  - reserve a slice for owner candidates;
  - run gatherers concurrently;
  - prefetch or cache the candidate projection before the test stage (it changes only
    when beads change).

  In every case, keep triage bounded.

### sase-1vm — self-SIGTERM kills xdist workers

- **Cause.** In `tests/service/test_service_host_registry.py:214-219`, the `_stopper`
  thread always calls `os.kill(os.getpid(), SIGTERM)` in `finally`. If the 10 s
  `_wait_for` times out under load, or the signal lands before or after `run_host`'s
  handler is installed, the default disposition kills the worker.
- **Fix.** Signal only after registration is observed and while the host's handler is
  installed. Better: stop the host through its own shutdown path, and never send a
  process-wide SIGTERM from a test.

### sase-1xk + sase-1xu — `sase_core_rs` replace window

- **sase-1xk.**
  - Location: `Justfile` `rust-install` cached-wheel branch (`uv pip install
    --reinstall-package sase-core-rs`).
  - uv uninstalls before installing. The phase worker measured 148 import errors in
    1,483 concurrent imports.
- **Prior art.** Last round's sase-1ud fixed the source-build path with `_copy_atomic`.
  `src/sase/dev_update/native_swap.py` and the bridge `.pth` in
  `tools/dev_install_sase_core_rs` already solve the same window.
- **Fix.** Route the cached-wheel and over-wheel paths through the same staged swap.
- **sase-1xu.** This is the user-visible flake (`imports.failures ==
  {AttributeError … 'PAYLOAD'}`). Close it with the same evidence.
- **Constraints.**
  - Read `sase/memory/tools.md` before touching `Justfile`/`tools/`.
  - Test in isolated venvs only. Never touch the production uv-tool install
    (`decisions:global-install-is-human-only`).

## Beads filed by this research

Each was filed through `/sase_new_task` after a duplicate search, a one-week sweep, and
an active-epic check. All three are `ready`.

- **sase-1zd** (bug, medium). Triage owner-candidate timeout. Note #1 corrects the
  impact wording: owner lookup is a pointer, not a KNOWN classification. Linked related
  to sase-1v2 and sase-1vm.
- **sase-1zf** (flake, large). Links-panel closed-epic follow, 5/45 Master Gate runs.
- **sase-1ze** (flake, large). `test_ctrl_g_minus_adds_bottom_pane_from_insert` (`'+home
  '` vs `'#git:home '`). Note #1 corrects the rate: 3 of 45 runs, all clustered on
  2026-12-16 between 01:05 and 02:59Z. Linked related to sase-1y4. **Substitute only.**

## Substitutes (in order)

1. **sase-1ze.** The add-pane `+home` flake. Promote it if it recurs outside the 12-16
   cluster.
2. **sase-1vj.** `test_typed_clan_kill_after_pause_stays_cancelled`, 3/45 Master Gate
   runs.
3. **sase-1z7.** Agent-name allocation reuses names of purged runs.
   - It is live: today's swarms are `research.61` and `research.6x`, although `research`
     names up to `9f` were minted recently, and `research.62` already belongs to a
     2026-11-16 sase run.
   - Collisions are limited to names freed by the dev purge. Large and investigative.
4. **sase-15r.** Research-swarm lineage keys on retired `__a`/`__b` suffixes
   (`_research_lineage.py:8`).
   - Small, +2, 9 audited reads. Every swarm lead loses its `derives-from` links.
   - Must also treat `__final.md` correctly.
5. **sase-1yj.** Copied atomic-write helpers share temp names. Lost writes are
   reproduced in stress loops, but real-caller overlap is unmeasured.
   - Large. The bead's scope is the whole 41-writer family, so do not take it as a
     partial phase.
6. **sase-1yr.** Codex catalog drift; `gpt-5.6-sol`/`-terra` retire 2026-12-23.
   - Deadline-bound, but the shipped tiers (`gpt-6.3-astra`, `gpt-6-luna`) are
     unaffected, and the deployed user config does not pin the retiring IDs.
7. **sase-1s4.** Stale `.git/index.lock` left in the real checkout. 17 audited reads,
   but investigation-heavy.

## Excluded, and why

- **Owned by stalled epic sase-1ra** (5 phases `in_progress` since 2026-11-27):
  - sase-1r4 (phases `.8`/`.9`);
  - sase-1qj (`.11`; recent Rails commits re-arm reboot-killed epic waiters);
  - sase-1jd (`.10`);
  - sase-12u (`.12`).

  Recover that runner (`sase bead work sase-1ra`) rather than duplicating its scope.
- **Owned by stale epic sase-1sl:** sase-1nc, TUI GC policy (phase `sase-1sl.4`
  in progress since 2026-11-12; 18 audited reads).
- **Human-gated security work, not suitable for an unattended sequential epic:**
  sase-1ot, purging 27 historical secret-scanner hits from public `sase--agents`
  history.
  - The owner approved rotation plus purge on 2026-10-27, but the work needs human
    credential rotation and a gated force-push across athena, apollo and mac.
  - It is the most severe open item. Run it as its own gated tale or epic.
- **Stale high +1 counts:**
  - sase-lk: 13 +1s, none since 09-26.
  - sase-xo: fixed twice; last +1 11-18; only 2 local `check` hits in the last 10
    days, against 17 for sase-1v2 and 7 for sase-1vm. It is the next flake to promote
    if a substitute is needed.
  - sase-lx: bench budget; last +1 11-19.
- **Low practical impact here:** sase-1xf, custom-mode `action` keys never run (unawaited
  coroutine). It is real, but the deployed user config defines no custom modes.
- **Agent-caused, not a master defect:** the `docs-lint` failure group (about 11 agents
  in 10 days) is `tools/check_docs` word-budget errors from agents' own diffs. `master`
  passes with only 3 warnings.
- **Probably already fixed:** sase-1w5 (FlagTriage time bomb). `a89d86a46c` moved the
  fixture date to 2027-12-01. The land agent can verify and close it opportunistically.

## Open questions with recommended defaults

1. **sase-1z6 policy.** Default: omitted means no timeout for custom turn-backed gates;
   sudo keeps an explicit bounded default; document both.
2. **sase-1xs dependency drift.** Default: make `ShardScheduling` accept both signatures
   now. Whether `_install-venv` and CI should honor `uv.lock` is a separate
   cross-cutting decision. Leave it out of this epic and file it as a follow-up if the
   land agent agrees.
3. **sase-1ye golden updates.** Default: update only groups whose drift is traced to an
   intended commit. Fix any unintended drift in code, and split it into its own bead if
   it is larger than a phase.
4. **Whether to fold sase-1ze into phase 4.** Default: no, unless it recurs before phase
   4 starts.

## Verification guidance for the land agent

- **Re-check ownership first.** Run `git log` on each phase's files and re-read each bead
  before its phase starts; a sibling epic may have touched them.
- **Phase 1 needs a hosted check.** No local Python 3.12 exists, so watch the exact-SHA
  Master Gate run with `/sase_monitor`.
  - Success criterion: zero failures from the three deterministic nodes.
  - Do not require an all-green gate: the remaining intermittent nodes (sase-1v2,
    sase-1zf, sase-1vj) belong to later phases or substitutes.
- **Close with evidence.**
  - Close each bead with `sase bead close <id> --note "<what was verified>"`.
  - For flakes, the note must state the repeat count and load conditions, plus the
    post-fix `sase tool failures -d 1` result for that node.
- **Phase 5 commands must be named.** It needs explicitly named PNG commands
  (`decisions:check-full-is-explicit`), and Full CI must be dispatched, not awaited on
  its schedule.
- **After phase 5,** record on sase-1s7 / sase-1r2 (the stale release epics) that the CI
  half of the release blockers is cleared.
