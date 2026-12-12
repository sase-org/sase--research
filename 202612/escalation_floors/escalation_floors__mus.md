# Escalate stranded work and questions to `@xlarge` before human — research (`mus`)

- Task: `~/bob/sase.md` `^escalate-stranded-and-qs` — “Stranded agents and questions should always be escalated to `@xlarge` model alias before a human!” plus sub-bullet “Agents <`@large` should also escalate before proposing plans!” with Notes: “In effect, no agent <`@large` should be allowed to propose plans. And only `@xlarge` agents should be allowed to strand beads or ask questions. Escalation support could be added as an `/sase_escalate` skill.”
- Researcher: `mus` (swarm `6f`). Independent; peer reports not consulted.
- Date: 2026-12-11. Checkout: research repo, `202612/`.

## Verdict in one paragraph

Do not implement the task as written. The diagnosis is partly right — weak-model plans, weak-model questions, and blind retries of stranded work waste human time — but “always escalate to `@xlarge` before a human, and forbid <`@large` from planning/stranding/asking” is too broad, too expensive, and unenforceable at the layer proposed. Implement a narrower version: one-rung never-downgrade escalation for recoverable stranded leaves, a `@large` (not `@xlarge`) replanner gate for low-confidence questions and plans, and enforcement at validation/admission time rather than a voluntary `/sase_escalate` skill. Reserve automatic `@xlarge` for the small subset where measurement shows it wins.

## 1. What the task actually asks

From `~/bob/sase.md` (Next & In Progress, `[*]`, created 2026-11-25, kept/rotten-logged 5× since 2026-11-29):

> Stranded agents and questions should always be escalated to `@xlarge` model alias before a human!

Sub-requirements and notes in the file:

1. Agents <`@large` should escalate before proposing plans.
2. In effect, no agent <`@large` should be allowed to propose plans.
3. Only `@xlarge` agents should be allowed to strand beads or ask questions.
4. Escalation support could be added as an `/sase_escalate` skill.

There is no spec, no bead, no plan file attached — just this task text. Everything below interprets “stranded agents,” “questions,” “escalate,” and “`@large`/`@xlarge`” from the current code.

## 2. Background established from code

### 2.1 “Stranded” is a bead verdict, not an agent state

“Stranded agent” in SASE vocabulary is shorthand for stranded *work*: a candidate bead with no owner and nothing resuming it. Classification lives in the Rust core (`sase-core`, `crates/sase_core/src/stranded_work/`), per the Rust-core-boundary rule; Python only collects facts and renders.

- Entry: `src/sase/bead/stranded.py:load_stranded_report`, `src/sase/bead/stranded_facts.py`, `src/sase/core/stranded_work_facade.py:reduce_stranded_work`.
- Wire: `STRANDED_WORK_WIRE_SCHEMA_VERSION = 2`, verdict states `owned | delegated | settling | stranded | blocked | unknown`.
- Cause precedence (first match wins): `followup_failed, failed, stopped, lost, child_landed, close_failed, kept, unclosed` (`wire.rs`), with human sentences in `src/sase/bead/stranded_presentation.py:stranded_cause_sentence`.
- Rule order per bead: owner → delegation → unknown → settle grace (~120 s) → cause list (`classify.rs`).

Consequences for this task:

- Stranding is an *outcome* the reducer observes after the fact (e.g. “ended with `bead_action: keep`; nothing resumes it”). It is not a permission an agent holds. “Only `@xlarge` should be allowed to strand” cannot be enforced as an allow-list without redefining stranding as an action.
- Many stranded causes do not want a stronger model. `close_failed` / `kept` / `unclosed` often mean the worker finished but did not close, or deliberately kept the bead open; `child_landed` means a child epic landed while the phase stayed open. The cheapest fix is usually a human Close or a small Continue-fork, not an `@xlarge` re-derive from scratch.
- The current human path is already cheap: ACE Beads pane ⚐ stranded view, `StrandedResolveModal` (Continue-fork vs Close), `stranded_continue_prompt` builds `%id(bead=…) #fork:<last-turn>` (`src/sase/ace/tui/models/stranded_resolve.py`, `src/sase/ace/tui/modals/stranded_resolve_modal.py`, `src/sase/ace/tui/actions/_stranded_resolve_actions.py`). Continue reuses the last turn’s transcript; it does not rerun blind.

### 2.2 “Questions” already end through host completion

`sase questions '<json>'` (`src/sase/main/questions_command_handler.py`, skill `src/sase/macros/skills/sase_questions.md`) stages a question-gate handoff and exits; the turn completes through `/sase_final` and the host adopts a **question gate turn** that outlives the asker. Status shows `QUESTION` until answered, then `ANSWERED`; answering launches a follow-up whose prompt carries merged Q&A across rounds.

