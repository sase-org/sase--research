---
title: "How should SASE add a legend plan tier?"
description: "Design for a legend plan tier that names several epics up front, requires a research artifact, and compiles onto the existing epic bead."
author: grk
created: 2026-12-18
---

# How should SASE add a legend plan tier?

Add `tier: legend` as a third plan-file tier. Keep the bead an epic. A legend is the plan you write when you can already name at least two epics and you can already point at a research artifact. Approval starts the same epic clan SASE runs today. Extra-large phases are epic seeds. Smaller phases do direct work. The land agent closes the program.

This is a good idea when it stays a contract and a face on the epic machine. It is a bad idea if it brings back the legend product SASE deleted: a separate directory, a third bead tier, an `epic_count`, and a second work command.

## The choice

```mermaid
---
title: "When should the planner pick legend?"
accTitle: "Plan tier choice"
accDescr: "A planner picks tale for one agent, epic for one clan, and legend only when two epic seeds and a research ref are both already known."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 220
---
flowchart TD
  Q1{{"`**One coding agent?**`"}}
  Q2{{"`**Two epic seeds named?**`"}}
  Q3{{"`**Research ref resolves?**`"}}
  TALE["`**Tale**<br/>size at most medium`"]
  EPIC["`**Epic**<br/>one clan, mixed phases`"]
  LEGEND["`**Legend**<br/>seeds plus direct work`"]
  Q1 -->|Yes| TALE
  Q1 -->|No| Q2
  Q2 -->|No| EPIC
  Q2 -->|Yes| Q3
  Q3 -->|No| EPIC
  Q3 -->|Yes| LEGEND
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2,Q3 decision
  class TALE,EPIC,LEGEND outcome
```

Choose legend only when two epic seeds are already named and a research ref already resolves. Either failed check stays an epic. Arrows into Epic mean any: one failed check is enough.

Rendered with Mermaid CLI 12.0.0 at 677.8×736 px, fit 96.3%. The PNG is readable: three questions, three outcomes, no crossed labels.

## What an approved legend starts

```mermaid
---
title: "What does an approved legend start?"
accTitle: "Approved legend launch shape"
accDescr: "An approved legend starts one epic bead. That bead starts extra-large seed phases, direct phases, and a land agent. Each seed starts a child epic."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 16
    wrappingWidth: 210
---
flowchart TB
  PLAN["`**Legend plan**<br/>research plus phases`"]
  BEAD["`**Epic bead**<br/>tier stays epic`"]
  SEED["`**XL seed phase**<br/>auto covers epics`"]
  DIRECT["`**Direct phase**<br/>implements`"]
  CHILD["`**Child epic**<br/>its own clan`"]
  LAND["`**Land agent**<br/>closes program`"]
  PLAN ==>|starts| BEAD
  BEAD -->|starts| SEED
  BEAD -->|starts| DIRECT
  BEAD -->|starts| LAND
  SEED -->|starts| CHILD
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class PLAN,SEED,CHILD focus
  class DIRECT,LAND outcome
  class BEAD muted
```

Approval starts one epic bead. That bead starts seed phases, direct phases, and a land agent. Each seed starts a child epic. Every arrow means starts.

Rendered with Mermaid CLI 12.0.0 at 575.5×670 px, fit 100%. The PNG reads top to bottom in one pass.

## What the task asked

The open task `^legend-tier` in `~/bob/sase.md` asks for a legend tier agents can select while planning.

- Support it everywhere SASE shows or manages plan files, with the same care as the rest of the TUI.
- Treat it like an epic, and tell agents to use it only when the work is large enough that planning several epics in advance is justified.
- Phases that will create epics are always `xlarge`. Other sizes are allowed when the proposing agent wants them.
- Require a `research` field that points at a research artifact. Think about any other required fields.
- Bryan's legends will usually cite the research sidecar. The `sase-research-artifacts` plugin stays independent, so a project can define its own research files and how they are produced.
- Agents invoking a research swarm to create that file is later work. For this feature the agent must already know a fitting research file, and must not create one.
- `sase-1yx` is the epic that should have been a legend.
- Update `/sase_plan`.
- Check whether a new bead type is required. The task's guess is that a legend plan maps onto an epic bead.

## What the system does today

Plan files have two tiers, declared in `src/sase/sdd/plan_tiers.py` as `PLAN_TIERS = ("tale", "epic")`.

