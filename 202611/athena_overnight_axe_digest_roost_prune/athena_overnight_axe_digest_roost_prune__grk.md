---
title: Athena overnight notifications were hourly roost prune digests
research_query: What legitimate issues sit behind the SASE notifications Bryan received on athena last night, and which should be addressed first?
machine: athena
window: 2026-11-28 18:00 EST through 2026-11-29 06:00 EST
researcher: grk
date: 2026-11-29
---

# Athena overnight notifications: hourly roost prune digests

> **Research query:** What legitimate issues sit behind the SASE notifications Bryan received on athena last night, and which should be addressed first?

## Bottom line

Last night's flood on athena was **one standing failure, re-announced every hour as a fresh error-severity TUI toast**. From 18:46 EST Nov 28 through 05:59 EST Nov 29 the live TUI logged twelve identical toasts of the form `Axe: 1 error from 1 cause since HH:MM`, plus one Telegram-receiver timeout toast at 18:48 EST. Each axe toast is a new `ViewErrorReport` row. All twelve overnight digest rows were still **unread and undismissed** at 07:26 EST.

The digest body is the same every time:

- Job: `housekeeping/artifact_run_prune`
- Error: `protection_unavailable`
- Exit code: 0
- Selected runs: 0, reclaimable bytes: 0
- Unavailable sources: `roost:beads (sidecars not connected on this machine)` and `roost:plans (sidecars not connected on this machine)`

`bbugyi200/roost` was created Nov 27 14:01 EST as a **public**, SASE-managed primary (`sase/sase.yml` is only `is_sase_managed: true`). GitHub has that primary and **no** `roost--beads`, `roost--plans`, or `roost--agents`. The hourly prune job therefore fails closed, which is the correct safety behavior. The product bug is that a fail-closed, zero-reclaim, already-notified condition still mints a **new** error digest, error toast, and terminal bell every hour, including overnight. Athena's only delivery rule (`quiet-task-beads-telegram`) suppresses Telegram for the Beads tab; axe error toasts still use the default of toast + bell + Telegram permitted.

This is the same *shape* as the Nov 8 `sase-spotify` sidecar storm (half-onboarded managed project → prune `protection_unavailable`), with a different project and without the publication clone loop. `sase-spotify` is **not** in last night's digests. Indexed-file retention is paused on the same roost gap (`~/.sase/artifact_retention.json` outcome `protection_unavailable` at 06:59 EST).

**Do this first, on athena, in a terminal:**

```bash
cd ~/projects/github/bbugyi200/roost
sase repo init
```

Accept creation of the missing beads/plans/agents sidecars. The primary is public, so confirm visibility on the prompts. Then wait for the next `artifact_run_prune` (or run `sase axe job run artifact_run_prune`) and confirm `unavailable=0`. If init has to wait, `sase project disable roost` is the stopgap that removes the protection sources from the scan.

---

## Scope and method

Independent researcher report (`__grk`) for the 2026-11-29 swarm. I did not read peer reports from this swarm.

**Window.** "Last night" is treated as **2026-11-28 18:00 EST through 2026-11-29 06:00 EST** (athena local time, America/New_York). Early-morning roost questions and agent completions after 06:13 EST are listed as adjacent, not as the overnight flood. Today on apollo was 12:25 UTC (07:25 EST) when this investigation started.

**Evidence collected (read-only):**

