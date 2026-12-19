# Fast, Stable Plans and Decisions on the ACE Main Deck

> **Research query:** How should the `^fix-main-deck` task in `~/bob/sase.md` best be implemented, and is the plan a good idea or should a different approach be taken? Critique the plan, clearly call out any justified requirement adjustments, and recommend a solution.

![Infographic summarizing the root causes, two-phase fix, and landing guard for fast, stable plans and decisions on the ACE Main deck](main_deck_fast_plans_and_decisions_infographic.png)

## Bottom line

**Verdict: BUILD** — implement a **two-phase pure-Python fix in `sase`** (no blocking `sase-core` release coordination required; Batch 2 Rust audit-log indexing is an optional out-of-band follow-up):

1. **[Phase 1 — Zero-I/O First Paint, Fast/Slow Enrichment Isolation & Cache Freshness](#phase-1-zero-io-first-paint-and-worker-isolation) (`0 ms` warm / `< 100 ms` cold):** Keep `immediate_detail_header_summary` through the 150 ms full render so `SASE CONTEXT` never vanishes to `None`; add a zero-I/O pre-warmed `AgentPlanEnrichment` peek cache unified across session containers and plan-chain members; split `_AgentDetailHeaderEnrichmentService` into **Fast-Lane** (Batch 1: `plan-bead`, `questions`, and cheap metadata) and **Slow-Lane** (Batch 2/3 store scans) single-flight executors; fix the `==` subset self-cancellation and `is` object-identity `refresh: 2s` livelock; apply Fast-Lane arrivals without a second 150 ms debounce; and include the Plan Decisions sheet revision + per-lane timestamps in the summary cache.
2. **[Phase 2 — Main Viewport Context Protection & Session-Container Rendering](#phase-2-viewport-context-protection-and-session-container-presentation):** Fix `spread_block_card` / `land_document_spread_on_blocks` so `SPREAD` mode stops falling through from blockless `Context` to `Reply` and scrolling `PLAN` off screen; keep `Context` landing protection armed until initial `plan-bead` / `questions` resolution settles; add a non-sticky `Context` initial landing when selecting unsettled stopped rows via `j`/`k` (while keeping `,J`'s documented sticky `Context` contract intact); fix the session-container `ResponsivePlanSection` bypass in `_agent_context.py:254-289`; and render a compact zero-I/O `PENDING GATE` callout at the top of `Context` for unsettled custom (non-plan, non-question) gate turns.

## Screenshot diagnosis and researcher conflicts

The screenshot attached to `^fix-main-deck` (`~/bob/img/20261219_100242.png`, captured `10:02:42`) shows ACE on the Agents tab (`refresh: 2s`, `7 running`) with session container **`sase-20s.w0`** selected under `Stopped`:

- **Sidebar & footer state:** `sase (TALE) x6 ⌂1 sase-20s.w0   09:50:08 · 👋 7m59s`, footer `<enter> review tale plan`, jump bar `0 --plan ✓   1 --gate ▲   2 sase-20s ✓`.
- **Red-boxed failure:** Bryan boxed the entire `Context` card of `◆ MAIN  SPREAD  Context · ▾ Reply`. Inside `Context`, `SASE CONTEXT` and `PLAN` are completely absent — row 0 begins directly at `AGENT PROMPT`, followed immediately by `── ▾ Reply ──` and `0 --plan`'s timestamped narrative (ending at `09:49:52`: *"I investigated `^fix-sase-init-2` and submitted a **medium tale plan** for approval"*), pushing `1 --gate ▲` off the bottom of the screen.

### Settled review stall versus live draft streaming

**`cdx` & `gem` overrule `grk`:** `grk` misread `img/20261219_100242.png` as an *in-flight* planner turn that had passed `sase plan validate` and not yet executed `sase plan propose`, and therefore proposed publishing a new `live_plan.json` from `sase plan validate` while leaving enrichment and viewport landing untouched. Visual and artifact forensics conclusively refute that premise:

1. **The plan had already been proposed and archived for 11+ minutes:** `0 --plan ✓` finished at `09:49:52`, `plan_path.json` was already persisted, `1 --gate ▲` had been waiting `7m59s`, and `<enter> review tale plan` was already active in the footer.
2. **`DetailHeaderSummary` was `None` at `scroll_y == 0`:** The Main scrollbar thumb starts at the very top of the track (`scroll_y == 0`), proving `SASE CONTEXT` was omitted rather than scrolled off. Row 2 of `SESSION` (`⏳ sase-20s ✓ ↳ · ▾ 1/2`) also lacks its recorded `["gh", "plan"]` macro chips (`_identity_header_compact.py:354`), confirming that not even Batch 1 had painted.
3. **Why `live_plan.json` (`grk`) is the wrong mechanism for `^fix-main-deck`:** While a planner is still actively iterating before `sase plan propose`, no gate exists and the reviewer cannot act on transient draft rewrites. Worse, `grk`'s design explicitly hands off back to the existing `PLAN` enrichment lane after `propose` — leaving **100% of the [stopped-review latency, livelock, formatting, and scroll-displacement bugs](#root-cause-analysis) unfixed**. Pre-propose draft streaming is rejected for this task.

### Viewport landing stickiness and prompt folding

Comparing `cdx`, `gem`, `docs/reference/tui/agents-main-deck.md`, and `tests/ace/tui/widgets/decks/` resolved three subtle UX disagreements:

1. **Both `SPREAD` scroll displacement (`cdx`) and `PAGED` card flipping (`gem`) are real — and independent:**
   - `cdx` ran a headless Textual 8.0.1 `_DetailApp` harness sampling the compositor every 10 ms and proved that even when `PLAN` + decisions load at **132 ms** in **`SPREAD` mode** with `Context` requested, `Main` auto-scrolls down to row 15 (`Reply`) by **523–661 ms**, scrolling `PLAN` and decisions off screen.
   - `gem` proved that when `SASE CONTEXT` pushes `Context + Reply` past `1.5 × viewport` into **`PAGED` mode**, a user whose sticky preference is `preferred_cards["main"] == "reply"` is immediately flipped away from `Context` to `Reply` on `j`/`k` selection.
   - **Synthesis:** [Both paths](#four-viewport-and-session-container-rendering-defects) must be fixed together; fixing only one leaves the other mode broken.
2. **Keep `,J` sticky (`cdx` & spec overrule `gem`), and make `j`/`k` non-sticky on unsettled stopped rows:**
   - `gem` proposed making `,J` (`request_main_context_landing`) non-sticky. However, `docs/reference/tui/agents-main-deck.md:107` and `test_same_subject_paged_landing_makes_context_sticky_and_resets_scroll` (`tests/ace/tui/widgets/decks/test_deck_context_landing.py:105`) explicitly specify and test that `,J` makes `Context` sticky for that Main panel. Keep `,J` sticky as specified, and apply a **non-sticky per-selection `Context` override** only when `j`/`k` selects an unsettled stopped row.
3. **Do NOT collapse `AGENT PROMPT` or secondary `SASE CONTEXT` lanes by default (spec audit overrules `gem`):**
   - `docs/reference/tui/agents-main-deck.md:161` documents that because `RAW PROMPT` in the detached `SESSION` header is outside `,/` deck search, `,/` relies on `AGENT PROMPT` in `Main` to find prompt words (`_agent_display_agent_session_render.py:85-86`). Moreover, `SASE CONTEXT → PLAN` *already* renders **above** `AGENT PROMPT` whenever `summary` is non-`None`; `AGENT PROMPT` only occupied row 0 in the screenshot because `summary` was `None`.

## Root cause analysis

**Reader question:** Why do plans vanish today, and how does the proposed pipeline keep them visible?

Comparison of today's dropped summary, single-worker stall, and Reply displacement against the proposed warm peek, isolated fast worker, and Context landing guard.

```mermaid
---
title: "Why do plans vanish today, and how does the proposed pipeline keep them visible?"
accTitle: "Main deck plan delivery and landing comparison"
accDescr: "Compares today's dropped summary, single-worker stall, and Reply displacement on the left against the proposed warm peek, isolated fast worker, and Context landing guard on the right."
config:
  layout: dagre
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 230
---
flowchart TB
  subgraph PROPOSED["Proposed"]
    direction TB
    P1["`**First & 150 ms paint**<br/>Peeks warm plan or stub`"]
    P2["`**Isolated fast worker**<br/>Resolves plan & questions`"]
    P3["`**Direct fast repaint**<br/>Skips second debounce`"]
    P4["`**Main viewport**<br/>Holds top of Context`"]
    P1 -.->|"proposed cold miss"| P2
    P2 -.->|"proposed direct apply"| P3
    P3 -.->|"proposed Context guard"| P4
  end
  subgraph TODAY["Today"]
    direction TB
    T1["`**150 ms full render**<br/>Drops uncached summary`"]
    T2["`**Single header worker**<br/>Waits on 2-4 s Batch 2`"]
    T3["`**Second 150 ms debounce**<br/>Delays Batch 1 repaint`"]
    T4["`**Main viewport**<br/>Scrolls or pages to Reply`"]
    T1 -->|"queues all 12 lanes"| T2
    T2 -->|"posts Batch 1 event"| T3
    T3 -->|"spread or sticky Reply"| T4
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class T1,T2,T3,T4 risk
  class P1 focus
  class P2,P3,P4 outcome
  class P1 proposed
  class P2 proposed
  class P3 proposed
  class P4 proposed
  style TODAY fill:none,stroke:#C0392B
  style PROPOSED fill:none,stroke:#2E7D4F
```

*Caption: Today's pipeline erases the uncached `SASE CONTEXT` header at 150 ms, queues fast plan resolution behind multi-second Batch 2 audit scans, adds a second 150 ms debounce, and lets Reply block/card landing move the plan off screen; the proposed pipeline keeps a warm plan or zero-I/O stub at 0 and 150 ms, isolates Batch 1 on a fast worker with direct repaint, and guards Context top-landing until review lanes settle.*

### Measured latencies and widget reproduction

Live benchmarks against Bryan's production project stores (`~/.sase/projects/gh_sase-org__sase/`) and `cdx`'s headless Textual 8.0.1 `_DetailApp` experiments establish where the time actually goes:

| Measurement | Cold Latency | Warm Latency | Notes |
|---|---:|---:|---|
| `plan-bead` (plain tale, ~6 KB) | **2.2–6.4 ms** | **0.2–0.4 ms** | 2 file opens cold, 0 warm |
| `plan-bead` + `load_stamped_decisions` (frozen sibling / live definitions) | **6.4–70.4 ms** | **0.15–0.17 ms** | Cached in `_ASSOCIATED_PLAN_SHEET_CACHE` |
| **Full Batch 1** (`plan-bead`, `questions`, `macros`, `workspaces`, `wait-beads`, `tool-runs`, `page-url`) | **2.6–16.9 ms** | **< 2 ms** | Per-agent small files + indexed SQLite |
| **Full Batch 2** (`artifacts`, `memory`, `glossary`, `skills` across 122+ MB JSON/JSONL logs) | **1,809–3,626 ms** | **~27 ms** | `agent_bead_touches.json` (14 MB: 1.6 s), `memory_reads.jsonl` (25 MB: 557 ms), `artifact_reads.jsonl` (18 MB: 526 ms), `index.jsonl` (59 MB: 331 ms) |
| **Full Batch 3** (`slow-tools`) | **134–248 ms** | **< 5 ms** | `tool_calls.jsonl` |

In `cdx`'s `_DetailApp` compositor sampling (even with Batch 2 stubbed out):

- **Current code:** `PLAN · resolving…` appeared at 30 ms, vanished at 341 ms when `AGENT PROMPT` painted, `PLAN` + decision first appeared at **591 ms**, and automatic `Reply` block landing scrolled it off screen (`scroll_y = 15`) by **661 ms**.
- **Early `plan-bead` only (no landing fix):** Decision appeared at **132 ms** and still scrolled off screen (`scroll_y = 15`).
- **Early `plan-bead` + Context landing guard:** Decision appeared at **137 ms** and stayed pinned at **`scroll_y = 0`**.

### Six pipeline and cache defects

All paths below are relative to `src/sase/ace/tui/` unless noted:

1. **150 ms Disappearing-Section Bug (`widgets/prompt_panel/_agent_display_render_main.py:155`, `_agent_display_header_context.py:56-84`):** `update_header_only` (`t = 0 ms`) passes `immediate_detail_header_summary` (showing `SASE CONTEXT` with `PLAN · resolving…`). At 150–300 ms, `_update_display_impl` calls `get_cached_detail_header_summary`, gets `None` (enrichment does not start until `_agent_display.py:129`, *after* `_update_display_impl`), omits `SASE CONTEXT` entirely, collapses `Context` to `AGENT PROMPT`, and tricks `DeckPanel` into false `SPREAD`.
2. **Single-Worker Head-of-Line Blocking (`widgets/prompt_panel/_agent_display_header_worker.py:227`):** `_AgentDetailHeaderEnrichmentService` runs all 3 batches on one `ThreadPoolExecutor(max_workers=1)`. Because Batch 2 loaders (`_bead_touches_loader.py:73-84`, `memory_reads.py:55-61`, `artifact_reads.py:57-63`) cache per-agent results invalidated on `(dev, ino, mtime_ns, size)` changes, active background agents cause frequent **1.8–3.6 s** non-preemptible Batch 2 scans on agent A that trap agent B's **2–17 ms** Batch 1 in `self._pending`.
3. **Self-Cancelling Batch Streaming & `refresh: 2s` Identity Livelock (`_agent_display_header_worker.py:99-121, 293-294`):**
   - *Subset self-cancellation (`==` vs `<=`):* When Batch 1 publishes and triggers `update_display`, `should_refresh_detail_header_summary` requests the 5 remaining lanes (`Batch 2 | Batch 3`) while `active.lanes` holds all 12. `active.lanes == request.lanes` is `False`, so `submit()` cancels the active worker and queues a duplicate 5-lane job that `_finish_on_ui` starts without re-checking the cache.
   - *Object-identity livelock (`is` vs `agent_identity`):* Every `refresh: 2s` tick constructs fresh `Agent` instances; `active.request.agent is request.agent` fails and cancels in-flight enrichment every 2 seconds.
4. **Stacked Debounce Floor (`actions/agents/_display_detail_render.py:267-293, 521, 638`):** `NavigationGate` (250 ms) can re-arm the initial 150 ms `DetailPanelDebouncer` to ~300 ms; compact projected-row hydration (`_hydrate_projected_record_detail`) schedules another 150 ms debounce on completion; and `on_agent_detail_header_enriched` routes Batch 1 through `schedule_owned_inbox_detail_update` for *another* 150 ms debounce.
5. **Missing Decision-Sheet Token, TTL Starvation & Silent Worker Errors (`_agent_display_header_summary_cache.py:64-85, 196-232, 267-283, 331-373`, `models/_agent_associated_plan_summary.py:23-105`, `_agent_display_async_agent.py:233`):**
   - `_LANE_FIELDS["plan-bead"]` covers only `("associated_plan", "phase_bead")`, omitting the Plan Decisions sheet (`(sheet, decided_by, decided_via)`), which `_agent_plan_section.py:45-110` looks up out-of-band by path. Settling `.plan-decisions.json` at the same path leaves `lane_content_tokens` and `content_token` unchanged.
   - `DetailHeaderSummaryCacheEntry` compares per-lane TTLs against a single `cached_monotonic` timestamp reset on *every* partial merge, so 5 s `slow-tools` merges can postpone 30 s `plan-bead` revalidation indefinitely.
   - `_finish_detail_header_summary` drops `error is not None` silently with no warning log.
6. **Session-Root Plan Target Mismatch & Discarded Pre-Warm (`models/agent_session_preview_cache.py:211-265`, `models/_agent_status_agent_session_planner.py:32-59`, `models/agent_associated_plan.py:66-149`):**
   - `warm_agent_session_plan_previews` already resolves `AgentPlanEnrichment` (and populates `_PLAN_FILE_CACHE` + `_ASSOCIATED_PLAN_SHEET_CACHE`) off-thread for sidebar rows, then discards the `AgentPlanEnrichment` object.
   - **Lead-researcher finding:** On a native plan-chain session container (`is_natively_recognized_plan_root(parent) == True`), `pull_plan_metadata_from_agent_session_members` intentionally avoids mutating `parent` so question-first status normalization is preserved. Consequently, if `0 --plan` asked `/sase_questions` first and a later child (`2 --plan`) proposed the plan — or if a `--2` feedback turn proposed a revised plan at a new path — `parent.archived_plan_path` remains `None` or points to stale `v1`, so `resolve_agent_plan_enrichment(parent)` misses or misresolves the active plan while `warm_agent_session_plan_previews` (walking `reversed(concrete_agent_session_member_rows(parent))`) finds the newest member's plan.

[The session plan-lookup diagram](#figure-session-plan-lookup) contrasts the two lookup paths: the sidebar checks the newest turns first, whereas Main can miss a later proposal or revision at the session root.

<div id="figure-session-plan-lookup">

```mermaid
---
title: "Why can Main miss a plan the sidebar found?"
accTitle: "Plan lookup in a sequential session"
accDescr: "Today the sidebar finds a later plan while Main can read an empty or stale session root. The proposal chooses the newest member with direct plan metadata or falls back to the root."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart LR
  subgraph PROPOSAL["Proposed · Shared lookup for Main and sidebar"]
    direction TB
    Q{{"`**Member with direct<br/>plan metadata?**`"}}
    MEMBER["`**Plan author**<br/>Newest matching member`"]
    ROOT["`**Session root**<br/>Use as fallback`"]
    KEY["`**Same target for both**<br/>Cache key and plan lookup`"]
    Q -.->|Yes| MEMBER
    Q -.->|No| ROOT
    MEMBER -.-> KEY
    ROOT -.-> KEY
  end
  subgraph TODAY["Today · A later turn proposed the plan"]
    direction TB
    M["`**Main**<br/>Reads the session root`"]
    S["`**Sidebar preview**<br/>Newest turns first`"]
    OLD["`**Missing or stale plan**<br/>No path or version 1`"]
    NEW["`**Current plan**<br/>Found on a later turn`"]
    M -->|"path absent or stale"| OLD
    S -->|"finds the plan path"| NEW
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class M,S,Q,MEMBER,ROOT focus
  class OLD risk
  class NEW,KEY outcome
  class Q proposed
  class MEMBER proposed
  class ROOT proposed
  class KEY proposed
  style TODAY fill:none,stroke:#3B78C2
  style PROPOSAL fill:none,stroke:#2E7D4F
```

_The proposed lookup uses the newest plan-chain member with direct plan metadata, falling back to the session root._

</div>

### Four viewport and session-container rendering defects

1. **`SPREAD` Block-Landing Fallthrough (`widgets/decks/document_transitions_apply.py:274-305`, `widgets/decks/card_documents.py:57-72`, `widgets/_agent_detail_context_landing.py:85-132`):** The comment at `document_transitions_apply.py:293` states `# Sticky-Reply landing replaces the top start when the preferred card carries blocks`, yet `spread_block_card(document, preferred="context")` checks `card.has_block_navigation` (`False` on `Context`) and **falls through** to `for card in document.cards: if card.has_block_navigation: return card` (`Reply`), scrolling `Context` off screen! Simultaneously, `_maybe_apply_main_context_landing` sets `request.landed = True` on the first non-partial un-enriched document, before `PLAN` even arrives.
2. **`PAGED` Flip Under Sticky `preferred_card = "reply"` (`document_transitions_apply.py:136, 222`):** When `SASE CONTEXT` lands and pushes `Main` over `1.5 × viewport` into `PAGED`, `preferred_card == "reply"` wins unconditionally on ordinary `j`/`k` selection, flipping away from `Context` the instant `PLAN` becomes ready.
3. **Session-Container `ResponsivePlanSection` Bypass (`widgets/prompt_panel/_agent_context.py:254-289`):** When `agent_session_lane_levels is not None` (every session container row, including `sase-20s.w0`), `append_agent_context_section` slices `lane` (`plan_section.logical_text`) and executes `continue` at line 274 before registering `responsive_ranges["PLAN"]` (and `"BEAD"` / `BEAD_TOUCHES_SECTION_ID`). `ResponsivePlanSection.__rich_console__` never runs: `Goal:` wraps flush to column 0 and `Plan Decisions` render flush to column 0 with no indentation and no trailing newline before `ARTIFACTS`.
4. **Unsettled Custom Gate Turns Hidden Off-Screen:** `/sase_questions` rounds already render at the top of `Context` (`QUESTIONS` with zero-I/O stubs), and plan-review gates correspond to `SASE CONTEXT → PLAN` + footer `<enter> review <tier> plan`, but unsettled custom/sudo/launch `--gate` turns only render inside `Reply`'s newest `CardBlock` at the bottom of the transcript.

## Critique and requirement adjustments

**Is `^fix-main-deck` a good idea?** **Yes.** Reviewing proposed plans (`PLAN`/`TALE`/`EPIC`/`LEGEND`), Plan Decisions (`decisions:`), `/sase_questions`, and pending gates is the highest-leverage human-in-the-loop interaction in ACE.

**Why a literal one-line implementation fails:** Treating *"shown as quickly as possible"* as "read plan files synchronously on `j`/`k`" would violate `sase/memory/tui_perf.md` Rules 1, 2, 8, and 11 (breaking the `< 16 ms` p95 `j`/`k` budget), while speeding up `plan-bead` alone still fails when `SPREAD` [block fallthrough](#four-viewport-and-session-container-rendering-defects) or `PAGED` `preferred_card = "reply"` moves `Context` out of the viewport.

| # | Literal / Naive Reading | Justified Requirement Adjustment | Rationale |
|---|---|---|---|
| **R1** | Show full plans and decisions in Main | Surface **decision-ready summaries** in `Main → Context` (`PLAN` header/goal/size/path/phases + **Plan Decisions** sheet + **`QUESTIONS`** + compact zero-I/O **custom `PENDING GATE` callout**); keep full Markdown prose and interactive editing in `Files` and `<enter>`. | Preserves `Context`/`Reply` deck roles (`docs/reference/tui/agents-main-deck.md`) without turning `Context` into a 200-line wall of Markdown. |
| **R2** | "As quickly as possible" (risks sync I/O or tighter global polling) | Target **first frame (`0 ms`) on warm cache** and **`< 100–200 ms` cold** with **zero UI-thread `stat`/`open` calls** and unchanged 30 s settled-lane TTL. | Respects `tui_perf.md` Rules 8, 10, and 11 and keeps `j`/`k` p95 `< 16 ms`. |
| **R3** | Optimize latency only | Define **"shown" = painted early AND still visible at row 0 after layout settles** across both `SPREAD` and `PAGED` transitions, while preserving explicit user scroll/card/block moves. | `cdx`'s `_DetailApp` trial proved a 132 ms plan still vanishes by 523 ms without the landing fix. |
| **R4** | Treat freshness separately from speed | Carry frozen Plan Decisions display data + semantic revision in `DetailHeaderSummary` and track per-lane timestamps, while resolving session containers against their active plan-bearing member. | Stale v1 plans or unrefreshed accepted decisions are worse than a 50 ms wait. |
| **R5** | Fix slow Batch 2 audit scans in `sase-core` first | Isolate Batch 1 on a dedicated Fast-Lane worker in Python now; file Batch 2 store indexing in `sase-core` (`decisions:rust-core-required`) as a non-blocking follow-up. | Cuts time-to-Plan by ~99% immediately without blocking on a two-repo `sase-core-revision.txt` release ratchet. |

## Alternatives evaluated

| Approach | Verdict | Why |
|---|---|---|
| **Two-phase Python pipeline + viewport landing + session-container fix** | **Recommended** | Solves all 6 temporal/cache defects and all 4 viewport/formatting defects while honoring `tui_perf.md` and existing deck contracts. |
| **Pipeline-only fix (no landing or session-container changes)** | Rejected | `PLAN` lands in 0–65 ms, then scrolls away in `SPREAD` (`spread_block_card` fallthrough), flips to `Reply` in `PAGED`, and renders unindented `Plan Decisions` on session containers. |
| **Publish `live_plan.json` from `sase plan validate` (`grk`)** | Rejected | Misdiagnoses `img/20261219_100242.png`; fixes 0% of stopped plan reviews and adds file-follow churn during unactionable draft loops. |
| **Add a 3rd `Plan` card or pinned banner above `Main`** | Rejected | Breaks the 2-card `Context`/`Reply` mental model, adds extra `Ctrl+J` hops, and steals vertical height on every session without a plan. |
| **Collapse `AGENT PROMPT` & secondary lanes by default (`gem` Part 2.4)** | Rejected as default | Breaks `,/` deck search over prompt words (`docs/reference/tui/agents-main-deck.md:161`) and alters `AGENT_SESSION_FOLD_SCALE` across non-review sessions; unnecessary once `SASE CONTEXT` stays above `AGENT PROMPT`. |
| **Index Batch 2 stores in `sase-core` before touching TUI** | Deferred (follow-up) | Requires coordinated two-repo release and fixes none of the 150 ms drop, worker self-cancellation, formatting, or viewport landing bugs. |

## Recommended solution

Recommended solution for `research.7b.plan`:

### Phase 1 zero-IO first paint and worker isolation

1. **Unify Session-Container Plan Target & Add Zero-I/O Peek Cache (`models/agent_associated_plan.py`, `models/_agent_associated_plan_summary.py`, `models/agent_session_preview_cache.py`):**
   - Extract a shared, pure-in-memory helper selecting the [authoritative plan-enrichment target](#figure-session-plan-lookup) for a sequential session container (`is_agent_session_container_row == True`): prefer the newest concrete plan-chain member carrying direct plan metadata (`--plan`, `--2`, etc.), falling back to the session root, without mutating `parent` fields during status normalization and without borrowing a phase worker's bead preview as an authored plan. Use this target in both `associated_plan_cache_key` and `resolve_agent_plan_enrichment`.
   - Attach an immutable `PlanDecisionSheetSnapshot` (`sheet`, `decided_by`, `decided_via`, `(plan_sig, sibling_sig)`) directly onto `AssociatedPlanSummary` (or `DetailHeaderSummary` under `_LANE_FIELDS["plan-bead"]`) so renderers read the resolved snapshot rather than an unversioned side dictionary, and `with_detail_header_summary_lane_tokens` automatically hashes decision changes.
   - Maintain a lock-protected, bounded in-memory LRU (`peek_cached_agent_plan_enrichment(agent)`, max 256 entries, **zero `stat`/`open` calls**) populated whenever `resolve_agent_plan_enrichment` runs (both during `warm_agent_session_plan_previews` and detail enrichment).
2. **Keep `SASE CONTEXT` Alive Through the 150 ms Render (`widgets/prompt_panel/_agent_display_header_summary_cache.py`, `_agent_display_render_main.py`):**
   - In `immediate_detail_header_summary(widget, agent)`: start from `get_cached_detail_header_summary`; if `"plan-bead"` is not ready, check `peek_cached_agent_plan_enrichment(agent)` and populate `associated_plan` / `phase_bead` in the returned transient summary (still **not** written back to the widget TTL cache, so off-thread signature revalidation runs once). On a cold miss, keep `"plan-bead"` absent from `ready_lanes` so `SASE CONTEXT` holds `PLAN · resolving…` truthfully.
   - In `_update_display_impl` (`_agent_display_render_main.py:155`), replace `get_cached_detail_header_summary(self, agent)` with `immediate_detail_header_summary(self, agent)` so `SASE CONTEXT` never disappears at 150 ms.
3. **Split Fast/Slow Enrichment Workers & Fix Cancellation/TTL Bugs (`_agent_display_header_worker.py`, `_agent_display_async.py`, `_agent_display_async_agent.py`, `_agent_display_header_summary_cache.py`):**
   - Give `_AgentDetailHeaderEnrichmentService` two independent single-flight executors (`max_workers=1` each), preserving `shutdown()` and `drain()` across both futures:
     - **Fast executor (`sase-detail-header-fast`):** `LANE_RESOLUTION_BATCHES[0]` (`plan-bead`, `questions`, `wait-beads`, `macros`, `workspaces`, `tool-runs`, `page-url`). Also kick off Fast-Lane submission immediately when `_hydrate_projected_record_detail` accepts the selected Inbox row.
     - **Slow executor (`sase-detail-header-slow`):** `LANE_RESOLUTION_BATCHES[1]` and `[2]` (`artifacts`, `memory`, `glossary`, `skills`, `slow-tools`). Note: because `_build_detail_header_summary_impl` (`_agent_display_header_summary.py:209`) needs `resolved_plan_paths` to filter plan files out of `artifacts`, reuse the already-cached/peeked plan paths in Slow-Lane rather than blocking Fast-Lane.
   - Deduplicate active/pending jobs per slot using `request.agent_identity == active.request.agent_identity`, `associated_plan_cache_key`, `questions_cache_key`, attempt mode/pin, and **subset coverage (`request.lanes <= active.lanes`)** instead of `is` and `==`; re-check `should_refresh_detail_header_summary` before starting `_pending`.
   - Track per-lane `lane_cached_monotonic: Mapping[DetailContextLane, float]` on `DetailHeaderSummaryCacheEntry` (updating timestamps only for newly resolved lanes) so 5 s `slow-tools` refreshes never reset 30 s `plan-bead` age, and log worker exceptions with `log.warning` in `_finish_detail_header_summary`.
4. **Direct Repaint on Fast-Lane Content Change (`actions/agents/_display_detail_render.py`, `_messages.py`):**
   - Carry `fast_lane: bool` and `content_changed: bool` on `AgentDetailHeaderEnriched`. When a Fast-Lane batch changes content for the currently selected Inbox row and `NavigationGate` is not mid-burst, repaint the detail header/Main Context on the next UI turn without routing through a second 150 ms `DetailPanelDebouncer` wait (keep trailing debounce coalescing for Slow-Lane Batch 2/3 arrivals).

[The worker-cancellation diagram](#figure-worker-cancellation) shows how a fresh `Agent` object or a request for the five remaining lanes can cancel a covering job today, alongside the proposed deduplication checks.

<div id="figure-worker-cancellation">

```mermaid
---
title: "Why can a refresh cancel useful work?"
accTitle: "Two causes of cancellation and the proposed checks for duplicate work"
accDescr: "Today either a narrower request or a new Agent object can cancel work. The proposal keeps work when identity, plan, questions and attempt keys match and all requested lanes are covered."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 20
    wrappingWidth: 238
---
flowchart LR
  subgraph NEXT["Proposed · Both checks must pass within a worker"]
    direction TB
    D["`**Lane coverage**<br/>Requested vs. active lanes`"]
    E["`**Identity**<br/>Agent, plan, questions<br/>and attempt settings`"]
    F["`**Keep active work**<br/>Skip the duplicate request`"]
    D -.->|"subset or equal"| F
    E -.->|"keys match"| F
  end
  subgraph NOW["Today · Either mismatch cancels the job"]
    direction TB
    A["`**Lane coverage**<br/>5 of 12 left after Batch 1`"]
    B["`**Identity**<br/>New Agent object every 2 s`"]
    C["`**Work cancelled**<br/>Even for the same agent`"]
    A -->|"lane sets differ"| C
    B -->|"objects differ"| C
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class A,B,D,E focus
  class C risk
  class F outcome
  class D proposed
  class E proposed
  class F proposed
  style NOW fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F
```

_The proposed worker keeps the active job when its keys match and it covers every requested lane._

</div>

### Phase 2 viewport context protection and session-container presentation

1. **Fix `SPREAD` Block-Landing Fallthrough & Protect Context Until Review Lanes Settle (`widgets/decks/card_documents.py`, `document_transitions_apply.py`, `widgets/_agent_detail_context_landing.py`):**
   - In `spread_block_card(document, preferred)` (`card_documents.py:57-72`): when `preferred is not None` and `document.card(preferred)` exists in `document`, return that card **only if** `card.has_block_navigation` is `True`, and otherwise return **`None`** (do **not** fall through to `Reply` when the caller explicitly asked for blockless `Context`!). Keep deliberate `(` / `)` block-step commands routed through their own explicit block-target lookup so stepping blocks from `Context` still works.
   - Keep `_MainContextLanding` armed across initial partial/un-enriched deliveries until `"plan-bead"` and `"questions"` have resolved for that subject (or immediately release on any explicit user scroll, card cycle, block jump, deck switch, attempt pin, or subject change).
2. **Non-Sticky `Context` Landing on `j`/`k` for Unsettled Actionable Stopped Rows (`widgets/_agent_detail_context_landing.py`, `actions/agents/_display_refresh.py`):**
   - Keep `,J` (`request_main_context_landing`) sticky as required by `docs/reference/tui/agents-main-deck.md:107` and `test_deck_context_landing.py`.
   - Add `request_transient_main_context_landing(identity)` for ordinary Inbox `j`/`k` selection when the newly selected row is an unsettled stopped review/decision target (`is_stopped_agent(agent)` with pending plan review `is_pending_plan_review_status`, unsettled question gate, or unsettled custom gate): pass `effective_preferred_card = CONTEXT_CARD_ID` for that selection without mutating `DeckPanelState.preferred_cards` or `ace_agents_deck_state.json`. Moving `j`/`k` back to a running or completed row automatically resumes the user's sticky `preferred_card` (e.g. `"reply"`).
3. **Fix Session-Container `ResponsivePlanSection` Bypass (`widgets/prompt_panel/_agent_context.py:254-289`):**
   - When `agent_session_lane_levels is not None` and a responsive lane (`PLAN`, `BEAD`, or `ARTIFACTS` with `bead_touches`) is expanded (`lane_level != FoldLevel.COLLAPSED`), preserve its `responsive_ranges` entry (wrapping the fold-anchored lane header inside `ResponsivePlanSection` / `ResponsiveBeadSection` or registering the full lane span) so session containers get proper `Table.grid` column wrapping on `Goal:` and indented `Plan Decisions` spacing before `ARTIFACTS`.
4. **Compact Zero-I/O Custom `PENDING GATE` Callout (`widgets/prompt_panel/_agent_display_header.py`):**
   - When a session container has an unsettled `--gate` turn (`not gate_row_is_settled(turn)`) whose `gate_kind` is **neither** `"question"` (already covered by `QUESTIONS`) **nor** `"plan"`/`"epic_plan"` (already covered by `SASE CONTEXT → PLAN` + footer `<enter> review <tier> plan`), render a compact zero-I/O `PENDING GATE` summary in `Context` ahead of `SASE CONTEXT` from in-memory gate fields (`gate_kind`, `gate_label`, `gate_state`).

[The Context-landing state diagram](#figure-context-landing) traces the proposed transitions that keep `Context` at the top through partial updates without changing the saved card for running or completed rows.

<div id="figure-context-landing">

```mermaid
---
title: "When would Main release the Context guard?"
accTitle: "When would Main stop holding Context at the top?"
accDescr: "On a stopped row awaiting a review, question or gate decision, ordinary row navigation would temporarily prefer Context through partial updates. Either both lookups finish or user action releases the guard. Running and completed rows use the saved card."
---
stateDiagram-v2
  direction TB
  state "Saved card<br/>(e.g. Reply)" as Saved
  state "Context at top<br/>for this row" as Held
  state "Guard off" as Free
  Saved --> Held: j/k to a stopped row<br/>needing a decision
  Held --> Held: Partial update
  Held --> Free: Both lookups finish<br/>(plan and questions)
  Held --> Free: User scrolls, pins an<br/>attempt or changes card,<br/>block, deck or subject
  Free --> Saved: j/k to a running<br/>or completed row
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class Saved,Free focus
  class Held outcome
  class Held proposed
  class Free proposed
```

_The proposed guard releases when both plan and question lookups finish or when the user navigates or pins an attempt._

</div>

## Open questions and recommended defaults

Every open policy choice below carries a concrete recommended default so `research.7b.plan` can author an immediately executable plan:

| # | Open Question | Options | Recommended Default |
|---|---|---|---|
| **Q1** | Should ordinary `j`/`k` selection onto an unsettled stopped row (`PLAN`/`TALE`/`EPIC`/`LEGEND`, `QUESTION`, pending `GATE`) apply a **non-sticky** initial `Context` landing when the user's sticky preference is `"reply"`? | **(A)** Yes — non-sticky `Context` landing on unsettled stopped rows; `,J` stays sticky; running/done rows keep sticky `"reply"`.<br/>**(B)** No — `j`/`k` strictly follows sticky `preferred_card`; only `,J` lands on `Context`. | **Option A** — guarantees stopped plans and decisions are visible when stepping through `Stopped` rows with `j`/`k` without clobbering `"reply"` for running/done agents or breaking `test_deck_context_landing.py`. |
| **Q2** | Should `AGENT PROMPT` and secondary `SASE CONTEXT` lanes (`ARTIFACTS`, `MEMORY`, `GLOSSARY`, `SKILLS`, `WORKSPACES`) be collapsed by default on session containers? | **(A)** Keep existing `AGENT_SESSION_FOLD_SCALE` (`EXPANDED` default) and keep `AGENT PROMPT` visible.<br/>**(B)** Collapse `AGENT PROMPT` (when `RAW PROMPT` is detached) and secondary lanes to 1-line counts by default. | **Option A** — preserves `,/` deck search over prompt words (`docs/reference/tui/agents-main-deck.md:161`) and avoids surprising fold changes across non-review sessions; `PLAN` already sits above `AGENT PROMPT`. |
| **Q3** | Which pending `--gate` turns should render a top-of-`Context` callout? | **(A)** Only unsettled **non-question, non-plan** gates (custom, sudo, launch), letting `QUESTIONS` and `SASE CONTEXT → PLAN` own question and plan gates.<br/>**(B)** Every unsettled gate, including plan-approval gates. | **Option A** — avoids duplicating `PLAN` + footer `<enter> review <tier> plan` on every `TALE`/`EPIC`/`LEGEND` row while surfacing custom gate decisions that otherwise live only at the bottom of `Reply`. |
| **Q4** | Should Batch 2 multi-MB audit-log indexing in `sase-core` (`decisions:rust-core-required`) be bundled into this plan or tracked separately? | **(A)** Defer to a separate `sase-core` follow-up task after Phase 1 isolates Fast-Lane.<br/>**(B)** Bundle a two-repo `sase-core` + `sase` epic now. | **Option A** — Fast-Lane worker isolation already decouples `PLAN` and decisions from Batch 2 in pure Python with zero release-pin friction. |

## Verification strategy

Per `decisions:check-full-is-explicit` (`just check` as the agent gate) and `sase/memory/tui_perf.md`:

1. **Render-Path Zero-I/O & Cache Unit Tests:**
   - Assert `immediate_detail_header_summary` performs **zero** `Path.stat` / `open` calls (monkeypatched) while returning warm `associated_plan` + `PlanDecisionSheetSnapshot` on peek hit and `PLAN · resolving…` on cold miss.
   - Assert Fast-Lane completes in `< 100 ms` while a simulated slow Batch 2 barrier holds Slow-Lane; assert subset `lanes` (`12 -> 5`) and fresh `Agent` instances with equal `agent_identity` + semantic keys do **not** self-cancel; assert settling `.plan-decisions.json` bumps `lane_content_tokens` and `content_token`; assert 5 s `slow-tools` merges do not reset `plan-bead`'s 30 s freshness clock.
   - Assert native plan-chain session containers resolve plans authored in question-first continuations (`2 --plan`) and revised `--2` feedback rounds, and retain `ResponsivePlanSection` in `responsive_ranges["PLAN"]`.
2. **Headless Pilot & Viewport Settlement Tests:**
   - Drive `_DetailApp` (`tests/ace/tui/widgets/decks/`) across a two-turn stopped `TALE` session (`--plan` + `--gate`) under both early-plan and late-plan arrival, `SPREAD` and `SPREAD → PAGED` overflow, split panes, and `A → B → A` rapid traversal: assert `PLAN` title and first decision are visible and **`scroll_y == 0`** after all refresh callbacks settle.
   - Verify existing `test_deck_context_landing.py` and `_deck_view_main_policy_tests.py` suites pass unchanged, and update any affected visual snapshots per `sase/memory/tui.md`.
3. **Performance Guardrails:**
   - Verify `SASE_TUI_PERF=1` (`j`/`k` p95 `< 16 ms`), `SASE_TUI_TRACE=1` (`refresh.auto_tick` idle ticks open zero plan files per `tui_perf.md` Rule 14), and `test_tui_app_import_stays_under_startup_budget` stay green under `just check`.

## Sources and governing rules

**Date:** 2026-12-19  
**Task:** `~/bob/sase.md#^fix-main-deck` — *"Fix main deck so plans and decisions are shown as quickly as possible!"*  
**Consolidated Sources:** `research.7b.cdx`, `research.7b.grk`, `research.7b.gem`, and lead-researcher codebase, test-suite, and screenshot verification.  
**Governing Decisions & Rules:** `decisions:rust-core-required`, `decisions:check-full-is-explicit`, `decisions:handoffs-end-through-host-completion`, `sase/memory/tui_perf.md`, `sase/memory/tui.md`, `sase/memory/ace.md`, `docs/reference/tui/agents-main-deck.md`.
