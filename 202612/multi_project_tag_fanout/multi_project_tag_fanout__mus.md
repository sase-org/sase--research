# Multiple project tags (`+bob +sase`): design research (`__mus`)

Researcher: `mus` (independent swarm member). Lead-design brief for
`~/bob/sase.md` `^multiple-project-tags`:

> Add support for multiple project tags (e.g. `+bob +sase`) in prompts,
> plus equivalent `%m` support, retaining auto-replace as the default
> (`Ctrl+F` in the prompt composer) while making non-replacing expansion
> easy (new keymap).

This report is self-contained. It does not rely on peer reports.

## 1. Verdict up front

Yes, build it, but narrow it. Implement `+bob +sase` strictly as
sugar for the existing `%{ +bob | +sase }` alternation fan-out, scoped
to one leading tag cluster per launch unit, desugared early so every
downstream consumer keeps its one-target-per-unit invariant. Keep
`Ctrl+F` / `Enter` replace as the default and add one additive accept
(`Alt+Enter`: append without replacing). Decline bare `%m:a %m:b`
shorthand: keep `%model` / `%m` single-value with its existing
migration error and document the explicit
`%{ %m:opus | %m:sonnet }` × multi-tag Cartesian as the supported
combination.

That delivers intuitive (reads as "in both", matches the Bob note),
reliable (reuses tested alt fan-out, naming, validation, MRU instead
of a new launch kind), and beautiful (per-project accent chips,
counts, and completion hints) without reopening retired grammars.

## 2. What the request actually says

Source: `/home/bryan/bob/sase.md` (`Tasks` → `Next & In Progress`,
line ~123, `^multiple-project-tags`, `[/]` state, work log
`2026-12-13 18:26 apollo research`):

- Title: `Add support for multiple project tags (e.g. +bob +sase) in prompts!`
- Subtask: `Add equivalent support for the %m directive!`
- Note 1: `shorthand for the equivalent %{ +bob | +sase } alternation`
- Note 2: `Support for auto-replacing (with <ctrl+f> in the prompt composer, for example) needs to be retained somehow! This should still be the default!`
- Note 3: `Expanding projects (from prompt composer completion menu, for example) without replacing still needs to be easy (a new keymap?)!`

So the user already names the semantics (alt fan-out), the
compatibility constraint (replace stays default), and the missing
interaction (additive expansion needs a key).

## 3. Current behavior (evidence)

### 3.1 One target per launch unit

`src/sase/project_tags/tags.py:validate_project_tags_with_catalog`
enforces `D3`: tags and VCS refs count together within each future
launch unit. Alt groups (`%{...}`) are masked via
`src/sase/macro/alt_inspect.py:groups` and each branch recurses
separately; `---` segments from
`src/sase/macro/_prompt_segments.py:split_prompt_segments` are
separate units. Two resolved tags in one unit raise today:

```text
Only one workspace target is allowed per launch unit, found `+sase` and `+bob`
```

Covered by `tests/test_project_tags_expansion.py`:
`test_validate_two_targets_in_one_unit_errors`,
`test_validate_alt_branches_are_separate_units`,
`test_validate_segments_are_separate_units`,
`test_validate_tag_plus_ref_errors`, plus backend ordering in
`tests/test_project_tag_launch.py:test_launch_query_runs_tags_after_dispatch_before_reuse_spawn_and_mru`
(`dispatch → validate → expand → force-reuse → spawn → mru` in
`src/sase/main/query_handler/_launch.py:launch_query`).

Preview and guards repeat the rule:
`src/sase/agent/launch_request_planning.py:build_preview_plan`,
`src/sase/agent/launch_cwd_guards.py`,
`src/sase/ace/tui/actions/agent_workflow/_launch_prompt_inputs.py`,
and the post-fan-out unit guard cited in
`tests/test_project_tag_launch.py` header.

### 3.2 Expansion is a rewrite to `#workflow:key`

