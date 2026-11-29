# Athena's overnight notifications: a half-onboarded `roost` project paging every hour, plus three silent sidecar faults behind it

_Research report · researcher `cld` · 2026-11-29 · evidence collected live on athena (over
Tailscale SSH) between 07:24 and 07:40 EST, with sase source at `master` `6adfed2156` ·
times are EST (UTC−05:00) unless marked Z._

## Bottom line

- **Almost all of last night's noise had one cause.** Between 17:00 on Nov 28 and 08:00
  on Nov 29, athena pushed **26** notifications to Telegram. **14** of them were hourly
  axe error digests (17:45 → 06:59), and every one reported the same single failure:
  `housekeeping/artifact_run_prune` → `protection_unavailable`.
- **Root cause: the new `roost` project was only half onboarded.** It was created on
  Nov 27 at 14:01 through a gated `sase project create --setup` run by a `tailnet` epic
  agent (bead `tailnet-29.2`). That run did the `create_remote`, `checkout`, and
  `manage` steps. It never ran `sase repo init`, so none of the roost sidecars exist on
  GitHub: no `bbugyi200/roost--beads`, `--plans`, `--agents`, `--research`, or
  `--attachments`. Yet `roost` is **enabled** and **sase-managed** on athena.
  Artifact retention requires every enabled, managed project's `beads` and `plans`
  sidecars as protection sources, and it fails closed when one is missing.
- **This has been firing for 40 hours, not just last night.** The first failure was at
  Nov 27 15:02, an hour after roost was created. Every one of the **39** digests since
  then contains it, and **36** contain nothing else.
- **The system already knows the fix but never tells you.** The sidecar connect step
  has failed **84 times**, about once every 30 minutes, and logged the exact remedy each
  time: _"GitHub sidecar repository bbugyi200/roost--plans does not exist; run
  `sase repo init` in /home/bryan/projects/github/bbugyi200/roost to create it."_ That
  text goes only to `~/.sase/axe/logs/lumberjack-sidecar_sync.log`. The digest you
  receive says _"(sidecars not connected on this machine)"_, which points at the wrong
  remedy.
- **This is the third time this month.** `body` had the same gap briefly on Nov 7, and
  `sase-spotify` had it Nov 7–8 (see the Nov 8 swarm report
  `research:202611/athena_error_digest_spotify_sidecar_storm/…__final.md`). The fixes
  since then (`5922991bcf`, connecting never-launched projects; `b0de76422d`, silencing
  unmanaged-project noise) do not cover a managed project whose sidecar repos were never
  created.
- **The digest design multiplies the problem.** Each hourly digest gets a fresh dedup key
  (`axe-error-digest:<interval_id>`), so one unchanged standing condition becomes a
  new priority notification and a Telegram push every hour.
- **Behind the noise, three silent sidecar faults on athena** never reach any
  notification:
  1. The `bob-cli` plans primary checkout has been stuck diverged since Nov 27 15:06.
     The same plan was archived twice, which caused an add/add conflict. The TUI has
     tried and aborted a rebase **467 times**, 169 of them overnight. The checkout is 63
     commits behind origin.
  2. The `sase` plans primary checkout has been skipped as "dirty" **1,516** consecutive
     times, because of one orphaned untracked file from Oct 16.
  3. Roost's gap also quietly blocks `artifact_retention`, `bead_stale_cleanup`
     (`incomplete_inventory`), and `external_issue_mirror[roost]`.
- **Everything else overnight was legitimate or benign.** It was one 35-second Telegram
  network blip that self-recovered, four agent-completion notices, and your own
  interactive roost hardware-test questions and plan/epic approvals after 06:13.

## 1. What was delivered last night

Source: `sase notify list -j -l 400 --all` on athena and
`~/.sase/telegram/outbound_debug.log` (SEND blocks between Nov 28 17:00 and Nov 29 08:00).

