---
create_time: 2026-12-21
status: research
task: "~/bob/sase.md ^fix-auto-refresh-issue"
researcher: cld
---

# Why the Agents Tab Needs `rr`, and How to Make It Converge on Its Own

**Task (verbatim):** "Fix issue where I constantly need to refresh (using `rr` on the
"Agents" tab) in order to see updated nodes! Think hard about the best way to fix this
without hurting performance (for the machine or the TUI)!"

**Scope and method.** This report covers sase `master` at `02541b8b7a` and the linked
`sase-core` checkout, measured on athena on 2026-12-21 against live `~/.sase` state while
about ten agents were running. The evidence comes from:

- code reading of the refresh, watcher, loader, and index paths;
- the TUI's own telemetry (`~/.sase/logs/tui_agent_loads.jsonl*`);
- the footprint key-usage store (`~/.sase/footprint/footprint.sqlite`, read from a copy);
- read-only probes I wrote for this report: inotify watch coverage of the running TUI via
  `/proc/<pid>/fdinfo`, and a read-only poll of the agent artifact index.

I did **not** launch a second TUI or change any state, so I have not reproduced a stale
node end to end. The findings below say how strong each piece of evidence is.

---

## Bottom line

1. **The TUI does not lack auto-refresh. It lacks a convergence guarantee.** The Agents
   tab has about nine independent refresh triggers, each with its own gates. These are
   inotify dirty flags, exact-artifact deltas, a stat-token probe, a 1 s in-flight marker
   poll, notification-driven deltas, a Tier-1 index revalidate, a Tier-2 quiet reconcile,
   a 300 s "sanity" sweep, and the manual `rr`. Correctness depends on every kind of
   change being caught by at least one fast path. When none catches it, the row waits for
   the **300 s floor**, or for you to press `rr`.
2. **`rr` works for a specific reason.** It runs a Tier-1 load that reads the **agent
   artifact index** (`~/.sase/agent_artifact_index.sqlite`). That index is upserted right
   after a marker write by **51 non-TUI modules**
   (`update_agent_artifact_index_for_marker_mutation`). Since 2026-11-22 (commits
   `3a9eb9d96f` and `5675607a8b`, part of the idle-host CPU diet), the auto path treats
   index-only changes and project-level refresh pulses as "skip" whenever the inotify
   watcher is live. So the most authoritative change signal the system has is ignored on
   purpose, and the TUI rebuilds change detection out of filesystem heuristics instead.
3. **I found these concrete coverage gaps (G1–G7 below):**
   - Watches are pruned for every row that is not "in flight". By
     `ACTIVE_AGENT_STATUSES`, that includes WAITING and QUEUED clan members, QUESTION
     rows, plan-review rows, and every terminal row.
   - The watcher's marker allowlist is shorter than the set of files the Rust scanner
     reads.
   - About 12 writer call sites signal only with a project pulse, which is ignored.
   - Auto-refresh is suspended entirely while a prompt bar is mounted, and nothing catches
     up when the prompt closes.
   - Watcher-detected changes wait for the next 10 s tick and a 5 s load floor, so even
     the "working" path has 5–15 s latency.
4. **Usage data says the problem is real and getting worse.** Refresh-panel opens per
   1,000 human TUI actions went from **3.5** (Nov 1–21) to **6.8** (Nov 22–Dec 8) to
   **24.5** (Dec 9–20). The first step lines up with the 11-22 skip rules. The second
   does not line up with any refresh-code commit, so it is more likely workload-driven
   (more clans, waves, and sessions). This is correlation, not proof.
5. **Recommendation, in brief:** keep the event-driven design, but make the index the
   source of truth for *what changed*.
   - Add a monotonic, content-only change cursor (`row_seq`) to the index in
     `sase-core`, plus a `changes_since(seq)` binding.
   - Each tick, query that cursor when the index stat token moves. This costs under 1 ms.
   - Feed the changed artifact dirs into the existing exact-delta queue.
   - Demote inotify to a latency hint and keep the sanity floor as a safety net.
   - First, land a "what did `rr` fix?" witness so the result is measured, not guessed.
   - Alongside, ship three cheap fixes: prompt-close catch-up, a correct watch-prune
     predicate, and consuming queued deltas on the 1 s tick.

