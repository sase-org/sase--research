# Athena overnight notifications: confirmed causes and issues worth addressing

Independent research by **cdx**, 2026-11-29. No reports, transcripts, summaries, or findings from the other researchers in this swarm were consulted.

**The overnight notification burst was primarily one persistent cleanup failure.** All 13 overnight AXE error digests identify `housekeeping/artifact_run_prune`, with `protection_unavailable` because Roost's bead and plan protection sources are unavailable. Athena's auto-connect log supplies the underlying explanation: it cannot find the GitHub repository `bbugyi200/roost--plans`. This prevents connection of the managed Roost project's sidecars. Cleanup correctly refuses to delete anything without complete reference protection, but the same condition produces a new priority digest approximately every hour.

The Telegram warning recovered after 35 seconds. The Mac expiry acceptance completed successfully. Several older test and stranded-work notifications have also been resolved. The broader notification backlog does contain legitimate product defects and maintenance debt, distinguished below from the overnight cause.

**Scope and evidence.** I fetched 1,000 Athena notification rows, including dismissed notifications, using `sase notify list -j -l 1000 --all`. The oldest returned row was November 19. “Last night” is interpreted in Athena's own timezone as **2026-11-28 18:00 through 2026-11-29 07:24 EST** (23:00–12:24 UTC). The main collection began around 07:24; additional live checks followed. I also inspected the preceding November 28 daytime records, relevant older notification updates, and current task state. This is an evidence-backed triage, not a claim to have reproduced every historical bug.

| Overnight category | Rows | Interpretation |
| --- | ---: | --- |
| AXE error digests | 13 | One recurring artifact-run protection failure |
| Telegram | 1 | One timeout, subsequently recovered |
| Agent completions | 3 | Expected completion events |
| Questions | 3 | Supervised Mac acceptance coordination |
| Plan, epic review, epic launch | 3 | Expected workflow events |
| **Total** | **23** | 13 persistent-error notices, one transient, nine workflow notices |

All 13 overnight digests were marked read and remained undismissed in the captured projection. None of the 23 rows were silent or muted. The preceding daytime window contained another 81 notifications, including 18 AXE digests, task triage, mirrored remote attention, and workflow events. I read all **31 AXE digest attachments** in the combined November 28–29 window: 31 occurrences of the pruning failure and one additional, recovered publication incident. Counting local task triage and its Apollo remote-attention mirror as separate bugs would overstate the issue count.

**1. Roost's incomplete SASE setup blocks artifact-run reclamation across Athena.**

The representative 06:59 digest, notification `a6110b3f-f06b-496a-83a5-7f6dbf7d7e2f`, points to:

`/home/bryan/.sase/axe/error_digests/digest_20261129_065952_c555fae6.txt`

Its underlying run is `20261129T055925_985433`, with source log:

`/home/bryan/.sase/axe/lumberjacks/housekeeping/chops/artifact_run_prune/runs/20261129T055925_985433.log`

The report says `candidates=25862 selected=0 protected=25862 unavailable=2 freed_bytes=0`, names `roost:beads` and `roost:plans` as “sidecars not connected on this machine,” and blocks expired run-trash purge as well. The process exit code is 0, but its structured result is `check_error`; that is an intentional result contract, not proof the warning is spurious. The same two sources appear in every inspected digest. A standing prune-preview notification, `dffc5bb1-8327-41f7-9721-2743bb233be5`, dates this episode to at least November 27 at 14:58 EST.

Independent checks establish the causal chain:

- `sase project show roost --json` on Athena reports Roost enabled and launchable, with no active claims and no project warnings.
- `sase repo list --all --json` reports the primary checkout present, but the Roost plans and beads sidecar paths absent. The inventory itself reports no issues.
- The separately opened Roost checkout at `a503a83` has `is_sase_managed: true` in `sase/sase.yml`.
- Athena's `sidecar_auto_sync` run `20261129T072236_138502` reports: “GitHub sidecar repository bbugyi200/roost--plans does not exist,” and recommends the supported `sase repo init` flow. It reports `connect_failed=1` while its overall structured status remains `ok`.
- `/home/bryan/.sase/axe/lumberjacks/sidecar_sync/sidecar_auto_sync_schedule.json` records **84 failed connection attempts** for `gh_bbugyi200__roost:__connect__`, with the next attempt at 12:52:37 UTC in the observed snapshot.

The absent remote plans repository is the connect job's direct finding. I did not independently query GitHub permissions, and I have not established that the beads remote is also absent: both *local protection sources* are missing, while the reported connect failure names only the plans remote.

