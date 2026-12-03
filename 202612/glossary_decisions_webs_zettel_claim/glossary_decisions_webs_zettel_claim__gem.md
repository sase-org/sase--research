# Crafting the `claim` Value for `glossary_and_decisions_memory_webs.md`

> **Research goal:** Recommend the strongest 1–4 sentence value for the frontmatter
> `claim` field of `~/bob/sase_blog_zettel/glossary_and_decisions_memory_webs.md`,
> grounded in Bob's Record Note conventions (via `bob-cli`'s `glossary` web), the
> narrative arc of `~/bob/sase_blog_zettel.md`, and the real architecture and usage
> evidence of SASE's `glossary` and `decisions` memory webs.

## Executive Summary

`~/bob/sase_blog_zettel/glossary_and_decisions_memory_webs.md` sits right in the middle
of the **🧠 Memory** section — immediately after *AGENTS.md Files are Not Enough* and
immediately before *Skills should be Procedural Memories*. Because record #1 already
states the premise ("AGENTS.md files are not enough. SASE adds structure to agentic
memory.") and record #3 pivots to a retrospective critique of skills, this record has to
carry the **constructive payoff of the entire Memory section**: showing *what* structure
actually earned its keep, *why* two distinct knowledge types share one primitive, and
*how* SASE solves the tension between context bloat and agent drift.

A strong `claim` here should be **three tight, self-contained sentences (~480 characters,
75 words)** formatted as a single-line plain-text YAML string with no Markdown-escaping
hazards:

1. **Sentence 1 — The dilemma:** Name the exact two kinds of project knowledge
   (*vocabulary* and *architectural history*) that are too big to inline into
   `AGENTS.md` and too costly to let agents guess.
2. **Sentence 2 — The shared primitive:** Define *memory webs* cleanly in plain English
   (lightweight rosters over small, cross-linked strands fetched on demand through
   audited reads).
3. **Sentence 3 — The two flagship webs contrasted:** Show why *glossary* and
   *decisions* belong together as a pair — glossary stops naming drift by pulling in
   dependent terms automatically; decisions stops agents from re-litigating settled
   choices with immutable ADRs whose roster stays out of context until planning or
   design work.

---

## 1. Record-Note Constraints and Album Context (from `bob-cli`)

Per `bob-cli`'s `glossary` memory web (`Record Note`, `Album Note`, `Record Card`,
`Album Card`) and `docs/records.md`:

- **What the file is:** `glossary_and_decisions_memory_webs.md` is a canonical Bob
  **Record Note** (`type: "[[record]]"`, `parent: "[[sase_blog_zettel]]"`), living in
  the album folder owned by `~/bob/sase_blog_zettel.md`.
- **Schema role of `claim`:** In `~/bob/sase_blog_zettel.md`, the album's `summary`
  sets the editorial contract: *"Topic-sized pieces of my SASE posts, one claim per
  record, in my own voice."* `claim` is a required scalar **text** field (no `values:`
  or `list:`), serialized as a single-line YAML string (`yaml_quote` in
  `bob-cli/src/native/records/render.rs`), while observations, evidence, and drafting
  details belong in the note body's `## Notes` (with `dated_notes: true`) and `## Draft`
  sections.