| Authored tier | Bead | Who works it |
| --- | --- | --- |
| `tale` | plan bead, tier `plan` | One coder. Size is `xsmall`, `small`, or `medium`. |
| `epic` | plan bead, tier `epic` | One phase agent per phase, then a land agent. |

`BeadTier` is only `plan` and `epic` (`src/sase/bead/model.py`). There is no legend issue type and no legend bead tier. `sase bead work` on an epic plan archives the file, creates the epic bead and its phase beads, and launches the clan. `large` and `xlarge` phases receive `#plan` and may author a tale or a child epic. `xsmall`, `small`, and `medium` phases implement and are expected to commit. That split already lives in `phase_requires_plan` in `src/sase/bead/work_prompt.py`.

Child epics nest under the phase bead that proposed them (`beads-001.2.1`). A phase with an open child epic is skipped on retry until that child closes. The default autonomy profile `standard` approves tales and launches child epics. `%auto:tale` covers tales. `%auto:epic` covers epics. Bare `%auto` covers both. A legend gate does not exist, so a new tier that reused the epic gate would launch under `%auto:epic`.

Presentation is already centralized and small. `plan_tier_presentation.py` maps Tale to `#FFD75F` and Epic to `#AF87FF`. Plan search, the Artifacts Plans pane, approval gates, and agent toasts all go through that helper or through the same two-tier literal. CLI kind color uses cyan for tales and magenta for epics (`src/sase/plan_style.py`).

Size guidance (`sase_sizes.md`, and the same text in `docs/reference/work-units/plans.md`) says `xlarge` is rare and means the worker is expected to author an epic. Authoring a tale is `large` work. Authoring an epic is `xlarge` work. There is no size above `xlarge`. `decisions:size-alias-effort-ladder` keeps the size aliases on that ladder. A legend must not invent `@xxlarge`.

Goals are a separate Rust domain (`decisions:goal-ledger`). A legend is executable work with phases, so it stays a plan. Putting it on the goal ledger would couple a program of epics to outcome records that agents do not settle.

## The deleted legend, and what to leave there

Commit `1815d551553a28e69e2b097a034c5c57d8fe1f7a` (`feat!: remove legend and myth planning flows`) deleted a different feature. Before that, SDD had separate `tales/`, `epics/`, `legends/`, `myths/`, and `research/` directories. A legend was a bead tier. Its file carried `legend_bead_id`, `tier: legend`, and `epic_count`. `sase bead work <legend_bead_id>` launched one epic-planning agent per stored count. It did not create phase beads. Myths were long-horizon narrative with no bead.

The replacement the commit names is the system above: tales, epics, research notes, and plan/epic bead tiers. Child epics under phase beads are how a program nests now.

That deletion is the design constraint. The new tier earns its place by giving agents and humans a name, a research gate, and a visible program shape. It loses its place if it grows a second runtime. `decisions:rust-core-required` points the same way: a new `BeadTier.LEGEND` is shared bead behavior and would land in sase-core, then in every `tier == epic` check in launch, recovery, clan summary, and pages. The epic path already does the work.

## The epic that wants the name

`sase-1yx` is open, tier `epic`, design `plan:202612/bob_loop_umbrella.md`, title "Bob → SASE agent loop · epics 2–5". Read on 2026-12-18. Eleven phases:

| Phase | Size | Status then | Role in the prose |
| --- | --- | --- | --- |
| `.1` Prep | small | closed | Direct work |
| `.2` Rails | large | closed | Planning handoff, shared durability |
| `.3` Pilot | medium | closed | Direct work |
| `.4` Epic 2, dispatch | xlarge | closed | Child epic |
| `.5` Go live 2 | medium | closed | Human gate |
| `.6` Epic 3, enforcement | xlarge | closed | Child epic |
| `.7` Go live 3 | medium | closed | Human gate |
| `.8` Epic 4, real mix | xlarge | in progress | Child epic |
| `.9` Go live 4 | small | in progress | Human gate |
| `.10` Epic 5, delight | xlarge | in progress | Child epic |
| `.11` Go live 5 | small | in progress | Human gate |

The plan body already draws two tracks. Each `xlarge` phase plans and lands one loop epic as a child epic, inert until a small go-live phase. The bead notes show how deep a seed can still go: `sase-1yx.6.1.12.1.land` is a land agent inside a child of a child of phase 6. The umbrella named the four epics. It did not bound planning inside each seed. A legend tier will not bound that either. The seed's own epic owns its depth. That is the right split.

