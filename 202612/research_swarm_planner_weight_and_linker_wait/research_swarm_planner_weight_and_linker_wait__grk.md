# Give `.plan` quarter-weight, and stop the linker waiting on `.final` once `.image` runs

> **Research query:** What is the best way to implement `^improve-research` in `~/bob/sase.md`? Critique the plan. Is it a good idea? Would a different approach be better? Call out justified requirement adjustments, and end with a recommended solution.

![When an image agent runs, the linker should wait only on the image agent.](linker_wait_dag__grk.png)

*Figure: waiting on `.image` already sequences the lead. The extra `.final` wait exists so `wait.artifacts` still names the lead report. mermaid-cli 12.0.0, PDF-mirroring config; measured 689.328 × 577 px, fit 94.7%.*

![A 0.25 planner weight leaks into the coder unless `--code` stamps a fresh claim.](plan_chain_weight__grk.png)

*Figure: three Python copies plus a core `parent_timestamp` walk carry 0.25 into `--code`. The coder must stamp a fresh owner key and an explicit worker weight. mermaid-cli 12.0.0, PDF-mirroring config; measured 580.836 × 505 px, fit 100%.*

**Date:** 2026-12-08
**Researcher:** grk (`research.69.grk`)
**Task:** `^improve-research` — *Improve the `#research_swarm` macro!*
**Snapshot:** sase `af4254f967`; `sase-research-artifacts` `b59d7bf`; sase-core `fa74d83e`; prior report `research:202612/research_swarm_plan_companion/research_swarm_plan_companion.md`. Independent of peer swarm reports.

---

## Bottom line

**Build both items. They are independent, they are both good ideas, and neither is a plugin-only tweak.**

1. **Planner weight 0.25** is right, and **the coder does not already isolate that weight.** `_plan_queue` omitting `w=0.25` is a workaround from `^plans-in-research-swarms`. Inheritance is real across the plan gate and into `--code`. Generalized host support is required before the plugin may put `w=0.25` on `.plan`.
2. **Dropping the linker's `.final` wait when `.image` runs** is right for the wait DAG. It does not speed the happy path (`.image` already waits on `.final`). It *does* remove the only `wait.artifacts` producer that currently names the lead report, so the linker identification contract has to move first.

**Recommended solution, in landing order:**

1. In **sase**, when constructing a plan-chain `--code` successor: do not copy the planner's `queue_weight` / `queue_weight_explicit` / `runner_claim_owner_key`; stamp a **fresh** `runner_claim_owner_key` (this member's artifacts directory); set **explicit** worker weight **1.0**. Optionally add a sase-core plan/gate → code claim break as defense in depth (`decisions:rust-core-required`).
2. In **sase-research-artifacts**, after that host behavior exists: point `.plan` at the same `#_queue` as everyone else (`w=0.25`). Delete `_plan_queue`.
3. In the same plugin change: when `run_visual` or `audio` is on, the linker waits on `.image` and/or `.audio` only. Linker-only still waits on `.final`. Image and audio set `sase var set lead_report=<research:label>`. The linker finds the lead report from that var (then `diagrams.source_ref`, then a sibling `__final.md` path). Do not make `wait.artifacts` transitive.

Do not bake coder weight 4 into this task (`^plan-coder-weights` is a later, per-project config). Do not land plugin `w=0.25` on `.plan` before the host reset.

---

## Is this a good idea?

**Yes.** The two bullets in `^improve-research` name real defects, and the user's instincts about both are correct.

**Weight.** Every non-planner swarm member already authors `%q(1.5x, w=0.25)`. The planner is a swarm member that reads a report and proposes a plan. Admitting it at 1.0 while researchers sit at 0.25 over-counts the planning turn by 4× relative to its siblings. The 1.0 was never a product choice about planners; it was a fence against leaking 0.25 into the coder. Once that fence lives in the host, the planner should share `#_queue`.

