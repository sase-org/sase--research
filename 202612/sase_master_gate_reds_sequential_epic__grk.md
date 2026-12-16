---
researcher: research.6y.grk
date: 2026-12-16
project: sase
---

# Highest-impact SASE task beads: green Master Gate, then one launch bug

Researcher: `research.6y.grk` (independent). Written 2026-12-16 from live
`sase bead` records, GitHub Actions on `sase-org/sase`, the current master
checkout, and the CI / triage / Rust-core decision records. I did not read
peer swarm reports.

**Question.** Which ready SASE task beads should this round fix, in what
order, and how should the planner and lander run that work?

**Short answer.** Work **six** ready beads in one sequential epic. The first
four restore the per-SHA Master Gate signal that is red on every recent
push. The fifth is the only Full CI visual failure on today's scheduled
run. The sixth is a small, silent launch-correctness bug. The lander
verifies hosted CI and closes the beads. Do not start another
"green-all-CI" mega-epic: `sase-1jz` and `sase-1rq.2` are already in
progress and do not own these six.

## Recommendation for the planner and lander

Planner: create **one epic** whose six phases run **one after another**
(`depends-on` the previous phase). One bead per phase. Cap phase 4
(`sase-1vj`) at **medium** even though the bead is stored as large: prove
the ChopBatch failure isolated, then fix the missing launch-request row or
the test race; do not rewrite chop-batch architecture.

Lander: after the last phase, confirm Master Gate is green on the landed
SHA, confirm Full CI `visual-test` no longer fails `MONITOR TURN`, then
`sase bead close` each of the six with the run IDs in the note. Also close
`sase-1wc` and `sase-1w5` if a targeted rerun still passes: both are already
fixed on master and are cluttering the CI-ready list. Use `just check`, not
`just check-full` (`decisions:check-full-is-explicit`).

Governing decisions: `decisions:ci-two-speed-split`,
`decisions:check-full-is-explicit`,
`decisions:triage-annotates-does-not-change-exit-codes`,
`decisions:rust-core-required`.

## Ranked work list (this round, in order)