- **Four display surfaces that shape length and punctuation:**
  1. **Record Card** in Obsidian desktop Reading view and Live Preview (edited via `=`).
  2. **Album `[!records]` index** in `~/bob/sase_blog_zettel.md`, because the album
     declares `index_facets: [status, claim]`, rendering every record on one bullet:
     `[[sase_blog_zettel/glossary_and_decisions_memory_webs|Glossary and Decisions Memory Webs]] — 🌱 Seed · <claim>`.
  3. **Obsidian Base tables** in `~/bob/sase_blog_zettel.base` (`📇 All Zettels` and
     `🧭 By section`), where `claim` is a live column.
  4. **Markdown escaping in `[!records]`:** `bob-cli/src/native/albums/index.rs` passes
     facet strings through `inert_text`, escaping active Markdown characters such as
     backticks (visible in `sase_blog_zettel.md`, e.g., `` \`#research_swarm\` ``).
     Avoiding backticks, asterisks, underscores, and internal double quotes keeps the
     claim clean in raw YAML, the `[!records]` callout, the Record Card, and Base views
     alike.

### Calibration Against Existing `sase_blog_zettel` Claims

Measuring all 48 record files currently in `~/bob/sase_blog_zettel/` (47 populated
claims plus the placeholder `...` in `glossary_and_decisions_memory_webs.md`):

| Metric | Value | Representative Records |
| --- | ---: | --- |
| Min | 41 chars | `recursive_sase_improvement.md` |
| Median | 173 chars | `skills_should_be_procedural_memories.md` (175) |
| Mean | 176 chars | `agents_are_single_turn.md` (192) |
| 75th percentile | 222 chars | `jobs_are_deterministic.md` (222), `remote_machines.md` (228) |
| 90th percentile | 299 chars | `memory_and_docs_are_the_same.md` (299), `repos_vs_directories.md` (312), `why_a_tui.md` (320), `model_alias_pools.md` (328) |
| Max | 620 chars | `bob_task_events.md` (4-sentence future-work note) |

**Voice patterns from the sharpest recent (2026-12-03) zettels:**

- **Argument-first, contrast-driven:** The strongest records open with a sharp tension
  rather than a feature definition (*"Claude Code, Codex, and the rest are harnesses
  around a model; SASE is a harness around those harnesses..."*, *"Background automation
  shouldn't be an always-on LLM burning tokens in a loop; cheap deterministic job
  scripts..."*, *"Gas Town puts an LLM Mayor in charge of dispatch; SASE pushes
  everything that can be deterministic..."*).
- **Operational payoff over implementation trivia:** Paths (`sase/memory/<web>.md`),
  YAML keys (`web: true`, `roster_loading: on_demand`), and CLI flags belong in
  `## Notes`, not in `claim`.
- **Natural multi-sentence budget when bridging concepts:** Single-invariant zettels
  (`a_gate_never_blocks_an_agent`, `plan_mode_is_a_gate`) land in 1 sentence (120–140
  chars). Multi-part zettels that introduce a mechanism plus two applications — like
  this record, which has to introduce *memory webs* plus both *glossary* and
  *decisions* — naturally take **2–3 tight sentences (~380–485 chars)** so none of the
  three ideas gets hand-waved.

---

## 2. Placement in the `🧠 Memory` Narrative Arc

Because `sase_blog_zettel.md` sets `walk_by: section` and `index_group_by: section`, a
reader (and Bryan while walking `[n`/`]n`) encounters the **Memory** section in exact
order:

1. **`memory.md` (*AGENTS.md Files are Not Enough*):**
   > *"AGENTS.md files are not enough. SASE adds structure to agentic memory."*
   (Plus the `## Notes` confession: *"I've implemented memory every wrong way possible,
   so I have to be converging on a solution soon, right?... Right?!"*)
2. **`glossary_and_decisions_memory_webs.md` (*Glossary and Decisions Memory Webs*):**
   **This record.** Must pick up directly from record #1 without redundantly re-arguing
   that `AGENTS.md` isn't enough; it answers *"what structure actually worked?"*
3. **`skills_should_be_procedural_memories.md` (*Skills should be Procedural Memories*):**
   > *"One decision (mistake?) I made early on when implementing memory was to build
   > on-top of standardized agent CLI practices as much as possible. Skills fell into
   > this category hard."*
4. **Related future record (`memory_and_docs_are_the_same.md`, `section: future`):**
   > *"Audited reads and gated writes are the appropriate abstraction for memory, but
   > recent research suggests that documentation alone can be sufficient in favor of
   > agent instruction files. A unification of the memory/docs management policies might
   > also have the benefit of solving the stale docs problem."*

Notice also what Bryan *did not* spin off into separate records from the 2026-11-25
album-additions review (*Mechanism Follows Corpus* and *Decision Records Are Memory*):
he folded the constructive memory story into **this one record**. That makes it even
more important that the `claim` gives both the `glossary` web and the `decisions` web
their real weight while staying focused on one unified thesis.

---

## 3. Architectural Truth and Live Evidence from `sase` and `bob-cli`

Any claim published in the blog post should rest on verifiable facts from the system as
shipped on 2026-12-03. Five SASE decisions (`decisions:corpus-before-mechanism`,
`decisions:memory-webs`, `decisions:webs-render-in-their-own-section`,
`decisions:memory-links-are-authored`, `decisions:rosters-load-on-demand`) and one
`bob-cli` decision (`decisions:decision-rules-are-read-at-planning-time`) govern how
these webs actually work:

### How the Abstraction Earned Its Keep

1. **Extracted from real pain, not speculation (`decisions:corpus-before-mechanism`):**
   SASE built and deleted three speculative retrieval systems in 2026 — keyword-triggered
   dynamic memory (`e8c2f14bb`), episode recall (`37973b8b3`), and `keywords:` metadata
   (`21e1640ee`). Meanwhile, the glossary note moved between core and reference tiers
   four separate times because a keyed collection didn't fit either flat-note tier. On
   2026-08-24 (`0adb544096`, `df956212be`), SASE extracted the **memory web** pattern
   and proved it immediately with two real corpora (`glossary` and `decisions`).
2. **One uniform shape, never inlining strand bodies (`decisions:memory-webs`,
   `decisions:webs-render-in-their-own-section`):** A memory web is a flat descriptor
   note (`sase/memory/<web>.md`) plus a sibling directory of small, keyword-addressed
   strand files (`sase/memory/<web>/<slug>.md`), rendered in its own `## Memory Webs`
   section. Strand bodies never inline into `AGENTS.md` or per-invocation bundles;
   agents fetch them explicitly through `sase memory read <web>:<keyword> -r "<why>"`.
3. **Why `glossary` and `decisions` form a complementary pair:**
   - **Glossary (`glossary`) = what things mean.** Uses an always-loaded inline term
     roster (`**GLOSSARY TERMS:** ...`) so agents see the full vocabulary every turn at
     tiny token cost, paired with `link_reference: implicit` + `link_rendering: inline`
     so looking up any term automatically walks the transitive closure of every term its
     definition depends on (printing shared dependencies once per batch).
   - **Decisions (`decisions`) = why things are that way.** Holds immutable ADR strands
     (*Claim, Why / rejected alternatives, Cost, Reopens when*) with explicit
     `[[target]]` links and non-destructive supersession marks (`metadata.status` +
     `superseded_by` + back-links — annotated, never edited in place or hidden). Uses
     `roster_loading: on_demand` (`sase memory read roster:decisions`) so the full list
     stays out of ambient turn context and is consulted before planning, research, or
     architectural changes in governed domains.

### Live Scale and Telemetry (Measured 2026-12-03)

The strongest proof that this isn't a SASE-only toy is `bob-cli` — Bryan's second large
SASE-managed repository — where the two webs actually saw heavier traffic and pushed the
design to its next evolution:

| Metric (live 2026-12-03) | `sase` | `bob-cli` | Combined |
| --- | ---: | ---: | ---: |
| Active `glossary` strands | 73 | 76 | **149** |
| Audited `glossary:*` reads | 2,092 | 7,149 | **9,241** |
| Active `decisions` strands | 32 | 106 | **138** |
| Audited `decisions:*` reads | 681 | 6,343 | **7,024** |
| Audited `roster:decisions` reads (since 2026-11-25) | 36 (30 agents) | 498 (310 agents) | **534** |
| `task_types` reads (for comparison) | 41 | 61 | 102 |

**The scaling stress test (`decisions:rosters-load-on-demand`):** Before on-demand
rosters shipped on 2026-11-25, `bob-cli`'s `decisions` web (growing ~30 records/month
from its 2026-09-30 launch of 3 records) reached 77 records and consumed **25,641 B
(69%)** of `bob-cli`'s root instruction bundle — overflowing Codex's 32,768 B cap by
4,516 B and forcing compaction on every turn (`sase`'s 31-record roster was 8,408 B,
38% of its root bundle). Switching `decisions` to `roster_loading: on_demand` shrank
`sase`'s `AGENTS.md` from **21,076 B → 13,868 B** and `bob-cli`'s decisions section from
**19,095 B → 1,775 B** (bringing `bob-cli`'s Codex bundle from 30,954 B compacted down
to 14,031 B uncompacted) while preserving full catalog access via audited
`roster:decisions` reads.

**Bonus single-source-of-truth payoff (good for `## Notes`):** Since 2026-10-15
(`a1dd710acd`), `tools/render_glossary` and `tools/render_design_decisions` also compile
both webs directly into public `sase.sh` reference docs (`docs/reference/glossary.md`,
`docs/_includes/abbreviations.md` hover tooltips, and
`docs/reference/design-decisions.md`), keeping agent memory and human docs in lockstep.

---

## 4. Candidate Comparison and Tradeoffs

Four distinct formulations were evaluated against five criteria: (1) carries one unified
thesis rather than a feature list, (2) explains *memory webs*, *glossary*, and
*decisions* without assuming SASE-internal jargon, (3) flows naturally after `memory.md`,
(4) avoids overclaiming (e.g., acknowledges planning/design scope without falsely saying
"only planners"), and (5) stays crisp and clean on Bob's Record Card, `[!records]`
callout, and Base table.

| Option | Length | Strengths | Weakness |
| --- | --- | --- | --- |
| **A. Two-sentence minimal:** *"A project's vocabulary and architectural history are too big to inline into AGENTS.md and too costly to let agents guess, so SASE stores both as memory webs of small, cross-linked strands read on demand. The glossary web stops naming drift by pulling in dependent terms automatically, while the decisions web stops agents from re-litigating settled choices with immutable ADRs."* | 2 sent., 392 chars | Compact, tightest fit in the Base table. | Sentence 1 is a 215-char run-on; omits *audited reads* and the *on-demand roster* distinction that makes a 100+ ADR catalog actually scale. |
| **B. Corpus-history lead:** *"After deleting three speculative memory-retrieval schemes, SASE converged on memory webs — lightweight rosters over small, cross-linked strands fetched through audited reads. Two webs proved the pattern: a glossary that pulls in dependent terms automatically to stop naming drift, and a decisions web of immutable ADRs whose roster loads on demand so agents stop re-litigating settled choices."* | 2 sent., 392 chars | Great autobiographical hook (ties to `corpus-before-mechanism` and the `memory.md` joke). | Leads with past mistakes instead of the core reader problem (context bloat vs. guessing); overlaps heavily with `memory.md`'s confession note. |
| **C. Three-sentence tension → mechanism → dual payoff (Recommended):** *"A project's vocabulary and architectural history are too big to inline into AGENTS.md and too costly to let agents guess. SASE stores both as memory webs: lightweight rosters over small, cross-linked strands fetched on demand through audited reads. The glossary web stops naming drift by pulling in dependent terms automatically; the decisions web stops agents from re-litigating settled choices with immutable ADRs whose roster stays out of context until planning or design work."* | 3 sent., 482 chars | Crisp 3-beat rhythm; defines every SASE term (*memory webs*, *rosters*, *strands*) in place; sharp parallel contrast between the two webs; accurately reflects `roster_loading: on_demand` without leaking SASE-internal "researcher" jargon; zero escaping hazards in Bob. | Slightly longer than the album's p90 (299 chars), though well under the max (620 chars) and justified by covering three coupled concepts in one zettel. |
| **D. Shorter 3-sentence trim:** *"A project's vocabulary and past decisions are too big to inline into AGENTS.md and too costly to let agents guess. SASE models both as memory webs: small, cross-linked strands fetched through audited reads, never inlined. Glossary lookups pull in dependent terms automatically to stop naming drift, while immutable decision records keep an on-demand roster so agents stop re-litigating settled choices."* | 3 sent., 401 chars | ~80 chars shorter than C. | Repeats "decisions" across S1 and S3; drops "rosters" from S2 so "on-demand roster" in S3 arrives without setup; doesn't tell the reader *when* the on-demand roster loads. |

### Why Option C Wins

1. **Zero jargon friction for launch-post readers:** Introducing *lightweight rosters*
   and *small, cross-linked strands* in Sentence 2 makes Sentence 3's *whose roster stays
   out of context until planning or design work* click immediately — without dumping
   file paths (`sase/memory/<web>.md`) or config keys (`roster_loading: on_demand`).
2. **Exact alignment with both failure modes and both SASE mechanisms:** Every single
   clause maps to a shipped, verified invariant:
   - *too big to inline / too costly to guess* → `bob-cli` 69% bundle bloat vs. naming
     drift & re-litigation.
   - *lightweight rosters over small, cross-linked strands fetched on demand through
     audited reads* → `decisions:memory-webs`, `decisions:webs-render-in-their-own-section`,
     `decisions:memory-links-are-authored`, and `sase memory read` audit logs.
   - *glossary pulls in dependent terms automatically* → `link_reference: implicit` +
     `link_rendering: inline` transitive closure.
   - *decisions holds immutable ADRs whose roster stays out of context until planning or
     design work* → immutable ADR strands with supersession annotations +
     `decisions:rosters-load-on-demand` + `decisions:decision-rules-are-read-at-planning-time`.
3. **Clean separation between `claim` and `## Notes`:** The claim states the enduring
   thesis; the supporting numbers and stories belong in dated `## Notes` on the record
   when you draft it:
   - *Live proof across two repos (Dec 2026):* `sase` (73 glossary / 32 decisions) and
     `bob-cli` (76 glossary / 106 decisions) — over 16,200 audited strand reads and 534
     audited `roster:decisions` reads.
   - *The `bob-cli` scaling story:* decisions grew ~30/month to 69% of the root bundle
     and broke Codex's 32 KiB cap, forcing on-demand rosters (19 KB → 1.8 KB).
   - *Corpus before mechanism:* three speculative retrieval schemes built and deleted
     before memory webs were extracted from the glossary's four tier-bounces.
   - *Bonus bridge to `memory_and_docs_are_the_same`:* both webs also generate public
     `docs/reference/glossary.md` (with hover tooltips) and
     `docs/reference/design-decisions.md`.
4. **Bob formatting hygiene:** Single-line, plain ASCII punctuation (apostrophe, colon,
   semicolon, period), zero backticks or raw Markdown markers, zero embedded double
   quotes — drops cleanly into `claim: "..."` and renders identically across Record
   Card, `[!records]`, and `.base` tables.

---

## Recommended `claim` Value

```text
A project's vocabulary and architectural history are too big to inline into AGENTS.md and too costly to let agents guess. SASE stores both as memory webs: lightweight rosters over small, cross-linked strands fetched on demand through audited reads. The glossary web stops naming drift by pulling in dependent terms automatically; the decisions web stops agents from re-litigating settled choices with immutable ADRs whose roster stays out of context until planning or design work.
```
