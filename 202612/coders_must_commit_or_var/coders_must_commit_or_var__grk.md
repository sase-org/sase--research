# Coders must stitch or publish a reason

_Independent swarm report · researcher `grk` · 2026-12-15_

**Question.** How should SASE implement `^coders-must-commit-or-var` from `~/bob/sase.md` — certain agents (coders, most epic phase workers) must produce one or more commits or set `NO_COMMIT_REASON` — and is that plan a good idea?

**Sources.** The Bob task; decisions `host-owned-completion`, `handoffs-end-through-host-completion`, `single-turn-agents`, `helpers-return-roots-declare`, `rust-core-required`, `instructions-per-invocation`, `readable-agents-md`; `docs/reference/config/finalizers.md`; `src/sase/finalizers/{declaration_store,commit_execution,declaration_recovery}.py`; `/sase_final` and `/sase_var` skills; `STOP` in `src/sase/axe/run_agent_repeat_stop.py`; plan phase schema in sase-core `crates/sase_core/src/plan/validate.rs`; `#coder`, `#bd/work_phase_bead`, `#commit`/`#pr`/`#propose`; Agents-tab glyphs and FINAL deck. Peer reports from this swarm were not read.

## Verdict

The goal is right. The sketched mechanism — “a finalizer could probably be used for this,” plus a `NO_COMMIT_REASON` variable and a phase opt-out — is the right *family* of parts, aimed at the wrong gap if taken literally.

SASE already requires a host-owned stitch whenever the tree is dirty. Agents never create commits; they submit a declaration and `builtin@commit` runs `sase stitch create` (`decisions:host-owned-completion`). A coder who edits files and walks away already fails or recovers. The silent hole is the **clean** finish: `builtin@commit` treats a clean tree as `not_triggered`, `/sase_final` says “no payload required, return,” and the Agents row reads `DONE` with no stitch count.

**Recommended product:** an expected-commit host postcondition.

- Launch identity decides who must produce a stitch this turn (plan-chain `code`, bead phase/task/land, `#commit`/`#pr`/`#propose`).
- Epic phases default on; planners opt a phase out with `expect_commit: false` in plan frontmatter.
- After finalizers, the host accepts the turn if this turn produced an agent-authored stitch, an upheld typed deferral, or a reserved `NO_COMMIT_REASON` output variable.
- Missing all three fails the run and spends one declaration-style recovery turn.
- A published reason completes as `DONE` with a no-stitch chip, the reason in OUTPUT VARIABLES / Telegram, and FINAL-deck evidence.
- Ship behind a beta flag. Do not add a `%final`-deselectable instance, and do not teach agents to run `git commit`.

That is a small epic: classify and advertise first, enforce second, make the row obvious third.

## What the task asks

From `~/bob/sase.md` `^coders-must-commit-or-var` (in progress, created 2026-12-15):

> Start requiring that certain agents (e.g. coders) always either make (one or more) commits or setting a `NO_COMMIT_REASON` sase variable.
>
> Agents should be given the ability to opt-out of this "expected commit” behavior for specific epic phases agents (phases that just need to run certain commands or verify some state). Instruct agents, in the appropriate location(s), to use this opt-out (a frontmatter field?) where appropriate.
>
> Notes: I think a finalizer could probably be used for this?
>
> The Goal: Make it much more obvious when an agent that was probably supposed to commit do not do so.

Three surfaces: who is in the set, how a worker explains a clean finish, how a planner opts a phase out. One suggested enforcement home: a finalizer. One success metric: obviousness, not a hidden log line.

## Is this a good idea?

Yes. Expected-commit agents are the ones whose job is to land work in an ephemeral numbered workspace. Uncommitted work in that clone is lost work (`docs/reference/config/finalizers.md`). A `DONE` coder with no stitch is the same visual as a `DONE` coder who landed three, because agent rows do not show stitch count (`docs/reference/tui/agent-row-glyphs.md`). OUTPUT VARIABLES already appear in the Agents prompt panel and Telegram completion messages (`docs/reference/agents/output-variables.md`), so a published reason is already a first-class visible fact — if the host requires it.

The idea goes wrong if it is prompt policy, if it fights `decisions:host-owned-completion` by asking the model to `git commit`, or if it re-checks dirty trees the commit finalizer already owns.

## Critique of the sketched plan

### “Make commits” is already host-owned

`decisions:host-owned-completion`: a turn completes when selected finalizers are satisfied; the agent submits one atomic declaration; the agent never creates commits, branches, or PRs. `decisions:handoffs-end-through-host-completion` made every root turn, including handoffs, finish through `/sase_final` so edits are not abandoned on a kill path.