| Sender / action | Telegram sends | What it was | Verdict |
| --- | ---: | --- | --- |
| `axe` / `ViewErrorReport` | **14** | Hourly digests 17:45, 18:46, … 05:59, 06:59. Each is "1 error from 1 cause", always `artifact_run_prune protection_unavailable` (roost) | **Real defect plus a notification-design defect** (§2, §3) |
| `user-agent` / `JumpToAgent` | 4 | Agent completions (`bob-cli-rz.1`, `bob-cli-rz.2`, `tailnet-29.5.1.7`, …) | Benign |
| `question` / `UserQuestion` | 3 | 06:13, 06:43, 07:03: supervised closed-lid expiry test for roost (bead `tailnet-29.5.1.7`) | Legitimate. You were awake answering (§6) |
| `plan` / `PlanApproval` | 2 | Plan reviews (e.g. `wait_bead_status_per_key_fingerprint.md`, 07:15) | Legitimate |
| `epic` / `EpicApproval` + `epic-launch` | 2 | `cabinet_count_thresholds.md` approved and launched as epic `bob-cli-rz` | Legitimate |
| `telegram` | 1 | 18:48:58 "Telegram receiver is degraded … TimedOut". A +1 at 18:49:33 says "recovered after 35s (1 failure)" | Benign transient. Minor noise (§5.4) |

The 14 identical digests are the "lot of notifications". Nothing else in the window
repeated.

## 2. Root cause: roost is enabled and managed, but its sidecars were never created

```mermaid
---
title: "Why did one half-onboarded project page you every hour?"
accTitle: "Roost notification causal chain"
accDescr: "A gated project create skipped repo init, so roost has no sidecars; hourly retention fails closed and each hourly digest becomes a new Telegram push, while the precise remedy stays in a log."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  CREATE["`**Gated project create**<br/>Nov 27 14:01, no repo init`"]
  ENABLED["`**roost enabled and managed**<br/>no --beads or --plans repo`"]
  PRUNE["`**Hourly artifact_run_prune**<br/>requires roost:beads and roost:plans`"]
  FAIL["`**Fails closed: check_error**<br/>25,862 runs held, 0 pruned`"]
  DIGEST["`**Hourly error digest**<br/>new dedup key each hour`"]
  PUSH["`**Telegram push**<br/>39 digests, 14 overnight`"]
  CONNECT["`**Sidecar connect step**<br/>84 failures every 30 min`"]
  LOG["`**Lumberjack log only**<br/>says run sase repo init`"]
  CREATE -->|registers| ENABLED
  ENABLED -->|missing sources| PRUNE
  PRUNE ==>|every hour| FAIL
  FAIL -->|recorded in| DIGEST
  DIGEST -->|delivered as| PUSH
  ENABLED -->|retried by| CONNECT
  CONNECT -.->|remedy never reaches digest| LOG
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class CREATE,ENABLED focus
  class PRUNE,FAIL,DIGEST,PUSH risk
  class CONNECT,LOG muted
```

_Figure 1. One skipped `sase repo init` makes retention fail closed every hour. Each
hourly digest becomes a fresh Telegram push (39 digests since Nov 27, 14 of them
overnight), while the one component that knows the remedy writes it only to a log._

### 2.1 The digest content

The latest digest, `athena:~/.sase/axe/error_digests/digest_20261129_065952_c555fae6.txt`,
is identical in substance to every one since Nov 27 15:02:

```text
artifact_run_prune protection source unavailable: roost:beads (sidecars not connected on this machine)
artifact_run_prune protection source unavailable: roost:plans (sidecars not connected on this machine)
artifact_run_prune: candidates=25862 selected=0 empty_shards=14 bytes=0 protected=25862 unavailable=2 … reason=protection_unavailable
Structured job result: check_error · …
```

Every one of the 25,862 run-directory candidates is treated as protected, so nothing is
pruned and the expired-trash purge is blocked too (`blocked=protection_unavailable`). The
chop sets `status = "check_error"` whenever `plan.sources_unavailable` is non-empty
(`src/sase/scripts/sase_chop_artifact_run_prune.py:121-122`). That status feeds the error
store and the hourly digest.

The pattern over November (count of digests that mention `artifact_run_prune`, by day
and missing source):

| Day | Digests | Missing source |
| --- | ---: | --- |
| Nov 7 | 1 + 9 | `body:*`, then `sase-spotify:*` |
| Nov 8 | 1 | `sase-spotify:*` (fixed by `sase init` afterwards) |
| Nov 17–22 | 19 | none: these were `timed out after 300s`. Perf fix `92dc6274e5` (Nov 20) has the job at ~27 s now |
| **Nov 27** | **8** | **`roost:beads`, `roost:plans`** (first at 15:02) |
| **Nov 28** | **24** | **roost** |
| **Nov 29 (to 07:00)** | **7** | **roost** |

### 2.2 How roost got into this state

