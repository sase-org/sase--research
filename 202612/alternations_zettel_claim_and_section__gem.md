# Claim and Section for the "Alternations" SASE Blog Zettel Record

## Bottom line

- **Recommended `section`:** `macros` (`📜 Prompt language (macros)`)
- **Recommended `claim`:**

```text
One prompt shouldn't have to mean one agent. SASE's %{A | B} alternations bring shell-style brace expansion to prompts: any text, macro, project, or directive fans out into parallel runs, independent groups form a Cartesian product, and a single branch runs both with and without. Because models, effort, and prompt tweaks share the same syntax, everyday prompting doubles as side-by-side vibe evals — no workflow or eval harness required.
```

Three sentences, 439 characters, 69 words. Problem → mechanism → payoff. It gives the
record an arguable thesis (not a manual entry), captures SASE's deliberate unification
of all prompt fan-out under one brace-expansion primitive, delivers Bryan's twice-flagged
"vibe evals" payoff without contradicting the future `evals` record, and obeys every
rendering rule of Bob's record-note contract.

---

## Context and constraints

### 1. The `^record-alternations` task and vault trail

In `~/bob/sase_blog.md:39`, the task reads:

> `Add record for "Alternations" to "Prompt Macros" section! [created::2026-12-04] ^record-alternations`

Tracing its origin across Bryan's vault clarifies *why* this record was promoted today:

1. **2026-06-19 (`~/bob/sase_blog.md:110`):** *"See `~/tmp/screenshots/20260619_214831.png` for a good example of alternations!"*
2. **2026-06-21 (`~/bob/sase_blog.md:117`):** *"Alternations allow for 'vibe evals'."*
3. **2026-10-19 (`~/bob/lib/notes/sase_blog_261019.md:66-68`):** Bryan highlighted *"Alternations allow for 'vibe evals'."* and commented **`YES`**.
4. **2026-10-23 (`~/bob/done/sase_blog_done.md:183`, retired `^zd-macros` task):** Listed `alternations → "vibe evals" (~/tmp/screenshots/20260619_214831.png)` right beside `%wait` and `#fork` inside the macros section card.
5. **2026-12-04 (`~/bob/ref/chat/sase_blog_zettel_album_additions.md:181-185`):** The November consolidation had parked *Vibe Evals* in Tier B as a note on `agent_control_flow` unless the screenshot `20260619_214831.png` was front and center. On Dec 4 Bryan highlighted `20260619_214831.png`, commented **`Alternations!`**, and created `^record-alternations` alongside `^wait-record`, `^agent-hijack-record`, and `^record-mentors`.

Notice the reframing: Bryan explicitly chose **"Alternations"** (the prompt-language
primitive) rather than **"Vibe Evals"** (one use case of it) as the record's title and
home, while keeping vibe evals as the signature payoff.

### 2. Bob's `record note` contract and `sase_blog_zettel` schema

Verified against the `bob-cli` checkout (`glossary:record-note`, `docs/records.md`,
`src/native/albums/index.rs`, `src/native/notebooks/catalog.rs`) and live
`~/bob/sase_blog_zettel.md`:

- **Record structure:** Lives at `~/bob/sase_blog_zettel/<stem>.md` with
  `parent: "[[sase_blog_zettel]]"`, `type: "[[record]]"`, required schema fields
  `status`, `claim`, and `section`, a Bob-maintained first-line walk rail grouped by
  `walk_by: section`, and optional dated `## Notes` bullets (`dated_notes: true`) plus
  `## Draft` prose (the album convention from `sase_blog_zettel_album_guide`).
- **Editorial contract:** The album's `summary` states *"Topic-sized pieces of my SASE
  posts, one claim per record, in my own voice."* A `seed` record needs a title and a
  real, standalone claim — not a topic label and not a spec dump.
- **Where `claim` renders (four surfaces):**
  1. The `[!records]` index in `~/bob/sase_blog_zettel.md` (`index_facets: [status, claim]`),
     grouped by `index_group_by: section` as `[[...|Title]] — 🌱 Seed · <claim>`.
  2. The generated section track `~/bob/sase_blog_zettel/tracks/section/macros.md`,
     where `claim` is automatically selected as the album's **featured field** (first
     scalar text field without `suggest` whose longest value is ≥ 80 chars, per
     `docs/records.md:232-234`) and rendered directly under the H2 as `> [!quote] Claim`.
  3. Obsidian Record Cards and `~/bob/sase_blog_zettel.base` table views (`📇 All Zettels`,
     `🧭 By section`).