The same plan records the research gap in its own voice: dev `research:` refs do not resolve from `+sase`, so the plan carries its own brief. Under the rule below, **this file would still be an epic**. The phase graph matches a legend. The research pointer does not. That is the gate doing its job. The next program like this one becomes a legend after a resolvable artifact exists. Until then the agent writes an epic, which is what happened here, and the UI keeps calling a four-epic program an epic.

## Critique

The task is right about the hole. An epic may contain four phases that are secretly epics, plus go-live gates, and every surface still says Epic. Agents are told that `xlarge` means "you will probably author an epic", and they are also told that an epic is "phases distinct agents can complete". Both readings fit `sase-1yx`. The tier name is what makes the intended reading stick.

The task is also right that a new bead type is unnecessary. I verified that against the model, the work launcher, and the old deletion. Issue types stay `plan`, `phase`, and `task`. The legend file compiles to a plan bead whose bead tier remains `epic`, because that is the value `sase bead work`, recovery, `%w(bead=...)`, and the land cascade already understand. `_issue_plan_tier` in `src/sase/bead/plan_archive_doctor.py` already collapses bead tier back to the words tale and epic. Display should read the plan file's `tier` through `cached_plan_tier` instead of adding a column that can drift the way `epic_count` did.

Where I would not follow the note literally:

- "Works a lot like the epic tier" is true of launch, and too thin as a spec. If the prompts, the auto rules, and the approval card are the same, agents will keep writing epics and the coral chip will be rare for the wrong reason.
- A single `research` string aimed at the research sidecar would bake in the plugin the task wants kept independent.
- "Excellent support throughout the TUI and any UX" can become a new graph widget, a new tribe, and a new tab. The beautiful version is one chip and one text card, reused.

I would not replace this with a skill-only rule ("if you can name two epics, mark those phases `xlarge`"). `sase-1yx` already did that in prose. Nothing in the card, the clan header, or the auto rules treated it as a program, and nothing required the research to resolve.

I would not restore myths. Research notes already hold the long-horizon context. A myth directory was deleted with the old legend and has no job in this feature.

## Adjustments

These are changes to the task's requirements. Each one is in the recommended design below.

1. **Require at least two `xlarge` phases.** One seed is an epic whose planning was deferred. The task says legend is for planning multiple epics in advance. A one-seed file fails validation and tells the agent to use `tier: epic`.
2. **Keep `large` phases, and give them the opposite auto rule from seeds.** The task leaves non-`xlarge` sizes to the proposing agent. `sase-1yx` phase `.2` Rails is `large`: a planning handoff that is not one of the four product epics. Forbidding `large` would force that work into a fake seed or a fake direct phase. Allow it. A `large` legend phase may auto-start a tale. An epic or a legend it proposes waits for a person.
3. **Require a `description` on every `xlarge` phase.** The child planner's durable brief is the phase bead. The umbrella's brief lives in the plan body, which the child does not reliably see. One short description per seed makes the epic boundary portable.
4. **Require a one-line `summary`.** Title plus goal is enough for tales and epics. A legend shows up in rosters, clan headers, and chat cards where the goal is too long. Cap it at 140 characters. This is local to legend plans. It does not wait on the separate task that wants summaries on every doc type.
5. **`research` is a list of one to five document refs, and `plan` is not an allowed kind.** The field name stays `research`, as the task asked. Each entry is a canonical artifact ref (`research:202612/bob_loop.md`, or whatever document kind the project configured). The first entry is the one the card opens. Syntax is checked at `sase plan validate`. The ref must resolve at `sase plan propose`. The agent does not create the file. Citing another plan would dodge the gate, so kind `plan` is rejected. Citing `research:`, `design:`, or a project's own provider is accepted. That keeps `sase-research-artifacts` optional (`decisions:plugin-commands` is the same instinct: plugins extend the product, they do not become the product).
6. **A missing research ref downgrades the tier, in the skill, to epic.** Validation of a file that already says `tier: legend` still fails, with the remedy "cite a document this project can open, or rewrite as an epic". The agent must not switch to writing a research file in the same turn.
7. **Legend approval is its own gate kind, `legend_plan`, and bare `%auto` does not cover it.** Reusing `epic_plan` would let `%auto:epic` start a multi-epic program unattended. Child epics of seeds still auto-start. The human moment is the legend card, once.
8. **Seed, large, and land segments on a legend emit different `%auto` arguments than a normal epic.** Specified in the launch section. This is the reliability half of the feature.
9. **The legend land agent does not receive auto-approve.** Today's land agent prefers a tale for leftovers. Inside a program, that tale is how unfinished scope hides. Leftovers become task beads, or a plan that waits.
10. **No feature flag.** The tier is inert until a file says `tier: legend`. Existing tales and epics stay valid. A flag would let the skill mention a tier the schema rejects on another machine.
11. **No new size, tribe, tab, directory, bead type, or bead tier.** Authoring a legend is `xlarge` work, the same as authoring an epic. The clan stays tribe `@epic`. Files stay in the plans `YYYYMM/` directory.

