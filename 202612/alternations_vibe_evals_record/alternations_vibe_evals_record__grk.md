# Claim and section for an Alternations zettel

**Date:** 2026-12-04
**Researcher:** grk
**Question:** What `claim` and `section` should the new `~/bob/sase_blog_zettel/` record for Alternations carry?
**Assigned task:** `~/bob/sase_blog.md` `^record-alternations` — *Add record for "Alternations" to "Prompt Macros" section!* (created 2026-12-04, same sitting as `^wait-record`)

---

## Bottom line

The record is a language-primitive zettel, one claim, in Bryan's voice. The title the task already names is **Alternations**. The album section key is **`macros`** (label: Prompt language (macros)). The claim has to survive the outline moving, stand as the album-index blurb after that title, and leave the sibling Wait record and the existing macros/turn neighbors their own sentences.

**Recommended `section`:** `macros`

**Recommended `claim`:**

```text
One prompt does not have to mean one agent. The branches I write expand into a Cartesian product of variant agents launched in parallel, which is how I run vibe evals.
```

31 words, 167 characters. Two short sentences: invariant, then mechanism plus payoff. YAML for the record (quoted because of the colon-free prose still containing a comma; quoting keeps the index copy-paste safe):

```yaml
title: Alternations
status: seed
claim: "One prompt does not have to mean one agent. The branches I write expand into a Cartesian product of variant agents launched in parallel, which is how I run vibe evals."
section: macros
```

---

## What the `claim` field is for

The parent album (`sase_blog_zettel.md`) states the editorial contract in its summary: *Topic-sized pieces of my SASE posts, one claim per record, in my own voice.* `claim` is a required free-text field and an `index_facets` entry. The generated `[!records]` callout prints `Title — 🌱 Seed · <claim>`, so the sentence is the blurb under the title, not a hidden YAML note.

bob-cli's glossary is the right lens for that contract. A **Record Note** (`glossary:record-note`) is a durable item in an **Album Note**'s folder, `type: "[[record]]"`, `parent` linking to the album; schema-defined fields hold facts about the item; optional dated `## Notes` hold observations. The album index catalogs those facts. This zettel *is* such a record. The claim is the fact. `bob albums sync` maintains the walk line and the index; capture uses `@sase_blog_zettel/`. Album tracks (`decisions:album-tracks-are-stored-projections`) are stored projections of these records, so the claim has to read as a clean dek in the record, the index, and any track page.

The drafting research (`lib/chat/sase_blog_drafting_in_records.md`) is stricter still: *one record per topic/claim, never one per outline section. The outline is explicitly unstable; claims are not. A section can draw on several records, and a record can feed one paragraph or nothing.* `sase_blog_contents.md` stays the manuscript. The live spine still has `### 1.1 What is a "prompt language" (macros)?` as TODO, and `^reconcile-sase-blog-contents` plus `^merge-service-plugins` are open the same day as this task — evidence that section chips can move. The claim has to remain true if the paragraph lands in §1.1, is reused in How I Use SASE, or is cut.

Implications for the sentence:

- It has to stand after the title *Alternations* without repeating that noun as a definition.
- One dense sentence, or two short ones, matches the claims that already work as index blurbs. Across 61 live records the median claim is 181 characters, p90 is 302, max is 620. Single-invariant zettels land near 140–200 characters (gate 26 words, this recommendation 31). Two-application mechanisms such as Glossary and Decisions Memory Webs earned 414 characters; this record is one construct, so it should stay in the compact band.
- Present tense, a mechanism, a so-what. File paths, brace syntax, YAML keys, and Cartesian-product edge cases belong in `## Notes` / `## Draft`, not the blurb.
- Formatting hygiene for the index: one line, no backticks, no asterisks, no embedded double quotes, so the blurb renders identically in raw YAML, the `[!records]` callout, and Base views.

---

## Where the record sits

### The assigned home

`^record-alternations` already names the section in album English: **Prompt Macros**. That is the album choice key `macros`, whose label is `📜 Prompt language (macros)`. Four seeds already live there:

| Title | Claim (abridged) |
| --- | --- |
| Agent Control Flow | Coordination with other agents should be specified deterministically in the prompts that launch them. |
| Layers of Prompt Management | Prompts are managed at several layers, from the composer up to complicated macro workflows. |
| Model Alias Pools | The provider/model pair should be specifiable in prompts; a meta-harness should also allow weighted alias pools. |
| The Prompt Composer | I've spent a lot of time polishing the prompt composer... Maybe too much time? |

