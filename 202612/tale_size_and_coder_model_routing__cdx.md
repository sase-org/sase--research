# Large tales and explicit coder models

Independent implementation research by cdx, 2026-12-18. Source task `sase.md#^allow-l-and-xl-tales` in Bob.

**I would support both requests. Fix explicit coder selection first.** The motivating case is an Opus planner handing a bounded change to an Opus coder. A medium tale can express that choice once SASE honors the existing `model` field. Separately, allow an explicitly requested `large` or `xlarge` tale to select a stronger default pool for one coder. Keep the ordinary planning guidance conservative.

## What the user would do

For Opus on both turns, launch the planner with `%model:claude/opus@xhigh` and ask it in prose to use Opus at xhigh for the coder too. For example, use the following prompt and frontmatter.

```text
+sase %model:claude/opus@xhigh #plan
Preserve file permissions during atomic replacement. Write a tale.
Use Claude Opus at xhigh for the implementation agent too.
```

```yaml
---
tier: tale
title: Preserve file permissions during atomic replacement
goal: Replacing an existing file preserves its permissions.
size: medium
model: "claude/opus@xhigh"
---
```

The body still needs an implementation plan. The directives on the planner are stripped before the agent sees the prompt. A model chosen for that turn alone gives no instruction about the next one. If the user asks for an XL tale too, write `size: xlarge`. If they ask only for the XL routing pool, `model: "@xlarge"` works with an ordinary size under the proposal. Quote leading `@` in YAML.

There is a **workaround today** for manual approval of an otherwise valid tale.

```sh
sase plan approve PLAN -m claude/opus@xhigh
```

Replace `PLAN` with the proposal name. This chooses the coder for this approval. The authored field is valuable for automatic approval, review and subsequent fresh launches, where nobody may retype an override.

