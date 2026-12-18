---
title: "Critique and Implementation Architecture for `/bob_task_bead`"
description: >-
  Independent analysis of the ^bob-task-bead-skill task: architectural critique
  of agent-invoked Bob task claiming against sase-1yx invariants, justified
  requirement adjustments, option trade-offs, and a unified host-side claim
  architecture spanning sase-bob and sase.
---

# Critique and Implementation Architecture for `/bob_task_bead`

## Executive Summary

**The underlying goal is strongly justified; the literal framing — making an agent-invoked `/bob_task_bead` skill the primary way SASE-launched agents claim Obsidian tasks — is the wrong primary mechanism.**

Today there is a sharp capability cliff between the two ways work enters SASE from Bob:

- **Bob → SASE (`#agent`, `#agent_plan`, `#agent_research`, built across `sase-1yx` Epics 2–4)** gets the complete first-class experience: a `bob` task bead (`close_requires_return`, `close_on_delegated_child`), an `origin: dispatch` Obsidian Agent Note with host-attested facts (`host_outcome`, `host_commits`, `host_artifacts`, `observed_at`, `progress`, `report_artifact`), live `Needs you` and `Epic · k/n` tracking, enforced `sase bead return` evidence, clickable Agent Cards with Accept / Request changes / Drop actions, and inclusion in the Agents Dash.
- **SASE → Bob (ad-hoc SASE prompts referencing `^block-id`, or Epic 1's `#bob(...)` macro / `sase bob bind`)** gets either *nothing* or a degraded `origin: bind` note: no `bob` bead, no `sase bead return` enforcement, no `Needs you` or child-epic `Epic · k/n` tracking, no host-attested counts, view-only chips, and complete exclusion from the Agents Dash.

Yet building a standalone `/bob_task_bead` skill that asks LLMs to claim Obsidian tasks mid-turn runs directly into six structural collisions across `sase`, `sase-core`, `sase-bob`, `bob-cli`, and `bob-plugins`:

1. **Pre-spawn vs. mid-turn identity and trust inversion** (`decisions:goals-host-binds`, `decisions:host-owned-completion`, and `sase-1yx`'s frozen `agent_creatable: false` / vault-isolation rules).
2. **Hardcoded `agent_name == bead_id` assumptions** in `sase-bob/src/bob_sase/harvest.py` and `reactions.py` for `direct` and `plan` runs, plus `SASE_BEAD_ID`-only reads in `sase/src/sase/finalizers/_declaration_context.py` and commit/artifact handlers.
3. **Multi-agent and research-swarm race conditions** (three researchers reading the same prompt racing before `.final` starts, or leaving the Obsidian chip unclaimed throughout parallel research).
4. **Dispatch-loop double-launch and kill-switch hazards** (a `CLAIMED` ledger row triggers duplicate launch admission on the next 60 s tick; an unsanitized description with link syntax trips `harvest._privacy_leak` and shuts down intake globally).
5. **The multi-machine writer wall (`athena` vs. `apollo` / `kellys_mbp`)** — `bob` pins `agents.writer: athena`, `dispatch.sqlite` and `bob_dispatch` live only on `athena`, and `host_completion.lookup` is strictly host-local (`decisions:agents-sync-publish-only`).
6. **Mechanism proliferation** — adding a third binding lifecycle while leaving `#bob(...)` stuck on Epic 1's `origin: bind`.

**Recommended Solution:** Build **one unified host-side claim engine** in `sase-bob` (`sase bob claim`, backed by Ledger v7's `worker_agent` column entering directly at `LAUNCHED`) plus a small `sase` fallback so `/sase_final` and commit/artifact handlers read `agent_meta.json["bead_id"]` when `SASE_BEAD_ID` is unset. Then expose that single engine through **two surfaces**:

1. **Primary (deterministic, host-owned):** Upgrade `#bob(...)` from Epic 1's `origin: bind` to the full `bob`-bead + `origin: dispatch` engine (with auto-detected `direct` / `plan` / `research` mode and zero LLM discretion).
2. **Fallback (strictly bounded):** Ship `/bob_task_bead` from the **`sase-bob` plugin** (`src/bob_sase/skills/bob_task_bead.md` via `sase_macros`) solely for root agents whose prompt explicitly targets an Obsidian task without `#bob(...)`, calling the exact same `sase bob claim` command.

Notably, **`bob-cli`, `bob-plugins`, and `sase-core` require zero changes for v1.** Every required contract (`bob agents bind --state claimed --origin dispatch` without requiring `#agent` tags, `close_requires_return`, `close_on_delegated_child`, `research_clan_from_lead`, interactive Agent Card, Agents Dash) is already landed in those repositories.

---

## 1. Current State Audit Across the Six Repositories

As of 2026-12-18, `sase-1yx.8.1` (Epic 4: real mix — `#agent_plan`, `#agent_research`, Delegate preview, Agents Dash, life-area opt-in) has just landed its final phases (`sase-1yx.8.1.land`), while `sase-1yx.9` (Rollout-4) and `sase-1yx.10` (Epic 5: delight) remain in progress. On `athena` (`chezmoi/home/dot_config/sase/sase_athena.yml`), `bob_dispatch.dispatch_tick`, `bob_sase.dispatch.enabled`, `bob_sase.enforcement.enabled`, and `feature_flags.approved_launch` are enabled; on `apollo` and `kellys_mbp`, `bob_dispatch` is disabled and `chezmoi/home/dot_config/bob/config.yml` pins `agents.writer: athena`.

Comparing the three ways an agent can touch a Bob task today explains exactly why Bryan hit this gap:

| Capability | `#agent` / `#agent_plan` / `#agent_research` (`origin: dispatch`) | `#bob(...)` / `sase bob bind` (`origin: bind`) | Ad-hoc prompt mentioning `^block-id` |
| --- | --- | --- | --- |
| **Creates Obsidian Agent Note** | Yes (`agents/<YYYY>/<bead_id>.md`, `origin: dispatch`) | Yes (`agents/<YYYY>/<agent>.md`, `origin: bind`) | No |
| **Links task line & raises lane** | Yes (`[[...\|🤖 <bead_id>]]`, `[ ]`/`[*]` → `[/]`, Work Log) | Yes (`[[...\|🤖 <agent>]]`, `[ ]`/`[*]` → `[/]`, Work Log) | No |
| **Creates `bob` task bead** | Yes (`task_type: bob`, `external_ref: bob:req:<digest12>`) | No | No |
| **Enforced evidence (`sase bead return`)** | Yes (`close_requires_return` validated before `/sase_final`) | No (best-effort `bob-return` YAML block parsed from response tail) | No |
| **Tracks `Needs you` (gates / plans)** | Yes (via `harvest` + `host_completion`) | No | No |
| **Tracks child epics (`Epic · k/n`) & delegated parent close** | Yes (`harvest._map_plan` + `close_on_delegated_child`) | No (`record_step` runs at planner turn end) | No |
| **Tracks research swarms & `report_artifact`** | Yes (`lookup_research_clan` + canonical explicit artifact verification) | Lead-only bind via `fanout.py`; no `report_artifact` verification | No |
| **Host-attested facts (`host_commits`, `host_artifacts`, `observed_at`)** | Yes (`bob agents update --origin dispatch`) | No (`bob` rejects dispatch-only flags without `-O dispatch`) | No |
| **Clickable Agent Card & Accept/Redo/Drop actions** | Yes (`142n-agent-card-model.js:266–267` gates on `origin === "dispatch"`) | View-only via command; chip not clickable; actions disabled | No |
| **Appears in Agents Dash** | Yes (`244a-plugin-agents-dash-model.js:191–192` requires `origin === "dispatch"` and `bead`/`request`) | Excluded | No |
| **Works on `apollo` and `kellys_mbp`** | No (`agents.writer: athena`, local `dispatch.sqlite`) | Yes (manual bind does not check `agents.writer`) | N/A |

Two concrete facts verified in code make the rest of this analysis sharp:

1. **Why `#bob(...)` feels broken for Bryan's workflow:** Even if Bryan remembers to type `#bob(sase:bob-task-bead-skill)`, Obsidian's `bob-plugins` deliberately withholds clickable chips, Agent Card actions (`Accept & close`, `Request changes`, `Drop`), and Agents Dash rows from `origin: bind` notes (`bob-plugins/plugins/bob-ledger-tools/src/142n-agent-card-model.js:266–267`, `244a-plugin-agents-dash-model.js:191–192`), and `sase-bob` never creates a `bob` bead or tracks child epics / gates / `sase bead return` for it.
2. **Why `bob-cli` does NOT block an untagged dispatch-origin claim:** Verified in `bob-cli/src/native/agents/bind.rs:315–435`, `bob agents bind --state claimed --origin dispatch --request <id> --bead <bead> --mode <direct|plan|research>` does **not** require `#agent*` to be present on the task line. If a family tag happens to exist, it consumes it; if none is present, it still anchors/links the task, raises Ready/Next to `[/]`, stamps Work Log, and writes the full `origin: dispatch` agent note with `request`, `bead`, `size`, and `visibility`.

---

## 2. Critique of the Proposed `/bob_task_bead` Plan

### What the Proposal Gets Right

1. **Real, high-frequency workflow pain:** Launching an agent directly from SASE (with custom instructions, model overrides, `#research_swarm`, or `#plan`) against an existing Bob task is how Bryan works daily — the prompt that launched this research swarm is itself an instance of that workflow.
2. **Parity over a parallel second-class path:** Requiring *"all of the same features that work for tasks that are tagged (e.g. with `#agent_plan`)"* is exactly the right product bar. Re-inventing a lighter Obsidian integration would double maintenance and fragment the Agent Card / Agents Dash UX.
3. **Anchoring to `sase-1yx`:** Citing `sase-1yx` correctly recognizes that `bob` task beads, `origin: dispatch` notes, `sase bead return`, delegated parent close, and `harvest` are the canonical lifecycle.

### Six Architectural & Product Problems With an Agent-Invoked Skill as the Primary Mechanism

#### 1. Trust Boundary & Pre-Spawn Binding Inversion

`sase-1yx` (`plan:202612/bob_loop_umbrella.md`) deliberately established three load-bearing trust boundaries:

- **Agents never author Bob requests or write the vault:** `bob` capture refuses agent tags inside agents, `bob agents accept`/`drop`/`redo` refuse agent signatures (`agent_refused`), and `bob_sase/task_types.py:95` locks `task(bob)` to `agent_creatable: False`.
- **Host owns binding before spawn (`decisions:goals-host-binds`):** SASE's own decision record for goals states the exact reason binding belongs before spawn rather than in the agent's payload: *"Binding before spawn makes the goal part of the turn's identity rather than its payload, so claims stay attributable per `decisions:host-owned-completion`."*
- **Fail-closed exposure before durable copy (`bob_loop_umbrella.md` Invariant 8):** Every Bob → bead copy passes `recheck_destination`, `qualify_exposure` (`store_unknown`, `private_sources`, `public_ok`), and `WorkerSnapshot.of` link/note/image stripping before a byte enters a public 🌐 bead store.

If an agent is instructed *"use `/bob_task_bead` to claim an Obsidian task when one is explicitly related to the problem that we are solving"*, two bad failure modes appear immediately:

- **False positives (over-claiming):** An agent reading `~/bob/sase.md` for background context (or an epic phase worker working on one slice of a larger task) can claim an adjacent or umbrella Obsidian task, mutating Bryan's vault (`[/]` lane raise, 🤖 chip, Work Log entry) and locking that task against real `#agent` dispatch.
- **False negatives (silent misses):** Smaller or focused models routinely skip optional housekeeping skills when absorbed in debugging or planning, making Bob tracking unreliable whenever Bryan relies on it.

#### 2. Mid-Turn Identity & Finalizer Wiring Mismatch

An already-running ad-hoc agent cannot retroactively change its spawned process identity:

- **`harvest.py` assumes `agent_name == bead_id` for `direct` and `plan` modes:**
  - `sase-bob/src/bob_sase/harvest.py:254`: `lookup = self.agents.lookup(bead_id)`
  - `sase-bob/src/bob_sase/harvest.py:698` (`_map_plan`): `completion = self._host().lookup(request.bead_id)`
  - `sase-bob/src/bob_sase/harvest.py:1039` (`_map_enforced`): `completion = self._host().lookup(request.bead_id or "")`
  - `sase-bob/src/bob_sase/reactions.py:271`: `agent_name = ... else request.bead_id`
  
  If ad-hoc agent `1o3` creates `bob` bead `sase-20z` mid-turn, `harvest` looks up `"sase-20z"`, gets `None`, and leaves the Obsidian chip stuck in `Checking` forever. (By contrast, `research` mode *already* supports an arbitrary clan lead via `request.lead_agent` / `bead.assignee` and `enforcement.py:183` `research_clan_from_lead`, which extracts `research.9p` from `research.9p.final`!)
- **`SASE_BEAD_ID` is frozen at spawn and read inconsistently across `sase`:** A child CLI process invoked by the agent cannot mutate its parent LLM runner's environment variables. Auditing `sase` shows a split today:
  - **Already falls back to `agent_meta.json["bead_id"]`:** `src/sase/main/plan_propose_handler.py:82`, `src/sase/bead/assigned_near_miss.py:41–57`, `src/sase/agents/cli_escalate.py:106`, and `src/sase/finalizers/commit_expectation_facts.py:215–222`.
  - **Reads `os.environ["SASE_BEAD_ID"]` ONLY:** `src/sase/finalizers/_declaration_context.py:322`, `src/sase/main/stitch_create_handler.py:14`, `src/sase/artifact_cli/create.py:219`, `src/sase/commit_instructions.py:48`, and `src/sase/tool/executor_recording.py:56`.

  Without unifying `_declaration_context.py` (and its siblings) to read `agent_meta.json["bead_id"]`, `/sase_final` will **not** know the agent owns a `bob` bead, will omit `bead_action`, and will silently bypass pre-`/sase_final` `close_requires_return` enforcement!

#### 3. Multi-Agent & Research-Swarm Races

Consider what happens in a `#research_swarm` like the one running on this exact prompt:

- Three independent researchers (`research.9p.cdx`, `research.9p.gem`, `research.9p.grk`) run in parallel *before* `research.9p.final` starts. All three see the identical prompt mentioning `^bob-task-bead-skill`.
- If the skill instructs agents to claim the task, all three researchers race to claim it — and binding a researcher instead of `.final` violates `sase-1yx`'s one-bind-per-swarm invariant.
- Even if the skill refuses non-lead researchers, the Obsidian task stays completely unclaimed (`[*]`, no 🤖 chip, no `● Running` indicator) for the entire parallel research phase until `.final` finally starts!
- Conversely, a host-side pre-step or launch-time `#bob(...)` hook can bind `lead_agent = "<clan>.final"` when the swarm launches, so the chip flips to `● Running` immediately while all three researchers run.

#### 4. Dispatch Loop Double-Launch, Mode Escalation, and Privacy-Trip Hazards

Three subtle `sase-bob` invariants break if a claim writes naively to `dispatch.sqlite` or `sdd/beads/`:

1. **Double-launch collision:** `sase-bob/src/bob_sase/tick.py` runs `gates` (launch gates / approved-launch grants) for every `CLAIMED` ledger row on every 60 s tick. A claim for an *already-running* agent MUST transition directly to `LAUNCHED` (bypassing `GATED` / `approved_launch` grants); otherwise the next tick spawns a duplicate worker!
2. **Global intake kill-switch trip on unsanitized descriptions:** `harvest.py:1328` scans every active `bob` bead description with `leaks_links()` (`[[`, `![[`, Markdown links, bare URLs, `mailto:`). If a skill let an LLM author free-form bead descriptions containing a wikilink or URL, `harvest` would trip `TRIP_PRIVACY` (`🚨 Dispatch tripped: privacy incident`) and halt all Bob dispatch across the machine.
3. **Mid-turn `direct → plan` escalation trap:** In `harvest.py:622–634`, `request.mode == "direct"` dispatches to `_map_enforced`, which **never** checks `issue_tree` for child plan epics (`parent_id == request.bead_id`). If an ad-hoc agent claims with `mode=direct` and later decides to invoke `/sase_plan` and propose an epic, `_map_enforced` sees the planner turn settle while the `bob` bead is still open (waiting on the epic!) and marks the Obsidian note **`Failed · ended without a return`**!
4. **Cross-project parent refusal:** `sase/src/sase/bead/cli_work_from_plan_project.py:129` refuses an epic plan whose `parent_bead` lives in a different SASE project store. Claiming a Bob task that routes to project A from an agent running in project B would break `/sase_plan` epic delegation.

#### 5. The Multi-Machine Wall (`athena` vs. `apollo` / `kellys_mbp`)

This research swarm is itself running on **`apollo`**, which exposes a hard architectural boundary immediately:

- `chezmoi/home/dot_config/bob/config.yml:65` pins `agents.writer: athena`. On `apollo` or `kellys_mbp`, `bob agents anchor`, `bob agents bind --state claimed --origin dispatch`, and `bob agents update --origin dispatch` all fail closed with exit 2 (`not_writer`).
- `dispatch.sqlite` and `bob_dispatch.dispatch_tick` exist only on `athena` (`sase_athena.yml`).
- `sase/src/sase/agent/host_completion.py` and `find_named_agent` scan only the **local** host's `~/.sase/projects/` artifacts (`decisions:agents-sync-publish-only` deleted cross-machine agent import). Even if `apollo` drafted a `bob` bead (which syncs via git in `sase--beads`), `athena`'s harvest cannot observe `apollo`'s local agent artifacts!

A literal `/bob_task_bead` skill with no explicit multi-host design will fail on `apollo` and `kellys_mbp` the very first time Bryan tries it there.

#### 6. Mechanism Proliferation & Core-Memory Token Tax

- Keeping `#agent*` dispatch (`origin: dispatch`), Epic 1's `#bob(...)` (`origin: bind`), *and* a brand-new `/bob_task_bead` skill as three distinct lifecycles guarantees long-term drift.
- Adding "always check if there is a related Obsidian task and claim it with `/bob_task_bead`" to core `AGENTS.md` memory pays a permanent token tax on every turn of every project — including projects that do not use Bob — and violates clean plugin separation (`sase` core has zero Bob imports today).

---

## 3. Justified Adjustments to the Requirements

Before choosing an implementation, the requirements in `^bob-task-bead-skill` should be adjusted in eight concrete ways:

| # | Original Requirement / Assumption | Proposed Adjustment | Justification |
| --- | --- | --- | --- |
| **R1** | `/bob_task_bead` skill is the primary mechanism for SASE-launched agents to claim Bob tasks. | Make **upgraded host-owned `#bob(...)`** the **primary** SASE → Bob entry point; keep `/bob_task_bead` as a **fallback** skill sharing the exact same `sase bob claim` backend. | Eliminates LLM forgetfulness, false-positive claims, swarm races, and Epic 1 vs. Epic 4 fragmentation; aligns with `decisions:goals-host-binds`. |
| **R2** | *"claim an Obsidian task when one is explicitly related to the problem that we are solving / feature that we are building."* | Tighten to: **claim ONLY when the user's prompt explicitly targets that specific Obsidian task** (by `^block-id`, `[[note#^id]]`, `note:id`, or unambiguous file+task reference) AND the caller is an unbound root agent. Never claim inferred/discovered tasks autonomously (mention them or propose via `/sase_gate` instead). | Prevents over-eager LLMs from mutating unrelated or umbrella Bob tasks, raising their lanes to `[/]`, or colliding with `#agent` dispatch. |
| **R3** | Implicitly assumes the agent can create a `bob` task bead and Obsidian page. | **Keep `task(bob)` `agent_creatable: false`** and forbid raw `sase bead create` / `bob agents bind` calls by agents. All claiming goes exclusively through one trusted `sase-bob` CLI (`sase bob claim`). | Preserves `sase-1yx` privacy/exposure fail-closed checks (`WorkerSnapshot.of`, `public_ok`, `private_sources`, `store_unknown`), dedupe, and atomic ledger transitions. |
| **R4** | Implicitly expects identical runtime identity to `#agent_plan` (`worker == bead_id`). | Keep `<bead_id>` as the **Obsidian note stem, chip label, and Agent Card title**, while decoupling the already-running SASE worker's name into a `worker_agent` column in Ledger v7 (defaulting to `bead_id`). | A live SASE agent cannot be renamed mid-turn; decoupling `worker_agent` (already proven by `lead_agent` in research mode) unlocks 100% harvest, Agent Card, and Agents Dash parity with zero hacks. |
| **R5** | Same eligibility gates as `#agent` dispatch. | **Split safety gates from autonomy throttles:** keep privacy/exposure (`store_unknown`, `private_sources`, `public_ok`), closed-task refusal, `^prj` refusal, same-project route verification, and active hard `trips` **strictly fail-closed**; bypass autonomous `dispatch.enabled`, `daily_cap`, and `unreviewed_hold` for already-running human-launched claims; allow `[?]` tasks blocked only by `date`/`priority` (tickler pull-ins) while refusing `dep`-blocked tasks (or requiring `--force-blocked`). | Bryan routinely works scheduled `[?]` tasks early from SASE, and pausing autonomous intake shouldn't block attaching an already-running human-launched agent; privacy invariants must never weaken. |
| **R6** | Unspecified behavior on non-writer hosts (`apollo`, `kellys_mbp`). | Define an explicit two-stage multi-host contract: **v1** delivers full `origin: dispatch` parity on the `agents.writer` host (`athena`) and degrades explicitly on non-writer hosts (`origin: bind` with a clear warning, or `%dispatch:athena`); **v2** adds gateway RPC claim + remote `host_completion` over the existing Tailscale gateway. | Matches `bob`'s `agents.writer: athena` Syncthing-safety pin and `decisions:agents-sync-publish-only` instead of failing obscurely with `not_writer`. |
| **R7** | *"Add a new `/bob_task_bead` sase skill!"* | Ship the skill from the **`sase-bob` plugin** (`src/bob_sase/skills/bob_task_bead.md` via `sase_macros`), deployed by `sase skill init` — **not** in core `src/sase/macros/skills/` and **not** hand-edited in `chezmoi`. Keep agent instruction hints in the skill's YAML description (plus at most one line in personal home memory), never in public `sase` core memory. | `sase` core has zero Bob dependencies, and `sase-research-artifacts` (`src/sase_research_artifacts/skills/mermaid_diagrams.md`) already proves first-class plugin skill discovery via `load_skills_from_plugins()`. |
| **R8** | Timing relative to `sase-1yx` and `^better-bob`. | Land **after `sase-1yx.9` (Rollout-4)** is live and keep the `sase bob claim` contract aligned with `^better-bob` (mode names `direct`/`plan`/`research`, evidence enforcement via `sase bead return` + `/sase_final`). | Avoids merge churn against `sase-1yx.8.1` / `sase-1yx.10` and builds on live-verified Epic 4 contracts (`decisions:corpus-before-mechanism`). |

---

## 4. Architectural Options Compared

| Dimension | Option A: Pure `/bob_task_bead` Skill (Literal Task) | Option B: Upgraded `#bob(...)` Host Macro Only | Option C: Pre-Launch Prompt Auto-Detection / PIW Assist Only | Option D (Recommended): Unified `sase bob claim` + Upgraded `#bob(...)` Primary + Guarded `/bob_task_bead` Fallback |
| --- | --- | --- | --- | --- |
| **Works on plain prose (`"work ^foo in ~/bob/sase.md"`)** | Yes (when LLM remembers) | No (must type `#bob(...)`) | Only for regex-matched patterns at submit time | **Yes** (`#bob(...)` deterministic; `/bob_task_bead` catches prose fallback) |
| **100% deterministic when Bryan uses `#bob(...)`** | No (probabilistic) | Yes | Partial (regex fragility) | **Yes** |
| **Eliminates `#bob(...)` vs. `#agent*` fragmentation** | No (adds a 3rd path!) | Yes | Partially | **Yes** (single claim engine, single `origin: dispatch` lifecycle) |
| **Research swarm chip flips `● Running` before `.final`** | No (races or waits for `.final`) | **Yes** (macro binds clan lead at launch) | Yes (if rewritten to `#bob`) | **Yes** via `#bob(...)`; safe `.final`-only fallback via skill |
| **Risk of LLM claiming wrong/unrelated Bob task** | High | **Zero** | Low (can confirm in PIW) | **Very low** (primary is human gesture; fallback tightly scoped to explicit prompt targets) |
| **Full `sase-1yx` parity (Agent Card, Dash, `Epic · k/n`, `sase bead return`, Redo)** | Requires Ledger v7 + `sase` fallback anyway | Requires Ledger v7 + `sase` fallback | Same | **Yes** — built once in `sase bob claim` and shared everywhere |
| **Changes required in `bob-cli` / `bob-plugins` / `sase-core`** | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | **0 / 0 / 0** (v1) |
| **Core-memory token overhead** | High (every turn if inlined) | **Zero** | **Zero** | **Minimal** (skill frontmatter description only; zero public `AGENTS.md` bloat) |

**Why Option D wins:** Options A and B actually require the **exact same backend work** (Ledger v7 `worker_agent`, `sase bob claim` entering at `LAUNCHED`, `sase` `agent_meta.json["bead_id"]` fallback for `/sase_final`, and `direct → plan` child-epic detection in `harvest`). Once that clean host-side engine exists in `sase-bob`, wiring **both** `#bob(...)` (the deterministic primary surface) and `/bob_task_bead` (the thin, plugin-shipped prose fallback) is only ~100 lines of incremental glue — while retiring Epic 1's second-class `origin: bind` split on writer hosts instead of adding a third incompatible mechanism.

---

## 5. Recommended Solution: Detailed Implementation Blueprint

### Architectural Overview

```text
  Entry surface 1 (Primary, deterministic)       Entry surface 2 (Fallback, explicit prose)
  #bob(sase:foo)  /  #bob(sase:foo, mode=plan)   /bob_task_bead (sase-bob plugin skill)
               \                                             /
                \                                           /
                 v                                         v
         ┌────────────────────────────────────────────────────────────┐
         │      sase bob claim <locator> [--mode auto|direct|plan|    │
         │                    research] [-f json]                     │
         │                                                            │
         │  1. Guard: root-only, not already bead-bound, swarm lead   │
         │  2. Read & qualify: bob agents requests --task <loc>,      │
         │     route == current project, fail-closed exposure         │
         │     (store_unknown / private_sources / public_ok), trips   │
         │  3. Anchor & reserve (Ledger v7, claim_source, no cap      │
         │     debit, refuse live gen, --supersedes terminal gen)     │
         │  4. Draft bob bead (WorkerSnapshot.of, enforced=1,         │
         │     close_requires_return, close_on_delegated_child,       │
         │     status=in_progress, assignee=worker_agent)             │
         │  5. Claim in Bob (bob agents bind --state claimed          │
         │     --origin dispatch --bead <id> --request <req> ...)     │
         │  6. Transition ledger directly to LAUNCHED (skip gates &   │
         │     approved-launch grants!) with worker_agent=<agent>     │
         │  7. Write initial running note + stamp agent_meta.json     │
         └──────────────────────────────┬─────────────────────────────┘
                                        │
            ┌───────────────────────────┼───────────────────────────┐
            v                           v                           v
      Direct turn                  Plan turn                  Research swarm
  /sase_final reads            /sase_plan reads           lead/linker registers
  agent_meta["bead_id"]        agent_meta["bead_id"]      canonical report +
  & enforces sase bead         -> stamps tale bead:       sase bead return +
  return before close          or epic parent_bead:       closes bob bead
            \                           |                           /
             \                          v                          /
              +----------> sase-bob harvest (60s tick) <----------+
                           reads host_completion(worker_agent) /
                           issue_tree(parent_id==bead_id) /
                           lookup_research_clan(clan)
                                        │
                                        v
                   Obsidian Agent Note (origin: dispatch)
                   Chip · Agent Card (Accept/Redo/Drop) · Agents Dash
```

### Concrete Changes by Repository

#### 1. `sase-bob` (Primary Ownership)

1. **Ledger Schema v7 (`src/bob_sase/ledger/schema.py`, `rows.py`, `store.py`):**
   - Add two columns to `requests`:
     - `worker_agent TEXT` (`NULL` for classic `#agent*` dispatch where worker name equals `bead_id`; populated with the live SASE agent session name such as `1o3` or `research.9p.final` for `sase bob claim`).
     - `claim_source TEXT NOT NULL DEFAULT 'intake'` (`intake` | `macro` | `skill` | `cli`) for observability in `sase bob dispatch status` and `sase bob doctor`.
   - Add `Ledger.reserve_claimed(...)` (or extend `reserve` with `debit_budget: bool = True`, `claim_source: str = "intake"`, `worker_agent: str | None = None`) that enforces the exact same `(anchor, generation)` uniqueness, live-generation conflict refusal, and terminal-generation `--supersedes` chain without debiting the autonomous `daily_cap` budget.
   - Allow `CLAIMED -> LAUNCHED` directly when `claim_source != "intake"` (or record `RESERVED -> DRAFTED -> CLAIMED -> LAUNCHED` in clean state-machine steps inside `claim.py` so crash recovery stays identical to intake!).

2. **Harvest & Reactions Support for `worker_agent` and `direct → plan` Escalation (`src/bob_sase/harvest.py`, `reactions.py`):**
   - Add a helper `_worker_agent_for(request, bead) -> str` returning `request.worker_agent or request.bead_id` for `direct`/`plan` modes, and keeping `_research_lead_for(request, bead)` for `research` mode (which already handles arbitrary clan names like `research.9p.final` via `research_clan_from_lead`!).
   - Use `_worker_agent_for` in `harvest.py` lines 254, 698, 1039 and `reactions.py:271` (`_worker_live`).
   - **Critical safety upgrade in `harvest._map_enforced`:** Before marking an enforced `direct` request `Failed · ended without a return` on a settled turn whose `bob` bead is still open, check `issue_tree` for a child `plan` bead with `parent_id == request.bead_id`. If one exists, delegate seamlessly to `_map_plan`! That way, an agent that claimed with `mode=direct` and later decided to invoke `/sase_plan` automatically transitions to `Epic · k/n` tracking and delegated parent close instead of falsely failing.
   - **Redo (`Request changes`) guard for non-`dispatch_ok` projects:** Decide explicitly whether `sase bob claim` requires `project in dispatch_ok`:
     - *Recommended:* Do **not** require `dispatch_ok` to *claim* an already-running human-launched agent (so Bryan can claim tasks in any `public_ok` or private project he's actively working in!). If Bryan later clicks **Request changes (`r`)** on the Agent Card for a project not in `dispatch_ok`, `reactions._redo`'s existing `recheck_destination` naturally holds the redo with `not_dispatchable` rather than silently auto-spawning a worker in a project not opted into autonomous dispatch.

3. **New Claim Engine (`src/bob_sase/claim.py` + `sase bob claim` in `cli.py`):**
   - Command signature:
     ```bash
     sase bob claim <locator> [--mode auto|direct|plan|research] [--agent NAME] [-f text|json]
     ```
   - Execution steps (all under `dispatch.lock` on the writer host):
     1. **Caller & identity guards:**
        - Refuse native subagent helpers (`decisions:helpers-return-roots-declare`, checking helper env/metadata markers).
        - Resolve current agent identity (`resolve_launch(env)` -> `agent`, `run`, `clan`, `clan_tribe`, `model`, `project`, `artifacts_dir`).
        - Refuse if the current agent is already bound to a different bead (`SASE_BEAD_ID` or `agent_meta.json["bead_id"]` or `phase_bead_id` / `epic_bead_id`). If already bound to this *exact* task's `bob` bead, return idempotently (`changed: false`).
        - **Research swarm fanout guard:** If `clan_tribe == "research"`:
          - When called via `/bob_task_bead` from a non-lead member (e.g. `.cdx`, `.gem`, `.grk`), return a clean structured `skipped` outcome (`reason: "research_swarm_non_lead"`) without mutating anything so researchers never race.
          - When called from `.final` (or from `#bob(...)`'s host pre-step, which can bind `lead_agent = f"{clan}.final"` immediately at swarm start!), bind `mode="research"` and `lead_agent=f"{clan}.final"`.
     2. **Mode resolution (`--mode auto`):**
        - `clan_tribe == "research"` → `research`.
        - Task already carries `#agent_plan` / `#agent_research` → `plan` / `research`.
        - Prompt/run context carries plan mode (`#plan`) → `plan`.
        - Otherwise → `direct` (and `harvest` seamlessly upgrades to plan tracking if the agent later proposes a child epic!).
     3. **Task read, route, and fail-closed exposure checks:**
        - Call `bob agents requests --task <locator>`.
        - Refuse closed lanes (`done`, `cancelled`), `prj_line`, and `dep`-blocked tasks (allow `[?]` tasks blocked only by `date`/`priority`, matching Bryan's tickler pull-in habit; emit a clear refusal on `gmail`/`recurring` consistent with `bob agents accept` limits).
        - Resolve route via `scan.route_task` and **verify it matches the current SASE project** (`cli_work_from_plan_project.py` forbids cross-project `parent_bead`). Refuse with an actionable error if the task routes to a different project!
        - Run fail-closed exposure checks (`store_unknown`, `private_sources`, `public_ok`) and check for an active **hard** `trip` (privacy/duplicate/settlement — distinct from manual `paused`!).
     4. **Conflict & superseding check:**
        - Anchor the task (`bob agents anchor`) so we have a stable `path#^block-id`.
        - Inspect `ledger.current_request(anchor)`:
          - If a **live** generation exists: if it belongs to this same `worker_agent`, return idempotently; otherwise refuse (`already_claimed`, naming the live `<bead_id>` and state).
          - If a **terminal** generation exists: reserve generation `N+1` with `supersedes=current.request_id` and link `--supersedes <prior-bead-id>` + `derives-from`.
     5. **Draft, bind, launch-mark, and attach to turn:**
        - Draft the `bob` bead via `SaseBeads.draft` using sanitized `WorkerSnapshot.of(line.snapshot)` (guaranteeing `leaks_links` is always false!), `enforced=True` (when `enforcement.enabled`), `delegated_parent_close=True`, `size=mode_size(mode)`.
        - Mark the drafted bead `in_progress` with `assignee = worker_agent` (or `lead_agent` for research) via `SaseBeads` so `sase bead list` / `sase bead work` / `reactions._worker_live` all see it as actively owned.
        - Call `bob agents bind --state claimed --origin dispatch --bead <bead_id> --request <request_id> --project <display_name> --mode <mode> --size <size> --visibility <vis> [--supersedes <prior>]`.
        - Transition ledger `CLAIMED -> LAUNCHED` with `worker_agent`, `launch_submitted_at`, `launch_acked_at`, `launch_proc_id="claim:<source>"`.
        - Immediately issue one `bob agents update --origin dispatch --state running` with `host`, `model`, `launched_at`, `observed_at` so the Obsidian chip reads `● Running` at once without waiting up to 60 s for the next tick!
        - Bind `<bead_id>` onto the current agent turn's `$SASE_ARTIFACTS_DIR/agent_meta.json` via the new `sase` helper (below).
     6. **Non-writer host fallback (`apollo` / `kellys_mbp`):**
        - When `bob` is not pinned to this host (`not_writer`) or no local `bob_dispatch` routine runs: in v1, either refuse clearly with exit 2 and hint (`"Full dispatch claim requires agents.writer (athena); use --fallback-bind or %dispatch:athena"`) OR with `--fallback-bind` (default for `#bob(...)` macro) fall back to Epic 1's `origin: bind` with an explicit warning in the output so the agent/user knows Agent Card actions won't appear on this host.

4. **Upgrade `#bob(...)` Macro (`src/bob_sase/macros/bob.yml`, `src/bob_sase/macro_steps.py`):**
   - Accept optional `mode` input (`auto` default, or `direct` / `plan` / `research`).
   - In `bind_step`: when `bob_sase.enforcement.enabled` is true and this host is `agents.writer`, call `claim.claim_for_running_agent(..., source="macro")` instead of Epic 1's `origin: bind`.
   - Update `prompt.py` so the rendered `### Bob task` section includes the concrete `bead_id` and `sase bead return <bead_id>` / `/sase_plan` delivery instructions (replacing the legacy `bob-return` YAML fence!).
   - In `record_step` and `failure_step`: return no-op when `bind.origin == "dispatch"` (since `harvest` owns enforced completion and honest Review — never racing `harvest` with an unattested post-step write!).
   - Keep `bind_step` fail-open ("never block a launch"): on non-writer hosts or transient errors, gracefully degrade to `origin: bind` and journal the reason.

5. **Ship `/bob_task_bead` Skill From `sase-bob` (`src/bob_sase/skills/bob_task_bead.md`):**
   - Uses `sase`'s existing plugin skill discovery (`load_skills_from_plugins()` via `sase_macros`, deployed across all providers via `sase skill init`).
   - Concise, unambiguous rules:
     1. Invoke **only** when the user's prompt explicitly targets a specific Obsidian task AND `$SASE_BEAD_ID` is unset AND you are the root agent (not a helper, not an epic phase worker, not a non-lead research-swarm member).
     2. Never infer or claim unmentioned tasks; mention related unmentioned tasks in your final response instead.
     3. Run `sase bob claim "<locator>" --mode <direct|plan|research> -f json`.
     4. Obey the returned contract:
        - Direct coding/ops: run `sase bead return <bead_id> -o done -s "<summary>" -v "<verify>" -e <evidence...>` (or `--no-evidence "<why>"`), then close via `bead_action: "close"` in `/sase_final` (or `sase bead close <bead_id>` on a no-code turn).
        - Planning: invoke `/sase_plan` normally (it auto-links `<bead_id>` as `bead:` on tales or `parent_bead:` on epics).
        - Research lead/linker: register the canonical report with `sase artifact create`, record `sase bead return <bead_id>` citing both `file:explicit:<id>` and `research:<YYYYMM>/<name>/<name>.md`, and close `<bead_id>`.
   - Zero edits to public `sase` core memory (`AGENTS.md`); rely on the skill's YAML `description:` in the always-visible skill catalog (optionally adding one short pointer line in personal home memory `chezmoi/home/sase/memory/sase.md`).

#### 2. `sase` (Small, Clean Mid-Turn Assigned-Bead Unification)

1. **One shared assigned-bead resolver (`src/sase/bead/assigned_bead.py` or extending `assigned_near_miss.py`):**
   - Standardize resolution order across `sase`: `SASE_PHASE_BEAD_ID` → `SASE_BEAD_ID` → `agent_meta.json["phase_bead_id"]` → `agent_meta.json["bead_id"]`.
   - Wire this helper into the sites that currently check only `os.environ["SASE_BEAD_ID"]`:
     - `src/sase/finalizers/_declaration_context.py:322` (`_assigned_bead_context`) — **critical** so `/sase_final` sees the claimed `bob` bead, emits `bead_action`, and enforces `close_requires_return` before accepting the declaration!
     - `src/sase/main/stitch_create_handler.py:14` (commit attribution)
     - `src/sase/artifact_cli/create.py:219` (default artifact-to-bead association)
     - `src/sase/commit_instructions.py:48`
   - Note: `src/sase/main/plan_propose_handler.py:82` and `src/sase/finalizers/commit_expectation_facts.py:215` *already* read `agent_meta.json["bead_id"]`!
2. **Guarded one-way turn-binding API (`sase.agent.bead_binding.bind_turn_bead`):**
   - Atomically sets `bead_id` on `$SASE_ARTIFACTS_DIR/agent_meta.json` (under lock / atomic replace) **only** if the turn currently has no `SASE_BEAD_ID`, no `phase_bead_id`, no `epic_bead_id`, and no prior `bead_id` (idempotent if equal, refuses overwrite if different).
   - `sase-bob`'s `sase bob claim` calls this through `bob_sase/sase_api.py` (keeping all `sase` internals quarantined in `sase_api.py` with a `contract` test).
3. **Zero changes to `sase-core`, `bob-cli`, or `bob-plugins` for v1:**
   - `sase-core`'s `validate_finalizer_assigned_bead_binding` (`policy.rs:198`) passes automatically because both `sase final context` and finalizer execution call `_assigned_bead_context`.
   - `sase-core`'s `close_one_and_delegated_parent` (`close_remove.rs:638`) and `close_requires_return` work unchanged on the drafted `bob` bead.
   - `bob-cli`'s `bob agents bind --state claimed --origin dispatch` already works on untagged tasks (`bind.rs:315–435`).
   - `bob-plugins`'s Agent Chip, Agent Card (Accept / Request changes / Drop), and Agents Dash already light up automatically on any `origin: dispatch` note carrying `bead`, `request`, `size`, and `visibility`.

#### 3. Rollout & Verification Sequence

1. **Wait for `sase-1yx.9` (Rollout-4)** so `#agent_plan` and `#agent_research` are live and verified on `athena`.
2. **Land `sase` mid-turn bead-binding fallback** + unit tests proving an agent without `SASE_BEAD_ID` that binds `agent_meta.json["bead_id"]` gets `/sase_final` `bead_action` + `close_requires_return` enforcement AND `/sase_plan` `bead:` / `parent_bead:` stamping.
3. **Land `sase-bob` Ledger v7 + `claim.py` + `harvest` `worker_agent` & `direct → plan` upgrade + upgraded `#bob(...)` + `/bob_task_bead` skill**, proved by real-SASE + debug-Bob e2e tests covering:
   - direct claim → enforced `sase bead return` → `/sase_final` close → `Review` + interactive Agent Card;
   - direct claim escalating to `/sase_plan` child epic → `Epic · k/n` → delegated parent close → `Review`;
   - research swarm `#bob(...)` claim → immediate `● Running`, non-lead skip, canonical `report_artifact` → `Review`;
   - privacy sentinel tests (private source targeting public 🌐 store refused; link-free bead descriptions);
   - double-launch guard (next `bob_dispatch` tick never stages a gate or grant for a `LAUNCHED` claim);
   - live-generation conflict refusal & terminal-generation `--supersedes` chaining;
   - non-writer host (`not_writer`) graceful fallback.
4. **Deploy `/bob_task_bead`** from the landed `sase-bob` install via `sase skill init` (per `generated_skills.md`).
5. **Phase 2 Follow-Up (Multi-Host Parity + `^better-bob`):** Extend the existing `athena` / `apollo` Tailscale `gateway` service proc with a `bob/claim` proxy and remote `host_completion` read so agents launched on `apollo` or `kellys_mbp` also get full `origin: dispatch` parity without weakening `bob`'s single-writer Syncthing pin.

---

## 6. Governing Decisions & Sources Cited

- **SASE decisions:** `decisions:goals-host-binds`, `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`, `decisions:helpers-return-roots-declare`, `decisions:agents-sync-publish-only`, `decisions:plugin-commands`, `decisions:rust-core-required`, `decisions:project-labels-never-keys`, `decisions:corpus-before-mechanism`, `decisions:gates-never-block`.
- **Code & contracts audited:**
  - `sase-bob`: `src/bob_sase/harvest.py`, `draft.py`, `enforcement.py`, `reactions.py`, `task_types.py`, `sase_api.py`, `macro_steps.py`, `macros/bob.yml`, `bridge.py`, `ledger/schema.py`, `ledger/store.py`, `tick.py`, `cli.py`, `docs/{dispatch,bob-contracts,commands,macro}.md`.
  - `sase`: `src/sase/finalizers/{_declaration_context,commit_declaration,controller_context,commit_expectation_facts}.py`, `src/sase/main/{plan_propose_handler,_plan_propose_archive,plan_direct_approval_launch,init_skills_handler}.py`, `src/sase/macro/loader_skills.py`, `src/sase/bead/{cli_work_task,cli_work_from_plan_project,cli_crud_create,cli_crud_return,cli_crud_lifecycle,work_env,work_prompt,work_research,assigned_near_miss}.py`, `src/sase/agent/host_completion.py`, `src/sase/workflows/commit/bead_hooks.py`, `src/sase/default_config.yml`.
  - `sase-core`: `crates/sase_core/src/bead/mutation/close_remove.rs`, `crates/sase_core/src/bead_action/policy.rs`.
  - `bob-cli`: `docs/agents.md`, `docs/reference/cli/agents.md`, `src/native/agents/bind.rs`.
  - `bob-plugins`: `docs/agent-chips.md`, `plugins/bob-ledger-tools/src/{142n-agent-card-model,244a-plugin-agents-dash-model}.js`.
  - `sase-research-artifacts`: `src/sase_research_artifacts/skills/mermaid_diagrams.md`.
  - `chezmoi`: `home/dot_config/bob/config.yml`, `home/dot_config/sase/{sase,sase_athena,sase_apollo,sase_kellys_mbp}.yml`, `home/sase/skills/{bob_query,bob_ref}.md`, `home/sase/memory/sase.md`.
  - Plan & beads: `plan:202612/bob_loop_umbrella.md`, `sase-1yx` (and phases `sase-1yx.8`, `sase-1yx.9`, `sase-1yx.10`).
