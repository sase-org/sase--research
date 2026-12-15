# Sase-tracked successor work: watcher cleanup first, then four loop epics — design research (`mus`)

> **Research query:** Bryan wants to plan this work in the sase project instead of
> the dev project, starting with cleaning up the watcher a previous agent set up
> and then doing research, with the remaining (four?) epics to follow. Each phase
> of the planner's epic plan should be `xlarge`, each phase corresponding to one
> epic. Lead the design so it is intuitive, reliable, and beautiful. Critique the
> plan, say whether it is a good idea, propose a different approach if warranted,
> call out requirement adjustments, and end with a recommended solution.

*Researched Tue Dec 15, 2026, by `mus`, independently. No peer report from this
swarm (`research.60.*`) was opened, read, or consulted. Shared input material
used: `dev2_successor_epics.md` (base report, dev--research), `beads1_watcher_failure_alerts.md`
(agent `1n1.f1.f0.f0`), `sase_bob_agent_tag_autodispatch.md`,
`bob_sase_delegation_bridge__mus.md`, `bob_sase_agent_loop__final.md`, live
watcher files under `~/sase-watch/beads1-v2-handoff/`, sase plans sidecar, and
audited sase memory (`sase_beads.md`, `sase_sizes.md`, `decisions:*`).*

## Verdict

**Do it — but not literally as stated.** The instinct is right: the dev tracker
should not own sase-owned work, and a single sase coordination epic is the right
front door. Three adjustments are load-bearing:

1. **Do not move all four loop epics into sase.** Only the sase/sase-core-owned
   slices belong in sase. The dispatch epic as specified touches
   bob-cli, bob-sase, bob-plugins, and chezmoi only — no sase or sase-core
   change. Tracking bob-owned implementation in sase splits the code from its
   tracker, breaks `sase bead work` project routing, and violates the
   `rust_core_backend_boundary`: shared backend behavior belongs in sase-core,
   vault writes belong in bob-cli, orchestration belongs in bob-sase.
   The sase epic should own coordination plus the sase/sase-core slices, and
   reference (not absorb) the bob-side epics.
2. **Do not make every phase `xlarge`.** `sase_sizes.md` is explicit: `xlarge`
   is rare, used only when the worker will author an epic plan. Watcher cleanup
   is `small`/`medium` direct implementation; research is `large` at most
   unless it spawns epics. Only the four epic-seeding phases earn `xlarge` —
   and only because each one literally plans a follow-on epic. Blanket `xlarge`
   buys four `@xlarge` model runs at `xhigh` for work that does not need them
   (see `decisions:size-alias-effort-ladder`).
3. **Clean up the watcher now, but do not delete the pattern until the
   replacement is proven.** The watcher (`sase-1n1-beads1-watch.service` +
   `~/sase-watch/beads1-v2-handoff/watch.sh`) is custom glue that exists
   because no native "when this epic closes, start that agent" primitive
   covers the beads-1 → rename handoff without deadlocking beads-1's own
   preflights. Deleting it before beads-1 closes orphans the approved rename.
   The safe order is: verify → disarm at the right moment → replace the
   recurring need with a native routine/monitor, not another shell daemon.

With those three corrections, the plan is good: one sase coordination epic,
six phases (cleanup, research, plus four `xlarge` epic-seeding phases), each
follow-on epic planned in the repo that owns its code.

## What the work actually is

### Part A — the watcher (cleanup target)

Agent `1n1.f1` built the watcher today (2026-12-15); agent `1n1.f1.f0.f0`
documented and hardened it the same day (`beads1_watcher_failure_alerts.md`).
It is **not a native SASE feature**: a systemd user unit plus a ~385-line bash
loop that polls `sase bead read beads-1`, and when beads-1 closes, hands the
approved v2 `beads-N` → `dev-N` lineage rename to agent session `1n1.f1`
(Route 1: in-session follow-up via `sase monitor start`) or a fresh `+dev`
agent (Route 2: `sase run`). It also unsticks approved beads-1 gates whose
preflight refused only because other agents were busy, and wakes a stall
doctor after 6 h without progress.

