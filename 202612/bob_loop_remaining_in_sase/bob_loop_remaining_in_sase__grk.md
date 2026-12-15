# Remaining Bob→SASE loop work belongs in sase

**Date:** 2026-12-15
**Researcher:** grk
**Question:** What is the best way to plan and implement the remaining Bob→SASE loop epics in the sase project rather than the dev project, starting with cleanup of the beads-1 systemd watcher, and is the successor-epics roadmap still the right shape?
**Audience:** Bryan, and the planner that will file one parent epic whose xlarge phases are the remaining loop epics.

---

## Bottom line

**Build the remaining loop in `+sase`, as one parent epic, not as a second chain in `+dev`.** Identity (`beads-2`) already landed. The four remaining loop epics are still dispatch, enforcement, mix, and optional delight. Two extra phases belong in front of them: native watcher cleanup, then a live-vault pilot. Stop the line after dispatch if that slice is already loved.

This is a good idea. The expensive thing is still the open loop — a named agent, required evidence, and a review surface on the Bob task — not a new way to launch agents. The successor roadmap is the right *product* sequence. It is the wrong *home*, the wrong *wait*, and the wrong *admission fence* now that remaining work includes sase-core.

**Recommended solution, in one paragraph.** Disable the custom systemd watcher after a `+sase` agent with `%wait(bead=beads-1)` owns the rename handoff. File one parent epic in the sase bead store. Parent phases: small cleanup, medium live pilot, then four xlarge loop phases (dispatch, enforcement, mix, delight). Put dispatched `task(bob)` beads in the *routed* project's store through `submit_task_launch_for_project`. Land a thin, human-only `launch: auto` field in sase-core *during dispatch* so caps have one authority. Ship a view-only Agent Card with dispatch; keep accept/redo and hard return gating for enforcement. Do not block dispatch on the `beads` → `dev` rename. Delight is skippable.

---

## Verdict on the idea

**Yes — move remaining work to sase, and keep the loop.** Identity already proved the rendering pipeline: `#bob(<locator>)` bind, line-borne `[[agents/…|🤖 …]]` link, Work Log pickup, and a cache-reading chip. The daily pain those pieces close is still real. Auto-launch is the convenience on top.

**The successor "no sase / sase-core in dispatch" fence is stale.** That fence was written when the next epic was expected to mint in the *dev* store and when identity was still in flight. Remaining work now lives in sase by request, identity has closed, and the reliability bug in the successor plan is *two launch authorities* (bridge caps now, core `launch: auto` later). Shared admission belongs in sase-core (`decisions:rust-core-required`).

**Four remaining loop epics is the right count.** `beads-1` (make the dev repos public) is a parallel privacy track, not a loop epic. Delight stays optional. Do not open a legend bead.

**A custom systemd watcher is the wrong wait.** Agent `1n1.f1` installed `sase-1n1-beads1-watch.service` so a `+dev` `%wait(bead=beads-1)` would not fail beads-1's own idle preflight. That constraint is real. The fix is to wait from `+sase`, where the idle filter does not apply, and show a WAITING row on the Agents tab. SASE already routes full wait IDs across enabled projects (`WaitBeadStatusCache`).

---

## Requirement adjustments

These change the successor prompt on purpose. Each is a design choice, not a restatement.

