# Highest-impact SASE task beads to fix — ranked research (`mus`)

Researcher: `research.6y.mus` (independent swarm member).
Question: which open SASE task beads should be fixed first, in what order, and how many should one sequential epic close this round?
Method: queried the live bead store (`sase bead list`, `ready`, `stats`, `blocked`), read the full text of ~20 high-signal candidates with `sase bead read -r`, and checked governing decisions (`sase memory read roster:decisions`). I did not open any peer swarm report. All bead IDs below are full IDs; statuses/sizes/+1 counts are as observed 2026-12-16.

## Recommendation (TL;DR)

Work **6 beads in this round, in this exact order**, as one sequential epic (one phase per bead, phases run one-after-another). The epic lander verifies each fix and closes its task bead.

1. `sase-14r` (S, READY, +9) — refresh `tests/shard_timings.json` before it deterministically fails `test_test_shards` for everyone.
2. `sase-1bo` (S, READY) — ToolRun stage-retention cutoff mixes epoch seconds vs ms, so stage pruning is a no-op and the store grows unbounded.
3. `sase-v6` (S, READY, +5) — `rust-lsp-install` exits 0 after cp/chmod/mv fail; installs report success while copying nothing.
4. `sase-f7` (untyped/S, READY, +1, reopened 2026-12-16) — corrupt artifact JSON rows keep `sase agent index verify` permanently red.
5. `sase-11d` (M, READY) — stale comment snapshots erase concurrent suffix updates (deterministic lost update, reproduced with repro).
6. `sase-1el` (L, READY, +1) — bead-assigned phase agents cannot hand off (`missing_gate_turn_row` + `NameCollisionError`).

Why six: the first four are small, deterministic, and independently verifiable — they restore the health signals (CI gate, retention, install, verify) that every later fix depends on. The last two are the two correctness/throughput bugs with the strongest reproduction evidence that still fit a single sequential epic. Everything larger, riskier, or needing cross-epic coordination (history rewrites, Telegram/fleet hardening, silent-hang root-causing) goes to the next round — see "Explicitly deferred".

## Ranked list with evidence

| Rank | Bead | Size / signal | Why this rank |
| --- | --- | --- | --- |
| 1 | `sase-14r` | S, +9, reopened Dec 12 | Imminent deterministic failure for all contributors: 4215 files vs 3513 measured = 19.98% drift against a hard 20% limit; the next new test file fails the gate. Fix is a table refresh plus a ratchet trigger (e.g. 10%) so no unrelated change trips it. Do first: it unblocks every other phase's verification. |
| 2 | `sase-1bo` | S, clean unit mismatch | Certain unbounded growth: `retention.rs` compares ms stage stamps against a seconds cutoff, so detail-age pruning never fires while samples/events prune. One-helper fix + retention test with settled run older than `detail_days`. Small, safe, proves the retention story before harder retention work. |
| 3 | `sase-v6` | S, +5, seen twice in `sase-um` | Silent install corruption: recipe hard-codes the checkout-local cargo target dir and never propagates copy failure, yet reports success. Downstream LSP staleness (`sase-vl`, `sase-y9`) is plausibly this bug. Fix: resolve the real target dir, `set -e`-style failure propagation, fail-closed exit code + test. |
| 4 | `sase-f7` | S-scale, verify red since Aug | Broken health signal: 2–4 corrupt artifact JSON files (0-byte/truncated, surviving rebuilds) keep `sase agent index verify ok=false` forever, so automation gated on it stays red. Scope per bead: inspect the four files, repair if recoverable else quarantine, and document the general policy (repair vs quarantine) plus the `missing_rows` follow-up. Fresh +1 Dec 16 confirms still reproducing. |
| 5 | `sase-11d` | M, deterministic repro 2026-09-15 | Silent lost update in scheduler comments: `set_comment_suffix` rebuilds COMMENTS from a stale caller snapshot under a write-only lock; two interleaved suffix writes return True yet the first is lost (Alice/Bob repro). Erases running/ZOMBIE markers. Fix under the owner lock, cover stale-list + `remove_comment_entry` path. Keep shared semantics in the Rust core binding per `decisions:rust-core-required`. |
| 6 | `sase-1el` | L, +1, 15 audit reads | Breaks the epic machine itself: phase agents cannot create gate turns or `sase monitor start` (reserved-name collision). Every future epic pays this tax until fixed. Larger than the above, so it goes last in this epic; its guard scope overlaps `sase-161`, which the phase should read first to avoid duplicating that guard. |
| 7 (next) | `sase-1or` | M | GH013 unattributed secret rejections re-push the same agents batch every drain instead of isolating clean units. Do immediately after this epic, paired with `sase-1ot`. |
| 8 (next) | `sase-1ot` | L, +1, owner-approved | 27 historical secret-scanner hits in public `sase--agents` history. Must land *after* `sase-1or` so the rewrite does not trigger re-push storms (bead link says so explicitly). Dedicated epic, not mixed with correctness fixes. |
| 9 (next) | `sase-11w` | L | Telegram inbound: stale receiver survives upgrades, offset advances past failures, false success, unbounded retries. User-visible message loss; deferred by owner decision earlier, still open. Needs its own hardening epic. |
| 10 (next) | `sase-x4` | L, OPEN | `just check-full` hangs silently at test-cost (stale lease holder, watchdog never reclaims; related `sase-w7` reclaim test fails deterministically). Burns whole landing-monitor budgets. Per `decisions:check-full-is-explicit`, this is the monitor-only landing gate, so root-causing deserves a focused epic with lease/watchdog tracing, not a slot in this correctness epic. |
| 11 (next) | `sase-11n` | L | Agents-sidecar hoods have no retention (2043 hoods / 4.19 MB hit the 4 MiB cap once as `sase-10x`; slimming raised the ceiling ~1yr without removing growth). Needs pruning semantics + permalink + per-owner decisions first. |
| 12 (next) | `sase-1qj` | L, +1 | Host restart strands `%w` waiters and land agents with no auto-recovery. Reliability, but broad surface (recovery + lifecycle) — own epic. |

