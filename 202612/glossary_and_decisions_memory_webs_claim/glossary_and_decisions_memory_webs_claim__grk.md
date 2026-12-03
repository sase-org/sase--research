# Claim for `glossary_and_decisions_memory_webs`

**Date:** 2026-12-03
**Question:** What `claim` value should the seed zettel `~/bob/sase_blog_zettel/glossary_and_decisions_memory_webs.md` carry?
**Snapshot:** sase `glossary` 73 strands (inline roster), `decisions` 32 strands (list, on demand); bob-cli `glossary` 76 strands (inline roster), `decisions` 104 strands (list, on demand). Album `sase_blog_zettel` (47 seed records). Neighboring memory-section claims already filled.

---

## Bottom line

The claim is not a spec summary. It is the durable thesis of one album record: a topic-sized piece of the SASE post, in Bryan's voice, shown as the blurb after the title in the generated album index. The outline of the post can move; this sentence should still be true.

This zettel sits between two already-written claims:

1. Parent: *AGENTS.md files are not enough. SASE adds structure to agentic memory.*
2. This record: name that structure, for these two collections.
3. Next: *One decision (mistake?) I made early on when implementing memory was to build on-top of standardized agent CLI practices as much as possible. Skills fell into this category hard.*

The payload that is still unsaid is **why glossary and decisions belong in one zettel**: they are two jobs — look up a term, cite a decision — on the same prompt shape. Names sit in every agent turn. A definition or a decision is fetched by keyword only when the work needs it.

**Recommended `claim` value:**

```
Agents look up terms and cite decisions through the same shape: the names sit in every prompt, and a definition or a decision is fetched by keyword only when the work needs it.
```

---

## What the `claim` field is for

The parent album (`sase_blog_zettel.md`) states the contract in its summary: *Topic-sized pieces of my SASE posts, one claim per record, in my own voice.* `claim` is a required free-text field and an index facet. The generated Records callout prints `Title — status · claim`, so the sentence is the blurb under the title, not a hidden YAML note.

Bob-cli's glossary is the right lens for that contract. A **Record Note** is a durable item in an **Album Note**'s folder; schema-defined fields hold facts about the item; the album index catalogs those facts. This zettel *is* such a record. The claim is the fact. Optional `## Notes` can hold dated observations later. The drafting research (`lib/chat/sase_blog_drafting_in_records.md`) is stricter still: *one record per topic/claim, never one per outline section. The outline is explicitly unstable; claims are not. A section can draw on several records, and a record can feed one paragraph or nothing.*

The manuscript (`sase_blog_contents.md`) still has `### 1.5 What is a "memory"?` as TODO. This record should be able to become one paragraph of that section, or to be dropped, without rewriting the album.

Implications for the sentence:

- It has to stand after the title *Glossary and Decisions Memory Webs* without repeating it.
- One dense sentence, or two short ones, matches the December 3 claims that already work in the index (gate 26 words, single-turn 34, meta-harness 41). The placeholder `"..."` is 1 word; the parent memory claim is 11; this one should land in the 25–40 word band.
- Present tense, concrete mechanism, a so-what. Hedging, file paths, frontmatter keys, and byte counts belong in this report, not in the album blurb.
- Do not steal the next zettel (skills as procedural memory) or the future-work zettel *Memory and Docs are the Same* (unifying memory writes with docs).

---

## What the two webs actually are

A memory web is a third kind of memory, beside core notes (always inlined) and reference notes (named, body on demand). Kind decides placement: the descriptor body always renders in a dedicated Memory Webs section; a strand body never inlines. Address a strand as `sase memory read <web>:<keyword>`. That is `decisions:memory-webs`, as later scoped by `decisions:webs-render-in-their-own-section` (descriptors are not core/reference notes) and `decisions:rosters-load-on-demand` (a roster may leave the standing prompt).

The two flagship webs use that shape for different jobs:

| | Glossary | Decisions |
| --- | --- | --- |
| Job | Look up a term, and the terms it depends on | Cite an immutable claim before planning or changing behavior |
| Strand | Short definition, aliases, mention-closure | Claim / Why / Cost / Reopens when; never edited in place |
| Roster in the prompt | Inline names (cheap discovery index) | On-demand pointer (the list of summaries got expensive) |
| sase now | 73 terms | 32 records |
| bob-cli now | 76 terms | 104 records |