---

## 1. Critique of the task as written

**Is this a good idea?** Yes, and it should be high priority. An orchestrator UI that
has to be refreshed by hand cannot be trusted at a glance, and a glance is how the Agents
tab is used. Every `rr` also costs more than the bug it works around: it forces a broad
Tier-1 load (3–7 s of CPU, partly GIL-holding) plus a forced fleet refresh. A correct
incremental path would be **cheaper** for the machine than the current habit.

**What the task gets right:** "without hurting performance" is the real constraint. The
current design is the result of months of CPU and latency work. A 2026-08-27 research
report measured 147 slow loads per hour, and the Nov-22 "idle-host CPU diet" followed.
Reverting to "reload everything every few seconds" would undo that work.

**Where I'd adjust the requirements** (my changes, explicitly):

| # | Adjustment | Why |
| --- | --- | --- |
| R1 | **Add a freshness SLO.** On the Agents tab with no input in flight, any change to a visible node's on-disk state shows up within **p95 ≤ 3 s, max ≤ 15 s**. Pressing `rr` should never change a visible row. | "Constantly need to refresh" cannot be tested. An SLO can, and it turns `rr` into a bug detector. |
| R2 | **Treat every `rr` that changes rows as a recorded defect.** Log which rows changed, from what to what, and how stale the change was. | You press `rr` about 20 times a day. That is free ground-truth data that is currently thrown away. |
| R3 | **Performance budget:** a quiet tick does O(1) stat and SQL work, no new broad loads, and no new UI-thread I/O. Exact deltas must cost O(changed rows). | Turns "don't hurt performance" into numbers that `SASE_TUI_TRACE` (`refresh.auto_tick`) already reports. |
| R4 | **An open prompt composer must not freeze the roster.** It may defer heavy loads, but it must not drop them, and closing the prompt must catch up immediately. | Today auto-refresh returns early whenever a prompt bar is mounted. G6 below. |
| R5 | **Out of scope, but noted:** remote-fleet (machine-tab) rows refresh only by piggybacking on local applies, a tab switch, or `rr` (`force=True`). | Same symptom on another surface. Track it separately if you use remote dispatch heavily. |

---

## 2. What `rr` actually does

On the Agents tab, `r` is `agents_refresh` (`src/sase/default_config.yml`, line ~997),
which opens the Refresh panel. The second `r` picks "This tab". That runs
`RefreshPanelMixin._refresh_current_tab_surfaces` (`src/sase/ace/tui/actions/refresh_panel.py:55`),
which:

- calls `_schedule_agents_async_refresh(source="manual", full_history=False)`. This is a
  Tier-1 broad load with `index_freshness="cached"`, and it **bypasses every gate**: no
  dirty flag, no token, no debounce, no tab gate.
- calls `_schedule_agents_fleet_refresh(source="manual", force=True)`.

The Tier-1 load reads rows from the artifact index, and writers upsert that index
synchronously after their marker writes. So `rr` picks up anything a writer recorded,
whether or not the TUI's watchers noticed. **Whatever `rr` fixes was in the index and was
missed by the auto path.** That observation drives the recommendation.

---

## 3. How auto-refresh works today

