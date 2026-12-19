# Bob → SASE agent loop (epics 2–5): closing report

> **Umbrella epic:** `sase-1yx` (`plan:202612/bob_loop_umbrella.md`)
> **Closed:** 2026-12-19, Athena · `sase 0.19.0+709.g640e39937` · `sase-core-rs 0.46.12` · `sase-bob 0.1.0+g686654f04` · `bob 0.10.0+76.g472cc17` · `bob-plugins@a850c3f4`
> **Privacy note:** Aggregate counts, bead IDs, SHAs, and project display names only; zero live vault text.

## Executive summary

All eleven phases of umbrella epic `sase-1yx`—Prep, Rails, Pilot, loop Epics 2 through 5 (each built unattended as an inert child epic), and all four ordered go-live rollout gates—are complete and live on Athena. Every build track respected its repository fence, every live change passed through a human rollout gate, zero `sase/memory/` edits occurred inside the epic, and zero `--epic-symbol` entries remain.

- **Built and live on Athena:** Prep (`sase-1yx.1`), Rails (`sase-1yx.2` / `sase-1yx.2.1`), Pilot (`sase-1yx.3`), Epic 2 dispatch (`sase-1yx.4` / `sase-1yx.4.1` + `sase-1yx.5`), Epic 3 enforcement (`sase-1yx.6` / `sase-1yx.6.1` + `sase-1yx.7`), Epic 4 real mix (`sase-1yx.8` / `sase-1yx.8.1` + `sase-1yx.9`), and Epic 5 delight (`sase-1yx.10` / `sase-1yx.10.1` + `sase-1yx.11`).
- **Deferred by design or missing dependency:** Private life-area opt-ins (`body`, `cash`, `job`, `love` — zero selected at `rollout-4`), goal display on the Agent Card (host goal binding at spawn does not yet exist on `sase@de0713e3a0`), and per-device gateway pairing (human-only local action; never stored in synced notes or chezmoi).
- **Active post-live follow-up:** Live testing of `#agent_plan` on `sase-20v` confirmed single-authority approved launch (one worker started, zero duplicate launches) and surfaced startup-window status discrepancies (`launch unproven` posted 21 s into a 95 s task launch; `host_completion.lookup` returning `unknown` for a live project worker without `running.json`; evaluator replay returning `bead_not_open`). Those status discrepancies are owned by the already-approved, in-progress follow-up epic `sase-20w` (`plan:202612/bob_launch_status.md`).

## Program status figure

**Reader question:** Which parts of the Bob-to-SASE loop (epics 2–5 and support phases) are built and live versus deferred or handed off?

```mermaid
---
title: "Which parts of the Bob-to-SASE loop are built and live versus deferred?"
accTitle: "Bob-to-SASE loop build, live rollout, and deferral status"
accDescr: "Prep, Rails, Pilot, and loop Epics 2 through 5 with all four rollout gates are built and live on Athena. Private life areas and goal display are deferred; live launch-status reconciliation is active in sase-20w."
config:
  layout: dagre
  flowchart:
    rankSpacing: 34
    nodeSpacing: 20
    wrappingWidth: 260
---
flowchart TD
  PREP["`**Prep (1yx.1)**<br/>Hop-3 superseded · live`"]
  PILOT["`**Pilot (1yx.3)**<br/>Identity live · 3 hosts`"]
  RAILS["`**Rails (1yx.2)**<br/>Re-arm and gates · live`"]

  E2["`**Epic 2 · Dispatch (1yx.4–.5)**<br/>#agent to worker · live`"]
  E3["`**Epic 3 · Enforcement (1yx.6–.7)**<br/>Approved launch, returns · live`"]
  E4["`**Epic 4 · Real mix (1yx.8–.9)**<br/>Plan, research, Dash · live`"]
  E5["`**Epic 5 · Delight (1yx.10–.11)**<br/>Gateway answers, bar · live`"]

  STATUS["`**sase-20w · In progress**<br/>Queued vs Held startup fix`"]
  AREAS["`**Private life areas**<br/>Deferred · 0 selected`"]
  GOALS["`**Goal display**<br/>Deferred · no binder`"]

  PREP -->|"unblocks"| E2
  PILOT -->|"enables"| E2
  E2 -->|"rollout-2"| E3
  RAILS -->|"unblocks"| E3
  E3 -->|"rollout-3"| E4
  E4 -->|"rollout-4"| E5

  E3 -.->|"post-live fix"| STATUS
  E4 -.->|"opt-in empty"| AREAS
  E5 -.->|"awaiting host"| GOALS

  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef proposed stroke-dasharray:5 3

  class PREP,PILOT,RAILS,E2,E3,E4,E5 outcome
  class AREAS,GOALS decision
  class AREAS,GOALS proposed
  class STATUS focus
