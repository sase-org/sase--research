# Multiple Project Tags (`+bob +sase`) and Repeated `%m` Directives: Design & Critique

- **Task:** `^multiple-project-tags` (`~/bob/sase.md`)
- **Scope:** Prompt syntax, launch fan-out semantics, `sase-core` Rust backend, Prompt Composer TUI, and `sase_macro_lsp`
- **Governing Decisions:** `decisions:rust-core-required`, `decisions:project-labels-never-keys`
- **Date:** 2026-12-13

---

## 1. Executive Summary

**Verdict: Build it — with six deliberate guardrails that make it safer, cleaner, and far more ergonomic than raw `%{...}`.**

Supporting repeated project tags (`+bob +sase`) and repeated model directives (`%m:opus %m:sonnet`) as first-class fan-out shorthands is a **strong net win** over forcing `%{ +bob | +sase }` or `%{ %m:opus | %m:sonnet }`. While June 2026 (`ac8f5d70`) rightly retired `%m(opus, sonnet)` and repeated `%m` to unify fan-out semantics, two things have changed since then: `+project` tags and `=alias`/`==model` shortcuts now make targeting effortless, and real-world use has exposed a sharp ergonomic trap in `%{...}` — **deleting one project from `%{ +bob | +sase }` leaves `%{ +bob }`, which silently runs TWO agents (`+bob` and `#git:home`) instead of one**. Flat `+bob +sase` and `%m:opus %m:sonnet` are monotonic, shell-friendly (`sase run '+bob +sase ...'`), macro-composable (`#m_opus #m_codex`), and visually cleaner.

However, implementing this naively (e.g., fanning out *any* two `+tags` anywhere in a prompt, or rewriting `+bob +sase` into `%{...}` strings during tag expansion) creates dangerous failure modes — most notably silently spawning a second mutating agent on prose like `+sase compare with +bob`.

### Recommended Design in Brief

1. **Semantics (Header-Scoped Workspace Axis + Repeated `%m` Axis):**
   - Multiple workspace targets (`+project` tags and `#<wf>:<ref>` refs) fan out **only when grouped in the prompt's leading launch header**; stray resolved `+tags` in body prose remain a hard error with a helpful fix hint, and anchored typo detection propagates across chained header tags (`+bob +ssae` fails fast instead of drifting into prose).
   - Multiple positional `%m`/`%model` directives (`%m:opus %m:sonnet`) fan out symmetrically, keeping `%model(...)` strictly single-positional so launch-scoped alias overrides (`%model(opus, medium=@large)`) stay unambiguous.
   - Duplicate targets (`+sase +SASE`, `%m:opus %m:opus`) and conflicting mixes (`+sase %{ +bob | +core }`) fail fast.
   - Cartesian fan-out composes cleanly with `%{...}` and `%repeat`, and agent names gain smart `PROJECT_NAME` suffixes (`audit.bob`, `audit.bob.cld`) respecting `decisions:project-labels-never-keys`.
2. **Backend Architecture (`decisions:rust-core-required`):**
   - Implement Workspace and Model shorthand axes natively inside `sase_core::agent_launch::fanout` (rather than string-desugaring to `%{...}` during `expand_project_tags`). This preserves clean `submitted_prompt.md` / history round-tripping, keeps `humanize_project_refs_in_prompt` intact, supports macros expanding to `+tags`/`%m`, and deletes Python's duplicated `%model` scanner in `_directive_alt.py`.
3. **Prompt Composer & Visual Beauty:**
   - Keep **`Ctrl+F`** (and `Ctrl+L`) as the default **Replace** accept gesture for both `+project` and `=alias`/`==model` menus (preserving instant switching away from pre-filled `+current `).
   - Add **`Ctrl+A`** (**A = Add / Append**, with `Alt+F` documented as the closest trade-off and user-configurable alternative) as the symmetric **Accept & Add** gesture for both `+` and `=`/`==` menus, appending cleanly after the last header target.
   - Polish the visual experience with dim `✓` / `in prompt` badges on already-selected rows, contextual width-adapting panel subtitles (`[^F] replace  [^A] add`), live accent-colored multi-agent summaries in `PromptSubmitChoiceModal` (`Launch 4 agents — 2 projects × 2 models`), and LSP/syntax underlines for stray tags and anchored typos.

---

## 2. Critique of the Plan & Alternative Approaches

### 2.1 Historical Context: Revisiting June 2026 (`ac8f5d70`)

Six months ago (2026-06-23, commits `ac8f5d70` in `sase-core` and `231792b322` in `sase`), SASE explicitly removed both comma-separated `%m(opus, sonnet)` and repeated top-level `%m:opus %m:sonnet`, introducing `MultiModelUnsupported` so that `%{ %m:opus | %m:sonnet }` became the single canonical fan-out syntax. That cleanup had real motivations documented in `sdd/tales/202606/remove_model_directive_multi_arg.md`:

- Having two parallel fan-out engines (`plan_model_fanout` and `plan_alternative_fanout`) caused subtle interaction bugs and duplicated naming/Cartesian logic.
- `%model(...)` needed parentheses freed for launch-scoped alias overrides (`%model(opus, medium=@large)`).

What has changed since June 2026?

1. **Terse target syntax arrived (Sept 2026):** `+bob` replaced `#gh:gh_bbugyi200__bob`, and `=large` / `==opus` shortcuts made inserting `%m:...` single-keystroke fast. With `+bob` taking 4 characters, wrapping two targets in `%{ +bob | +sase }` doubles the character count with 9 characters of shell-hostile punctuation (`%{`, `|`, `}`).
2. **Segment-scoped auto-replace landed:** Both `sase_core::project_tag::accept` and `sase_core::editor::model_alias_shortcut` already understand segment-wide targets and know when the cursor is inside `%{...}`.
3. **Real pain points emerged with `%{...}` as the sole fan-out syntax:**
   - **The single-branch `%{...}` footgun (the strongest UX argument):** In SASE, a single-branch `%{ X }` is a **with/without split** (`X` vs empty string). If a user writes `%{ +bob | +sase } check tests` and then deletes `| +sase`, leaving `%{ +bob } check tests`, SASE does **not** run 1 agent on `bob` — it silently spawns **2 agents**: one on `+bob` and one on the fallback/home repo (`#git:home`)! Worse, deleting `| %m:sonnet` from `%{ %m:opus | %m:sonnet }` leaves `%{ %m:opus }`, silently launching an extra agent on the default model. Flat `+bob +sase` and `%m:opus %m:sonnet` are **strictly monotonic**: removing one token from 2 always yields 1 agent.
   - **CLI / shell / Telegram ergonomics:** Typing `sase run '+bob +sase %m:opus %m:codex check build'` or messaging `+bob +sase` on mobile Telegram is effortless compared to quoting braces and pipes.
   - **Macro composition broke in June 2026:** As noted in Phase 4 of the June 2026 removal plan, composing two macros that each set `%m:...` (e.g., `#m_opus #m_codex`) stopped working once repeated `%m` became an error. Restoring repeated `%m` fan-out restores natural macro composition.
   - **Visual noise in the composer:** Side-by-side accent-colored `+bob +sase` chips read immediately as target badges; `%{ +bob | +sase }` visually blends into generic prose alternation.

