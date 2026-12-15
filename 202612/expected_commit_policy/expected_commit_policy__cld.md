---
title: "Coders must commit or explain: design research"
description:
  How to make it obvious when a coder, epic-phase, or task agent ends without a commit.
  Evidence from 2,400 recent sessions, a critique of the NO_COMMIT_REASON-variable plan,
  and a recommended two-layer design built on the existing finalizer protocol.
---

# Coders must commit or explain (`^coders-must-commit-or-var`)

Researcher: `cld` (one of five independent researchers). Date: 2026-12-15.

## TL;DR

- **The goal is right, but the proposed mechanism needs changes.** Today a coder or
  phase agent that ends with a clean tree gets `trigger: not_triggered` from the commit
  finalizer. It then completes as an ordinary green `completed` run, with nothing
  saying "this agent was supposed to change code and didn't."
- **Most no-commit runs are legitimate, so an untyped flag would turn into
  wallpaper.** Over 2026-11-01 → 2026-12-15, **7.7% of coder sessions and 16.7% of
  epic-phase sessions** ended cleanly with no code commit. On inspection, most of those
  were "already landed", "child epic proposed", "ops/measurement-only", or "committed in
  a non-SASE repo". Only a minority were the real problem: blocked or abandoned work, or
  a handoff chain that never resumed. **The reason therefore needs to be _typed_**, so
  that only `blocked` and `incomplete` are loud.
- **Judge per session, not per turn.** Coders hand off to monitors, gates, and
  successors. Prepared-completion monitors commit after the turn ends, and one real
  phase session (`sase-1ra.11.1.1`) died when its monitor was `stopped` and the
  implementing turn never ran. A check that runs only when a turn ends cannot see that.
- **Put the reason in the finalizer declaration, not in a `sase var`.** This is the
  same pattern SASE already uses for typed commit *deferrals*:
  - deferral = dirty tree, don't commit, typed reason;
  - no-commit = clean tree, commit expected, typed reason.

  The host can then mirror the accepted reason into a host-written `NO_COMMIT_REASON`
  variable, so the TUI and Telegram display you wanted comes for free.
- **Build the planner opt-out (frontmatter) last, or possibly not at all.** Planners
  could only have predicted about 2% of phase launches as "won't commit". The
  typed-reason path already handles those at the cost of one CLI call. If you do build
  it, use `expect_commit: false`, and allow it on tales as well as epic phases.

**Recommended:** a two-layer design.

1. A Rust-owned **session commit-status projection** that every surface shows. This
   catches crashes, dropped chains, and errors with no agent involvement.
2. A new **`expected_commit` trigger on `builtin@commit`**. It asks the terminal LLM
   turn of a commit-expected session for a typed `no_commit` declaration through
   `/sase_final`. A one-line helper, `sase final no-commit <kind> "<detail>"`, makes
   that cheap.

