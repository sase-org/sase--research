# Athena's overnight notifications: a half-onboarded `roost` project paging hourly, one amplifier bug, and the real issues hiding behind the noise

> **Research query:** I received a lot of SASE notifications on my athena machine last
> night — help me track down any and all legitimate issues related to these
> notifications, and end with a ranked list of issues I should consider addressing.

![Infographic for the athena notification investigation: how an enabled roost project with no sidecar repositories makes retention fail closed and, with a fresh digest key every hour, produces repeated inbox rows, bells, and Telegram pushes; the 13 overnight digests, 39 digests since Nov 27, and 84 failed sidecar connection attempts; the recommended actions; and the verified faults behind the noise](athena_roost_sidecar_notification_storm_infographic.png)

## Bottom line

All five researchers independently converged on the same answer, and the lead's
verification confirms it is still live this morning:

- **The overnight flood was one standing failure re-announced every hour.** Between
  18:46 Nov 28 and 06:59 Nov 29, athena delivered
  **[13 hourly axe error digests](#what-last-night-actually-contained)**
  (each a priority inbox row, TUI error toast + bell, and Telegram push), every one
  reporting the same single cause: `housekeeping/artifact_run_prune` →
  `protection_unavailable` for `roost:beads` and `roost:plans`. The only other
  overnight row was a 35-second Telegram receiver blip that self-recovered. The
  morning rows (06:13 onward) were legitimate interactive work.
- **Root cause: the new `roost` project is
  [half onboarded](#root-cause-in-a-half-onboarded-roost-project).** A gated
  `sase project create --setup` run by a `tailnet` epic agent (bead `tailnet-29.2`,
  Nov 27 14:01) created `bbugyi200/roost`, marked it `is_sase_managed: true`, and
  enabled it — but never ran `sase repo init`, so **none of the `roost--*` sidecar
  repos exist on GitHub**. Artifact retention requires every enabled managed project's
  beads and plans sidecars as protection sources and correctly fails closed. The storm
  started Nov 27 15:02 — **39 digests so far, still firing** (lead re-verified at
  ~07:35: latest digest 06:59 unchanged, `gh repo list` still shows only `roost`, the
  connect step is at 84 failures with the next retry queued).
- **A notification-design defect is
  [the amplifier](#error-digests-have-no-memory-of-standing-causes).** Each hourly
  digest gets a fresh dedup key (`axe-error-digest:<interval_id>`), so one unchanged
  condition becomes a new priority notification every hour — even though the
  episode-scoped "ACE run pruning is paused" `ViewReport` (dismissed Nov 28 07:17)
  already owns this exact signal. The precise remedy ("repo does not exist; run
  `sase repo init`") was logged 84 times by the sidecar connect step but never reaches
  any notification; the digest's label ("sidecars not connected on this machine")
  points at the wrong fix.
- **This is the third half-onboarded-project storm this month** (`body` Nov 7,
  `sase-spotify` Nov 7–8, now `roost`), so the onboarding gap is systemic, not a
  one-off.
- **Behind the noise sit [verified silent faults](#verified-secondary-defects)**: the
  bob-cli plans primary wedged diverged since Nov 27 (tracked by bead `sase-1vu`), the
  [sase plans primary](#sidecar-sync-status) skipped as dirty **1,517** consecutive
  times over one orphaned untracked file, a remote-attention federation bug that
  bypasses the `quiet-task-beads-telegram` rule and re-pushed one bead to Telegram four
  times, publication standing alerts that never auto-dismiss after clearing, and a
  latent mixed-timezone string-comparison bug in `sase-core`'s notification tabs.

```mermaid
---
title: "Why did one half-onboarded project page you every hour?"
accTitle: "Roost notification causal chain"
accDescr: "A gated project create skipped repo init, so roost has no sidecar repos; hourly retention fails closed and each hourly digest becomes a new Telegram push, while the precise remedy stays in a log."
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
  PUSH["`**Telegram push + TUI bell**<br/>39 digests, 13 overnight`"]
  CONNECT["`**Sidecar connect step**<br/>84 failures, every 30 min`"]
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

_Figure 1 (carried from the `__cld` report, counts updated). One skipped
`sase repo init` makes retention fail closed every hour; each hourly digest becomes a
fresh Telegram push and TUI bell, while the only component that knows the remedy
writes it to a log nobody is paged about._

**About this report.** Consolidated report, 2026-11-29. Lead synthesis of five
independent researcher reports (`__cdx`, `__cld`, `__grk`, `__mus`, `__gem`, siblings in
this directory; see [sources and provenance](#sources-and-provenance)) plus the lead's
own verification pass (live athena state re-checked ~07:35 EST; every
single-researcher code claim verified in source; bead states re-read). Times are EST
(UTC−05:00) unless marked Z.

## What last night actually contained

Canonical overnight window (18:00 Nov 28 → 07:00 Nov 29), reconciled across all five
reports (sources: `sase notify list -j --all`, `~/.sase/telegram/outbound_debug.log`,
`~/.sase/logs/tui_toasts.jsonl`, digest files):

| Category | Rows | Verdict |
| --- | ---: | --- |
| Axe `ViewErrorReport` hourly digests (18:46 → 06:59) | 13 | One recurring failure (roost) × one delivery defect ([root cause](#root-cause-in-a-half-onboarded-roost-project), [amplifier](#error-digests-have-no-memory-of-standing-causes)) |
| Telegram receiver `network_degraded` (18:48:58, recovered 18:49:33) | 1 | Benign transient; flap-noise polish only ([not issues](#not-issues)) |
| Morning work 06:13–07:26: roost closed-lid hardware questions (`tailnet-29.5.1.7`), plan/epic approvals (`bob-cli-rz`), agent completions | ~9 | Legitimate interactive workflow, not noise |

Window-count differences between the reports (12 vs 13 vs 14) are purely
window-definition differences; the 17:45 digest precedes 18:00 and the 06:59 digest is
the 13th in-window row. Read-state differences are also reconciled: the digests sat
unread all night and were batch-marked read at 07:19:35 (`"Marked 25 notifications
read"` in the toast log, per `__gem`).

The six unread `remote-attention` task-triage rows and the bead-triage gates arrived
Nov 28 **daytime**, not overnight — they are real backlog
([daytime backlog](#daytime-task-triage-backlog)) but did not ring overnight.

## Root cause in a half-onboarded roost project

**Roost is enabled and managed with no sidecar repos.** Established independently by
all five researchers and re-verified live by the lead:

- **Creation path:** the onboarding journal
  (`~/.sase/project_onboarding/journals/bbugyi200-roost-1c1a58fd8789.json`) shows the
  gated create ran `create_remote`, `checkout`, and `manage` and finished `complete` —
  with no init step. The CLI/gated path only *prints* the follow-up init command
  (`src/sase/project_onboarding/_apply_run.py:368-370`); only the TUI wizard actually
  hands off to init. The creating agent (`tailnet-29.2`) verified
  "`sase repo open roost` resolves" and recorded no init follow-up.
- **Resulting state:** `bbugyi200/roost` exists (public, HEAD `07365bd`
  "mark repository as SASE-managed"); `gh repo list bbugyi200` shows **no**
  `roost--beads`, `--plans`, `--agents`, `--research`, or `--attachments`. Roost is
  enabled ("enabled (defaulted)") and launchable on athena; apollo does not register
  it and is unaffected. All roost work so far ran through `tailnet` agents opening it
  as an external repo, so the first-launch sidecar-connect path never ran.
- **Why automation can't heal it:** `sidecar_auto_sync`'s connect leg
  (`src/sase/_sidecar_auto_connect.py`, added in `5922991bcf` after the spotify storm)
  clones sidecars that already exist and **never creates remote repos**. It has failed
  84 consecutive times (`gh_bbugyi200__roost:__connect__` in
  `sidecar_auto_sync_schedule.json`), logging the exact remedy each time — "GitHub
  sidecar repository bbugyi200/roost--plans does not exist; run `sase repo init` in
  /home/bryan/projects/github/bbugyi200/roost" — to
  `~/.sase/axe/logs/lumberjack-sidecar_sync.log` only. Connect failures never fail
  the job (`connected=0 connect_failed=…` with overall `ok`), so nothing pages.
- **Why retention fails closed:** `collect_ace_run_retention_protections`
  (`src/sase/core/agent_artifact_run_protection.py`) requires beads+plans for every
  enabled managed project; the unmanaged exemption (`src/sase/sdd/store.py:163`)
  applies only when `is_sase_managed` is definitively false. With both sources
  unavailable, every pass reports `candidates=25862 selected=0 protected=25862
  unavailable=2`, the chop sets `check_error`
  (`src/sase/scripts/sase_chop_artifact_run_prune.py:122`), and the digest fires.
- **Blast radius beyond the noise** (all fail quietly): artifact-file retention
  (`no_op · protection_unavailable`), `bead_stale_cleanup`
  (`no_op · incomplete_inventory`, 274 stale task beads pending), roost issue
  mirroring (`no_canonical_bead_store`), expired run-trash purge
  (`blocked=protection_unavailable`; ~26 MB / 5 batches frozen since Nov 27 13:59),
  and a hidden `agents_sync.clone` loop retrying the nonexistent `--agents` repo.
  **Disk is not under pressure** (athena `/` ~74–75% used, ~226 GiB free), so this is
  correctness and noise, not an emergency.
- **Precedent:** same shape as `body` (Nov 7, brief) and `sase-spotify` (Nov 7–8; see
  `research:202611/athena_error_digest_spotify_sidecar_storm/…`). The fixes landed
  since (`5922991bcf` connect-only auto-connect, `b0de76422d` unmanaged silencing)
  do not cover "managed, but sidecars never created."

## How to repair roost on athena

Run the repair on athena, in a real terminal. Per `__cld`'s preview, with one important
pre-step the other reports missed:

1. **Fast-forward the stale primary first** — the athena checkout sits at `07365bd`
   while origin is 21 commits ahead (including roost's `sase memory init`):
   `git -C ~/projects/github/bbugyi200/roost pull --ff-only` (working tree clean).
   Skipping this makes `sase init -p roost -c` want to regenerate memory files that
   conflict with origin.
2. `cd ~/projects/github/bbugyi200/roost && sase repo init`, accepting creation of the
   missing sidecars. **Visibility follows the primary, so the new sidecars will be
   PUBLIC** — consistent with `sase`/`bob-cli`/`actstat`, but confirm you want a
   public `roost--agents` before accepting. This needs a human terminal: `-y` cannot
   authorize creating missing provider repos.
3. Verify: next hourly `artifact_run_prune` (or `sase axe job run artifact_run_prune`)
   ends with `unavailable=0`; the `roost:__connect__` schedule entry disappears; the
   14 empty shards and the 5 expired trash batches drain. (If `unavailable=0` and the
   empty shards persist, that is a separate retention bug — `__grk`.) Do not expect
   25,862 directories to be reclaimed; that is the candidate count, not a measured
   deletable backlog (`__cdx`).

**Stopgap** if you don't want roost as a SASE project on athena yet:
`sase project disable roost` — retention only demands sources for *enabled* managed
projects, and tailnet agents still reach roost as a linked/external repo.

## Error digests have no memory of standing causes

**This is the amplifier.** Verified in source by three researchers and the lead
(`src/sase/axe/error_digest.py:34`, `src/sase/notifications/senders.py:182-196`):
digest dedup is `axe-error-digest:<interval_id>`, unique per hour, so an unchanged
40-hour-old condition mints a new priority row, toast, bell, and Telegram push every
hour. [The standing-cause memory diagram](#figure-standing-cause-memory) contrasts
today's two announcing channels with a proposed single `(job, signature)` row that
honors the preview's dismissal and clears on recovery instead of minting hourly
priority rows.

<div id="figure-standing-cause-memory">

```mermaid
---
title: "How would standing-cause memory change paging?"
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 150
---
flowchart LR
  subgraph TODAY["Today: two channels"]
    direction TB
    TCAUSE["`**Unavailable sources**<br/>Retention pauses`"]
    TPREVIEW["`**Preview row**<br/>Quiet +1; dismissal respected`"]
    TDIGEST["`**Hourly digest**<br/>Fresh interval key`"]
    TPAGE["`**New priority row**<br/>Toast, bell, Telegram`"]
    TCAUSE -->|publishes| TPREVIEW
    TCAUSE -->|sets check_error| TDIGEST
    TDIGEST -->|every hour| TPAGE
  end
  subgraph PROPOSAL["Proposed: one standing row"]
    direction TB
    PCAUSE["`**Same cause**<br/>Key: job + signature`"]
    PALERT["`**Standing row**<br/>Honors episode dismissal`"]
    PCLEAR["`**Standing row**<br/>Cleared`"]
    PCAUSE -.->|opens once| PALERT
    PALERT -.->|"repeat: +1"| PALERT
    PALERT -.->|recovery| PCLEAR
  end
  TODAY ~~~ PROPOSAL
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class TCAUSE,TPREVIEW focus
  class TDIGEST,TPAGE risk
  class PCAUSE,PALERT,PCLEAR outcome
  class PCAUSE,PALERT,PCLEAR proposed
  style TODAY fill:none,stroke:#3B78C2
  style PROPOSAL fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Today both channels announce unavailable sources; proposed standing-cause memory updates one row, honors dismissal, and clears it on recovery._

</div>

Three compounding details:

- **Dual announcement.** The episode-scoped prune preview `ViewReport`
  ("ACE run pruning is paused", `dffc5bb1…`, opened Nov 27 14:58) already owns this
  signal — it `+1`'d quietly 15 times and respected dismissal. The digest channel
  ignores that episode entirely, so dismissing the right row does nothing about the
  hourly bells.
- **`check_error` on a working fail-closed preview.** The prune chop exits 0 but sets
  `check_error` whenever sources are unavailable, feeding the digest even though
  `publish_run_prune_preview()` already alerted. (`__gem` argues `check_error` should
  be reserved for unexpected errors once the preview notification succeeds.)
- **Wrong remedy text.** `unavailable_sidecar_label()`
  (`src/sase/core/_sidecar_protection_label.py`) guesses "sidecars not connected on
  this machine" whenever no store record exists — correct for never-launched
  projects, wrong for roost, whose repos don't exist. The connect step knows the real
  remedy but only counts failures.

SASE already has the right pattern in two places (`agent_publication` standing alerts;
the Telegram plugin's degraded notice): open one standing row per `(job, signature)`,
`+1` repeats, clear on recovery. Per `decisions:rust-core-required`, shared
incident/dedup semantics belong in `sase-core` with thin Python adapters. Note the
closed `sase-1tz.2` work made digest *content* truthful ("1 error from 1 cause");
cross-interval cadence was explicitly not covered.

## Verified secondary defects

These are single-researcher findings the lead confirmed. They came from one report each
(mostly `__gem`), so the lead re-verified every one in source before ranking them.

### Remote-attention echoes bypass the Telegram quiet rule

**Remote-attention echoes git-synced bead gates and bypasses your Telegram rule.**
Confirmed in `sase-core/crates/sase_core/src/fleet_attention.rs:664-671`
(`TaskTriage`/`BeadSnooze`/`FlagTriage`/`BeadStaleCleanup` export as fleet `Gate`)
and `src/sase/dispatch/attention_inbox.py:386,410` (remote rows hardcode
`panel="attention"` and `attention` tags, so `quiet-task-beads-telegram`
(`tab: beads`) cannot match). Effect on Nov 28: 6 `apollo:` rows duplicating beads
athena already had locally — 3 of them for beads *filed on athena itself* — and
**9 Telegram sends**, including 4 for `bob-cli-rq` alone because
`_refresh_existing_notification` (attention_inbox.py:442-457) resets
`read=False, dismissed=False, resurfaced_at=…` whenever the revision changes, and
the revision hashes the summary text, which each `[+N]` corroboration changes.
37/39 recent remote-attention rows on athena are these echoes (`__gem`).
[The remote-attention echo diagram](#figure-remote-attention-echo) traces how one bead
keeps pushing: the exported gate's attention metadata bypasses the beads-tab quiet rule,
and each corroboration changes the revision and resurfaces the row.

<div id="figure-remote-attention-echo">

```mermaid
---
title: "Why does one bead keep triggering remote pushes?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 24
    wrappingWidth: 200
---
flowchart TD
  BEAD["`**Bead gate**<br/>Already available locally`"]
  EXPORT["`**Fleet Gate**<br/>Exports the bead gate`"]
  CORROBORATE["`**Later corroboration**<br/>Summary gains [+N]`"]
  REVISION["`**Changed revision**<br/>Summary hash changes`"]
  RESET["`**Refresh remote row**<br/>Reset read and dismissed`"]
  ROW["`**Remote attention row**<br/>Forced attention panel and tags`"]
  PUSH["`**Telegram push**<br/>Repeated for the same bead`"]
  BEAD -->|exported as| EXPORT
  EXPORT -->|initial arrival| ROW
  CORROBORATE -->|changes| REVISION
  REVISION -->|triggers| RESET
  RESET -->|resurfaces same row| ROW
  ROW -->|bypasses beads-tab quiet rule| PUSH
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class BEAD,EXPORT,CORROBORATE,REVISION focus
  class RESET,ROW,PUSH risk
```

_Either export or corroboration can trigger a remote push; attention metadata bypasses the beads-tab quiet rule._

</div>

### Publication standing alerts never auto-dismiss

**Publication standing alerts never auto-dismiss after clearing.** Confirmed:
`_append_cleared_plus_one` (`src/sase/agents_sync/publication_standing.py:661-673`)
appends "cleared at …" but never calls `mark_dismissed()` (unlike the Telegram
plugin's `_settle_notice`). That is why `657c5c03` (Nov 28 09:18 `charged_item_error`
for `bbugyi200.athena.1hq`, self-cleared in 7 minutes) sat undismissed for 22
hours. Related noise: standing alerts open on attempt 1 even for 5–10-minute
self-healing races (`lock_busy`, first-attempt `charged_item_error` — 3 instances
Nov 27–28, all cleared within 10 minutes), and each transition also increments
`summary.errors`, double-announcing through the axe digest.
[The publication alert-clearing diagram](#figure-publication-alert-clearing) shows why a
recovered fault leaves two traces: clearing only appends text, so the alert stays
undismissed, while opening and clearing each feed the axe digest.

<div id="figure-publication-alert-clearing">

```mermaid
---
title: "Why can a recovered publication fault leave alerts?"
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 22
    wrappingWidth: 200
---
flowchart TD
  FAILURE["`**Publication failure**<br/>First attempt`"]
  OPEN["`**Standing alert**<br/>Opens immediately`"]
  CLEARED["`**Standing alert**<br/>Appends cleared-at text`"]
  VISIBLE["`**Standing alert**<br/>Remains undismissed`"]
  DIGEST["`**Axe error digest**<br/>Also announces transitions`"]
  FAILURE -->|opens| OPEN
  OPEN -->|problem recovers| CLEARED
  CLEARED -->|no dismissal call| VISIBLE
  OPEN -->|opening adds an error count| DIGEST
  CLEARED -->|clearing adds an error count| DIGEST
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class FAILURE,OPEN focus
  class CLEARED outcome
  class VISIBLE,DIGEST risk
```

_Either opening or clearing feeds the digest; the recovered publication alert remains undismissed because clearing only appends text._

</div>

### Mixed-timezone timestamp comparison in sase-core

**Mixed-timezone lexicographic timestamp comparison in sase-core.** Confirmed:
`notifications/tabs.rs:248-253` (`is_smaller`: `candidate < current` on raw
strings) and `donation_wins` (`cursor > current`) compare RFC3339 strings while
senders mix `-05:00` (axe, bead, plan…) and `+00:00` (remote-attention,
agent-publication, telegram, Rust `resurfaced_at`). A UTC row sorts ~5 hours into
the future for tab oldest-age/icon/color selection. Latent, cosmetic-to-minor, but
a real bug; the fix is to parse to instants as `store.rs` already does.

## Silent sidecar faults and the daytime backlog

### Sidecar sync status

Verified live this morning:

| Role | Counter now | Cause | Status |
| --- | ---: | --- | --- |
| `gh_bbugyi200__roost:__connect__` | 84 | sidecar repos don't exist | [root cause](#root-cause-in-a-half-onboarded-roost-project) |
| `gh_sase-org__sase:plans` | **1,517** (+1 overnight) | one orphaned untracked file, `202610/closed_bead_launch_attach.plan-decisions.json` (Oct 16); any local change ⇒ `dirty` skip | untracked by any bead; checkout currently level with origin only because writers push through it |
| `gh_bobs-org__bob-cli:plans` | 82 | `[ahead 2, behind 63]` — the same plan archived twice 84s apart (add/add conflict); TUI aborted the rebase **467** times since Nov 27 15:08 | **already tracked: bead `sase-1vu` (READY, large)** with full root-cause; manual unwedge (reset to `origin/main`; local commits look redundant) still needed |

The systemic defect all three rows share: skip/failure counters accumulate in a JSON
state file while the job reports `ok` — nothing escalates at any threshold. Possibly
related existing bead: `sase-1sz` (nested plans checkouts); also the stray nested
`sase/repos/plans` clones (athena bob-cli research sidecar, apollo research sidecar)
that cause the "Refusing to replace mismatched SDD sidecar clone" warning on every
`sase repo open research` — the lead reproduced that warning during this very task.

### Daytime task-triage backlog

Real work, not noise. All states re-checked where the reports disagreed:

- **`bob-cli-rq`** (cabinets-chrome test): **fix already landed.** Lead re-read the
  bead: note #1 (Nov 29 06:38, `bob-cli-rz.1`) records the chrome test updated to the
  new closed-cabinet contract, 10,502 tests / 0 fail, plugin 1.177.0 synced. The
  `__mus` "needs a product decision" framing is outdated; remaining work is verifying
  the bob-plugins commit landed and closing the bead.
- **`bob-cli-rt`** (Gmail REOPEN LOG classified as authored note): strongest open
  product bug — corrupts stored note structure across layout, first-requirement,
  tidy, merge, split; independently corroborated; spans Rust + JS twins.
- **`bob-cli-qs`** (Today 🍅 marks absent in real Obsidian Reading view): reproduced
  with real-vault evidence; root cause unlocalized; mocked-DOM tests pass, so real
  acceptance coverage is required.
- **`sase-1w0`** (Services j/k p95 34–39 ms vs 16 ms budget on athena): sound
  measurements on clean trees; profile before touching the budget.
- **`bob-cli-3w`** (ranker CPU-clock seam flake, +32 since Oct 3): current failure is
  the parked-wait CPU-accounting seam, not the original cold-start issue; de-flake or
  quarantine.
- **`bob-cli-rs`** (hotkeys doc at 5,991/6,000 words): preventative maintenance,
  lowest urgency.

### Publication backlog

Historical, not overnight. Doctor inspection (read-only, `__cdx`/`__gem`): ~3,883
outbox request rows — 3,823 quarantined (119 groups), 18 retired (17 groups), 1,336
stale requested revisions, 10 enforced content blocks, 52 stale scanner blocks awaiting
revalidation; zero active alerts or stalled requests. The specific overnight-adjacent
incidents all self-recovered. This is archival-completeness debt: sample and classify,
then use the supported repairs (`sase agent sync --repair-revisions` / `--drop-retired`
/ `--retry-quarantined` previews). `decisions:agents-sync-publish-only` rules out any
import-based repair. Existing beads: `sase-1qh` (in_progress), `sase-1rc`, `sase-1u5`.

## Not issues

Excluded with evidence:

- **Telegram receiver blip** (18:48:58 → recovered after 35 s, auto-dismissed). Log
  shows 4 such 35–38 s flaps total; the only defect is polish —
  `DegradedTracker.record_failure()` raises and pushes on failure **count 1** with no
  grace window, so you get a Telegram push saying Telegram is unreachable ~31 s
  before it self-heals.
- **Roost closed-lid hardware questions** (06:13–07:03): supervised Mac expiry test
  for `tailnet-29.5.1.7`, answered interactively ("Yes, briefly" explains the one
  `lid=OPEN` sample); closed 07:12 with expiry evidence.
- **Plan/epic approvals, agent completions**: normal workflow.
- **Stranded-looking tailnet phases**: `.6` RUNNING, `.7`/`.8` WAITING on
  dependencies — progressing, no relaunch needed.
- **sase-spotify**: not in any Nov 28–29 digest; its storm is over.
- **Disk pressure**: none (226 GiB free, no disk_pressure episodes).
- **06:05 service restart artifacts** (code-swap SIGKILLs, 71 s token blip): known
  update-overlap class (sase-1tz.3), recovered; listed under hygiene below, not as an
  overnight cause.

## Ranked issues to consider addressing

Ranked by (live user impact × confidence × recurrence risk). Ops first where they
stop the paging today; code fixes follow `decisions:rust-core-required` placement.
No new beads were filed by the swarm (to avoid five-way duplicates); items below
without an existing bead need one if you adopt them.

1. **[Finish roost's onboarding on athena](#how-to-repair-roost-on-athena)** —
   `git pull --ff-only` in the roost primary, then `sase repo init` (confirm PUBLIC
   sidecar visibility), or `sase project disable roost` as a stopgap. Caused 13/13
   overnight error pushes and 39 digests over 40 hours; silently blocks run pruning,
   file retention, trash purge, bead stale-cleanup, and roost issue mirroring. High
   confidence; still live at 07:35 this morning. No existing bead.
2. **[Give axe error digests standing-cause memory](#error-digests-have-no-memory-of-standing-causes)**
   — key by `(job, signature)`, `+1` unchanged causes, clear on recovery, honor the
   episode `ViewReport`'s dismissal, and stop setting `check_error` for an
   already-published fail-closed preview. This is the amplifier that turns any future
   persistent condition into hourly overnight bells; third storm this month. High
   confidence. No existing bead (closed `sase-1tz.2` covered digest content only).
3. **[Close the systemic onboarding gap](#root-cause-in-a-half-onboarded-roost-project)**
   — gated/agent `project create --setup` must not leave an enabled managed project
   without sidecar repos: run the non-TTY init leg in the gate, or add an explicit
   *init-pending* state that retention, mirroring, and stale-cleanup skip, plus one
   actionable standing alert carrying the connect step's real remedy (today it is
   logged 84× while the digest names the wrong fix). High confidence; prevents storm
   #4. No existing bead.
4. **[Fix the remote-attention echo/federation bugs](#remote-attention-echoes-bypass-the-telegram-quiet-rule)**
   — stop exporting git-replicated bead gates as fleet attention (or dedupe against
   local rows), carry origin panel/tab metadata so `quiet-task-beads-telegram`
   applies, and stop resurfacing on corroboration-count-only summary changes. Verified
   in source; bypassed your explicit quiet rule with 9 Telegram sends in one day (4
   for one bead). Mostly sase-core work. No existing bead (`sase-1ul` is a different
   remote-attention bug).
5. **[Unwedge the two plans primaries and add sync escalation](#sidecar-sync-status)**
   — prioritize existing bead `sase-1vu` (bob-cli double-archive; manual reset to
   `origin/main` unblocks today), commit or delete the orphaned
   `closed_bead_launch_attach.plan-decisions.json` (sase plans, 1,517 skips), find
   what writes plan-decisions files without committing, and raise a standing alert
   after N consecutive skips per role so the next wedge can't hide behind
   `status: ok` for weeks.
6. **[Publication standing-alert hygiene + backlog triage](#publication-standing-alerts-never-auto-dismiss)**
   — auto-dismiss on clear (`_append_cleared_plus_one`), defer opening until attempt
   ≥ 2 for self-healing races, stop double-counting transitions into the digest, then
   run the supported repair previews over the
   [stale outbox](#publication-backlog) (1,336 stale revisions, 119 quarantined
   groups) with `sase-1qh`/`sase-1rc`/`sase-1u5`.
7. **[Work the daytime bead backlog in this order](#daytime-task-triage-backlog)** —
   `bob-cli-rt` (REOPEN LOG data integrity), `bob-cli-qs` (missing Today marks),
   `sase-1w0` (j/k p95 profiling), `bob-cli-3w` (de-flake parked-wait CPU seam), and
   close `bob-cli-rq` after verifying `bob-cli-rz.1`'s landed fix; `bob-cli-rs` when
   convenient.
8. **Notification polish** — a short grace window / failure threshold before the
   [Telegram receiver](#not-issues) pages `network_degraded` (4 sub-40 s flaps so
   far), normalize stored timestamp offsets, and consider quiet hours (or an athena
   overlay) for axe error toasts: no current rule touches sender `axe`, so defaults
   ring the bell all night.
9. **[Fix `tabs.rs` lexicographic timestamp comparison](#mixed-timezone-timestamp-comparison-in-sase-core)**
   — parse RFC3339 to instants in `is_smaller`/`donation_wins` (sase-core); low
   urgency, verified real.
10. **Host hygiene on athena** — sase.service memory (12.5 GiB peak / 13 GiB swap
    still used; overlaps the Nov 19 stall audit), update-overlap SIGKILLs at the
    06:05 code swap (sase-1tz.3 class), leftover `.acceptance` nested worktrees that
    failed workspace prep for `@1hn`, `sase doctor` service-env and `tg_cmd_tasks`
    warnings, stray nested `sase/repos/plans` clones (athena bob-cli + apollo
    research), and the RTC-in-local-time warning.

## Sources and provenance

- Sibling reports in this directory: `__cdx` (notification-by-notification triage,
  bead audits, publication doctor), `__cld` (roost onboarding forensics, plans-clone
  faults, repair preview), `__grk` (TUI toast reconstruction, delivery rules, service
  state), `__mus` (digest sweep, bead root-cause reads), `__gem` (Telegram outbound
  reconstruction, remote-attention/publication/timezone code bugs, trash-purge blast
  radius).
- Lead verification (2026-11-29 ~07:30–07:40 EST): live athena re-checks over SSH
  (latest digest, `gh repo list bbugyi200`, sync schedule counters, both plans
  checkouts); source verification in the sase workspace and the linked `sase-core`
  checkout (`attention_inbox.py`, `publication_standing.py`, `senders.py`,
  `error_digest.py`, `fleet_attention.rs`, `tabs.rs`); audited bead reads
  (`bob-cli-rq`, `sase-1vu`); decisions roster
  (`rust-core-required`, `agents-sync-publish-only`,
  `machine-link-writes-off-primary` govern the fixes above).
- Prior research: `research:202611/athena_error_digest_spotify_sidecar_storm/…`,
  `research:202611/apollo_athena_sase_notification_and_log_audit/…`,
  `research:202611/agent_publication_errors_still_occurring.md`.
