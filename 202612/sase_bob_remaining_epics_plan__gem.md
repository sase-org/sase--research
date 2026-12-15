# Planning the Remaining Bob → SASE Epics in `+sase`: Critique, Live Delta, and Recommended Meta-Epic Architecture

> **Research question:** Should the remaining Bob → SASE agent-loop epics move from
> `+dev` to `+sase` and be orchestrated as one outer `+sase` epic whose `xlarge` phases
> each plan and land one successor epic (starting by cleaning up the custom `beads-1`
> watcher from agent `1n1.f1.f0.f0`)? Critique the plan, call out justified requirement
> adjustments, lead the design so the feature is intuitive, reliable, and beautiful, and
> end with a recommended solution.
>
> *Independent researcher report (`research.60.gem`), 2026-12-15 ~14:45 EST. Everything
> labeled **proposed** does not exist yet.*

## Executive verdict

- **Move the remaining work from `+dev` to `+sase`: YES (strong upgrade).** Three of the
  four remaining loop epics directly modify `sase-core` + `sase`, where `+sase` already
  has `sase-core` (`auto_clone: true`) and `chezmoi` natively linked, clean `sase_core_rs`
  builds, clean `sase-*` bead IDs, and zero interference with `dev`'s in-flight `beads-1`
  public-repo purge.
- **Orchestrate with one outer `+sase` epic using `xlarge` phases: YES — ONLY IF you add
  explicit human pacing controls.** SASE's nested-epic machinery (`phase_requires_plan`
  for `xlarge`, automatic `parent_bead` stamping, `sase-core`'s
  `close_one_and_delegated_parent`, and lean detached `WAITING` scopes) **works natively
  today** and is far cleaner than both the custom `sase-1n1-beads1-watch.service` bash
  watcher and the fragile `/sase_handoff` chain in `plan:202612/bob_handoff_chain_dev.md`.
  **However, running it naively against today's host config hits a dangerous trap:**
  `autonomy.roles.epic_phase` is currently **`standard` (`epics ✓`)**, which would
  auto-approve and auto-launch every nested epic back-to-back with default `decisions:` —
  skipping human plan review, global install gates
  (`decisions:global-install-is-human-only`), and the live ~30-dispatch pilot before
  Epic 3.
- **Adjust the phase list from "4 blind `xlarge` phases + research" to "1 `medium` prep
  phase + 3 gate-paced `xlarge` epics (Dispatch, Enforcement, Real Mix), with Epic 5
  (Delight) deferred by default."** This swarm *is* the research; cleaning up the watcher
  is `medium` work, not `xlarge`; and Epic 5 depends on SASE goal bind-at-spawn (which
  does not exist yet) and should wait until Epics 2–4 are loved.