| Trigger | Fires on | Gates that can skip or delay it | Typical latency |
| --- | --- | --- | --- |
| inotify watcher → `_dirty_agents` + exact-delta queue (`_watcher.py`) | IN_CREATE/MODIFY of the 8 allowlisted marker names, `prompt_step_*.json`, and agent-dir pulses in **watched** dirs | Navigation gate. Prompt active (re-defers every 250 ms). Project pulses ignored. Consumed only by the next auto tick. | **0–10 s** tick wait, plus 5 s floor, plus 3–5 s load |
| Auto tick (`_on_auto_refresh`, every 10 s) | Dirty flag, token drift, or sanity due | **Returns immediately if a prompt bar is mounted** (`_auto_refresh.py:45`). Hint, jump, fold, and accept modes. `_agents_loading`. Tab gate for broad loads. 5 s floor (`AGENTS_LOAD_MIN_INTERVAL_SECONDS`). | 10 s quantum |
| Stat token probe (`_surface_tokens/_probe.py`) | Project membership, `artifacts/` mtime, project pulse, index file | **Index-only or pulse-only drift = "skip" while the watcher is live** (`_compare.py:119`) | n/a for most row changes |
| In-flight marker poll (`_loading_refresh_polling.py`, 1 s) | Signature change of 5 markers (`agent_meta`, `done`, `waiting`, `retry_state`, `pending_question`) on rows whose status is in `_LIVE_FILE_REFRESH_STATUSES` (≤256) | Agents tab only. Not while navigating. Not while a prompt is active. Skipped while `_agents_loading`. | ~1 s + load |
| Notification poll → exact delta | New completion notifications, plus all prepared pending-gate dirs | Immediate | ~load time (3–5 s) |
| Tier-1 index revalidate | Armed after cached loads | ≥300 s apart, 2 s input quiet | 300 s |
| Sanity sweep | `FULL_SANITY_REFRESH_SECONDS = 300` | Same gates as the auto tick | **300 s floor** |
| Manual `rr` | User | None | ~load time |

**Cost of loads (telemetry for slow loads, Dec 20–21):**

| Load kind | Median | Max |
| --- | --- | --- |
| Exact artifact deltas | 4.1 s | 24.5 s |
| Tier-1 broad (`auto_refresh`) | 4.7 s | 23 s |
| `tier1_index_revalidate` | 4.2 s | 44 s |

A "23-row" notification delta still spends about 3–4 s in its `prep` stage. Loads are
serialized behind one `_agents_loading` flag. Logged slow loads (any stage > 2 s)
occupied at most ~9% of any hour. Fast loads are not logged, but loader starvation does
not look like the main cause.

---

## 4. Evidence I gathered

### 4.1 Usage: how often you press `rr` (footprint store)

| Window | `tui:app.agents_refresh` (human) | All human `tui:*` actions | Rate per 1,000 actions |
| --- | ---: | ---: | ---: |
| Nov 1–21 | 117 | 33,525 | **3.5** |
| Nov 22–Dec 8 | 69 | 10,088 | **6.8** |
| Dec 9–20 | 233 | 9,491 | **24.5** |

Peak days: Dec 12 at 40.7 per 1,000, Dec 16 at 47.0 per 1,000. The Nov-22 boundary is
when the "index-only / pulse-only → skip" rules landed. Daily agent-run counts do **not**
explain the Dec 9 step: Dec 1–2 had more runs (~265/day) at a low refresh rate. Treat both
steps as correlation.

### 4.2 The index is a high-quality, writer-maintained change signal

Read-only probe of `agent_artifact_index.sqlite`, 90 s window:

- `PRAGMA data_version` moved **33 times**, a commit about every 2.7 s. That is why
  "index mtime changed → broad load" was disabled on 11-22; it would fire nearly every
  tick.
- Only **19 row content changes** (signature or status or new row) happened, against
  **247 `indexed_at`-only touches**.

So the information is there. It just isn't separated from the noise. A cursor that bumps
**only on content change** would wake the TUI about 12 times a minute on this busy host,
and zero times on an idle one.

### 4.3 Watch coverage of the live TUI (pid 2851932, `/proc/.../fdinfo`)

- 448 watches, far under `MAX_INOTIFY_WATCHES = 4096`, so the watch cap is not the
  problem. All project, `ace-run`, month, and day shards for today are watched.
