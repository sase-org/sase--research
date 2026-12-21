# Agents tab auto-refresh: consolidated findings and recommendation

> **Research query:** What is the best way to implement the `^fix-auto-refresh-issue`
> task in `~/bob/sase.md`? Is the plan a good idea, would a different approach be better,
> and which requirement adjustments are justified (clearly called out), ending in a
> recommended solution?

![Infographic on why Agents-tab auto-refresh misses updates: a row hidden for 5 min 49 s, auto-refresh versus the manual rr refresh, the four-phase fix, and the p95 3 s and max 15 s freshness targets](agents_tab_auto_refresh_infographic.png)

## Bottom line

**Verdict: build, high priority.** All four researchers independently concluded the task
is justified, and the evidence is unusually strong. Ship it phased: **measure first
([Phase 0](#phase-0-measure-first)), fix the verified mechanical bugs in sase
([Phase 1](#phase-1-verified-mechanical-fixes)), then make the agent artifact index the
TUI's change feed via a content-only change cursor in sase-core
([Phase 2](#phase-2-index-change-cursor)), then simplify
([Phase 3](#phase-3-simplify)).** Do not revert the Nov-22 idle-host CPU diet, shorten
the 300 s sanity floor, or run the manual refresh on a timer — every report rejects those
for the same reason: a Tier-1 broad load costs ~4.2 s live (gem measured 4,189 ms at 388
rows; the perf runbook records p50 4.7 s for slow auto loads), and putting it on a
cadence recreates the CPU problem the current design exists to solve.

Quantified pain (cld, footprint store): Refresh-panel opens per 1,000 human TUI actions
went 3.5 (Nov 1–21) → 6.8 (Nov 22–Dec 8) → **24.5** (Dec 9–20), peaking at 47/1,000.
Production proof of brokenness (gem, telemetry): run `20261221080806` had its markers
written, project pulse touched, and SQLite index row live at 08:09:52 EST, yet stayed
missing from the roster for **5 min 49 s — past the 300 s sanity backstop**. Two of
Bryan's `rr` presses on the morning he filed the task are individually traceable in the
toast log to rows the auto path had missed.

## Why manual refresh works when auto-refresh does not

`rr` opens the Refresh panel and picks "This tab"
(`src/sase/ace/tui/actions/refresh_panel.py`), which runs
`_schedule_agents_async_refresh(source="manual")` — a Tier-1 cached load that reads the
**agent artifact index** (`~/.sase/agent_artifact_index.sqlite`) and bypasses every
gate — plus a forced fleet refresh. That index is upserted synchronously after marker
writes by ~51 non-TUI modules (`update_agent_artifact_index_for_marker_mutation`).

Since the Nov-22 idle-CPU commits (`3a9eb9d96f`, `5675607a8b`), the auto path treats
index-only and pulse-only token drift as "skip" whenever the watcher looks active
(`_surface_tokens/_compare.py`), on the assumption that inotify already queued exact
per-directory deltas. So the one signal that sees every writer's semantic change is
deliberately ignored, and change detection is rebuilt from filesystem heuristics. Every
failure below is a hole in those heuristics or in the queueing behind them. **Whatever
`rr` fixes was already in the index and was missed by the heuristic layer.** That
observation drives the [Phase 2](#phase-2-index-change-cursor) recommendation.

## Root causes

Convergent, independently found, and verified. "Lead-verified" means I confirmed the
claim in source or live data this turn.

### Detection blindness

Root-cause group §A: the change never gets noticed.

1. **Run directories that existed at TUI startup are unwatched** (grk). Startup watches
   stop at month/day shards by design (`_fs_watcher_watches.py`,
   `test_watcher_start_does_not_walk_existing_descendants`); inotify is non-recursive,
   so a later `agent_meta.json` rewrite inside a pre-existing run directory emits no
   event and doesn't change the `artifacts/` mtime the token probe stats. cdx reproduced
   the resulting stale `DONE`→`FAILED` row with the real watcher and loaders.
2. **Watch pruning drops WAITING / QUEUED / QUESTION / plan-review rows** (cld;
   lead-verified). `rearm_live_agent_watch_coverage` prunes any row failing
   `agent_row_is_in_flight` (`_live_watch_coverage.py:31–41`), which uses
   `ACTIVE_AGENT_STATUSES` (`status_buckets.py:114`) — a set that excludes WAITING,
   QUEUED, QUESTION, and plan-review. cld's live probe of the running TUI found only the
   13 RUNNING dirs of 217 recent dirs watched. One nuance cld missed: unsettled **gate**
   rows are deliberately kept. Terminal rows have no fast path at all, yet finalizers,
   publication, and plan handoff keep writing right after a turn ends
   (`_agent_session_promotion.py`, finalizer status writes).
3. **The watcher thread can die silently and `_watcher_active()` lies** (gem;
   lead-verified). `_fs_watcher_core.py:~197` treats any `RuntimeError` from
   `call_from_thread` as clean shutdown — `_stop_event.set()` with **no log** — and
   Textual re-raises exceptions from the dispatched callback, so one transient
   `RuntimeError` inside `_on_artifact_change` permanently kills the thread.
   `_watcher_active()` is just `self._fs_watcher is not None`
   (`_watcher.py:263–265`), so the non-watcher token fallback stays suppressed forever.
   My telemetry check corroborates and refines gem's claim: the three sessions spanning
   Dec 20 21:23Z → Dec 21 13:20Z (~16 h, exactly when the task was filed) logged **zero**
   `watcher`-sourced loads while notification deltas kept logging, and the session
   started at 13:20Z logs watcher loads again — so the death is **intermittent,
   per-session**, not permanent, which is worse: it comes and goes untraceably. The fd
   is also opened without `IN_CLOEXEC`.
4. **The token probe is blind to SQLite WAL commits** (gem lead-verified in source; cdx
   reproduced it live with a held read transaction). `_probe_agents_token`
   (`_surface_tokens/_probe.py:169–195`) stats `agent_artifact_index.sqlite` but not
   `-wal`, unlike `probe_tool_runs_token` which stats both. An index commit that lives
   only in the WAL changes nothing the probe sees. This breaks the fallback on macOS and
   whenever the watcher is dead.
5. **Project-level pulses are ignored** (cld, gem). ~12 writer flows (gate settlement,
   monitor settlement, plan propose, axe markers, handoff launch, …) signal only via
   `touch_turn_refresh_pulse(project)`, which the watcher drops and the token comparison
   skips.
6. **Watcher marker allowlist drifts from the Rust scanner's read set** (cld). The
   watcher keeps 8 marker names; the scanner also reads finalizer, gate-bundle, and
   macro files. Nothing enforces parity.
7. **Day-shard creation poisons off-tab deltas** (gem). The first run of a new day
   creates `ace-run/YYYYMM/DD`, which maps to no artifact dir and sets
   `fallback_reason="unknown_watcher_path"`; off the Agents tab that blocks all
   subsequent exact deltas until tab switch or sanity.

### Scheduling and queueing

Root-cause group §B: the change is noticed, then lost or stalled.

8. **Pending refresh work can end up with no runner** (cdx, reproduced in isolated
   replay). The scheduled-load path drains pending work on completion
   (`_loading_refresh.py:278`), but the auto tick awaits `_load_agents_async` directly
   and its cleanup never drains; a stale-viewport rejection leaves a replacement load
   and queued exact deltas pending with zero runnable jobs until a manual refresh.
9. **A broad load wipes delta dirs that arrived during it** (gem; lead-verified). The
   auto broad load's `finally:` calls `_clear_agent_artifact_delta_state()`
   unconditionally (`_auto_refresh_surface_agents.py`), discarding inotify events that
   arrived during the 4–8 s load. Queued dirs captured before the load are replayed only
   when an explicit fallback reason exists (cdx).
10. **Early acknowledgment** (cdx reproduced; grk found independently). Dirty flags and
    the agents token are accepted when work is *scheduled*, not when a covering apply
    *succeeds*; exact delta A can clear unrelated drift B; a failed or empty apply looks
    clean until sanity.
11. **Tick starvation and the prompt freeze** (cld, gem; lead-verified). A tick that
    finds `_agents_loading` true returns and waits another 10 s instead of draining on
    completion. `_on_auto_refresh` returns immediately whenever a prompt bar is mounted
    (`_auto_refresh.py`), the 1 s countdown also skips, and closing the prompt triggers
    no catch-up — after composing a prompt the tab is reliably stale, which is exactly
    when Bryan looks at it. Even the fully-working path waits 0–10 s tick + 5 s floor +
    3–5 s load.

[The mid-refresh-arrivals diagram](#figure-mid-refresh-arrivals) follows a change that
arrives during a 4–8 s broad load: today's cleanup erases its queue entry, while the
proposed [Phase 1](#phase-1-verified-mechanical-fixes) snapshot lets it survive.

<div id="figure-mid-refresh-arrivals">

```mermaid
---
title: "What happens to a change queued during a broad refresh?"
accTitle: "Queue cleanup during a broad automatic refresh"
accDescr: "Today cleanup clears even new entries. The proposal snapshots pending work, removes only consumed entries and drains pending work even after errors."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 26
    wrappingWidth: 250
---
flowchart TB
  subgraph NEXT["Proposed in Phase 1"]
    direction TB
    PN["`**Broad refresh starts**<br/>Snapshot pending work`"]
    PA["`**New change arrives**<br/>Joins the queue`"]
    PC["`**Cleanup**<br/>Clear only consumed entries`"]
    PD["`**Drain pending work**<br/>Even after errors`"]
    PN -.->|while loading| PA
    PA -.->|load exits| PC
    PC -.->|new change survives| PD
  end
  subgraph NOW["Today in auto-refresh"]
    direction TB
    TN["`**Broad refresh starts**<br/>Load takes 4–8 seconds`"]
    TA["`**New change arrives**<br/>Joins the queue`"]
    TC["`**Cleanup**<br/>Clear all queued directories`"]
    TD["`**New change lost**<br/>Its queue entry is gone`"]
    TN -->|while loading| TA
    TA -->|load exits| TC
    TC -->|erases new entry| TD
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PN,PA,TN,TA focus
  class TC,TD risk
  class PC,PD outcome
  class PN,PA,PC,PD proposed
  style NOW fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Phase 1 would clear only consumed entries and drain pending changes whenever the load exits, even after an error._

</div>

### The performance cliff

Root-cause group §C: the performance cliff that amplifies everything.

12. **The delta-scaled fast path is dead code in production** (gem; lead-verified, the
    single highest-leverage finding). `try_scoped_worker_boundary`
    (`_loading_delta_scaled.py:283–298`) bails to the full pipeline whenever
    `len(dismissed_bundle_snapshot) > 0` — and athena has **107,246** `dismissed_agents`
    rows (lead-verified live) yielding ~80,922 bundle identities, so the bailout always
    fires. Every 1–6 row exact delta therefore pays full-corpus preparation
    (2.0–3.97 s live; gem measured 100 ms without the bailout, a 4–40× regression),
    which holds `_agents_loading` across ticks (B11), makes notification bursts
    saturating, and is the reason "wake exact deltas more often" can't ship on its own.

[The small-update-cost diagram](#figure-small-update-cost) shows why athena's 107,246
dismissed rows force even a small update into full preparation today, and how the
proposed Phase 1 check would restore the scoped path.

<div id="figure-small-update-cost">

```mermaid
---
title: "When does a small update need full preparation?"
accTitle: "Current and proposed dismissal checks for small updates"
accDescr: "On athena, any dismissed bundle forces full preparation. The proposed check looks for a dismissed or recovered row in the incoming batch."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 16
    wrappingWidth: 245
---
flowchart TB
  subgraph NEXT["Proposed in Phase 1"]
    direction TB
    D["`**Small update**<br/>Up to 16 rows`"]
    E{{"`**Any incoming row<br/>dismissed or recovered?**`"}}
    F["`**Full preparation**<br/>Use fallback`"]
    G["`**Scoped preparation**<br/>95th percentile target<br/>under 150 ms`"]
    D -.->|checks rows against cached index| E
    E -.->|Yes| F
    E -.->|No| G
  end
  subgraph NOW["Today on athena"]
    direction TB
    A["`**Small update**<br/>1–6 rows observed`"]
    B["`**Dismissal snapshot**<br/>107,246 dismissed rows`"]
    C["`**Full preparation**<br/>2–4 seconds observed<br/>Blocks refresh ticks`"]
    A -->|checks whether the snapshot is empty| B
    B -->|nonempty, so falls back| C
  end
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class B,E decision
  class C,F risk
  class G outcome
  class D,E,F,G proposed
  style NOW fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Phase 1 would reserve the fallback for incoming rows that were dismissed or recovered, letting other small updates use the fast path._

</div>

### Secondary gaps

Root-cause group §D: secondary gaps.

13. **`capacity_drift` already computes the exact missing/stale dirs every 10–30 s and
    throws them away** (gem, cld): 1,500+ logged events since Dec 18, no consumer.
14. **`.sase` RUNNING-claim changes never route to the Agents surface** (gem, grk).
15. **Remote fleet rows refresh only as a side effect of local applies, tab switch, or
    `rr`** (gem, cld, grk — unanimous that this is a separate feed).
16. **Notification deltas re-expand whole session chains** (gem, cdx): bursts of 3–4
    loads × 23 dirs in 14 s for one settled member.

## Where the reports disagree and how I resolved it

**The architecture.** cld and gem recommend a monotonic, content-only change cursor in
the agent artifact index (sase-core); grk recommends staying in the TUI with a stat-only
live-marker probe over the in-memory roster and argues a core journal is a second
publication protocol that must stay in lockstep with marker files; cdx fixes the
scheduler first and defers the cursor "until measured need justifies the schema and
writer costs."

Resolution: **the cursor wins, but sequenced behind the mechanical fixes.**

- grk's lockstep objection applies to a *separate* journal, not to this design: the
  cursor rides the index that ~51 writers already maintain synchronously and that `rr`
  already treats as truth. It adds ordering metadata to an existing protocol inside the
  same transaction, not a new one.
- grk's probe cannot discover rows the roster has never seen (missed creates, new
  projects) or post-terminal writes, and it scales O(live rows × markers) per tick. The
  cursor is O(changed rows) by construction and cld measured the signal quality: in
  90 s, 19 real content changes vs 247 `indexed_at`-only touches and a `data_version`
  bump every ~2.7 s — which is precisely why raw index mtime was disabled on Nov 22 and
  why the cursor must bump **only** on content change.
- The `rust_core_backend_boundary` litmus test says shared behavior another frontend
  would need belongs in sase-core. Change detection over the shared index qualifies
  today, not hypothetically: macOS has no inotify watcher at all and currently depends
  on the WAL-blind probe (A4), and the index code already lives in
  `sase-core/crates/sase_core/src/agent_scan/index/`.
- cdx's restraint is honored by Phase 0: a witness that measures exactly what `rr`
  fixes, landed before and validated after each phase. But given the sanity-window
  breach already in production telemetry, expect the data to confirm Phase 2 is needed.

**Watch budget direction.** cld/grk widen watch coverage; gem ultimately shrinks it to
<10 static watches. Not actually in conflict when phased: widen modestly in Phase 1
(coverage now), shrink in Phase 3 once the cursor carries correctness and inotify is
demoted to a latency nudge.

**"Watcher loads vanished entirely"** (gem) — refined by my telemetry check to
*intermittent per-session death* ([see A3](#detection-blindness)); the fix is the same,
but post-fix logging is what will finally attribute it.

## Requirement adjustments

**Explicit, consolidated.** The task says "fix the need for `rr`, without hurting
performance." These adjustments are merged from all four reports; each is a deliberate
scope decision for the planner:

- **R1 — Freshness SLO.** On the Agents tab, idle, no prompt open: a loader-visible
  change to a visible local node appears within **p95 ≤ 3 s, max ≤ 15 s**; pressing
  `rr` on a quiescent source changes no visible row. (cdx proposed p95 ≤ 2 s for small
  bursts; 3 s is the safer default.)
- **R2 — Every `rr` that changes rows is a recorded defect** (the Phase 0 witness).
  ~20 presses/day of free ground truth are currently discarded.
- **R3 — Performance budget, in numbers.** Quiet tick: O(1) stats, zero loads, zero
  SQLite queries (`refresh.auto_tick` already reports this). Exact-delta prep **p95
  < 150 ms** with an 80k dismissed snapshot. No new broad loads or fleet calls at idle;
  j/k p95 < 16 ms and idle CPU no worse than the post-Nov-22 baseline.
- **R4 — The prompt composer defers, it does not drop.** Bounded exact deltas may apply
  while composing; broad loads stay deferred; closing the prompt catches up immediately.
- **R5 — The delta-prep cliff ([C12](#the-performance-cliff)) is in scope.** Freshness
  and delta speed are two halves of one requirement: fixing detection while every delta
  costs 2–4 s makes things worse.
- **R6 — Out of scope, filed as follow-ups:** remote fleet row freshness (own feed, own
  latency budget) and stand-alone named-proc rows (procs token is probed and ignored
  today). Don't let either block the local-node fix; don't satisfy either with a Tier-1
  load.
- **R7 — Done means verified live after a TUI restart** — an editable-install TUI keeps
  running its imported snapshot (`tui_perf.md` rule 15), so judge nothing from the
  currently-open instance.

## Recommended solution

**Reader question:** Why do Agents-tab nodes go stale today, and how does the proposed
index-cursor architecture close the gaps without hurting idle CPU?

```mermaid
---
title: "Why Agents nodes go stale vs. index-cursor refresh"
accTitle: "Agents tab auto-refresh today versus proposed index-cursor architecture"
accDescr: "Compares today's broken inotify and suppressed token-probe pipeline against the proposed Rust SQLite change cursor and fixed scoped delta preparation."
config:
  layout: dagre
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 240
---
flowchart TB
  subgraph PROPOSED["Proposed: index cursor"]
    direction TB
    P_W["`**Writers & runners**<br/>Upsert + change_seq`"]
    P_DB["`**SQLite cursor + WAL**<br/>Monotonic seq (sase-core)`"]
    P_PR["`**WAL stat + inotify nudge**<br/>Query change_seq > last`"]
    P_D["`**Fixed scoped delta**<br/>O(delta) apply (<100 ms)`"]
    P_UI["`**Fresh Agents nodes**<br/>Low idle CPU; Linux + macOS`"]
    P_W ==>|"atomic write"| P_DB
    P_DB -.->|"2 stats / nudge"| P_PR
    P_PR -.->|"changed rows"| P_D
    P_D -.->|"reconcile"| P_UI
  end

  subgraph TODAY["Today: fragmented watchers"]
    direction TB
    T_W["`**Writers & runners**<br/>Markers, pulses, WAL`"]
    T_I["`**Inotify watcher**<br/>Silent death; drops`"]
    T_P["`**Token probe**<br/>Skips pulse & WAL`"]
    T_D["`**Delta prep (2–4 s)**<br/>Scoped path dead`"]
    T_S["`**Stale nodes**<br/>Wait for rr / 300 s`"]
    T_W -->|"shard gaps"| T_I
    T_W -->|"suppressed"| T_P
    T_I -->|"wiped/slow"| T_D
    T_P -->|"blind"| T_S
    T_D -->|"blocks ticks"| T_S
  end

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3

  class T_W,P_W focus
  class T_I,T_P,T_D,T_S risk
  class P_DB,P_PR,P_D,P_UI outcome
  class P_DB proposed
  class P_PR proposed
  class P_D proposed
  class P_UI proposed

  style TODAY fill:none,stroke:#C0392B
  style PROPOSED fill:none,stroke:#2E7D4F
```

**Caption.** Today a marker write reaches the screen only if a fragile chain —
per-directory inotify with silent-death and shard gaps, a WAL- and pulse-blind token
probe, and a delta pipeline whose scoped fast path is dead — happens to hold; when it
breaks, rows wait for `rr` or the 300 s sanity floor. The proposed design has writers
bump a content-only `change_seq` in the index they already maintain, so two `stat()`
calls plus one indexed query feed exact deltas that apply in O(changed rows). *(Carried
over from the gem report; re-rendered with `@mermaid-js/mermaid-cli` 12.0.0 under the
PDF config: 761.73 × 727 px, fit 85.7%.)*

### Phase 0 measure first

**Measure first** (small PR, land immediately) [cld].

1. **`rr` diff witness.** When a `source="manual"` load applies, log one JSONL event per
   changed visible row: identity, old→new presented status, staleness age (newest
   relevant marker mtime), whether the dir was watched or poll-eligible, whether a
   prompt was mounted since the change, and whether the watcher thread was alive.
   Off-thread, via the existing telemetry writer; free when `rr` isn't pressed. This
   labels every future incident with its root cause from [§A–§D](#root-causes).
2. Add `rows_changed` / `max_staleness_ms` to the `refresh.auto_tick` trace span so the
   [R1 SLO](#requirement-adjustments) is benchmarkable (`tests/perf/bench_tui_trace.py`).

### Phase 1 verified mechanical fixes

**Verified mechanical fixes** (sase only, ordered by leverage).

1. **Resurrect the delta-scaled fast path ([C12](#the-performance-cliff))** [gem].
   Replace the `len(dismissed_bundle_snapshot) > 0` bailout in
   `_loading_delta_scaled.py` with a cached immutable dismissed-lookup index
   (identities/suffixes) keyed by snapshot identity; check only the ≤16 incoming rows
   against it; bail only when an incoming row is genuinely dismissed/recovered. Also
   stop rebuilding the full content-search index on scalar deltas. Target: delta prep
   2–4 s → <150 ms p95. This is the prerequisite for everything that wakes deltas more
   often.
2. **Scheduler correctness ([B8–B10](#scheduling-and-queueing))** [cdx, gem, grk]. One
   owner for the loading flag, coalescing, and completion: route the auto broad load
   through `_schedule_agents_async_refresh` (or share its guarded completion), drain
   pending work on **every** exit path including errors; snapshot the dirty batch before
   awaiting and remove only consumed entries in `finally:` (kill the wipe); acknowledge
   dirty flags and tokens only on a successful apply that actually covered the work.
   Invariant: outstanding work always has a running owner, an armed retry, or a recorded
   gate with a wake-up. cdx's replay harness
   (`test_agents_refresh_coalescing.py` + `_event_handlers_dirty_flags_helpers.py`)
   already demonstrates the failure and the fix shape.
3. **Watcher integrity (A3, A4, A6, A7)** [gem, cld, cdx]. `_watcher_active()` checks
   thread liveness; log watcher death loudly and distinguish shutdown from callback
   bugs; add `IN_CLOEXEC`; stat `-wal` in `_probe_agents_token` (match
   `probe_tool_runs_token`); stop emitting `unknown_watcher_path` for pure shard
   containers; sync the watcher marker allowlist to the Rust scanner's read set and add
   a parity test.
4. **Latency (B11, G7)** [cld, cdx, gem]. After fix 1 lands: consume queued exact deltas
   from the 1 s countdown tick (or a 0.5–1 s coalesced flush armed by the watcher
   callback), honoring the existing nav/prompt gates; keep the 5 s floor for broad loads
   only; drain pending deltas when `_agents_loading` releases instead of waiting another
   tick; prompt-close catch-up, and allow bounded exact deltas while composing. Leave
   the 10 s tick and 300 s sanity floor alone.
5. **Coverage (A2, A5, D13, D16)** [cld, cdx, gem]. Widen the watch-prune predicate from
   `ACTIVE_AGENT_STATUSES` to `_LIVE_FILE_REFRESH_STATUSES` (keep the unsettled-gate
   rule) plus a ~10 min post-`stop_time` grace for terminal rows; extend the existing
   in-flight poll with a small rotating batch (~32 dirs/tick) of visible terminal dirs
   and session ancestors starting at the selected row; turn `capacity_drift` into a
   rate-limited exact-delta self-heal (the dirs are already computed); map a project
   pulse to an exact delta of that project's in-memory candidates as a bridge until
   Phase 2; dedup notification-burst delta dirs against in-flight work.

### Phase 2 index change cursor

**The convergence guarantee: index change cursor** (sase-core + thin adapter) [cld,
gem].

- **Schema** (`agent_scan/index/storage.rs`): `change_seq INTEGER` on `agent_artifacts`
  with a B-tree index; tombstone table for deletions/dismissals; monotonic head in
  `meta`; an `index_epoch` UUID reset on rebuild. Bump `change_seq` **only when consumed
  content changes** (signature columns, status, hidden, record_json, dismissal) — never
  on `indexed_at`-only touches — in the same transaction as the upsert.
- **Binding**: `changes_since(epoch, seq, limit)` → `{head, artifact_dirs, deleted_dirs,
  dismissed_changed, overflow}`; read-only; overflow (epoch change, tombstone-floor
  breach, or over-limit) tells the caller to do one ordinary Tier-1 load and re-anchor.
- **TUI**: the token probe's meaning flips from "index-only drift → skip" to "index
  drift → cursor query → exact deltas"; advance the stored cursor to the head read
  *before* the load so concurrent writes are re-seen. The TUI's own delta loads also
  upsert the index; the content-only bump prevents loops (worst case one redundant
  delta absorbed by the existing projection-unchanged short-circuit). Keep the 300 s
  sanity floor as the net for writers that fail the index upsert.
- **Boundary mechanics**: wire/schema bump and CI pin move per `docs/rust_backend.md`;
  older cores lack the binding, so the adapter falls back to today's behavior.
- Expected cost: 2 stats per quiet tick, a sub-ms indexed query on drift (gem measured
  0.06 ms point lookups; cld measured ~12 content changes/min on a busy host, zero
  idle), deltas proportional to changed rows.

[The cursor-overflow diagram](#figure-cursor-overflow) traces the proposed cursor's
branches: overflow triggers one Tier-1 reload to re-anchor, and otherwise the head read
before the load keeps concurrent writes visible.

<div id="figure-cursor-overflow">

```mermaid
---
title: "When would the proposed cursor require a broad reload?"
accTitle: "Recovery from index cursor overflow"
accDescr: "A rebuilt index, expired deletion history or too many results cause one broad load. Otherwise the cursor uses the head read before applying changes."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 26
    wrappingWidth: 250
---
flowchart TD
  DRIFT{{"`**Did the index change?**`"}}
  QUIET["`**Quiet tick**<br/>No query or load`"]
  READ["`**Query changes**<br/>Read latest sequence`"]
  LIMIT{{"`**Did the query overflow?**`"}}
  FAIL["`**Any of three causes**<br/>Index rebuilt<br/>Deletion history expired<br/>Result limit exceeded`"]
  RESET["`**One broad reload**<br/>Reset the cursor`"]
  UPDATE["`**Apply exact changes**<br/>Keep the sequence read<br/>before loading`"]
  SAFE["`**Concurrent writes**<br/>Remain visible next time`"]
  DRIFT -.->|No| QUIET
  DRIFT -.->|Yes| READ
  READ -.->|inspect result| LIMIT
  LIMIT -.->|Yes| FAIL
  LIMIT -.->|No| UPDATE
  FAIL -.->|recover| RESET
  UPDATE -.->|so later writes qualify| SAFE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class DRIFT,LIMIT decision
  class FAIL risk
  class QUIET,RESET,SAFE outcome
  class DRIFT,QUIET,READ,LIMIT,FAIL,RESET,UPDATE,SAFE proposed
```

_A rebuilt index, missing deletion history or too many results would each trigger one broad reload to reset the cursor._

</div>

### Phase 3 simplify

**Simplify once the witness shows `rr` fixes nothing.**

Demote inotify to a latency nudge (gem's endpoint: a handful of static watches on
`~/.sase/` + the selected agent's live-reply file); retire the project-pulse plumbing,
allowlist upkeep, and possibly the 1 s in-flight poll; add the writer-audit invariant
test (every marker mutation outside the TUI calls
`update_agent_artifact_index_for_marker_mutation`, enforced AST/symvision-style); close
the 45–69 s birth-before-markers gap by indexing a STARTING row at directory creation.

## Open questions and recommended defaults

Each open question below carries a recommended default.

1. *Gate Phase 2 on Phase 0/1 data?* **Default: plan Phase 2 now, start it after Phase 1
   lands; don't wait for a long observation window.** The sanity-breach trace already
   demonstrates need; the witness validates rather than gates.
2. *Freshness SLO numbers?* **Default: R1 as stated (p95 3 s / max 15 s local, idle,
   on-tab); measure sustained churn separately** (cdx).
3. *Remote fleet rows?* **Default: out of scope; file a follow-up task bead.** Interim
   nicety from gem if cheap: a lightly-throttled fleet check (~30 s) decoupled from
   local applies.
4. *Named-proc rows?* **Default: out of scope; separate small change patching proc rows
   when the procs token drifts** (grk).
5. *Terminal-row watch grace?* **Default: 10 min after `stop_time`** (cld).
6. *Sanity floor?* **Default: keep 300 s unchanged through Phase 2; consider stretching
   only after the witness shows zero residual misses** (all four agree).
7. *Exact deltas while the prompt is open?* **Default: yes, bounded and pump-free;
   broad loads stay deferred** (cld R4; tui_perf rules 2/13 protect typing).
8. *Cursor tuning?* **Default: gem's numbers — tombstone retention ~10,000 seqs, query
   limit 257, overflow → one Tier-1 re-anchor.**
9. *Index write batching for large bursts?* **Default: defer.** cdx measured per-dir
   index upserts dominating exact-delta cost at 8 dirs (235 ms vs 6 ms with writes
   disabled); batch in Rust only if burst tests after Phase 1 show it dominating.
10. *Where does `.sase` RUNNING-claim routing land?* **Default: Phase 1.5 optional** —
    only when a watched spec write is already in hand, resolve claims off-thread and
    enqueue dirs the roster already knows (grk, gem); never a per-tick spec rescan.

## Verification

- **Unit/replay** (extend cdx's harness and the freshness fixtures): pending-work
  drain on all exit paths; delta dirs surviving a concurrent broad load; acknowledgment
  only on covering apply; scoped fast path taken with an 80k dismissed snapshot; WAL-only
  change detected; dead watcher flips `_watcher_active()` false; day-shard creation
  doesn't poison; prune predicate keeps WAITING/QUESTION/gate rows; cursor monotonicity,
  tombstones, epoch reset, overflow (Rust side). Note cdx's warning: the existing
  freshness fixtures record "visible" when a delta is *scheduled* and manually invoke
  the tick — they don't prove an untouched tab repaints; add a mounted Textual test with
  real timers that mutates after a tick and asserts the painted row, then presses `rr`
  and asserts zero further change.
- **Live, after restart** ([R7](#requirement-adjustments)): `SASE_TUI_TRACE=1` quiet
  ticks show `surfaces_reloaded=0`; a marker rewrite lands as `artifact_delta_load`
  within the SLO; exact-delta prep leaves the slow-load log; `refresh.manual_fixed`
  events trend to ~0 per day and the footprint `agents_refresh` rate falls back toward
  ≤3/1,000; j/k p95 <16 ms (`SASE_TUI_PERF=1`); idle CPU per the perf-runbook idle-host
  recipe no worse than baseline. If a baseline number already misses its target, report
  the absolute miss alongside the comparison (cdx).

## Follow-ups the planner should file as task beads

1. Remote fleet row freshness on the Agents tab ([D15](#secondary-gaps)) — own feed and
   budget.
2. Named-proc row refresh via the procs token (grk R4).
3. Exact-delta prep profiling beyond the dismissed-bundle fix — the 3–4 s `prep` for
   23-row notification deltas echoes closed `sase-1tt`; profile
   `prepare_loaded_agents_worker_boundary` during a delta storm once Phase 1.1 lands.
4. Rust batch index upsert for large delta bursts, only if measurements justify it
   ([open question 9](#open-questions-and-recommended-defaults)).

## Governing decisions and constraints

Governing decisions: `decisions:rust-core-required` (Phase 2 lives in sase-core with a
thin adapter; presentation and Textual scheduling stay in Python),
`decisions:project-labels-never-keys` (worker-boundary label refresh preserved),
`decisions:check-full-is-explicit` (verify with the focused suites
[above](#verification)). The binding
operational constraints are `tui_perf.md` rules 2, 5, 6, 10, 13–15.

## Inputs and method

Lead consolidation · 2026-12-21 · Bob task `sase.md#^fix-auto-refresh-issue`

**Inputs.** Four independent research reports — `__cdx` (isolated replays of the
scheduler and watcher), `__cld` (live telemetry, usage data, watch-coverage probe of the
running TUI), `__grk` (startup watch-topology analysis), and `__gem` (production
forensics and microbenchmarks) — all siblings in this directory, plus my own
verification of every load-bearing disputed claim against sase `02541b8b7a` source and
live athena state (`~/.sase/logs/tui_agent_loads.jsonl*`, `agent_artifact_index.sqlite`
read-only).