So the requirement cannot be “the coder ran `git commit`.” Satisfaction is **an agent-authored stitch this turn**: `builtin@commit` dispatched `sase stitch create` from an accepted declaration (commit, proposal, or pull request). That is the glossary stitch: the ordered change record the host already knows how to prove (`commit_results.json`).

**Adjustment.** Rewrite the Bob line as “produce one or more host-owned stitches this turn, or publish `NO_COMMIT_REASON`.” Keep `/sase_git_commit` out of this path.

### The silent hole is a clean tree, not a dirty one

`declaration_store.py` sets `builtin@commit`’s trigger to `dirty_repository` and `submission_required` only when dirty repositories exist (and the run is not carry/prepared). `commit_execution.py` `_handle_missing_or_omitted_commit_declaration` returns `success_result` when `dirty_state.is_clean`. `/sase_final` then says: if no payload is required, return after reading context.

Dirty unexplained work already gets:

- a required declaration,
- one recovery turn if the submission is missing (`declaration_recovery.py`),
- typed deferrals (`protected_paths`, `foreign_work`, `unsafe_content`, `belongs_to_another_turn`) that complete as distinct `deferred` with a notification,
- FINAL-deck states including deferred `⏸` (`docs/reference/tui/agent-statuses.md`).

A coder who never touches the tree, or who reverts everything, currently succeeds. That is the case the Bob goal names.

**Adjustment.** Do not add a second dirty-tree commit gate. Aim the new check at expected-commit agents whose turn produced **no agent-authored stitch**.

![Where does a silent coder finish hide?](figure_gap.png)

*Dirty trees already require a declaration. Clean expected-commit trees are the silent hole; the host should demand a stitch or a published reason. Rendered 817×486 px, fit 79.9%.*

### A deselectable finalizer instance is the wrong trust boundary

`%final:!commit` and `%final:none` clear removable defaults. `commit` ships in `defaults`, not `required` (`docs/reference/config/finalizers.md`). An expected-commit worker that can drop the instance can drop the check.

`decisions:host-owned-completion` rejected prompt-selected executors for the same reason: prompt text must not supply the completion policy. `STOP` is the better precedent: a reserved output variable that `sase var set` stores generically, and that the **runner** interprets (`src/sase/axe/run_agent_repeat_stop.py`). The worker publishes judgment; the host decides whether that judgment is enough.

**Adjustment.** Make expected-commit a host completion postcondition, selected from launch identity, not a `%final` instance the worker can remove. It may *read* `builtin@commit` stitch evidence. It must still run when commit was not selected.

### A skill-only or prompt-only rule will not be obvious

The `/sase_final` skill already tells every root to commit dirty repos. Coders still finish clean and silent because the skill also tells them to return when nothing is required. Adding “please set `NO_COMMIT_REASON`” to a skill, without a host check, is the same class of miss `decisions:helpers-return-roots-declare` documented for helpers invoking `sase final`: the sentence is coverage only where the host cannot tell.

**Adjustment.** Advertise the duty in `sase final context` and in the per-invocation instruction bundle so the same turn can comply. Enforce after the model returns. Missing reason spends one recovery turn, matching missing-declaration recovery.

### `NO_COMMIT_REASON` should not become a fifth deferral

Typed deferrals are claims about **dirty paths that must not be committed**, adjudicated against run evidence at submit time. A clean expected-commit finish is the opposite claim: there was nothing to land. Merging them would force a fake deferral on an empty obligation list, or would let a free-text var skip a dirty tree.

**Adjustment.** Keep deferrals for dirty trees. Keep `NO_COMMIT_REASON` for clean expected-commit finishes. An upheld deferral already satisfies expected-commit (the run is `deferred`, which is already obvious). A dirty tree plus `NO_COMMIT_REASON` and no deferral still has to commit.

### Frontmatter opt-out is the right planner control, and it needs sase-core

sase-core’s epic phase keys are a closed set: `id`, `title`, `depends_on`, `description`, `size`, `model`. Unknown keys error; `when` is reserved and always invalid (`crates/sase_core/src/plan/validate.rs` `PHASE_FIELDS`). A new field is a real schema change, which `decisions:rust-core-required` puts in `sase-core` with a pin bump in sase.

The `#bd/work_phase_bead` prompt tells the worker to do the bead’s work and close it. It does not know which phases are verify-only. `#plan` is appended only for `large`/`xlarge` phases (`docs/reference/work-units/bead-work.md`). Size is a bad proxy for “will this land source.”

**Adjustment.** Add `expect_commit` (boolean, default true when omitted) on epic phases. Instruct plan authors in `/sase_plan` and the phase-planning macros to set `expect_commit: false` on verify/inspect/command-only phases. Copy the resolved flag onto `agent_meta` at `sase bead work` render time so the host does not re-parse the plan at completion.

