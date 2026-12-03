# Glossary and Decisions Memory Webs — Claim Research

Researcher: mus (`__mus`)
Date: 2026-12-03
Target note: `~/bob/sase_blog_zettel/glossary_and_decisions_memory_webs.md`
Current frontmatter: `claim: "..."`, `section: memory`, `title: "Glossary and Decisions Memory Webs"`,
neighbors `memory` (`AGENTS.md Files are Not Enough`) → this note → `skills_should_be_procedural_memories`.

## 1. Question

Write 1–4 sentences for the `claim` field of the `glossary_and_decisions_memory_webs` record note,
informed by the `bob-cli` project's SASE glossary memory web and the SASE memory-web machinery.

## 2. Sources consulted (independent — no peer reports read)

- Target + neighbors in `~/bob/sase_blog_zettel/`:
  `glossary_and_decisions_memory_webs.md`, `memory.md`,
  `skills_should_be_procedural_memories.md`, plus full-directory scan of all
  `~/bob/sase_blog_zettel/*.md` claim values for style calibration (≈40 records).
- SASE canonical memory via audited reads (`sase memory read`):
  - `roster:decisions`, `roster:glossary` (catalogs: 32 decisions, 73 glossary terms).
  - `glossary:memory-web`, `glossary:memory-strand`, `glossary:strand-keyword`,
    `glossary:macro-memory`, `glossary:core-memory`, `glossary:reference-memory`.
  - `decisions:memory-webs`, `decisions:webs-render-in-their-own-section`,
    `decisions:rosters-load-on-demand`, `decisions:memory-links-are-authored`,
    `decisions:corpus-before-mechanism`.
- On-disk descriptors (read as ground truth for frontmatter/shape):
  - `sase/memory/glossary.md` (`web: true`, `roster: inline`, `strand_noun: term`,
    `link_reference: implicit`, `link_rendering: inline`).
  - `sase/memory/decisions.md` (`web: true`, `roster: list`, `strand_noun: decision`,
    `roster_loading: on_demand`, `roster_read_when:` ×3).
  - `sase/memory/decisions/` (32 strand files, e.g. `memory-webs.md`,
    `rosters-load-on-demand.md`, `webs-render-in-their-own-section.md`,
    `memory-links-are-authored.md`, `corpus-before-mechanism.md`).
  - `sase/memory/glossary/` (73 strand files, e.g. `memory-web.md`,
    `memory-strand.md`, `strand-keyword.md`, `core-memory.md`,
    `reference-memory.md`, `stitch.md`).
- Workspace projection: `AGENTS.md` §3 "Memory Webs", §3.1 "Decisions (decisions)",
  §3.2 "Glossary Terms (glossary)", §3.3 "Task Bead Types (task_types)".
- Cross-project parallel via `sase repo open bob-cli`:
  `<bob-cli>/sase/memory/glossary.md` + `<bob-cli>/sase/memory/glossary/` vs.
  `<bob-cli>/sase/memory/decisions.md` + `<bob-cli>/sase/memory/decisions/`.
  bob-cli glossary carries its own domain vocabulary (e.g. `Bank Card`, `Pomodoro`,
  `Task Dependency Link`, `Record Note`, `Reference Note`) — proof the web shape is
  per-project, not a single shared dictionary.

## 3. What the two webs are

### 3.1 Glossary web — the shared vocabulary

- Shape: one flat descriptor `sase/memory/<web>.md` (`sase/memory/glossary.md`)
  plus a sibling strand directory `sase/memory/glossary/<slug>.md` (73 files).
- Addressing: `keyword:` + `aliases:` distinct from filename slug; read as
  `sase memory read <web>:<keyword>`, e.g. `sase memory read glossary:stitch -r "<why>"`.
- Rendering: descriptor body always renders in the generated document's "Memory Webs"
  section (§3.2); strand bodies never inline — fetched on demand. `link_reference: implicit`
  means every term a body mentions is treated as a link.
- Batching rule from the descriptor: pass every needed term in one command —
  shared dependencies print once, so one batched read costs far fewer tokens than
  one read per term.
