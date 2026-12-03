# A claim for “Glossary and Decisions Memory Webs”

Independent research by **cdx**, 2026-12-03. Target: the `claim` value in `~/bob/sase_blog_zettel/glossary_and_decisions_memory_webs.md`. No other report, transcript, summary, or findings from this researcher swarm were consulted. The vault note was inspected through read-only Bob commands and was not modified.

The best claim centers on **shared vocabulary and preserved design reasoning across agent turns**. The glossary answers what the project's words mean. The decisions web explains why the project took a particular course, including its costs and the conditions that would warrant changing course. Memory webs give these two kinds of knowledge a common, addressable form and a standing procedure for consulting them. That combination is more useful to this blog note than a directory-layout description or a general claim that agents need memory.

I recommend three sentences. The first states the value, the second makes the two collections concrete, and the third explains how SASE makes them usable without loading every entry into every prompt. The exact proposed field value is the final code block below.

The note's role and its surrounding argument

Bob's `glossary:record-note` defines a record as an album item whose schema-defined fields hold information about that item. The corresponding `glossary:album-note` establishes that the album owns the schema. Accordingly, `claim` here is a field of this particular writing collection; it is not a universal Bob field with a built-in rhetorical definition.

`bob records show sase_blog_zettel glossary_and_decisions_memory_webs -f json` confirmed the title, `status: seed`, `section: memory`, and current `claim: ...`. The album schema makes Claim required, scalar text. There were no validation findings. The record sits between “AGENTS.md Files are Not Enough,” whose claim already says that SASE adds structure to agentic memory, and “Skills should be Procedural Memories.” This note therefore has a clear job: show what that structure preserves and how it is used. Repeating the preceding note's general memory argument would waste its place in the sequence.

The read-only record report and targeted Dataview query verified the requested field and neighboring claims. They did not expose the target's entire Markdown body, so this recommendation does not assume the note has no additional body observations.

What the project evidence establishes

The SASE memory documentation describes a web as a descriptor plus individually addressable entries, called strands. An agent reads an entry with a selector such as `glossary:memory-web` or `decisions:memory-webs`. The descriptor stays in its instructions; entry bodies are fetched on demand. A glossary roster can be present in the initial instructions, while the decisions roster can be replaced by a pointer and instructions specifying when to read it. This is a concrete retrieval convention, not just a collection of files. Sources: SASE `docs/reference/memory/memory.md`, particularly “Memory Webs” and “Memory Links”; audited reads of `glossary:memory-web`, `glossary:memory-strand`, and `decisions:rosters-load-on-demand`.

The two collections have different editorial obligations. A glossary gives terms precise project meanings and can bring in the other definitions those meanings depend on. Decision records preserve an accepted choice, the reasoning behind it, credible alternatives, costs, and a condition for reconsideration. Accepted decisions are retained when superseded, with their replacement identified. The strongest compact distinction is therefore **meaning and reasoning**, not simply “definitions and rules.” Sources: both projects' generated memory instructions; the audited SASE decisions roster and records; Bob's audited `glossary:record-note` and `glossary:album-note`.

The decision history supplies a concrete example. `decisions:memory-webs` records why the project chose small addressable files over a single large note or a generic database. `decisions:rosters-load-on-demand` later changes how much of a collection appears in the initial instructions, preserving the reason for that change. A future agent can discover both the current arrangement and the constraints that led to it. The two records also show why “decisions prevent reconsideration” would be the wrong message: they preserve the basis for reconsideration.

Context cost is supported, but it should remain the mechanism rather than the entire thesis. The on-demand roster decision reports that SASE's generated AGENTS.md shrank from 21,076 to 13,868 bytes after adoption; Bob's Codex bundle changed from 30,954 bytes after compaction to 14,031 bytes without compaction. These are historical measurements recorded in the decision, not measurements I reproduced, and they do not establish faster task completion or better answers. They do demonstrate a real reason to separate discoverability from loading full content. Source: audited `decisions:rosters-load-on-demand`.