- **Formatting hygiene (verified in `bob-cli` source):**
  - `bob-cli`'s `inert_text()` (`src/native/notebooks/catalog.rs:287-302`) escapes
    `` \ ` * [ ] < > | ^ $ ~ `` in `[!records]` index rows.
  - Putting **backticks** inside `claim:` causes literal `` \` `` escapes in
    `sase_blog_zettel.md` (making Reading View display visible backtick characters
    rather than code styling — already visible on `layers_of_prompt_management` and
    `the_fork_macro`), whereas writing plain `%{A | B}` without backticks only escapes
    `|` to `\|` in index source (which renders invisibly as `|` in Reading View) and
    renders verbatim on Track callouts, Record Cards, and Base tables.
  - Avoiding embedded straight double quotes `"` keeps YAML frontmatter clean without
    `\"` escapes.
- **Live album length calibration (measured across all 61 records on 2026-12-04):**
  - Album-wide: min 41, median **181**, p90 **302**, max 620 chars.
  - `macros` section (4 records): 78, 147, 195, 328 chars (median 171).
  - Bryan's multi-beat explanatory records sit comfortably in the 300–450 char range:
    `model_alias_pools` (328 chars, 2 sentences), `glossary_and_decisions_memory_webs`
    (414 chars, 71 words, 3 sentences — Problem → mechanism → payoff), and
    `tree_shaker_not_a_jelly_maker` (401 chars).

---

## Verified technical ground truth (`sase` + `sase-core` HEAD)

To keep the claim accurate and durable — and avoid stale pre-June assumptions — here is
what alternations actually are in the codebase today:

### Evolution and design invariants

1. **Origin → brace shorthand (`2026-04-12` → `2026-06-20`):**
   - Started as `%alt(A, B)` and `%(A, B)` (`b847b29dd7`, `dbbda75774`), then gained
     Cartesian product expansion (`70e5453f4b`, `2026-04-13`) and named child suffixes
     (`f98fb3db25`, `2026-05-01`).
   - Migrated on `2026-06-20` (`ebb1c42acf`, `sase-core` `f47e7cc2`, `sase` `2cb2239e40`)
     to bash-brace-expansion-inspired `%{A | B}`, deliberately using top-level `|`
     separators so commas in natural prose stay ordinary text (`%{foo, bar | baz}` is
     two branches, not three). `%alt(...)` and `%(...)` remain parse-compatible legacy
     forms (`docs/reference/macros/directive-composition.md:223-232`).
2. **One fan-out primitive for everything — including models (`2026-06-23`):**
   - `sase-core` commit `ac8f5d70` (`feat!: remove legacy multi-model directives`)
     **deleted** `%m(opus, sonnet)` and repeated top-level `%model` fan-out. Today
     `%model` is strictly single-value, and multi-model fan-out *only* happens through
     alternations: `%{%m:opus | %m:sonnet}` or directive-value fan-out
     `%m:%{opus | sonnet}` (`fca528c0`, `src/sase/macro/_directive_alt.py:148-152`).
   - The same directive-value fan-out works for effort (`%effort:%{medium | high | xhigh}`),
     tabs (`%{%tab:a | %tab:b}`), project tags (`%{+sase | +bob-cli}`), and macros
     (`%{#review | #test | #docs}`).
3. **Combinatorial composition (`sase-core/crates/sase_core/src/agent_launch/fanout.rs`):**
   - **Cartesian product:** Independent alternation groups multiply across slots
     (`%{Focus on security | Focus on perf} %{%m:opus | %m:sonnet}` → 4 agents).
   - **Correlated named branches (`4d949982`):** Repeating the same explicit `id=` name
     across multiple groups *zips* them into the same slot rather than multiplying, with
     missing keys rendering empty (`%id:repo %{a=Describe | b=Explain} how this repo works %{a=in detail}` → 2 agents, `repo.a` and `repo.b`).
   - **Single-branch with/without split (`2214a60d`):** `%{Also check for security issues.}`
     launches two agents — one with the clause and one with it removed — while
     collapsing leftover horizontal whitespace so the "without" variant keeps clean
     punctuation and spacing.
   - **Mid-word and nested `%{...}` (`1160ea41`, `0266fe4a12`, `ff39548590`):** Outside
     literal zones (inline code, fenced blocks, `%macros_enabled:false`), `%{` opens
     anywhere — mid-word (`foo%{bar | baz}qux`), after punctuation, adjacent
     (`%{a | b}%{c | d}`), or nested (`%{sase-%{core | github} | chezmoi}`, expanding
     only when its outer branch is selected). Glued `%` directives automatically get
     parseable whitespace (`Review:%{%m:opus | %m:sonnet}`).
