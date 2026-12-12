# Escalate stranded work, questions, and sub-`@large` plans to a stronger model before a human

> **Research query:** Help me decide the best way to implement the
> `^escalate-stranded-and-qs` task in `~/bob/sase.md`: "Stranded agents and questions
> should always be escalated to `@xlarge` model alias before a human!", with the sub-item
> "Agents <`@large` should also escalate before proposing plans!" and the notes "no agent
> <`@large` should be allowed to propose plans. And only `@xlarge` agents should be
> allowed to strand beads or ask questions. Escalation support could be added as an
> `/sase_escalate` skill?" Critique the plan, call out any requirement adjustments, and
> end with a recommended solution.

Researcher: `cld` (independent report; one of four in this swarm). All data is from
athena on 2026-12-11; apollo and the Mac are not included.

## Bottom line

**Build it, but make the host enforce it. Do not rely on a skill alone.** The idea is
sound. Your own answers show it: on Nov 26, a `@medium` agent (muse-spark) asked you to
click through macOS settings, and you replied "Is there any way for you to handle this
programmatically? Think hard about this." The weakest models produce a steady share of
your interruptions, and the extra stronger-model turns are cheap at current volume (about
one a day).

1. **Questions.** About half of the questions whose asker is still on record came from
   agents below `@xlarge` (58 of 117). In a sample of 8 recent ones, 3 were instruction
   or procedure conflicts that a stronger model could likely settle. The other 5 needed
   something only you have: a physical click, a secret, or authority to overwrite a
   protected build.
2. **Plans.** Plans from agents below `@large` are rare: about 25 of roughly 3,900 plan
   gates. But **all 10 such epic plans since Oct 24 were auto-approved by `%auto` with no
   human review**. Every one came from an `@medium` coder (muse-spark, gpt-6-luna,
   grok-4.6), nine of them under epic land agents, inside the deep "Finish…" chains.
   These plans get no other quality check, so escalation is worth the most here.
3. **Stranded beads.** 157 beads are stranded across the `gh_*` projects right now. In
   103 of them, the last turn ran below `@xlarge`. About 3 a week are newly stranded by
   such agents. That is a small, affordable flow, but the 103-bead backlog must not be
   swept automatically.

