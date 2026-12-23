# Research Report: Improving the `#grill` Macro (`sase-23m`)

**Task:** `sase.md#^better-grill` (bead `sase-23m`)
**Researcher:** `gem`
**Date:** 2026-12-23

## Executive Summary

Adding `sase var` review notes and multi-model inputs to `#grill` is **worth doing**, with two important caveats uncovered by inspecting SASE's macro engine, `sase-core`, `sase pipe`, and plan-approval surfaces:

1. **The `sase var` notes have a visibility blind spot right where Bryan reviews plans.** The ACE Agents tab (`_agent_output_variables.py`) and `agents_sync` (`rendering_variables.py`) already aggregate and attribute `output_variables` across every member of an agent session (`agent` + `followup_agents`). However, **`PlanApproval`/`EpicApproval` notifications (`src/sase/plan_gate.py`) and `PlanApprovalModal` do not display `output_variables` at all**, and completion notifications (`run_agent_runner_finalize.py`) only read the final turn's `artifacts_dir`. Notes will be immediately visible in the Agents tab (especially if each griller sets a readable `--name grill` / `grill_<k>` token), but won't appear inside the plan-approval modal unless SASE also wires them there.
2. **SASE currently has a cross-repo mismatch for `repeatable: true` inputs with non-null defaults.** Upgrading `#grill`'s input to `type: model` + `repeatable: true` unlocks model validation and TUI/LSP autocomplete in both `#grill:m1,m2` and `#grill(m1, m2)`. However, Rust frontmatter validation (`frontmatter.rs`) and `sase doctor` (`checks_config_macros.py`) require scalar-or-null defaults, while Python's `bind_input_args` (`input_binding.py`) binds a scalar default as a bare `str` rather than a 1-element `list[str]`. Fixing `bind_input_args` to wrap non-null scalar defaults into `[default]` for repeatable inputs resolves this cleanly across all of SASE.

**Recommended approach:** Keep `#grill` in `chezmoi` (`home/dot_config/sase/sase.yml`), switch its input to `models` (`type: model`, `repeatable: true`, `default: codex/gpt-6.3-astra`), fix `bind_input_args` in `sase` so repeatable scalar defaults always bind as a 1-element list, use Jinja branching to keep the 1-model and N-model expansions crisp and distinct, standardize a single structured `sase var set grill --json` payload (`{changed, summary, changes}`), and use `--name grill` / `grill_<k>` role suffixes on `sase pipe`. Optionally follow up in `sase` to surface session `grill` variables inside `PlanApproval`/`EpicApproval` review UI.

---

## 1. Current State & Codebase Ground Truth

### 1.1 Where `#grill` Lives Today

`#grill` is **not** bundled in `sase` (`src/sase/default_config.yml` or `src/sase/macros/`). It is a personal macro in Bryan's chezmoi-managed config (`~/.config/sase/sase.yml`, source `bbugyi200/dotfiles` at `home/dot_config/sase/sase.yml#L118`):

```yaml
grill:
  input:
    model_name:
      type: line
      default: codex/gpt-6.3-astra
      description: The model we should hand off to so a second agent reviews the plan
        before proposing.
  content: |-
    Before proposing your plan, hand-off to the {{ model_name }} model to review and improve it (iff it can find improvements it has high confidence in). Once that agent completes its reviews and edits (if any) to the plan, it should propose it.
```

From `sase prompt search "#grill"` and archived plans (e.g., `sase/repos/plans/202612/fix_snippet_issues.md`), Bryan uses `#grill` as a lightweight inline modifier appended to planning prompts (`... #plan #grill %m:gemini-4-neon-xhigh`, `... #grill\n\n#plan %m:@xlarge`). In practice, the planner hands off via `sase pipe`, and the griller proposes the plan (`proposed_by: <session>--review`, `proposed_with: codex/gpt-6.3-astra`).

### 1.2 Governing Architectural Decisions

Four accepted SASE decisions constrain how `#grill` should work:

- `decisions:single-turn-agents` & `decisions:handoffs-end-through-host-completion`: Every agent run is one turn. `sase pipe` stages a same-session, same-workspace successor; the host adopts it only after `/sase_final` settles. Only one handoff (`sase pipe` or `sase plan propose`) can be staged per turn (`handoff_guard` in `src/sase/main/pipe_handler.py:230` and `src/sase/main/plan_propose_handler.py:112`).
- `decisions:corpus-before-mechanism`: Do not introduce new host orchestration primitives (such as a native multi-hop pipe scheduler) before real usage proves prompt-level chaining is insufficient.
- `decisions:size-alias-effort-ladder`: Built-in SASE defaults favor provider-redundant size aliases (`@xlarge`, `@large`, ...) rather than pinning a single vendor model. Pinning `codex/gpt-6.3-astra` fits a personal `chezmoi` macro cleanly without conflicting with SASE's shipped defaults.

### 1.3 Verified SASE Platform Mechanics

Inspecting `sase` and `sase-core` reveals several critical facts that directly shape the design:

| Subsystem | Observed Behavior | Source |
|---|---|---|
| Colon & paren multi-arg parsing | Both `#grill:m1,m2` and `#grill(m1, m2)` split into positional list `["m1", "m2"]` in macro expansion, Rust argument parsing, and TUI/LSP completion. Colon arg charset allows `/`, `@`, `.`, `-`, `_`, `,`. | `src/sase/macro/_processor_engine.py:480`, `src/sase/macro/_processor_lexical.py:24-30`, `sase-core/.../editor/macro_args.rs:281`, `.../editor/completion/trigger_context.rs:255-315` |
| `type: model` validation | Accepts `provider/model` (`codex/gpt-6.3-astra`), known models (`gpt-6.3-astra`, `opus`, `opus@high`, `gemini-4-neon-xhigh`), and `@alias` (`@xlarge`). **Rejects** display-only `short_aliases` like bare `astra` (`models.yml:232`) and rejects `grok` (suggests `grok-4.6`, `grok-4.7`). | `sase-core/.../model_validity/classifier.rs:62-180`, `src/sase/llm_provider/models.yml:232` |
| `type: model` + `repeatable: true` completion | Already wired in Rust! Both `#grill:opus,\|` and `#grill(opus, \|)` classify as `CompletionContextKind::MacroArgumentModel` and offer full model completion. Neither TUI nor LSP excludes already-selected models for model slots (unlike `agent`/`enum`). | `sase-core/.../editor/completion/trigger_context.rs:298-370`, `src/sase/ace/tui/widgets/_directive_completion_models.py`, `sase-core/.../sase_macro_lsp/src/server/completion.rs:645` |
| **BUG:** `repeatable: true` + non-null `default` | Rust `frontmatter.rs:1457,1590` rejects YAML list defaults (`"Macro input default must be a scalar or null"`), Rust `macro_catalog/parsing.rs:892` drops non-scalar defaults, and `sase doctor` (`checks_config_macros.py:433`) only checks `isinstance(default, str)`. Meanwhile, Python `bind_input_args` (`input_binding.py:148`) assigns `values[name] = input_arg.default` verbatim—so a scalar default binds a **`str`** on `#grill` vs a **`list[str]`** on `#grill:opus`! | `src/sase/macro/input_binding.py:146-149`, `src/sase/doctor/checks_config_macros.py:430-435`, `sase-core/.../editor/frontmatter.rs:1457-1595`, `sase-core/.../macro_catalog/parsing.rs:892-910` |
| Snippet/Ctrl+F compatibility | `#grill` has only optional input(s) (`required=False`), so `macro_completion_skeleton` returns `"#grill "` with no stops; recent snippet-cursor fix (`fix_snippet_issues.md`) stays intact. | `tests/ace/tui/widgets/test_macro_completion.py:680-734` |
| `sase pipe` chain & role names | Default `max_agent_pipe_chain` is `8` (`default_config.yml:75`). `--name TOKEN` accepts `[A-Za-z0-9_]+` (no hyphens/slashes; reserved: `plan`, `code`, `epic`, `commit`, `monitor`, `escalate`). Without `--name`, successors become `--1`/`--2` and render as `fb1`/`fb2` in TUI! | `src/sase/main/pipe_handler.py:31-42,301`, `src/sase/ace/tui/agent_context_members.py:85-130` |
| `sase pipe` context inheritance | Without `-f/--fresh`, `sase pipe` prepends `#fork:<parent_name>` (`_run_agent_exec_pipe_shared.py:39`), chaining full prior transcripts across hops. Each hop gets its own fresh `SASE_ARTIFACTS_DIR` and `agent_meta.json` (`output_variables` are per-turn, never copied). | `src/sase/axe/_run_agent_exec_pipe_shared.py:29-42`, `src/sase/axe/run_agent_exec_pipe_staged.py:140-260` |
| `output_variables` display surfaces | **ACE Agents tab** (`_agent_output_variables.py:85-115`) and **`agents_sync`** (`rendering_variables.py:92-145`) aggregate ALL session members `(agent, *agent.followup_agents)` attributed by `compact_role_label`. **Completion notifications** (`run_agent_runner_finalize.py:215-226`) read ONLY `current_artifacts_dir` (last turn). **`PlanApproval`/`EpicApproval` gates and `PlanApprovalModal`** (`src/sase/plan_gate.py`, `src/sase/ace/tui/modals/`) display **no** `output_variables`. | Cited files above |

