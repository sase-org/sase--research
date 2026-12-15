# Coders must commit or set NO_COMMIT_REASON — research report

Researcher: mus (swarm `6w`, independent report).
Task under review: `^coders-must-commit-or-var` in `~/bob/sase.md`:

> Start requiring that certain agents (e.g. coders) always either make (one or more)
> commits or set a `NO_COMMIT_REASON` sase variable.
> Subtasks: (a) per-epic-phase opt-out of the "expected commit" behavior (frontmatter
> field?); (b) instruct agents to prefer fixing the issue themselves or use a gate to
> request approval. Notes: "I think a finalizer could probably be used for this?"
> Goal: make it much more obvious when an agent that probably should have committed
> did not.

## Summary verdict

The core idea is good and the gap is real, but the proposal as written overlaps an
existing mechanism and oversells what a self-reported variable can enforce. Ship a
narrower version: a **reserved `NO_COMMIT_REASON` output variable scoped strictly to
the clean-tree / no-new-commit case**, documented next to `STOP`, instructed from the
one place every root turn already reads (`/sase_final`), with machine-checkable
per-phase opt-out and a warn-first rollout. Do not route this through the typed
deferral system and do not present the variable as enforcement; it is attestation plus
audit. Details and justification below.

## What exists today (verified in this checkout)

All paths below are relative to the sase repo root unless stated otherwise.

### 1. Dirty trees are already enforced by host-owned completion

- Per `decisions:host-owned-completion`, a turn completes when the host's finalizers
  are satisfied, not when the agent says it is done. The agent submits one atomic
  declaration; `builtin@commit` runs `sase stitch create`. Agents never commit
  directly.
- `src/sase/commit_instructions.py` (`build_commit_instruction_message`) and
  `src/sase/llm_provider/commit_finalizer_prompting.py` show the dirty-tree path:
  uncommitted changes produce explicit commit instructions naming the skill
  (`/sase_git_commit`), the method (`--type`), and the bead action (`-B keep/close`).
- The `/sase_final` skill states the rule plainly: every repository the turn dirtied
  gets a `commit` decision; deferral is "a safety valve for a tree that must not be
  committed, not the polite default."

### 2. Clean trees need no declaration — this is the actual gap

- Commit submission is triggered by `dirty_repository`. When the tree is clean,
  `omitted_submission_guidance` (`src/sase/finalizers/declaration_context_evidence.py`)
  returns "no declaration is required" and the run succeeds silently.
- Consequence: a coder agent that did real work and committed, a coder whose work was
  absorbed elsewhere, and a coder that did nothing at all are indistinguishable in
  the completion path. The task's goal ("make it obvious when an agent that probably
  should have committed did not") targets exactly this clean-tree silence. The
  finalizer note in the task ("I think a finalizer could probably be used for this?")
  is therefore half-right: the commit finalizer already covers dirty trees, so the
  new machinery only needs to cover clean trees with no new commit.

### 3. Typed deferrals already cover dirty-tree "do not commit" — do not duplicate them

- `FINALIZER_DEFERRAL_REASONS` (`src/sase/core/finalizer_wire.py`) is a closed set:
  `protected_paths`, `foreign_work`, `unsafe_content`, `belongs_to_another_turn`.
- Deferrals are host-adjudicated at submit time against evidence
  (`src/sase/finalizers/declaration_deferrals.py`): the run-start dirty baseline plus
  `written_paths_from_tool_calls`. An unfounded deferral is rejected as a repairable
  error. Pre-existing dirt is separately reported as "not from this run — do not
  commit these" (`build_pre_existing_details`).
- So the dirty-tree "these aren't my changes" case already has a verified,
  evidence-checked mechanism. `NO_COMMIT_REASON` must be scoped to the case deferrals
  cannot express (clean tree, nothing to defer), or the codebase ends up with two
  overlapping "why no commit" paths and agents will pick at random.

### 4. `sase var` is a good audit surface for the reason