| # | Successor / identity plan said | Recommended | Why |
| --- | --- | --- | --- |
| A1 | Plan remaining epics in `+dev`; next tracker is `dev-3` after a rename | **One parent epic in `+sase`.** Dispatched `task(bob)` beads still mint in the *routed* project's store. | Remaining work includes sase-core. Cross-project wait from `+sase` is how the watcher goes away. Tracker IDs in sase will be `sase-N`, not `dev-3`. |
| A2 | Gate C: rename `beads` → `dev` *before* dispatch mints `task(bob)` beads | **Do not block dispatch on the rename.** Rename is a deliberate migration; `sase bead doctor --fix-issue-prefix` will not do it. | Dispatch keys `bob:req:<digest12>` and vault links on *routed* project IDs. Parent epic IDs live in sase. A later `beads-*` → `dev-*` rewrite is a vault/link migration, not a dispatch prerequisite. |
| A3 | Gate A/B: identity must be live-piloted before dispatch planning | **Pilot is a medium phase of the parent, not a planner gate.** Planning can start; auto-launch stays off until the live chip is signed off. | Identity code landed. Live vault, `bob plugins sync`, and Mac `install-dev` were explicitly *not* done by the land agent (`decisions:global-install-is-human-only`). |
| A4 | Dispatch touches bob-cli, bob-sase, bob-plugins, chezmoi only — no sase-core | **Land a thin approved-launch field in sase-core during dispatch.** Caps, kill switch, and deps-closed live on the existing triage tick. | Dual authority (bridge then core) can launch the same request twice. One admission path is the reliability contract. |
| A5 | Agent Card is epic 3 | **View-only Agent Card in dispatch; accept/redo in enforcement.** | Beauty is the review surface. A chip without a card is identity all over again. Actions that settle the Bob task stay human-only and can wait one epic. |
| A6 | Custom watcher until beads-1 closes, then rename | **Native `+sase` `%wait(bead=beads-1)`, then stop and disable the systemd unit.** Do not port unstick or stall-doctor. | `decisions:single-turn-agents`, `decisions:adapters-normalize-harnesses`. The watcher is a second wait mechanism SASE does not know about. |
| A7 | `find_project` first match; `public_ok` is the privacy list | **Refuse on ambiguous routes. Add `dispatch_ok` beside `public_ok`.** | `dev.md` can match name `dev` and alias `tailnet`. Empty `public_ok` currently refuses every public store, which is correct until Bryan opts in — including `dev` after beads-1. Private life-area stores would otherwise become eligible the moment they route. |
| A8 | Four remaining epics, planned one at a time after the previous lands | **One parent whose xlarge phases *are* those epics, plus cleanup and pilot. Stop after dispatch if it is already loved.** | User asked for one planner epic with xlarge phases. `phase_requires_plan` injects `#plan` for large/xlarge, so each xlarge phase writes its own nested plan. Nested plans implement the phase; they must not mint a second parent epic. |
| A9 | Caps 12/day, 5/tick, hold at 8 unreviewed | **Keep the numbers. Enforce them in core from day one of dispatch.** Bridge may *preview* holds; it must not be a second launcher. | Review capacity is the binding constraint. The numbers were already approved. |
| A10 | `%auto` naming hazard; call it "approved launch" | **Keep that name. Never reuse `%auto`.** | `%auto` is gate autonomy. Approved launch is a recorded decision on a bead. |

Frozen from identity and the lead loop report (do not relitigate): `#agent` family with only `#agent` dispatching now; public `bobs-org/bob-sase`; return block; bind raises lane; `%a`; writer host athena; default size `medium`; notes under `agents/<YYYY>/`; key `bob:req:<digest12>`; task type `bob` with `agent_creatable: false`; Bryan settles first; bob-cli writes vault bytes; bob-sase orchestrates; SASE runs agents; bob-plugins displays cached facts.

---

## Live ground truth (2026-12-15)

Verified this turn against the live bead stores, the watcher unit, and opened checkouts (`sase repo open research`, `gh:bbugyi200/dev--research`, `sase-core`, `gh:bobs-org/sase-bob`, `gh:bobs-org/bob-cli`).

### Identity and public-repos

- **`beads-2` is closed** (land note 2026-12-15T15:33:45Z). All ten phases closed. Decisions honored: public repo, bob-return block, bind raises `[ ]`/`[*]` to `[/]`, `%a` at grammar 49. **No live vault was touched. `bob plugins sync` was not run.** Mac `install-dev` is operator/gate work.
- **`beads-1` is still `in_progress`:** `beads-1.1` closed; `beads-1.2` (agents purge) and `beads-1.3` (visibility flips) `in_progress`; assignee `beads-1.land`. A discovered-issue note on beads-1 records that `sase validate` fails without a public `dev--attachments` sidecar, which `beads-1.3` owns.
- Dev store `issue_prefix` is still `"beads"`. `next_counter` is **19**. Follow-ups `beads-3` through `beads-g` are `ready` tasks (ci/flake/memory/feature/bug) from identity land triage — they are *not* loop epics.

### Watcher

