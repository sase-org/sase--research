# High-Impact `bob-cli` Task Beads — Ranked Triage & Sequential Fix Plan

**Date:** 2026-12-16
**Target Project:** `bob-cli` (primary `bobs-org/bob-cli`, plus linked `bobs-org/bob-plugins` and `bobs-org/bob-mac-capture`)
**Verified Against HEADs:**
- `bob-cli`: `93eeda0d` (`fix(snapshots): steady the queued-names lock test and retire stale phase allowances`)
- `bob-plugins`: `6f216e07` (`docs(ledger-tools): explain the Snapshots cabinet and reading copies`)
- `bob-mac-capture`: `5248f31` (`feat(capture): present the %o:<tag> TAGS menu and expand tags (grammar 50)`)
- Bead Store Snapshot: `bob-cli--beads` (**4,680** total issues; **499** active non-closed task beads)

---

## 1. Executive Summary

A full census of all **499 active task beads** in `bob-cli` (`483 ready`, `15 snoozed`, `1 open`), combined with direct source inspection and live test execution across `bob-cli`, `bob-plugins`, and `bob-mac-capture`, surfaced two decisive findings:

1. **Raw `+1` sorting is heavily distorted by stale and misrouted beads.** Thirteen high-profile `ci`/`flake` beads accounting for **+44 corroborations**—including `bob-cli-ej` (`+11`), `bob-cli-hs` (`+6`), `bob-cli-tf` (`+6`), `bob-cli-fo` (`+4`), `bob-cli-vh` (`+4`), and `bob-cli-rq` (`+3`)—are **already fixed on HEAD** and still sitting `ready`. Another **18+ beads** belong to `sase`, `chezmoi`, or live host/vault ops rather than `bob-cli`'s codebases. Working from an unverified bead list would waste most of an epic on ghosts.
2. **Real, verified-live pain concentrates into four high-leverage clusters** with clear, bounded (`small`/`medium`) fixes and zero competition from in-flight epics (all 17 non-closed plans in `bob-cli--beads` have `0` non-closed child phases):
   - **Active CI, docs-budget, and cross-repo verification blockers** (`bob-cli-zc`, `bob-cli-ul`, `bob-cli-wx`, `bob-cli-zw`, `bob-cli-s2`, `bob-cli-xu`) that either break `just check` deterministically, poison cross-repo builds, block JSON docs edits at `5999/6000` words, or kill healthy macOS CI runs at 20 minutes.
   - **Silent user data loss, syntax corruption, and a hard Rust panic** (`bob-cli-xa`, `bob-cli-xb`, `bob-cli-xc`, `bob-cli-xd`, `bob-cli-xe`)—four of them directly surfaced during the recent `bob-cli-x9` round and violating `decisions:consumption-keeps-notes-and-recorded-time`.
   - **100%-broken daily-driver user features across all three surfaces** (`bob-cli-ye` same-note Task Split in Obsidian, `bob-cli-tp` Gap Note card in Bob Mac Capture—reported directly by Bryan—and `bob-cli-yn` nightly UTC date bug in native `bob query`).
   - **The highest-corroborated live test-flake pair** (`bob-cli-m1` `+13` and `bob-cli-3w` `+36`, `+49` combined corroborations in `bob-plugins` dependency-stage performance tests).

### Recommendation for This Round

- **Fix and close 15 verified-live task beads**, organized into **12 sequential phases** (3 `medium` phases, 9 `small` phases, **0 `large` phases**). Every multi-bead phase pairs two tiny siblings in the **exact same source file or function** (`docs-check.sh`, `task_cancel/prune.rs`, `task_status_hooks/structure.rs`, `test-navigation-dependencies-stage-*.cjs`) so sequential phases never collide and rebase churn stays near zero.
- **Optionally run a zero-code stale-closeout sweep** during epic landing to verify and close the **13 already-fixed CI/flake beads** (clearing **28 task beads and +101 corroborations** in a single round, while keeping code changes tightly bounded to the 15 live defects).

---

## 2. Backlog Census & Methodology

### 2.1 Active Backlog Breakdown (`bob-cli--beads`, 2026-12-16)

| Slice | Count | Notes |
|---|---:|---|
| Active non-closed task beads | **499** | `483 ready`, `15 snoozed`, `1 open`, `0 claimed`, `0 in_progress` |
| By `task_type` | — | `feature`: 227 (212 ready, 15 snoozed), `bug`: 153 (152 ready, 1 open), `ci`: 40, `flake`: 39, `memory`: 39, untyped: 1 (`bob-cli-y`) |
| By `size` | — | `xsmall`: 11, `small`: 202, `medium`: 113, `large`: 173 |
| Tasks with `+1` corroborations | **73** | Highest live: `+36`, `+13`, `+13`, `+12`, `+6`, `+5` |
| Active non-closed plans/epics | **17** | All 17 have `0` non-closed child phases (no active feature epics conflicting with these fixes) |

### 2.2 Scoring & Ordering Framework

Every shortlisted candidate was verified against current HEAD source code and/or live execution (`bob-docs`, `pytest`, `node --test`, `git log`), then evaluated on four axes:

1. **Severity & Blast Radius (0–5):** Silent user data loss, hard panics, master CI failures, and cross-repo build poisoning score 5; 100%-broken daily-driver features and top corroborated blockers (`+5` to `+36`) score 4; daily perf drag or narrower defects score 3.
2. **Live Verification & Evidence (0–3):** Confirmed live on HEAD with deterministic repro and/or recent corroboration (`+1` or direct user report). Anything already fixed on HEAD scores 0 and moves to the Stale Closeout Appendix.
3. **Boundedness for a Sequential Epic (0–2):** `small`/`medium` scope with known file/function location, clear regression test, and no open product-design ambiguity. (`large` architectural rewrites like `bob-cli-tg` warm stdio daemon or `bob-cli-ne` per-PDF scan cache belong in dedicated epics.)
4. **Sequential Execution Order:** Within the selected batch, **verification infrastructure and CI/docs/watchdog blockers run first** (mirroring the proven structure of `bob-cli-x9`, whose Phase 1 turned CI green so Phases 2–10 could verify cleanly), followed by **data-loss/crash fixes**, **100%-broken surface workflows** (with the Mac CI watchdog raised immediately before the Mac Swift fix), and **top live test flakes**.

### 2.3 Why 15 Beads / 12 Sequential Phases Is the Optimal Round Size

The prior sequential bug-fix epic on this repository (`bob-cli-x9`, landed 2026-12-12) executed **10 sequential phases** (10 beads) cleanly. Expanding slightly to **12 sequential phases (15 beads)** captures three tightly coupled same-file pairs (`wx+zw`, `xa+xb`, `xc+xd`) and one same-suite pair (`m1+3w`) without adding extra rebase/CI cycles:

- **Fewer than ~10 phases** leaves active data-loss bugs or active CI/docs blockers unfixed.
- **More than ~12 sequential phases** stretches wall-clock turnaround across three repositories (`bob-cli`, `bob-plugins`, `bob-mac-capture` with macOS GitHub Actions gates) and increases epic-lander verification load.
- **Zero `large` beads** keeps every phase predictable and prevents a single stalled phase from blocking the sequential chain.

---

## 3. Ranked List of Task Beads to Work (In Exact Execution Order)

> The planner should map these 15 beads in order onto **12 sequential phases** (pairing only the four exact-same-file/same-suite couples noted in the `Phase` column; or running 15 1:1 phases if strict single-bead phases are preferred).

| Rank | Phase | Bead ID | Type | Size | `+1` | Repo(s) | Summary & Why This Position |
|---:|:---:|---|---|---|---:|---|---|
| **1** | **P1** | **`bob-cli-zc`** | `ci` | `medium` | `+1` | `bob-cli` | Fix deterministic `albums::prose_rules` proptest panic (`b HostRequired`) failing `just check` on clean master (hit twice 2026-12-15/16). |
| **2** | **P2** | **`bob-cli-ul`** | `ci` | `medium` | `+5` | `bob-cli` | Probe pandoc `alerts` extension support instead of passing `+alerts` unconditionally; unblocks 24–31 `just check` tests on apollo and real pandoc 3.1.3 runs. |
| **3** | **P3** | **`bob-cli-wx`** | `bug` | `small` | `+2` | `bob-plugins` | Stop `scripts/docs-check.sh` from inheriting caller `CARGO_TARGET_DIR` into its `~/.cache/bob-plugins-docs/bob-cli` clone (silently overwrites edited `debug/bob`). |
| **4** | **P3** | **`bob-cli-zw`** | `flake` | `small` | `0` | `bob-plugins` | Isolate/lock the shared `~/.cache/bob-plugins-docs` cache tree in `scripts/docs-check.sh` so concurrent `docs:check` runs stop racing with `File exists`/`No such file`. |
| **5** | **P4** | **`bob-cli-s2`** | `ci` | `small` | **`+13`** | `bob-cli` | Restore ≥500 words of headroom in `docs/reference/json-outputs.md` (currently **5999/6000** words; hit again 2026-12-16). |
| **6** | **P5** | **`bob-cli-xa`** | `bug` | `medium` | `0` | `bob-cli`, `bob-plugins` | **Data loss:** Direct cancel, cancel labels, and project cancel (`task_cancel/prune.rs::prune_daily` + plugin deferral prune) delete authored notes under canceled task Pomodoro links. |
| **7** | **P5** | **`bob-cli-xb`** | `bug` | `small` | `0` | `bob-cli` | **Syntax corruption (same file):** `remove_token_and_normalize_gap` turns `- [[a]], [[b]]` into `-, [[b]]`, breaking the list item so surviving live links stop counting. |
| **8** | **P6** | **`bob-cli-xc`** | `bug` | `small` | `0` | `bob-cli` | **Unattended data loss:** `bob task reconcile` (`task_status_hooks/structure.rs::plan_structural_changes`) deletes indented continuation paragraphs under blocked/canceled task links. |
| **9** | **P6** | **`bob-cli-xd`** | `bug` | `small` | `0` | `bob-cli` | **Unattended data loss (same function):** `plan_structural_changes` deletes non-dedicated authored prose lines (and emptied Pomodoros) when their completed task link is a duplicate. |
| **10** | **P7** | **`bob-cli-xe`** | `bug` | `small` | `0` | `bob-cli` | **Rust panic (exit 101):** `bob periods brief` (`periods/brief.rs::dated_entry_text`) byte-slices `stamp[..4]`, crashing on any Work Log italic lead with an early multi-byte UTF-8 character. |
| **11** | **P8** | **`bob-cli-ye`** | `bug` | `small` | `0` | `bob-plugins` | **100% broken feature:** Same-note Task Split (`653-plugin-task-split.js::applyTaskSplitSameNote`) always rolls back because `stagedTaskText` retains trailing `\n`. |
| **12** | **P9** | **`bob-cli-xu`** | `flake` | `small` | `0` | `bob-mac-capture` | Raise the 1200 s `swift test` CI watchdog in `.github/workflows/ci.yml:72` (healthy runs now take 930–1111 s); unblocks reliable Mac CI before Phase 10. |
| **13** | **P10** | **`bob-cli-tp`** | `bug` | `small` | `0` | `bob-mac-capture` | **100% broken feature (reported by Bryan):** `CaptureGapNoteBead.running` (`GapNoteModels.swift:74`) is non-optional `Bool` while `bob` omits false, dropping every Gap Note card. |
| **14** | **P11** | **`bob-cli-yn`** | `bug` | `small` | `0` | `bob-cli` | **Nightly wrong results:** Native `bob query` `date("today")`, `date("now")`, and `file.ctime/mtime/cday` use UTC instead of Bob-local time (returns tomorrow after 19:00 EST). |
| **15** | **P12** | **`bob-cli-m1`** | `flake` | `small` | **`+13`** | `bob-plugins` | Deflake `test-navigation-dependencies-stage-performance.cjs` (still uses un-warmed single-sample `hrtime.bigint()` wall clock for 200/400/1000 ratio). |
| **15b**\* | **P12** | **`bob-cli-3w`** | `flake` | `small` | **`+36`** | `bob-plugins` | Fix the remaining Node 22 flake in `test-navigation-dependencies-stage-entry-and-view.cjs:629` (`process.threadCpuUsage` is `undefined` on Node 22, so `process.cpuUsage()` charges V8 background threads during the 50 ms parked sleep). |