### 2.2 Evaluation of Implementation Approaches

There are three credible ways to implement this feature:

| Dimension | Approach A: Composer-only auto-wrap into `%{...}` | Approach B: String-rewrite in `expand_project_tags` (`+a +b` → `%{ #gh:a \| #gh:b }`) | **Approach C (Recommended): First-class shorthand axes in `sase_core::agent_launch::fanout`** |
|---|---|---|---|
| **Works in CLI, Telegram, `$EDITOR`, scripts** | No (TUI only) | Yes for `+tags`, still needs engine work for `%m` | **Yes — single engine everywhere** |
| **Avoids single-branch `%{ +bob }` deletion trap** | No (actively creates `%{...}` traps!) | Yes at input time | **Yes everywhere** |
| **Preserves `submitted_prompt.md`, history, `Ctrl+K` filter, & MRU** | Yes (prompt *is* `%{...}`) | **No** — mutates stored prompt into synthetic `%{...}`; breaks `humanize_project_refs_in_prompt`, `effective_vcs_workflow_tag`, and completion root | **Yes** — prompt stays verbatim `+bob +sase` / `%m:a %m:b` until slot fan-out |
| **Handles macros expanding to `+tags` or `%m`** | No | Fragile (only if run after macro expansion *and* before alt split) | **Yes** — fan-out runs after macro & tag expansion |
| **Unifies `%m`, `+project`, and `%{...}` in one Cartesian pass** | Yes (everything is `%{...}`) | Only partially; `%m` still needs a separate path | **Yes** — all three produce `AlternativeAxis` structs fed to one `cartesian_product` |
| **Zero accidental correlation with named `%{ a=... }` branches** | N/A | Must guard against synthetic branch-name collisions | **Guaranteed** — shorthand axes have distinct internal axis kinds |
| **Rust Core boundary (`decisions:rust-core-required`)** | Mostly Python UI glue | Splits parsing across tag expander & alt engine | **Clean single source of truth in `sase_core`** |

#### Why Approach A Fails
Auto-wrapping into `%{ +bob | +sase }` in the TUI composer might look tempting as a zero-backend shortcut, but it fails on every non-TUI ingress (CLI, Telegram, `$EDITOR`, macros) and actively steers users into the single-branch `%{ +bob }` deletion footgun whenever they edit a prompt before submitting or re-running from history.

#### Why Approach B Is a Trap
Rewriting `+bob +sase` into `%{ #gh:gh_bbugyi200__bob | #gh:gh_bbugyi200__sase }` inside `expand_project_tags` seems clever at first glance, because `plan_alternative_fanout` would pick it up "for free." In practice it leaks abstraction boundaries in four places:
1. **Prompt storage & display corruption:** `expand_project_tags` runs early in launch and replay paths; injecting synthetic `%{...}` delimiters corrupts `submitted_prompt.md`, prompt history, and `humanize_project_refs_in_prompt`.
2. **Symmetric `%m` still needs Rust fan-out work anyway:** Repeated `%m:opus %m:sonnet` cannot be handled in `expand_project_tags`, and `sase_core::agent_launch::fanout` currently rejects repeated `%m` with `MultiModelUnsupported`.
3. **Nested/macro expansion mismatch:** A macro expanding to `+bob +sase` or `#gh:bob #gh:sase` (already expanded VCS refs) wouldn't benefit unless the fan-out engine understands multiple workspace refs natively.
4. **Syntax/whitespace fragility:** String-splicing synthetic `%{ ... | ... }` around directives and newlines introduces fragile formatting edge cases (lone lines, trailing whitespace, mid-header `%directives`), whereas `fanout.rs` already solves token removal cleanly using `EMPTY_ALT_SENTINEL` and `lone_line_region`.

#### Why Approach C Wins
Inside `crates/sase_core/src/agent_launch/fanout.rs`, `plan_alternative_fanout` *already* lowers all `%{...}` directives into a uniform `Vec<AlternativeAxis>` sorted by byte offset and computes their Cartesian product in one pass. Lowering leading-header workspace targets (when count ≥ 2) and repeated standalone `%m` directives (when count ≥ 2) into the **exact same `AlternativeAxis` pipeline** preserves June 2026's architectural win ("one unified Cartesian fan-out engine, no duplicated parallel launchers") while delivering the flat, monotonic syntax users actually want.

### 2.3 Honest Critique: Where the Original Plan Needs Guardrails

The task notes in `~/bob/sase.md` are directionally spot-on, but left unrefined they hide four sharp edges:

1. **The Mid-Prose `+bob` Mutation Hazard:** Today, `scan_project_tags` matches `+tag` anywhere outside literal zones, and `validate_project_tags_with_catalog` rejects prompts with >1 resolved tag anywhere. If we simply turned >1 resolved tag anywhere into a fan-out, then typing:
   > `+sase compare the config parser against +bob and suggest fixes`
   would **silently spawn two agents** (including one checked out into `bob` with write access!) and turn the prompt text into `"compare the config parser against  and suggest fixes"`!
2. **Silent Typo Drift (`+bob +ssae`):** Today, `is_anchored` in `project_tag/scan.rs` only skips leading whitespace and `%directive` tokens. For `+bob +ssae fix bug`, `+bob` is anchored, so `+ssae` is **not** anchored — meaning today's validator treats `+ssae` as ordinary prose! With multi-project tags, users will routinely type `+bob +ssae` expecting both tags to be validated; silently launching only 1 agent on `bob` with literal `"+ssae"` in the prompt would be a major reliability bug.
3. **`%m(...)` Parenthesis Ambiguity:** Reintroducing `%m(opus, sonnet)` would directly collide with launch-scoped model alias overrides (`%model(opus, medium=@large)`), re-creating the exact parsing ambiguity June 2026 eliminated.
4. **Generic `.1`/`.2` Naming on Multi-Project Fan-Outs:** Today, `_directive_alt_naming.py` auto-names model fan-outs (`audit.cld`, `audit.cdx`), but `%{ +bob | +sase } %i:audit` falls back to opaque `audit.1`, `audit.2`. When multi-project prompts become first-class, opaque numeric suffixes make the Agents tab and clan cards much harder to scan.