## Recommended design

### Schema

`tier: legend` selects a schema that starts from the epic schema.

| Field | Rule |
| --- | --- |
| `tier` | `legend` |
| `title`, `goal` | Same as epic: required, non-empty |
| `summary` | Required. One line, at most 140 characters. Roster text. |
| `research` | Required list of 1 to 5 canonical document refs. First is primary. Kind `plan` rejected. Duplicates rejected. |
| `phases` | Required, non-empty. At least two with `size: xlarge`. |
| `phases[].id`, `title`, `depends_on`, `size` | Same dependency rules as epic. Sizes: `xsmall`, `small`, `medium`, `large`, `xlarge`. |
| `phases[].description` | Required on `xlarge`. Optional on other sizes. Non-empty when present. |
| `model`, `decisions`, `expect_commit`, `patch`, `bug_id` | Same as epic. `expect_commit` on an `xlarge` or `large` phase is still ignored. |
| `parent_bead` | Same SASE-managed field as epic, for a legend proposed under an existing bead. |

No top-level `size`. No `epic_count`. No `legend_bead_id`. Unknown fields stay errors, so a resurrected pre-deletion legend file fails closed instead of launching.

`sase plan validate --explain` prints this table and a minimal example. The committed-plan sweep that today requires `tier: tale|epic` for `YYYYMM` at or after `202608` must accept `legend` from the month this ships. Older months stay on the compatibility check they have now.

Example, compressed from the umbrella:

```yaml
---
tier: legend
title: Bob loop, epics 2 through 5
summary: A Bob #agent tag becomes one named worker and a 20-second review card.
goal: >
  #agent on an open Bob task yields one named SASE worker, and each loop
  epic goes live only through its own gate.
research:
  - research:202612/bob_loop.md
phases:
  - id: prep
    title: Supersede the duplicate epic-2 planner
    depends_on: []
    size: small
  - id: rails
    title: Survive reboots and failed gates
    depends_on: []
    size: large
    description: Plan the durability work, then implement it as a tale.
  - id: dispatch
    title: Epic 2, dispatch
    depends_on: [prep]
    size: xlarge
    description: The tag becomes one named, gated worker. Author that epic.
  - id: live-dispatch
    title: Go live, dispatch
    depends_on: [dispatch]
    size: medium
    description: The only phase that enables dispatch.
---
```

### Launch

`sase plan propose` on a valid legend stages a `legend_plan` gate. The primary action archives the file into the same plans store as tales and epics, then runs the existing plan-file path of `sase bead work`. The created bead is `issue_type=plan`, `tier=epic`, `design` pointing at the plan. Phase beads, dependency waves, preclaim, recovery, and the land cascade stay as they are.

Prompt differences are extra lines in `render_multi_prompt`, chosen by the plan file tier. The macros `work_phase_bead` and `land_epic` stay overridable.

| Segment | `#plan` | `%auto` on a legend | What may auto-start |
| --- | --- | --- | --- |
| `xsmall` / `small` / `medium` | no | the epic-phase profile, as today | Nothing. The phase implements. |
| `large` | yes | `%auto:tale` | A tale. An epic or a legend waits. |
| `xlarge` seed | yes | `%auto:epic` | An epic. A tale or a legend waits. |
| Land | no | omitted | Any plan the land agent writes waits. |

Seed instructions, in the segment after the macro line: author `tier: epic` for this phase's description; the legend's research ref is context; do not author a tale or another legend. Large-phase instructions: author `tier: tale`. Land instructions: close the program when every phase bead is closed; record leftovers as task beads; do not author a catch-all tale.