---

## 2. General Critique: Is This a Good Idea?

### 2.1 Leaving Griller Notes in `sase var` — Strong Yes, With Two Caveats

**Why it is a good idea:**
- Today, a grilled plan lands with `proposed_by: <session>--review` and `proposed_with: codex/gpt-6.3-astra`, giving Bryan zero at-a-glance signal on *whether* the griller changed anything or *what* changed without reading the chat transcript.
- SASE's `output_variables` display layer (`_output_variable_rich.py` + `output_variable_display.py`) renders structured maps as clean, syntax-highlighted YAML blocks and already attributes multi-turn session members side-by-side (`OUTPUT VARIABLES · 2 agents`). Using a structured map variable (`grill`) matches SASE's existing idiom (`diagrams`, `infographic`, `audio` in live `sase var list`).

**Critique / Blind Spots:**
1. **Plan-approval surface gap:** When Bryan clicks a `PlanApproval` or `EpicApproval` notification (in TUI or Telegram), he is looking at `PlanApprovalModal` / the plan gate—**not** the Agents tab header. Because `build_plan_approval_gate_spec` (`src/sase/plan_gate.py:118`) and `PlanApprovalModal` never load `output_variables`, Bryan will have to switch to the Agents tab (or run `sase var get`) to see the griller's notes during approval. If the goal is faster, higher-confidence plan approval, surfacing `grill` (or session `output_variables`) in the plan gate / modal is the highest-leverage follow-up.
2. **Unstructured prompt = noisy, inconsistent variables:** Saying loosely *"leave notes about changes you made using sase variables"* lets each model invent different keys (`changes`, `grill_notes`, `plan_edits`, `review_summary`) and skip setting anything on a no-op review. A tiny fixed schema (`sase var set grill --json` with `{changed, summary, changes}`) solves both consistency and no-op ambiguity (`changed: false` proves the griller ran and chose not to edit).

### 2.2 Accepting Multiple Model Names — Good for 2 Models, Diminishing Returns at 3+

**Why it is useful:**
- Cross-provider plan review (e.g., Claude Opus drafts → Astra grills → Gemini Neon grills, or Gemini drafts → Astra → Opus) genuinely catches complementary failure modes (architecture blind spots vs. concrete API/edge-case bugs) without requiring a full `#research_swarm`.
- Sequential review has an underrated advantage over parallel review: Griller 2 sees Griller 1's improved draft instead of producing conflicting edits or duplicating the same findings.

**Critique / Failure Modes:**
1. **Relay ("telephone game") fragility in prompt-driven `sase pipe` chains:** Because `sase pipe` is agent-driven, in a 3-model chain (`M1 -> M2 -> M3`), the planner must pass `[M2, M3]` + instructions to `M1`, and `M1` must faithfully pass `[M3]` + instructions to `M2` without dropping the `sase var` schema, mangling the queue, or proposing early. At 2 models there is only **one** intermediate relay (very reliable); at 3+ models reliability drops noticeably and latency multiplies.
2. **Context snowballing and anchoring via `#fork`:** Because `sase pipe` defaults to prepending `#fork:<parent>` (unless `-f/--fresh` is passed), a multi-hop chain nests full transcripts (`planner` inside `grill_1` inside `grill_2`). That inflates token usage, slows turns, and anchors later reviewers on earlier reviewers' reasoning instead of testing whether the plan file is truly self-contained.
3. **Review churn / ping-pong:** Without an explicit anti-churn instruction, Griller 2 can rewrite wording or revert a judgment call Griller 1 just made, creating noisy `grill` diffs with no real quality gain.
4. **Self-model collision:** Prompts like `#plan #grill %m:@xlarge` can resolve the planner itself to `codex/gpt-6.3-astra`, which then hands off to `#grill`'s default `codex/gpt-6.3-astra`. Without fresh context (`-f`), an inherited-chat handoff to the exact same model mostly re-validates its own assumptions.