- `sase var set` (`src/sase/macros/skills/sase_var.md`,
  `docs/reference/agents/output-variables.md`) is agent-scoped (requires `SASE_AGENT=1`
  and `SASE_ARTIFACTS_DIR`), merges into `agent_meta.json["output_variables"]`, and
  surfaces in the TUI Agents-tab `OUTPUT VARIABLES` panel, Telegram completion
  messages, indexed history (`sase var list --key NO_COMMIT_REASON`), and downstream
  prompts via the `agents` Jinja dictionary. That is precisely the visibility the
  task wants, with zero new plumbing.
- Precedent for a reserved variable with special meaning exists: `STOP` controls
  `%repeat`/`%r` cascade semantics and is documented in the same skill file. A
  reserved `NO_COMMIT_REASON` follows an established pattern rather than inventing
  one. Key grammar (`[A-Za-z_][A-Za-z0-9_]*`) already accepts the name.

### 5. Two decisions constrain the design

- `decisions:gates-never-block`: creating a gate ends the agent's turn; continuation
  happens in a follow-up, never a wait. Subtask (b) ("use a gate to request approval
  to fix the issue") is compatible with this only if the fix lands in a successor
  turn — the prompting must say so, or agents will gate and then keep working in a
  dead turn.
- `decisions:check-full-is-explicit`: `just check` is the agent verification recipe.
  Any "fix it yourself" instruction should point at `just check`, not invite agents
  to run heavier suites unprompted.

## Critique of the plan as written

1. **Right problem, wrong breadth.** The task reads as if agents can currently end
   dirty without committing. They cannot — that path is closed by host-owned
   completion. Narrow the requirement to "commit-expected agent, clean tree, no new
   commit this turn" and most of the design falls out naturally.
2. **A variable is attestation, not enforcement.** Any agent can set
   `NO_COMMIT_REASON=done` with zero work performed; the host cannot verify
   "meaningful work happened" (undecidable in general). The value is making
   no-commit turns greppable and reviewable, and creating mild social pressure via
   TUI/Telegram visibility. The plan should say this outright and define success as
   auditability, with any host-side flagging framed as a lint, not a gate.
3. **"Certain agents (e.g. coders)" is undefined.** The enforceable scope is
   mechanical: agents whose resolved finalizer plan contains `builtin@commit`. That
   is host-computed per turn, not a job title. Epic phase workers with bead
   assignments are the motivating subset, but the rule should key off the finalizer
   plan so non-coding agents with commit obligations are covered and research-only
   agents without them are excluded automatically.
4. **Frontmatter opt-out is the right instinct but underspecified.** Plan files do
   carry YAML frontmatter (`tier`, `title`, `goal`, `size`, `proposed_by`, … — see
   any file under `sase/repos/plans/202612/`), but per-phase expectations need a
   per-phase field, and whether plan-phase schema lives in Python or in the
   `sase_core` Rust crate determines where the change lands (per the
   `rust_core_backend_boundary` core memory: shared behavior belongs in `sase_core`,
   with the `sase-core-revision.txt` pin moved). The research did not trace the plan
   schema to its owning crate — the implementer must check that first. A boolean like
   `expect_commit: false` on the phase is preferable to prose instructions because
   it is machine-checkable by whatever audits the variable.
5. **Subtask (b) needs a rewrite, not just an instruction.** "Prefer to fix the
   issue themselves" is ambiguous: fix what — the reason there is nothing to commit
   (e.g. red `just check`, lost edits, wrong checkout)? And per host-owned
   completion the agent never commits the fix itself anyway; it declares and the host
   commits. The instruction should be: if the blocker is safely fixable in-turn
   (concrete, reversible, covered by `just check`), fix, verify, and commit through
   the normal declaration; otherwise gate, knowing the fix continues in a successor.
6. **Noise risk is the main failure mode.** Verification-only phases, read-only
   investigations, phases whose commit was absorbed by an earlier stitch, and
   recovery turns would all file reasons constantly. Without default exemptions the
   signal drowns and agents learn to write `NO_COMMIT_REASON=routine`. The host
   already records `written_paths_from_tool_calls` and absorbed raw commits — use
   that evidence to auto-exempt (zero written paths plus clean tree means no reason
   required), so the variable is demanded only when the agent touched files but
   produced no commit.

## Adjustments to the requirements (called out)

- **A1 — Scope to clean-tree/no-new-commit.** Requirement becomes: a commit-expected
  agent ending with a clean tree and no commit (or absorbed commit) attributable to
  this turn sets `NO_COMMIT_REASON`. Dirty-tree handling is unchanged (deferral
  system owns it).
- **A2 — Reserve the variable; document beside `STOP`.** Add `NO_COMMIT_REASON` to
  `src/sase/macros/skills/sase_var.md` and
  `docs/reference/agents/output-variables.md` as reserved, with format guidance (one
  line, concrete: what was verified or why no change was needed — not "no changes").
- **A3 — Key "commit-expected" off the finalizer plan**, not off agent role names.
- **A4 — Per-phase opt-out as a machine-checkable phase field** (`expect_commit:
  false` or equivalent), defaulting to exempt when host evidence shows zero written
  paths. Prose-only opt-out ("instructed in the appropriate locations") is
  explicitly rejected as the mechanism; prose is only the fallback message.
- **A5 — Rewrite subtask (b)** per §5 above: fix-in-turn when safe and verifiable
  with `just check`, else gate with the understanding that continuation is a
  successor turn.
- **A6 — Warn-first rollout behind a flag.** Per `sase_flags` reference memory, land
  the audit surfacing first (index/query support already exists via `sase var list
  --key`), flag any host-side missing-reason nudge, and only consider failing runs
  after soak. Never fail a run solely for a missing reason in v1 — a failed run over
  a self-attested string is pure cost with no verification behind it.

## Recommended solution

1. **Reserve `NO_COMMIT_REASON`** in the `sase_var` skill doc and the
   output-variables reference, with one-line format guidance and 2–3 good/bad
   examples. No code change; this is the whole v0 for authors.
2. **Instruct once, in `/sase_final`** (the skill every root turn must read) plus
   the epic phase-worker prompt template: "If `builtin@commit` is in your finalizer
   plan and this turn produced no commit, set `NO_COMMIT_REASON` with one concrete
   line before declaring." Central instruction beats scattering prose across phase
   descriptions.
3. **Add the phase-level `expect_commit` opt-out** in the plan schema (checking
   first whether that schema is owned by `sase_core`), honored by whatever
   surfaces missing-reason audits. Instruct phase authors to set it on
   verify-only / read-only phases.
4. **Auto-exempt on host evidence**: zero written tool-call paths plus clean tree
   plus no absorbed commits means no reason required. This single rule eliminates
   most noise without trusting agent prose.
5. **Audit surfacing, no new enforcement path**: reviewers find no-commit turns via
   `sase var list --key NO_COMMIT_REASON`; consider a TUI Agents-tab indicator or a
   `sase doctor` check for commit-expected turns with neither commit nor reason.
   Revisit fail-closed behavior only after soak, and do not extend the closed
   `FINALIZER_DEFERRAL_REASONS` set for this — deferrals stay dirty-tree-only by
   design.
6. **Rewrite the fix-or-gate subtask** as: fix in-turn iff safe, reversible, and
   verifiable by `just check`, then commit normally; else open a gate for approval,
   with prompting that states the fix resumes in a successor turn.

## Open questions for the implementer

- Which crate owns the plan-phase schema (Python vs `sase_core`), and does adding
  `expect_commit` move the `sase-core-revision.txt` pin?
- Should absorbed raw commits (another turn's stitch landing this turn's work)
  count as "committed" for exemption? I recommend yes.
- Exact wording of the `/sase_final` skill addition (keep it to 2–3 sentences so
  the hottest skill in the system stays lean).