Governing decisions (read via `sase memory read roster:decisions`):

- `decisions:gates-never-block` + `decisions:handoffs-end-through-host-completion`: creating a gate/question never blocks; continuation is the gate shell’s follow-up.
- `decisions:single-turn-agents`: one provider turn; no waiting/polling.
- `decisions:helpers-return-roots-declare`: only roots declare; helpers return.

So “escalate questions to `@xlarge` before a human” must mean: instead of (or before) staging the question gate, launch a stronger-model successor to retry without asking. That is a real routing choice, but it must itself be a staged handoff, not a wait.

The plan skill already draws the line the task wants to redraw: “Ask now with `/sase_questions` only when the answer changes the tier, size, phase graph, or architecture. Embed a Plan Decision otherwise” (`src/sase/macros/skills/sase_plan.md`). Good questions are load-bearing; bad questions are the problem, not questions per se.

### 2.3 `@large` / `@xlarge` are size aliases with a governed effort ladder

- `src/sase/llm_provider/models.yml`: `large: claude/opus@high | codex/gpt-6.1-sol@xhigh | grok/grok-4.7@xhigh`; `xlarge: claude/opus@xhigh || codex/gpt-6.1-sol@xhigh || grok/grok-4.7@xhigh` (ordered fallback, not a pool).
- `decisions:size-alias-effort-ladder`: first appearance runs at `xhigh`, each reuse drops one rung; every alias must span >1 provider. `src/sase/llm_provider/model_policy.py` enforces it in `just check`/CI.
- `sase_sizes.md` (via `sase memory read sase_sizes.md`): one size scale for phases, task beads, tale plans. Only `large`/`xlarge` plan before implementing; tales must be `xsmall|small|medium` (single-agent direct work); new task beads default to `large`; `xlarge` is “rare … only when fairly confident the worker will author an epic plan.” Tale-plan authoring is itself `large` work; epic-plan authoring is `xlarge` work.

Cost implication: `@xlarge` is the maximum-effort alias by design (Opus at `xhigh` first). “Always escalate to `@xlarge` before a human” makes the most expensive tier the default pre-human step for every stall and every clarification.

### 2.4 Escalation already exists — for hijacks, not for stranded/questions

- `src/sase/default_config.yml:agent_hijack.escalation_ladder: ["@large", "@xlarge"]`, `src/sase/agent/hijack/config.py`, `src/sase/agent/hijack/core.py:hijack_escalation_target`. Hijack recovery offers Escalate / Continue / Instruct / Rerun; Escalate moves **one rung up, never down** (`recover_subject.py`, `_recovery_successor_common.py` lineage `hijack_lineage`), with `successor_context: fork | brief`. There is no `/sase_escalate` skill (`ls src/sase/macros/skills/`, grep for `sase_escalate` returns nothing).
- `sase tool` has “inline-then-escalate” (`src/sase/tool/inline_escalation.py`, `docs/reference/automation/tools.md`): run detached, follow inside the sync budget, print the shared escalation block and hand to a monitor at the budget. The pattern is: try cheap inline, then escalate mechanically — not “always start at max.”

The task’s proposed `/sase_escalate` skill would be the first *voluntary* escalation path: it asks a weak model to recognize its own inadequacy and escalate. Hijack escalation works because the *human or healer* picks Escalate with a computed never-downgrade target; nothing relies on the stalled agent’s self-judgment.

## 3. Critique — is this a good idea?

### What the task gets right

- Weak-model plans are expensive to review. A `small`/`medium` worker authoring an epic plan it cannot decompose wastes a human approval round plus a replanner round. Requiring planning-capable models for plan proposals matches `sase_sizes.md` and the plan skill’s “authoring an epic plan is `xlarge` work.”
- Weak-model questions are often avoidable. Small workers ask about things a stronger model could resolve from context, or ask non-load-bearing questions the plan skill says to embed as Plan Decisions. A replanner pass before bothering the human would cut noise.
- Blind human triage of stranded work is real toil. `failed` / `followup_failed` / `lost` with a usable `last_turn` sometimes just needs a stronger Continue-fork, and today the human must hand-compose it (albeit prefilled).

### Why “always `@xlarge` before human” is wrong as a blanket rule