- Unit `sase-1n1-beads1-watch.service` is **active and enabled**. Script `~/sase-watch/beads1-v2-handoff/watch.sh` (agent `1n1.f1`, alerts by `1n1.f1.f0.f0`). Kill switch: `touch ~/sase-watch/beads1-v2-handoff/STOP`.
- Last log beat at 14:37 EST: `beads-1=in_progress running=[]`. It still polls every 300s, unsticks approved gates, and will launch the v2 rename into session `1n1.f1` when beads-1 closes.
- Why custom: a `+dev` waiter matches beads-1 idle preflight. The script says so in its header: it "holds NO SASE agent row."

### What identity shipped vs what dispatch still needs

| Piece | Status |
| --- | --- |
| `bob agents requests/bind/update/list/show` | Shipped. Bind has `--expect`. No `--origin dispatch`, no `--state claimed`. |
| Agent-note states | Twelve words reserved. Identity writes `running` / `review` / `review_thin` / `declined` / `failed` / `unknown`. Dispatch still needs `claimed` / `queued` / `held` / `needs_you`. |
| `#bob` macro, `sase bob bind/refresh/scan --dry-run` | Shipped. Scan routing: override > `sase_project:` > stem > alias; **first `find_project` match wins**. |
| `bob_sase.public_ok` | Ships **empty**; every public bead store refuses until Bryan opts in. |
| Chip | Cache-reading only; reserved dispatch states already mapped. |
| `task(bob)` type | Does **not** exist. CLI `sase bead create` refuses `agent_creatable: false` types the way GitHub mirroring does. |
| `launch: auto` / `return` field role | **Missing.** sase-core `TASK_TYPE_FIELD_ROLES = ["data", "template"]`. |
| Launch API | `submit_task_launch_for_project` already leases a checkout and runs `sase bead work <id> --yes-to-all`, with active-launch reuse. |
| Harvest | `sase agent list -j -a` keeps the **50 most recent per project** and has no bead field. |
| Cross-project wait | `WaitBeadStatusCache` routes full IDs across enabled stores. `sase-116.5` (finish global bead routing) is still `in_progress`. |
| xlarge phases | `phase_requires_plan` injects `#plan` for `large` and `xlarge`. |
| Runner slots | A WAITING row occupies a slot only when `slot_requested_at` is set (`is_live_slot_waiter`). Bead-wait without a slot request must keep that property. |

---

## Critique of the successor plan

`research:202612/dev2_successor_epics/dev2_successor_epics.md` is a strong handoff document. Keep its frozen decisions, its twelve dispatch seams, and its "stop after any epic that is already loved" rule. Adjust the rest.

**What it got right**

- Identity first, then dispatch, then enforcement, then Bryan's real mix. That order still matches the pain: name the agent, then close the loop, then enforce evidence, then cover plan/research.
- Review capacity, not launch throughput, is the binding constraint. Caps 12/5/8 stay.
- Extend `bind` rather than mint a new `claim` verb. `--expect` already exists.
- Create `task(bob)` through the Python API, not `sase bead create`.
- Launch from `open`, not a raced `ready` flip.
- Kill switch stops *new* intake; harvest keeps running.
- Uniform two-tick settle; `%a` does not skip in v1 (no provenance signal).
- `sase bead doctor --fix-issue-prefix` cannot rename `beads` → `dev` (`stale_key_prefix_report` ignores a deliberate `beads` prefix).

**What I would do differently**

1. **Home.** Remaining work is sase-shaped. Planning it in `+dev` made sense when identity was a `beads-2` epic in that store. It no longer does. A `+sase` parent can wait on `beads-1` without the idle-filter collision that created the watcher.
2. **Watcher.** Successor research treated the watcher as operational color. It is in the critical path of "start with cleanup." Replace it with native wait; do not grow it.
3. **Admission fence.** "No sase-core in dispatch" postpones the one change that makes caps real. I would take a *thinner* dispatch epic that *does* touch sase-core: approved-launch field, provenance, triage predicates, one beta flag (default off, removed before the parent lands; see `sase_flags.md`). Leave return-role, `close.require_evidence`, and card *actions* in enforcement.
4. **Rename as a gate.** Embedding bead IDs in agent-note filenames is a reason to *stabilize IDs at claim time*, not a reason to rename the whole store first. Parent IDs will be `sase-*` anyway.
5. **Ambiguous routing.** First-match `find_project` is a dispatch bug waiting for `dev.md`. Refuse, and name both candidates.
6. **Nested xlarge.** User wants xlarge phases. That *will* inject `#plan`. The planner must say: nested plans are the phase's implementation plan; they close as the phase's children; they do not open a sibling parent epic or a legend.