The implementation matches this diagnosis. The [protection collector](https://github.com/sase-org/sase/blob/6adfed2156bb34348398cc726c8ef7b6a6f86eb2/src/sase/core/agent_artifact_run_protection.py#L142) requires plans and beads for applicable projects; the [unmanaged-project exemption](https://github.com/sase-org/sase/blob/6adfed2156bb34348398cc726c8ef7b6a6f86eb2/src/sase/sdd/store.py#L163) requires definitive unmanaged status. The [auto-connect implementation](https://github.com/sase-org/sase/blob/6adfed2156bb34348398cc726c8ef7b6a6f86eb2/src/sase/_sidecar_auto_connect.py#L112) connects existing sidecars and does not create missing remote repositories. The [trash purge](https://github.com/sase-org/sase/blob/6adfed2156bb34348398cc726c8ef7b6a6f86eb2/src/sase/core/agent_artifact_run_trash_ops.py#L139) explicitly refuses incomplete protection coverage. Athena's installed host version is `0.19.0+418.g6adfed215`, matching the SASE source commit inspected here.

**Recommended resolution:** complete Roost's intended managed-project setup through the supported repository initialization flow, including verification of remote existence/access and local connection of every required role. If the project was registered unintentionally, correct its lifecycle deliberately. Preserve the protection checks: blindly excluding the missing source or deleting old directories would bypass reference protection. After repair, the read-only `sase artifact prune-runs --json` should report no unavailable sources; then verify the next scheduled cleanup and digest interval. There is no reason to assume 25,862 directories will become reclaimable: that is the scanned candidate count, not a measured deletable backlog.

This is operationally important but not an observed disk emergency. `df -h` showed Athena's root filesystem at 75% used with about 225 GiB available, and `/tmp` at 27%. The historical task `sase-1tz.4.1.12` verified pruning unblocked on November 20; these November 27–29 observations show a later Roost setup problem, not proof that the earlier verification was false.

**2. Persistent errors still create repeated priority digests after the standing preview is dismissed.**

The original prune-preview row had 15 “Still paused” updates and was dismissed. The overnight digests are separate rows with distinct `axe-error-digest:<interval-id>` keys. The [digest key](https://github.com/sase-org/sase/blob/6adfed2156bb34348398cc726c8ef7b6a6f86eb2/src/sase/axe/error_digest.py#L34) deduplicates an interval, while the [hourly job](https://github.com/sase-org/sase/blob/6adfed2156bb34348398cc726c8ef7b6a6f86eb2/src/sase/scripts/sase_chop_error_digest.py#L25) emits each rotated interval. The [prune job](https://github.com/sase-org/sase/blob/6adfed2156bb34348398cc726c8ef7b6a6f86eb2/src/sase/scripts/sase_chop_artifact_run_prune.py#L122) returns `check_error` on every blocked pass.

This explains the volume without a duplicate-delivery bug: one unresolved condition crosses two notification mechanisms. The user-facing digest summary also omits the project and concrete connection failure, forcing the reader into attachments and then a different job's log. The auto-connect job intentionally only counts failures, relying on retention to raise the problem; its comment states that division of responsibility.

**Recommended improvement:** retain accurate per-interval counters and diagnostic logs, but deliver persistent identical conditions through one standing incident with an explicit reminder policy and a recovery update. Include the affected project, missing source, latest connect failure, and supported repair route. New causes and material changes should still notify. This should be a deliberate delivery-policy change, not blanket muting of AXE errors. Shared incident/dedup semantics belong behind the Rust core boundary; Python can retain filesystem and notification adapter work.

**3. Current issues surfaced by the preceding day's task notifications.**

These are real candidates for work, but they did not generate the 13 overnight pruning digests. Evidence below comes from audited task reads and their recorded reproduction/verification history; I did not rerun their test suites or alter the vault.

| Issue | Evidence and current disposition | Useful next work |
| --- | --- | --- |
| [bob-cli-rt: REOPEN LOG moves into Notes](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-rt/README.md) | Ready. The Rust child classifier excludes Gmail's managed REOPEN LOG. First-requirement operations and tidy treat it as authored text; merge and split paths also mishandle it. Independent November 28 corroboration identifies the split marker list too. Notification `c30b1a77-bebd-48dd-a59f-01334c36ffbd`, 12:42 EST. | Recognize it consistently in Rust, plugin layout/requirement counterparts, capture, merge, and split; preserve direct-child history and recovery deduplication. Verify with scratch fixtures. This affects stored note structure, so it ranks above cosmetic defects. |
| [bob-cli-qs: missing Today marks in Reading view](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-qs/README.md) | Ready. Real Obsidian evidence has seven stamped Reading rows but zero visible Today tomatoes; Live Preview works. Reproduced on an earlier bundle too. Root cause remains unlocalized. Notification `7168178d-b6e3-4854-ab83-aba3519fe601`, November 28 09:53 EST. | Trace desired-mark computation and insertion/refresh in real Reading DOM. Retain real-Obsidian acceptance coverage; mocked-DOM unit success is insufficient. |
| [sase-1w0: Services j/k exceeds 16 ms p95](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1w0/README.md) | Ready. Correctly scoped benchmark windows measured next-direction p95 at 34.31 and 38.63 ms; clean base measured 35.60 ms. Notification `e25cc965-087b-445e-a59a-6b55cb1ae3fa`, November 28 08:30 EST. | Profile the measured Services key-to-paint path and establish host-load calibration. The old sample-mixing defect is fixed; do not reopen it or simply relax the budget. |
| [bob-cli-3w: CPU-clock seam test flakes](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-3w/README.md) | Ready again. The latest November 28 corroboration is more specific than the old title: `ranker cpu clock charges cpu work, not descheduling` charged 24.09 ms CPU to a 50 ms parked wait and then passed twice alone. The actual 1,000-task ranker gate passed. Notification `7fc57004-b574-45c0-9001-94a40e406c60`, November 28 09:53 EST. | Investigate process-wide CPU accounting when thread CPU accounting is unavailable. The earlier warmup and CPU-clock fixes already landed; repeating the original cold wall-clock fix would miss the current failure. |
| [bob-cli-rq: cabinet test still awaits task reconciliation](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-rq/README.md) | Still ready, but a November 29 06:38 EST note says phase `bob-cli-rz.1` fixed the stale assertion, with 10,502 unit tests passing and 28 perf tests passing. That phase completed at 06:40. | Verify the linked plugin commit landed and reconcile this existing task. Evidence points to resolved code plus stale task state, not a reason to implement the fix again. |
| [bob-cli-rs: documentation has little editing headroom](https://github.com/bobs-org/bob-cli--beads/blob/main/pages/bob-cli-rs/README.md) | Ready maintenance proposal. Recorded at 5,991/6,000 words, with the documentation gate passing. Notification `df903a4f-b358-4fa7-a73b-7edb11b8acd9`, November 28 07:39 EST. | Restructure a cohesive section when convenient, preserving links. This is preventative maintenance, not a current CI failure. |

**4. Publication recovered from the daytime incident, but substantial archival debt remains.**

Notification `657c5c03-1d5b-4781-8bca-e00f8925359e` opened at November 28 09:18:05 EST because session `bbugyi200.athena.1hq` lacked the requested primary revision `af5b3fb1beec` in its published page. Its recorded recovery update cleared it at 09:25:10, about **7 minutes 5 seconds** later. Digest `digest_20261128_093603_97f1086e.txt` also captures that incident. Treat the specific incident as recovered.

A bounded, read-only doctor invocation generated at **2026-11-29T12:28:20Z** inspected `state.agent_publication_outbox`, `state.agent_publication_protection`, and `state.agent_publication_digest`. It reported:

- 3,883 request rows: 3,823 quarantined, 18 retired, 40 settled terminal, and two active; zero standing alerts and zero stalled requests.
- Its summary labels 119 quarantined groups, 17 retired groups, and 1,336 stale requested revisions. These are grouped/classified diagnostic counts, not 1,472 new overnight failures or necessarily disjoint sets of underlying requests.
- Ten enforced content blocks, 52 stale scanner blocks awaiting revalidation, and zero unverified publication records; 16 superseded records retained.
- No hood-snapshot digest drift.

This establishes a historical publication-completeness and repair backlog, not an ongoing flood of active publication failures. Content withheld by scanning is evidence the block is working, not evidence of a secret being published. The safe follow-up is to sample and classify the existing queues, preview the supported stale-revision/planner repairs, revalidate stale scanner decisions under current rules, and sanitize actual blocked sources where warranted. Avoid an indiscriminate retry or deletion sweep. The governing `decisions:agents-sync-publish-only` rules out reviving the removed import mechanism as a repair strategy.

**5. Sidecar synchronization needs targeted diagnosis beyond Roost.**

The same current schedule snapshot contains `failures=1516` for `gh_sase-org__sase:plans` and `failures=82` for `gh_bobs-org__bob-cli:plans`. The [sync job](https://github.com/sase-org/sase/blob/6adfed2156bb34348398cc726c8ef7b6a6f86eb2/src/sase/scripts/sase_chop_sidecar_auto_sync.py#L520) increments this counter when conservative synchronization skips a materialized clone: dirty, detached, diverged, no upstream, remote mismatch, or error. Thus these are persistent skipped-sync states, not proof of 1,516 network outages. The sampled recent logs did not expose the reason for these two roles, so I cannot responsibly prescribe a reset or assert that plan publication is broken.

The existing ready task [sase-1sz](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1sz/README.md) concerns recursive nested plans checkouts. It is a plausible related issue, not an established explanation for these counters. Inspect per-role sync outcomes and ownership/root resolution; make the exact reason visible in diagnostics. Preserve dirty work and the `decisions:machine-link-writes-off-primary` ownership boundary. This is a justified diagnostic follow-up with lower causal confidence than the Roost finding.

**Resolved or non-defect notifications.**

| Event | Evidence supporting exclusion from the immediate repair list |
| --- | --- |
| Telegram timeout | `40dcd2b7-7f67-48b7-bd3b-dc9cc41c3d07`, November 28 18:48:58 EST, has a recovery update at 18:49:33: “recovered after 35s (1 failure).” It is dismissed. One brief recovered timeout does not establish a persistent connectivity defect. |
| Mac expiry retries and one lid-open sample | Question IDs `bbcac0d2-b302-4823-92db-31b37c665db0`, `851e1750-9d60-434d-9c84-ffc531031c8c`, and `ac80b14c-ff7c-448e-b691-00b44411a289` describe coordination and expected sleeping behavior. The response bundle `~/.sase/interaction_requests/question/0e54d646-e684-4123-b1c0-9f7696e7312e/response.json` records the human answer “Yes, briefly” to opening the lid. This explains the reading; there is no basis for filing a sensor glitch. `tailnet-29.5.1.7` closed at 07:12:06 EST with completed expiry evidence and `SleepDisabled = No`. |
| Earlier stranded Tailnet phases | November 28 alerts named `tailnet-29.7` and `.8`. A current `sase agent list -j -p gh_bbugyi200__tailnet` shows `.6` RUNNING, `.7` WAITING for `.6`, `.8` WAITING for `.7`, and the land agent waiting for phases. They are progressing through dependencies; a bulk relaunch is unwarranted. |
| Earlier stranded Bob acceptance | `bob-cli-q5.9.1.6` closed November 28 at 09:04:45 EST after natural-lock/unlock acceptance. |
| SASE sample contamination and stale-lock fixture flake | `sase-199` closed November 28 at 08:21:34 EST after sample-window isolation (`a4bbd29cba`); `sase-1kr` closed at 08:22:04 after deterministic test ownership facts (`53acb952ef` plus remaining caller coverage). Their old notifications are not fresh failures. The newly exposed latency miss is separately tracked as `sase-1w0`. |
| Workflow review, launch, and completion notices | Nothing in the inspected overnight notes establishes a malfunction. |
| Unconfigured `sase_job_tg_inbound` doctor warning | The script exists but is not configured as a scheduler job. Without evidence this deployment expects that job, its mere presence does not prove the receiver is broken. |

**Reproducible evidence index.** All paths in this table are on **Athena**. The notification ID and attached file together distinguish inbox summaries from their detailed evidence. Every listed overnight attachment was read.

| EST timestamp | AXE notification ID | Attachment under `~/.sase/axe/error_digests/` |
| --- | --- | --- |
| 11-28 18:46:53 | `75de497f-7582-450b-834b-ca1223e7484f` | `digest_20261128_184653_24ad6ad4.txt` |
| 11-28 19:47:54 | `64d99365-4b23-4379-8978-70e6d268f95c` | `digest_20261128_194754_84ae7e84.txt` |
| 11-28 20:50:27 | `039ce382-97b6-4236-b618-3fb397038bff` | `digest_20261128_205027_75e79be2.txt` |
| 11-28 21:51:30 | `13d1b81e-b6f6-47e9-9a4f-bc5d79764760` | `digest_20261128_215130_3a5669ac.txt` |
| 11-28 22:52:30 | `6b1052b0-9e8b-47c2-b47e-b70e1c389b5e` | `digest_20261128_225230_de795f9c.txt` |
| 11-28 23:53:34 | `99319132-29e9-4c44-b1ac-1debfa81d8e8` | `digest_20261128_235334_37451a20.txt` |
| 11-29 00:54:36 | `9f898bff-60a1-4ad2-b76c-e80b88ac3597` | `digest_20261129_005436_76931ee9.txt` |
| 11-29 01:55:38 | `99bb9a29-6e00-4237-ad1d-52af88dc07a6` | `digest_20261129_015538_6b428dc4.txt` |
| 11-29 02:56:39 | `72d67c1f-454d-451b-8d30-c73fcc93d6b6` | `digest_20261129_025639_79035aad.txt` |
| 11-29 03:57:40 | `ed2f4650-a36d-4195-a7f2-258300ab80da` | `digest_20261129_035740_9ab120ac.txt` |
| 11-29 04:58:40 | `b8493c4f-f579-4227-aa7e-61bb698c719f` | `digest_20261129_045840_3d1d137e.txt` |
| 11-29 05:59:42 | `7204e9dd-4dda-47b2-b55a-9f1bc5df914d` | `digest_20261129_055942_cc7cba49.txt` |
| 11-29 06:59:52 | `a6110b3f-f06b-496a-83a5-7f6dbf7d7e2f` | `digest_20261129_065952_c555fae6.txt` |

Other direct evidence: `~/.sase/axe/lumberjacks/sidecar_sync/chops/sidecar_auto_sync/runs/20261129T072236_138502.log`; `~/.sase/axe/lumberjacks/sidecar_sync/sidecar_auto_sync_schedule.json`; the two exact recovered notifications inspected with `sase notify show --id … -f json`; project/inventory/version commands; `df -h /home/bryan /tmp`; and audited `sase bead read` calls for the named tasks and acceptance phases. I consulted the decisions roster and the relevant Rust-backend, host-completion, machine-sidecar ownership, and publish-only decisions. No source code, live notification state, project setup, retention policy, or task status was changed. No peer research artifacts were opened. Tests were not rerun for this research-only deliverable.

**Ranked issues to consider addressing**

1. **Finish Roost's SASE sidecar setup on Athena — high confidence, immediate operational priority.** The missing/inaccessible remote plans repository prevents auto-connection and blocks all run reclamation and expired run-trash purge. Verify required remote/local roles, then prove `sources_unavailable` is empty and hourly errors cease. This is the direct cause of the overnight burst.
2. **Make persistent cleanup failures one actionable incident instead of hourly priority notices — high confidence, high attention cost.** Preserve true error counts and recovery visibility, but coalesce repeated delivery across intervals and surface the actual remote/bootstrap failure. This addresses the volume and the difficult diagnosis separately from fixing Roost today.
3. **Fix Gmail REOPEN LOG classification across layout, requirement, merge, and split operations (`bob-cli-rt`) — strong existing evidence.** It moves managed history into authored Notes and undermines direct-child recovery deduplication.
4. **Restore Today marks in real Obsidian Reading view (`bob-cli-qs`) — strong existing evidence.** The feature is visibly absent despite stamped rows and passing mocked-DOM tests.
5. **Resolve the Services j/k latency budget miss (`sase-1w0`) — strong recorded measurements.** Profile the 34–39 ms p95 path against its 16 ms target; distinguish rendering cost from host-load calibration without weakening the benchmark to hide it.
6. **Triage historical publication quarantine, stale revisions, and stale scanner decisions — confirmed backlog, indirect connection to the overnight request.** The specific daytime incident recovered, but thousands of retained publication requests warrant targeted reconciliation for archive completeness. Start with classification and supported repair previews.
7. **Fix the ranker CPU-clock seam test's loaded-run flake (`bob-cli-3w`) — strong recurrence evidence.** Investigate the process-wide CPU fallback; the current failing assertion is the parked-wait seam test, not the original ranker performance assertion.
8. **Identify why SASE and Bob plans synchronization remains backed off — confirmed persistent counters, unresolved cause.** Capture the exact skipped-sync reasons and compare with `sase-1sz`; preserve local work before proposing any repair.
9. **Reconcile `bob-cli-rq` with its reported landed cabinet-test fix — likely bookkeeping cleanup.** Verify the plugin commit and close the existing task if it covers the recorded failure; avoid duplicating completed implementation.
10. **Restore hotkeys-document editing headroom (`bob-cli-rs`) — low urgency maintenance.** The recorded gate passes at 5,991/6,000 words; restructure before the next substantive documentation addition.