The read protocol is also essential. The documentation explicitly says that `web:keyword` is an addressing form: SASE does not scan a prompt for glossary phrases and automatically inject matching entries. Instructions tell agents when to consult the glossary or decisions roster, and reads are audited. A recorded read shows what was served; it does not prove comprehension or compliance. This is why the proposed wording includes explicit read instructions rather than implying automatic recall. Source: SASE `docs/reference/memory/memory.md`, lines 341–370 at the inspected revision.

How the external literature helps frame the claim

The glossary has a recognizable software-engineering purpose. Martin Fowler describes a common, precise project language grounded in the domain model and refined through use. That supports explaining the glossary as shared vocabulary. It also cautions against implying that agreed meanings can never evolve. The application to successive AI agents is my inference from this established collaboration practice and SASE's delivery mechanism. [Martin Fowler, “Ubiquitous Language.”](https://martinfowler.com/bliki/UbiquitousLanguage.html)

Michael Nygard's original architecture-decision-record essay identifies the problem that decision history solves: newcomers can otherwise accept or reverse a choice without understanding its rationale. He advocates short repository files and retaining superseded decisions. That supports the emphasis on inherited reasoning and deliberate revision. It does not provide an empirical evaluation of SASE or agents. [Michael Nygard, “Documenting Architecture Decisions.”](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

Anthropic's context-engineering guidance describes retaining lightweight references and retrieving content during work, as well as a hybrid of initial instructions and later reads. It also identifies the cost: runtime exploration requires effective tools and guidance. This supports the delivery principle behind memory webs, without establishing that SASE always retrieves the smallest or best possible context. [Anthropic, “Effective context engineering for AI agents.”](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

These sources establish useful antecedents. The defensible SASE contribution to emphasize is their integration into an explicit agent workflow: discoverable collections, addressable entries, links, read instructions, and retained decision history. There is no need to claim SASE invented glossaries, ADRs, or retrieval on demand.

Wording choices and limits

| Wording choice | Reason |
| --- | --- |
| “Successive agents inherit” | States the continuity the mechanism makes possible; it does not imply model training or private internal memory. |
| “Shared vocabulary and design reasoning” | Gives each web a distinct, readily understood purpose. |
| “What would justify revisiting them” | Preserves the flexibility built into decision records. |
| “Explicit instructions for when to read them” | Connects durable storage to actual agent work. |
| “Without loading the entire collection into every prompt” | Accurately describes selective loading without promising perfect relevance or a fixed token saving. |

I would omit “prevents hallucinations,” “agents never repeat mistakes,” and “automatically retrieves exactly what is needed.” None follows from the evidence. Recursive glossary reads can include many related entries, and agents can fail to consult a relevant decision. “Semantic memory” is defensible shorthand for glossary knowledge, but adding a cognitive taxonomy would make this field harder to read and overlap the neighboring skills note. “Institutional memory” captures the general benefit but is less concrete than the two kinds of knowledge named in the recommendation.

For follow-up verification, the inspected SASE checkout was at `dcfe8c6e3b46ac9c95be8dba0c8d4738fd5c2015`; the opened bob-cli checkout was at `834b974815acc88cdd6b9a05c2722b3d963bee68`. Memory was consulted through audited `sase memory read` commands, including the decisions rosters in both projects and SASE's `decisions:memory-webs`, `decisions:webs-render-in-their-own-section`, `decisions:memory-links-are-authored`, `decisions:corpus-before-mechanism`, and `decisions:rosters-load-on-demand`. The first two records contain superseded provisions, so the later decisions and current documentation govern the loading description above. External sources were accessed during this research. No controlled comparison of agent performance was conducted.

The following is the single recommended value, as plain text to place in `claim`:

```text
SASE's glossary and decisions memory webs let successive agents inherit a project's shared vocabulary and design reasoning. Glossary entries define what terms mean; decision records explain why choices were made, what they cost, and what would justify revisiting them. Linked, individually addressable notes and explicit instructions for when to read them make this context available across turns without loading the entire collection into every prompt.
```