**Wait graph.** `%wait:research.{@1}.final` on an exact clan member defaults to **turn / member** scope in sase-core (`WaitReferenceKind::ExactMember` → `WaitTarget::Turn`, `WaitScope::Member`). `#fork:research.{@1}.final` on `.image` / `.audio` injects chat and a wait; it does **not** make those agents session children of the lead. They remain clan siblings. So the linker's extra `%wait:research.{@1}.final` is a second member-wait on a producer that `.image` has already sequenced. The TUI still lists it. `wait.artifacts` still keys on it. That is clutter with a hidden contract, not a second ordering constraint.

**The plan as written is incomplete, not wrong.** "Make sure the coder does not inherit" is the load-bearing half of bullet 1, and it is a sase (plus maybe sase-core) change. "Waiting for `.image` is enough" is true for **ordering** and false for **discovery** until the linker stops requiring `wait_name=research.{@1}.final`.

I would still take this approach. I would not try to keep the work inside the plugin, I would not make `wait.artifacts` walk producers, and I would not treat the wait change as a latency win.

---

## Justified requirement adjustments

Call these out in the implementation plan as `decisions:`.

| Adjustment | Why |
| --- | --- |
| **Host-first (or one coordinated PR).** Plugin `w=0.25` on `.plan` before the `--code` reset re-opens the leak `_plan_queue` was written to close. | `^plans-in-research-swarms` already documented the leak. |
| **Stamp explicit coder weight 1.0, and a fresh owner key.** Dropping inheritance alone is not enough: `inherited_lineage_weight` still walks `parent_timestamp` when the child weight is implicit. A copied owner key plus explicit 1.0 is `active-claim-weight-conflict`. | sase-core `candidate.rs` / `claims.rs`. |
| **Do not bake weight 4.** `^plan-coder-weights` wants plan/research at 1 and coder/phase at 4, per project. This task should leave `--code` at the default worker weight (1.0) behind a named helper that later reads config. | Separate scheduled task, 2026-12-16. |
| **Same DAG reduction for audio-only.** The user named the image case. Audio-only is the same shape: `.audio` already waits on `.final`, and the linker already waits on both. Drop `.final` there too. Linker-only (no image, no audio) still waits on `.final`. | Plugin line 343; tests `test_research_swarm_audio_opt_in_*`. |
| **Move lead-report discovery onto the companion var contract.** Do not make `wait.artifacts` transitive. Do not leave a leftover `%wait(..., target=turn)` on `.final`. | Exact-producer facade; diagrams/audio vars already exist. |
| **Unify `_plan_queue` into `_queue` once the host lands.** Two queue locals that differ only by weight will drift. | Plugin tests currently assert they differ. |

---

## How the swarm works today

Verified in `sase-research-artifacts` `src/sase_research_artifacts/xprompts/research_swarm.md` (`b59d7bf`).

Clan members: researchers `.cdx`/`.cld`/`.grk`/`.mus`/`.gem`, lead `.final`, optional `.image`, `.linker`, `.audio`, `.plan`.

Queue locals:

```jinja
_queue:      %q(..., w=0.25, ...)
_plan_queue: %q(...)   # no weight; documented as default 1.0
```

The `_plan_queue` description is explicit: *Planner admission uses the default weight 1.0 because weight is inherited through plan review and into the coder session that may follow.* Plugin docs and README repeat that. Tests pin it:

- `w=0.25` not in the planner segment
- `_plan_queue` content omits `w=`
- planner payload `queue_weight is None` (wire form for default 1.0)

Wait graph (visual + audio + plan):

```
researchers ──► .final ──► .image  ──► .linker
                    │         ▲            ▲
                    ├─────────┴────────────┘   extra .final wait
                    ├────────► .audio ──────┘
                    └────────► .plan           (no fork, own queue)
```

Linker line (template ~343):