---

## 3. Architectural Alternatives Considered

### Option A: Pure Prompt-Level Sequential `sase pipe` Chain + Repeatable `type: model` Input (Recommended)

- Macro accepts `models` (`type: model`, `repeatable: true`, `default: codex/gpt-6.3-astra`).
- Jinja branches on `reviewers | length == 1` vs `> 1`:
  - **1 model:** Short, single-handoff prompt (~80 words) with `--name grill`, `sase var set grill --json`, and revalidate-before-propose. Zero mention of chains/queues.
  - **N models:** Constant-size (~125 words regardless of N) ordered queue protocol: Jinja pre-computes the first hop (`--model {{ reviewers[0] }} --name grill_1`) and remaining queue (`{{ reviewers[1:] | join(', ') }}`), instructs each reviewer to record `sase var set grill --json`, forbids churning prior reviewers' changes, and either pipes to the next model (`--name grill_<k>`) or proposes if last.
- **Pros:** Zero new host orchestration code (`decisions:corpus-before-mechanism`); works immediately with any `#plan`/`#tale`/`#epic`/Bob prompt; O(1) concise expansion; full TUI/LSP model autocomplete and validation.
- **Cons:** Relies on LLM adherence for intermediate relays (acceptable for 2–3 models); `PlanApprovalModal` does not automatically render `output_variables` until wired separately.

### Option B: Recursive `#grill` Tail Forwarding (`sase pipe "... #grill(M2, M3)"`)

- Idea: Have Agent 0 include `#grill(M2, M3)` in its `sase pipe` prompt so SASE auto-expands the remaining handoff when `M1` starts (leveraging the fact that `sase pipe` re-parses `#` refs in the successor).
- **Why rejected:** **Fragile macro-escaping trap.** `_expansion_fixpoint` (`src/sase/macro/_processor_engine.py:372`) expands macro refs to a fixpoint and only protects triple-backtick fenced blocks or `%macros_enabled:false` regions—not inline backticks. Emitting literal `#grill(...)` inside `#grill`'s expansion would either trigger recursive expansion at launch time or force Agent 0 to un-fence `#grill(...)` while `/sase_handoff` simultaneously instructs agents to *fence* literal `#` syntax. It also still requires forwarding `M1`'s own review + `sase var` instructions, saving almost nothing.

### Option C: Parallel Multi-Model Critique + Synthesizer (Swarm / `/sase_run`)

- Idea: Fan out all `N` models in parallel to critique the plan, then synthesize edits.
- **Why rejected:** Static embedded macro swarms (`_processor_render.py:165`) fan out at launch time *before* the planner has written any plan. Dynamic `/sase_run` from inside the planner pauses on human `LaunchApproval` gates, breaking fire-and-forget planning. Parallel reviewers also duplicate findings and conflict on `sase_plan_<name>.md`, requiring an extra synthesizer turn.

### Option D: Host-Managed Multi-Hop Pipe Queue (`sase pipe --chain` or Native Plan-Review Stage)

- Idea: Extend `sase` itself with a host-owned post-plan review queue so the host drives `M1 -> M2 -> ... -> PlanApproval` mechanically with zero LLM relay risk and automatic `PlanApproval` note attachment.
- **Why rejected for now (but clear reopen path):** Violates `decisions:corpus-before-mechanism` before multi-model grilling has proven regular 3+-model usage. Reopen if Bryan frequently runs 3+ grillers and sees relay drops in practice.

---

## 4. Justified Adjustments to the Requirements

I recommend the following concrete adjustments/clarifications to the bead `sase-23m` requirements:

1. **Use `type: model` + `repeatable: true` and rename input `model_name` → `models` (keep `default: codex/gpt-6.3-astra`, not literal `astra`).**
   - *Why:* `classify_model_value` rejects bare `astra` (it is a UI `short_aliases` label in `models.yml:232`, not a routable token). Switching from `type: line` to `type: model` + `repeatable: true` gives free validation + TUI/LSP autocomplete on both `#grill:m1,m2` and `#grill(m1, m2)`.
   - *Minor compatibility note:* Renaming `model_name` → `models` only affects callers using `#grill(model_name=...)`; prompt history shows zero keyword invocations (all uses are bare `#grill`). Note also that `#grill(#codex)` expands at runtime (right-to-left) but triggers a benign LSP model warning because `diagnostics.rs:1256` doesn't exempt nested `#macro` refs from model checks—prefer literal `codex/gpt-6.3-astra` or `gpt-6.3-astra`.
