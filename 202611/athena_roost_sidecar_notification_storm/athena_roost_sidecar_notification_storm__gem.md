# Investigation of Overnight SASE Notifications on `athena` (2026-11-28 → 2026-11-29)

**Date:** 2026-11-29  
**Target Host:** `athena` (`sase 0.19.0+418.g6adfed215`, `sase-core-rs 0.45.1`, `sase-telegram 0.4.31`, timezone EST / `UTC-5`)  
**Scope:** SASE notifications stored on `athena` (`~/.sase/notifications/notifications.jsonl`), Telegram outbound deliveries (`~/.sase/telegram/outbound_debug.log`), TUI toast history (`~/.sase/logs/tui_toasts.jsonl`), AXE error digests (`~/.sase/axe/error_digests/`), `sidecar_auto_sync` / `telegram_receiver` logs, `sase doctor` diagnostics, and corresponding code in `sase`, `sase-core`, and `sase-telegram`.

---

## Executive Summary

Between **Saturday 2026-11-28 12:53 EST** (when the last daytime agent `@bob-cli-rv.land` finished) and **Sunday 2026-11-29 06:05 EST** (when the TUI restarted and morning work resumed), **zero user agents ran on `athena`**, yet `athena` generated and pushed **19 unsolicited notifications to Telegram** — **18 consecutive hourly `axe` `ViewErrorReport` notifications** (`13:41` through `06:59`, 13 of them between `18:00` and `06:59`) plus **1 `telegram` receiver-degraded alert** (`18:49 EST`).

Forensic inspection of `~/.sase/logs/tui_toasts.jsonl` also reconstructs the exact backlog cleared at **07:19:33–07:20:02 EST** on 2026-11-29:

- `07:19:33 EST` (`2026-11-29T12:19:33Z`): `"Marked 6 notifications read"` — **6 `remote-attention` (`apollo:`) duplicate `TaskTriage` notifications** from Saturday (which also sent **9 Telegram messages**, bypassing `quiet-task-beads-telegram`, including **4 separate sends** for `bob-cli-rq`).
- `07:19:35 EST` (`2026-11-29T12:19:35Z`): `"Marked 25 notifications read"` — **25 unread hourly `axe` `ViewErrorReport` notifications** (`2026-11-28 06:32 EST` → `2026-11-29 06:59 EST`), part of a **39-hour uninterrupted storm** starting `2026-11-27 16:02 EST` (with alert #40 already queued in `~/.sase/axe/error_counts.json` for ~08:00 EST).
- `07:20:02 EST` (`2026-11-29T12:20:02Z`): dismissed `agent-publication` notification `657c5c03`, which had already self-cleared 22 hours earlier (`2026-11-28 09:25 EST`) but never auto-dismissed and had also double-notified via an AXE digest.

Nearly all of the noise traces back to **five concrete, fixable bugs and one host-state issue on `athena`**, plus a latent Rust timestamp-comparison bug exposed while auditing the mixed-timezone notification rows.

---

## Notification Timeline & Quantitative Breakdown

All timestamps below are normalized to `athena` local time (EST, `UTC-5`); raw UTC (`+00:00`) rows are noted where relevant.

| Window (EST) | Inbox Notifications Created | Telegram Messages Sent | Primary Noise Drivers |
| --- | ---: | ---: | --- |
| **Overnight / Evening** (`Nov 28 18:00` → `Nov 29 07:26`) | 24 | 24 | **13** hourly `axe` (`artifact_run_prune`), **1** `telegram` single-timeout flap; remaining 10 are normal morning work (`06:13`–`07:26`) |
| **Idle Overnight Gap** (`Nov 28 13:00` → `Nov 29 06:05`) | 18 | 18 | **17** hourly `axe` (`artifact_run_prune`), **1** `telegram` degraded (`18:48:58`) — 100% noise |
| **Full Saturday + Sunday Morning** (`Nov 28 00:00` → `Nov 29 07:26`) | 105 | 99 | **31** hourly `axe`, **6** `remote-attention` (**9** Telegram sends), **1** `agent-publication` (double-notified), **1** `telegram` degraded, **3** `wait_checks` stranded beads, **1** failed workspace prep (`@1hn`) |
| **Full `roost` Storm Episode** (`Nov 27 14:58` → `Nov 29 07:26`) | 223 | 209 | **39** hourly `axe` `ViewErrorReport` + **1** `axe` `ViewReport` (`dffc5bb1`), **11** `remote-attention` (**14** Telegram sends), **3** `agent-publication` (each double-notified), **1** `telegram` degraded |

---

## Deep-Dive Root-Cause Analysis

### 1. The 39-Hour `axe` Error-Digest Storm (`housekeeping/artifact_run_prune`)

#### Observed notifications & digests
- **Initial paused-pruning notice:** `dffc5bb1-8327-41f7-9721-2743bb233be5` (`sender=axe`, `action=ViewReport`, `timestamp=2026-11-27T14:58:44-05:00`, `dedup_key=artifact_run_prune:6bed957c611d5ee4:a3b94de3`).
  - Notification notes: `"ACE run pruning is paused"`, `"2 protection sources are unreadable; nothing will be pruned until they recover."`
  - Appended 15 quiet `plus_ones` (`"Still paused: 2 protection sources are unreadable."`) hourly through `2026-11-28T06:32:25-05:00`. Dismissed at `2026-11-28T07:17:08-05:00` (`12:17:08Z`), after which `upsert_notification` returned `skipped_dismissed` and cleanly stayed quiet.
- **39 consecutive hourly `ViewErrorReport` notifications:** Starting `531654eb` (`2026-11-27T16:02:59-05:00`) through `a6110b3f` (`2026-11-29T06:59:52-05:00`), all remaining undismissed (`dismissed=false`) and marked `read=true` in the 07:19:35 batch. Every single one was pushed to Telegram (`outbound_debug.log`) and popped a TUI error toast (`"Axe: 1 error from 1 cause since HH:MM"`).
- **Attached digest contents:** Across all 39 digest files (`~/.sase/axe/error_digests/digest_20261127_160259_359962a2.txt` through `digest_20261129_065952_c555fae6.txt`), **39/39** contain `housekeeping/artifact_run_prune · protection_unavailable` (and **36/39** contain *only* that single cause):
  ```text
  artifact_run_prune trash purge had errors: blocked=protection_unavailable, errors=0, index_errors=0
  artifact_run_prune protection source unavailable: roost:beads (sidecars not connected on this machine)
  artifact_run_prune protection source unavailable: roost:plans (sidecars not connected on this machine)
  Structured job result: check_error · artifact_run_prune: candidates=25862 selected=0 empty_shards=14 bytes=0 protected=25862 unavailable=2 purged_batches=0 restored_runs=0 freed_bytes=0 reason=protection_unavailable
  ```
- At `07:02:03 EST`, error #40 was already written into `~/.sase/axe/error_counts.json` and `~/.sase/axe/recent_errors.json` (`run_id=20261129T065926_096093`), meaning the storm is still actively running.

#### Cause 1A: `roost` is marked `is_sase_managed: true` without any sidecar repos on GitHub
1. On Friday `2026-11-27 14:01 EST`, `bbugyi200/roost` was initialized locally at `~/projects/github/bbugyi200/roost/`, committed `sase/sase.yml` with `is_sase_managed: true` (commit `07365bd1`, `"chore: mark repository as SASE-managed"`, from `src/sase/project_onboarding/_manage_ops.py:24`), and registered as an enabled project in `~/.sase/projects/gh_bbugyi200__roost/gh_bbugyi200__roost.sase`.
2. **No sidecar repositories exist for `roost` on GitHub** (`gh repo list bbugyi200` shows `roost`, with no `roost--beads`, `roost--plans`, `roost--agents`, or `roost--research`), and `sase repo list` inside `roost` confirms `roost--beads`, `roost--plans`, `agents`, `attachments`, and `attachments-private` are all uncloned (`✗`).
3. `sidecar_auto_sync`'s connect leg (`src/sase/_sidecar_auto_connect.py:10-12`) calls `auto_connect_sdd_store(primary, 1)`, which *only clones sidecars that already exist remotely and never creates remote repos*. Consequently, `gh_bbugyi200__roost:__connect__` has failed **84 consecutive times** in `~/.sase/axe/lumberjacks/sidecar_sync/sidecar_auto_sync_schedule.json` and will back off and retry forever without ever writing `.sase/sdd-store.json`.
4. Meanwhile, `collect_ace_run_retention_protections()` (`src/sase/core/agent_artifact_run_protection.py:142-151`) checks `sidecar_protection_not_applicable(primary)` → `sdd_store_not_applicable()` (`src/sase/sdd/store.py:163-182`), which returns `True` *only* when `is_sase_managed is False`. Because `roost` declares `is_sase_managed: true` and `sdd_store_connected()` is `False`, retention permanently records `roost:beads` and `roost:plans` as unavailable protection sources.
5. **Real operational side effect:** Any non-empty `sources_unavailable` causes `purge_agent_artifact_run_trash()` (`sase-core/crates/sase_core/src/agent_artifact_run_trash/implementation.rs:213-216, 846-850`) to fail closed globally (`blocked_reason = "protection_unavailable"`). On `athena`, `~/.sase/trash/ace-run/` currently holds **5 trash batches (`26 MB`)** dating back to Nov 16–26 whose last directory mtime was `Nov 27 13:59 EST` — **2 minutes before `roost` was created** — and all expired-trash purging and interactive pruning across all 11 projects are completely frozen even though `roost` has **zero** ACE run directories.

#### Cause 1B: `artifact_run_prune` double-reports standing `protection_unavailable` as an hourly `check_error`, and `error_digest` has no cross-hour dedup
- `src/sase/scripts/sase_chop_artifact_run_prune.py:98-124` already delegates user alerting for `protection_unavailable` to `publish_run_prune_preview(plan)` (`src/sase/core/agent_artifact_run_prune_publish.py:93-155`), which maintains one episode-scoped notification (`dffc5bb1`) that `+1`s quietly and respects user dismissal.
- Despite that, lines `122-123` unconditionally set:
  ```python
  if plan.sources_unavailable or purge_failed:
      result.status = "check_error"
  ```
  (Note also that lines `56-57` set `purge_failed = True` when `purge.blocked_reason == "protection_unavailable"`, duplicating the same condition.)
- Every `check_error` flows through `src/sase/axe/_lumberjack_chop.py:85` into `error_counts.json` (`src/sase/axe/_state_scheduler_errors.py:86-148`). Each hour, `src/sase/scripts/sase_chop_error_digest.py` rotates the interval and calls `notify_axe_error_digest()` (`src/sase/notifications/senders.py:152-210`) with `dedup_key = f"axe-error-digest:{interval_id}"`. Because `interval_id` is unique per hour, there is **no cross-hour suppression or backoff** for an unchanged standing cause — turning a single acknowledged condition into 24 unread priority notifications and 24 Telegram messages per day indefinitely.

---

### 2. Cross-Machine `remote-attention` Echoing Shared `TaskTriage` Beads, Bypassing `quiet-task-beads-telegram`, and Re-Sending on `+1` Corroborations

#### Observed notifications on `athena`
- Across the last 500 notifications on `athena` (Nov 26–29), **37 of 39 (94.9%)** `remote-attention` notifications — and **21 of 21 (100%)** since Nov 27 — are `apollo:` `TaskTriage` gates (options `launch`, `close`, `snooze`). Only 2 of 39 were genuinely machine-local `apollo` gates (both on Nov 26).
- On Saturday Nov 28, **6 `remote-attention` notifications** (`b2a5dd66`, `06c863b4`, `4f225852`, `0ff95555`, `1bfbf243`, `14d758cd`, all marked `read=true`, `dismissed=false` at `07:19:33 EST`) echoed the exact same 6 task beads that `athena` *already* had as local unread `bead | TaskTriage` notifications:

| Bead | Local `athena` `TaskTriage` ID & Time (EST) | `origin_agent` | Echoed `remote-attention` ID (`apollo:`) | Telegram Sends on `athena` |
| --- | --- | --- | --- | ---: |
| `bob-cli-rq` | `31f08a9c` (`07:29:07`) | `apollo.bob-cli-ra.land` | `b2a5dd66` (`12:33:46Z`, resurfaced `17:46:43Z`) | **4** (`07:33`, `08:45`, `09:51`, `12:46`) |
| `bob-cli-rs` | `df903a4f` (`07:39:19`) | `apollo.bob-cli-ra.land` | `06c863b4` (`12:44:06Z`) | **1** (`07:44`) |
| `sase-1w0` | `e25cc965` (`08:30:28`) | **`athena.sase-1vy.land`** | `4f225852` (`13:24:53Z`) | **1** (`08:24`) |
| `bob-cli-3w` | `7fc57004` (`09:53:01`) | `apollo.bob-cli-3v.land` | `1bfbf243` (`14:51:12Z`) | **1** (`09:51`) |
| `bob-cli-qs` | `7168178d` (`09:53:01`) | **`athena.bob-cli-q5.5.1.land`** | `0ff95555` (`14:51:12Z`) | **1** (`09:51`) |
| `bob-cli-rt` | `c30b1a77` (`12:42:09`) | **`athena.1hq`** | `14d758cd` (`17:46:43Z`) | **1** (`12:46`) |

Notably, **3 of the 6 beads (`sase-1w0`, `bob-cli-qs`, `bob-cli-rt`) were filed by agents running on `athena` itself**, synced via git to `apollo`, turned into `apollo`-local `TaskTriage` gates, and echoed *back* to `athena` as `apollo:` remote gates.

#### Three compounding code bugs
1. **Git-replicated bead gates are exported as host-local fleet attention (`sase-core/crates/sase_core/src/fleet_attention.rs:653-677`):** `fleet_attention_kind_for()` maps `TaskTriage`, `BeadSnooze`, `FlagTriage`, and `BeadStaleCleanup` to `FleetAttentionKindWire::Gate`. Because `project_fleet_attention_inventory()` exports every pending gate unconditionally (even with `logical_key: None`), every shared bead produces one gate on `athena` and a second federated `RemoteAttention` row from `apollo` (keyed only by `(origin_installation_id, apollo_notification_uuid)`).
2. **Delivery rule bypass (`src/sase/dispatch/attention_inbox.py:385-417`, `sase-core/crates/sase_core/src/notifications/tabs.rs:55-64`, `rules.rs`):** `athena` configures an explicit rule in `~/.config/sase/sase_athena.yml:233-238`:
   ```yaml
   ace:
     notification_rules:
       - name: quiet-task-beads-telegram
         description: Keep Beads notifications in SASE without sending them to Telegram.
         match:
           tab: beads
         telegram: false
   ```
   Local `TaskTriage` rows set `action_data["panel"] = "beads"`, so `tab_key_for()` classifies them into `tab=beads` and `tg_outbound` suppresses them. However, `FleetAttentionEntryWire` drops the origin action/panel/tags, and `attention_inbox.py:386,410` hardcodes `panel="attention"`, `action="RemoteAttention"`, and `tags=("attention", alias, "gate")`. Every remote `TaskTriage` gate therefore lands in `tab=attention`, **bypassing `quiet-task-beads-telegram`** and sending to Telegram.
3. **Corroboration `+1` resurface storm (`sase-core/crates/sase_core/src/fleet_attention.rs:441-448, 767-780` + `src/sase/dispatch/attention_inbox.py:442-457` + `sase-telegram/src/sase_telegram/outbound.py:204-209`):** `attention_revision_from_content()` hashes the `summary` text. Each time `bob-cli-rq` gained a `+1` corroboration on `apollo` (`g1` `07:32:51` → `g2` `08:44:19` → `g3` `09:51:02` → `g4` `12:45:40`), the summary changed (`[+1]` → `[+2]` → `[+3]`), changing `revision`. `attention_inbox.py:442-457` then reset `read=False, dismissed=False, resurfaced_at=incoming.timestamp`, causing `tg_outbound` (`_notification_cursor` keys on `resurfaced_at or timestamp`) to **push `b2a5dd66` to Telegram 4 separate times** (`07:33:50`, `08:45:06`, `09:51:18`, `12:46:48`).

---

### 3. `telegram_receiver` Pushes a Degraded Alert to Telegram on a Single 35-Second Transient `TimedOut`

#### Observed evidence
- Notification `40dcd2b7-7f67-48b7-bd3b-dc9cc41c3d07` (`sender=telegram`, `timestamp=2026-11-28T23:48:58.431775+00:00` = `18:48:58 EST`, `dedup_key=telegram-degraded:receiver:network_degraded`):
  - Notes: `"Telegram receiver is degraded: Telegram is unreachable (timeouts or network errors) (network_degraded)."`, `"TimedOut: Timed out"`.
  - Delivered to Telegram **4 seconds later** (`18:49:02 EST`, `outbound_debug.log`).
  - **35 seconds after opening** (`23:49:33.900043+00:00` = `18:49:33 EST`), `telegram_receiver` succeeded on the next poll, appended `+1: "recovered after 35s (1 failure)"`, and auto-dismissed `40dcd2b7` (`dismissed_at=23:49:34Z`).
- `~/.sase/service/procs/telegram_receiver/output.log` shows this exact 1-failure / 35–38s flap happened **4 separate times** (lines `32338–32339`: 38s, `32406–32407`: 35s, `32657–32658`: 35s, `32838–32839`: 35s) — matching `_RECEIVER_POLL_TIMEOUT_SECONDS = 30` + `_RECEIVER_ERROR_BACKOFF_SECONDS = 5.0` (`sase-telegram/src/sase_telegram/scripts/sase_tg_inbound.py:50, 175`).

#### Root cause in `sase-telegram`
- `DegradedTracker.record_failure()` (`sase-telegram/src/sase_telegram/degraded.py:241-260`) transitions immediately to `network_degraded` and calls `self._raise(record)` on **`count=1`** with **zero consecutive-failure threshold or grace period**.
- `skip_outbound_delivery()` (`degraded.py:113-126`) suppresses only `component == OUTBOUND` notices; an open `receiver` notice is immediately sent to Telegram by the 5-second `tg_outbound` job before the next 35-second `getUpdates` poll can prove the timeout was a single transient hiccup. (The irony of receiving a Telegram push notification saying `"Telegram is unreachable"` 31 seconds before it self-heals is pure alert-flap noise.)

---

### 4. `agent_publication` Double-Notification, Missing Auto-Dismiss on Clear, and Outbox Backlog

#### Observed evidence
Three separate transient publication failures occurred on `athena` across Nov 27–28:
1. `96a992da` (`2026-11-27 15:31 EST` / `20:31:08Z`): `gh_bobs-org__bob-cli: lock_busy (attempt 1)` — **cleared 5m later** (`20:36:13Z`). Also emitted in `digest_20261127_160259_359962a2.txt` (Cause 3/3).
2. `f429b7d1` (`2026-11-27 17:32 EST` / `22:32:42Z`): `gh_bbugyi200__tailnet: charged_item_error (attempt 1)` (`bbugyi200.athena.tailnet-29.1`, `required page exists without the requested primary revision`) — **cleared 9m later** (`22:42:02Z`). Also emitted in `digest_20261127_180636_94c0b539.txt` (Cause 2/2).
3. `657c5c03` (`2026-11-28 09:18 EST` / `14:18:05Z`): `gh_bobs-org__bob-cli: charged_item_error (attempt 1)` (`bbugyi200.athena.1hq`, `required page exists without the requested primary revision`, `af5b3fb1beec`) — **cleared 7m later** (`14:25:10Z`). Also emitted in `digest_20261128_093603_97f1086e.txt` (Cause 2/2), **sent to Telegram** at `09:19:33 EST`, and remained **undismissed for 22 hours** until `2026-11-29 07:20:02 EST`.

#### Root causes in code
1. **Double notification on every standing transition:** `_count_standing_report()` (`src/sase/agents_sync/_publication_job_run.py:622-635`) calls `report_standing_transition(report)` (creating the dedicated `sender=agent-publication` notification) **and** increments `summary.errors += 1`, causing `src/sase/scripts/sase_chop_agent_publication.py:46-47` to emit `check_error`, which triggers a **second** `axe | ViewErrorReport` notification in the hourly digest.
2. **Attempt-1 noise for self-healing races:** `decide_publication_standing()` (`sase-core/crates/sase_core/src/agent_publication_recovery/standing.rs:114-135`) opens a standing alert on `attempts: 1`, even for transient `lock_busy` (a 10-second concurrent lock holder) or a first-attempt `charged_item_error` that clears on the very next pass.
3. **Cleared alerts are never auto-dismissed:** Unlike `sase-telegram/degraded.py:469-479` (`_settle_notice` appends `+1` and calls `mark_dismissed`), `src/sase/agents_sync/publication_standing.py:661-673` (`_append_cleared_plus_one`) appends `"cleared at <ts>"` without calling `mark_dismissed()`, stranding resolved alerts in the inbox indefinitely.
4. **Underlying revision-acknowledgment race & outbox backlog:** The `required page exists without the requested primary revision` error originates in `sase-core/crates/sase_core/src/agent_publication_recovery/complete.rs:77-86` (already tracked by open beads `sase-1qh` and `sase-1rc`). Separately, `sase doctor` on `athena` warns (`state.agent_publication_outbox`) of **1,472 accumulated issue groups** (`119 quarantined`, `17 retired`, `1,336 stale requested revisions`) plus `state.agent_publication_protection` (`10 enforced blocked`, `52 stale awaiting revalidation`).

---

### 5. Mixed UTC vs. Local Timestamps Break Lexicographic Comparisons in `sase-core`'s `notifications/tabs.rs`

While auditing `athena`'s notification log, we noticed a sharp split in timestamp formats stored in `notifications.jsonl`:
- **Local EST (`-05:00`):** `axe`, `bead`, `user-agent`, `plan`, `epic`, `question`, `wait_checks` (via `datetime.now(get_timezone()).isoformat()`).
- **UTC (`+00:00`):** `remote-attention` (`src/sase/dispatch/attention_inbox.py:377`), `agent-publication` (`src/sase/agents_sync/publication_standing.py:573`), `telegram` (`sase-telegram/src/sase_telegram/degraded.py:188`), and Rust `resurfaced_at` (`sase-core/crates/sase_core/src/notifications/store.rs:1998`).

While Python sorting (`src/sase/notifications/models.py:66-77`), Rust store reconciliation (`store.rs:1413`), and Telegram's outbound cursor (`outbound.py:204-209`) parse timestamps to UTC instants before comparing, **`sase-core/crates/sase_core/src/notifications/tabs.rs:155-191, 248-253`** compares raw RFC3339 strings lexicographically:
```rust
fn is_smaller(candidate: &str, current: Option<&str>) -> bool {
    match current {
        None => true,
        Some(current) => candidate < current,
    }
}
// and donation_wins: cursor > current on (String, String)
```
On an EST (`-05:00`) machine, `"2026-11-28T23:48:58+00:00"` (`18:48 EST`, `40dcd2b7`) compares lexicographically **greater** than `"2026-11-28T22:52:30-05:00"` (`22:52 EST`, `6b1052b0`), appearing **5 hours in the future**. Whenever mixed-offset rows share a tab (such as the `errors` tab or any tab containing a Rust-resurfaced row), `oldest_activity_at`, `next_wake_at`, and newest-row tab color/icon donation can select the wrong row.

---

### 6. Neighboring Legitimate Issues Surfaced in the Same Nov 27–29 Window

These did not drive the main overnight notification flood, but appeared in the Nov 27–28 notifications, AXE digests, or `sidecar_auto_sync` / `sase doctor` checks on `athena` and warrant follow-up:

- **6a. Wedged `plans` sidecar clones in `sidecar_auto_sync` (`athena`):** `~/.sase/axe/lumberjacks/sidecar_sync/sidecar_auto_sync_schedule.json` shows `gh_sase-org__sase:plans` at **1,516 consecutive failures** (due to untracked `202610/closed_bead_launch_attach.plan-decisions.json` in `~/projects/github/sase-org/sase/sase/repos/plans`) and `gh_bobs-org__bob-cli:plans` at **82 consecutive failures** (`ahead 2, behind 63`, already tracked by open bead `sase-1vu`). Because `sidecar_auto_sync` backs off silently without surfacing an alert, both primary `plans` clones drifted indefinitely.
- **6b. `gate_turn_reclaim` 5-second `.gate_followup.lock` timeout (`digest_20261127_160259_359962a2.txt`, Cause 1/3):** On `2026-11-27 15:02:08 EST`, `gate_turn_reclaim` failed on `bob-cli-q5.8.1.6.5.1.1--gate-3` (`GateError: timed out waiting 5s for lock on .../.gate_followup.lock; held by pid 3004123`) while also recording `accepted_failed=12` in that pass.
- **6c. Workspace preparation failure on leftover acceptance nested git worktrees (`1eafc0a7`, `2026-11-28 07:42:15 EST`):** `CLAUDE(opus) @1hn` failed in `0s` with `RuntimeError: Failed to prepare workspace .../bob-cli_15: verified preservation failed: refusing to snapshot nested repository content: .../.acceptance/frontmatter-takeover-20261127/worktree-{one,two}`. Leftover nested worktrees under `.acceptance/` poison reuse of numbered workspaces.
- **6d. False `"Epic launch outcome is unknown"` + stranded epic phases (`e255be70`, `6f154bb4`, `eb06d24b`, `20cca43f`):** `@sase-1vn.land` (`03:16:27 EST`) reported `"Epic launch outcome is unknown"` with a manual resume command even though `sase-1vy` launched 39 seconds later (`ec7aa305`, `03:17:06 EST`). Three beads (`tailnet-29.7`, `tailnet-29.8`, `bob-cli-q5.9.1.6`) also stranded (related to existing open beads `sase-1sh`, `sase-1qj`, `sase-1ra.11`, and `sase-1nz`).
- **6e. `sase doctor` host drift on `athena`:** `service.platform` needs `sase service init --yes` (captured service `PATH` is missing Codex, OpenCode, and Qwen CLIs), and `integrations.telegram_commands` warns that custom command executable `tg_cmd_tasks` does not resolve.

---

## Ranked List of Issues to Consider Addressing

Per `decisions:rust-core-required`, any fix touching shared backend domain logic (`fleet_attention`, `notifications/tabs`, `agent_artifact_run_trash`, `agent_publication_recovery`) belongs in `sase-core` with thin Python adapters in `sase`.

1. **[P0 — Immediate Host Mitigation + Onboarding Gap] Fix `roost`'s unconnected sidecars on `athena` (and prevent `is_sase_managed: true` without sidecars)**
   - **Why #1:** Currently generating 1 unread error notification + 1 Telegram ping **every hour** (39 so far, #40 queued) and **globally blocking expired ACE-run trash purging** (`26 MB` / 5 batches in `~/.sase/trash/ace-run/` stuck since `Nov 27 13:59 EST`) plus all future ACE-run pruning across all 11 projects on `athena`.
   - **Immediate fix on `athena`:** Run `sase repo init` in `~/projects/github/bbugyi200/roost` to create/connect `roost--beads` and `roost--plans` (or set `is_sase_managed: false` / disable `roost` if it shouldn't have SDD sidecars).
   - **Code fix:** Ensure project onboarding (`src/sase/project_onboarding/_manage_ops.py`) does not leave an enabled project marked `is_sase_managed: true` with nonexistent remote sidecars, and consider scoping `protection_unavailable` per-project when a project has zero ACE runs / no sidecar repos, or surfacing a dedicated onboarding diagnostic instead of silently failing `sidecar_auto_sync` 84+ times.
   - **Existing open bead:** None found.

2. **[P0 — SASE Core/Chop Bug] Stop `artifact_run_prune` from returning hourly `check_error` for an already-notified/dismissed `protection_unavailable` episode (and add cross-hour standing suppression to `axe` `error_digest`)**
   - **Why #2:** Even after `roost` is fixed, the exact same 39-hour alert storm will recur the next time *any* new or disconnected project lacks a sidecar. `publish_run_prune_preview()` (`src/sase/core/agent_artifact_run_prune_publish.py`) already owns the deduplicated, dismissible episode notification (`dffc5bb1`), so `src/sase/scripts/sase_chop_artifact_run_prune.py:122-123` setting `result.status = "check_error"` every hour is pure duplicate alert amplification.
   - **Code fix:** Do not set `result.status = "check_error"` on unchanged `protection_unavailable` ticks once `publish_run_prune_preview()` succeeds (reserve `check_error` for unexpected exceptions, index/purge I/O errors, or publish failure). In parallel, consider adding cross-hour standing-cause suppression/escalation to `sase_chop_error_digest.py` / `notify_axe_error_digest()` (`src/sase/notifications/senders.py:152-210`) so no hourly chop can spam 24 separate `ViewErrorReport` notifications per day for an unchanged signature.
   - **Existing open bead:** None found.

3. **[P1 — SASE Core + Federation Bug] Stop `remote-attention` from echoing shared git-synced bead gates (`TaskTriage`, `BeadSnooze`, `FlagTriage`, `BeadStaleCleanup`), bypassing `quiet-task-beads-telegram`, and re-sending on `+1` corroborations**
   - **Why #3:** Accounted for **94.9% (37/39)** of all recent `remote-attention` notifications (100% since Nov 27), bypassed Bryan's explicit `quiet-task-beads-telegram` rule on `athena`, echoed back beads created *on `athena` itself*, and sent **4 separate Telegram notifications** for `bob-cli-rq` alone as `+1` corroborations arrived.
   - **Code fix (`sase-core` + `sase`):**
     - In `sase-core/crates/sase_core/src/fleet_attention.rs:653-677`, stop exporting git-replicated bead-sidecar gates (`TaskTriage`, `BeadSnooze`, `FlagTriage`, `BeadStaleCleanup`) in fleet attention inventory (or carry bead identity + deduplicate when the controller already tracks that project locally).
     - Carry origin action/panel/tab metadata through `FleetAttentionEntryWire` into `src/sase/dispatch/attention_inbox.py:385-417` so `ace.notification_rules` (such as `tab: beads`) evaluate accurately on remote gates instead of flattening everything to `panel="attention"`.
     - Avoid resurfacing/re-notifying remote gates when only corroboration counts in `summary` changed while the actionable options are unchanged.
   - **Existing open bead:** None for this exact issue (`sase-1ul` covers a separate remote-attention compaction dismissal bug).

4. **[P1 — `sase-telegram` Bug] Add a consecutive-failure / duration threshold before `telegram_receiver` raises and pushes `network_degraded` notices**
   - **Why #4:** Caused the Saturday evening `18:49 EST` Telegram alert (`40dcd2b7`) — and 4 separate 35–38s flaps in `telegram_receiver/output.log` — where a single transient `getUpdates` `TimedOut` immediately fired a degraded notice and pushed it to Telegram 31 seconds before the next poll succeeded.
   - **Code fix (`sase-telegram`):** In `sase-telegram/src/sase_telegram/degraded.py:217-261`, log the first failure as a WARNING/INFO immediately, but require sustained failure (e.g., `count >= 2` or `>= 60–90s` elapsed) before creating a SASE notification for `network_degraded` (and consider suppressing outbound Telegram delivery of `receiver` `network_degraded` notices while they are still below the sustained threshold).
   - **Existing open bead:** None found (`sase-1uh` is docs-only).

5. **[P2 — `sase` / `sase-core` Bug] Eliminate `agent_publication` double-notification, auto-dismiss cleared alerts, and drain `athena`'s stale publication outbox**
   - **Why #5:** Every transient publication blip (`lock_busy`, first-attempt `charged_item_error`) fires **both** an `agent-publication` notification and an hourly `axe` `ViewErrorReport` digest, self-clears 5–9 minutes later, and leaves an undismissed notification sitting in the inbox indefinitely (`657c5c03` sat for 22 hours).
   - **Code fix:**
     - Stop counting already-notified standing transitions as `check_error` in `src/sase/agents_sync/_publication_job_run.py:622-635` (or defer `OPENED` alerting for transient `lock_busy` / first-attempt `charged_item_error` until `attempt >= 2`).
     - Call `mark_dismissed()` inside `_append_cleared_plus_one()` (`src/sase/agents_sync/publication_standing.py:661-673`) to match `telegram/degraded.py`.
     - Continue work on `sase-1qh` / `sase-1rc` for the `required page exists without the requested primary revision` acknowledgment race, and review `sase doctor`'s recommended `sase agent sync --drop-retired` / `--retry-quarantined` / `--repair-revisions` cleanup for the 1,472 stale outbox groups on `athena`.
   - **Existing open beads:** `sase-1qh` (`in_progress`), `sase-1rc` (`ready`), `sase-1u5` (`ready`).

6. **[P2 — `sase-core` Bug] Fix lexicographic mixed-timezone timestamp comparison in `notifications/tabs.rs`**
   - **Why #6:** `sase-core/crates/sase_core/src/notifications/tabs.rs:155-191, 248-253` compares RFC3339 strings lexicographically (`<` / `>`) even though `remote-attention`, `agent-publication`, `telegram`, and Rust `resurfaced_at` write `+00:00` while most Python senders write `-05:00`, shifting UTC rows 5 hours into the future for tab oldest-age and icon/color selection.
   - **Code fix (`sase-core`):** Parse RFC3339 timestamps to UTC instants (matching `store.rs:1413`) in `tabs.rs::is_smaller` and `donation_wins`, and standardize notification writers on consistent timezone serialization.
   - **Existing open bead:** None found.

7. **[P3 — Host Hygiene & Secondary Reliability Fixes on `athena`]**
   - **Unwedge primary `plans` sidecar clones:** Remove or commit untracked `202610/closed_bead_launch_attach.plan-decisions.json` in `~/projects/github/sase-org/sase/sase/repos/plans` (1,516 `sidecar_auto_sync` failures) and resolve the diverged `~/projects/github/bobs-org/bob-cli/sase/repos/plans` clone (`ahead 2, behind 63`, 82 failures; tracked by `sase-1vu`).
   - **Clean up nested acceptance worktrees & harden workspace prep:** Remove `bob-cli_15/.acceptance/frontmatter-takeover-20261127/worktree-{one,two}` that caused `@1hn` (`1eafc0a7`) to fail in `0s`, and ensure acceptance tests clean up nested git repos (or avoid creating them inside tracked workspace trees).
   - **Refresh `athena` service env & Telegram custom command:** Run `sase service init --diff` / `sase service init --yes` and check `tg_cmd_tasks` resolution (`sase doctor` warnings).
   - **Monitor lower-frequency orchestration edges:** `gate_turn_reclaim` 5s `.gate_followup.lock` contention (`digest_20261127_160259`), false `"Epic launch outcome is unknown"` on `@sase-1vn.land` (`e255be70`), and stranded epic phases (tracked by `sase-1sh`, `sase-1qj`, `sase-1ra.11`, `sase-1nz`).