- Canonical definitions grounding this report:
  - `glossary:memory-web`: "a keyed note collection: one flat descriptor note
    (`sase/memory/<web>.md`, marked `web: true`) plus a sibling directory of strand files."
  - `glossary:memory-strand`: "One note inside a Memory Web, stored at
    `sase/memory/<web>/<slug>.md`. A strand body is never inlined into a generated
    document; it is fetched on demand by Strand Keyword."
  - `glossary:core-memory` vs `glossary:reference-memory`: `type: core` inlines into
    `AGENTS.md` and every provider shim; `type: reference` is named with a description
    and fetched explicitly through an audited `sase memory read`.
- Why it matters for the blog: without it, 70+ overloaded words (`agent`, `turn`,
  `session`, `gate`, `monitor`, `patch`, `stitch`, `macro`, `workspace`, `project`)
  drift per model and per turn. The web pins them down once.

### 3.2 Decisions web — the durable reasoning

- Shape: same web shape (`sase/memory/decisions.md` + `sase/memory/decisions/<slug>.md`,
  32 records). Descriptor from `sase repo` checkout Lite:
  `strand_noun: decision`, `roster: list`, `roster_loading: on_demand`.
- Record contract (from `AGENTS.md` §3.1 / `sase/memory/decisions.md` body):
  not a design doc or subsystem overview (those go stale); immutable once accepted —
  course changes get a new record marked `superseded_by` plus a `[[...]]` back-link,
  never an in-place edit. Each record states claim, why over credible alternatives,
  cost, and the reopen condition.
- Key records for this claim:
  - `decisions:memory-webs` — a keyed collection is descriptor + independently
    addressable strands, read as `sase memory read <web>:<keyword>`; ships only with
    three proven corpora (decisions, task types, migrated glossary) per
    `decisions:corpus-before-mechanism`.
  - `decisions:webs-render-in-their-own-section` — kind, not `type:`, decides placement;
    every web descriptor renders as its own subsection of a dedicated Memory Webs section
    between core and reference memory; strand bodies never inline.
  - `decisions:rosters-load-on-demand` — a web may set `roster_loading: on_demand` to
    replace its generated roster with a pointer to `sase memory read roster:<web>`.
    Motivation is quantified: at `df9ce4ef55` the sase decisions section was
    8,408 B (38% of root bundle) and bob-cli's was 25,641 B (69% of its bundle);
    bob-cli's Codex bundle was 4.5 KB over its 32,768 B cap so compaction ran every turn.
    After adoption: sase `AGENTS.md` 21,076 B → 13,868 B; bob-cli decisions section
    19,095 B → 1,775 B; Codex bundle 30,954 B (compacted) → 14,031 B (uncompacted).
    Researchers make 78% of decision reads; bare `sase memory read decisions` printed
    ~69 KB by accident.
  - `decisions:memory-links-are-authored` — files declare link detection/rendering and
    author `[[target]]` / `![[target]]` inline; retires the "no parallel link syntax"
    clause of `memory-webs`.
  - `decisions:corpus-before-mechanism` — no retrieval/linking machinery ahead of a
    corpus that demonstrably needs it (keyword-triggered dynamic memory built
    2026-04-12 removed 2026-05-31 `e8c2f14bb`; episode-recall built 2026-05-23 removed
    2026-06-15 `37973b8b3`; `keywords:` metadata removed 2026-07-13 `21e1640ee`).
- Why it matters for the blog: decisions stop re-litigation. Agents (and readers)
  inherit why a choice won, what it costs, and what would reopen it — without
  re-deriving it each turn.

### 3.3 The shared mechanism (the actual "memory webs" point)

Both webs are instances of one shape (`decisions:memory-webs` + `glossary:memory-web`):

```text
sase/memory/<web>.md  (descriptor, web: true, always rendered in Memory Webs section)
sase/memory/<web>/<slug>.md  (strands, never inlined, read as <web>:<keyword>)
roster: inline (glossary, 73 terms) vs roster_loading: on_demand (decisions, 32 records)
```

That is the sentence-level insight the claim must carry: vocabulary and reasoning are
the same storage/retrieval trick applied to two corpora.

### 3.4 bob-cli parallel