`src/sase/project_tags/tags.py:expand_project_tags` (and
`expand_project_tags_with_catalog` / `expand_project_tags_report`)
calls the core `project_tag_expand` binding with
`catalog.wire_targets()` from
`src/sase/project_tags/catalog.py:load_project_tag_catalog`.
Only resolved tags whose target has a workflow type rewrite to
`#<workflow_type>:<key>`; unknown tags stay verbatim. Helpers
`effective_vcs_workflow_tag`,
`effective_find_vcs_workflow_tag`, and snapshot variants are used by
history (`src/sase/history/prompt_history_project_filter.py`),
MRU (`src/sase/ace/tui/widgets/_vcs_mru_cycling.py`),
mobile (`src/sase/integrations/_mobile_agent_context.py`), and TUI
toasts
(`src/sase/ace/tui/actions/agent_workflow/_launch_submit_helpers.py:submitted_vcs_prompt_prefix`).

Glossary (`sase memory read glossary:project-tag`): a project tag is
`+<project>`, resolved by key/name/alias case-insensitively, expanded
to the project's VCS macro ref, sharing its backend, rendered in the
project's accent like a chip. Default spelling; `#gh:` / `#git:`
remain for patches and new projects.

### 3.3 Completion accept replaces by design

`src/sase/project_tags/tags.py:apply_project_tag_selection`
(docstring): the row text (`+<name> ` or `#<workflow>:<name> ` from
`src/sase/ace/tui/widgets/vcs_project_completion.py:_candidate`)
lands at the earliest existing workspace target in the trigger's
`---` segment and **every other workspace target in the segment is
removed, so picking a project always leaves exactly one**.
Implemented in the Rust core
(`project_tag_apply_selection`); Python is a thin adapter.
TUI accept:
`src/sase/ace/tui/widgets/_file_completion_accept_kinds.py:_accept_vcs_project_completion`.
Trigger detection:
`src/sase/project_tags/tags.py:find_project_tag_trigger` →
core `project_tag_trigger` (start/whitespace/`{`/`|` left boundary),
surfaced as `VcsProjectTrigger` in
`src/sase/macro/vcs_project_completion.py` and
`src/sase/ace/tui/widgets/_file_completion_context.py`.

`Ctrl+F` accepts only while a menu is open, else readline forward
motion:
`src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py:413-417`.
That is the `<ctrl+f>` the Bob note names. Model rows use the same
gesture with preview `Ctrl+F → %m:<value>` in
`src/sase/ace/tui/widgets/_prompt_input_bar_completion_panel_labels_detail.py:132,160`.

### 3.4 `%m` is single-value by explicit decision

`src/sase/macro/_directive_types.py:_DIRECTIVE_ALIASES` maps
`m → model`. `src/sase/macro/_directive_alt.py:148-151,243-300`
states `... %model / %m is a single-value directive. Multi-model
fan-out must be expressed by putting one model directive in each
alternative branch, e.g. %{ %m:opus | %m:sonnet }` and legacy
`%m(opus,sonnet)` plus repeated top-level `%model` raise
`DirectiveError` via `multi_model_unsupported_message`.
`src/sase/macro/directives.py` and `sase/memory read macros.md`
repeat: `%model is single-value; fan out models with
%{%m:opus | %m:sonnet}`. Planner:
`plan_prompt_fanout_variants`, `split_prompt_for_models`,
`split_prompt_for_alternatives` over
`sase.core.agent_launch_facade.plan_agent_launch_fanout`.

So `%m %m` bare multiples are not "missing support": they are a
retired grammar with a migration error. Any "equivalent `%m`
support" must be read against that history.

### 3.5 Fan-out, naming, and launch already exist

- `src/sase/macro/_directive_alt.py:split_prompt_for_alternatives`
  turns `%{a | b}` into sub-prompts; unrelated axes Cartesian,
  correlated names join slots.
- Naming: `src/sase/macro/_directive_alt_naming.py:apply_fanout_naming_with_metadata`.
- Launch preview: `src/sase/agent/launch_request_planning.py:build_preview_plan`
  returns `(query, fanout_plan)` via `plan_fake_fanout` /
  `plan_agent_launch_fanout`.
- Docs: `docs/reference/macros/directive-launch.md` (Hold directive),
  `docs/rust_backend.md` (core boundary), `docs/macros.md`.
- Accents/highlight: `src/sase/project_accents.py:PROJECT_ACCENTS`,
  `src/sase/macro/highlight_theme.py:_project_tag_style_for_span`,
  `src/sase/pager/_markdown_syntax.py:_project_tag_spans`.