bob-cli's glossary is the existence proof the user pointed at. It is not SASE jargon. It is Bob's product language: Album Note, Record Note, Pomodoro, Task Decay, Capture, Walker Footer. Agents have to use those words correctly. Mention-closure is why a batched `sase memory read glossary:Record Note` also prints Album Note: the definition is not usable without the terms it names.

bob-cli's decisions web is the scale proof. At the on-demand-roster research (`research:202611/on_demand_web_rosters/on_demand_web_rosters.md`) that roster was 69% of bob-cli's root bundle and already over Codex's 32 KiB cap. The reopen clause of `decisions:webs-render-in-their-own-section` had been waiting for exactly that corpus. Glossary names stayed inline because they are cheap; decision summaries left the standing prompt because they are not.

The August 2026 research that named the pattern (`research:202608/glossary_to_memory_webs/glossary_to_memory_webs.md`) measured 34 sase glossary terms and 4 bob-cli terms, and warned that the honest failure mode was a decisions web that stalled at six ADRs. Both collections grew instead. The web shape is how they grew without dumping either body into `AGENTS.md`.

The same git-native corpus also generates human docs (`docs/reference/glossary.md`, `docs/reference/design-decisions.md`). That dual projection is real, and it is the seed of the *Memory and Docs are the Same* zettel. This claim should not take that job.

**Reader question:** How do glossary and decisions share a shape?

**Caption:** A glossary of terms to look up and a ledger of decisions to cite both keep names in every agent prompt and fetch a body by keyword only when the work needs it.

```mermaid
---
title: "How do glossary and decisions share a shape?"
accTitle: "Glossary and decisions memory webs"
accDescr: "A glossary of terms to look up and a ledger of decisions to cite both keep names in every agent prompt and fetch a body by keyword only when the work needs it."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  G["`**Glossary**<br/>Look up a term`"]
  D["`**Decisions**<br/>Cite a claim`"]
  W["`**Memory web**<br/>One shared shape`"]
  I["`**Names in every prompt**`"]
  B["`**Body fetched by keyword**`"]
  G --> W
  D --> W
  W --> I
  W --> B
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class G,D focus
  class W decision
  class I,B outcome
```

Rendered size: 560.3 × 342 px; fit scale 100%. Mermaid CLI 12.0.0, PDF-mirroring config.

![How glossary and decisions share a shape](figure.png)

---

## Voice: match the December 3 claims, not the early seeds

The album asks for Bryan's own voice. That is not a standing invitation to first person. The claims written today that already work as index blurbs are product sentences in his register: present tense, a semicolon or em-dash, a mechanism, and a consequence.

- Gate: *Creating a gate ends the agent's turn; the host owns the wait, so a human checkpoint never holds a live model or a runner slot hostage.*
- Single-turn: *A SASE agent run is exactly one provider turn; anything longer — waiting, monitoring, planning, asking me a question — is a mechanical handoff to a new turn, never an agent promising to resume.*
- Meta-harness: *Claude Code, Codex, and the rest are harnesses around a model; SASE is a harness around those harnesses — …*

The parent memory zettel is the same register, shorter: two punches, no "I". The skills zettel is first-person memoir on purpose, because the point is a mistake. This middle record is the mechanism that exists and works. Product voice keeps the arc as *structure promised → structure named → skills regret*.

`decisions:corpus-before-mechanism` is the hidden plot and should stay hidden in the claim. The blog can tell "I built retrieval three times and deleted it" in notes or in a later paragraph. The claim itself should be the shape that survived, not the autopsy.

---

## Rejected claim shapes

These fail one of the constraints above.

**Title echo.** *SASE has glossary and decisions memory webs.* The album index would read the title twice.

**Spec dump.** *A keyed collection is a descriptor plus a sibling strand directory, addressed web:keyword, with roster_loading: on_demand for decisions.* True, and unusable as a blog blurb.

**Byte-count flex.** *bob-cli's decisions roster was 69% of the bundle.* Evidence for this report; trivia in the album.

**AGENTS.md reprise.** *A glossary and a decisions ledger cannot live as one AGENTS.md dump.* The parent record already spent that bullet. This one should name the replacement.