`sase repo open bob-cli` shows the web shape is portable: bob-cli's
`sase/memory/glossary.md` has identical frontmatter keys (`web: true`,
`roster: inline`, `strand_noun: term`) but a wholly different roster — its own product
language (`Album Card`, `Bank Card`, `Capture Panel`, `Pomodoro`, `Task Decay`, …).
So the claim should not say "the glossary" as if there were one; it should say SASE
gives each project its own glossary web plus a decisions web, both on the same
descriptor-plus-strands machinery.

### 3.5 Zettel context and house style

- Section arc: `memory` ("AGENTS.md files are not enough. SASE adds structure to
  agentic memory.") → this note (`section: memory`) → `skills_should_be_procedural_memories`
  ("Skills are just … procedural [memory]"). This note must name the structure:
  webs of terms + webs of decisions.
- Observed claim style across ~40 `sase_blog_zettel/*.md` records: 1–2 sentences,
  plain-spoken, first- or third-person, blog-dek tone; no jargon dumps, no stats in
  the claim itself (stats live in `## Notes`/draft). Examples:
  - `memory.md`: "AGENTS.md files are not enough. SASE adds structure to agentic memory."
  - `a_gate_never_blocks_an_agent.md`: "Creating a gate ends the agent's turn; the host
    owns the wait, so a human checkpoint never holds a live model or a runner slot hostage."
  - `agents_are_single_turn.md`: "A SASE agent run is exactly one provider turn; anything
    longer … is a mechanical handoff to a new turn, never an agent promising to resume."
  - `one_workspace_per_agent.md`: "Every agent gets its own workspace … This adds an extra
    layer of isolation … but comes at an infrastructure cost …"
- Implication: the winning claim is 2–3 sentences, names both webs and the mechanism
  once, states the payoff (shared language + inherited reasoning without per-turn cost),
  and leaves numbers (73/32, byte savings, `roster:<web>`) to the note body.

## 4. Candidate claims considered

1. Minimal (mirrors `memory.md` cadence):
   "Flat AGENTS.md files can't hold a vocabulary and a history. SASE stores both as
   memory webs — a glossary web for what words mean and a decisions web for why choices
   were made — each read on demand instead of inlined every turn."
2. Mechanism-forward:
   "A memory web is one descriptor plus a directory of strands, addressed as
   `web:keyword` and read only when needed. SASE uses that shape twice: the glossary web
   pins down 70+ overloaded terms, and the decisions web keeps 30+ immutable records of
   claim, alternatives, cost, and reopen condition."
3. Payoff-forward:
   "Shared language and shared reasoning are both memory. The glossary and decisions webs
   give every agent the same 70+ terms and the same 30+ past decisions — precise vocabulary
   plus durable rationale — without paying for either on turns that don't need them."
4. Blog-voice (first-person, matches author's "I implemented memory every wrong way" note):
   "I stopped stuffing vocabulary and history into AGENTS.md. Now each lives in its own
   memory web — glossary for what terms mean, decisions for why choices won — so agents
   share language and reasoning on demand instead of re-deriving them every turn."

Option 3 generalizes best across sase and bob-cli (each project gets its own webs) and
fits the 1–4 sentence brief without jargon (`web:keyword`, byte counts) that neighboring
claims avoid. Option 2's mechanism detail belongs in the note body. Option 4's "I" is
authentic but narrows a structural point to autobiography; the neighbors mix voices, so
third-person is safer for this structural note.

## 5. Recommendation

Adopt a two-sentence claim: sentence one names the two webs and their shared mechanism;
sentence two states the payoff (no per-turn cost, no re-litigation/drift). Keep
counts approximate ("70+" / "30+") so the claim survives roster growth; put exact
counts (73 terms, 32 decisions), the `roster:<web>` / `<web>:<keyword>` addressing, and
the byte-saving evidence in the note body. Place it in the `claim` frontmatter field,
leaving `status: seed` and `section: memory` untouched.

Best single recommended `claim` value:

```text
Shared language and shared reasoning are both memory webs — one descriptor plus on-demand strands. The glossary web pins down what 70+ SASE terms mean, and the decisions web records why 30+ architectural choices won, so every agent inherits precise vocabulary and past reasoning without paying for either on turns that don't need them.
```
