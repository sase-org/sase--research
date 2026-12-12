# Ready bug beads for one sequential fix epic

> **Research query:** Review the task beads associated with this project to identify any
> that correspond to real bugs. Create a ranked list of at most 10 task beads that should
> be fixed by one epic, which the planner agent will create and which should run its
> phases in sequence, one after the other.

![Infographic "Ten bugs. One sequential epic.": a Build verdict for 10 task beads in 9 phases run one at a time, with the beads listed by fix priority, the separate execution order from the privacy gate to draft preservation, the defaults that unblock the plan, and the evidence and limits](ready_bug_beads_sequential_fix_epic_infographic.png)

## Bottom line

**Verdict: build.** Create **one epic, ten task beads, nine strictly sequential phases**
(ranks 6 and 7 share one phase).

- **These are real bugs.** Every bead in [the ranked list](#ranked-list) is a verified,
  currently-reproducible defect with a known cause, no owning epic, and `ready` status as
  of the morning of 2026-12-12. All findings were checked against sase `master`
  `300eabf72e` and the pinned sase-core `89d44947`.
- **Fix sase-1wz first.** It is the only bug in the set whose harm a later fix cannot
  undo, so it is both rank 1 and phase 1.
- **Execution order is not rank order.** Follow
  [the nine-phase sequence](#sequential-phase-order), and encode it as real phase
  dependencies: the defective wait path from rank 2 must not be what enforces it.
- **The planner can proceed without further research.**
  [Every open question has a recommended default](#open-questions-and-recommended-defaults).
- **Recheck before approval.** Re-run `sase bead read` on all ten immediately before plan
  approval. A bead that closed in the interim is dropped, and
  [the top substitute](#ranked-substitutes) is promoted.

## Ranked list

Rank 1 is the most important to fix. Each bead links to its fix notes.

| Rank | Bead | Size | Defect | Corroboration |
| ---: | ------ | ------ | -------------------------- | ---------------- |
| 1 | **[sase-1wz](#sase-1wz-private-capture-publication)** | large | Launch-time `@file:` captures of private, non-VCS files can be published to the **public** `sase-org/sase--agents` sidecar; binaries skip the secret scan entirely | All 4 reports; reproduced in sandbox by cdx and cld |
| 2 | **[sase-11k](#sase-11k-early-wait-satisfaction)** | medium, +1 | Same-plan `%wait` on a proc or agent is satisfied when the producer **launches**, not when it finishes; the dispatched prompt drops the wait, so nothing downstream catches it | cdx and cld, independently reproduced against the real admission engine |
| 3 | **[sase-1x5](#sase-1x5-helper-guard-wrappers)** | medium | Claude helper guard denies bare root-only commands but passes `timeout 60 sase questions`, `env FOO=1 sase pipe`, `nice … sase agent escalate`, `bash -c "sase final submit"`; breaks `decisions:helpers-return-roots-declare`; happened for real during the sase-1x4 landing | cdx, cld, mus; reproduced twice; bead filed 6h ago by the sase-1x4 land agent itself |
| 4 | **[sase-1t4](#sase-1t4-long-provenance-ids)** | small, +2 | Finalizer `provenance_id` is `layer:absolute-path`; core rejects >160 bytes, so a long config path fails every launch before the provider starts | cdx and grk; cdx reproduced (19-byte accepted, 194-byte rejected) |
| 5 | **[sase-1ud](#sase-1ud-non-atomic-rust-install)** | medium | `just rust-dev-install` swaps `sase_core_rs` non-atomically; concurrent importers SIGBUS (six observed on athena/apollo) or miss the module | cdx and grk; source + existing SIGBUS fixture; `_copy_atomic` seam already exists in the prebuild consumer |
| 6 | **[sase-1ub](#sase-1ub-and-sase-1so-monitor-recovery)** | large | Supervisor death between the terminal `monitor_state` write and `monitor_settled` leaves the monitor unrecoverable: `should_reconcile_dead_supervisor` rejects every non-`running` record, and the lane reconciler independently rejects it too | cdx (predicate exercised directly), cld, grk |
| 7 | **[sase-1so](#sase-1ub-and-sase-1so-monitor-recovery)** | medium | Same predicate returns `False` for `pid is None` before consulting proc or boot evidence, so a PID-less dead monitor stays `running` forever; one live monitor stuck 64 days on athena | cdx (reproduced), cld (live case), grk (sibling note). Same phase as rank 6 |
| 8 | **[sase-1j7](#sase-1j7-attachment-store-keys)** | medium, +1 | Attachment discovery uses the workspace marker key (`owner/repo`) while storage files under `gh_owner__repo`; the slash makes lookups fail silently as "no store" from every managed workspace | cld reproduced on two projects; two prior incidents; fallback chain re-verified in `discovery.py` this turn |
| 9 | **[sase-1nl](#sase-1nl-sudo-receipt-scan)** | large (treat as medium) | Sudo receipt validation scans the whole receipt — including command output — for credential-shaped text, so `token=abc` in output blocks settlement **after** the privileged commands already ran, inviting a re-run | cld reproduced; whole-receipt `contains_credential_shape` scan re-verified at `src/sase/sudo/receipt.py:29` / `models.py:184` this turn |
| 10 | **[sase-1cg](#sase-1cg-restart-draft-loss)** | small | TUI restart collapses the three-way stash result (`None` failure → `False` no-draft) and exits anyway, discarding the open prompt draft; the quit path handles the same failure correctly | cdx and cld, both reproduced against the real action object |

## Sequential phase order

Execution order is not rank order. There are nine phases, each starting only after its
predecessor lands and verifies. Rationale: stop the unrecoverable harm first, then protect
the epic's own infrastructure (rust swaps, core pin moves), then the remaining fixes by
severity.

| Phase | Bead(s) | Why this slot |
| ---: | ------- | ------------------------------ |
| 1 | sase-1wz | Privacy exfiltration is the only unrecoverable harm; policy default is settled below |
| 2 | sase-1ud | Later phases move the core pin and trigger rust rebuilds; make the swap atomic before they run |
| 3 | sase-11k | The sase-core change + pin move; lands early so later phases run on corrected wait semantics |
| 4 | sase-1t4 | Small; removes a launch-blocker class that could hit this epic's own agents |
| 5 | sase-1x5 | Security boundary; by now the sase-1x4.11 guard churn should have settled — verify first |
| 6 | sase-1ub + sase-1so | One predicate, one phase, two beads; write a failing test per bead first |
| 7 | sase-1j7 | Attachment discovery |
| 8 | sase-1nl | Sudo receipt redaction |
| 9 | sase-1cg | Small closer; isolated TUI control flow |

Two constraints on how the plan expresses this order:

- **Encode the chain as real phase dependencies in the plan.** Markdown order alone is not
  a dependency (cdx), and the defective wait path from
  [rank 2](#sase-11k-early-wait-satisfaction) must not be what enforces the sequence.
- **Do not launch these as a parallel clan wave.** Phases 2–4 touch install/core-pin
  machinery, and phase 6's beads share one function.

## Fix notes by bead

These notes merge the strongest guidance from the four reports, in rank order.

### sase-1wz private capture publication

**Cause.** `stage_prompt_artifact` (`src/sase/core/prompt_artifact_staging_stage.py`)
pools any `@file:` bytes. `filter_publishable_pool_records`
(`src/sase/agents_sync/prompt_archive/protection.py:366`) decides from bytes and scanner
results only: source provenance and `sidecar_visibility` never gate, and
`_copy_binary_object` (`:411`) skips scanning.

**Fix.** Make capture provenance and destination visibility an explicit publication gate.
Withhold untracked/private sources and unscanned binaries from public sidecars while
keeping a private local copy for the running agent. Cover previously pooled records as
well as new captures. The withholding policy is
[open question 1](#open-questions-and-recommended-defaults).

**Why rank 1.** This is the only bug in the set whose harm a later fix cannot undo.

### sase-11k early wait satisfaction

**Cause.** `resolved_wait_outcome` in sase-core
`crates/sase_core/src/agent_launch/admission.rs:594` treats `Eligible`/`Launched` as
satisfied outcomes. `docs/reference/macros/directive-syntax.md` already specifies
"satisfied when the target settles", so no design question remains.

**Fix.** Needs a sase-core change, binding update, and a `sase-core-revision.txt` pin
move.

**Acceptance.** Proc and agent producers, forward references, terminal
failure/skip/cancel, and coordinator-restart survival.

**Note for the planner.** Do not rely on `%wait` for this epic's own phase ordering until
this phase lands — encode [real phase dependencies](#sequential-phase-order).

### sase-1x5 helper guard wrappers

**Cause.** `_match_denied_argv` (`src/sase/llm_provider/_claude_helper_guard.py:105`)
checks only the first executable.

**Fix.** Peel known wrappers (`timeout`, `env`, `nice`, `nohup`, `stdbuf`, `command`,
`exec`, `time`) and re-scan nested `bash -c`/`sh -c` strings. Do not present wrapper
peeling as a full shell sandbox.

**Tests.** Per-wrapper guard tests plus quoting, `--`, absolute paths, and missing
`agent_id`.

**Check at phase start.** Verify that child epic sase-1x4.11 (in progress) has not touched
the guard again; sase-1x4 only extended the deny list and explicitly deferred this fix to
the bead. The timing default is
[open question 2](#open-questions-and-recommended-defaults).

### sase-1t4 long provenance ids

**Fix.** `_primary_provenance_id` (`src/sase/finalizers/config.py:444`) and
`_provenance_id` (`src/sase/finalizers/catalog.py:187`) must emit a bounded, deterministic
id (layer + path digest), consistently across config, catalog, and persisted-plan
comparison; keep the full path for diagnostics. Prefer one shared core encoding rule over
divergent Python truncation.

### sase-1ud non-atomic rust install

**Fix.** Build into staging and atomically rename into place for both recipe variants
(`Justfile:1368,1408,1461`), matching `_copy_atomic` in
`src/sase/dev_update/prebuild_consumer.py:115`.

**Constraints.** Read `sase/memory/tools.md` before touching `Justfile`/`tools/`; global
installs stay human-only (`decisions:global-install-is-human-only`). Test in isolated
environments, never the production uv-tool install.

### sase-1ub and sase-1so monitor recovery

These two beads are fixed in one phase.

**Fix.** Fix the predicate in `src/sase/monitor/reconcile.py:59` (and the independent
lane-reconciler rejection at `:78`, `store_lane.py:242`) to:

- (a) recover terminal-but-unsettled records with dead supervisors by completing
  idempotent settlement without relabeling a successful command as failed, and
- (b) evaluate proc/boot evidence plus a bounded startup grace when `pid is None`.

**Tests.** Existing tests encode the skip and must change.

**Acceptance.** Fault injection at each write boundary converges to exactly one follow-up
and one settlement; the 64-day stuck monitor (`gvw2ee77qc5a`) clears.

### sase-1j7 attachment store keys

**Fix.** Make both key forms resolve to one store in
`src/sase/bead/attachments/upload/discovery.py:18-53`, and surface invalid-key errors
instead of swallowing them as "no store".

### sase-1nl sudo receipt scan

**Fix.** Keep refusing credential-shaped request keys, argv, and environment values. For
command **output**, redact the match and settle rather than refusing the receipt (the
receipt is stored, so do not merely skip output).

**Acceptance.** A completed run with `token=` in output settles redacted; a receipt with a
`password` field is still refused.

**Size.** Filed large; the cause is one check — plan as medium.

### sase-1cg restart draft loss

**Fix.** Preserve the three-way stash result in
`src/sase/ace/tui/actions/axe_quit.py:211` / `_prompt_bar_stash.py:61`. Cancel the restart
before stopping services or requesting exit, keep the draft, and show the existing failure
feedback.

**Tests.** Tests at `tests/ace/tui/actions/test_axe_stop_quit.py:511` encode the bug and
must change.

## Open questions and recommended defaults

1. **sase-1wz withholding policy** (the one real design choice): default = withhold any
   pooled object that lacks tracked-repo provenance unless the destination sidecar is
   known private, and never publish a binary that cannot be scanned. Cost: some legitimate
   captures stop appearing on published agent pages; the launch notice should say so. A
   successful credential scan is not proof a personal file is public.
2. **sase-1x5 timing vs sase-1x4.11**: default = proceed in phase 5 after a fresh
   `git log` on `_claude_helper_guard.py`; rebase on whatever sase-1x4.11 landed rather
   than waiting for that epic to close.
3. **sase-1ub/1so as one phase or two**: default = one phase, two beads, two regression
   tests; the predicate is shared and splitting it risks a half-fixed reconciler.
4. **sase-1nl fix shape**: default = redact-and-settle for output, refuse-as-today for
   keys/argv/env.
5. **Red baseline**: the Master Gate run for `300eabf72e` (48984254603) was already
   failing in `test_contention_shards.py`, `test_agent_escalate_cli.py`, and
   `test_beads_db_single_owner.py` (cld). Default = record this baseline in the plan so
   phases are not blamed for pre-existing failures; follow
   `decisions:check-full-is-explicit` — do not run the exhaustive lane per phase.
6. **Bead freshness**: default = re-run `sase bead read` on all ten immediately before
   plan approval; a bead that closed in the interim is dropped and
   [the top substitute](#ranked-substitutes) is promoted.

## Ranked substitutes

Use these, in this order, if a slot opens.

1. **sase-1j2** (small) — remote `F` fork silently launches locally: the intercept at
   `_launch_procs.py:82` requires `display_name.startswith("Fork on ")` but the caller
   passes `f"launch {ctx.display_name}"` (`_launch_submission.py:331`); re-verified in
   source this turn. First substitute; reproduced by cld.
2. **sase-1sj** (large) — verified land-ready local commit with
   `submission_required=false` fails the whole turn with `unpublished_local_commits`; real
   2026-11-07 incident stalled epic sase-1r2 for five days. Real and unowned, but large,
   single-sourced (grk), and it reshapes finalizer policy under
   `decisions:host-owned-completion` — better as its own designed follow-up than a
   mid-epic phase.
3. **sase-1x7** (small) — Copy-as palette bypasses the Footprint recorder; time-boxed by
   the 2026-12-26 Cold-lens gate. If it cannot ride this epic, schedule it separately
   before that date (siblings sase-1x8/1x9 fold in).
4. **sase-1mb** (medium) — legacy Git batch readers can deadlock past their timeout; cdx
   reproduced the protocol deadlock with real Git. sase-core work; a concurrent runner
   already exists to migrate to.
5. **sase-1ct** (small, +1) — `SASE_MACRO_LSP_CMD='sase lsp'` exec-loops forever.
6. **sase-1w6** (small, ci) — suite-gate test binds an overlong AF_UNIX path
   deterministically under agent `TMPDIR`; worth fixing if phase checks keep tripping on
   it.
7. **sase-19y** (medium) — bead ID completion returns nothing outside agent shells.

## Excluded beads

Do not plan these here. Each is excluded for the reason given.

- **sase-1qj** (mus's rank 3): **owned** — epic phase `sase-1ra.11` ("host-owned boot
  reconciler relaunches reboot-stranded epics once per boot (sase-1qj)") is IN_PROGRESS;
  verified on the epic bead this turn. Including it would duplicate live work.
- **sase-1si** (grk's rank 4): real five-day-stall incident, but `sase-1ra.12`
  (zombie-epic report and host-owned land-agent liveness invariant) and `sase-1x4.11`
  (stranded recovery) are both in progress in adjacent scope. Re-triage after those land.
- **sase-11d** (cdx's rank 6): the comment-suffix lost update reproduces, but cld found no
  production project file using the field; real, low-exposure — leave as a ready bead.
- **sase-1dd**: reproduces, but the failure is loud, has a workaround, and needs design
  (inputs inside directives); wrong shape for a phase slot.
- **mus's remaining uniques** (sase-1wj, sase-1qp, sase-1wf, sase-1vk, sase-1w2, sase-1v1,
  sase-1ws): plausible, but mus did not re-run the reproductions and the harms are
  display/attribution/UX-noise; below the cut against the corroborated set. sase-1ws
  additionally sits next to the live escalation epic's autonomy records.
- **sase-1v0** (grk's rank 7): real Agents-tab liveness gap, but epic `sase-1ux` audited
  and deliberately deferred it, and it depends on
  [the phase-6 reconcile semantics](#sase-1ub-and-sase-1so-monitor-recovery); re-triage
  after this epic lands.
- **Already fixed or healed** (verify-and-close, not plan): sase-1w5, sase-1wc, sase-175,
  sase-1vu, sase-v6 — grk and cld independently confirmed the fixed states.
- **By type**: flake beads (103), feature beads, memory/flag beads, and docs-only beads
  are out of scope for a bug epic regardless of +1 counts.

## Governing decisions for the planner

Cite these in the plan:

- `decisions:rust-core-required` — rank 2's wait semantics, rank 4's provenance encoding,
  and any shared policy belong in sase-core with pin moves.
- `decisions:helpers-return-roots-declare` — rank 3.
- `decisions:check-full-is-explicit` — verification lane per phase.
- `decisions:host-owned-completion` — context for the sase-1sj substitute and for not
  bypassing host completion in monitor-recovery fixes.
- `decisions:global-install-is-human-only` — rank 5's recipes.

## Method and limits

**Sources.** Lead researcher (`research.6j` consolidation), 2026-12-12. Merges independent
reports from researchers `cdx`, `cld`, `grk`, and `mus` (sibling files in this directory)
plus this turn's own verification. All findings were checked against sase `master`
`300eabf72e` and the pinned sase-core `89d44947`; every ranked bead's status was
re-confirmed `ready` that day.

**Corpus.** 464 active task beads (170 bug, 16 ci, 103 flake, 132 feature, 31 memory, 7
flag, 5 untyped); counts agreed across all four reports. Each researcher screened
independently and read 14–65 beads in depth; between them, every ranked mechanism was
either reproduced against real code this week or confirmed in current source.

**Re-verified by this consolidation on 2026-12-12.** All ten ranked beads still `ready`;
sase-1ra.11 ownership of sase-1qj; sase-1x4 phase states and the sase-1x5 bead's
provenance; the sudo whole-receipt scan, the attachment key fallback chain, and the fork
display-name mismatch in source.

**Not done by anyone.** End-to-end TUI drives, live supervisor kills, real sudo runs, a
full `just check-full`, or checks on apollo/mac.

No code, bead status, or production state was changed.