The same day's `^wait-record` sends **The Wait Directive** to this same section. Fork is already a *turn* record, because continuing a session is topology. Alternations and Wait are the two missing *language* primitives that make Agent Control Flow's thesis concrete: a prompt can express a parallel fan-out and a sequential edge.

Walk order inside `macros` is title order after `walk_by: section`. The title **Alternations** sits after *Agent Control Flow* and before *Layers of Prompt Management* — thesis, then the parallel primitive, then the stack. *The Wait Directive* will sit near *The Prompt Composer* by the same rule. That is a title-sort accident, not a reason to rename the record.

### Neighbors that already own a sentence

These records keep their jobs. The Alternations claim should not spend words on them.

- **Agent Control Flow** (`macros`) — prompts as a coordination language. Alternations is one construct inside that language.
- **Layers of Prompt Management** (`macros`) — the abstraction stack, ending at `#research_swarm`. Alternations sit in the prompt text itself, mid-stack.
- **Model Alias Pools** (`macros`) — choosing a provider/model, and pooling with weights and fallbacks, for *one* agent. Alternations fan *many* agents; `%model` stays single-value and model fan-out is written as branches.
- **The Prompt Composer** (`macros`) — the authoring surface, including `%{}` highlighting and auto-pair. Presentation of the language, not the language.
- **Multi-provider Swarms** (`turn`) — the capability that competing frontier models can swarm one hard task. Alternations are how a one-line prompt *launches* that shape; the swarm record owns the "labs have not fully explored this" sentence.
- **The Fork Macro** (`turn`) — continue a named session/turn. Session topology.
- **Evals** (`future`) — "SASE lacks any agent evals at the moment." Formal evals stay future. Informal comparison via alternations is the present-tense cousin, and it belongs on this record now that Bryan filed a dedicated capture.
- **Research Swarms** (`how_i_use_sase`) — the personal progression that ends at multi-provider research swarms. Practice, not syntax.
- **Subagents Are Not Enough** / **Turn, Session, Clan, Tribe** (`turn`) — why the social topology exists. Alternations *produce* several agents; they do not name the hierarchy.

Round-2 album research (`research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md`) parked "vibe evals" as a note on `evals` and offered Wait as a note on `agents_are_single_turn`. Bryan then created `^record-alternations` and `^wait-record` as first-class Prompt Macros captures. Honor that override: vibe evals is this record's payoff, and Wait gets its own seed.

---

## What alternations actually are

Verified against `sase memory read macros.md`, `docs/reference/macros/directive-composition.md` (Alt Directive, Cartesian Product, Multi-Model Fan-Out, Single Branch), `docs/blog/posts/structured-agentic-software-engineering.md` (Macros section), `docs/reference/tui/prompt-input.md` (Alt Brace Syntax), and the 2026-06 shorthand research (`research:202606/alternation_shorthand_syntax.md`).

- **`%{A | B}` is the preferred spelling** of `%alt`. `%alt(...)` and `%(...)` still parse (comma-separated, directive-valid positions only). New prompts, completions, snippets, and docs prefer braces with top-level `|` separators. A comma inside a brace group is ordinary branch text.
- **Each branch replaces the directive span** in the spawned prompt. Branches can be macros, directives, plain instructions, or `[[text blocks]]`. Nested groups expand only on the selected branch. `%{` opens anywhere outside literal/definition zones, including mid-word and inside another group.
- **Multiple groups form a Cartesian product.** `{Focus on security | Focus on perf}` paired with `{%m:opus | %m:sonnet}` launches four agents. Repeated *named* ids across groups are the exception: those ids zip (correlate) instead of multiplying, and a missing id renders as empty text.
- **A single branch is a with/without split.** `%{Also check for security issues.}` launches two agents: one with that sentence and one without it. This is the smallest vibe-eval.
- **Named branches become suffixes.** `%id:review %{sec=[[security]] | perf=[[performance]]}` launches `review.sec` and `review.perf`. Model fan-out suffixes use provider short names (`foo.cld` / `foo.cdx`).
- **`%model` is single-value.** Multi-model launch is `%{%m:opus | %m:sonnet}`, which is also the blog's benchmarking one-liner. Comma-separated model arguments and repeated top-level `%model` are rejected.
- **The shipped blog sentence:** *Alternations are the direct answer to "one prompt equals one agent."* The live GIF `docs/images/blog/sase_ace_multi_model_fanout.gif` already shows one GitHub prompt becoming Claude, Codex, and Antigravity agents.
- **Composer support is real, not future:** delimiter/separator highlighting, `%{  }` auto-pair, `|` separator normalization, nested innermost-span wins. That material feeds The Prompt Composer, with a dated note back-link from this record.
- **Bryan's own dated notes on `sase_blog.md`:** 2026-06-19 points at `~/tmp/screenshots/20260619_214831.png` as a good example; 2026-06-21 says *Alternations allow for "vibe evals."* The June 19 screenshot is not on disk at that path today. The launch-post outline (Bryan comment: *Yes to all of this!*) groups alternations with Wait/Fork under **One Prompt → Programs**, with vibe evals as the alternations beat and loop-versus-graph engineering as the lesson-slot candidate for the whole macros card.