2. **Include a small `sase` platform fix for repeatable scalar defaults (`src/sase/macro/input_binding.py`).**
   - *Why:* Today, declaring `repeatable: true` + `default: codex/gpt-6.3-astra` causes `bind_input_args` to bind a raw `str` on bare `#grill` vs `list[str]` on `#grill:opus`, while YAML list defaults fail Rust `frontmatter.rs` validation and bypass `sase doctor`.
   - *Fix:* In `bind_input_args`, when `input_arg.repeatable` is `True` and `input_arg.default` is neither `UNSET` nor `None`, bind `list(default)` if already a list, else `[default]`. Preserve `default: None` → `None` so `#fork` and `test_repeatable_bare_call_uses_null_default` stay unchanged. (Optionally, a follow-up in `sase-core` + `checks_config_macros.py` can also allow YAML list defaults if multi-model defaults are ever wanted.)
3. **Standardize the `sase var` payload and `sase pipe --name` role tokens.**
   - *Why:* Require `sase var set grill --json` with `{"changed": bool, "summary": str, "changes": [str]}` (always set, even when `changed: false`) and `--name grill` (1 model) / `--name grill_1`, `grill_2`, ... (multi-model; alphanumeric+underscore only per `pipe_handler.py:31`). This prevents cross-model key drift, records explicit no-op verdicts, and turns anonymous `fb1`/`fb2` rows in the TUI `OUTPUT VARIABLES` panel into `grill_1`/`grill_2`.
4. **Explicitly decide `-f/--fresh` policy for multi-model chains (and consider optional `fresh` keyword-only flag).**
   - *Why:* Inheriting `#fork` across 2+ grillers nests full chats and increases anchoring bias; passing `-f` on multi-model hops (or all hops, paired with a brief task summary in the piped prompt) tests plan self-containment and avoids token bloat, at the cost of extra file reads on hop 1.
   - *Adjustment:* Keep 1-model `#grill` on `sase pipe`'s default behavior (or opt into `-f` intentionally), use `-f` for hops 2+ (or expose optional `fresh: {type: bool, default: false, keyword_only: true}`, which SASE supports right after a repeatable positional input!).
5. **Keep `#grill` in `chezmoi` (`home/dot_config/sase/sase.yml`), not `sase` defaults — and decide whether `PlanApproval` variable surfacing is in-scope or a follow-up.**
   - *Why:* `#grill`'s default (`codex/gpt-6.3-astra`) is a personal preference rather than a provider-redundant built-in alias. Keeping the macro in `chezmoi` while landing the `bind_input_args` fix in `sase` keeps boundaries clean.
   - *Follow-up decision for Bryan:* Confirm whether viewing `grill` notes in the Agents tab `OUTPUT VARIABLES` panel is enough for v1, or whether `sase` should also project session `grill` / `output_variables` notes into `PlanApproval`/`EpicApproval` notifications and `PlanApprovalModal`.

---

## 5. Recommended Solution

### 5.1 Part 1 — Fix Repeatable Non-Null Defaults in `sase` (Small, Clean Core Fix)

Update `src/sase/macro/input_binding.py` (around lines 146–149):

```python
    values = dict(explicit)
    for input_arg in inputs:
        if input_arg.name not in values and input_arg.default is not UNSET:
            default = input_arg.default
            if input_arg.repeatable and default is not None:
                values[input_arg.name] = (
                    list(default) if isinstance(default, list) else [default]
                )
            else:
                values[input_arg.name] = default
```

Add focused unit tests in `tests/test_macro_repeatable_inputs.py` covering:
- repeatable input with scalar default (`"codex/gpt-6.3-astra"`) → `["codex/gpt-6.3-astra"]` on bare call;
- repeatable `type: model` input with 1 colon arg (`#grill:opus`), multi colon args (`#grill:opus,codex/gpt-6.3-astra`), and multi paren args (`#grill(opus, codex/gpt-6.3-astra)`);
- existing `default: None` → `None` behavior preserved;
- `sase macro show` and `sase doctor` clean with scalar `type: model` default.

