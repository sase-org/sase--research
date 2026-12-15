# Finish the Bob → SASE agent loop from the sase project: one umbrella epic, native waits, no watchers

> **Research question.** Bryan wants to plan and implement the remaining Bob → SASE
> agent-loop epics from the **sase** project instead of the dev project, starting with
> cleaning up the watcher a previous agent installed. The plan is one epic whose
> **xlarge** phases each correspond to one remaining loop epic. What is the best way to
> build this? Is it a good idea, what would I change, and what do I recommend?
>
> *Researcher `cld` of a five-researcher swarm. Researched 2026-12-15, around 14:00–15:00
> EST, on athena, against sase master `8bfc0c863d` and the live dev and sase bead stores.
> "Verified" means I checked it this turn. "Inferred" means it comes from code or docs
> and was not reproduced end to end.*

## Bottom line

- **Yes. This is a better design than the one it replaces.** The `^bob` chain in the
  dev project is a relay: a systemd watcher waits for `beads-1`, then hands off to a
  rename agent, which hands off ("hop 3") to an epic-2 planner, whose lander is told to
  hand off to the next planner. Each hop is custom code that can fail silently.
  An umbrella epic in sase swaps every one of those hops for a feature SASE already
  has and that sase epics use daily:
  - **Child epics under phases (verified in docs and data).** A `large` or `xlarge`
    phase plans first. Under the default `standard` autonomy profile its epic plan is
    approved and launched **beneath the phase**. When the child epic lands, it closes the
    phase ("upward close cascade"), and the next phase's bead wait releases. The sase
    store already nests child epics five levels below a top-level epic (`sase-11e.8.6.5.4.1`).
  - **Cross-project bead waits (verified live).** From a sase-project context, SASE's
    wait resolver routes full IDs like `beads-2` to the dev store. It reports `beads-2`
    closed and `beads-1` open, with owner `gh_bbugyi200__dev`.
  - **Not "busy" for `beads-1` (verified in the watcher's copy of the rule).**
    `beads-1`'s idle check counts only `gh_bbugyi200__dev` agents. Sase-project agents
    can wait for days without stalling it, which is the deadlock that forced the
    watcher hack in the first place.
- **Four epics remain, and epic 5 is optional:** loop epic 2 (#agent dispatch), 3
  (enforcement), 4 (Bryan's real mix), and 5 (delight). Epic 1 (`beads-2`, identity)
  is **closed** (verified).
- **⚠ The watcher is still armed (verified 14:28).** If `beads-1` closes before it is
  retired, it launches the v2 rename. That run's final step ("hop 3") starts an epic-2
  planner **in the dev project**, which would duplicate what the umbrella's dispatch
  phase does. Retire it first; the runbook is in
  [Step 0](#step-0-retire-the-watcher-now). Nothing in it is lost, because every duty
  has a native replacement.
- **Six adjustments, called out in [Requirement adjustments](#requirement-adjustments):**
  not every phase is xlarge; add a **rails** phase (sase fixes so a multi-week epic
  survives reboots and gate bugs); keep the rename but drop hop 3; split each
  epic's **rollout gate** onto its own track so building never waits on Bryan; adopt
  **public-by-default** rules (every sase sidecar is public); and settle five decisions
  at the one approval gate so nothing else needs to ask Bryan.
- **Recommendation:** one sase umbrella epic, *"Bob → SASE agent loop · epics 2–5"*.
  It has five XL build phases, one M rename phase, and four S rollout phases.
  Bryan is asked at most about seven times over the whole run, and every ask is a
  one-click gate. See [Recommended solution](#recommended-solution).

## Where things stand (verified 2026-12-15, ~14:30 EST)

| Item | State |
| --- | --- |
| `beads-2` (loop epic 1, identity) | **Closed**, all 10 phases closed |
| `beads-1` (make the dev repos public) | In progress: 1.1 ✓, 1.2 planning, 1.3 and land WAITING |
| Watcher `sase-1n1-beads1-watch.service` | **Active** since 13:10, enabled at boot; not managed by chezmoi |
| What the watcher does when `beads-1` closes | Runs `next_v2.txt`: execute the v2 rename, then **hop 3 → epic-2 planner in +dev** |
| `sase-1ys` (sase store, the old rename bead) | Snoozed until **22:27 tonight**, then READY |
| Dev bead store | Prefix still `beads`, `next_counter` 19; 16 open task beads (`beads-3`…`beads-i`) |
| Dev-store beads that are really sase bugs | `beads-6` (stale `sase_core_rs` in agent-opened checkouts), `beads-e` (install-dev rewrites plugins), `beads-f` (accepted-failed gates skip `branches.failed`) |
| sase store | 1,178 plan-tier beads, **130 in progress**: an umbrella must be easy to find |
| Visibility | **sase**'s beads, plans, research, and agents sidecars: **public**. dev's: private until `beads-1` lands. Life-area sidecars: private |
| Bridge repo | `bobs-org/sase-bob` (renamed from bob-sase); project `+sase-bob` has **no sidecars**, so it can't host an epic |

## Is this a good idea? (critique)

**What it gets right.**

| Concern | Today: relay in dev | Umbrella in sase |
| --- | --- | --- |
| Moving from epic N to N+1 | Lander pipes to a planner after a pre-flight check (session-attach bug workaround) | Phase dependency: a native `%w(bead=…)` wait |
| Waiting for `beads-1` | A systemd unit polls a private clone every 5 min | Native cross-project bead wait or monitor |
| Seeing it | A log file, then custom notifications added later | One epic clan in the Agents tab, child-epic summaries, a public bead page |
| Failure | Silent unless the watcher's own alerts work | Native ⚐ STRANDED badge, red `wait_checks` notification, `sase doctor` |
| sase-core work (epic 3) | Cross-project from dev | Home project; `sase-core` is already linked |
| Blocking `beads-1` | Any waiting +dev agent stalls it | sase agents aren't counted |

**Where it is weak, and what fixes it.**

1. **Everything becomes public immediately.** Prompts and readable chats are published
   through sase's public agents sidecar (`docs/reference/agents/hood-sync.md`), and the
   beads, plans, and research repos are public too. The dev2 roadmap's warning ("once
   beads-1 lands, plans quoting live vault tasks are public") now applies from day one.
   *Fix:* an inherited rule. No live vault text goes into any prompt, plan, note, gate,
   or report. Live checks report only aggregates (counts, route classes, refusal
   reasons), and examples use fixture vaults.
2. **Nobody reviews the child-epic designs.** Under `standard` autonomy, a phase's epic
   plan is approved automatically and its decisions take their defaults. Autonomy is set
   per project (`autonomy.roles`) at render time. **There is no per-epic override**
   (verified: `src/sase/autonomy/roles.py`; `sase bead work` has no autonomy flag).
   *Fix:* settle the reviewer-worthy decisions once, at the umbrella gate. If Bryan
   wants to review every child epic, the only lever today is `epic_phase: tale` for
   **all** sase epics.
3. **"Done while I'm away" collides with human-only installs.** Agents may not run
   global installs (`decisions:global-install-is-human-only`), and no cron job or AXE
   routine installs sase, bob-cli, or sase-bob (verified: `cronctl list`,
   `sase axe routine list`). If each epic's install gate sat inside its child epic, the
   whole chain would stop at the first gate.
   *Fix:* a separate rollout track, so building never waits on a click.
4. **Reboots stall long waits (inferred).** After a reboot, a WAITING runner's process
   is gone. `wait_checks` classifies it `dead` and skips it with "no resolution, no
   notifications" (`src/sase/scripts/_chop_wait_checks_run.py:409-412`). A monitor
   whose supervisor died before the reboot settles as `lost`, with its follow-up
   recorded `not-launchable` (`docs/reference/automation/monitor-operations.md`). I
   found no boot-time revival path. The old watcher survived reboots only because it
   was a systemd unit. Recovery is one idempotent command (`sase bead work <epic> --yes`
   reschedules remaining phases), but a multi-week umbrella shouldn't need a human
   after a kernel update. *Fix:* the rails phase.
5. **Epics 3–5 risk being built on no real usage.** The loop design says *"stop after
   any phase that is already loved"* and *"review capacity is the binding constraint"*.
   If Bryan is away, almost no `#agent` tasks are dispatched before epic 3 plans.
   *Fix:* each phase planner reads real telemetry first (aggregates only). When it is
   thin, the planner builds invariants and contracts and leaves usage-tuned UX for later.
6. **It contradicts the earlier "no legend" advice, but only on the surface.** The dev2
   roadmap said to plan epics one at a time and not to create a legend. The umbrella
   still plans each child epic **just in time**, after the previous one lands and against
   the landed contracts. It only fixes the order and the outcomes in advance, which is
   what the "no legend" advice was meant to protect.

**Alternatives I rejected.** Staying in dev keeps the relay and the busy-agent deadlock.
Planning all four epics in detail now would freeze designs that epic 2's reality will
change. Four top-level sase epics chained by planner waits (`%w(planner)` follows each
planner's launched epics) works mechanically, but it gives Bryan four rows instead of
one, with no single page or closing report. And `+sase-bob` has no bead store.

## Step 0: retire the watcher (now)

This is **time-sensitive and independent of the plan's approval**. Do it before
`beads-1` can close. Approving the umbrella may wait days for Bryan, and the watcher
fires the moment `beads-1` closes.

```bash
# 1. Clean stop: SIGTERM reaches bash and its sleep child, and the TERM trap sets CLEAN=1, so no crash alert
systemctl --user disable --now sase-1n1-beads1-watch.service
rm ~/.config/systemd/user/sase-1n1-beads1-watch.service
systemctl --user daemon-reload; systemctl --user reset-failed
# 2. Keep the history, drop the private dev--beads clone
mkdir -p ~/sase-watch/.retired
tar -C ~/sase-watch -czf ~/sase-watch/.retired/beads1-v2-handoff-$(date +%F).tgz \
    --exclude=beads1-v2-handoff/beads beads1-v2-handoff
rm -rf ~/sase-watch/beads1-v2-handoff
# 3. Close the loop where Bryan looks (one quiet notice; he got the "armed" one)
#    sase notify create -s "beads-1 watcher" … "retired; the work moved to sase umbrella <id>"
# 4. Bead bookkeeping
#    sase bead close sase-1ys -R superseded -r "replaced by the umbrella's dev-rename phase"
#    sase bead note beads-1 "1n1 watcher retired; it no longer resumes beads-1 gates"
```

What each watcher duty becomes:

| Watcher duty | After retirement |
| --- | --- |
| Start the v2 rename when `beads-1` closes | Umbrella phase **dev-rename**, waiting natively on `beads-1` |
| Hop 3: plan epic 2 in +dev | **Dropped.** The umbrella's dispatch phase plans epic 2 in +sase |
| Resume approved `beads-1` gates refused as "busy" | Not replaced. The usual cause, waiting +dev chain agents, goes away. Any remaining failure surfaces natively (stranded or `wait_checks`) |
| Stall doctor after 6 h | Native ⚐ STRANDED detection, plus a `wait_checks` alert shared by every waiter |
| Custom failure notifications | Native notifications |
| Survive reboots (systemd, enabled at boot) | **Gap**, closed by the rails phase |

## The design

![What runs when, and where is Bryan asked?](bob_loop_epics_in_sase__cld_assets/umbrella.png)

*Figure 1. After one approval, three phases start in parallel: rails, dispatch, and the
dev rename. Each epic, once landed, starts the next epic **and** opens its own rollout
gate. Gates queue in order without blocking the build chain, and the umbrella land
waits for everything. Solid arrows mean "starts after the source lands", and converging
arrows mean all of them. Hexagons are one-click human gates; dashed means optional or
outside the umbrella. (Mermaid CLI 12.0.0, PDF-mirroring config; 787.6 × 1060 px, fit
82.9%. Source: `umbrella.mmd` beside the PNG.)*

![How does one XL phase become a finished epic?](bob_loop_epics_in_sase__cld_assets/child.png)

*Figure 2. An XL phase plans before it builds. Under the default `standard` autonomy,
its epic plan launches as a child epic beneath the phase. Landing that child closes
the phase and releases the next umbrella phase. A failure doesn't stay silent: it shows
as a STRANDED badge and a red wait alert. `U` stands for the umbrella's bead ID.
(Mermaid CLI 12.0.0; 673.8 × 988 px, fit 90.4%. Source: `child.mmd`.)*

### Phases

Phases are listed in plan order, because dependencies may only name earlier phases.

| # | id | Size | Depends on | Outcome · exit test |
| --- | --- | --- | --- | --- |
| 1 | `rails` | XL | — | **SASE can carry a multi-week epic unattended.** Verify, then fix: (a) re-arm dead WAITING epic workers and pure-wait monitors after a reboot (minimum: a boot-time pass running the idempotent `sase bead work <epic> --yes` for open epics with dead waiters, plus one notice); (b) `beads-f`; (c) `beads-6`, which blocks epic 3's sase-core test runs; (d) fix the docs, which say `bead=` waits read only the waiter's own store, though the code routes full IDs across projects. Move the dev-store sase bugs into the sase store first. *Exit:* a simulated dead runner is re-armed with no human, and `beads-f`'s repro takes the failed branch |
| 2 | `dispatch` | XL | — | **Loop epic 2: `#agent` → a named worker in about 2 minutes.** Inputs: the dev2 roadmap's gates A–E, seams 1–12, and frozen decisions. Fence: bob-cli, sase-bob, bob-plugins, and chezmoi only; **no sase or sase-core**. Readiness gates A and E become its first child phases. Gate B becomes an automated, aggregate-only live dry run. Gate C is met by keeping `dev` out of dispatch until `dev-rename` closes. Gate D comes from umbrella decision D4. *Exit:* the roadmap's crash-boundary suite on fixtures |
| 3 | `dev-rename` | M | — | **Execute `plan:202612/dev_beads_lineage_rename_v2.md` without hop 3 and without the relay's `bind_bob`.** The executor is this sase agent, never a +dev agent. The wait for `beads-1` is first a dependency edge (see [Open items](#open-items-and-unverified-claims)), else a `/sase_monitor` poll that re-arms itself. Second to finish wins: whichever of `dev-rename` or `rollout-2` completes second adds `dev` to dispatch, if D4 says so. *Exit:* the v2 plan's own Verification list |
| 4 | `rollout-2` | S | dispatch | **One gate:** install everything landed so far (sase if rails landed, bob-cli, sase-bob, bob-plugins sync) and enable the athena routine. The follow-up runs the live exit test, aggregate-only, and posts ✅ |
| 5 | `enforcement` | XL | dispatch, rails | **Loop epic 3.** In sase-core: approved launch (`launch: auto`, named so it isn't confused with `%auto`), tick admission, the `return` role, and `close.require_evidence`. Plus review only after host completion, the Agent Card, and redo generations, and **one** explicit handoff of launch authority from the bridge to core. *Exit:* a close without a return is refused; a finalizer failure never shows `review` |
| 6 | `rollout-3` | S | enforcement, rollout-2 | Same shape as rollout-2 |
| 7 | `real-mix` | XL | enforcement | **Loop epic 4:** `#agent_plan` (land closes only phase parents, so a small core change or a bridge-side close is needed), `#agent_research` → report → `#ref`, Delegate, the Agents dash, and opt-in for each private area. *Exit:* the majority delegation mix works with no leak to public stores |
| 8 | `rollout-4` | S | real-mix, rollout-3 | Same shape |
| 9 | `delight` | XL | real-mix | **Loop epic 5 (optional, D5):** answer gates from the Agent Card, status-bar counts, and goal binding only if it exists by then (today goals can only be cited; `sase goal` has no bind verb, verified). The planner may narrow the scope and must list what it declined |
| 10 | `rollout-5` | S | delight, rollout-4 | Same shape; omitted if D5 = skip |

Ten phases is at or above `bead.big_epic_phase_threshold` (5), so the land agent runs on
`@xlarge`. Its only job is the closing report.

### Rules every phase inherits (put them in the umbrella plan body)

1. **Public by default.** No live vault text in prompts, plans, notes, gate text, or
   reports. Live probes print aggregates only, and tests and examples use fixture
   vaults.
2. **Stay +sase.** Every worker is a sase-project agent and reaches other repos through
   `sase repo open`. Never launch or route a +dev agent while `beads-1` is open.
3. **No questions, no assigned work.** Under every autonomy profile, questions wait for
   Bryan, so planners use plan decisions with defaults instead. Bryan is involved only
   through gates (this is the `beads-i` rule, which should become global memory through
   `/sase_memory_write`). Outward and global steps are batched into the epic's single
   rollout gate. Omit `gate_timeout_seconds` so gates wait, and make refusal paths exit
   0 with JSON (the v2 plan's `beads-f` workaround) until rails lands.
4. **Re-verify before planning.** Read the previous child epic's land note and live
   state. `plan:` refs resolve across projects from sase (machine-local plan store,
   verified), but **dev `research:` refs do not** (`status missing`, verified). Open
   `bbugyi200/dev--research` with `sase repo open`, or rely on the umbrella plan's own
   self-contained brief.
5. **Scope fences and the Rust boundary.** Each epic's fence is in the table above.
   Shared behavior goes in `sase-core` (`decisions:rust-core-required`).
6. **Evidence-scaled scope.** If the previous epic's real usage is thin, build
   invariants and contracts first and defer UX tuned to usage.

### What Bryan sees: making it intuitive and beautiful

- **One node to watch.** The Agents tab shows one epic clan, `sase-U`, as phase rows
  plus its land. The clan summary (`sase_clan_summary_epic`) lists PHASES with size chips
  and CHILD EPICS. IDs read as a lineage: `sase-U` (umbrella) → `.2` (dispatch phase) →
  `.2.1` (its child epic) → `.2.1.3` (a coding phase). This answers the earlier
  complaint: *"I have no agent node to track this work anymore."*
- **Titles that match the roadmap.** Use "Epic 2 · #agent dispatch" and the like, so
  the TUI, the public bead page, and the research all use the same words.
- **One Obsidian chip (optional, dogfoods epic 1).** One `sase bob bind` puts a single
  named chip for the umbrella on the `^bob` task line. Use one bind rather than one per
  phase, which would churn the chip.
- **Few, ordered asks.** The umbrella approval, one rename push, and one rollout gate per
  epic arrive in order and can be answered on Telegram. Anything else that pings him is
  a failure, and failures always arrive as native alerts.

### Front-loaded decisions (the umbrella's only design review)

| id | Options (default first) | Why it is Bryan's call |
| --- | --- | --- |
| D1 `child_plans` | `auto` · `review` | `review` means `autonomy.roles.epic_phase: tale` for **all** sase epics |
| D2 `rails` | `yes` · `no` | Adds one XL phase. Without it, a reboot or a gate bug can stall the run for weeks |
| D3 `rename` | `phase` · `drop` | `drop` keeps `beads-N` dev bead names forever, including in vault links once dispatch runs on dev tasks |
| D4 `dev_dispatch` | `after_rename` · `never` | After `beads-1`, dev's stores are public, so dispatched dev-task snapshots become public |
| D5 `delight` | `build` · `skip` | Epic 5 is optional in the roadmap. Bryan asked for "all" the epics |

## Requirement adjustments

1. **Not every phase is xlarge.** XL means `#plan` plus `@xlarge` (verified:
   `src/sase/bead/work_prompt.py:104-106`). That suits the five build phases. It would
   be wasteful for the rename, whose plan is already approved, and wrong for the gate
   phases. Those get M and S.
2. **A rails phase is added** (D2), because reliability is a stated priority and the
   run spans weeks.
3. **The rename stays, hop 3 goes.** Executing the approved v2 plan without its hop 3
   departs from what Bryan approved. Approving the umbrella authorizes that change.
4. **Rollout is split from building.** "Complete while I'm away" honestly means *built,
   landed, and fixture-proven*. Going live waits for one click per epic, because global
   installs are human-only.
5. **Public-by-default rules apply from day one**, not after `beads-1` lands.
6. **Epic 5 is a decision (D5)**, not an assumption.

## Open items and unverified claims

- **A per-phase wait on a foreign bead.** Cross-project resolution is verified, but
  `sase bead work --wait` applies to *every* phase. It is unverified whether a
  cross-store edge (`sase bead dep add <U>.3 beads-1`) renders as `%w(bead=beads-1)` in
  the generated prompt; the schedule is built in sase-core's
  `bead_build_epic_work_plan_from_issues`. The planner should test this with
  `sase bead work <plan> --dry-run`. If it doesn't render, use the monitor fallback in
  the dev-rename row.
- **Reboot behavior** is inferred from code and docs, not reproduced. The rails phase
  must reproduce it before fixing anything.
- **Capacity.** 130 sase plans are in progress, so the umbrella competes for runner
  slots. That costs time, not correctness.
- **The vault's `^bob` text** (subtask 3 still describes the lander relay) is Bryan's to
  edit. Agents only bind.

## Recommended solution

1. **Now:** run [Step 0](#step-0-retire-the-watcher-now) to retire the watcher and close
   `sase-1ys` as superseded.
2. **The planner proposes one sase epic**, *"Bob → SASE agent loop · epics 2–5"*, with
   the ten phases above, the six inherited rules, and decisions D1–D5 (defaults
   `auto`, `yes`, `phase`, `after_rename`, `build`). The body includes a self-contained
   brief of the dev2 roadmap, so phase workers don't depend on dev research refs. It
   cites `decisions:gates-never-block`, `decisions:single-turn-agents`,
   `decisions:global-install-is-human-only`, `decisions:rust-core-required`, and
   `decisions:size-alias-effort-ladder`.
3. **Bryan approves once.** Rails, dispatch, and the rename start in parallel. After
   that, Bryan sees only the rename push gate, one rollout gate per epic, native
   failure alerts, and a closing report.

Frontmatter skeleton for the planner (descriptions abbreviated):

```yaml
---
tier: epic
title: "Bob → SASE agent loop · epics 2–5"
goal: "#agent on a Bob task reliably becomes a named, evidence-returning agent, end to end"
phases:
  - {id: rails,       title: "Rails · sase fixes for long unattended runs", depends_on: [],                         size: xlarge}
  - {id: dispatch,    title: "Epic 2 · #agent dispatch loop",               depends_on: [],                         size: xlarge}
  - {id: dev-rename,  title: "dev store beads-N → dev-N (v2, no hop 3)",    depends_on: [],                         size: medium}
  - {id: rollout-2,   title: "Rollout gate · epic 2",                       depends_on: [dispatch],                 size: small}
  - {id: enforcement, title: "Epic 3 · enforcement and approved launch",    depends_on: [dispatch, rails],          size: xlarge}
  - {id: rollout-3,   title: "Rollout gate · epic 3",                       depends_on: [enforcement, rollout-2],   size: small}
  - {id: real-mix,    title: "Epic 4 · Bryan's real delegation mix",        depends_on: [enforcement],              size: xlarge}
  - {id: rollout-4,   title: "Rollout gate · epic 4",                       depends_on: [real-mix, rollout-3],      size: small}
  - {id: delight,     title: "Epic 5 · delight (optional)",                 depends_on: [real-mix],                 size: xlarge}
  - {id: rollout-5,   title: "Rollout gate · epic 5",                       depends_on: [delight, rollout-4],       size: small}
---
```

## Sources and method

- **Context agents and artifacts:** the transcripts of agents `1n1`, `1n1.f1.f0`, and
  `1n1.f1.f0.f0` (`sase chat show`); `plan:202612/dev_beads_lineage_rename_v2.md`;
  `plan:202612/bob_handoff_chain_dev.md`; and, through `sase repo open
  gh:bbugyi200/dev--research`, `202612/dev2_successor_epics/dev2_successor_epics.md`,
  `202612/bob_sase_agent_loop/bob_sase_agent_loop__final.md` (verdict and phasing), and
  `202612/sase_bob_agent_tag_autodispatch.md`. I did not open any other report from this
  swarm.
- **Live state:** the watcher unit, script, log, and state files; `systemctl --user
  status`; `sase bead list` (dev), `sase bead read beads-1` and `sase-1ys`; `sase agent
  list -a -j`; `sase project list`; the bead-store `config.json` of each project;
  `gh repo view` for sidecar visibility; `cronctl list`; `sase axe routine list`;
  `sase artifact show` for plan and research ref resolution; and a live call to
  `closed_bead_ids_for_waits` from a sase context.
- **sase source and docs (master `8bfc0c863d`):** `docs/reference/work-units/bead-work.md`
  (child epics, phase sizes, upward cascade, retries);
  `docs/reference/config/agents-and-runners.md` and `src/sase/autonomy/roles.py`
  (autonomy); `docs/reference/macros/directive-launch.md` and
  `src/sase/bead/wait_status.py` (bead waits);
  `docs/reference/work-units/bead-lifecycles.md` (stranded beads);
  `src/sase/scripts/_chop_wait_checks_run.py` and
  `docs/reference/automation/{scheduler-default-routines,monitor-operations}.md`
  (dead waiters, monitors after reboot); `docs/reference/agents/hood-sync.md`
  (publication); `docs/reference/work-units/{plan-format,goals}.md`; and the decisions
  roster.
- **Figures:** authored for this report, rendered with Mermaid CLI 12.0.0 under the
  PDF-mirroring config, and inspected visually. `.mmd`, `.svg`, and `.png` files are in
  `bob_loop_epics_in_sase__cld_assets/`.