1. **Cost and latency dominate.** Every stall and every clarification would burn an Opus-`xhigh` (or fallback-chain) run before the human sees it. For trivial questions (missing path, credential, approval to proceed) the human answer is seconds; the `@xlarge` pre-pass adds minutes and dollars and still ends at the human. For `close_failed`/`child_landed`/zombie-with-all-descendants-closed, the right action is Close, which no model improves.
2. **Stronger model does not fix missing information.** Questions that genuinely need a human (facts outside the repo, permissions, taste) are not reasoning failures. Escalating them first is pure waste; the `@xlarge` agent will either hallucinate the answer or re-ask the same question at higher cost.
3. **Stranding is not a model privilege.** Enforcing “only `@xlarge` may strand” mistakes an observed outcome for an action. A `small` worker that hits a real blocker *should* strand (or keep) rather than thrash; forbidding it stranding just hides the signal or forces a fake close. What can be governed is *recovery routing*, not stranding permission.
4. **A voluntary skill will not be used when needed.** The agents most in need of escalation are the least able to judge it. Enforcement must live where the weak agent cannot bypass it: `sase plan validate` / `sase plan propose` admission, bead-work launch routing, and the question-gate front door — not a skill the worker may or may not call.
5. **One rung is usually enough; `@xlarge` jumps two.** The hijack ladder already encodes the sane policy: `<@large → @large → @xlarge`, never down. Jumping `small`/`medium` straight to `@xlarge` skips the `@large` replanner that handles most planning/question debt, and violates the spirit of the effort ladder (capability should come from the model, but cost should scale gradually).
6. **It masks root causes.** Stranded rates by cause and asker-model alias are currently the diagnostic. Auto-escalating everything to `@xlarge` before the human sees it destroys that signal and lets bad launch sizing, bad bead sizing, and bad question discipline persist. Instrument first.
7. **Plan authorship is already size-gated in effect.** Tales (the only thing `small`/`medium` should author, and they implement directly rather than “proposing plans”) vs epics (which need `large`/`xlarge`) already exists. A blanket “no agent <`@large` may propose plans” either restates this or wrongly bans `large` tale-plan flows that work today. The gap is enforcement at `plan propose` time (record the proposer’s alias and reject/flag epic proposals from <`@large`), not a new escalation ritual.

### Smaller but real issues with the proposal as written

- `/sase_escalate` as a *skill* duplicates hijack recovery, `sase agent recover/restart/readopt`, `sase bead work`, and monitor/question handoffs without specifying which it calls. A fifth recovery path is the opposite of what the codebase needs.
- “Stranded agents … before a human” conflates two different humans-in-the-loop: stranded *recovery* (Continue/Close, often human-triaged in ACE) and question *answering* (the question gate). They need different policies; one rule fits neither.
- No mention of `bead_action`, settle grace, delegation, or `blocked_by` propagation. Auto-escalating a `blocked` bead’s leaf while its blocker is still stranded multiplies work; the reducer already distinguishes these.

## 4. Adjustments to the requirements (explicit)

If this task is kept, rewrite it as follows (deletions struck, additions the recommendation):

- ~~Always escalate stranded work to `@xlarge` before a human.~~ → **Route recoverable stranded leaves to a one-rung-up Continue-fork; surface Close-or-human for the rest. Record asker/owner alias on every stranded verdict so routing can be measured.**
- ~~Always escalate questions to `@xlarge` before a human.~~ → **Gate questions from <`@large` through a `@large` replanner that may convert them to Plan Decisions or a single sharper question; only escalate to `@xlarge` when the replanner declares the question architecture-shaping and still unanswerable from context.**
- ~~No agent <`@large` may propose plans / only `@xlarge` may strand or ask.~~ → **Reject epic-plan proposals recorded from <`@large` at `sase plan propose` validation; require `large`+ for tale-plan proposals that request human approval. Stranding and asking stay permitted at all sizes (they are signals), but their *recovery/answering* routes by size.**
- ~~New `/sase_escalate` skill.~~ → **No new skill. Reuse the hijack escalation walk (`hijack_escalation_target`, never-downgrade, `fork` context) and the existing Continue-fork prompt; expose it as a `sase agent recover --escalate` / stranded-modal default, not a worker-invoked skill.**

Justification for each adjustment is in §3; the theme is the same: move the decision from the weak worker’s discretion to admission/validation/routing, escalate one rung by default, and keep the human path cheap for Close-type outcomes.

## 5. Recommended solution

### Phase 0 — instrument (no behavior change, one small change)

1. Attach `asker_alias` / `owner_alias` (and trail/origin, cf. `run_agent_directives_flow.py` model-alias trail) to question-gate records and stranded verdict facts. Today the reducer sees member facts but not the size alias that produced them; without this, no escalation policy can be tuned or audited.
2. Add a weekly/monthly report: stranded count by cause × owner alias; question count by asker alias × (answered-from-context vs answered-by-human vs converted-to-decision); plan-proposal rejection/approval rate by proposer alias. This is the experiment baseline. Cost: small; lives in Python + existing telemetry, with any shared shaping in `sase-core` per the core-boundary rule.

### Phase 1 — enforce where workers cannot bypass (the actual fix)