Every one of these four issues has a clean, principled fix, summarized next.

---

## 3. Justified Requirement Adjustments

The table below explicitly calls out every adjustment recommended beyond (or tightening) the original `^multiple-project-tags` notes:

| # | Original Requirement / Implication | Proposed Adjustment | Why It Is Justified |
|---|---|---|---|
| **1** | Multiple `+project` tags anywhere in prompt fan out like `%{ +bob \| +sase }` | **Scope multi-project fan-out strictly to the leading launch header**, and propagate `is_anchored` across chained header targets. Reject stray resolved `+tags` in body prose when another target exists. | Prevents catastrophic silent fan-out on prose like `+sase compare with +bob`, and guarantees `+bob +ssae` fails fast with a typo suggestion (`Did you mean +sase?`) instead of silently dropping the second project. |
| **2** | Unspecified behavior for duplicates and mixed `%{...}` syntax | **Fail fast** on duplicate workspace targets (`+sase +SASE`, `+sase #gh:sase`), duplicate normalized `%m` directives (`%m:opus %m:opus`), and mixing top-level target(s) with `%{...}` target(s) on the same axis (`+sase %{ +bob \| +core }`). | Duplicates are almost always editing accidents (explicit repetition already has `%repeat:N`); mixed top-level + `%{...}` has no intuitive meaning and would create broken multi-workspace or conflicting-model slots. |
| **3** | "Add equivalent support for the `%m` directive!" (syntax unspecified) | **Support repeated standalone `%m:a %m:b` (and `%model(a, ...)`), NOT `%m(a, b)` or `%m:a,b`.** Also allow a shared override-only `%m(medium=@large)` alongside `%m:opus %m:sonnet`. | Mirrors `+bob +sase` symmetrically, matches `=alias`/`==model` expansion, avoids breaking `%model(opus, medium=@large)` alias overrides, and eliminates Python's fragile `_has_model_keyword_args` workaround. |
| **4** | Focuses on `+project` tags | **Treat `+project` tags and `#<wf>:<ref>` Patch/VCS refs uniformly** in the leading launch header (e.g. `+sase #gh:my_pr`, `#gh:bob #gh:sase`). | `+project` expands in place to `#<wf>:<key>`, and the `+` completion menu already surfaces `[PR]` Patch rows alongside projects. Handling both uniformly keeps the model simple and makes `[PR]` rows appendable too. |
| **5** | Unspecified agent naming for multi-project fan-outs | **Auto-derive fan-out suffixes from `PROJECT_NAME`** (e.g., `audit.bob`, `audit.sase`, `audit.bob.cld`), strictly obeying `decisions:project-labels-never-keys`. | Makes multi-project launches instantly scannable in the TUI Agents tab, clan cards, and notifications, matching the existing model-axis naming experience (`.cld`, `.cdx`, `.gem`). |
| **6** | Mentions new keymap for expanding projects without replacing | **Apply the new `Ctrl+A` (Accept & Add) keymap symmetrically to BOTH `+project` AND `=alias` / `==model` completion menus.** | Without symmetry, users can build `+bob +sase` with `Ctrl+A` but immediately hit a wall when typing `=large` then `=medium` (since `model_alias_shortcut.rs` currently auto-replaces `%m:` directives too!). |

---

## 4. Language & Semantics Specification

### 4.1 Leading Launch Header & Workspace Target Grammar

Define a **launch header** at the start of a prompt (or `---` segment) as the longest prefix consisting exclusively of:
- Whitespace (spaces, tabs, and blank/line breaks),
- Top-level `%directive` tokens (`%m:opus`, `%i:audit`, `%r:2`, `%plan`, `%dispatch:apollo`, etc. — excluding `%{...}`),
- Workspace target tokens:
  - Resolved `+project` tags (and anchored unresolved `+typo` tokens for typo checking),
  - Direct VCS/Patch workflow refs `#<workflow>:<ref>` (where `<workflow>` is a known VCS workflow from the active catalog, e.g., `gh`, `git`, `hg`, or plugin-provided workflows).

Anything after the first non-header token (prose, a non-VCS `#macro`, a `%{...}` alternation, a code fence, or a quoted string) is the **prompt body**.

#### Exact Scoping Rules

| Prompt Pattern | Result | Rationale |
|---|---|---|
| `+bob +sase run tests` | **Fan-out (2 slots):** `#gh:<bob> run tests`, `#gh:<sase> run tests` | Canonical multi-project header. |
| `%i:audit +bob +sase\n%m:opus\ncheck docs` | **Fan-out (2 slots):** Directives and targets may interleave across lines in the header | Matches existing directive-first habits (`%i:... +sase`). |
| `+sase #gh:feat_branch review diff` | **Fan-out (2 slots):** `#gh:<sase> review diff`, `#gh:feat_branch review diff` | Unified workspace target axis (projects + Patches). |
| `+bob +ssae run tests` | **Error:** `Unknown project tag +ssae. Did you mean +sase?` | Chained `is_anchored` propagation catches typos immediately. |
| `+sase +SASE run tests` | **Error:** `Duplicate workspace target '+sase'; use %repeat:2 to run twice.` | Case-insensitive canonical project/ref dedup check. |
| `+sase %{ +bob \| +core } run tests` | **Error:** `Cannot combine top-level workspace target '+sase' with workspace targets inside %{...}.` | Prevents ambiguous 2-workspace slots. |
| `Check +sase config` *(lone resolved tag in body, no header targets)* | **Single agent on `sase`** *(backward compatible)* | Preserves existing single-tag mid-prompt support (`project_tag/resolve.rs`). |
| `+sase compare against +bob` *(header target + stray resolved tag in body)* | **Error:** `Found '+bob' in prompt body alongside header target '+sase'. Move '+bob' to the start to fan out, or wrap in backticks (\`+bob\`) for literal text.` | Eliminates silent multi-agent mutation on prose mentions. |
| `Compare +sase against +bob` *(2 resolved tags in body, neither in header)* | **Error:** Same clear guidance (move to leading header to fan out, or backtick literal mentions) | Zero silent mutation on accidental prose tags. |
| ``+sase compare against `+bob` `` | **Single agent on `sase`** | Backticks (literal zone) always suppress tag recognition. |
| `%{ +bob \| +sase } compare` | **Fan-out (2 slots)** | Existing explicit alternation continues to work identically. |
| `Check %{ +bob \| +sase } config` | **Fan-out (2 slots)** | Explicit `%{...}` still works mid-prompt when intended. |