- Of 217 agent dirs from Dec 20–21, **13 were watched**: exactly the RUNNING ones.
  - WAITING clan members (e.g. `research.7f.final/.image/.linker/.plan`, `dev-z.6.1.3–.10`)
    were **not** watched, even though they were created after the TUI started and so had
    been watched through IN_CREATE. Their watches were pruned.
  - Cause: `rearm_live_agent_watch_coverage` prunes any row for which
    `agent_row_is_in_flight` is false (`_live_watch_coverage.py:90`). That predicate uses
    `ACTIVE_AGENT_STATUSES` (`src/sase/agent/status_buckets.py:114`), which excludes
    WAITING, QUEUED, QUESTION, and plan-review statuses.
- In a 4-minute live classification (index changes against the watch set at that moment),
  23 of 25 content changes landed in watched dirs. The 2 that did not were
  `research.7f.final` going WAITING → RUNNING. The TUI applied it within about 1 s, because
  the 1 s in-flight poll covers WAITING rows. So **the happy path works when you are on the
  Agents tab, idle, with no prompt open**. The gaps below are about everything else.

### 4.4 Capacity-drift telemetry (weak witness)

`capacity_drift` events (roster vs. authoritative runner claims) appeared 1,511 times
since Dec 18 across 612 artifact dirs. Half of those dirs had an observed drift span of
≥ 141 s, and 30% had ≥ 586 s. Telemetry is throttled to one record a minute, so these are
lower-bound spans. The signal is noisy: some drift comes from queue-weight accounting, not staleness. It is still the
only built-in "roster disagrees with ground truth" witness, and it has no consumer. Today
it only logs.

---

## 5. Root-cause candidates (ranked)

| # | Gap | Evidence | What you'd see | Likely impact |
| --- | --- | --- | --- | --- |
| **G1** | **Non-active rows lose inotify coverage.** WAITING/QUEUED/QUESTION/PLAN/terminal rows are pruned. Only the 1 s poll covers some of them, and only 5 marker names, only on the Agents tab, not while a prompt is open or the loader is busy. Terminal rows have no fast path at all. | `_live_watch_coverage.py:31,90`, `status_buckets.py:114`, `_loading_refresh_polling.py:31`; live probe in §4.3 | Clan waves not advancing, answered questions or approved plans not updating, post-terminal changes (retry/revive chips, publication or commit chips, finalizer chip settling, tribe or tab edits from the CLI) waiting for the 300 s floor | **High** |
| **G2** | **The index is ignored as a change signal.** Index-only drift is "skip" when the watcher is live. | `_compare.py:119`; commit `3a9eb9d96f` (11-22) | Anything a writer indexed but the watcher missed waits up to 300 s; `rr` fixes it | **High** (the umbrella cause) |
| **G3** | **Project-level pulses are ignored.** About 12 writers call `touch_turn_refresh_pulse(project)`: monitor settlement, gate settlement/transaction/publish, handoff launch, notification-gate decisions, plan propose, axe wait/exec markers, runner artifacts, chop sidecar auto-sync. | `_watcher.py:226`, `_compare.py:119`; commit `5675607a8b` (11-22) | Session, monitor, gate, and plan lifecycle edges show late unless the same flow also wrote a marker in a *watched* dir | **Medium–High** |
| **G4** | **Marker allowlist drift.** The watcher keeps 8 marker names. The Rust scanner also reads `finalizer_plan.json`, `finalizer_result.json`, `gate_bundle.json`, `gate_decision.md`, `xprompts.json`, `macros.json`, `raw_prompt.md`. Some writers compensate with agent-dir pulses; nothing enforces it. | `_constants.py:24`; `sase-core/crates/sase_core/src/agent_scan/*` | Chips and overlays computed from those files go stale | Medium; latent regression source |
| **G5** | **Watch set fixed at startup.** `projects/` itself is not watched; new projects are picked up only by token membership. | `_startup_watchers.py:49` | New-project agents update slowly | Low (the TUI hot-restarts often) |
| **G6** | **Prompt composer freezes the roster.** `_on_auto_refresh` returns if a prompt bar is mounted or `$EDITOR` is suspended. The countdown tick also skips the in-flight poll. On close, `_note_prompt_closed` only records telemetry, so the next tick is up to 10 s away. | `_auto_refresh.py:45`, `_event_countdown.py:45`, `app.py:499` | After writing a prompt, the tab looks stale, so you press `rr` | **Medium–High** for your workflow |
| **G7** | **Latency even on the "working" path.** Watcher deltas wait for the next 10 s auto tick, then a 5 s floor, then a 3–5 s load. | `_watcher.py` docstring ("Agents reloads are intentionally consumed by the auto-refresh/tab-switch gates"), `_constants.py:20` | Changes appear 5–15 s late. A reflexive `rr` "fixes" them. | Medium (perception) |

