# Athena overnight notifications — legitimate-issue audit (Nov 28–29, 2026)

_Researcher mus, swarm of 5. Independent report. Observed from apollo, auditing athena._
_Date: 2026-11-29 (UTC). Window: last night = 2026-11-28 18:00 EST → 2026-11-29 07:00 EST._

## Question

Bryan received a lot of SASE notifications on athena last night. Which of them
point to real issues worth fixing, and in what priority order?

## Method

- Opened research checkout via `sase repo open research -r "Write this research report"`.
  Path: `/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/sase/repos/research`.
- Listed notifications on athena over SSH:
  `ssh athena 'sase notify list -j -l 100'` (100 rows, saved to `/tmp/athena_notify.json`).
- Filtered to the overnight window by `timestamp` (`-05:00` = EST).
- Read every in-window axe digest file (`~/.sase/axe/error_digests/digest_*.txt`)
  plus the two adjacent multi-cause digests (Nov 28 09:36, Nov 27 15–18h).
- Read the in-window bead triage `task.md` files for `sase-1w0`, `bob-cli-rq`,
  `bob-cli-rt` on athena, and cross-checked senders (`axe`, `bead`,
  `remote-attention`).
- Traced each cause into the sase checkout at
  `/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15`
  (`src/sase/scripts/sase_chop_artifact_run_prune.py`,
  `src/sase/core/agent_artifact_run_protection.py`,
  `src/sase/core/_sidecar_protection_label.py`,
  `src/sase/agents_sync/publication_completion.py`,
  `tests/core/test_agent_artifact_run_protection_unconnected.py`).
- Checked `sase repo list --all` on athena for the `roost` project state.
- Did NOT open any peer report (`__cdx`, `__cld`, `__grk`, `__gem`) from this swarm.
  Prior completed research (base `.md` files, e.g. `agent_publication_errors_still_occurring.md`)
  was used only as background.

## What "last night" actually contained

Total athena inbox in the fetch: 100 rows (43 `axe`, 46 `bead`, 6 `remote-attention`, rest misc).

In-window (18:00 Nov 28 → 07:00 Nov 29 EST), the inbox is dominated by one repeating signal:

| Time (EST) | Sender | Note | Digest file |
|---|---|---|---|
| 18:46, 19:47, 20:50, 21:51, 22:52, 23:53, 00:54, 01:55, 02:56, 03:57, 04:58, 05:59, 06:59 | `axe` (13×, hourly) | `1 error from 1 cause since HH:MM` | `digest_20261128_184653_*` … `digest_20261129_065952_c555fae6.txt` |

No `bead` or `remote-attention` notification falls inside that 13-hour span.
The nearest bead items are daytime Nov 28 (07:29–12:42 EST) and evening Nov 27
(18:17–18:22 EST). The six `remote-attention` rows on athena are daytime mirrors
of apollo-originated bead triage (e.g. `apollo: bob-cli-rq …`, `apollo: sase-1w0 …`),
so they amplify volume but are not separate athena failures.

Representative overnight notification:

- `id a6110b3f-f06b-496a-83a7-7dbf7d7e2f`, `2026-11-29T06:59:52-05:00`, `axe`,
  `ViewErrorReport`, `files: ~/.sase/axe/error_digests/digest_20261129_065952_c555fae6.txt`.

Every overnight digest has the same single cause (sampled 06:59, 05:59, plus a
sweep of all 31 digests Nov 28–29 — all `housekeeping/artifact_run_prune`):

```text
1 error from 1 cause (1 sample kept), 05:59–06:59
      1  housekeeping/artifact_run_prune  06:00–06:00  protection_unavailable
Cause 1/1 · housekeeping/artifact_run_prune
  Error: protection_unavailable
  artifact_run_prune protection source unavailable: roost:beads (sidecars not connected on this machine)
  artifact_run_prune protection source unavailable: roost:plans (sidecars not connected on this machine)
  artifact_run_prune: candidates=25862 selected=0 empty_shards=14 bytes=0 protected=25862 unavailable=2 purged_batches=0 restored_runs=0 freed_bytes=0 reason=protection_unavailable
```

So the "lot of notifications" is a chronic hourly axe storm, not 13 distinct bugs.
The adjacent multi-cause digests show what else the same jobs emit when they do vary:

- `digest_20261128_093603_97f1086e.txt` (Nov 28 08:32–09:36): 2 causes —
  `artifact_run_prune protection_unavailable` + `publication/agent_publication
  gh_bobs-org__bob-cli:opened:charged_item_error:attempt1`
  (`bbugyi200.athena.1hq`, `required page exists without the requested primary
  revision af5b3fb1beec`).
- `digest_20261127_160259_*` (Nov 26–27): 3 causes — `gate_turn_reclaim
  reclaim_errors` (lock timeout on `.gate_followup.lock`, held by pid 3004123,
  `accepted_failed=12`), `artifact_run_prune protection_unavailable`, and
  `agent_publication lock_busy` (holder pid 3718107, age 10s).
- `digest_20261127_180636_*`: `artifact_run_prune` + `agent_publication
  gh_bbugyi200__tailnet:opened:charged_item_error:attempt1`
  (`bbugyi200.athena.tailnet-29.1`, revision `3b39cc80638b`).

## Root-cause analysis

### 1. Hourly `artifact_run_prune protection_unavailable` (the overnight storm)

Code path: `src/sase/scripts/sase_chop_artifact_run_prune.py::_run` →
`collect_ace_run_retention_protections` (`src/sase/core/agent_artifact_run_protection.py:43`)
→ `_collect_project_sidecar_refs` → `unavailable_sidecar_label`
(`src/sase/core/_sidecar_protection_label.py`). `_reason_for` returns
`"protection_unavailable"` whenever `plan.sources_unavailable` is non-empty,
and the chop sets `result.status = "check_error"` (`sase_chop_artifact_run_prune.py:122-130`).
The axe digester then emits one priority notification per hour.

On athena, `sase repo list --all` shows why:

```text
roost  primary  ✓  1/1
roost--beads  sidecar  ✗  0/1
roost--plans  sidecar  ✗  0/1
```

`roost` is registered and its primary is cloned, but neither required sidecar
(`beads`, `plans` — `_REQUIRED_SIDECAR_ROLES`) was ever connected here. The label
`roost:beads (sidecars not connected on this machine)` is the
never-launched-here case by design (`_sidecar_protection_label.py`, and the
contract test `tests/core/test_agent_artifact_run_protection_unconnected.py`
explicitly asserts it still blocks: "Retention still fails closed for it").

Impact as observed: zero reclamation (`selected=0`, `purged=0`, `freed_bytes=0`,
`protected=25862`), so no data loss — but trash purge is also blocked
(`purge.blocked_reason=protection_unavailable`) and the operator gets ~24
priority axe pings a day for a static config state. This is legitimate
fail-closed behavior producing an illegitimate notification rate: the signal
has not changed in 30+ consecutive hourly runs (Nov 28 00:21 → Nov 29 06:59),
and the same cause appears in every digest back through Nov 27.

Fix directions (pick one; all are real): connect the roost sidecars on athena
if roost is active; mark roost definitively not-sase-managed so
`sidecar_protection_not_applicable` skips it; or stop minting an hourly
priority digest when the unavailable set is unchanged and `selected=0`
(digest, downgrade to warning, or back off). The current behavior is the worst
of both: fail-closed AND noisy.

### 2. `sase-1w0`: `test_bench_axe_jk` exceeds 16 ms p95 on athena (real CI failure, not a flake)

Bead notification `e25cc965` (athena, `2026-11-28T08:30:28-05:00`, unread, priority,
`TaskTriage`, type `ci`). Task file:
`~/.sase/interaction_requests/task_triage/bead-task-triage-sase-1w0-*/task.md`.

The report is unusually well-evidenced: three slow runs over two trees all miss
the 16 ms p95 budget on `next` (34.31, 38.63, 35.60 ms) with complete 20+20
sample windows; the clean base shows the same latency, so the recent
sample-isolation fix (sase-1vy.3, `a4bbd29cba`) uncovered the miss rather than
causing it. The author explicitly warns not to weaken `_AXE_P95_BUDGET_MS`
(`tests/ace/tui/_bench_tui_jk_helpers.py`) and points at the cached
Services/Axe j/k paint path vs. an uncalibrated budget for loaded athena
(same open question as `sase-1ge`). Repro is given
(`pytest -m slow tests/ace/tui/bench_tui_jk_panes.py::test_bench_axe_jk` on athena).

Verdict: legitimate, highest-severity code issue in the bead set. Either a
performance regression in the cached j/k path or a budget that was never valid
on athena hardware — profiling the key-to-paint path is the next step.

