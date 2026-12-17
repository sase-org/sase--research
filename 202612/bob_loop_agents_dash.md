# What the Agents Dash Will Do: Attention-Ordered Delegation in Obsidian

_Prepared 2026-12-17 · Context: [`sase-1yx`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1yx/README.md) (`plan:202612/bob_loop_umbrella.md`, `research:202612/bob_loop_epic5_delight.md`)_

## TL;DR

The **Agents dash** (also called the "Agent dash") is a **read-only, attention-ordered view of all active SASE delegations inside Obsidian**—scheduled to ship in **Epic 4 · Real mix (`sase-1yx.8`)** and go live only on your **Go live 4 (`sase-1yx.9`)** gate.

- **One place to scan every delegation by urgency:** rows appear in strict attention order—**Needs you → Failed → Ready to review → Held → Running**—and collapse to a **calm zero state with no badge** when nothing is active.
- **One row per delegation, never per turn or swarm member:** a 12-phase `#agent_plan` epic (`Epic · k/n`), a 5-agent `#agent_research` swarm, or a retried redo chain still shows as **one row** on the dash.
- **Zero live polling and no second inbox:** it renders solely from cached agent-note frontmatter (`agents/<YYYY>/<bead-id>.md`), clicks straight into the **Agent Card** for actions, and leaves pre-pickup refusals inline on their tasks (`⚠️ AGENT: …`).
- **Paired directly with Epic 5 ("Delight"):** once `sase-1yx.10` lands, Obsidian's desktop status bar (`🤖 2 · ? 1 · ✓ 3`) opens the Agents dash pre-filtered to that queue, and clicking a `Needs you` row lets you answer the gate right from the Agent Card.

---

## 1. What the Agents Dash Looks Like

Every surface in the Bob → SASE loop shares the same state words and glyphs, with color as tint only. Clicking any row opens its **Agent Card** (Epic 2 view-only; Epic 3 `↵ Accept & close`, `r Request changes`, `d Drop`; Epic 5 inline `Needs you` gate answers).

```text
ACTIVE AGENTS DASH (synthetic fixture)                ZERO STATE (nothing active)
───────────────────────────────────────────────────   ───────────────────────────────────
1. NEEDS YOU                                          (No badge on dash or status bar)
  ? demo-41  Plan API pagination · demo 🌐            Calm zero state — no active
    Needs you · plan approval · #agent_plan           delegations.

2. FAILED
  ✕ demo-42  Fix image paste · demo 🔒                EPIC 5 STATUS-BAR ENTRY POINT
    Failed · finalizer failed                         ───────────────────────────────────
                                                      Status bar:  🤖 2 · ? 1 · ✓ 3
3. READY TO REVIEW                                                 │      │     └─ Review
  ✓ demo-43  Restore search focus · demo 🔒                        │      └─────── Needs you
    review · 2   ("Esc now returns focus…")                        └────────────── Running
  ✓ demo-44  Compare sync tools · demo 🌐             (Click any count → opens the Agents
    review · no evidence   (report → #ref)             dash filtered to that queue;
                                                       zero hides completely.)
4. HELD
  ◌ demo-45  Draft budget check · body 🔒
    Held · unreviewed cap (8/8) · clear review queue

5. RUNNING
  ● demo-46  Migrate cache layer · demo 🌐 · Epic · 3/5
  ◌ demo-47  Audit log retention · demo 🔒 · Checking · seen 4m ago
  ◌ demo-48  Tidy CLI help text  · demo 🌐 · Queued
```

*Synthetic fixture example (`demo-41`–`demo-48`). Project labels always show human `PROJECT_NAME` display names with `🔒`/`🌐` visibility, never `gh_*` storage keys (`decisions:project-labels-never-keys`).*

---

## 2. Attention Order and State Routing

`bob-cli` already reserves twelve agent-note lifecycle states (`bob-cli/docs/agents.md`). The Agents dash maps those states into **five attention buckets** so gates and host failures always surface above routine reviews and background workers, while settled and superseded runs stay out of sight.