4. **Automatic agent-hood naming (`src/sase/macro/_directive_alt_naming.py`):**
   - Every fan-out shares one base name (explicit `%id`, wait/resume-derived, or one
     shared auto-allocated token) and appends dotted child suffixes — named
     (`review.sec`, `review.perf`), numeric (`a.1`, `a.2`), or short runtime/model
     aliases (`foo.cld` / `foo.cdx`, or `foo.cld-opus` / `foo.cld-sonnet` when two
     models share a runtime) — automatically placing all variants in one **agent hood**.
5. **First-class editor support (`sase-core/crates/sase_core/src/editor/alternation.rs`, `docs/reference/tui/prompt-input.md:396-445`):**
   - One canonical Rust scanner powers launch planning, LSP diagnostics/tokens, and TUI
     prompt-composer editing (`%{  }` auto-pair, paired delete, `|` separator
     normalization, distinct styling for delimiters, separators, branch names, and
     unclosed errors; `sase-nvim` mirrors separator normalization).
6. **Honest caveats to respect:**
   - **Not formal evals:** `sase_blog_zettel/evals.md` (`future`) honestly notes *"SASE
     lacks any agent evals at the moment."* Alternations give lightweight, side-by-side
     *vibe evals* on real tasks today, not automated benchmark scoring.
   - **Multi-line `%{}` editing is still backlog:** `~/bob/sase_better_macros.md:109`
     tracks `^multi-line-alternations` (low priority); in the TUI composer
     (`_alt_syntax_editing.py:120`), unclosed `%{` spans do not cross newlines so stray
     openers cannot capture markdown table pipes below.
   - **June 19 screenshot staleness risk:** `~/tmp/screenshots/20260619_214831.png` is
     not present on this host or in `~/bob/img/` (unlike `20260616_140429.png`, which
     was copied into `~/bob/img/` on Dec 3), and its date (`2026-06-19`) is **one day
     before** the `2026-06-20` migration to `%{...}` (`^new-alt-syntax`). If recovered,
     it likely displays legacy `%(...)` / `%alt(...)` syntax and should be verified or
     recaptured before ✅ Ready. Note that `demos/tapes/sase_ace_multi_model_fanout.tape`
     already scripts a live `%{%m:opus | %m:@gpt53 | %m:@pro31h}` fan-out producing
     `0.cld`, `0.cdx`, and `0.agy`!

---

## Section analysis

The `sase_blog_zettel.md` schema defines 16 required `section` keys. Evaluating every
plausible home:

| Candidate `section` key | Label | Verdict | Rationale |
| --- | --- | --- | --- |
| **`macros`** | `📜 Prompt language (macros)` | **Recommended** | Matches `^record-alternations` (*"Prompt Macros"* maps to schema key `macros`). Alternations are a launch-time prompt-language operator (living in `docs/reference/macros/directive-composition.md`, `src/sase/macro/`, and the July post's Macros section). Completes the section's functional triad alongside `model_alias_pools` (*who runs it*) and pending `^wait-record` (*when / sequential order*), leaving `macros` at a well-balanced 6 records. |
| `turn` | `🔁 Turn < Session < Clan < Tribe` | Rejected | `turn` owns runtime execution semantics and agent organization (`Agents Are Single-Turn`, `Finalizers`, `Turn, Session, Clan, Tribe`, `The Fork Macro`, `Multi-provider Swarms`) and already holds 7 records (8 with `^agent-hijack-record`). `the_fork_macro` belongs in `turn` because `#fork` is about resuming a runtime session/turn; alternations happen purely *before* any turn launches and do not create a clan or session — they only expand prompt text into independent slots that happen to share a hood prefix. |
| `how_i_use_sase` | `🔍 How I use SASE` | Rejected | Would reduce a general prompt-language primitive (which powers multi-model fan-out, multi-project sweeps, directive-value sweeps, and A/B ablations) down to one operator habit (*vibe evals*). Bryan already overrode the November "Vibe Evals" framing by titling the task `"Alternations"` in `"Prompt Macros"`. |
| `future` | `🔮 Future Work` | Rejected | Alternations are one of SASE's most mature, thoroughly shipped features (Rust scanner, mid-word/nested expansion, correlated branches, TUI/LSP support). Only formal automated evals (`evals`) and minor multi-line polish remain future. |

**Section verdict:** `section: macros` (note the exact stored choice key is `macros`,
not `prompt_macros`).

---

## Why the recommended claim works

```text
One prompt shouldn't have to mean one agent. SASE's %{A | B} alternations bring shell-style brace expansion to prompts: any text, macro, project, or directive fans out into parallel runs, independent groups form a Cartesian product, and a single branch runs both with and without. Because models, effort, and prompt tweaks share the same syntax, everyday prompting doubles as side-by-side vibe evals — no workflow or eval harness required.
```

### Beat-by-beat breakdown

1. **Sentence 1 — The problem / thesis (44 chars):**
   *"One prompt shouldn't have to mean one agent."*
   States an arguable editorial claim up front, echoing the July post's sharpest line
   (*"Alternations are the direct answer to 'one prompt equals one agent.'"*) without
   repeating `agent_control_flow`'s broader coordination thesis.
2. **Sentence 2 — The mechanism (234 chars):**
   *"SASE's %{A | B} alternations bring shell-style brace expansion to prompts: any text, macro, project, or directive fans out into parallel runs, independent groups form a Cartesian product, and a single branch runs both with and without."*
   - *"shell-style brace expansion"* instantly conveys the mental model to any developer
     (Bash `{a,b}` generalized to prompts) while naturally foreshadowing mid-word and
     nested expansion in the draft body.
   - *"text, macro, project, or directive"* matches SASE's exact vocabulary
     (`+project`, `#macro`, `%directive`) and proves alternations are a general
     language construct, not a model-only hack.
   - *"independent groups form a Cartesian product"* is strictly accurate against
     `sase-core`'s `fanout.rs` (avoiding the false claim that *all* multiple groups
     multiply, since repeated named branches correlate/zip).
   - *"and a single branch runs both with and without"* highlights the surprising A/B
     ablation ergonomic (`%{Also check for security issues.}`) that makes prompt
     experimentation effortless.
