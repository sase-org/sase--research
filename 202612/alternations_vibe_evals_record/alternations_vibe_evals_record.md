# Claim and Section for the "Alternations" SASE Blog Zettel Record

> **Research query:** What is the best possible claim (one to four sentences, by best
> judgement) and section for the new `~/bob/sase_blog_zettel/` record note planned under the
> `^record-alternations` task in `~/bob/sase_blog.md`, in light of the bob-cli project's
> "record note" glossary strand? End with a recommended claim and section.

![Infographic summarizing the research on the claim and section for the Alternations record note](alternations_vibe_evals_record_infographic.png)

## Bottom line

**Recommended `section`:** `macros` — the album's `📜 Prompt language (macros)` choice
key. [All five researchers landed here independently](#section-choice), and the task itself names it
("Add record for 'Alternations' to 'Prompt Macros' section!").

**Recommended `claim`** (three sentences, ~345 characters):

```text
One prompt does not have to mean one agent. An alternation like %{A | B} launches one agent per branch — models, effort levels, macros, and plain instructions all vary through the same syntax, and independent groups multiply into every combination. Everyday prompting doubles as side-by-side “vibe evals,” with no workflow or eval harness required.
```

Compact two-sentence fallback if the seed should sit nearer [the album's 181-character
median](#what-the-record-note-contract-demands):

```text
One prompt does not have to mean one agent: %{A | B} launches one agent per branch, and independent groups multiply into every combination. That is how everyday prompting doubles as side-by-side “vibe evals” — no eval harness required.
```

Record frontmatter, ready to capture (title `Alternations`, stem `alternations.md`):

```yaml
title: Alternations
status: seed
section: macros
claim: "One prompt does not have to mean one agent. An alternation like %{A | B} launches one agent per branch — models, effort levels, macros, and plain instructions all vary through the same syntax, and independent groups multiply into every combination. Everyday prompting doubles as side-by-side “vibe evals,” with no workflow or eval harness required."
```

## Section choice

**`macros`, unanimously.**

| Candidate | Verdict | Why |
| --- | --- | --- |
| **`macros`** 📜 Prompt language (macros) | **Recommended** | The task names it; the stored choice key is `macros` ("Prompt Macros" is the task's prose label, not a different value). Alternations are launch-time prompt-language syntax, documented in `directive-composition.md` and told inside the shipped blog post's Macros section. With the sibling `^wait-record`, the section gains its two missing language primitives: `%{…}` is fan-out, `%wait` is fan-in/sequence. |
| `turn` 🔁 | No | Fan-out *produces* hoods/clans, but alternations are syntax that runs before any turn exists; `turn` owns runtime topology (`#fork` lives there because it continues a session) and is already the largest section. |
| `how_i_use_sase` 🔍 | No | Would shrink a general primitive to one operator habit; `research_swarms` already owns the personal-progression story. Link from there instead. |
| `future` 🔮 | No | Alternations ship today; only formal evals are future (`evals` keeps that sentence). |

## What the record-note contract demands

The bob-cli glossary's *Record Note* strand defines the form: a durable item in an
album's folder (`type: "[[record]]"`, `parent` → `[[sase_blog_zettel]]`), schema fields
holding facts, optional dated `## Notes` bullets holding observations, and an album
index that catalogs the records. The `sase_blog_zettel` album makes `status`, `claim`,
and `section` required; its summary sets the editorial bar: *"Topic-sized pieces of my
SASE posts, one claim per record, in my own voice."*

Consequences every report converged on:

- **The claim renders everywhere.** `index_facets: [status, claim]` plus
  `index_group_by: section` means the claim is the verbatim blurb under the record's
  title in the `[!records]` index, on the generated section track (where `claim` is the
  album's auto-selected featured field), and in Record Cards / Base views (gem verified
  this against bob-cli's `docs/records.md` and `src/native/albums/index.rs`). It is a
  dek, not hidden YAML.
- **It is a thesis, not a manual entry.** The album guide calls a 🌱 Seed "a title and a
  real one-sentence claim"; the best live claims take a position (*A Gate Never Blocks
  an Agent*, *Jobs are Deterministic*). The drafting convention
  (`lib/chat/sase_blog_drafting_in_records.md`) adds that claims must survive the
  outline moving — one record per claim, never one per outline section.
- **Length band.** Measured across the 61 live records: median 181 chars, p90 302, max
  620. Single-invariant records sit near 140–200; multi-beat explanatory records Bryan
  has written land at 300–450 (`model_alias_pools` 328, `glossary_and_decisions_memory_webs`
  414). Three sentences at ~345 chars is inside his established explanatory band.
- **Formatting hygiene** (gem, verified in bob-cli source and confirmed empirically on
  the live index): backticks in `claim:` get escaped to visible `` \` `` artifacts in
  the `[!records]` rows (already visible on `the_fork_macro`), so [the recommended claim](#bottom-line)
  writes `%{A | B}` bare. A lone `|` escapes invisibly. Straight double quotes would
  need `\"` escaping inside the quoted YAML scalar, so "vibe evals" wears curly quotes —
  which is also how Bryan punctuates his own claims (`"pocket cockpit”`).

## Verified ground truth about alternations

Checked against `docs/reference/macros/directive-composition.md` at HEAD by this
consolidation, and corroborated in the five reports against the Rust launch planner
(`sase-core` `agent_launch/fanout.rs`), its tests, the macro sources, and a live
read-only `plan_agent_launch_fanout` probe (cdx):

- `%{A | B | ...}` is the preferred spelling (`%alt(...)`/`%(...)` still parse); it
  splits one prompt into variant prompts, **each launched as a separate agent**, with
  the chosen branch replacing the directive span. Branches may be plain text, macro
  references, directives, or `[[text blocks]]`; branches split only on top-level `|`,
  so commas stay prose.
- **Independent groups form a Cartesian product** (`%{Focus on security | Focus on perf}`
  × `%{%m:opus | %m:sonnet}` → 4 agents). The qualification matters: repeated **named**
  branch ids (`sec=`/`perf=`) *zip* into correlated slots instead of multiplying — cdx
  probed this live (2 prompts, not 4) and the core regression tests cover it.
- **A single branch is a with/without split** (`%{Also check for security issues.}` →
  one agent with the sentence, one without): a one-line prompt ablation.
- **Directive values fan out too** (`%effort:%{medium | high | xhigh}`,
  `%m:%{opus | sonnet}`), and `%{` opens mid-word, adjacent, and nested.
- **Alternations are the only model fan-out.** gem traced the June 2026 removal of
  legacy multi-model directives: `%model` is now strictly single-value, so models,
  effort, and prompt phrasing all compose through the one brace operator. That
  unification is what makes the "same syntax" beat in the claim true by design, not
  by habit.
- **Fan-out children share a name prefix** (`review.sec`/`review.perf`, `foo.cld`/
  `foo.cdx`), so every expansion lands as one agent hood in the Agents tab —
  the side-by-side comparison surface.
- **Expansion is deterministic and happens before any model runs** (cdx): the Rust
  planner builds the axes and renders the prompts with no LLM judgment involved.
- **Shipped, mature, first-class in the editor** (shared Rust scanner powers launch,
  LSP, and TUI `%{  }` auto-pair/`|` normalization). Not future work; only multi-line
  brace groups remain backlog (`sase_better_macros#^multi-line-alternations`).

### Origin and usage

**The vibe-eval reading is load-bearing.** Two reports supplied decisive provenance that the
others lacked:

- **Design origin (cld):** the feature began (2026-04-12, `plan:202604/alt_directive.md`)
  as the generalization of the special-cased multi-model directive — "run the same
  prompt with arbitrary text variations, not just model names." Model comparison is the
  feature's founding use case, and the 2026-06 brace shorthand was modeled explicitly on
  Bash brace expansion.
- **Usage data (cld, `sase prompt search`):** typed `%{…}` prompts split across model
  comparison, batch dispatch over task lists, and fork fan-out — but the macro wrappers
  dominate: `#m_opus_codex` (`%{%m:opus | %m:#codex}`) was used 25 times, and the
  comparison habit then graduated into `#research_swarm` (45 → 159 uses/month,
  July–October). Comparison became routine because the inline form made it cheap to
  *write*.
- **Bryan's own editorial trail (gem, verified by this consolidation):** the 2026-06-21
  note *"Alternations allow for 'vibe evals'"*; the 2026-10-19 highlight of that exact
  line with the comment **YES**; and the 2026-12-04 comment **"Alternations!"** on the
  June screenshot quote in `ref/chat/sase_blog_zettel_album_additions.md` — the capture
  that created `^record-alternations`. Bryan chose the *primitive* (Alternations, in
  Prompt Macros) as the record, with vibe evals as its payoff — overriding the November
  round-2 suggestion to park "Vibe Evals" as a note on `evals`.

## Resolving the claim disagreements

The five recommended claims differed on four axes. Resolution:

1. **Vibe evals in or out.** cdx omitted it ("write the shared task once, mark what
   varies"); mus demoted it to a dated note ("garnish, not the claim's load-bearing
   wall"); cld/grk/gem centered it. [The provenance](#origin-and-usage) settles this: Bryan wrote the line,
   highlighted it with **YES**, and the task exists because he commented
   **"Alternations!"** on it. A claim that drops his twice-affirmed punchline throws
   away the sentence he already wrote for this card. **In.** cdx's compositional
   framing survives as the "what varies" clause of sentence two.
2. **How much syntax.** grk banned syntax from the blurb; cld/gem/mus included
   `%{A | B}`. Keep the bare brace example: after the bare title "Alternations", the
   reader needs one glimpse of the notation, and it renders cleanly without backticks.
   Edge cases (zipping, with/without, mid-word, nesting, legacy forms) stay in
   [the body](#material-for-the-record-body-and-dated-notes).
3. **Precision of the Cartesian beat.** grk's "expand into a Cartesian product" was
   unconditional; gem's "independent groups form a Cartesian product" respects the
   [named-id zipping exception](#verified-ground-truth-about-alternations). The consolidated claim says "independent groups multiply
   into every combination" — accurate, and plainer than "Cartesian".
4. **The cost/payoff wording.** cld's "a few keystrokes instead of a project" and
   "cheap comparison" invite gem's objection: a 2×2 fan-out costs 4× the tokens — what
   is free is *ceremony*, not compute. gem's "no workflow or eval harness required" is
   the bullet-proof version; the consolidated claim adopts it. Similarly, "side-by-side"
   replaces "launched in parallel" (grk) because cdx verified that separate runs need
   not begin simultaneously — dependencies and runner capacity still govern.

Sentence-by-sentence, the recommended claim is: grk/gem's invariant (the shipped blog's
"direct answer to 'one prompt equals one agent'", rewritten without nested quotes) →
mechanism merging mus's one-agent-per-branch, cdx's what-varies framing, and gem's
same-syntax unification → Bryan's payoff in gem's hardened phrasing.

## Boundary checks against neighboring records

The claim spends no words on territory its neighbors own: *Agent Control Flow* keeps
"coordination belongs deterministically in prompts" (alternations are one construct
inside that thesis); *Model Alias Pools* keeps picking/load-balancing **one** model (an
alternation runs **all** branches); *Layers of Prompt Management* keeps the abstraction
stack ending at `#research_swarm`; *The Prompt Composer* keeps the `%{  }` editing
ergonomics; the pending *Wait Directive* keeps sequencing; *Multi-provider Swarms*
(`turn`) keeps the "even the labs don't have this" line; and *Evals* (`future`) keeps
"SASE lacks formal evals" — the claim's "vibe evals… no eval harness required" sets
that record up rather than contradicting it.

## Material for the record body and dated notes

For the record body or its dated `## Notes` bullets — not the claim:

- **Screenshot caveat (gem's unique find):** `~/tmp/screenshots/20260619_214831.png` is
  referenced from `sase_blog.md` but missing on disk — and its June 19 date is one day
  **before** the June 20 migration to `%{…}`, so if recovered it likely shows legacy
  `%alt()` syntax. Recapture (e.g. an opus-vs-codex fan-out in the Agents tab) or use
  the live GIF `docs/images/blog/sase_ace_multi_model_fanout.gif` /
  `demos/tapes/sase_ace_multi_model_fanout.tape` before the record goes ✅ Ready.
- Worked examples: the two-line multi-model benchmark (`%{%m:opus | %m:sonnet}` + task),
  the 2×2 focus×model product, the single-branch with/without ablation, named-id
  zipping, directive-value sweeps (`%effort:%{medium | high | xhigh}`).
- Design lineage: `%m(opus,sonnet)` → `%alt` → `%{…}` (Bash brace expansion) → mid-word
  and nested groups; `%model` deliberately single-value so all fan-out is one operator.
- The graduation path: `#m_opus_codex` ×25 → hand-written fan-out-then-judge
  (`%w:jw.cdx,jw.cld … #m_opus_codex`) → `#research_swarm` (410 uses by October). cld's
  line "an alternation is a swarm where I am the lead researcher" is a strong dated
  note.
- Honest caveats (cdx): expansion is deterministic, answers are not; alternation is not
  automatic synthesis (comparison/judging needs further instructions); a short prompt
  still buys N runs' worth of tokens.
- Cross-links: *The Wait Directive* (fan-out/fan-in pair), *Evals*, *Multi-provider
  Swarms*, *The Prompt Composer*.

## Scope and inputs

**Date:** 2026-12-04 · **Consolidates:** `__cdx`, `__cld`, `__grk`, `__mus`, `__gem` (this
directory) plus the lead researcher's own verification pass.

**Research question:** The best possible `claim` (one to four sentences) and `section`
for the new `~/bob/sase_blog_zettel/` record note tracked by the `^record-alternations`
task in `~/bob/sase_blog.md`, read against the bob-cli glossary's *Record Note* strand.

## Sources

- **Predecessor reports** in this directory (`__cdx`, `__cld`, `__grk`, `__mus`,
  `__gem`), each with full source lists; their load-bearing citations are
  `docs/reference/macros/directive-composition.md`, `docs/reference/tui/prompt-input.md`,
  `docs/blog/posts/structured-agentic-software-engineering.md`,
  `src/sase/macro/_directive_alt*.py`, `sase-core` `agent_launch/fanout.rs` (+ tests),
  `plan:202604/alt_directive.md`, `research:202606/alternation_shorthand_syntax.md`,
  bob-cli `docs/records.md` + `src/native/albums/index.rs`, and `sase prompt search`.
- **Verified first-hand for this consolidation:** `~/bob/sase_blog.md`
  (`^record-alternations`, the 2026-06-19/21 notes), `~/bob/sase_blog_zettel.md`
  (schema + live index, including the backtick-escape artifacts),
  `~/bob/sase_blog_zettel/the_fork_macro.md` (record format),
  bob-cli `glossary:record note` (audited read), sase `roster:decisions` (no governing
  decision), `docs/reference/macros/directive-composition.md` Alt Directive section at
  HEAD, the blog post's "one prompt equals one agent" line,
  `~/bob/lib/notes/sase_blog_261019.md` (the **YES** highlight),
  `~/bob/ref/chat/sase_blog_zettel_album_additions.md` (the **"Alternations!"**
  comment), and the screenshot's absence at `~/tmp/screenshots/20260619_214831.png`.

## Final recommendation

**`section`:** `macros` (📜 Prompt language (macros))

**`claim`:**

```text
One prompt does not have to mean one agent. An alternation like %{A | B} launches one agent per branch — models, effort levels, macros, and plain instructions all vary through the same syntax, and independent groups multiply into every combination. Everyday prompting doubles as side-by-side “vibe evals,” with no workflow or eval harness required.
```
