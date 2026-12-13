---
create_time: 2026-12-13
updated_time: 2026-12-13
status: draft
researcher: grk
---

# Multiple project tags as cluster fan-out

**Question.** What is the best way to implement `^multiple-project-tags` so that
`+bob +sase` (and equivalent `%m` support) is intuitive, reliable, and beautiful?

**Researcher.** grk (`research.6l.grk`). Independent report. I did not read peer
reports from this swarm, their transcripts, or their contents.

Governing decisions: `decisions:rust-core-required`,
`decisions:project-labels-never-keys`. Glossary: `glossary:project-tag`,
`glossary:prompt-composer`, `glossary:raw-prompt`, `glossary:sase-project`,
`glossary:current-project`. Prior independent research:
`research:202606/alternation_shorthand_syntax.md`.

## Bottom line

Build this. Juxtaposed `+` tags as a fan-out shorthand is a good idea, and it is
the right unique spelling for projects.

Ship it as **header-cluster sugar** over the fan-out planner that already exists.
A contiguous run of two or more resolved `+` tags at the launch-unit header
desugars, at launch, to one `%{…}` axis. The authored prompt keeps `+bob +sase`.
The rest of launch, naming, Cartesian product, LSP, and the TUI ride the existing
`%{+bob | +sase}` path.

**Ctrl+F stays replace.** That is already the completion contract in
`apply_project_tag_selection` and in `%model` shortcut edits. Add a composer
`g+` / `Ctrl+G +` action that grows the cluster instead of replacing it.

**Adjust the `%m` bullet.** Do not restore repeated top-level `%model`
directives as fan-out. That spelling was removed on purpose. Equivalent `%m`
support is the same replace/add completion, with add wrapping the live value
into the form that already exists: `%m:%{opus | sonnet}`.

## Critique of the task

The Bob task (`~/bob/sase.md`, `^multiple-project-tags`):

> Add support for multiple project tags (e.g. `+bob +sase`) in prompts.
> Add equivalent support for the `%m` directive.
> This will be able to be used as a shorthand for the equivalent
> `%{ +bob | +sase }` alternation.
> Support for auto-replacing (with `<ctrl+f>` in the prompt composer, for
> example) needs to be retained somehow! This should still be the default!
> Expanding projects (from the prompt composer completion menu, for example)
> without replacing still needs to be easy (a new keymap?).

The motivating workflow is sound. `+sase audit` is the napkin spelling of a
project task. `+bob +sase audit` is the napkin spelling of "do this in both
projects." Today that prompt is a hard error:

```
Only one workspace target is allowed per launch unit, found `+sase` and `+bob`
```

The explicit form `%{+sase | +bob} audit` already launches two agents. The
task asks for sugar, plus a composer way to *type* the sugar from the project
menu without fighting replace-on-accept.

Three problems with the task as stated.

**1. "Any two tags in a unit" is too wide.** The current one-target rule
counts every resolved tag in the launch unit, including mid-prose
`compare +sase with +bob`. If juxtaposition anywhere became fan-out, that
sentence would spawn two agents. The justified rule is a **contiguous header
cluster**, with the one-target error kept for every other pair.

**2. "Equivalent support for `%m`" collides with a deliberate reversal.**
CHANGELOG and `docs/reference/macros/directive-composition.md` say
`%model` is single-value. `%m(opus,sonnet)` and repeated top-level `%model`
raise `use %{%m:opus | %m:sonnet} instead`. The beautiful model shorthand
that already exists is `%m:%{opus | sonnet}`. Restoring `%m:opus %m:sonnet`
as a third authored spelling reopens last-wins vs fan-out vs error, and it
collides with `%model(opus, medium=…)` keyword metadata. Equivalent support
belongs on the **completion accept** path, wrapping into `%m:%{a | b}`.

**3. Replace-on-accept is load-bearing.**
`project_tag_apply_selection` always leaves exactly one workspace target in
the `---` segment. `%model` shortcuts do the same: accepting rewrites the
earliest standalone `%m` and deletes the others. If launch starts fanning
out `+bob +sase` while Ctrl+F still replaces, typed clusters work and the
menu still cannot build them. The new keymap is not a polish item. It is
half the feature.

A different approach I considered and rejected as the *only* change:
composer-only wrapping that inserts `%{+bob | +sase}` and leaves launch
grammar alone. Safer, uglier, and the shorthand would die in history, CLI
`sase run`, and the LSP. The sugar has to be real syntax.

## Current system

### One target per launch unit