**What I recommend** (details in [Recommended solution](#recommended-solution)):

- One shared, Rust-owned **escalation policy** that answers "is this turn below the rung
  this action requires?" It is generalized from the existing hijack "Escalate" ladder.
- **Stage-time auto-conversion.** When `sase questions` or `sase plan propose` runs
  below the required rung, it stages an escalation successor in the same agent session
  in place of the question or plan gate.
- A **`stranded_escalation` chop**, modeled on `epic_liveness`, that relaunches
  judgment-stranded beads once on `@xlarge` before they reach you.
- A thin **`sase agent escalate` CLI plus an `/sase_escalate` skill** for voluntary
  escalation.

The skill is the voluntary path. It cannot be the enforcement path.

## What the task's words mean in SASE today

- **Stranded.** A bead whose owning turn ended while nothing will resume it. The
  Rust reducer `stranded_work_reduce` (Python facade
  `src/sase/core/stranded_work_facade.py`, loader `src/sase/bead/stranded.py`) assigns
  a cause:
  - `unclosed`: ended without closing the bead;
  - `kept`: declared `bead_action: keep`;
  - `close_failed`, `child_landed`;
  - `failed`, `stopped`, `lost`, `followup_failed`.

  The cause wording is in `src/sase/bead/stranded_presentation.py:22-30`. The TUI shows
  a stranded bead as **⚐ STRANDED**. `%wait` waiters raise stranded-bead notifications
  (`src/sase/scripts/_chop_wait_checks_run.py:131`). So to "strand a bead" means to end
  a turn without closing it while arming no monitor, gate, or successor.
- **Questions.** `sase questions` stages a question handoff
  (`src/sase/main/questions_command_handler.py`). After the turn completes, the host
  adopts it as a question gate turn (`_adopt_questions`,
  `src/sase/axe/run_agent_exec_staged_adopters.py:248`). Since Oct 24, `%auto` never
  answers questions; every question waits for you.
- **Proposing plans.** `sase plan propose` stages a plan handoff, adopted by `_adopt_plan`
  (same file, line 203). The `sase_plan` skill already says "Authoring a tale plan is
  `large` work; authoring an epic plan is `xlarge` work"
  (`src/sase/macros/skills/sase_plan.md:34`). Nothing enforces it.
- **`@xlarge`.** An ordered fallback chain:
  `claude/opus@xhigh || codex/gpt-6.1-sol@xhigh || grok/grok-4.7@xhigh`.
  `@large` is a `|` pool of `claude/opus@high | codex/gpt-6.1-sol@xhigh |
  grok/grok-4.7@xhigh` (`src/sase/llm_provider/models.yml:347-370`). Your user config
  does not override either one.

### Building blocks that already exist

| Need | Existing piece | Where |
| --- | --- | --- |
| Hand the turn to a stronger model in the same session and workspace | `sase pipe -m @xlarge` (staged successor; inherits the chat via `#fork:`) | `src/sase/main/pipe_handler.py`; skill `sase_handoff.md` (restricted to explicit user requests) |
| Bound successor chains | `max_agent_pipe_chain: 8` | `src/sase/default_config.yml:75` |
| Decide which rung a run is on and pick a never-downgrade target | Hijack escalation policy: lineage → alias / alias trail → concrete-candidate membership; top rung "switches" provider | sase-core `crates/sase_core/src/agent_hijack/escalation.rs:153-325`; config `agent_hijack.escalation_ladder: ["@large", "@xlarge"]` (`default_config.yml:136`) |
| Record escalation lineage on a successor | `RecoveryLineage {hijack_id, from_rung, to_rung, predecessor}` | `src/sase/agent/hijack/_recovery_successor_common.py:91-129` |
| Continue a stranded bead | The stranded-resolve modal's "Continue" prefills `%id(bead=…) #fork:<last turn>` plus a stub | `src/sase/ace/tui/models/stranded_resolve.py:98-123` |
| Recover stuck work automatically, safely | The `epic_liveness` chop: rollout cutoff, 120 s grace, at most one durable submission per pass, persisted cursors | `default_config.yml:1501-1510`; `src/sase/scripts/sase_chop_epic_liveness.py` |

Nearly everything needed already exists. What is missing is a **policy that decides when
to escalate**, a **host trigger at each of the three boundaries**, and **visibility**.

## Evidence

### Questions (167 question gates, Jul – Dec 11)

I joined each `~/.sase/interaction_requests/question/*/request.json` to the asking turn's
`agent_meta.json`. Of the 167 gates, 117 still had metadata. I ranked each asker by its
alias, or else by its concrete model. Some older models are hard to place, so the split
is approximate.

| Asker rank | Count | Since Oct 1 |
| --- | ---: | ---: |
| `@xlarge`-class (opus@xhigh/max, Fable, sol/astra@xhigh) | 59 | 32 |
| Below `@xlarge` (`@large` 6, `@medium`/`@small` and similar 52) | 58 | 21 |
| Unknown (artifacts pruned) | 50 | 40 |

**What eight recent below-`@xlarge` questions asked** (Nov – Dec, with your answers):

| Agent | Question, paraphrased | Could a stronger model settle it? |
| --- | --- | --- |
| `bob-cli-ls.2.1.1` (gpt-6-luna) | "May the finalizer commit? The continuation said no commit decision." | **Likely.** Procedure confusion about host-owned completion. |
| `bob-cli-kx.2.1.8.1` (gpt-6-luna) | Commit versus a carried no-commit instruction | **Likely.** You chose to follow the explicit instruction. |
| `sase-1qz.11` (gpt-6-luna) | Plan says close flag bead `sase-1r1`; prompt says close only the assigned bead | **Likely.** The phase plan explicitly required it. You said "Allow both". |
| `1au.w0` (grok-4.6) | Turn on Full Disk Access for Remote Login on the Mac | No: a physical action |
| `1gm` (muse-spark) | Spotlight and Chrome settings on the Mac | No, but **you asked it to "think hard" about automating it** |
| `bob-cli-vb.5` (muse-spark) | Paste the Cloudflare analytics token | No: account or secret |
| `bob-cli-oj.4`, `bob-cli-mw.2` | Authorize overwriting a protected deployed plugin build | No: your authority |

So escalation would have removed roughly a third of these interruptions. It would have
added a few minutes of delay to the rest. A question that needs you is still only
answered after hours, so a few minutes matters little.

### Plans (2,688 tale-plan and 1,209 epic-plan gates, Jul – Dec 11)

- 1,823 tale plans came from `@xlarge`-class authors and 743 from `@large`. About **10
  came from below `@large`**, almost all grok-4.6 runs in Aug – Sep, when that model's
  tier is uncertain.
- Epic plans: 788 from `@xlarge`, 297 from `@large`, and **15 from below `@large`**.
  The 10 since Oct 24 all came from `@medium` agents (muse-spark ×5, grok-4.6 ×3,
  gpt-6-luna ×2). Nine were the tale-coder members of land agents (`*.land--code`,
  `*.land--2`). They include `bob-cli-an.6.6.6…land--code`, the deep chain the Dec 7
  `%auto` report flagged. **All 10 were auto-approved** (`caller: agent`, autonomy outcome
  `auto`) under the `epic_land` role's `standard` profile.

The pattern is a tale coder sized `@medium` that finds the work is bigger than a tale
and writes an epic itself. That epic then launches more agents without anyone
reviewing it.

### Stranded beads (current reducer output, all `gh_*` projects)

- **157 stranded**: sase 136, tailnet 16, bob-cli 5.
  - By last-turn rank: **103 below `@xlarge`**, 44 at `@xlarge`, 10 with no metadata.
  - The 103 date from August on (by first-stranded month: Aug 20, Sep 54, Oct 35, Nov
    48, counting all 157).
- **sase stranded phases (71).** 60 were last run below `@large` (`@medium` 40,
  `@small` 9, other 11). Only 2 were last run at `@xlarge`.
- **sase stranded epics (65).** Mostly `@xlarge`/`@large` land agents (54).
- **Causes (sase).** `unclosed` 99, `lost` 19, `kept` 13, `followup_failed` 5.
- **Newly stranded in the last 30 days and still open: 21.** 11 of them were last run
  below `@xlarge` (plus 3 with no metadata). Beads that stranded and were then fixed by
  hand do not appear, so this is a **lower bound** on the incoming rate.

### Cost

About 15–20 questions, 2–5 plans, and 12 or more strands a month come from agents below
the line. That is roughly **30–40 extra stronger-model turns a month**, against the
roughly 700 plan and epic-plan gates a month (November: 462 + 236) that already run mostly on `@xlarge`/`@large`. The cost is
negligible. Latency is a few minutes per escalated question.

### Tier metadata is unreliable, and the hijack policy has a latent downgrade

- **Most runs have no alias recorded.** In December, **974 of 1,595** runs have no
  `model_alias`. Many are generated successors on a concrete model, such as 381
  `codex/gpt-6-luna@xhigh` runs with no alias. **A tier check therefore has to work from
  the concrete provider/model/effort.** The hijack policy's step 3 already does this
  ("highest rung whose candidate set contains the stalled concrete").
- **Membership alone misranks runs above the top rung.** The hijack lookup asks only
  whether the concrete target is a member of a rung's candidate list. `claude/opus@max`
  and `claude/claude-fable-5@xhigh` are in no list. So a run launched as
  `%model:opus@max`, or on Fable, has unknown provenance and is sent to the first rung
  (`escalation.rs:256`, test `unknown_provenance_goes_to_first_rung`).
  - For escalation gating, this would **force your strongest models to escalate**.
  - In today's hijack panel, I believe "Escalate" on such a run picks the first
    `@large` candidate, `claude/opus@high`. That is a **downgrade labeled Escalate**.

  I found this by reading the code and did not reproduce it live. I have not filed a bead
  for it, because four researchers might each file one. The lead should decide. Phase 1
  below fixes it either way.

## Is this a good idea?

### For

1. **Your attention is the scarce resource, and you already ask for this behavior.** The
   "think hard" reply to `1gm` is exactly an escalation request done by hand.
2. **The weak-model share of interruptions is real and steady.** It is about half of the
   questions with a known asker, and about 85% of stranded phases.
3. **Plans from below `@large` are the riskiest kind of plan.** They go unreviewed under
   `%auto`, so a stronger author is the only check those epics get.
4. **It is cheap.** About one extra stronger-model turn a day.
5. **It reuses existing parts.** Staged `sase pipe` successors, the hijack rung policy and
   lineage, the stranded reducer and its "Continue" prompt, and the `epic_liveness`
   pattern.

### Against, and what escalation cannot fix

1. **Many questions need you no matter who asks.** Physical clicks, secrets, money, and
   authority to do destructive or protected things cannot be escalated away. An `@xlarge`
   successor that grants itself that authority would be worse than today. The successor
   prompt needs a hard **consent boundary**.
2. **Escalation does not fix infrastructure.** `lost`, `failed`, and `followup_failed`
   strands are crashes and lost follow-ups. A bigger model does not help, and
   auto-restart and retry already own those cases.
3. **"Always" collides with model pins you set on purpose.** In December you typed 65
   prompts that pinned a specific non-alias model (muse-spark ×10, grok-4.6@xhigh ×10,
   Fable ×10, gemini-4-neon ×5, …). Those are often provider tests. Silently swapping
   the model mid-session would ruin the test.
4. **A skill-only design would not work.** The weakest models follow meta-rules least
   reliably. Agents are not told their tier (alias metadata is missing on 61% of runs,
   and you decided on Oct 10 that agents are not told their autonomy). A crashed turn
   cannot run a skill.
5. **Naming collision.** "Escalation" already means two other things:
   - `sase tool run`'s *escalation block*: a foreground run handed to a monitor, exit 124
     (`src/sase/tool/routing.py:396`);
   - the release steward's escalation.

   A bare `sase escalate` would be ambiguous. Hijack's "Escalate" uses the same meaning
   as this task, so that is the family to join.

**Verdict:** worth doing, enforced by the host. Escalation should be one-way, recorded,
able to fail open, and measured.

## Adjustments to the requirements (called out explicitly)

| # | Your requirement | Adjusted to | Why |
| --- | --- | --- | --- |
| **A1** | "Agents <`@large`" and "only `@xlarge` agents" | Rank a turn by **capability**, in this order: escalation lineage → alias / alias trail → concrete model *dominance* (same provider and model at the same or higher effort counts as that rung) → a configured `escalation.top_models` list (e.g. `claude/claude-fable-*`). **Unknown counts as below the line.** | Alias labels are missing on 61% of runs. Membership alone misranks opus@max and Fable. |
| **A2** | "always" | **Exempt sessions whose root prompt you typed with a pinned concrete model** (config `escalation.respect_pinned_models: true`, default on). Size-routed and generated work still escalates. | Pinned models are often deliberate tests, and you are already the one reading those questions. Turn the knob off if you truly want "always". |
| **A3** | Only `@xlarge` may "strand beads" | Escalate **judgment strands only**: `unclosed`, `kept`, `close_failed`, `child_landed`. Never `stopped`, since you stopped it. `lost`, `failed`, and `followup_failed` stay with auto-restart and retry. **No backlog sweep**: use a rollout cutoff like `epic_liveness`, and give the stranded modal a manual "Escalate (@xlarge)" for the 103-bead backlog. | A bigger model does not fix a crash. Sweeping the backlog would launch about 100 agents on stale work. |
| **A4** | <`@large` "escalate before proposing plans" | Escalation target by plan tier: **tale → `@large`, epic → `@xlarge`**. `@large` authors keep proposing epics. | Matches `sase_plan`'s sizing text. Forcing `@large` epics (297 so far) up to `@xlarge` has no supporting evidence. |
| **A5** | Escalate questions "before a human" | The `@xlarge` successor **takes over the session's work**. It does not answer the weaker agent's gate: the weaker agent never publishes one. If it still needs you, it asks its own, better-formed question, and the card shows the original questions as provenance. | Keeps the Oct 24 rule that no agent answers a question meant for you. You see at most one question round. |
| **A6** | (unstated) | **Fail open.** If no target candidate is available (providers disabled or usage-limited), proceed to you as today, with "escalation unavailable: \<reason\>". | Escalation must never strand a question. |
| **A7** | (unstated) | Add **voluntary escalation**: any agent below `@xlarge` may escalate when stuck, not only at the three boundaries. The `/sase_escalate` skill teaches this. | Captures the "I'm out of my depth" moment before it turns into a strand. |
| **A8** | (unstated) | **Measure it.** Each escalation records an outcome: `resolved` or `forwarded(authority / physical / secret / preference / ambiguity)`. Reopen the policy if, after a month, more than about 70% of escalated questions are forwarded anyway. | The 3-of-8 sample is thin. Let real data decide whether escalation pays for its delay. |

## Alternatives I considered

1. **Skill only (`/sase_escalate` plus wording in `sase_questions` and `sase_plan`).**
   Cheapest to build. Rejected as the enforcement path, for the reasons in "Against" #4.
   Kept as the voluntary path.
2. **Refuse and instruct.** `sase questions` exits nonzero for low-rank callers and
   tells them to run `sase agent escalate`. Deterministic, but it adds a step at exactly
   the point where weak agents fail, and a refused agent may give up and strand instead.
   This is a fine fallback if auto-conversion proves too magical.
3. **An `@xlarge` "answerer" on the gate.** The gate stays pending while an `@xlarge`
   agent answers it, and the original cheap model continues. Cheaper per escalation, but
   an agent answering a human-facing gate is the pattern you removed on Oct 24 (D8,
   "answered blind"), and it muddies the gate's provenance. Worth revisiting only as a
   cost optimization once A8's data exists.
4. **A synchronous nested call inside `sase questions`**, as conflict repair does.
   Rejected:
   - it blocks the turn;
   - nested invokes are a finalizer-only special case (`src/sase/finalizers/owned_turn.py`);
   - nothing would show in the agent session.
5. **Size everything up** (route bead workers to `@large`/`@xlarge`). Rejected: most
   `@medium` work finishes fine. Only 71 phases in sase are stranded, out of thousands.
6. **Convert at adoption time instead of stage time.** Adoption can re-check provider
   availability, but the agent would then truthfully believe it "asked the user". Stage
   time keeps the agent's own **Staged** message and final reply honest. Concrete model
   choice still happens at successor launch, so freshness is not lost.

## Recommended solution

```mermaid
---
title: "Where does a human-facing boundary go under the proposal?"
accTitle: "Escalation routing for questions, plans, and strands"
accDescr: "A question, plan proposal, or judgment strand from an agent below the required rung goes to an @xlarge successor first; only that successor or an unavailable target reaches the human."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  T["`**Boundary hit**<br/>questions, plan propose, or judgment strand`"]
  Q1{{"`**At required rung?**`"}}
  Q2{{"`**Target rung available?**`"}}
  SUCC["`**Escalation successor**<br/>same session, @xlarge or @large`"]
  Q3{{"`**Resolved without human?**`"}}
  WORK["`**Work continues**<br/>successor finishes or hands back`"]
  HUMAN["`**Human gate**<br/>question, plan review, or ⚐ stranded`"]
  T --> Q1
  Q1 -->|"yes: unchanged"| HUMAN
  Q1 -->|"no"| Q2
  Q2 -->|"no: fail open, reason shown"| HUMAN
  Q2 ==>|"yes"| SUCC
  SUCC --> Q3
  Q3 -->|"yes"| WORK
  Q3 -->|"no: asks as top rung"| HUMAN
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class Q1,Q2,Q3 decision
  class T,HUMAN focus
  class SUCC,WORK outcome
  class SUCC proposed
```

_Only a stronger successor, or an escalation target that is unavailable, ever puts a
lower-rank agent's boundary in front of you. Requests from agents at or above the
required rung behave exactly as today._

This should be an **epic**: shared core policy, CLI, host hooks, a chop, and TUI
surfaces. Five phases follow. Phase 1 blocks the rest; phases 2–4 can run in parallel
after it.

### Phase 1: shared escalation policy in sase-core (`@xlarge`)

This is core logic under the Rust boundary rule: any frontend has to agree on it.

- **Generalize** `agent_hijack/escalation.rs` into an `agent_escalation` module.
  `agent_rung(facts, ladder, candidates, lineage, top_models)` adds two things to today's
  lookup:
  - **effort dominance**: same provider and model at the same or higher effort ranks at
    that rung, so `opus@max` ranks as `@xlarge`;
  - a **top-models pattern list**.

  Hijack switches to it, which fixes the hidden downgrade.
- **Decision function.** `escalation_decision(trigger, facts, policy)` returns
  `{action: proceed | escalate | fail_open, from_rung, to_rung, reason}`. The trigger is
  one of `question | tale_plan | epic_plan | strand | voluntary`.
- **Prompt builder.** `escalation_successor_prompt(request)` writes the successor prompt
  for each trigger. Every prompt carries the trigger payload: the questions JSON, the
  plan path and tier, or the stranded cause. Every prompt also carries the **consent
  boundary**:

  > Never grant yourself authority the user must give: destructive or protected
  > overwrites, secrets and accounts, spending, physical-world actions, or scope changes.
  > Ask those with `/sase_questions`. You are the top rung, so they go to the user.

  Each prompt also has a "resolve, then either finish or hand back with
  `sase pipe -m @<from_rung>`" instruction.
- **Config.** A top-level `escalation:` section:

  ```yaml
  escalation:
    ladder: ["@large", "@xlarge"]     # agent_hijack.escalation_ladder becomes an override
    require: {question: "@xlarge", tale_plan: "@large", epic_plan: "@xlarge", strand: "@xlarge"}
    top_models: ["claude/claude-fable-*"]
    respect_pinned_models: true
    strand_causes: [unclosed, kept, close_failed, child_landed]
  ```

  Then move `sase-core-revision.txt` past the new commit.

### Phase 2: `sase agent escalate` and `/sase_escalate` (`@large`)

- **CLI.** `sase agent escalate -r <reason> [-q <questions.json>] [-p <plan.md>] [-n <note>]`
  stages a pipe-kind handoff.
  - The successor is named `<session>--esc`, `--esc-0`, … (like `--mon` and `--gate`).
  - The target rung comes from the policy.
  - Successor meta carries `escalation_lineage {trigger, from_rung, to_rung,
    predecessor}`.
  - It refuses at the top rung: "you are the top rung; ask with `/sase_questions`".
  - Short aliases and sorted help, per `cli_rules.md`.
- **Skill.** A new `src/sase/macros/skills/sase_escalate.md` source (generated skill).
  It covers when to escalate voluntarily, what auto-conversion means, and the consent
  boundary. Cross-link it from `sase_questions.md` and `sase_plan.md`.

### Phase 3: enforcement at stage time (`@large`)

- **Questions.** In `questions_command_handler.py`, after validation, ask the policy.
  - If the answer is `escalate`, write the escalation staged record in place of the
    questions record. Print: "Staged escalation: your questions go to an `@xlarge`
    successor first; finish with `/sase_final`."
  - If the answer is `fail_open`, stage the question as today and attach the reason so
    the gate card shows it.
- **Plans.** Do the same in `sase plan propose`, keyed on the plan's validated `tier`.
  The successor gets the draft plan path. Its instructions: review or rewrite the plan,
  validate it, then propose it, or decide no plan is needed.
- **Surfaces.** Show the escalation in the Agents tab session (an `⇧ ESCALATED → @xlarge`
  member chip), and show the withheld questions in the session's QUESTIONS section as
  "escalated".

### Phase 4: `stranded_escalation` chop (`@large`)

- **Shape.** Clone the `epic_liveness` shape:
  - a per-project rollout cutoff, armed on the first pass with no launches;
  - a 120 s settle grace;
  - at most one durable submission per pass globally;
  - a ledger keyed on `(project, bead_id, stranded_since)`, so each stranded episode
    escalates **once**.
- **Eligibility.**
  - Cause is in `strand_causes`.
  - The last turn's rank is below `require.strand`.
  - No pinned-model exemption applies.
  - The bead is not already escalated in this episode.
- **Launch.** Reuse `stranded_continue_prompt` with `%model:@xlarge` and the escalation
  lineage. If the escalated run strands too, the bead surfaces as ⚐ STRANDED with "already
  escalated to `@xlarge`". That is the only path to you.
- **Backlog.** Add an "Escalate (`@xlarge`)" choice next to Continue and Close in
  `stranded_resolve_modal` for the backlog.

### Phase 5: measure and record (`@medium`)

- `sase agent escalate log`: escalations with outcome classes (A8). Successors report
  their outcome through `sase var` or the lineage record.
- After about a month, write a `decisions:` record: "Below-rung boundaries escalate
  before a human". Its reopen condition is the A8 threshold. Add a glossary term,
  **Agent Escalation**, that sets it apart from the tool-run escalation block. Both
  memory changes go through `/sase_memory_write`.

**Rollout.** Enforcement (phases 3–4) changes what you see, so ship it behind a `beta`
flag (`sase flag new agent_escalation`) and remove the flag when the epic lands, per
`sase_flags.md`. The knobs you will want to keep (`require`, `respect_pinned_models`,
`strand_causes`) are config, not flags.

**Interplay to watch.** Escalation improves who *writes* the follow-up epics in the deep
land-agent chains. It does not limit how deep those chains go. The Dec 7 report's
`epic: approve(max_depth=N)` tale is still the fix for that, and the two are independent.

## Open questions for you

1. Keep A2's pinned-model exemption, or truly escalate "always"?
2. For an escalated question, should the `@xlarge` successor finish the work (simplest),
   or should it be told to hand back down after unblocking (cheaper)? I recommend
   "finish, unless the remaining work is routine". The prompt allows both.
3. Should `@large` authors keep proposing epic plans (your literal rule, and my
   recommendation), or should epics require `@xlarge` too?

## Method and sources

- **Task and context:**
  - `~/bob/sase.md` (`^escalate-stranded-and-qs`);
  - `~/bob/ref/chat/auto_directive_status.md` and its source (the Dec 7 `%auto` status
    report);
  - prior research `research:202610/conflict_repair_xlarge_routing/conflict_repair_xlarge_routing.md`,
    read with `sase artifact read`.
- **Memory:**
  - `sase_beads.md`, `sase_sizes.md`, `sase_flags.md`, `cli_rules.md`;
  - glossary: hijack, gate, gate turn, monitor, turn, agent session;
  - decisions: `size-alias-effort-ladder`, `handoffs-end-through-host-completion`,
    `gates-never-block`.
- **Code (sase at `2cd570c338`):**
  - `src/sase/bead/stranded*.py`, `src/sase/core/stranded_work_facade.py`;
  - `src/sase/ace/tui/models/stranded_resolve.py`, `src/sase/agent/hijack/{config,core,_preview_recovery,recover_subject}.py`;
  - `src/sase/main/questions_command_handler.py`, `src/sase/axe/run_agent_exec_staged_adopters.py`;
  - `src/sase/llm_provider/models.yml`, `src/sase/default_config.yml`, `src/sase/scripts/sase_chop_epic_liveness.py`;
  - `src/sase/tool/routing.py`;
  - skills `sase_plan`, `sase_questions`, `sase_handoff`, `sase_final`.
- **sase-core:** `crates/sase_core/src/agent_hijack/escalation.rs`.
- **Data (athena only):**
  - 167 question, 2,688 plan, and 1,209 epic-plan gate bundles under
    `~/.sase/interaction_requests/`, joined to each asking turn's `agent_meta.json`;
  - December `agent_meta.json` files (1,595) for alias coverage;
  - the live stranded-work reducer output for every `gh_*` project.

  Ranks for models no longer in the aliases (gpt-5.5, grok-4.6@xhigh in August) are my
  approximation. Scripts were throwaway and kept outside every repo.