## Recommended solution

### 1. Classify at launch

Store `expect_commit: true|false` on the turn’s `agent_meta` (and in `sase final context`) from launch identity. Default **on** for:

| Launch identity | Why |
| --- | --- |
| Plan-chain role `code` (`--code`, `#coder`) | Tale implementation follow-up |
| `#bd/work_phase_bead` | Epic phase worker, unless the phase set `expect_commit: false` |
| `#bd/work_task` | Task-bead worker, same “probably supposed to land work” test |
| `#bd/land_epic` | Land agents close out remaining work |
| `SASE_COMMIT_METHOD` set (`#commit`, `#pr`, `#propose`) | The prompt already asked for a VCS rollover |

Default **off** for plan/feedback, research swarms, monitors, gates, questions, escalations, and ad-hoc prompts with no VCS macro. Helpers never declare (`decisions:helpers-return-roots-declare`); the root turn is the unit.

A later `%expect_commit` directive is optional sugar for ad-hoc opt-in. It is not required to ship the Bob task.

### 2. Prove a stitch the host already records

After `builtin@commit` (or after the controller’s last cycle), count **new agent-authored stitch markers** in `commit_results.json` from this turn’s accepted declaration. Include `create_commit`, `create_proposal`, and `create_pull_request`.

**Adjustment.** Do not count reconciliation auto-commits (done-plan status flips, beads `issues.jsonl` reprojection, Q&A-only prompt edits in `reconciliation_auto_commit.py`). Those are machine safety nets. A coder who only tripped an auto-commit has not landed assigned work.

Linked and `/sase_repo`-opened repos count if the stitch came from the declaration. Sidecar-only research dumps are a quality problem for mentors; v1 should not try to guess “the right repo.”

### 3. Publish `NO_COMMIT_REASON` the way `STOP` works

Keep the Bob name. Make it a reserved output-variable key:

```bash
sase var set NO_COMMIT_REASON --value "Verify-only phase; just check passed on an unchanged tree"
```

Host rules, v1:

- Non-empty trimmed string, minimum ~16 characters.
- Reject a small placeholder set (`n/a`, `none`, `no`, `ok`, `skip`).
- Structured `{kind, detail}` can wait; free text is what Telegram and OUTPUT VARIABLES already render.
- Read it from the current run’s `agent_meta.json` at completion, after the model returns (so a same-turn `sase var set` counts).
- Copy the value into finalizer evidence so the ⊛ FINAL receipt and `sase final status` show it.

Same-turn compliance: `sase final context` grows `expect_commit` and `expect_commit_satisfied`. The `/sase_final` skill, for this invocation only, says: if `expect_commit` is true and the tree is clean, set `NO_COMMIT_REASON` before returning. The per-invocation bundle (`decisions:instructions-per-invocation`) injects that paragraph only when the launch flag is on, so researchers are not told they must stitch.

### 4. Fail closed, then recover once

![When may an expected-commit agent finish without a stitch?](figure_policy.png)

*Launch policy, an agent-authored stitch, a typed deferral, or a published `NO_COMMIT_REASON` decide whether the host accepts the turn. Rendered 758×934 px, fit 86.2%.*

Outcomes:

| Evidence | Result |
| --- | --- |
| Policy off | Today’s `DONE` |
| Agent-authored stitch this turn | `DONE` |
| Upheld typed deferral | Existing `deferred` + notification |
| Valid `NO_COMMIT_REASON` | `DONE` plus a no-stitch chip and the reason on OUTPUT VARIABLES / Telegram / FINAL |
| None of the above | Fail completion; one recovery turn whose prompt says set the var or produce a stitch |

Recovery matches `ensure_final_declaration_or_recover`: bounded, explicit, same session. A garbage reason that passes the string gate is a mentor/quality issue; do not adjudicate prose the way deferrals adjudicate paths.

Prepared monitor completion already sealed a declaration; the monitor must not re-run this policy. Handoff `carry` of dirty trees stays the dirty-tree path. A clean expected-commit handoff (coder who only asked a question) still needs the var.

### 5. Make the row obvious

The Bob success metric is visibility. Enforcement without a row signal still hides behind `DONE`.

Minimum v1 chrome, all existing palettes:

- Agents-row chip after status: stitch count when `expect_commit` and stitches landed (for example `◉2`), or an amber no-stitch mark when the reason was published.
- ⊛ FINAL receipt line for the postcondition (success quiet, reason as `⚠` detail, failure red).
- Notification on the fail/recovery path, naming the agent and the command to inspect (`sase var get NO_COMMIT_REASON` / `sase final status`).
- Telegram already dumps output variables; no new channel.