| Rank | Bead | Type | Size | Why this order | Hosted evidence 2026-12-16 |
| ---- | ---- | ---- | ---- | -------------- | -------------------------- |
| 1 | [sase-1xs](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1xs/README.md) | ci | small | INTERNALERROR on the real xdist scheduler; fails Master Gate shard 8 and Full CI 3.12 / 3.13 / 3.14 | Master Gate [49807639814](https://github.com/sase-org/sase/actions/runs/49807639814); Full CI [49739575396](https://github.com/sase-org/sase/actions/runs/49739575396) |
| 2 | [sase-1xt](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1xt/README.md) | ci | small | Deterministic Python 3.12 argparse help mismatch; Master Gate shard 6 | Same Master Gate run, `test (6)` |
| 3 | [sase-1yg](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1yg/README.md) | ci | small | Deterministic Python 3.12 `ValueError: flush of closed file`; Master Gate shard 4 | Same Master Gate run, `test (4)` |
| 4 | [sase-1vj](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1vj/README.md) | flake | large → treat as medium | Same Master Gate shard 6 as `sase-1xt`. Stored as a flake; it is red on today's tip, so Master Gate cannot go green without it | Same Master Gate run, `test_typed_clan_kill_after_pause_stays_cancelled` |
| 5 | [sase-1yf](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1yf/README.md) | ci | large | Only `FAILED` line in today's Full CI `visual-test`: page lacks `MONITOR TURN` | Full CI visual-test, three retries |
| 6 | [sase-1xz](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1xz/README.md) | bug | small | `%wait(proc=)` / `%wait(unit=)` are silently dropped unless the prompt also has `%if` or `%proc` | Ready, unblocked; root cause named in `_launch.py` |

## Sequential epic phases

![In what order should the lander close these beads?](sase_master_gate_reds_sequential_epic__grk.phases.svg)

*Caption: Six phases run one after another. The lander verifies hosted CI
and closes each task bead. Rendered size 477×814 px; fit 100%.*

```mermaid
---
title: "In what order should the lander close these beads?"
accTitle: "Sequential epic phases"
accDescr: "Six phases run one after another. The lander verifies Master Gate and Full CI visual, then closes each task bead."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TD
  P1["`**Phase 1 · sase-1xs**<br/>xdist group_names`"]
  P2["`**Phase 2 · sase-1xt**<br/>Python 3.12 help text`"]
  P3["`**Phase 3 · sase-1yg**<br/>closed-stdin flush`"]
  P4["`**Phase 4 · sase-1vj**<br/>prove then fix ChopBatch`"]
  P5["`**Phase 5 · sase-1yf**<br/>MONITOR TURN heading`"]
  P6["`**Phase 6 · sase-1xz**<br/>honor wait proc/unit`"]
  LAND["`**Lander**<br/>verify and close beads`"]
  P1 ==> P2
  P2 ==> P3
  P3 ==> P4
  P4 ==> P5
  P5 ==> P6
  P6 ==> LAND
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class P1,P2,P3,P4,P5,P6 focus
  class LAND outcome
```

Phase notes for the planner:

1. **sase-1xs.** `ShardScheduling.add_node_collection()` now receives
   `group_names` from current pytest-xdist. Update the local scheduler
   wrapper to accept the fourth argument and keep the "every file once"
   assertion. This is the highest blast radius: it is an INTERNALERROR
   inside the contention-shard plugin, not a single test miss.
2. **sase-1xt.** The test asserts `-p, --plan FILE`. Python 3.12 prints
   `-p FILE, --plan FILE`. Match both forms, or assert on option names
   rather than the joined metavar string. CI shards run 3.12.
3. **sase-1yg.** After closing worker stdin, set `proc.stdin = None`
   (or stop calling `communicate()` on a closed pipe). Python 3.12
   `subprocess.communicate()` flushes a closed stdin.
4. **sase-1vj.** Reproduce
   `test_typed_clan_kill_after_pause_stays_cancelled` isolated and under
   shard load. If deterministic, persist the launch-request row the
   clan-kill path expects. If load-only, quarantine with a witnessed
   KNOWN item; do not change the test's exit code to hide it
   (`decisions:triage-annotates-does-not-change-exit-codes`). Cap the
   diff: this is not a chop-batch redesign.
5. **sase-1yf.** The snapshot helper looks for the heading `MONITOR TURN`
   from `_agent_monitor_section.py`. The page currently shows `MONITOR`.
   Restore the heading or update the assertion to the shipped copy
   *after* confirming the Agents-tab monitor block still identifies a
   monitor turn. This is a heading/content bug, not the 20-image golden
   drift in `sase-1ye` / `sase-1jz.4`.
6. **sase-1xz.** Route `%wait(proc=)` and `%wait(unit=)` into typed
   admission, or refuse them with a clear error. Silent start-immediately
   is the defect. Keep this phase in the sase repo; do not pull in the
   larger typed-admission swarm cluster (`sase-1xy`, `sase-1y3`).

## Ranking rule

![Which task beads should this round fix first?](sase_master_gate_reds_sequential_epic__grk.rank.svg)

*Caption: Master Gate failures enter this epic first, then the MONITOR
TURN visual miss, then the small wait-proc bug. Golden drift stays on
epic sase-1jz. Stale CI beads close without new code. Rendered size
741×832 px; fit 88.1%.*

```mermaid
---
title: "Which task beads should this round fix first?"
accTitle: "This-round ranking rule"
accDescr: "Master Gate failures enter this epic first, then the MONITOR TURN visual miss, then the small wait-proc bug. Golden drift stays on epic sase-1jz. Stale CI beads close without code."
config:
  flowchart:
    rankSpacing: 10
    nodeSpacing: 10
    wrappingWidth: 200
---
flowchart TD
  Q1{{"`**Fails today's Master Gate?**`"}}
  MG["`**Phases 1-4**<br/>1xs, 1xt, 1yg, 1vj`"]
  Q2{{"`**MONITOR TURN missing?**`"}}
  VIS["`**Phase 5**<br/>sase-1yf`"]
  Q3{{"`**Wait proc/unit ignored?**`"}}
  WAIT["`**Phase 6**<br/>sase-1xz`"]
  ELSE["`**Out of this epic**<br/>1jz goldens, swarm, stale closes`"]
  Q1 -->|Yes| MG
  Q1 -->|No| Q2
  Q2 -->|Yes| VIS
  Q2 -->|No| Q3
  Q3 -->|Yes| WAIT
  Q3 -->|No| ELSE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1,Q2,Q3 decision
  class MG,VIS,WAIT outcome
  class ELSE muted
```

Impact here means **factory cost**, not +1 count. A bead that reddens
every master push blocks landing, triage, and release freshness
(`decisions:ci-two-speed-split`: Master Gate is the per-SHA signal; Full
CI is the scheduled heavy lane). Corroboration count still matters for
flakes, but several of the highest-+1 ready beads are load-only flakes
(`sase-lk` +13, `sase-xo` +11) that pass isolated. Those belong in a
later flake round, not this one.

## Backlog snapshot (2026-12-16)

`sase bead stats` on project `sase`:

| Bucket | Count |
| ------ | ----- |
| Total beads | 9119 |
| Ready task beads | 511 |
| In-progress (mostly epic phases) | 254 |
| In-progress plan/epic beads | 133 |
| Open task drafts | 10 |
| Snoozed tasks | 3 |
| Closed | 8338 |
| Due feature flags | 41 |

Ready tasks by type: **195 bug**, **144 feature**, **113 flake**, **31
memory**, **21 ci**, **7 untyped**. 90 of 511 ready tasks have at least
one +1. 71 ready tasks were filed in the last seven days.

The 21 CI-ready beads are the right hunting ground for this round. Most
are stale, host-budget, or already fixed. The live hosted reds are a
short list.

## Evidence: Master Gate is red on every recent push

On `origin/master` `9e7f0e4305` ("feat(monitor): notify reboot-lost
monitors…"), Master Gate run
[49807639814](https://github.com/sase-org/sase/actions/runs/49807639814)
(2026-12-16 13:27 UTC) failed. Lint passed. Three of eight test shards
failed:

| Job | Failed node | Matching bead |
| --- | ----------- | ------------- |
| `test (8)` | `tests/test_contention_shards.py::test_a_real_sharded_xdist_run_imports_and_runs_every_file_exactly_once` — `TypeError: ShardScheduling.add_node_collection() takes 3 positional arguments but 4 were given` | `sase-1xs` |
| `test (6)` | `tests/test_agent_escalate_cli.py::test_escalate_help_documents_sorted_options` — assert `'-p, --plan FILE'` | `sase-1xt` |
| `test (6)` | `tests/axe/test_axe_chop_batch_process_recovery.py::test_typed_clan_kill_after_pause_stays_cancelled` — `ChopBatchError: launch request is missing` | `sase-1vj` |
| `test (4)` | `tests/test_bead/test_beads_db_single_owner.py::test_coordinated_writers_keep_unique_child_ids` — `ValueError: flush of closed file` | `sase-1yg` |

The previous master push
([49800484973](https://github.com/sase-org/sase/actions/runs/49800484973))
also failed Master Gate. The `gh run list --branch master` window for
today is Master Gate failure on every listed push.

`sase-1xs`, `sase-1xt`, and `sase-1yg` were filed as **unowned
pre-existing reds** by later landers (`sase-1xe.land`, `sase-1xx.land`).
They are `ready`, unblocked, and small.

`sase-1vj` is typed `flake` and originally described as shard-5
intermittent (run 45870206302 failed, the next shard 5 passed). It failed
again on today's tip in shard 6. Treat it as in-scope for green Master
Gate, with a prove-isolated first step.

## Evidence: Full CI

Scheduled Full CI
[49739575396](https://github.com/sase-org/sase/actions/runs/49739575396)
on `3d92f8a70f` failed `test (3.12)`, `test (3.13)`, `test (3.14)`, and
`visual-test`.

- 3.12 / 3.13 / 3.14 all fail `sase-1xs` (same xdist `group_names`
  INTERNALERROR).
- 3.12 also fails `sase-1xt` and `sase-1yg`.
- 3.12 also fails
  `tests/pager/test_rendered_link_failures.py::test_copy_of_a_missing_path_keeps_the_logical_token`.
  No ready task bead owns that node (only a note on closed
  `sase-zr.7.2`). Out of this epic; lander may file it if it remains
  after phases 1–3.
- `visual-test` FAILED only
  `test_agent_session_conversation_monitor_phase_png_snapshot` (`MONITOR
  TURN` missing) — `sase-1yf`. The 20-image golden set in `sase-1ye` did
  **not** appear in this run's FAILED list.

## Stale CI beads the lander should close without new code

These stay off the sequential implementation phases. They inflate the
CI-ready count and will confuse the next ranking.

| Bead | Why it looks hot | Why it is done |
| ---- | ---------------- | -------------- |
| `sase-1wc` | "toobig: test_agy_stream.py is 1037 lines, failing just lint on master" | File is **114 lines** on this checkout. Master Gate `lint` succeeded on 49807639814. |
| `sase-1w5` | FlagTriage extend fixture expired 2026-12-01 | `test_flag_triage_extend_command_happy_path` now sends `until=2027-12-01`. The remaining `2026-12-01` literal is in a **reject** test. Not in today's Full CI FAILED list. |

`sase-14r` (shard-timings drift, +9, reopened 2026-12-12) is **not**
failing the 20% gate on this tree: `measured_file_count` 5940 vs 6412
discovered files ≈ 7.95% drift. Six unmerged ratchet PRs (#300, #320,
#323, #326, #328, #330) remain a process risk. Leave it out of this
epic; a later round should make the ratchet land or fail closed.

## Next round (do not put in this epic)

| Rank | Bead | Type | Size | Why wait |
| ---- | ---- | ---- | ---- | -------- |
| 7 | `sase-1yh` | bug | small | `%repeat` drops `session=` / `tribe=` / `clan=` from `%id`. Same launch family as phase 6; keep this epic at six phases. |
| 8 | `sase-1y0` | bug | medium | `%hold(pending)` fails the whole launch on an idle project. Needs a sase-core selector rule. |
| 9 | `sase-1xy` | bug | large | Typed-admission swarms lose clan, wait context, and waiting rows. Touches `sase-core` `agent_launch/admission.rs` (`decisions:rust-core-required`). |
| 10 | `sase-1y3` | bug | medium | `%if` / `%proc` merge `%{...}` branches and drop `%repeat`. Same typed-admission route as `sase-1xy`. |
| 11 | `sase-1ye` | ci | large | 20 Agents-tab PNG goldens. Latest Full CI visual-test did not fail them. Overlaps in-progress `sase-1jz.4` visual rebaseline. |
| 12 | `sase-1yh`'s sibling cluster `sase-1ya`–`sase-1yc` | bug | mixed | Composer / `%repeat` / `%wait` after fan-out. Work as one later epic, not extra phases here. |

High-+1 flakes to keep **out** of this round (load-only, pass isolated):
`sase-lk` (+13), `sase-xo` (+11), `sase-1v2` (+10), `sase-lx` (+7),
`sase-yn` (+7), `sase-1em` (+6). `sase-yn` is typed `ci` but is an
environment/`TMPDIR` LockTimeout, not today's Master Gate.

## What this round must not duplicate

Several in-progress epics already claim "green CI" or "next ten beads".
None of them lists `sase-1xs` / `sase-1xt` / `sase-1yg` / `sase-1yf` /
`sase-1xz` as a phase. Bind those six here; leave the older epics
alone.

| Epic | Status | Overlap |
| ---- | ------ | ------- |
| `sase-1jz` Green Master Gate and Full CI with host-independent TUI goldens | in_progress; `.3` `.4` `.5` still open | `.4` is visual rebaseline (`sase-1ye` territory). `.5` only *proves* green after `.4`. Two months old. Do not add golden recapture to this new epic. |
| `sase-1rq.2` Turn every red sase workflow green | in_progress, size xlarge, nested `.2.1` | Charter is keep Master Gate green. It did not pick up the Dec 12–14 unowned reds. A sixth nested repair epic would repeat the stall. |
| `sase-1i5` Ten highest-impact recent task beads | in_progress only on `.9` release/plugin floors | Product beads from October are done. Stay off `sase-10d`. |
| `sase-1ra` Next-ten task beads | in_progress on `.8`–`.12` (monitors, core classifier, import ratchet, boot reconciler, zombies) | Do not retarget those beads. |
| `sase-1q2` / `sase-1s7` / `sase-1r2` v0.19.0 release | in_progress or zombie | Release theater. Green Master Gate on these six helps them; this epic does not ship PyPI. |
| `sase-1yx` Bob → SASE agent loop | in_progress, hours old | Different product. |
| `sase-1xx` (closed) | closed | Filed `sase-1yg`, `sase-1yf`, `sase-1y3`, `sase-1yh` as pre-existing. Safe to work. |

`sase bead zombies` lists many plans whose descendants are all closed
(including `sase-126` Restore Master Gate, `sase-1r2`, `sase-1tc`).
Recovering zombies is not this round.

## Why six beads, not ten

Independent prior research on this project's own backlog chains
(`202611/overnight_backlog_epic_chains_audit.md`,
`202611/task_backlog_cleanup_chain_review/`):

- Batches of **five small/medium** phases closed their seed beads.
- **Large** phases needed rescue; one sase chop-launch phase added ~9k
  lines and still failed landing.
- A lander that must also `sase plan propose` the next epic as its last
  action has failed twice. This swarm already splits planner vs lander:
  keep that split. The lander of *this* epic verifies and closes; it
  does not propose the next ranking epic.

Six is one above the historical five-bead cap because Master Gate has
four distinct failing nodes. Dropping `sase-1vj` would leave Master Gate
red. Dropping `sase-1yf` would leave Full CI visual red. Dropping
`sase-1xz` would make this a CI-only round with no user-facing
correctness win; it is small and local, so it fits.

## Alternatives considered

**Attach the six beads to `sase-1jz.5` or `sase-1rq.2.1`.** Rejected.
Those phases are blocked or nested two months / one month in. The Dec
12–14 reds were explicitly filed as unowned. A new sequential epic with
six fresh phases is the path that can actually start.

**CI-only (phases 1–5), skip `sase-1xz`.** Workable if the planner wants
a five-phase cap. Cost: `%wait(proc=)` keeps starting agents too early.
I keep phase 6 because it is small, ready, and the first of a live
launch-correctness cluster.

**Lead with the swarm cluster (`sase-1xy`, `sase-1y3`, `sase-1yh`).**
Rejected for this round. `sase-1xy` is large and crosses into sase-core.
Master Gate stays red while that lands. Rank them 7–10.

**Refresh shard timings / merge ratchet PRs as phase 1.** Rejected. Drift
is 7.95% on this tree, under the 20% gate. Process, not a current red.

**Due flags (41).** Flag removal is its own FlagTriage path
(`sase flag`, not this epic). High inventory noise, low factory
unblock.

## Lander verification contract

1. After phases 1–4: GitHub Master Gate on the landed SHA is green.
   Name the run ID in each close note. Targeted pytest for the four
   nodes still passes on Python 3.12.
2. After phase 5: Full CI `visual-test` no longer fails
   `test_agent_session_conversation_monitor_phase_png_snapshot`. A local
   `just check` that touches the monitor snapshot is enough for the
   worker; the lander waits for hosted visual-test. Do not run
   `just check-full` (`decisions:check-full-is-explicit`).
3. After phase 6: `plan_launch_slots` / extract fixtures show
   `%wait(proc=…)` and `%wait(unit=…)` either wait or refuse; they do
   not silently vanish.
4. Close the six with `sase bead close --note` and resolution `done`.
   Close `sase-1wc` and `sase-1w5` the same way if still `ready` and the
   targeted nodes pass.
5. If `test_copy_of_a_missing_path_keeps_the_logical_token` is still red
   on Full CI 3.12, record `PROPOSED FOLLOW-UP` on the land bead; do not
   stretch this epic.
6. Do not close `sase-1ye`, `sase-1xy`, or anything owned by `sase-1jz.4`
   / `sase-1ra.*` / `sase-1i5.9`.

## Sources

- `sase bead stats`, `sase bead ready`, `sase bead list -T ci|bug|flake
  -s ready`, audited `sase bead read` on the ranked beads and on
  `sase-1i5`, `sase-1ra`, `sase-1jz`, `sase-1jz.5`, `sase-1rq`,
  `sase-1rq.2`.
- GitHub Actions: Master Gate 49807639814 (SHA `9e7f0e4305`), Full CI
  49739575396 (SHA `3d92f8a70f`), `gh pr list` shard-timings-ratchet
  PRs.
- Checkout measurements: `tests/llm_provider/test_agy_stream.py` 114
  lines; `tests/shard_timings.json` `measured_file_count` 5940 vs 6412
  `test_*.py` files; `test_flag_gate.py` happy-path `until=2027-12-01`.
- Memory: `sase_beads.md`, `sase_sizes.md`,
  `decisions:ci-two-speed-split`,
  `decisions:check-full-is-explicit`,
  `decisions:triage-annotates-does-not-change-exit-codes`,
  `decisions:rust-core-required`.
- Prior independent research (not this swarm):
  `202611/overnight_backlog_epic_chains_audit.md`,
  `202611/task_backlog_cleanup_chain_review/`.
