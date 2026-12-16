# Highest-impact bob-cli task beads — ranked research (mus)

**Project:** bob-cli (`gh_bobs-org__bob-cli`). Bead store: `bob-cli--beads` sidecar,
1495 streams / 48020 events parsed, 4705 beads tracked: 4174 closed, 501 ready,
30 open. Ready/open **tasks**: 490 (152 bug, 36 ci, 37 flake, 38 memory, 227 feature).
**Date:** 2026-12-16. ** bead-state snapshot:** sidecar clone of 2026-12-16 08:41;
bob-cli tree HEAD `93eeda0d` verified where stated below.

## Recommended round (in order — epic phases run sequentially)

| # | Bead | Type / size / +1 | Why this rank |
|---|------|------------------|---------------|
| 1 | bob-cli-wx — docs-check cache clone shares caller's `CARGO_TARGET_DIR` | bug / small / +2 | Verification integrity: a green `just check` can test the wrong binary. Two Dec 14/15 +1s prove silent wrong-binary runs. |
| 2 | bob-cli-ul — pandoc 3.1.3 rejects `commonmark_x+alerts`, 23 lib + 1 CLI failures | ci / medium / +5 | Still live in code (no probe/min-version check); every old-pandoc host stays red. Studied fix included. |
| 3 | bob-cli-y1 — guarded JSON envelopes refuse surrogate-pair emoji | bug / small / +1 | Live (protocol.rs converts each `\uXXXX` alone); breaks Python-`json.dumps` clients. Tight scope, corroborated Dec 15. |
| 4 | bob-cli-np — Obsidian CDP runners abort on long TMPDIR SingletonSocket | ci / small / +3 | Real-Obsidian e2e can't start under agent TMPDIR; only cabinets runner fixed so far. |
| 5 | bob-cli-rq — cabinets-chrome Schema test pins retired open-on-problems contract | ci / small / +3 | Contract decision + one test; **must land before #6** (same reveal path). |
| 6 | bob-cli-s4 — cabinets-navigation Records reveal returns false since ae34dbca | ci / medium / +2 | Same cabinets reveal path as #5; fix after #5 settles the contract. |
| 7 | bob-cli-gd — completion tests run on the 150 ms production deadline | flake / small / +5 | Known fix (route via `bob_completion_command()`); quiets parallel-suite noise across ~7 files. |
| 8 | bob-cli-m1 — dependency stage-opening growth ratio flakes under load | flake / small / +13 | Most-corroborated bead in the project; cold wall-clock sampling. Small, well-specified fix. |

Lander verify-closes (no work phase; re-run the named gate, then close): bob-cli-tf,
bob-cli-ss, bob-cli-s7, bob-cli-vh (with the product-behavior check its note demands),
bob-cli-x6. Details below.

## Per-bead evidence and scope

### 1. bob-cli-wx (bug, small, ready, +2) — fix first
`bob-plugins scripts/docs-check.sh` runs bob-cli's `just docs-check` from the
`~/.cache/bob-plugins-docs` master clone, inheriting the caller's `CARGO_TARGET_DIR`.
The clone's master-built `bob_cli` lands in the caller's target dir and looks fresh,
so a later `just check` / `just docs-gen` silently uses master code. +1 `1mm--code`
(Dec 14): edited `freshness/state.rs`, green `just check`, but `debug/bob` lacked the
new `group_by_note` — integration tests ran against a stale binary. +1 `iv--code`
(Dec 14/15): same mechanism hid a new `-I` flag; 13 tests failed with
`unexpected argument -I` until a forced lib rebuild. Fix per description: give the
cache clone its own `CARGO_TARGET_DIR` (e.g. under `$cache_root/target`).
Note: the fix lives in the **bob-plugins linked repo**, so the phase must open it.
Impact: every other fix in this round is verified by gates this bug can silently void.

### 2. bob-cli-ul (ci, medium, ready, +5) — pandoc capability probe
`just check` fails 23 lib + CLI tests on hosts with pandoc 3.1.3 (`The extension
alerts is not supported for commonmark_x`): `profile.rs:34` and `callouts.rs:555`
pass `commonmark_x+alerts` unconditionally. Verified live on this tree (both strings
present, no probe). It passes here only because this host has pandoc 3.1.11.1; the
Dec 13 x9.land note confirms the code still has no check. Five +1s (up/up.4/uk/ur/v3
landers) reproduce identical failure sets on apollo. Fix options in the bead: probe
once (`pandoc --list-extensions=commonmark_x`) and fall back, or declare/enforce a
minimum pandoc version. Distinct from bob-cli-sy (pandects absent entirely) and
bob-cli-vc (persists past 3.1.11.1) — keep scope to the alerts probe.

### 3. bob-cli-y1 (bug, small, ready, +1) — surrogate-pair emoji
Verified live: `src/native/albums/update/protocol.rs` `\u` arm does
`char::from_u32(code)` per escape, so `\ud83d\ude80` fails with a misleading
`envelope_duplicate_key: invalid unicode scalar`. Every guarded envelope
(`records update`, `albums update`, all `-i` commands) is affected; Python
`json.dumps` escapes non-ASCII by default. +1 from bob-cli-y7.land (Dec 15, at
644e50e). Fix: combine high+low surrogates, keep refusing lone surrogates, and give
the error an accurate code. Explicitly **not** y0 (its bead says no live album writes
fields inline — low priority).

