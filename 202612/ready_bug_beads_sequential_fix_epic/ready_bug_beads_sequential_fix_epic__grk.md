---
title: Ranked real-bug task beads for a sequential epic
researcher: grk
swarm: research.6j
date: 2026-12-12
sase_head: 300eabf72e91066318e33f246f6baa947cd0ec1b
---

# Ranked real-bug task beads for a sequential epic

Researcher: **grk** (`research.6j`). Date: **2026-12-12**. Sase checkout HEAD: **`300eabf72e`**. This report was researched independently. Peer swarm reports (`__cdx`, `__cld`, `__mus`) were not opened.

**Recommendation.** Create one epic with **ten sequential phases**, one bead per phase, in the phase order at the end of this report. The ranked list below is the same ten beads ordered by harm. Do not fan the phases out in parallel: several share recovery and monitor code, and the later phases assume the earlier land-path and install-safety fixes have already landed.

## Corpus and screen

Task-bead snapshot from `sase bead list` / `sase bead stats` on 2026-12-12:

| Slice | Count | Notes |
| --- | ---: | --- |
| All beads | 8969 | Plans 1177, phases 6222, tasks 1570 |
| Ready tasks | 452 | 168 `bug`, 16 `ci`, 103 `flake`, 129 `feature`, 31 `memory`, 5 untyped |
| Open tasks | 9 | 2 `bug` drafts (`sase-x4`, `sase-10c`), 7 flag-retirement beads |
| In-progress plan beads | 131 | Includes leftover “top ten” and “next ten” epics |

A typed `bug` bead is not automatically a live product defect. Many ready bugs are stale, cosmetic, already half-fixed, or owned by an in-progress epic. A typed `ci` bead is a live defect only when the named node still fails deterministically on this tree. Typed `flake` beads were treated as load-sensitive tests, not product bugs, and were not ranked.

**Screen used here (all of these had to hold):**

1. Status `ready` (triaged). Open drafts stayed out unless they were independently re-proven; `sase-x4` was not.
2. Type `bug`, or a `ci` bead whose failure is still in source on `300eabf72e`.
3. Independent confirmation this turn: the named file still implements the reported mechanism, or a focused fixture/test still encodes it.
4. No in-progress epic already owns the repair (`sase-1ra` owns `sase-1r4`, `sase-1qj`, `sase-12u`, `sase-1jd`; `sase-1i5` is leftover release work on an older top-ten set).
5. Harm is privacy, crash, lost verified work, stranded epic/monitor/session state, or a deterministic gate that will fail this epic’s own checks.

**Confirmed stale or already owned (do not put these in the new epic):**