| Source | What it showed |
| --- | --- |
| `sase notify list -j -l 500 --all` on **athena** | 24 rows in the overnight-plus-morning window; 13 axe `ViewErrorReport` rows hourly from 18:46 through 06:59 |
| `sase notify list` on **apollo** | Different inbox. Almost none of last night's athena axe rows. Notifications are machine-local. |
| Athena `~/.sase/axe/error_digests/` | 24 consecutive prune-only (or prune-plus-one) hourly files Nov 28; 7 more Nov 29 morning. Sample bodies identical except timestamps. |
| Athena `~/.sase/logs/tui_toasts.jsonl` | Error-severity `Axe: 1 error from 1 cause since …` toasts on the live TUI (pid 2687548) every hour through the night |
| Athena `sase service status`, `journalctl --user -u sase.service` | Service restarted 06:05 EST after a 06:04 `sase` binary update; previous unit used 14h CPU, 12.5 GiB memory peak, 861 MiB swap peak |
| Athena `sase notify rules` | One overlay rule, `quiet-task-beads-telegram`; axe defaults remain toast + bell + Telegram permitted |
| `gh repo list bbugyi200` on athena | Only `roost`; no `roost--*` sidecars |
| Prior research `research:202611/athena_error_digest_spotify_sidecar_storm/athena_error_digest_spotify_sidecar_storm.md` and `research:202611/apollo_athena_sase_notification_and_log_audit/apollo_athena_sase_notification_and_log_audit.md` | Same fail-closed prune pattern; digest-per-interval announcement still unfixed as a standing-alert problem |

I did not dismiss, mute, or otherwise mutate notifications. I did not run `sase repo init` or disable roost.

---

## What arrived last night

### Overnight inbox (18:00–06:00 EST)

| Local time (EST) | Id prefix | Sender | Action | Notes | State at 07:26 |
| --- | --- | --- | --- | --- | --- |
| Nov 28 18:46 | `75de497f` | axe | ViewErrorReport | 1 error from 1 cause since 17:45 | unread, undismissed |
| Nov 28 18:48 | `40dcd2b7` | telegram | (none) | Telegram receiver degraded (`network_degraded`, TimedOut) | dismissed |
| Nov 28 19:47 | `64d99365` | axe | ViewErrorReport | 1 error from 1 cause since 18:46 | unread, undismissed |
| Nov 28 20:50 | `039ce382` | axe | ViewErrorReport | 1 error from 1 cause since 19:47 | unread, undismissed |
| Nov 28 21:51 | `13d1b81e` | axe | ViewErrorReport | 1 error from 1 cause since 20:50 | unread, undismissed |
| Nov 28 22:52 | `6b1052b0` | axe | ViewErrorReport | 1 error from 1 cause since 21:51 | unread, undismissed |
| Nov 28 23:53 | `99319132` | axe | ViewErrorReport | 1 error from 1 cause since 22:52 | unread, undismissed |
| Nov 29 00:54 | `9f898bff` | axe | ViewErrorReport | 1 error from 1 cause since 23:53 | unread, undismissed |
| Nov 29 01:55 | `99bb9a29` | axe | ViewErrorReport | 1 error from 1 cause since 00:54 | unread, undismissed |
| Nov 29 02:56 | `72d67c1f` | axe | ViewErrorReport | 1 error from 1 cause since 01:55 | unread, undismissed |
| Nov 29 03:57 | `ed2f4650` | axe | ViewErrorReport | 1 error from 1 cause since 02:56 | unread, undismissed |
| Nov 29 04:58 | `b8493c4f` | axe | ViewErrorReport | 1 error from 1 cause since 03:57 | unread, undismissed |
| Nov 29 05:59 | `7204e9dd` | axe | ViewErrorReport | 1 error from 1 cause since 04:58 | unread, undismissed |

Cadence is the housekeeping routine interval: 3600 seconds (`src/sase/default_config.yml`, `axe.routines.housekeeping.interval`). Digest files on disk match the inbox one-for-one (example: `~/.sase/axe/error_digests/digest_20261128_184653_24ad6ad4.txt`).

Each digest notification has a **unique** `dedup_key` of the form `axe-error-digest:<interval_id>`. Dedup is per interval, so a standing cause produces a new row every hour instead of a `+1` on one standing alert.

### Live TUI toasts (UTC in `tui_toasts.jsonl`)

The athena TUI session started 2026-11-28 13:05 UTC (08:05 EST) and stayed up overnight. Toast log, converted to EST:

| Toast UTC | EST | Severity | Message |
| --- | --- | --- | --- |
| 23:46:54Z | 18:46 | error | Axe: 1 error from 1 cause since 17:45 |
| 23:48:58Z | 18:48 | information | Telegram receiver is degraded … (network_degraded) |
| 00:47:55Z | 19:47 | error | Axe: 1 error from 1 cause since 18:46 |
| 01:50:27Z | 20:50 | error | Axe: 1 error from 1 cause since 19:47 |
| … hourly … | | error | same template |
| 10:59:42Z | 05:59 | error | Axe: 1 error from 1 cause since 04:58 |
| 11:59:53Z | 06:59 | error | Axe: 1 error from 1 cause since 05:59 |

No notification_rules set `sound: none` or `toast: false` for sender `axe` or action `ViewErrorReport`. Default delivery is toast shown, terminal bell, Telegram permitted (`src/sase/notifications/delivery.py`). That is the user-visible overnight storm.

I did not reconstruct whether `tg_outbound` actually pushed those rows to the phone. At 07:31 EST outbound was `unsent=0` / `reason=no_unsent_notifications`. The confirmed delivery surface is the athena TUI.

### This is not a one-night incident

Athena's prune `protection_unavailable` digests resumed **Nov 27 15:02 EST**, about an hour after `bbugyi200/roost` was created. From Nov 28 07:32 EST through this morning the TUI logged an axe error toast every hour. Last night is the sleep-hours slice of a ~36-hour standing alarm.

Nov 27 16:02 digest still mixed three causes (`gate_turn_reclaim`, prune, publication lock_busy). From the Nov 27 23:19 digest onward, overnight and this morning are prune-only except the Nov 28 09:36 digest, which also recorded one `agent_publication` `charged_item_error` for `bbugyi200.athena.1hq`.

---

## The digest body (what the toasts hide)

Latest overnight-adjacent sample, `digest_20261129_065952_c555fae6.txt` (1917 bytes; every 1917-byte file in this series is the same cause):

```
1 error from 1 cause (1 sample kept), 05:59–06:59

      1  housekeeping/artifact_run_prune  06:00–06:00  protection_unavailable
```

Subprocess summary (stable across the night):

- `candidates=25862` (later 25854), `selected=0`, `bytes=0`, `protected=25862`
- `empty_shards=14`
- `purged_batches=0`, `freed_bytes=0`
- `unavailable=2`
- `reason=protection_unavailable`
- `Structured job result: check_error`
- **Exit code 0**

Protection lines:

```
artifact_run_prune protection source unavailable: roost:beads (sidecars not connected on this machine)
artifact_run_prune protection source unavailable: roost:plans (sidecars not connected on this machine)
```

`~/.sase/artifact_retention.json` at 06:59 EST:

```json
"outcome": "protection_unavailable",
"sources_unavailable": [
  "roost:beads (sidecars not connected on this machine)",
  "roost:plans (sidecars not connected on this machine)"
]
```

So both ACE-run pruning **and** indexed artifact-file retention are paused on athena. Disk is not in pressure (`disk_pressure_episodes.json` is empty; `/` 74% of 875 GiB, 226 GiB free; `/tmp` 8.4 of 32 GiB). The pause is conservative, not an ENOSPC event.

The dedicated prune preview notification already exists and is **episode-deduplicated**. Athena has a dismissed `ViewReport` from Nov 27 14:58 EST:

> ACE run pruning is paused | 2 protection sources are unreadable; nothing will be pruned until they recover.

That is the right user-facing row. Last night's flood is a **second channel** (`error_digest`) that ignores that episode and re-toasts every housekeeping tick.

---

## Root cause: roost is managed and never inited