- **Critical live delta:** `dev2_successor_epics.md` is already ~10 hours stale on four
  material facts verified live today: **Epic 1 (`beads-2`) is closed and live on
  `athena`** (`sase bob doctor`: 0 errors, 8 real agent notes exist, 6 of which are stuck
  in `running` — proving Epic 2's harvest routine is immediately useful);
  **`bobs-org/bob-sase` is already renamed to `bobs-org/sase-bob`** (`bf9585d`); **`%a`
  is retired and replaced by `%o:agent`** (`bob-cli` grammar 50, `485f2589`); and
  `sase-bob/src/bob_sase/scan.py` already implements `routes > sase_project > stem > alias`
  routing precedence.

## 1. Live ground truth (2026-12-15, verified)

Before the planner authors the outer epic, it must work from today's verified state rather
than the morning snapshot in `dev2_successor_epics.md`:

| Area | Verified live state (2026-12-15 14:35 EST) | Impact on the outer epic |
| --- | --- | --- |
| **Epic 1 (`beads-2`)** | **CLOSED** (`10:33 EST`, `plan:202612/beads2_landing_fixes.md`). Installed live on `athena`: `bob 0.9.1+34.g36c7ed8`, `sase-bob 0.1.0`, `sase bob doctor` passes with **0 errors, 0 warnings**; fixtures already re-recorded against real `bob` JSON. | Gate A's biggest risk (guessed JSON) is already closed. No need to re-verify Epic 1's wire contract from scratch. |
| **Live vault notes** | `bob agents list -f json` shows **8 agent notes**: `j4` (`apollo`/`bob-cli`) succeeded with `state: review`, `evidence: 5`; **6 finished `1n0*`/`1n1*`/`1mz*` notes on `^bob` are stuck in `state: running`**; `1mx--code` is `unknown`. | Live proof that manual binds without a periodic `sase bob refresh` routine go stale — Epic 2's `athena` routine fixes existing Epic 1 notes on day one. |
| **`sase-bob` rename** | `bobs-org/bob-sase` already renamed to **`bobs-org/sase-bob`** (`bf9585d`), registered as `+sase-bob`. Internal Python package (`bob_sase`) and `sase.yml` key (`bob_sase:`) kept; **`beads-h`** tracks `apollo`/Mac rename follow-through. | Do not waste an epic renaming internal `bob_sase` modules; fold `beads-h` into `dispatch` rollout. |
| **Capture directive** | `bob-cli` commit `485f2589` (`bob-cli-yz`, grammar 50) **retired `%a`** and replaced `%o`/`%a` with **`%o:<tag>`** (`%o:agent` writes `#agent`). | All Epic 2–4 docs, tests, and settle-window rules must reference `%o:agent`, never `%a`. |
| **Routing precedence** | `sase-bob/src/bob_sase/scan.py` already enforces `bob_sase.routes` > `sase_project:` > note stem > `project_name_aliases`. Multi-alias ties still take first match instead of refusing. | `dev.md` stem-vs-alias conflict is already resolved in code; Epic 2 only needs an ambiguity check across multiple matching aliases. |
| **`beads-1` & watcher** | `beads-1` is `IN_PROGRESS` (`1.1` closed; `1.2` & `1.3` in progress). **`sase-1n1-beads1-watch.service`** (PID 351825, `~/sase-watch/beads1-v2-handoff/watch.sh`) is active and **armed to launch `dev_beads_lineage_rename_v2.md` AND THEN Hop 3 (a duplicate Epic 2 planner in `+dev`)** via `next_v2.txt`. | Phase 1 must both tear down the systemd watcher **and** defuse Hop 3 on `sase-1ys` so a later rename never spawns a competing `+dev` Epic 2 planner. |
| **`sase` autonomy** | `sase autonomy list` reports `epic_phase → standard`, `epic_land → standard`. Verified in `sase-core/crates/sase_core/src/autonomy/evaluate.rs` and `src/sase/main/plan_propose_handler.py:264-265`: nested epics auto-approve and accept default `decisions:` automatically. | **Top orchestration trap** — must be resolved before launching an outer epic with `xlarge` phases. |
| **`sase-1yu` in flight** | `sase-1yu` (Expected-commit policy, phases 1–2 closed, 3–9 in progress) adds `expect_commit` opt-out (`sase-1yu.7/.8`) and loud no-commit settling for non-committing phases. | Non-committing host-cleanup phases (`prep`) and external-only phases must account for `expect_commit: false` (or the reserved no-commit reason var). |
| **Relevant `dev` tasks** | 16 `READY` beads (`beads-3`..`beads-i`). Directly relevant: **`beads-c`** (durable run facts / aged-out runs), **`beads-d`** (`bob-plugins` 12 ENOENT unit tests in external checkouts), **`beads-e`** (`install-dev` drops non-PyPI plugins like `sase-bob`), **`beads-f`** (gate-kill / `branches.failed` bug), **`beads-g`** (remaining agent-link title leaks), **`beads-h`** (`apollo`/Mac `sase-bob` rename), **`beads-7`/`beads-8`** (decision records), **`beads-i`** (never assign Bryan prose work — gates only). | Absorb `beads-d` and `beads-e` early in `prep`; fold `beads-c`, `beads-g`, `beads-h`, `beads-7`/`8` into `dispatch`; leave `beads-f`/`beads-i` as independent tasks. |

## 2. Critique of the proposed plan

### 2.1 Moving from `+dev` to `+sase`: clear win, two caveats

Moving the remaining Bob → SASE epics into `+sase` is the right call for three concrete
reasons:

1. **Code gravity.** While Epic 2 (`dispatch`) stays strictly outside `sase`/`sase-core`,
   **Epics 3, 4, and 5 all modify `sase-core` and `sase` directly** (`launch: auto`,
   `return` field role, `close.require_evidence`, delegated-`Task`-parent close in
   `close_remove.rs`, and goal bind-at-spawn). In `+sase`, `sase-core` (`auto_clone: true`)
   and `chezmoi` are already natively linked (`SASE_SIBLING_REPOS_JSON`), eliminating the
   stale `sase_core_rs` wheel failure (`beads-6`) that broke `+dev`-opened `sase`
   checkouts.
2. **Operational isolation from `dev`.** `+sase` has zero collision with `beads-1`'s
   busy-`+dev` preflight checks, avoids the broken `dev--attachments` `sase validate`
   failure (`beads-1` note #1), and mints clean `sase-*` bead IDs alongside `sase-1ys`.
3. **Single source of truth for SASE feature flags.** Under `sase_flags.md`, feature flags
   (`bead.auto_launch.enabled` in Epic 3) are strictly a `sase`-project concern.

**Two caveats the plan must enforce:**

- **Public store hygiene.** `sase--beads`, `sase--plans`, and `sase--research` are public
  repositories. Never paste live personal vault tasks or screenshots into any plan, bead,
  or report — use sanitized fixtures everywhere.
- **Gate C still protects `dev.md` routing.** Moving the *implementation epics* to `+sase`
  does not rename `dev--beads`. Until `beads-1` closes and `sase-1ys` completes the
  `beads` → `dev` prefix migration, **`dev` must stay out of `bob_sase.public_ok`** so
  Epic 2 never mints `beads-N` agent-note filenames for `dev.md` tasks that a later
  rename would orphan.

### 2.2 One outer epic with sequential `xlarge` phases: mechanically native, strategically dangerous if unpaced

SASE's nested-epic engine **natively supports** an outer epic whose `xlarge` phases each
spawn a child epic — verified across four files:

- `src/sase/bead/work_prompt.py`: `phase_requires_plan(PhaseSize.XLARGE)` appends `#plan`
  and routes `%model:@xlarge`; dependent phases wait on both
  `%w(<prev_agent>, for_epic=false)` and `%w(bead=<prev_bead>)`.
- `src/sase/main/_plan_propose_archive.py:69-85`: proposing an `epic` while working an
  active phase bead automatically stamps `parent_bead: <phase_id>`.
- `sase-core/crates/sase_core/src/bead/mutation/close_remove.rs:611-650`:
  `close_one_and_delegated_parent` automatically closes the parent `Phase` bead
  (`close_reason = "delegated work landed"`) when its child `Plan` epic closes, unblocking
  the next outer phase's `%w(bead=...)` wait.
- `src/sase/axe/run_agent_lean_wait.py` + `src/sase/agent/launch_spawn.py`: waiting phases
  run as ~15 MB detached `sase-agent-*` systemd scopes with `deferred_workspace=True`,
  holding **zero** workspaces and surviving `sase.service` and TUI restarts. (A full host
  reboot kills OS wait scopes, but `sase bead work <outer-epic>` idempotently recovers
  only non-closed phases.)

Real-world precedent already runs in production (`bob-cli-yz` → `bob-cli-yz.2` →
`bob-cli-yz.2.1` → `bob-cli-yz.2.1.2`; `sase-1x4` → `sase-1x4.11`). Compared to the
385-line custom `watch.sh` systemd unit and `bob_handoff_chain_dev.md`'s `/sase_handoff`
chain, a native outer epic gives full Agents-tab clan visibility, zero bash polling, and
zero session-attach races.

**However, a naive "four `xlarge` phases in one outer epic" plan has five serious traps:**

1. **Trap 1 — Auto-approval freight train (`autonomy.roles.epic_phase = standard`).**
   Verified in `sase-core/crates/sase_core/src/autonomy/evaluate.rs` and
   `src/sase/main/plan_propose_handler.py:256-265`: under `standard`, every child epic
   proposed by an `xlarge` phase **auto-approves and auto-launches immediately**, silently
   accepting every `decisions:` default. Furthermore, `ValidatedPlanPhase`
   (`src/sase/sdd/plan_validate.py:55-64`) has **no per-phase autonomy field**, and
   `sase plan propose` has no `--ask` flag. Without changing autonomy or adding explicit
   gates, Epics 2 → 3 → 4 → 5 will execute back-to-back with zero human plan review and
   zero chance to steer design choices.
2. **Trap 2 — Git-land ≠ live-deployed (`decisions:global-install-is-human-only`).** Every
   epic modifies packages requiring human-gated installation (`bob` binary release,
   `just install-dev --with sase-bob`, `bob plugins sync`, `chezmoi apply`,
   `sase service restart`, plus `sase-core-revision.txt` pin ratchets in Epics 3–4 per
   `decisions:rust-core-required`). More importantly, `bob_sase_agent_loop__final.md`
   explicitly warns that **review capacity, not launch speed, is the binding constraint**
   and requires a real-world pilot (~30 dispatches) after Epic 2 before building Epic 3 or
   tuning caps. Chaining Epic 3 immediately upon Epic 2's git commit collapses build-time
   and pilot-time together.
3. **Trap 3 — Unconditional commitment to optional Epic 5 (Delight).** Both upstream
   reports classify Epic 5 (mobile-gateway card actions, status-bar counts, goal
   bind-at-spawn) as **optional** ("stop after any epic that is already loved"). Today
   SASE does not even implement goal bind-at-spawn (`decisions:goals-host-binds` governs
   the invariant, not Bob spawn binding). Baking Epic 5 into the outer epic either builds
   speculative machinery ahead of need (`decisions:corpus-before-mechanism`) or forces
   `sase bead close --force --resolution canceled` just to finish the outer epic.
4. **Trap 4 — Sizing mismatch on non-epic phases.** Forcing watcher cleanup or prep into
   `size: xlarge` triggers `#plan` and a nested planning cycle for a 10-minute teardown
   and hygiene task. `sase_sizes.md` reserves `xlarge` exclusively for phases expected to
   author a child epic.
5. **Trap 5 — Watcher cleanup without Hop 3 defusal.** Simply deleting
   `sase-1n1-beads1-watch.service` stops the automatic trigger for `sase-1ys` (`beads` →
   `dev` rename), while leaving `plan:202612/dev_beads_lineage_rename_v2.md` still
   instructing its final vehicle to execute Hop 3 (launching a `+dev` Epic 2 planner!).
   Both must be handled cleanly in Phase 1.

### 2.3 Comparing orchestration approaches

| Approach | Respects "gates only, no prose TODOs" (`beads-i`)? | Human plan review & live pilot between epics? | Avoids speculative Epic 5? | Verdict |
| --- | --- | --- | --- | --- |
| **A. Naive 4-XL outer epic (`standard` autonomy)** | Yes | **No** — freight-trains Epics 2→5 with default decisions | **No** | Reject |
| **B. Strictly one epic at a time (no outer epic)** | **No** — Bryan must remember and manually launch Epics 3 & 4 | Yes | Yes | Works, but breaks Bryan's stated hands-off workflow |
| **C. Gate-paced `+sase` outer epic (`prep [M]` + 3 `xlarge` epics + `tale` phase autonomy + deploy/pilot gates; Epic 5 deferred)** | **Yes** — every transition arrives as a native SASE gate | **Yes** — `EpicApproval` + `/sase_gate` deploy + `/sase_questions` pilot check | **Yes** — Epic 5 offered only as an optional `.land` `/sase_run` gate | **Recommended** |

## 3. Explicit requirement adjustments

| # | Original prompt / prior doc | Recommended adjustment | Justification |
| --- | --- | --- | --- |
| **A1** | "remaining (four?) epics … each phase `size: xlarge`" | **3 core `xlarge` phases** (`dispatch`, `enforcement`, `real-mix`) + **1 `medium` prep phase** (`prep`); **defer Epic 5 (`delight`)** behind a `decisions:` toggle (default: `defer`). | `prep` is direct cleanup/hygiene (`sase_sizes.md`); Epic 5 is optional and blocked on unbuilt SASE goal bind-at-spawn (`decisions:corpus-before-mechanism`). |
| **A2** | "starting with cleaning up the watcher … and then doing some research" | **Skip a separate `research` phase in the outer epic.** | This 5-researcher swarm *is* that research; all 12 Epic 2 seams and Epic 3–4 core hooks are already code-verified. Each `xlarge` planner verifies live repo HEAD before authoring its child epic. |
| **A3** | *(implicit)* Outer epic launches under default `autonomy.roles.epic_phase: standard` | **Gate-pace nested epics:** add an outer-epic `decisions:` choice defaulting to `autonomy.roles.epic_phase: tale` (native `EpicApproval` for every child epic), plus a `/sase_gate` deploy step at each epic's close and a `/sase_questions` pilot check at the start of `enforcement` and `real-mix`. | Prevents auto-runaway across unpiloted epics while honoring `decisions:global-install-is-human-only` and `beads-i` (only gates involve Bryan). |
| **A4** | Clean up the `1n1.f1` watcher | **Teardown + defuse Hop 3 + decouple `sase-1ys`.** Check `beads-1` didn't just launch a rename; stop/disable/remove `sase-1n1-beads1-watch.service` & `~/sase-watch/beads1-v2-handoff/`; record a note on `sase-1ys` canceling Hop 3 so a later rename never launches a `+dev` Epic 2 planner; keep `dev` out of `bob_sase.public_ok` until `sase-1ys` lands. | Eliminates duplicate-planner race and keeps `beads-1` running natively in SASE without custom bash supervision. |
| **A5** | `dev2_successor_epics.md` Gate A / `%a` / `bob-sase` assumptions | **Re-baseline to 2026-12-15 live state:** Epic 1 is live, repo is `sase-bob`, directive is `%o:agent` (grammar 50), routing precedence is shipped. Pull **`beads-d`** (`bob-plugins` ENOENT) and **`beads-e`** (`install-dev` dropping `sase-bob`) into `prep`, and **`beads-c`** (durable run facts / >50 aged-out runs), **`beads-g`** (title leaks), and **`beads-h`** (`apollo`/Mac rename) into `dispatch`. | Prevents `+sase` workers from hitting known external-checkout test failures and avoids reinstalling `sase` without `sase-bob`. |
| **A6** | *(new SASE interaction)* `sase-1yu` Expected-commit policy | Mark non-committing / external-only outer phases with `expect_commit: false` (once `sase-1yu.7/.8` land) or set the reserved no-commit var. | Prevents false no-commit alerts on `prep` or `xlarge` planning phases that commit nothing to the `sase` primary repo. |

## 4. Product & system design: intuitive, reliable, and beautiful

The feature's job is **closing the delegation loop** — *from one quiet gesture on a Bob
task to a named agent, host-attested evidence, and a <20-second review on any synced
device* — without turning Obsidian into a second backlog or letting agents touch the
vault.

![Repo ownership and epic layering across bob-plugins, bob-cli, sase-bob, and sase-core](sase_bob_remaining_epics_plan__gem_assets/loop_architecture.png)

*Figure 1. Ownership stays strictly separated across four repos: `bob-plugins` displays
cached agent notes only, `bob-cli` owns every vault write, `sase-bob` orchestrates intake
and harvest on `athena`, and `sase-core` + `sase` enforce approved launch, return
evidence, and delegated task close. Solid boxes are live today (Epic 1); dashed boxes are
proposed in Epics 2–4. (Mermaid CLI 12.0.0, PDF-mirroring config; 809.2 × 924 px, fit
80.7%. Source: `sase_bob_remaining_epics_plan__gem_assets/loop_architecture.mmd`.)*

### 4.1 Intuitive: one gesture, zero mystery

- **One grammar-50 input gesture:** type `#agent` on any open task (`[ ]`, `[*]`, `[/]`),
  or capture with **`%o:agent`** (`bob-cli` grammar 50). Later in Epic 4, modes stay
  explicitly spelled (`#agent_plan`, `#agent_research`) or previewed through the Task
  Card **Delegate** popover (showing resolved project + store visibility `→ bob-cli 🌐`
  vs `→ body 🔒` *before* writing the tag).
- **Immediate, quiet feedback:** within ~2 minutes (two-tick ≥60 s settle), the tag
  disappears and becomes `[[agents/2026/<bead-id>|🤖 <bead-id>]]`, the lane rises to
  `[/]`, and one Work Log pickup bullet lands. Every later state transition writes only
  to `agents/<YYYY>/<bead-id>.md` — **zero further task-line churn, zero sync conflicts**.
- **Actionable inline refusals:** ineligible or misrouted tasks never fail silently; they
  render a managed child row (`⚠️ AGENT: <reason> · <exact fix>`) via a parameterized
  warning helper (`bob agents refuse --task … [--clear]`) that vanishes automatically
  once fixed.
- **Immediate Day-1 win for Epic 1:** the `athena` bridge routine in Epic 2 also
  refreshes `origin: bind` manual notes, immediately clearing the 6 stuck `running` chips
  currently sitting on `[[sase#^bob]]`.

### 4.2 Reliable: crash-safe boundaries and honest enforcement

1. **Epic 2 (`dispatch` — `bob-cli`, `sase-bob`, `bob-plugins`, `chezmoi` only):**
   - **Adopt-on-bind (Seam 1):** extend `bob agents bind` with `--state claimed --origin
     dispatch --bead-url --store`; when a worker rebinds a `claimed` note whose `run` is
     empty and `agent` matches, `bind` adopts the note in place (no `-2` suffix, no second
     Work Log line).
   - **Scoped `agents.writer` pin (Seam 2):** enforce host pin only on `--origin dispatch`,
     `refuse`, and routine writes (keeping manual `#bob` binds working on `apollo` and
     Mac); factor one shared `check_writer` helper.
   - **Crash-safe 3-step pickup (`draft → claim → launch`):** create `task(bob)` bead
     (`agent_creatable: false`, `min_plus_ones: 0`) via SASE's Python API keyed by unique
     `external_ref = bob:req:<digest12>` (seeded with canonical path + digest); claim via
     digest-guarded `bob agents bind` (exit 3 retries next tick); launch directly from
     `open` via `submit_task_launch_for_project` (avoiding `TaskTriage` races; degrade to
     `ready` only after 24 h hold or 2 failed launches).
   - **Caps & backpressure:** 12 dispatches/day (durable across restarts), 5/tick burst
     breaker → one human gate, hold intake at 8 unreviewed returns. Kill switch stops
     *new* intake only; harvest and reconciliation keep draining accepted work.
   - **Durable harvest (solves Seam 11 + `beads-c` together):** do not rely solely on
     `sase agent list -j -a` (which truncates at 50 finished agents). Harvest from
     durable agent/bead/host completion records with true start/end instants, host-attested
     artifacts, and best-effort host-outcome checks (`needs_you` for open gates, `failed`
     for errors). Reconcile closed tasks from the claim inventory (`requests --task`
     reports closed lanes): closed before launch → cancel bead; closed mid-run → one stop
     gate, never silent kill.
   - **Restored-tag immunity:** claimed-digest dedupe ensures undo/restore/sync ghosts
     show a calm chip instead of respawning.
2. **Epic 3 (`enforcement` — `sase-core`, `sase`, `sase-bob`, `bob-cli`, `bob-plugins`):**
   - **Generic `launch: auto` (called "approved launch" in docs, never `%auto`):**
     human-only per-bead field in `sase-core` with `launch_approval {by, via, at}`
     provenance (`sase bead create/update --launch auto|triage`, refused inside agents).
     Honored by `bead_task_triage` through runner slots + three new predicates: beta flag
     `bead.auto_launch.enabled` (created via `sase flag new` per `sase_flags.md`),
     **all dependencies closed** (fixing the missing check for every launch surface), and
     daily per-project cap. Degrades to an ordinary `TaskTriage` gate after 24 h hold or
     2 failed launches. **Single atomic authority migration** moves launching from the
     bridge to `sase-core` so both never launch the same request.
   - **Return contract + host-completion gating:** add `return` field role (`outcome`,
     `summary`, `verify`, optional `reqs`) and `close.require_evidence: true` (≥1
     attachment, artifact ref, or `SASE_BEAD=` commit; or `--no-evidence "<reason>"` →
     amber `review_thin`) in `sase-core`. **Crucial SASE detail:** because agents close
     assigned beads through `/sase_final` finalizers *after* the turn ends
     (`decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`),
     return-field validation **must run before `/sase_final` accepts a `bead_action:
     "close"` manifest** (giving a teaching error while the agent is still alive) AND be
     re-enforced in `sase-core` on close. `state: review` publishes **only** after host
     finalization succeeds; finalizer failure renders `✕ failed · needs attention`.
3. **Epic 4 (`real-mix` — `sase-core`, `sase`, `sase-bob`, `bob-cli`, `bob-plugins`, `chezmoi`):**
   - **`#agent_plan`:** `sase-core`'s `close_one_and_delegated_parent` (`close_remove.rs:623`)
     currently auto-closes only `Phase` parents, never `Task` parents. Extend it cleanly
     so an approved child epic landing closes its parent `task(bob)` bead with return
     summary; chip tracks `? plan ready` → `● epic · k/n` → `✓ review`.
   - **`#agent_research`:** dispatch a research swarm, track **only the lead** (never
     fan-out members), harvest the consolidated report into the agent note, and link cleanly
     with the existing `research-highlights` → `#ref` flow.
   - **Private life-area opt-in (`dispatch_ok`):** add a `dispatch_ok` allowlist distinct
     from `public_ok` so private stores (`body`, `cash`, `job`, `love`) opt in explicitly
     one area at a time instead of turning on automatically.

### 4.3 Beautiful: calm typography, honest separation, <20-second review

Review speed is the product. The **Agent Card** (Epic 3, `bob-plugins`, hover or `⌘↵` on
the agent link — matching the existing Mail Close Card `062-mail-close-card-modal.js`
muscle memory) is the visual centerpiece:

- **Zero polling, zero layout jitter:** reads cached frontmatter + managed note body +
  locally imported offline evidence thumbnails (`img/agents/<bead-id>/`, size-capped so
  private bead attachments render offline on Mac and mobile).
- **Monochrome-first, shape + words:** inherits Bob's existing chip grammar (`142m`,
  `docs/agent-chips.md`) — stroke glyph, state word always present, color only as tint,
  zero animations, full reduced-motion and forced-colors fidelity.
- **Visual hierarchy built for 20-second decisions:**
  1. *Header:* bead ID on left, state pill on right (`✓ ready for review`, `? asks you`,
     `● 12m`, `◌ held · cap 12/12`, `✕ failed`).
  2. *Context strip:* task title + `model · host · duration · project 🔒/🌐`.
  3. *Outcome + Verify callout:* concise summary (≤160 chars) + single scannable `Verify:`
     line (≤240 chars).
  4. *Claims vs. Host-Attested Facts (the trust boundary):* visually separate soft-styled
     **Agent's claims** (numbered requirements, never ticked in Bob) from crisp
     **Host-attested facts** (clickable offline image thumbnails, `SASE_BEAD` commit list
     with short SHAs, host-completion badge). Show an amber drift banner if the task was
     edited after pickup.
  5. *Keyboard-first `bob`-only action bar:* `↵ Accept [x]` · `r Redo with feedback`
     (inline prompt → stamped task note + re-tag → generation `N+1` bead linked
     `derives-from`) · `o Open note` · `b Bead page` · `d Drop [-]`.
- **Epic 4's Agents Dash** complements the card with a single quiet Dataview cockpit
  grouped into **Needs you** · **To review** · **In flight** — matching Bryan's daily walk
  without adding another checkbox status.

## 5. Recommended solution: outer `+sase` epic blueprint

For the planner agent in this swarm: author **one `tier: epic` plan in `+sase`** with
**four sequential phases** (one `medium` prep phase + three `xlarge` child-epic phases)
and **three frontmatter `decisions:`**.

### 5.1 Frontmatter `decisions:` to embed

1. **`nested_epic_approval`** (`tale_role` [default] | `pilot_gates_only` | `fully_auto`):
   - *Ask:* Should nested child epics pause at native `EpicApproval` gates (by setting
     `autonomy.roles.epic_phase: tale` in `chezmoi`)?
   - *Default:* `tale_role` — lets Bryan review each child epic plan and pick its
     `decisions:` while keeping `large` tale phases and `epic_land` auto-approved.
2. **`include_delight`** (`defer` [default] | `include`):
   - *Ask:* Should optional Loop Epic 5 (Delight: mobile-gateway card actions, status bar,
     goal bind-at-spawn) be included as a 5th `xlarge` phase instead of deferred?
   - *Default:* `defer` — waits until Epics 2–4 are loved and goal bind-at-spawn exists in
     SASE; outer `.land` offers a `/sase_run` gate if still wanted.
3. **`dev_dispatch_policy`** (`refuse_until_renamed` [default] | `allow_public_dev`):
   - *Ask:* Should `dev` stay refused for `#agent` dispatch until `sase-1ys` completes the
     `beads` → `dev` prefix rename?
   - *Default:* `refuse_until_renamed` — prevents minting `beads-N` agent notes that
     would be orphaned when `dev` renames.

### 5.2 Phase graph

| Order | Phase ID | Size | `depends_on` | Scope & exit condition |
| --- | --- | --- | --- | --- |
| 1 | `prep` | `medium` | `[]` | **(a) Watcher teardown & Hop 3 defusal:** verify `beads-1` did not just trigger a rename; stop/disable/remove `~/.config/systemd/user/sase-1n1-beads1-watch.service`, run `systemctl --user daemon-reload`, remove `~/sase-watch/beads1-v2-handoff/`; add an explicit note on `sase-1ys` canceling Hop 3 so `sase-1ys` performs rename-only after `beads-1` closes. **(b) Pacing config:** apply `autonomy.roles.epic_phase: tale` in `chezmoi` (under `tale_role` default). **(c) Unblock cross-repo CI/deploy:** fix `beads-d` (`bob-plugins` fixture ENOENT in external checkouts) and `beads-e` (`install-dev` preserving non-PyPI plugins like `sase-bob`), and run `sase bob refresh` + `sase bob doctor` baseline. |
| 2 | `dispatch` | `xlarge` | `[prep]` | **Loop Epic 2 — `#agent` dispatch loop** (`bob-cli`, `sase-bob`, `bob-plugins`, `chezmoi` only — zero `sase`/`sase-core`). Covers all 12 verified seams (adopt-on-bind, scoped `agents.writer` pin + shared `check_writer`, `bob agents refuse`, `task(bob)` Python creation, launch from `open`, caps 12/5/8, 2-tick uniform settle, claimed-digest dedupe, closed-task reconciliation, default-off routine enabled only on `athena`, durable run-fact harvest fixing `beads-c`, kill-switch rollback), plus `%o:agent` grammar-50 alignment, multi-alias ambiguity refusal, `beads-g` remaining title-strip cleanup, `beads-h` `apollo`/Mac `sase-bob` follow-through, `beads-7`/`beads-8` memory decisions, and crash-injection fixture tests. Child epic ends with a `/sase_gate` deploy checkpoint (`bob` build/release, `just install-dev --with sase-bob`, `bob plugins sync`, `chezmoi apply`, `sase service restart`). |
| 3 | `enforcement` | `xlarge` | `[dispatch]` | **Starts with a `/sase_questions` pilot-check** (confirm Epic 2 is deployed and piloted on real tasks; capture any cap/size tuning). Then authors & lands **Loop Epic 3 — Enforcement & Agent Card** (`sase-core`, `sase`, `sase-bob`, `bob-cli`, `bob-plugins`, `chezmoi`): `launch: auto` + provenance + `bead.auto_launch.enabled` beta flag (`sase flag new`) + deps-closed & daily-cap admission + single authority migration; `return` field role + `close.require_evidence` validated before `/sase_final` and on close; host-completion-gated `review`; redo generations (`derives-from`); and the **Agent Card** in `bob-plugins` with offline evidence thumbnails. Includes coordinated `sase-core-revision.txt` pin ratchet and `/sase_gate` deploy. |
| 4 | `real-mix` | `xlarge` | `[enforcement]` | **Starts with a `/sase_questions` check** (confirm Enforcement + Agent Card are live and confirm which private life areas opt into `dispatch_ok`). Authors & lands **Loop Epic 4 — Bryan's real delegation mix** (`sase-core`, `sase`, `sase-bob`, `bob-cli`, `bob-plugins`, `chezmoi`): `sase-core` delegated-`Task`-parent auto-close for `#agent_plan`, `#agent_research` lead-only harvest into `#ref`, Task Card **Delegate** UI (with 🔒/🌐 route preview), **Agents Dash** (*Needs you · To review · In flight*), and per-area `dispatch_ok` allowlist for `body`/`cash`/`job`/`love`. |
| *(Land)* | `.land` | *(auto)* | `[real-mix]` | Verifies the full end-to-end loop across all repos, checks `sase bob doctor` and live metrics, closes the outer epic, and (under `include_delight = defer`) optionally stages one `/sase_run` LaunchApproval gate for Loop Epic 5 (Delight) only if Bryan wants it. |

### 5.3 Concrete hygiene notes for the planner

- Cite governing decisions in the outer epic plan: `decisions:rust-core-required`,
  `decisions:plugin-commands`, `decisions:global-install-is-human-only`,
  `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`,
  `decisions:corpus-before-mechanism`, `decisions:goals-host-binds`, and
  `decisions:goal-ledger`.
- Quote any YAML frontmatter phase title containing `#` (recall `beads-2.2`'s truncated
  `"Reserve the"` title caused by an unquoted `#agent`).
- Note `~/bob/sase.md` (`^bob`, `^e2-bob-sase`) as a read-only reference only — agents
  never edit the vault; Bryan updates his own tracking links when ready.
- Expect zero commits in the `sase` primary repo during `dispatch` (and during `prep`'s
  systemd teardown if `beads-e` isn't touched); ensure phase instructions handle
  `sase-1yu`'s `expect_commit` rule cleanly.

## Sources and verification

- Prior agent transcripts: `sase chat show --agent 1n1.f1.f0.f0`, `1n1.f1`; governing
  handoff plan `plan:202612/bob_handoff_chain_dev.md` (audited `sase artifact read`).
- Upstream research (opened via `sase repo open gh:bbugyi200/dev--research`):
  `202612/dev2_successor_epics/dev2_successor_epics.md`,
  `202612/bob_sase_agent_loop/bob_sase_agent_loop__final.md`,
  `202612/beads1_watcher_failure_alerts.md`.
- Live beads (audited `sase bead read`): `sase-1ys`, `sase-1yu`, `beads-1`, `beads-2`,
  `beads-3`..`beads-i`, `bob-cli-yz`.
- Live host & repo verification: `systemctl --user status sase-1n1-beads1-watch.service`,
  `~/sase-watch/beads1-v2-handoff/{watch.sh,next_v2.txt,sase-1n1-beads1-watch.service}`,
  `sase autonomy list/show`, `sase project list -j`, `sase bob status`, `sase bob doctor`,
  `bob agents list -f json`, `bob agents bind/requests --help`.
- Source code verified across opened checkouts (`sase`, `sase-core`, `sase-bob`, `bob-cli`,
  `bob-plugins`, `chezmoi`): `src/sase/bead/work_prompt.py`,
  `src/sase/main/_plan_propose_archive.py`, `src/sase/main/plan_propose_handler.py`,
  `src/sase/sdd/plan_validate.py`, `src/sase/default_config.yml`,
  `sase-core/crates/sase_core/src/autonomy/evaluate.rs`,
  `sase-core/crates/sase_core/src/bead/mutation/close_remove.rs`,
  `sase-bob/src/bob_sase/{scan.py,config.py}`, `bob-cli` commit `485f2589`,
  `bob-plugins/docs/agent-chips.md`, and `chezmoi/home/dot_config/sase/sase.yml`.
- Figure 1 rendered with Mermaid CLI 12.0.0 under the PDF-mirroring config (`809.2 × 924
  px`, fit `80.7%`) and visually inspected from the PNG; a second candidate diagram
  (`orchestration`) was dropped after two revisions measured `64.3%` (below the 75% PDF
  readability floor) in favor of §5.2's phase table.