**Is "four remaining epics" right?** Yes, plus two non-xlarge phases (cleanup, pilot). Delight is the one to skip. If dispatch is already the product Bryan wanted, stop there.

---

## Design

### 1. Wait home (cleanup)

**Reader question:** Where should the beads-1 waiter live so it does not block beads-1 itself?

**Caption:** A `+dev` waiter counts as busy for beads-1 idle preflight, which is why a custom systemd unit exists. A `+sase` native `%wait(bead=beads-1)` sits outside that filter and shows as a WAITING row.

![Where should the beads-1 waiter live?](wait_home.png)

Rendered size: 517.672 × 540 px; fit scale 100.0%. Mermaid CLI 12.0.0, PDF-mirroring config.

```mermaid
---
title: "Where should the beads-1 waiter live?"
accTitle: "Native wait home versus custom systemd watcher"
accDescr: "A plus-dev waiter counts as busy for beads-1 idle preflight, which is why a custom systemd unit exists. A plus-sase native wait sits outside that filter and shows as a WAITING row."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 20
    wrappingWidth: 240
---
flowchart TD
  Q{{"`**Does +dev idle preflight see it?**`"}}
  CUSTOM["`**Custom systemd unit**<br/>Holds no agent row`"]
  NATIVE["`**Native %wait on +sase**<br/>WAITING row, wait badge`"]
  RENAME["`**Launch rename agent**<br/>session 1n1.f1`"]
  Q -->|Yes, +dev waiter| CUSTOM
  Q -->|No, +sase waiter| NATIVE
  CUSTOM -->|"beads-1 closes"| RENAME
  NATIVE -->|"beads-1 closes"| RENAME
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q decision
  class CUSTOM risk
  class NATIVE outcome
  class RENAME focus
```

Cleanup procedure for the planner's first phase (small):

1. Prove foreign-ID wait from sase: a throwaway `+sase` agent with `%wait(bead=beads-2)` must start immediately, because `beads-2` is already closed. If it parks, `sase-116.5` is a hard blocker and cleanup stops.
2. Launch the rename waiter as `+sase %wait(bead=beads-1)` in session `1n1.f1` (or a named successor), with the approved v2 rename plan as the follow-up.
3. Confirm the WAITING row has **no** `slot_requested_at` so it does not occupy a runner slot.
4. `systemctl --user stop` and `disable` `sase-1n1-beads1-watch.service`. Touch the STOP file. Leave `watch.sh` on disk as archaeology; do not keep it enabled "just in case."
5. Do **not** port unstick or stall-doctor. Those are beads-1's own recovery; `beads-1.land` already owns that lane.

`sase-116.5` still being `in_progress` is the only cleanup risk. The wait cache already routes full IDs; the smoke test in step 1 is the proof.

### 2. Parent epic shape

**Reader question:** How should remaining loop work be sequenced in sase?

**Caption:** One `+sase` parent epic: small watcher cleanup, medium live pilot, then four xlarge loop phases with a stop-the-line after dispatch. Delight is skippable.

![How should remaining loop work be sequenced?](parent_phases.png)

Rendered size: 472.805 × 900 px; fit scale 99.2%. Mermaid CLI 12.0.0, PDF-mirroring config.