3. **Sentence 3 — The architectural unification + payoff (159 chars):**
   *"Because models, effort, and prompt tweaks share the same syntax, everyday prompting doubles as side-by-side vibe evals — no workflow or eval harness required."*
   - Grounds Bryan's `2026-06-21` / `2026-10-19` *"vibe evals"* point in SASE's real
     design decision (`ac8f5d70` / `fca528c0`: `%model` is single-value, so models,
     effort, and prompt phrasing all compose through `%{...}`).
   - Deliberately avoids calling vibe evals *"cheap"* (a 2×2 frontier fan-out costs 4×
     the tokens; what's free is *ceremony*, not tokens — *"no workflow or eval harness
     required"* stays bullet-proof on HN).
   - Keeps total honesty with `evals` (`future`): vibe evals are ad-hoc side-by-side
     comparisons on real work, not a substitute for formal eval suites.
4. **Durability & Bob rendering hygiene:**
   - Zero specific model slugs that will age out, zero file paths, zero backticks
     (avoiding literal `` \` `` artifacts in `sase_blog_zettel.md`), and zero embedded
     double quotes.
   - Only `|` is touched by `bob-cli`'s `inert_text`, escaping cleanly to `\|` in index
     source and rendering invisibly as `|` in Reading View.

### Boundary check against neighboring records

| Neighbor (`section`) | Its territory | How this claim stays non-overlapping |
| --- | --- | --- |
| `agent_control_flow` (`macros`) | Coordination belongs deterministically in prompts. | *Alternations* does not re-argue prompt-level control flow; it owns the **parallel fan-out** operator. |
| `layers_of_prompt_management` (`macros`) | Ladder from composer → stash → macros → macro workflows. | *Alternations* occupies the sweet spot before workflows: multi-agent fan-out without leaving a single prompt. |
| `model_alias_pools` (`macros`) | Picking/load-balancing *one* provider/model pool in a prompt. | *Alternations* fans out *across* models/effort via the same `%{...}` syntax (because `%model` stays single-value). |
| `the_prompt_composer` (`macros`) | Polishing editor UX (LSP, placeholders `g<`). | Auto-pairing `%{  }` and `|` normalization stay in `## Notes` / cross-reference rather than bloating this claim. |
| *(Pending)* `^wait-record` (`macros`) | Sequential / time-based ordering (`%wait`). | Clean symmetry: `%wait` = **sequence**, `%{...}` = **fan-out**. |
| `multi_provider_swarms` (`turn`) | Structured multi-lab swarms collaborating on a hard task. | Swarms are structured multi-stage coordination (`#research_swarm`); alternations are ad-hoc inline fan-out in any prompt. |
| `evals` (`future`) | SASE lacks formal automated agent evals. | *Alternations* explicitly frames vibe evals as informal, zero-harness side-by-side comparisons, setting up `evals` rather than contradicting it. |

---

## Alternative claim candidates

If you want a different length or emphasis when capturing:

### Option B — Tighter 2-sentence version (265 chars, 41 words)

Closer to the album's p90 (302 chars) and `macros` median (171 chars); drops the
Cartesian-product and single-branch specifics into `## Draft`:

```text
One prompt shouldn't have to mean one agent. SASE's %{A | B} alternations bring shell-style brace expansion to prompts — fanning out text, macros, models, effort, or projects across parallel runs so everyday prompting doubles as side-by-side vibe evals without a workflow.
```

### Option C — Unification-first version (342 chars, 53 words)

Leads with SASE's generalization instinct (*"Things that sase generalizes"* — deleting
multi-model flags in favor of one composable operator):

```text
Rather than adding separate fan-out flags to every directive, SASE gives its prompt language one shell-style brace-expansion operator: %{A | B}. It multiplies any text, macro, project, or directive across parallel runs — including models and effort — turning ordinary prompts into side-by-side vibe evals with no workflow or eval harness required.
```

### Option D — Minimal 1-sentence seed (196 chars, 31 words)

Matches the album median (181 chars) if you prefer a bare seed and want to save all
nuance for dictation:

```text
SASE's %{A | B} alternations bring shell-style brace expansion to prompts, fanning out text, macros, models, or directives into parallel runs and turning ordinary prompts into side-by-side vibe evals.
```

---

## Suggested record details and `## Notes` seeds

- **Title:** `Alternations` (normalizes to stem `alternations`, file
  `~/bob/sase_blog_zettel/alternations.md`).
- **Status:** `seed`.
- **Material to park in `## Notes` (not in the claim):**
  - *Concrete examples for `## Draft`:*
    - Multi-model fan-out: `%{%m:opus | %m:sonnet}` or `%m:%{opus | sonnet}` (plus the
      story that SASE *deleted* `%m(opus, sonnet)` so `%model` stays single-value and
      all fan-out goes through `%{...}`).
    - Directive-value sweep: `%effort:%{medium | high | xhigh}`.
    - Cartesian product: `%{Focus on security | Focus on perf} %{%m:opus | %m:sonnet}` → 4 runs.
    - Single-branch with/without A/B split: `%{Also check for security issues.} Review this module.` (with automatic whitespace collapse).
    - Correlated named branches (zipping instead of multiplying): `%id:repo %{a=Describe | b=Explain} how this repo works %{a=in detail}` → `repo.a` and `repo.b`.
    - Mid-word & nested brace expansion: `%{sase-%{core | github} | chezmoi}`, `%{+sase | +bob-cli}`.
  - *Hood naming tie-in:* Fan-out children automatically share a base name and get
    dotted suffixes (`review.sec`/`review.perf`, or short runtime/model aliases
    `foo.cld`/`foo.cdx`, `foo.cld-opus`/`foo.cld-sonnet`), forming an agent hood in the
    Agents tab.
  - *Composer ergonomics tie-in (link to `the_prompt_composer`):* Shared Rust scanner
    powers launch, LSP, and TUI `%{  }` auto-pair + `|` normalization; `|` was chosen
    over `,` so natural prose with commas needs no escaping.
  - *Proof / visual verification:* Locate `~/tmp/screenshots/20260619_214831.png` (not
    yet in `~/bob/img/`); note its June 19 date predates the June 20 `%{...}` syntax
    migration by one day, so inspect before embedding or pair with a refreshed
    `demos/tapes/sase_ace_multi_model_fanout.tape` GIF.
  - *Cross-link:* Tie forward to `evals` (`future`) — alternations give ad-hoc vibe
    evals today; formal evals remain future work.
- **Previewable capture snippet (for when you're ready to add it):**

```bash
bob records new zettel 'Alternations' \
  -s status=seed \
  -s section=macros \
  -s "claim=One prompt shouldn't have to mean one agent. SASE's %{A | B} alternations bring shell-style brace expansion to prompts: any text, macro, project, or directive fans out into parallel runs, independent groups form a Cartesian product, and a single branch runs both with and without. Because models, effort, and prompt tweaks share the same syntax, everyday prompting doubles as side-by-side vibe evals — no workflow or eval harness required." \
  --dry-run
```

---

## Sources inspected

- **Bob vault (read-only):** `~/bob/sase_blog.md` (`^record-alternations`, Notes),
  `~/bob/sase_blog_zettel.md` (album schema + 61-record index),
  `~/bob/sase_blog_zettel/tracks/section/{macros,turn,the_agent_cli,memory,how_i_use_sase,future}.md`,
  `~/bob/sase_blog_zettel/{agent_control_flow,layers_of_prompt_management,model_alias_pools,the_prompt_composer,glossary_and_decisions_memory_webs,the_fork_macro,multi_provider_swarms,research_swarms,evals,turn_session_clan_tribe,agents_are_single_turn,sase_is_a_meta_harness,the_machine_is_the_bottleneck,tree_shaker_not_a_jelly_maker,types_of_tokens}.md`,
  `~/bob/sase_blog_zettel.base`, `~/bob/sase_blog_contents.md`,
  `~/bob/done/sase_blog_done.md`, `~/bob/sase_better_macros.md`,
  `~/bob/lib/notes/sase_blog_261019.md`,
  `~/bob/ref/chat/{sase_blog_zettel_album_additions,sase_blog_zettel_album_round2}.md`
  (via `bob ref show` + source notes), and prior album guides
  `sase_blog_zettel_album_guide` / `sase_blog_zettel_section_schema`.
- **Opened `bob-cli` checkout:** `glossary:record-note` (audited via `sase memory read`),
  `docs/records.md`, `src/native/albums/index.rs`, `src/native/notebooks/catalog.rs`.
- **SASE (`sase` + opened `sase-core` + `sase-research-artifacts`):**
  Audited memory reads (`macros.md`, `sase_artifacts.md`, `roster:decisions`,
  `glossary:macro`, `glossary:macro_invocation`, `glossary:macro_swarm`,
  `glossary:agent-hood`, `glossary:agent-clan`), prior research
  `research:202612/glossary_decisions_webs_zettel_claim/glossary_decisions_webs_zettel_claim.md`
  (via `sase artifact read`), `docs/reference/macros/{directive-composition,directive-syntax,multi-agent-prompts}.md`,
  `docs/reference/tui/prompt-input.md`, `docs/blog/posts/{structured-agentic-software-engineering,macros-in-depth}.md`,
  `demos/tapes/sase_ace_multi_model_fanout.tape`,
  `src/sase/macro/{_directive_alt,_directive_alt_naming,alt_inspect}.py`,
  `src/sase/ace/tui/widgets/_alt_syntax_editing.py`, and
  `sase-core/crates/sase_core/src/{agent_launch/fanout.rs,agent_launch/directive_scan.rs,editor/alternation.rs}`
  plus git history (`b847b29dd7` through `ff39548590` and `f47e7cc2` through `6dc38b49`).

---

## Final recommendation

- **`section`:** `macros` (`📜 Prompt language (macros)`)
- **`claim`:**

```text
One prompt shouldn't have to mean one agent. SASE's %{A | B} alternations bring shell-style brace expansion to prompts: any text, macro, project, or directive fans out into parallel runs, independent groups form a Cartesian product, and a single branch runs both with and without. Because models, effort, and prompt tweaks share the same syntax, everyday prompting doubles as side-by-side vibe evals — no workflow or eval harness required.
```
