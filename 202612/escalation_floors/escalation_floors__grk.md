# Escalate stranded work, questions, and undersized plans before a human

_Independent swarm report · researcher `grk` · 2026-12-11_

**Question.** How should SASE implement `^escalate-stranded-and-qs` from `~/bob/sase.md` — stranded agents and questions go to `@xlarge` before a human, and agents below `@large` escalate before proposing plans — and is that plan a good idea?

**Sources.** The Bob task; `sase/memory/sase_sizes.md`; decisions `size-alias-effort-ladder`, `handoffs-end-through-host-completion`, `single-turn-agents`, `gates-never-block`, `helpers-return-roots-declare`, `host-owned-completion`, `rust-core-required`; hijack ladder in `src/sase/default_config.yml` and `sase-core` `agent_hijack/escalation.rs`; `sase questions`, `sase plan propose`, and `sase pipe` handlers; stranded-work classifier in `sase-core`; `/sase_handoff` and `/sase_questions` skills; `src/sase/llm_provider/models.yml`; `research:202611/agent_hijack_dependability/agent_hijack_dependability.md`. Peer reports from this swarm were not read.

## Verdict

The goal is right. The sketched mechanism — a new `/sase_escalate` skill as the product — is too weak.

SASE already has the pieces: size aliases, a never-downgrade hijack ladder, same-workspace `sase pipe`, staged human gates for questions and plans, and a stranded-bead classifier. What is missing is a **human-attention floor** on those three surfaces, enforced in the CLI and in host completion, with auto-pipe as the continuation. A skill is the agent-facing verb on top of that, not the enforcement.

**Recommended product:** capability floors with auto-pipe.

- Questions and would-be bead stranding require `@xlarge`.
- Tale plan propose requires `@large`; epic plan propose requires `@xlarge`.
- Below the floor, `sase questions` / `sase plan propose` / a completing turn that would strand **stages a same-workspace pipe** to the floor alias, carrying the attempted payload. The successor tries to resolve. The human sees the work only at the floor, or when a pipe cannot run.
- `/sase_escalate` wraps that pipe. `/sase_handoff` stays user-asked. `sase launch request` stays out of this path.

That is an epic: floors plus intercepts first, host strand intercept second, polish third.

## What the task asks

From `~/bob/sase.md` `^escalate-stranded-and-qs` (in progress since 2026-11-25):

> Stranded agents and questions should always be escalated to `@xlarge` model alias before a human.
>
> Agents `<@large` should also escalate before proposing plans.
>
> In effect, no agent `<@large` should be allowed to propose plans. And only `@xlarge` agents should be allowed to strand beads or ask questions.
>
> Escalation support could be added as an `/sase_escalate` skill.

Two floors, three surfaces, one suggested skill.

## Is this a good idea?

Yes. Human attention is already a first-class SASE resource: questions and plans are staged gates (`decisions:gates-never-block`, `decisions:handoffs-end-through-host-completion`), native AskUserQuestion and plan-mode tools are disabled, and stranded beads already raise TUI flags, doctor warnings, and `wait_checks` alerts. Putting a **capability check in front of those human surfaces** matches the size model in `sase_sizes.md`: only `large` and `xlarge` receive `#plan`; `xlarge` is the rare maximum-effort alias.

The cost is extra `@xlarge` turns. That is cheaper than Bryan answering questions a `@medium` worker should have resolved, or forking stranded beads that an `@xlarge` successor could have closed. The idea goes wrong only if it is implemented as prompt policy, or if it auto-escalates work that already has a live successor.

## Critique of the sketched plan

### A skill cannot be the product

SASE's pattern for human-escalation is mechanical. `AskUserQuestion` is disabled; agents must run `sase questions`. Plan mode is disabled; agents must run `sase plan propose`. Both commands already stage a handoff and require `/sase_final`. Confused agents that would strand are the least likely to discover and follow a new skill.

`/sase_handoff` already supports `sase pipe --model @xlarge` in the same workspace. Its core rule forbids that unless the user asked. A new skill that is "handoff, but allowed" without CLI enforcement is a prompt exception. Agents already ignore the handoff restriction when they are stuck; they will also ignore a new escalate skill.

### "Only `@xlarge` may strand beads" is a host outcome

