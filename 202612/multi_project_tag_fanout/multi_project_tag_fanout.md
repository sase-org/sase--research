# Multiple project tags (`+bob +sase`): consolidated design

> **Research query:** What is the best way to implement the `^multiple-project-tags` task
> in `~/bob/sase.md` so that the feature is intuitive, reliable, and beautiful? Is the
> plan a good idea in general, or would a different approach be better, and which
> adjustments to its requirements are justified, ending with a recommended solution?

![Infographic titled One Prompt, Each Project, summarizing the proposed design for multiple project tags: build it with a narrow, reliable scope; run one agent per project; keep targets in the prompt header; Ctrl+F replaces and Ctrl+A adds; reuse the existing planner and show the real agent count; and ship the reliability fixes](multi_project_tag_fanout_infographic.png)

## Bottom line

**Verdict: BUILD.** All five researchers independently said build it, and I agree.
`+bob +sase <task>` is the napkin spelling of "do this in both projects"; the syntax is
free to claim (it is a hard error today), the fan-out engine it needs already exists
(`%{+bob | +sase}` launches two agents now), and the composer half of the task (keep
`Ctrl+F` replace as default, add an explicit non-replacing accept) is well defined.

[The rule](#the-rule) is one sentence: *project tags side by side at the start of a
launch unit run the whole prompt once in each project.*

- **Build it narrower than the task literally states:** header-cluster scope, no repeated
  `%m` grammar in v1. Every change is called out in the
  [requirement adjustments](#requirement-adjustments).
- **Treat two [pre-existing fan-out bugs](#existing-bugs-this-makes-urgent) as in-scope
  prerequisites**, because this feature multiplies exposure to them.
- **`Ctrl+F` stays Replace; `Ctrl+A` is the new Add.** See
  [composer behavior](#composer-behavior).
- **Surface one override to Bryan:** the task subtask literally asks for `%m` support, and
  v1 answers it [in the composer, not the grammar](#repeated-model-directives).
- **Ship in [two phases](#phases), then stop and use it.**

Demand is modest but real: cld measured ~19 same-text dual-project launches since July
(about one per week recently) and **zero** uses of the project-alternation spelling in
12,914 stored prompts — people simply do not type `%{+bob | +sase}`, which is the
argument for the sugar. (cdx, cld, grk, mus, and gem are the five
[peer reports](#sources-and-provenance).)

## What the task asks

Verified against the vault:

> - [/] Add support for multiple project tags (e.g. `+bob +sase`) in prompts!
>   - [ ] Add equivalent support for the `%m` directive!
>   - Notes: shorthand for the equivalent `%{ +bob | +sase }` alternation; auto-replacing
>     (`<ctrl+f>` in the prompt composer) must be retained as the default; expanding
>     projects without replacing still needs to be easy (a new keymap?).

The "shorthand for the alternation" note settles the biggest semantic question: this means
**one agent per project**, not one agent with access to several projects. A
cross-repository task stays a single-project launch whose agent opens other repos via
`sase repo open` (a multi-workspace agent would violate the one-workspace claim and
`host-owned-completion`; all five reports rejected it). cld's external scan (Vibe Kanban
multi-repo sessions, a Claude Code `--workspace a b` feature request) shows the other
reading exists in the wild, so the [pre-launch agent count](#launch-surfaces) must make
"two agents" obvious.

## Recommended design

### The rule

**Project tags side by side at the start of a launch unit run the whole prompt once in
each project.**

- "Start" = after frontmatter and leading `%directives`, per `---` segment.
- "Side by side" = only whitespace/newlines between tags.
- Everything else about the prompt is unchanged per slot; axes (cluster × `%{...}` ×
  models) Cartesian in source order.

| You type | Result |
| --- | --- |
| `+bob +sase do x` | 2 agents |
| `%auto +bob +sase #pr:foo do x` | 2 agents (directives may precede the cluster) |
| `+bob +sase %{%m:opus \| %m:sonnet} do x` | 4 agents, names like `x.bob.cld` |
| `+bob +sase #research_swarm: foo` | 2 complete swarms, one per project |
| `+bob +sase do x` `---` `+core do y` | 3 agents; segments independent |
| ``+sase do it like `+bob` does`` | 1 agent (literal zones unchanged) |
| `+sase port retry logic from +bob` | Error (teach: "put them together at the start to fan out; backtick to mention") |
| `+bob +ssae do x` | Error: unknown tag, did you mean `+sase`? |
| `+sase +sase do x` / `+sase +SASE do x` | Error: duplicate target (hint `%repeat:2`) |
| `+sase #gh:my_pr do x` | Error in v1 (tags-only clusters) |
| `+sase %{+bob \| +core} do x` | Error (one form at a time) |

### Composer behavior

- **Replace:** Ctrl+F/Ctrl+L replace the whole cluster (unchanged contract, wider span).
- **Add:** Ctrl+A adds — appends after the last cluster tag, dedupes with a hint, one undo
  step, cursor placed for chaining; in the `=`/`==` menus Ctrl+A wraps into
  `%m:%{a | b}`. [Why Ctrl+A](#the-add-keybinding).
- **Menu cues:** Menu rows show a dim `✓` on already-clustered projects; the panel subtitle
  advertises `[^F] replace  [^A] add` only once a target exists (gem's zero-clutter rule).
- **Look:** Tags render as the existing accent chips, so a cluster reads as a chip row.
- **Primary project:** The first tag is the **primary** project: completion root,
  glossary/file lookups, and the MRU entry recorded last (so it becomes the current project
  per the derived-MRU rule); all launched projects are recorded for history filtering.

### Launch surfaces

- **Count:** from the real planner in the submit chooser *and* the composer border.
- **Launch toast:** `Launching 2 agents · +bob +sase`.
- **LSP:** treats a valid cluster as a hint ("fans out to bob and sase"), keeps
  anchored-unknown warnings, adds stray-body-tag and duplicate diagnostics.
- **Remote `%dispatch`:** forwards authored text verbatim (older hosts reject with today's
  one-target error — acceptable).
- **Follow-up prompts** to an existing session reject clusters with a clear error.

### Code homes

- **Cluster scan + lowering + axis:** in `sase-core` (`project_tag/`,
  `agent_launch/fanout.rs`). See [where the lowering happens](#where-the-lowering-happens).
- **Add edit:** `SelectionMode {Replace, Add}` on `project_tag/accept.rs` and
  `editor/model_alias_shortcut.rs` with `already_present` on the wire response (existing
  clients default to Replace).
- **One-target validation:** stays in the Python policy layer, running after lowering on
  final leaves.
- **Naming:** in `_directive_alt_naming.py` (`_detect_project_axis`).
- **Keybinding:** in `default_config.yml`.
- **Docs:** in `reference-syntax.md`, `directive-composition.md`, `prompt-completion.md`,
  keymaps.

**No feature flag**: the syntax is an error today and nothing is deprecated — but only if
each phase ships complete user-reaching behavior (grk's caveat).

## Requirement adjustments

| # | Task says / implies | Adjustment | Why |
| --- | --- | --- | --- |
| 1 | Multiple tags "in prompts" | **Leading header cluster only** | Mid-prose fan-out silently spawns write-capable agents on mentions (`+sase compare with +bob`) |
| 2 | "Equivalent support for `%m`" | **No repeated-`%m` grammar in v1**; Add key wraps to `%m:%{a \| b}` | Reverses Bryan's own June 2026 removal (`231792b322`); macro-carried `%m` collisions should stay errors; ergonomics gap closed in the composer. *Flag to Bryan explicitly.* |
| 3 | "Shorthand for `%{ +bob \| +sase }`" | Semantics = "whole prompt once per project", split **before** swarm/`%r` expansion | The literal lowering is broken today for swarms (segments leak to `#git:home`) |
| 4 | — (unspecified) | Unknown/disabled/duplicate cluster members are launch errors | Today's silent-typo behavior (`+ssae` passes as prose) is tolerable with one tag, dangerous with two |
| 5 | — (unspecified) | Agent names gain project suffixes (`audit.bob`), also for explicit `%{+bob \| +sase}` | `audit.1`/`audit.2` is unscannable in the Agents tab; both spellings must stay equivalent |
| 6 | — (unspecified) | Real agent count shown pre-launch (chooser + composer border), for legacy `%{...}` too | Fan-out multiplies cost; the chooser currently lies ("one agent") and is skippable |
| 7 | — (unspecified) | Tags-only clusters in v1; Patch/`#gh:`/`#git:` refs stay explicit | Patch targets carry extra semantics; 4 of 5 researchers concur |

## Existing bugs this makes urgent

cld ran the real planner against today's alternations and found concrete breakage that
cluster sugar would multiply. Two are **v1 prerequisites**; the rest should become task
beads:

| Bug (today, with explicit `%{...}`) | Severity for this feature |
| --- | --- |
| `%{+sase \| +bob-cli} #research_swarm: foo` — only the first swarm member gets the project; **the other segments launch in `#git:home`** with no warning (`_strip_leading_vcs_ref` handles one leading ref; 330 stored prompts use `#research_swarm`) | **Fix in v1.** Split by project *before* swarm expansion so `+a +b #swarm: foo` yields two complete per-project swarms. Shipping cluster syntax without this sends agents to the wrong repo. |
| Submit chooser says "Start one agent" for any single-pane fan-out | **Fix in v1** ([consensus point 6](#what-all-five-reports-agree-on)). |
| Single-branch `%{+bob}` is a with/without split → bob **plus** `#git:home` | Mitigated in v1 by the count display; consider a dedicated warning/lint for single-branch alternations whose branch is a workspace target (follow-up bead). |
| `%{bob=+bob \| ...}` — a tag immediately after `=` is not recognized; `#git:home` gets inserted into the branch | Follow-up bead; not on the cluster path once synthetic named branches are [ruled out](#where-the-lowering-happens). |
| `%r:2 %{+a \| +b}` — second round waits on `<name>.1` while round one launches `<name>.1.1`/`.1.2` | Follow-up bead; verify `%r` × cluster ordering in v1 tests. |
| MRU cycling (`Ctrl+P`/`Ctrl+N`) replaces only the first VCS ref | **Fix in v1** (must treat the cluster as the unit — otherwise cycling strands an orphan tag that now fans out). |
| History list shows no/wrong project for project-only alternations | Handle for clusters in v1 (display the leading cluster as `+bob +sase`; `Ctrl+K` `project:` filter must match all cluster members — gem's `_segment_active_ref` change); fix for legacy `%{...}` opportunistically. |

## Delivery phases and tests

### Phases

1. **Core + launch:** cluster rule, chained anchoring/typo errors, duplicate/mixed
   errors, lowering into the fan-out planner, project-axis naming, swarm ordering fix,
   `%r`/wait verification, history/MRU recording, `sase-core` pin bump. Equivalence
   tests: `+a +b do x` ≡ `%{+a | +b} do x` in slots *and* names.
2. **Composer:** Ctrl+A add (projects + model wrap), cluster-wide Ctrl+F/MRU replace,
   `✓` badges + subtitles, submit-chooser and border counts, visual snapshots
   (dark/light, narrow/wide).
3. **Stop and use it** (cld's advice). Later, by observed demand: no-trigger add picker,
   LSP code action / nvim parity, Patch rows in clusters, repeated-`%m` grammar
   reconsideration, expansion ceiling.

### Highest-value tests

- Equivalence (slots + names).
- Cluster + 3-agent swarm = 6 agents, none in `home`.
- Unknown/disabled/duplicate tag anywhere in cluster starts nothing.
- Mid-prose second tag still errors.
- Literal zones/branches/segments don't leak.
- Ctrl+F leaves exactly one tag and Ctrl+A never duplicates, each one undo.
- History replay round-trips the authored cluster.
- Preview count == admitted slots including `max_slots`.
- A cluster appearing only after macro expansion inside a running agent fails rather than
  leaking raw text.

## What all five reports agree on

1. **Sugar over the existing fan-out engine.** No new launch kind, scheduler, or second
   fan-out implementation. The cluster lowers into the same Cartesian machinery as
   `%{...}`; `%repeat`, `%wait`, `%dispatch`, `%auto`, `#pr`, `%queue` compose exactly as
   they do for explicit alternations.
2. **Leading-cluster scope only.** Only a contiguous run of ≥2 resolved project tags in
   the launch header (after frontmatter and leading `%directives`, per `---` segment,
   whitespace/newlines between tags) fans out. `+sase port the retry logic from +bob`
   stays today's one-target error; `chmod +x`, backticked tags, fenced code, and
   `%macros_enabled:false` zones stay literal. A single mid-prose resolved tag keeps
   today's behavior. (cdx proposed "wherever selectors are active"; the other four chose
   header-only, and gem's mid-prose mutation hazard — `+sase compare with +bob` silently
   spawning a write-capable agent in bob — settles it.)
3. **Ctrl+F stays Replace.** The segment-wide replace contract in
   `sase-core project_tag/accept.rs` is load-bearing (instant project switching from the
   pre-filled `+current `), and replace-on-accept is what currently prevents accidental
   two-target prompts. With a cluster present, Ctrl+F replaces the **whole cluster** with
   one tag; so does Ctrl+P/Ctrl+N MRU cycling (today it replaces only the first ref —
   must be fixed, `_vcs_mru_cycling.py`).
4. **One new Add accept in the completion menu** that appends instead of replacing,
   dedupes (no-op with a quiet "already targeted" hint), is one undo step, and places the
   cursor for chaining. This is half the feature, not polish. The default key is settled
   in [the Add keybinding](#the-add-keybinding).
5. **Unknown/disabled/duplicate tags in a cluster are hard launch errors.** Today
   `+bob +ssae do x` silently launches only bob with literal `+ssae` left in the prompt
   (gem verified: `is_anchored` only covers the first tag). With clusters, anchoring must
   propagate across the run so `+ssae` errors with a "did you mean `+sase`?" suggestion.
   Fail before any agent spawns.
6. **The real agent count must be visible before launch.** The submit chooser
   (`prompt_submit_choice_modal.py`) says "Start one agent" today even for `%{...}`
   fan-outs — a pre-existing reliability hole this feature would fall into. Show
   `Launch 2 agents — +bob, +sase` / `Launch 4 agents — 2 projects × 2 models`, computed
   by the real planner (not a heuristic), for clusters **and** existing alternations.
7. **Project-derived agent names.** `audit.bob` / `audit.sase`, composing with the model
   axis (`audit.bob.cld`), from `PROJECT_NAME` display snapshots, never directory keys
   (`decisions:project-labels-never-keys`); numeric fallback on suffix collision. Apply
   the same naming to explicit `%{+bob | +sase}` so both spellings stay equivalent.
8. **Core-first.** Cluster detection, lowering, and the Add edit planner live in
   `sase-core` (`decisions:rust-core-required`); Python stays policy/orchestration/TUI
   glue; the `sase-core-revision.txt` pin moves with the binding.

## Where the reports disagreed

### Repeated model directives

This is the big split: repeated `%m` grammar (`%m:opus %m:sonnet`).

cdx and gem recommend restoring repeated scalar `%m` as a fan-out axis (symmetry,
monotonic deletion, shell/Telegram friendliness, macro composition like
`#m_opus #m_codex`). cld, grk, and mus recommend **against**: Bryan removed exactly this
grammar on 2026-06-23 (`231792b322 feat!: reject legacy multi-model directives` — I
verified the commit) with an explicit rationale, and the strongest standing argument is
cld's: macros often carry their own `%m`, so two model directives meeting in one prompt
is usually a **conflict** that today's migration error catches; fanning out instead would
quietly double LLM cost.

**Resolution: no grammar change in v1.** "Equivalent support for `%m`" ships as
*interaction* equivalence: the same Add key in the `=`/`==` model menus wraps the live
value into the already-supported value-level alternation —
`%m:opus` + add sonnet → `%m:%{opus | sonnet}`, + add haiku →
`%m:%{opus | sonnet | haiku}` (grk's design). That closes the ergonomics gap (the June
pain was *typing* the alternation, and `=son<Add>` types it for you) without reopening a
decision Bryan made deliberately six months ago. If, after living with project clusters,
typed `%m` symmetry still feels missing, reverse the June decision explicitly as its own
change using the same header-cluster rule, detected only in user-typed text before macro
expansion (cld's condition) and keeping `%model(...)` keyword alias overrides scalar
(gem's positional-vs-keyword split is the right spec for that future change). This is a
[**requirement adjustment**](#requirement-adjustments) — the task subtask literally asks
for `%m` support — and the planner should surface it to Bryan as the one place I am
overriding his written note.

### Where the lowering happens

mus proposed desugaring at the top of `canonicalize_project_aliases_in_prompt`. I
verified its call sites: it runs in the macro lexical processor, MRU/history recording,
launch guards, and bead-work paths — i.e., in contexts that are not launch submission,
including prompt processing for already-running agents. cld's warning stands: **do not
put the rewrite in `expand_project_tags` or `canonicalize_project_aliases_in_prompt`.**

gem proposed first-class `WorkspaceAxis` structs inside
`sase_core::agent_launch::fanout` (no string desugar at all); cld/grk/mus proposed
string-lowering to `%{...}` at launch boundaries. **Resolution: gem's native-axis shape,
implemented where the `%{...}` axes already lower** (`fanout.rs` /
`plan_agent_launch_fanout`), with these binding invariants whichever representation the
implementer lands on:

- The **authored shorthand survives** in the composer buffer, submitted prompt, and
  history; lowering is a launch-planning concern. (History replay then round-trips and
  revalidates; failed-launch recovery restores the user's text, typo included.)
- **Lowering runs on every launch entry path** — TUI submit, `sase run`, agent-requested
  launch preview (`build_preview_plan` must agree with execution or `max_slots` checks
  lie), typed admission, macro-generated units, replay — and **never** inside a running
  agent's prompt canonicalization.
- **Do not manufacture named branches** for naming (grk's `%{bob=+bob | sase=+sase}`):
  cdx is right that explicit branch names participate in correlation with other named
  axes and would change agent counts. Name via a `_detect_project_axis` sibling of
  `_detect_model_axis` (gem), which also fixes the existing `audit.1`/`audit.2` naming of
  explicit project alternations.
- **Split by project before macro-swarm and `%repeat` expansion** (see
  [the existing bugs](#existing-bugs-this-makes-urgent)).
- **Never emit a single-branch `%{X}`** — it is a documented with/without split
  (`directive-composition.md:257`): `%{+bob}` launches bob **plus** `#git:home`. cdx's
  planner probe and gem both hit this independently. A one-tag "cluster" is just today's
  scalar behavior.

### The Add keybinding

Proposals: `Alt+F` (cld), `Alt+A` (cdx), `g+`/`Ctrl+G +` (grk), `Alt+Enter` (mus),
`Ctrl+A` (gem). **Resolution: default `Ctrl+A`**, configurable in
`src/sase/default_config.yml` (the keymap-config gotcha applies). Reasons: it is plain
ASCII and 100% reliable across tmux/SSH/macOS terminals where every `Alt+` candidate
needs Option-as-Meta and `Alt+Enter` is frequently swallowed; "A = Add" is the best
mnemonic; and I verified its only current composer meaning is `cursor_line_start`
(`vim_text_area.py:56`), so menu-open Add mirrors exactly how `Ctrl+F` already overloads
"accept when menu open, cursor motion otherwise". Do not use `Ctrl+Shift+F` (silently
degrades to plain Ctrl+F outside kitty-protocol terminals), `Tab` (snippets/drill),
`Ctrl+L` (accept alias), or `Ctrl+O` (app-wide jump-back). Document `Alt+F` as the
one-line rebind for users who want line-start preserved while the menu is open.

Apply Add symmetrically to the three completion kinds: `+` project menu (append to
cluster), `=` alias and `==` explicit model menus (wrap to `%m:%{...}` per
[the repeated-`%m` resolution](#repeated-model-directives)).

grk's second entry point — pressing the Add key with **no** trigger opens the project
picker in add mode, so "also run this in bob" never requires typing ` +` first — is a
cheap, genuinely useful follow-up; ship it in the composer phase if trivial, else defer.

### Duplicates, mixed refs, caps

- **Typed duplicate tags in a cluster** (`+sase +sase`, `+sase +SASE`, tag + its alias):
  launch **error**, not silent dedupe (cdx/cld/gem/mus over grk's toast-dedupe —
  duplicates are editing accidents, and `%repeat:2` exists for intentional repeats).
  Compare canonical project identity, case-insensitively. The composer Add action is
  where dedupe lives: adding an already-present project is a no-op with a quiet hint.
- **Mixed refs** (`+sase #gh:my_pr` in one cluster): error in v1, tags-only clusters
  (4 of 5; gem alone wanted uniform workspace targets). Patch rows stay replace-only in
  the menu with a hint pointing at explicit `%{...}`. Mixed targets remain expressible as
  `%{+sase | #gh:my_change}`.
- **Expansion caps:** no new hard cap in v1 (grk/cld) — the mandatory count display plus
  the existing submit chooser is the gate, and agent-requested launches already have
  `max_slots`. Note the gap cld found: the chooser is skipped when `confirm_on_enter` is
  off, so the count must also be visible in the composer border/status line. cdx's
  configurable ceiling (~64) and mus's warn-at-N>3 are reasonable follow-ups if real use
  shows accidents; don't front-load them.

## Open questions with recommended defaults

1. **Does `+a +b` mean one agent per project?** Default: **yes** (the task's own
   alternation note settles it). If Bryan ever wants a one-agent-many-repos notation,
   that is a different feature and must not reuse this spelling.
2. **Repeated `%m` grammar now or later?** Default: **later/never** — composer wrap in
   v1; revisit only if typed symmetry is still missed after real use (then: gem's spec —
   positional-only axis, header-scoped, user-typed text only, keywords stay scalar).
3. **Add key?** Default: **Ctrl+A**, configurable; verify Option-as-Meta is irrelevant
   (it is — Ctrl, not Alt) and test in tmux + the Mac terminal before settling hints.
4. **Duplicate handling?** Default: **launch error** for typed duplicates; composer Add
   dedupes as a hinted no-op.
5. **Mixed refs in a cluster?** Default: **error in v1**; explicit `%{...}` covers it.
6. **New expansion cap / confirm threshold?** Default: **none in v1**; count display +
   existing chooser + `max_slots` are the gates; add a ceiling only on evidence.
7. **Feature flag?** Default: **no** — new syntax, nothing deprecated, ship complete
   slices.
8. **`%wait` on a cluster?** A bare `%w` in the next segment waits only on the *last*
   slot today. Default: **document it** ("wait on each agent by name, or name the clan")
   in v1; a group-wait is out of scope.
9. **Naming for explicit project alternations too?** Default: **yes** —
   `_detect_project_axis` applies to both spellings.

## Sources and provenance

- **Task:** `^multiple-project-tags` in `~/bob/sase.md` (lines 123–130 at read time)
- **Consolidates:** `multi_project_tag_fanout__{cdx,cld,grk,mus,gem}.md` (five independent
  researchers) plus the lead's own verification pass against `sase` @ `c341e1a305` and the
  decisions/glossary memory
- **Governing decisions:** `decisions:rust-core-required`,
  `decisions:project-labels-never-keys`, `decisions:host-owned-completion`,
  `decisions:single-turn-agents`
- **Date:** 2026-12-13
- Peer reports (this directory): `multi_project_tag_fanout__cdx.md` (planner probes,
  language contract, launch-parity analysis), `__cld.md` (usage data, pre-existing bug
  table, placement constraint, teaching errors), `__grk.md` (header-cluster framing,
  `%m:%{...}` wrap, no-trigger add picker, figures: `figure_cluster.svg`,
  `figure_accept.svg`), `__mus.md` (one-target validation evidence map, ordering/test
  plan), `__gem.md` (native-axis architecture, chained anchoring, keybinding audit,
  naming/MRU/history touchpoints).
- Lead verification at `sase` @ `c341e1a305`: task text `~/bob/sase.md:123-130`;
  `canonicalize_project_aliases_in_prompt` call sites (`_processor_lexical.py`,
  `vcs_macro_mru.py`, `launch_guard.py`, `launch_projects.py`, …) confirming it runs
  outside launch submission; `vim_text_area.py:56` (`ctrl+a` = line start only);
  `git log 231792b322` ("feat!: reject legacy multi-model directives");
  `docs/reference/macros/directive-composition.md:257` (single-branch with/without
  split); `_macro_swarm_parsing.py:213` (`_strip_leading_vcs_ref`, single leading ref).
- Memory: `roster:decisions`, `glossary:project-tag` (+ related strands), `macros.md`,
  `obsidian.md`.