Normal epics keep today's prompts and today's `%auto`. A legend's child epic is a normal epic, so its own phases use the normal rules. Deep nesting inside a seed stays that child's business.

`parent_bead` stamping is unchanged. A legend proposed by a phase or land agent nests under that bead. Because the legend gate is not covered by `%auto:epic` or bare `%auto`, that proposal waits. A person can still start a legend under a parent. They see the card first.

Shipped autonomy profiles do not emit `%auto:legend`. The spelling is valid so a later, explicit profile can opt in. Until someone asks for it, every legend waits.

### The card

One presenter builds a card from the plan file. ACE, `sase plan`, Telegram, mobile, the clan summary header, and the bead page all show that card. ACE colors the rows. Narrow clients print the same lines. The gate payload carries the card, so a client does not re-derive the river.

Accent `#FF875F`, label `Legend`, style `bold #FF875F`. Tale stays `#FFD75F`. Epic stays `#AF87FF`. The coral sits between gold and the plans pane's error red (`#FF5F5F`) and is unused by those two tiers. Words carry the meaning. A glyph only on legends would look bolted on. If a later pass wants marks, all three tiers get one in the same helper.

```text
Legend   Bob loop, epics 2 through 5
         A Bob #agent tag becomes one named worker and a 20-second review card.

Research bob_loop.md
4 epic seeds · 7 direct phases

XL  Epic 2, dispatch            after prep
 L  Rails                        (tale handoff)
 M  Go live, dispatch            after Epic 2
```

The research row opens the primary ref with the artifact-open action the Plans pane already uses. Further refs are a `+N` on that row. Seeds use the legend color. Direct phases stay dim. Dependencies are the `after` clause, in phase order, which is the order the file declared. A custom graph widget is a later want. An 80-column rail is the view that still works on a phone and in Telegram.

Plans search grows `--kind legend`. The Plans pane filter grows the same chip. `sase bead list --tier` stays `plan` and `epic`. The bead is an epic; the plan is a legend. Document that in the bead CLI page so the missing tier value does not look like a bug. Clan summary, which already selects `BeadTier.EPIC`, keeps doing that, and replaces the header word Epic with Legend when `cached_plan_tier` on the design path returns `legend`. Missing or unreadable plans fall back to Epic. That fallback is what deleted-era beads and ordinary epics already need.

Approval copy: primary action "Start legend". Reject and feedback stay. There is no separate "commit the plan without starting" beyond what epic approval already offers. Feedback replans with the reviewer notes and must come back as a legend or the gate kind changes with the file.

### Skill and size text

`/sase_plan` is generated from `src/sase/macros/skills/sase_plan.md`. The tier section becomes the three-way choice in the first figure. Add:

- Use `legend` when the file can name at least two phases whose job is to author an epic, and this turn already has a resolvable research ref. Do not create that file. Do not invoke a research swarm. If either condition fails, write an epic.
- A legend uses the epic phase rules, plus `summary`, `research`, at least two `xlarge` phases, and a `description` on each `xlarge` phase.
- Authoring a legend is `xlarge` work, same as an epic.

`sase_sizes.md` gets one sentence: a legend plan is how several epics are named at once; its epic-creating phases are `xlarge`; the plan has no size of its own. That edit goes through `/sase_memory_write` when the implementation happens.

### Where the code moves

Most of this is already in the sase repo, in Python, next to the two-tier literals.

- Schema and explain text: `src/sase/sdd/plan_validate.py`, `src/sase/main/plan_explain.py`, `docs/reference/work-units/plan-format.md`.
- Tier set: `src/sase/sdd/plan_tiers.py` and every `Literal["tale", "epic"]` that classifies a file. Grep shows the set in the gate, archive, approval choices, completion catalog, and plan display models.
- Presentation: `plan_tier_presentation.py`, `plan_style.py`.
- Gate and auto coverage: `src/sase/_plan_gate_metadata.py` (`plan_auto_covers_tier` currently returns true for an unknown tier in `recorded_auto_covers_plan`, which would hide a legend under auto if the kind were left unknown). New kind `legend_plan` must be an explicit non-cover for bare `%auto` and `%auto:epic`.
- Launch lines: `src/sase/bead/work_prompt.py`.
- Docs that still say the only tiers are tale and epic: `plan-format.md`, `plans.md`, `beads.md`, `bead-work.md`.