```mermaid
---
title: "How should remaining loop work be sequenced?"
accTitle: "Parent epic phases in the sase project"
accDescr: "One plus-sase parent epic: small watcher cleanup, medium live pilot, then four xlarge loop phases with a stop-the-line after dispatch. Delight is optional."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 240
---
flowchart TD
  C["`**Cleanup**<br/>small: native wait`"]
  P["`**Pilot**<br/>medium: live vault`"]
  D["`**Dispatch**<br/>xlarge: #agent loop`"]
  STOP{{"`**Loved yet?**`"}}
  E["`**Enforcement**<br/>xlarge: return + card`"]
  M["`**Mix**<br/>xlarge: plan/research`"]
  L["`**Delight**<br/>xlarge, skippable`"]
  C ==> P
  P ==> D
  D ==> STOP
  STOP -->|Yes, continue| E
  STOP -->|No, stop| HOLD["`**Hold later phases**<br/>dispatch is the product`"]
  E --> M
  M --> L
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class C,P focus
  class D,E,M outcome
  class STOP decision
  class L,HOLD muted
  class L proposed
```

**Phase sizes (planner contract).** Cleanup = small. Pilot = medium. Dispatch, enforcement, mix, delight = **xlarge**. Each xlarge phase gets `#plan` automatically. Nested epic plans are welcome; a second parent epic is not.

**Where beads live.**

- Parent epic and its phases: sase store (`sase-N`).
- Dispatched workers: `task(bob)` in the *routed* project's store, created by bob-sase through the Python API, launched with `submit_task_launch_for_project`. Worker name = bead ID (`%id(!<bead_id>, bead=<bead_id>)`).
- Identity follow-ups `beads-3`–`beads-g` stay in the dev store. They are not this parent.

**Beauty, reliability, intuition (the design bar).**

- **Intuitive:** `#agent` on an open task is the only gesture. The tag becomes a link. The chip is a clock, then a review mark. The card is the same object as the link. Refusals sit on the task as `⚠️ AGENT:` rows, not in a second inbox.
- **Reliable:** one vault write per delegation (the claim); digest-guarded; crash after draft / after claim / around launch acknowledgement converges to one bead and one worker; one admission authority; harvest never publishes `review` for a failed host completion (best-effort in dispatch, hard in enforcement).
- **Beautiful:** plugins-off Markdown still reads; Live Preview hides the robot alias behind a monochrome glyph; the card is quiet until there is a return; identity by shape, never color.

### 3. One admission authority (dispatch)

**Reader question:** Who should admit a dispatched launch?

**Caption:** Bridge-side caps plus a later core move create two authorities that can both launch. A thin approved-launch field in sase-core during dispatch keeps one admission path.

![Who admits a dispatched launch?](admission.png)

Rendered size: 804.336 × 373 px; fit scale 81.2%. Mermaid CLI 12.0.0, PDF-mirroring config.

```mermaid
---
title: "Who admits a dispatched launch?"
accTitle: "One admission authority versus dual caps"
accDescr: "Bridge-side caps plus a later core move create two authorities that can both launch. A thin approved-launch field in sase-core during dispatch keeps one admission path."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart TB
  subgraph DUAL["Do not: two authorities"]
    direction TB
    BR["`**Bridge caps 12/5/8**`"]
    SUB["`**submit_task_launch**`"]
    LATER["`**Later core launch: auto**`"]
    BR --> SUB
    LATER -.->|"migration race"| SUB
  end
  subgraph ONE["Do: one authority"]
    direction TB
    F["`**launch: auto on bead**`"]
    T["`**Triage tick + caps**`"]
    SAME["`**same Launch API**`"]
    F ==> T
    T ==> SAME
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class BR,LATER risk
  class SUB muted
  class F,T,SAME outcome
  class LATER proposed
  style DUAL fill:none,stroke:#C0392B
  style ONE fill:none,stroke:#2E7D4F
```

Dispatch still owns the bridge loop: settle → draft `task(bob)` → claim via extended bind (`--state claimed --origin dispatch`, adopt claimed notes whose run is empty) → set `launch: auto` with provenance → harvest. SASE owns admission. The TaskTriage Launch button and the bridge call the same `submit_task_launch_for_project`. After two failed launches or a 24 h hold, degrade to the ordinary Launch gate — never to silence.

Flag: beta `task_approved_launch` (name TBD at `sase flag new`), default off, removed before the parent lands. This is epic scaffolding, not a forever config knob. Caps 12/5/8 *are* config, because Bryan should be able to change them after soak.

### 4. What each xlarge phase owes

**Dispatch (xlarge).** The product Bryan can already love.