```

*Caption: All eleven phases of `sase-1yx`—Prep, Rails, Pilot, and loop Epics 2 through 5 with all four rollout gates—are built and live on Athena (solid arrows show satisfied phase/rollout prerequisites; all converging arrows mean "all"). Dashed paths mark items deferred by design (private life areas, goal display) or handed to an active follow-up epic (`sase-20w`). Verified render: `mmdc 12.0.0`, 694.4 × 812 px, fit 94.0%.*

## Aggregate measures (live on Athena, 2026-12-19)

| Measure | Live value | Target / contract | Status |
| --- | --- | --- | --- |
| Umbrella phases completed | 11 / 11 closed `done` (5 child epics closed `done`) | All 11 phases resolved | Met |
| Rollout gates answered | 4 / 4 approved (`rollout-2`, `rollout-3`, `rollout-4`, `rollout-5`) | Every gate answered live or deferred | Met |
| Code commits across repos (`sase-1yx*`) | 108 total (`sase`: 34, `sase-core`: 11, `sase-bob`: 42, `bob-cli`: 9, `bob-plugins`: 12) + 4 `chezmoi` rollout commits | Inert build track, gated live track | Met |
| `sase bob doctor` (Athena) | `ok: true` (17 / 17 checks `ok`, 0 warn, 0 error; 0 macro problems in 7 d) | Clean doctor | Met |
| Launch authority (`dispatch handoff --check`) | `authority: approved`, `flag_enabled: true`, `pending_gates: 0`, `unsubmitted: 0`, `core_paused: false` | Single admission authority | Met |
| Approved-launch feature flag (`approved_launch`) | `on` via Athena overlay (`sase-1zl` open for future retirement) | Beta flag enabled at rollout-3 | Met |
| Dispatch intake & trip state | `intake: on`, `trip: null` (0 stop-trigger trips) | Intake on, zero stop triggers | Met |
| Dispatch daily budget (`2026-12-19`, NY day) | `2 / 12` used (`10` left); `2` live approved launches (`sase-20s`, `sase-20v`) | Daily cap 12, tick cap 5, unreviewed hold 8 | Met |
| Dispatch ledger aggregate counts | `launched: 2`, `failed: 1` (pre-existing pre-rollout-4 row) | Zero duplicate launches | Met |
| Agent notes aggregate counts (`bob agents`) | `19` total (`active: 2`, `needs_you: 2`, `review: 2`, `review_thin: 1`, `failed: 1`, `unknown: 13`) | Truthful cached state | Met |
| Dispatchable exposure (`dispatch_ok`, 5 projects) | `bob-cli` 🌐, `sase` 🌐, `dev` 🌐, `sase-spotify` 🔒, `tailnet` 🔒 (`private_sources: []`) | Explicit allowlist; `dev` enabled after `tailnet-34` | Met |
| Enabled modes & UI surfaces | `enforcement`, `modes.plan`, `modes.research`, `gateway.gate_id` on Athena; `agent_card.actions`, `agent_card.delegate`, `agent_card.gateway_answers`, `agents_dash.enabled`, `agents_dash.status_bar` shared | All Epics 2–5 surfaces live | Met |
| Gateway health (`127.0.0.1:7629/api/v1/health`) | `status: ok`, `sase_gateway 0.46.11`, `issuance: owner_local_v1`, protocol v3 | Tailnet-only authenticated gateway | Met |
| Reboot recovery (`sase axe job run epic_rearm -n`) | `armed: true`, `projects: 67`, `waiters: 139`, `dead_same_boot: 0`, `would_submit: 0` | Unattended reboot recovery live | Met |
| Autonomy setting (`child_plans = auto`) | `epic_phase: standard`, `epic_land: standard` (untouched) | No override to restore | Met |
| Post-30-dispatch product metrics (first-return acceptance, review minutes, redo rate, evidence quality) | `2` live dispatches so far (`< 30` sample threshold) | Evaluate after ~30 live dispatches | Pending sample size |

## Phase and rollout ledger

| Phase | Child epic | Rollout / live outcome | Key landed revisions |
| --- | --- | --- | --- |
| `sase-1yx.1` Prep | — | Done (2026-12-15): hop-3 superseded on `tailnet-34` / `tailnet-34.4`, watcher confirmed retired, `sase-1yx.land` chip bound | No-commit operational phase (rule 11) |
| `sase-1yx.2` Rails | `sase-1yx.2.1` | Live on Athena (2026-12-16): `epic_rearm`, lost-monitor notices, `dev-f`, `dev-6`, `dev-e`, cross-project wait docs | `sase@9e7f0e4305` + `b55fc94ea8`, `sase-core@b2b07fc4` |
| `sase-1yx.3` Pilot | — | Live on Athena, Apollo, Mac (2026-12-15): stuck notes settled (9 → 2 live), `dev-h` applied on Apollo and Mac | No-commit operational phase (rule 11) |
| `sase-1yx.4` + `.5` Epic 2 · Dispatch | `sase-1yx.4.1` | Live on Athena via `rollout-2` (`chezmoi@49a5183f`, 2026-12-16): anchored identity, claim-before-launch, launch gates, harvest, inline refusals, view-only card, `dev` 🌐 added after `tailnet-34` closed | `bob-cli@a2921b64` + `9bcf38c9`, `sase-bob@17aa3b6` + `23fc15d`, `bob-plugins@3322fc54` |
| `sase-1yx.6` + `.7` Epic 3 · Enforcement | `sase-1yx.6.1` | Live on Athena via `rollout-3` (`chezmoi@b9fdbc66`, 2026-12-17): core approved launch behind `approved_launch`, return contract + `close.require_evidence`, host-attested Review, Agent Card `↵`/`r`/`d`, one-time authority handoff (`gate → approved`) | `sase-core@4d19cad6`, `sase@fe9746667f`, `sase-bob@35c3eca`, `bob-cli@a6ede809` (`v0.10.0`), `bob-plugins@ff0edb9b` |
| `sase-1yx.8` + `.9` Epic 4 · Real mix | `sase-1yx.8.1` | Live via `rollout-4` (2026-12-19): `#agent_research`, `#agent_plan` + opt-in delegated task-parent close, Delegate with route preview, Agents Dash (`dash_agents.md`), 0 private life areas selected | `sase-core@5ad7af5a`, `sase@cf62396637`, `bob-cli@91689531`, `sase-bob@5928072`, `bob-plugins@749ae2a2` / `4bc50ed5` |
| `sase-1yx.10` + `.11` Epic 5 · Delight | `sase-1yx.10.1` | Live via `rollout-5` (`chezmoi@b5432df9`, 2026-12-19): authenticated gateway gate answers from Agent Card, device-local pairing, mobile fallback, desktop status-bar counts + filtered Agents Dash | `sase-core@00d5085a`, `sase@de0713e3a0`, `bob-cli@dbed8fb0` / `472cc17f`, `sase-bob@45d8a8aa`, `bob-plugins@a850c3f4` |

