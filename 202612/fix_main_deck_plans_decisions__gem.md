# Research Report: Fast Plans and Decisions on the ACE Main Deck (`^fix-main-deck`)

**Date:** 2026-12-19  
**Task:** `~/bob/sase.md` (`^fix-main-deck`) — *"Fix main deck so plans and decisions are shown as quickly as possible!"*  
**Evidence:** Screenshot `~/bob/img/20261219_100242.png`, live session artifacts for `sase-20s.w0`, live micro-benchmarks against `~/.sase/projects/gh_sase-org__sase/`, and full inspection of the ACE Main deck and detail-header enrichment pipeline.  
**Governing Decisions Cited:** `decisions:rust-core-required`, `decisions:check-full-is-explicit`, `decisions:handoffs-end-through-host-completion`

---

## Executive Summary

**Verdict:** Yes — fixing the Main deck so plans and decisions appear immediately is a high-leverage UX improvement. The core human-in-the-loop loop in ACE is reviewing stopped `TALE`/`EPIC`/`LEGEND` plans, Plan Decisions (`decisions:`), `/sase_questions` rounds, and pending `--gate` turns. Right now, the Main deck fails that loop on **both time and layout**.

However, the one-line framing (*"shown as quickly as possible"*) conflates **two distinct root causes** — and solving only one of them will still leave plans and decisions missing or hidden:

1. **Temporal failure (5 interlocking enrichment & scheduling bugs):** On Bryan's live machine, `plan-bead` (including Plan Decisions) resolves in **0.4 ms warm / 6–70 ms cold**, yet it routinely takes **2–4+ seconds** (or livelocks under `refresh: 2s`) to appear on `Main`. Worse, at **150 ms** after selection, `update_display` calls `get_cached_detail_header_summary` instead of `immediate_detail_header_summary`, gets `None`, **erases `SASE CONTEXT` completely**, shrinks `Context` down to the redundant `AGENT PROMPT`, and tricks `DeckPanel` into flipping into **`SPREAD` mode** — which is the exact frozen state captured in `img/20261219_100242.png`. Meanwhile, `warm_agent_session_plan_previews` *already* resolved the plan and cached its Plan Decisions sheet off-thread for the left-hand sidebar, then threw away the `AgentPlanEnrichment` object before `Main` could paint it at `t = 0 ms`.
2. **Spatial & visibility failure (layout, stickiness, fragmentation, and a session-container rendering bug):** Even after enrichment lands, three structural issues keep plans and decisions out of sight:
   - Bryan's persisted deck preference (`~/.sase/ace_agents_deck_state.json`) sets `main: "reply"`. The instant `SASE CONTEXT` finishes loading and pushes `Main` over 1.5 viewport heights into `PAGED` mode, `preferred_card = "reply"` **immediately flips away from `Context` to `Reply`**, hiding `PLAN`, `Plan Decisions`, and `QUESTIONS` off-page.
   - "Plans and decisions" are split across four disconnected surfaces (`SASE CONTEXT → PLAN` for plan metadata + `decisions:`, `QUESTIONS`, `Reply`'s newest `--gate` block, and `Files`/`<enter>`), while `AGENT PROMPT` duplicates the `RAW PROMPT` already shown two lines above in `SESSION`.
   - On every session container row (`is_agent_session_container_row == True`, including `sase-20s.w0`), `src/sase/ace/tui/widgets/prompt_panel/_agent_context.py:254-275` hits `continue` before registering `responsive_ranges["PLAN"]`, bypassing `ResponsivePlanSection` completely. That breaks `Goal:` wrapping and renders `Plan Decisions` flush to column 0 with no indentation and no trailing newline before `ARTIFACTS`.

**Recommended Solution (TL;DR):** Implement a **two-phase pure-Python fix in `sase`** (plus an optional Phase 3 in `sase-core`):
- **Phase 1 (Latency & Pipeline Correctness — 0 ms warm / ~20–65 ms cold):** Retain `AgentPlanEnrichment` from `warm_agent_session_plan_previews` in a zero-I/O peek cache read by `immediate_detail_header_summary`; stop `_update_display_impl` from dropping `summary` to `None` at 150 ms; split `_AgentDetailHeaderEnrichmentService` into **two isolated single-flight executors** (Fast Lane: Batch 1 including `plan-bead` & `questions`; Slow Lane: Batch 2/3 store scans); fix the `active.lanes == request.lanes` and `active.request.agent is request.agent` self-cancellation/livelock bugs; and repaint directly (no second 150 ms debounce) when Fast Lane lands.
- **Phase 2 (Main Deck Visibility & Formatting):** Fix the session-container `ResponsivePlanSection` bypass (`_agent_context.py:254-275`); render a compact, zero-I/O pending-`GATE` decision summary at the top of `Context` alongside `PLAN`/`QUESTIONS`; add a non-sticky initial `Context` landing for unsettled stopped rows (without clobbering persisted `preferred_card = "reply"` for running/done rows); and collapse redundant `AGENT PROMPT` (and optionally secondary telemetry lanes at default fold) so `PLAN` + `Plan Decisions` + pending `GATE` fit cleanly at the top of `Main` and stay in `SPREAD` far more reliably.
- **Phase 3 (Optional Follow-Up in `sase-core`, governed by `decisions:rust-core-required`):** Incrementally index the 14–59 MB Batch 2 audit logs in Rust so secondary context lanes stop burning 1.8–3.6 s per selection.

---

## 1. Forensic Diagnosis of `img/20261219_100242.png`

The screenshot attached to `^fix-main-deck` was captured at `10:02:42` on stopped session container **`sase-20s.w0`** (`TALE`, awaiting plan review, `<enter> review tale plan`, `refresh: 2s (r)`, `7 running`, `JUMP: 0 --plan ✓  1 --gate ▲  2 sase-20s ✓`).

Bryan drew a red box tightly around:
- The deck border: `◆ MAIN  SPREAD  Context · ▾ Reply`
- `AGENT PROMPT` (4 lines repeating the user prompt + `#plan` instruction boilerplate, directly below the `SESSION` header that *already* displays `RAW PROMPT`)
- The card divider `── ▾ Reply ──`, followed immediately by `AGENT REPLY · 2` → `AGENT (plan)` (7 timestamped prose chunks filling the rest of the viewport, pushing `1 --gate ▲` completely off the bottom).

### Two Independent Proofs That `DetailHeaderSummary` Was `None`

Inspecting the screenshot pixels alongside the live artifact directories (`20261219083430` for `0 --plan` and `20261219095142` for `1 --gate`) proves that `sase-20s.w0` was **not** scrolled past `SASE CONTEXT` — `SASE CONTEXT` had not rendered at all, even though all backing files (`plan_path.json` → `~/.sase/plans/202612/verify_beads_after_creation.md`, `macros.json`, 4 memory reads, 1 skill use, 6 opened workspaces, 1 slow tool call) had been on disk for 11+ minutes since `09:49–09:51`:

1. **Scrollbar geometry (`scroll_y == 0`):** The Main deck scrollbar thumb occupies the top half of the track (`y=375..915`, `#B64655`) with zero empty track above it, while the track below (`y=920..1505`, `#F19B74`) represents off-screen content (`1 --gate ▲` and the tail of `0 --plan`). Thus `AGENT PROMPT` is literally row 0 of `Main`: `SASE CONTEXT` (`PLAN`, `ARTIFACTS`, `MEMORY`, `SKILLS`, `WORKSPACES`) and `SLOW TOOL CALLS` are entirely absent.
2. **Missing macro chips in `SESSION`:** `20261219083430/macros.json` records `["gh", "plan"]`. `src/sase/ace/tui/widgets/prompt_panel/_identity_header_compact.py:354` renders `_macro_chips(summary)` on Row 2 of `SESSION` as soon as Batch 1 (`macros`) lands. In the screenshot, Row 2 reads `⏳ sase-20s ✓ ↳ · ▾ 1/2` with **zero macro chips**, confirming that not even Batch 1 had landed on screen.

The exact chain that produced the screenshot is deterministic:
1. At `t = 0 ms`, `update_header_only` rendered `immediate_detail_header_summary` (stub `SASE CONTEXT` with `resolving…` rows).
2. At `t = 150 ms`, `DetailPanelDebouncer` fired `update_display` → `_update_display_impl`, which read `get_cached_detail_header_summary` → **`None`**.
3. Because `summary is None`, `append_header_context_sections` (`_agent_display_header_context.py:58`) skipped `SASE CONTEXT` entirely. `header_text` was empty (identity and roster are detached on session containers), so `_update_agent_session_display` emitted a `Context` card containing **only `AGENT PROMPT`** (~6 lines).
4. `DeckPanel._decide_main_mode` measured `Context` (6 lines) + separator (2 lines) + `Reply` (~50 lines) ≤ 1.5 viewport screens (~63 rows) and switched `Main` into **`SPREAD`**, placing the redundant `AGENT PROMPT` at row 0 and `0 --plan`'s verbose chat immediately below it — while `sase-20s.w0`'s **0.4–17 ms Batch 1 (`PLAN`)** waited in the single-thread enrichment queue behind another agent's multi-second Batch 2 scan (or was repeatedly cancelled by the `2s` refresh tick).

---

## 2. Empirical Root Cause Analysis

### 2.1 Live Benchmarks on Bryan's Data (`~/.sase/projects/gh_sase-org__sase/`)

Measured directly against Bryan's real audit stores and plan files (using the installed SASE Python environment against this checkout's `src/`):

| Lane / Resolver | Batch | Backing Store / Size | Cold Latency | Warm Latency |
|---|---|---|---:|---:|
| `plan-bead` (plain tale, e.g. `verify_beads_after_creation.md`) | Batch 1 | Plan file (~6 KB) | **6.4 ms** | **0.4 ms** |
| `plan-bead` + `load_stamped_decisions` (`zettel_anchor_fold_schema.md`) | Batch 1 | Plan + frozen/stamped decisions | **6.4 ms** | **0.15 ms** |
| `plan-bead` + `load_stamped_decisions` (`not_ready_page9_fixes.md`) | Batch 1 | Plan + decisions (`build_definitions`) | **70.4 ms** | **0.17 ms** |
| **Full Batch 1** (`plan-bead`, `questions`, `macros`, `workspaces`, `wait-beads`, `tool-runs`, `page-url`) | **Batch 1** | Small per-agent files / SQLite | **16.9 ms** (agent 1) / **2.6 ms** (agent 2) | **< 2 ms** |
| `bead_touches` (`load_bead_touches_for_agent_context`) | Batch 2 | `agent_bead_touches.json` (**14 MB**) | **1,603 ms** | 7.6 ms |
| `memory_reads` (`load_memory_reads_for_agent_context`) | Batch 2 | `memory_reads.jsonl` (**25 MB**) | **557 ms** | 6.6 ms |
| `artifact_reads` (`load_artifact_reads_for_agent_context`) | Batch 2 | `artifact_reads.jsonl` (**18 MB**) | **526 ms** | 5.6 ms |
| `artifact_file_paths` (`list_artifact_files`) | Batch 2 | `~/.sase/artifacts/index.jsonl` (**59 MB**) | **331 ms** | 1.2 ms |
| `skill_uses` (`load_skill_uses_for_agent_context`) | Batch 2 | `skill_uses.jsonl` (**5.7 MB**) | **129 ms** | 5.5 ms |
| **Full Batch 2** (`artifacts`, `memory`, `glossary`, `skills`) | **Batch 2** | 122+ MB combined append logs | **3,626 ms** (agent 1) / **1,809 ms** (agent 2) | **~27 ms** |
| **Full Batch 3** (`slow-tools`) | **Batch 3** | `tool_calls.jsonl` | **134–248 ms** | **< 5 ms** |

