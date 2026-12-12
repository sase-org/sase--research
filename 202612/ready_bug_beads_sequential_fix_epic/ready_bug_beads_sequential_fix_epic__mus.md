# Task beads that are real bugs — ranked top 10 for a sequential fix epic (__mus)

Researcher: `mus` (independent swarm report; no peer reports consulted).
Question: which open task beads correspond to real bugs and should be fixed by one
epic whose phases run in sequence.
Method: `sase bead list --status all --type task`, filtered to `task_type: bug` +
`status: ready` (58 open), then read 14 candidates in full with
`sase bead read <id> -r ...` and spot-checked the cited code paths below.
Excluded by design: `flake` (intermittent-only), `feature`, `ci`, `memory`/`flag`
beads, and closed beads.

## Ranked list (1 = fix first)

### 1. sase-1wz — Launch-time `@file:` captures can publish private non-VCS files to the public agents sidecar (L)
Real bug: privacy leak. `stage_prompt_artifact`
(`src/sase/core/prompt_artifact_staging_stage.py`) byte-copies any `@file:` source
into the pool; `filter_publishable_pool_records`
(`src/sase/agents_sync/prompt_archive/protection.py:366`) copies "clean" objects to
the sidecar without ever checking the source path, and `_copy_binary_object`
(`protection.py:411`) skips the secret scan entirely. `sidecar_visibility` is only
printed (`src/sase/artifact_ref_prompt.py:658`), never gates. Example
`@file:~/bob/<private note>.md` reaches public `sase-org/sase--agents`.
Fix first: highest severity (silent exfiltration), blocks honest docs of `@file:`
capture, and its withhold/scan gate is a clean phase-1 foundation (withhold rule,
then binary scanning, then visibility gating + regression test).

### 2. sase-1x5 — Claude helper guard misses root-only sase commands behind wrapper prefixes (M)
Real bug: security-boundary bypass, reproduced today. `_match_denied_argv`
(`src/sase/llm_provider/_claude_helper_guard.py:105`) requires
`basename(argv[0]) == "sase"`, so `timeout 60 sase questions`, `env FOO=1 sase pipe`,
`nice ... sase agent escalate`, and `bash -c "sase final submit"` all exit 0 while
bare `sase questions` is denied. Observed live during sase-1x4 landing. Fix second:
small, testable (peel wrappers, re-scan `-c` strings, guard tests), and it hardens
every later phase's agent execution.

### 3. sase-1qj — Host restart leaves `%w` waiters and land agents stranded with no auto-recovery (L)
Real bug: liveness gap with production evidence (2026-11-01: 27 FAILED dependency
waiters, 16 land + 11 phase, no LLM work, manual `sase bead work` recovery;
auto-restart covers live updates only). Fix third: recovery-on-boot is the natural
epic middle (enumerate waiters/land agents after restart, relaunch or requeue),
independent of 1–2.

### 4. sase-1wj — `sase agent show <session>` can select a synchronously refused monitor over its successful starter (L)
Real bug: wrong `DONE (failed)` for a completed session. `named_selection.rs`
ranks settled workflow matches by start timestamp, so refused `alpha--mon` beats
later-finishing `alpha--code`; reproduced via `select_named_agent` (code completed
vs monitor failed with parent pointing at code). Wire lacks stop time/monitor
identity. Fix fourth: Rust selector + wire + CLI regression; respects the
no-Python-reimplementation boundary (needs `sase-core` pin move).