There is also a sub-hypothesis I could not verify. `build_agent_display_diff` uses
`Agent.__eq__`, and several render-relevant fields are `compare=False` (for example
`runner_is_live`). A delta that changes only such a field could apply without patching
the row. The Phase-0 witness (§7) would expose this, because the `rr` diff would show
"data identical, display differed".

---

## 6. Options considered

| Option | What | Performance | Correctness | Verdict |
| --- | --- | --- | --- | --- |
| A. Shorten the sanity floor (300 s → 30 s) | One constant | **Bad:** a 3–7 s broad load every 30 s is up to ~20% of a core plus GIL jank; breaks tui_perf rules 10 and 14 | Bounds staleness at 30 s; still not "live" | Emergency stopgap at most |
| B. Revert the 11-22 skip rules | Index or pulse drift → broad load | **Bad:** the index commits every ~2.7 s, so a broad load nearly every tick | Restores `rr` semantics | Reject |
| C. Patch each gap (G1, G3, G4, G6, G7) | Fix the prune predicate, map project pulses to bounded deltas, sync the allowlist, catch up on prompt close, consume deltas on the 1 s tick | Good; all cheap | Better, but still **correct only by enumeration**. The next writer or file adds a new gap. | Do the cheap ones now (Phase 1); not sufficient alone |
| **D. Index change cursor** (recommended) | `row_seq` bumped only on content change, plus a `changes_since(seq)` binding; the TUI turns changes into exact deltas | **Best:** O(1) stat gate plus a sub-ms indexed SELECT per tick; work scales with *changed* rows; zero on idle hosts | **By construction** for every writer that indexes (51 modules) | **Recommend** |
| E. Push channel from the service host | The service tails changes and pushes to TUI, gateway, and Telegram | Best long-term | Best long-term | Future. D is the stepping stone: the service would tail the same cursor. |

Why D over a pure inotify fix: inotify tells you *a file moved*. The index tells you *the
row changed*, after the writer has already decoded the semantics. The first needs an
allowlist, a prune policy, and pulse conventions kept in sync with the Rust scanner. The
second needs one invariant: **writers upsert the index after a marker mutation.** That
invariant already holds in 51 modules and can be enforced with a test.

Governing decisions: `decisions:rust-core-required`. The cursor is shared backend
behavior that the gateway, mobile, and web frontends would also want, so it belongs in
`sase-core`, with a thin Python adapter. No decision in the roster governs TUI refresh
itself. The perf rules in `tui_perf.md` (rules 2, 5, 6, 10, 13, 14) are the binding
constraints.

---

## 7. Recommended solution (phased)

### Phase 0: measure first (small PR, land immediately)

1. **`rr` diff witness.** When a `source="manual"` load applies, compare the pre-load
   roster with the result. For each changed visible row, log one JSONL event
   (`refresh.manual_fixed`). Record:
   - identity, old and new presented status, changed `compare=True` fields;
   - the artifact dir's newest relevant-file mtime, giving the **staleness age**;
   - whether the dir was watched or poll-eligible;
   - whether a prompt bar was mounted at any point since the change.

   Write it off-thread via the existing telemetry writer. It costs nothing when you don't
   press `rr`, and it turns every `rr` into a labeled defect: G1 vs G2 vs G6 vs a display
   diff. Run it for a day before Phase 2 and again after.
