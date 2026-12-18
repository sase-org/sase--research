# Unifying SASE-to-Bob Task Claiming Across `#bob(...)` and `/bob_task_bead`

> **Research query:** What is the best way to implement the `^bob-task-bead-skill` task in `~/bob/sase.md`? Critique the plan overall—whether it is a good idea or calls for a different approach—call out any justified adjustments to its requirements, and recommend a solution.

![One Bob task, one live agent: infographic showing #bob(locator) and /bob_task_bead converging on sase bob claim to attach a running agent to an Obsidian Agent Card with review actions on athena](bob_task_bead_skill_infographic.png)

## Bottom line

**Verdict: Build** — implement against the landed `sase-1yx` Epic 4 codebase now, and gate live skill deployment on `sase-1yx.9` (Rollout-4) settling on `athena`.

The workflow problem behind `^bob-task-bead-skill` in `~/bob/sase.md` is real and daily, and its product bar — giving SASE-launched work on an Obsidian task the same first-class `origin: dispatch` card, evidence enforcement, and progress tracking as `#agent_plan` — is right. However, **making an agent-invoked `/bob_task_bead` skill the sole or primary claim path is the wrong primary mechanism**. Relying on an LLM to decide mid-turn whether an Obsidian task is "related" inverts SASE's pre-spawn binding model (`decisions:goals-host-binds`, `decisions:host-owned-completion`), leaves `#bob(...)` stuck on Epic 1's second-class `origin: bind` note, and breaks across [multi-agent `#research_swarm` runs](#research-swarm-seams-uncovered-during-consolidation) and [non-writer hosts](#the-multi-machine-writer-wall) (`apollo`, `kellys_mbp`).

**Recommended solution:** Build **[one guarded host-side claim engine](#guarded-claim-engine-in-sase-bob)** in `sase-bob` (`sase bob claim`, backed by [Ledger v7](#ledger-schema-and-api-additions-in-sase-bob) attaching an already-running worker directly at `LAUNCHED` without scheduling a second launch) plus a small [`sase` assigned-bead unification](#changes-in-sase) so `/sase_final` reads `agent_meta.json["bead_id"]` alongside `SASE_BEAD_ID`. Expose that single engine through **two surfaces**:

1. **Primary (deterministic, host-owned):** Upgrade `#bob(<locator>)` on the writer host (`athena`) from `origin: bind` to `sase bob claim` (with an optional `Cmd+Y, b` Obsidian copy template `#bob({note_name}:{block_id})` alongside Bryan's existing `Cmd+Y, t` prose template).
2. **Fallback (strictly bounded):** Ship `/bob_task_bead` from the `sase-bob` plugin (`src/bob_sase/skills/bob_task_bead.md`) exclusively for root agents whose user prompt [explicitly assigns a specific Bob task](#claim-surfaces-and-eligibility) as the deliverable without `#bob(...)`, calling the exact same `sase bob claim` CLI.

For v1 (writer-host parity), **`sase-core`, `bob-cli`, and `bob-plugins` require zero code changes**; all changes stay in `sase`, `sase-bob`, and an optional two-line `chezmoi` copy-template addition, followed by a [Phase 2 gateway RPC follow-up](#the-multi-machine-writer-wall) for full `apollo` / `kellys_mbp` parity.

```mermaid
---
title: "How does an active SASE agent attach to a Bob task without double-launching?"
accTitle: "Unified sase bob claim lifecycle"
accDescr: "Either the #bob macro pre-step or the /bob_task_bead fallback skill calls sase bob claim, which checks the writer pin, enters Ledger v7 at LAUNCHED, and stamps agent_meta.json so SASE settlement and sase-bob harvest update one dispatch-origin Agent Card."
config:
  layout: dagre
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  MACRO["`**#bob(locator) pre-step**<br/>Deterministic at launch`"]
  SKILL["`**/bob_task_bead skill**<br/>Proposed prose fallback`"]
  CLAIM["`**sase bob claim**<br/>Proposed route and privacy guard`"]
  QWRITER{{"`**On writer host?**`"}}
  OFFWRITER["`**Non-writer v1 path**<br/>#bob binds manual · skill refuses`"]
  ATTACH["`**Attach at LAUNCHED**<br/>Draft bob bead · stamp meta`"]
  SETTLE["`**Enforced settlement**<br/>/sase_final · /sase_plan · swarm`"]
  CARD["`**Obsidian Agent Card**<br/>origin: dispatch · Dash · Review`"]

  MACRO -->|"macro call"| CLAIM
  SKILL -.->|"prose target"| CLAIM
  CLAIM -->|"verify pin"| QWRITER
  QWRITER -.->|"No (apollo/mac)"| OFFWRITER
  QWRITER ==>|"Yes (athena)"| ATTACH
  ATTACH -->|"skip launch gates"| SETTLE
  SETTLE -->|"60s harvest"| CARD

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3

  class MACRO,SKILL,CLAIM,ATTACH focus
  class QWRITER decision
  class OFFWRITER,SETTLE,CARD outcome
  class SKILL proposed
  class CLAIM proposed
  class ATTACH proposed
```

_Either `#bob(locator)` at launch or `/bob_task_bead` on an explicit prose task assignment invokes `sase bob claim` (converging arrows mean any one trigger), attaching the live worker at `LAUNCHED` without scheduling a duplicate run._

## Why this gap happens in daily use

Inspecting `sase.md#^bob-task-bead-skill`, `sase.md#^better-bob`, `chezmoi/home/dot_config/bob/config.yml`, and the six repositories (`sase`, `sase-core`, `sase-bob`, `bob-cli`, `bob-plugins`, `sase-research-artifacts`) shows both why Bryan hits this gap constantly and why the existing paths split sharply:

1. **Bob's own clipboard shortcuts emit plain prose, not `#bob(...)`.** In `chezmoi/home/dot_config/bob/config.yml` (`capture.copy_template` at line 244 and `copy.templates` key `t` at line 315), both `Cmd+Shift+Return` in `bob capture` and `Cmd+Y, t` in Obsidian copy `"the ^{block_id} task in the {path} file"` (for example, `"the ^bob-task-bead-skill task in the ~/bob/sase.md file"`). When Bryan pastes that phrase into SASE's composer alongside custom instructions, `#plan`, or `#research_swarm`, `#bob(...)` never fires and the vault task gets no link, lane raise, or Agent Note.
2. **Even when `#bob(...)` or `sase bob bind` is used, Epic 1's `origin: bind` contract is structurally second-class.** Comparing the three existing paths clarifies what `origin: bind` withholds:

| Capability | `#agent` / `#agent_plan` / `#agent_research` (`origin: dispatch`) | `#bob(...)` / `sase bob bind` (`origin: bind`) | Prose prompt naming `^block-id` |
| --- | --- | --- | --- |
| Obsidian Agent Note & task-line link | Yes (`agents/<YYYY>/<bead_id>.md`, lane `[/]`, Work Log) | Yes (`agents/<YYYY>/<agent>.md`, lane `[/]`, Work Log) | No |
| `bob` tracking bead (`task_type: bob`) | Yes (`external_ref: bob:req:<digest12>`, sanitized snapshot) | No | No |
| Enforced evidence (`sase bead return`) | Yes (`close_requires_return` before `/sase_final` or `bead close`) | No (best-effort `bob-return` YAML block in response tail) | No |
| Live `Needs you` & child-epic `Epic · k/n` | Yes (`harvest._map_plan` + `close_on_delegated_child`) | No (`record_step` runs once when initial turn ends) | No |
| Verified research `report_artifact` | Yes (`enforcement.map_research_note` checks publisher's `file:explicit:...`) | No (lead-only bind via `fanout.py`; unverified evidence) | No |
| Host-attested `host_commits` / `host_artifacts` | Yes (`bob agents update --origin dispatch`) | No (rejected without `--origin dispatch`) | No |
| Clickable chip & Agent Card actions (`Accept`, `Redo`, `Drop`) | Yes (`bob-plugins` `142n-agent-card-model.js:266–267`) | Disabled (`origin === "dispatch"` gate) | No |
| Listed in Obsidian Agents Dash | Yes (`bob-plugins` `244a-plugin-agents-dash-model.js:191–192`) | Excluded (`origin === "dispatch"` + `bead`/`request` gate) | No |
| Works off `athena` (`apollo`, `kellys_mbp`) | No (`agents.writer: athena`, local `dispatch.sqlite` and `host_completion`) | `#bob` settles locally; `sase bob bind` stays `running` until local `refresh` | N/A |

## Critique of the original plan and researcher disagreements

The three independent reports (`cdx`, `grk`, `gem`) agreed on the trust boundaries (`task(bob)` stays `agent_creatable: false`, `bob-cli` remains the sole vault writer, and "explicitly related" must never permit vault-wide fuzzy search), but disagreed on the target tier and surface split. Direct source verification resolves each disagreement.

### Full dispatch parity versus manual bind wrapper

Comparing full `origin: dispatch` parity (`cdx`, `gem`) against an `origin: bind` wrapper (`grk`):

- **Disagreement:** `grk` recommended shrinking the scope to a `/bob_claim` skill wrapping `sase bob bind --no-replace` (`origin: bind`, `mode: manual`, `bob-return` fence), arguing that `#agent_plan` features cannot attach to an in-flight worker. `cdx` and `gem` argued that `origin: bind` misses the core review UX and that `sase-bob` can manage an `origin: dispatch` generation whose executor already exists.
- **Resolution:** **Target full `origin: dispatch` parity via `sase bob claim` (`cdx` + `gem`), not `origin: bind`.** In `bob-cli/src/native/agents/bind.rs:315–435`, `bob agents bind --state claimed --origin dispatch --request <id> --bead <bead> --mode <direct|plan|research>` **already** works on untagged tasks (`cdx` also reproduced this live on `bob 0.10.0+55.ge4fcad5`). Shrinking to `origin: bind` leaves chips unclickable, hides tasks from the Agents Dash, loses `Epic · k/n` and delegated close when an agent proposes an epic via `/sase_plan`, and preserves an unverified self-reported `bob-return` path.

### Dual macro and skill surfaces versus skill only

Comparing upgrading `#bob(...)` alongside `/bob_task_bead` (`gem`) against a skill-only path (`cdx`):

- **Disagreement:** `cdx` left `#bob(...)` on `origin: bind` and routed only `/bob_task_bead` through `sase bob claim`; `gem` upgraded `#bob(...)` to call the same `sase bob claim` engine as the deterministic primary entry point, keeping `/bob_task_bead` as the prose fallback.
- **Resolution:** **Unify both surfaces on `sase bob claim` (`gem`).** Leaving `#bob(...)` on `origin: bind` creates a perverse UX inversion where typing the explicit deterministic `#bob(sase:foo)` macro produces a degraded, non-clickable note while pasting unstructured prose produces a first-class Agent Card whenever the LLM remembers the skill. Worse, pure LLM skill invocation suffers from both **false negatives** (focused models skipping optional skills) and **false positives** (claiming tasks cited only as background context, or claiming a task when the prompt only asks to *research* whether to build it — as in this very research prompt!).

### Mid-turn identity and double-launch exclusion

Comparing mid-turn identity, double-launch exclusion, and repository boundaries across `cdx` and `gem`:

- **Disagreement:** `cdx` warned that creating a `bob` bead mid-turn could cause `TaskTriage`, `bob_dispatch` launch gates, `sase bead work`, or stranded-work recovery to spawn a duplicate worker or require new `sase-core` exclusion rules. `gem` claimed zero `sase-core`, `bob-cli`, or `bob-plugins` edits are needed in v1.
- **Resolution:** **Zero `sase-core`, `bob-cli`, or `bob-plugins` changes are required in v1, provided `sase-bob` closes two narrow race windows identified by `cdx`:**
  - **No `TaskTriage` launch:** `SaseBeads.draft` (`sase-bob/src/bob_sase/sase_api.py:486`) creates beads in `open` status; only `ready` raises `TaskTriage` (`sase_api.py:597`). Moving the drafted bead directly from `open` to `in_progress` with `assignee = worker_agent` never enters `TaskTriage`.
  - **No `sase bead work` or `stranded_work` mismatch:** Verified in `sase/src/sase/bead/cli_work_task.py:79–97` (`_task_work_slots`), manual `sase bead work <bead_id>` already checks `issue.assignee` (`owner_name=assignee, expected_bead_id=task_id`) and reports `already_running`. Verified in `sase/src/sase/bead/_stranded_facts_beads.py:69–79` (`_session_keys_for_issue`), stranded-work classification already resolves live session records by **`issue.assignee`**, not `issue.id`, so `assignee = worker_agent` marks the live session `owned` rather than stranded.
  - **No `bob_dispatch` double-launch (including crash window):** `CLAIMED -> LAUNCHED` is already a legal transition in `sase-bob/src/bob_sase/ledger/states.py:80`. To eliminate `cdx`'s mid-attach crash window, `requests.claim_source` (`intake` | `macro` | `skill` | `cli`) is recorded at `RESERVED` time, and `draft.py` / `launch_gate.py` skip rows where `claim_source != "intake"` so an interrupted attach can never be staged for a gate or approved-launch grant on the next 60 s tick.
  - **No `bob-cli` link-overwrite race:** `cdx` proved that `bob agents bind` with a fresh digest replaces an existing link to a different agent. Under `dispatch.lock`, `sase bob claim` must inspect `line = bob.request_for_task(locator)`, **refuse in Python** if `line.agent_links` already carries an active link (unless superseding a terminal generation via `--supersedes <prior_stem>`), and pass `expect=line.digest` to `bob.claim(...)` with **no blind digest-refresh retry**. Any concurrent edit to the task block then fails closed with exit 3 (`digest_mismatch`).
  - **Unifying `sase` assigned-bead resolution:** `sase/src/sase/main/plan_propose_handler.py:82`, `sase/src/sase/bead/assigned_near_miss.py:41–57`, and `sase/src/sase/finalizers/commit_expectation_facts.py:215` *already* fall back from `SASE_BEAD_ID` to `agent_meta.json["bead_id"]`, whereas `sase/src/sase/finalizers/_declaration_context.py:322`, `stitch_create_handler.py:14`, `artifact_cli/create.py:219`, and `commit_instructions.py:48` read only `os.environ["SASE_BEAD_ID"]`. Unifying [those four sites](#changes-in-sase) behind one shared resolver makes `/sase_final` emit `bead_action` and enforce `close_requires_return` on mid-turn attached beads automatically, passing `sase-core`'s `validate_finalizer_assigned_bead_binding` (`policy.rs:198`) unchanged.

[The duplicate-launch diagram](#figure-duplicate-launch) traces how a reservation's `claim_source` would block dispatch relaunches while directly assigning the open bead would bypass `TaskTriage` and identify the owner to recovery.

<div id="figure-duplicate-launch">

```mermaid
---
title: "How would Bob prevent a second launch?"
accDescr: "The proposed claim records its source before drafting. Dispatch skips the reservation even after interruption. The bead bypasses triage and identifies the live worker to manual work and recovery."
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 18
    wrappingWidth: 245
---
flowchart TD
  RES["`**Proposed reservation**<br/>Mark as non-intake`"]
  SKIP["`**Dispatch skips it**<br/>No gate or launch grant`"]
  DRAFT["`**Draft a Bob bead**<br/>Status is open`"]
  OWN["`**Assign the live worker**<br/>Set in_progress`"]
  TRI["`**No task triage**<br/>Only ready triggers it`"]
  WORK["`**Manual work**<br/>Already running`"]
  REC["`**Recovery**<br/>Session is owned`"]
  RES -.->|"Next tick, even<br/>after interruption"| SKIP
  RES -.->|"During attachment"| DRAFT
  DRAFT -.->|"Assign directly"| OWN
  OWN -->|"Skips ready"| TRI
  OWN -->|"By assignee"| WORK
  OWN -->|"By assignee"| REC
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class RES,DRAFT,OWN focus
  class SKIP,TRI,WORK,REC outcome
  class RES,DRAFT,OWN,SKIP proposed
```

_Dispatch would skip an interrupted attachment, and direct assignment would let manual work and recovery recognize the running agent._

</div>

### Research swarm seams uncovered during consolidation

Auditing `sase/src/sase/bead/work_research.py`, `sase-bob/src/bob_sase/enforcement.py`, and `sase-research-artifacts/src/sase_research_artifacts/xprompts/research_swarm.md` exposed two concrete `#research_swarm` bugs that must be addressed in the implementation plan.

**Default `#research_swarm` (`linker=true`) publisher handoff:**

- In `sase-bob/src/bob_sase/enforcement.py:273–390` (`map_research_note`), whenever a swarm includes `<clan>.linker` (the default), `publisher_name` is `<clan>.linker` — **not** `<clan>.final`. `_verified_research_report_ref` requires `<clan>.linker` to settle, own the `file:explicit:<id>` snapshot of canonical `research:<YYYYMM>/<name>/<name>.md`, and have that exact `file:explicit:<id>` cited in `bead.return_record` on a `done`-closed `bob` bead.
- Meanwhile, in `research_swarm.md:305–309, 342–651`, `.final` is forbidden from creating `<name>.md`, and `.linker` runs as a separate later agent turn whose generic prompt has **no Bob bead ID and no `sase bead return` / `sase bead close` step** (and per Bryan's note in `sase.md` line 133, `sase-research-artifacts` must stay Bob-independent!).
- **Clean fix without coupling `sase-research-artifacts` to Bob:**
  - **Via `#bob(<locator>)`:** `#bob` expands on every segment of `#research_swarm`. Update `macro_steps.py` / `fanout.py` so the first swarm segment claims idempotently under `dispatch.lock` with `mode="research"` and `lead_agent = f"{clan}.final"` (so the Obsidian chip flips to `● Running` immediately while `.cdx`/`.grk`/`.gem` run!), `.final` receives instructions to leave `<bead_id>` open when `.linker` is enabled, and `.linker`'s `#bob` pre-step looks up the active clan claim and renders the exact `sase bead return <bead_id> -e <explicit_ref> -e <research_label>` + `sase bead close <bead_id>` delivery block into `.linker`'s prompt part.
  - **Via `/bob_task_bead` fallback (no `#bob` on `.linker`):** `.final` claims `<bead_id>`, records `sase bead return <bead_id> -o done -s "<summary>" -v "<verify>" -e <final_explicit_ref> -e <final_label>`, and keeps `<bead_id>` open (`bead_action: "keep"`). In `sase-bob/src/bob_sase/harvest.py` (`_map_research`), when `request.claim_source == "skill"`, `.final` recorded a `done` return, `<bead_id>` is still `in_progress`, and `<clan>.linker` has **host-settled with a verified `clan.canonical_report` (`file:explicit:<id>` for `research:<YYYYMM>/<name>/<name>.md` owned by `<clan>.linker`)**, `SaseBeads` records the augmented return citing `<clan>.linker`'s verified `clan.canonical_report.ref` and closes `<bead_id>` `done` before transitioning the note to `Review`. Host verification remains 100% strict (missing or non-canonical `.linker` registration still maps to `Failed · report not registered`).

[The research-closure diagram](#figure-research-closure) contrasts how the macro would have the linker cite and close the bead while the skill path would leave closure to `harvest` after host verification.

<div id="figure-research-closure">

```mermaid
---
title: "Who closes a research bead in the proposal?"
accDescr: "For either proposed path the host must verify the settled linker's canonical report. The macro instructs the linker to close the bead. For the skill, harvest adds the verified reference and closes the open bead."
config:
  flowchart:
    rankSpacing: 10
    nodeSpacing: 12
    wrappingWidth: 242
---
flowchart TD
  ROUTE{{"`**Which claim path?**`"}}
  MAC["`**Lead leaves bead open**<br/>Linker gets close steps`"]
  SKI["`**Lead returns done**<br/>Keeps bead in progress`"]
  SEND["`**Linker delivery steps**<br/>Cite snapshot and close`"]
  PUB["`**Linker publishes**<br/>No Bob instructions`"]
  CHECKM{{"`**Canonical report verified?**`"}}
  CHECKS{{"`**Canonical report verified?**`"}}
  ADD["`**Harvest adds citation**<br/>Closes bead as done`"]
  FAIL["`**Failed**<br/>Report not registered`"]
  OK["`**Review**<br/>Report verified`"]
  ROUTE -.->|"#bob macro"| MAC
  ROUTE -.->|"/bob_task_bead skill"| SKI
  MAC -.-> SEND
  SKI -.-> PUB
  SEND -.->|"Linker settled"| CHECKM
  PUB -.->|"Linker settled"| CHECKS
  CHECKM -.->|"Yes"| OK
  CHECKM -.->|"No"| FAIL
  CHECKS -.->|"No"| FAIL
  CHECKS -.->|"Yes"| ADD
  ADD -.-> OK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class MAC,SKI,SEND,PUB,ADD,OK focus
  class ROUTE,CHECKM,CHECKS decision
  class FAIL risk
  class MAC,SKI,SEND,PUB,ADD,ROUTE proposed
```

_Either path requires the linker’s verified report for Review, but only the skill path leaves closure to harvest._

</div>

**Broken `-e` flag syntax in `sase/src/sase/bead/work_research.py:421,443` (`cdx` reproduction verified):**

Both rendered research delivery templates emit `-e <file:explicit:<id>> research:<YYYYMM>/<name>/<name>.md`. Because `register_bead_return_parser` (`parser_bead_lifecycle_state.py:310`) defines `-e/--evidence` with `action="append"` (one argument per `-e`), passing two positional values after a single `-e` exits 2. Fix both templates to repeat `-e`: `-e <file:explicit:<id>> -e research:<YYYYMM>/<name>/<name>.md`.

### The multi-machine writer wall

Running across `athena`, `apollo`, and `kellys_mbp` exposes a host-pinning boundary:

- `chezmoi/home/dot_config/bob/config.yml:65` pins `agents.writer: athena`, `dispatch.sqlite` and `bob_dispatch.dispatch_tick` run only on `athena` (`sase_athena.yml:24–27`), and `host_completion.lookup` scans only local `~/.sase/projects/` (`decisions:agents-sync-publish-only`). Yet `sase.md` Work Logs (`apollo agent`, `athena agent`) and this swarm itself show Bryan routinely launches interactive agents on `apollo` as well as `athena`.
- **Crucial nuance between `#bob(...)` and mid-turn skill bind off-writer (`cdx` + `grk`):** On `apollo`, `#bob(...)` has host post-steps (`record_step` and `failure_step` in `macro_steps.py:253`), so an `origin: bind` fallback created by `#bob(...)` **does** settle to `review` / `failed` when the `apollo` turn ends. By contrast, a mid-turn `sase bob bind` called from a skill has **no post-step** on `apollo` (where no `bob_dispatch` refresh tick runs), leaving an `origin: bind` note stuck at `running` indefinitely!
- **Resolution:**
  - **Phase 1 (this implementation):** Full `origin: dispatch` parity on `athena`. On non-writer hosts (`apollo`, `kellys_mbp`), `#bob(...)` degrades fail-open to `origin: bind` (settled by its own local post-step, with an explicit warning that Agent Card actions require `athena`), whereas `sase bob claim` invoked by `/bob_task_bead` returns a structured `skipped` / `not_writer` status (`exit 0` with `"status": "skipped", "reason": "not_writer"`, or `exit 2` without `--if-writer`) and **writes nothing** rather than stranding an unrefreshed `running` note.
  - **Phase 2 (tracked follow-up epic/bead aligned with `^better-bob`):** Extend the already-enabled Tailscale `service.procs.gateway` (`sase_athena.yml:226`, `sase_apollo.yml:14`) with an authenticated `bob/claim` writer RPC to `athena` plus remote `host_completion` observation keyed by `(origin_host, worker_agent, run_key)` so `athena` remains the sole Bob vault writer while `apollo` and `kellys_mbp` runs get full `origin: dispatch` cards.

## Justified adjustments to the requirements

All eight adjustments below modify or sharpen `sase.md#^bob-task-bead-skill` and should be treated as part of the plan specification.

### Claim surfaces and eligibility

- **R1 — Dual surfaces, one backend (upgrade `#bob(...)` as primary; `/bob_task_bead` as prose fallback):** Build `sase bob claim` once in `sase-bob`. Wire `#bob(<locator>)` to call it deterministically at launch on the writer host, and ship `/bob_task_bead` as the fallback skill for explicit prose prompts that omitted `#bob(...)`. Optionally add a `Cmd+Y, b` Obsidian copy template (`#bob({note_name}:{block_id})`) in `chezmoi/home/dot_config/bob/config.yml` alongside `Cmd+Y, t`.
- **R2 — Narrow "explicitly related" to "explicitly assigned as this run's deliverable":** `/bob_task_bead` may claim **only** when the user's prompt names one specific anchored Bob task (`^block-id`, `[[note#^id]]`, `note:id`, or `"the ^id task in the <path> file"`) **and** instructs the agent to deliver that task (implement it, plan it, or deliver a requested research report for it). Background context links, examples, dependency references, vault search hits (`decisions:corpus-before-mechanism`), and meta-prompts (such as researching *how* to implement a task without delivering the task itself) **must not claim**.

[The fallback-eligibility diagram](#figure-fallback-eligibility) traces the proposed gates when `#bob(...)` is absent, showing how `/bob_task_bead` would require one explicit delivery assignment and restrict research swarms to their lead.

<div id="figure-fallback-eligibility">

```mermaid
---
title: "When could an agent try /bob_task_bead?"
accDescr: "The proposed fallback is for a root agent with one explicitly assigned anchored task and no Bob macro. In a research swarm only the lead can use it."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 228
---
flowchart TD
  MAC{{"`**Prompt uses #bob?**`"}}
  M["`**Use the macro**<br/>Skip the skill`"]
  TASK{{"`**One anchored task?**`"}}
  NO["`**Skip the skill**<br/>No unique target`"]
  ASSIGN{{"`**Assigned for delivery?**`"}}
  CONTEXT["`**Skip the skill**<br/>Context only`"]
  ROOT{{"`**Who is acting?**`"}}
  HELP["`**Skip the skill**<br/>No claim here`"]
  TRY["`**Proposed fallback**<br/>Try sase bob claim`"]
  MAC -.->|"Yes"| M
  MAC -.->|"No"| TASK
  TASK -.->|"No"| NO
  TASK -.->|"Yes"| ASSIGN
  ASSIGN -.->|"No"| CONTEXT
  ASSIGN -.->|"Yes"| ROOT
  ROOT -.->|"Helper or other<br/>research member"| HELP
  ROOT -.->|"Solo root or<br/>research lead"| TRY
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class MAC,TASK,ASSIGN,ROOT decision
  class M,NO,CONTEXT,HELP muted
  class TRY outcome
  class MAC,TASK,ASSIGN,ROOT,M,NO,CONTEXT,HELP,TRY proposed
```

_Only a root agent explicitly assigned one anchored task without the macro could try the skill, with research swarms restricted to their lead._

</div>

### Trust boundaries and host-side identity

- **R3 — Keep `task(bob)` `agent_creatable: false` and forbid raw vault/bead writes:** Agents never call `sase bead create -T "task(bob)"`, `bob agents bind`, `bob agents update`, or edit `~/bob` Markdown files. `sase bob claim` is the sole write entrypoint so `WorkerSnapshot.of` sanitization, `leaks_links()` safety, and `public_ok` / `private_sources` / `store_unknown` privacy gates remain strictly fail-closed.
- **R4 — Preserve `<bead_id>` as note stem and chip/card identity; decouple `worker_agent` in Ledger v7:** Because an already-running SASE agent (`1o3`, `research.9p.final`) cannot rename its live session to `<bead_id>`, keep `agents/<YYYY>/<bead_id>.md` as the Agent Note stem and chip/card header while storing `worker_agent` (and `worker_run`) in [Ledger v7](#ledger-schema-and-api-additions-in-sase-bob) so `harvest` and `reactions` track the real session.
- **R5 — Split safety gates from autonomous-intake throttles:** Keep privacy/exposure checks (`store_unknown`, `private_sources`, `public_ok`), closed-lane refusal, `prj_line` / `gmail` / `recurring` refusal, active hard `trips`, and **same-project route equality** (`route.project == current_sase_project`, required because `cli_work_from_plan_project.py:129` forbids cross-project `parent_bead`) strictly fail-closed. Bypass autonomous `dispatch.enabled`, `dispatch_ok` (consistent with `^better-bob`), `daily_cap`, and `unreviewed_hold` because a human already launched the worker. Allow `[?]` tasks blocked only by `date`/`priority` (tickler pull-ins) while refusing `dep`-blocked tasks.

### Lifecycle escalation and rollout boundaries

- **R6 — Seamless `direct -> plan` escalation in `harvest`:** If an ad-hoc agent claims with `mode=direct` and later decides mid-turn to invoke `/sase_plan` and propose a child epic (`parent_id == request.bead_id`), [`harvest._map_enforced`](#harvest-and-reactions-updates-in-sase-bob) must check `issue_tree` for a child `plan` bead and delegate to `_map_plan` (`Epic · k/n` + delegated parent close) instead of falsely marking the settled planner turn `Failed · ended without a return`.
- **R7 — Ship `/bob_task_bead` from the `sase-bob` plugin with zero public `sase` core-memory tax:** Author [`src/bob_sase/skills/bob_task_bead.md`](#macro-upgrade-and-fallback-skill-in-sase-bob) (`skill: true`) in `sase-bob` (discovered automatically via `sase_macros` `load_skills_from_plugins()`, matching `sase-research-artifacts`'s `mermaid_diagrams.md` precedent, and deployed via `sase skill init` after landing). Add **nothing** to `sase`'s public `sase/memory/` (`AGENTS.md`); rely on the skill's frontmatter `description:` in the skill catalog (plus at most one line in personal home memory if desired).
- **R8 — Explicit v1 writer-host boundary + Phase 2 gateway follow-up:** Deliver full `origin: dispatch` parity on `athena` in v1 with clean [non-writer behavior](#the-multi-machine-writer-wall) (`#bob` manual bind fallback; `/bob_task_bead` clean no-op `not_writer` report), and file a dedicated Phase 2 bead for cross-host `gateway` claim/completion RPC from `apollo` and `kellys_mbp`.

## Recommended solution and implementation blueprint

### Changes in sase

1. **Shared assigned-bead resolver (`src/sase/bead/assigned_near_miss.py` or `src/sase/bead/assigned_bead.py`):**
   - Standardize assigned-bead lookup order: `SASE_PHASE_BEAD_ID` -> `SASE_BEAD_ID` -> `agent_meta.json["phase_bead_id"]` -> `agent_meta.json["bead_id"]`.
   - Wire this helper into the four sites that currently inspect only `os.environ.get("SASE_BEAD_ID")`:
     - `src/sase/finalizers/_declaration_context.py:322` (`_assigned_bead_context`) — enables `/sase_final` `bead_action` and `close_requires_return` preflight on attached turns.
     - `src/sase/main/stitch_create_handler.py:14` — stamps `BEAD=` commit tags on commits made after claiming.
     - `src/sase/artifact_cli/create.py:219` — defaults `sase artifact create -b` to the claimed bead.
     - `src/sase/commit_instructions.py:48`.
2. **Atomic one-way turn-binding helper (`src/sase/agent/bead_binding.py`):**
   - Provide `bind_turn_bead(artifacts_dir: Path, bead_id: str)` that acquires an exclusive file lock around `agent_meta.json`, refuses if `SASE_BEAD_ID`, `SASE_PHASE_BEAD_ID`, `SASE_EPIC_BEAD_ID`, or an unequal `meta["bead_id"]` / `phase_bead_id` / `epic_bead_id` is already present, returns idempotently if `meta.get("bead_id") == bead_id`, and atomically writes `meta["bead_id"] = bead_id`.
3. **Fix `-e` parser bug in `src/sase/bead/work_research.py:421,443`:**
   - Repeat `-e` for the second evidence ref (`-e <file:explicit:<id>> -e research:<YYYYMM>/<name>/<name>.md`) and add a unit test that passes the rendered command through `register_bead_return_parser`.

### Ledger schema and API additions in sase-bob

1. **Ledger Schema v7 (`src/bob_sase/ledger/schema.py`, `rows.py`, `store.py`):**
   - Add migration `_V7` on `requests`:
     - `worker_agent TEXT` (`NULL` for tag-intake requests where worker name equals `bead_id`; set to the live SASE session name, e.g. `1o3`, for direct/plan claims).
     - `worker_run TEXT` (`NULL` for tag-intake requests; set to the claiming run's `artifacts_dir.name` timestamp so liveness/completion cannot confuse a later run that reuses a short name).
     - `claim_source TEXT NOT NULL DEFAULT 'intake'` (`intake` | `macro` | `skill` | `cli`).
   - Update `Ledger.reserve` (or add `reserve_attached`) to accept `debit_budget: bool = True`, `claim_source: str = "intake"`, `worker_agent: str | None = None`, `worker_run: str | None = None`.
   - Guard `draft.py` and `launch_gate.py` to skip `request.claim_source != "intake"` so attach rows never enter tag-drift holds, launch gates, or approved-launch grants.
2. **Sase API additions (`src/bob_sase/sase_api.py`):**
   - Add `SaseBeads.assign_in_progress(project, bead_id, *, assignee)` (atomically moves a freshly drafted `open` `bob` bead to `status="in_progress"` with `assignee=assignee` and publishes).
   - Add `SaseBeads.complete_verified_research(project, bead_id, *, canonical_ref)` for the `/bob_task_bead` research-linker handoff when `.final` recorded a `done` return and `.linker` settled with a host-verified canonical `file:explicit:<id>`.
   - Expose `bind_turn_bead` through `sase_api.py` with a `contract` test against installed `sase`.

### Guarded claim engine in sase-bob

In `src/bob_sase/claim.py` and `cli.py`, add the guarded `sase bob claim` engine:

```bash
sase bob claim <locator> [--mode auto|direct|plan|research] [--dry-run] [-f text|json]
```

Steps (writer-locked via `open_ledger` on `agents.writer`; `--dry-run` executes steps 1–4 read-only):

1. **Caller verification:** Resolve `LaunchFacts` from `$SASE_ARTIFACTS_DIR` / `$SASE_AGENT_NAME`. Verify the caller matches a real live local agent record in `SaseAgents.lookup`, is not a detectable native subagent helper (`decisions:helpers-return-roots-declare`), and has no conflicting `SASE_BEAD_ID` / `phase_bead_id` / `epic_bead_id` / `bead_id`. For `clan_tribe == "research"`, if `claim_source == "skill"` and `agent != f"{clan}.final"`, return structured `{"status": "skipped", "reason": "research_swarm_non_lead"}` without mutating.
2. **Writer capability check:** Verify `host_slug()` matches Bob's configured `agents.writer` before drafting any bead (`cdx` invariant: never publish an orphan bead before discovering `not_writer`). Off-writer, return structured `{"status": "skipped", "reason": "not_writer"}` (exit 0 with `--if-writer`, exit 2 otherwise).
3. **Task read, routing, and privacy checks:** Read `line = bob.request_for_task(locator)`. Refuse closed tasks, `prj_line`, `gmail`, `recurring`, and `dep`-blocked tasks (permit `date`/`priority` `[?]` tasks). Route via `scan.route_task`, require `route.project_key == current_project_key`, run fail-closed exposure checks (`store_unknown`, `private_sources`, `public_ok`), and refuse on active hard `trips`.
4. **Exclusivity & generation lineage:** Anchor (`bob.anchor` when unanchored) and check both `ledger.current_request(anchor)` and `line.agent_links`. If the current live generation already belongs to this `(worker_agent, worker_run)` (or `lead_agent` for the same research clan), return `already_attached` idempotently. If another live generation or unexplained active `line.agent_links` entry exists, refuse (`conflict`) without mutating. If a terminal generation exists, chain `generation = prev.generation + 1` with `supersedes = prev.request_id` and `--supersedes <prev_stem>`.
5. **Atomic attach without scheduling:** Reserve Ledger v7 row (`claim_source`, `worker_agent`, `worker_run`, `debit_budget=False`) -> draft sanitized `bob` bead (`WorkerSnapshot.of`, `enforced=True`, `delegated_parent_close=True`) -> set bead `in_progress` with `assignee` -> call `bob.claim(..., mode=resolved_mode, expect=line.digest, supersedes=...)` (no blind digest retry) -> transition ledger `CLAIMED -> LAUNCHED` -> stamp `agent_meta.json["bead_id"]` via `bind_turn_bead` -> write initial `bob agents update --origin dispatch --state running` (`host`, `model`, `launched_at`, `observed_at`) so the Obsidian chip shows `● Running` immediately.
6. **Return actionable JSON:** Include `status` (`attached` | `already_attached` | `skipped` | `conflict` | `refused`), `bead_id`, `mode`, `note_stem`, and mode-specific delivery instructions (never echoing raw vault task text).

[The claim-retry diagram](#figure-claim-retry) traces how the proposed claim would reuse a matching run or research lead, refuse conflicting links, and check the task digest for first and successor claims.

<div id="figure-claim-retry">

```mermaid
---
title: "How would Bob protect a task link on retry?"
accDescr: "Under the dispatch lock, check the current request and active links. Reuse a matching claim, reject a conflict and check the original task digest for either type of new claim."
config:
  flowchart:
    rankSpacing: 10
    nodeSpacing: 12
    wrappingWidth: 238
---
flowchart TD
  READ["`**Proposed claim**<br/>Check links under lock`"]
  LIVE{{"`**Active claim or link?**`"}}
  SAME["`**Already attached**<br/>Reuse claim`"]
  STOP["`**Conflict**<br/>Keep existing link`"]
  PRIOR{{"`**Prior request ended?**`"}}
  NEXT["`**Next generation**<br/>Cite the prior request`"]
  MATCH{{"`**Task digest unchanged?**`"}}
  WRITE["`**Claim the task**<br/>Link the running agent`"]
  EDIT["`**Concurrent edit**<br/>Stop on mismatch`"]
  READ -.-> LIVE
  LIVE -.->|"Same run or<br/>research clan lead"| SAME
  LIVE -.->|"None"| PRIOR
  LIVE -.->|"Other owner or<br/>unexplained link"| STOP
  PRIOR -.->|"Yes"| NEXT
  PRIOR -.->|"No, first claim"| MATCH
  NEXT -.->|"Successor claim"| MATCH
  MATCH -.->|"Yes"| WRITE
  MATCH -.->|"No"| EDIT
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class READ,NEXT,SAME,WRITE focus
  class LIVE,PRIOR,MATCH decision
  class STOP,EDIT risk
  class READ,LIVE,SAME,STOP,PRIOR,NEXT,MATCH,WRITE,EDIT proposed
```

_A matching claim can be reused, but a conflicting link or a changed task must stop the write without a blind retry._

</div>

### Harvest and reactions updates in sase-bob

In `src/bob_sase/harvest.py` and `reactions.py`:

- Resolve `_worker_agent_for(request)` as `request.worker_agent or request.bead_id` for `direct` and `plan` lookups in `harvest.py` (lines 254, 698, 1039) and `reactions.py:271` (`_worker_live`), checking `worker_run` when present so later name reuse cannot spoof an older generation.
- In `harvest._map_enforced`: before failing a settled turn whose `bob` bead is still open, inspect `issue_tree` for a child `plan` bead (`parent_id == request.bead_id`); if found, delegate to `_map_plan` (upgrading `mode` to `"plan"` in the ledger).
- In `harvest._map_research`: support the skill-claimed `.final` -> `.linker` completion handoff [described above](#research-swarm-seams-uncovered-during-consolidation).
- Notice `reactions._redo` (`Request changes`) requires no special hack: if Bryan clicks `Request changes` on a claimed task in a project outside `dispatch_ok`, `recheck_destination` naturally holds the new autonomous redo generation as `not_dispatchable` rather than auto-launching in an unapproved project.

### Macro upgrade and fallback skill in sase-bob

In `src/bob_sase/macros/bob.yml`, `macro_steps.py`, `prompt.py`, and `skills/bob_task_bead.md`:

- `#bob(<locator>)`: add optional `mode` input (`auto` default). On `agents.writer` with `enforcement.enabled`, `bind_step` calls `claim_for_running_agent(source="macro")` (supporting early clan-lead claim + `.linker` delivery instructions in research swarms), renders `<bead_id>` delivery instructions into `### Bob task`, and makes `record_step` / `failure_step` no-ops when `origin == "dispatch"` so post-steps never race `harvest`. Off-writer, degrade fail-open to Epic 1's `origin: bind`.
- `/bob_task_bead` (`src/bob_sase/skills/bob_task_bead.md`, `skill: true`): keep the standing `description:` crisp (*"Use ONLY when the user explicitly assigns this agent one specific anchored Obsidian Bob task to deliver and `#bob(...)` was not used; attaches a tracking `bob` bead and Obsidian Agent Card via `sase bob claim`"*), start with `sase skill use bob_task_bead --reason "Attach assigned Bob task"` (without putting private vault text in `--reason`), run `sase bob claim "<locator>" --mode auto --if-writer -f json`, and follow the returned `<bead_id>` delivery contract (`sase bead return` + `/sase_final` `bead_action: "close"` or `sase bead close` on no-code turns; `/sase_plan` for plans; `.final` return + `bead_action: "keep"` when `.linker` follows).

## Open questions with recommended defaults

Recommended defaults for `research.9p.plan`:

| Open question | Options | Recommended default | Why |
| --- | --- | --- | --- |
| **1. Skill name** | `/bob_task_bead` (requested in `^bob-task-bead-skill`) vs. `/bob_claim` (`grk` proposal) | **`/bob_task_bead`** | Matches Bryan's task title and mental model ("get a `bob` task bead for this run"), while the skill's first rule explicitly forbids `sase bead create -T "task(bob)"` and routes exclusively through `sase bob claim`. |
| **2. Require `project in dispatch_ok` for `sase bob claim`?** | Require `dispatch_ok` vs. require only valid route + privacy (`public_ok` / private store) | **Do NOT require `dispatch_ok` for `claim`** | A human already launched the agent; aligns directly with `sase.md#^better-bob` (*"Only automatic bead creation, and the agent launch that this triggers, should require the area/project to be specified in config"*), while `Request changes` redo still enforces `dispatch_ok` before any autonomous launch. |
| **3. Upgrade `#bob(...)` in the same epic or leave `#bob(...)` on `origin: bind`?** | Upgrade `#bob(...)` alongside `/bob_task_bead` vs. skill-only | **Upgrade `#bob(...)` in the same epic** | Shares 95% of `claim.py`, retires the `origin: bind` UX cliff on `athena`, solves `#research_swarm` immediate `● Running` + `.linker` delivery deterministically, and preserves fail-open `origin: bind` fallback off-writer. |
| **4. Non-writer host (`apollo`, `kellys_mbp`) behavior in v1** | Build Tailscale gateway RPC in v1 vs. explicit v1 boundary + Phase 2 gateway bead | **Explicit v1 boundary + file Phase 2 gateway bead** | Keeps this epic focused and safe across `sase` + `sase-bob` without blocking on cross-machine federation wire changes; off-writer `#bob(...)` still settles via its local post-step, and `/bob_task_bead` skips cleanly (`not_writer`) without stranding a permanently `running` note. |
| **5. Add a `Cmd+Y, b` `#bob(...)` template to `bob/config.yml`?** | Add `key: b` (`#bob({note_name}:{block_id})`) alongside `key: t` vs. touch no dotfiles | **Keep `sase` / `sase-bob` epic self-contained; note `key: b` as an optional chezmoi tweak** | Avoids cross-repo dotfile deployment coupling during the epic while giving Bryan an optional one-keystroke deterministic `#bob(...)` copy shortcut whenever he wants it. |
| **6. Scheduled / blocked `[?]` tasks** | Refuse all `[?]` tasks vs. allow `date`/`priority`-scheduled `[?]` tasks and refuse `dep`-blocked tasks | **Allow `date`/`priority` `[?]` tasks; refuse `dep`-blocked tasks** | Bryan routinely pulls scheduled tickler tasks forward when launching from SASE, whereas dependency-blocked tasks have unmet prerequisites. |

## Verification and rollout plan

1. **Unit & contract tests in `sase`:**
   - Assigned-bead fallback across `_declaration_context.py`, `stitch_create_handler.py`, `artifact_cli/create.py`, and `plan_propose_handler.py` when `SASE_BEAD_ID` is unset and `agent_meta.json["bead_id"]` is bound mid-turn via `bind_turn_bead` (including idempotent replay and conflict refusal when a different bead is already bound).
   - Parser test executing the rendered `sase bead return` commands from `work_research.py` through `register_bead_return_parser` (`-e <ref1> -e <ref2>`).
2. **End-to-end & safety tests in `sase-bob` (extending `tests/e2e/test_real_sase_*.py`):**
   - **Zero mutation on refusal:** unknown/ambiguous locator, closed task, `dep`-blocked task, `prj_line`, cross-project mismatch, private vault source targeting unapproved public 🌐 store (sentinel leak check across bead store, diagnostics, and journal), existing foreign agent link, already-bound agent, non-lead swarm researcher, and `not_writer` host.
   - **Zero double-launch & idempotent replay:** race `sase bob claim` against a `bob_dispatch` tick (including simulated crash between `draft` and `LAUNCHED`), asserting one generation, zero `daily_cap` debit, zero gates/grants staged, one `in_progress` `bob` bead (`assignee == worker_agent`), one `origin: dispatch` Agent Note, and zero duplicate workers.
   - **Mode-complete truthful `Review`:**
     - Direct claim -> `sase bead return` -> `/sase_final` `bead_action: "close"` -> `Review` with interactive Agent Card (`Accept`, `Request changes`, `Drop`) and Agents Dash visibility; finalizer failure or missing return -> `Failed`.
     - Direct claim escalating mid-turn to `/sase_plan` child epic -> seamless `harvest` upgrade to `_map_plan` (`Epic · k/n`) -> land-agent return + delegated parent close -> `Review`.
     - `#research_swarm` (`linker=true`) via both `#bob(...)` and `.final` `/bob_task_bead` -> `<clan>.linker` registers canonical `research:YYYYMM/<name>/<name>.md` -> verified `report_artifact` -> `Review` (and missing `.linker` registration -> `Failed · report not registered`).
3. **Rollout order:**
   - Land `sase` assigned-bead resolver + `bind_turn_bead` + `work_research.py` `-e` fix first.
   - Land `sase-bob` Ledger v7 + `sase bob claim` + `harvest`/`reactions` `worker_agent` & `direct -> plan` support + upgraded `#bob(...)` + `skills/bob_task_bead.md`.
   - Once `sase-1yx.9` (Rollout-4) is live on `athena` and the updated `sase` / `sase-bob` are installed via an install gate (`decisions:global-install-is-human-only`), preview with `sase skill init --diff` and deploy `/bob_task_bead` from the clean, landed revision (`generated_skills.md`), then file the Phase 2 cross-host gateway claim bead via `/sase_new_task`.

## Sources and governing decisions

- **Bob vault tasks (read via `bob query` and `bob agents requests`):** `sase.md#^bob-task-bead-skill` and `sase.md#^better-bob`.
- **Umbrella epic and plan (audited reads):** `sase-1yx` (`sase bead read sase-1yx`) and `plan:202612/bob_loop_umbrella.md` (`sase artifact read`).
- **Independent swarm reports consolidated (audited reads):**
  - `research:202612/bob_task_claim_and_evidence__cdx.md` (`file:explicit:a9af8068338e65b94d87b8c4`)
  - `research:202612/bob_task_bead_claim_skill__grk.md` (`file:explicit:332a38c732460ecd4178bce9`)
  - `research:202612/bob_task_bead_skill__gem.md` (`file:explicit:f8a5ba4ea316eb63db834684`)
- **Governing SASE decisions (`sase memory read`):** `decisions:goals-host-binds`, `decisions:host-owned-completion`, `decisions:handoffs-end-through-host-completion`, `decisions:helpers-return-roots-declare`, `decisions:agents-sync-publish-only`, `decisions:plugin-commands`, `decisions:rust-core-required`, `decisions:corpus-before-mechanism`, `decisions:global-install-is-human-only`, `decisions:gates-never-block`.
- **Repositories and key modules inspected via `/sase_repo`:**
  - `sase`: `src/sase/finalizers/_declaration_context.py`, `src/sase/finalizers/commit_expectation_facts.py`, `src/sase/main/plan_propose_handler.py`, `src/sase/main/parser_bead_lifecycle_state.py`, `src/sase/bead/assigned_near_miss.py`, `src/sase/bead/cli_work_task.py`, `src/sase/bead/work_research.py`, `src/sase/bead/_stranded_facts_beads.py`, `src/sase/agent/host_completion.py`, `src/sase/workflows/commit/bead_hooks.py`, `src/sase/dispatch/federation/_facade.py`.
  - `sase-core`: `crates/sase_core/src/bead_action/policy.rs`, `crates/sase_core/src/bead/mutation/close_remove.rs`, `crates/sase_core/src/stranded_work/classify.rs`.
  - `sase-bob`: `src/bob_sase/sase_api.py`, `src/bob_sase/harvest.py`, `src/bob_sase/enforcement.py`, `src/bob_sase/draft.py`, `src/bob_sase/reactions.py`, `src/bob_sase/macro_steps.py`, `src/bob_sase/macros/bob.yml`, `src/bob_sase/fanout.py`, `src/bob_sase/launch.py`, `src/bob_sase/tick.py`, `src/bob_sase/ledger/schema.py`, `src/bob_sase/ledger/states.py`.
  - `bob-cli`: `src/native/agents/bind.rs`.
  - `bob-plugins`: `plugins/bob-ledger-tools/src/142n-agent-card-model.js`, `plugins/bob-ledger-tools/src/244a-plugin-agents-dash-model.js`.
  - `sase-research-artifacts`: `src/sase_research_artifacts/xprompts/research_swarm.md`.
  - `chezmoi`: `home/dot_config/bob/config.yml`, `home/dot_config/sase/sase.yml`, `home/dot_config/sase/sase_athena.yml`, `home/dot_config/sase/sase_apollo.yml`.