```text
%wait:research.{@1}.final {% if run_visual %}%wait:research.{@1}.image {% endif %}{% if audio %}%wait:research.{@1}.audio {% endif %}#_queue
```

Linker identification (template ~397–400) requires **exactly one** `wait.artifacts` row with `wait_name` `research.{@1}.final` and label `research:<YYYYMM>/<name>/<name>__final.md`. That is why the extra wait exists.

`.image` and `.audio` both `%wait` and `#fork` the lead. `.plan` waits on the lead and does not fork. The linker never forks.

`wait.artifacts` is the exact-producer list for the names this agent waited on (`ArtifactContextProducerGroup`; `artifact_context_query_facade.py`: *does not accept an agent name filter or perform any agent-session/clan membership resolution*). Dropping the `.final` wait removes the lead report from that list.

Companion vars already used by the linker:

- `.image` / `#research/diagrams`: `sase var set diagrams` (includes `source_ref` of the lead)
- `.audio` / `#research/audio`: `sase var set audio`
- `#research/image` (infographic only): **no var at all**

So infographic-only is the discovery hole if the `.final` wait disappears and nothing else is added.

---

## Weight: the leak is real, and the plugin cannot close it

### Three Python copies

1. **`create_followup_artifacts`** (`run_agent_helpers_artifacts.py`) copies `inheritable_queue_weight(base_meta)` and `runner_claim_owner_key` onto every follow-up, including gate members and `--code`.
2. **Plan-gate member** (`gate_turn/member.py`) lists `queue_weight`, `queue_weight_explicit`, and `runner_claim_owner_key` in `_GATE_INHERITED_METADATA_FIELDS`, then writes them again after follow-up creation (`turns/member.py`).
3. **`_add_agent_session_metadata`** (`run_agent_directive_metadata_build.py`) copies the parent's weight unless the child already has `queue_weight_explicit is True`, and **always** copies `runner_claim_owner_key` when the parent has one.

`plan_followup_base_meta` (`run_agent_exec_plan_accept_models.py`) drops **only** `reasoning_effort`. Accepted-plan construction seeds `--code` from `live_plan_successor_meta` (the gate member) and then that function. Effort is isolated. Weight is not.

`inheritable_queue_weight` treats a positive stored weight as inheritable even when it was explicit on the parent, and returns it as **implicit** on the child (`explicit=False`). That is how lineage claim reuse keeps working for serial session members. It is also how 0.25 silently becomes the coder's effective weight.

### Core claim identity

sase-core `claim_lineage_inner` (`crates/sase_core/src/runner_capacity/claims.rs`):

1. Explicit `runner_claim_owner_key` → that claim.
2. Else walk `parent_timestamp`.
3. Else `serial_session` keyed by `agent_session`.

`inherited_lineage_weight` walks `parent_timestamp` even when a new owner key is present, and uses that weight when the child is **not** explicit (`candidate.rs`: `effective_weight = inherited_weight.unwrap_or(requested_weight)` unless `queue_weight_explicit`).

If `--code` keeps the planner's owner key and sets explicit 1.0 while the planner claim is still active at 0.25, admission is **`active-claim-weight-conflict`** (tested in `crates/sase_core/src/runner_capacity/tests/candidate.rs`). If `--code` drops the owner key and leaves weight implicit, lineage walk / session key reuses the 0.25 claim. The only combination that both **breaks the claim** and **occupies at worker default** is:

- fresh `runner_claim_owner_key` = this member's artifacts directory
- `queue_weight = 1.0`, `queue_weight_explicit = True`

### Where the behavior belongs

`decisions:rust-core-required`: shared backend that every frontend must match lives in sase-core. Claim accounting already does. Successor *metadata authorship* (what Python stamps on `--code`) is host orchestration in axe, next to `PLAN_CHAIN_CODER_SUFFIX` and `plan_followup_base_meta`.

