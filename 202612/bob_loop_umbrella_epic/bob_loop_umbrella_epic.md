# One +sase umbrella epic for the remaining Bob → SASE loop: consolidated recommendation

> **Research query:** How should the remaining (four?) dev2 successor epics be planned and
> implemented in the sase project instead of the dev project — one epic plan whose `xlarge`
> phases each correspond to one remaining epic (other phases allowed), starting with
> cleaning up a previous agent's watcher and then research — so the feature is intuitive,
> reliable, and beautiful? Is this a good idea, what would you do differently (calling out
> any requirement adjustments), and what is the recommended solution?

![Infographic of the proposed Bob → SASE plan: one +sase umbrella epic that pauses the watcher before approval, carries epics 2–5 (dispatch, enforcement, real mix, optional delight), builds unattended, and goes live only as Bryan approves each rollout in order](bob_loop_umbrella_epic_infographic.png)

## Bottom line

- **Yes — this is a good idea, and better than what it replaces.** [All five
  researchers independently converged](#is-the-plan-a-good-idea): the `^bob` chain in `+dev` is a relay of custom
  hops (systemd watcher → rename agent → "hop 3" planner handoff), each a silent
  failure point, while a `+sase` umbrella epic replaces every hop with machinery SASE
  runs in production daily (child epics under `xlarge` phases, upward close cascade,
  native waits, clan visibility, STRANDED badges). Three of the four remaining epics
  modify `sase`/`sase-core` anyway, and a `+sase` waiter is exempt from the `+dev`
  idle-preflight collision that forced the watcher hack in the first place.
- **Four loop epics remain** — 2 dispatch, 3 enforcement, 4 real mix, 5 delight —
  identity (`beads-2`) closed 2026-12-15 with all ten phases. `beads-1` (make dev
  repos public) is a parallel privacy track, not a loop epic.
- **Two time-sensitive hazards exist today, before any plan is approved:** the watcher
  is still armed (verified ~15:00 EST) and fires the approved rename **plus a
  duplicate epic-2 planner in `+dev` (hop 3)** the moment `beads-1` closes; and
  `sase-1ys`, the old rename tracking bead, **wakes from snooze at 22:27 EST
  tonight**, opening a second path to the same rename. See
  [Act today](#act-today-before-the-plan-is-approved).
- **The user's sizing requirement [needs no adjustment](#explicit-requirement-adjustments) — only a careful reading.** The
  request says the `xlarge` phases are the epic phases *and* other phases are allowed.
  So: four `xlarge` epic phases, plus medium/large/small support phases around them.
  Blanket-`xlarge` (which four of five researchers warned against) was never actually
  required.
- **The recommended shape** is one `+sase` umbrella epic with a build track that never
  waits on a human and a live track where every deployment waits on one rollout gate
  per epic. [Twelve phases](#phases-in-plan-order), [five front-loaded decisions](#front-loaded-decisions),
  [seven inherited rules](#rules-every-phase-inherits). See
  [Recommended solution](#recommended-solution).

## Act today before the plan is approved

Plan approval can take days; `beads-1` can close in hours. Two reversible actions
close the race window without destroying anything (cld wanted full retirement now; mus
wanted state-gated care; this is the minimal intersection):

1. `touch ~/sase-watch/beads1-v2-handoff/STOP` — the watcher's documented kill switch.
   Reversible (`rm` re-arms). It stops the rename/hop-3 launch while leaving the unit,
   log, and state intact for the prep phase's audited teardown.
2. Re-snooze `sase-1ys` past the expected umbrella approval (it wakes 22:27 EST
   tonight), so the old rename tracker cannot surface as a second rename path while
   the watcher question is open.

Everything else about the watcher belongs in the [`prep` phase](#phases-in-plan-order), where it is verified,
archived, and *superseded* — including the self-replicating prompt payloads.
[The rename-handoff diagram](#figure-rename-handoff) shows the current relay's prompts
can reinstall the watcher or start a duplicate planner, while the proposed rename phase
waits for `beads-1` internally and skips hop 3.

<div id="figure-rename-handoff">

```mermaid
---
title: "Why retire the rename instructions with the watcher?"
accTitle: "Current rename relay and proposed replacement"
accDescr: "When beads-1 closes, the watcher's rename prompt can pass work to a duplicate planner or instruct an executor to reinstall a watcher on a persistent precondition failure. The proposed rename phase uses a monitor and skips the planner."
config:
  flowchart:
    nodeSpacing: 24
    rankSpacing: 30
    wrappingWidth: 235
---
flowchart TD
  subgraph NEW["Proposed +sase workflow"]
    direction TB
    P["`**Prep**<br/>Retire watcher and<br/>supersede prompts`"]
    M["`**Monitor**<br/>Waits inside rename phase`"]
    N["`**Rename**<br/>One push gate, no hop 3`"]
    P -.->|"Enables rename phase"| M
    M -.->|"beads-1 closes"| N
  end
  subgraph OLD["Current relay"]
    direction TB
    W["`**Watcher**<br/>Waits for beads-1 to close`"]
    R["`**Rename**<br/>Runs the handoff prompt`"]
    H["`**Hop 3**<br/>Duplicate planner in +dev`"]
    W -->|"beads-1<br/>closes"| R
    R -->|"Hands off planning"| H
    R -.->|"Prompt says<br/>to reinstall if<br/>a prerequisite<br/>stays unmet"| W
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class W,R focus
  class H risk
  class P,M,N outcome
  class P,M,N proposed
  style OLD fill:none,stroke:#3B78C2
  style NEW fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_Superseding the old prompts removes the instruction to reinstall the watcher and lets the rename proceed without a duplicate planner._

</div>

## Is the plan a good idea

_A critique of the plan._

**What the request gets right** (unanimous across reports): move to `+sase` (code
gravity — epics 3–5 modify `sase-core`/`sase`, which `+sase` links natively with clean
`sase_core_rs` builds; operational isolation from `beads-1`; clean `sase-*` IDs; the
wait-home fix), one umbrella rather than four loose epics (one clan to watch, one
closing report, native phase waits instead of planner-relay hops), and cleanup first.

**Where the original framing needed correction:**

1. **The relay must be *superseded*, not just stopped.** Hop 3 would plan epic 2 in
   `+dev`, duplicating the umbrella's dispatch phase; the watcher pattern re-installs
   itself on failure; and `sase-1ys` is a second rename path. All three must be
   defused with supersession notes so no later agent resurrects them.
2. **"Done while I'm away" collides with human-only installs.**
   `decisions:global-install-is-human-only` means every epic's deployment needs a
   gate. If install gates sit inside child epics, the chain stalls at the first one.
   The fix (cld) is a split: a **build track** (land + fixture-proof, fully
   unattended) and a **live track** (one small rollout-gate phase per epic, queued in
   order). Nothing deploys without Bryan; nothing waits for him to *build*.
3. **The autonomy freight train is real but is the wrong lever to pull.** Setting
   `autonomy.roles.epic_phase: tale` (gem's default) is *global* — with ~130
   in-progress sase plans it would pause every sase epic, not just this one. The
   consolidated resolution: keep `standard`, front-load the reviewer-worthy choices as
   umbrella plan decisions, and rely on the rollout gates — a silently-defaulted child
   epic can build something wrong (recoverable) but can never reach a live system
   without a human click. Offer `review` as an [explicit decision](#front-loaded-decisions) for Bryan with its
   global cost named.
4. **Two launch authorities would be a reliability bug** (grk's core concern: bridge
   caps now, core `launch: auto` later, both able to launch one request). But
   breaking dispatch's scope fence to land core admission early (grk's fix) trades
   one risk for another (mus, gem: ownership and release-train hygiene). The merge
   that satisfies both, from cdx: **in dispatch, the bridge never launches
   unattended at all** — every launch is one human gate calling
   `submit_task_launch_for_project`. Enforcement then lands host-owned approved
   launch in `sase-core` as the *first and only* unattended authority, switching over
   only after pending approvals drain. No dual authority ever exists, the fence
   holds, and the pilot produces real failure data before anything launches itself.
5. **Research is already done.** This swarm is the "then doing some research" step
   (gem's A2). Each `xlarge` phase re-verifies live state before authoring its child
   epic — several "facts" went stale within ten hours today (`%a`, repo rename,
   routing precedence), which is the strongest argument against a standing research
   phase and for re-verification at plan time.
6. **Reliability work is missing from the epic list.** A multi-week unattended run on
   a home server must survive reboots; today a rebooted WAITING runner is classified
   `dead` and skipped with no notification (`_chop_wait_checks_run.py`), recovery
   being one idempotent `sase bead work <epic> --yes` that nobody runs automatically.
   Plus two known gate/epic bugs (`beads-f`: accepted-failed gates skip
   `branches.failed`; `beads-6`: stale `sase_core_rs` in agent-opened checkouts, which
   would block enforcement's core work). Hence the [`rails` phase](#phases-in-plan-order).

[The launch-authority diagram](#figure-launch-authority) traces the proposed handoff: each
dispatch launch stays behind a human gate until pending approvals clear, and only then
does `sase-core` become the sole unattended launcher.

<div id="figure-launch-authority">

```mermaid
---
title: "Who may launch unattended under the proposal?"
accTitle: "Proposed handoff from human gates to SASE Core"
accDescr: "Dispatch needs a person for each launch. Enforcement waits for outstanding approvals to clear. Only sase-core can then launch unattended. The kill switch stops intake while result collection continues."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 24
    wrappingWidth: 245
---
flowchart TD
  D["`**Dispatch**<br/>Human gate for each launch`"]
  Q{{"`**Any approvals pending?**`"}}
  W["`**Wait**<br/>Keep human launch gates`"]
  C["`**sase-core**<br/>Sole unattended launcher`"]
  K{{"`**Kill switch on?**`"}}
  S["`**Stop intake**<br/>Keep collecting results`"]
  A["`**Check eligibility**<br/>Human approval, closed<br/>dependencies and limits`"]
  D -.->|"At enforcement"| Q
  Q -.->|Yes| W
  Q -.->|No| C
  C -.->|"Each triage tick"| K
  K -.->|Yes| S
  K -.->|No| A
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class D,W,S focus
  class Q,K decision
  class C,A outcome
  class D,Q,W,C,K,S,A proposed
```

_Enforcement can hand off launches to sase-core only after human gates drain, and the kill switch still allows result collection._

</div>

**Alternatives rejected:** staying in `+dev` (keeps the relay and the idle-preflight
deadlock); four independent top-level epics (four rows, no single page, planner-wait
chaining); planning all four epics in detail now (freezes designs that dispatch's
reality will change — each child epic plans just-in-time against landed contracts);
tracking bob-side work in bob trackers (impossible: no store for `sase-bob`, no
project for `bob-plugins`).

## Explicit requirement adjustments

| # | Requirement as stated | Adjustment | Why |
| --- | --- | --- | --- |
| A1 | "Each phase … xlarge; these correspond to the epics (other phases allowed)" | **None needed — read literally.** Four `xlarge` epic phases + support phases at honest sizes (M/L/S). | `xlarge` injects `#plan` + `@xlarge` at `xhigh`; wasteful for a watcher teardown, wrong for a gate phase (`decisions:size-alias-effort-ladder`). |
| A2 | "then doing some research" | **Satisfied by this swarm.** No research phase; each `xlarge` planner re-verifies live state first. | Facts went stale in <10 h today; re-verify at plan time, not once up front. |
| A3 | "cleaning up the watcher" | **Cleanup = retire + supersede + defuse**, split into a today-action (STOP + re-snooze `sase-1ys`) and a prep phase (teardown, archive, supersession notes on hop 3, the self-replication instructions, and `sase-1ys`). | The pattern re-installs itself; the rename has two pending triggers. |
| A4 | "remaining (four?) epics" | **Four confirmed** (2–5); `beads-1` is parallel; epic 5 kept as a phase per Bryan's ask but behind [decision **D5**](#front-loaded-decisions) — three of five researchers recommended deferring it, and goal bind-at-spawn does not exist in SASE yet. | Honors the request while preserving the roadmap's "stop after any epic that is already loved" rule. |
| A5 | *(implicit)* run under current autonomy | Add [decision **D1**](#front-loaded-decisions) (`auto` default / `review`); pace live exposure with rollout gates instead of global `tale`. | `epic_phase: tale` is project-global; rollout gates give the same safety where it matters. |
| A6 | *(implicit)* the epic just builds | Add a **rails** phase (decision **D2**, default yes) and a split **live track**. | Reboot-stall, `beads-f`, `beads-6` are verified hazards to a multi-week unattended run. |
| A7 | *(from the old roadmap)* rename before dispatch; bridge caps as first launcher | Rename is a **parallel phase**, not a dispatch blocker (dispatch simply excludes `dev` until it closes — D4); dispatch launches are **human-gated per launch**, core admission arrives in enforcement. | Stable IDs are fixed at claim time by `bob:req:<digest12>` keys in *routed* stores; one admission authority, ever. |

## Recommended solution

### The umbrella

One `+sase` epic — *"Bob → SASE agent loop · epics 2–5"* — with the phase graph below.
Bead IDs read as a lineage (`sase-U` → `.5` dispatch phase → `.5.1` its child epic);
the Agents tab shows one clan; titles reuse the roadmap's epic names so the TUI, the
public bead page, and this research use the same words.

![Where does Bryan decide in the umbrella epic?](phase_graph.png)

*Figure 1. After the single plan approval, prep, rails, and dispatch start in
parallel and the green build phases run unattended top to bottom; every live
deployment waits at its own orange rollout gate ("Go live?"), the gates resolve in
order, and dashed delight is an explicit decision (D5). Converging arrows mean "all";
dev-rename's wait on `beads-1` lives inside that phase (a monitor poll, never a dep
edge — see the [verification table](#what-the-lead-verified-and-how-disagreements-resolved)). (Mermaid CLI 12.0.0, PDF-mirroring config;
798.4 × 792 px, fit 81.8%. Source: `phase_graph.mmd`.)*

### Phases in plan order

_`depends_on` may only name sibling phases — verified._

| # | id | Size | Depends on | Outcome · exit test |
| --- | --- | --- | --- | --- |
| 1 | `prep` | M | — | Watcher retired under audit: verify state, stop + disable + remove the unit, archive `~/sase-watch/beads1-v2-handoff/` (keep `watch.log` + `state/`), `daemon-reload`; supersession notes on `sase-1ys`, `beads-1`, and the v2 plan's hop 3 **and** its watcher-self-replication instruction; one quiet notification ("watcher retired; work moved to `sase-U`"). Smoke-test the native wait: a throwaway `+sase` `%w(bead=beads-2)` must release immediately (it is closed). *Exit:* unit inactive+absent, no `beads-1 watcher` sender messages after terminal state, supersession notes recorded. |
| 2 | `rails` | L | — | (D2) SASE carries a multi-week epic unattended: reproduce then fix reboot-dead WAITING workers/monitors (minimum: a boot-time re-arm pass running idempotent `sase bead work` for open epics with dead waiters, plus one notice); fix `beads-f` and `beads-6` (move these sase bugs into the sase store first); correct the bead-wait docs (code routes full IDs cross-project; docs say own-store only). *Exit:* simulated dead runner re-arms with no human; `beads-f` repro takes the failed branch. |
| 3 | `pilot` | M | prep | Identity goes live: one gate bundling `bob plugins sync` + Mac `install-dev`; settle the 6 stuck `running` notes via manual `sase bob refresh`; `sase bob scan --dry-run` on ~5 real tasks, **aggregates only**; record sign-off. No auto-launch. |
| 4 | `dev-rename` | M | prep | Execute `plan:202612/dev_beads_lineage_rename_v2.md` **without hop 3**, as a `+sase` agent (never `+dev`), waiting for `beads-1` via `/sase_monitor` poll inside the phase; one push gate; close `sase-1ys` as superseded on completion. *Exit:* the v2 plan's own verification list. |
| 5 | `dispatch` | XL | prep | **Epic 2.** Fence: bob-cli, sase-bob, bob-plugins, chezmoi only. `#agent` → settle (two ticks ≥60 s) → draft `task(bob)` in the *routed* project's store (`external_ref` `bob:req:<digest12>`, `agent_creatable: false`) → claim via extended `bind --state claimed --origin dispatch` (adopt-on-rebind, digest-guarded, block-ID-anchored identity per cdx's twin-collision repro) → **one human launch gate per request** calling `submit_task_launch_for_project` from `open` → harvest every tick by agent-name=bead-ID from durable records (not the 50-row list). `dispatch_ok` allowlist beside `public_ok` (both empty by default); refuse ambiguous routes naming the candidates; `dev` excluded until dev-rename closes (D4); inline `⚠️ AGENT:` refusal rows; view-only chip/card states; `%o:agent` everywhere. Absorb `beads-c`, `beads-g`, `beads-h`, `beads-7`/`8`. *Exit:* crash-boundary suite on fixtures (crash after draft / after claim / around launch ack; twins; restored tag; two writers converge to one bead, one worker). |
| 6 | `rollout-2` | S | dispatch, pilot | One gate: install everything landed (bob-cli train, sase-bob, plugins sync, chezmoi routine enabled on athena only); follow-up runs the live exit test, aggregate-only, posts ✅. |
| 7 | `enforcement` | XL | dispatch, rails | **Epic 3.** In `sase-core`: approved launch ("approved launch" in docs, never `%auto`) — human-only per-bead field + provenance, triage-tick admission (kill switch, deps-closed, caps 12/day · 5/tick · hold at 8 unreviewed), beta flag via `sase flag new`, idempotent reservation; `return` field role + `close.require_evidence`, validated **before `/sase_final` accepts the close manifest** and re-enforced on close; `review` published only after host completion (finalizer failure renders failed, never review); Agent Card actions (accept `[x]`, redo-with-feedback → new generation `derives-from`, drop); **single authority handoff**: per-launch human gates drain, then core admission is the only unattended launcher. Ratchet `sase-core-revision.txt`. *Exit:* close without return refused; finalizer failure never shows review. |
| 8 | `rollout-3` | S | enforcement, rollout-2 | Same shape as rollout-2. |
| 9 | `real-mix` | XL | enforcement | **Epic 4.** `#agent_plan` (extend `close_one_and_delegated_parent` so a landed child epic closes its parent *task* bead — today it closes only Phase parents); `#agent_research` (bind the swarm lead only; canonical report into the existing `#ref`/research-highlights flow; no registration → no complete result); Delegate action with route + visibility preview (`→ dev 🌐` vs `→ body 🔒`) before any write; Agents dash (Needs you · Ready to review · Held · Running, grouped by delegation); private life areas opt into `dispatch_ok` one at a time. *Exit:* majority delegation mix works with zero leaks to public stores (synthetic sentinel checks on every output surface). |
| 10 | `rollout-4` | S | real-mix, rollout-3 | Same shape. |
| 11 | `delight` | XL | real-mix | (D5) **Epic 5.** Answer gates from the card through the authenticated gateway (original gate ID/version/options; stale, answered, disconnected, double-tap safe); status-bar counts opening filtered queues; goal bind-at-spawn **only if it exists by then** (today `sase goal` has no bind verb; never auto-settle goals). Planner may narrow scope and must list what it declined. |
| 12 | `rollout-5` | S | delight, rollout-4 | Same shape; omitted if D5 = defer. |

Twelve phases exceeds `bead.big_epic_phase_threshold` (5), so the land agent runs
`@xlarge`; its only job is the closing report.

### Front-loaded decisions

_The umbrella's one design review._

| id | Options (default first) | Why it is Bryan's call |
| --- | --- | --- |
| D1 `child_plans` | `auto` · `review` | `review` = `autonomy.roles.epic_phase: tale` **globally** — every sase epic pauses at EpicApproval, not just this one. `auto` is safe because nothing reaches a live system without a rollout gate. |
| D2 `rails` | `yes` · `no` | Without it, one reboot or one `beads-f`-style gate bug can silently stall the run for weeks. |
| D3 `rename` | `phase` · `drop` | `drop` keeps `beads-N` dev IDs forever, including in future vault links. |
| D4 `dev_dispatch` | `after_rename` · `never` | Once `beads-1` lands, dev's stores are public: dispatched dev-task snapshots become public artifacts. |
| D5 `delight` | `build` · `defer` | Bryan asked for all four epics; three of five researchers recommended defer (optional per the roadmap; goal binding unbuilt). `build` still allows stop-the-line after real-mix. |

### Rules every phase inherits

_Written into the umbrella plan body._

1. **Public by default.** sase's beads/plans/research/agents sidecars are public: no
   live vault text in any prompt, plan, note, gate, or report; probes report
   aggregates; examples use fixture vaults; verify output surfaces with sentinel
   strings before expansion.
2. **Stay `+sase`.** Every worker is a sase agent reaching other repos through
   `sase repo open`; never launch or route a `+dev` agent while `beads-1` is open; run
   each owning repo's own checks and respect bob-cli's release train.
3. **Gates only, never questions or assigned prose** (the `beads-i` rule). Omit
   `gate_timeout_seconds`; until rails lands, make refusal paths exit 0 with JSON (the
   `beads-f` workaround).
4. **Re-verify before planning.** Read the predecessor child epic's land note and live
   state; the umbrella's self-contained brief replaces dev `research:` refs (verified
   unresolvable from `+sase`).
5. **Scope fences + the Rust boundary.** Dispatch: no sase/sase-core diffs.
   Enforcement onward: shared behavior in `sase-core` (`decisions:rust-core-required`),
   bindings ratcheted. bob-cli writes vault bytes; sase-bob orchestrates; SASE runs
   agents; bob-plugins displays cached facts.
6. **Evidence-scaled scope.** Thin usage ⇒ build invariants and contracts; defer
   usage-tuned UX to a later generation.
7. **Vocabulary.** `%o:agent` (never `%a`); "approved launch" (never `%auto`); project
   display names, never `gh_*` keys; quote any frontmatter title containing `#`.
   Non-committing phases account for `sase-1yu`'s `expect_commit` policy once its
   opt-out lands.

### The product bar (what "intuitive, reliable, beautiful" means here)

- **Intuitive — one gesture, one identity, one settle rule.** `#agent` (or
  `%o:agent`) on an open task is the whole gesture. Within ~2 minutes the tag becomes
  `[[agents/2026/<bead>|🤖 <bead>]]`, the lane rises to `[/]`, one Work Log pickup
  lands, and nothing else on the task line ever churns. Worker name = bead ID = commit
  footer = bead page = card: one identity end to end. Refusals are inline
  `⚠️ AGENT: <reason> · <exact fix>` rows that clear themselves — never a second inbox.
  Only Bryan settles `[x]`.
- **Reliable — every crash boundary converges, and nothing lies.** Draft → claim →
  launch is idempotent at each boundary (request-ID + block-ID anchored identity;
  cdx's twin-task collision repro shows why locator+digest alone is insufficient);
  one admission authority at any moment in history; `review` is host-attested or it
  is not shown ("Checking result · last observed …" instead of an optimistic badge);
  an unprovable launch stays visible and held; kill switch stops intake while harvest
  keeps draining; every failure has exactly one notification row and a recovery
  action, never silence.
- **Beautiful — a 20-second review.** One quiet card off the task line: outcome
  sentence, one `Verify:` line, agent *claims* visually separated from host-attested
  *facts* (commits, artifacts, completion badge), keyboard-first actions
  (`↵` accept · `r` redo with feedback · `d` drop), monochrome-first with shape +
  words carrying state, no polling, no layout jitter, readable as plain Markdown with
  plugins off and on a narrow screen. The [sibling reports](#what-each-researcher-contributed-and-where-to-read-more) hold the full specs: cdx's
  card sketch and failure-state copy, gem's §4.3 visual hierarchy, grk's design bar.

[The review-evidence diagram](#figure-review-evidence) separates the proposed card's outcomes:
missing return evidence, pending host confirmation, and a finalizer failure each stop short
of `review`, which only host-confirmed completion earns.

<div id="figure-review-evidence">

```mermaid
---
title: "When can the proposed card show Review?"
accTitle: "Return evidence and host confirmation"
accDescr: "Missing evidence blocks closure. While confirmation is pending the card says Checking result. A failed finalizer means Failed. Only confirmed completion earns Review."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 245
---
flowchart TD
  E["`**Return evidence**<br/>Check before accepting<br/>closure and again at close`"]
  V{{"`**Evidence valid?**`"}}
  X["`**Refuse closure**<br/>Evidence required`"]
  H{{"`**Host outcome?**`"}}
  T["`**Checking result**<br/>Last observed time`"]
  F["`**Failed**<br/>No review badge`"]
  R["`**Review**<br/>Bryan can accept,<br/>redo or drop`"]
  E -.-> V
  V -.->|"No"| X
  V -.->|"Yes"| H
  H -.->|"Still pending"| T
  H -.->|"Finalizer fails"| F
  H -.->|"Completion confirmed"| R
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class E,V,H,T decision
  class X,F risk
  class R outcome
  class E,V,X,H,T,F,R proposed
```

_Missing evidence blocks closure, a failed finalizer shows Failed, and only host-confirmed completion earns the Review badge._

</div>

### Measures and stop conditions

Measure tag-to-link time (target ~2 min under 60 s polling, sync excluded) and, after
~30 dispatches, first-return acceptance, review minutes, redo rate, and evidence
quality by mode. Under ~40% first-time acceptance: fix the handoff before raising any
cap. A duplicate launch, false review badge, unintended settlement, or privacy
incident stops expansion immediately. Stop-the-line checkpoints after dispatch and
after real-mix: if what exists is already loved, later phases wait indefinitely at
zero cost.

## What the lead verified and how disagreements resolved

The five reports disagreed on several facts and design calls. Each was settled by
direct verification this turn, not by majority vote:

| Disputed item | Resolution (lead-verified) |
| --- | --- |
| `%a` capture directive (used by cdx, grk, mus) vs `%o:agent` (gem) | **gem is right.** Installed `bob 0.9.1+34.g36c7ed8` help: "`%a` is retired (`retired_agent_marker`): write `%o:agent`." Also confirmed: `#agent`/`#agent_plan`/`#agent_research` are reserved request tags, and capture **refuses agent tags while `agent.name_env` names an agent** — "agents cannot request agents" already exists. |
| Can a phase `depends_on` / dep-edge wait on a foreign open bead like `beads-1`? (cld's open item) | **No.** In `sase-core` `bead/work.rs`, `blocker_bead_ids` only ever contains in-epic phase IDs; a dep on an out-of-epic blocker that is open **hard-fails the whole epic work-plan build** (`cross_epic_blocker`), and a blocker missing from the issue set is **silently treated as satisfied** (warning only). `sase bead work --wait` exists but applies to every phase, not one. An explicit `%w(bead=…)` in an agent prompt *does* route cross-project (cdx exercised `closed_bead_ids_for_waits` live; cld confirmed) — so the rename phase must carry its wait **inside the phase** (monitor poll or a dedicated waiter), never as a dep edge. |
| Autonomy trap (gem's "freight train") | **Confirmed**: `sase autonomy list` → `epic_phase → standard` (epics ✓). Child epic plans proposed by `xlarge` phases auto-approve, auto-launch, and take every `decisions:` default. There is no per-epic override (cld and gem both verified: no autonomy field in `ValidatedPlanPhase`, no `--ask` flag). |
| Watcher payloads | **Hop 3 confirmed verbatim** in `next_v2.txt` ("sase pipe with token plan3 … Prompt P3 copied verbatim"). **New finding no report stressed:** on a durable precondition failure the prompt instructs its executor to *copy, adapt, install, and enable a new watcher unit*, and `next_doctor.txt` tells the stall doctor to model new systemd units on the watcher. **The pattern is self-replicating; cleanup must supersede the prompts, not just the unit.** |
| gem's "6 stuck `running` agent notes" | **Exact**: `bob agents list -f json` → 8 notes: 6 `running` (finished agents), 1 `unknown`, 1 `review`. Live proof that identity without a refresh routine goes stale — dispatch's harvest loop has day-one value. |
| Where can the dispatch epic live? (mus: "plan bob work in the owning repos") | **Only in sase, practically.** `sase project list`: `bob-plugins` is **not a SASE project at all**, and `+sase-bob` has no bead-store sidecars (cld). mus's ownership concern survives as a *rule* (workers run each owning repo's own checks and respect bob-cli's release train), not as a tracker split. |
| dev `research:` refs from `+sase` | **Confirmed missing** (`sase artifact read` → status `missing`). The umbrella plan must carry a self-contained brief of the dev2 roadmap; phase workers must not depend on resolving dev sidecar refs. |
| Live state | Watcher active/enabled (last beat 14:37: `beads-1=in_progress running=[]`); `beads-1` IN_PROGRESS (1.1 ✓, 1.2 and 1.3 in progress); `sase-1ys` SNOOZED until 22:27 EST tonight; dev store prefix still `beads`; `phase_requires_plan` → `#plan` for `large` **and** `xlarge`. |

## What each researcher contributed and where to read more

- **cdx** (`__cdx.md`): the twin-task identity collision repro and the
  anchor-before-claim identity design; the pilot-with-approval → host-admission risk
  ordering this report adopts; the proof-before-rollout boundary table; the review
  card UX sketch.
- **cld** (`__cld.md`): the watcher-duty → native-replacement mapping; the rails
  phase and reboot analysis; the build/live track split; public-by-default from day
  one; the D1–D5 decision framing; cross-project wait verification.
- **grk** (`__grk.md`): the wait-home analysis (why a `+sase` waiter dissolves the
  deadlock); the A1–A10 adjustment table; `dispatch_ok`; view-only card in dispatch;
  the frozen-decisions list that must not be relitigated.
- **mus** (`__mus.md`): sizing discipline; the ownership-boundary failure modes this
  report keeps as inherited rule 5; the state-gated watcher procedure; the five
  readiness gates carried forward.
- **gem** (`__gem.md`): the live deltas (`%o:agent`, `sase-bob` rename, shipped
  routing, 6 stuck notes); the autonomy trap; traps 1–5; the `beads-c/d/e/g/h`
  absorption map; the nested-epic machinery verification; the Agent Card visual spec.

## Sources and method

> **Research question.** Bryan wants to plan and implement the remaining Bob → SASE
> agent-loop epics in the **sase** project instead of the dev project — starting with
> cleaning up the watcher a previous agent installed, then research — as one epic whose
> `xlarge` phases each correspond to one remaining loop epic. What is the best
> implementation, is the plan a good idea, what would we change, and what is the
> recommended solution?
>
> *Consolidated by the lead researcher from five independent reports
> (`__cdx`, `__cld`, `__grk`, `__mus`, `__gem`, siblings in this directory) plus the
> lead's own verification pass. 2026-12-15, ~15:00 EST, athena, sase master
> `8bfc0c863d`. Every load-bearing disputed fact below was re-verified live this turn.*

- The five sibling reports above, read through their canonical research references
  with `sase artifact read` before consolidation.
- Lead verification this turn (athena, ~14:45–15:15 EST): `sase memory read
  roster:decisions`; `systemctl --user status sase-1n1-beads1-watch.service` +
  `watch.log` + `next_v2.txt` + `next_doctor.txt`; `sase bead read beads-1`,
  `sase-1ys`; `sase autonomy list`; `sase project list`; `bob --version` +
  `bob capture --help` (grammar-50 `%o:<tag>` text); `bob agents list -f json`;
  sase `src/sase/bead/{work_prompt,work_plan,cli_work_entry}.py`
  (`phase_requires_plan`, `extra_waits`, `--wait`); sase-core (opened via
  `sase repo open sase-core`) `crates/sase_core/src/bead/work.rs`
  (`cross_epic_blocker`, dangling-dependency warning, in-epic `blocker_bead_ids`);
  `sase artifact read` miss for the dev `research:` ref.
- Governing decisions cited: `decisions:rust-core-required`,
  `decisions:plugin-commands`, `decisions:single-turn-agents`,
  `decisions:adapters-normalize-harnesses`, `decisions:gates-never-block`,
  `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`,
  `decisions:helpers-return-roots-declare`, `decisions:global-install-is-human-only`,
  `decisions:project-labels-never-keys`, `decisions:corpus-before-mechanism`,
  `decisions:size-alias-effort-ladder`, `decisions:goals-host-binds`,
  `decisions:goal-ledger`.
- Figure 1 authored for this report; rendered with Mermaid CLI 12.0.0 under the
  PDF-mirroring config and visually inspected (`phase_graph.{mmd,svg,png}` beside this
  file). Researcher figures remain with their reports in this directory.