**Whitespace hygiene during slot expansion:** When a header has `+bob +sase run tests`, slot 0 keeps `+bob` (expanded to `#gh:<bob>`) and replaces `+sase` with `EMPTY_ALT_SENTINEL`; slot 1 replaces `+bob` with `EMPTY_ALT_SENTINEL` and keeps `#gh:<sase>`. `fanout.rs`'s existing sentinel cleanup (`collapse_empty_alt_sentinels` + `lone_line_region`) automatically collapses extra spaces and empty lines so both slots produce clean `#gh:<bob> run tests` and `#gh:<sase> run tests` without stray double spaces or orphan blank lines.

### 4.2 Repeated `%m` / `%model` Directive Semantics

Unlike `+project` tags (which look like natural text tokens such as `+bob` in prose), `%m:` and `%model:` have explicit directive syntax (`%m:...`) and are already scanned anywhere in a prompt outside literal/disabled zones. Therefore:

1. **Positional `%m` fan-out:** Two or more top-level `%m`/`%model` directives that carry a **positional model value** (e.g., `%m:opus %m:sonnet`, `%m:@large %m:@small`, `%m:opus@low %m:opus@high`, or `%m(opus, medium=@large) %m(sonnet)`) form a **Model Shorthand Axis** in document order.
   - Each slot keeps **only its own `%m` directive span verbatim** and deletes the other positional `%m` directive spans (using `EMPTY_ALT_SENTINEL` so lone lines vanish cleanly).
   - Because each slot keeps its own full directive verbatim, **effort suffixes** (`@low`, `@high`), **model aliases** (`@large`), and **per-branch alias overrides** (`%m(opus, medium=@large) %m(sonnet, small=@xsmall)`) all work automatically with zero special-casing!
2. **Shared override-only `%m(alias=val)` directives:** A `%model(...)` directive with **no positional argument** (only keyword alias overrides, e.g., `%m(medium=@large)`) is **not** a fan-out branch — it applies to every slot.
   - Example: `%m(medium=@large) %m:opus %m:sonnet` → 2 slots (`opus` and `sonnet`), each inheriting `medium=@large`.
   - `_directive_collect_main.py` merges non-conflicting keyword overrides from an override-only `%m(...)` with the slot's positional `%m(...)` (with an explicit error if the same alias key is overridden twice with conflicting values).
3. **Duplicate detection:** Two top-level positional `%m` directives with identical normalized `(model, effort)` and identical keyword overrides fail fast with:
   > `Duplicate model directive '%m:opus'. Use %repeat:2 to run the same model twice.`
   Distinct efforts (`%m:opus@low %m:opus@high`) are **not** duplicates and fan out cleanly (2 slots).
4. **No mixing with `%{...}` models:** Top-level positional `%m:opus` combined with `%m:sonnet` inside `%{...}` fails fast with a clear conflict error. (A top-level override-only `%m(medium=@large)` *is* allowed alongside `%{ %m:opus | %m:sonnet }`!)
5. **Keep `%m(opus, sonnet)` rejected, with upgraded guidance:** If someone writes `%m(opus, sonnet)` or `%m:opus,sonnet`, keep rejecting multi-positional args and update the error hint to:
   > `Multiple models in one %model(...) directive are not supported. Repeat directives instead (%m:opus %m:sonnet) or use %{%m:opus | %m:sonnet}.`

### 4.3 Composition Matrix

All fan-out axes lower into the single ordered `Vec<AlternativeAxis>` inside `sase_core::agent_launch::fanout`, so composition is uniform and predictable:

| Feature Combination | Example | Resulting Slots & Order |
|---|---|---|
| **Projects × Models** | `+bob +sase %m:opus %m:codex audit` | 4 slots in left-to-right axis order: `(bob, opus)`, `(bob, codex)`, `(sase, opus)`, `(sase, codex)` |
| **Models × Projects** | `%m:opus %m:codex +bob +sase audit` | 4 slots in left-to-right axis order: `(opus, bob)`, `(opus, sase)`, `(codex, bob)`, `(codex, sase)` |
| **Projects × `%{...}` prose** | `+bob +sase check %{ lint \| tests }` | 4 slots: `(bob, lint)`, `(bob, tests)`, `(sase, lint)`, `(sase, tests)` |
| **Projects × Models × `%{...}`** | `+bob +sase %m:opus %m:sonnet %{ fix \| audit }` | 8 slots (full Cartesian product) |
| **Projects × `%repeat:N`** | `+bob +sase %r:2 run suite` | 4 slots: `bob.1`, `bob.2`, `sase.1`, `sase.2` (matches existing `%r` × `%{...}` semantics) |
| **Multi-prompt (`---`)** | `+bob +sase step 1\n---\n+core step 2` | Segment 1 fans out to 2 slots (`bob`, `sase`); Segment 2 runs 1 slot (`core`). Requires extending `plan_typed_launch_units` / multi-prompt expansion so per-segment shorthand fan-outs work seamlessly. |
| **Named `%i` + `%wait` / `%clan`** | `%i:audit +bob +sase %m:opus %m:codex` | Auto-named clan members (`audit.bob.cld`, `audit.bob.cdx`, `audit.sase.cld`, `audit.sase.cdx`); `%wait:audit` waits on the clan as already supported by `fanout` |
| **Macros (`#foo`)** | `#my_models +bob +sase` where `#my_models` expands to `%m:opus %m:codex` | Macro expansion runs before `plan_agent_launch_fanout` (and project tags introduced by macros are validated/expanded), so macro-emitted `%m` and `+tags` fan out identically |
| **Macro Swarms (`#swarm`)** | `+bob +sase #research_swarm topic` | **Important edge case:** `_strip_leading_vcs_ref` in `src/sase/agent/_macro_swarm_parsing.py` currently strips only *one* leading VCS ref. Fanning out the Workspace Axis *before* swarm expansion (or fanning out the swarm wrapper per workspace target) yields one clean swarm per project instead of breaking on the second ref. |
| **Typed procs (`%proc` / `%if::`)** | `+bob +sase %proc("just check")` | Fanning out per-segment inside `plan_typed_launch_units` runs `just check` cleanly in both `bob` and `sase` workspaces. |
| **Remote `%dispatch`** | `%dispatch:apollo +bob +sase audit` | `%dispatch` forwards the raw prompt verbatim (`dispatch/launch_preview.py`), so fan-out executes natively on the target host with zero extra dispatch protocol work. |