- **Onboarding journal**
  (`athena:~/.sase/project_onboarding/journals/bbugyi200-roost-1c1a58fd8789.json`):
  `mode: create`, `setup_required: true`, `status: complete`. The steps `create_remote`,
  `checkout`, and `manage` are all `done` between 19:01:16Z and 19:01:22Z. There is no
  init step. The marker commit `07365bd chore: mark repository as SASE-managed` was
  pushed and verified.
- **The creating agent's bead** (`tailnet-29.2`, "Create bbugyi200/roost and its
  scaffold", closed 19:11Z). Its notes record: the scaffold was pushed; `sase memory init`
  was run in roost (`ac15900`); roost was linked into tailnet's `sase.yml`; and
  "**sase repo open roost resolves**" was verified. Nothing mentions `sase repo init` or
  sidecars, and there is no PROPOSED FOLLOW-UP for it. That differs from `sase-spotify`,
  whose agent at least proposed the follow-up.
- **The command never ran the init step.** The CLI/gated create path finishes with
  `message += f"; run `{' '.join(next_argv)}` to initialize"`
  (`src/sase/project_onboarding/_apply_run.py:368-370`). Only the TUI wizard acts on
  `next_argv` (`_start_init_handoff` in
  `src/sase/ace/tui/modals/_new_project_apply_flow.py:265`).
- **GitHub, checked via `gh repo view`:** `bbugyi200/roost` exists and is **PUBLIC**,
  created 19:01:11Z. None of `roost--agents`, `--beads`, `--plans`, `--research`,
  `--sdd`, `--attachments`, or `--attachments-private` exists. Unlike `sase-spotify`,
  there is no stray public `--sdd` store this time.
- **Registration:** on athena, `sase project list` shows
  `roost (gh_bbugyi200__roost) +roost enabled … launchable yes`, with state
  "enabled (defaulted)". It is not registered on apollo, so apollo is unaffected.
- **All roost work has happened through `tailnet` agents.** They opened roost as an
  external project at
  `~/.local/state/sase/workspaces/bbugyi200/tailnet/tailnet_{10,12,13}/sase/repos/external/projects/roost`.
  No roost workspace and no roost-launched agent exists on athena. So the "first launch
  connects sidecars" path never ran for roost, and could not have succeeded anyway.

### 2.3 Why the automatic repair can't fix it, and why you never saw the real message

`sidecar_auto_sync` has a connect step for registered-but-never-connected projects
(`src/sase/_sidecar_auto_connect.py`, added in `5922991bcf`). By design it is
"connect-only … It never creates a remote repository." For roost it raises every time,
and the schedule state
(`athena:~/.sase/axe/lumberjacks/sidecar_sync/sidecar_auto_sync_schedule.json`)
shows `gh_bbugyi200__roost:__connect__ {"failures": 84}`. That is roughly 42 hours at
the 30-minute backoff cap. The log line is precise:

```text
[2026-11-29 07:22:43] [sidecar_sync] [sidecar_auto_sync] Failed to connect SDD
sidecars for roost: GitHub sidecar repository bbugyi200/roost--plans does not
exist; run `sase repo init` in /home/bryan/projects/github/bbugyi200/roost to
create it
```

Three things keep that message from reaching you:

1. **The connect step's failures never fail the job.** They only increment
   `connect_failed` ("Connect failures only count; the retention chop reports the
   coverage gap", `sase_chop_sidecar_auto_sync.py:325`). The job still reports `ok`.
2. **The retention job's label guesses the wrong cause.**
   `unavailable_sidecar_label()` (`src/sase/core/_sidecar_protection_label.py`) appends
   "sidecars not connected on this machine" whenever no store record exists. Its own
   docstring says this "names the first cause" (never launched here). Roost is a
   different case: managed, but the repos were never created. Connecting can't help, so
   the label sends you in the wrong direction.
3. **The digest only carries the retention job's output**, not the sync log.

### 2.4 Side effects on other jobs (all silent)

From the overnight run records under `athena:~/.sase/axe/lumberjacks/*/chops/*/runs/`:

| Job | Overnight result | Cause |
| --- | --- | --- |
| `housekeeping/artifact_retention` | `no_op · protection_unavailable` ×10 | Same roost sources. Logs "retention skipped: protection sources unavailable: roost:beads …, roost:plans …". Artifact-file retention is blocked too, but `no_op` keeps it out of digests |
| `housekeeping/bead_stale_cleanup` | `no_op · incomplete_inventory` ×10 | One project's bead store is missing from the inventory. Almost certainly roost, but the log doesn't name it. 274 stale task beads; the pending cleanup gate is not refreshed while the inventory is incomplete |
| `external_mirror/external_issue_mirror[roost]` | `no_op · no_canonical_bead_store` ×10 | No roost beads store |
| hidden `agents_sync.clone` for roost | 8 non-zero git ops overnight (`tui_git_ops.jsonl`) | Tries to clone the non-existent `--agents` repo |

Disk is **not** under pressure (athena `/` is 74% used with 226 GB free; `disk_pressure`
reports `space_ok`). The blocked retention is a correctness and noise problem, not an
emergency.

## 3. Why one standing failure became 39 notifications

`notify_axe_error_digest()` (`src/sase/notifications/senders.py:151-205`) dedups only by
`digest_dedup_key(interval_id)`. That dedups re-sends of the **same interval**, not the
same cause across intervals. `rotate_error_interval()` starts a new interval every hour,
so a condition that hasn't changed in 40 hours produces a new notification, a new
digest file, and a new Telegram push every hour.

SASE already has the right pattern elsewhere. `agent_publication` opens a standing alert
once ("Agent publication opened for gh_bobs-org__bob-cli: charged_item_error (attempt
1)") and adds a +1 when it clears ("cleared at 2026-11-28T14:25:10Z"). The Telegram
plugin does the same for its degraded state ("Repeats are summarized in the log every
15m"). The error digest has no equivalent memory of which signatures it has already
reported.

## 4. Silent sidecar faults found behind the noise

None of these produced a notification, but each is a real fault on athena that the
investigation exposed.

### 4.1 The `bob-cli` plans primary has been stuck diverged since Nov 27 15:06

- `~/projects/github/bobs-org/bob-cli/sase/repos/plans` is `[ahead 2, behind 63]` of
  `origin/main` (`247ad820`, fetched 06:59:55).
- The two local commits were made at Nov 27 15:06: `8304b5da Archive approved plan
  ctrl_jk_section_map` and `77d28693 Link approved epic plan to its bead:
  ctrl_jk_section_map`. Origin already has `ae6f4cf7 Archive approved plan
  ctrl_jk_section_map` from 15:04:40, which is **the same plan archived a second time,
  84 seconds later**. Origin also has a later fix, `c8c8ae26`.
- The local copy is stale relative to origin: its front-matter says `status: wip` and it
  lacks the PROMPT link, while origin says `status: done`. As far as I can see, the
  local commits hold nothing that origin lacks.
- The TUI's SDD clone sync tries `git rebase @{upstream}` and hits
  `CONFLICT (add/add): Merge conflict in 202611/ctrl_jk_section_map.md`. Then it aborts.
  The reflog shows **467** `rebase (abort)` entries since Nov 27 15:08.
  `~/.sase/logs/tui_git_ops.jsonl` shows **169** overnight `sdd.clone.rebase` failures,
  about every 5 minutes.
- `sidecar_auto_sync` has skipped this role **82** consecutive times (`diverged`) and
  still reports `ok`.
- **Impact:** anything on athena that reads the bob-cli plans **primary** sees a copy
  63 commits old. This includes plan archiving, which is how this started. The retry
  loop never escalates.
- **Two bugs to file:** (a) one approval archived the plan twice, once into a clone
  that pushed and once into the primary; (b) the add/add rebase failure is retried
  forever without parking or a notification.

### 4.2 The `sase` plans primary has been skipped as "dirty" 1,516 consecutive times

- `~/projects/github/sase-org/sase/sase/repos/plans` has one untracked file:
  `202610/closed_bead_launch_attach.plan-decisions.json`, dated Oct 16 13:03 and never
  committed. Its `.md` sibling is tracked.
- `sidecar_auto_sync` treats any local change as `dirty`. Repository health uses
  `status --porcelain=v1 --untracked-files=all`. The schedule state shows
  `gh_sase-org__sase:plans {"failures": 1516}`.
- The checkout happens to be level with origin right now (`435489ddb`), because local
  writers commit and push through it. But automatic refresh of the most-used plans
  sidecar has been off for weeks, silently.

### 4.3 The skip and failure counters never escalate

All three counters (84, 82, 1,516) sit in a JSON state file while the job reports
`status: ok`. A consecutive-failure threshold, for example about one day's worth,
should raise one standing alert per project and role.

## 5. Lower-severity notification-adjacent findings

1. **Transient publication alerts that open and clear within about 10 minutes.** These
   appeared on Nov 26 (`drain_error`, payload restore 30 s timeout), Nov 27 (`lock_busy`
   and tailnet `charged_item_error`), and Nov 28 14:18Z (bob-cli `charged_item_error`:
   "required page exists without the requested primary revision"). All self-cleared,
   and none was overnight. A short grace period before opening would remove them.
2. **Remote-attention and triage gates from Nov 28 (daytime, still unread).** These are
   `bob-cli-rq` (deterministic CI test failure), `bob-cli-rt` (bug), `bob-cli-qs`,
   `bob-cli-rs`, `sase-1w0` (Services j/k 16 ms p95 budget miss on athena), and
   `bob-cli-3w`. `bob-cli-3w` stands out: a perf-assertion flake with **32
   corroborations** since Oct 3. These are real backlog decisions, not noise.
3. **Mixed timestamp zones.** `telegram`, `agent-publication`, and `remote-attention`
   rows store UTC (`+00:00`) while others store local time. Ordering is correct, but
   reading the raw list is confusing: the 18:48 EST Telegram notice displays as
   `23:48`. Cosmetic.
4. **Telegram degraded notice for a 35-second blip** (18:48:58 → recovered 18:49:33).
   It was pushed at 18:49:02, before recovery. A grace window of about a minute would
   have avoided it.
5. **Stray nested sidecar clones (side observation, not a notification).**
   `bob-cli/sase/repos/research/sase/repos/plans` exists on athena (from Sep 26). On
   apollo, `sase/repos/research/sase/repos/plans` points at the `sase--research`
   remote, and every `sase repo open research` prints "Refusing to replace mismatched
   SDD sidecar clone …". These are leftovers worth a cleanup bead.

## 6. Not issues

- **The roost hardware-test questions (06:13, 06:43, 07:03)** came from `tailnet`
  agents running the supervised closed-lid test for bead `tailnet-29.5.1.7`. They worked
  as intended. One product-level item for the roost backlog, not sase: the 07:03
  question reports a single `lid=OPEN` poll at 06:53:07 between closed readings, which
  the agent says it will record as a follow-up if you didn't open the lid.
- **Plan/epic approvals and agent completions** were normal workflow traffic.

## 7. Recommended remediation for roost (do this first)

On **athena**, in a real terminal:

1. **Fast-forward the stale primary.** The athena checkout is at `07365bd`, while origin
   `main` is `a503a83`, **21 commits** ahead, including the `ac15900` memory init.
   Without this, `sase init -p roost -c` wrongly wants to re-run `init memory` and would
   regenerate files that conflict with origin:
   `git -C ~/projects/github/bbugyi200/roost pull --ff-only` (the working tree is clean).
2. **Preview, then run init:** `sase init -p roost -c`, then
   `cd ~/projects/github/bbugyi200/roost && sase repo init`. The preview I ran shows it
   will declare the plans, beads, research, and agents sidecars in `sase/sase.yml` and
   create or connect each repo. **Visibility follows the primary, so the sidecars will be
   PUBLIC.** That matches your other public projects (`sase`, `bob-cli`, `actstat` all
   have public `--agents`), and public roost was a reviewer decision in the epic. Still,
   confirm you're happy with a public `roost--agents`. `-y` cannot authorize creating a
   missing provider sidecar repo, which is why this needs you at a terminal.
3. **Verify:** the next hourly `artifact_run_prune` should end without
   `protection_unavailable`, and the sync state's `roost:__connect__` entry should
   disappear.

**Stop-gap if you don't want roost as its own SASE project on athena:**
`sase project disable roost`. Retention only requires sources for **enabled** managed
projects. Agents would still reach roost as a linked/external repo through `tailnet`.

## 8. Ranked list of issues to consider addressing

| # | Issue | Severity | Why this rank | Suggested action |
| ---: | --- | --- | --- | --- |
| 1 | **roost half-onboarded on athena**: no sidecar repos while enabled and managed | **High, live** | Caused 100% of the overnight error pushes (14/14) and 39 digests since Nov 27. Also blocks artifact-run pruning, artifact-file retention, bead stale-cleanup, and roost issue mirroring | §7: `pull --ff-only`, then `sase repo init` in roost (or `sase project disable roost`) |
| 2 | **Gated/agent `sase project create --setup` leaves projects "ready" without sidecars** | High, systemic | Third occurrence this month (`body`, `sase-spotify`, `roost`). The creating agent's verification passed. `next_argv` init is printed but nobody runs it | Either run the non-TTY part of repo init inside the same gate, or give the project an explicit *init pending* state that retention and mirroring skip, plus one actionable gate ("Run `sase init -p roost`"). Also make the project-create skill record the init follow-up |
| 3 | **Error digest has no memory of standing causes** | High, systemic | Turns any persistent failure into hourly priority pushes. This is the amplifier for #1 and for the Nov 7–8 storm | Key digest notifications by cause signature: notify on new or changed causes, add +1 rows for unchanged ones (with an optional daily re-escalation), and clear when the cause disappears. This is the pattern `agent_publication` already uses |
| 4 | **Misleading remedy text**: digest says "not connected on this machine", sync log says "repo does not exist; run `sase repo init`" | Medium | The actionable fix existed in a log 84 times while the notification pointed elsewhere | Have the retention label use the connect step's last failure reason (or check the remote), and surface connect-step failures as one standing alert |
| 5 | **bob-cli plans primary stuck diverged** (double archive, 467 rebase aborts, 63 behind) | Medium, live, silent | Stale primary on athena. Endless retry loop. Root bug: duplicate archive on approval | Confirm the two local commits are redundant, then reset the primary to `origin/main` (reflog keeps them). File bugs for the double-archive race and for unparked add/add rebase retries |
| 6 | **Sidecar sync skip counters never escalate** (`sase:plans` 1,516, `bob-cli:plans` 82, `roost:__connect__` 84) | Medium, systemic | Three real faults hid behind `status: ok` | Escalate after N consecutive skips as a standing alert per project and role |
| 7 | **`sase` plans primary dirty from an orphan untracked file** | Low–Medium, live | Auto-refresh of the busiest plans sidecar has been disabled for weeks | Commit or delete `202610/closed_bead_launch_attach.plan-decisions.json`, and find which flow writes plan-decisions files without committing them |
| 8 | **Pending triage decisions in the inbox**, especially `bob-cli-3w` (flake, 32 +1s since Oct 3) and `sase-1w0` | Low (backlog) | Real work items, not noise | Decide the gates. Prioritize fixing or quarantining `bob-cli-3w` |
| 9 | **Notification polish**: Telegram 35 s blip notice, transient publication open/clear alerts, UTC vs local timestamps | Low | Small, occasional noise | Add short grace windows and normalize stored timestamps |
| 10 | **Stray nested `sase/repos/plans` clones inside research sidecars** (athena bob-cli, apollo sase) | Low | Causes a warning on every `sase repo open research` on apollo | Remove the stale nested clones and check whatever created them |

_Not filed as beads: with five researchers investigating the same question, filing from
each report would create duplicates. I'm leaving bead creation to the lead's synthesis._

## Appendix: evidence index

| Evidence | Location (athena unless noted) |
| --- | --- |
| Notifications | `sase notify list -j -l 400 --all` |
| Telegram deliveries | `~/.sase/telegram/outbound_debug.log` |
| Digests | `~/.sase/axe/error_digests/digest_2026112{7,8,9}_*.txt` |
| Current error store | `~/.sase/axe/error_counts.json` |
| Prune/retention runs | `~/.sase/axe/lumberjacks/housekeeping/chops/{artifact_run_prune,artifact_retention,bead_stale_cleanup}/runs/` |
| Sidecar sync state and log | `~/.sase/axe/lumberjacks/sidecar_sync/sidecar_auto_sync_schedule.json`, `~/.sase/axe/logs/lumberjack-sidecar_sync.log` |
| Roost onboarding | `~/.sase/project_onboarding/journals/bbugyi200-roost-1c1a58fd8789.json`, bead `tailnet-29.2` |
| Roost init preview | `sase init -p gh_bbugyi200__roost -c` (read-only) |
| Git operation failures | `~/.sase/logs/tui_git_ops.jsonl` |
| Code paths | `src/sase/scripts/sase_chop_artifact_run_prune.py`, `src/sase/core/_sidecar_protection_label.py`, `src/sase/_sidecar_auto_connect.py`, `src/sase/scripts/sase_chop_sidecar_auto_sync.py`, `src/sase/notifications/senders.py`, `src/sase/axe/error_digest.py`, `src/sase/project_onboarding/_apply_run.py` |
| Prior related research | `research:202611/athena_error_digest_spotify_sidecar_storm/athena_error_digest_spotify_sidecar_storm__final.md` (Nov 8) |
