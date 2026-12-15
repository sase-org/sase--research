# Expected-commit policy: coders must stitch or explain — consolidated research

> **Research query:** What is the best way to implement the `^coders-must-commit-or-var`
> task in `~/bob/sase.md`? Is the plan a good idea, and would a different approach be
> better? Clearly call out any justified adjustments to the requirements, and end with a
> recommended solution.

![Infographic on the expected-commit policy: 7.7% of coder sessions (45 of 581) and 16.7% of epic phase sessions (275 of 1,647) finished clean without a commit, roughly 80% of them benign; the proposed rule accepts a qualifying host commit or a typed NO_COMMIT_REASON, flags blocked, incomplete or unexplained outcomes with a badge and notification, and starts with warnings](expected_commit_policy_infographic.png)

## Bottom line

**Verdict: build.** All five researchers independently concluded the goal is right and
[the gap is real](#evidence-base).
Build it — but not as literally written. The task reads as if agents can end dirty
without committing; they cannot (`decisions:host-owned-completion`: agents never
commit; the host's `builtin@commit` finalizer commits dirty trees or takes a typed,
adjudicated deferral, and a missing declaration already gets one bounded recovery
turn). The silent hole is the **clean** finish: `builtin@commit` reports
`trigger: not_triggered`, `/sase_final` says "no payload required, return", and the
Agents row shows plain `DONE` whether the coder landed three stitches or none.

So the requirement, [reworded](#requirement-adjustments-explicitly-called-out): **a
commit-expected agent session must end with at least
one qualifying host-owned stitch, or a validated, typed `NO_COMMIT_REASON`, and the
outcome must be visible on the surfaces Bryan actually watches.** Recommended shape:
a host-stamped launch fact + a reserved output variable + a sase-core session
commit-status projection + visible chrome, rolled out
[observe-first behind a beta flag](#rollout-order). Details in
[Recommended solution](#recommended-solution).

## Task as written and research inputs

Lead consolidation of five independent reports (`__cdx`, `__cld`, `__grk`, `__mus`,
`__gem`, siblings in this directory) plus lead verification, for Bob task
`^coders-must-commit-or-var` in `~/bob/sase.md`. 2026-12-15.

> Start requiring that certain agents (e.g. coders) always either make (one or more)
> commits or set a sase variable explaining why they didn't create any commits.
> Sub-requirements: a per-epic-phase opt-out (frontmatter field?); instruct agents to
> prefer fixing the issue themselves or gating for approval over committing nothing.
> Note: "I think a finalizer could probably be used for this?"
> Goal: make it much more obvious when an agent that was probably supposed to commit
> did not do so.

## Evidence base

The strongest empirical grounding is cld's scan of every ace-run artifact directory
across all projects, 2026-11-01 → 2026-12-15 (method and caveats in `__cld` appendix;
the classification regex is rough, but direction and magnitude were spot-checked):

| Session kind | Sessions | Committed | Clean `completed`, no commit |
| --- | ---: | ---: | ---: |
| Coder (role `code`) | 581 | 89% | **7.7%** (45) |
| Epic phase worker | 1,647 | 83% | **16.7%** (275) |
| Epic land agent | 158 | 62% | 38% (60) |

Classification of the clean no-commit cases: roughly **80% benign** (already landed,
delegated to a child epic, work outside SASE-tracked repos, measurement/verify-only)
and ~20% the real target (blocked, abandoned, or dropped chains). Only ~2% of phase
launches were planner-predictable "won't commit". Three implications every design
must absorb:

1. **An untyped badge becomes wallpaper.** 1 in 6 phases would light up, mostly
   benign. The reason needs a *type* so only `blocked`/`incomplete`/unexplained are
   loud.
2. **Landers skip commits 38% of the time legitimately** — exclude them by default
   (grk included them; the data says no).
3. **A turn-level check misses the worst case.** Real example `sase-1ra.11.1.1`: a
   phase staged a monitor whose follow-up would implement the phase; the monitor
   ended `stopped`, the follow-up never ran, and the session ended with no commit and
   no LLM turn left to ask. Only a session-level projection catches that.

[The monitor-outcomes diagram](#figure-monitor-outcomes) shows how the proposed session
check would count a qualifying commit made before verification or at prepared
completion, yet expose a stopped monitor whose follow-up never ran.

<div id="figure-monitor-outcomes">

```mermaid
---
title: "Proposed outcomes for monitored work"
accTitle: "When does a monitor leave an assignment unexplained?"
accDescr: "A qualifying commit before verification or at prepared completion counts. A stopped monitor with no subsequent worker and no commit leaves the assignment unexplained."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 12
    wrappingWidth: 200
---
flowchart TD
  EARLY["`**Earlier commit**<br/>Same assignment`"]
  VERIFY["`**Monitor**<br/>Verifies the work`"]
  PRIOR["`**Met**<br/>Prior commit counts`"]
  PREP["`**Monitor**<br/>Prepared completion`"]
  HOST["`**Host commits**<br/>Same assignment`"]
  LATE["`**Met**<br/>Host commit counts`"]
  WAIT["`**Phase worker**<br/>Plans a follow-up`"]
  STOP["`**Monitor stops**<br/>Follow-up never runs`"]
  LOST["`**Unexplained**<br/>Monitor stopped`"]
  EARLY -->|"then"| VERIFY
  VERIFY -.->|"at settlement"| PRIOR
  PREP -->|"at completion"| HOST
  HOST -.->|"after commit"| LATE
  WAIT -->|"stages monitor"| STOP
  STOP -.->|"no commit"| LOST
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class EARLY,VERIFY,PREP,HOST,WAIT focus
  class PRIOR,LATE outcome
  class STOP,LOST risk
  class PRIOR,LATE,LOST proposed
```

_A qualifying commit in the same assignment counts, while a stopped monitor with no follow-up or commit leaves the work unexplained._

</div>

Representative true positives worth keeping as regression anchors: `1ms.f0--code`
(precondition failed, plain `completed`), `sase-1sl.4` (phase couldn't read its own
design, bead left open, reply literally cites "no submission required").

## Verified facts the design must respect

All five reports converged on the same codebase facts; the lead independently
re-verified the contested ones. Paths relative to the sase repo; `core/` means
`crates/sase_core/src/` in sase-core.

| Fact | Evidence | Consequence |
| --- | --- | --- |
| Clean tree → no declaration required; run succeeds silently. | `finalizers/declaration_store.py` (`dirty_repository` trigger), `commit_execution.py` clean-path success; cdx reproduced via the finalizer protocol harness: absent/empty/explained variable all give identical green runs. | This is the gap. Do not re-check dirty trees. |
| `commit_results.json` mixes real stitches with bookkeeping. | `sase bead close` records `method: "sdd_commit"` (`workflows/commit/commit_tracking.py`, `sdd/_commit_store.py`). | "Made ≥1 commit" must mean `create_commit` / `create_proposal` / `create_pull_request`, `pushed is not False`, not superseded, not the beads sidecar. Otherwise every phase passes by closing its bead (unanimous). |
| Plan phase schema is a closed set in sase-core. | cdx empirically: `sase plan validate` rejects both `expect_commit:` and `no_commit_reason:` with `unknown-key`; `core/plan/validate.rs` `PHASE_FIELDS`. | The opt-out is a real sase-core schema + bead-wire + work-plan change with a `sase-core-revision.txt` pin bump (`decisions:rust-core-required`). |
| `%final` selections are per-turn and **not inherited** by follow-ups. | gem traced `turns/prompt.py` (only `#fork:`, `%model:`, `%effort:`), `gate_turn/followup_prompt.py`, `monitor/followup_prompt.py`, `run_agent_helpers_artifacts.py`. | Any prompt-directive-based mechanism needs new inheritance plumbing anyway. |
| `commit` ships in `finalizers.defaults`, not `required`; `%final:none` clears it. | Lead verified `default_config.yml:2219-2229`. | A `%final`-selectable `expect_commit` instance (gem's Option A) is droppable by prompt text — the trust boundary `decisions:host-owned-completion` exists to close ("host-owned selection pairs with agent-supplied judgment only, never the reverse"). |
| Declaration-recovery turns forbid edits. | Lead verified `finalizers/declaration_recovery.py:136`: "make no new repository edits". | Reusing missing-declaration recovery to demand a reason can only coerce an after-the-fact excuse, never recover the missed work (gem's concern, confirmed). |
| Follow-up metadata copy is **truthy-only**. | Lead verified `run_agent_helpers_artifacts.py:262-287`: `if base_meta.get(key)`. | A bare `expect_commit: false` boolean added to that loop silently fails to inherit. Store an always-truthy `commit_expectation` **object** (cdx's trap, confirmed). |
| `failed_close_recovery` skips clean runs. | `finalizers/failed_close_recovery.py:17-30` (cdx, gem agree). | If unexplained ever becomes a hard failure, a phase that closed its bead with zero commits leaves the bead closed unless this is extended. Reason to [warn-first](#enforcement-level). |
| Reserved output variables have precedent and visibility. | `STOP` (`axe/run_agent_repeat_stop.py`); vars render in the TUI OUTPUT VARIABLES panel, Telegram completion messages, `sase var list --key`. | `NO_COMMIT_REASON` as a reserved var follows an established pattern with free plumbing — but the panel is below the fold, so it is not sufficient chrome on its own (gem). |
| Gates never block; fixes continue in a successor turn. | `decisions:gates-never-block`, glossary gate-turn. | The "prefer to fix or gate" instruction must say the fix lands in a follow-up turn, or coders will gate and keep working in a dead turn (mus). |

One scope error to discard: mus proposed keying "commit-expected" off "the resolved
finalizer plan contains `builtin@commit`". Since `commit` is in `defaults` for every
agent, that discriminator matches everyone; scope must come from launch identity
instead (role/tag), as the other four reports concluded.

## Disagreements and adjudication

The five reports agree on the problem, the qualifying-commit definition, the scope
family, session-awareness, deferral compatibility, anti-gaming (no cosmetic commits,
reject placeholder reasons), and "never teach agents to run `git commit`". They split
on four axes:

### Carrier of the reason

*Output variable vs. typed declaration.*
cdx, grk, mus, gem: reserved `NO_COMMIT_REASON` output variable (STOP precedent).
cld: a typed `no_commit` payload in the finalizer declaration (`sase final no-commit
<kind> "<detail>"`), requiring a new trigger kind in the closed Rust
`FinalizerTriggerKindWire` enum plus `no_model` prepared-completion churn.

**Adjudication: the variable, with cld's typed kinds folded into its format.** Value
must be `<kind>: <detail>` where `kind` is from a closed set and `detail` is a
non-placeholder sentence; the host validates at settlement (Python-side, no wire
change). cld's two real objections to the var — nothing prompts at the right moment,
and an early var can be contradicted later — are both answered cheaply: a live
`commit_expectation` advisory in `sase final context` (sibling of `unscanned_writes`,
outside the wire digest — gem's §6.3 pattern) prompts at exactly the right moment,
and commit evidence always outranks the var. gem showed the declaration-payload
upgrade is a backward-compatible additive step if soak shows weaker models ignoring
an advisory with `submission_required: false` — so the var costs nothing permanent.
[The commit-alerts diagram](#figure-commit-alerts) walks the proposed settlement check,
where a qualifying commit takes priority over a reason and unreadable evidence is
reported separately from unexplained work.

<div id="figure-commit-alerts">

```mermaid
---
title: "When would a missing commit trigger an alert?"
accTitle: "When would a required coding session raise an alert?"
accDescr: "For settled sessions without an upheld deferral, evidence errors get a diagnostic. A qualifying commit prevails. Otherwise, blocked, incomplete and unexplained work trigger alerts."
config:
  layout: dagre
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TD
  READ{{"`**Evidence readable?**`"}}
  ERR["`**Unavailable**<br/>Show a diagnostic`"]
  COMMIT{{"`**Qualifying commit?**`"}}
  MET["`**Met**<br/>Commit takes priority`"]
  REASON{{"`**Valid reason?**`"}}
  MISS["`**Unexplained**<br/>Badge and notification`"]
  KIND{{"`**Blocked or incomplete?**`"}}
  QUIET["`**Neutral reason**<br/>Dim badge`"]
  ALERT["`**Blocked or incomplete**<br/>Badge and notification`"]
  READ -.->|Yes| COMMIT
  READ -.->|No| ERR
  COMMIT -.->|Yes| MET
  COMMIT -.->|No| REASON
  REASON -.->|Yes| KIND
  REASON -.->|No| MISS
  KIND -.->|No| QUIET
  KIND -.->|Yes| ALERT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef proposed stroke-dasharray:5 3
  class READ,COMMIT,REASON,KIND focus
  class ERR,MET,QUIET muted
  class MISS,ALERT decision
  class READ,COMMIT,REASON,KIND,ERR,MET,QUIET,MISS,ALERT proposed
```

_For required sessions without an upheld deferral, the proposal flags blocked, incomplete or unexplained work and reports unreadable evidence separately._

</div>

### Mechanism home

*Finalizer instance vs. trigger vs. host postcondition.*
gem: new `%final:expect_commit` instance (`after: [commit]`). cld: new trigger inside
`builtin@commit` + Rust session projection. grk: host postcondition, explicitly *not*
a `%final` instance. cdx: completion-time assessment in the runner/monitor finalize
paths, no new finalizer at all.

**Adjudication: host fact + settlement-time evaluation (grk/cdx/cld hybrid).** The
expectation is stamped by the host into `agent_meta.json` at launch (like the
autonomy record: `source`, `inherited_from`), inherited by monitor/gate/successor
follow-ups as an object, and evaluated once when the session's work actually settles
— in both `axe/run_agent_exec_finalize.py` and the prepared-monitor
`monitor/host_completion_*` path (cdx mapped both; a terminal `stopped` monitor with
no follow-up must also be evaluated — the `sase-1ra.11.1.1` case). This avoids all
three verified holes at once: no `%final:none` deselection, no `%final` inheritance
plumbing, no closed-enum wire change. The classification itself (qualifying commit,
kind severity, session status enum) is a pure function in sase-core with a PyO3
binding, because TUI, CLI, and Telegram must agree (`rust_core_backend_boundary`
litmus) — but it does not touch the finalizer wire. This is "a finalizer could
probably be used for this" in spirit (host-owned completion machinery), without a new
deselectable instance.
[The follow-up-inheritance diagram](#figure-follow-up-inheritance) contrasts a
selectable finalizer that a prompt can drop with the proposed host-stamped record,
which carries either commit mode through a follow-up to settlement.

<div id="figure-follow-up-inheritance">

```mermaid
---
title: "Which commit rule survives a follow-up?"
accTitle: "A prompt selection can disappear, but the proposed host stamp survives"
accDescr: "A prompt can drop a selectable finalizer, and the follow-up does not inherit that selection. The host would instead copy an object carrying either mode and check it once at settlement."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 14
    wrappingWidth: 225
---
flowchart TB
  subgraph SELECT["Rejected prompt rule"]
    direction TB
    OPT["`**Launch**<br/>Selectable finalizer`"]
    DROP["`**Rule removed**<br/>Defaults cleared`"]
    LOST["`**Follow-up**<br/>Rule lost`"]
    OPT -->|"%final:none"| DROP
    OPT -->|"if kept this turn"| LOST
  end
  subgraph STAMP["Proposed host rule"]
    direction TB
    HOST["`**Launch**<br/>Required or optional`"]
    NEXT["`**Follow-up**<br/>Keeps either mode`"]
    TEST["`**Session settles**<br/>Host checks once`"]
    HOST -.->|"inherits object"| NEXT
    NEXT -.->|"when work ends"| TEST
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class OPT muted
  class DROP,LOST risk
  class HOST,NEXT,TEST focus
  class HOST,NEXT,TEST proposed
  style SELECT fill:none,stroke:#6B7280
  style STAMP fill:none,stroke:#3B78C2,stroke-dasharray:5 3
```

_The proposed host record preserves both required and optional modes across turns, where prompt selections would be lost._

</div>

### Enforcement level

*Warn vs. recovery turn vs. hard fail.*
cdx and mus: warn/audit only. cld and grk: one bounded recovery turn. gem: fail
closed immediately, no recovery turn.

**Adjudication: warn-first, loudly; no reason-soliciting recovery turn; hard-fail
only later, flag-gated, if soak shows harmful misses.** Three verified facts decide
this: (a) ~80% of no-commit sessions are benign, so failing them is wrong by default;
(b) recovery turns forbid edits, so a recovery turn demanding a reason can only
manufacture an excuse — and a confabulated `already_done` is strictly worse than an
honest "unexplained" badge, because **unexplained is itself the signal the task
asks for**; (c) a hard failure changes scheduling, dependency release, and bead-close
semantics (`failed_close_recovery` would need extension to reopen run-owned closes)
— machinery that solves a visibility problem with recovery costs. The live
`sase final context` advisory plus a one-line `/sase_final` step gets in-turn
compliance from cooperative models; the residue shows up as a loud `unexplained`
badge plus a notification. If later data shows real misses slipping through green,
[Phase D below](#rollout-order) escalates unexplained to failure behind the flag, with the
`failed_close_recovery` extension landing in the same phase.

### Opt-out

*Boolean vs. reason-string, now vs. later, phases vs. tales.*
grk/gem/mus: build `expect_commit: false` now. cld: defer it
(`decisions:corpus-before-mechanism`; only ~2% of phases are planner-predictable).
cdx: make it a reason-bearing string (`no_commit_reason: <why>`) instead of a
boolean, because a bare boolean permits silent opt-outs.

**Adjudication: build it in the same epic, as the last functional phase, as a
boolean on both epic phases and tales.** The task explicitly asks for it, it is
additive, and the typed-reason path covers the gap until it lands — so sequencing it
last satisfies both the task and corpus-before-mechanism. Boolean over string:
machine-checkable, consistent with `size`/`model` plumbing, and the *why* belongs in
the phase `description`, which plan review already reads; planner instructions should
say to state the reason there. Name it `expect_commit` (gem: `no_commit` collides
with existing `--no-commit` CLI flags and misreads as "forbid committing"). Tales
included: two of cld's 45 coder cases were tales that never intended to touch a
tracked repo. A worker can never opt itself out; only the plan can (grk).

## Requirement adjustments explicitly called out

| # | Task as written | Adjusted to | Why |
| --- | --- | --- | --- |
| A1 | "make (one or more) commits" | ≥1 **qualifying host-owned stitch** attributable to the session: `create_commit` / `create_proposal` / `create_pull_request`, `pushed is not False`, not superseded, excluding `sdd_commit` and the beads sidecar; any scanned repo (linked repos count). An upheld typed deferral also satisfies (already loudly surfaced as `deferred`). | Agents never commit (`decisions:host-owned-completion`); bead-close bookkeeping must not count (unanimous). |
| A2 | "set a sase variable explaining why" | Reserved `NO_COMMIT_REASON` var, **typed**: `<kind>: <detail>`, kind ∈ {`already_done`, `no_change_needed`, `non_repository_work`, `delegated`, `blocked`, `incomplete`}; detail required, trimmed ≥16 chars, placeholder blocklist (`n/a`, `none`, `done`, …); host-validated at settlement; direct `sase var set` of the raw key stays allowed but the host records validity. Commit evidence outranks the var. | Without kinds, 80% benign cases drown the signal (cld's data); free text alone isn't filterable. Var over declaration per [the carrier adjudication](#carrier-of-the-reason). |
| A3 | "certain agents (e.g. coders)" | Default expected set, decided from host launch identity: session role `code` (approved tale coders, `#coder`), `work_phase_bead` launches (unless opted out), `work_task_bead` launches. **Excluded:** `land_epic`, planners, research, feedback, Q&A, ad-hoc prompts, native helpers (`decisions:helpers-return-roots-declare`). Rollover macros (`#commit`/`#pr`/`#propose`) deferred to v2. | Landers legitimately skip 38% (cld). Launch identity is mechanical; prompt sniffing is not. Rollovers drag in `%repeat`/`STOP` interactions (gem) for little v1 value. |
| A4 | Check "the agent" | Evaluate the **agent session span**, settled at the terminal turn: commits in earlier turns of the same assignment count; staged handoffs transfer the expectation to the successor; prepared monitor completion counts after the host commits; a dead chain (stopped monitor, crash, rejected gate, no successor) settles as `unexplained` with the terminal cause. A new assignment in an old session starts fresh; a failed attempt's reason never satisfies a later attempt (cdx). | Handoffs and post-commit follow-ups are routine; turn-level checks false-positive in both directions; dropped chains are the worst real case. |
| A5 | "a finalizer could probably be used" | Host-stamped `commit_expectation` launch fact + settlement-time evaluation in both completion paths + a pure sase-core status projection. **Not** a `%final`-selectable instance, **not** a new Rust trigger kind, **no** reason-soliciting recovery turn. | Verified: `%final:none` drops default instances; `%final` isn't inherited; recovery turns forbid edits; truthy-only metadata copy. |
| A6 | Opt-out "frontmatter field?" | `expect_commit: false` (boolean, default true) on epic phases **and tales**, in sase-core plan schema → persisted on the phase bead (`IssueWire`, absent = true for old events) → work-plan wire → launch stamp. Why-prose goes in the phase description. Built last in the epic. | [The opt-out adjudication](#opt-out). |
| A7 | "prefer to fix … or use a gate" | Three-rung ladder in the commit-expected instructions: (1) fix safely in-turn when concrete, reversible, verified by `just check` (`decisions:check-full-is-explicit`), then normal declaration; (2) when blocked, `/sase_gate` (or `/sase_sudo`) for *command approval*, `/sase_questions` for *scope/design ambiguity* — knowing continuation is a successor turn (`decisions:gates-never-block`); (3) honest typed `NO_COMMIT_REASON` only when no change is genuinely warranted. Never cosmetic commits, never placeholder text. | mus and gem independently: generic "use a gate" conflates gates with questions and invites dead-turn work; Goodhart risk on forced commits (cdx, gem). |
| A8 | (implicit: visibility) | Explained no-commit is a **distinct visible outcome**, not just a var in a folded panel: TUI row chip (amber for `blocked`/`incomplete`/`unexplained`, dim for neutral kinds, nothing when met), FINAL receipt line, notification on loud kinds, Telegram line near the header, and a `NO COMMIT (<kind>): <detail>` note on the assigned bead so `bd/land_epic`'s child-note audit sees it. | gem's gap: today OUTPUT VARIABLES renders below the fold and ✅ Complete looks green either way; land agents already read child notes (cld A7). |

## What not to do

*Unanimous or confirmed.*
Prompt-only policy with no host check; teaching agents to run `git commit`; counting
`sdd_commit`/bookkeeping rows; reusing typed deferrals for clean trees; a
`%final`-deselectable instance as the sole enforcement; an edit-forbidden recovery
turn that solicits excuses; hard-failing every clean expected-commit run from day
one; inferring the expected set from phase size or prompt text; a bare untyped badge.

## Recommended solution

### Design

1. **Launch stamp (host fact).** At launch, the host writes a
   `commit_expectation` object into `agent_meta.json` — `{mode: required|optional,
   source: role:code | tag:work_phase_bead | tag:work_task_bead | plan:<ref>#<phase>,
   inherited_from}` — for the [A3 set](#requirement-adjustments-explicitly-called-out).
   Entry points (cdx mapped them): plan-gate
   approval / `axe/run_agent_exec_plan_accept.py`, direct-approval and fallback
   launches, `bead/work_prompt.py` renders, and manual `#coder`. Inherit the object
   through `run_agent_helpers_artifacts.py` follow-up copy (object, never a bare
   boolean — truthy-copy trap) and session attach; reset on a genuinely new
   assignment; archive-and-clear on retry so a stale var can't satisfy a new attempt
   (`run_agent_exec_attempts.py` rotates finalizer results but leaves
   `agent_meta.json` in place — cdx).
2. **Reserved typed variable.** `NO_COMMIT_REASON` documented beside `STOP` in
   `/sase_var` and `docs/reference/agents/output-variables.md`, format per A2, with
   2–3 good/bad examples (good: `already_done: fix landed in 3fd4a79; verified with
   just check on the unchanged tree`).
3. **Live pre-exit advisory.** `sase final context` grows a top-level
   `commit_expectation` block (sibling of `unscanned_writes` in
   `finalizers/_declaration_context.py`, outside the context digest and
   `submission_required`), reporting expected/satisfied/why and the one action to
   take. `/sase_final` Step 2 gets one added line; a short conditional paragraph goes
   in the per-invocation instruction bundle only when the stamp is present
   (`decisions:instructions-per-invocation`), so research agents never see it.
4. **Settlement evaluation.** One pure sase-core function
   (`project_session_commit_status(facts) -> met(n) | pending | explained(kind) |
   optional_none | unexplained(cause)`) with a PyO3 binding and a
   `sase-core-revision.txt` pin bump; called from `axe/run_agent_exec_finalize.py`
   (after outcome/handoff classification) and the prepared-monitor
   `monitor/host_completion_*` path, including terminal `stopped`/`none` monitors.
   Idempotent, keyed by project + assignment origin, warn at most once (receipt
   replay and marker copies must not re-emit — cdx). Evidence read errors settle as a
   distinct `unavailable`, never silently pass or accuse. Feature failure never
   blocks a commit (fail-open to today's behavior with a diagnostic — cld).
5. **Surfacing.** All from the one projection: Agents-row chip, FINAL receipt line,
   notification (loud kinds + unexplained, reusing the deferred-commit notification
   path), bead note, `sase agent show`/`sase final status` text, Telegram line
   (sase-telegram repo). History/analytics free via `sase var list --key
   NO_COMMIT_REASON`.
6. **Opt-out schema.** Per A6, following the `size`/`model` route end to end
   (`core/plan/validate.rs` `PHASE_FIELDS` + tale fields → `IssueWire` +
   mutation/events → `core/bead/work.rs` wire → Python adapters). Planner
   instructions in `/sase_plan`, `sase plan validate --explain`, and
   `docs/reference/work-units/plan-format.md` beside the existing observe-only
   `size: xsmall` guidance; cld's suggested wording ("never use it to excuse work
   that might turn out unnecessary; the agent reports that itself") is good.
7. **Flag.** `sase flag new expected_commit_policy -k beta` with both-states tests
   (`sase/memory/sase_flags.md`); default off in packaged config, enabled in Bryan's
   project config to soak.

### Rollout order

Each phase is independently useful.

| Phase | Ships | Notes |
| --- | --- | --- |
| A — observe | Launch stamp + inheritance; sase-core projection (`met` vs `unexplained` vs `pending` only); TUI chip + notification on `unexplained` | Zero agent burden; catches dropped chains immediately; produces a live baseline. Soak ~2 weeks. |
| B — explain | Reserved typed var + validation; `sase final context` advisory + `/sase_final` line + conditional bundle paragraph; kind-aware chrome, bead note, FINAL receipt; fix-or-gate ladder text | Turns the noisy badge into a mostly-quiet typed signal. |
| C — opt-out | `expect_commit: false` on phases and tales through sase-core; planner instructions | Last, per corpus-before-mechanism; covers the predictable ~2%. |
| D — enforce (optional, data-gated) | Escalate `unexplained` to failure behind the flag + `failed_close_recovery` extension to reopen run-owned bead closes | Only if soak shows harmful misses surviving the badge. Requires an explicit policy for waiting dependents (cdx). |
| — | Telegram line (sase-telegram) | Any time after B. |

### Acceptance anchors

Condensed from cld/cdx/gem.

A committing coder shows nothing new and no extra context requirement. A clean coder
sees the advisory and its typed reason settles the session with the right loudness.
A coder that commits then stages a verification monitor settles `met`; a stopped
monitor with no follow-up settles `unexplained("ended at --mon stopped")`
(`sase-1ra.11.1.1` regression). `sdd_commit`-only sessions are not `met`. Landers,
planners, researchers are never stamped. An upheld deferral satisfies. Opted-out
phases that commit anyway are fine; with no commit they show a dim `optional` and are
never asked. Replayed receipts, retries, and marker copies warn at most once. Feature
errors fall back to today's behavior with a diagnostic. Regression list worth
carrying into the plan: direct-approval fallback, false-looking opt-outs through the
truthy-copy loop, phase relaunch by bead ID, stale vars on retry, linked-only
changes, mixed commit+deferral, `%final:none`, prepared completion, disabled
finalizers (cdx §Rollout).

### Open questions with recommended defaults

1. **Enforcement level?** Default: warn-only (Phase A/B); no recovery turn; Phase D
   hard-fail only if soak shows harmful misses, and it lands together with the
   `failed_close_recovery` extension.
2. **Carrier?** Default: reserved typed `NO_COMMIT_REASON` var. Revisit a
   declaration `no_commit` payload (cld's design, gem's Option B) only if soak shows
   models ignoring the advisory; it is additive later.
3. **Kind set?** Default: `already_done`, `no_change_needed`, `non_repository_work`,
   `delegated`, `blocked`, `incomplete`; only the last two plus `unexplained` are
   loud. Light adjudication (cld A7): reject `blocked`/`incomplete` when the agent
   closed its own bead; warn on `already_done` with the bead still open.
4. **Include task workers?** Default: yes (only 2 sessions in the window; policy
   choice, and they are "probably supposed to land work").
5. **Include landers?** Default: no (38% legitimate no-commit).
6. **Rollover macros `#commit`/`#pr`/`#propose`?** Default: not in v1; revisit with
   a `STOP`-exemption design (gem §6.2 ladder step 3) after soak.
7. **Opt-out shape and timing?** Default: boolean `expect_commit: false` on epic
   phases and tales, built as Phase C of the same epic; why-prose in the phase
   description, not a schema string field.
8. **Notify on loud kinds or badge only?** Default: notify (`blocked`,
   `incomplete`, `unexplained`) — that is the task's stated point.
9. **Where does classification live?** Default: pure function in sase-core with
   PyO3 binding (TUI/CLI/Telegram agreement → core, per the Rust-backend-boundary
   litmus); no finalizer-wire changes.
10. **Bead note on explained no-commit?** Default: yes — `NO COMMIT (<kind>):
    <detail>` on the assigned bead, plus one `bd/land_epic` sentence telling the
    lander to audit no-commit phases before closing the epic.