### 4.4 Agent Naming & Fan-Out Suffixes (`decisions:project-labels-never-keys`)

Today, `src/sase/macro/_directive_alt_naming.py` inspects the planned slots via `_detect_model_axis` to turn `%i:audit %{ %m:opus | %m:codex }` into `audit.cld` and `audit.cdx`. For projects, `%{ +bob | +sase } %i:audit` currently falls back to `audit.1` and `audit.2`.

Add a sibling `_detect_project_axis` (both for shorthand `+bob +sase` AND for explicit `%{ +bob | +sase }`!):

1. **Label source:** Derive the suffix from the project's human-readable `PROJECT_NAME` (from `list_project_tag_targets()` / `project_aliases`), **never** the filesystem directory key (`gh_bbugyi200__sase` is forbidden by `decisions:project-labels-never-keys`). For direct `#<wf>:<patch>` refs that aren't a project, use the patch name segment after `:`.
2. **Sanitization:** Pass through `_safe_fanout_suffix` (lowercase, replace non-alphanumeric runs with `_`, strip `--` so session/clan naming invariants remain intact).
3. **Precedence & Composition:**
   - Explicit named `%{ primary=+bob | secondary=+sase }` branches always win (`audit.primary`, `audit.secondary`).
   - Unnamed/shorthand project axis produces `audit.bob`, `audit.sase`.
   - Combined project + model axes join suffixes in axis order:
     - `+bob +sase %m:opus %m:codex %i:audit` → `audit.bob.cld`, `audit.bob.cdx`, `audit.sase.cld`, `audit.sase.cdx`
   - If two distinct targets normalize to the same suffix (collision), gracefully fall back to numeric IDs (`audit.1`, `audit.2`) for that axis — matching `_detect_model_axis`'s collision rule.

---

## 5. Prompt Composer & Visual Beauty Design

This feature lives or dies on Prompt Composer muscle memory. Here is how to make it **intuitive on day one, impossible to break by accident, and genuinely joyful to look at**.

### 5.1 Retaining Default Auto-Replace (`Ctrl+F` / `Ctrl+L`)

Keeping **`Ctrl+F`** (and `Ctrl+L`) as **Replace** by default is essential and non-negotiable:
- Opening the Prompt Composer from any project tab pre-fills `+current ` at the start of the prompt.
- Bryan's single most common project-switching gesture is typing `+sa<ctrl+f>` immediately after `+bob ` to switch the target to `+sase `.
- Both `sase_core::project_tag::accept` and `sase_core::editor::model_alias_shortcut` already implement segment-wide Replace cleanly (and already collapse *multiple* existing targets back to one on Replace, which also makes `Ctrl+F` a fast "reset back to a single project/model" escape hatch!).

### 5.2 Choosing the "Accept & Add (Without Replacing)" Keymap

We audited every active keybinding in `src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py`, `vim_text_area.py`, `_file_completion_accept.py`, `_file_completion_tab.py`, `_vcs_mru_cycling.py`, and `src/sase/default_config.yml`. When the completion menu is open:
- `Ctrl+F` / `Ctrl+L`: accept (replace)
- `Ctrl+N` / `Ctrl+P` / `Down` / `Up`: move highlight
- `Tab`: accept / drill into directory / next parameter
- `Ctrl+D`: drill into directory / open file action
- `Ctrl+T`: cycle VCS MRU / toggle completion filter
- `Escape`: dismiss menu
- `Enter`: newline / submit (not completion accept)

Here is the honest trade-off analysis for the new **Accept & Add** keymap:

| Candidate | Terminal / SSH / macOS Reliability | Mnemonic & Discoverability | Conflicts When Menu Is Open | Verdict |
|---|---|---|---|---|
| **`Ctrl+A`** | **100%** (standard ASCII `0x01`, works identically across tmux, SSH, Ghostty, iTerm2, kitty, Alacritty) | **Best possible: `A` = Add / Append** (`[^F] replace  [^A] add`) | Shadows readline move-to-line-start *only while the completion popup is open* — almost never desired mid-filter, and `Escape` dismisses if needed. Consistent with every other popup hint in SASE (`[^F]`, `[^L]`, `[^D]`, `[^T]` — none use `Alt+`). | **Recommended Default** |
| **`Alt+F`** | ~85% (requires Option-as-Meta on macOS terminals; can lag on raw ESC-prefixed SSH links) | Pairs with `Ctrl+F` (mirrors ghost-text word-accept `Alt+F`), weaker standalone mnemonic | Zero readline conflicts | **Strong Runner-Up** (expose as configurable keymap so `Alt+F` users can switch in 1 line) |
| **`Tab`** | 100% | Low — `Tab` already means "accept / drill" across file, macro, and directive menus; overloading it to mean "append" on `+`/`=` only would break cross-menu muscle memory | Breaks existing `Tab` accept expectations | Rejected |
| **`Ctrl+Shift+F`** | **Poor** (requires Kitty keyboard protocol / CSI-u; silently sends plain `Ctrl+F` in standard terminals and default tmux) | Good (`Shift` = modifier of `Ctrl+F`) | Silently collapses to `Ctrl+F` on many terminals! | **Hard Reject** |
| **`Ctrl+Space` / `Ctrl+G`** | `Ctrl+Space` often hijacked by OS input switcher or tmux prefix; `Ctrl+G` is Vim/Emacs cancel | Weak mnemonic | High external conflict risk | Rejected |

**Recommendation:** Bind **`Ctrl+A`** as the default **Accept & Add** key in the completion menu (configured via `ace.keymaps` / `src/sase/default_config.yml` so it is documented, discoverable, and trivially rebindable to `alt+f` if Bryan ever prefers `Alt+F`!).

Crucially, **`Ctrl+A` should work identically on three completion kinds**:
1. `vcs_project` (`+` menu — projects AND `[PR]` rows)
2. `model_alias` (`=` menu — `@large`, `@medium`, etc.)
3. `model_explicit` (`==` menu — `opus`, `sonnet`, `codex`, etc.)

On completion kinds where "Add without replacing" has no distinct meaning (file paths, macros, non-model directives), `Ctrl+A` either falls through cleanly or performs normal accept (never dead-ending with an error).

### 5.3 Completion Edit Routing (Replace vs. Append)

Both `sase_core::project_tag::accept` and `sase_core::editor::model_alias_shortcut` should accept a shared `SelectionMode` enum (`Replace` | `Append`) and follow one unified routing rule:

```mermaid
---
title: "How do Ctrl+F and Ctrl+A route completion edits?"
accTitle: "Completion accept routing for project tags and model shortcuts"
accDescr: "Inside alternations edits stay token-local; outside alternations Ctrl+F replaces existing targets while proposed Ctrl+A appends after the last header target or skips duplicates."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 200
---
flowchart TD
  Q_ALT{{"`**In %{...}?**`"}}
  LOCAL["`**Token-Local**<br/>Expand at cursor`"]
  Q_HAS{{"`**Has target?**`"}}
  FIRST["`**Insert First**<br/>Header or cursor`"]
  Q_KEY{{"`**Accept key?**`"}}
  REPL["`**Replace All**<br/>Default: swap first`"]
  Q_DUP{{"`**Already set?**`"}}
  NOOP["`**Drop Trigger**<br/>Hint: already set`"]
  APPEND["`**Append Target**<br/>Proposed: after last`"]

  Q_ALT -->|Yes| LOCAL
  Q_ALT -->|No| Q_HAS
  Q_HAS -->|No| FIRST
  Q_HAS -->|Yes| Q_KEY
  Q_KEY ==>|"Ctrl+F"| REPL
  Q_KEY -.->|"Ctrl+A"| Q_DUP
  Q_DUP -->|Yes| NOOP
  Q_DUP -.->|No| APPEND

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3

  class Q_ALT,Q_HAS,Q_KEY,Q_DUP decision
  class LOCAL,FIRST,REPL focus
  class NOOP,APPEND outcome
  class APPEND proposed
```

*Figure 1: Unified edit routing for `+project` and `=alias`/`==model` completions. Solid heavy arrow (`Ctrl+F`) preserves existing auto-replace behavior; dashed arrows (`Ctrl+A`) show the proposed non-destructive append path.*

#### Exact Placement Details for `SelectionMode::Append`

1. **Project tags (`+` menu):**
   - Delete the typed `+query` trigger wherever the cursor is (even mid-prompt or at the very end of the prompt!).
   - Insert `+<name> ` (or `#<workflow>:<patch> `) immediately **after the last existing workspace target in the segment's leading launch header**, separated by a single space.
   - Example: `+bob fix the parser +sa<ctrl+a>` → `+bob +sase fix the parser ` (cursor moves to right after `+sase `, or back to the trigger deletion site if the trigger wasn't adjacent to the header — wait: moving cursor right after `+sase ` lets you chain `+co<ctrl+a>` immediately to add a third project, matching `Ctrl+F`'s existing cursor-after-insertion rule!).
   - **Duplicate guard:** If `+sase` (or its equivalent `#gh:<sase_key>`) is *already* targeted in the segment's header, `Apply` deletes the trigger without duplicating the tag and sets `already_present: true` on the wire response so the composer shows a quiet status hint (`+sase already targeted`).
2. **Model shortcuts (`=` / `==` menus):**
   - Delete the typed `=query` / `==query` trigger.
   - Insert `%m:<value> ` immediately **after the last existing standalone positional `%m` directive in the segment**.
   - Example: `%m:opus +sase audit =med<ctrl+a>` → `%m:opus %m:@medium +sase audit `.
   - **Duplicate guard:** If the exact normalized model/alias is already present as a standalone positional `%m` directive in the segment, delete the trigger and set `already_present: true` (`%m:@medium already targeted`).
3. **Inside `%{...}`:** Both `Ctrl+F` and `Ctrl+A` behave identically as token-local expansions, never disturbing sibling branches or header targets.
4. **No existing target:** Both `Ctrl+F` and `Ctrl+A` perform the normal first-target insert (header slot for `+project`, in-place for `=alias`/`==model`).

### 5.4 Visual Beauty & Polish

"Intuitive, reliable, and (last but not least) beautiful" comes from five cohesive, low-noise details working together:

1. **Contextual Panel Subtitle (Zero Clutter When Single-Target):**
   - In `_prompt_input_bar_completion_panel_labels_subtitles.py`, only advertise `[^A] add` when the active segment **already has a target** (outside `%{...}`):
     - Empty segment (no `+project` yet): keep the clean default subtitle.
     - Segment already has `+bob`: show **`[^F] replace  [^A] add`** (degrading cleanly on narrow terminals via the existing width ladder to `^F swap · ^A add`).
     - Segment already has `%m:opus` and `=`/`==` menu is open: show **`[^F] replace → %m:@medium  [^A] add`** (width ladder: `^F swap  ^A add`).
   - Users discover `Ctrl+A` *at the exact moment they need it*, without cluttering first-target selection.
2. **Dim `✓` / `in prompt` Row Badges in the Completion Menu:**
   - In `_prompt_input_bar_completion_rows_vcs.py` and the model completion row renderer, check the active segment's current targets (already computed for subtitle context).
   - Render a subtle muted **`✓`** badge (or `in prompt` tag in the right-hand detail column) on any project, `[PR]`, or model already active in the current segment.
   - When adding a 2nd or 3rd project/model, your eye instantly sees what's already selected — and why pressing `Ctrl+A` on a `✓` row is a clean no-op.
3. **Accent-Colored Target Chips + Instant Error/Typo Underlines:**
   - `macro_syntax.py` already highlights every resolved `+project` tag with its project accent color, so `+bob +sase +core` naturally reads as a crisp row of color-coded chips at the top of the prompt!
   - Propagating `is_anchored` in `sase_core::project_tag::scan` immediately gives `+bob +ssae` the existing warning underline as you type.
   - Add a distinct highlight / diagnostic style for **stray resolved `+tags` in body prose** (when another target exists) and **duplicate header targets**, so users see the rule visually *before* hitting submit.