A bead is stranded when nothing will resume it (`docs/reference/work-units/bead-lifecycles.md`). Causes, first match wins: `followup_failed`, `failed`, `stopped`, `lost`, `child_landed`, `close_failed`, `kept`, `unclosed` (`sase-core` `stranded_work/classify.rs`). Classifier states include `owned`, `delegated`, `settling` (120s grace), `stranded`, `blocked`, `unknown`.

The agent does not call `sase bead strand`. It ends. Host completion and the reducer decide. A skill the agent might call **before** giving up cannot cover the usual path: `bead_action: keep` with no successor, or a missing close (`unclosed`). Enforcement has to sit in host completion, with the classifier as the backstop.

### Plan authoring is already size-gated at launch, not at propose

`phase_requires_plan` is true only for `LARGE` and `XLARGE` (`src/sase/bead/work_prompt.py`). `sase_sizes.md` injects `#plan` only then. `handle_plan_propose_command` validates the file and stages PlanApproval. It does not look at `agent_meta.json` model facts. Any live root can propose. That is the gap, and it is a small CLI check.

The `/sase_plan` skill already says tale authoring is `large` work and epic authoring is `xlarge` work. The Bob note's single `@large` plan floor is weaker than that skill for epics.

### Default launches are already `@large`

`llm_provider.default_model` ships as `@large`. Shipped aliases (`src/sase/llm_provider/models.yml`):

| Alias | Target (abridged) |
| --- | --- |
| `@medium` | `claude/sonnet@xhigh \| … \| grok/grok-4.6@high` |
| `@large` | `claude/opus@high \| codex/gpt-6.1-sol@xhigh \| grok/grok-4.7@xhigh` |
| `@xlarge` | `claude/opus@xhigh \|\| codex/gpt-6.1-sol@xhigh \|\| grok/grok-4.7@xhigh` |

`decisions:size-alias-effort-ladder`: first appearance of a model from `@xlarge` down runs at `xhigh`; later appearances drop one effort rung. For Claude, `@large` → `@xlarge` is **opus `@high` → opus `@xhigh`**, same model, effort bump. For a `@medium` Grok 4.6 worker, the jump is a different model family.

So the question floor of `@xlarge` means **every default `@large` agent that asks will extra-hop**. That is what the notes ask for. It is also the expensive case. Keep the floor; make the hop automatic and payload-preserving so the human delay is one successor boot, not a lost question.

### Hijack escalate is a sibling, not this feature

`agent_hijack.escalation_ladder` defaults to `["@large", "@xlarge"]`. Human recovery on a HIJACKED row: `u` escalates to the next rung, or **Switch** at the top (`docs/reference/config/agents.md`; Rust `agent_hijack_escalation_target`). That path assumes a human already pressed `,k`.

This task is the opposite order: try a stronger model **before** the human. Reuse rung lookup, alias candidates, and `agent_meta` fields (`model_alias`, `model_alias_trail`, provider, model, effort). Do not walk "next rung" for questions/stranding — jump to the named floor. Do not auto-switch providers at the top; Switch is a human hijack choice.

Prior research `research:202611/agent_hijack_dependability/agent_hijack_dependability.md` is about making human takeover dependable. This feature reduces how often that takeover is the first response to a weak agent giving up.

### Native helpers cannot escalate

`decisions:helpers-return-roots-declare`: only the host-launched root stages turn-ending operations. The Claude helper guard already denies `sase questions`, `sase plan propose`, and `sase pipe` (`src/sase/llm_provider/_claude_helper_guard.py`). A helper that is stuck returns to its parent. Floors apply to the root. Add `/sase_escalate` to that deny list.

## Recommended solution

### Product rule

Each path that spends Bryan's attention has a **size floor**. Below the floor, SASE continues the **same session and numbered workspace** at the floor alias. At the floor, current human gates and stranded-bead remedies apply unchanged.

Shipped floors (config, not hardcoded):

| Action | Floor | Why |
| --- | --- | --- |
| `sase questions` | `@xlarge` | Only maximum-effort agents interrupt a human. |
| Would-be bead strand (`kept` / `unclosed` with no live owner) | `@xlarge` | Same bar as questions. |
| `sase plan propose` of a **tale** | `@large` | Matches `sase_sizes.md` and `#plan` injection. |
| `sase plan propose` of an **epic** | `@xlarge` | Matches `/sase_plan` ("authoring an epic is xlarge work"). |