Related constructs, so the claim can stay on one invariant:

| Construct | What it launches |
| --- | --- |
| Alternations | Variant prompts, in parallel, Cartesian (or zipped named ids) |
| `%wait` / `---` segments | Later agent after earlier; ordered multi-agent |
| `%repeat` | N copies of the *same* prompt, serial wait-chained |
| `#fork:` | Continue a named session/turn |
| YAML workflow / `#research_swarm` | Graphs, bash/python, approvals, joins — the top of Layers |

**Reader question:** Which prompt-language construct should this launch use?

**Caption:** Alternations launch variant agents in parallel from one prompt; waits sequence agents; repeats copy the same prompt serially.

Rendered size: 570.7 × 538 px; fit scale 100%. Mermaid CLI 12.0.0, PDF-mirroring config.

![Which prompt-language construct should this launch use?](figure.png)

```mermaid
---
title: "Which prompt-language construct should this launch use?"
accTitle: "Alternations, waits, and repeats"
accDescr: "Alternations launch variant agents in parallel from one prompt; waits sequence agents; repeats copy the same prompt serially."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 16
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Same prompt or variants?**`"}}
  Q2{{"`**Parallel or sequenced?**`"}}
  REPEAT["`**Repeat**<br/>N copies, serial`"]
  ALT["`**Alternations**<br/>Cartesian variants, parallel`"]
  WAIT["`**Wait / segments**<br/>Later after earlier`"]
  Q1 -->|Same prompt| REPEAT
  Q1 -->|Variants| Q2
  Q2 -->|Parallel| ALT
  Q2 -->|Sequenced| WAIT
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  class Q1,Q2 decision
  class ALT focus
  class REPEAT,WAIT outcome
```

---

## Section: why `macros`

The task already names Prompt Macros. The independent check agrees.

**`macros` is the home** because Alternations are a prompt-language construct: a `%` directive (alias `%alt`) whose preferred spelling is a brace group in the same Markdown as the prompt. The live blog post already tells that story inside `## Macros`, immediately after directives and before `---` segment separators. The manuscript hole is `### 1.1 What is a "prompt language" (macros)?`. The prompt-burrito brief (`docs/images/blog/prompt_burrito.prompt.md`) draws "the assembled prompt becoming one or more agent launch cards, with a small branch/fan-out visual for alternations." Composer highlighting is how the language is typed, which is why The Prompt Composer already lives in this section.

**`turn` is the near-miss.** Fan-out produces several agents, and Multi-provider Swarms already sits in Turn < Session < Clan < Tribe. Fork sits there because it *continues* a session. Alternations do not continue; they spawn variants of the same authored prompt. Putting the syntax in `turn` would mix a language primitive with the social topology that *result* of the launch occupies. Agent Control Flow already claimed "coordination belongs in the prompt"; Alternations and Wait are how that sentence becomes two constructs, and both tasks send them to Prompt Macros.

**`how_i_use_sase` would bury a shipped primitive as a habit.** Vibe evals is the operator payoff, and it belongs in the claim, but the construct is the language. Research Swarms already owns the personal-progression sentence.

**`future` / `evals` would date a shipped feature as missing.** The evals seed is honest about the lack of *formal* evals. Alternations are how informal comparison already works.

**`tools` and `automation` do not fit.** This is not a ToolRun and not a job script.

