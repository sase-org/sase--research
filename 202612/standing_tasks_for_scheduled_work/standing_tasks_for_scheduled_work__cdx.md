# Standing tasks for scheduled agents

**Independent design review · sase-26h · cdx · 27 December 2026**

> **Build it.** Put the promise in SASE, show each piece of work in Bob, and let the scheduler look for evidence that work exists. A morning with nothing to fix should create exactly zero tasks. A bad check should show one diagnostic and spend zero agent launches.

Bryan should be able to see why an agent ran, what changed and how to stop the next one. Use **Standing task** for the promise, **occurrence** for one concrete Bob task and **run** for an attempt to deliver it. Bob already has recurring tasks. Reusing that name would imply that ticking Done makes the next one appear.

**Three decisions worth making up front**

- Keep Bob in the loop for every repair. Batch the review of successes. An operator can still inspect or redo any individual change.
- Start with 12 split attempts a day and one at a time. A 30-date replay found 138 crossings above 700 lines. Triggering only on a failed lint command missed all six current findings in the configured trees.
- Cover the recent continuous run of days and weeks. Budget older gaps separately. A naive sweep starts with 1,218 missing fields.

[Measurements](#evidence-that-changes-the-defaults) · [Use cases](#what-to-ship-for-each-use-case) · [Design](#how-to-implement-it-safely) · [Agent CLI](#an-agent-interface-that-asks-once) · [Launch evidence](#evidence-required-for-a-safe-launch)

## What it should feel like

Imagine opening the existing Beads pane on Monday. Illustrative IDs, times and outcomes follow. The six findings and the 715-line target come from the actual SASE checkout.

```text
↻  Keep Python files within 700 lines                    sase-sb1
   sase  ·  Every 10 min  ·  athena                 Active  3 / 12
   6 files over 700  ·  1 in progress  ·  checked 4 min ago

   NOW
   ●  Split bead_preview_render.py                       715 lines
      Started 08:06  ·  sase-r42  ·  Open in Bob  ↗
      Chosen first because source precedes tests in this band

   RECENT
   ✓  Split cli_detail_sections.py            813 → 341  ·  Review
   ✓  Split run_agent_runner.py               742 → 455  ·  Accepted
   –  No work at 06:00                          17 earlier checks

   Preview next     Pause     Review 1 result     All runs
```

Lead with the sentence Bryan cares about. Put **why now** on the second line of the selected row, with the specific proof and the next possible action. Use text as well as color. Amber belongs to a resolvable hold, red to a broken check or failed verification. Keep stable alignment and keyboard focus when rows refresh. On a phone show the title, state and next action first. Expand for evidence, ownership, costs and history. Use the same strings on the Services job, the standing bead and the Bob task card.

| State | What Bryan sees | First action |
| --- | --- | --- |
| Healthy | No files over 700 · next check 08:20 | Preview |
| Pending sync | Waiting for the note writer · 14 min | Inspect sync |
| Held | Missing screenshot · no agent started | Add screenshot |
| Stale | Already fixed at HEAD · no launch | See change |
| Needs attention | 2 attempts · still 715 lines · this file paused | Inspect attempts |
| Review | 5 verified splits · 1 needs a decision | Review exception |
| Broken | Scanner timed out · last good scan 07:10 | Retry check |

Show a compact history of successes and always surface exceptions. In Bob use ordinary tasks with the usual home, Today link and Agent Card. Group verified returns by standing task and day. **Review 5** opens a checklist with the target, change, tests, evidence and Open diff for each. Accept selected items through Bob's normal accept path with expected-state checks. Exclude edited, partial, unverified and stale rows. Report individual conflicts. Never forge acceptance or make five separate interruptions. The underlying records, Today links and ability to request changes remain intact.

## Decisions and changes to the brief

| Question | Decision | Reason |
| --- | --- | --- |
| Where does the long-lived thing live? | One top-level SASE `task(standing)` per responsibility and project. Human-created and retired. | A new issue kind would change the store and break existing attachment rules. An ordinary bug would enter triage or close after a repair. |
| What goes in Obsidian? | One normal, nonrepeating `#task` per actionable occurrence, in an existing area or open project note. | Areas suit ongoing ownership. Projects have a completion criterion. A permanent checkbox pollutes review. Period notes are the subject, never a task home. |
| Are children nested? | Yes on screen. Store each run as a top-level `task(bob)` with `works_on` and a dependency. | A single nested task violates both the Rust validator and SQL constraints. Redo can give one occurrence several runs. |
| What replaces routines? | Replace self-initiated maintenance launches. Keep scheduled detection and the existing dispatch and admission jobs. | Otherwise enabling the rule would prevent the very job that admits approved work. |
| What is a gate? | Call the executable a **check**. Reserve **gate** for a human decision. | Nonempty stdout could be a warning, debug log or traceback. Only valid, typed findings can request work. |
| What can agents do? | Inspect, preview and request an occurrence. Only an approved request or a previously authorized scheduled check can create one. | Preserves both repos' protections against agents starting agents. |
| Does every check create a task? | No. Every actionable occurrence gets a Bob task. Healthy ticks, holds before creation and repeat observations get counts and reasons. | Retains the requested history without turning the vault into a scheduler log. |
| Should the agent publish? | Keep publication with the existing release trains. Open repair tasks for proven stalls. | A second publisher adds a race at the most expensive point of failure. |

**Glossary copy for SASE — Standing task.** A task bead for a condition its owner wants to keep true. It stays open until a person retires it. A scheduled check or approved request can create an occurrence. Each run works on the standing task and leaves it open. Pausing stops new work.

**Glossary copy for bob-cli — Standing task.** An ongoing responsibility tracked in SASE. Each time it needs work, Bob gets one ordinary task called an occurrence. Its Agent Card shows the run and links back to the standing task. Completing the occurrence never creates another one. Use a recurring task when completing or skipping today's task should create the next one.

**Shared example.** “Every completed week has a summary” is the standing task. “Summarize 2026-W52” is an occurrence. The first draft and a requested rewrite are two runs of that occurrence. Keep “standing bug” and “recurring agent task” as search aliases. Use “Run” in the existing RUNS list. Avoid a bare “occurrence” entry that would collide with Bob's occurrence chains. Publish the two glossary strands with the feature, using each project's memory process and generated instructions.

### Why these boundaries matter

Bob's managed Done, Skip and Stop planner already computes the next dates, moves eligible requirements and open subtasks, and leaves the record behind. The bridge rejects recurring requests in both scan and claim. Bob's accept route refuses recurring tasks too. Adding `repeat` would create two authorities for future work and bypass neither refusal. See bob-cli `docs/recurring-tasks.md`, `src/native/agents/accept.rs:215` and sase-bob `src/bob_sase/{scan.py:436,claim.py:712}`, plus Bob `decisions:bob-owns-recurring-occurrence-spawn`.

The earlier attachment work **sase-25r is closed** in the audited bead read. Its semantics fit. `#for(sase-sb1, keep=true)` selects the named bead's project and means `works_on = {bead_id: "sase-sb1", close: "never"}`. The **standing bead depends on the run**, keeping another run off it. Publish the run first, then attach using its final ID, repairing that second write on resume. The dependency winner across machines proceeds. At admission verify ownership of that very edge. A generic free-bead check now sees the run's own blocker and would deadlock. See SASE `decisions:run-links-to-its-bead`, sase-core `bead/{wire.rs:1612,schema.rs:48,works_on.rs,mutation/create.rs:98,mutation/close_remove.rs:766}` and sase-bob `docs/dispatch.md` under *Working on an existing bead*.

Do **not** implement this as a scheduled call to today's `sase bob add --keep --agent`. Its `add.py:34–167` searches by named bead under a host-local lock, reuses any open matching task including an unarmed draft or one in Review, and generates a random new block ID otherwise. A second file could silently get the first file's review task. An uncertain retry after archival could make a second task. Preserve that command's convenient behavior for ordinary beads. Use an occurrence-aware path for standing ones.

### What I took from dev-30

I reviewed the returned study `research:202612/standing_tasks_for_routine_agents.md` in **dev**, the linked tasks, then checked its key claims against the current code and data. Keep its naming, linked runs, explicit history bounds, single owner, rechecks and independent brakes. Change four things.

1. Keep one Bob task per occurrence, including splits. Separate a run's verified result from Bryan's review. The study's quiet path would remove the trail people need most when unattended changes go wrong.
2. An occurrence can survive a failed attempt. Reuse its task on retry. Reserve a new run ID only for a genuine new attempt.
3. Date templates are useful building blocks. A successful template add proves neither coverage nor completion. A closed task can suppress an add even when its subject still lacks a summary.
4. Replace the suggested two-week production pilot with replay, failure injection, a rehearsed cutover and a tested stop switch. The workload below is already enough to choose the design.

## Evidence that changes the defaults

### The 700-line condition needs a different signal

At SASE `63ce7afed2` I counted tracked `.py` files, then exercised the installed scanner on the configured trees and disposable boundary fixtures. The `just toobig` recipe uses three limits, `1000 850 700` (`Justfile:649–651,1281–1282`). It scans only `src` and `tests`.

| Newline-terminated lines | 699 | 700 | 701 | 850 | 851 | 1,000 | 1,001 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Path in files-only output | no | no | yes | yes | yes | yes | yes |
| Exit code, ordinary and files-only | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

Both live tree scans exited 0. **Six actual findings would be missed by a failure-only trigger.** A separate fixture with 701 logical lines and no trailing newline was absent, while 702 was listed. The job counts newline bytes. Make the measure explicit and test final unterminated lines. For literal line limits, fix the shared scanner and admission predicate together to include the last nonempty unterminated line. Until then report the scanner's metric.

| Tree | Tracked Python files | Over 700 | Over 1,000 | Largest |
| --- | ---: | ---: | ---: | ---: |
| src | 7,309 | 2 | 0 | 715 |
| tests | 8,095 | 4 | 0 | 753 |
| tools | 38 | 13 | 3 | 2,235 |

The literal all-Python target has **19 findings**, over twice as many in tools as in the existing lane. Keep the target. Show tools immediately in a separate review group, require explicit approval for tool changes, and respect vendoring and release ownership. Avoid unattended rewrites of release and installer helpers. Only mark overall coverage green when all included paths pass or have visible, expiring exceptions. If scope is just src and tests, name it that way.

### Can one file per day keep up?

**No.** I replayed first-parent Git changes on 30 New York dates, Nov 28 through the Dec 27 checkout at 22:23 local. For every changed Python path under src and tests I compared old and new blob newline counts with missing blobs counted as zero. Git raw diffs used `--no-renames`, so moving an oversized file can count as a removal and an arrival. Across 8,741 distinct nonzero blobs there were **138 transitions above 700** on 137 paths and 133 transitions back or deletions. Separately, 125 unique `SASE_AGENT` trailer names containing `toobig-` landed commits over those dates. The biggest completion day had 31. These are different observations.

```text
December              15  16  17  18  19  20  21  22  23  24  25  26  27
Crossings              5   6  10  25  17   4  10   5   4   2   1   7   9
Landed split agents    0   0   0   0   0   0   6  31  11  24   9   3   8
Queue at 12/day        0   0   0  13  18  10   8   1   0   0   0   0   0
```

To reproduce, compare first-parent raw diffs from `21bdca56ad` (exclusive) through `63ce7afed2` with merge diffs enabled. The first 17 daily arrival counts before the table are `0 5 0 5 1 0 1 1 4 0 0 0 1 0 12 2 1`. For the separate landed counts, use all reachable commits by committer date and deduplicate matching trailer names.

The surge in crossings came **before** the surge of landed repairs. Model an empty starting queue with `remaining = max(0, previous + crossings − daily capacity)` and no banking of unused capacity.

| Capacity per day | 1 | 4 | 8 | 10 | 12 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Peak remaining at day end | 109 | 56 | 28 | 22 | 18 | 10 |
| Remaining at checkout | 109 | 56 | 6 | 0 | 0 | 0 |

This is a sensitivity test. It assumes one success per slot, ignores independent fixes and within-day timing, and includes changes caused by previous automation. Commit trailers omit failed and no-change runs. No claim about actual cost, service time or guaranteed throughput follows. **Start with 12 attempts per local day, one active, recheck every ten minutes**, plus one daily rollup. This leaves 20% more slots than the smallest clearing capacity shown. Report rising backlog and oldest age. Require an explicit, expiring catch-up budget if the cap is insufficient. Pin the current job’s medium model explicitly, since the configured general Bob default is much larger.

The producer in `bugyi-chops` at `069ce4b`, `src/bugyi_chops/toobig_split.py:432–470,517–561,805–833,967–977` already handles exit 1 with paths, ranks severity then tree then length, and prefers files without two recent proposals. It falls back to **all** files when all have cooled and records proposals before proven starts. Preserve the ordering and final preflight. Tighten the brake so that all cooling means wait. Count attempts at admission, recheck the path and content at the actual worker checkout, and verify the resulting split including newly extracted files, relevant checks and changed scope. Deleting functionality or hiding lines is never a valid split.

### A literal history sweep is a migration

I used native read-only `bob query` to count canonical `YYYY/YYYYMMDD.md` and `YYYY/YYYY-Www.md` paths with a truthy `summary` field, filtering out today and weeks whose Sunday had not yet passed on Dec 27. I used only date keys and presence bits. The query issued ambiguous-link warnings unrelated to these fields.

| Past notes | Files | Populated | Missing | Most recent uninterrupted coverage |
| --- | ---: | ---: | ---: | --- |
| Days | 1,232 | 40 | 1,192 | Nov 17 – Dec 26 |
| ISO weeks | 51 | 25 | 26 | 2026-W27 – W51 |

**Treat the 1,218 missing fields as a backlog estimate.** Bob can recognize legacy summaries and protect edited or reflected content. Those rules can reduce the number of eligible drafts. Check canonical period state before budgeting. Set the initial coverage dates to the start of each continuous streak above. Show earlier gaps as a separate backfill card with exact eligible count, estimated cost from actual comparable runs, date range and a capped approval. If no reliable cost sample exists, show that explicitly. A dated backfill is finite work, separate from the standing promise.

## What to ship for each use case

| Standing task | Check and subject | Result and proof |
| --- | --- | --- |
| Keep Python files within 700 lines | Use the scanner above. Select one eligible file. A path identifies live work, a blob identifies its evidence. | A red-to-green transition for that file with test evidence and a scope check. Other files stay queued. Tools require review. |
| Summarize completed days | Once per local day after the date boundary and sync. Check yesterday first, then bounded uncovered days in the approved range. Key by calendar day. | One private task. Verify the exact day's nonempty summary via Bob. Preserve human edits. |
| Summarize completed weeks | Monday after sync in Bob's calendar. Key by ISO week-year and week. Check closed days for gaps, especially Sunday. | One private task once required inputs are present. Verify the week's summary independently from Review. A protected body produces a hold. |
| Review docs after X commits | Daily per project, default X=100, one explicit target override per project as needed. Show count, base and observed tip. | One occurrence for the interval. Require update and independent polish, checks or an evidenced no-change outcome. Commit the reviewed tip only after success. |
| Restore a stalled release train | Observe daily and on sustained, actionable train failures. Separate SASE and bob-cli responsibilities. | One repair or investigation task per incident. The train alone publishes. Track repair and public confirmation separately. |

### Days and weeks

Use the named templates from `bob-cli-18s`, already present in the inspected checkout and configuration. `day-summary` and `week-review` share Sunday's `day-…` ID. The weekly template includes Sunday plus the review with a “starts after” link. Split out a single-week summary template for this automation, reuse the same dated IDs across manual and scheduled creation, and have **one owner per subject**. The week-review template can still offer the pair when invoked manually. Resolve existing open or archived rows before inserting. A manual task for that ID gets an offer to attach or a visible hold. Never silently arm someone else's draft.

Bob removes wait links to closed template targets. A canceled or failed Sunday task therefore requires a fresh **summary** check even if the link disappeared. Use Bob's `waits_for` verdict where applicable and verify input data separately. Bind dates to the intended subject at detection so a queued Monday operation cannot turn into Tuesday's work. After downtime, enumerate missing eligible subjects oldest first within a visible catch-up allowance, prioritizing the latest due period. Start with at most two day tasks and one week task per day. Surface protected and intentionally skipped subjects without repeated launches.

Keep summaries on a proven private route. The configuration marks the daily task home private. Require private storage for all outputs of this work. Current templates contemplate `bob periods draft`, while the bridge's generic `draft.py` instructs a worker never to edit the vault. Resolve that explicitly. Prefer a private worker returning a structured draft to a trusted Bob writer that applies the normal guarded operation after rechecking the subject and source revision. No new broad write permission, force, direct file edit or commit. Confirm by reading the resulting state before crediting success. Existing nonempty weekly Review content can cause even a summary-only draft to refuse. Hold for review or add a guarded summary-only merge that proves other bytes unchanged. See bob-cli `docs/periods.md` and `src/native/periods/draft.rs:351–402`.

### Documentation

The current athena job checks every three hours, with a 100-commit threshold across five named projects. `sase_job_refresh_docs` already emits update followed by polish. Keep that quality boundary inside one authorized occurrence, using a host-controlled continuation. Both steps must succeed. Preserve the docs-only restrictions in `src/sase/scripts/sase_chop_refresh_docs.py`. A threshold is a signal to inspect, never proof of drift or accuracy. An optional earlier trigger for a changed public CLI contract is more useful than continually lowering X.

Change **since last launch** to **since last verified review**. Import existing committed checkpoints and reconcile pending work first. Preserve Git's existing `rev-list --count base..tip` semantics. Require a known project, fresh reference and an ancestor base. A missing or rewritten base invites “Review current tree” or “Start counting here” once. Today's `chop_policy_snapshots.py:85–131` deliberately fires for a missing cursor. Never silently inherit that on migration.

Example with X=100. At 103 commits reserve interval A→B. Another 18 land before return. Failure or cancellation leaves A and its work visible. Success records B, leaving 18 for the next pass. Freeze B until settlement. Rust `axe_chop/bookkeeping.rs:29–91` stores a pending cursor on observation or acceptance, then consumes it on success. Another observation could replace it, and Python `chop_policy_checkpoint.py` can settle every pending entry of a job. Bind settlement to occurrence, target, expected base and frozen tip with a compare-and-set. Writing a Bob row must never send the scheduler's action-success event.

### Releases

I checked `sase-261` and its earlier nightly-agent study, and `sase-264`, which was still in progress at the audited read. The checked-in SASE steward already ticks every 15 minutes, has separate merge authority, typed blockers, and a daily UTC release-merge limit. A blocked tick can exit **zero**. The release train qualifies the exact candidate, exercises it, resumes partial uploads and confirms PyPI file digests. bob-cli has two daily slots at 08:17 and 10:47 UTC with a normal one-version-per-New-York-day guard and full CI on the exact SHA.

**Keep daily trains.** After the steward's own retries or both Bob slots, require fresh evidence of an eligible unpublished candidate and a persistent repairable failure. Key on repository, candidate or release line, and normalized blocker. Repeated observations and rerun IDs update one incident. Check for existing CI work and the steward's own escalation first. Launch a bounded fix for a reproducible code or test failure only with the appropriate approval. Vetoes, permissions, registry conflicts, ambiguous trains and partial uploads go to the human or existing recovery path. Ordinary waiting, no changes or a disabled merge switch spend zero agents. A failed observer produces a diagnostic.

A repaired test can be green while publication is pending. Show **Fixed · awaiting release**. Only show **Published** with exact version, tested commit, workflow URL and registry evidence, including matching sealed digests for SASE. No release credentials, tag writes, branch manipulation, bypass flags or changes to merge authority for this worker. Finish aligning with `sase-264` before enabling its monitor. I checked source contracts. Live merge authority, current failures and actual publication on PyPI and crates.io remain unverified.

Two worthwhile additions are a broken-doc-link repair with an exact URL and rerun proof, and a weekly **review** of unused-feature candidates with usage evidence and a human choice. Reject the deletion quota. It rewards removing useful features and has no healthy stopping state. Preserve `ci_watch` as a signal source and deduplicate any future CI repair responsibility against existing issues. Keep the team's bug taxonomy out of scope. A stable project identity plus an owner is sufficient today.

## How to implement it safely

### One ordinary path from finding to result

```text
   schedule ── check ────┐
   agent ── approval ────┼── reserve occurrence ── Bob writes one task
   human ── preview ─────┘                           │
                                            #agent + #for(…, keep=true)
                                                     │
            standing task ◄──── works_on ─────── Bob run bead
                  │                                  │
                  └────── blocked by that run ───────┘
                                                     │
                    existing gate or grant ── worker ── return
                                                     │
                             verify subject ─────────┴── Bryan reviews
```

**Ownership.** Put the durable sentence, size, project, owner, policy ID and audited pause/retire state on the standing bead. Put executable choices, cadence, destinations, allowed template revisions, typed inputs, verifier, cost limits and authorization in trusted configuration. Treat the schedule as the existing job's property. Show its effective value on the bead. Keep executable strings out of bead fields, vault prose, check output and approvals. No separate editable copy of the promise in Bob. A template edits future work only.

**Registration.** Add a reserved, non-agent-creatable standing task type with the existing type catalog. Require explicit provisioning, including size and a reason. The normal open/closed states suffice. Paused is a policy state. Enforce in Rust that the standing bead cannot become a run, enter ordinary work, claim, triage, stale cleanup, grants, snooze or delegated auto-close. A corroboration may append evidence but cannot promote or reopen it. Reject `when_done` links to a standing target on write and defend against them at close. A plain `#for` needs a clear correction to `keep=true`. Only a person may retire or deliberately reopen. Read legacy rows unchanged. A catalog flag alone cannot enforce these rules. See `bead/mutation/plus_one_snooze.rs:136–150` and `src/sase/task_types/_builtin.py`.

**Enforcement scope.** Require a standing identity whenever a scheduled job originates independent maintenance work. Reject a raw launch batch from such a job before proposal planning, including on recovery or a forced job invocation. Preserve existing explicitly authorized user jobs during migration behind the project's sunset process. Keep normal interactive launches, user-tag dispatch, approved admission, epic continuation, and Patch-owned mentors and fix-hook work on their present paths. Record originating context across continuations and retries. The personal config has two clear migration targets, `toobig_split` and `refresh_docs`. It would be incorrect to assume those are the scheduler's only routes to agents. See `src/sase/default_config.yml:1397–1429` and `docs/reference/work-units/bead-approved-launch.md`. Policy checks on a result file alone cannot sandbox arbitrary scripts. Run only approved executables, restrict their capabilities and enforce origin on the supported host launch APIs.

### Check contract

Reuse the job runner, configured timeouts, targets, dry run, result file, report and evidence controls. Add a versioned result variant for standing jobs. The current v1 Rust `ChopResultDocumentWire` denies unknown fields. This **proposed** v2 example would be rejected today.

```json
{
  "schema_version": 2,
  "status": "ok",
  "findings": [{
    "subject": "src/sase/ace/tui/modals/bead_preview_render.py",
    "observed": {"lines": 715, "limit": 700},
    "evidence": ["scan.json"]
  }]
}
```

For example, the owner binds the existing job instance to a configuration entry like this. This is proposed configuration. An owner review pins the local template and allowed check versions when activating it. This example inherits the separately approved global spending limit.

```yaml
standing:
  split-python:
    bead: sase-sb1
    job: "run_every/toobig_split[sase]"
    owner: athena
    template: split-python-file
    verify: split-file-result
    zone: America/New_York
    max_active: 1
    attempts_per_day: 12
    attempts_per_subject_24h: 2
    model: "@medium"
    authorization: scheduled
```

The runner adds the policy and project from the job binding and verifies the source revision, file digest and evidence. No finding can select a command, note, project, agent, model or recipe. Use a pinned executable with argv, a minimal environment, read-only inputs and bounded output. Suggested defaults are 60 seconds, 64 KiB of JSON, 100 candidate rows and one selected occurrence per tick. Fail the whole result on unknown fields, mixed launches, duplicate keys, oversized data, invalid types, noncanonical paths or escaping symlinks. Treat all displayed data as literal, including Markdown and macro-like file names. The runner validates the complete result before any writes.

| Observation | Effect |
| --- | --- |
| Exit 0, valid `no_op` with no findings, or valid empty `ok` | Clean check. Show when last checked. |
| Exit 0, valid nonempty `ok` | Rank, deduplicate, reserve within budget, then recheck before launch. |
| Timeout, nonzero exit, `check_error`, missing or malformed document | Broken check. Preserve last good state. No task, launch or cursor change. Back off and notify once. |
| Changed subject, old template or missing authority | Hold for a fresh decision, or mark stale if the condition is already satisfied. |

For the oversize adapter only, normalize a successful scanner listing with hard-limit exit 1 and verified paths into a valid finding result. An empty exit 1 is an error. The outer result contract stays strict. Store routine logs and no-op counters with bounded retention. Keep compact durable occurrence IDs, evidence references and outcomes for dedupe after job history rotates.

### Identity, retries and human control

Use **three separate identities**. A tick has a scheduled instant. An occurrence has a stable business key. A run has the existing dispatch generation and bead ID. Do not key by time of execution, mutable title, model, schedule revision or template version.

| Subject | Occurrence identity below the project and standing bead | What can change without making another task |
| --- | --- | --- |
| Day or week | Canonical period ID | Check time, template revision or a manual chip use |
| File | Normalized path and a durable episode number opened on first failure | Line count, content or source SHA while unresolved. A verified recovery followed by a regression opens a new episode. |
| Docs | Prior cursor plus frozen review tip, one outstanding range | Later HEAD commits wait for the next range |
| Release | Candidate or release line plus the unresolved failure identity | Workflow reruns and additional observations |

Persist the first intent and a unique key **before** crossing into Bob. Use an owner-local transactional journal in the existing bridge with a unique constraint, stable opaque operation ID, sanitized input digest, template revision, budget reservation, Bob identity, dispatch generation, final run ID and verified outcome. Use a separate immutable request ID per approval. The same request with different parameters is a conflict. Fresh evidence for an existing subject goes through explicit reconciliation. Salt or hide private identifiers from public surfaces. Carry an opaque occurrence ID on the run and in Bob's managed metadata so history can be rebuilt. Never make a local ledger the only proof of attachment.

1. **Reserve.** Serialize one active attempt per standing bead from reservation through verification. One named owner from `agents.machines` checks and dispatches, with no automatic takeover. On transfer, fence the old writer, drain or reconcile pending operations, sync and verify the new owner. If ownership is uncertain, stop. A host file lock and eventual Git publication alone cannot prevent two Bob writes.
2. **Materialize.** Add an idempotent Bob operation, backed by the same capture and template planners. Store the key-to-task receipt and task under Bob's normal guarded write protocol, with deterministic block ID for recovery. Resolve open, queued, moved, archived and canceled identities and record tombstones. Do not resurrect a removed task. A similarly named task or conflicting ID needs a decision. Use an exact named template and revision. Bind typed subjects as literal data after parsing, never as raw substitution into capture or the SASE fence. One configured, direct SASE block names the standing bead.
3. **Respect the writer.** On servers extend Bob's note queue with a versioned insertion operation. It lacks this operation today. Let the enrolled writer check the trusted template revision and current note, apply through Bob and acknowledge. Pending rows count for dedupe. Require an acknowledged task before admission, even when a projected queue entry is visible. A sleeping writer can delay overnight work. Expose that delay and alert once on stale sync. No timeout fallback to editing a note. The dispatch owner, note writer and worker are distinct roles. Reuse Today linking and never re-add a link Bryan removed.
4. **Attach and admit.** Reuse normal Bob intake, mirror, privacy checks, claim, dependency arbitration, grant or human launch gate, and host proof. Validate the occurrence's authorization at intake and at final submission, including grant resume, re-tag, manual claim and redo. Bind the owner, destination, template and exact block digest, subject evidence and required attachments. Invalidate changed approvals. A `#for` link proves association only. A pasted tag or a forged ID conveys no standing authority. Preserve mandatory confirmation for risky blocks. Recheck the predicate immediately before work. If the item vanished, record “already satisfied” and withdraw unused authority. Never synthesize a successful worker return.
5. **Finish.** Record the real run's return and close normally. Credit success only on a done return, completed host finalization and item-specific proof, with an explicit human review option for judgment calls. Preserve the run outcome if a verifier disagrees and expose the discrepancy. An unresolved attempt or unproven launch holds its slot. A verified run can release it while its Bob task is in Review. A redo keeps the occurrence, obtains fresh approval where needed and waits for the standing slot. No change to an ordinary bead's behavior.
6. **Recover.** Retry the same operation after a lost reply. Query the Bob receipt before insert, the final published bead before dependency repair and the host reservation before submit. Unknown launch stays held. A failed or partial attempt requires a settled prior run and the normal redo path. At most two attempts per subject per 24 hours, with backoff, then quarantine that subject and show one action. Allow unrelated files to proceed once the failed run is settled. Trip the whole responsibility on repeated systemic errors. A human cancellation suppresses that subject until it is explicitly restored or a verified new episode begins. Preserve a durable rejection even across a config reload.

**Pause** prevents new grants and submissions, including staged work, while running work finishes. **Retire** drains, then closes without reactivation. **Cancel active work** is a separate explicit action using the existing human cancellation path, including `--keep-agents` semantics. Resume recomputes current facts. Never replay a backlog of every missed tick. Use an IANA zone and a local date or ISO week as the calendar slot. Run once at the first valid time after a spring gap and once in a repeated autumn hour. Keep a single pending rescan while busy. Record intended time separately from actual start.

These choices follow the duplicate and missed-trigger warnings in [Kubernetes CronJob limitations](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/#job-creation), the distinction between schedule pause, overlap and catch-up in [Temporal schedules](https://docs.temporal.io/schedule#policies), and explicit request identity with parameter mismatch rejection in [AWS's retry guidance](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). No new scheduling service is needed.

## An agent interface that asks once

Mount `sase standing` alongside `sase bob` via `sase_commands` in sase-bob. The policy and store remain in core. Keep `sase bead read` and the existing RUNS view useful without the plugin. These are **proposed examples**, with fictional IDs. Bare `sase standing` lists responsibilities.

```text
$ sase standing preview sase-sb1 -s src/sase/ace/tui/modals/bead_preview_render.py
  Split bead_preview_render.py                         715 → ≤700
  sase · public bead · @medium · 1 run · 9 attempts left today
  Would add 1 task in sase  ·  scan verified  ·  no attachments
  Next   sase standing request sase-sb1 -p pv_29b -r "Also fixes the review overflow"

$ sase standing request sase-sb1 -p pv_29b -r "Also fixes the review overflow"
  Awaiting approval · open decision g_43 · nothing launched
```

| Command | Contract |
| --- | --- |
| `list`, `show ID`, `history ID` | State, owner, last good observation, next check, held reason, verification, review and budget. Default to active and latest 20 with pagination. |
| `preview ID -s SUBJECT` | No workflow mutations. Evaluate against current evidence. Return a short-lived preview token or an existing task and reason. Include the exact audience, request, model, limits and proposed effects. |
| `request ID -p TOKEN -r REASON` | Agent-safe. Coalesce identical pending requests. The host stages one durable decision, then the requesting turn completes normally. Decline or expiry leaves no Bob task, grant or cursor advance. |
| `new`, `pause`, `resume`, `retire` | Human controls. Preview effective configuration, active work and pending consequences. Drain before ownership changes. |

Support `-f json` on every command, stable reason codes and a versioned response with action, policy revision, occurrence, locator, bead, gate ID when applicable, next action and retryability. Represent healthy, existing, proposed and held as distinct successful evaluations. Reserve exit 1 for operational failure and 2 for invalid or forbidden requests. Provide short and long option names, shell completion and unclipped plain text. Show human project names. Keep keys machine-readable.

**Decision card** — “Create and request one split?” Include the rendered task, check evidence, cost ceiling, public/private destination, required files and config digest. Offer **Create & request**, **Save draft** or **Decline**. A draft is inert. A rejected request stays settled until someone explicitly asks to reconsider. If an equivalent operation exists, open it. Approval authorizes only this occurrence. Scheduled work needs an explicit bounded standing authorization at activation, including allowed subject and template. No general `--yes` or raw agent-supplied commands.

Use a host-owned handler that accepts only the stored approval ID, validates the selected branch, expiry, revision and unused operation, then invokes the same writer. Do not run agent-provided shell text, remove agent identity or relax `agent_forbidden`. A changed audience, task, template, evidence or amount requires review again. Carry approval proof into the normal grant path when supported. If local authority requires a separate Launch gate, show that fact before approval. A feature switch by itself cannot grant authority. Follow `decisions:handoffs-end-through-host-completion` and `decisions:host-owned-completion`.

### Required inputs

Separate **evidence the check already has** from **files only a person can supply**. The former should arrive automatically as typed facts and verified references. None of the four original checks needs Bryan to upload a file. A credible first use for a required human attachment is “Investigate each reported visual regression” with one current screenshot, and a second is “Reconcile the monthly statement” with one private PDF.

Declare role, allowed kind, count, byte cap and audience in the trusted template. Display the missing role under the task as “Screenshot required · Add image”. Use Bob's ordinary embed UI and an explicit role binding to the chosen attachment. Do not turn free-form bullet text into a validator. Bob requirements are met with their owner, so a checkbox cannot certify that bytes exist.

For a missing required file, save one unarmed draft with a clear next gesture. Completing inputs can arm it only under a still-valid explicit authorization. Enforce the same predicate on manual tagging, claim, redo, approval and admission. Use `snapshot.attachments[]`, targeted `--attachment-index` with `--expect`, type, digest, length and destination checks. A placeholder, inaccessible URL, stale index, duplicate bytes for two distinct slots or unreadable store cannot satisfy it. A changed file invalidates the preview. Do not upload before eligibility and exposure checks pass. Avoid names, paths, bytes and private text in logs and public evidence. See sase-bob `docs/bob-contracts.md` under *Guarded attachment reads* and Bob `decisions:task-reqs-are-met-with-their-task`.

## Evidence required for a safe launch

A complete cutover is justified once the following tests pass. These are release criteria for the feature, distinct from the scanner experiments and history analysis performed here.

| Rehearsal | Required observation |
| --- | --- |
| Replay recorded inputs and the same window twice in isolated stores | Every eligible subject reconciles to one occurrence. Zero duplicate inserts or launches. All old/new differences classified, including queued and cooling items. |
| Two checkers, a chip press, an approval and a retry race | One operation wins. A duplicate returns the same locator. Changed parameters are refused. No second active run. |
| Kill after reserve, queue append, note apply, run publish, dependency, claim, grant, submit, return and verification | Each restart converges or shows a named hold. Never repeat an uncertain submit or advance a failed cursor. Include a renumbered bead, stale store and dead owner. |
| Missed dates, DST twice, ISO week 53, Sunday canceled, changed archive and protected Review | Correct dates, no rewrites, no false weekly success, no unbounded catch-up. |
| Synthetic malicious title, path, JSON, macro text, expired approval, swapped file, changed public route | No expanded instruction, exposure, direct launch or unresolved attachment accepted. Test both gate and approved modes, re-tag and claim. |
| Lost sync, pause after approval, changed recipe, cancel during execution | Holds visible and actionable. No automatic failover or fresh submits after pause. Human cancellation saves work through the existing mechanism. |
| Active prior run, 10,000 historical runs and a second project with different X | Bounded list and detail queries, independent budgets and cursors. First page loads only its rows and active exceptions. No dashboard polling of history. |
| Recorded release failure, veto, pending retry, partial publish, confirmed release | One actionable repair at most. Zero publishing side effects. Only confirmed evidence earns Published. |

Capture test fixtures and before/after counts, a redacted occurrence trace through the real binaries with a fake worker, screenshots of waiting/error/success and compact layouts, and a successful stop-and-restart drill. Include a disposable Bob store, local remotes, delayed sync and simulated registries. Require zero production task creation, launches and publication during rehearsal. Run a read-only comparison against configured jobs. No need to trial real agents for two weeks.

**Cutover.** Ship readers and enforcement before writers. Upgrade all dispatch machines and the enrolled Bob writer, verify capabilities in doctor, deploy compatible Rust bindings and advance `sase-core-revision.txt`. Check task type snapshots and plugin requirements. Keep the legacy scheduled producer reachable only via the temporary sunset path required by SASE. Freeze originators, drain or explicitly reconcile active batches and pending checkpoints, seed coverage, budgets and cooldowns, then switch each source exactly once. Require one owner and one active producer per responsibility. An incompatible machine must refuse new work.

**Rollback.** Pause creation and admission, revoke unused grants, quarantine unknown submissions, keep harvesting active workers and retain all tasks and evidence. Reconcile the old cursor and exclude outstanding subjects before re-enabling a legacy producer. A ledger downgrade is unsafe. Leave upgraded readers in place. Remove the temporary path after the compatibility window. Measure time since last successful check, oldest waiting item, cap hits, unreviewed verified results, repeat failures, duplicate suppression, verified fixes per attempt and actual spend. Notify on changes requiring action. The configured host-wide daily and unreviewed limits are both 1,000,000, so add separate hard standing-work caps, including a total cost ceiling and per-run model/fan-out limits. A standing authorization with no effective bound should fail validation.

## Implementation map and evidence trail

All paths below are repository-relative. Revisions identify what was inspected. Product proposals above are intentionally distinguished from today's interfaces.

| Checkout | Where to start |
| --- | --- |
| SASE `63ce7afed2` | `src/sase/axe/{_config_targets,chop_policy_snapshots,chop_policy_checkpoint,chop_proposal_planning}.py` for targets, observation and dispatch. `src/sase/bead/{approved_launch,run_presentation,_cli_detail_sections_runs}.py` for admission and bounded history. `docs/contribute/release-train.md` and `.github/workflows/{release-steward,release}.yml` for the release boundary. |
| sase-core `1b483da5d7` | Under `crates/sase_core/src`, extend `bead` guards, `axe_chop/{wire,bookkeeping}.rs` and shared admission decisions. Register and test PyO3 round trips under `crates/sase_core_py`. Keep deterministic policy here per `decisions:rust-core-required`. |
| sase-bob `b5159cd` | `src/bob_sase/{add,for_bead,scan,claim,draft,task_types,harvest}.py` and `docs/{commands,dispatch,bob-contracts}.md`. Own approval adaptation, external operations and recovery in the existing bridge. See `decisions:plugin-commands`. |
| bob-cli `297bc9e3e` | `src/native/task_templates/{add,dates,lookup}.rs`, `note_queue/operation.rs`, `agents/{requests,accept}.rs` and `periods/draft.rs` under the same native root. Bob owns vault semantics, task identity, eligibility and writes. Keep UI clients thin. |
| chezmoi `d06a8c2c` | `home/dot_config/sase/{sase,sase_athena}.yml` and `home/dot_config/bob/config.yml` for effective targets, limits, routes and templates. Confirm effective deployment separately. |
| bugyi-chops `069ce4b` | `src/bugyi_chops/toobig_split.py` and `tests/test_toobig_split.py` for extraction of the side-effect-free finding and recheck functions. |

Other governing records are SASE `decisions:live-bead-not-snapshot`, `decisions:canceled-bead-stops-agents` and `decisions:ci-two-speed-split`. Bob's `decisions:task-chips-name-a-template`, `decisions:machine-owns-agent-request`, `decisions:servers-queue-note-writes`, `decisions:agent-tasks-land-in-today`, `decisions:agents-wait-on-their-tag`, `decisions:task-text-stays-live-on-its-bead` and `decisions:bob-cli-releases-ride-a-daily-train` govern the other side. Freeze the approved automation inputs while preserving live human edits to a running task under these rules.

## Recommended solution

**Ship standing tasks with linked Bob occurrences and verified runs.** Keep routines as the clock. A typed check finds work, Bob records it once, the existing bridge launches it under bounded authority, and evidence explains what actually happened. Make pause, failure recovery and grouped review part of launch. Migrate file splits and docs with their existing safeguards, cover recent days and weeks privately, and give release agents only the repairs the trains cannot perform. Leave historical backfill, high-risk tool rewrites and destructive cleanup as deliberate human choices.