### 3. `bob-cli-rq`: deterministic cabinets-chrome failure after contract change (real CI failure)

Bead `31f08a9c` (apollo origin, mirrored to athena as `remote-attention 06c86383`;
`2026-11-28T07:29-07:32 EST`, type `ci`, `+3`). 10,465 tests: 1 fail.

`scripts/test-ledger-tools-cabinets-chrome.cjs` — `album Schema is closed when
healthy and still resurfaces on problems` — fails because `15c2410d`
("cabinets start closed") rewrote `albumHeaderIsExpanded`
(`plugins/bob-ledger-tools/src/241v-plugin-album-header.js`) to pass
`problems: ""` and take `foldDefault` from `propertyCardCabinetDefaultOpen`,
so a schema problem no longer opens the Schema cabinet. That matches the new
`glossary:cabinet` contract ("Every cabinet starts closed … Problems show only
in the closed header's chip"), but the chrome test still pins the old
"resurfaces on problems" contract (the sibling `test-ledger-tools-album-header.cjs`
was updated; this one was not).

Verdict: legitimate. Small fix, but it requires a product decision first
(which contract wins), then either updating the test or restoring resurfacing
plus docs/glossary updates.

### 4. `bob-cli-rt`: Gmail REOPEN LOG misclassified as a loose note (real bug, independently confirmed)

Bead `c30b1a77` (athena, `2026-11-28T12:42:09-05:00`, unread, priority, type `bug`,
`+1`). Location: `src/native/task_children.rs::classify_task_child_with_filter`
(plus bob-plugins layout/req twins).

`ManagedLog` recognizes only CANCEL/SCHEDULE/WORK/ROTTEN; the Gmail reopen
writer's direct-child `📬 REOPEN LOG` (`REOPEN_LOG_MARKER`,
`src/native/gmail/sync/reopen_plan.rs`) classifies as `Authored`, so
`task_block_layout`, first-req scoop, `bob task tidy`, `layout_violations`
(`note-outside-notes`), and `task_merge` all mishandle it. A `+1` from
`bob-cli-rv.land` (2026-11-28T17:37:31Z) independently re-confirmed on master
`b307eb41` and adds that `capture::ManagedTaskLogKind`
(`src/native/capture/sub_bullet.rs:501`) and `task_split`'s marker list
(`src/native/task_split/plan.rs:1041-1043`) have the same gap. Repro with
`~/bob/job_email_recruiters.md` + `bob task tidy` is in the task file; ~4 open
vault tasks carry a REOPEN LOG today.

Verdict: legitimate, medium scope (Rust + JS twins + shared RL vectors + split list).

### 5. `agent_publication charged_item_error`: stale requested revision (recurring, needs repair triage)

Two recent instances with identical refusal text
(`src/sase/agents_sync/publication_completion.py:46,95` —
"required page exists without the requested primary revision"):

- Nov 27 17:36: `gh_bbugyi200__tailnet:opened:charged_item_error:attempt1`,
  `bbugyi200.athena.tailnet-29.1`, revision `3b39cc80638b`.
- Nov 28 09:19: `gh_bobs-org__bob-cli:opened:charged_item_error:attempt1`,
  `bbugyi200.athena.1hq`, revision `af5b3fb1beec`.

`stale_requested_revision_rows` exists precisely to classify these rows for
` sase agent sync --repair-revisions` / `--repair-planner-scopes`. No overnight
recurrence (all 13 overnight digests are prune-only), so this is not the cause
of last night's volume — but it is the only publication error mode seen in the
last 48 h, it hit two different agents/projects, and the Nov 4 follow-up report
(`agent_publication_errors_still_occurring.md`) shows this job family has a
history of stuck-row/starvation dynamics (then `openai-key` false positives +
head-of-line block in `publication_job.py`). Worth one repair-triage pass to
confirm the two stale rows cleared or were repaired, rather than assuming
transience.

### 6–8. Lower-priority but real items in the same inbox window

- `bob-cli-qs` (`7168178d`, Nov 28 09:53, type `bug`, `+1`): Today 🍅 never
  attaches to task definitions in real-Obsidian Reading view. Not inspected in
  depth here; the `+1` and triage shape match the `rt`/`rq` pattern, so treat as
  likely legitimate, medium-low until its task file is read.
- `bob-cli-3w` (`7fc57004`, Nov 28 09:53, type `flake`, `+32`, `[↺2]`): stage
  ranker 16 ms perf assertion flakes under parallel `npm test` load. By its own
  label a flake (timing-sensitive, load-dependent), not a product bug. Quarantine
  / de-flake (serial run, retry, or budget recalibration) rather than a code fix.
