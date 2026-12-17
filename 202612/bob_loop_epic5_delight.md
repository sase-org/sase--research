# What Epic 5 (`sase-1yx.10`) Will Do: Bob → SASE Delight

_Prepared 2026-12-17 · Context: [`sase-1yx`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1yx/README.md) (`plan:202612/bob_loop_umbrella.md`)_

## TL;DR

**Epic 5 ("Delight") makes answering and glancing effortless inside Obsidian**—the final polish layer of the Bob → SASE agent loop (`sase-1yx`). After Epics 2–4 give you automated `#agent` dispatch, trustworthy reviews, Agent Card accept/redo/drop actions, `#agent_plan` / `#agent_research`, and the Agents dash, Epic 5 removes the last two daily frictions:

1. **Answer SASE gates right from the Agent Card** via the authenticated SASE gateway—so a `Needs you` question or plan approval no longer forces you out of Obsidian (with a safe fallback on mobile).
2. **At-a-glance status-bar counts** (`🤖 2 · ? 1 · ✓ 3` for Running · Needs you · Review) in Obsidian's desktop status bar—each count opens its filtered queue, and zero hides cleanly.
3. **Goal binding (conditional — likely skipped unless Goals G2 ships first):** display a task's bound SASE goal only if host spawn-time binding exists by the time Epic 5 plans. Verified today: **Goals G2 does not exist yet**, so this pillar will be cleanly declined unless G2 lands ahead of `sase-1yx.10`.

`delight = yes` is already approved on `sase-1yx`, so **`sase-1yx.10`** will plan and land Epic 5's code inertly once Epic 4 (`sase-1yx.8`) finishes. **Nothing goes live without you:** **`sase-1yx.11`** (`rollout-5`) waits at its own human gate so you can turn Epic 5 on—or defer it—at zero cost.

---

## 1. Where Epic 5 Sits in `sase-1yx`

`sase-1yx` runs two parallel tracks: an **unattended build track** (each `xlarge` phase plans and lands a child epic inertly) and an **ordered live track** (one human rollout gate per epic). As of 2026-12-17, Epic 2 is live, Epic 3 is finishing final landing checks, and both Epic 4 (`.8`) and Epic 5 (`.10`) are queued on Codex waiting for their upstream build phase to close.

```mermaid
---
title: "Where does Epic 5 sit in sase-1yx?"
accTitle: "Epic 5 position in the sase-1yx two-track pipeline"
accDescr: "On the unattended build track, Epic 2 is closed, Epic 3 is landing now, Epic 4 waits on Epic 3, and Epic 5 waits on Epic 4. On the human-gated live track, Go live 2 is live, Go live 3 and 4 wait in order, and Go live 5 deploys Epic 5 only on human approval."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 22
    wrappingWidth: 220
---
flowchart TD
  E2["`**Epic 2 · Dispatch**<br/>.4 · closed`"]
  G2{{"`**Go live 2**<br/>.5 · live`"}}
  E3["`**Epic 3 · Enforcement**<br/>.6 · landing now`"]
  G3{{"`**Go live 3**<br/>.7 · pending`"}}
  E4["`**Epic 4 · Real mix**<br/>.8 · waiting on .6`"]
  G4{{"`**Go live 4**<br/>.9 · pending`"}}
  E5["`**Epic 5 · Delight**<br/>.10 · waiting on .8`"]
  G5{{"`**Go live 5**<br/>.11 · human gate`"}}
  E2 --> E3 --> E4 ==> E5
  G2 --> G3 --> G4 --> G5
  E2 -->|unlocks| G2
  E3 -->|unlocks| G3
  E4 -->|unlocks| G4
  E5 -->|unlocks| G5
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  class E2,G2 outcome
  class E3,E4,G3,G4 decision
  class E5,G5 focus
```

*Figure 1. Rectangles are unattended build phases that land inert; hexagons are human rollout gates answered in order. Converging arrows mean all prerequisites must close before a gate opens. Epic 5 (`sase-1yx.10`) builds after Epic 4 (`sase-1yx.8`) and deploys only when you approve `Go live 5` (`sase-1yx.11`).*

---

## 2. What Actually Changes in Obsidian (Before vs. After)

After Epics 3 and 4, a `Review` card already lets you **Accept & close** (`↵`), **Request changes** (`r`), or **Drop** (`d`), and the **Agents dash** groups delegations by attention. However, when a worker stops at a `Needs you` gate (a question or plan approval), the Agent Card only offers `d Drop`—answering still requires switching to the SASE TUI, Telegram, or mobile app—and checking active counts requires opening the Agents dash.