1. **Plans:** at `sase plan propose`, record proposer alias; reject epic proposals from <`@large` with a pointer to re-launch at `@large`+ (or auto-relaunch the replanner once at `@large`, then propose). This implements “<`@large` escalate before proposing plans” without trusting the worker to do it. Tale direct-implementation stays as-is.
2. **Questions:** add a `@large` replanner pre-pass for questions staged from <`@large` (mechanical, like inline-then-escalate: try to resolve/convert to Plan Decisions inline at `@large`; only stage the human gate if the replanner certifies the question is load-bearing and unanswerable from context). Never let <`@large` go straight to `@xlarge` or straight to human for architecture-shaping questions; never force `@xlarge` for facts-only questions.
3. **Stranded:** change the stranded-resolve default, not the worker. For leaves with a usable `last_turn` and cause in (`failed`, `followup_failed`, `lost`, `stopped`) offer **Continue-fork at one rung up** (reuse `hijack_escalation_target` + `successor_context: fork`, same workspace claim) as the primary button; for (`close_failed`, `kept`, `unclosed`, `child_landed`, no-`last_turn`, zombie-closed) keep human Close / `sase bead work` as primary. One rung, not always `@xlarge`. This is a TUI/CLI routing change plus `sase agent recover` flag — no new skill, no worker self-escalation.

### Phase 2 — conditional `@xlarge` pre-human (only if Phase 1 data justifies)

Enable automatic `@xlarge` Continue-fork before human triage **only** for the slice where Phase 0–1 shows `@large` recovery failing and `@xlarge` succeeding at a rate that pays for its cost (suggest: `followup_failed` epics with full context exceeding `@large`’s effective window, or repeated `failed` on the same bead). Put it behind a config flag (cf. `agent_hijack.escalation_ladder`, `agent_auto_restart` kill-switches), default off, with per-bead opt-out. Never for questions needing human facts.

### What not to build

- No `/sase_escalate` skill. Workers invoking their own escalation is unreliable and adds a fifth recovery path. Escalation is a routing/admission decision owned by the host/leader, like hijack Escalate and tool inline-then-escalate.
- No “only `@xlarge` may strand/ask” permission. Keep stranding and asking as size-independent signals; govern their downstream routing.
- No blanket `@xlarge`-before-human. It burns the most expensive tier on Close-type outcomes and human-fact questions, destroys the sizing diagnostic, and skips the `@large` rung that resolves most debt.

## 6. How to validate

- `just check` (policy tests for alias ladder, `plan validate` proposer-size rejection, stranded routing unit tests through `reduce_stranded_work` fakes — not by weakening existing tests).
- Manual: strand a `medium` epic phase (`failed` with `last_turn`), confirm Continue-fork offers one-rung-up (not `@xlarge` jump); stage a `small` question, confirm `@large` replanner converts or sharpens it before any human gate; attempt an epic `plan propose` from a `small` proposer, confirm rejection with relaunch hint.
- Measure for one month: stranded-recovery success by recovery alias, question human-answer rate before/after replanner, plan approval rate by proposer alias, and marginal token cost of each escalation. Promote to Phase 2 only on positive ROI.

## 7. Key references used

- Task: `~/bob/sase.md:124` (`^escalate-stranded-and-qs`).
- Stranded: `src/sase/bead/stranded.py`, `src/sase/bead/stranded_facts.py`, `src/sase/core/stranded_work_facade.py`, `src/sase/bead/stranded_presentation.py`, `sase-core/crates/sase_core/src/stranded_work/{wire,classify}.rs`, `src/sase/ace/tui/models/stranded_resolve.py`, `src/sase/ace/tui/modals/stranded_resolve_modal.py`, `src/sase/ace/tui/actions/_stranded_resolve_actions.py`.
- Questions/gates/handoffs: `src/sase/main/questions_command_handler.py`, `src/sase/macros/skills/sase_questions.md`, `src/sase/macros/skills/sase_plan.md`, `src/sase/macros/skills/sase_gate.md`; decisions `gates-never-block`, `handoffs-end-through-host-completion`, `single-turn-agents`, `helpers-return-roots-declare` (via `sase memory read roster:decisions`).
- Sizes/escalation: `src/sase/llm_provider/models.yml` (`large`/`xlarge` targets), `src/sase/llm_provider/model_policy.py`, `decisions:size-alias-effort-ladder`, `sase_sizes.md`, `src/sase/default_config.yml:agent_hijack`, `src/sase/agent/hijack/{config,core,recover_subject}.py`, `src/sase/tool/inline_escalation.py`.
- Absence checked: no `/sase_escalate` skill exists; no `@large`/`@xlarge` hard gate on `plan propose` today.