**Adjustment (plan floor):** the Bob note uses one `@large` bar for every plan. Split tale vs epic. Epic plans spawn many workers; they deserve the higher floor already written into the plan skill.

### Mechanism: auto-pipe, one handoff slot

`sase questions` and `sase plan propose` already take the single staged-handoff reservation (`handoff_guard`, `acquire_staging_reservation`). They cannot also stage a pipe. Below the floor, **replace** the human-gate record with a pipe record:

1. Validate the payload (questions JSON, plan file) as today.
2. Read `agent_meta.json` model facts. Call a new sase-core function `attention_floor_decision` (rung lookup shared with hijack; target is the named floor, never a downgrade).
3. If the rung meets the floor, stage the existing questions or plan handoff.
4. If it does not, and `pipe_depth + 1 <= max_agent_pipe_chain` (default 8) and the floor alias has an available candidate, stage `sase pipe` to that concrete target with `--name escalate`. The successor prompt includes the original payload and the instruction: **try to resolve without a human; re-ask or re-propose only if still needed.** For a plan, critique and improve the draft, then propose. For questions, answer from context or convert to plan `decisions:` when that does not degrade the plan (`/sase_plan` already prefers decisions).
5. Print `Staged escalation to @xlarge (below question floor). Finish with /sase_final.` so the agent does not also try to wait on a question gate.
6. If the chain is full or the floor alias has no available candidate, **fail open to the original human gate**, and name why. Bryan still gets the question. The floor is "before a human when escalation can run."

**Adjustment (fail-open at the cap):** the notes say "always" escalate before a human. A full pipe chain or a disabled `@xlarge` pool would otherwise deadlock. Human attention is the remaining outlet.

**Adjustment (no auto-Switch):** hijack at the top rung switches provider. Auto-escalation must not silently move a Claude question onto Codex. If `@xlarge` is empty, fail open to the human.

### Strand intercept in host completion

This is the load-bearing half of "only `@xlarge` may strand."

When host completion would leave an assigned bead with no live owner, no staged handoff, and no pending monitor/gate (`kept` or `unclosed` in classifier terms), and the completing turn's rung is below `@xlarge`, the host stages the same escalate pipe as the completion epilogue (`decisions:handoffs-end-through-host-completion`). The 120s `settling` grace already exists; a successor adopted in that window never becomes `stranded`.

Do **not** auto-escalate these causes:

- `close_failed` — stitch/declaration recovery; human or host repair.
- `followup_failed` / `failed` / `lost` after an escalate successor already ran at the floor.
- Usage-limit provider stranding (`docs/reference/providers/usage.md`) — that is a drain/relaunch problem, a different "stranded."
- Turns that already staged a monitor, gate, or pipe.
- Native helpers (they cannot complete the root turn).

`wait_checks` keeps alerting only after an escalate successor at the floor has also left the bead unowned. Otherwise Bryan would get a stranded toast while `@xlarge` is still booting.

### `/sase_escalate` skill

Yes, add it — as the **allowed verb**, not as the only path.

Canonical command (new thin CLI, cli_rules apply):

```bash
sase escalate --reason 'stuck on architecture' --kind stuck
sase escalate --kind questions --payload questions.json
sase escalate --kind plan --payload sase_plan_foo.md
```

Implementation: compute the floor for `--kind`, refuse a downgrade, write a pipe staged record with lineage `{from_rung, to_rung, kind, payload_ref}` using the same `hijack_lineage`-style keys so a second hop knows the floor was already applied. Same workspace. Default `#fork:<this agent>` (transcript), falling back to brief when `continuation_budget` would trip — the same fork/brief split hijack already uses.

Amend:

- `/sase_handoff`: capability floors use `/sase_escalate`; user-asked role changes still use pipe.
- `/sase_questions` / `/sase_plan`: below the floor the CLI auto-escalates; do not retry `sase questions` on the same turn.
- Helper guard `ROOT_ONLY_SKILLS` and `ROOT_ONLY_ARGV_RULES`.
- Skill sources in `src/sase/macros/skills/`; deploy only after land (`generated_skills.md`).