Live facts I verified on this host:

- Unit `sase-1n1-beads1-watch.service`: loaded, active, running.
- Directory `~/sase-watch/beads1-v2-handoff/`: `watch.sh`, `watch.log`,
  `watch.lock`, `state/`, `sase-1n1-beads1-watch.service`,
  `watch.sh.bak-1n1f1f0` and `watch.sh.bak-1n1f1f0f0`, kill-switch path
  `STOP` (absent = armed).
- `watch.sh --dry` exists for safe evaluation; every external read carries a
  `timeout`; alerts go through `sase notify create -s "beads-1 watcher"` with
  once-per-day-per-kind dedupe; first alert (👀 armed) already delivered.
- Why it is off the Agents tab on purpose: beads-1's phase preflights check
  that "no other +dev agent is running *or waiting*", so a waiting rename
  agent (`%w(bead=…)`, `WAITING` row) would have deadlocked beads-1 itself.
  The watcher holds no agent row, so the preflights never see it. The later
  beads-1.1 purge gate reportedly counts only *running* agents, which may have
  relaxed the rule — but the watcher does not depend on that.

### Part B — the four (really four-and-a-half) successor epics

Source of truth is the Epic 1 plan (`plan:202612/bob_sase_agent_identity.md`,
§ "Follow-up epics") as implemented in
`research:202612/bob_sase_agent_loop/bob_sase_agent_loop__final.md`. The
consolidated `dev2_successor_epics.md` base report (all five prior researchers
agree on the chain) lists:

| # | Epic | Owner repos | Sase-owned? |
|---|---|---|---|
| 1 | Identity (`beads-2`/`dev-2`) — done/in-landing | bob-cli, bob-sase, bob-plugins, sase (scheme guard), chezmoi | Partially (done) |
| 2 | Dispatch loop (`#agent` → bead → claim → launch → harvest) | bob-cli, bob-sase, bob-plugins, chezmoi **only — no sase/sase-core** | **No** (scope fence) |
| 3 | Enforcement (`launch: auto` in core, return contract, `close.require_evidence`, Agent Card, redo generations) | sase-core (net-new: no `launch` field, no `return` role, no deps-closed admission today) + bob-plugins (card) | **Yes — core half** |
| 4 | Real mix (`#agent_plan`, `#agent_research`, Delegate, Agents dash, personal areas) | sase-core small change *or* bridge-side close + bob-sase + bob-plugins | **Partially** |
| 5 | Delight (answer gates from card, status-bar counts, goal bind-at-spawn) — optional | mixed; goal bind-at-spawn missing in sase today | **Partially, optional** |

`beads-1` (make dev repos public) runs in parallel and changes the privacy
math; it is not a loop epic.

So "four remaining epics" is correct **iff** epic 5 stays in scope. My
recommendation below keeps it as an explicit optional phase so the epic can
land without it.

## Is planning this in sase a good idea?

**Half yes, half no — split by code ownership.**

Yes, for:

- The watcher replacement (if it becomes a native routine/monitor/gate, that
  code lives in sase or sase-core and its tracker belongs in sase).
- Epic 3's core half (`launch: auto`, provenance, triage-tick admission, kill
  switch, deps-closed, daily cap, `return` field role,
  `close.require_evidence`), epic 4's core half (plan-approval close
  semantics — verified negative: epic land auto-closes only *phase* parents,
  never a parent *task* bead), and epic 5's sase surfaces (status bar, goals).
  Per `rust_core_backend_boundary`, any web app, CLI, or editor integration
  that must match the TUI is core backend behavior and belongs in sase-core
  with Python callers going through `sase_core_rs`.
- Coordination: one sase epic that names the whole chain, gates, and
  readiness, with artifact refs into the bob-side plans, is genuinely useful.
  Future agents following vault links otherwise read the wrong (superseded
  bob-cli-sidecar) design — a known trap called out in the readiness gates.

No, for:

- Moving bob-cli vault-write code, bob-sase orchestration, bob-plugins chip
  rendering, or chezmoi rollout into the sase tracker. Ownership boundary
  (verified across reports): **bob-cli writes vault bytes, bob-sase
  orchestrates, SASE runs agents, bob-plugins displays cached facts.**
  `sase bead work` routes by project; a sase-tracked phase whose diff lands in
  bob-cli confuses launch routing, reviewer routing, and release trains
  (bob-cli daily train installs `bob agents *` on three machines; sase ships
  separately).
- Re-litigating the frozen decisions (tag family `#agent`/`#agent_plan`/
  `#agent_research` with only `#agent` dispatching now, writer host athena,
  caps 12/5/8, notes under `agents/<YYYY>/`, key `bob:req:<digest12>`,
  task type `bob` with `agent_creatable: false`, settle-first). The dispatch
  planner consumes these as given.

The failure mode of "everything in sase" is concrete: a sase phase worker
edits bob-cli, its `just check` runs the wrong repo's gates, its land beads
reference the wrong release train, and the bob-side reviewers never see the
gate. The failure mode of "everything in dev" is the mirror: sase-core
changes tracked where sase's `just check` / `sase tool run check` never run.

## Is `xlarge`-for-every-phase a good idea?

No, as a blanket rule. `sase_sizes.md`:

- `xlarge`: rare; worker will author an epic plan. Only `large` and `xlarge`
  receive `#plan` and plan before implementing.
- `large`: needs a separate planning handoff, may itself justify an epic.
- `medium` and below: implement directly from the description.
- Tale plans must be `xsmall`–`medium`; `large`/`xlarge` are invalid tale
  sizes.

Applied here:

- **Watcher cleanup: `small` or `medium`, not `xlarge`.** The work is bounded
  and fully specified (stop unit, verify no handoff pending, remove or
  replace). An `xlarge` worker would plan an epic for a 30-minute deletion —
  wasteful and, per `decisions:size-alias-effort-ladder`, it burns the top
  model rung (`@xlarge` first appearance at `xhigh`) for no capability gain.
- **Research: `large`, not `xlarge`, unless it spawns epics.** The swarm
  pattern (`research.60.*`) already exists; the deliverable is reports plus a
  recommended solution, not an epic plan per se. Promote to `xlarge` only if
  the researcher is explicitly tasked to author follow-on epic plans.
- **The four epic-seeding phases: `xlarge` is correct.** Each one is "too
  large to plan effectively alone" and intentionally defers part of the
  feature's planning — the textbook `xlarge` case. Each worker's output is an
  epic plan in the owning repo, approved through the normal plan gate.
- Cost note: four `@xlarge` first-appearance runs all start at `xhigh`. That
  is justified here because each seeds a multi-agent epic, but it is exactly
  why the other two phases must not be `xlarge`.

Adjustment to the requirement (called out as requested): **four `xlarge`
phases for the four loop epics, plus two non-`xlarge` phases (cleanup,
research) around them.** If the planner insists on a uniform size, it should
be uniform-`large`, not uniform-`xlarge` — but the mixed shape above is
better.

## Design leadership: intuitive, reliable, beautiful

### Intuitive — one gesture, one identity, one settle rule

- Gesture names intent, not tool: `#agent` (verb, zero live uses before the
  loop) over `#sase` (adjective, ~100 live topical uses). `#agent_plan` and
  `#agent_research` wait for epic 4; only `#agent` dispatches in epic 2.
- One identity end to end: task line `[[agents/2026/<bead>|🤖 <bead>]]`,
  worker name = bead ID, commit footers, hosted bead page, Agent Card all
  share it. The 17-`[/]`-tasks-with-no-named-agent pain (live vault finding)
  is the metric this fixes.
- Only Bryan settles (`[x]`). A worker return never settles a task. Close
  without a return is refused (epic 3). No auto-`[x]`, no new checkbox lane,
  no vault-writing agents, no live Obsidian polling.