```mermaid
---
title: "How do agent-note states route into the Agents dash?"
accTitle: "Mapping of agent-note frontmatter states to Agents dash sections"
accDescr: "Active agent notes route into five attention-ordered dash sections: Needs you, Failed, Ready to review, Held, and Running (with stale sightings degrading to Checking and unclaimed runs showing Queued). Settled, declined, or superseded notes stay off the active queue."
config:
  layout: dagre
  flowchart:
    rankSpacing: 34
    nodeSpacing: 14
    wrappingWidth: 260
    subGraphTitleMargin:
      top: 6
      bottom: 12
---
flowchart LR
  subgraph NOTES["Agent-note frontmatter"]
    direction TB
    S_NEEDS["`**needs_you**<br/>Pending human gate`"]
    S_FAIL["`**failed**<br/>Host or finalizer failure`"]
    S_REV["`**review · review_thin**<br/>Host-attested done`"]
    S_HELD["`**held**<br/>Caps, route, or privacy`"]
    S_RUN["`**running · queued · claimed**<br/>In-flight or waiting`"]
    S_DONE["`**accepted · dropped · next**<br/>Settled or superseded`"]
  end
  subgraph DASH["Agents dash order"]
    direction TB
    B1["`**1. Needs you**<br/>Open gate or answer`"]
    B2["`**2. Failed**<br/>Open recovery or redo`"]
    B3["`**3. Ready to review**<br/>Accept, redo, or drop`"]
    B4["`**4. Held**<br/>Apply fix or wait`"]
    B5["`**5. Running**<br/>Live, Checking, or Queued`"]
    B6["`**Hidden from active dash**<br/>Kept in note history`"]
  end
  S_NEEDS --> B1
  S_FAIL --> B2
  S_REV --> B3
  S_HELD --> B4
  S_RUN -->|"running >3m:<br/>Checking"| B5
  S_DONE -.->|"excluded"| B6
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class S_NEEDS,S_FAIL,B1,B2 risk
  class S_REV,S_HELD,S_RUN,B3,B4,B5 focus
  class S_DONE,B6 muted
  style NOTES fill:none,stroke:#6B7280
  style DASH fill:none,stroke:#3B78C2
```

*Figure 1. Agent-note frontmatter drives section membership directly. `Review` is only ever written after host completion (`decisions:host-owned-completion`), so a finalizer failure lands in `2. Failed` instead of impersonating a finished return; `running` notes without a host sighting in 3 minutes degrade honestly to `Checking`.*

| Order | Dash section | Frontmatter `state` | What it means | Your move |
| --- | --- | --- | --- | --- |
| **1** | **Needs you** | `needs_you` | A SASE gate waits on you (plan approval, question, or Epic 2 launch gate) | Open gate (or answer in card in Epic 5) |
| **2** | **Failed** | `failed` | Host or finalizer failure (`Failed · <reason>`); never disguised as Review | Open recovery, request changes (`r`), or drop (`d`) |
| **3** | **Ready to review** | `review`, `review_thin` | Host-attested completion; `review_thin` flags missing evidence | Open card → Accept (`↵`), Redo (`r`), or Drop (`d`) |
| **4** | **Held** | `held` | Caps, unknown store visibility, route drift, or unreviewed backpressure | Apply the named fix, or wait for caps/queue to clear |
| **5** | **Running** | `running`, `queued`, `claimed` | Active work (`● Running · 12m`), stale sightings (`◌ Checking · seen 4m ago`), or admitted waitlist (`◌ Queued`) | None (quietly watch) |
| **—** | **Excluded / settled** | `accepted`, `dropped`, or superseded (`next` set) | Already settled by you or replaced by a newer redo generation | Hidden from active dash; history kept in agent notes |

*Note on `declined` and `unknown`:* a worker that explicitly declines (`declined · <reason>`) or an unprovable manual/legacy note (`unknown`) stays readable on the task chip and card (`r` / `d` or re-tag after fixing) without polluting the live `Running` queue.

---

## 3. One Row per Delegation (No Swarm or Turn Noise)

Epic 4 is the epic that brings your real work mix—plans and research swarms—into Bob delegation. A single delegated task can fan out into dozens of SASE turns, monitor waits, or parallel researchers, so the umbrella plan locks one strict grouping rule: **group by delegation, never by turn or swarm member.**