4. **Live Fan-Out Preview in `PromptSubmitChoiceModal`:**
   - Today, `PromptSubmitChoiceModal` (`src/sase/ace/tui/modals/prompt_submit_choice_modal.py`) displays static copy (`Start one agent for this prompt`) regardless of whether the prompt fans out into 1 or 6 agents!
   - Enhance the primary row to compute a lightweight fan-out summary (via `sase_core` fan-out preview):
     - Single agent: `Launch agent` — `+sase`
     - Multi-project: `Launch 2 agents` — `+bob`, `+sase` (rendered with each project's accent color!)
     - Projects × Models: `Launch 4 agents` — `2 projects × 2 models (+bob, +sase × opus, codex)`
   - This transforms submit confirmation from blind trust into an instant, reassuring visual check — catching accidental fan-outs before a single agent spawns.
5. **Graceful `Ctrl+P` / `Ctrl+N` MRU Cycling (`_vcs_mru_cycling.py`) & LSP Parity:**
   - Currently `_vcs_mru_cycling.py` replaces only the *first* VCS ref in a prompt, so cycling to the empty stop on `+bob +sase` would leave `+sase` orphaned. Update MRU cycling to treat the entire header target cluster as the active target when cycling (or drop to the single cycled target cleanly).
   - In `sase_macro_lsp` (`crates/sase_macro_lsp/src/project_tags.rs` and `lsp_convert.rs`):
     - Keep standard LSP completion items as `SelectionMode::Replace` (matching `Ctrl+F`),
     - Add diagnostics for stray body `+tags`, duplicate targets, and conflicting top-level + `%{...}` axes,
     - Expose `SelectionMode::Append` in the core API and optionally offer an LSP code action (`Convert to %{ +bob | +sase }` or `Add +sase to targets`) so `sase-nvim` users get first-class ergonomics too.

---

## 6. Implementation Architecture & Codebase Impact

Following `decisions:rust-core-required`, all parsing, validation, fan-out planning, and completion-edit math lives in `sase-core`, while `sase` provides thin adapters, naming, launch orchestration, and TUI presentation.

### 6.1 `sase-core` Changes (Rust Backend & Bindings)

| File (`sase-core`) | Responsibility & Concrete Changes |
|---|---|
| `crates/sase_core/src/project_tag/scan.rs` | Extend `is_anchored` so a `+tag` preceded only by whitespace, `%directives`, resolved/anchored `+tags`, or `#<wf>:<ref>` refs is anchored (propagating typo detection across `+bob +ssae`). Add a shared `scan_leading_header_targets(text, workflow_names, targets)` helper identifying header vs body workspace spans. |
| `crates/sase_core/src/project_tag/resolve.rs` | Update `validate_project_tags_with_catalog` (and introduce a header-aware launch validator): allow ≥2 distinct targets in the leading header; reject duplicate canonical targets; reject stray body resolved tags when >1 target exists; reject mixing header target(s) with workspace targets inside `%{...}`. |
| `crates/sase_core/src/project_tag/expand.rs` | Keep `expand_project_tags` strictly pure in-place (`+bob +sase` → `#gh:k1 #gh:k2`) with zero synthetic `%{...}` injection. |
| `crates/sase_core/src/project_tag/accept.rs` | Add `SelectionMode { Replace, Append }` parameter to `project_tag_selection_edits` / `apply_project_tag_selection` (defaulting to `Replace` for backward compatibility). Implement header-tail insertion and `already_present: bool` on `ProjectTagApplyWire`. |
| `crates/sase_core/src/editor/model_alias_shortcut.rs` | Add `SelectionMode { Replace, Append }` to `plan_model_shortcut_edit` / `plan_model_alias_shortcut_edit`. In `Append` mode, insert `%m:<val> ` after the last standalone positional `%m` directive in the segment; return `already_present: bool` on duplicate. |
| `crates/sase_core/src/agent_launch/directive_scan.rs` | Parse `%model(...)` using `parse_directive_args_with_names` so positional model values are cleanly distinguished from keyword alias overrides (`alias=value`). This eliminates the current limitation where Rust cannot distinguish `%model(opus, medium=@large)` from `%model(opus, sonnet)`. |
| `crates/sase_core/src/agent_launch/fanout.rs` & `plan_resolution.rs` | Add optional `workflow_names: Option<&[String]>` (fixing `plan_resolution.rs`'s hardcoded `gh\|git` regex so plugin VCS workflows work). Build `WorkspaceAxis` (from ≥2 header workspace refs) and `ModelAxis` (from ≥2 top-level positional `%m` directives) alongside `AlternativeAxis` from `%{...}`, validate duplicates & `%{...}` conflicts, sort all axes by start offset, and feed into the single existing `cartesian_product` + `EMPTY_ALT_SENTINEL` pipeline. Keep `%m(a, b)` rejected with updated hint. |
| `crates/sase_core/src/agent_launch/typed_units.rs` | Ensure per-segment shorthand fan-outs expand cleanly when `plan_typed_launch_units` runs on multi-prompt or `%proc` prompts. |
| `crates/sase_core/src/editor/diagnostics.rs` & `crates/sase_macro_lsp/` | Surface diagnostics for stray body `+tags`, duplicate targets, anchored typos after chained tags, and conflicting top-level + `%{...}` mixes. |
| PyO3 bindings (`crates/sase_core_py/`) | Expose `mode: Option<&str>` (`"replace"` / `"append"`) on project-tag and model-shortcut accept bindings, `workflow_names` on fan-out planning, and a fast `preview_launch_fanout_summary` helper for the submit modal. |

*Reminder:* After landing the `sase-core` commit, bump `sase-core-revision.txt` in `sase` past that commit (`docs/rust_backend.md`).

### 6.2 `sase` Changes (Python Pipeline & TUI)

| File (`sase`) | Responsibility & Concrete Changes |
|---|---|
| `src/sase/macro/_directive_alt.py` | Delete the duplicated Python `%model` scanning workaround (`_has_model_keyword_args` / manual scan loop) now that `sase_core` parses `%model(...)` kwargs natively. Pass active `workflow_names` into the Rust fan-out planner. |
| `src/sase/macro/_directive_collect_main.py` | Support merging non-conflicting keyword alias overrides from an override-only `%m(medium=@large)` with the slot's positional `%m:opus` (erroring cleanly on conflicting override keys). |
| `src/sase/macro/_directive_alt_naming.py` | Add `_detect_project_axis` deriving suffixes from `PROJECT_NAME` (`decisions:project-labels-never-keys`), composing cleanly with `_detect_model_axis` (`audit.bob.cld`) and respecting explicit named `%{...}` branches. |
| `src/sase/project_tags/tags.py` | Ensure macro-introduced `+tags` are validated/expanded after `process_macro_references` before fan-out planning. |
| `src/sase/agent/repeat_launcher.py` | Relax `_validate_repeat_prompt_directives` so multiple top-level positional `%m` directives are permitted prior to repeat + fan-out expansion (preventing false errors on `%r:3 %m:opus %m:sonnet`). |
| `src/sase/agent/_macro_swarm_parsing.py` & `macro_swarm.py` | Handle multi-target headers paired with `#swarm` (currently `_strip_leading_vcs_ref` strips only 1 ref) by fanning out workspace targets before swarm expansion so each project runs its own swarm cleanly. |
| `src/sase/agent/direct_typed_launch.py` & `launch_request_planning.py` | Support per-segment workspace/model shorthand fan-out on `---` multi-prompt and `%proc` launches. |
| `src/sase/main/query_handler/_launch.py` & `src/sase/ace/tui/actions/agent_workflow/_launch_submit_helpers.py` | Record **all** launched header projects into MRU usage (`_record_launched_vcs_macro_usage`, `record_submit_time_vcs_replay`), and humanize multi-project launch toasts (`Launching 2 agents for bob, sase`). |
| `src/sase/history/prompt_history_project_filter.py` | Update `_segment_active_ref` to collect **all** header targets per segment so `Ctrl+K` `project:sase` finds prompts like `+bob +sase audit`. |
| `src/sase/ace/tui/widgets/launch_context_source.py` & `prompt_completion_root.py` | Keep completion root resolving to the first (or cursor-relevant) header target gracefully when multiple targets exist. |
| `src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py`, `_file_completion_accept.py`, `_file_completion_accept_kinds.py`, `vcs_project_completion.py`, `model_alias_completion.py`, `model_explicit_completion.py`, `src/sase/default_config.yml` | Wire `Ctrl+A` (configurable) → `SelectionMode::Append` for `vcs_project`, `model_alias`, and `model_explicit`; keep `Ctrl+F`/`Ctrl+L` → `SelectionMode::Replace`; surface quiet status hint on `already_present`. |
| `src/sase/ace/tui/widgets/_prompt_input_bar_completion_panel_labels_subtitles.py` & `_prompt_input_bar_completion_rows_vcs.py` | Add contextual `[^F] replace  [^A] add` subtitles (when segment already has a target outside `%{...}`) and dim `✓` badges on already-targeted project/PR/model rows. |
| `src/sase/ace/tui/widgets/_vcs_mru_cycling.py` | Treat the full header target run as the replaced span when cycling via `Ctrl+P`/`Ctrl+N`. |
| `src/sase/ace/tui/util/macro_syntax.py` | Highlight stray body `+tags` and duplicate targets clearly; keep accent-colored multi-chip rendering crisp. |
| `src/sase/ace/tui/modals/prompt_submit_choice_modal.py` | Display live multi-agent fan-out count and colored target/model breakdown on the primary launch row. |
| `docs/reference/macros/{reference-syntax,directive-syntax,directive-composition}.md` & `docs/reference/tui/{prompt-input,prompt-completion}.md` | Document multi-project headers, repeated `%m` fan-out, smart project suffixes, and `Ctrl+A` Append semantics. |

### 6.3 Phased Implementation Plan

1. **Phase 1 — Rust Core Fan-Out & Validation (`sase-core`):**
   - Header scanning, chained `is_anchored`, duplicate/stray/conflict validation, `%model(...)` kwarg parsing in `directive_scan.rs`, `WorkspaceAxis` + `ModelAxis` integration in `fanout.rs`, `SelectionMode::Append` in `project_tag/accept.rs` and `editor/model_alias_shortcut.rs`, PyO3 bindings, and comprehensive Rust unit tests.
2. **Phase 2 — Python Launch Pipeline & Naming (`sase`):**
   - Bump `sase-core-revision.txt`, delete `_directive_alt.py` workaround, add `_detect_project_axis` in `_directive_alt_naming.py`, merge override-only `%m(...)` kwargs in `_directive_collect_main.py`, and fix all downstream touchpoints (`repeat_launcher`, `macro_swarm`, `direct_typed_launch`, MRU recording, `Ctrl+K` history filter, launch toast).
3. **Phase 3 — Prompt Composer UX, Visual Polish & LSP (`sase` + `sase-core`):**
   - Wire `Ctrl+A` Append across `+`, `=`, `==` menus (with `default_config.yml` entry), add `✓` badges and contextual subtitles, upgrade `PromptSubmitChoiceModal` with live fan-out preview, update `_vcs_mru_cycling.py`, add syntax/LSP diagnostics for stray/duplicate targets, and capture visual TUI verification tests.
4. **Phase 4 — Reference Docs & End-to-End Verification:**
   - Update macro and TUI reference docs and run full Rust (`cargo test`) + Python (`pytest`, `mypy`, `ruff`) + visual TUI checks.

---

## 7. Recommended Solution

**Proceed with Approach C (First-class Workspace & Model Shorthand Axes in `sase_core`) plus symmetric `Ctrl+A` Append and visual fan-out polish in the Prompt Composer:**

1. **Syntax:** Support leading-header multi-target fan-out (`+bob +sase`, `+sase #gh:my_pr`) and repeated positional model directives (`%m:opus %m:sonnet`, `%m:opus@low %m:opus@high`) as clean, monotonic shorthands alongside `%{...}` — while keeping `%model(...)` single-positional so alias overrides (`%m(medium=@large)`) stay clean and composable.
2. **Safety:** Enforce header-only scoping for multi-project fan-out, propagate `is_anchored` typo checks across chained header tags, reject stray body tags alongside header targets, and fail fast on duplicate targets or mixed top-level + `%{...}` axes.
3. **Architecture:** Unify Workspace, Model, and `%{...}` axes inside `sase_core::agent_launch::fanout` (`decisions:rust-core-required`), derive smart project suffixes from `PROJECT_NAME` (`decisions:project-labels-never-keys`), and delete Python's duplicated `%model` scanner.
4. **Composer & Beauty:** Keep `Ctrl+F` as default Replace, add `Ctrl+A` (**Add**) symmetrically across `+`, `=`, and `==` menus (configurable in `default_config.yml`), surface `✓` in-prompt badges and contextual `[^F] replace  [^A] add` subtitles, and show a live colored fan-out summary (`Launch 4 agents — 2 projects × 2 models`) inside `PromptSubmitChoiceModal`.

### Three Quick Preferences to Confirm Before Implementing
1. **Keymap default:** Confirm **`Ctrl+A`** as the default Accept & Add key (vs. **`Alt+F`** if you rely heavily on readline `Ctrl+A` while the completion popup is open).
2. **Cursor after `Ctrl+A` append:** Place the cursor right after the newly appended header target (great for rapid chaining: `+bob +sa<ctrl+a>+co<ctrl+a>`) vs. keeping the cursor at the original prose spot when invoked mid-body? *(Recommendation: place after the appended header target when triggered in/adjacent to the header, and return to the prose site when triggered mid-body!)*
3. **Explicit `%{ +bob | +sase }` naming:** Confirm applying the new smart `PROJECT_NAME` suffixes (`audit.bob`, `audit.sase`) to **both** `+bob +sase` and `%{ +bob | +sase }` for full consistency.