| Fact | Evidence |
| --- | --- |
| Project exists and is enabled | `sase project list` on athena: `roost (gh_bbugyi200__roost) enabled`, workspace `/home/bryan/projects/github/bbugyi200/roost/` |
| Spec | `~/.sase/projects/gh_bbugyi200__roost/gh_bbugyi200__roost.sase` (`PROJECT_NAME: roost`) |
| Managed flag | `roost/sase/sase.yml` contains only `is_sase_managed: true` |
| No local store record | no `roost/.sase/sdd-store.json` |
| Primary remote | `git@github.com:bbugyi200/roost.git`, created 2026-11-27T19:01:11Z, **public**, HEAD `07365bd chore: mark repository as SASE-managed` |
| Sidecar remotes | `gh repo list bbugyi200` names matching `roost`: `['roost']` only |
| Label semantics | `src/sase/core/_sidecar_protection_label.py`: `(sidecars not connected on this machine)` means `sdd_store_connected(primary) is False` |

Retention requires every enabled sase-managed project's beads and plans sidecars as protection sources and fails closed when one is missing (`docs/contribute/sdd-storage.md`, `src/sase/scripts/sase_chop_artifact_run_prune.py`). `artifact_run_prune` sets `result.status = "check_error"` whenever `plan.sources_unavailable` is nonempty, even when `selected=0`.

`sidecar_auto_sync` cannot finish this. Its connect leg clones remotes that already exist; it **never creates** a missing remote (`src/sase/_sidecar_auto_connect.py`). `auto_connect_sdd_store` raises `SddMaterializationError` with a `sase repo init` remedy when a required sidecar is `not_found` (`src/sase/sdd/_auto_init.py`). Recent `sidecar_auto_sync` ticks on athena report `connected=0 connect_failed=0 backed_off=27` and do not mention roost in retained logs: a failed connect is scheduled onto exponential backoff (cap 30 minutes) and does not page the user. The hourly prune digest is the only loud signal.

Commit `5922991` ("connect never-launched projects so artifact_run_prune stops failing closed") closed the *clone-existing-sidecars* gap. It does not cover *sidecars were never created*.

This is the Nov 8 `sase-spotify` story with the publication clone storm removed. Spotify is not in last night's prune output; its sidecars are no longer the unavailable pair.

```mermaid
---
title: "Why did athena toast the same axe error every hour last night?"
accTitle: "Overnight axe digest cascade"
accDescr: "An uninited roost project makes hourly prune fail closed; error_digest then creates a new toast each interval."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Are roost beads/plans remotes present?**`"}}
  INIT["`**sase repo init**<br/>Create sidecars`"]
  SCAN["`**artifact_run_prune**<br/>Hourly fail-closed scan`"]
  PREVIEW["`**ViewReport**<br/>One paused-prune row`"]
  DIGEST["`**error_digest**<br/>New row per interval`"]
  TOAST["`**TUI error toast + bell**<br/>Every hour overnight`"]
  Q1 -->|No| SCAN
  Q1 -->|Yes| INIT
  SCAN -->|"unavailable=2 selected=0"| PREVIEW
  SCAN -->|"status check_error"| DIGEST
  DIGEST -->|"dedup_key is interval id"| TOAST
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q1 decision
  class INIT,PREVIEW outcome
  class SCAN focus
  class DIGEST,TOAST risk