### 4. bob-cli-np (ci, small, ready, +3) — short TMPDIR for the remaining runners
Chromium inherits the long SASE TMPDIR and aborts (`SingletonSocket` path too long),
so owned-Obsidian launches in album/bank/record-card e2e fail before assertions.
Dec 13 x9.land re-check: only `obsidian-cabinets-e2e.cjs` got the short-TMPDIR fix
(2b335af0); the three runners this bead names still need it plus a long-TMPDIR
regression test. Small, bounded runner plumbing.

### 5. bob-cli-rq (ci, small, ready, +3) — decide the Schema-cabinet contract
Since 15c2410d cabinets start closed and problems show only in the closed-header
chip (now the documented glossary:cabinet contract), but
`test-ledger-tools-cabinets-chrome.cjs` still asserts Schema resurfaces on problems.
Decide which contract wins (likely the new one), then align the test — or restore
resurfacing and update docs/glossary. Run `npm run build`, `build:check`, `npm test`.

### 6. bob-cli-s4 (ci, medium, ready, +2) — Records reveal after ae34dbca
`test-ledger-tools-cabinets-navigation.cjs:213` fails: `propertyCardCabinetHostRevealNavigation`
returns false for Records after ae34dbca scoped cabinet navigation. Same 241al reveal
path as #5 and adjacent to rp/s5 — sequence **after #6's predecessor (#5)** to avoid
colliding edits.

### 7. bob-cli-gd (flake, small, ready, +5) — pin completion-test deadlines
`tests/cli/stats.rs::completion_includes_worked` builds `__complete` from
`bob_command()` instead of `bob_completion_command()`, so it runs on the 150 ms
production deadline and flakes under parallel load; ~7 files share the pattern
(siblings f2/g8/3j own two of them — coordinate, don't duplicate). Fix helper usage,
leave the production default alone.

### 8. bob-cli-m1 (flake, small, ready, +13) — dependency-stage measurement
`test-navigation-dependencies-stage-performance.cjs:64` takes one cold wall-clock
sample for 200/400/1000 tasks; scheduler/JIT noise trips the growth assertion and the
absolute budgets (+1s show both modes). Thirteen corroborations — the project's
noisiest gate. Fix the measurement (warmup/min-of-N, CPU-time seam per the n5.5
precedent); do not just raise limits.

## Lander verify-close bundle (no phases)

- **bob-cli-tf** (ci, +6): the three `collapsible_if` sites are already collapsed
  into let-chains on HEAD (`clip_placement.rs:489` area, `pomodoro_close.rs:368/385`
  area). Re-run `just lint`; close on green.
- **bob-cli-ss** (ci): two lander notes (Dec 2, Dec 13) say the unused-code
  diagnostics are gone (79633645) and CI lint passed twice. Re-run `just check`'s
  lint stage; close on green.
- **bob-cli-s7** (ci, +1): time-bomb fixed by `guard_now()` clock pinning (0ce0766a);
  full `just check` passed 13,841 tests per s8.land. Re-run the one test unpinned
  (real clock); close on green.
- **bob-cli-vh** (ci, +4): x9.land re-check says bob-plugins 968ebec2 fixed the
  test — but explicitly demands confirming the **product** still removes the dead
  Done button after rename/delete (the commit changed the test). Verify behavior,
  then close or re-scope.
- **bob-cli-x6** (ci, xsmall, +1): `docs/reference/glossary.md` drift from a6805039;
  `glossary.md` has been regenerated since (edd11bf3). Re-run `just docs-check`;
  close on green, else regenerate (minutes).

## Deliberately excluded

- **bob-cli-gy** (vault plan-archive leak): vault side mitigated (AGENTS.md + `.gitignore`
  `/sdd/`); the remaining root cause needs a **sase-project** bead, which a bob-cli
  agent cannot file (no project flag). Escalate, don't phase.
- **bob-cli-fz** (Chromium hangs, flake, large, +12): host-environment wedge needing
  harness timeouts + cleanup; large and lower certainty. First overflow candidate.
- **bob-cli-gz** (flake, small, +5/6): next flake in line after m1/gd. Second overflow.
- **bob-cli-9x** (vault-sync halt alert, feature, large): needs a delivery-channel
  decision (Prometheus→Alertmanager→Mail route proposed Nov 6); a design task first,
  not this fix round.
- **bob-cli-y0** (medium): bead states priority is low (no live inline-YAML writers).
- **bob-cli-ew** (bug, small, +3): needs the Mac (`scutil HostName`) and chezmoi
  rollout; host-dependent, save for a Mac-online round.
- **bob-cli-jg / bob-cli-tg** (perf, medium/large): profile-first performance work;
  separate perf round, possibly with jg→tg ordering (jg is tg's measured cost).
- **Memory tasks** (38 ready, top +2): documentation-only; batch separately, never
  ahead of red gates.
- **Feature backlog** (227 ready): no feature outranks a red or integrity-compromised
  gate; revisit after this round lands (nearest: bob-cli-rs docs headroom is trivial
  but impact-free).

## Method notes and caveats

- Ranked by: (a) does it break or void `just check` / `npm test` gates, (b) data
  safety, (c) corroboration count as independent-reproduction proxy, (d) size
  (small first), (e) recency of confirmation.
- Current-tree verification was done by direct inspection (code at HEAD, pandoc
  3.1.11.1 on this host, bead-page re-check notes through Dec 15). Full `just check`
  was not re-run from this research turn; the epic's first phase should re-baseline.
- Reads used the opened `bob-cli--beads` sidecar pages/events inside this workspace
  (audited `sase bead read` resolves to the sase-project store from a sase
  workspace, so per-bead audit reads were not available here). Counts were derived
  from event-stream replay, not `issues.jsonl`.
- In-progress beads (16) were left alone; none of the ranked beads overlap them.