2. **Freshness counter.** Add `max_staleness_ms` and `rows_changed` to the existing
   `refresh.auto_tick` trace span, so the R1 SLO can be benchmarked with
   `tests/perf/bench_tui_trace.py`.

### Phase 1: cheap, low-risk fixes (sase only)

1. **G6, prompt-close catch-up.** In `_detach_prompt_bar` (or `_note_prompt_closed`), call
   `_on_auto_refresh()` if any agents dirty state or queued deltas exist. While the prompt
   is open, **allow already-queued exact deltas** to apply. Keep broad loads and sanity
   deferred. Exact deltas are bounded and run pump-free, so typing latency is protected
   by rules 2 and 13.
2. **G1, the prune predicate.** Keep watches for every row with
   `stop_time is None and status in _LIVE_FILE_REFRESH_STATUSES` (WAITING, QUEUED,
   QUESTION, plan review, ANSWERED, RETRYING, …), not only `ACTIVE_AGENT_STATUSES`. Also
   keep terminal rows watched for a short grace period (e.g. 10 min after `stop_time`),
   since finalizers, publication, and plan handoff keep writing right after a turn ends.
   Cost: a few dozen extra inotify watches, which is free.
3. **G7, latency.** Consume a non-empty exact-delta queue from the **1 s countdown tick**
   (same gates as the in-flight poll), not just the 10 s auto tick. Keep the 5 s floor
   for **broad** loads only. Exact deltas are already bounded at 256 dirs and coalesced.
4. **G3, pulses.** Instead of ignoring a project pulse, map it to an exact delta of that
   project's poll candidates plus recently-terminal rows. That set is in memory, so there
   is no disk walk. Phase 2 makes this unnecessary, but it is a two-line bridge.

### Phase 2: index change cursor (sase-core, plus a thin sase adapter)

**Core (`sase-core`, `agent_scan/index`):**

- Schema migration: add `row_seq INTEGER NOT NULL DEFAULT 0` to `agent_artifacts` and an
  index on it. Keep a monotonic counter in `meta` (`row_seq_head`).
- On every upsert, bump `row_seq` **only when the consumed content changes**: any `*_sig`
  column, `status`, `hidden`, `record_json`, or dismissal state. Never bump on
  `indexed_at`-only touches; §4.2 measured 247 of those against 19 real changes in 90 s.
  Do it in the same transaction as the upsert.
- Deletions and dismissals: write a tombstone row (`agent_artifact_tombstones(artifact_dir,
  row_seq)`) so removals stream too.
- New binding, e.g. `agent_artifact_index_changes_since({"after_seq": N, "limit": 257})`.
  It returns `{head_seq, artifact_dirs[], deleted_dirs[], truncated}`. Read-only, with no
  write lock taken.

**TUI (`event_refresh`):**

- Keep the existing stat token on the index file, but change its meaning from
  "index-only → skip" to **"index drifted → query the cursor"**. Run it in the existing
  pump-free auto-refresh task, plus the 1 s countdown tick on the Agents tab.
- Feed `artifact_dirs` and `deleted_dirs` to `_schedule_agent_artifact_delta_refresh(...,
  source="index_cursor")`. If `truncated`, fall back to the existing bounded broad load.
- Advance the stored cursor to the `head_seq` read **before** the load starts, so rows
  written during the load are seen again on the next query.
- The TUI's own delta loads also upsert the index. That cannot loop, because the cursor
  bumps only on content change. The worst case is one redundant delta, and the existing
  `exact_delta_consumed_projection_unchanged` short-circuit absorbs it.
- Off-tab: the cursor query is cheap enough to run on every tab, so completion and unread
  state converge everywhere. Visible-roster apply can stay tab-gated exactly as broad
  loads are today.

**Expected cost:**

- One `stat` per tick, which already happens.
- One indexed range query per index drift. That is sub-millisecond for a handful of rows;
  my unoptimized Python probe of 7,000 rows *without* an index took 63 ms.
- Exact-delta loads proportional to the rows that changed, about 12 per minute on today's
  busy host and none when idle.