`validate_project_tags_for_launch` (Python policy over the core expansion
report) allows `%{+sase | +bob}` because each branch is a future launch
unit, and allows `+sase do x\n---\n+bob do y` because each `---` segment is
a unit. It rejects `+sase +bob do x` and `+sase #git:bob do x`. Tests:
`tests/test_project_tags_expansion.py`, `tests/test_project_tags_trigger.py`.

Docs: `docs/reference/macros/reference-syntax.md` (Project Tags). An
anchored unknown tag errors; an unanchored unknown tag is plain text
(`chmod +x`). A resolved tag counts as a workspace target wherever it sits.

### Completion always replaces

Core `project_tag_apply_selection` (`sase-core` `project_tag/accept.rs`):
remove the typed `+query`, land the row at the earliest workspace target in
the segment (or at the leading tag position), delete every other target in
that segment. Golden:

```
"+sase do it +bo" + accept +bob  →  "+bob do it "
```

Inside a `%{…}` body the edit is token-local, so sibling branches stay.

`%model` shortcuts mirror this. Editor docs: when the segment already holds
a standalone `%m`/`%model`, accepting deletes the shortcut token, rewrites
the earliest directive, and removes further standalone model directives so
exactly one remains.

Composer Ctrl+F accepts the highlighted completion row. Ctrl+L is a
compatibility alias for the same accept, and also "take the whole ghost."
Enter submits the prompt and dismisses the menu.

### `%{A | B}` is the fan-out language

Preferred shorthand is `%{A | B}` with top-level `|` (the 202606 research
recommended `%{A, B}`; the shipped form uses `|`). `%alt(...)` and `%(...)`
remain. Multiple unrelated axes Cartesian-product. Named `id=value` branches
become child suffixes. Model fan-out is `%{%m:opus | %m:sonnet}` or
`%m:%{opus | sonnet}`. Agent names share a base and add a runtime suffix
(`foo.cld` / `foo.cdx`). Unnamed alt branches get numeric ids.

Fan-out planning is `plan_agent_launch_fanout` in sase-core
(`agent_launch/fanout.rs`). Repeated scalar `%model` is
`AgentLaunchFanoutPlanError::MultiModelUnsupported`.

### Composer already styles both tags and alts

Resolved `+` tags render as chips: dim `+`, bold name, project accent
(`stylize_project_tags`). `%{…}` gets its own overlay
(`_alt_syntax_highlight.py`, `_alt_syntax_editing.py` auto-pairs `%{` and
pads ` | `). The submit chooser still says "Launch agent" for a single pane
even when that pane contains `%{…}` fan-out. Prompt stacks show `Prompt · N
agents` for `---` panes only. That preview gap is already a reliability
hole; cluster sugar makes it mandatory to close.

### Pipeline

Authored prompt → tag expansion (`+sase` → `#gh:<key>`) → raw_prompt →
directive extract / fan-out plan → launch. Cluster desugar belongs **before**
one-target validation and **before** `plan_agent_launch_fanout`, so those
layers keep their current contracts.

## Prior art

UNIX space-separated operands already mean "do this for each": `make a b`,
`git add a b`, `rm a b`, GNU `parallel gzip ::: file1 file2`. Two `+` tags
read as two operands of the same prompt.

GNU Bash brace expansion is the other relative: `{a,b}` generates variants
from a set. SASE already chose `%{A | B}` for that (202606 research, then
the `|` separator). Cluster sugar is the operand-list spelling of the same
idea, with `+` as the noun marker so a leading `%` is unnecessary.

Hashtags, CSS classes, and search filters use juxtaposition as AND on one
object. That is the wrong metaphor here. A project tag names the workspace
the agent *runs in*. Two workspaces cannot share one launch unit. The honest
readings are error (today) or fan-out (proposed). Last-wins would silently
drop a project and is worse than either.

`%wait:a %wait:b` accumulates dependencies. `%hide` twice errors. `%model`
twice errors. Cluster fan-out is special to **workspace targets** (and, via
add-mode, to `%m` values) because those are the two axes people already fan
out with `%{…}`.

## Alternatives

| Option | Shape | Verdict |
| --- | --- | --- |
| A. Header-cluster desugar | `+bob +sase` stays authored; launch rewrites to a `%{…}` axis | **Recommended** |
| B. Composer wrap only | Menu add inserts `%{+bob \| +sase}` into the buffer | Sugar dies in CLI/history/LSP |
| C. `+%{bob \| sase}` | Mirror `%m:%{opus \| sonnet}` | Consistent, less napkin-beautiful |
| D. Any two tags in a unit | Mid-prose tags fan out | Dangerous |
| E. Restore `%m:a %m:b` | Third model spelling | Reopens a closed decision |
| F. Restore `%m(a,b)` | Legacy multi-arg | Explicitly rejected |
| G. Keep the error | Status quo | The prompt people type stays broken |