Governing decisions read for this work
(`sase memory read roster:decisions` + strands):
`decisions:project-labels-never-keys` (labels via `PROJECT_NAME`
display snapshot, never directory keys),
`decisions:rust-core-required` (shared backend in `sase-core`, no
Python fallback), `decisions:host-owned-completion` and
`decisions:single-turn-agents` (fan-out produces separate single-turn
agents; host owns completion). Reference notes read:
`macros.md`, `tui.md`.

## 4. Critique: is this a good idea?

Yes, with three adjustments. The core shorthand is sound; the two
follow-ons as literally worded are not.

**Good:** `+bob +sase task` as sugar for `%{+bob | +sase} task`
is the obvious reading of "do this in both projects". It matches
how users already speak, removes brace/pipe noise for the common
two-project case, and composes with `---` (per-segment fan-out),
`%alt`, `%repeat`, swarms, and `%queue`. Desugared early, it needs
no new launch kind and inherits alt naming, per-branch validation,
MRU (`#<workflow>:<key>` canonical), and LaunchApproval preview.

**Risk 1 — accidental spend.** A stray second tag today errors
fast; under sugar it silently becomes 2× agents, 2× workspaces,
2× LLM cost. Intuitive syntax must not make the expensive case
invisible. Mitigation is UI, not grammar: completion subtitle,
pane/prompt-bar count badge (`2 projects`), and LaunchApproval
preview must show `2 agents: +bob, +sase` before admission. Consider
a soft cap/warn (e.g. confirm when `N > 3`) since project count is
unbounded.

**Risk 2 — ambiguous scope.** If any `+word` anywhere fans out,
`fix C++ build +sase`, `a+b`, emails, and mid-sentence mentions
become launch-affecting. Mitigation: only a **leading tag cluster**
per launch unit fans out (see §6). Everything else keeps today's
plain-text/validation behavior.

**Risk 3 — `%m` equivalence as worded.** Bare `%m:a %m:b` as sugar
for `%{%m:a | %m:b}` would resurrect a deliberately retired error
and collide with the single-value invariant that launch guards,
model completion, and `temporary_override` rely on
(`src/sase/llm_provider/launch_selection.py`,
`src/sase/ace/tui/widgets/_model_shortcut_edits.py`). Do not do it.
The coherent "equivalent" is compositional: multi-tag fan-out ×
explicit model-alt fan-out already Cartesians in the planner. Teach
that, don't add a second bare-multi grammar.

**Risk 4 — replace vs add.** Today's replace-on-accept is load-bearing:
it prevents the exact error this feature removes. Flipping the
default to additive would strand users with hidden two-target prompts
that now fan out instead of erroring. Keep replace default; add an
explicit additive gesture.

Alternative approaches considered and rejected:

- `+bob,+sase` comma list: precise but novel, conflicts with
  `#name:a,b` colon-arg `+`-means-space rule and macro `[[...]]`
  terminators (`macros.md` Invoke); harder to type and highlight.
- New `%projects(...)` directive: explicit but verbose, loses the
  chip affordance and completion reuse; still needs the same
  TUI additive key.
- Prompt-stack panes only (`---`): already exists per
  `glossary:prompt-composer` (`PromptInputBar` stack, `gj/gk`,
  `g-` adds pane) and covers heterogeneous tasks, but overkill for
  "same text, two projects".
- Single agent spanning two workspaces: violates the workspace-claim
  model (`glossary:sase-workspace`: one agent claims exactly one
  workspace until completion) and `host-owned-completion` routing.
  Fan-out is the only sound mapping.

## 5. Required adjustments to the Bob requirements (explicit)

1. **Scope multi to the leading cluster.** `+bob +sase <body>` fans
   out. A `+tag` after non-tag prose in the same unit does not join
   the fan-out; it follows today's resolve/validate path (resolved
   second target still errors with a hint to use `%{...}` or move the
   tag to the front). This keeps `C++`, `a+b`, `chmod +x`, and
   mid-sentence mentions safe.
