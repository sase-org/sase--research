# Ten current bug tasks for a sequential repair epic — cdx

Researcher: `cdx` · Reviewed: 2026-12-12 · Project: SASE

Recommend the ten task beads below. They describe current correctness failures, rather than merely stale documentation, aesthetic preferences, or load-sensitive test timings. Run the epic phases strictly one after another. This is independent research for the planner; it neither creates the epic nor changes task status.

## Scope and evidence

The audited inventory contained **464 unfinished tasks**: 170 bug, 132 feature, 103 flake, 31 memory, 16 CI, 7 flag, and 5 legacy untyped tasks. I read 22 risk-selected task records in detail, checked the 131 in-progress plan titles, and read three relevant plan records to assess overlap. This is a prioritized sample, not a claim that every backlog defect was exhaustively validated. All ten selected tasks still had `ready` status at the final audited read.

Code inspected:

- SASE: `300eabf72e91066318e33f246f6baa947cd0ec1b`.
- SASE core: `89d449472ab2c1353aa7a8bf1af3cf69ad8c691e`, also the revision in `sase-core-revision.txt`.
- Python probes explicitly imported this SASE checkout through `PYTHONPATH=src` and used its existing `.venv` binding. I did not rebuild that binding, so Rust binding observations are accompanied by inspection of the pinned Rust source.

I did not read other reports, chats, or findings from this swarm. Sources were audited bead records, project memory, current source, existing regression fixtures, and new isolated probes. No production process was stopped; no real private file was published; no real update, secret rotation, or history rewrite was attempted. Temporary fixtures and read-only/pure probes leave application source unchanged.

Evidence labels:

- **Direct**: exercised the relevant current function or binding with isolated input. This is not necessarily a full production journey.
- **Protocol**: independently reproduced the I/O failure with real Git and the same ordering, then confirmed both source call sites retain it.
- **Source + prior witness**: current call path remains; the bead and existing test describe the runtime failure. No fresh live installer reproduction.

## Ranked selection

Rank reflects impact, confidence, scope, and usefulness to a bounded repair epic. It is not a CVSS score.