### 5.2 Part 2 — Update `#grill` in `chezmoi` (`home/dot_config/sase/sase.yml`)

```yaml
  grill:
    description: Hand off a draft plan to one or more reviewer models before proposing,
      recording review notes in sase variables.
    input:
      models:
        type: model
        repeatable: true
        default: codex/gpt-6.3-astra
        description: One or more models to sequentially review and improve the plan before
          proposing.
    content: |-
      {%- set reviewers = models if models is sequence and models is not string else [models] -%}
      {%- if reviewers | length == 1 -%}
      Before proposing your plan, save and validate the plan file, then hand off (`sase pipe --model {{ reviewers[0] }} --name grill`) with the plan path to review and improve it—only making edits it has high confidence in. Instruct that reviewer to:
      1. Edit the plan file directly for any high-confidence improvements (or leave it unchanged if none).
      2. Record its review notes before proposing via `sase var set grill --json --value-file -` with `{"changed": bool, "summary": "<1-line summary>", "changes": ["<concise change>", ...]}` (set `changed: false` and `changes: []` if no edits were made).
      3. Revalidate after any edits and propose the plan with `sase plan propose`.
      {%- else -%}
      Before proposing your plan, save and validate the plan file, then run a sequential plan-review chain across these models in order: {{ reviewers | join(' -> ') }}.
      Start by handing off (`sase pipe --model {{ reviewers[0] }} --name grill_1`) with the plan path, a 1-2 sentence task summary, the remaining reviewer queue (`{{ reviewers[1:] | join(', ') }}`), and these instructions for each reviewer:
      1. Edit the plan file directly only for high-confidence substantive improvements—do not churn wording or reverse an earlier reviewer's change without a concrete defect.
      2. Record your review notes before ending your turn via `sase var set grill --json --value-file -` with `{"changed": bool, "summary": "<1-line summary>", "changes": ["<concise change>", ...]}` (set `changed: false` and `changes: []` if no edits were made).
      3. If reviewers remain in the queue, hand off (`sase pipe -f --model <next> --name grill_<k>`) passing the plan path, brief task summary, remaining queue, and these instructions; otherwise revalidate and run `sase plan propose`.
      {%- endif -%}
```

**Why this template works so well:**
- **Single-model default (`#grill`)** expands to ~90 concise, unambiguous words with zero chain/queue overhead, preserves `codex/gpt-6.3-astra` as the default, names the exact `sase pipe` flags and `sase var` JSON schema, and reminds the reviewer to revalidate before proposing.
- **Multi-model calls (`#grill:codex/gpt-6.3-astra,opus`, `#grill(codex/gpt-6.3-astra, opus, agy/gemini-4-neon-xhigh)`)** expand to ~145 words regardless of `N`, pre-slice `reviewers[0]` and `reviewers[1:]` in Jinja so the planner cannot mis-index the queue, prevent nested `#fork` transcript bloat on hops 2+ via `-f`, enforce anti-churn discipline, and label each turn `grill_1`, `grill_2`, ... so ACE's `OUTPUT VARIABLES` panel displays every reviewer's notes cleanly side-by-side.
- **Defensive Jinja normalization** (`models if models is sequence and models is not string else [models]`) guarantees the macro works immediately even before Part 1 lands, while Part 1 fixes the underlying `bind_input_args` contract for all repeatable macros in SASE.
- **Uses `--value-file -`** in the `sase var set` example so apostrophes and quotes inside review notes never break shell quoting.

### 5.3 Part 3 (Optional Follow-Up) — Surface Griller Notes in `PlanApproval` / `EpicApproval`

If Bryan wants to read griller notes *inside* the plan approval flow rather than switching to the Agents tab:
- Extend `build_plan_approval_gate_spec` (`src/sase/plan_gate.py`) and `PlanApprovalModal` (`src/sase/ace/tui/modals/`) to collect `grill` (or general `output_variables`) from the proposing session's turns and render a compact collapsible/header summary above the plan document (and include it in the Telegram plan-approval message).
- Similarly, consider whether `_completion_output_variables` (`src/sase/axe/run_agent_runner_finalize.py:215`) should stay last-turn-only or optionally include session contributors.

Recommend keeping Part 3 as a separate follow-up bead/decision unless Bryan explicitly wants it bundled into `sase-23m`.