**Why XL alone cannot promise Opus.** The shipped `@xlarge` in `src/sase/llm_provider/models.yml:383–390` rotates between Claude Opus and an Antigravity Gemini model, with Codex as fallback. A local preview selected Gemini. Users can change the pool. The explicit expression selects Claude's Opus family and an effort level. Even `opus` is a moving provider alias, so use a supported full model ID if a particular version matters. Anthropic's [model configuration reference](https://code.claude.com/docs/en/model-config#model-aliases) also distinguishes `opusplan`, which switches to Sonnet for execution. SASE already separates the two launches.

## What actually happens today

I read the task and its child and note via `bob query`. I inspected SASE `f3c0e1ad89` and sase-core `8203e7cd42`. The relevant core plan, model route, model validity and bead wire sources matched SASE's CI revision `1185cadcd9`. The probes used the checkout's editable environment with `sase-core-rs 0.46.8`.

I generated temporary tales with a title, goal and body, called `validate_plan` in all three modes, and compared the shared default with the direct approval resolver. These are observed results before any changes.

| Authored size | Authored model | Authoring and archived | Launch result | Default coder directive |
|---|---|---|---|---|
| small | omitted | pass | small | `@small` |
| medium | `claude/opus@xhigh` | pass | medium, model retained | `@medium` |
| small | `"@xlarge"` | pass | small, model retained | `@small` |
| large or xlarge | omitted | error | medium with warning | `@medium` |
| xlarge | `claude/opus@xhigh` | error | medium with warning, model retained | `@medium` |
| omitted | omitted | error | medium with warning | `@medium` |
| bogus | omitted | error | error | blocked by validation |

A direct `sase plan approve <temporary-file> -n -P sase` showed `%model:@medium` for the medium Opus case. Adding `-m claude/opus@xhigh` produced the expected Opus prompt. The XL dry run also printed medium. A successful launch-mode preview cannot prove that a strict archive write will succeed.

Two independent causes explain the discrepancy.

1. **Intentional size limit.** Core commit `f2c28e7c` and SASE `dcb243b753` introduced the three-size rule on August 10. In `sase-core/crates/sase_core/src/plan/validate.rs:870–935`, launch mode lowers L and XL to medium with `tale-size-invalid`. Authoring and archived modes reject them. The five-way alias map already works, verified through `size_model_route_alias` for every size. A new alias or a change to provider defaults cannot fix the earlier normalization.
2. **Lost model.** The same validator already defines `model` for a tale coder and an epic land agent, and validates it through the same helper as a phase model (lines 278–287, 619, 1061–63 and 1401–29). `src/sase/sdd/plan_validate.py` retains it. `src/sase/tale_followup_routing.py:31` calls `phase_model_directive_value(None, size=plan.size)`. That explicit `None` discards the choice. Here and below, abbreviated Python module paths are relative to `src/sase/`. The existing helper in `bead/work_prompt.py:51–60` already accepts an explicit value.

I substituted `phase_model_directive_value(plan.model, size=plan.size)` **in memory** for the default in `prepare_accepted_plan_successor`, using the host-v2 reference path, synthetic approval data and mocked persistence. I parsed the generated prompts without launching agents. The medium example produced Claude Opus with `xhigh`, a small tale with `"@xlarge"` kept its alias, and the legacy picker value `worker` deferred to the plan. A picker choice won over the plan, then a custom prompt directive won over both. The optional commit request survived and no prompt added `#plan`. XL without a model still yielded medium under the existing validator. This isolates the two changes. I did not run a live approval, provider invocation or a modified Rust build.

## Critique and requirement adjustments

**The current restriction has a useful purpose.** The size guidance treats L as needing a planning handoff and XL as likely needing several workers. An already approved tale has had its planning handoff. Some changes are reasoning-intensive yet tightly coupled enough for one reviewable implementation. Forcing those into a one-phase epic adds coordination, a land step and possibly another plan. Conversely, a larger pool cannot turn independent deliverables into a coherent single change. Keep choosing an epic for separately assignable work, dependencies or distinct integration checkpoints.

I would make the following requirements explicit.

- **Treat “if I ask for it” as an authoring rule.** A planner should normally choose XS through M. Use L or XL only when the user asks for that tale size, and write a model only when the user requests a coder model or routing alias. An Opus planner, an XL parent phase or a general request for thoroughness implies neither. Treat a hand-authored valid file as intentional. This matches the existing phase-model convention in `main/plan_explain.py`. It does leave a risk that a planner overreaches under `%auto`. If a hard spending limit is required, enforce it with trusted launch or reviewer authorization covering **both** size and model overrides. Neither a planner-written confirmation field nor prose matching establishes that authorization. I would leave that larger policy change out of this task.
- **One coder at every tale size.** Size supplies the default capability. Tier determines the execution shape. Retain the commit expectation and its explicit `expect_commit: false` exception. Keep L/XL phases and task workers on their existing planning path. A large tale must never recursively request planning just because of its size.
- **Keep size required even with a model.** An explicit model selects the requested route independently of scope. Keep the size visible when the chosen model differs. Continue to allow only canonical lower-case size names. No new `coder_model` frontmatter, inheritance keyword, approval flag or separate cap on model choice.
- **Make the change to old files deliberate.** On a fresh approval or recovery that recomputes the route, honor stored L/XL and previously ignored tale models. Warn in release notes that a rerun may be more expensive or target a different provider. A reviewer can choose `-m @medium` to retain the old size fallback. Do not rewrite history or recalculate an already recorded successor. Preserve the launch-only missing-size warning and medium default, with any explicit model taking precedence. Leave malformed sizes invalid and archive checks strict. I did not inventory private historical plans, so the number affected is unknown.

The smallest alternative is to fix `model` alone and express expensive routing with `model: "@xlarge"`. It solves the Opus example, avoids reinterpreting old sizes and keeps the original scope taxonomy. It still rejects an expressly requested XL tale and forces users to encode a size preference in two different ways across plan tiers. I would ship that subset first only if rollout needs splitting. Simply widening sizes leaves the model bug intact. Automatically mirroring the planner risks an unexpected premium coder on every routine plan and cannot reliably reproduce a rotating alias.

## Implementation boundaries

I would require correct validation, safe model handling, matching launch paths and accurate existing displays for release. Richer review labels and live dry-run details can follow separately if they expand the change substantially.

### 1. Keep validation and routing consistent

In core `plan/validate.rs`, reuse `is_plan_size` for tale values, share the five-value field type, update the tale description and diagnostics, and delete the oversize-to-medium branch and redundant `is_tale_size`. Retain missing-size behavior by mode. Keep `size` invalid at the top of an epic. Check both schema output and normalized values through `crates/sase_core_py/src/plans/`. Existing size and model wire fields suffice.

Use this priority everywhere a tale actually launches a coder. Stop at the first applicable source.

| Priority | Source | Handling |
|---|---|---|
| 1 | `%model` or `%m` in the custom coder prompt | Keep the directive in place, add no prefix |
| 2 | Explicit approval picker or `-m` | Keep the reviewer override, with the historical picker sentinel `worker` meaning no selection |
| 3 | Approved tale's top-level `model` | Preserve provider, alias and optional effort |
| 4 | Validated tale size | Use the matching public `@<size>` alias |

Pass the validated tale's model into the existing phase formatter for the default. Do not call `phase_requires_plan` to build a tale prompt. For shared policy beyond that wiring, keep deterministic selection in core `model_route.rs` with thin Python adapters. If extracting the duplicated precedence, pass structured facts such as the presence of a custom directive, picker value, authored tier, model and normalized size. Return the selected expression and its source. Leave prompt parsing, plugin lookup and file I/O with existing adapters. Avoid adding a second Python implementation of the size map.

- **Gate and runner.** `plan_gate_turn/followup.py:196–213` delegates to `axe/run_agent_exec_plan_accept.py:579–691`. The latter handles a custom prompt first, then `axe/run_agent_exec_plan_accept_models.py` handles the picker and shared default. Preserve the reviewed handoff file choice, including the host-v2 logical reference, and resolve effort from the coder prompt. Verify alias provenance is cleared for concrete models and retained for aliases. Commit-only, rejection, feedback and epic execution do not select a tale coder.
- **Direct approval and recovery.** `main/plan_direct_approval_resolve.py:91,181,261` already has launch validation and invokes the resolver on both paths. Reuse that result. Remove the catch-all returning `@medium` in `main/plan_direct_approval_placement.py:_size_directive` and surface malformed custom directives consistently. A validation or read error should leave the user an actionable refusal. Missing size already has exactly one compatibility rule in Rust.
- **Epic converted to tale.** I validated a synthetic epic with a land model as a tale. `_plan_approval_protocol.py:136–166` rewrites only the tier for validation, retaining the land model and defaulting the missing size. The archive normalization in `sdd/plan_archive.py:118–123` also retains the field. Passing `plan.model` blindly would silently turn the land selection into a coder pin. For supported conversions, drop the original epic's model from the effective tale and its archived copy, leave the source intact, and allow an explicit reviewer override. Apply the same conversion to archive repair in `bead/plan_archive_doctor.py` and check `sdd/_write.py`. Use the original tier before rewriting it. Preserve normal epic land and phase behavior.

### 2. Check the selected expression before accepting work

Structural plan validation checks a nonempty model string and control characters (`sase-core/crates/sase_core/src/bead/wire.rs:411–418`). My synthetic `"@missing-model-alias"` passed all three plan modes. The existing Rust `classify_model_value` with `llm_provider/model_validity.py:model_validity_snapshot()` rejected that alias without consuming a pool choice. It also accepted `claude/opus high` because a known provider can have an opaque model ID. Classification alone cannot make raw string interpolation safe or establish that an account can use a model.

Keep archived documents readable independent of today's provider catalog. At approval, check the winning plan expression against the launch environment after normal formatting, and ensure that it serializes as exactly one model argument. Reuse the quoting rules in `macro/_directive_edit_model.py` or reject unrepresentable forms with a field-specific error. Preserve legitimate provider-local paths and effort suffixes. Avoid treating a model string as extra prompt text. Allow a reviewer override to rescue a stale alias. Do not silently substitute a size when an explicit route fails.

For live gates the durable decision precedes option-command execution. `notification_gates/executor.py:228–252` calls `GateAdapter.preflight_decision` before `accept_gate_decision`. Extend that preflight with the reviewed file and effective approval inputs for coder launches, including automatic ones. Checking only in `_plan_gate_command.py` or during successor preparation is too late to keep a bad choice pending. For direct approval, use the same check when resolving the preview, before archive or launch side effects. Keep availability and final pool selection at launch. Preview must never advance a cursor.

### 3. Show and teach the actual behavior

- `sdd/_plan_display_loading.py:155–206` already consumes launch validation. `main/plan_show_render.py:54–55,115–125` independently caps authored sizes at medium. Remove the three-size allowlist. Use the existing five-size presentation helper and show the default marker only on a successfully defaulted missing size. Avoid changing the versioned JSON in `plan_show/model.py` just for rendering.
- Show the coder expression and its source separately from the proposer in review. `ace/tui/modals/approve_options_modal.py` already calls the shared helper for the default. Show the literal alias or explicit model with effort alongside any non-consuming preview. `main/plan_approve_pending.py` currently omits model inputs from the live dry run, while direct approval renders a model. Bring these into agreement, including overrides and plans with decisions.
- Update `macros/skills/sase_plan.md`, `main/plan_explain.py`, and the generated size guidance source `main/init_memory/templates/memory-sase-sizes.template.md` under `src/sase/`. Distinguish the effort of authoring a plan from the coder's size. An implementation plan should include a memory correction decision for `sase_sizes.md` citing its existing three-size mandate. Regenerate through `sase memory init` when approved, then deploy generated skills from a landed revision. Align `docs/reference/work-units/plan-format.md`, `macros/directive-composition.md`, `providers/models.md`, `config/llm-provider-behavior.md` and the TUI approval and size-display references. Some routing pages already list five sizes while the format page forbids two.
- Respect `decisions:rust-core-required`, `decisions:size-alias-effort-ladder` and `decisions:handoffs-end-through-host-completion`. Existing pools, escalation floors and host-owned continuation stay intact. Land core first and advance `sase-core-revision.txt` past it before relying on the behavior in SASE CI. The published wheel pin is release-managed (`docs/contribute/rust-backend.md`). An older core can still silently normalize XL, so verify the actual binding's behavior in CI.

## Acceptance checks for implementation

| Area | Proof |
|---|---|
| Core, binding and CLI | All five sizes round-trip in authoring, launch and archived modes, with and without a model. L/XL emit no legacy warning. Missing size only defaults at launch. Unknown, non-string and invalid model fields still fail. Check human and JSON schema output. |
| Actual handoff | An Opus planner with a medium Opus tale produces one `%model:claude/opus@xhigh` and one implementation prompt. The same planner with no coder request gets `@medium`. L/XL without a model get their own aliases. No generated `#plan`. |
| Precedence and metadata | Exercise all four sources together and remove each winner in turn. Include `worker`, quoted aliases, custom aliases, effort, a stale alias plus override, one pool consumption at launch, and no stale planner effort or alias. |
| Entry points | Compare automatic approval, live review, direct dry run, committed and uncommitted handoff, retry and recovery. Verify a bad selected expression fails before acceptance, and edited review content supersedes the draft. Confirm commit-only produces no coder. |
| Regressions | Test epic-to-tale conversion and rereading its archived copy, unchanged epic land routing, L/XL phases and tasks still planning, both tale commit expectations, and matching CLI and TUI size displays. |

Start with core's `tale_size_is_required_strict_and_normalized` and the PyO3 plan tests. In SASE, several tests assert today's downgrade. Update `tests/test_plan_validate.py`, `test_plan_gates_validation.py`, `test_axe_run_agent_exec_plan_followup_model_selection.py`, `test_plan_display.py` and `main/test_plan_show_render.py`. Extend the adjacent follow-up metadata, direct approval, modal, committed-plan, commit-expectation and generated-skill tests. Pair each removed downgrade assertion with a positive route assertion and a retained missing-size case.

## Recommended solution

**Honor the existing tale `model` field and accept all five sizes for direct implementation.** Use the model field for a specific coder, the size alias for a capability preference, and the epic tier for work that benefits from decomposition. Keep XS through M as the planner's ordinary choices. Make high-cost requests visible before approval and preserve the reviewer's last word. Use two release tests. A medium tale must select an explicitly requested Opus coder. An XL tale without a model must select the configured XL pool and launch exactly one implementer.