Option C is the runner-up for tags. It would match `%m:%{…}` exactly. It is
worse to type and worse to highlight as chips. `+` already *is* the project
noun; two nouns is a list. Use C only if cluster parsing proves too
ambiguous in practice.

## Recommended design

### 1. Header cluster (launch grammar)

A **header cluster** is a contiguous run of two or more resolved `+` tags
in one launch unit (`---` segment), with only whitespace or newlines
between them, sitting in the launch header: after frontmatter and leading
`%directive` tokens, before body prose. Literal zones (fenced/inline code,
disabled macros, frontmatter) never cluster. Tags inside an existing
`%{…}` / `%alt(...)` / `%(...)` body never cluster; those branches keep
today's one-target rule.

```
+bob +sase audit                  →  two agents, same body
%auto +bob +sase #pr:foo audit    →  two agents (cluster after directives)
+sase audit                       →  one agent
+sase do x +bob                   →  error (second tag is not in the cluster)
%{+sase +bob | +widgets}          →  error on the first branch
+sase #git:bob do x               →  error in v1 (tags-only clusters)
```

Stacked header lines count:

```
+bob
+sase
audit
```

Identical tags in a cluster (`+sase +sase`) dedupe, preserving first
occurrence, with a TUI toast. Disabled / unknown / providerless tags in a
cluster keep today's per-tag errors.

![When does +bob +sase launch two agents?](figure_cluster.svg)

Rendered size: 699.4 × 538 px; fit scale: 93.3%.

**Caption.** Two or more resolved plus-tags fan out only as a contiguous
header cluster. Every other pair in the unit still hits the one-target
error. A single tag stays one agent.

### 2. Launch-time desugar, authored shorthand stays

Do not rewrite the composer buffer into `%{…}`. Keep `+bob +sase` in
submitted text, history, and the editor.

Core desugars just before validation/fan-out:

```
+bob +sase audit
    ↓
%{bob=+bob | sase=+sase} audit
```

Named `id=value` branches reuse existing suffix machinery, so
`%id:review +bob +sase` launches `review.bob` and `review.sase` (sanitize
with the existing `_safe_fanout_suffix`; on collision, fall back to
numeric ids). Display names, never directory keys
(`decisions:project-labels-never-keys`).

Raw prompt may show the desugared form after canonicalize, as it already
shows `#gh:<key>` for a single tag. Restarts still round-trip because
submitted_prompt keeps the shorthand.

`sase run '+bob +sase audit'` launches two agents. Quote the prompt in CLI
examples, as `%{…}` already requires.

### 3. Composer: Ctrl+F replace, `g+` add

![Does accepting a project replace the cluster or add to it?](figure_accept.svg)

Rendered size: 686.2 × 515 px; fit scale: 95.1%.

**Caption.** Ctrl+F still replaces the segment's workspace target. The new
`g+` accept inserts the selected tag beside the earliest target so the
header cluster grows.

**Replace (default, Ctrl+F / Ctrl+L on a project row).** Today's
`apply_project_tag_selection`. Switching projects stays one keystroke.
Ctrl+P / Ctrl+N MRU cycling replaces the whole cluster with one tag
(switch, not add).

**Add (`g+` / `Ctrl+G +`).** New core accept mode: delete the trigger,
insert the selected tag immediately after the earliest existing target
(cluster grows at the header, even if the user typed `+query` later in the
line), do not delete other targets, skip if that project is already in the
cluster. Cursor lands just past the new tag.

Two entry points, both required:

1. Project menu already open on a `+query` trigger: `g+` accepts the
   highlighted row in add mode. Subtitle:
   `[Ctrl+F] replace  [g+] add  [Esc] leave`.
2. No trigger: `g+` opens the project picker in add mode. This is the easy
   "I already have `+sase`, also run in bob" path. The user does not have
   to type ` +` just to get a second tag.

`g+` belongs on the composer `g`-prefix hint row. Add the binding in
`src/sase/default_config.yml` (keymap config gotcha). **Do not bind
Ctrl+O**: that chord is app-wide jump-back (`jump_to_entry_fast`). **Do
not steal Ctrl+L**: it is the ghost/peek accept-all alias.