- No new UI-thread I/O, no new broad loads, no new timers.

**Safety nets kept:** the 300 s sanity floor remains for writers that fail the
best-effort index upsert (lock-busy, crash between marker and index). Phase 0 data will
tell whether it can later be stretched.

### Phase 3: simplify once the cursor proves itself

- Demote inotify to a **latency hint**. Keep it for live-reply streaming and fast wake-up,
  but stop relying on it for correctness. Delete or shrink the project-pulse plumbing,
  the marker allowlist sync burden, and possibly the 1 s in-flight poll, which becomes
  redundant with a 1 s cursor check.
- Add a test-level invariant: every marker writer outside the TUI calls
  `update_agent_artifact_index_for_marker_mutation` (an AST or symvision-style audit, like
  the existing marker-audit catalog from `sase-1mt`).

### Related follow-up (not required for this task)

Exact deltas still spend about 3–4 s in `prep` even for small batches (§3). That echoes
the closed `sase-1tt`. Once the cursor routes most refreshes through exact deltas, that
cost becomes the dominant latency. It deserves its own task: profile
`prepare_loaded_agents_worker_boundary` with `sase tui --profile` during a delta storm.

---

## 8. Risks and how to verify

| Risk | Mitigation and verification |
| --- | --- |
| Cursor bumps on noise (e.g. heartbeat fields in `agent_meta.json`) and wakes the TUI too often | Base the bump on the consumed signature columns the scanner already computes. Verify with the §4.2 probe: quiet host → 0 bumps per minute. Busy host → bumps ≈ content changes. |
| Writers that skip the index upsert | Phase-3 audit test. Phase-0 `refresh.manual_fixed` events will name any writer whose rows the cursor still misses. |
| Schema migration across the `sase-core-rs` window | Standard wire-schema bump recipe (sase-core `AGENTS.md`). Older cores lack the binding, so the adapter falls back to today's behavior. |
| Typing or j/k latency from more frequent deltas | Deltas stay pump-free and nav-gated. Check `SASE_TUI_PERF=1` j/k p95 < 16 ms and `bench_tui_jk.py` before and after. |
| Prompt-open deltas disturbing the composer | Apply only exact deltas. Re-capture selection after awaits (tui_perf rule 4). Cover with a pilot test that types while a delta lands. |

**Acceptance (R1–R3):**

- `refresh.manual_fixed` events drop to about 0 per day.
- The footprint `agents_refresh` rate falls back toward ≤ 3 per 1,000.
- `refresh.auto_tick` on an idle host still reports `surfaces_reloaded=0`.
- Busy-host CPU (the existing idle-host CPU diet runbook in
  `docs/contribute/perf-runbook.md`) is no worse than today.

---

## Recommended solution

**Make the agent artifact index the TUI's change feed, and measure before and after.**

1. **Now:** land the `rr` diff witness. Ship the cheap fixes that remove the most
   user-visible staleness:
   - catch up on prompt close, and let exact deltas apply while composing;
   - keep watches for WAITING, QUEUED, QUESTION, and plan rows, plus a 10 min grace for
     terminal rows;
   - consume queued exact deltas on the 1 s tick instead of the 10 s tick.
2. **Next:** add a content-only `row_seq` change cursor and a `changes_since` binding to
   the index in `sase-core`. In the TUI, replace "index drift → skip" with "index drift →
   cursor query → exact delta". Keep the 300 s sanity floor as a safety net.
3. **Then:** once the witness shows `rr` no longer fixes anything, retire the fragile
   heuristics (project pulses, allowlist upkeep, possibly the in-flight poll). Enforce the
   "writers index their marker mutations" invariant with a test.

This fixes the cause, not the symptom. Today the TUI ignores the one signal (the index)
that sees every writer's semantic change, because that signal is noisy at the file
level. A content-only cursor removes the noise. The TUI then does work proportional to
what actually changed: the cheapest correct design, and cheaper than today's habit of a
broad `rr` load about 20 times a day on average (54 at peak).