- `gate_turn_reclaim reclaim_errors` + `agent_publication lock_busy`
  (Nov 27 15:02, 15:33): 5 s lock timeout on `.gate_followup.lock` (holder pid
  3004123, `accepted_failed=12`) and a busy agents-sync lock (holder pid
  3718107, age 10 s). Both self-cleared (no recurrence overnight). Legitimate as
  contention signals under parallel load, but transient — monitor, do not chase
  unless they recur.
- `bob-cli-rs` (`df903a4f`, Nov 28 07:39, type `feature`): restore editing
  headroom in `bob-navigation-hotkeys.md` (5991/6000 words). A real docs-capacity
  request, but a feature, not a defect — lowest urgency.

What is NOT a legitimate issue: the 13 overnight axe pings as 13 separate bugs
(they are one static config state re-emitted hourly), the `remote-attention`
mirrors as independent athena failures (they are apollo triage forwarded to
athena), and the Nov 4 SSH `publickey` incident cited in prior research
(self-cleared; credential retries have since landed).

## Ranked list of issues to consider addressing

Ordered by (severity × confidence × user impact). The overnight storm is first
because silencing/fixing it removes ~90% of the perceived volume; the two CI
failures follow because they are the highest-confidence real code defects.

1. **`artifact_run_prune` fail-closed spam from unconnected `roost` sidecars** — chronic, highest volume, low per-event severity.
   Evidence: 13/13 overnight digests, `roost:beads` + `roost:plans (sidecars not connected on this machine)`,
   `sase repo list --all` shows `roost--beads`/`roost--plans ✗ 0/1`.
   Action: connect roost sidecars on athena, mark roost not-sase-managed, or digest/downgrade the unchanged-nothing-reclaimable case. Tracks notification fatigue more than data risk (`protected=25862`, `freed=0`).

2. **`sase-1w0`: `test_bench_axe_jk` 16 ms p95 miss on athena** — persistent CI failure, not a flake.
   Evidence: bead `e25cc965`, 34.3 / 38.6 / 35.6 ms on `next` across two trees, complete sample windows.
   Action: profile the cached Services/Axe j/k key-to-paint path on athena; do not raise `_AXE_P95_BUDGET_MS` without that data.

3. **`bob-cli-rq`: cabinets-chrome contract mismatch after `15c2410d`** — deterministic CI failure.
   Evidence: bead `31f08a9c`, 10,459/10,465 pass, `albumHeaderIsExpanded` passes `problems: ""`.
   Action: decide closed-vs-resurface contract, then fix test or code + docs/glossary to match.

4. **`bob-cli-rt`: REOPEN LOG treated as loose note** — real Gmail/task-layout bug with independent `+1`.
   Evidence: bead `c30b1a77`, `task_children.rs`, `capture/sub_bullet.rs:501`, `task_split/plan.rs:1041-1043`, repro with `job_email_recruiters.md`.
   Action: register REOPEN LOG as `ManagedLog` in Rust + JS twins + split marker list; verify tidy/merge/violations.

5. **`agent_publication` stale-revision refusals (`tailnet-29.1`, `1hq`)** — recurring publication error mode, currently quiet overnight.
   Evidence: Nov 27 17:36 rev `3b39cc80638b`, Nov 28 09:19 rev `af5b3fb1beec`, `publication_completion.py:95`.
   Action: run `sase agent sync --repair-revisions` triage on the two rows; confirm cleared vs. still stuck.

6. **`bob-cli-qs`: Today 🍅 never attaches in Reading view** — likely legitimate bug (`+1`), not deep-dived here.
   Evidence: bead `7168178d`. Action: read its task file next; keep below the three confirmed defects.

7. **`bob-cli-3w`: stage-ranker perf flake under parallel load** — load-dependent flake (`+32`), not a product defect.
   Action: quarantine/serialize/recalibrate rather than a behavior fix.

8. **Transient lock contention (`gate_turn_reclaim`, `lock_busy` pids 3004123/3718107)** — real contention signal, self-cleared.
   Action: monitor only; reopen if it recurs under parallel load.

9. **`bob-cli-rs`: docs headroom (5991/6000 words)** — real but a feature request, not a defect.
   Action: lowest priority; restructure the hotkeys doc when convenient.