Details are in [Recommended solution](#recommended-solution).

---

## 1. The task as written

From `~/bob/sase.md` (`^coders-must-commit-or-var`):

> Start requiring that certain agents (e.g. coders) always either make (one or more)
> commits or setting a `NO_COMMIT_REASON` sase variable!
>
> - Agents should be given the ability to opt-out of this "expected commit" behavior for
>   specific epic phases agents! (phases that just need to run certain commands or
>   verify some state). Agents should be instructed … to use this opt-out behavior (a
>   frontmatter field?) where appropriate.
> - Notes: I think a finalizer could probably be used for this?
> - The Goal: Make it much more obvious when an agent that was probably supposed to
>   commit do not do so.

## 2. How SASE behaves today (the facts the design must respect)

| Fact | Where | Consequence for this task |
| --- | --- | --- |
| Agents never commit. They declare, and the host's `builtin@commit` finalizer runs `sase stitch create`. | `decisions:host-owned-completion`, `/sase_final` skill | An agent cannot "forget to commit" edits in scanned repos: dirty trees are committed or explicitly deferred. The real failure is **no edits at all**, edits in an unscanned location, or a chain that stops before the edits happen. |
| `builtin@commit` only triggers on dirty repositories. A clean tree gives `trigger: not_triggered`, `submission_required: false`. | `src/sase/finalizers/declaration_store.py` (`build_context_requirements`) | This is the silent path. An agent sees "no submission required" and stops. In one real phase (`sase-1sl.4`) the final reply literally says *"the finalizer reported no submission required and no repository obligations"* while the bead **remained open**. |
| Rust trigger enum is closed: `NotTriggered \| Always \| DirtyRepository \| ProviderRequested`. Rust validates the envelope generically; Python validates the commit payload content. | `sase-core/crates/sase_core/src/finalizer/{wire,submission}.rs` | A proper "commit expected" trigger is a sase-core wire change plus a `sase-core-revision.txt` bump. |
| Typed deferrals already exist: closed reason enum, host adjudication, a `refusal: defer` outcome with a notification, and a `sase final defer` one-liner. | `docs/reference/config/finalizers.md`, `FinalizerDeferralReasonWire` | This is the exact precedent to copy for "no commit, typed reason". |
| Missing required submission → the host opens **one bounded recovery turn** that requests `/sase_final`. | finalizer config docs | Enforcement already exists. No new kill or fail path is needed. |
| A sase agent is a **session**: an ordered chain of agent, monitor, and gate turns. `%final` selections are parsed **per turn** from that turn's prompt and are **not inherited** by successors. | glossary `sase agent session`, `sase turn`; `llm_provider/_invoke_setup.py` | The expectation must be a session-level host fact that is inherited the way the autonomy record is (`source: inherited`, `inherited_from`). Injecting `%final:...` into one prompt is not enough. |
| `commit_results.json` mixes real commits (`create_commit`, `create_pull_request`, `create_proposal`) with bead-store bookkeeping (`sdd_commit`, e.g. `chore(beads): close X`). | per-turn artifacts dir | "Made ≥1 commit" must exclude `sdd_commit`. Otherwise every phase worker that closes its bead trivially passes. |
| Coders are session role `code` (`--code` suffix). Phase workers come from the `work_phase_bead`-tagged macro (`bd/work_phase_bead`). Task workers come from `work_task_bead` (`bd/work_task`). Landers come from `land_epic`. | `src/sase/plan_chain.py`, `src/sase/macro/tags.py`, `default_config.yml` | "Certain agents" can be identified mechanically from host facts. Prompt sniffing is not needed. |
| Phase `size`/`model` flow: plan frontmatter → Rust plan schema → phase bead first-class fields → Rust `bead_build_epic_work_plan` → `render_multi_prompt` directive lines. | `bead/epic_from_plan.py`, `bead/work_plan.py`, `bead/work_prompt.py` | A per-phase opt-out field must follow the same path. That is a multi-repo change: plan schema, bead model and events, and work-plan wire all live in sase-core. |
| `sase var` values are per-turn (`SASE_ARTIFACTS_DIR`) and agent-authored. SASE already reserves some names (`STOP`) and manages others itself (`artifacts`: "do not `sase var set artifacts` yourself"). | `/sase_var` skill | A var is a display channel, not a validated, turn-bound declaration. Reserved, host-written vars have precedent. |

## 3. Evidence: what actually happens today

I scanned every `ace-run` artifacts directory across all projects for 2026-11-01 →
2026-12-15. I grouped turns into sessions and counted a session as committed if **any**
turn recorded a `create_commit`, `create_pull_request`, or `create_proposal`. Method and
caveats are in the [Appendix](#appendix-scan-method-and-caveats).

| Session kind | Sessions | Committed | No commit, clean `completed` | No commit, error/other outcome |
| --- | ---: | ---: | ---: | ---: |
| Coder (role `code`) | 581 | 519 (89%) | **45 (7.7%)** | 17 (2.9%) |
| Epic phase worker | 1,647 | 1,366 (83%) | **275 (16.7%)** | 6 |
| Epic land agent | 158 | 98 (62%) | 60 (38%) | 0 |
| Task worker | 2 | 0 | 0 | 2 |

The clean no-commit sessions are the ones nothing flags today. I classified them with a
heuristic over each session's final replies. Treat these numbers as rough; the
"blocked" pattern in particular over-matches.

| Bucket | Coder (45) | Phase (275) |
| --- | ---: | ---: |
| Already landed / no change needed | 10 | 123 |
| Delegated (child epic or plan proposed) | 3 | 33 |
| Work outside SASE-tracked repos / ops / measurement | 7 | 19 + 3 verify-only |
| Blocked / stopped / left unfinished (upper bound) | 23 | 32 |
| Unclassified / reply artifact missing | 2 | 16 + 49 |

Representative real cases:

- **True positives** (the ones you want surfaced):
  - `1ms.f0--code`: a coder whose precondition check failed (`beads-1`/`beads-2` still
    in progress). It made no changes and the run shows plain `completed`.
  - `sase-1sl.4` (phase): it could not read its own design. The bead **remains open**,
    and the agent noted "no submission required".
  - `sase-1s7.6` (phase): release train not started.
  - `sase-1ra.11.1.1` (phase): it staged a 168h gate-wait monitor whose follow-up would
    implement the phase. The monitor ended `stopped`, the follow-up never ran, and the
    session ended with **no commit and no LLM turn left to ask**. A turn-end finalizer
    cannot catch this. Only a session-level projection can.
- **Legitimate no-commit** (must stay quiet, or at least neutral):
  - `bob-cli-tu.2`, `bob-cli-n5.1`: implementation already landed, so the agent
    verified and closed.
  - `1lg--code`: real work, committed to the Obsidian vault through `bob albums sync`,
    a repo SASE doesn't track.
  - `1id--code`: machine prep for an interview; no repo changes by design.
  - `sase-1t3.13.1.1`, `sase-1tz.2.1.13`: benchmark/acceptance-measurement phases.
  - Many phases authored a child epic instead of coding.

**What the data says about the design:**

1. A bare "no commit" badge would light up on about 1 in 6 phases, and about 80% of
   those would be fine. You would learn to ignore it. The signal only becomes useful
   once each instance carries a **typed reason** that separates `blocked`/`incomplete`
   (loud) from `already_done`/`delegated`/`non_repository_work` (quiet).
2. The planner-predictable "won't commit" phases (verify-only, measurement, ops) are
   roughly **2% of phase launches**. The frontmatter opt-out therefore serves a small
   slice. "Already landed" is about 7% of phases and is *not* predictable at plan time,
   so the opt-out can't replace the agent-supplied reason.
3. Land agents legitimately skip commits 38% of the time. They should not be in the
   default expected set.

## 4. Critique of the plan

**Is it a good idea?** Yes. The cheapest observable proxy for "the coder did its job"
is "the session produced a commit", and today the exception path is completely
invisible. A green `completed` badge on a coder that did nothing is misleading. These
are the parts I would change:

1. **Use the session, not the turn, as the unit.** Commits can land in a later turn
   (successor, `--next` follow-up) or after the turn (prepared monitor completion).
   Chains can also die between turns. Evaluate "did this agent commit?" over the whole
   session. Ask for a reason only at the session's terminal LLM turn.
2. **Use the declaration, not a `sase var`, as the carrier.**
   - `decisions:host-owned-completion` says the host selects the obligations and the
     agent supplies only its judgment, through one atomic, turn-bound, validated
     declaration. That is exactly what this is.
   - A var is free-form and per-turn. It can be set early and then contradicted by a
     later commit, and nothing prompts the agent at the right moment.
   - The finalizer context *does* prompt at the right moment: every root turn already
     ends by reading `sase final context`. A requirement shown there costs about zero
     extra instructions.
   - The var's real advantage is that it is already shown in the TUI and Telegram. Keep
     that by having the host mirror the accepted reason into a reserved
     `NO_COMMIT_REASON` var.
3. **A typed reason, not free text alone.** A closed `kind` plus a free-text `detail`,
   as with deferrals. The kind drives severity, filtering, and later analytics.
4. **Exclude bookkeeping commits.** Bead `sdd_commit`s and plan-archive commits must not
   satisfy the expectation.
5. **The opt-out is the least valuable piece.** Following
   `decisions:corpus-before-mechanism`, I would ship it last and only if
   `non_repository_work` declarations on planner-foreseeable phases turn out to be
   annoying in practice. If you build it, it belongs on **tales too**. Two of the 45
   coder cases (`1id`, `1lg`) were tale plans that never intended to touch a tracked
   repo.
6. **Don't hard-fail.** Most no-commit sessions are fine. The recommended enforcement
   is the existing bounded recovery turn, and only when the declaration is *missing*.
   A typed `blocked`/`incomplete` declaration completes the run, with a loud badge and
   a notification.

### Requirement adjustments (explicitly called out)

| # | Original requirement | Adjusted requirement | Why |
| --- | --- | --- | --- |
| **A1** | Agent sets a `NO_COMMIT_REASON` sase **variable**. | Agent supplies a typed **`no_commit` declaration** through `/sase_final` (one-liner: `sase final no-commit <kind> "<detail>"`). The host mirrors it into a **host-written, reserved** `NO_COMMIT_REASON` var. Agents may not set that var directly. | Validated, turn-bound, prompted at the right time, and consistent with typed deferrals. Your TUI and Telegram visibility is preserved. |
| **A2** | Reason is free text. | Reason = `kind` ∈ {`already_done`, `no_change_needed`, `non_repository_work`, `delegated`, `blocked`, `incomplete`} plus `detail` (required, short). | Without kinds, the 80% of legitimate cases drown the 20% you care about. |
| **A3** | Check the agent (turn) at its end. | Check the **agent session**. Ask only at a terminal LLM turn. Separately, project a session-level status that also covers sessions ending in crashes, stopped monitors, or rejected gates. | Handoffs, prepared completion, and the `sase-1ra.11.1.1` dropped-chain case. |
| **A4** | "One or more commits". | One or more **qualifying** commits: `create_commit`, `create_pull_request`, or `create_proposal`, in any repo the commit finalizer scans, from any turn of the session (including host-completed monitor commits). Bead and plan bookkeeping commits do not count. A host-upheld **deferral** also counts as explained. | Otherwise every phase "commits" by closing its bead. |
| **A5** | "Certain agents (e.g. coders)". | Default expected set: session role `code`, `work_phase_bead` launches, `work_task_bead` launches. **Excluded:** land agents, planners, researchers, ad-hoc prompts. The role list lives in trusted config. | Data: landers skip commits 38% of the time for good reasons. |
| **A6** | Opt-out frontmatter for epic phases. | **Deferred / optional.** If built: `expect_commit: false` on an epic phase **or a tale**. Instructions go in `/sase_plan`, `sase plan validate --explain`, and the plan-format doc next to the existing "observe-only phase → `size: xsmall`" guidance. | Covers about 2% of phases. Multi-repo cost: plan schema, bead model, and work-plan wire in sase-core. |
| **A7** | (implicit) | When the session has an assigned bead, the host appends the accepted reason to it as a note (`NO COMMIT (blocked): …`) and lightly adjudicates contradictions: `blocked`/`incomplete` together with a bead the agent closed is rejected as repairable. | Land agents already read every child note, so this is where an epic's no-commit phases become obvious. |

## 5. Design options compared

| Option | What it is | Catches dropped chains? | Distinguishes benign vs bad? | Agent burden | Fits decisions? | Cost |
| --- | --- | --- | --- | --- | --- | --- |
| **A. Var-only (as proposed)** | Agent runs `sase var set NO_COMMIT_REASON=…`; something checks at the end. | No | Only by reading prose | Must remember from instructions | Weak: agent-authored state outside the declaration | Low, but still needs a checker, which ends up being a finalizer anyway |
| **B. Finalizer-only** | New `expected_commit` trigger; terminal turn must declare a typed `no_commit`. | **No**: the last LLM turn legitimately handed off | Yes | One CLI call in ~10% of sessions | **Strong** (deferral twin) | Medium (sase-core wire + Python) |
| **C. Projection-only (observability)** | Rust computes session commit status; TUI, CLI, and Telegram badge "expected commit, none". No agent involvement. | **Yes** | No: 1 in 6 phases lit up, mostly benign | None | Neutral | Low–medium |
| **D. Hybrid C + B (recommended)** | Projection always runs; the declaration supplies the typed reason when an LLM is there to give it. | **Yes** | **Yes** | One CLI call in ~10% of sessions | **Strong** | Medium |
| E. Hard fail when no commit | Treat clean-tree coders as failed runs. | — | No | — | Over-enforces | Low, but wrong for ~80% of cases |
| F. Prompt-only ("you must commit") | Instruction text. | No | No | Ignored under pressure | Contradicts "agents never commit" | Trivial, ineffective |

## Recommended solution

### R1. Concepts

- **Commit expectation**: a session-level host fact recorded in `agent_meta.json` at
  launch, for example:

  ```json
  "commit_expectation": {
    "mode": "required",
    "source": "role:code",
    "inherited_from": null
  }
  ```

  - `mode` is `required` or `optional`.
  - `source` is one of `role:code`, `tag:work_phase_bead`, `tag:work_task_bead`, or
    `plan:<ref>#<phase>` (when opted out).
  - Successor, monitor-follow-up, and gate-follow-up turns **inherit** it, the same way
    the autonomy record does. It is evaluated from host facts and is never parsed from
    prompt text by the agent.
- **Qualifying commit**: as defined in A4.
- **No-commit declaration**: `{"kind": "<closed enum>", "detail": "<≤500 chars>"}`,
  carried in the `builtin@commit` payload as a sibling of `repositories` and
  `deferrals`.
- **Session commit status** (Rust projection, the single source for every surface):
  - `met(n)`
  - `pending` (handoff staged, or prepared completion sealed)
  - `explained(kind, detail)`
  - `optional_none` (opted out, nothing committed)
  - `unexplained(terminal_turn_kind, terminal_outcome)` (e.g. "ended at `--mon`
    `stopped`", "crashed", "gate rejected")

### R2. Turn-end behavior (the `expected_commit` trigger)

In `build_context_requirements`, the `builtin@commit` entry gets a third trigger state.
It fires only when **all** of these hold:

1. `commit_expectation.mode == "required"` for this session;
2. no repository obligation is dirty in this turn (if one is dirty, the normal commit
   path satisfies the expectation);
3. no staged handoff will run another LLM turn in this session, and no prepared
   completion is sealed;
4. no earlier session member recorded a qualifying commit.

When it fires, the requirement is
`{trigger: "expected_commit", submission_required: true}`, and the manifest template
shows:

```json
{
  "no_commit": { "kind": "<kind>", "detail": "<why no repository changed>" }
}
```

Agent UX, added to the `/sase_final` skill:

```bash
sase final context -f json        # shows trigger: expected_commit
sase final no-commit already_done "Fix landed in 3fd4a79 before this run; verified with just check"
```

`sase final no-commit` mirrors `sase final defer`. It only works when that is the sole
requirement; anything wider goes through `sase final submit`.

| Kind | Meaning | Severity |
| --- | --- | --- |
| `already_done` | The requested change already exists on the base; the agent verified instead. | neutral |
| `no_change_needed` | Investigation concluded nothing should change (can't reproduce, works as intended). | neutral |
| `non_repository_work` | The deliverable is outside SASE-scanned repos: machine or ops changes, a tool-managed repo (vault), remote services, measurements recorded on a bead. | neutral |
| `delegated` | The work was handed to another plan, epic, or agent (child epic proposed, task filed). | neutral |
| `blocked` | A precondition or dependency prevented the work; nothing safe to commit. | **warning + notification** |
| `incomplete` | Started but could not finish; no committable state. | **warning + notification** |

Host adjudication (v1, cheap, uses evidence the host already has):

- Reject (repairable, same turn) `blocked` or `incomplete` when the agent **closed** its
  assigned bead.
- Warn on `already_done` or `no_change_needed` when the assigned bead is still open.
- Later, possibly: check `delegated` against a staged plan, an approved child epic, or a
  bead created this session.

If the agent omits the payload, the **existing** missing-submission path opens one
bounded recovery turn that asks for `/sase_final`. Fail-open rule: if expectation
evaluation itself errors (corrupt meta, unreadable session history), log a diagnostic
and drop the trigger to `not_triggered`. Never block a commit on this feature.

### R3. Making it obvious (display surfaces)

All of these read the one Rust session-status projection:

- **Agents tab row / session node:** a small badge next to the status word.
  - `∅ blocked` / `∅ incomplete` / `∅ ?` (unexplained) in warning color.
  - `∅ done-already`, `∅ delegated`, and similar in dim.
  - Nothing at all when `met`.
- **FINAL receipt / deck** (`_agent_finalizer_receipt.py`, `decks/final/instance_card.py`):
  `commit · no commit — blocked: <detail>`.
- **Telegram completion message** (sase-telegram): one line, warning emoji for
  `blocked`/`incomplete`/`unexplained`.
- **Notification** for `blocked`, `incomplete`, and `unexplained`, reusing the
  deferred-commit notification path in `axe/runner_reporting.py`.
- **`NO_COMMIT_REASON` var**, host-written as `"<kind>: <detail>"` on the terminal turn,
  so `sase var list --key NO_COMMIT_REASON` gives you history and analytics for free.
  `sase var set NO_COMMIT_REASON` is refused, like the SASE-managed `artifacts` key.
- **Bead note** on the assigned phase or task bead (A7), so the epic's land agent sees
  it during its mandatory child-note review.
- `sase agent show` / `sase final status`: the status in text form.

### R4. Where the code goes (respecting the Rust core boundary)

Per the `rust_core_backend_boundary` memory, anything the TUI, CLI, Telegram, and
mobile gateway must agree on lives in **sase-core**.

**sase-core** (`crates/sase_core/src/finalizer/…`):

- `wire.rs`:
  - `FinalizerTriggerKindWire::ExpectedCommit`;
  - `FinalizerNoCommitKindWire` (closed enum);
  - `FinalizerNoCommitWire { kind, detail }`;
  - outcome evidence `no_commit`.
- `submission.rs`: an `ExpectedCommit` requirement must have `submission_required` and
  no dirty obligations; bounded `detail`.
- New `commit_expectation.rs`:
  - pure `evaluate_commit_expectation(facts) -> requirement`;
  - `project_session_commit_status(member_facts) -> SessionCommitStatus`.

  Facts: the expectation, per-member qualifying-commit counts, handoff and prepared
  state, and the terminal member's kind and outcome.
- PyO3 bindings, tests, and then a bump of sase's `sase-core-revision.txt`.

**sase** (Python glue and presentation):

- `finalizers/declaration_store.py`: the new trigger branch.
- `finalizers/declaration_manifest_commit.py`: template and payload validation.
- `finalizers/commit_execution.py`, `finalizers/controller_*`: record evidence; write the
  var mirror and bead note.
- `finalizers/cli.py`: `sase final no-commit`. Update the generated CLI docs, and read
  the `cli_rules` memory first.
- Launch: set `commit_expectation` for role `code` and for `work_phase_bead` /
  `work_task_bead` tagged launches. Inherit it in session attach
  (`agent/_agent_session_attach_launch.py`) and in monitor and gate follow-ups.
- Trusted config:

  ```yaml
  finalizers:
    instances:
      commit:
        config:
          expect_commit_roles: [code, epic_phase, task]
  ```

  Also update `default_config.yml` (gotchas memory).
- TUI badge, FINAL receipt, and notification. Read the `tui` memory first; this touches
  visual snapshots.
- `src/sase/macros/skills/sase_final.md`: a short "Expected commit" step. Regenerate the
  skills (see the `generated_skills` memory).
- **sase-telegram**: completion-message line.

### R5. Opt-out (if and when you build it)

- Field `expect_commit: false`, allowed on an **epic phase** and on a **tale's top
  level**. The default is omitted, meaning `true`.
- Path: Rust plan schema → phase bead field (next to `size` and `model`) → work-plan
  wire → launch sets `commit_expectation.mode = optional` with `source: plan:…`.
  A tale's coder reads the flag from its `@plan`.
- Planner instructions:
  - `/sase_plan` skill step 3;
  - `sase plan validate --explain` epic and tale guidance;
  - `docs/reference/work-units/plan-format.md`, next to *"for a phase that only
    exercises or observes … use `size: xsmall`"*.

  Suggested text: *"Set `expect_commit: false` only when the phase or tale is not meant
  to change any repository: it only runs commands, measures, verifies, or operates on
  machines or external systems. Never use it to excuse work that might turn out
  unnecessary; the agent reports that itself."*
- `optional` sessions that commit anyway are fine. With no commit, they show a dim
  `∅ optional` and are never asked for a reason.

### R6. Rollout order

| Step | Ships | Why this order |
| --- | --- | --- |
| 1 | Rust session-status projection + `commit_expectation` meta + inheritance + TUI/CLI badge (`unexplained` vs `met` only) | Immediate visibility, catches dropped chains, zero agent burden. Gives a live baseline for two weeks. |
| 2 | `expected_commit` trigger + `no_commit` payload + `sase final no-commit` + skill text + var mirror + bead note + notification | Turns the noisy badge into a typed, mostly quiet signal. |
| 3 | Telegram line | Small, separate repo. |
| 4 | *(Only if step-2 data shows annoying `non_repository_work` declarations on predictable phases)* `expect_commit: false` frontmatter | `decisions:corpus-before-mechanism`. |

### R7. Acceptance criteria

- A coder that edits and commits shows no badge, and there is no extra requirement in
  `sase final context`.
- A coder that ends clean is asked for `no_commit`. `sase final no-commit blocked "…"`
  completes the run with a warning badge, a notification, the
  `NO_COMMIT_REASON=blocked: …` var, and a bead note.
- A coder that stages a monitor with `--next` is *not* asked. The follow-up turn
  inherits the expectation and is asked if it ends clean.
- A prepared monitor completion counts as `pending` → `met` after the host commits.
- A session whose monitor is `stopped` with no follow-up shows `∅ ?` (unexplained,
  "ended at `--mon` stopped"). This is the `sase-1ra.11.1.1` regression case.
- A phase that only closes its bead (`sdd_commit` only) is **not** counted as committed.
- A land agent, planner, or researcher is never asked.
- Feature failure (corrupt meta) never blocks a commit; the trigger falls back to
  `not_triggered` with a diagnostic.

### R8. Open questions for you

1. **Enforcement level.** I recommend "a missing declaration gets one bounded recovery
   turn". The alternative is "flag only; never ask". Asking costs about one CLI call in
   ~10% of sessions.
2. **Include task workers by default?** Only 2 sessions in the window, so this is a
   policy choice, not a data question. I'd include them.
3. **Notify on `blocked`/`incomplete`,** or badge only? I'd notify, since that is the
   whole point.
4. **Opt-out now or after step-2 data?** I recommend after.

## Appendix: scan method and caveats

- Source: `~/.sase/projects/*/artifacts/ace-run/2026MM/DD/<ts>/` for 2026-11-01 →
  2026-12-15, across all projects (sase, bob-cli, tailnet, job, …).
- Session key: `(project, agent_session or name)`. Kind:
  - `code` if any member has `agent_session_role == "code"`;
  - otherwise phase, land, or task if a member's `raw_prompt.md` invokes
    `work_phase_bead`, `land_epic`, or `bd/work_task`.
- Committed means any member's `commit_results.json` has a `create_commit`,
  `create_pull_request`, or `create_proposal` record.
- Caveats:
  - Pruned or killed runs lack `done.json` or `live_reply.md`; 49 phase sessions have no
    reply artifact.
  - The classification is a regex over the last ~2.5k characters of each member's
    `live_reply.md`, so it is rough. The "blocked" bucket over-matches; on spot checks
    roughly half were genuine blocked or unfinished work.
  - Host-completed monitor commits are assumed to land in a member's
    `commit_results.json`. If some don't, the no-commit counts are slightly inflated.
- Scratch scripts were not committed; the method above is enough to reproduce.