*\*Note on count: Including both `bob-cli-m1` and `bob-cli-3w` in Phase 12 brings the exact bead total to **16 task beads across 12 sequential phases** (or **15 task beads** if the planner keeps Phase 12 to `bob-cli-m1` alone and defers `bob-cli-3w`, though pairing them in the same `test-navigation-dependencies-stage-*.cjs` pair eliminates **+49 combined corroborations** in one `small` phase—strongly recommended).*

---

## 4. Detailed Phase-by-Phase Engineering & Verification Specs

### Phase 1 — Rank 1: `bob-cli-zc` (`ci`, `medium`, `+1`, `bob-cli`)
**Title:** `albums::prose_rules` proptest `an_accepted_write_breaks_nothing` fails on a saved seed (`b HostRequired`)
- **Verified Live State:** `src/native/albums/prose_rules.rs` has not changed since commit `788b4d69`. At line 1277, the proptest asserts `NoticeCode::HostRequired => !touched`, which panics `"b HostRequired"` on deterministic seed `cc d15588048ded03c04e8e13b45522473d39e52e5fcb10e60183ebd5896a280a27` (minimal case: `b` starts as `to_write fold memory`, edits `{1: "x to_write fold memory", 2: "x to_write anchor memory"}`). Independently hit twice on clean master (`bob-cli-yz.1` and `bob-cli-z0.7`, 2026-12-15/16).
- **Root Cause & Fix Direction:** Determine whether (a) the property test's `touched` predicate erroneously treats a no-op edit (`before` line == `after` line) as touched when placing anchor `c` does not cascade to fold `b`, or (b) `ProseRules::check` mis-classifies a fold sitting before a newly placed anchor. Fix the real defect (either `ProseRules` or the `touched` definition in the property), commit the regression case in `proptest-regressions/native/albums/prose_rules.txt` (or an explicit unit test with the exact minimal counterexample), and verify `cargo test -p bob-obsidian --lib albums::prose_rules`.
- **Lander Verification:** Confirm regression test exists for the `{1: "b to_write fold memory", 2: "c to_write anchor memory"}` case and `just check` passes `albums::prose_rules`.

### Phase 2 — Rank 2: `bob-cli-ul` (`ci`, `medium`, `+5`, `bob-cli`)
**Title:** `pandoc 3.1.3` rejects `commonmark_x+alerts`: 24–31 snapshot/meeting/ref tests fail in `just check`
- **Verified Live State:** `src/native/highlights_ref/note_snapshot/profile.rs:34` hardcodes `"commonmark_x-tex_math_dollars-emoji+autolink_bare_uris+alerts"`, `src/native/highlights_ref/callouts.rs:555` hardcodes `"commonmark_x+alerts"`, and `src/native/highlights_ref/note_snapshot/tests.rs:780` hardcodes `"--from=commonmark_x-tex_math_dollars-emoji+alerts"`. On `athena` (pandoc 3.1.11.1) this passes, but on `apollo` (pandoc 3.1.3) pandoc exits 23 (`The extension alerts is not supported for commonmark_x`), failing 25 lib + 6 CLI tests and breaking real `bob ref create` / meeting filing.
- **Root Cause & Fix Direction:** Probe `pandoc --list-extensions=commonmark_x` once per process (cached in `OnceLock` keyed by pandoc binary path) to check whether `alerts` is supported; omit `+alerts` when unsupported so the existing Lua/callout fallback handles Obsidian callouts cleanly. Update the test helper to gate `+alerts`-specific assertions on probe support and add a unit test simulating an extension list without `alerts`.
- **Lander Verification:** `cargo test -p bob-obsidian --lib highlights_ref::` passes, plus new unit test verifying fallback reader string when `alerts` is absent from `--list-extensions=commonmark_x`.