2. **Only all-resolved clusters desugar.** If every tag in the
   leading cluster resolves (known key/name/alias), desugar to alt.
   If any member is unknown/ambiguous/disabled/provider-less, do not
   silently fan out: surface today's per-tag error
   (`Unknown project tag`, `ambiguous`, `disabled`,
   `has no VCS provider`) naming the offending tag. In particular
   `+sase +ssae` must error on `+ssae`, not launch one agent with
   literal `+ssae` text.
3. **No bare multi-`%m`.** Keep
   `src/sase/macro/_directive_alt.py:multi_model_unsupported_message`
   as-is. "Equivalent `%m` support" ships as: (a) multi-tag preview
   shows `%m` per-branch correctly, (b) explicit
   `%{ %m:a | %m:b }` Cartesians with `+a +b` to `N×M` agents with
   correlated naming, (c) docs example. Add a targeted error when
   bare `%m %m` co-occurs with multi-tags pointing at the explicit
   form.
4. **Replace stays default; additive is opt-in.** `Enter` / `Ctrl+F`
   on a project row keeps today's target-position replace. A new
   `Alt+Enter` (fallback `Ctrl+Enter` where terminal swallows
   `Alt+Enter`) appends the row's tag without removing existing
   targets in the segment. Completion row subtitle must advertise
   both, e.g. `[Enter] switch · [Alt+Enter] add`.
5. **Cap the surprise.** Launch chooser / `build_preview_plan`
   must render `N` and the project list when `N > 1`; warn/confirm
   when `N` exceeds a small threshold (suggest 3) or workspace
   budget. No silent `N`-agent launches from a typo.

## 6. Recommended solution

### 6.1 Semantics (one paragraph)

In each `---`-separated launch unit, a leading run of 2+ resolved
project tags (plus optional `#gh:`/`#git:` refs in the same run —
decide: tags only for v1, refs stay explicit) desugars to one
`%{ +a | +b | ... }` group wrapping just those tags, preserving the
trailing body verbatim. `+bob +sase fix login` ≡
`%{+bob | +sase} fix login` → two single-turn agents with identical
body, one per project, named by existing alt naming. One tag →
unchanged. Zero or unresolvable cluster → unchanged + today's
errors. Explicit `%{...}` containing tags and bare multi-tags in the
same unit do not combine: emit the post-fan-out two-target error
with a "use one form" hint rather than guessing Cartesian vs union.

### 6.2 Where to implement (core-first)

Per `decisions:rust-core-required`, implement scanning, desugar,
trigger, and apply-selection in `sase-core` (`sase-core-revision.txt`
pin moves with it); Python stays a thin adapter in
`src/sase/project_tags/`, `src/sase/macro/vcs_project_completion.py`,
and `src/sase/macro/_parsing*.py`.

- Core: extend `project_tag_scan` / `project_tag_expand` or add a
  `project_tag_desugar` used by a new
  `canonicalize_project_tags_to_alt` step called at the top of
  `canonicalize_project_aliases_in_prompt`
  (`src/sase/project_aliases.py`) and mirrored in
  `expand_project_tags_with_catalog` paths so history, MRU, LSP
  (`sase.macro-lsp` `vcs_project_catalog_payload`), mobile, and TUI
  snapshot helpers see the same text. Mask fenced code and
  `%macros_enabled:false` literal zones (same protectors as
  `_directive_alt.py`) so `` `+bob +sase` `` never fans out.
- Python validation: keep
  `validate_project_tags_with_catalog` one-target-per-unit **after**
  desugar. Pre-desugar, validate the cluster resolvability to pick
  error vs desugar (§5.2). Post-fan-out guard stays single-target so
  mixed explicit-alt + bare-multi still fails closed with a helpful
  message.
- Planner: no new `launch_kind`. Reuse
  `plan_agent_launch_fanout(launch_kind="alternatives")` and
  `apply_fanout_naming_with_metadata`. Ensure
  `effective_vcs_workflow_tag*` and `submitted_vcs_prompt_prefix`
  run after desugar so toasts/MRU record per-branch
  `#<workflow>:<key>`.
- `%m` composition: no code change except error hint. Verify
  `plan_prompt_fanout_variants` Cartesian (`+a +b` ×
  `%{%m:x | %m:y}` → 4 slots) and per-slot `%model` extraction in
  manual tests; document it.