`^merge-service-plugins` may fold Services and Plugins into a Configuration chip. That does not touch `macros`. The drafting rule says the outline can move; `macros` is the stable chip this claim is written to survive inside.

---

## Voice

The album asks for Bryan's own voice. The December claims that already work as index blurbs are product sentences in his register: present tense, a semicolon or em-dash or colon, a mechanism, a consequence (gate, single-turn, meta-harness). The macros section currently mixes that register (Agent Control Flow, Layers, Model Alias Pools — three "should be able to" product sentences) with one joke first-person seed (The Prompt Composer).

This record is a mechanism that exists and is used. Product structure with light first person where it pays: "the branches I write" and "how I run vibe evals." "Vibe evals" is Bryan's own 2026-06-21 note and the launch-outline punchline he marked *Yes to all of this!* Omitting it would throw away the sentence he has already written for this card. Making it the *only* sentence would leave the index blurb as a slogan with no mechanism.

The title already supplies the noun, so the claim should not open with "Alternations are…". The blog's "direct answer to 'one prompt equals one agent'" is the invariant, rewritten without nested quotes: *One prompt does not have to mean one agent.*

---

## Rejected claim shapes

**Title echo.** *Alternations fan a prompt out into several agents.* The index would read the title twice.

**Syntax dump.** *The builtin `%{A | B}` (also `%alt`) splits one prompt on top-level pipes and takes the Cartesian product across groups.* True, and unusable as a blog blurb. Backticks and punctuation also break the index hygiene rule.

**Blog quote with nested quotes.** *Alternations are the direct answer to "one prompt equals one agent."* The idea is right; embedded double quotes fight YAML and the callout. The recommended first sentence keeps the idea.

**Slogan only.** *Alternations allow for vibe evals.* Bryan wrote it, and it is the payoff, not the whole claim. The index reader still needs the mechanism.

**Should-be-able-to reprise.** *A prompt should be able to launch a set of variant agents deterministically.* Agent Control Flow and Model Alias Pools already spent that construction twice in this same section walk.

**Labs-don't-have-this steal.** *Even people at the labs have not fully explored launching every model from one prompt.* That sentence belongs to Multi-provider Swarms.

**Formal-evals steal.** *SASE still lacks evals, so I approximate them by fanning prompts.* That fights the future Evals seed. This record is the present-tense informal half.

**YAML-workflow flex.** *I do not write a YAML workflow to compare two models.* Layers of Prompt Management already owns the stack that ends at complicated workflows. The recommended claim never mentions YAML.

**Spec edge cases.** Named-id zipping, with/without splits, mid-word openers, Jinja `%{%` ambiguity, provider suffixes. All true. All body material.

---

## Runners-up

If the recommended pair feels too cool, these keep the same facts in a slightly different register.

**Name the construct (30 words), use if the title changes:**

```text
Alternations expand the branches I write into a Cartesian product of variant agents launched in parallel, which is how I run vibe evals.
```

Use this only if the record is titled something other than Alternations. Under the assigned title it repeats the noun.

**With/without made visible (41 words):**

```text
One prompt does not have to mean one agent. The branches I write — a model, a macro, a focus, or a with-or-without clause — expand into a Cartesian product of variant agents, which is how I run vibe evals.
```

Richer, and it nips at Model Alias Pools by naming "a model." Save the examples for `## Notes`.

**Comparison chiasmus, vibe evals in notes (34 words):**

```text
One prompt does not have to mean one agent. Alternations fan a single authored prompt into a Cartesian product of variant agents, so a comparison I can write is a comparison I can launch.
```

Punchy, and it title-echoes. Vibe evals would then have to live in notes, which under-uses Bryan's own punchline.

---

## Why the recommended claim

*One prompt does not have to mean one agent. The branches I write expand into a Cartesian product of variant agents launched in parallel, which is how I run vibe evals.*

- **31 words, two sentences, 167 characters** — compact-band, colon-free, index-safe. First sentence is the blog's own invariant without nested quotes. Second sentence is mechanism (branches → Cartesian product of variant agents, parallel) plus payoff (vibe evals).
- **After the title, the new information is the invariant, the expansion rule, and the operator habit.** The title already supplied "Alternations."
- **Leaves Wait, Fork, Repeat, alias pools, swarms, formal evals, and the composer their own records.** "Launched in parallel" is the one word that keeps Wait's sequential edge distinct without naming Wait.
- **True of the shipped parser.** Cartesian product, in-place branch substitution, and parallel launch are the documented default. Named-id zipping and with/without are special cases for the draft, not the blurb.
- **Can become the opening of §1.1, a paragraph under One Prompt → Programs, or nothing, without forcing the outline.**