```text
BEFORE EPIC 5 (after Epics 3–4)                 AFTER EPIC 5 (Delight)
─────────────────────────────────────────────   ─────────────────────────────────────────────
Status bar:  (no agent counts)                  Status bar:  🤖 2 · ? 1 · ✓ 3
                                                             └─ click any count → filtered
                                                                Agents dash (hidden at zero)

┌─ Needs you Agent Card ────────────────────┐   ┌─ Needs you Agent Card ────────────────────┐
│ demo-42                         Needs you │   │ demo-42                         Needs you │
│ Restore keyboard focus after search       │   │ Restore keyboard focus after search       │
│ demo 🔒 · medium · athena                 │   │ demo 🔒 · medium · athena                 │
│                                           │   │                                           │
│ Waiting on a gate in SASE.                │   │ Gate: Keep existing shortcut for search?  │
│ (Switch to TUI, Telegram, or mobile app   │   │   [1] Yes, keep Esc  [2] Bind Ctrl-G      │
│  to answer.)                              │   │   (sent via authenticated SASE gateway;   │
│                                           │   │    mobile falls back to SASE)             │
│                                           │   │                                           │
│ d Drop   o Open note                      │   │ 1/2 Answer   d Drop   o Open note         │
└───────────────────────────────────────────┘   └───────────────────────────────────────────┘
```

*Synthetic fixture example (`demo-42`). Chips and status-bar counts stay read-only over cached agent-note frontmatter; the gateway is contacted only when you explicitly answer a gate.*

---

## 3. The Three Pillars and Their Live Readiness

```mermaid
---
title: "What are Epic 5's three pillars and their readiness?"
accTitle: "Epic 5 pillars, foundations, and goal-binding condition"
accDescr: "Card gate answers and status-bar counts have working foundations ready after Epic 4, while goal binding depends on host spawn-time binding (Goals G2), which does not exist yet."
config:
  layout: dagre
  flowchart:
    rankSpacing: 28
    nodeSpacing: 18
    wrappingWidth: 260
    subGraphTitleMargin:
      top: 6
      bottom: 12
---
flowchart LR
  subgraph FOUND["Foundations"]
    direction TB
    F1["`**SASE Gateway + Card**<br/>Auth API + Epic 3 card`"]
    F2["`**Cached Notes + Dash**<br/>Frontmatter + Epic 4 dash`"]
    F3["`**Goals G2 Spawn Bind**<br/>Not built in SASE yet`"]
  end
  subgraph PILLARS["Epic 5 deliverables"]
    direction TB
    P1["`**1. Card Gate Answers**<br/>Reply inline; mobile fallback`"]
    P2["`**2. Status-Bar Counts**<br/>Running · Needs you · Review`"]
    P3["`**3. Goal Binding**<br/>Show goal only; never settle`"]
  end
  F1 -->|enables| P1
  F2 -->|enables| P2
  F3 -.->|"only if<br/>built first"| P3
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class F1,F2 outcome
  class P1,P2 focus
  class F3,P3 muted
  class F3 proposed
  class P3 proposed
  style FOUND fill:none,stroke:#2E7D4F
  style PILLARS fill:none,stroke:#3B78C2
```

*Figure 2. Pillars 1 and 2 build on infrastructure already landed or scheduled in Epics 3–4. Pillar 3 (dashed) is gated on SASE Goals G2 host binding, which is absent today.*

| Pillar | What you get | Live foundation verified (2026-12-17) | Main repos likely touched |
| --- | --- | --- | --- |
| **1. Answer gates from the Agent Card** | Reply to `Needs you` question/plan gates inline using the original gate ID, version, and options; mobile falls back cleanly | `sase_gateway` already exposes authenticated `/api/v1/actions/gate/:prefix`, `/api/v1/actions/question/:prefix/{answer,custom}`, and fleet attention stale-revision/idempotency logic; Epic 3 Agent Card currently only allows `drop` on `needs_you` | `sase-core` (`sase_gateway`), `sase-bob`, `bob-plugins`, `chezmoi` |
| **2. Status-bar counts** | Quiet Obsidian desktop status-bar summary (`🤖 2 · ? 1 · ✓ 3`), clicking each count opens its filtered queue, zero hides completely | `bob-plugins` (`bob-ledger-tools`) already uses desktop-only `addStatusBarItem()` for freshness and Keep inbox indicators; Epic 4 adds the Agents dash target | `bob-plugins` |
| **3. Goal binding *(conditional)*** | Display the bound SASE goal on the task's agent surface—read-only, never auto-settled | **Not ready:** only Goals G1 (ledger) exists; `sase goal` has no bind verb, `sase-core` notes binding is G2's `%goal`, and no G2 epic is open | Skipped unless G2 lands before `.10` plans |

---

## 4. Deep Dive: How Inline Gate Answering Stays Safe

Answering a gate from Obsidian is the only part of the Bob UI that talks live over the network to SASE, so the umbrella plan sets a strict safety bar before inline answers are offered:

```mermaid
---
title: "How does answering a gate from the card stay safe?"
accTitle: "Safe flow for answering SASE gates from the Obsidian Agent Card"
accDescr: "Opening a Needs you Agent Card shows the original gate ID, version, and options. Mobile or unauthenticated devices fall back to SASE. Desktop sends an authenticated request with a local token to the SASE gateway, which safely refuses stale, already-answered, offline, unauthorized, or double-tapped requests, and otherwise records the answer and resumes the worker."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 20
    wrappingWidth: 260
---
flowchart TD
  OPEN["`**Needs you Agent Card**<br/>Original gate ID, version, options`"]
  MOB{{"`**Desktop with<br/>local token?**`"}}
  FALLBACK["`**Safe Fallback**<br/>Open SASE mobile or TUI`"]
  SEND["`**Authenticated Request**<br/>Local token · never in vault`"]
  GW{{"`**Gateway check**<br/>Fresh & valid?`"}}
  SAFE_ERR["`**Safe Refusal**<br/>Stale, answered, offline,<br/>unauth, or double-tap`"]
  APPLY["`**Answer Recorded**<br/>Worker resumes;<br/>agent note updates`"]
  OPEN --> MOB
  MOB -->|No / mobile| FALLBACK
  MOB -->|Yes| SEND
  SEND --> GW
  GW -->|"Rejected or<br/>coalesced"| SAFE_ERR
  GW ==>|Accepted| APPLY
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class MOB,GW decision
  class APPLY outcome
  class SAFE_ERR risk
```

*Figure 3. Inline gate answers never bypass SASE's gate contract (`decisions:gates-never-block`). Credentials stay per-device outside the synced vault, mobile devices fall back safely, and every race or connectivity failure refuses cleanly instead of mis-applying an answer.*

Five failure modes must be proven safe in tests before inline answers turn on:
- **Stale / version mismatch:** the request carries the original gate ID and version (matching the stale-revision guard already used by `sase_gateway`'s fleet attention API), so an outdated card cannot answer a replaced gate.
- **Already answered:** if you already answered from your phone or TUI, the gateway reports it cleanly without re-triggering anything.
- **Double-tap:** duplicate presses coalesce idempotently.
- **Disconnected / offline:** when athena's gateway is unreachable, the card reports it clearly instead of silently dropping your input.
- **Unauthorized:** paired bearer credentials live in local machine/plugin storage—**never** inside synced vault notes—and revoked or missing tokens fail closed.

---

## 5. Guardrails & What Epic 5 Will *Not* Do

The umbrella plan binds Epic 5 to the same invariants as Epics 2–4, plus three Epic-5-specific fences:

- **No parallel goal binder and no auto-settling goals.** Per `decisions:goals-host-binds` and `decisions:goal-ledger`, the host binds goals at spawn and only a human settles a goal. If G2 isn't built when `.10` plans, Epic 5 declines goal binding rather than hacking around it.
- **No live polling in Obsidian.** Status-bar counts and task chips read cached agent-note frontmatter only; no background subprocesses or periodic gateway polling.
- **No vault credentials and no vault-writing agents.** Auth tokens stay off-vault; only `bob` writes vault bytes on athena; only you check `[x]`.
- **Scope can shrink, never deploy silently.** Under Rule 8 (*evidence-scaled scope*), the `sase-1yx.10` planner re-verifies live contracts after Epic 4 lands, may narrow scope (and must explicitly list anything it declined), lands all code inert behind switches, and leaves activation to your single `Go live: epic 5 · delight` gate (`sase-1yx.11`).

---

## Sources

- `sase-1yx` (`sase-1yx.6`, `.6.1`, `.7`, `.8`, `.9`, `.10`, `.11`) and `plan:202612/bob_loop_umbrella.md` (Phase 10 `delight`, Phase 11 `rollout-5`, Decisions, Inherited Rules).
- `research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md` and `research:202612/athena_claude_drain_sase_1yx_10.md`.
- `dev--research` (`gh:bbugyi200/dev--research`): `202612/dev2_successor_epics/dev2_successor_epics__final.md` and `202612/bob_sase_agent_loop/bob_sase_agent_loop__final.md`.
- Governing decisions: `decisions:goals-host-binds`, `decisions:goal-ledger`, `decisions:gates-never-block`.
- Live code verification (2026-12-17): `sase goal --help`, `sase-core` (`crates/sase_core/src/goal/render/markdown.rs`, `crates/sase_gateway/src/routes/{router.rs,mobile_handlers.rs,fleet_attention_handlers.rs}`), `bob-plugins` (`plugins/bob-ledger-tools/src/{142n-agent-card-model.js,240-plugin-freshness-status.js,294-keep-inbox-indicator.js}`), and `sase-bob` (`src/bob_sase/harvest.py`).
- Figures 1–3 rendered with Mermaid CLI 12.0.0 under the Highlights PDF-mirroring config and visually inspected (`fig1`: 693.3 × 886 px, 94.2% fit; `fig2`: 684.3 × 365 px, 95.4% fit; `fig3`: 632.8 × 882 px, 100.0% fit).