Do not invent a new terminal status word unless the chip is too quiet in soak. `deferred` already occupies the “completed without committing dirty work” slot. A clean explained finish should stay `DONE` with a chip, so it does not land in the Failed bucket.

### 6. Phase opt-out and author instructions

sase-core additive field:

```yaml
phases:
  - id: verify
    title: Confirm the green tree
    depends_on: [core]
    size: small
    expect_commit: false
    description: "'Confirm the green tree' section: run just check; do not change source."
```

Omitted means true. `/sase_plan` and epic-planning macros tell authors to set false on phases that only verify, inspect, or run commands. `sase bead work` copies the bit onto the worker’s `agent_meta`. A worker cannot opt itself out; only the plan can. Land and tale-coder have no such field; they stay on.

`#bd/work_phase_bead` should mention the duty in one sentence when the flag is on, pointing at `sase var set NO_COMMIT_REASON`. Keep the existing “do not close the parent” rules.

### 7. Ship behind a beta flag

This will fail currently-green expected-commit runs that did nothing and said nothing. That is the point, and it will also false-fire on verify phases until planners opt them out.

`sase flag new expect_commit_policy -k beta` with both-states tests (`sase/memory/sase_flags.md`). Default off in the packaged config; enable in user/project config to soak. Removal deletes the Off branch and makes the postcondition unconditional.

## Implementation sketch

Epic, three phases, sase-core first:

1. **Classify and advertise.** sase-core phase field + plan-validate tests; sase pin bump; launch-time `expect_commit` on `agent_meta`; `sase final context` fields; conditional instruction-bundle paragraph; `/sase_final`, `/sase_var`, `/sase_plan`, and `#bd/work_phase_bead` text. Flag off: no behavior change except the field parsing.
2. **Enforce.** Host postcondition after commit evidence is written; reserved var validation; one recovery prompt; exclude auto-commits; tests around clean expected-commit, dirty commit, deferral, opted-out phase, `%final:none`, prepared completion, helper non-declaration.
3. **Show.** Row chip, FINAL receipt line, fail notification. Soak, then remove the flag.

Python owns instruction composition, TUI chrome, and the commit-provider evidence read. sase-core owns the plan field and, if TUI/CLI/Telegram must agree on classification, the launch-identity predicate (`decisions:rust-core-required` litmus). Do not reimplement stitch dispatch.

## Risks

- **Planners forget `expect_commit: false`.** Verify workers take a recovery turn and set the var. Acceptable friction; it teaches the field. Do not infer opt-out from titles.
- **Workers set boilerplate reasons.** Min length plus placeholder rejection; mentors still read the text. Closed `kind` enums can wait.
- **False satisfaction from auto-commits or sidecar-only stitches.** Exclude auto-commits in v1; treat “wrong repo” as out of scope.
- **`%final:none`.** Host policy still runs.
- **Carry/prepared/handoff.** Reuse those omission rules; do not require a var on a sealed prepared declaration.
- **Instruction size.** Keep the bundle paragraph short and invocation-conditional (`decisions:instructions-per-invocation`).

## What I would not do

- Prompt-only “please commit or set a var.”
- A new `%final` instance the worker can deselect.
- Teaching agents to `git commit`.
- Failing every clean agent, including research and questions.
- Reusing typed deferrals for clean trees.
- Inferring expect-commit from phase size or from “the prompt looks like coding.”

## Recommended decision for the lead

Accept the Bob goal. Implement it as **expected-commit host policy + reserved `NO_COMMIT_REASON` + phase `expect_commit: false` + row/FINAL visibility**, behind `expect_commit_policy`. Treat “commits” as host-owned stitches. Aim the new check at the clean-tree hole the commit finalizer already leaves open.

```mermaid
---
title: "When may an expected-commit agent finish without a stitch?"
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 12
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Expect a stitch?**`"}}
  Q2{{"`**Stitch this turn?**`"}}
  Q3{{"`**Typed deferral?**`"}}
  Q4{{"`**Reason published?**`"}}
  SKIP["`**DONE**<br/>Policy off`"]
  PASS["`**DONE**<br/>Host stitch landed`"]
  DEFER["`**DEFERRED**<br/>Dirty tree kept`"]
  REASON["`**DONE**<br/>No-stitch chip`"]
  FAIL["`**FAIL**<br/>One recovery turn`"]
  Q1 -->|No| SKIP
  Q1 -->|Yes| Q2
  Q2 -->|Yes| PASS
  Q2 -->|No| Q3
  Q3 -->|Yes| DEFER
  Q3 -->|No| Q4
  Q4 -->|Yes| REASON
  Q4 -->|No| FAIL
```