---

## Material for `## Notes` (not the claim)

Dated bullets worth capturing with the seed:

- 2026-06-19 — screenshot path `~/tmp/screenshots/20260619_214831.png` (missing on disk at research time); until recovered, the live GIF is `docs/images/blog/sase_ace_multi_model_fanout.gif`.
- 2026-06-21 — *Alternations allow for vibe evals.*
- Preferred spelling `%{A | B}`; `%alt(...)` / `%(...)` still parse; `|` splits, commas do not.
- Single-branch with/without split as the smallest vibe-eval.
- Named branches become suffixes; repeated ids zip; otherwise Cartesian.
- `%model` is single-value; multi-model is a brace group of model directives.
- Composer: delimiter highlighting, auto-pair, `|` normalization — point at *The Prompt Composer*.
- Distinct from `---` segments, `%wait` (sibling record), `%repeat` (same prompt, serial), `#fork:` (turn record).
- Lesson-slot for the macros *section*, shared with Wait: loop engineering versus graph engineering. Do not put that lesson in this claim; it is a section closer, and round-2 already offered it to Agent Control Flow.

---

## Sources

- Vault: `~/bob/sase_blog.md` (`^record-alternations`, `^wait-record`, 2026-06-19 screenshot note, 2026-06-21 vibe-evals note, loop/graph note); `~/bob/sase_blog_zettel.md` (album schema, 61-seed index); all four live `macros` records plus `the_fork_macro.md`, `multi_provider_swarms.md`, `evals.md`, `research_swarms.md`, `agent_control_flow.md`; `~/bob/sase_blog_contents.md` §1.1; `~/bob/lib/chat/sase_blog_drafting_in_records.md`; `~/bob/ref/chat/sase_launch_post_outline.md` (One Prompt → Programs, Bryan *Yes to all of this!*).
- bob-cli glossary (audited, `-p bob-cli`, depth 0): `glossary:Record Note`, `glossary:Record Card`, `glossary:Album Note`, `glossary:Album Track`, `glossary:Annotation Section`, `glossary:Prose Note`. Decision: `decisions:album-tracks-are-stored-projections`. Roster: `roster:decisions` (bob-cli, 107). Docs: `docs/records.md`.
- SASE glossary (audited): Macro, Macro Invocation, Macro Swarm, Macro Workflow, Macro Part, Prompt Composer, Raw Prompt, Prompt Stash. Reference memory: `macros.md`. Roster: `roster:decisions` (sase, 32) — no sase decision governs a blog-zettel claim; `decisions:corpus-before-mechanism` is adjacent only as a reminder to describe the shipped construct, not a retrieval story.
- Shipped docs: `docs/reference/macros/directive-composition.md`; `docs/reference/tui/prompt-input.md`; `docs/blog/posts/structured-agentic-software-engineering.md` (Macros); `docs/images/blog/prompt_burrito.prompt.md`; GIF `docs/images/blog/sase_ace_multi_model_fanout.gif`.
- Prior research (audited where required): `research:202606/alternation_shorthand_syntax.md` (brace shorthand, Cartesian product, named ids, with/without); `research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md` (vibe-evals previously offered as an evals note; Wait offered as a single-turn note; both later overridden by explicit 2026-12-04 capture tasks); `research:202612/glossary_decisions_webs_zettel_claim/glossary_decisions_webs_zettel_claim.md` and `__grk.md` (claim-field contract, length band, index hygiene, title-echo rule).

Library check: 0 of 0 new URL candidates. Loop-engineering / graph-engineering (Addy Osmani) is a section-lesson candidate already noted on `sase_blog.md`; this claim does not depend on it. *Beyond the Agent Harness* is queued under `sase_blog` and belongs to the meta-harness record.

---

## Recommended claim and section

**Section:** `macros` (Prompt language (macros) — the album chip `^record-alternations` already names "Prompt Macros")

**Claim:**

```text
One prompt does not have to mean one agent. The branches I write expand into a Cartesian product of variant agents launched in parallel, which is how I run vibe evals.
```