Agents that call the skill before they are stuck still get a correct hop. Agents that skip it still hit the CLI and host intercepts.

### Where the policy lives

`decisions:rust-core-required` and the rust-core backend boundary: rung comparison and floor decisions are shared by CLI, host completion, and TUI lineage. Put `attention_floor_decision` in `sase_core` next to `agent_hijack_escalation_target`. Python owns config load, alias candidate assembly (already `build_alias_candidates`), staging I/O, and successor prompt text. Pin `sase-core-revision.txt` when the binding lands.

Config (permanent policy, not a feature flag — `sase_flags.md`: forever-tunable values are config):

```yaml
human_attention:
  question_floor: "@xlarge"
  strand_floor: "@xlarge"
  plan_floor_tale: "@large"
  plan_floor_epic: "@xlarge"
```

Setting a floor to `@xsmall` disables that gate. That is the off switch.

**Adjustment (beta only the strand intercept):** host auto-pipe on would-be strand can cost-storm a clan of small workers. Ship it behind a `beta` flag (`sase flag new`), default off, both-states tests, remove the flag when soak shows stranded-leaf counts drop without a matching `@xlarge` spend spike. Question and plan CLI floors ship as the product; they are the desired permanent policy.

### Successor prompt contract

The escalate successor is still a SASE root. It may ask or strand if it meets the floor. The prompt must say:

1. You were launched because the previous member was below the floor for this action.
2. Here is the payload (questions, plan path, or strand cause plus bead id).
3. Finish the work if you can. Prefer plan `decisions:` over new questions.
4. If you still need a human, `sase questions` / `sase plan propose` now succeed.
5. If you still cannot finish, close with a note or keep — you are allowed to strand.

One hop. No ladder walk through `@large` on the way to `@xlarge` for questions. Direct to the floor so `max_agent_pipe_chain` is not spent on intermediate rungs.

## Figure

**Reader question:** Who acts after an agent wants a human?

**Caption:** Each human-attention action has a size floor. Below the floor, SASE pipes a same-workspace successor at that alias. At the floor, or when a pipe cannot run, the human sees the question, plan, or stranded bead.

![Who acts after an agent wants a human?](escalate_stranded_questions_plans__grk_routing.png)

Rendered with mermaid-cli 12.0.0; SVG 668×1008 px, fit 88.6%. Source: `escalate_stranded_questions_plans__grk_routing.mmd`.

```mermaid
---
title: "Who acts after an agent wants a human?"
accTitle: "Human-attention floor routing"
accDescr: "Each human-attention action has a size floor. Below the floor, SASE pipes a same-workspace successor at that alias. At the floor, or when a pipe cannot run, the human sees the question, plan, or stranded bead."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 12
    wrappingWidth: 240
---
flowchart TD
  ACT["`**Agent reaches for a human**`"]
  KIND{{"`**Which action?**`"}}
  Q["`**Question**<br/>floor @xlarge`"]
  P["`**Plan propose**<br/>tale @large, epic @xlarge`"]
  S["`**Would-be strand**<br/>floor @xlarge`"]
  MEET{{"`**Current rung meets floor?**`"}}
  CAN{{"`**Pipe has room and a target?**`"}}
  PIPE["`**Auto-pipe successor**<br/>Same workspace`"]
  HUMAN["`**Human sees it**<br/>Question, plan, or stranded bead`"]
  ACT --> KIND
  KIND -->|Ask| Q
  KIND -->|Propose| P
  KIND -->|Keep or unclosed| S
  Q --> MEET
  P --> MEET
  S --> MEET
  MEET -->|Yes| HUMAN
  MEET -->|No| CAN
  CAN -->|Yes| PIPE
  CAN -->|No| HUMAN
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class ACT,Q,P,S,PIPE focus
  class KIND,MEET,CAN decision
  class HUMAN outcome
```

## Requirement adjustments (explicit)