```

**Caption.** Missing roost sidecar remotes make the hourly prune job fail closed with nothing selected; `error_digest` then mints a new error toast each interval instead of `+1`ing the existing paused-prune report.

---

## Why the pipeline turns one gap into a night of toasts

Four independent behaviors, all present in current source:

1. **`check_error` on a successful fail-closed preview.** `sase_chop_artifact_run_prune.py` returns exit 0, then sets `status = "check_error"` if any protection source is unreadable. Housekeeping records that as a scheduler error.
2. **Hourly digest is per interval, not per standing cause.** `error_digest` rotates the counter and calls `notify_axe_error_digest`. Dedup key is `axe-error-digest:{interval_id}` (`src/sase/axe/error_digest.py`). A cause that is identical for 36 hours produces 36 inbox rows.
3. **Default announcement is loud.** No quiet-hours rule. Athena overlay only sets `telegram: false` for `tab: beads`. Axe error toasts keep toast + bell. `is_priority()` classifies `ViewErrorReport` as an *error* rather than a *priority* gate, but the TUI still logs them at `severity: error` and the notify JSON still shows `priority: true` for these rows.
4. **The quieter channel was already dismissed.** The Nov 27 `ViewReport` ("ACE run pruning is paused") is the episode-deduplicated preview. Dismissing it does not suppress later digest echoes of the same signature.

sase-1tz.2 / sase-1tz.2.1 landed truthful *within-interval* grouping ("1 error from 1 cause"). That is why last night's notes are honest one-liners rather than "100 errors". Cross-interval standing-alert behavior is still missing, so the inbox and TUI still page once an hour.

---

## Adjacent overnight and morning rows (not the flood)

These arrived on athena around the same night/morning and are **legitimate user-facing work**, not prune bugs.

### Telegram receiver timeout (18:48 EST)

Notification `40dcd2b7`, sender `telegram`, tags `telegram`, `receiver`, `error`. Notes: `network_degraded`, `TimedOut`, repeats summarized every 15 minutes, settles on recovery. Receiver log: entered `network_degraded`, recovered after 35–38 s. Dismissed. One toast. Not a standing outage.

A later `credential_unavailable` blip appears in the receiver log around the 06:05 service restart (bot token not visible to the new process for 1m 11s, then recovered). That matches a sase-update restart, not last night's hourly pattern.

### Morning roost closed-lid questions (06:13–07:03 EST)

Three `UserQuestion` gates from bead `tailnet-29.5.1.7` (Mac closed-lid expiry for the roost *daemon*, not the SASE project sidecars). Dismissed by the time of this snapshot. These are supervised hardware tests, not scheduler faults. They explain some 06:00-hour noise if Bryan was already awake; they do not explain 18:46–05:59.

### Morning completions and gates (06:17–07:26 EST)

Epic `bob-cli-rz` approval/launch, plan `wait_bead_status_per_key_fingerprint.md`, and agent-done toasts (`bob-cli-rz.1/2/3`, `tailnet-29.5.1.7`). Expected for work in progress.

### Afternoon remote-attention (not overnight)

Six unread `RemoteAttention` rows from apollo beads (`bob-cli-rt`, `bob-cli-qs`, `bob-cli-3w`, `sase-1w0`, `bob-cli-rs`, `bob-cli-rq`) arrived Nov 28 12:33–17:46 **UTC** (07:33–12:46 EST). They are real task-triage mirrors. They are not last night's hourly axe toasts.

### Publication `charged_item_error` (Nov 28 09:19 EST)

Digest `digest_20261128_093603_97f1086e.txt` cause 2, and a dismissed `agent-publication` row at 14:18 UTC:

> agent publication for `bbugyi200.athena.1hq` not acknowledged: required page exists without the requested primary revision (`sessions/bbugyi200.athena.1hq.md`, revision `af5b3fb1beec`)

Publication lumberjack this morning: `errors_encountered: 0`. One-off, not the overnight series. Still a real publication-protection miss if that agent page should exist.

---

## Host context that is real and not the toast flood

| Observation | Why it matters |
| --- | --- |
| `sase` binary mtime 06:04:50 EST; `sase.service` restarted 06:05:05 EST | Explains the 06:05 journal stop/start and the scheduler "code swap" storm. Previous unit: 14h CPU, **12.5 GiB memory peak**, 861 MiB swap peak. |
| Scheduler log | Many `Routine '…' stopped after a code swap`; `run_every` and `telegram` exited `code -9` (SIGKILL) during the swap. Known update-overlap class from the Nov 19 audit (sase-1tz.3). |
| Current service | 0.19.0, pid 368992, memory 5.2 GiB (peak 8.8 GiB in 1.5 h). System swap still **13 GiB used** of 63 GiB. |
| `timedatectl` on athena | Warns RTC is kept in local time. Harmless for this toast series (timestamps are consistent EST); worth fixing as clock hygiene. |
| Load ~4.7–6.3 at 07:26 EST | Busy home server, not an outage. |
| Empty ACE-run shards | 14 empty shards reported every prune pass; they are not removed while protections are unreadable. |

Apollo's inbox did not carry these hourly axe rows. Investigating "athena notifications" from apollo's `sase notify list` alone would have missed the incident.

---

## What is *not* last night's problem

- **sase-spotify publication clone storm** (Nov 8 research): not present in Nov 28–29 prune or publication status.
- **Disk pressure / ENOSPC**: no disk_pressure notifications; 226 GiB free.
- **Held-workspace +1 loop** from the Nov 19 audit: not in this overnight sender mix.
- **Cron**: `cronctl status athena` produced no extra signal in this pass; overnight rows are all SASE service/TUI.
- **Agent-done spam**: overnight window is axe + one telegram row; completions cluster after 06:00.

---

## Recommended response

### Immediate (ops, minutes, on athena)

1. Init roost sidecars:

   ```bash
   cd ~/projects/github/bbugyi200/roost
   sase repo init
   ```

   Confirm beads/plans/agents remotes exist (`gh repo list bbugyi200 | rg roost`). Then:

   ```bash
   sase axe job run artifact_run_prune
   ```

   Expect `unavailable=0` and no new `protection_unavailable` digest on the next housekeeping tick.

2. If init must wait: `sase project disable roost`. Disabled projects drop out of the protection scan. Re-enable after init.

3. Optional until the code fixes land: an athena overlay rule that sets `toast: false` and `sound: none` for `sender: axe` during sleep hours, or permanently for repeating `protection_unavailable` notes. Rules change announcement only; the rows still store.

### Product / code (so the next new project cannot do this)

Shared backend pieces belong in `sase_core` with binding coverage; Python chops stay thin adapters.

1. **Standing error-digest alerts.** Key digest notifications by `(job, signature)`, not `interval_id`. Repeats `+1` the open row; a new interval with the same cause does not toast. Honor dismissal of the matching `ViewReport` prune-paused row.
2. **Init-pending is a first-class state.** A managed project without materialized sidecars should not be "enabled and quiet." One durable notification with the exact `sase repo init` command; `sase doctor` WARN; do not treat connect-leg `not_found` as a silent backoff.
3. **Stop paging fail-closed zero-reclaim previews through `error_digest`.** Keep `check_error` (or a dedicated warning status) for logs and doctor. User announcement should be the existing episode-deduplicated `ViewReport` only, especially when `selected=0` and `bytes=0`.
4. **Quiet hours.** First-class `ace.notification_rules` support for time windows, or a documented overlay example. Athena currently has no overnight mute.
5. **Connect-leg visibility.** When `auto_connect_sdd_store` raises "sidecar not_found", increment a standing `connect_failed` / `init_required` counter that the digest (or a single non-hourly notify) can show once. Today's `connected=0 connect_failed=0` hides roost.

---

## Ranked issues to consider addressing

Ranked by (user-visible overnight impact × is it a real defect × can it recur). Ops items are listed first when they stop the paging today.

1. **Init roost sidecars on athena (or disable the project until then).** Real missing `roost--beads` / `roost--plans`. This is the only change that stops the next toast without a code deploy. Confidence: high.

2. **Make error digests standing alerts, not hourly new toasts.** Last night was twelve identical error bells because `dedup_key` is the interval id. sase-1tz.2 made the *line* honest; it did not make the *cadence* quiet. Confidence: high. This is the defect that turned a fail-closed preview into a sleep-interrupting flood.

3. **Do not dual-announce prune `protection_unavailable`.** The Nov 27 `ViewReport` already said pruning is paused. Digest echoes of the same signature, after that row was dismissed, are redundant paging. Confidence: high.

4. **Treat "managed, remotes missing" as init-pending, not as a silent connect-leg backoff.** `sidecar_auto_sync` cannot create remotes; prune then becomes the pager. Same class as Nov 8 sase-spotify, minus the clone loop. Confidence: high.

5. **Add quiet hours (or an athena overlay) for axe error toasts.** Zero rules cover sender `axe`. Default is toast + bell all night. Confidence: high that this is why the machine felt loud; medium as a product feature versus a local overlay.

6. **Publication revision miss for `bbugyi200.athena.1hq`.** One `charged_item_error` Nov 28 09:19 EST; publication is idle now. Repair or park that page so it cannot re-enter a digest. Confidence: medium (one sample, currently quiet).

7. **sase-1w0 — Services (Axe) cached j/k p95 over 16 ms on athena.** Open CI bead, remote-attention on Nov 28 afternoon. Unrelated to overnight toasts; still a legitimate athena-local test failure. Confidence: high that the bead is real, low that it caused last night's notifications.

8. **Update-overlap SIGKILL / code-swap storm at 06:05 EST.** `run_every` and `telegram` exited -9; token blip `credential_unavailable`. Matches sase-1tz.3 leftover. Confidence: high that it happened; medium urgency (service recovered).

9. **sase.service memory/swap on athena.** 12.5 GiB peak over the previous 14 h unit; 13 GiB system swap still in use. Overlaps the Nov 19 TUI-stall audit. Not the toast generator; it is why overnight load on this host stays expensive. Confidence: high measurement, medium as a follow-up vs the toast fix.

10. **Telegram `network_degraded` timeouts.** One 35 s blip at 18:48 EST, recovered. Rate-limit already summarizes repeats every 15 m. Watch for a pattern; do not prioritize over 1–5. Confidence: high that it is transient.

11. **Fourteen empty ACE-run shards left in place.** Harmless while fail-closed; they should drain after roost init. If they remain with `unavailable=0`, that is a separate retention bug. Confidence: medium.

12. **Athena RTC in local time.** `timedatectl` warning. Not implicated in this series. Cheap hygiene. Confidence: high that the warning is real, low impact.

13. **Remote-attention duplicate/unread pile from apollo beads.** Six unread rows still sitting on athena from yesterday afternoon. Hygiene from the Nov 19 audit (stable dedup key). Not last night's bells. Confidence: medium.

---

## Confidence and open questions

- **High:** last night's user-visible flood is the hourly roost prune digest, toasted on the live athena TUI.
- **High:** roost sidecars were never created; fail-closed prune is working as designed; the announcement path is the defect.
- **High:** apollo's inbox is the wrong place to debug athena overnight noise.
- **Medium:** whether Telegram also delivered the axe rows to the phone. Overlay allows it; outbound was idle by 07:31 EST.
- **Medium:** whether connect-leg has been raising `SddMaterializationError` on a 30-minute backoff (retained job logs do not currently mention roost).
- **Not done:** no beads filed, no init run, no overlay edit, no notifications dismissed.

## Sources

- Athena `sase notify list -j -l 500 --all` at ~07:26 EST 2026-11-29
- Athena `~/.sase/axe/error_digests/digest_20261128_*.txt` and `digest_20261129_0*.txt`
- Athena `~/.sase/logs/tui_toasts.jsonl`
- Athena `~/.sase/artifact_retention.json`
- Athena `sase notify rules` / `~/.config/sase/sase_athena.yml`
- Athena `journalctl --user -u sase.service`, `sase service status`, scheduler proc log
- `gh repo view bbugyi200/roost`, `gh repo list bbugyi200`
- Workspace source: `src/sase/scripts/sase_chop_artifact_run_prune.py`, `src/sase/scripts/sase_chop_error_digest.py`, `src/sase/notifications/senders.py`, `src/sase/_sidecar_auto_connect.py`, `src/sase/sdd/_auto_init.py`, `src/sase/core/_sidecar_protection_label.py`, `src/sase/default_config.yml`
- Prior research: `research:202611/athena_error_digest_spotify_sidecar_storm/athena_error_digest_spotify_sidecar_storm.md`, `research:202611/apollo_athena_sase_notification_and_log_audit/apollo_athena_sase_notification_and_log_audit.md`
- Beads: sase-1tz (closed digest/prune hygiene), sase-1rs / sase-1rs.11 (spotify onboarding still in progress, not last night's cause), sase-1w0 (open, afternoon attention only)