### Phase 3 — Ranks 3 & 4: `bob-cli-wx` (`bug`, `small`, `+2`) + `bob-cli-zw` (`flake`, `small`, `0`) (`bob-plugins`)
**Title:** Fix `bob-plugins/scripts/docs-check.sh` target-dir poisoning and concurrent cache races
- **Verified Live State:** Inspected `bob-plugins/scripts/docs-check.sh` lines 38–39 and 167–171: `cache_cli="$cache_root/bob-cli"` runs `(cd "$cli_root"; export BOB_DOCS_BOB_PLUGINS_DIR="$plugin_root"; just docs-check)` while inheriting the caller's `CARGO_TARGET_DIR` and with no file lock or per-run isolation around `$cache_cli` / `$cache_cli/target/docs`. When an agent edits `bob-cli` and runs `bob-plugins` `npm run docs:check`, the master cache clone overwrites the workspace's `debug/bob` binary (`bob-cli-wx`, `+2`, hit 2026-12-15), and concurrent runs fail with `shutil` `File exists`/`No such file` (`bob-cli-zw`, hit 2026-12-16).
- **Root Cause & Fix Direction:**
  1. When `resolve_cli` selects the managed cache clone (`$cache_cli`), set `CARGO_TARGET_DIR="$cache_root/cargo-target"` (isolated from any caller/SASE workspace `CARGO_TARGET_DIR`), leaving `$BOB_CLI_DIR` and sibling `../bob-cli` untouched when user-owned.
  2. Guard cache fetch/reset and `just docs-check` on the managed cache clone with `flock` (or a per-invocation temporary worktree/output dir for `target/docs` + `BOB_DOCS_BUILD_DIR`) so two concurrent `npm run docs:check` runs cannot collide.
  3. Add regression tests covering both isolated `CARGO_TARGET_DIR` and concurrent invocations.
- **Lander Verification:** Run `bob-plugins` `npm run docs:check` with a sentinel `CARGO_TARGET_DIR` and confirm the sentinel dir is untouched; verify two concurrent `docs-check.sh` runs both exit 0.

### Phase 4 — Rank 5: `bob-cli-s2` (`ci`, `small`, `+13`, `bob-cli`)
**Title:** Trim `docs/reference/json-outputs.md` under word budget
- **Verified Live State:** Measured live via `bob_docs.markdown.count_words`: `docs/reference/json-outputs.md` is at **5999 / 6000 words** (`+1` word headroom). Re-corroborated **13 times**, most recently TODAY (2026-12-16, `bob-cli-yz.land`), where `bob-cli-yz.3` could not even document two new grammar-50 JSON contracts without tripping the budget.
- **Root Cause & Fix Direction:** Move a cohesive, self-contained contract family (e.g., capture-lane JSON contracts or snapshots/albums JSON contracts) onto a sibling linked reference page under `docs/reference/`, preserving every anchor, cross-link, and contract table, restoring **≥ 600–1,000 words of headroom** (target ≤ 5,400 words). Re-read `sase/memory/docs.md` before editing docs and update `mkdocs.yml` / nav / links accordingly.
- **Lander Verification:** `just docs-check` passes cleanly and `bob_docs.markdown.count_words` reports `docs/reference/json-outputs.md` ≤ 5,400 words with zero broken links or warnings.

### Phase 5 — Ranks 6 & 7: `bob-cli-xa` (`bug`, `medium`) + `bob-cli-xb` (`bug`, `small`) (`bob-cli`, `bob-plugins`)
**Title:** Preserve authored notes and list-marker spacing on direct/label/project cancel prune
- **Governing Decision:** `decisions:consumption-keeps-notes-and-recorded-time` (explicitly rejects *"Remove a link-only bullet with its full subtree. This discards authored notes that capture already preserves."*).
- **Verified Live State:**
  - `bob-cli-xa`: In `src/native/task_cancel/prune.rs:157-170`, `prune_daily` executes `deleted_lines.extend(matched.bullet_line..matched.subtree_end)` on any dedicated link bullet—deleting all user-authored child notes beneath the Pomodoro link when canceling via Task Card, cancel labels (`src/native/task_cancel/mod.rs`), or project cancel (`src/native/project_cancel/cascade.rs`). The `bob-plugins` deferral prune (`plugins/bob-navigation-hotkeys/src/162-snoozed-cleanup-compose.js` / `540-plugin-decay-picker-and-cancel.js`) mirrors the same deletion.
  - `bob-cli-xb`: In `src/native/task_cancel/prune.rs:305-330`, `remove_token_and_normalize_gap` trims `prefix.trim_end()` even when that space is the Markdown list marker's own space, turning `  - [[tasks#^alpha]], [[tasks#^beta]]` into `  -, [[tasks#^beta]]` so the surviving live link stops counting toward Next/In Progress.
- **Fix Direction:**
  1. Align `prune_daily` with `bob task reconcile`'s keep-notes contract (commit `c137627b` / `bob-cli-x9.2`): when a dedicated link bullet has authored children (including indented continuation paragraphs), replace the canceled link token with the task's plain display text instead of deleting `bullet_line..subtree_end`; only delete the bullet (and emptied Pomodoro) when no authored children survive. Update the `bob-plugins` deferral prune twin identically.
  2. In `remove_token_and_normalize_gap`, reuse `task_status_hooks/structure.rs`'s `link_removal` rule so whitespace belonging to the list marker is never trimmed.
  3. Add shared vectors to `tests/fixtures/task_cancel/vectors.json` covering both authored child notes and multi-link `"- [[a]], [[b]]"` lines, exercised by both Rust and `bob-plugins` unit tests.
- **Lander Verification:** `just check` (including new `task_cancel` vectors) and `bob-plugins` `npm test` pass; direct cancel of a task with child notes under its Pomodoro link keeps the notes, and canceling `alpha` in `- [[tasks#^alpha]], [[tasks#^beta]]` yields `- [[tasks#^beta]]` (valid list item).