**Must land in sase:** the `--code` stamp above. Put it in `plan_followup_base_meta` / `create_followup_artifacts` gated on `PLAN_CHAIN_CODER_SUFFIX` (or `agent_session_role == "code"`), after the artifacts directory exists so the owner key can be that directory's name (the fakey pattern: `runner_claim_owner_key == artifacts_dir.name`).

**Should land in sase-core, same change or immediately after:** a role-boundary so plan/gate → code does not `reuse_existing_claim` even if Python forgets the stamp. That is the litmus-test core piece. It is defense in depth, not a substitute for the Python stamp (implicit 1.0 still loses to `inherited_lineage_weight` without an explicit child weight).

**Must not land only in the plugin.** The planner has no hook into `--code` construction. Putting `w=1` in the planner prompt does not author the coder's `%q`. Custom `coder_prompt` is a plan-gate input, not a swarm default.

### Interaction with `^plan-coder-weights`

That later task wants configurable plan/research = 1, coder/phase = 4. This task should introduce a single named helper, e.g. `plan_chain_coder_queue_fields(base_meta, artifacts_dir) -> {queue_weight, queue_weight_explicit, runner_claim_owner_key}`, returning explicit **1.0** plus a fresh owner. The later task changes the helper's weight source to project config. Do not special-case `#research_swarm` in that helper.

---

## Wait: ordering is already satisfied; discovery is not

### Ordering

`.image` (and `.audio`) already `%wait:research.{@1}.final`. Exact-member default is **this member's turn**, not the lead's whole session. Once `.image` is done, `.final` has been done for the entire image run. The linker's extra `.final` wait cannot fire later than `.image`. Happy-path linker start time does not move.

The value of dropping it: a honest DAG, a TUI wait list that names the live producer, and `wait.artifacts` that matches what the linker actually waited on.

### Discovery

Today the linker is told: find exactly one `wait.artifacts` row with `wait_name=research.{@1}.final` and a `__final.md` research label. That row is present **because** the linker waited on `.final`. Remove the wait, and that instruction fails closed (zero matches → stop and report). That is the whole implementation risk.

Rejected options:

| Option | Why not |
| --- | --- |
| Make `wait.artifacts` transitive (include the waited producer's waits) | Broadens a documented exact-producer API; every waiter would see ancestor artifacts. `decisions:rust-core-required` plus `corpus-before-mechanism`: do not grow a query because one macro is awkward. |
| Keep a hidden `%wait:research.{@1}.final` | That *is* today's extra edge. The user asked to stop. |
| `%wait(research.{@1}.final, target=turn)` as a leftover | Exact-member default is already turn. Adding it back is the same edge. |
| `%wait(..., target=session)` on `.final` | Would wait the lead's session, not the image sibling, and still would not include image-produced artifacts. Wrong tool. |
| Have `.image` re-register the lead report | Duplicate durable snapshot of a file it did not write. |
| Clan scan / glob for the newest `__final.md` | The planner contract already forbids guessing. |

**Preferred contract:** the same companion-var pattern diagrams and audio already use.

- Image segment (infographic, diagrams, or both) ends with `sase var set lead_report --json` carrying the canonical `research:<YYYYMM>/<name>/<name>__final.md` label (and the `file:` snapshot ref if it has one). Infographic-only must do this; `#research/image` currently has no var.
- Audio does the same. `diagrams.source_ref` already stores the lead label when diagrams ran; keep it, and treat it as a fallback.
- Linker identification, in order:
  1. `agents[…].lead_report` from a waited `.image` or `.audio`
  2. `agents[…].diagrams.source_ref` when status is `ready`
  3. Any `wait.artifacts` `research:…__final.md` row (covers linker-only, which still waits on `.final`)
  4. Sibling path: directory of the infographic / diagrams manifest / narration script, file `__final.md`
  5. Else stop and report; never glob the newest report

`#research/plan` is unchanged: it still waits on `.final` and still uses `wait.artifacts`. This task must not break that.

### Proposed linker wait line

```jinja
{% if run_visual or audio %}
{% if run_visual %}%wait:research.{@1}.image {% endif %}{% if audio %}%wait:research.{@1}.audio {% endif %}
{% else %}
%wait:research.{@1}.final
{% endif %}#_queue
```

Failure semantics stay fail-closed: a crashed image or audio still parks the linker (existing "Wait dependency can never self-resolve" behavior). A completed image with no PNG still publishes without the infographic. A completed image that forgot `lead_report` falls through to sibling path, then stops.

---

## Figures (source)

<div id="figure-linker-wait">

```mermaid
---
title: "When an image agent runs, what should the linker wait on?"
accTitle: "Research swarm linker wait graph"
accDescr: "Today the linker waits on both the lead and the image agent. The proposed graph waits only on the image agent, which already waits on the lead."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 240
---
flowchart TB
  subgraph TODAY["Today"]
    direction TB
    TF["`**.final lead**<br/>Registers the report`"]
    TI["`**.image**<br/>Waits on the lead`"]
    TL["`**.linker**<br/>Needs wait.artifacts`"]
    TF -->|"then"| TI
    TI -->|"then"| TL
    TF -.->|"also waits"| TL
  end
  subgraph PROPOSED["Proposed"]
    direction TB
    PF["`**.final lead**<br/>Registers the report`"]
    PI["`**.image**<br/>Sets lead_report var`"]
    PL["`**.linker**<br/>Reads the companion var`"]
    PF ==>|"then"| PI
    PI ==>|"then"| PL
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class TF,PF,TI focus
  class TL,PL outcome
  class PI muted
  class PI proposed
  class PL proposed
  style TODAY fill:none,stroke:#6B7280
  style PROPOSED fill:none,stroke:#2E7D4F
```

_Waiting on the image agent already sequences the lead; the extra `.final` wait exists so `wait.artifacts` still names the lead report._

</div>

<div id="figure-plan-chain-weight">

```mermaid
---
title: "Where does a 0.25 planner weight leak into the coder?"
accTitle: "Plan-chain queue-weight inheritance"
accDescr: "Today the planner's 0.25 weight is copied through the plan gate into the coder claim. The proposed --code boundary stamps a fresh claim at explicit weight 1.0."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 16
    wrappingWidth: 240
---
flowchart TB
  subgraph TODAY["Today"]
    direction TB
    TP["`**.plan**<br/>Explicit weight 0.25`"]
    TG["`**Plan gate**<br/>Copies weight and owner`"]
    TC["`**--code coder**<br/>Reuses claim at 0.25`"]
    TP -->|"inherits"| TG
    TG -->|"inherits"| TC
  end
  subgraph PROPOSED["Proposed"]
    direction TB
    PP["`**.plan**<br/>Explicit weight 0.25`"]
    PG["`**Plan gate**<br/>May still copy 0.25`"]
    PC["`**--code coder**<br/>Fresh claim at 1.0`"]
    PP -->|"inherits"| PG
    PG -.->|"stamp owner and weight"| PC
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class TP,PP,TG,PG focus
  class TC risk
  class PC outcome
  class PC proposed
  style TODAY fill:none,stroke:#6B7280
  style PROPOSED fill:none,stroke:#2E7D4F
```

_Three Python copies plus a core parent walk carry 0.25 into `--code` unless the coder stamps a fresh claim and an explicit worker weight._

</div>

---

## Implementation sketch

Two PRs (or one stacked pair). Host first.

### PR 1 — sase (required); sase-core (recommended)

**sase**

- Extend `plan_followup_base_meta` (or a sibling used only for `--code`) so it drops `queue_weight`, `queue_weight_explicit`, and `runner_claim_owner_key`.
- When `create_followup_artifacts` / `continue_as_successor` builds `PLAN_CHAIN_CODER_SUFFIX`:
  - set `queue_weight=1.0`, `queue_weight_explicit=True`
  - set `runner_claim_owner_key` to this member's artifacts directory name
- Keep the plan-gate member inheriting 0.25. The gate is processless occupancy; the break is the **coder**, not the gate.
- Do not change monitor inheritance, epic phase workers, or `%q` parsing.

**sase-core (optional same cycle)**

- In `build_candidate_decision`, do not `reuse_existing_claim` when the candidate role is `code` and the active claim owner is a `plan` / plan-gate member. Fresh claim at the candidate's effective weight.
- Tests next to `candidate_decision_reuses_active_lineage_or_rejects_reweight`.
- Ratchet sase's `sase-core-revision.txt` if a new binding or wire field is required. Prefer deriving role from existing `agent_session` / `role_suffix` fields already on the record so the wire stays still.

**sase tests**

- Planner/gate meta `queue_weight=0.25`, explicit, with an owner key → `--code` meta is `1.0` / explicit / **different** owner key.
- Implicit child weight with `parent_timestamp` pointing at a 0.25 planner still occupies 1.0 after the stamp (no lineage substitution).
- Copied owner key + explicit 1.0 is **not** the production path; if someone wires it, core still reports `active-claim-weight-conflict`.
- `test_installed_research_swarm_quarter_weights_fill_one_fakey_capacity_unit` stays about **launch** units. Add a `plan=true` expansion assertion in the plugin; the coder is not a launch unit.

Governing decisions: `decisions:rust-core-required`, `decisions:handoffs-end-through-host-completion` (plan propose still stages; host still adopts the gate; this change is metadata on the already-host-owned `--code` successor).

### PR 2 — sase-research-artifacts (after PR 1 is released, or in the same train with a sase floor bump)

- Delete `_plan_queue`. `.plan` uses `#_queue` (`w=0.25`, same `runners` / `priority`).
- Linker wait line as above.
- `#research/image` and the swarm image segment: `sase var set lead_report`.
- `#research/audio`: same key, alongside existing `audio`.
- Linker step 1: the identification order in [Discovery](#discovery).
- Docs: `docs/macros.md` (planner no longer "default weight 1.0 because inheritance"; linker waits on companions, not on `.final`, when they run); README agent/queue notes; CHANGELOG.
- Raise `sase>=` floor to the first release with the `--code` stamp.

**Plugin tests** (today they encode the opposite)

- `test_research_swarm_plan_true_adds_independent_planner`: `w=0.25` **in** the planner; payload `queue_weight == 0.25` and explicit.
- `test_research_swarm_plan_queue_carries_capacity_and_priority_without_weight` → with weight.
- Image on: linker has `%wait:…image`, **not** `%wait:…final`.
- Audio-only: linker has `%wait:…audio`, **not** `%wait:…final`.
- Image+audio: both companion waits, no `.final`.
- `linker=true` alone: still `%wait:…final`, no image wait.
- `.plan` still waits only on `.final` and still does not fork.
- Rendered linker prompt includes the `lead_report` / `diagrams.source_ref` selection path.

Live validation: one `plan=true, image=true` swarm. Confirm `.plan` meta is 0.25 explicit; after approve, `--code` meta is 1.0 explicit with a different `runner_claim_owner_key`; linker wait list names `.image` and not `.final`; published report still opens from `__final.md`.

---

## Alternatives I considered

**Plugin-only: put `w=0.25` on `.plan` and hope.** Rejected. Inheritance is not hypothetical; it is the documented reason `_plan_queue` exists, and I re-read the copy sites.

**Plugin-only: `%q(w=1)` on a fake coder prompt.** Rejected. The coder prompt is host-generated after plan accept.

**Keep `_plan_queue` at 1.0 forever.** Rejected. That is today's workaround. The user asked for 0.25 like the other swarm agents.

**Drop the `.final` wait and teach the linker to glob.** Rejected. `#research/plan` already forbids that class of guess.

**Transitive `wait.artifacts`.** Rejected. Exact-producer is the API; one macro should not change it.

**Wait on `.image` with `target=session`.** Rejected. `.image` is a clan sibling, not a session continuation of `.final`. Session wait is the wrong scope.

**Reset weight at the plan gate, not at `--code`.** Inferior. The gate should remain a cheap shell on the planner's claim. The occupancy that matters is the coding session. Breaking at `--code` also matches `PLAN_CHAIN_CODER_SUFFIX`, which is the role boundary `^plan-coder-weights` will want to reweight.

**Core-only role boundary, no Python stamp.** Insufficient. Implicit child weight still inherits 0.25 via `parent_timestamp` even with a new owner key.

---

## Open questions for the planner (defaults I would take)

1. **Ship the sase-core role-boundary in PR 1, or Python-only first?** Default: **Python stamp in PR 1; core role-boundary in the same cycle if it needs no wire change**, otherwise a fast follow-up. The stamp is sufficient; the core break is the durable invariant.
2. **Should the plan gate drop 0.25 too?** Default: **no.** Processless gate, same claim as the planner, released before `--code` admits.
3. **Infographic-only `lead_report` in `#research/image` vs only in the swarm segment?** Default: **both.** Standalone `#research/image` after a lead should set the same var the linker reads.

---

## Recommended solution

Implement `^improve-research` as a **host claim-reset plus a plugin DAG/contract cleanup**, not as a macro-only edit.

1. **sase:** `--code` successors get a fresh `runner_claim_owner_key` and explicit weight **1.0**. Optionally sase-core refuses to reuse a plan/gate claim for a `code` role.
2. **Then the plugin:** `.plan` uses `#_queue` at `w=0.25`; delete `_plan_queue`. Linker waits on `.image` / `.audio` when those segments run, and on `.final` only when they do not. Image and audio publish `lead_report`; the linker identifies `__final.md` from that var, then `diagrams.source_ref`, then sibling path.
3. **Leave coder weight 4 and per-project defaults to `^plan-coder-weights`.** Build the stamp so that task has a single place to change.

That is the smallest change that makes both bullets true, keeps the plan-companion workaround from becoming a second leak, and leaves the wait API exact-producer.

---

## Provenance

Independent report by `research.69.grk`, 2026-12-08. I did not read peer swarm reports from this invocation.

- **Task:** `~/bob/sase.md` `^improve-research` (in progress, 2026-12-08); related `^plan-coder-weights`, `^sase-research-skill`.
- **Prior research (audited):** `sase artifact read research:202612/research_swarm_plan_companion/research_swarm_plan_companion.md` — `_plan_queue` as the inheritance workaround; this task is the follow-through.
- **Plugin:** `sase-research-artifacts` `b59d7bf` — `research_swarm.md` (`_queue`, `_plan_queue`, linker waits ~343, identify ~397), `research_plan.md`, `research_image.md`, `research_diagrams.md`, `research_audio.md`, `docs/macros.md`, `tests/test_macro_loading.py`.
- **sase:** `af4254f967` — `_queue_weight.py`, `run_agent_helpers_artifacts.py`, `run_agent_directive_metadata_build.py`, `run_agent_exec_plan_accept.py`, `plan_followup_base_meta`, `gate_turn/member.py`, `turns/member.py`, `plan_chain.py`, `artifact_context_query_facade.py`, `run_agent_refs.py`, `tests/fakey/test_runner_slots_e2e.py`.
- **sase-core:** `fa74d83e` — `runner_capacity/{claims,candidate}.rs`, `wait_target.rs` (exact-member default turn/member).
- **Decisions:** `decisions:rust-core-required`, `decisions:handoffs-end-through-host-completion`.
- **Figures:** mermaid-cli 12.0.0, PDF-mirroring config, DejaVu Sans; `linker_wait_dag__grk` 689.328×577 px, fit 94.7%; `plan_chain_weight__grk` 580.836×505 px, fit 100%.