Honorable mentions investigated and deliberately left out of both lists: `sase-vc` (137 s hidden-row restat; real perf bug but narrower than the six above and owned by the TUI/index perf thread), `sase-1b3`/`sase-1b4` (frozen fleet snapshot / FAILED-while-running; stale-view bugs worth a fleet-reliability epic, weaker evidence than `sase-1el`), `sase-159`/`sase-15a`/`sase-1ri` (actor attribution; auditability, lower user impact than silent loss), `sase-11g` (continuation launches may drop `%auto`/`%queue`; plausible but less evidenced than `sase-11d`), `sase-1n0` (Muse re-submits accepted declarations for 20 min; single-observation, provider-specific).

## Suggested epic shape for the planner

- One epic, six phases, sequential: `14r → 1bo → v6 → f7 → 11d → 1el`.
- Order rationale: health-signal and gate fixes first (14r unblocks CI for all later phases; 1bo stops store growth before verification writes more rows; v6 guarantees the toolchain under test is what we think it is; f7 restores `verify` as a usable gate), then the deterministic correctness fix (11d), then the systemic handoff fix (1el) which benefits from a green tree.
- Keep each phase's verification to `just check` per `decisions:check-full-is-explicit`; reserve `just check-full` for the epic lander's final pass and for `sase-x4`-class failures.
- Rust-touching fixes (11d shared semantics, 1bo retention helper, arguably 1el guard) belong in `sase-core` with Python callers moved onto the binding, per `decisions:rust-core-required` and the `rust_core_backend_boundary` core memory. The planner should open `sase-core` via `sase repo open sase-core` in those phases.
- No phase should create follow-up task beads directly (epic-phase rule); workers append `PROPOSED FOLLOW-UP:` notes and the land agent files them.

## Lander verification and close criteria (per bead)

- `sase-14r`: `tests/test_test_shards.py` gate passes with a newly added probe test file present (4216+ files); `just refresh-shard-timings --check` clean; ratchet triggers on drift ≥10% (or documents why not). Close with the refresh commit + ratchet evidence.
- `sase-1bo`: new retention test with a settled run whose stages predate `detail_days` shows stage rows pruned; `retention_preview` counts agree; stored unit unchanged (ms). Close with test output.
- `sase-v6`: installer fails closed (nonzero exit) when the artifact is missing; success path installs from the real target dir on a clean checkout; existing LSP smoke (`sase-vl` scenario) passes. Close with both paths demonstrated.
- `sase-f7`: `sase agent index verify -j` returns `ok=true` on a rebuilt index, or reports quarantined historical corruption distinctly from live problems; policy documented; `missing_rows` either explained or split to its own bead. Close with verify output before/after.
- `sase-11d`: Alice/Bob interleaving repro now preserves both suffixes; stale-list + `remove_comment_entry` covered; no scheduler redesign. Close with repro test output.
- `sase-1el`: a bead-assigned phase agent creates a gate turn and runs `sase monitor start` without `missing_gate_turn_row`/`NameCollisionError`; `sase-161` guard scope read and not duplicated. Close with the live handoff trace.

General lander duties: re-run the epic's full verification, confirm no phase left `PROPOSED FOLLOW-UP:` unfiled, and close each task bead with `sase bead close <id> --note "<what was verified>"` (never hand-edit status; closing never cascades, so finish every phase bead first).

## What I checked and what I could not

- Checked: live bead list/stats/ready/blocked output; full `sase bead read` bodies for `sase-x4`, `sase-14r`, `sase-11d`, `sase-11g`, `sase-1bk`, `sase-19e`, `sase-11n`, `sase-1bo`, `sase-vc`, `sase-f7`, `sase-1ot`, `sase-1or`, `sase-11w`, `sase-1b3`, `sase-1b4`, `sase-1el`, `sase-v6`, `sase-159`, `sase-1qj`, `sase-1n0`; decisions roster.
- Could not check: re-running every repro on this host (single-turn research budget); peer swarm reports (deliberately not opened); which beads the planner has already assigned elsewhere — the planner MUST re-verify each of the six is still `ready`/`open` and unowned before phasing, and substitute the next deferred bead on collision.
- Store snapshot at research time: 9119 issues total; 13 open + 511 ready + 254 in_progress + 8338 closed; 1643 tasks.

## Explicitly deferred (do not put in this epic)

- Flake-only beads (e.g. `sase-lk`, `sase-lx`, `sase-xo`, `sase-15g`, `sase-1em`, the `≈` selection-health/cluster): individually low impact; several already carry +3–+13 corroboration but need a flake-system epic with quarantine/retry policy, not one slot each in a correctness epic.
- Glossary/docs/memory-web beads (`sase-1bg`, `sase-1bx`, `sase-1c9`, `sase-1cy`, `sase-1ec`, `sase-1ed`, `sase-1kn`, `sase-te`): real drift, low user impact relative to silent loss and red gates.
- Feature/proposal beads (`✦` rows: `sase-13x`, `sase-146`, `sase-14f`, `sase-14i`, `sase-153`, `sase-17f`, etc.): out of scope for a fix-the-highest-impact-bugs round.
- The `sase-rt`/`sase-x7`/`sase-zw.8`/`sase-yy.8`/`sase-11e.8` epic chains in `sase bead blocked`: owned work with ordering constraints — do not cherry-pick their phases as task beads.
