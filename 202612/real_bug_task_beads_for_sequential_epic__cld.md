# Ten task beads that are real bugs, ranked for one sequential epic

_Researcher `cld`, 2026-12-12. Checked on athena against sase `master` `300eabf72e` and
sase-core `89d44947` (the pinned revision)._

> **Question:** Which open task beads describe real bugs, and which of them (at most ten)
> should one epic fix, running its phases one after another?

## Bottom line

Fix these ten, in this order. All ten are `ready`, unassigned, and still broken on today's
`master`.

| # | Bead | Filed size | What goes wrong | How I know |
|---|------|------|-----------------|------------|
| 1 | **sase-1wz** | large | A private file named in an `@file:` prompt reference can be published to a public GitHub repo | Reproduced |
| 2 | **sase-11k** | medium | In an approved multi-unit launch, `%wait` on a sibling releases when the sibling *starts*, not when it finishes | Reproduced |
| 3 | **sase-1nl** | large | A finished sudo run cannot settle if its output contains text like `token=` | Reproduced |
| 4 | **sase-1j2** | small | Forking a remote agent (`F`) launches the prompt on the local machine instead | Reproduced |
| 5 | **sase-1x5** | medium | Claude helpers can run root-only `sase` commands by prefixing `timeout`, `env`, or `bash -c` | Reproduced; happened for real this week |
| 6 | **sase-1j7** | medium, +1 | Shared bead attachments cannot be found from any managed workspace | Reproduced; two earlier incidents |
| 7 | **sase-1so** | medium | A monitor whose supervisor died before recording a pid stays `running` forever | One live case, stuck 64 days |
| 8 | **sase-1cg** | small | A TUI restart throws away an open prompt draft if saving it fails | Reproduced |
| 9 | **sase-1dd** | large | A prompt that declares `input:` cannot launch if it also uses run-time variables such as `patch_name` | Reproduced |
| 10 | **sase-1ub** | large | A monitor whose supervisor dies between its "finished" and "settled" writes is never recovered | Code reading only; no live case |