A web or editor that needs the same rules should call `sase plan validate`, which is the contract those docs already give authors. This design does not add a Rust enum. `decisions:rust-core-required` would pull a new bead tier into sase-core. Leaving the bead tier as `epic` avoids that, and avoids a second source of truth.

### Tests that lock the example

One fixture shaped like `sase-1yx`: four `xlarge` seeds, one `large`, and direct go-live phases. It validates, the card counts `4 epic seeds`, seed segments contain `%auto:epic`, the large segment contains `%auto:tale`, and the land segment contains no `%auto`.

Rejections, each with a stable diagnostic code: one `xlarge` phase, a `large`-only file, an `xlarge` phase with no description, kind `plan` inside `research`, an empty `research` list, a summary over 140 characters, and a ref that does not resolve at propose. A normal epic with `xlarge` phases still validates and still emits the epic-phase `%auto` profile, so the new rules cannot leak.

## Approaches set aside

**Skill text only.** Cheap, and it does not change what a person sees when a four-epic program is sitting in the Agents tab. The task asked for the tier to be obvious in the UX. The card is the part that makes `sase-1yx` look like what its title already says.

**Restore bead tier `legend` and `sase bead work` on a count of epics.** That is the deleted product. Count and phases drift apart. Recovery, land, and child-epic delegation would need a parallel implementation. sase-core would own the new enum. The phase graph on `sase-1yx` is a better schedule than "launch four planners because `epic_count` is 4", because prep, rails, and go-live have real dependencies.

**A new issue type.** Phase and task beads mean something else. A legend container is a plan bead. The task's guess holds.

**A goal with epic children.** Goals are not executed by `sase bead work`, and only a person settles them (`decisions:goal-ledger`, `decisions:goals-host-binds`). A legend has to launch.

**Require the research plugin, or accept a raw filesystem path.** The first couples every SASE project to one sidecar layout. The second cannot be opened from Telegram or a bead page as an artifact. Document refs are already the portable pointer (`docs/reference/artifact-references.md`).

**Auto-start legends under bare `%auto`.** That removes the only human look at a program. Seeds still auto-start their epics after that look, so an unattended build track remains. `sase-1yx` wanted exactly that split: build without Bryan, go live only through a gate. The legend card is the extra look the umbrella never had as a distinct object. The go-live phases remain the per-epic gates.

## What this feature will not do

- It will not create the research file, and it will not call `#research_swarm`. That stays the blocked `/sase_research` task.
- It will not resolve a research ref that lives in another project's sidecar. `sase-1yx` hit this. The remedy is a ref in the plan's own project, or an epic. Cross-project document refs are separate work.
- It will not cap how deep a seed's child epic may nest.
- It will not add myths, a `legends/` directory, or a legend tribe.
- It will not change tale or epic files, their gates, or their `%auto` coverage.

## When to reopen the bead-tier decision

Give legends their own bead tier only if a legend clan needs a different queue, recovery rule, or land cascade than an epic. None of those differ in this design. The plan file remains the only place `legend` is stored. Display reads it. Launch branches on it for three prompt lines and one gate kind.

## Sources

- Task `^legend-tier` in `~/bob/sase.md`, read 2026-12-18.
- Bead `sase-1yx` via `sase bead read`, and plan `plan:202612/bob_loop_umbrella.md` via `sase artifact read`.
- `docs/reference/work-units/plan-format.md`, `plans.md`, `beads.md`, `bead-work.md`.
- `docs/reference/artifact-references.md`.
- `src/sase/sdd/plan_tiers.py`, `src/sase/plan_tier_presentation.py`, `src/sase/bead/model.py`, `src/sase/bead/work_prompt.py`, `src/sase/_plan_gate_metadata.py`.
- `src/sase/macros/skills/sase_plan.md` and memory `sase_sizes.md`.
- Commit `1815d551553a28e69e2b097a034c5c57d8fe1f7a` and the parent `docs/sdd.md` legend section.
- Decisions read before the recommendation: `decisions:rust-core-required`, `decisions:size-alias-effort-ladder`, `decisions:goal-ledger`, `decisions:plugin-commands`, `decisions:handoffs-end-through-host-completion`. The roster was read first. No accepted decision currently names plan tiers. The deletion commit is the governing history.