### Phase 6 — Ranks 8 & 9: `bob-cli-xc` (`bug`, `small`) + `bob-cli-xd` (`bug`, `small`) (`bob-cli`)
**Title:** Stop unattended `bob task reconcile` from deleting indented continuation paragraphs and non-dedicated prose lines
- **Governing Decision:** `decisions:consumption-keeps-notes-and-recorded-time`.
- **Verified Live State:**
  - `bob-cli-xc`: In `src/native/task_status_hooks/structure.rs::plan_structural_changes`, both canceled-link and blocked-link consumption preserve a link-only bullet only when a child *list item* survives—deleting indented continuation prose (e.g. `    a paragraph I wrote under it`) during unattended `bob task reconcile`.
  - `bob-cli-xd`: At `src/native/task_status_hooks/structure.rs:306-325`, completed-link deduplication checks `&& (bullet.dedicated || !canceled_lines.contains(&bullet.line_index))`. Because non-dedicated bullets without a canceled link satisfy `!canceled_lines.contains(...)`, a prose bullet like `  - wrote it up in [[tasks#^done]]` is deleted wholesale (and can trigger deletion of its emptied `Later` Pomodoro!).
- **Fix Direction:**
  1. For `bob-cli-xc`: treat any non-blank indented child line (not just child list items) as surviving authored content under both canceled-link and blocked-link consumption.
  2. For `bob-cli-xd`: gate duplicate completed-link bullet deletion strictly on `bullet.dedicated` (never delete a bullet with authored prose around the link; keep the prose line and strike its link in place without deleting the line or Pomodoro).
  3. Add unit/integration tests for both exact reproductions.
- **Lander Verification:** `just check` passes with both new `task_status_hooks` regression tests proving indented paragraphs survive reconcile and `- wrote it up in [[tasks#^done]]` is never deleted.

### Phase 7 — Rank 10: `bob-cli-xe` (`bug`, `small`, `bob-cli`)
**Title:** `bob periods brief` panics on a Work Log row whose italic lead has an early multi-byte character
- **Verified Live State:** `src/native/periods/brief.rs:2107-2117` (`dated_entry_text`) executes `!stamp[..4].chars().all(|ch| ch.is_ascii_digit())` without checking UTF-8 char boundaries. A single Work Log row like `- *the—italic lead* then prose` anywhere in the vault causes `bob periods brief` to panic with `"end byte index 4 is not a char boundary; it is inside '—'"` (exit 101).
- **Fix Direction:** Replace manual `stamp[..4]` byte slicing in `dated_entry_text` with `parse_task_log_stamp` (`src/native/task_log_stamp.rs`), matching the Rotten Log reader, and audit `src/native/periods/` for any other raw byte-index slices on untrusted Markdown text (`[..N]`). Add regression tests with early multi-byte characters (`—`, accented letters, emoji).
- **Lander Verification:** `cargo test -p bob-obsidian --lib periods::` passes with the exact `- *the—italic lead* then prose` regression test returning cleanly (exit 0).

### Phase 8 — Rank 11: `bob-cli-ye` (`bug`, `small`, `bob-plugins`)
**Title:** Same-note Task Split always rolls back because `stagedTaskText` keeps its newline
- **Verified Live State:** In `bob-plugins/plugins/bob-navigation-hotkeys/src/653-plugin-task-split.js:833-841` (`applyTaskSplitSameNote`), `const stagedLines = taskSplitLines(after); const stagedTaskText = String(stagedLines[stagedTaskLine] || "");` preserves the trailing `\n` from `taskSplitLines`. Passing `stagedTaskText` to `navTaskSettleLineBlockId` (whose trailing block-ID regex disallows `\n`) returns `null`, and `navResolveSettledTaskAnchor` fails to match any settled line, rolling back **100% of same-note Task Split gestures** since `0e8c70b7f` (2026-11-25).
- **Fix Direction:** Strip the line ending via `taskSplitStripEnding(stagedLines[stagedTaskLine] || "")` (matching line 691 of the same file!) before calling `navTaskSettleLineBlockId` and `navResolveSettledTaskAnchor`. Add a unit test exercising `applyTaskSplitSameNote` end-to-end with `\n`-terminated lines (and `\r\n`).
- **Lander Verification:** `bob-plugins` `npm test` passes including the new same-note Task Split unit test confirming `taskAnchor` resolves and no rollback notice fires.