**One decision is needed before the epic starts:** what should happen to a captured
private file (rank 1)? I recommend withholding it by default. See
[sase-1wz](#1-sase-1wz-private-files-can-reach-a-public-repo).

**Run nine phases, not ten.** Ranks 7 and 10 change the same function, so one phase should
fix both. If the epic has to shrink, drop rank 9 first, then rank 10.

## How I ranked them

The store holds 464 active task beads. I set aside 273 that are not bug reports: 132
features, 103 flaky tests, 31 memory notes, and 7 feature flags. That left 191: 170 bugs,
16 CI failures, and 5 untyped. I screened all 191 by title, read the reports for
about 65, and tested the strongest candidates against the real code.

A bead made the list only if it met all four conditions:

- It produces wrong behavior that a user or agent would notice. Slowness, stale docs, and
  flaky tests do not count.
- It still happens on current `master`.
- Its cause is known well enough for one phase to fix it.
- No live epic already owns it.

I ordered the survivors by harm first (disclosure, then silent wrong results, then lost
work, then loud errors), and then by strength of evidence.

## The ten

### 1. sase-1wz: private files can reach a public repo

When a prompt references a file outside every tracked repo, SASE copies its bytes into a
pool and later publishes that pool to the project's agents sidecar. For sase, that sidecar
is public. Text files pass only a secret scan, so ordinary private notes go through.
Binary files are not scanned at all.

- **Evidence:** I ran `filter_publishable_pool_records` in a sandbox with a synthetic
  private note and a binary containing fake credentials. Both records were marked
  `sidecar_visibility: public`. Both were accepted and copied.
- **Where:** `src/sase/agents_sync/prompt_archive/protection.py:366` and `:411`;
  `src/sase/core/prompt_artifact_staging_stage.py`.
- **Why first:** it is the only bug here that a later fix cannot undo.
- **Decision for the plan:** withhold any pooled file that has no tracked-repo source
  unless the sidecar is known to be private. The cost is that some captures stop appearing
  on published agent pages. With that settled, this is a medium phase. Without it, the
  phase starts with design work.
- **Done when:** a launch with an untracked `@file:` leaves the object out of a public
  sidecar, the launch notice says so, and binaries are never published unscanned.
- **Not covered:** files already published. I did not audit those.

### 2. sase-11k: same-plan waits release too early

A dependent unit is meant to run after its prerequisite. Instead, the core treats "the
prerequisite launched" as "the wait is satisfied". The prompt sent to the dependent agent
has its `%wait` removed, so nothing downstream catches the error.

- **Evidence:** I planned real prompts and ran the admission engine with stub dispatchers.

  | Prerequisite and wait | Result |
  |---|---|
  | `%id:builder`, then `%wait:builder` | Both agents dispatched in one pass |
  | `%proc("sleep 60")`, then bare `%wait` | Agent dispatched right after the proc was submitted |
  | `%name:builder`, then `%wait:builder` | Correct: the second agent waits |

  The bead's title covers only procs. Its +1 suspected agents too, from code reading. The
  first row confirms that.
- **Where:** `resolved_wait_outcome` in sase-core
  `crates/sase_core/src/agent_launch/admission.rs:594`.
- **Semantics are already documented:** `docs/reference/macros/directive-syntax.md` says a
  typed dependency is satisfied "when the target settles", even if it failed or was
  skipped. No design question remains.
- **Exposure:** it affects agent-requested launches and prompts using `%proc` or `%if`.
  None of the 18 typed plans still stored on athena contains a sibling wait, so I found no
  past damage.
- **Done when:** all the spellings above hold until the prerequisite reaches a terminal
  state. This needs a sase-core change and a pin move.

### 3. sase-1nl: a successful sudo run that cannot be recorded

The receipt check refuses any credential-shaped text. It scans the whole receipt,
including command output, so a harmless `token=abc` in the output blocks settlement. By
then the privileged commands have already run. The gate stays pending, which invites
someone to run them again.

- **Evidence:** `validate_sudo_receipt` raises `credential_field_rejected` for an output
  tail of `auth ok token=abc`. The same receipt with the tail `ok` gets past that check.
- **Where:** `src/sase/sudo/models.py:184` and `src/sase/sudo/receipt.py:29`.
- **Fix:** keep refusing credential-shaped keys, arguments, and environment values. For
  command output, redact the match instead of refusing the receipt. Do not simply skip
  output, because the receipt is stored.
- **Size:** filed as large, but the cause is one check. Medium is enough.
- **Done when:** a completed run with `token=` in its output settles with the value
  redacted, and a receipt with a `password` field is still refused.

### 4. sase-1j2: remote fork runs locally

The remote-fork branch looks for a display name starting with `Fork on `. The caller
always passes `launch Fork on …`, so the branch never runs.

- **Evidence:** calling `_submit_launch_proc` with the name production uses sent the prompt
  to the local launcher. It also left the pending remote target set.
- **Where:** `src/sase/ace/tui/actions/agent_workflow/_launch_procs.py:82`; the caller is
  `_launch_submission.py:330`.
- **Why the tests miss it:** they stop once the prompt bar opens and never submit.
- **Done when:** routing uses the pending target rather than a display string, a cancelled
  prompt clears that target, and a test submits the prompt end to end.

### 5. sase-1x5: helper guard bypass

Only the root agent may run commands that end a turn, such as `sase final submit`. The
guard checks only the first word of the command, so a wrapper hides the rest.

- **Evidence:** `sase questions` was denied. `timeout 60 sase questions`,
  `env FOO=1 sase pipe`, and `bash -c "sase final submit"` were all allowed. The bead
  records a real review helper doing this with `timeout`.
- **Where:** `src/sase/llm_provider/_claude_helper_guard.py`.
- **Governing decision:** `decisions:helpers-return-roots-declare`.
- **Done when:** each wrapper, and the string passed to `bash -c` or `sh -c`, is checked
  by its own test.

### 6. sase-1j7: attachments unreachable from workspaces

Attachment lookup takes the project key from the workspace marker (`owner/repo`). Storage
is filed under a different key (`gh_owner__repo`). The slash makes the first form invalid,
and that error is swallowed and reported as "no store".

- **Evidence:** for two projects, the canonical key finds the store and the marker key
  returns `None`. `resolve_project_key(None)` in this workspace returns the marker key.
- **Where:** `src/sase/bead/attachments/upload/discovery.py:18-53`.
- **Impact:** agents work in managed workspaces, so uploads fail, and downloads fail
  unless the file is already cached.
- **Done when:** both forms resolve to the same store, and an invalid key produces an error
  instead of silence.

### 7. sase-1so: monitors stuck at "running"

`should_reconcile_dead_supervisor` returns early when no pid was recorded. That skips the
two checks that would otherwise catch the failure: a missing process, and a reboot.

- **Evidence:** of 4,114 monitors on athena, one is `running`: `gvw2ee77qc5a`, with no pid,
  64 days old. It is the same one the bead reported a month ago.
- **Where:** `src/sase/monitor/reconcile.py:69`.
- **Done when:** a monitor with no pid settles as lost after a reboot or a grace period,
  and the stuck record clears.

### 8. sase-1cg: restart drops a draft

Quitting the TUI cancels if the draft cannot be saved. Restarting does not: it turns
"save failed" into "nothing to save" and exits.

- **Evidence:** with a save that raises `disk full`, `_restart_tui` requested the exit and
  showed no message.
- **Where:** `src/sase/ace/tui/actions/axe_quit.py:211` and
  `src/sase/ace/tui/actions/agent_workflow/_prompt_bar_stash.py:61`.
- **Done when:** a failed save cancels the restart, shows an error, and leaves the TUI
  fully usable.

### 9. sase-1dd: `input:` breaks run-time variables

Declaring an input makes SASE render the whole prompt at launch, before run-time variables
exist. Any use of `patch_name`, `n`, `wait`, or `agents` then fails.

- **Evidence:** the bead's reproduction still fails with `'patch_name' is undefined`.
- **Where:** `src/sase/agent/prompt_inputs.py:137`.
- **Why this low:** the failure is loud and has a workaround. The fix also needs real
  design, because inputs must still work inside directives.
- **Done when:** declared inputs resolve at launch, known run-time names survive until the
  agent runs, and a genuine typo still fails.

### 10. sase-1ub: monitors lost between two writes

A finishing monitor saves its final state, launches its follow-up, and only then marks
itself settled. If the supervisor dies in between, recovery ignores it, because recovery
looks only at `running` monitors.

- **Evidence:** I confirmed the write order in `src/sase/monitor/supervise_finish.py` and
  the filter at `src/sase/monitor/reconcile.py:67`. None of athena's 4,114 monitors is in
  this state.
- **Why include it:** it is the same function as rank 7, so fixing both together is cheap.
  On its own it would not make the list.
- **Done when:** killing a supervisor in that window leads to exactly one follow-up and a
  settled record.

## Suggested epic shape

| Phase | Beads | Size | Notes |
|---|---|---|---|
| 1 | sase-1wz | medium, once the policy is set | Settle the withholding rule in the plan |
| 2 | sase-11k | medium | The only phase certain to need a sase-core change and pin move |
| 3 | sase-1nl | medium | |
| 4 | sase-1j2 | small | |
| 5 | sase-1x5 | medium | Let `sase-1x4.11` finish landing first |
| 6 | sase-1j7 | medium | |
| 7 | sase-1so, sase-1ub | medium | Write the failing test for each first |
| 8 | sase-1cg | small | |
| 9 | sase-1dd | large | Last, so its design work blocks nothing |

- **Chain each phase to the one before it.** Apart from phase 7's pair, I found no shared
  files, so the order reflects priority rather than technical need.
- **Start each phase with a failing test.** My reproductions were throwaway scripts; none
  are in the tree.
- **One live overlap.** Of the files above, only the helper guard changed since
  December 11, as part of `sase-1x4`.
- **The Master Gate is already red.** The run for `300eabf72e` (48984254603) failed in
  `test_contention_shards.py`, `test_agent_escalate_cli.py`, and
  `test_beads_db_single_owner.py`. Record that baseline so phases are not blamed for it.

## What I left out

**Next in line**, if a slot opens:

- **sase-19y** (medium): bead ID completion returns nothing outside agent shells.
  Reproduced. This is my first substitute.
- **sase-1ob** (small): sorting session rows crashes when one has no start time. Reproduced
  with real row objects, but I found no sign of it happening in production.
- **sase-1bo** (small, sase-core): old stage rows are never pruned because milliseconds are
  compared with seconds. On athena, 29,724 of 74,513 rows are past the 60-day limit, but
  the whole table is only 18 MB.
- **sase-v6** (small, +5): the language-server install step still reports success after a
  failed copy. The wrong-directory half of the bead is fixed.
- **sase-19q** (small): `sase revive-log --since` always crashes. Reproduced; low impact.
- **sase-zz** (large, +1): 75 remote stop or retry requests are stuck as "uncertain"
  although the remote clearly refused them. The newest is from September 29.
- **sase-va** (small, +2) and **sase-187** (small): both reproduce, but newer code may
  already bypass the affected paths. Check that first.

**Already fixed or healed.** Verify and close these rather than plan them:

- **sase-1w5:** the expired-date test passes today.
- **sase-1wc:** the oversized test file is now 114 lines.
- **sase-175:** the named test passes, and a bead note already says it is fixed.
- **sase-1vu:** the wedged plans clone matches its remote, and the conflict no longer
  appears in the retained log.

**Real, but not a fit for this epic:**

- **sase-1or, sase-1mh, sase-1mg, sase-1s4:** low likelihood or unknown cause.
- **sase-1el:** half fixed; the remaining half is undiagnosed.
- **sase-1oc, sase-1ws:** autonomy records, next to the live escalation epic.
- **sase-11d:** a real lost update, but none of athena's project files uses the field.

## Limits

- Everything was measured on athena. I did not check apollo or the Mac.
- "Reproduced" means the real function misbehaved with controlled input. I did not drive
  the TUI, launch agents, run sudo, or contact a remote host.
- I did not run the full test suite, and I changed no code or beads.
- Bead pages list which agents read them, and those entries include short notes from other
  researchers in this swarm. I saw a few while checking details, filtered them out
  afterwards, and did not use them. My ranking rests on the evidence above.