| Bead | Why it dropped |
| --- | --- |
| `sase-1wc` | `tests/llm_provider/test_agy_stream.py` is 114 lines after `9bf0ae94c2`; the 1037-line toobig failure is gone. |
| `sase-1w5` | Happy-path fixture now uses `until=2027-12-01`. The remaining `2026-12-01` literal is a *reject* case and is correct. |
| `sase-v6` | `just rust-lsp-install` now isolates `CARGO_TARGET_DIR` under `target/uv-tool-lsp` and installs through `cp` → `chmod` → `mv` of a temp file. The original “copy the checkout-local target and exit 0” shape is gone. |
| `sase-1r4`, `sase-1qj`, `sase-12u` | Live phases of `sase-1ra` (next-ten epic). |
| `sase-1el` | Gate-turn half already fixed in `gate_handler.py` (bead note #1). Remaining `NameCollisionError` is undiagnosed; too weak for a sequential phase. |
| `sase-1ot` | Owner-ops history rewrite of public `sase--agents`; a prior epic already attempted remediation. Not a code phase. |
| 103 ready flakes | Isolation-pass / full-lane-fail reports. They are noise for a product-bug epic. |

## Ranked list (at most 10)

| Rank | Bead | Type · size | +1 | Harm if left open | This-turn confirmation |
| ---: | --- | --- | ---: | --- | --- |
| 1 | **sase-1wz** | bug · large | 0 | Private `@file:` bytes land in public `sase-org/sase--agents` | `filter_publishable_pool_records` still copies binaries with no scan; `sidecar_visibility` is printed, not gated |
| 2 | **sase-1ud** | bug · medium | 0 | Concurrent `import sase_core_rs` during `maturin develop` SIGBUS / missing module | `Justfile` `rust-dev-install` still calls `maturin develop` in place |
| 3 | **sase-1sj** | bug · large | 0 | Verified land-ready commits fail the turn; work survives only as a bundle | `raise_if_unpublished_local_commits` still fails any unrecorded local commit with no `submission_required` exception |
| 4 | **sase-1si** | bug · large | 0 | Dead phase worker leaves `in_progress` ownerless; epics stall for days | Distinct from reboot recovery (`sase-1qj` / `sase-1ra.11`); healer is reboot/update-skew only |
| 5 | **sase-1t4** | bug · small | 2 | Long config-layer paths fail every agent before the provider starts | `_primary_provenance_id` / `_provenance_id` still emit `layer:absolute-path` |
| 6 | **sase-1ub** | bug · large | 0 | Monitor that dies after a terminal `monitor_state` write never settles; `%wait` hangs | `should_reconcile_dead_supervisor` still returns false unless `monitor_state == "running"` and `pid` is set |
| 7 | **sase-1v0** | bug · large | 0 | Dead session turns with `pid=None` stay RUNNING on the Agents tab | `_filter_dead_pids` keeps session turns and pid-less rows |
| 8 | **sase-1ct** | bug · small | 1 | `SASE_MACRO_LSP_CMD='sase lsp'` exec-loops forever | `_prepare_macro_lsp_environment` still does not drop the override before `os.execvp` |
| 9 | **sase-1w6** | ci · small | 0 | Deterministic `AF_UNIX path too long` in the SIGKILL capacity test under agent `TMPDIR` | `socket_path = tmp_path.parent / f"sg-{pid}.sock"` is still one directory up, not a short private dir |
| 10 | **sase-1x7** | bug · small | 0 | Copy-as palette never records `tui:copy.*`; Cold lens on 2026-12-26 will list used keys as deletion candidates | `CopyAsModal` dispatch calls `_handle_copy_key` and bypasses `_footprint_note` |

### 1. sase-1wz — public sidecar publishes private `@file:` captures

Highest severity in the ready set. Launch-time `@file:` copies into the workspace pool, then `src/sase/agents_sync/prompt_archive/protection.py:filter_publishable_pool_records` copies “clean textual and binary pool objects” into the agents sidecar. Text objects get `attachment_scan_file`. Binary objects go through `_copy_binary_object` with no scan. The source path never reaches a sensitive-path check. `sidecar_visibility` is only interpolated into the launch notice in `src/sase/artifact_ref_prompt.py`.

For this project the agents sidecar is the public GitHub repo `sase-org/sase--agents`. A prompt that cites `~/bob/<private-note>.md` (or any path outside the inventoried repos) can publish those bytes. Related bead `sase-1dp` added the scanner that this path still misses.

Fix shape: apply bead-attachment private-provenance / sensitive-path policy to pooled prompt artifacts; withhold or scan binaries; make `sidecar_visibility` a publication gate. Add a launch test that `@file:` outside the inventory is withheld from a public sidecar.

This phase is large and needs a short design choice, so it should run after the small unblocking phases, not first.

### 2. sase-1ud — `rust-dev-install` replaces `sase_core_rs` non-atomically

`just rust-dev-install` still runs `maturin develop` against the live venv extension. Field notes on the bead: six SIGBUS exits on athena and apollo in the week before 2026-11-20, all during that rebuild. `sase dev update` invokes this recipe. Swap guards from `sase-1tz.3.1` keep scheduler jobs from starting mid-swap; ad-hoc CLI and the TUI still import during the copy window.

The prebuild consumer already has `_copy_atomic`. The live recipe does not. A process that maps the `.so` mid-copy either gets `ModuleNotFoundError` or dies with SIGBUS (exit -7). That is a host-safety bug, not a flake.

Fix shape: build or copy the extension to a same-directory temp path and rename it into place, matching `_copy_atomic`. Confirm with `tools/swap_overlap_census` that `sigbus` / `missing_binding` stay at 0. Read `sase/memory/tools.md` before changing `Justfile` / `tools/`.

### 3. sase-1sj — land-ready local commits fail `unpublished_local_commits`

Incident: phase worker `sase-1r2.6--2` had a verified Full CI repair as local commit `48d0c3ea`, `submission_required=false` (no submit path), and the commit finalizer failed the whole turn with `unpublished_local_commits`. The repair survived as a manual bundle. The epic stalled.

`src/sase/finalizers/commit_validation.py:raise_if_unpublished_local_commits` still refuses any unrecorded local-only commit. There is no branch for “verified land-ready work with `submission_required=false`.” A sequential epic that produces commits in early phases will hit this on later phases unless it is fixed first in the recovery cluster.

Fix shape: when the host will not take a commit declaration, do not fail the turn for unpublished local commits that the phase was required to produce; or provide a sanctioned land path that does not require `submission_required=true`. Keep the diagnostic for unsanctioned `git commit` outside the host path.

### 4. sase-1si — dead phase worker, ownerless `in_progress` bead

Same incident as rank 3, different gap. After the failed finalizer, bead `sase-1r2.6` stayed `in_progress` with a dead owner for five days. No healer, auto-restart, or epic watchdog relaunched it. The reboot watchdog (`sase-1qj`, owned by `sase-1ra.11`) does not cover “failed finalizing, no reboot.” Land agent stayed parked until a human-prompted takeover.

A sequential ten-phase epic will stall the same way if a middle phase dies in finalizing. Rank 3 prevents the specific finalizer conflict; rank 4 recovers any remaining dead owner.

Fix shape: relaunch or reassign a bead-assigned phase whose runner is dead and whose bead is still `in_progress`, without waiting for a reboot. Do not steal a live owner.

### 5. sase-1t4 — finalizer `provenance_id` exceeds the 160-byte core bound

Two independent +1s. `_primary_provenance_id` in `src/sase/finalizers/config.py` and `_provenance_id` in `src/sase/finalizers/catalog.py` still format `layer:absolute-path`. sase-core `FINALIZER_PROVENANCE_MAX_LEN=160`. A layer path over ~150 bytes fails plan resolution with `provenance_id must be nonblank and at most 160 bytes` before the provider starts, and holds the workspace.

Reproduced in the bead with a long agent `TMPDIR` pytest path (183-byte id). Default `tools/run_pytest` hides it by redirecting `TMPDIR`. Any user whose `sase.yml` lives deep under a workspace path is a production hit.

Fix shape: emit a bounded deterministic id (layer plus path digest, or elided path) on every Python producer so wire, catalog, and `plan.py` comparison stay consistent. Add a regression with a >160-byte layer path.

This is a small phase and should run early so this epic’s own agents are not the next victims.

### 6. sase-1ub — terminal-but-unsettled monitors never reconcile

`finish_monitor` writes a terminal `monitor_state` before `settle_claim_and_followup_under_lane_lock` / `wait_for_followup_started`, and only then writes `monitor_settled`. `should_reconcile_dead_supervisor` in `src/sase/monitor/reconcile.py` returns false when `monitor_state != "running"` **or** `pid is None`. Tests encode that skip (`test_should_reconcile_dead_supervisor_skips_proc_lookup_for_terminal_record`).

A supervisor SIGKILL in that window leaves the lane claimed, `%wait` / `sase monitor show --follow` blocked, and no follow-up disposition. Related `sase-1so` is the pid-less running-monitor analog; this epic should take `sase-1ub` and leave `sase-1so` as a documented sibling, not a second phase, unless the same predicate change covers both.

Fix shape: reconcile terminal-unsettled records whose supervisor is dead; complete settle/follow-up or record a failed disposition. Do not wait for `monitor_state == "running"`.

### 7. sase-1v0 — pid-less session turns stay RUNNING

`_filter_dead_pids` in `src/sase/ace/tui/models/_agent_loader_normalization.py` always keeps agent-session turns. If `pid is None`, there is nothing to probe, and the row stays in the loaded set. Workflow loaders still project RUNNING. Epic `sase-1ux` audited this and left it unfixed on purpose.

A dead clan then inflates BY_STATUS and count chips the same way incident `tailnet-1e.6.1.8` did. Sequence after `sase-1ub`: monitor settlement and Agents-tab liveness share pid/supervisor assumptions.

Fix shape: for agent-kind session members with no live pid and no `done.json`, project FAILED (or drop) using workspace/process evidence other than pid. Keep pending gate turns, which legitimately have no process.

### 8. sase-1ct — `sase lsp` re-execs itself forever

`handle_macro_lsp_command` resolves `SASE_MACRO_LSP_CMD` (and legacy `SASE_XPROMPT_LSP_CMD`) verbatim, then `os.execvp`s it. `_prepare_macro_lsp_environment` only `setdefault`s catalog paths; it does **not** unset the override. `SASE_MACRO_LSP_CMD='sase lsp'` execs the wrapper again. Timeout 8s exits 124 after repeated startup warnings; empty override prints the server version. Independently reproduced after the xprompt→macro rename (+1).

Natural setting: sase-nvim’s `lsp.lua` defaults to `{ "sase", "lsp" }` and smoke tests honor the env var.

Fix shape: drop both override env vars from the child environment before exec, or detect a self-wrapper argv and fall through to binary resolution with a stderr warning. Unit-test `_resolve_macro_lsp_command` / `_prepare_macro_lsp_environment`. Small phase.

### 9. sase-1w6 — suite-gate SIGKILL test binds an overlong `AF_UNIX` path

Deterministic `OSError: AF_UNIX path too long` at `tests/test_suite_gate_scaled_integration.py:225` under inherited agent `TMPDIR`. Current code:

```python
socket_path = tmp_path.parent / f"sg-{os.getpid()}.sock"
```

The comment already admits the 108-byte `sockaddr_un` cap. Moving one directory up does not shorten a long pytest root. Closed `sase-1i6` fixed a different federation helper; this helper is still wrong.

This is a real test bug, not a flake: bind fails before any capacity workload. An epic whose phases run `just check` in an agent workspace will keep triaging it.

Fix shape: bind in a short private temp directory independent of pytest `TMPDIR`, and always unlink it. Precedent: federation fix `45bcf6fe39`.

### 10. sase-1x7 — Copy-as palette bypasses the Footprint recorder

Filed 2026-12-12. Copy mode (`%`) pushes `CopyAsModal`. Dismiss dispatch in `src/sase/ace/tui/actions/clipboard/_core.py` calls `_handle_copy_key(row.key)` directly. `_footprint_note(..., "copy", key)` lives only in `src/sase/ace/tui/actions/_event_keyboard.py`’s `on_key` branch. Palette picks never record `tui:copy.*`.

Evidence on the bead: 210 copy-mode opens across athena and apollo, one `tui:copy.*` hit. Cold lens candidate gate opens **2026-12-26**. Without this fix the first Footprint review will list keys Bryan uses as deletion candidates.

Fix shape: record the hit on non-escape palette dispatch; test that a `CopyAsModal` selection records exactly one `tui:copy.*` hit; audit other prefix modes that gained a modal picker.

Siblings `sase-1x8` (area card prints “No evidence” / 0 uses while JSON `area_summary` is correct; fallthrough at `_report.py:414`) and `sase-1x9` (`PlanApprovalModal` recorded as `tui:app.*` because `_SCOPE_HINTS` keys on class name) are the same review-deadline cluster. They are real bugs. They did not make the cap of 10 because they are display/attribution, not data loss. If a phase has leftover budget after `sase-1x7`, fold `sase-1x8` into it; keep `sase-1x9` as a follow-up unless the worker already has the scope map open.

## Sequential phase order for the planner

Impact rank and execution order differ. Run **one phase after another** in this order so early phases unblock later ones and so the recovery cluster lands as a chain:

| Phase | Bead | Size | Why this slot |
| ---: | --- | --- | --- |
| 1 | `sase-1t4` | small | Unblocks agent launches (including this epic) on long workspace paths |
| 2 | `sase-1w6` | small | Unblocks suite-gate tests under agent `TMPDIR` |
| 3 | `sase-1ct` | small | Isolated LSP wrapper fix; no overlap with later files |
| 4 | `sase-1ud` | medium | Host-safety before later phases run `sase update` / rust rebuilds |
| 5 | `sase-1wz` | large | Privacy; needs a short design choice; do not parallelize with sidecar publication work |
| 6 | `sase-1sj` | large | Give later phases a sanctioned land path |
| 7 | `sase-1si` | large | Recover dead phase owners if a later phase still dies |
| 8 | `sase-1ub` | large | Monitor settle window; shares supervisor/pid assumptions with phase 9 |
| 9 | `sase-1v0` | large | Agents-tab liveness after monitor reconcile exists |
| 10 | `sase-1x7` | small | Time-boxed (2026-12-26); isolated TUI footprint recorder |

Do not launch these ten as a clan wave. Phases 6–9 share finalizer, healer, monitor, and Agents-tab liveness code. Phases 1–4 are independent enough to *look* parallelizable; still run them in sequence as the user requested, and because phase 4’s install recipe is a global host mutation.

## Runners-up (not in the ten)

| Bead | Why it is real | Why it is not in the ten |
| --- | --- | --- |
| `sase-1x8`, `sase-1x9` | Footprint area card and gate-keymap mis-scope; same 2026-12-26 deadline | Fold into phase 10 if budget remains |
| `sase-1j7` | Attachment discovery returns `owner/repo` instead of `gh_owner__repo`; cold-cache agents cannot fetch attachments; +1 | Workaround exists (`infer_project_name_from_cwd`); older |
| `sase-11g` | Gate/pipe continuations drop launch-authored `%auto` / `%queue` | Large, needs inheritance design; not confirmed in source this turn beyond the bead |
| `sase-1r9` | Kill/dismiss hides rows when the async cleanup submit worker fails | Medium; UI recovery, not stranded epic work |
| `sase-1hl` | 3518 leftover `..gate-shell-` / `..monitor-start-` / `..gate-turn-` lock files still sit under this host’s sase `ace-run/` | Disk leak; overlaps the in-progress `sase-zw` disk-footprint chain |
| `sase-zz` | Remote stop never settles when `lifecycle.stop` is missing | Real; narrower than the monitor/session cluster |
| `sase-1wo` | ~24s median runner bootstrap | Latency investigation, not a correctness bug |
| `sase-1tx` | Idle TUI `NotificationPlusOne` growth | Heap; `sase-1nc` GC work already ran under `sase-1nf`; remaining work is a UX compaction decision |
| `sase-x4` | Silent multi-hour `just check-full` hang | Still `open` (draft), no +1; not ready for an epic phase |
| `sase-1vu` | Wedged bob-cli primary plans clone | Host-state / other-project clone; not a sase master defect this epic should own |

## Existing epics this ranking must not duplicate

- **sase-1i5** — older “ten highest-impact” set; remaining work is release (`sase-1i5.9`), not these beads.
- **sase-1ra** — owns update-skew zombies (`sase-1r4`), reboot-stranded epics (`sase-1qj`), zombie-epic report (`sase-12u`), post-provider import ratchet (`sase-1jd`).
- **sase-1tc** — backlog cmdsub / retries / beads.db; descendant phases closed; do not reopen that scope.
- **sase-1nf** — publication drain and TUI GC; `sase-1nc` is in its closeout set.

Refresh `sase bead read` on each of the ten immediately before plan approval. A bead that closes between this snapshot and launch should be dropped, not replaced with a flake.

## Method and limits

- Inventories: `sase bead stats`; `sase bead list --type task` for ready/open and for `bug` / `ci` / `flake` with `--status all`.
- Audited reads of the ranked beads and of `sase-1i5`, `sase-1ra`, `sase-1tc`, `sase-1nf`.
- Source confirmation on sase `300eabf72e` for every ranked mechanism named above.
- Did not re-enact the privacy leak against the public sidecar, did not SIGKILL a live monitor supervisor, and did not run a full `just check-full`.
- Did not read this swarm’s peer reports.

The ten beads above are the ones that still correspond to real bugs on this tree and that a sequential epic can finish without colliding with the live next-ten and disk-footprint work.