Inside an alternation body, add stays token-local (same as today's
in-alt accept). Patch rows stay replace-only in v1.

After add, the live cluster should snap to header order: `+sase do it +bob`
becomes `+sase +bob do it` (add-mode already inserts at the earliest
target). That is what makes the cluster parse, and it is what makes the
prompt look like a set of chips.

### 4. Equivalent `%m` support

Keep `%model` single-value at launch.

Add-mode for a model menu (colon-form `%m:` / `%model:`, `=alias`,
`==model`) wraps the live scalar into the existing value-level alt:

```
%m:opus          + add sonnet   →  %m:%{opus | sonnet}
%m:%{opus | sonnet} + add haiku →  %m:%{opus | sonnet | haiku}
```

Ctrl+F on those menus still replaces the whole model value, including
rewriting one branch of `%m:%{…}` when the cursor is on that branch.

Repeated top-level `%m:opus %m:sonnet` continues to raise the migration
hint. `%m(opus,sonnet)` stays rejected. Keyword form
`%model(opus, medium=…)` stays scalar metadata.

This is equivalent *support*: same default-replace / explicit-add, same
fan-out axis, without a third authored spelling.

### 5. Cartesian product and preview

Independent axes still multiply. After tag desugar:

```
+bob +sase %{%m:opus | %m:sonnet} audit
```

is four agents, same as `%{+bob | +sase} %{%m:opus | %m:sonnet} audit`
today. `%repeat`, `%wait`, `%dispatch`, `%auto`, `#pr` copy onto every
slot the way they already do for `%{…}`.

**Reliability requirement:** the submit chooser and the composer border
must show the expanded slot count for *every* fan-out, including today's
`%{…}` and the new cluster. Copy like `Launch 2 agents (bob, sase)` and
`Launch 4 agents (2 projects × 2 models)`. The current "Launch agent" label
on a single pane with hidden `%{…}` is the hole this feature would
otherwise fall into.

Count the slots with the existing `plan_agent_launch_fanout` binding on a
debounced, catalog-warm path. Do not stat or rebuild the project catalog on
the keystroke (`tui_perf.md` rules 1, 8, 11, 13). Reuse
`peek_project_tag_catalog`; skip the preview when the catalog is cold.

### 6. Beauty in the composer

- Keep authored `+bob +sase`. Each tag is already an accent chip. A cluster
  should read as a chip row, with a dim `or` (or a thin middot) only in the
  overlay, not in the buffer.
- Completion rows for a project already in the cluster show a check and
  skip add (replace still allowed).
- LSP: a valid cluster is a hint, `Fans out to bob and sase`, not the
  one-target error. Unanchored unknowns stay plain text. Anchored unknowns
  still warn.
- Agent list: project-name suffixes (`review.bob` / `review.sase`) plus
  existing runtime suffixes when models also fan out
  (`review.bob.cld` / `review.sase.cdx`).
- Top-bar `+project` chip stays the current project. A multi-project launch
  is a launch fact, not a new current-project.

### 7. Where the code goes

Per `decisions:rust-core-required` and the rust-core boundary litmus:
desugar, cluster detection, and add-mode `apply_selection` are shared
backend. TUI, CLI, LaunchApproval, and the macro LSP must agree.

| Piece | Home |
| --- | --- |
| Cluster scan + desugar | sase-core, next to `project_tag` / `agent_launch/fanout` |
| `apply_project_tag_selection(..., mode=replace\|add)` | sase-core `project_tag/accept.rs` |
| Model add-mode wrap to `%m:%{…}` | sase-core editor/model-shortcut edit plans (already own replace) |
| One-target validation | keep in the Python policy layer, after desugar |
| Composer `g+`, subtitle, border count | sase TUI, plus `default_config.yml` |
| LSP hint | `sase_macro_lsp` project_tags diagnostics |
| Docs | Reference: project tags, directive-composition, prompt-completion, keymaps. `just fix` for generated keymap/directive bits |

No feature flag if this ships as one complete slice. A beta flag is only
justified if a phase lands desugar without the preview and add keymap
(unfinished user-reaching behavior). Prefer one slice.

### 8. Tests that have to flip or stay

Flip to success:

- `test_validate_two_targets_in_one_unit_errors` for `+sase +bob do x`
- `test_validate_with_catalog_rejects_two_targets` for `+sase +bob`

Keep as errors:

- `+sase do x +bob` (non-adjacent)
- `+sase #git:bob do x` (mixed ref, v1)
- `%{+sase +bob | +widgets}` first branch
- `%m:opus` plus `%m:sonnet` top-level (migration hint)
- `%m(opus,sonnet)`

