# High-impact task bead round: Master Gate green, Codex cliff, and silent-loss fixes

> **Research query:** Which of this project's sase task beads have the highest impact,
> and in what ranked order should they be worked and fixed? The round should run as one
> epic of sequential phases whose lander verifies the fixes and closes the beads, and how
> many beads to address and close this round is left to best judgement.

![Infographic "Getting SASE back to green": a proposed scope of 1 epic, 9 sequential phases, and 15 tasks; 199 of 200 Master Gate runs failed, 61.9% of local checks failed in 7 days, and two Codex models retire on 23 December; the nine phases run from fixing recurring CI test failures to investigating the visual regression; keep phases 1–3 even if scope shrinks, repeat flaky tests under load, and find the first bad commit before updating screenshots; workers leave tasks open and the epic lander closes only proven fixes and rechecks up to 6 more tasks](master_gate_green_codex_cliff_round_infographic.png)

## Bottom line

**Verdict: build.** Create **one epic, 9 sequential phases, closing 15 task beads**, plus
a zero-code [hygiene pass](#zero-code-hygiene-closes) where the epic lander verifies and
closes up to 6 more already-fixed beads. Every selected bead was re-confirmed `ready` and
unowned in the live bead store today, and every load-bearing claim below was verified by
at least two independent researchers or re-verified directly by the lead (noted inline).
The planner must re-check each bead is still `ready` before phasing and substitute from
the [next-round list](#next-round) on collision.

One bead-set per phase; each phase `depends_on` exactly the previous phase. Workers
leave the task beads open and record `PROPOSED FOLLOW-UP:` notes on their own phase
bead; the **epic lander verifies and closes every task bead** (see the
[lander verification contract](#lander-verification-contract)).

| Phase | Size | Beads | Goal |
| ----- | ---- | ----- | ---- |
| [1](#phase-1-deterministic-ci-reds) | small | `sase-1xs`, `sase-1xt`, `sase-1yg`, `sase-1w6` | Remove every deterministic CI red (all test-side, ~40 lines) |
| [2](#phase-2-order-dependent-cancellation-failure) | medium | `sase-1vj` | Fix the order-dependent leak; Master Gate green on push |
| [3](#phase-3-codex-retirement-cliff) | medium | `sase-1yr`, `sase-1l0` | Codex catalog reconciled before the 12-23 retirement |
| [4](#phase-4-check-lane-triage) | medium | `sase-1zd`, `sase-1yt` | Triage names the owning bead under load; kill tmp-guard false reds |
| [5](#phase-5-tui-gc-flake) | large | `sase-1v2` (+`sase-1vx` if same root cause) | Kill the #1 check-lane flake |
| [6](#phase-6-xdist-worker-sigterm-crash) | small | `sase-1vm` | Stop the xdist-worker SIGTERM crash (#2 check killer) |
| [7](#phase-7-silently-lost-human-decisions) | medium | `sase-1z6`, `sase-1xd` | No silently lost human decisions |
| [8](#phase-8-concurrent-atomic-writer-data-loss) | large | `sase-1yj` | No lost writes from shared temp names |
| [9](#phase-9-visual-test-failure) | large | `sase-1yf` | Full CI visual-test green (bisect before blessing) |

Why this scope: four of five researchers independently converged on the Master Gate
fixes; the proven throughput envelope (epic `sase-1xe`: 10 beads / 9 sequential phases,
landed cleanly ~16 h) supports this size; and prior-rounds history says large phases are
the failure mode, so this round has only three larges, each with a bounded scope rule.
If the planner wants to trim, cut [phase 9](#phase-9-visual-test-failure) first, then
[phase 8](#phase-8-concurrent-atomic-writer-data-loss) — never phases 1–3.

## Headline facts the lead verified today

- **Master Gate is red on every push** and has not passed in ~3 weeks (199 failures in
  the last 200 runs back to 2026-11-27). Verified: the 5 most recent runs through
  49807639814 (2026-12-16 13:27Z) are all `failure`. Per `decisions:ci-two-speed-split`,
  this blinds per-SHA regression detection and (with red Full CI) blocks release;
  PR #327 (`release 0.19.1`) has been waiting since 2026-11-12.
- **Three deterministic test bugs + one order-dependent leak cause nearly all of it.**
  `sase-1xs`, `sase-1xt`, `sase-1yg` failed 60/60 recent runs; `sase-1vj` failed 3 of
  the last 5. Together 18 of 19 failed-test occurrences in the last five pushes. All
  four code sites verified on HEAD by the lead (see [phase dossiers](#phase-dossiers)).
- **A hard external calendar cliff hits in 7 days.** `gpt-5.6-sol` and `gpt-5.6-terra`
  retire `2026-12-23T20:00:00Z` (lead-verified in `~/.codex/models_cache.json`), their
  replacements (`gpt-6.2-sol`, `gpt-6.2-astra`, `gpt-6.1-terra`, `gpt-6-sol`) are
  missing from `src/sase/llm_provider/models.yml`, and `codex.tiers.small` still maps to
  `codex-mini-latest` (rejected HTTP 400). Lead-verified in `models.yml:199-237`.
- **`sase tool run check` fails 61.9% of runs** (112/181, 7 days, athena), dominated by
  two flakes with identified mechanisms (`sase-1v2` 16 runs/7d, `sase-1vm` 5 runs/7d)
  and amplified by triage owner-lookup timeouts (`sase-1zd`, measured independently by
  two researchers).
- **Two classes of silent, hard-to-reverse loss** have verified root causes: human
  decisions lost (`sase-1z6` 24 h gate timeout at `model_request.py:336`, lead-verified;
  `sase-1xd` escalation permanently stuck after one transient `OSError`) and file data
  lost (`sase-1yj`: four atomic writers with shared temp names, line numbers confirmed
  by two researchers, 44–60% loss under stress).

## Phase dossiers

### Phase 1 deterministic CI reds

**Beads:** `sase-1xs`, `sase-1xt`, `sase-1yg`, `sase-1w6`.

Consensus picks (cdx, cld, grk, gem); `sase-1w6` is gem's addition, deterministic on
agent workspaces. All four are test-side edits with zero runtime risk.

- `sase-1xs` (ci, S, +1): `tests/_contention_shards.py:90` defines a two-argument
  `add_node_collection`; hosted CI floats to pytest-xdist 3.9.0 (CI installs
  `-e ".[dev]"`, not from `uv.lock`, which pins 3.8.0 locally), and 3.9.0 passes a
  third `group_names` argument → `TypeError` INTERNALERROR in every Master Gate shard 8
  and every Full CI leg. Fix: accept both callback shapes (optional
  `group_names=None` / `*args`), forward to `super()`, test under both xdist versions.
- `sase-1xt` (ci, S): `tests/test_agent_escalate_cli.py:53-57` asserts
  `-p, --plan FILE` (Python 3.13+ argparse format); 3.12 prints `-p FILE, --plan FILE`.
  Accept both formats including position checks. CI shards run 3.12.
- `sase-1yg` (ci, S, +1): `tests/test_bead/test_beads_db_single_owner.py:457,466`
  closes `proc.stdin` then calls `communicate()`; Python 3.12 flushes closed stdin →
  `ValueError`. Set `proc.stdin = None` after close (or read stdout + `wait()`); keep
  the GO barriers, timeouts, and all identity assertions. This single node kept the
  gate red alone from 11-28 to 12-12 (80/80 sampled runs).
- `sase-1w6` (ci, S): `tests/test_suite_gate_scaled_integration.py:222` builds an
  AF_UNIX socket path under the agent's long `TMPDIR` → `OSError: AF_UNIX path too
  long`, deterministic in agent workspaces. Fix: short private tempdir
  (`tempfile.mkdtemp(prefix="sg-", dir="/tmp")`) with `finally` cleanup (precedent
  `45bcf6fe39`).

Follow-up to file (lander, via `/sase_new_task`): should CI install from `uv.lock`
instead of floating dev deps? The float is the systemic reason `sase-1xs` broke with no
local reproduction. Do not change CI install behavior inside this epic.

### Phase 2 order-dependent cancellation failure

**Bead:** `sase-1vj` (flake, stored L → treat as M).

Two researchers (cdx, cld) independently produced the same deterministic repro and the
same mechanism; the lead confirmed both code sites on HEAD.

- Repro (deterministic, same xdist worker or `-n0`, this order):
  `tests/test_agent_hijack_recover_preparation.py::test_real_preview_and_continuation_are_prepared_before_cas`
  then
  `tests/axe/test_axe_chop_batch_process_recovery.py::test_typed_clan_kill_after_pause_stays_cancelled`
  → 2 passed, 1 failed (`ChopBatchError: launch request is missing`); reversed order
  passes 3/3.
- Mechanism: `tests/_agent_hijack_recover_helpers.py:265-270` (`Flow`) monkeypatches
  `sase.core.paths.sase_subdir`; `src/sase/agent/direct_typed_launch.py:33` imports it
  by name at module level (lead-verified; `src/sase/agent/hijack/ledger.py:23` has the
  same shape). First import during the hijack test binds the test lambda for the life
  of the interpreter; later tests resolve typed-launch bundles under a deleted tmp dir.
- Fix: prefer a fixture-local `SASE_HOME` over patching the shared function, and/or
  resolve through the module at call time (`paths.sase_subdir(...)`). Grep for other
  module-level importers the patch could capture. Add a regression test running the
  pair in the failing order. Keep the missing-request error itself. Do **not** redesign
  chop-batch (grk's cap).

[The cancellation-order diagram](#figure-cancellation-order) follows both test orders on
one worker: hijack-first leaves the launch module holding the patched path helper, while
reverse order passes all three tests.

<div id="figure-cancellation-order">

```mermaid
---
title: "Why does test order affect cancellation?"
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 20
    wrappingWidth: 220
---
flowchart TD
  FIRST{{"`**Same worker**<br/>Which test runs first?`"}}
  PATCH["`**Hijack test**<br/>Replaces path helper`"]
  IMPORT["`**First import**<br/>Keeps test path helper`"]
  LOOKUP["`**Cancellation test**<br/>Looks in deleted folder`"]
  FAIL["`**Missing launch request**<br/>One of three fails`"]
  PASS["`**Reverse order**<br/>All three pass`"]
  FIRST -->|Hijack| PATCH
  FIRST -->|Cancellation| PASS
  PATCH -->|during hijack test| IMPORT
  IMPORT -->|later in same worker| LOOKUP
  LOOKUP --> FAIL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class FIRST,PATCH,IMPORT focus
  class LOOKUP,FAIL risk
  class PASS outcome
```

_When the hijack test runs first, the launch module keeps its temporary path helper and the cancellation test searches a deleted directory._

</div>

### Phase 3 Codex retirement cliff

**Beads:** `sase-1yr`, `sase-1l0`.

gem's unique find, fully lead-verified. Placed early so a stalled epic cannot miss the
deadline.

- `sase-1yr` (bug, stored L → treat as M): retire/replace `gpt-5.6-sol` → `gpt-6.2-sol`
  and `gpt-5.6-terra` → `gpt-6.1-terra`; add missing live models `gpt-6.2-sol`,
  `gpt-6.2-astra`, `gpt-6.1-terra`, `gpt-6-sol` to `models.yml` with picker rows and
  short aliases; update fixtures/docs/tests that pin the retiring names.
- `sase-1l0` (bug, S): re-point `providers.codex.tiers.small` from `codex-mini-latest`
  (HTTP 400 under ChatGPT-account auth) to a supported small model (e.g. `gpt-6-luna`).
- Both edit the same `providers.codex` block — one phase. Preserve
  `decisions:size-alias-effort-ladder` (every size alias spans >1 provider; effort
  ladder invariants) and keep model-policy and docs checks green. The planner should
  read `sase/memory/sase_flags.md` before removing user-reaching catalog entries, and
  cite it if a deprecation path is needed.

### Phase 4 check-lane triage

**Beads:** `sase-1zd`, `sase-1yt`.

- `sase-1zd` (bug, M, +1): triage's owner-candidate gatherer runs **last and serial**
  inside a 5 s budget with a 1.0 s per-gatherer cap
  (`src/sase/tool/executor_triage.py:37,100-102`). Independently measured twice: 1.445 s
  cold (cld, loaded host) and 0.49–0.67 s idle with 13/60 (22%) of recent failed checks
  timing out (gem). Result: known flakes surface as "NEW, no owner" and every flake
  costs a manual hunt (~36 audited "is this mine?" reads on `sase-1v2` alone). Fix in
  Python: run gatherers concurrently and/or reserve owner-candidates its own slice; add
  a test that a slow earlier gatherer cannot starve owner matching. Per
  `decisions:triage-annotates-does-not-change-exit-codes`: annotation only, never exit
  codes or KNOWN/FLAKY witness rules. If any caching of the Rust
  `bead_triage_owner_candidates` projection is wanted, that belongs in `sase-core` —
  default is the pure-Python concurrency/budget change, no core pin ratchet.
- `sase-1yt` (bug, S): `tests/_tmp_leak_guard.py` lacks `bob-sase-*` in
  `FOREIGN_ENTRY_PATTERNS`, so concurrent `bob-sase` packaging (active epic `sase-1yx`
  runs it on this host) turns passing 25-minute checks red. Add the pattern with unit
  coverage.

### Phase 5 TUI GC flake

**Beads:** `sase-1v2` (+ `sase-1vx`), large.

The #1 active check killer: +1=10, 16 failed runs / 15 agents in 7 days, 44 runs / 42
agents in 30 days; also 14/80 sampled Master Gate runs.
[grk deferred it as "load-only"](#conflicts-between-researchers-resolved), but the
mechanism is already identified, which flips the cost/benefit: `sase-1vb.land` traced
the leaked `FinalizerInventoryWorkerResult` to Textual's thread-worker `active_worker`
ContextVar — `Worker._run` sets it in the pooled executor thread's persistent context,
pinning the finished worker's cycle until a later task reuses the thread, sometimes
inside the measured SAVEALL window.

- Fix at the source: break the pin (drop the widget's reference so the result isn't in
  a cycle, or reset `active_worker` in the worker thread after completion). Do **not**
  widen drain waits (`sase-1vb.4` already tried; the leak survived) and do not weaken
  the payload assertions. A documented, type-specific `_sase_garbage` exclusion is the
  fallback only if the pin is provably purely Textual's.
- `sase-1vx` (sister: 74 `Strip` / 518 `FIFOCache`, 3 runs/7d) likely shares the pin;
  fix together but **close it only if proven the same root cause and fixed**, else
  leave open with a note.
- Proof bar: a loaded xdist repeat loop (≥20 runs, `-n 8`+) with zero failures. Serial
  reruns prove nothing.

### Phase 6 xdist worker SIGTERM crash

**Bead:** `sase-1vm` (flake, stored L → actual fix S).

#2 active check killer (5 runs / 4 agents in 7d). gem verified the exact bug:
`tests/service/test_service_host_registry.py:214-225` — `_stopper`'s `finally:` block
unconditionally `os.kill(os.getpid(), SIGTERM)` even when the wait timed out or before
`run_host()` installs its handler, killing the whole pytest-xdist worker. Fix: only
signal when the host is confirmed armed; a timeout must produce a normal
`AssertionError`, not worker death. Stress-verify under `-n 8`.

### Phase 7 silently lost human decisions

**Beads:** `sase-1z6`, `sase-1xd`.

- `sase-1z6` (bug, S): `src/sase/notification_gates/model_request.py:336`
  (lead-verified) applies `GATE_TURN_DEFAULT_TIMEOUT_SECONDS` (24 h) whenever a
  turn-backed gate omits `gate_timeout_seconds`, contradicting the `/sase_gate`
  contract ("omit to wait until answered"). Recommended default: preserve `None` = wait
  forever for turn-backed gates (matches the skill contract and
  `decisions:gates-never-block`); keep explicit timeouts validated/enforced. If skill
  or doc text changes, read `sase/memory/generated_skills.md` first (generated from
  `src/sase/macros/skills/`). Rebase over the active `sase-1yx` gate-kill-guard work.
- `sase-1xd` (bug, M): one transient `OSError` during escalation gate creation settles
  the incident-derived gate id as failed-unpublished; every later pass refuses that id
  (`gate_turn/transaction.py:274-293`), so the withheld question/plan never reaches a
  human and the chop stays in `check_error`. cdx verified via fault injection: creation
  ran once, two subsequent calls raised `GateTurnError`, zero notifications. Fix:
  durably claim a **bounded** retry under a distinct attempt id for a proven
  failed-unpublished member (reuse the attempt across crashes); on exhaustion deliver
  one actionable inbox fallback carrying the original decision; keep the
  terminal-member identity check and idempotent adoption. Governed by
  `decisions:escalation-floors` — delivery recovery only, no new model escalation.
  Note: distinct from `sase-1qj`'s accepted-command failure path (that epic's reboot
  recovery landed 12-16); this fails **before** a gate is published.

[The escalation-recovery diagram](#figure-escalation-recovery) contrasts today's
permanently refused gate id with the proposed recovery: a distinct attempt id reused
across restarts, then one actionable inbox item if bounded retries run out.

<div id="figure-escalation-recovery">

```mermaid
---
title: "How could a failed escalation still reach a reviewer?"
config:
  flowchart:
    rankSpacing: 15
    nodeSpacing: 12
    wrappingWidth: 205
---
flowchart TD
  subgraph NOW["Today"]
    OLD["`**Gate creation fails**<br/>Before publication`"]
    REFUSE["`**Next pass**<br/>Rejects old ID`"]
    LOST["`**Decision stuck**<br/>No notification`"]
    OLD -->|Same gate ID| REFUSE
    REFUSE -->|Every time| LOST
  end
  subgraph PROPOSAL["Proposed recovery"]
    NEW["`**Gate creation fails**<br/>Before publication`"]
    CLAIM["`**New attempt ID**<br/>Reuse across restarts`"]
    RETRY{{"`**Bounded retry succeeds?**`"}}
    SHOW["`**Gate published**<br/>One decision`"]
    FALLBACK["`**One inbox item**<br/>Original decision`"]
    NEW -.->|Confirmed unpublished| CLAIM
    CLAIM -.->|Retry| RETRY
    RETRY -.->|Yes| SHOW
    RETRY -.->|No, limit reached| FALLBACK
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class OLD,NEW,REFUSE,LOST risk
  class CLAIM,RETRY focus
  class SHOW,FALLBACK outcome
  class CLAIM,RETRY,SHOW,FALLBACK proposed
  style NOW fill:none,stroke:#C0392B
  style PROPOSAL fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

_After a confirmed publication failure, the proposed bounded retry would deliver the decision through the gate or, on exhaustion, one inbox item._

</div>

### Phase 8 concurrent atomic-writer data loss

**Bead:** `sase-1yj`, large.

The one true data-loss bug this round (cld + gem verified identical sites; cdx
independently flagged it next-round). Four copied atomic-write helpers use fixed or
PID-only temp names, so concurrent writers collide: `src/sase/sdd/_store_records.py:112`
(fixed name), `src/sase/workflows/commit/checkpoint.py:128` (fixed name; drops saves
with only a warning), `src/sase/finalizers/declaration_store.py:410` (PID-only),
`src/sase/file_hooks/runner.py:37` (PID-only). Bead stress loops lost/failed 44–60% of
writes.

Scope rule (keeps the large phase bounded): move **those four writers** onto one shared
unique-temp atomic writer (`mkstemp` in target dir + fsync + `os.replace` + directory
fsync where required; `src/sase/core/atomic_json.py` already exists), add
multi-process + multi-thread regression tests, and add the retired helper names to
`RETIRED_NAMES` in `tools/check_shared_utilities`. The long tail (~41 writers in 34
files) becomes a follow-up bead, not scope creep. Close `sase-1yj` when the four named
writers are fixed and the guard is in place.

### Phase 9 visual-test failure

**Bead:** `sase-1yf`, large — visual-test `MONITOR TURN`.

Deterministic Full CI `visual-test` failure on every run, and the **only** FAILED
visual node on the latest scheduled Full CI (grk) — fixing it is plausibly the last
step to a fully green Full CI, which `ci_watch` needs for release. The heading is
rendered by `src/sase/ace/tui/widgets/prompt_panel/_agent_monitor_section.py:273`; the
page shows `MONITOR` but not `MONITOR TURN`, so this may be a **real UI regression**,
not a stale test. Required approach: find the first bad commit before editing test or
golden; never bless a regression. If golden recapture is needed, the plan must name
`just fix-tui-screenshots` explicitly and run it through `/sase_monitor`
(`decisions:check-full-is-explicit`).
[The release-checks diagram](#figure-release-checks) shows the pytest-xdist 3.9
argument failing both release checks, while the missing `MONITOR TURN` heading can
independently fail scheduled Full CI.

<div id="figure-release-checks">

```mermaid
---
title: "Why can a release stall after Master Gate passes?"
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 14
    wrappingWidth: 200
---
flowchart TD
  ORDER["`**Test order**<br/>Missing request`"]
  CALL["`**pytest-xdist 3.9**<br/>Extra argument`"]
  VIS["`**Visual test**<br/>No MONITOR TURN`"]
  PUSH["`**Master Gate**<br/>Per commit`"]
  FULL["`**Full CI**<br/>Scheduled`"]
  BOTH["`**Release**<br/>Requires both to pass`"]
  ORDER -->|can fail| PUSH
  CALL -->|fails shard 8| PUSH
  CALL -->|fails every leg| FULL
  VIS -->|fails| FULL
  PUSH -->|failure blocks| BOTH
  FULL -->|failure blocks| BOTH
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class ORDER,CALL,VIS risk
  class PUSH,FULL focus
  class BOTH outcome
```

_Master Gate and scheduled Full CI must both pass, so the missing MONITOR TURN heading can still block release._

</div>

## Zero-code hygiene closes

Epic lander bonus pass: still `ready` today (lead-verified) but with strong evidence
they're already fixed on master. The lander re-verifies each on the landed tree and
closes with the original fixing commit in the note; if verification fails, leave open
with a note.

| Bead | Evidence it is done |
| ---- | ------------------- |
| `sase-1wc` | `tests/llm_provider/test_agy_stream.py` split by `9bf0ae94c2`; now 114 lines; lint green on 49807639814 (grk + gem) |
| `sase-v6` | `rust-lsp-install` now builds into explicit `target/uv-tool-lsp` with wheel cache — lead-verified in `Justfile:1516-1541`; refutes mus's rank 3 |
| `sase-1qj` | Reboot-killed `%w` waiters/landers re-armed by `epic_rearm` (`fa5ebf84b5`..`9e7f0e4305`, epic `sase-1yx.2.1.1.1`, landed 12-16) |
| `sase-1uv` | Fixed by `dd56fe2075`; node passes on HEAD; 0 failures since 11-28 (gem) |
| `sase-175` | Passes live on HEAD (gem) |
| `sase-1w5` | Happy-path date bumped to 2027-12-01 (`a89d86a46c`). Caveat (cld): this is the workaround the bead said not to use, and a `2026-12-01` literal remains in a reject test. Default: close with a note recording the ~1-year residual time bomb and the reject-test cleanup, since the bead no longer fails CI; the lander may instead leave it open if it judges the intent unmet. |

Do **not** close `sase-14r`: the acute drift is gone (lead-verified: 5940 measured vs
6412 discovered = 7.95%, under the 20% gate; refreshed `4420f8a9ff` 12-12 — mus's
19.98% figure was stale), but the durable problem remains: six unmerged ratchet PRs
(#300, #320, #323, #326, #328, #330). Leave open for a later process round.

## Lander verification contract

1. **Phases 1–2**: cite a Master Gate run on a SHA containing the fixes where all four
   nodes pass — target a fully green Master Gate run. Run the four targeted tests on
   Python 3.12 and under pytest-xdist 3.9.0 **and** 3.8.0 (throwaway `uv venv`s);
   `sase-1w6` under a real long `TMPDIR`; `sase-1vj` in both test orders.
2. **Phase 3**: catalog matches `~/.codex/models_cache.json`; no retiring model remains
   routable without its replacement; `codex.tiers.small` resolves to a supported model;
   model-policy and docs stages green.
3. **Phases 4–6**: targeted regression tests plus `sase tool run check`. Flake closes
   (`sase-1v2`, `sase-1vm`) require a loaded-repeat proof recorded in phase notes — one
   green CI run is insufficient. Close `sase-1vx` only with same-root-cause proof.
4. **Phase 7**: turn-backed gate with omitted timeout persists `None` and survives
   >24 h; the `sase-1xd` one-shot `OSError` repro recovers on the next pass, bounded
   rows on persistent failure, exactly one visible decision after races/restarts.
5. **Phase 8**: multi-process and multi-thread stress on all four writers (zero
   `FileNotFoundError`, zero dropped saves, valid JSON), shared-utilities lint green.
6. **Phase 9**: next scheduled Full CI `visual-test` green, or its only failures have
   new beads. Any golden recapture used `just fix-tui-screenshots` by name, with the
   partial/skipped manifest read.
7. Close each proven task bead with `sase bead close <id> --note "<fix SHA, repro
   before/after, test or run evidence>"`; re-read to confirm. Never hand-edit status;
   closing a parent never closes standalone tasks; leave unproven beads open with the
   gap noted. Run the hygiene pass ([table above](#zero-code-hygiene-closes)). File the
   CI-lock-float and atomic-writer-long-tail follow-ups via the lander's own task-bead
   path.
8. Verification discipline: `sase tool run check`; `just check-full` only if a plan
   names it (`decisions:check-full-is-explicit`); no `just install`
   (`decisions:global-install-is-human-only`); any core-crossing change follows
   `decisions:rust-core-required` — this round's default keeps every phase pure-sase.

[The worker-flake-proof diagram](#figure-worker-flake-proof) maps each worker flake fix
to its own loaded-repeat proof and shows `sase-1vx` closing only once a shared, fixed
root cause with `sase-1v2` is proven.

<div id="figure-worker-flake-proof">

```mermaid
---
title: "What proof would let the lander close each flake?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 14
    wrappingWidth: 220
---
flowchart TD
  CRASH["`**sase-1vm**<br/>Crash test<br/>8 workers`"]
  GC["`**sase-1v2**<br/>20+ clean runs<br/>8+ workers`"]
  RELATED["`**sase-1vx**<br/>Possible link<br/>to sase-1v2`"]
  PROOF{{"`**Under load**<br/>Repeat proof recorded?`"}}
  SAME{{"`**Shared cause proven**<br/>and fixed?`"}}
  CLOSE["`**Close proven task**<br/>Cite fix and evidence`"]
  KEEP["`**Leave task open**<br/>Note missing proof`"]
  SIBLING["`**Close sase-1vx**<br/>Cite fix and evidence`"]
  CRASH -.->|Crash test| PROOF
  GC -.->|UI worker test| PROOF
  RELATED -.->|Check link| SAME
  PROOF -.->|Yes| CLOSE
  PROOF -.->|No| KEEP
  SAME -.->|No| KEEP
  SAME -.->|Yes| SIBLING
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class CRASH,GC,RELATED,KEEP focus
  class PROOF,SAME decision
  class CLOSE,SIBLING outcome
  class CRASH,GC,RELATED,PROOF,CLOSE,KEEP,SAME,SIBLING proposed
```

_The lander would verify each worker fix under load and leave sase-1vx open unless the shared cause and fix are proven._

</div>

## Next round

Ranked; do not add to this epic.

1. **`sase-1xj` + `sase-1xr`** (bug, M each) — cdx's privacy pair: a clean checkout can
   still publish previously committed private archive objects (push-path check missing
   at `archive_objects.py:61` / `protection.py:574`), and attachment
   promotion/reads can cross project stores (`cli_attachment.py:455-504`,
   `upload/protocol.py:578`). Hard-to-reverse once published; cdx verified via mock-git
   and fake-store probes. Single-researcher finding with detailed evidence — lead
   recommends these open the **next** epic as its first two phases rather than riding
   as the tail of this one: publication-path changes deserve a focused review, and the
   detailed per-path test contract cdx wrote (in `__cdx.md`) should be carried into
   that plan.
2. **Launch-correctness cluster, worked together**: `sase-1y1`, `sase-1y2` (swarm
   project inheritance), `sase-1y3` (typed fan-out preview/payload divergence),
   `sase-1xm` (typed producer waits; crosses `sase-core` wire records — pin ratchet),
   then `sase-1xz` (direct `%wait(proc=)`/`%wait(unit=)` silently dropped). cdx's
   ordering argument stands: fixing `sase-1xz` first would route more traffic into a
   coordinator whose fan-out (`sase-1y3`) and settlement (`sase-1xm`) bugs are still
   live, so grk's standalone `sase-1xz` pick is deferred with the cluster. Keep
   `sase-1xy` (large, core-crossing) with this cluster too.
3. **`sase-1zf`, `sase-1ze`** — remaining recurring Master Gate TUI flakes (7/60 and
   3/60 recent runs). Try the
   [phase-2 order-dependence technique](#phase-2-order-dependent-cancellation-failure)
   first; both pass in isolation. `sase-1ze` is linked to the multi-project-tag work
   (`sase-1y4`).
4. **`sase-1z7` then `sase-1wo`** — agent-name reuse after purge (ref corruption), then
   the 25.6 s p50 / 59.3 s p90 bootstrap latency (52 MB registry, lock-inversion rebuild
   inside `agent_name_allocation_lock`). gem's dossier is thorough; do name-safety
   before the performance work, and surface a Plan Decision on JSON vs SQLite/core.
5. **`sase-1xk`** — cached-wheel `--reinstall-package` window hides `sase_core_rs` from
   concurrent imports (25 `missing_binding` hits/30d); route through the existing
   atomic native swap.
6. **`sase-1ye`** — 20 PNG goldens. Conflicting evidence (gem reproduced drift on HEAD;
   grk's latest Full CI FAILED list shows only `sase-1yf`), and it overlaps in-progress
   `sase-1jz.4` visual rebaseline. Default: leave with `sase-1jz.4`; revisit only if
   visual-test stays red after [phase 9](#phase-9-visual-test-failure).
7. **mus's remaining picks**: `sase-11d` (deterministic scheduler-comment lost update;
   real, unowned, keep ranked), `sase-1el` (phase-agent handoff NameCollisionError —
   large, overlaps `sase-161` guard; read that first), `sase-f7` (host-local artifact
   repair + quarantine policy — operational, needs owner decisions), `sase-1bo` (stage
   retention unit mismatch is real but stages are only 11.55 MB of a 1.12 GB DB, and it
   crosses sase-core). `sase-1ot` (historical secret rotation) stays urgent,
   owner-led, human-gated — never in an agent epic.
8. High-+1 legacy flakes (`sase-lk` +13, `sase-xo` +11, etc.): zero sightings in 27–80
   days; re-rank after [phase 4](#phase-4-check-lane-triage) restores honest
   owner-pointing triage.

## Conflicts between researchers resolved

- **mus vs everyone on round composition**: mus ranked `sase-14r`, `sase-v6`,
  `sase-f7`, `sase-1bo` top-4 without checking CI logs or HEAD. Lead verification
  refuted `sase-14r` (drift 7.95%, not 19.98%) and `sase-v6` (already fixed in
  Justfile); `sase-f7`/`sase-1bo` deferred per gem's live measurements. mus's
  `sase-11d`/`sase-1el` survive into next round.
- **grk vs cld/gem on `sase-1v2`**: grk deferred it as load-only; cld/gem telemetry
  (16 runs/7d, #1 check killer) plus the identified Textual pin mechanism justify one
  bounded large phase now. grk's general caution is honored by the
  [phase-5](#phase-5-tui-gc-flake) fallback rule and the loaded-loop proof bar.
- **grk vs gem on `sase-1ye`**: resolved to defer (owned by `sase-1jz.4`; latest Full
  CI run did not fail those goldens).
- **cdx privacy-first vs CI-first ordering**: CI-first wins for this round — the red
  gate taxes every later phase's verification and blocks release — but the privacy pair
  is acknowledged as the top hard-to-reverse risk and leads the next round.
- **grk's "six beads max" vs gem's "17 beads"**: split the difference at 15/9 inside
  the `sase-1xe` precedent, with [trim order](#bottom-line) (phase 9, then 8) if the
  planner disagrees.
- **`sase-1vj` typed as flake**: two independent deterministic repros agree it is
  order-dependence, not load. Treat as deterministic; cap at medium.

## Open questions and recommended defaults

| Question | Default |
| -------- | ------- |
| Epic size if throughput concerns win? | Trim phase 9, then phase 8; never phases 1–3. |
| `sase-1v2` fix shape? | Break the Textual `active_worker` pin at the source; documented type-specific exclusion only as proven fallback; never weaken assertions. |
| `sase-1z6` semantics? | Omitted `gate_timeout_seconds` on a turn-backed gate = wait forever (`None`); keep explicit timeouts enforced. |
| CI dependency float? | Fix tests to support both xdist versions now; file a separate bead on installing CI from `uv.lock`; no CI-config change in this epic. |
| `sase-1vx` closure? | Only with same-root-cause proof; else note and leave open. |
| `sase-1w5` closure? | Close with residual-time-bomb note (lander's judgment may override to leave open). |
| `sase-1ye`? | Leave with `sase-1jz.4`; revisit only if visual-test is still red after phase 9. |
| `sase-1yj` long tail (~41 writers)? | Follow-up bead, not scope creep; close on the four named writers + lint guard. |
| Privacy pair timing? | First two phases of the next epic, using cdx's test contracts. |
| `sase-1zd` caching in core? | Default pure-Python concurrency/budget fix; core caching only if a later round ratchets the pin. |

## Governing decisions

`decisions:ci-two-speed-split` (Master Gate per-SHA / Full CI scheduled; both gate
release), `decisions:check-full-is-explicit`,
`decisions:triage-annotates-does-not-change-exit-codes`,
`decisions:rust-core-required`, `decisions:size-alias-effort-ladder`,
`decisions:gates-never-block`, `decisions:escalation-floors`,
`decisions:global-install-is-human-only`.

## Provenance

Lead researcher consolidation · 2026-12-16 · sase `master` @ `9e7f0e4305`.
Merges five independent reports (`__cdx`, `__cld`, `__grk`, `__mus`, `__gem`, in this
directory) plus the lead's own verification against the live tree, bead store, GitHub
Actions, and host state.

Peer reports consolidated here (same directory): `__cdx` (privacy + launch cluster,
mock-git/fixture probes), `__cld` (80-run Master Gate log analysis, flake taxonomy,
+1s recorded on `sase-1yg`/`sase-1xs`/`sase-1vj`/`sase-1zd`), `__grk` (epic-overlap
audit, stale-bead refutations, six-bead minimal cut), `__mus` (bead-store-only
ranking; [partially refuted above](#conflicts-between-researchers-resolved)), `__gem`
(host telemetry, Codex cliff, 17-bead maximal cut, already-fixed hygiene list). Lead
verification this turn: bead statuses of all 38 candidates
(`sase bead list -t task -s all`), Master Gate last-5 runs red,
`tests/shard_timings.json` drift 7.95%, `Justfile` rust-lsp-install fixed,
`models_cache.json` retirement timestamps, `models.yml` gaps, and the code sites for
`sase-1vj`/`sase-1z6`/`sase-1xs`/`sase-1yg`.