- Settle-first, uniform two-tick (≥60 s) for everything including `%a`
  capture. No provenance-based skip in v1 — there is no capture-provenance
  signal in requests JSON to trust.

### Reliable — claim before launch, every crash boundary converges

- Order: settle → draft `task(bob)` bead (`bob:req:<digest12>`, sase-core
  `external_ref` dedupe spanning all statuses incl. closed) → guarded claim
  (`bind --state claimed --origin dispatch`, adopts claimed note, no second
  Work Log line, no `-2` suffix) → launch straight from `open` (never set
  `ready` first; `ready` races the triage tick; degrade to `ready` only on
  24 h hold or 2 failed launches) → harvest every tick matching agent name =
  bead ID.
- Caps live in the bridge in v1 (12/day durable across restarts, 5/tick
  burst → one human decision, 8-unreviewed backpressure); epic 3 moves them
  into core with one explicit authority migration — both must never launch
  the same request.
- Acceptance bar (lead report's crash matrix): crash after draft / after
  claim / around launch acknowledgement, double submit, digest race,
  restored tag, identical twins, two writers, budget-boundary restart,
  public-store refusal, finalizer failure, task closed mid-flight. Integrity
  failures target zero. After ~30 dispatches compare first-return
  acceptance, tag-to-link latency, review minutes, redo rate before raising
  any cap — review capacity, not launch speed, binds.
- Watcher-specific reliability carried forward: Route 1 refused →
  Route 2 fresh agent (verified live: Route 1 can refuse when `1n1.f1` is
  dismissed); both routes failing → 🚨 + retry every 30 min; blind 2 h →
  alert; crash → 🚨 on death / ⚠️ on next start; kill switch `STOP` stops
  intake but harvest/reconciliation keep running for claimed work; no
  destructive cleanup as rollback.

### Beautiful — quiet chips, one card, alerts that read like product

- Chip maps the agent-note states the bridge already reserves (`claimed`,
  `queued`, `held`, `needs_you` + identity's `running`/`review`/`declined`/
  `failed`/`unknown`); refusal rows render inline (`⚠️ AGENT:`) with
  held-reason text, not log excerpts.
- One Agent Card per delegation: outcome, summary, verify line, ≥1 evidence
  item, accept / re-delegate-with-feedback / drop. Answer gates arrive from
  the card (epic 5); status bar counts (`🤖 2 · ? 1 · ✓ 3`) stay out until
  epic 5.
- Notifications are the watcher's visible handle (sender `beads-1 watcher`,
  icons 👀/✅/🚨/🩺/⏹️/⚠️, log file attached, once-per-day-per-kind). Any
  native replacement must keep this property: **no silent daemon** — every
  state change the user cares about has exactly one inbox row.

## Watcher cleanup: recommended procedure

Do this as the epic's first phase (`small`/`medium`), gated on beads-1 state:

1. **Read, do not touch.** `watch.sh --dry`, `systemctl --user status
   sase-1n1-beads1-watch.service`, `tail watch.log`, `sase bead read beads-1`.
   Confirm whether the rename handoff already fired (✅ alert + Agents-tab
   rename-agent row + watcher self-removed) or is still pending.
2. **If beads-1 is still open:** leave the watcher armed. Optional hygiene
   only: rotate `watch.log`, confirm `lingering` is on and the unit is
   enabled at boot, re-verify the 👀 alert path with `--dry`. Do not
   "modernize" it mid-watch.
3. **If beads-1 just closed and the rename agent is running:** do nothing —
   the watcher removes itself after a successful handoff. Verify self-removal
   (`systemctl --user is-enabled`, directory gone or inert) and close the
   phase with that evidence.
4. **If the handoff is done and the unit lingers (the expected cleanup
   case):** touch `STOP`, `systemctl --user stop+disable
   sase-1n1-beads1-watch.service`, verify no retry loop is mid-flight
   (`watch.lock` free, no `sase run`/`sase monitor start` in the last log
   lines), archive `~/sase-watch/beads1-v2-handoff/` (do not `rm -rf` blind;
   keep `watch.log` + final `state/` for the rename audit), remove the
   `~/.config/systemd/user/` symlink if one was installed, `systemctl
   --user daemon-reload`, and confirm `sase notify` sender `beads-1 watcher`
   sends nothing further.