**Docs steal.** *The same corpus generates AGENTS.md and the human glossary.* That is the future-work zettel.

**Skills steal.** *Skills should have been a memory web too.* That is the next record.

**First-person origin story.** *I stopped dumping the glossary and the decisions ledger into AGENTS.md.* Fine as a later `## Notes` bullet; weaker as the index blurb, and it re-litigates the parent.

**"Token budget."** Accurate and insider. "Names sit in every prompt" is the same fact in blog English.

---

## Runners-up

If the recommended sentence feels too cool, these keep the same facts in a slightly different register.

**Two-sentence, continues the parent (38 words):**

```
A glossary and a decisions ledger grow too large to dump into AGENTS.md. Each is a memory web: names sit in every prompt, and an agent fetches a definition or a decision by keyword only when the work needs it.
```

Use this if Wave 3 is drafted so the parent claim is no longer adjacent in the manuscript. It is redundant in the album as it stands.

**Grow-as-so-what (33 words):**

```
The glossary and the decisions ledger are memory webs so they can grow: every agent sees the names, and fetches a term or a decision by keyword only when the work needs it.
```

Strong so-what, but it repeats the title's nouns and "memory webs".

**Look-up / cite, named (40 words):**

```
A glossary of terms you look up and a ledger of decisions you cite share one shape: the names sit in every prompt, and an agent fetches a definition or a decision by keyword only when the work needs it.
```

The second-person "you" is slightly off: the readers of the webs are agents. The recommended sentence keeps the two jobs and gives the fetching to the agent.

---

## Why the recommended sentence

*Agents look up terms and cite decisions through the same shape: the names sit in every prompt, and a definition or a decision is fetched by keyword only when the work needs it.*

- **33 words**, one sentence, colon-split the way the gate and single-turn claims use a semicolon or em-dash.
- After the title, the new information is the two jobs (look up / cite) and the prompt shape (names always, body by keyword). The title already supplied "glossary", "decisions", and "memory webs", so the sentence does not spend words repeating those names as a definition.
- True of both projects. bob-cli's 76-term product glossary and 104-record decisions ledger are the evidence; they do not need to appear in the blurb.
- Leaves skills, docs-unification, retrieval autopsies, and `roster_loading` to the records that own them.
- Can become the opening of §1.5, or nothing, without forcing the outline.

YAML for the record (quoted because of the colon):

```yaml
claim: "Agents look up terms and cite decisions through the same shape: the names sit in every prompt, and a definition or a decision is fetched by keyword only when the work needs it."
```

---

## Sources

- Album and record: `~/bob/sase_blog_zettel.md`, `~/bob/sase_blog_zettel/glossary_and_decisions_memory_webs.md`, neighbors `memory.md` and `skills_should_be_procedural_memories.md`; bob-cli glossary strands `glossary:Record Note`, `glossary:Album Note`.
- Drafting rule: `~/bob/lib/chat/sase_blog_drafting_in_records.md`; manuscript hole `~/bob/sase_blog_contents.md` §1.5.
- Governing decisions (audited reads): `decisions:memory-webs`, `decisions:webs-render-in-their-own-section`, `decisions:memory-links-are-authored`, `decisions:rosters-load-on-demand`, `decisions:corpus-before-mechanism`.
- Glossary terms (audited reads, depth 0): Memory Web, Memory Strand, Core Memory, Reference Memory, Strand Keyword, Macro Memory, Instruction Bundle.
- Live catalogs: `sase memory web list` on sase and on the opened bob-cli checkout.
- Prior research (audited): `research:202608/glossary_to_memory_webs/glossary_to_memory_webs.md`; `research:202611/on_demand_web_rosters/on_demand_web_rosters.md`.
- Human projection of the same corpus: `docs/reference/glossary.md`, `docs/reference/design-decisions.md`.

Library check: 0 of 2 URL candidates already in the library (0 finished). *Beyond the Agent Harness* is already in the library (queued, parent `sase_blog`); this claim does not depend on it.

---

## Recommended `claim` value

```
Agents look up terms and cite decisions through the same shape: the names sit in every prompt, and a definition or a decision is fetched by keyword only when the work needs it.
```