New:

- Header cluster with directives between the header and the body
- Newline-separated header tags
- Add-mode accept: `+sase do it +bo` + add `+bob` → `+sase +bob do it`
- Replace-mode still drops extras
- Named suffixes from display names
- Cartesian with `%m:%{…}`
- Literal-zone and in-alt non-clustering
- Submit-label slot count
- `g+` with no trigger opens add-mode picker

## Requirement adjustments

Call-outs against the Bob task, each justified above:

1. **Cluster, not unit-wide collection.** Only a contiguous header cluster
   of resolved `+` tags desugars. Non-adjacent tags keep the one-target
   error.
2. **Tags-only clusters in v1.** Mixed `+sase #git:bob` stays an error.
   Patch completion stays replace-only.
3. **No clustering inside `%{…}` bodies.** Explicit alts stay explicit.
4. **Authored shorthand stays in the buffer.** Desugar is launch-time.
5. **Named desugar `%{bob=+bob | sase=+sase}`** so child names are
   project display names.
6. **`%m` equivalent is replace/add wrapping into `%m:%{a | b}`.** Do not
   restore repeated scalar `%model` or `%m(a,b)` as fan-out.
7. **Ctrl+F remains replace.** New add action is `g+` / `Ctrl+G +`, not
   Ctrl+O (jump-back) and not Ctrl+L (ghost accept).
8. **`g+` without a `+` trigger opens the project picker in add mode.**
9. **Submit chooser and composer border show expanded slot counts**,
   including for today's `%{…}`.
10. **Dedupe identical tags** in a cluster.
11. **Ctrl+P/N replaces the whole cluster** (switch project).
12. **No feature flag** unless a phase would ship incomplete behavior.
13. **Core owns desugar and add-mode accept**; TUI is presentation and
    keymaps (`default_config.yml`).

## Risks

- **Accidental extra agents.** Mitigations: header-only cluster, replace
  still default, live slot count, confirm-on-enter (already default).
- **Cartesian explosion.** `+a +b +c %m:%{x | y}` is six agents. The
  preview must say so. No hard cap in v1; the chooser is the gate.
- **Alias vs display-name suffixes.** Sanitize through existing fan-out
  suffix rules; unique display names are already a project invariant.
- **Cold catalog.** TUI already degrades tag chips until warm; cluster
  preview should too, and launch still validates.
- **Remote dispatch.** Tags resolve on the remote host today. Send the
  authored shorthand verbatim, same as now.

## Recommended solution

Implement **header-cluster fan-out** for project tags as launch-time sugar
over `%{id=+tag | …}`, keep Ctrl+F as replace, add `g+` to grow the
cluster, wrap `%m` add-mode into `%m:%{…}`, and show the real agent count
before launch.

That is the napkin prompt, the existing fan-out engine, and a composer that
can both switch projects in one keystroke and add a second project on
purpose. It is the smallest design that is intuitive (operand list),
reliable (cluster rule plus preview), and beautiful (accent chips in a
row, names like `review.bob` / `review.sase`).

## Sources

- Task: `~/bob/sase.md` `^multiple-project-tags`
- `docs/reference/macros/reference-syntax.md` (Project Tags)
- `docs/reference/macros/directive-composition.md` (Alt, multi-model)
- `docs/reference/tui/prompt-completion.md`, `prompt-input.md`, `prompt-stacks.md`
- `docs/reference/integrations/editor.md` (equals model shortcuts)
- `src/sase/project_tags/tags.py`, `tests/test_project_tags_expansion.py`,
  `tests/test_project_tags_trigger.py`
- sase-core `crates/sase_core/src/project_tag/accept.rs`,
  `crates/sase_core/src/agent_launch/fanout.rs`
- `src/sase/ace/tui/util/macro_syntax.py`,
  `src/sase/ace/tui/widgets/_alt_syntax_highlight.py`,
  `src/sase/ace/tui/bindings.py` (`ctrl+o` jump-back)
- `sase/memory/macros.md`, glossary project-tag / composer / raw-prompt
- `decisions:rust-core-required`, `decisions:project-labels-never-keys`
- Prior research: `research:202606/alternation_shorthand_syntax.md`
- CHANGELOG: repeated `%model` no longer fans out
- GNU Parallel `::: a b` operand lists; UNIX space-separated operands
- Mermaid CLI 12.0.0, PDF-mirroring config, DejaVu Sans