- bob-cli: bind adopt-claimed; writer pin scoped to `--origin dispatch` / refuse / routine; `bob agents refuse`; closed-lane reporting for withdraw.
- bob-sase: `task(bob)` type (`agent_creatable: false`, `min_plus_ones: 0`, body template with return-block instructions); athena-only routine (default off in plugin, enabled in chezmoi); settle; unique `external_ref`; harvest by agent name = bead ID, not the 50-row list alone; `dispatch_ok` + refuse-on-ambiguity.
- bob-plugins: reserved-state chip labels and held-reason text; view-only Agent Card (read cached agent-note facts; no accept/redo yet).
- sase-core + sase: thin `launch: auto` + provenance; triage predicates (kill switch, deps closed, daily cap, burst, unreviewed hold); pin `sase-core-revision.txt`.
- chezmoi: enable the routine on athena only.

Exit test: type `#agent` on an allowlisted coding-project task; within about two minutes the tag is a link and a worker named after the bead is running; a crash at each boundary still converges; refusals render inline.

**Enforcement (xlarge).** Make review honest.

- `return` field role and `close.require_evidence`. Validation runs before `/sase_final` (`decisions:host-owned-completion`), not at a later close hook.
- Hard-gate `review` on host completion. Finalizer failure never shows `review`.
- Agent Card actions: accept (`[x]`), redo with feedback (new generation, `derives-from`), drop. Chips run `bob` only.
- Redo generations and review backpressure as core predicates.

**Mix (xlarge).** Bryan's real delegation mix (research was the majority of the 17 `[/]` tasks in the lead report).

- `#agent_plan`: epic land does **not** auto-close a parent *task* bead (`close_one_and_delegated_parent` was negative). Either a small core close or a bridge-side close of the parent `task(bob)` after land.
- `#agent_research`: swarm lead's report into existing `#ref` / research-highlights; bind the lead only (identity already scoped fan-out to research tribes).
- Delegate action on the Task Card; Agents dash; personal areas opt in through `dispatch_ok` on stores that are already private.

Second stop-the-line after mix: if plan/research work, delight can wait forever.

**Delight (xlarge, skippable).** Answer gates from the card via the gateway; status-bar counts; goal bind-at-spawn. Goal binding is **not** implemented today (`decisions:goals-host-binds` is host-owned at spawn). Re-check before planning; never auto-settle goals (`decisions:goal-ledger`).

### 5. Privacy after beads-1

`beads-1` flipping `dev--beads` public does **not** have to finish before dispatch planning. It does have to finish before `dev` is added to `public_ok` / `dispatch_ok`. Until then, `#agent` on `dev.md` must refuse with a public-store row. That is already the empty-allowlist behavior.

Private life-area stores (body, cash, job, love) stay out of `dispatch_ok` until mix. Routing them is not permission to launch.

---

## Planner notes (what to file)

One epic plan in sase. Do not open a legend. Quote any frontmatter title containing `#`.

Suggested prompt skeleton:

```text
+sase Plan the remaining Bob→SASE loop as one parent epic.

Identity landed as beads-2: plan:202612/bob_sase_agent_identity.md.
Read that plan, research:202612/bob_sase_agent_loop/bob_sase_agent_loop__final.md,
research:202612/dev2_successor_epics/dev2_successor_epics.md, and
research:202612/bob_loop_remaining_in_sase/bob_loop_remaining_in_sase__grk.md
via sase artifact read.

Phases: small cleanup (native +sase %wait(bead=beads-1), then disable
sase-1n1-beads1-watch.service); medium live pilot (vault, plugins sync,
scan --dry-run on ~5 real tasks); xlarge dispatch; xlarge enforcement;
xlarge mix; xlarge skippable delight. Stop-the-line after dispatch.

Dispatch lands thin sase-core approved-launch so caps 12/5/8 have one
authority. Extend bob agents bind as the claim (adopt claimed notes).
Declare task type bob in bob-sase; create through the Python API.
View-only Agent Card in dispatch; accept/redo in enforcement.
Refuse ambiguous find_project. Add dispatch_ok beside public_ok.
Do not block on beads→dev rename. Do not open a legend.
```

Cleanup must not implement the rename itself; it only rehomes the waiter. Pilot must not enable auto-launch.

---

## Recommended solution