## Governing decisions compliance

- **Reviewer choices (`child_plans = auto`, `dev_dispatch = yes`, `delight = yes`, `rails = yes`):** All four selected branches were implemented cleanly. `autonomy.roles.epic_phase` stayed `standard`; `dev` 🌐 joined `dispatch_ok` and `public_ok` after `tailnet-34` closed; Rails and Epic 5 both built and went live.
- **Architectural decisions:** Shared admission, return validation, delegated parent close, host completion, and versioned gateway gate answers live in `sase-core` (`decisions:rust-core-required`); `sase bob` remains plugin-mounted (`decisions:plugin-commands`); all global installs ran inside human gates (`decisions:global-install-is-human-only`); return validation runs before `/sase_final` accepts a close (`decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`); project surfaces show display names (`decisions:project-labels-never-keys`); zero `sase/memory/` files were edited (rule 12).

## What was deferred and why

1. **Private life areas (`body`, `cash`, `job`, `love`):** The `rollout-4` gate offered explicit per-area opt-in defaulting to empty, and Bryan approved zero private areas. Multi-store visibility checks and `sase bob area-check <area> -f json` sentinel verification are built and ready whenever Bryan chooses to opt in an area.
2. **Goal display on the Agent Card (Epic 5):** Deferred cleanly per `decisions:goals-host-binds` and `decisions:goal-ledger` because host goal binding at agent spawn is not yet implemented on `sase@de0713e3a0`. No parallel binder or auto-settlement path was built.
3. **Per-device gateway pairing (Epic 5):** Intentionally left for Bryan (`sase mobile gateway pair` on Athena, then "Pair SASE gateway" in Obsidian on each desktop host) so bearer tokens remain device-local in Obsidian `localStorage` and never enter synced vault notes or chezmoi.
4. **Live launch-status reconciliation during startup (`sase-1yx` note #3 → `sase-20w`):** Live testing on `sase-20v` proved single-authority approved launch works (one worker started), but exposed three startup-status discrepancies (`launch unproven` after 21 s of a 95 s launch; `host_completion.lookup` returning `unknown` without `running.json`; evaluator replay returning `bead_not_open` for an `in_progress` bead with live proof). Rather than duplicating active work, these are owned by approved in-progress epic `sase-20w` (`plan:202612/bob_launch_status.md`).
5. **Pre-existing `bob-cli` halves of `dev-g`:** Epic 2 (`sase-1yx.4.1.6`) fixed item #3 (`bob-plugins` `task-status-cycler` `pomodoroClockTaskLabel` and `successorDisplayText` in `bob-plugins@7b276b9b`), but Rule 4 prevented reading `dev-g`'s full body during Epic 2 planning, so items #1 (`bob-cli` `src/native/capture_pomodoros_agenda.rs:1933`) and #2 (`bob-cli` successor/offer copies) remain unfixed. Rather than falsely closing `dev-g`, `dev-g` stays `READY` with a progress note naming the completed plugin half and the exact remaining `bob-cli` lines.
6. **Beta flag retirement (`sase-1zl`):** `approved_launch` remains an open beta flag bead (`sase-1zl`) on its scheduled retirement horizon (`v0.21.0`).
7. **Uncommitted protected `task-status-cycler` build on Athena (`33dd1c6d`):** Preserved untouched without `-F` across `rollout-3`, `rollout-4`, and `rollout-5`, and filed as `sase-21e` for safe reconciliation.

## Identity follow-up absorption (`dev-3` through `dev-i`)

| Bead | Scope | Outcome | Evidence |
| --- | --- | --- | --- |
| `dev-3` | `bob-cli` glossary `docs-check` drift | **Closed `done`** | Fixed in `bob-cli@ac58066d` (`bob-cli-y6.6`); `bob-docs gen -c` clean on `e4d35479` |
| `dev-4` | `bob-cli` SVG swap flake | **Closed `done`** | Fixed in `bob-cli@e9a7bb4d` (`bob-cli-104.10`, unique `tempfile::tempdir()`) |
| `dev-5` | `bob-cli` `prose_rules` proptest | **Closed `done`** | Fixed in `bob-cli@af20675c` (`bob-cli-104.2`, `prose_anchor_has_folds` + seeds) |
| `dev-6` | Stale `sase_core_rs` in agent-opened `sase` | **Closed `done`** | `DEV-CLOSE` (`sase-1yx.2.1.5`, `sase@d98be1fec1`, `tools/ensure_sase_core_checkout`) |
| `dev-7` | `bob-cli` identity decision records | **Open `READY`** | Not absorbed (memory; rule 12) |
| `dev-8` | `sase-bob` memory bootstrap | **Open `READY`** | Not absorbed (memory; rule 12) |
| `dev-9` | `bob-mac-capture` spans/icons | **Open `READY`** | Not absorbed (outside every fence) |
| `dev-a` | `bob-cli` direct-writer `#agent` refusal | **Closed `done`** | `DEV-CLOSE` (`sase-1yx.4.1.2`, `bob-cli@0425f506`); remaining Gmail/refs/error-mapping gaps split into filed task bead `sase-210` |
| `dev-b` | `bob-cli` 6000-word docs headroom | **Open `READY`** | Not absorbed; corroborated with `agents.writer` pressure from `sase-1yx.4` #4 |
| `dev-c` | True run facts on agent notes | **Closed `done`** | `DEV-CLOSE` (`sase-1yx.4.1.4` `bob-cli@a53c7b6e` + `sase-1yx.4.1.11` `sase-bob@cbbaa35` + Epic 3 `HostCompletion`) |
| `dev-d` | `bob-plugins` ENOENT outside `bob-cli` layout | **Closed `done`** | `DEV-CLOSE` (`sase-1yx.4.1.6`, `bob-plugins@7b276b9b`, `scripts/bob-cli-checkout.cjs`) |
| `dev-e` | `install-dev` rewrites non-PyPI plugins | **Closed `done`** | `DEV-CLOSE` (`sase-1yx.2.1.6`, `sase@04155e757d`, `tools/_sase_install_plan.py`) |
| `dev-f` | Gate kill guard + `branches.failed` | **Closed `done`** | `DEV-CLOSE` (`sase-1yx.2.1.3`/`.4`/`.4.1`, `sase@5d35c39032`..`b55fc94ea8`) |
| `dev-g` | Agent-link leaks in agenda/copies/cycler | **Open `READY` (partial)** | Item #3 (`bob-plugins`) fixed in `7b276b9b`; items #1–#2 (`bob-cli`) documented in progress note |
| `dev-h` | `sase-bob` rename on Apollo and Mac | **Closed `done`** | `DEV-CLOSE` (`sase-1yx.3` #4–#5, re-verified across rollouts 2–5) |
| `dev-i` | Global memory: never assign Bryan work | **Open `READY`** | Not absorbed (memory; rule 12) |

## Follow-up triage summary

Child-epic landers already triaged their own follow-ups (`sase-1yx.2.1`: `sase-1zg`..`sase-1zj`; `sase-1yx.6.1`: `sase-1ry` +1 and closures; `sase-1yx.8.1`: `sase-1vv` +1, `sase-200` +1, `sase-20a`, `sase-20b`, `sase-20i`, `sase-20l`; `sase-1yx.10.1`: `sase-20q`, `sase-20r`, `sase-20t`, `sase-20u`). Umbrella landing triaged all remaining `PROPOSED FOLLOW-UP:` entries across `sase-1yx.3` through `sase-1yx.9` via `/sase_new_task`:

### Filed as new `ready` task beads (19)

| Bead | Type / size | Proposing note(s) | Scope |
| --- | --- | --- | --- |
| `sase-20x` | `memory` · `small` | `sase-1yx.6` #6 | Document return-enforcement refusals, exemptions, and delegated withheld parents in `sase_beads.md` (related: `sase-20a`) |
| `sase-20y` | `bug` · `small` | `sase-1yx.3` #2 | Refuse renamed unpublished plugin distributions up front in `tools/_sase_install_plan.py` (related: `sase-1zi`) |
| `sase-20z` | `feature` · `small` | `sase-1yx.4` #28 | Add `publish_bead_mutation` helper in `sase.bead.sync` for non-claim machine writes |
| `sase-210` | `bug` · `large` | `sase-1yx.4` #6, #7, #8 | `bob-cli`: guard Gmail and refs writers against `#agent` adds and map `agent_request_refused` across `apply_plan` consumers (splits remaining `dev-a` gaps) |
| `sase-211` | `bug` · `small` | `sase-1yx.4` #12, #22 | `bob-cli`: allow `bob agents refuse --clear` on closed tasks |
| `sase-212` | `bug` · `medium` | `sase-1yx.4` #13 | `bob-cli`: classify managed warning rows (`⚠️ AGENT:` / `⚠️ GMAIL ROUTE:`) in `task_children` and `task_block_layout` |
| `sase-213` | `bug` · `small` | `sase-1yx.4` #26 | `bob-cli`: consume sync-restored `#agent` tag on exact `bob agents bind` claim retry |
| `sase-214` | `feature` · `small` | `sase-1yx.4` #17 | `bob-plugins`: route remaining 8 cross-repo fixture tests through `scripts/bob-cli-checkout.cjs` (follow-on to `dev-d`) |
| `sase-215` | `bug` · `small` | `sase-1yx.4` #18 | `bob-plugins`: fix `@media (forced-colors: active)` specificity on `review_thin` and neutral agent chips |
| `sase-216` | `flake` · `large` | `sase-1yx.4` #32 | `bob-plugins`: stabilize `nav-groups` 8,000-file tree-index 30 ms CPU timing test under host load (related: `sase-20r`) |
| `sase-217` | `bug` · `medium` | `sase-1yx.4` #25 | `sase-bob`: cancel drafted bead on pre-claim tag removal or task close instead of revoking to triage |
| `sase-218` | `feature` · `small` | `sase-1yx.4` #27 | `sase-bob`: surface aggregate orphan-bead counts from ID-collision holds in `doctor` and harvest |
| `sase-219` | `bug` · `small` | `sase-1yx.4` #38 | `sase-bob`: raise `sase>=0.18.0` dependency floor once `sase >0.18.1` publishes to PyPI (related: `sase-1zz`) |
| `sase-21a` | `feature` · `small` | `sase-1yx.5` #2 | `sase-bob`: expose durable `baseline_taken_at` indicator and manual-refresh counts in `sase bob dispatch status` |
| `sase-21b` | `feature` · `medium` | `sase-1yx.5` #3 | `sase-bob`: reconcile manual-bind agent notes across re-arms and surface run-key mismatch counts (related: `sase-20d`) |
| `sase-21c` | `bug` · `small` | `sase-1yx.5` #6 | `sase-bob`: tolerate unnamed `STARTING` rows in `SaseClient.agents()` during manual refresh |
| `sase-21d` | `bug` · `small` | `sase-1yx.7` #4 | `chezmoi`: gitignore `.bashunit/` and investigate `tmux_status_right_test.sh:279` narrow-width flake |
| `sase-21e` | `bug` · `medium` | `sase-1yx.9` #3 | Reconcile uncommitted protected `task-status-cycler` build on Athena (`33dd1c6d`) with `bob-plugins` origin |
| `sase-21f` | `feature` · `small` | `sase-1yx.9` #4 | `bob-cli`: add idempotent command to install or ensure the Agents Dash page (`dash_agents.md`) |

### Corroborated on existing beads (2)

- **`sase-200` (`+1`, now `+4`):** `sase-1yx.7` #5 (`GIT_EDITOR=false` breaking `test_epic_launch_collision_chain.py` rebase under Antigravity).
- **`dev-b` (note added):** `sase-1yx.4` #4 (`bob-cli` 6,000-word docs headroom pressure from `agents.writer` section).

### Declined proposals (resolved, superseded, or already triaged)

- **`sase-1yx.4` #1, #3, #11b:** Already fixed in `bob-cli` (`af20675c` / `dev-5` and `e9a7bb4d` / `dev-4`).
- **`sase-1yx.4` #2, #10, #11a:** `queued_names` unused-warning and test drift already fixed in `bob-cli@93eeda0d`.
- **`sase-1yx.4` #14, #31:** `bob-cli` docs/CLI schema drift already fixed in `bob-cli@9bcf38c9` (`bob-docs gen -c` clean on `e4d35479`).
- **`sase-1yx.4` #19, #20:** Already resolved inside Epic 2 (`launch-gate` and `bridge-draft`).
- **`sase-1yx.4` #21:** Plugin config schema loading already fixed in `sase@6107cd517b` + `sase-bob@52fbc7b`.
- **`sase-1yx.4` #23:** Moot after `rollout-2` live baseline (zero baseline tags).
- **`sase-1yx.4` #24:** Non-done resolutions already map cleanly to `canceled`.
- **`sase-1yx.4` #29:** Bead size and visibility already wired in Epic 3 (`bob-cli@a6ede809` + `142n-agent-card-model.js`).
- **`sase-1yx.4` #30:** Superseded by active epic `sase-20d` (`#bob` manual bind unification).
- **`sase-1yx.4` #33:** `bob-plugins/scripts/docs-check.sh` already uses a `flock`/`mkdir` cache lock.
- **`sase-1yx.4` #34, #35, #36:** Superseded by Epic 3 core approved launch, Agent Card per-bead Drop, and active epic `sase-20w`.
- **`sase-1yx.5` #5:** Fixed by closed `sase-1z6` (`sase@a398a1fb05`).
- **`sase-1yx.6` #2–#5, #7–#9:** Already triaged or resolved by `sase-1yx.6.1.land`.
- **`sase-1yx.7` #3:** Fixed by closed epic `sase-1zy` (`sase-core@8e9f9de4`, `sase@1c9d952040`, `sase@d9e3bec5d2`).
- **`sase-1yx.8` #3:** Already filed by `sase-1yx.8.1.land` as `ready` task bead `sase-20a`.
- **`sase-1yx` note #3 (`sase-20v`):** Already owned by approved, in-progress follow-up epic `sase-20w` (`plan:202612/bob_launch_status.md`).
