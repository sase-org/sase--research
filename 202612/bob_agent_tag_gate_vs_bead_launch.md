# Does `#agent` Launch via a Gate or by Creating a Bead?

**Short answer:** **Neither "just a bead" nor "gates forever."** Tagging an Obsidian task with `#agent` **always creates an `open` `bob` task bead first**, and **creating that bead never launches an agent**. What actually starts the worker is controlled by one host-wide `launch_authority` switch on `athena` that transitions once during epic `sase-1yx`:

- **Today (live on `athena`, Epic 2 · `sase-1yx.5`):** **Via a human gate** (`Launch <bead>?`). You tap **Launch**, and the gate's own command runs `sase bead work <bead>`.
- **After `rollout-3` (built in Epic 3 · `sase-1yx.6`, going live in `sase-1yx.7`):** **Via a host-local Approved-Launch Grant — no human gate.** `sase-bob` writes a grant into SASE's local SQLite journal, and `bead_task_triage` evaluates Rust caps every 5 minutes and calls `sase bead work <bead>` automatically.
- **Fallback (only after 24 h held or 2 failed launches):** The bridge revokes its authority and moves the `open` bead to `ready`, handing it to ordinary `TaskTriage` — which still raises a human `TaskTriage` gate rather than auto-launching.

---

## 1. How a `#agent` Tag Becomes a Running Worker

Both eras share the exact same intake, draft, and claim pipeline inside the 60-second `bob_dispatch` routine on `athena`:

1. **Observe & settle (60 s):** `bob agents requests` sees `#agent` unchanged across two ticks (`settle_seconds: 60`), qualifies routing/exposure (`dispatch_ok`, `public_ok`, `private_sources`) and caps, anchors a block ID, and reserves one generation in `~/.sase/bob_sase/dispatch.sqlite`.
2. **Draft an `open` `bob` bead (never `ready`):** `sase-bob` creates a `task` bead of type `bob` in status **`open`** with `external_ref: bob:req:<digest12>`, size `medium`, and a sanitized snapshot in its description. Keeping it `open` is deliberate: `bead_task_triage` only raises `TaskTriage` gates for `ready`/`snoozed` task beads (and due `flag` beads), so drafting the bead never races `TaskTriage` and never launches anything.
3. **Claim the Obsidian line:** `bob agents bind --state claimed --origin dispatch` replaces `#agent` with `[[agents/<YYYY>/<bead>|🤖 <bead>]]` (same name as the bead) and raises the task lane to `[/]`.
4. **Authorize the launch (one authority at a time):** `LaunchDesk.run_stage()` branches on `ledger.launch_authority()` — **`gate`** today, or **`approved`** after `rollout-3`.