1. **Enforcement is CLI + host completion.** The skill is required UX, not the guarantee.
2. **Epic plan floor is `@xlarge`.** Tale propose stays `@large`. Aligns with `/sase_plan` and `#plan` injection.
3. **Auto-pipe replaces the human gate** when below floor. Refuse-and-tell-the-agent-to-pipe is too leaky.
4. **Jump to the named floor**, not hijack's next-rung walk. A `@small` questioner goes to `@xlarge` in one hop.
5. **Fail open to the human** when the pipe chain is full or the floor alias has no candidate.
6. **No auto-Switch** of providers.
7. **Strand intercept covers `kept` and `unclosed` without a successor.** It does not cover `close_failed`, usage-limit drain, or an already-staged monitor/gate/pipe.
8. **Unknown provenance escalates.** Explicit `%model:codex/…` with no size alias is treated as below floor unless the concrete target is already a candidate of the floor alias (hijack already does this for unknown rungs).
9. **Copy-item questions still hop.** `sase questions` `copy` payloads (paths, chrome:// URLs) still go through `@xlarge`. The successor may keep the copy list. A physical-world question is delayed by one boot; a smarter model may still drop a needless question.
10. **Sudo, launch approval, and custom gates are unchanged.** Those are already human-required and cannot be answered by `@xlarge`.
11. **Beta-flag only the host strand intercept.** Question/plan floors are config.
12. **Helpers return; roots escalate.** Documented, guarded.

## Implementation sketch (epic)

Authoring this is `xlarge` work in `sase_sizes.md` terms (host completion + core policy + three CLIs). Split:

**Phase 1 — floors and intercepts (`large`).** sase-core `attention_floor_decision`; config keys; `sase escalate`; intercept in `questions_command_handler.py` and `plan_propose_handler.py`; skill sources; helper guard; tests with fakey plus recorded `agent_meta` alias trails. Goldens for the staged-handoff JSON shape.

**Phase 2 — strand intercept (`large`).** Host-completion epilogue: if the run would leave the assigned bead unowned and the rung is below `strand_floor`, stage the escalate pipe. Teach `wait_checks` to wait for that successor. Beta flag. Classifier tests for "settling then owned by escalate member."

**Phase 3 — polish (`small`).** TUI breadcrumb `escalated @medium → @xlarge`; doctor line when a floor alias is empty; docs on human-attention floors next to size aliases; Launch settings read-only display of the four floors.

Phase 1 alone already stops `@medium` workers from opening question and plan gates. Phase 2 is what makes "only `@xlarge` may strand" true.

## Risks

- **Cost storm.** A clan of eight `@small` phase workers that all keep their beads becomes eight `@xlarge` successors. Mitigate with the beta flag, one escalate per session per kind, and the existing pipe-chain cap.
- **Latency on real human questions.** Default `@large` agents extra-hop to opus `@xhigh` before Bryan sees the form. Acceptable if the payload is preserved and the successor can ask immediately.
- **False stranding.** An agent that correctly `keep`s because a monitor is about to start must have staged that monitor; otherwise the intercept is correct.
- **Continuation budget.** Forked transcripts can exceed `llm_provider.continuation_budget`; fall back to brief, as hijack does.
- **Rung identity.** Compare aliases, not concrete model equality. An `@large` opus `@high` agent is below `@xlarge` even though the family is the same. That is the policy.
- **Tests that fake `agent_meta`.** Hijack research showed production keys (`model_alias`, `llm_provider`, `reasoning_effort`) diverging from test fixtures. Floor tests must go through the real launch metadata writer.

## What I would not do

- Skill-only `/sase_escalate` with no CLI/host intercept.
- `sase launch request` / LaunchApproval for this hop (that is another human gate).
- A second escalation ladder beside `agent_hijack.escalation_ladder`.
- Blocking `sase final submit` until the agent "manually" pipes (confused agents will just end).
- Auto-escalating `close_failed` or provider usage-limit drains.
- Lowering the question floor to `@large` to save the effort bump. The notes are explicit; the hop is the product for default agents.

## Recommended next action

Write an epic plan that cites this report and `decisions:handoffs-end-through-host-completion`, `decisions:helpers-return-roots-declare`, `decisions:size-alias-effort-ladder`, `decisions:rust-core-required`. Phase 1 can land without the strand flag. Do not start with the skill template; start with the core floor function and the two CLI intercepts, then wrap them in `/sase_escalate`.