### 5. sase-1qp — `sase agent list` hides live monitor follow-ups queued for runner capacity (M)
Real bug: CLI/report disagreement with live repro (sase-1ox.1--1 absent from
`agent list -j` while in the Rust capacity snapshot's waiters).
`is_visible_runner_slot_child` (`src/sase/agent/_running_listing_running.py`) gates
queued children on `is_runner_slot_user_agent_record`, false for any
`parent_timestamp` record. Fix fifth: derive child visibility from
`runner_capacity_snapshot` states (`holding`/`riding_claim`/`waiting`) + docstring
fix + regression test. Pairs naturally after 4 (both are agent-visibility
correctness).

### 6. sase-1wf — Named workflow retry fallback leaves live model identity at the launch model (M)
Real bug: stale cost/provider attribution, isolated repro at 9c3ca52d9b
(`src/sase/axe/run_agent_exec_retry.py:542-563`): `handle_workflow_error` sets
`SASE_MODEL_OVERRIDE` + retry state but leaves `agent_meta`
model/provider/effort at `opus/claude/xhigh` until finalize. Fix sixth: update the
effective identity through the existing metadata writer on fallback + two
regressions (named + anonymous parity).

### 7. sase-1vk — 80x24 user-question modal leaves the question text box with no visible content row (M)
Real bug: small-terminal users cannot read the question. `#user-question-text-scroll`
(`src/sase/ace/tui/styles.tcss`: `max-height: 40%; padding: 1 2`) leaves ~3 rows at
80x24; border (2) + padding consume all content rows. Committed 80x24 goldens record
the empty box. Fix seventh: guarantee 1–2 content rows (drop narrow-layout vertical
padding or min-height), recapture 80x24 goldens only.

### 8. sase-1w2 — New followed remote attention toasts twice (M)
Real bug: user-visible double notification per event. Durable-arrival path
(`attention_inbox.py` reconcile → `toasted_notifications`) and followed-row path
(`_remote_attention.py:_decide_followed_attention_toasts` → `self.notify`) dedupe
independently. Pre-existing, confirmed on master 30de41072d. Fix eighth: single
ownership (skip direct toast when the durable inbox owns the identity, or vice
versa), preserving delivery/mute semantics.

### 9. sase-1v1 — Staged-monitor owner index entries outlive dismissed held members (M)
Real bug: unbounded small-file leak + stale `readopt` lookups.
`cleanup_staged_monitor(held=True)` (`src/sase/monitor/start_stage_cleanup.py`)
keeps `~/.sase/staged-monitor-owners/<id>.json` for custody; only adoption and
non-held discard clear it. Athena 2026-11-22: 4 of 6 entries point at deleted
artifact dirs. Fix ninth: clear on dismiss/purge + housekeeping sweep for missing
`artifacts_dir`, preserving live-held custody. Keep clear of active sase-1ra.8
custody rule.

### 10. sase-1ws — Autonomy decision log files human-launched agents as `creator_role=workflow` (M)
Real bug: metrics corruption. `_creator_role_for_meta`
(`src/sase/autonomy/gates.py:123`) returns `workflow` for any truthy
`workflow_name`, but plain agents (e.g. `10m`) carry `workflow_name == agent name`;
780-row evidence: 574 epic_worker / 205 workflow / 1 top_level, with plain agents in
`workflow`. The %auto human-vs-worker split is unmeasurable. Fix tenth: proper
top-level signal (workflow-specific key or name-equality rule) + three-case test.

## Explicitly excluded (real but out of this epic)
- Footprint trio sase-1x7/1x8/1x9: real telemetry bugs, narrow blast radius; best as
  one follow-up, not in the top 10 over user-facing/liveness fixes. Revisit before
  the 2026-12-26 Cold-lens gate.
- sase-1vu (double-archived plan wedges bob-cli clone): real, but cross-repo and
  operationally entangled; separate recovery, not a sequential sase phase.
- sase-1r4 (update-skew TypeErrors): real, but overlaps in-flight skew ownership
  (sase-1jd/1je/1jf); would collide.
- sase-1v8 (symlinked SASE_HOME pointer miss): real, macOS-only class, unaffected on
  current hosts; lower urgency.
- Docs-only beads (sase-1ww/1wx/1wy/1v6, sase-1sv/1sw): real inconsistencies, trivial
  doc fixes; batch outside the epic.
- All `flake`/`ci`/`feature` beads: intermittent-only or out of scope by definition.

## Suggested sequential phase order
1–2 trust/safety gates (withhold + guard), 3 recovery (restart), 4–5 visibility
(show + list), 6 identity (retry), 7–8 UX noise (modal + toast), 9–10 hygiene
(owner index + decision log). Each phase has a stated repro and regression test,
so ordering by severity also respects dependency (nothing later blocks anything
earlier).

## Gaps
Did not re-run each bead's repro command (read-only ranking pass); relied on bead
evidence plus code-path confirmation for 1, 2, 6, 10. Flake beads were not
re-adjudicated — several may hide real races but lack the positive evidence this
ranking required.