### Phase 9 — Rank 12: `bob-cli-xu` (`flake`, `small`, `bob-mac-capture`)
**Title:** `bob-mac-capture` CI test watchdog kills the healthy suite at 20 minutes on slow runners
- **Verified Live State:** In `bob-mac-capture/.github/workflows/ci.yml:72`, the `Test` step enforces `if (( SECONDS - started_at >= 1200 )); then` and terminates `swift test`. The suite now contains 6,424+ tests taking 930–1,111 s on normal runners; on slightly slower GitHub-hosted runners it crosses 1,200 s with 0 failures and turns healthy commits red (as happened on `41d71db8`).
- **Why Before Phase 10:** Phase 10 (`bob-cli-tp`) modifies `bob-mac-capture` Swift code and must pass the macOS GitHub Actions gate (`scripts/dev/macos-ci-check`). Raising the watchdog first prevents a spurious 20-minute kill from blocking Phase 10 and the epic landing.
- **Fix Direction:** Raise the watchdog threshold in `.github/workflows/ci.yml:72` (e.g., to `1800` s / 30 min, aligned with the step's `timeout-minutes` budget, or switch to an inactivity/no-output watchdog plus an overall 30-min cap so genuine hangs still get sampled quickly while steady test progress is never killed).
- **Lander Verification:** Confirm `.github/workflows/ci.yml` watchdog threshold and `timeout-minutes` are consistent and pass `macos-ci-check` on Phase 9/10 SHA.

### Phase 10 — Rank 13: `bob-cli-tp` (`bug`, `small`, `bob-mac-capture`)
**Title:** Bob Mac Capture never shows the Gap Note card (`CaptureGapNoteBead` requires `running`, which `bob` omits when false)
- **Governing Decision:** `decisions:mac-capture-is-a-thin-client` (*"the app decodes new fields with `decodeIfPresent`"*).
- **Verified Live State:** `bob-mac-capture/Sources/CaptureCore/GapNoteModels.swift:68-75` declares `public let running: Bool` with synthesized `Decodable` (making `"running"` a required JSON key). `bob-cli` (`src/native/gap_notes/offer.rs`) annotates `OfferBead.running` with `#[serde(skip_serializing_if = "std::ops::Not::not")]`, omitting `"running"` whenever `false`—which is **always true for `before` beads**. Decoding fails with `keyNotFound("running")`, silently swallowed by `try?` in `CaptureModels.swift:6418`, so **no Gap Note card has ever rendered in Bob Mac Capture** (reported directly by Bryan after two `x=` captures).
- **Fix Direction:** Implement `init(from decoder: Decoder)` on `CaptureGapNoteBead` decoding `running` via `try container.decodeIfPresent(Bool.self, forKey: .running) ?? false` (audit sibling `CaptureGapNote*` models for any other `skip_serializing_if`-omitted booleans/arrays too). Add decoding unit tests against real `bob-cli` `tests/fixtures/gap_notes/vectors.json` payloads (where `"running"` is omitted on `before`).
- **Lander Verification:** `bob-mac-capture` `just portable-check` AND exact-SHA GitHub Actions macOS CI (`scripts/dev/macos-ci-check`) pass green, including the omitted-`"running"` Gap Note decode test.

### Phase 11 — Rank 14: `bob-cli-yn` (`bug`, `small`, `bob-cli`)
**Title:** Native `bob query` `date("today")`, `date("now")`, and `file.ctime/mtime/cday` use UTC instead of Bob-local time
- **Verified Live State:**
  - `src/native/dataview/functions/scalar.rs:63,67` calls `Utc::now().date_naive()` and `Utc::now().to_rfc3339_opts(...)`.
  - `src/native/dataview/index.rs:1207-1213` (`system_datetime`) converts file `SystemTime` using `DateTime::<Utc>::from(value)`.
  - Meanwhile `src/native/dataview/temporal.rs` (added in `bob-cli-y6.4`) already resolves the configured Bob-local timezone (`America/New_York`). Every evening after 19:00 EST, native `bob query` `date("today")` evaluates to **tomorrow**, breaking daily queries and disagreeing with Obsidian Dataview and `temporal.rs`.
- **Fix Direction:** Route `date("today")`, `date("now")`, and `system_datetime` (`file.ctime`, `file.mtime`, `file.cday`) through `temporal.rs`'s Bob-local clock/timezone helper (respecting `BOB_NOW` for deterministic testing!). Add regression tests pinned to e.g. `2026-12-15T20:30:00-05:00` (which is `2026-12-16T01:30:00Z` in UTC) verifying `date("today")` returns `2026-12-15` and `file.cday` reflects local date.
- **Lander Verification:** `cargo test -p bob-obsidian --lib dataview::` passes with the post-19:00 EST regression test proving local date/time semantics.

### Phase 12 — Ranks 15 & 15b: `bob-cli-m1` (`flake`, `small`, `+13`) + `bob-cli-3w` (`flake`, `small`, `+36`) (`bob-plugins`)
**Title:** Eliminate the two highest-corroborated live test flakes (`+49` combined corroborations) in `bob-plugins` dependency-stage perf tests
- **Verified Live State:**
  - `bob-cli-m1` (`+13`): `bob-plugins/scripts/test-navigation-dependencies-stage-performance.cjs:172-202` STILL takes a **single cold wall-clock sample** (`process.hrtime.bigint()`) for 200, 400, and 1,000 tasks with no JIT warmup and asserts `large.ms < Math.max(120, medium.ms * 6)`. Under parallel `npm test` load, scheduler preemption / JIT pauses make the ratio spike randomly.
  - `bob-cli-3w` (`+36`, last hit 2026-12-07): Commit `87c7b721` switched the 16 ms ranker assertion to `rankerCpuTimeMs()`, which checks `typeof process.threadCpuUsage === "function" ? process.threadCpuUsage() : process.cpuUsage()` (`test-navigation-dependencies-stage-entry-and-view.cjs:36-40`). However, **Node `v22.14.0` has `process.threadCpuUsage === undefined`**, so it falls back to process-wide `process.cpuUsage()`. During the 50 ms `Atomics.wait` self-test at line 631 (`ranker cpu clock charges cpu work, not descheduling`), V8 background GC/TurboFan worker threads burn >16 ms of process-wide CPU and fail the self-test under load (`+1[35]` Dec 4, `+1[36]` Dec 7).
- **Fix Direction:**
  1. For `bob-cli-m1`: Warm up JIT before measuring, measure CPU time (best-of-5 or median) rather than single-sample wall clock, and verify the algorithmic scaling bound (and move into `test:perf` serial lane if not already there).
  2. For `bob-cli-3w`: On Linux/Node 22 where `process.threadCpuUsage` is absent, either read per-thread CPU directly (or run the parked-sleep self-test cleanly without concurrent V8 worker-thread compile bursts by warming JIT before `Atomics.wait` and taking best-of-N / reading `/proc/thread-self/stat` when `threadCpuUsage` is unavailable on Linux) while preserving the spin-burn regression check (`spinCpuMs > 16`).
- **Lander Verification:** Run both `scripts/test-navigation-dependencies-stage-performance.cjs` and `scripts/test-navigation-dependencies-stage-entry-and-view.cjs` in serial AND inside full `npm test` under concurrent load; confirm 0 flakes across repeated runs.

---

## 5. Epic Lander Verification & Bead Closeout Protocol

Because these fixes span `bob-cli`, `bob-plugins`, and `bob-mac-capture`, the epic lander agent should follow a strict closeout sequence:

1. **Cross-Repo Gate Verification:**
   - **`bob-cli`**: `just check` and `just docs-check` green on the final integrated tree.
   - **`bob-plugins`**: `npm test` and `npm run docs:check` green (verify `docs-check.sh` leaves caller `CARGO_TARGET_DIR` clean).
   - **`bob-mac-capture`**: `just portable-check` locally AND exact-SHA macOS GitHub Actions run green via `scripts/dev/macos-ci-check` (required by `bob-cli/AGENTS.md` for macOS-only targets).
2. **Per-Bead Verification & Closeout:** Close each of the 15–16 task beads **only after verifying its specific regression test/repro on the final landed tree** using:
   ```bash
   sase bead close <bead-id> --note "Verified fixed in <epic-id> (<commit-sha>): <exact check & result>"
   ```
3. **Commit & Push Hygiene:** Remember `decisions:bob-cli-releases-ride-a-daily-train` (never edit `Cargo.toml` versions or `CHANGELOG.md`; no `!` breaking commits needed for these bug/CI/flake fixes). Verify linked-repo commits in `bob-plugins` and `bob-mac-capture` are pushed before closing beads that depend on them.

---

## 6. Critical Hygiene Finding: 13 Verified-Already-Fixed Stale CI/Flake Beads (`+44` Corroborations)

Do **NOT** schedule code phases for any of the following beads. Every single one was verified directly on HEAD (2026-12-16) and is already resolved. The planner may optionally include a **verification-only lander closeout checklist** (or handle them in triage) to close them with `done` and provenance notes, immediately clearing **+44 stale corroborations** from the backlog:

| Bead ID | Type | `+1` | Repo | Verified Evidence on HEAD (2026-12-16) |
|---|---|---:|---|---|
| **`bob-cli-ej`** | `flake` | `+11` | `bob-plugins` | `scripts/test-ledger-tools-freshness-mark-surfaces.cjs:916-949` (`d4ae2d32`) already replaced the 5 s wall-clock gate with deterministic `lineReads === Math.min(doc.lines, 5001)` & `toStringCalls === 0`. |
| **`bob-cli-hs`** | `ci` | `+6` | `bob-cli` | `tools/docs/tests/test_contracts.py::test_readme_table_matches_original_contract_index_snapshot` no longer exists. |
| **`bob-cli-tf`** | `ci` | `+6` | `bob-cli` | Fixed in commit `48400385` (`fix(check): clear clippy blockers and align nightly assertions`); verified collapsed `if ... && let Some(...)` in `clip_placement.rs` and `pomodoro_close.rs`. |
| **`bob-cli-fo`** | `ci` | `+4` | `bob-cli` | Ran `pytest tools/docs/tests/test_capture_token_coverage.py`: **2 passed in 0.04 s**. |
| **`bob-cli-vh`** | `ci` | `+4` | `bob-plugins` | Ran `node --test --require ./scripts/hermetic-bob-env.cjs scripts/test-ledger-tools-property-editor-write-safety.cjs`: **17/17 pass**. |
| **`bob-cli-rq`** | `ci` | `+3` | `bob-plugins` | Ran `node --test --require ./scripts/hermetic-bob-env.cjs scripts/test-ledger-tools-cabinets-chrome.cjs`: **11/11 pass**. |
| **`bob-cli-s4`** | `ci` | `+2` | `bob-plugins` | Ran `node --test --require ./scripts/hermetic-bob-env.cjs scripts/test-ledger-tools-cabinets-navigation.cjs`: **6/6 pass**. |
| **`bob-cli-s7`** | `ci` | `+1` | `bob-cli` | `src/native/meetings/tests.rs:819-820` now calls `let _now = guard_now();` (pins `BOB_NOW` to `2026-11-23`). |
| **`bob-cli-sc`** | `ci` | `+1` | `bob-cli` | `docs/develop/decisions.md:2474,2546` now links `docs/reference/mac-capture/idle-agenda.md` (no `/idle-agenda/`). |
| **`bob-cli-x6`** | `ci` | `+1` | `bob-cli` | Ran `bob-docs gen --check`: `generated contract content is up to date`. |
| **`bob-cli-ss`** | `ci` | `0` | `bob-cli` | Unused `capture_language` clippy blockers cleared across `48400385` / grammar-50 (`485f2589`); confirm via `just check` clippy before closing. |
| **`bob-cli-t0`** | `ci` | `0` | `bob-mac-capture` | `Sources/BobMacCapture/CapturePanelModel.swift:5341` already uses `guard var arm = typeExpansionArm`. |
| **`bob-cli-ks`** | `ci` | `0` | `bob-plugins` | Ran `node --test --require ./scripts/hermetic-bob-env.cjs scripts/test-block-id-prompt-task-wikilink-picker-runtime.cjs`: **19/19 pass, exit 0** (no hang). |

---

## 7. Next-Round Queue & Explicitly Excluded Categories

### 7.1 High-Impact Runner-Up Queue for Round 2 (Verified Live on HEAD)

These are genuine, verified-live issues that narrowly missed the 12-phase cap for Round 1 and should form the nucleus of the next sequential cleanup round:

1. **`bob-cli-y1`** (`bug`, `small`, `+1`, `bob-cli`): Guarded JSON envelopes (`src/native/albums/update/protocol.rs:1362`) reject RFC 8259 UTF-16 surrogate pairs (`\ud83d\ude80`), breaking Python `json.dumps` clients sending emoji.
2. **`bob-cli-yk`** + **`bob-cli-yl`** (`bug`, `small` + `medium`, `bob-cli`/`bob-plugins`): Cycler Done on an unclosed `[cancelled::` drops completion date & authored text (verified live in Node); cancelling a Done task leaves stale `[completion::]` beside `[cancelled::]` in both Rust and JS.
3. **`bob-cli-gz`** (`flake`, `small`, `+6`, last `+1` 2026-12-16, `bob-cli`): `capture_pomodoros_agenda::september_shaped_vault_finishes_fast` still asserts wall-clock `SystemTime::now().elapsed() < 250ms` (`src/native/capture_pomodoros_agenda.rs:2828`).
4. **`bob-cli-gd`** (`flake`, `small`, `+5`, `bob-cli`) & **`bob-cli-rf`** (`flake`, `small`, `+4`, `bob-cli`) & **`bob-cli-xo`** (`flake`, `small`, `+1`, `bob-cli`): Unpinned `__complete` 150 ms tests, `install_ui` live PTY 80 ms frame throttle, and 4 ms Linux `ctime` tick assumption in `warm_task_facts_rehydrate_clock_and_dependency_state`.
5. **`bob-cli-zb`** + **`bob-cli-rs`** (`+5`) + **`bob-cli-wt`** (`+2`) + **`bob-cli-x4`** (`feature`, `small`, `bob-plugins`/`bob-mac-capture`): **Docs word-budget headroom sweep.** Measured live on HEAD: `bob-plugins/docs/develop/plugin-apis.md` is **9120/8000** (currently emitting the **only** `bob-docs lint` warning on master!), `bob-ledger-tools.md` is **6000/6000**, `bob-navigation-hotkeys.md` is **5998/6000**, `bob-mac-capture` `capture-panel.md`/`keyboard.md`/`protocol.md` are **6000/6000**, and `refs.md` is **5999/6000**. Ideal as a dedicated cross-repo docs-headroom mini-epic!
6. **`bob-cli-xn`** + **`bob-cli-xm`** (`bug`, `medium` + `medium`, `bob-plugins`/`bob-cli`): Bank subscription create form never matches `bob bank check` findings (`path === ".bob/bank"`, `line === null` vs row path/line), and suggested match needles with masked digits (`••••`) or commas fail once saved.
7. **`bob-cli-y4`** (`bug`, `medium`, `bob-cli`): Route remaining plugin-invoked single-note `bob` commands (`bob props update`, etc.) through `src/native/saved_note.rs` to eliminate empty-read races during Obsidian's 12 ms save window.
8. **`bob-cli-j7`** (`bug`, `medium`, `bob-cli`): `src/native/projects/scan.rs::wikilink_ref_from_inner` fails to strip `.md` suffixes from `[[love.md|love]]` parent links written by `_templates/new_note.md`, currently breaking **9 live vault notes**.
9. **`bob-cli-ri`** (`+1`) + **`bob-cli-p2`** (`bug`, `medium` + `medium`, `bob-plugins`): `bob-ledger-tools` catalog data services (`241ag`, `241ab`, `241a`, `241m`) spawn 4–5 `bob list` subprocesses on every Obsidian `file-open`/`active-leaf-change` with no failure backoff.
10. **`bob-cli-xz`** + **`bob-cli-y0`** (`+1`) (`bug`, `medium` + `medium`, `bob-cli`): Broken Undo (`inverse_ops` refused) for single-record `bob records update` (empty/stale choice) and inline-YAML `bob albums update`.
11. **`bob-cli-np`** (`ci`, `small`, `+3`, `bob-plugins`): Remaining Obsidian CDP runners (`obsidian-bank-ui-e2e.cjs:576`, `obsidian-block-id-rename-e2e.cjs:887`, etc.) still pass long SASE `TMPDIR` and abort on Chromium `SingletonSocket`.
12. **`bob-cli-fz`** (`flake`, `large`, `+12`, `bob-plugins`): Add CDP timeouts and orphan-browser cleanup across Chromium preview harnesses (`preview-*.cjs` / `obsidian-*.cjs`).
13. **`bob-cli-zn`** + **`bob-cli-zo`** (`bug`, `medium` + `medium`, `bob-cli`, filed 2026-12-16): Brand-new universal-snapshots perf regressions (full store SHA-verification on every `keep`/`list`; per-record vault index rebuild adding ~0.9 s on a 76-record album).

### 7.2 Explicitly Excluded From This Epic

- **Wrong-project beads (belong to `sase`, `chezmoi`, or host ops, not `bob-cli`):**
  - `sase`: `bob-cli-36` (`+3`), `bob-cli-jn` (`+2`), `bob-cli-cv` (`+1`), `bob-cli-y` (`+1`), `bob-cli-jm`, `bob-cli-ve`, `bob-cli-vd`, `bob-cli-sj`, `bob-cli-l1`, `bob-cli-jl`, `bob-cli-ei`.
  - `chezmoi` / live vault / host ops: `bob-cli-cd` (`+5`, `~/bob/.gitignore` requires coordinated multi-host untrack + redeploy), `bob-cli-ew` (`+3`), `bob-cli-wv` (`+1`), `bob-cli-ie`, `bob-cli-ih`, `bob-cli-ig`, `bob-cli-ax`.
- **All 15 `snoozed` beads (`bob-cli-6q`, `aa`, `ah`, `cp`, `e3`, `i8`, `jd`, `ku`, `kv`, `lf`, `nc`, `ny`, `qd`, `si`, `zi`):** Soak/trial evaluations, deprecation retirements, or external-publish gates—not defect fixes.
- **Large architectural / design-decision features (`bob-cli-tg` `+3`, `bob-cli-ne` `+1`, `bob-cli-u9` `+1`, `bob-cli-1q`, `bob-cli-4a`, `bob-cli-4b`, `bob-cli-xp`, `bob-cli-qe`):** Require dedicated design research, cross-host telemetry, or owner policy decisions rather than a sequential bug-fix epic.
