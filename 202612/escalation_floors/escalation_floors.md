# Escalation floors: below-floor questions, plans, and stranded work go to a stronger model before Bryan

> **Research query:** What is the best way to implement the `^escalate-stranded-and-qs`
> task in `~/bob/sase.md`? Is the plan a good idea, or would a different approach be
> better? Call out any justified adjustments to the requirements, and end with a
> recommended solution.

![Escalation floors infographic: the build recommendation, why to enforce floors in the host, the three capability floors, one-hop successor routing, bounded recovery with consent preserved, and the rollout and measurement phases](escalation_floors_infographic.png)

## Bottom line

**Verdict: build it, host-enforced, [as an epic](#recommended-solution).**

All four researchers agree the goal is right: Bryan's attention is the scarce resource,
and a capability floor in front of the three human-facing boundaries (questions, plan
proposals, stranded beads) is cheap at measured volumes. All four also agree on the
central critique of the task as sketched: **a `/sase_escalate` skill cannot be the
product.** The agents most in need of escalation are the least likely to invoke a
voluntary skill, 61% of December runs carry no `model_alias` for a skill to reason
from, and a crashed turn runs no skill at all. Enforcement must live in the [CLI front
doors](#phase-2---stage-time-conversion-for-questions-and-plans) (`sase questions`, `sase plan propose`), in [host-side recovery for stranded
work](#phase-3---stranded-escalation-chop), and in a [shared Rust policy](#phase-1---shared-floor-policy-in-sase-core) (`decisions:rust-core-required`).

mus alone recommended "not as written" — one-rung escalation, a `@large` question
gate, and no skill. The consolidated position [adopts mus's instrumentation and
cost-signal concerns](#explicit-adjustments-to-the-requirements) but keeps the task's `@xlarge` floor for questions and strands,
because cld's [measured data (below)](#evidence) shows the volume is small enough that the cheaper
ladder walk buys nothing, and the Bob task is explicit.

## What the task asks

From `~/bob/sase.md:124` (`^escalate-stranded-and-qs`, created 2026-11-25, kept 5×
since): stranded agents and questions always escalate to `@xlarge` before a human;
agents below `@large` escalate before proposing plans; in effect only `@xlarge` agents
may strand beads or ask questions; escalation support "could be added as an
`/sase_escalate` skill".

## Evidence

**cld's measurements, athena, Jul–Dec 11.** These numbers come from one researcher's joins of
`~/.sase/interaction_requests/*/request.json` against each asker's `agent_meta.json`
and the live stranded-work reducer; treat them as approximate but directionally solid.

- **Questions:** 167 question gates; of the 117 with surviving metadata, 58 came from
  askers below `@xlarge`. In a hand-read sample of 8 recent below-floor questions, 3
  were instruction/procedure conflicts a stronger model could likely settle; 5 needed
  something only Bryan has (a physical click, a secret, authority). Bryan himself
  answered one `@medium` agent's question with "Is there any way for you to handle this
  programmatically? Think hard about this" — a manual escalation.
- **Plans:** ~3,900 plan gates. Only ~25 came from below `@large`, but **all 10
  below-`@large` epic plans since Oct 24 were auto-approved by `%auto` with no human
  review**, all from `@medium` coders inside deep epic-land chains. This is the
  highest-risk slice: those epics got no quality check at all.
- **Stranded:** 157 beads currently stranded across `gh_*` projects; 103 last ran below
  `@xlarge`; ~3/week newly stranded by below-floor agents (a lower bound). Causes in
  sase: `unclosed` 99, `lost` 19, `kept` 13, `followup_failed` 5.
- **Cost:** roughly 30–40 extra stronger-model turns a month at current rates —
  negligible against ~700 plan gates a month already running mostly on
  `@large`/`@xlarge`. Latency added to a genuinely human question is one successor
  boot; human answers today take hours anyway.
- **Metadata:** 974 of 1,595 December runs have no `model_alias`, so any floor check
  must rank runs from concrete provider/model/effort facts, not alias labels.

## What exists today

**Verified by the lead.**

- `sase questions` and `sase plan propose` each validate, take the **single**
  staged-handoff reservation (`handoff_guard` + `acquire_staging_reservation`), and
  stage a gate the host adopts after `/sase_final`
  (`src/sase/main/questions_command_handler.py`,
  `src/sase/main/plan_propose_handler.py`). Neither consults model facts; any live root
  can ask or propose. Since Oct 24 (`602ff33c1b`), `%auto` never answers built-in
  questions.
- Stranding is a Rust verdict, not an action: `stranded_work_reduce` classifies after
  the fact (owner → delegation → 120 s settle grace → cause precedence
  `followup_failed, failed, stopped, lost, child_landed, close_failed, kept,
  unclosed`). "Only `@xlarge` may strand" is literally unenforceable; what can be
  governed is recovery routing.
- `sase pipe` already provides same-session, same-workspace successors on a different
  model with `#fork:` transcript carry, bounded by `max_agent_pipe_chain: 8`
  (`default_config.yml:75`), ending through staged host adoption
  (`decisions:handoffs-end-through-host-completion`, `decisions:single-turn-agents`,
  `decisions:gates-never-block`).
- Hijack recovery already has a Rust never-downgrade rung policy
  (`agent_hijack/escalation.rs`, ladder `["@large", "@xlarge"]` at
  `default_config.yml:136`) with lineage → alias/trail → concrete-candidate-membership
  lookup, and `RecoveryLineage` on successors. It is the module to generalize — but
  its semantics differ: it walks one rung and switches providers at the top, while this
  feature needs "jump to a named floor, never switch providers automatically".
- The helper guard already root-onlys `sase questions`, `sase plan propose`, and
  `sase pipe` (`_claude_helper_guard.py`); floors therefore apply to roots
  (`decisions:helpers-return-roots-declare`).
- `epic_liveness` is the proven shape for safe background recovery: rollout cutoff,
  settle grace, one durable submission per pass, persisted ledger.

**Confirmed bug, filed as `sase-1x3`:** cld found and the lead confirmed in code that
hijack "Escalate" on a run with unknown provenance targets the *first* ladder rung
(`escalation.rs:194–256`; test `unknown_provenance_goes_to_first_rung`). `opus@max`
and Fable runs are in no alias candidate list (`models.yml`), so today's Escalate on
them is a **downgrade to `opus@high` labeled Escalate**. Any floor check built on
membership-only lookup inherits this; [Phase 1](#phase-1---shared-floor-policy-in-sase-core) fixes it for both features.

## Where the reports disagreed, and the resolutions

1. **Direct-to-floor vs one-rung ladder.** mus wanted `@medium → @large` first;
   cdx/cld/grk jump straight to the required floor. **Resolution: jump to the floor.**
   The volume data makes the saved delta trivial, a ladder walk spends pipe-chain depth
   and boots for nothing, and for Claude the `@large → @xlarge` hop is only an effort
   bump anyway. One hop, never downgrade, never auto-switch providers at the top.
2. **Which stranded causes auto-escalate.** cld said judgment strands (`unclosed`,
   `kept`, `close_failed`, `child_landed`); grk said `kept`/`unclosed` only; mus said
   the crash-type causes and leave `kept`/`unclosed` to human Close. **Resolution:
   auto-escalate `kept` and `unclosed` only.** They are the dominant causes (112 of
   136 in sase) and the ones where judgment — "is this actually done? can I finish
   it?" — is the missing ingredient. `stopped` is user intent: never resurrect.
   `failed`/`lost`/`followup_failed` are infrastructure: auto-restart and deterministic
   reconciliation own them first (a bigger model does not fix a crash — cdx, cld).
   `close_failed` is deterministic repair; `child_landed` is usually a cheap Close.
   The stranded-resolve modal gains a manual "Escalate (`@xlarge`)" action for **any**
   cause, which also serves the 103-bead backlog — which must never be swept
   automatically (rollout cutoff, new incidents only).
3. **Detection mechanism for strands.** grk wanted a host-completion intercept
   ("would-be strand"); cld a chop modeled on `epic_liveness`; cdx a coordinator fed by
   both. **Resolution: ship the [post-verdict chop](#phase-3---stranded-escalation-chop) first.** It covers every arrival path
   including crashed turns that never reach completion, respects settle grace
   naturally, and reuses a proven ledger/cutoff/one-per-pass shape. A completion-time
   intercept is a latency optimization to add later if the chop's lag annoys.
4. **Skill and CLI.** mus: build neither. cdx/cld/grk: build both as a thin layer.
   **Resolution: [build them, last, as interface only](#phase-4---escalation-cli-and-skill).** The CLI (`sase agent escalate`,
   joining the hijack family per cld's naming analysis — bare `sase escalate` collides
   with the tool-run escalation block and release-steward escalation) is also the
   voluntary path for a worker that recognizes a blocker before reaching a front door
   (cld's A7). The `/sase_escalate` skill documents it and resolves the instruction
   conflict with `/sase_handoff`'s "only when the user asks" rule by making automatic
   escalation an explicitly configured host policy. No agent-settable
   `already_escalated` escape hatch.
5. **Stage-time question classification.** cdx wanted preference/secret/authorization
   questions routed straight to the human; cld/grk let the successor decide.
   **Resolution: no stage-time classifier in v1.** Nobody reliable is available to
   classify at stage time (the weak asker misclassifies; the host has no semantics).
   Every below-floor question converts; the successor's prompt carries a hard **consent
   boundary** — never grant yourself authority the user must give (secrets, spending,
   destructive/protected overwrites, physical actions, scope changes); re-ask those
   immediately via `sase questions`, which now succeeds because the successor is at the
   floor. Cost: one successor boot of delay on human-only questions, against
   hours-scale human response times. A `human_only` fast path is a measured follow-up
   if outcome data shows a high forward rate for identifiable categories.
6. **Flag vs config.** Per `sase_flags.md` (read by the lead): behavior the user
   chooses forever is **config**, not a flag. Floors, strand causes, pinned-model
   exemption, and the chop's enablement are permanent knobs in a new `escalation:`
   config section (update `src/sase/default_config.yml` and its schema). A `beta` flag
   is justified only as epic scaffolding if a landed phase would otherwise expose
   unfinished behavior mid-epic — the plan decides, and the epic removes it before
   landing. The practical rollout control is config defaults: ship the strand chop
   disabled by default, enable after the question/plan path has a few weeks of outcome
   data.
7. **Epic-plan floor: `@large` or `@xlarge`?** grk wanted `@xlarge` (matching
   `/sase_plan`'s "authoring an epic plan is xlarge work"); cld and mus keep the Bob
   task's literal `@large`. **Resolution: `@large` for both tiers, per-tier config
   keys.** The 297 historical `@large` epic plans show no measured problem; every
   observed bad epic plan came from `@medium`. Raising `plan_floor_epic` to `@xlarge`
   later is a one-line config change justified by data, not by assertion.

## Explicit adjustments to the requirements

| # | Task wording | Adjusted to | Why |
| --- | --- | --- | --- |
| 1 | `/sase_escalate` skill provides support | Host-enforced floors at `sase questions` / `sase plan propose` / stranded recovery; skill and CLI are a thin voluntary interface built last | Prompt compliance is not an invariant; crashed turns run no skill |
| 2 | "Only `@xlarge` may strand beads" | Any turn may be observed stranded (truthful state preserved); an eligible `kept`/`unclosed` episode gets **one** `@xlarge` recovery attempt before its normal human path | Stranding is a reducer verdict, not a permission; crashes and user stops must stay visible |
| 3 | "Always" escalate | Fail **open**: no floor candidate, pipe chain full, or budget exhausted → the original human gate appears with "escalation unavailable: \<reason\>" | A full chain or disabled provider must never strand a question invisibly |
| 4 | Escalate before a human | The successor **takes over the work** (same session/workspace, `#fork:` carry); it never answers the weaker agent's gate — no gate is published below the floor. AI findings are recorded as findings, never as user answers | Preserves the Oct 24 human-answers contract and gate provenance |
| 5 | Agents `<@large` escalate before plans | Floor `@large` for tale **and** epic proposals (per-tier config); below-floor drafts are carried to the successor, which reviews/rewrites and proposes through normal validation and approval | Literal rule, supported by data; drafts are not wasted |
| 6 | Alias names indicate capability | Rank by capability: lineage → alias/trail → **concrete dominance** (same provider/model at equal-or-higher effort) → configured `top_models` patterns (Fable). Unknown ranks below the floor | 61% of runs have no alias; membership-only lookup downgrades `opus@max`/Fable (`sase-1x3`) |
| 7 | (unstated) | **Pinned-model exemption, default on**: sessions whose root prompt Bryan typed with a pinned concrete model do not auto-escalate | 65 December prompts pinned models, often deliberate provider tests; silent swaps ruin them (config knob to disable) |
| 8 | (unstated) | **One incident per episode**, durable ledger, reservation before launch, replay-safe adoption; renaming/forking never resets the budget | Bounds cost, prevents recovery storms and duplicate writers |
| 9 | (unstated) | **Measure outcomes**: each escalation records `resolved` or `forwarded(<category>)`; record asker rank on gate records and stranded facts at stage time | The 3-of-8 sample is thin; a ~70% forward rate after a month reopens the policy |

## Recommended solution

**Reader question:** who sees a below-floor human boundary first?

**Caption:** Each human-attention boundary has a size floor — questions `@xlarge`,
plan proposals `@large`, `kept`/`unclosed` strand recovery `@xlarge`. Below the floor,
one same-session successor at the floor alias takes over; Bryan sees the boundary only
from an at-floor agent, from the successor itself, or with an explicit reason when no
floor target is available.

![Who sees a below-floor human boundary first?](escalation_floors_routing.png)

Rendered with mermaid-cli 12.0.0; SVG 707.7×1056 px, fit 84.5%. Source:
`escalation_floors_routing.mmd`.

```mermaid
---
title: "Who sees a below-floor human boundary first?"
accTitle: "Escalation floor routing"
accDescr: "A question, plan proposal, or judgment strand from an agent below its required floor goes to one same-session successor at the floor alias; the human sees it only from that successor or when no floor target is available."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  T["`**Human boundary hit**<br/>question, plan propose, or kept/unclosed strand`"]
  Q1{{"`**At required floor?**`"}}
  Q2{{"`**Floor target available?**`"}}
  SUCC["`**Escalation successor**<br/>same session and workspace, one hop`"]
  Q3{{"`**Resolved without human?**`"}}
  WORK["`**Work continues**<br/>successor finishes the episode`"]
  HUMAN["`**Human gate**<br/>question, plan review, or stranded bead`"]
  T --> Q1
  Q1 -->|"yes: unchanged today"| HUMAN
  Q1 -->|"no"| Q2
  Q2 -->|"no: fail open, reason shown"| HUMAN
  Q2 ==>|"yes: reserve one incident"| SUCC
  SUCC --> Q3
  Q3 -->|"yes"| WORK
  Q3 -->|"no: asks at the floor"| HUMAN
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class Q1,Q2,Q3 decision
  class T,HUMAN focus
  class SUCC,WORK outcome
  class SUCC proposed
```

This is an epic. Phases, in dependency order:

### Phase 1 - shared floor policy in sase-core

**Fixes [`sase-1x3`](#what-exists-today).** Generalize `agent_hijack/escalation.rs` into a shared capability-rung module. The rung
lookup adds **effort dominance** (same provider/model at equal-or-higher effort ranks
at that rung, so `opus@max` ranks `@xlarge`) and a configured **`top_models`** pattern
list (Fable). Hijack switches to the shared lookup, which fixes its latent downgrade;
manual hijack keeps its next-rung/Switch semantics. New typed decision function
(`escalation_decision(trigger, facts, policy)` → `proceed | escalate(to) | fail_open |
needs_human`, trigger ∈ `question | tale_plan | epic_plan | strand | voluntary`) jumps
to the named floor and never downgrades or auto-switches providers. New `escalation:`
config section (floors per trigger, `top_models`, `respect_pinned_models`,
`strand_causes`, chop enablement). Rust owns eligibility, floor checks, incident
transitions; Python gathers facts, persists under locks, launches. Land contracts and
bindings first; move `sase-core-revision.txt` past the commit. Record the requested
alias, alias trail, resolved concrete, and a policy digest on every decision so a
qualification survives provider disables and config drift (cdx).

### Phase 2 - stage-time conversion for questions and plans

In `questions_command_handler.py` and `plan_propose_handler.py`, after validation and
before gate side effects: ask the policy. Below floor with an available target →
**replace** the question/plan staged record with a pipe-kind escalation record (one
handoff slot; same reservation) carrying the full validated payload (questions JSON
with options/copy metadata and prior Q&A; plan path and tier), escalation lineage
`{trigger, from_rung, to_rung, predecessor}`, and the successor prompt: take over the
work; consent boundary; prefer plan Decisions over questions; re-ask or re-propose at
the floor only if still needed; you may finish the episode. Print "Staged escalation to
`@xlarge` (below question floor). Finish with `/sase_final`." so the agent's final
reply stays honest (stage-time, not adoption-time, conversion — cld's alternative 6).
Fail open with the reason attached to the gate card. Instrument: record asker rank on
every gate record. Surfaces: an `⇧ ESCALATED → @xlarge` chip in the Agents tab and the
withheld questions shown as "escalated" with a stop/ask-now route (cdx's visibility
contract: suppressing the human alert is allowed only while a durable, bounded attempt
is reserved or active). [The staged-conversion diagram](#figure-staged-conversion) traces the proposed order: one pipe-kind record replaces the question or plan gate record, and the successor takes over after host adoption following `/sase_final`.

<div id="figure-staged-conversion">

```mermaid
---
title: "Proposed: when is a gate replaced by a successor?"
config:
  sequence:
    actorMargin: 25
    width: 120
    height: 48
    diagramMarginX: 10
    messageMargin: 24
    mirrorActors: false
---
sequenceDiagram
  autonumber
  participant ROOT as Below-floor<br/>root
  participant CLI as Question / plan<br/>CLI
  participant HOST as Host
  participant SUCC as Floor<br/>successor
  ROOT->>CLI: Submit questions<br/>or plan
  Note over CLI: Validate, then ask<br/>floor policy
  Note over CLI: Replace gate with pipe<br/>reuse one reservation
  CLI-->>ROOT: Staged escalation<br/>no human gate
  ROOT->>HOST: Finish with /sase_final
  HOST-->>SUCC: Adopt successor<br/>carry payload + lineage
  Note over SUCC: Take over work<br/>respect consent
  opt Human boundary still needed
    SUCC->>CLI: Re-ask or re-propose<br/>at the floor
    Note over CLI: Normal gate path
  end
```

_Below-floor requests with an available target reserve a successor; adoption follows finalization, and only that successor can later stage the human gate._

</div>

### Phase 3 - stranded escalation chop

Clone the `epic_liveness` shape: per-project rollout cutoff (new episodes only — the
103-bead backlog is manual), settle grace, at most one durable submission per pass, a
ledger keyed `(project, bead_id, stranded_since)` so each episode escalates **once**.
Eligibility: cause ∈ `strand_causes` (`kept`, `unclosed`), last-turn rank below
`strand_floor`, no pinned-model exemption, no live owner/monitor/gate/staged-handoff or
auto-restart claim (defer to existing owners — cdx), recover the stranded **leaf**
only, never fan out to blocked ancestors. Launch reuses `stranded_continue_prompt` with
`%model:@xlarge`, verified workspace custody, and escalation lineage. An escalated run
that strands again surfaces as ⚐ STRANDED with "already escalated to `@xlarge`" — that
is the only path to Bryan. `wait_checks` learns to hold its stranded alert while a
ledgered attempt is pending and to restore it on launch failure or disappearance. Add
the manual "Escalate (`@xlarge`)" action to the stranded-resolve modal (any cause,
backlog included). Ships config-disabled by default; enable after [Phase 2](#phase-2---stage-time-conversion-for-questions-and-plans) soak. [The recovery-alert-lifecycle diagram](#figure-recovery-alert-lifecycle) shows the proposed alert branches: the stranded alert stays held while a ledgered attempt is reserved or active, and returns on launch failure, disappearance, or another strand.

<div id="figure-recovery-alert-lifecycle">

```mermaid
---
title: "Proposed: when does a stranded alert return?"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 220
---
flowchart TD
  ELIG["`**Eligible strand**<br/>New kept/unclosed episode`"]
  RESERVED["`**Recovery reserved**<br/>Stranded alert held`"]
  ACTIVE["`**Recovery active**<br/>Stranded alert held`"]
  HUMAN["`**Stranded alert visible**<br/>No second automatic attempt`"]
  DONE["`**Episode finished**<br/>Work complete`"]
  ELIG -.->|"reserve once in ledger"| RESERVED
  RESERVED -.->|"launch succeeds"| ACTIVE
  RESERVED -.->|"launch fails"| HUMAN
  ACTIVE -.->|"disappears or strands again"| HUMAN
  ACTIVE -.->|"finishes episode"| DONE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class ELIG,RESERVED,ACTIVE focus
  class HUMAN risk
  class DONE outcome
  class ELIG,RESERVED,ACTIVE,HUMAN,DONE proposed
```

_A ledgered recovery holds the stranded alert; launch failure, disappearance, or another strand restores human visibility without a second automatic attempt._

</div>

### Phase 4 - escalation CLI and skill

**`sase agent escalate` CLI and `/sase_escalate` skill.** Thin wrappers over the same policy: voluntary escalation for a root that recognizes a
blocker early (`-r <reason>`, optional questions/plan payload), refusing at the top
rung ("ask with `/sase_questions`"), successors named `<session>--esc` like
`--mon`/`--gate`. Add the skill source under `src/sase/macros/skills/` (deploy after
land per `generated_skills.md`), cross-link from `sase_questions`/`sase_plan`, amend
`/sase_handoff`'s restriction to carve out configured escalation, and add both to the
helper-guard deny lists. Read `cli_rules.md` before authoring the CLI.

### Phase 5 - measurement and memory

`sase agent escalate log` (or equivalent) reporting per-trigger outcomes: eligible
incidents, resolved vs forwarded (with category), later corrections/reopens, added
cost, time-to-useful-human-notification, duplicate-launch prevention. After ~a month,
write a `decisions:` record ("below-floor human boundaries escalate before a human",
reopen condition: forward rate ≳70%) and a glossary term distinguishing this from the
tool-run escalation block — both through `/sase_memory_write`.

### Acceptance tests that matter (condensed from cdx)

Rust floor cases (all sizes, alias chains, effort overrides, `opus@max`/Fable
dominance, unknown provenance, disabled providers); question integration (below-floor →
one successor and **no** human gate; unresolved → one ordinary gate; `%auto` still
never answers; findings ≠ answers; options/copy metadata survive); plan integration
(draft carried, changed bytes invalidate any review stamp, archive/custody intact);
failure/replay (crash after reservation, launch-before-receipt, no second writer);
stranded integration (settle grace respected, leaves only, existing recovery owners
respected, kill/hijack/stop never resurrected); bounds (deadline expiry, chain caps,
rename/fork does not reset budgets); cross-surface consistency (CLI/TUI/mobile/
Telegram; viewing never launches). Extend the existing lifecycle test families
(`test_questions_command_staging.py`, `test_stranded_*.py`,
`test_agent_hijack_core_escalation.py`, autonomy contract tests); floor tests must go
through the real launch-metadata writer, not hand-faked `agent_meta` (grk).

## Open questions, each with a recommended default

1. **Pinned-model exemption on by default?** Yes (`respect_pinned_models: true`).
   Turning it off restores literal "always".
2. **Does the successor finish the work or hand back down?** Finish the episode; the
   prompt permits handing back when the remaining work is routine. No automatic
   demotion in v1.
3. **Epic-plan floor `@large` or `@xlarge`?** `@large` (the task's literal rule; no
   data against `@large` epic authors). Config key makes raising it trivial.
4. **Question floor `@large` or `@xlarge`?** `@xlarge`, per the task; the cost delta
   at ~15–20 questions/month is noise. Revisit only if outcome data says otherwise.
5. **Automatic recovery for crash-type strands (`failed`/`lost`/`followup_failed`)?**
   No — auto-restart and reconciliation own them. Reconsider per-cause with [Phase 5](#phase-5---measurement-and-memory)
   data.
6. **Backlog of 103 stranded beads?** Manual only, via the modal's Escalate action.
7. **Stage-time `human_only` escape hatch for questions?** Not in v1; add only if
   forward-rate data identifies a reliably classifiable category.
8. **Beta flag?** Only if the epic's phase ordering would expose unfinished behavior
   between landed phases (`sase_flags.md`); otherwise config defaults are the rollout
   control.

## Governing decisions

`decisions:single-turn-agents`, `decisions:handoffs-end-through-host-completion`,
`decisions:gates-never-block`, `decisions:host-owned-completion`,
`decisions:helpers-return-roots-declare`, `decisions:rust-core-required`,
`decisions:size-alias-effort-ladder`.

## Provenance

Consolidated report for `~/bob/sase.md#^escalate-stranded-and-qs`, 2026-12-11. Lead
researcher merging four independent swarm reports — [cdx](escalation_floors__cdx.md),
[cld](escalation_floors__cld.md), [grk](escalation_floors__grk.md),
[mus](escalation_floors__mus.md) — plus the lead's own code verification at sase
`2cd570c338` and sase-core `fa74d83e1a`.

Swarm reports: cdx (bounded host policy, incident/failure contract, acceptance tests),
cld (all quantitative evidence; alias/metadata analysis; the `sase-1x3` bug; naming and
rollout analysis), grk (floor framing, helper-guard and reservation mechanics,
fail-open and no-auto-switch rules), mus (dissent: cost discipline, instrumentation
first, stranding-is-an-outcome critique — adopted in adjustments 2, 8, 9). Lead
verification: `escalation.rs` rung lookup and `None → ladder[0]` downgrade,
`models.yml` alias candidates, both handlers' reservation flow and absence of model
checks, helper-guard deny lists, `max_agent_pipe_chain`, hijack ladder config,
`sase_flags.md`, `sase_beads.md`, `sase_sizes.md`, decisions roster. External context
(via cdx): FrugalGPT (arXiv:2305.05176) and RouteLLM (arXiv:2406.18665) support
selective cascade escalation generally, not these thresholds specifically. grk's
original routing figure is preserved alongside as
`escalate_stranded_questions_plans__grk_routing.{mmd,svg,png}`.