```mermaid
---
title: "When you tag #agent, what actually launches the worker?"
accTitle: "Bob #agent launch paths today versus after Epic 3"
accDescr: "Tagging #agent settles after 60 seconds, drafts an inert open bob bead, and claims the task line without launching. Host launch_authority then routes either to today's human Launch gate or, after rollout-3, to a host-local journal grant admitted by bead_task_triage. Only one authority runs at a time, and whichever is active calls sase bead work."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  BEAD["`**Draft open bob bead**<br/>60 s settle; claims line; never launches`"]
  AUTH{{"`**Host launch_authority?**`"}}

  BEAD -->|"bead stays open"| AUTH

  subgraph GATE_ERA["Today · Epic 2 (gate)"]
    direction TB
    STAGE["`**Stage Launch gate**<br/>Chip: Needs you`"]
    HUMAN["`**Human clicks Launch**<br/>Re-checks drift and caps`"]
    STAGE -->|"approved"| HUMAN
  end

  subgraph APPROVED_ERA["After rollout-3 · Epic 3 (approved)"]
    direction TB
    GRANT["`**Write core journal grant**<br/>Chip: Queued; no human gate`"]
    ADMIT["`**TaskTriage admits (5m)**<br/>Rust caps, open, unblocked`"]
    GRANT -.->|"next triage tick"| ADMIT
  end

  WORK["`**sase bead work**<br/>Starts worker (one path only)`"]

  AUTH -->|"gate (live now)"| STAGE
  AUTH -.->|"approved (planned)"| GRANT
  HUMAN -->|"submits launch"| WORK
  ADMIT -.->|"reserves and submits"| WORK

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3

  class BEAD,STAGE,HUMAN focus
  class AUTH decision
  class GRANT,ADMIT,WORK outcome
  class GRANT,ADMIT proposed
  style GATE_ERA fill:none,stroke:#3B78C2
  style APPROVED_ERA fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

*Figure 1 — Both eras draft an inert `open` `bob` bead first; today (`gate`) a human `Launch` gate triggers `sase bead work`, whereas after `rollout-3` (`approved`) a host-local journal grant lets `bead_task_triage` start the worker automatically under Rust caps. Converging arrows into `sase bead work` are mutually exclusive: only one launch authority operates at a time.*

---

## 2. Side-by-Side Comparison

| Dimension | Today: Epic 2 (`gate`) | After `rollout-3`: Epic 3 (`approved`) | Fallback: Revoked to Triage |
| --- | --- | --- | --- |
| **Bead status at launch** | `open` (`bob` task type) | `open` (`bob` task type) | `ready` (only path that sets `ready`) |
| **What triggers launch** | Human clicks **Launch** on `custom` gate `Launch <bead>?` (batch gate if `> 5` claims/tick) | `bead_task_triage` (5 m tick) admits durable grant in `~/.sase/approved_launch.sqlite` | Human clicks launch on standard `TaskTriage` gate |
| **Human click required?** | **Yes** (every request / batch) | **No** (pre-authorized by your `#agent` tag + caps) | **Yes** |
| **Who runs `sase bead work`** | `bob_sase.launch_gate.gate_command` → `submit_task_launch_for_project` | `_bead_task_triage_admission` → `submit_task_launch_for_project` | `TaskTriage` gate adapter → `submit_task_launch_for_project` |
| **Caps & guardrails** | Gate re-checks drift, writer pin, open task, 12/NY day, 5/tick, 8 unreviewed hold | `sase_core::bead::approved_launch::evaluate_admission` checks paused, open, unblocked, fresh `bob-tag` report (≤ 10 m), 12/NY day, 5/tick, 8 unreviewed hold | Standard `TaskTriage` (`bob` sets `triage.min_plus_ones: 0`) + active blocker check |
| **Bob chip while waiting** | **Needs you** (`needs_you` · `launch`) | **Queued** (`queued`) | **Held · handed to triage** |
| **Tag-to-worker latency** | ~1–2 min to gate, then waits for human tap | ~1–2 min to grant + up to 5 min for next `bead_task_triage` tick | Only after 24 h `held` or 2 failed launches |

---

## 3. Why Creating a Bead Alone Never Triggers a Launch

Separating **the bead** from **launch authority** is an intentional security and reliability boundary (`decisions:rust-core-required`, `decisions:host-owned-completion`):

1. **Git beads are inert data.** The `bob` bead lives in the project's Git bead store (often public 🌐) and stores identity, deduplication (`external_ref: bob:req:<digest12>`), the sanitized task snapshot, and return instructions. It stays `open` so `TaskTriage` ignores it, and `bob` sets `agent_creatable: false` so agents cannot forge `bob` beads via the CLI.
2. **Grants never live in bead fields.** In Epic 3, approved-launch grants live strictly in the host-local SQLite journal (`~/.sase/approved_launch.sqlite`, never in Git), stamped with `via: bob-tag`, `by: bridge:sase-bob`, `request_id`, and `generation`. Every journal writer calls `_refuse_agent_writer()` and fails closed inside any agent run — so neither a bead edit nor a running agent can self-launch.
3. **Every launch surface refuses blocked beads.** Even with a grant or a human click, `submit_task_launch_task` and `evaluate_admission` both check active bead dependencies before starting a worker.

---

## 4. Where `sase-1yx` Stands Today and How the Switch Happens

Epic `sase-1yx` (*Bob → SASE agent loop · epics 2–5*) enforces **Invariant 3: one admission authority at every moment** — two unattended launchers never coexist. Live inspection on `athena` (2026-12-17) confirms:

- **Epic 2 (`sase-1yx.4` & `sase-1yx.5`) is closed and live:** `bob_dispatch` is running with intake on (`dispatch_ok: 5 projects`, `authority: "gate"`, `pending_gates: 0`).
- **Epic 3 (`sase-1yx.6` / child epic `sase-1yx.6.1`) is built and finishing proof:** 11 of 12 phases are closed (core journal/evaluator, `approved_launch` beta flag, `bead_task_triage` admission, bridge authority & handoff command, return contract, and Agent Card actions); only the cross-repo e2e proof phase (`sase-1yx.6.1.12`) remains `in_progress`.
- **`rollout-3` (`sase-1yx.7`) has not run yet:** `sase flag list` shows `approved_launch` is `off`, and `sase bob dispatch handoff --check` returns `authority: "gate"`, `flag_enabled: false`, `status: "busy"`.
- **Epic 4 (`sase-1yx.8`, `#agent_plan` & `#agent_research`) and Epic 5 (`sase-1yx.10`)** are queued behind `sase-1yx.6`; until Epic 4 lands, `#agent_plan` and `#agent_research` receive an inline refusal row rather than dispatching.

```mermaid
---
title: "How does sase-1yx switch launch authority without double-launching?"
accTitle: "Authority handoff from Epic 2 gates to Epic 3 approved launch"
accDescr: "Epic 2 runs in gate mode today on athena while Epic 3 finishes its e2e proof phase. Rollout-3 requires both inputs and checks that pending gates and unsubmitted approvals are zero, the approved_launch flag is enabled, and core is unpaused before switching to approved mode. If checks fail, authority stays in gate mode; after switching, a fenced revert can revoke unlaunched grants and return to gate mode."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  E2["`**Epic 2 live (gate)**<br/>sase-1yx.5 closed on athena`"]
  E3["`**Epic 3 build (sase-1yx.6)**<br/>11/12 done; proof running`"]
  PRE{{"`**Rollout-3 checks pass?**`"}}
  STAY["`**Stay in gate mode**<br/>handoff --apply returns busy`"]
  APPLY["`**Atomic switch (sase-1yx.7)**<br/>sase bob dispatch<br/>handoff --apply`"]
  LIVE3["`**Epic 3 live (approved)**<br/>Core grants admit;<br/>launch gates disabled`"]
  REVERT["`**Fenced rollback (optional)**<br/>handoff --revert returns to gate`"]

  E2 -->|"live baseline"| PRE
  E3 -.->|"when proof closes"| PRE
  PRE -.->|"No: gates > 0 or flag off"| STAY
  PRE -.->|"Yes: 0 gates, flag on"| APPLY
  APPLY -.->|"authority = approved"| LIVE3
  LIVE3 -.->|"pause then revert"| REVERT

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3

  class E2,E3,STAY,REVERT focus
  class E3,STAY,REVERT proposed
  class PRE decision
  class APPLY,LIVE3 outcome
  class APPLY,LIVE3 proposed
```

*Figure 2 — `rollout-3` (`sase-1yx.7`) requires both the live Epic 2 baseline and a closed Epic 3 proof before testing handoff preconditions (`pending_gates == 0`, `unsubmitted == 0`, `approved_launch` enabled, core unpaused); flipping the feature flag alone never switches authority without `sase bob dispatch handoff --apply`, and `handoff --revert` provides a fenced rollback back to `gate` mode.*

---

## Sources Verified

- **Epic & plan context:** `sase-1yx`, `sase-1yx.4`, `sase-1yx.5`, `sase-1yx.6`, `sase-1yx.6.1`, `sase-1yx.6.1.12`, `sase-1yx.7`, `sase-1yx.8`; `plan:202612/bob_loop_umbrella.md`.
- **`sase-bob`:** `docs/dispatch.md`, `src/bob_sase/tick.py`, `src/bob_sase/draft.py`, `src/bob_sase/launch_gate.py`, `src/bob_sase/handoff.py`, `src/bob_sase/sase_api.py`, `src/bob_sase/task_types.py`.
- **`sase`:** `src/sase/default_config.yml`, `src/sase/bead/approved_launch.py`, `src/sase/bead/task_launch.py`, `src/sase/scripts/_bead_task_triage_state.py`, `src/sase/scripts/_bead_task_triage_tick.py`, `src/sase/scripts/_bead_task_triage_admission.py`.
- **`sase-core`:** `crates/sase_core/src/bead/approved_launch.rs`.
- **Live host checks on `athena` (2026-12-17, counts only):** `sase bob status`, `sase bob dispatch status`, `sase bob dispatch handoff --check`, `sase flag list`, `sase bead approved-launch status --json`.