### 6.3 TUI / composer (intuitive + beautiful)

- Retain replace: `Enter`, `Ctrl+F` (`Ctrl+L` alias) on
  `VCS_PROJECT_COMPLETION_KIND` rows → today's
  `apply_project_tag_selection` (remove others). This is Note 2.
- Add additive: `Alt+Enter` (accept-and-append) inserts
  `selected.insertion` after the existing leading cluster (or at the
  segment's leading tag position when empty) separated by one space,
  deduplicating exact case-insensitive matches, leaving other targets
  untouched, placing cursor past the insertion. Implement as a new
  core `project_tag_append_selection` binding (target-position +
  dedupe), not string concat, so `#workflow:key` fallback spellings
  and patch rows behave. Patch (`#<workflow>:<patch>`) rows stay
  replace-only; additive on a patch row is a no-op with a toast.
- Surfacing: completion row detail shows
  `[Enter] switch · [Alt+Enter] add`; prompt bar shows stacked accent
  chips (existing `tag`/`accent_index` in
  `vcs_project_catalog_payload`, styled by
  `_project_tag_style_for_span` / `_project_tag_spans`) plus a count
  (`+bob +sase · 2 agents`) when `N > 1`. Launch chooser preview
  lists per-branch project + model (reuses alt preview path).
- Keys: audit against
  `src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py`,
  `vim_text_area.py`, and `bindings.py` (`Ctrl+F` scroll/focus
  bindings) to avoid collisions; `Alt+Enter` is currently free in the
  file-completion accept path. Provide a discoverable help-modal row
  (`help_modal/binding_common.py` pattern) and a `gw`-adjacent hint
  in the composer placeholder. No change to `Ctrl+S`/`gs` stash,
  `gj/gk`, `---` stack, or pinned auxiliary panes
  (`glossary:prompt-composer`).
- Highlight: each tag in a multi-cluster renders in its own project
  accent (already per-span); ensure the desugared preview does not
  collapse them into one alt-group color.

### 6.4 Reliability details

- Order: desugar before `validate_project_tags_for_launch`,
  before `expand_project_tags`, before `extract_prompt_directives`
  model checks, before `plan_prompt_fanout_variants`, before MRU.
  Launch-query ordering test must gain a `desugar` span asserting
  `dispatch → desugar → validate → expand → force-reuse → spawn → mru`.
- Anchoring: leading-cluster members are treated as anchored for
  unknown/ambiguous/disabled errors even when not first-on-line, but
  only when the cluster would otherwise desugar. Document the one
  intentional behavior change: `+sase +ssae` errors (good: fail
  closed on probable typo) instead of launching with literal text.
- Mixing rules (fail closed with hints):
  leading cluster + `#gh:`/`#git:` ref in same cluster → v1: error
  (`Only one workspace target... found +a and #...`; hint: use
  explicit `%{...}` if intentional). Leading cluster + explicit alt
  containing tags in same unit → post-fan-out two-target error.
  Leading clusters in different `---` segments → independent fan-outs
  (e.g. `+a x --- +b +c y` → 1 + 2 agents).
- Disabled / provider-less / ambiguous: per-tag errors name the tag
  and remediation (`sase project enable`, `sase doctor`), preserving
  `known_tags` suggestions.
- Case/alias: resolve case-insensitively via catalog (glossary rule);
  desugared branches preserve the authored spelling for display but
  expand via canonical `#<workflow>:<key>` for launch/MRU.
- Non-goals for v1: no bare `%m %m` sugar, no `+tag` mid-sentence
  fan-out, no cross-project single agent, no change to `%repeat`,
  `%queue`, `%wait`, `%dispatch`, `%hold`, `%proc`, `%tab`,
  `%final`, `%auto` semantics beyond Cartesian composition.
- Docs: update `docs/macros.md` (or `docs/reference/macros/*`),
  composer help, and `macros.md` memory if it gains a multi-tag row;
  add `+bob +sase` + `Alt+Enter` + `%{%m:a|%m:b}` examples. Labels
  show `PROJECT_NAME` per `decisions:project-labels-never-keys`.

### 6.5 Test plan (mirrors existing suites)

- Unit (core + `tests/test_project_tags_expansion.py` style):
  two/three-tag desugar ≡ explicit alt; case/alias folding;
  unknown second tag errors with suggestion; `C++`/`a+b`/`chmod +x`
  untouched; fenced/`%macros_enabled:false` untouched; trailing
  `+tag` after prose does not fan out; `---` segments independent;
  nested `%{...}` mixing errors; disabled/ambiguous/provider-less
  per-tag errors.
- Launch (`tests/test_project_tag_launch.py` style): ordering with
  desugar; remote `%dispatch` forwards `+a +b` verbatim; MRU records
  canonical per-branch refs; LaunchApproval preview shows `N` +
  names and blocks on bad tags; post-fan-out guard still rejects
  outer+inner double targets.
- Directives: bare `%m %m` still raises migration error even with
  multi-tags; explicit `%{%m:x|%m:y}` × `+a +b` yields `N×M` with
  expected names.
- TUI: `Enter`/`Ctrl+F` replaces (existing tests), `Alt+Enter`
  appends/dedupes, cursor placement, patch-row no-op, empty-catalog
  placeholder non-selectable, chip colors per project, count badge.
- Visual: extend
  `tests/ace/tui/visual/...project_tag...` snapshots with a
  two-tag prompt (dark/light).

## 7. Why not the alternatives

Covered in §4; summary table:

| Option | Verdict | Reason |
|---|---|---|
| Explicit `%{+a\|+b}` only | Keep as canonical, but add sugar | Correct but noisy for the 2-project daily case |
| `+a +b` sugar (leading cluster) | **Ship** | Intuitive, minimal, reuses fan-out |
| `+a,+b` comma form | Reject | Novel grammar, collides with macro arg rules |
| `%projects(a,b)` directive | Reject | Verbose, loses chips/completion |
| Stack panes / swarm | Keep for hetero tasks, not this | Overkill for identical body |
| Multi-workspace agent | Reject | Violates one-workspace claim + completion |
| Bare `%m %m` sugar | Reject | Reopens retired error; use explicit alt |

## 8. Open questions for the lead

1. Should v1 allow `#gh:foo +bar` mixed clusters, or tags-only
   with refs requiring explicit `%{...}`? Recommendation: tags-only
   for v1 (simpler errors, exact Bob ask).
2. Confirm additive key: `Alt+Enter` primary, `Ctrl+Enter` fallback?
   Needs terminal-pass-through check on athena/apollo/mac
   (`tailnet.md` machines) plus TUI help text.
3. Confirm warn threshold for `N` (propose confirm when `N > 3`,
   hard cap = enabled-project count, which the catalog already bounds).
4. Does `%m` subtask mean something else (e.g. a project-selecting
   `%m` I did not find)? If so, point at the directive name and this
   analysis changes only in §5.3. Evidence searched:
   `_DIRECTIVE_ALIASES`, `directives.py`, model/model-alias/explicit
   completion, `bead/work_prompt.py:%m:` model prefix — all model.

## 9. Sources consulted

- `~/bob/sase.md` `^multiple-project-tags` (+ `Projects` roster context)
- `sase memory read roster:decisions` + strands
  `decisions:project-labels-never-keys`,
  `decisions:host-owned-completion`, `decisions:single-turn-agents`
- `sase memory read glossary:project-tag glossary:macro
  glossary:prompt-composer glossary:prompt-stash`
- `sase memory read macros.md tui.md`
- `src/sase/project_tags/tags.py`, `catalog.py`, `__init__.py`
- `src/sase/macro/_directive_alt.py`, `_directive_types.py`,
  `directives.py`, `alt_inspect.py`, `vcs_project_completion.py`
- `src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py`,
  `vcs_project_completion.py`,
  `_file_completion_accept_kinds.py`,
  `_prompt_input_bar_completion_panel_labels_detail.py`,
  `prompt_input_bar.py` family
- `src/sase/agent/launch_request_planning.py`,
  `src/sase/main/query_handler/_launch.py`,
  `src/sase/agent/launch_cwd_guards.py`
- `tests/test_project_tag_launch.py`,
  `tests/test_project_tags_expansion.py`