**Crucial finding on Batch 2 cache misses:** Look at `src/sase/ace/tui/_bead_touches_loader.py:73-84`, `memory_reads.py:55-61`, and `artifact_reads.py:57-63`. Each keeps only a **per-agent derived result LRU**, NOT a shared project snapshot, and invalidates entries whenever `(dev, ino, mtime_ns, size)` changes. With **7 agents actively running** (as in the screenshot), every new agent Bryan visits pays the **1.8–3.6 second full-file scan** all over again, and any append from a running agent invalidates cached entries after `_MIN_REREAD_INTERVAL_S = 0.5 s`.

### 2.2 Five Concrete Bugs in the Enrichment & Paint Pipeline

| # | Bug | Exact Location | What Happens at Runtime |
|---|---|---|---|
| **1** | **150 ms Disappearing-Section Bug** | `_agent_display_render_main.py:155`, `_agent_display_header_context.py:58`, `_agent_display.py:391` | At `t = 0 ms`, `update_header_only` passes `immediate_detail_header_summary` (renders `SASE CONTEXT` with `resolving…` stubs). At `t = 150 ms`, `_update_display_impl` calls `get_cached_detail_header_summary` → returns `None` (because `immediate_detail_header_summary` never writes to cache, and enrichment doesn't start until `_agent_display.py:129`, *after* `_update_display_impl`). `SASE CONTEXT` vanishes, `Context` collapses to `AGENT PROMPT`, and `DeckPanel` falsely enters `SPREAD`. *(Compare `QUESTIONS` in `_agent_questions_section.py:70-85`, which already renders zero-I/O stubs even when `summary is None`.)* |
| **2** | **Single-Thread Head-of-Line Blocking** | `_agent_display_header_worker.py:227` | `_AgentDetailHeaderEnrichmentService` uses one `ThreadPoolExecutor(max_workers=1)` for all 3 batches. Python cannot preempt a thread inside a 1.8–3.6 s Rust/file scan in Batch 2. Selecting agent B while agent A is in Batch 2 traps agent B's **0.4–17 ms Batch 1 (`PLAN` + `Decisions` + `QUESTIONS`)** in `self._pending` for **2–3.6+ seconds**. |
| **3** | **Self-Cancelling Batch Streaming & `refresh: 2s` Livelock** | `_agent_display_header_worker.py:100-111`, `_agent_display_header_worker.py:293-294` | `submit()` deduplicates active work with `active.request.agent is request.agent and active.lanes == request.lanes`. **(a) Subset bug (`==` vs `<=`):** When Batch 1 finishes and triggers `update_display`, `should_refresh_detail_header_summary` asks for the 5 remaining lanes (`Batch 2 \| Batch 3`), whereas `active.lanes` holds all 12. `12 == 5` is `False`, so `submit()` **cancels the active worker** and queues a duplicate 5-lane job in `_pending` — which `_finish_on_ui` launches blindly without re-checking the cache, running Batch 2 **twice**. **(b) Identity livelock (`is` vs `agent_identity`):** Every `refresh: 2s` tick reloads fresh `Agent` objects (`active.request.agent is request.agent` is `False`), cancelling any 3.6 s Batch 2 mid-flight every 2 seconds and bumping `_agent_detail_generation`, causing late publishes to fail `request.is_current()` and drop their repaint. |
| **4** | **Double-Debounce Floor (320–470 ms Minimum)** | `_display_detail_render.py:638` | Even with zero worker contention, `on_agent_detail_header_enriched` routes non-hint repaints through `schedule_owned_inbox_detail_update(self)` — a **second** 150 ms `DetailPanelDebouncer` (plus potential 250 ms `NavigationGate` deferral). Cold minimum time-to-Plan is `150 ms (initial debounce) + 17 ms (Batch 1) + 150 ms (second debounce) ≈ 320 ms`, even when the plan file was already parsed in memory! |
| **5** | **Discarded Pre-Warmed Plan Cache + Silent Worker Failure** | `agent_session_preview_cache.py:211-235`, `_agent_display_async_agent.py:233` | **(a) Wasted pre-warm:** `warm_agent_session_plan_previews` already calls `resolve_agent_plan_enrichment` off-thread for visible session rows (reading the plan file and populating `_PLAN_FILE_CACHE` + `_ASSOCIATED_PLAN_SHEET_CACHE`), then discards `enrichment.associated_plan`, forcing `Main` to wait through both debounces and re-resolve it. **(b) Silent error drop:** `_finish_detail_header_summary` returns silently on any `error is not None` without logging or marking lanes degraded. |

### 2.3 Four Structural / Information-Architecture Problems on the Main Deck

Fixing all 5 bugs above makes `PLAN` and `Plan Decisions` land in 0–65 ms — **and yet plans and decisions would STILL be obscured or misformatted** unless four spatial/UX problems are addressed:

1. **`preferred_card = "reply"` Hides `Context` the Moment `PLAN` Loads:**  
   Bryan's persisted deck state (`~/.sase/ace_agents_deck_state.json`) has `"preferred_cards": {"main": "reply"}`. When `SASE CONTEXT` lands (adding ~35–60 lines of `PLAN`, `ARTIFACTS`, `MEMORY`, `SKILLS`, `WORKSPACES`), total document height exceeds `1.5 * viewport * 1.10` (`SPREAD_HYSTERESIS` in `render_mode.py:17`), flipping `Main` from `SPREAD` to `PAGED`. In both `_refresh_document_mode_for_shown` (`document_transitions_apply.py:136`) and `_apply_document_transition` (`document_transitions_apply.py:222`), `preferred_card` wins unconditionally — **immediately flipping the viewport to `Reply` and hiding `Context` (`PLAN`, `Plan Decisions`, `QUESTIONS`) behind `Ctrl+J`!** Only `,J` (`_stopped_jump_landing.py`) overrides this — and it does so by mutating the sticky `preferred_cards["main"] = "context"` (`_agent_detail_context_landing.py:72`), permanently overwriting the user's `reply` preference for all subsequent running/done rows until manually cycled back.
2. **Session-Container `ResponsivePlanSection` Bypass Bug (`_agent_context.py:254-275`):**  
   On session container rows (`agent_session_lane_levels is not None`), `append_agent_context_section` slices the lane's `logical_text` and executes `continue` at line 274 — **skipping lines 277-288**, which register `responsive_ranges["PLAN"]` (and `"BEAD"` / `BEAD_TOUCHES_SECTION_ID`). Verified live against `zettel_anchor_fold_schema.md`: because `ResponsivePlanSection.__rich_console__` never runs on session containers, `Goal:` wraps flush to column 0 instead of aligning under the label column, and `Plan Decisions` (`decided by reviewer · TELEGRAM` / pending decisions) render flush to column 0 with no indentation and **no trailing newline before `▾ ARTIFACTS`**.
3. **Fragmentation of "Plans and Decisions" Across Four Places:**  
   - **Plan metadata + Plan Decisions (`decisions:`) + Epic/Legend phases** → `Main` → `Context` → `SASE CONTEXT` → `PLAN`.
   - **`/sase_questions` rounds** → `Main` → `Context` → `QUESTIONS` (above `SASE CONTEXT`, with zero-I/O first-paint stubs).
   - **Pending/settled Gate Turn decisions** (`1 --gate ▲`, e.g., plan approval branches `(approve AND commit) OR reject OR feedback`) → `Main` → `Reply` → newest `CardBlock` (`⋔ GATE TURN`). In `SPREAD` at `scroll_y = 0`, it is pushed completely off the bottom of the screen beneath `0 --plan`'s chat chunks.
   - **Full Plan Markdown body** → `Files` deck (`files 2` in screenshot) or `<enter>` Plan Approval modal.
4. **Redundant `AGENT PROMPT` & Telemetry Bloat in `Context`:**  
   On session containers with detached identity headers, `SESSION` *already* shows `RAW PROMPT` immediately above `Main`. Repeating the expanded `AGENT PROMPT` (mostly `#plan` / `#gh` macro boilerplate) inside `Context`, alongside fully expanded `ARTIFACTS`, `MEMORY`, `SKILLS`, and `WORKSPACES` lists, routinely inflates `Context` to 50–80 lines — needlessly pushing `Main` out of `SPREAD` into `PAGED` and cluttering the exact surface where `PLAN` and decisions live.

---

## 3. Critique of the Plan & Explicit Requirement Adjustments

### Is This a Good Idea?

**Yes — unconditionally.** Reviewing plans, Plan Decisions, and pending gates is the highest-value human decision point in SASE. Waiting 2–4 seconds (or staring at duplicated `AGENT PROMPT` boilerplate while `PLAN` is missing and `1 --gate ▲` is scrolled off-screen) breaks flow right when Bryan is trying to make a fast approve/feedback/reject call.

### Critique of the Current Framing

The single-sentence task (*"Fix main deck so plans and decisions are shown as quickly as possible!"*) has **three hidden traps** if implemented naively:

1. **Speed-only trap:** Fixing only the enrichment worker still fails whenever `preferred_card == "reply"` hides `Context` upon `PAGED` transition, whenever `1 --gate ▲` is buried below `0 --plan`, or whenever session containers render mangled `Plan Decisions` text via `_agent_context.py:274`.
2. **UI-thread I/O trap:** Taking *"as quickly as possible"* literally by reading plan files or frozen decision JSONs synchronously inside `build_header_text` / `update_header_only` would violate `sase/memory/tui_perf.md` Rules 1, 2, 7, and 11, risking p95 `j`/`k` regressions above the 16 ms frame budget on large plans or slow filesystems.
3. **Main-deck bloat trap:** Trying to inline the entire Markdown body of a 150-line plan into `Main` would duplicate the `Files` deck, permanently break `SPREAD` mode for every plan agent, and turn `Context` into an unnavigable wall of text.

### Justified Adjustments to Requirements

| # | Original Implication | Justified Adjustment | Rationale |
|---|---|---|---|
| **R1** | "Show plans and decisions" (unspecified scope) | Show **decision-oriented summaries** on `Main` (`PLAN` metadata/goal/phases/validation + **Plan Decisions** `decisions:` + **`QUESTIONS`** + a compact zero-I/O **pending `GATE` callout**); keep full plan Markdown prose in `Files` and `<enter>`. | Preserves deck separation (`docs/reference/tui/agents-main-deck.md`) while surfacing everything needed to decide whether to press `<enter>`, switch to `Files`, or move on. |
| **R2** | "As quickly as possible" (could invite sync I/O) | Enforce **0 ms warm / ~20–65 ms cold with zero UI-thread disk I/O**: read already-warmed in-memory plan/sheet caches on frame 1, show zero-I/O stubs on cold miss, and run a dedicated Fast-Lane worker thread isolated from Batch 2. | Satisfies `tui_perf.md` Rule 11 (pure render path) and keeps `j`/`k` p95 < 16 ms while eliminating the perceived multi-second wait. |
| **R3** | Implicitly treats `Main` latency as the sole defect | Pair latency fixes with **visibility fixes**: prevent `SASE CONTEXT` from vanishing at 150 ms, fix session-container `ResponsivePlanSection` formatting, demote redundant `AGENT PROMPT`, and add a **non-sticky** Context landing for unsettled stopped rows. | Prevents fast enrichment from immediately disappearing behind `preferred_card = "reply"` or rendering malformed `Plan Decisions`. |
| **R4** | Might tempt fixing 1.8–3.6 s audit scans first | **Decouple** `PLAN`/decisions from Batch 2 via worker isolation now; defer Batch 2 store indexing to a separate `sase-core` follow-up (`decisions:rust-core-required`). | Cuts time-to-Plan by **~99%** immediately in pure Python without blocking on a two-repo `sase-core` release ratchet. |
| **R5** | Focuses on `PLAN` + `Plan Decisions` | Include **Gate Turn decisions** (`1 --gate ▲`) as a compact zero-I/O top-of-`Context` callout when unsettled. | On `sase-20s.w0` (the screenshot's own agent!), `verify_beads_after_creation.md` has no `decisions:` frontmatter — the active decision awaiting Bryan IS the `1 --gate ▲` plan approval gate pushed off-screen! |

---

## 4. Options Analysis

We evaluated four credible implementation strategies:

### Option A: Minimal Pipeline Bugfix Only
Fix the 5 latency/enrichment bugs (keep `immediate_detail_header_summary` at 150 ms, split Fast/Slow executors, fix `==` and `is` dedup bugs, skip second debounce for Fast Lane, peek pre-warmed plan cache). Leave deck layout, `AGENT PROMPT`, `preferred_card = "reply"`, pending gate visibility, and `_agent_context.py:274` untouched.
- **Pros:** Smallest diff (~200 LOC), zero visual/layout policy risk, drops latency from 2–4+ s to 0–65 ms.
- **Cons:** Does **not** solve the red-box UX completely: on `j`/`k` selection with `preferred_card = "reply"`, `Context` (`PLAN` + `Plan Decisions`) still disappears off-page as soon as `SASE CONTEXT` triggers `PAGED`; `1 --gate ▲` stays buried below `0 --plan` in `SPREAD`; `AGENT PROMPT` still duplicates `RAW PROMPT`; and session containers still render mangled `Plan Decisions` indentation.

### Option B: Split Fast/Slow Enrichment + Zero-I/O First-Paint + Pending-Action Visibility & Session-Container `PLAN` Fix *(Recommended)*
Combine Option A's latency architecture with targeted, layout-preserving visibility fixes inside the existing two-card (`Context` / `Reply`) Main deck model:
- Zero-I/O first-paint `PLAN` (+ `Plan Decisions`) from a pure-memory enrichment peek cache warmed by `warm_agent_session_plan_previews`, with zero-I/O stub fallback when cold.
- Isolated Fast-Lane / Slow-Lane executors + dedup/livelock fixes + direct Fast-Lane repaint.
- Fix `_agent_context.py:254-275` so session containers actually use `ResponsivePlanSection` (and `ResponsiveBeadSection`).
- Zero-I/O compact pending-`GATE` decision banner at top of `Context` (next to `QUESTIONS` / `PLAN`) when an unsettled gate exists.
- Non-sticky initial `Context` landing on unsettled stopped rows (and stop `,J` from permanently clobbering `preferred_cards["main"]`).
- Collapse redundant `AGENT PROMPT` when `RAW PROMPT` is already detached in `SESSION` (and optionally default secondary telemetry lanes like `MEMORY`/`SKILLS`/`WORKSPACES` to collapsed-with-count at default fold so `Context` stays compact and `SPREAD` works far more often).
- **Pros:** Solves **both** the latency bugs and the visual/ergonomic failure shown in the screenshot; preserves the existing `Context`/`Reply` card grammar, keymaps, and `tui_perf.md` invariants; pure Python in `sase` (no `sase-core` bottleneck).
- **Cons:** Slightly wider test/snapshot update surface (visual snapshots for session containers + fold/landing tests).

### Option C: Add a Dedicated 3rd Card (`Plan` / `Decisions`) or Pinned Banner Above Cards on Main
Either split `PLAN`/`Plan Decisions`/`QUESTIONS`/`GATE` into a new first card on `Main` (`Plan · Context · Reply`) or mount a permanent non-scrolling widget above `Main`'s scroll region.
- **Pros:** Guaranteed top visibility even while scrolling `Reply`.
- **Cons:** Heavy disruption to the deck/card mental model documented in `docs/reference/tui/agents-main-deck.md` and `~/bob/sase_blog_zettel/decks_cards_and_blocks.md`:
  - A **3rd card** forces an extra `Ctrl+J` hop everywhere, changes `preferred_card` migration/persistence, and breaks `SPREAD` mental symmetry (`Context` + `Reply`).
  - A **pinned non-scrolling banner** steals vertical viewport height on smaller terminals (splitting an already stacked `SESSION` + `MAIN` + `FOOTER` pane) and duplicates chrome for agents that have no plan or gate.

### Option D: Fix Batch 2 Audit-Log Performance in `sase-core` First
Keep the single enrichment worker, and solve the 1.8–3.6 s latency by moving `agent_bead_touches.json`, `memory_reads.jsonl`, `artifact_reads.jsonl`, and `artifacts/index.jsonl` to incremental/indexed lookups in `sase-core` (`decisions:rust-core-required`).
- **Pros:** Eliminates the 1.8–3.6 s CPU burn for secondary context lanes too.
- **Cons:** Wrong as a primary fix — requires coordinated `sase-core` + `sase` releases (`sase-core-revision.txt` ratchet), still leaves `plan-bead` architecturally coupled to slow stores (one future slow store regresses `PLAN` again), and fixes **none** of Bugs 1, 3, 4, 5 or the spatial/visibility problems. Best treated as **Phase 3 (complementary follow-up)**.

### Comparison Matrix

| Criterion | Option A (Pipeline Only) | Option B (Recommended) | Option C (3rd Card / Banner) | Option D (`sase-core` First) |
|---|---|---|---|---|
| Warm Time-to-Plan / Decisions | **0 ms** | **0 ms** | 0 ms (with Phase 1) | ~320 ms (still debounced) |
| Cold Time-to-Plan / Decisions | **~20–65 ms** | **~20–65 ms** | ~20–65 ms | ~350–500 ms |
| Fixes 150 ms `SASE CONTEXT` vanish & false `SPREAD` | Yes | **Yes** | Partial | No |
| Fixes `preferred_card="reply"` hiding `PLAN` | No | **Yes (non-sticky)** | Yes (by breaking 2-card model) | No |
| Surfaces pending `1 --gate ▲` without scrolling | No | **Yes** | Yes | No |
| Fixes session-container `Plan Decisions` formatting | No | **Yes** | N/A | No |
| Respects `tui_perf.md` p95 `j`/`k` < 16 ms | Yes | **Yes** | Risk (extra widgets) | Yes |
| Requires `sase-core` release coordination | No | **No (Phase 3 optional)** | No | Yes (blocking) |

---

## 5. Recommended Solution: Concrete Phased Plan

Implement **Option B** in two focused phases in `sase`, followed by an optional **Phase 3** in `sase-core`.

### Phase 1: Instant Plan & Decision Pipeline (Zero-I/O First Paint + Split Workers)

1. **Zero-I/O Pre-Warmed Plan Peek Cache (`src/sase/ace/tui/models/agent_associated_plan.py`, `_agent_associated_plan_cache.py`, `agent_session_preview_cache.py`):**
   - Add a small lock-protected, pure-memory `BoundedLRUCache` (e.g., 256 entries) storing `AgentPlanEnrichment` keyed by `associated_plan_cache_key(agent)` — with a `peek_cached_agent_plan_enrichment(agent)` getter that **never calls `stat()` or `open()`** (`tui_perf.md` Rule 11).
   - Populate this peek cache inside `resolve_agent_plan_enrichment` (so **both** `warm_agent_session_plan_previews` on list load AND the Fast-Lane detail worker feed it automatically — and in `warm_agent_session_plan_previews`, also store under the session container's `associated_plan_cache_key(agent)` when a child member resolves the session's plan).
   - Because `_cache_associated_plan_sheet` already runs inside `build_associated_plan_summary`, `_ASSOCIATED_PLAN_SHEET_CACHE` (Plan Decisions) is already warm alongside it!

2. **Never Drop `SASE CONTEXT` to `None` at 150 ms (`_agent_display_header_summary_cache.py`, `_agent_display_render_main.py`):**
   - Enhance `immediate_detail_header_summary(self, agent)` to:
     1. Start from `get_cached_detail_header_summary(self, agent)` if present.
     2. If `"plan-bead"` is not yet ready, call `peek_cached_agent_plan_enrichment(agent)`: on a hit, populate `associated_plan` / `phase_bead` and mark `"plan-bead"` in `ready_lanes` **without** writing to the TTL cache (so background mtime revalidation still runs once).
     3. On a cold miss where in-memory fields already prove a plan exists (`agent.plan_path`, `agent.archived_plan_path`, `agent.sdd_plan_path`, or a child turn's `plan_path`), render a compact zero-I/O `PLAN` stub line (basename + tier/action hint + `resolving…`, matching `QUESTIONS` in `_agent_questions_section.py:70-85`).
   - Change `_update_display_impl` (`_agent_display_render_main.py:155`) from `get_cached_detail_header_summary(self, agent)` to `immediate_detail_header_summary(self, agent)`. This completely eliminates the 150 ms disappearing-`SASE CONTEXT` glitch and the resulting false `SPREAD` flip.

3. **Split `_AgentDetailHeaderEnrichmentService` into Fast & Slow Single-Flight Executors (`_agent_display_header_worker.py`, `_agent_display_async.py`, `_agent_display_async_agent.py`):**
   - Replace the single `ThreadPoolExecutor(max_workers=1)` with two dedicated single-flight slots inside `_AgentDetailHeaderEnrichmentService`:
     - **Fast lane (`sase-detail-header-fast`, `max_workers=1`):** Batch 1 (`plan-bead`, `questions`, `wait-beads`, `macros`, `page-url`, `workspaces`, `tool-runs`) — 1–20 ms, completely unblocked by Batch 2.
     - **Slow lane (`sase-detail-header-slow`, `max_workers=1`):** Batch 2 (`artifacts`, `memory`, `glossary`, `skills`) and Batch 3 (`slow-tools`).
   - **Fix the dedup & cancellation bugs in both slots:**
     - Compare by `active.request.agent_identity == request.agent_identity` plus semantic freshness keys (`associated_plan_cache_key`, `questions_cache_key`) instead of Python object identity `active.request.agent is request.agent` — eliminating the `refresh: 2s` livelock when new `Agent` instances are built on background refresh.
     - Check `request.lanes <= active.lanes` (subset) instead of `active.lanes == request.lanes` — eliminating self-cancellation after Batch 1 publishes.
     - When `_finish_on_ui` promotes `_pending`, re-evaluate `should_refresh_detail_header_summary` so already-satisfied lanes are never recomputed.
     - Log exceptions via `log.warning(...)` in `_finish_detail_header_summary` instead of silently swallowing them.

4. **Eliminate the Double-Debounce Floor for Fast-Lane Arrivals (`_display_detail_render.py:604-640`, `_messages.py`):**
   - Include `fast_lane: bool` (or `resolved_lanes: frozenset[DetailContextLane]`) on `AgentDetailHeaderEnriched`.
   - When a Fast-Lane batch arrives for the still-selected agent and no rapid key-repeat burst is active (`NavigationGate` not actively gating), repaint the detail panel directly instead of waiting another 150 ms in `DetailPanelDebouncer`. Keep debouncing for Batch 2/3 arrivals so slow-lane publishes coalesce.
   - *(Optional refinement to benchmark during implementation)*: Consider triggering Fast-Lane resolution after a short **40–50 ms** settle timer (separate from the 150 ms full-file/reply debouncer) when `plan-bead` or `questions` is cold, cutting cold `j`/`k`-stop-to-Plan from ~170 ms down to ~60–75 ms without firing disk reads during 30 ms key-repeat scrolling.

### Phase 2: Main Deck Visibility, Pending Decisions & Session-Container Rendering

1. **Fix the Session-Container `ResponsivePlanSection` Bypass (`src/sase/ace/tui/widgets/prompt_panel/_agent_context.py:254-289`):**
   - When `agent_session_lane_levels is not None` and a lane (`PLAN`, `BEAD`, or `ARTIFACTS` with `bead_touches`) is expanded (`lane_level != FoldLevel.COLLAPSED`), emit the fold-anchored heading line and then register the remaining body span in `responsive_ranges` (or wrap the fold-anchored heading inside `ResponsivePlanSection` / `ResponsiveBeadSection` when folded mode is enabled).
   - Verify that on session containers with `decisions:` frontmatter, `Goal:` wraps cleanly indented under its label column and `Plan Decisions` render indented with a proper newline before the next lane.

2. **Surface Compact Pending-`GATE` Decision Callout at Top of `Context` (`_agent_display_header.py`, `_agent_gate_section.py`):**
   - When a session container has an unsettled `--gate` turn (`not gate_row_is_settled(turn)`), render a compact **zero-I/O** `PENDING GATE` / `DECISION` callout right next to `QUESTIONS` / `PLAN` using fields already in memory on the gate row (`gate_kind`, `gate_label`, `gate_start_status`, `gate_state`, and the action hint such as `<enter> review tale plan` — no bundle JSON read required on frame 1!).
   - Keep the full gate branches, option JSON, and transcript inside the `Reply` turn block (`build_gate_phase`). This guarantees that for agents like `sase-20s.w0` (whose active decision is a plan-approval gate rather than `decisions:` frontmatter), the pending decision is immediately visible at row 0 without scrolling past `0 --plan`'s chat chunks.

3. **Non-Sticky Context Landing for Unsettled Actionable Rows (`_agent_detail_context_landing.py`, `document_transitions_apply.py`):**
   - Separate **one-shot landing override** from **persisted sticky `preferred_card`**:
     - Fix `,J` (`request_main_context_landing`) so it lands on `Context` without overwriting persisted `preferred_cards["main"]` (which was clobbering Bryan's `"reply"` preference).
     - Decide (one small UX choice for Bryan before coding): should ordinary `j`/`k` selection onto an **unsettled stopped row** (`TALE`, `EPIC`, `LEGEND`, `QUESTION`, pending `GATE`) also apply a **non-sticky** initial landing on `Context` (returning automatically to `preferred_card = "reply"` on running/done rows), or only `,J`? **Recommendation:** Enable non-sticky `Context` landing for unsettled plan/question/gate rows on `j`/`k` as well, cleared the instant the user presses `Ctrl+J`/`Ctrl+K` — so `PLAN`, `Plan Decisions`, `QUESTIONS`, and pending `GATE` are never hidden behind `preferred_card = "reply"` when stepping through stopped agents.

4. **Tame `AGENT PROMPT` & Secondary Lane Bloat (`_agent_display_agent_session_render.py`, `_agent_context.py`):**
   - When `RAW PROMPT` is already detached into the `SESSION` identity header, collapse `AGENT PROMPT` behind a fold toggle (e.g. `▸ AGENT PROMPT` collapsed at `FoldLevel.EXPANDED`, open at `FoldLevel.FULLY_EXPANDED`) — removing the exact red-boxed duplication in `img/20261219_100242.png`!
   - At default session fold (`FoldLevel.EXPANDED`), keep high-signal decision lanes (`QUESTIONS`, `PENDING GATE`, `PLAN` + `Plan Decisions`, `BEAD`) expanded while defaulting secondary telemetry lanes (`ARTIFACTS`, `MEMORY`, `GLOSSARY`, `SKILLS`, `WORKSPACES`) to compact 1-line collapsed-with-count summaries (expanded via `za` or `zR` / `FULLY_EXPANDED`). This cuts typical `Context` height from ~60 lines down to ~15–20 lines, dramatically increasing how often `Main` fits comfortably in `SPREAD` mode (showing Plan + Decisions + Reply together!) and eliminating the jarring `SPREAD` → `PAGED` snap when Batch 2 finishes 2 seconds later.

### Phase 3 (Optional Follow-Up): Batch 2 Store Indexing in `sase-core`

Per `decisions:rust-core-required`, the multi-MB audit log queries (`query_touch_index_members`, `query_memory_audit`, `query_artifact_read_events`, `list_artifact_files`) live in `sase-core` with no Python fallback. Once Phase 1 isolates `PLAN`/decisions from Batch 2, a separate follow-up epic in `sase-core` (with coordinated `sase-core-revision.txt` pin bump in `sase`) can add incremental byte-offset/tail caching or a per-project SQLite/inverted index so Batch 2 itself drops from 1.8–3.6 s to < 50 ms on 100+ MB stores.

---

## 6. Verification Plan & Guardrails

Following `decisions:check-full-is-explicit` (`just check` as default) and `sase/memory/tui_perf.md`:

1. **Unit tests:**
   - `_AgentDetailHeaderEnrichmentService`: verify Fast-Lane completion does not block behind a slow Batch 2 task; verify subset `lanes` and refreshed `Agent` instances with identical `agent_identity` + plan/questions keys do **not** self-cancel or re-run Batch 2; verify error logging.
   - `immediate_detail_header_summary`: verify zero-I/O peek hit from `warm_agent_session_plan_previews` returns populated `associated_plan` + `Plan Decisions` sheet with zero `stat`/`open` calls (monkeypatch `Path.stat`/`open` to assert zero invocations on the render path).
   - `_agent_context.py`: verify session-container rows retain `ResponsivePlanSection` in `responsive_ranges["PLAN"]` and render indented `Goal:` + `Plan Decisions` with clean spacing before the next lane.
   - Landing policy: verify non-sticky `Context` landing on unsettled stopped rows does not mutate persisted `preferred_cards["main"]`.
2. **Pilot & Visual Tests:**
   - Pilot test driving `j`/`k` and `,J` onto a `TALE` session container with an active Batch 2 stall in flight, asserting `PLAN` + `Plan Decisions` + pending `GATE` callout appear in `< 100 ms` without `SASE CONTEXT` ever disappearing at 150 ms.
   - Update and inspect affected visual snapshots (per `sase/memory/tui.md`).
3. **Performance Regression Guardrails:**
   - Run `just check` and the existing `bench_detail_header_summary` / `j`/`k` navigation benchmarks in `docs/contribute/perf-runbook.md` to confirm p95 `j`/`k` stays well under the 16 ms frame budget and `test_tui_app_import_stays_under_startup_budget` remains green.

---

## Open Decisions for Bryan Before Implementing

1. **Non-sticky `Context` landing on `j`/`k`:** Should selecting an unsettled stopped row (`TALE`, `EPIC`, `LEGEND`, `QUESTION`, pending `GATE`) with ordinary `j`/`k` apply a non-sticky initial landing on `Context` (returning to `Reply` for running/done rows), or should `j`/`k` strictly obey `preferred_card = "reply"` and leave `Context` landing to `,J` only? *(Recommendation: non-sticky `Context` landing on unsettled stopped rows for both `j`/`k` and `,J`.)*
2. **Default folding of `AGENT PROMPT` & secondary telemetry lanes:** Are you happy collapsing `AGENT PROMPT` (when `RAW PROMPT` is already detached in `SESSION`) and secondary telemetry lanes (`MEMORY`, `GLOSSARY`, `SKILLS`, `WORKSPACES`, `ARTIFACTS`) to 1-line counts at default `FoldLevel.EXPANDED`, keeping `QUESTIONS`, `PENDING GATE`, `PLAN` (+ `Plan Decisions`), and `BEAD` open? *(Recommendation: yes — keeps `Context` tight enough that `SPREAD` shows Plan + Decisions + Reply together without jumping to `PAGED`.)*