5. **Decide the replacement on evidence, not aesthetics.** If no recurring
   "when epic X closes, start Y" need remains, no replacement — delete the
   pattern. If one remains, replace with native machinery in this order of
   preference: (a) an athena-pinned `sase axe` routine (the dispatch bridge
   is already specified this way; the writer pin is the second lock);
   (b) `sase monitor start -H` with prepared completion; (c) `%w(bead=…)`
   waiting *only* where the waited-on epic's preflights tolerate waiting
   agents (beads-1's did not — that was the whole reason for the daemon).
   Never a second systemd+bash daemon that SASE cannot see.

## Recommended solution (for the planner agent)

One **sase coordination epic** (tier `epic`), six phases:

- **Phase 0 — watcher disarm/cleanup. Size `small` (or `medium` if the
  handoff is still pending and the phase must babysit it).** Procedure above.
  Exit: unit disabled/deleted or verifiably self-removed; archive path
  recorded on the bead; no `beads-1 watcher` notifications after the terminal
  state. *This is the justified exception to the "`xlarge` everywhere" rule.*
- **Phase 1 — research consolidation. Size `large`.** This swarm's final
  reports plus the readiness gates below, confirmed against landed code (not
  plans). Deliverable: the planner-ready seam list (§ Design seams) and a
  go/no-go per gate. *Second justified non-`xlarge` phase.*
- **Phase 2 — dispatch, sase-side coordination. Size `xlarge`.** Worker
  authors the bob-side dispatch epic plan (in the owning repos: bob-cli claim
  contract + writer-pin scope + closed-task intake, `bob agents refuse`
  rows; bob-sase `task(bob)` type + intake/settle/dedupe + athena routine +
  harvest; bob-plugins reserved-state labels; chezmoi enablement) and the
  sase-side tracking bead. Scope fence enforced: no sase/sase-core diff in
  this phase. Caps 12/5/8, settle-first, claim-adopts-note, launch-from-open.
- **Phase 3 — enforcement core. Size `xlarge`.** sase-core `launch: auto` +
  provenance, triage-tick admission (kill switch, deps closed, daily cap),
  `return` field role validated before `/sase_final` (not at close time),
  `close.require_evidence`; launch-authority migration bridge→core with
  compatibility for in-flight dispatches; Agent Card contract (rendering in
  bob-plugins, enforcement in core). Naming: "approved launch" in docs
  (`%auto` already means something).
- **Phase 4 — real mix. Size `xlarge`.** `#agent_plan` (plan-approval chip +
  epic-land close semantics for parent *task* beads — needs the small core
  change or documented bridge-side close), `#agent_research` (swarm-lead →
  `#ref` flow, not every member), Delegate action, Agents dash, per-area
  opt-in (body/cash/job/love already declare private stores; epic only opts
  in). Leave plan/research modes out of earlier phases.
- **Phase 5 — delight, optional. Size `xlarge`, explicitly droppable.**
  Answer gates from card, status-bar counts, goal bind-at-spawn. Each needs
  its own end-to-end proof; the epic lands without this phase.

### Five readiness gates (from `dev2_successor_epics.md`, carried forward)

1. Epic 1 really shipped (all 10 phases + land; bob-cli train on three
   machines; `bob plugins sync`; bob-sase registered; bob-sase fixtures
   re-recorded against real `bob agents` JSON — building dispatch on guessed
   JSON is the most-cited risk).
2. Live pilot green on real vault tasks (no auto-launch before sign-off).
3. `beads` → `dev` rename done deliberately (`sase bead doctor
   --fix-issue-prefix` cannot do it — verified in `prefix_policy.py` /
   `cli_admin_repairs.py`; window: after dev-2 closes, before dispatch mints
   `bob:req:` beads).
4. Routing/privacy settled after beads-1 (dev routes to two projects; `dev`
   vs `dispatch_ok`/`public_ok`; `dev--attachments` clears the `sase
   validate` failure).
5. Planning hygiene (Bob's tracking chain re-pointed off the rejected
   sidecar design; four deferred bob-cli decision records filed as `memory`
   beads; beads-2.1 follow-ups triaged incl. stale `sase_core_rs`; truncated
   `beads-2.2` title fixed).

### Planner prompt skeleton (sase epic, bob work referenced not absorbed)

```text
+sase Plan the sase-tracked successor chain after Bob→SASE identity (dev-2).

Identity landed as dev-2 (was beads-2). Read plan:202612/bob_sase_agent_identity.md,
research:202612/bob_sase_agent_loop/bob_sase_agent_loop__final.md, and
research:202612/dev2_successor_epics/dev2_successor_epics.md via sase artifact read.
Confirm readiness gates A–E from the latter are closed.

One sase coordination epic, six phases: watcher-cleanup (small), research (large),
then four xlarge epic-seeding phases (dispatch-coordination, enforcement-core,
real-mix, delight-optional). Each xlarge worker authors the follow-on epic plan
in the repo that owns its code (bob-cli/bob-sase/bob-plugins/chezmoi vs
sase/sase-core) and returns artifact refs — no bob-owned implementation in sase,
no sase-core change smuggled into a bob phase (rust_core_backend_boundary).
Declare task type bob in bob-sase. Scope fence: dispatch touches bob-cli,
bob-sase, bob-plugins, chezmoi only. Leave launch:auto, the return role, the
Agent Card, and plan/research modes for their own phases. Quote any frontmatter
title containing #. Use fixture tasks in examples once dev--beads is public.
```

## What I adjusted (explicit, as requested)

- **Project:** sase coordination epic instead of sase owning all four loop
  epics. Bob-owned implementation stays in bob trackers; sase tracks
  coordination + sase/sase-core slices.
- **Sizes:** four `xlarge` phases (the epic-seeders) + `small`/`medium`
  cleanup + `large` research, instead of blanket `xlarge`.
- **Order:** cleanup → research → epic-seeders, with cleanup gated on live
  beads-1 state (armed / just-closed / done-lingering) rather than a fixed
  delete script.
- **Epic 5 demoted to explicit optional phase** so the epic can land without
  delight work.
- **No new repo in v1** (concurs with `bob_sase_delegation_bridge__mus.md`):
  delegation bridge is configuration + declared task types + one conductor
  routine; reserve a new repo for the day a Bob-specific entry point is
  genuinely required.

## Sources and method

- `dev2_successor_epics.md` base report (this prompt's named context), read
  from the `gh:bbugyi200/dev--research` checkout opened via `sase repo open`.
- `beads1_watcher_failure_alerts.md` (agent `1n1.f1.f0.f0`'s report): answer,
  hand-off/state machine, native-vs-custom analysis, verification table.
- `sase_bob_agent_tag_autodispatch.md`: live `#agent` status (dry-run only,
  exit 2 without `--dry-run`, no cron/axe routine, epic-1 bead closed done
  2026-12-15 15:33 UTC at research time), planned bridge steps, tag table.
- `bob_sase_delegation_bridge__mus.md` + `bob_sase_agent_loop__final.md`:
  gesture/tag calls, settle/claim/launch/harvest contracts, scope fences.
- Live host: `~/sase-watch/beads1-v2-handoff/` contents,
  `sase-1n1-beads1-watch.service` unit state, `sase/repos/plans/202612/`
  conventions, `sase_sizes.md` / `sase_beads.md` / `decisions:*` via
  `sase memory read`.
- No `research.60.*` peer file, chat transcript, or summary was sought or
  opened. Unverified: live beads-1 status at plan time (check fresh in Phase
  0); whether beads-1.1's relaxed wait rule is now stable enough for a
  native `%w` replacement (re-verify before choosing the replacement).