1. **Cleanup (small).** Prove `%wait(bead=beads-2)` from `+sase` starts at once. Launch `%wait(bead=beads-1)` from `+sase` as the rename waiter. Stop and disable `sase-1n1-beads1-watch.service`. Keep bead-wait off runner slots.
2. **Pilot (medium).** Operator path: `bob plugins sync`, Mac `install-dev` through a gate, live-vault bind of one TUI launch and one research swarm, `sase bob scan --dry-run` on about five real tasks. Auto-launch stays off.
3. **Dispatch (xlarge).** The `#agent` loop with one admission authority in sase-core, claim-adopt bind, athena routine, refusal rows, view-only card. Then stop if it is already loved.
4. **Enforcement (xlarge).** Return contract, host-completion-gated `review`, card actions.
5. **Mix (xlarge).** Plan and research modes, Delegate, dash, private-area opt-in.
6. **Delight (xlarge, skippable).** Gateway, status bar, goal bind — only after mix, and only if still wanted.

Would I take a different approach than "four remaining epics in sase"? I would take **this** approach: four remaining *loop* epics as xlarge phases of one sase parent, with cleanup and pilot in front, core admission pulled into dispatch, and permission to stop. I would not keep planning in `+dev`. I would not keep the systemd watcher. I would not ship bridge-side caps as a temporary second launcher.

---

## Governing decisions

Cited after `sase memory read roster:decisions` and the named strands:

- `decisions:rust-core-required` — approved-launch, caps, deps-closed, and the return field role belong in sase-core, not a Python fallback in bob-sase.
- `decisions:plugin-commands` — bob-sase already mounts `sase bob`; keep vault writes in bob-cli and orchestration in the plugin.
- `decisions:single-turn-agents` and `decisions:adapters-normalize-harnesses` — no custom systemd waiters; continuation is `%wait`, monitors, and host-adopted handoffs.
- `decisions:handoffs-end-through-host-completion` and `decisions:host-owned-completion` — `review` is a host-attested result; agents submit declarations and never write the vault.
- `decisions:gates-never-block` — launch gates never become in-agent waits; `%auto` stays gate autonomy.
- `decisions:helpers-return-roots-declare` — nested `#plan` workers on xlarge phases return to the phase; only roots declare.
- `decisions:project-labels-never-keys` — chips, cards, and scan output show `PROJECT_NAME`, never `gh_*` keys.
- `decisions:global-install-is-human-only` — Mac `install-dev` stays an operator gate.
- `decisions:goal-ledger` / `decisions:goals-host-binds` — delight may bind a goal at spawn later; it must not settle goals and must not treat a Bob task as a goal.

---

## About this report

> **Question.** Best way to implement the remaining Bob→SASE loop in sase, starting with watcher cleanup; critique the successor roadmap; recommended solution.
>
> **Audience.** Bryan, and the planner filing one parent epic with xlarge phases.

Independent researcher report in a five-researcher swarm. Peer reports from this swarm were not read.

### Sources and method

- Live beads: `sase bead read` on `beads-1..`, `beads-2..`, `beads-3`–`beads-g` (`-P dev`), and `sase-116..`. Watcher unit, `watch.sh` header, and `watch.log`. Dev store `config.json` (`issue_prefix: "beads"`, `next_counter: 19`).
- Artifacts: `plan:202612/bob_sase_agent_identity.md`; `research:202612/dev2_successor_epics/dev2_successor_epics.md` in opened `gh:bbugyi200/dev--research`; lead loop report `bob_sase_agent_loop__final.md` in the same checkout. Agent `1n1.f1.f0.f0` transcript via `sase chat show`.
- Code: sase `wait_status.py`, `task_launch.py`, `prefix_policy.py`, `work_prompt.py` (`phase_requires_plan`), `task_types/fields.py`, runner-slot occupancy; sase-core `TASK_TYPE_FIELD_ROLES`; sase-bob `scan.py` / `sase_client.py` / `default_config.yml`; bob-cli `docs/reference/cli/agents.md` bind help.
- Figures: authored for this report, rendered with Mermaid CLI 12.0.0 under the PDF-mirroring config; PNGs visually inspected. `.mmd` / `.svg` / `.png` siblings in this directory.