| Rank / phase | Task | Failure worth fixing | Evidence | Stored size |
| --- | --- | --- | --- | --- |
| 1 | [sase-1wz](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1wz/README.md) | Private non-VCS prompt files can enter the agents publication archive | Direct | Large |
| 2 | [sase-11k](https://github.com/sase-org/sase--beads/blob/main/pages/sase-11k/README.md) | Same-plan waits admit consumers before their producer finishes | Direct | Medium |
| 3 | [sase-1x5](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1x5/README.md) | Wrapped helper commands bypass root-only operation enforcement | Direct | Medium |
| 4 | [sase-1ub](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1ub/README.md) | Terminal but unsettled monitors cannot recover after supervisor death | Direct | Large |
| 5 | [sase-1so](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1so/README.md) | PID-less dead monitors remain running indefinitely | Direct | Medium |
| 6 | [sase-11d](https://github.com/sase-org/sase--beads/blob/main/pages/sase-11d/README.md) | Stale comment snapshots overwrite another actor's suffix update | Direct | Medium |
| 7 | [sase-1cg](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1cg/README.md) | Restart discards a prompt draft after its stash write fails | Direct | Small |
| 8 | [sase-1ud](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1ud/README.md) | Rust dev installation exposes missing or partially copied extension files | Source + prior witness | Medium |
| 9 | [sase-1mb](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1mb/README.md) | Git batch readers can deadlock beyond their timeout | Protocol | Medium |
| 10 | [sase-1t4](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1t4/README.md) | Long config paths make finalizer validation reject an otherwise valid launch | Direct | Small |

### 1. sase-1wz — prevent private prompt artifacts entering public publication

**Why real:** `stage_prompt_artifact` records a source path and sidecar visibility, then pools non-VCS bytes. `filter_publishable_pool_records` makes its decision from bytes and scanner results; it does not enforce source privacy or visibility. Text that contains no recognized credential can still be private. Binary objects bypass the text scanner entirely. The later archive unstage protection also skips valid hash-named nontext objects.

**Independent result:** I called the real publication filter twice against a temporary destination, with records marked `sidecar_visibility="public"` and source paths outside any repository. A synthetic personal note and a synthetic binary each returned **1 accepted record, 1 copied object, byte-for-byte equal**. This proves the preparation policy gap; no Git push or end-to-end launch was performed. The bead records that the SASE agents remote was public when inspected on December 8; I did not recheck remote visibility.

**Fix boundary:** Make capture provenance and destination visibility part of an explicit publication decision. Preserve a private local copy for the running agent. Withhold unapproved sensitive/private sources and uninspectable content from public publication; preserve intended, explicitly publishable media workflows. Reuse the bead-attachment policy where appropriate, with shared classification in Rust and filesystem work in Python. Do not treat a successful credential scan as proof that a personal file is public.

**Acceptance:** Exercise staging through archive preparation for clean tracked files, dirty files, outside-inventory files, sensitive paths, text, binaries, and private/public/unknown destinations. Private bytes must never become a pending public object, while the originating agent retains access. Cover previously pooled records as well as new captures.

**Source:** SASE `src/sase/core/prompt_artifact_staging_stage.py:47`; `src/sase/agents_sync/prompt_archive/protection.py:366`; `src/sase/agents_sync/prompt_archive/preparation.py:167`.

### 2. sase-11k — make dependency waits mean completion

**Why real:** A logical wait is satisfied by `state.phase.outcome()`. Both `Eligible` and `Launched` have outcomes even though the producer has not completed its work. The dispatched agent prompt deliberately omits the already-resolved waits, so there is no reliable second wait in that path.

**Independent result:** The Rust bindings parsed this plan:

```text
%id:producer
%proc("sleep 30")
---
%id:consumer
%wait(proc=producer)
Consume output
```

With the producer journal set only to `launched`, the consumer `waiting`, and **no terminal wait facts**, `next_admission_actions` returned an `eligible` action for the consumer with waited outcome `launched`. Replacing the proc with an agent and using `%wait:producer` produced the same result. No producer or consumer was actually launched. A plain `%wait:producer` naming a proc is an agent-name wait, so the explicit proc spelling matters to this reproduction.

**Fix boundary:** Track terminal completion independently of admission outcome for logical dependencies, preserving explicit treatment of skipped/cancelled/error producers. Cover same-plan agent dependencies too; the bead's independent +1 already identifies that shared root cause. Keep semantics in Rust and feed runtime observations through the existing adapter.

**Acceptance:** A producer blocked on a test barrier must keep its consumer blocked, before and after coordinator restart; releasing the producer permits exactly one dispatch. Test forward references, proc and agent producers, and terminal failure/skip/cancel behavior. Do not implement the planner's sequential epic by relying on this defective logical-wait path before it is repaired.

**Source:** core `crates/sase_core/src/agent_launch/admission.rs:50,594`; `agent_launch/plan_resolution.rs:82`; SASE `src/sase/core/agent_launch_facade.py:286`; `src/sase/agent/launch_admission_runtime.py:486`.

### 3. sase-1x5 — enforce the helper boundary through common wrappers

**Why real:** `_match_denied_argv` strips variable assignments and then checks only whether the first executable is `sase`. Common wrappers conceal the actual command. This defeats an existing explicit contract, not a proposed new restriction.

**Independent result:** I fed JSON hook payloads with `agent_id="helper-probe"` to the actual stdlib guard. The bare `sase questions -q x` was denied. The following strings were allowed: `timeout 60 sase questions -q x`, `env FOO=1 sase pipe -p x`, `nice -n 5 sase agent escalate -r x`, and `bash -c "sase final submit"`. These strings were never executed.

**Fix boundary:** Parse supported wrapper arguments and nested shell command strings, then apply the existing root-only rules. Preserve root calls and helper read-only operations. Avoid presenting wrapper recognition as a complete security sandbox for arbitrary shell programs.

**Acceptance:** Hook tests for each wrapper, combinations, `--`, nested shells, quoting, environment assignments, absolute executable paths, allowed reads, and missing/empty `agent_id`. No real declaration or escalation is needed to test the guard.

**Source:** SASE `src/sase/llm_provider/_claude_helper_guard.py:105`; governing decision `decisions:helpers-return-roots-declare`.

### 4. sase-1ub — recover the terminal-before-settled crash window

**Why real:** `finish_monitor` persists terminal `monitor_state` before settling the workspace and follow-up, then writes `monitor_settled` and the done marker later. The recovery predicate rejects every non-running state. The lane-locked reconciler independently rejects a non-running current record, so changing the first predicate alone cannot fix it.

**Independent result:** A constructed terminal, unsettled record with a dead supervisor returned `False` from the actual predicate. Under identical dead-owner/pre-reboot facts, a running record with a PID returned `True`. Source inspection confirms the write order creates this state; I did not kill a live supervisor.

**Fix boundary:** Recover incomplete settlement while preserving the already recorded command outcome. Reuse an idempotent settlement operation and the existing lane lock. A command that finished successfully must not be relabeled failed simply because its supervisor died afterward.

**Acceptance:** Fault injection immediately after terminal persistence, after follow-up reservation/launch, and before the done marker. Repeated recovery must converge to one successor/disposition and one claim settlement, honoring hijack custody and intentional cancellation.

**Source:** SASE `src/sase/monitor/supervise_finish.py:50`; `src/sase/monitor/reconcile.py:59,78`; `src/sase/monitor/store_lane.py:242`.

### 5. sase-1so — reconcile dead monitors that never recorded a PID

**Why real:** The same predicate returns `False` for `pid is None` before it consults named-proc ownership or previous-boot evidence. PID absence therefore suppresses all recovery instead of representing incomplete liveness information.

**Independent result:** With proc ownership false and pre-reboot evidence true, a running PID-less record returned `False`; the otherwise equivalent record with a dead PID returned `True`. The bead additionally records a real monitor still shown running after approximately 35 days and multiple reboots. That historical live observation was not re-measured.

**Fix boundary:** Evaluate durable proc/boot evidence and a bounded startup grace period when no PID exists. Settle truly lost work through the machinery repaired in phase 4. Keep a newly starting or actually owned monitor alive.

**Acceptance:** Missing proc after grace, previous boot, live owning proc, fresh PID-less startup, and repeated reconciliation. Cover both list-triggered and background reconciliation.

**Source:** SASE `src/sase/monitor/reconcile.py:59`; `src/sase/monitor/_proc_adapter_projection.py`.

### 6. sase-11d — stop overwriting concurrent comment state

**Why real:** `set_comment_suffix` constructs a complete replacement from the caller's snapshot. The write lock only serializes writes of those stale replacements. `remove_comment_entry` has a similar supplied-list fast path. A current-state transform helper already exists, and `clear_comment_suffix` uses it, demonstrating a viable local seam.

**Independent result:** On a temporary ProjectSpec, I parsed the initial Alice/Bob comments twice. Alice's running-agent suffix write returned `True`; Bob's ZOMBIE write from the second snapshot also returned `True`. Reparse yielded **Alice suffix `None`, Bob suffix `ZOMBIE`**. Real parser, lock, writer, and suffix operation were used. Production callers still pass snapshots from scheduler and CRS paths.

**Fix boundary:** Perform selection and transformation on current state inside the owner lock. Review all snapshot-taking add/remove/suffix operations sharing this failure mode. Shared transformation rules belong in Rust; the Python adapter can own filesystem locking and I/O.

**Acceptance:** Preserve disjoint suffix writes under deterministic interleaving; removing one reviewer preserves another's new suffix; stale clear/update calls never resurrect deleted entries. Test same-entry conflict semantics intentionally.

**Source:** SASE `src/sase/ace/comments/operations.py:285,336`; `src/sase/ace/scheduler/comments_handler.py:40`; `src/sase/axe/crs_runner.py:54`.

### 7. sase-1cg — cancel restart when saving the draft fails

**Why real:** The stash API distinguishes success, no draft, and failure with `True`, `False`, and `None`. Its restart wrapper collapses failure to `False`. Restart unconditionally marks the quit-stash attempt complete and requests exit after already stopping the watchdog. The normal quit path correctly cancels on `None`.

**Independent result:** Calling the real wrapper and restart method with an injected stash failure recorded `watchdog-stopped`, then `exit-requested`; `_quit_draft_stash_attempted` became `True`. This was an isolated action object, not a mounted full TUI.

**Fix boundary:** Preserve the three-way result and cancel restart before changing exit intent or stopping services/watchdogs. Retain draft text and display the existing failure feedback. This is a small Python presentation/control-flow change.

**Acceptance:** Both restart modes stay fully live with a preserved draft on write failure; success stashes once; no-draft restart still works. Existing tests that explicitly require quitting after stash failure must change because they encode the bug.

**Source:** SASE `src/sase/ace/tui/actions/axe_quit.py:211`; `actions/agent_workflow/_prompt_bar_stash.py:61`; `actions/lifecycle.py:346`; `tests/ace/tui/actions/test_axe_stop_quit.py:511`.

### 8. sase-1ud — atomically install the native extension

**Why real:** Current `rust-dev-install` still runs `maturin develop` directly into the target environment. Its uv-tool variant calls the same recipe. The bead and the existing native swap fixture identify an unlink-and-copy interval in which a new reader finds a missing or short extension. The prebuild consumer already has an atomic copy seam.

**Evidence limit:** I verified current recipes, callers, and `test_mapping_a_partially_copied_file_sigbuses_past_its_end`; I did not rerun a live installer or independently inspect maturin's source. The bead reports six observed SIGBUS starts during rebuilds. Treat the historical frequency as a witness, not a measurement from this review. An already mapped old inode survives unlink-and-copy; the problematic reader starts during the copy window.

**Fix boundary:** Build/install into staging, then atomically rename the completed extension on the target filesystem, keeping package metadata and source-identity markers consistent. Apply it to both environment variants. Global reinstalls remain human-only.

**Acceptance:** Continuous imports during controlled repeated swaps see complete old/new modules, never a missing/short file; old mapped readers survive; failed staging leaves the prior installation usable. Use isolated environments, not the production uv-tool installation, for regression tests.

**Source:** SASE `Justfile:1368,1408,1461`; `src/sase/dev_update/_plan_reconcile.py:102`; `src/sase/dev_update/prebuild_consumer.py:115`; `tests/dev_update/test_swap_repro_native.py:129`.

### 9. sase-1mb — drain Git output while submitting batch input

**Why real:** `read_blobs` writes all OIDs before draining stdout; `batched_diff_tree` writes all commits before `wait_with_output`. If both pipes fill, each side waits for the other. A deadline checked before a blocking write cannot interrupt that write. Both current call sites retain this ordering despite a shared concurrent stdin/stdout helper being available.

**Independent result:** In a temporary Git repository, a 128 KiB blob and 20,000 repeated OIDs exercised the same cat-file protocol. A writer checking a 100 ms deadline before each unbuffered write was still blocked at 750 ms, after **1,683 writes**, while Git remained alive. Killing/reaping only that fixture child released the writer. This proves the protocol deadlock; I did not invoke the Rust function itself or separately reproduce diff-tree in this turn.

**Fix boundary:** Migrate both readers to the bounded concurrent runner while preserving framing, missing/oversized blob behavior, output caps, and child cleanup. Treat truncated output explicitly rather than quietly returning an incomplete history.

**Acceptance:** Input and output exceeding pipe capacity, slow child, timeout, missing blobs, malformed framing, output overflow, and no surviving children on every error path.

**Source:** core `crates/sase_core/src/file_history/blobs.rs:41`; `memory_history/causes.rs:141`; `file_history/runner.rs:109`.

### 10. sase-1t4 — bound finalizer provenance identities

**Why real:** Both Python producers concatenate layer plus the entire config path, but core rejects provenance IDs exceeding 160 bytes. A legitimate nested checkout path therefore prevents finalizer resolution and launch.

**Independent result:** A real `ConfiguredFinalizerInstance.to_wire()` followed by the binding validator accepted a 19-byte provenance ID, then rejected the equivalent instance with a 194-byte ID: `provenance_id must be nonblank and at most 160 bytes`. No provider was launched.

**Fix boundary:** Use a stable bounded identifier, such as a layer plus full-path digest, consistently across config, catalog, and persisted-plan comparisons. Preserve the full path separately for human diagnostics. Prefer a shared core encoding rule over divergent truncation in Python producers.

**Acceptance:** Long ASCII and multibyte paths, deterministic repeated encoding, distinct-path distinction, config/catalog agreement, plan persistence/authentication, and a launch canary under a long temporary root.

**Source:** SASE `src/sase/finalizers/config.py:444`; `src/sase/finalizers/catalog.py:187`; core `crates/sase_core/src/finalizer/wire.rs:10` and `finalizer/selection.rs`.

## Instructions for the planner

Use ten implementation phases in the table's order and an explicit dependency chain:

```text
private-publication -> terminal-waits -> helper-guard -> terminal-monitor-recovery
-> pidless-monitor-recovery -> comment-atomicity -> restart-draft
-> atomic-native-install -> git-batch-io -> bounded-finalizer-provenance
```

Only one implementation phase should run at a time. A phase starts after its predecessor has completed verification and made its changes available to the next phase. Any landing/integration phase runs after phase 10. The order of phase names in Markdown alone is insufficient: the planner must encode actual phase dependencies. Phases 4 and 5 intentionally touch the same recovery path in sequence. Do not launch a parallel swarm to implement these fixes.

Before execution, refresh the selected task statuses and check for newly claimed owners. The old `sase-1tc` backlog-chain notes mention `sase-11d` and `sase-1cg` as future candidates, rather than proving their fixes landed. Coordinate that chain rather than creating duplicate task beads. The current `sase-1x4.11` escalation landing has active recovery work; integrate with its public contracts without absorbing its unrelated remaining defects.

Apply `decisions:rust-core-required` to shared policy, wait semantics, provenance encoding, and recovery classification; Python owns UI state and necessary I/O glue. Update bindings and the SASE core revision pin when a new core API is consumed. Preserve `decisions:helpers-return-roots-declare` and `decisions:handoffs-end-through-host-completion`; fixing recovery must not skip host completion or duplicate follow-ups. Agent sync remains publish-only under `decisions:agents-sync-publish-only`.

Each phase needs a regression that fails for the diagnosed reason and passes with the fix, then the repository's required check workflow. Follow `decisions:check-full-is-explicit`: do not automatically run the exhaustive lane just because this report recommends an epic. This research ran targeted probes, not the full test suite, and claims no green full-suite result.

## Candidates deliberately outside this epic

- **sase-1qj, reboot-stranded waiters:** a real historical failure, but unfinished epic `sase-1ra.11.1` explicitly owns once-per-boot recovery. Avoid duplicating that scope.
- **sase-1el, phase handoffs:** the bead itself says the gate-turn half was fixed on October 25. The remaining monitor name collision is undiagnosed. It should be reproduced against current handoff code before spending one of these ten slots.
- **sase-1si / sase-1sj:** failed-finalizer orphan recovery and unpublished-commit handling are important, but automatic relaunch and custody interact with current escalation/recovery work. I did not establish a bounded fresh reproduction in this review.
- **sase-1ot, historical secret hits:** requires a new private triage under the newer scanner rules; the later recorded owner rejection explicitly leaves purge pending. The 27 old hits are not proof of 27 live credentials. This report does not authorize rotation or a history rewrite.
- **sase-1wh, mutable sudo argument files:** substantial review-model work filed as a feature. It merits separate threat-model/design review; it was not independently exploited or narrowed here.
- **sase-1sm, migration guard:** source lacks the guard, but the bead identifies no runtime caller. It ranks below reachable production failures.
- **sase-1bo, stage retention units:** current SQL still compares millisecond stage stamps to a seconds cutoff. It is a credible bounded bug, but its stated effect is excess retention rather than loss, exposure, or a stuck workflow. It falls outside the ten-slot cutoff.
- **sase-1bk / sase-1sz:** plausible persistence/root-resolution failures, but their current causes and reproducibility were not established here.
- Load flakes, performance-budget misses, documentation corrections, and feature requests should not be promoted merely because they have many +1 reports or a `bug` label.

## Compact reproduction ledger

These are observations from this turn, with the limitations described above:

```text
private synthetic text:       accepted=1 copied=1 bytes_equal=true
private synthetic binary:     accepted=1 copied=1 bytes_equal=true
logical proc wait:            producer=launched -> consumer=eligible
logical agent wait:           producer=launched -> consumer=eligible
helper guard bare command:    denied=true
helper guard four wrappers:   denied=false for all four
terminal unsettled monitor:   reconcile=false
running PID-less monitor:     reconcile=false
running dead-PID control:     reconcile=true
two comment suffix writes:    [true, true]; alice=null; bob=ZOMBIE
restart after stash failure:  watchdog-stopped -> exit-requested
short finalizer provenance:   19 bytes accepted
long finalizer provenance:    194 bytes rejected; bound=160
Git cat-file writer:          blocked after 750 ms despite 100 ms deadline
Git fixture cleanup:          child reaped; writer stopped
```

Primary tracker evidence was obtained with `sase bead read ... -r ... --no-links`; the selected task links above identify the records. Source locations are relative to the two revisions recorded at the top, so implementers can open their own workspaces rather than relying on this researcher's temporary checkout.