```mermaid
---
title: "How does one delegation stay a single dash row?"
accTitle: "Grouping rules that collapse multi-turn SASE activity into one Agents dash row per delegation"
accDescr: "Direct tasks bind one bead, Plan tasks bind one planner through child-epic phases, Research tasks bind only the swarm lead while sibling researchers stay hidden, and Redo links supersede the prior note so only the active generation appears on the dash."
config:
  layout: dagre
  flowchart:
    rankSpacing: 32
    nodeSpacing: 14
    wrappingWidth: 260
    subGraphTitleMargin:
      top: 6
      bottom: 12
---
flowchart LR
  subgraph SASE["SASE activity"]
    direction TB
    M1["`**Direct (#agent)**<br/>Worker turns and finalizers`"]
    M2["`**Plan (#agent_plan)**<br/>Planner, gate, k/n phases`"]
    M3["`**Research (#agent_research)**<br/>Swarm lead and N peers`"]
    M4["`**Redo (Request changes)**<br/>Gen 1 superseded by Gen 2`"]
  end
  subgraph ROWS["Agents dash (1 row each)"]
    direction TB
    R1["`**One direct row**<br/>Running to Ready to review`"]
    R2["`**One plan row**<br/>Needs you, Epic k/n, Review`"]
    R3["`**One research row**<br/>Lead only; report joins #ref`"]
    R4["`**One active row**<br/>Gen 2 live; Gen 1 in history`"]
  end
  M1 -->|"1 bead"| R1
  M2 -->|"1 planner"| R2
  M3 -->|"lead only"| R3
  M4 -->|"next pointer"| R4
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class M1,M2,M3,M4 focus
  class R1,R2,R3,R4 outcome
  style SASE fill:none,stroke:#3B78C2
  style ROWS fill:none,stroke:#2E7D4F
```

*Figure 2. Regardless of how many turns, phases, or swarm peers SASE executes, the Agents dash keeps one row per active delegation. Superseded redo generations stamp `next: <new-stem>` on the prior note so only the live generation appears in active queues.*

- **`#agent` (Direct):** one `task(bob)` bead and one agent note tracks the run from `Queued` through `Running` to `Ready to review`.
- **`#agent_plan` (Plan):** binds the planner once; its row steps cleanly from `Needs you` (plan approval gate) → `Epic · k/n` (while child epic phases run) → `Ready to review` (only once epic land closes the sponsoring `bob` task bead).
- **`#agent_research` (Research):** binds **the swarm lead only**, keeping sibling researchers out of the dash; delivery requires the registered canonical Markdown report entering your existing `research-highlights` / `#ref` flow.
- **Redo (`r Request changes`):** mints a new generation bead linked `derives-from` and marks the prior note with `next: <new-stem>`, leaving one active row while preserving full timeline history.

---

## 4. How It Works Under the Hood (Read-Only, Zero Polling)

The Agents dash obeys the same hard ownership boundaries as Agent Chips and the Agent Card: **only `bob-cli` on athena writes vault bytes, agents never write the vault, and Obsidian never polls SASE.**

```mermaid
---
title: "How does data reach the Agents dash without polling?"
accTitle: "Data pipeline from SASE harvest on athena to the read-only Obsidian Agents dash"
accDescr: "On athena, sase-bob harvests SASE host state every 60 seconds and writes agent notes through writer-pinned bob-cli verbs. Vault sync delivers those notes to Obsidian, where the Agents dash, optional Epic 5 status bar, and Agent Card render strictly from cached frontmatter with zero live polling."
config:
  layout: dagre
  flowchart:
    rankSpacing: 16
    nodeSpacing: 22
    wrappingWidth: 260
---
flowchart TD
  HOST["`**SASE Host (athena)**<br/>Runs, gates, finalizers`"]
  HARVEST["`**sase-bob + bob-cli**<br/>60s harvest; pinned inert write`"]
  NOTE["`**Agent Notes**<br/>agents/YYYY/bead.md`"]
  CACHE["`**Obsidian Metadata Cache**<br/>Local frontmatter; no polling`"]
  DASH["`**Agents Dash (Epic 4)**<br/>5 buckets; calm zero state`"]
  STATUS["`**Status Bar (Epic 5)**<br/>Counts open filtered queue`"]
  CARD["`**Agent Card**<br/>Accept, redo, drop via bob`"]
  HOST -->|reads| HARVEST
  HARVEST -->|atomic write| NOTE
  NOTE ==>|vault sync| CACHE
  CACHE -->|renders| DASH
  CACHE -.->|counts| STATUS
  STATUS -.->|filter| DASH
  DASH -->|click row| CARD
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class HOST,HARVEST,NOTE focus
  class CACHE,DASH,CARD outcome
  class STATUS muted
  class STATUS proposed
```

*Figure 3. Blue nodes run on athena's pinned write lane; green nodes render read-only from synced local notes; the dashed node arrives in Epic 5. Converging arrows on `Agents Dash` mean "any": Obsidian renders the full dash directly from cache, or opens it filtered when you click a status-bar count.*

Most of the data layer the Agents dash needs is **already landed and verified live (2026-12-17)**:

| Layer | Already built (Epics 1–3) | What Epic 4 adds for the Agents dash |
| --- | --- | --- |
| **Vault schema (`bob-cli`)** | `agents/<YYYY>/<stem>.md` with all 12 states, sparse dispatch keys (`request`, `bead`, `reason`, `observed_at`, `host_outcome`, `size`, `visibility`, `next`, `change_request`), inert text boundary, and `accept`/`drop`/`redo` verbs | Any additive frontmatter needed for plan progress (`Epic · k/n`) and research report links |
| **Bridge (`sase-bob`)** | 60s `dispatch_tick` harvests live runs, gates, and host-completion verdicts even when intake is off; writer-pinned to athena | Harvest tracking for `#agent_plan` child-epic progress and `#agent_research` swarm lead + registered report |
| **Obsidian UI (`bob-plugins`)** | Display-only chips (`142m-agent-chips.js`), 3-minute `Checking` fallback, Agent Card with Host-attested vs. Agent says separation (`142n-agent-card-model.js`), and existing `dash.md` / `dash_*.md` collection patterns | The Agents dash view itself (5 attention buckets, delegation grouping, zero state, row → Agent Card hookup) alongside the Task Card **Delegate** action |

---

## 5. Where It Sits in `sase-1yx`: Locked Contract vs. Epic 4 Choices

As of **2026-12-17**, Epic 2 (`sase-1yx.4`/`.5`) is live, Epic 3 (`sase-1yx.6`/`.6.1`) has all 12 build phases closed and is finishing final landing repairs, and **Epic 4 (`sase-1yx.8`)** is queued right behind `.6`. Epic 4 will plan and land the Agents dash inertly; nothing appears live until you approve **Go live 4 (`sase-1yx.9`)**.

Because Epic 4 has not run its own planner yet—and follows Rule 8 (*evidence-scaled scope*, `decisions:corpus-before-mechanism`)—some details are **already locked** while a few implementation choices are deliberately left for `sase-1yx.8` to settle against real Epic 2–3 usage:

| Locked in `plan:202612/bob_loop_umbrella.md` | Decided when Epic 4 (`sase-1yx.8`) plans |
| --- | --- |
| **Exact section order:** Needs you → Failed → Ready to review → Held → Running | **Surface placement in Bob's Dashboard family:** an inline section inside `dash.md` (which currently hosts Review / Work / Browse rows) vs. a sibling child page `dash_agents.md` (matching `dash_projects.md`, `dash_references.md`, and `dash_stats.md` with a Browse chip) |
| **Grouping & calm zero state:** one row per delegation; real zero state with no badge | **Rendering engine:** plain Dataview query over `agents/` notes vs. a read-only `bob-agents-dash` codeblock in `bob-ledger-tools` (like `bob-reading-board` and `bob-stats`) that also supports Epic 5's filtered status-bar jumps |
| **Read-only & honest:** cached frontmatter only; no polling; no second inbox; only Bryan settles `[x]` | **Active-filter guard:** explicit `state` and `next == null` predicates (never Dataview's `!completed`, which falsely matches cancelled `[-]` tasks as verified in `bob_sase_agent_loop__final.md`) |
| **Accessible shared vocabulary:** same words/shapes as chips & card; project display names (`🔒`/`🌐`); forced-colors & reduced-motion safe | **Exact filter contract for Epic 5:** how clicking `🤖 2`, `? 1`, or `✓ 3` in the desktop status bar opens/scrolls/filters the dash to Running, Needs you, or Ready to review |

---

## Sources

- `research:202612/bob_loop_epic5_delight.md` (context prompt; Epic 5 status-bar and inline gate integration with the Agents dash).
- `plan:202612/bob_loop_umbrella.md` (The experience, One state alphabet, Agent Card, Phase 8 `real-mix`, Phase 9 `rollout-4`, Phase 10 `delight`, Inherited Rules) and `research:202612/bob_loop_umbrella_epic/bob_loop_umbrella_epic__final.md`.
- Live beads (2026-12-17): `sase-1yx`, `sase-1yx.6`, `sase-1yx.6.1`, `sase-1yx.8`, `sase-1yx.9`.
- `dev--research` (`gh:bbugyi200/dev--research`, opened via `sase repo open`): `202612/bob_sase_agent_loop/bob_sase_agent_loop__final.md` (agent note design, Dataview `!completed` pitfall T2) and `202612/dev2_successor_epics/dev2_successor_epics__final.md`.
- Governing decisions (audited via `sase memory read`): `decisions:project-labels-never-keys`, `decisions:host-owned-completion`, `decisions:corpus-before-mechanism`, and `decisions:gates-never-block` (referenced via `bob_loop_epic5_delight.md`).
- Live code and docs verification (2026-12-17): `bob-cli` (`docs/agents.md`, `docs/dashboard.md`, `docs/ref.md`), `bob-plugins` (`docs/agent-chips.md`, `plugins/bob-ledger-tools/src/{142m-agent-chips.js,142n-agent-card-model.js,200-plugin-dashboard.js,271l-plugin-agent-card.js,340-dashboard-views-and-plan-block.js}`), and `sase-bob` (`docs/dispatch.md`, `docs/bob-contracts.md`, `src/bob_sase/harvest.py`).
- Figures 1–3 rendered with Mermaid CLI 12.0.0 under the Highlights PDF-mirroring config and visually inspected (`fig1`: 756.953 × 611 px, 86.2% fit; `fig2`: 754.75 × 439 px, 86.5% fit; `fig3`: 507.828 × 810 px, 100.0% fit).
