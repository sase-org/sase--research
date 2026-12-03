# A `claim` for the "Glossary and Decisions Memory Webs" zettel

**Research question:** What should the `claim` field say in
`~/bob/sase_blog_zettel/glossary_and_decisions_memory_webs.md` (currently `"..."`)? The
answer should be a few sentences in Bryan's voice that states what the record argues.

**Scope:** Writing research only. No memory, code, or vault file was changed. Facts were
checked against `sase@dcfe8c6e3b` and the opened `bob-cli` checkout, read through audited
`sase memory read` calls, and taken from the `memory_reads.jsonl` audit logs on
2026-12-03. Researcher: `cld`, one of five independent researchers in a swarm.

---

## Bottom line

The claim should make one argument, and that argument is not "SASE has two memory webs."
It is this: **the two things a cold-started agent most needs from a project are its
vocabulary and its rationale. Neither fits in AGENTS.md, so SASE keeps both as keyed
collections. The agent always sees a small pointer, reads each entry on demand, and
gives a logged reason for every read.** The pay-off clause should say what each web
prevents. The glossary stops agents from inventing or misusing names. The decisions web
stops them from relitigating or quietly reverting choices that were made on purpose.

Recommended value (rationale in §6, alternatives in §7):

```yaml
claim: "Every agent starts cold, knowing neither my project's vocabulary nor why it was built the way it is — and neither fits in AGENTS.md. SASE keeps both in memory webs: a short always-loaded note says what's inside and when to look, and each glossary term or decision record is its own file that agents read on demand (with a logged reason). The glossary keeps agents speaking my language; the decisions web keeps them from relitigating choices I've already made."
```

---

## 1. What a `claim` is, per the bob-cli glossary and the album

Bob-cli's glossary web defines the container. A **Record Note** is "a durable item in an
album note's folder" whose "schema-defined fields hold facts about the item"
(`glossary:record-note`). An **Album Note** "owns one record-note schema"
(`glossary:album-note`). The `sase_blog_zettel` album makes `claim` a required field and
describes itself as *"Topic-sized pieces of my SASE posts, one claim per record, in my
own voice."* The album guide sets the bar for the current `status: seed`: *"a title and
a real one-sentence claim."*

So a good value is:

- **one argument**, not a topic label (the title already names the topic);
- **in Bryan's first-person voice** ("my", "I've"), like
  *"I've spent a lot of time polishing the prompt composer… Maybe too much time?"*;
- **short enough to read in the album index**, where it is the per-record summary
  (`index_facets: [status, claim]`);
- **true at sase HEAD**, which the guide requires before `ready`.

There is also a small symmetry here. Each SASE decision record opens with a **Claim.**
paragraph, so this zettel's `claim` field has the same job as the thing it describes.

### Where the record sits in the 🧠 Memory section

The memory section reads as a sequence. This record has to carry the middle step:

| # | Record | Claim |
|---|---|---|
| 1 | AGENTS.md Files are Not Enough | "AGENTS.md files are not enough. SASE adds structure to agentic memory." |
| **2** | **Glossary and Decisions Memory Webs** | `"..."` |
| 3 | Skills should be Procedural Memories | "…build on-top of standardized agent CLI practices… Skills fell into this category hard." |

Record 1 promises "structure." Record 2 should show the first concrete structure and why
it earns its place. Record 3 goes on to memory types (procedural). The claim should
therefore name the structure (keyed collection, pointer always loaded, entries read on
demand) and the two kinds of knowledge it holds. It should not stop at "SASE has a
glossary."

---

## 2. What the two webs actually are (verified)

| Property | Glossary web | Decisions web |
|---|---|---|
| What an entry holds | One term's current definition, with aliases | One accepted choice: **Claim / Why / Cost / Reopens when** |
| Entries (sase) | 73 terms, ~43 KB | 32 records, ~77 KB |
| Entries (bob-cli) | 76 terms, ~120 KB | 106 records, ~310 KB |
| Always in context | Descriptor + an inline list of every term and alias | Descriptor + a pointer listing *when* to read the roster (`roster_loading: on_demand` since 2026-11-25) |
| Read on demand | `sase memory read glossary:<term>`, which prints the term **plus every term its definition depends on** (mention closure) | `sase memory read roster:decisions` / `decisions:<keyword>` |
| Edit policy | Edited as vocabulary changes ("Formerly called…") | **Immutable once accepted.** It is superseded by a new record with a back-link and never edited in place |
| How agents must use it | "before relying on any of these SASE terms" | before writing a plan (cite `decisions:<keyword>`), before research, and before changing governed behavior |

For scale, sase's whole committed `AGENTS.md` is **13.8 KB**, while the two webs hold
about **120 KB**. A bare read of all decisions used to print "about 69 KB in sase"
(`decisions:rosters-load-on-demand`). The phrase "neither fits in AGENTS.md" is a
measurement, not rhetoric.

Shared mechanism (`decisions:memory-webs`, `glossary:memory-web`): one flat descriptor
note `sase/memory/<web>.md` plus a sibling directory of strand files
`sase/memory/<web>/<slug>.md`, addressed `<web>:<keyword>`. The descriptor body is always
rendered in its own "Memory Webs" section. A strand body is never inlined.

## 3. Evidence that the webs are used, not just shipped

Counted from `memory_reads.jsonl`, the audit log behind every `-r "<why>"` read:

| Project | Window | Memory reads | Reads naming glossary or decisions | Share |
|---|---|---|---|---|
| sase | 2026-09-01 → 2026-12-03 | 2,962 | 591 | **20%** |
| bob-cli | 2026-09-03 → 2026-12-03 | 8,916 | 3,607 | **40%** |

The most-read sase strands mix both webs: `glossary:artifact` (122),
`glossary:sase-agent` (69), `glossary:sase-gate` (68), `decisions:rust-core-required`
(58), `decisions:host-owned-completion` (55), and `decisions:corpus-before-mechanism`
(48). The reasons agents give show the intended split. Glossary reads say things like
*"Understand deck panel and artifact terms for planning…"*, while decisions reads say
*"Check accepted Goals binding decision and corpus-before-mechanism rule for goals go/no-go
recommendation."* So "with a logged reason" in the recommended claim is a real,
inspectable property, not decoration.

The pattern also carried over to a second project. Bob-cli runs the same two webs (with
three-plus times sase's decision count), and there they account for twice the share of
reads. The claim could fairly say the pattern generalizes. I left that out of the main
recommendation only to keep it short (see alternative **E**).

## 4. How the webs came to exist (useful for the Draft, optional in the claim)

- **2026-04-12:** AGENTS.md sections were extracted into `memory/`, and
  `memory/architecture.md` was renamed to `memory/glossary.md` the same day. The glossary
  is the oldest structured memory in SASE.
- **2026-08-18 → 08-23:** Bryan's tasks "Generalize glossary into 'zettel'!" and
  "Generalize `sase glossary` command to `sase zettel`!" became the memory-webs project.
  Decisions was named as "the next use-case for zettel memory."
- **2026-08-24:** The decisions web shipped with six records (`0adb544096`), and the
  glossary migrated into a web the same day (`df956212be`). The prior research's framing
  was that this was "the extraction of a pattern SASE has already implemented three
  separate times by hand." The glossary "alone moved between core and reference tiers
  four times because a collection's rendering tier had nowhere to be declared."
- **2026-11-25:** The decisions roster became on-demand. Before that, the decisions
  section was 38% of sase's root bundle and 69% of bob-cli's, which pushed bob-cli's
  Codex bundle 4.5 KB over its cap.

The origin story fits the album's "in my own voice" self-deprecation, the same way the
memory record says *"I've implemented memory every wrong way possible."* It belongs in
`## Draft`, though, because a claim should argue rather than narrate.

## 5. Open tensions the claim should not overpromise

Bryan's own vault holds open doubts. The claim should not contradict them.

- `sase_memory_webs.md`: **"Do memory webs even need to exist?"** It asks whether core
  memories with reference-memory children could replace webs.
- `sase.md`: **"spec.md files serve as ADRs and obsolete the decisions memory web?!"**
- `sase.md`: **"Add size limit for decisions roster and trigger agent to consolidate when
  it is exceeded!"** (high priority). Bob-cli's 106 records show the scaling problem.
- `memory_and_docs_are_the_same.md` (🔮 Future Work) argues that memory and docs might
  unify.

Implication: the claim should defend **what the webs hold and why** (vocabulary and
rationale, on demand, audited). It should not claim the *mechanism* is final. Phrasing
like "SASE keeps both in memory webs" describes the present and leaves room for a later
record to say "maybe they shouldn't be webs." Avoid "the right abstraction," "solves," or
"scales."

## 6. Why the recommended claim reads the way it does

> Every agent starts cold, knowing neither my project's vocabulary nor why it was built
> the way it is — and neither fits in AGENTS.md. SASE keeps both in memory webs: a short
> always-loaded note says what's inside and when to look, and each glossary term or
> decision record is its own file that agents read on demand (with a logged reason). The
> glossary keeps agents speaking my language; the decisions web keeps them from
> relitigating choices I've already made.

- **Sentence 1 states the problem and continues record 1.** "Starts cold" connects to
  *Agents Are Single-Turn*. "Vocabulary" and "why it was built the way it is" introduce
  the two webs without jargon. "Neither fits in AGENTS.md" picks up record 1's thesis and
  is backed by the 14 KB vs ~120 KB measurement.
- **Sentence 2 is the structure.** It describes the mechanism in plain words, so a reader
  who has never seen the term "strand" understands it. It is accurate for both webs:
  "says what's inside" covers the glossary's inline term list, and "when to look" covers
  the decisions web's `roster_read_when` triggers. It avoids the false statement "the
  roster is always loaded," which stopped being true for decisions on 2026-11-25.
  "(with a logged reason)" points at the audited-read idea that the *Audited Artifact
  Reads* and *Memory and Docs are the Same* records build on.
- **Sentence 3 is the payoff, in Bryan's voice.** "Speaking my language" is concrete
  (SASE coins its own nouns: Patch, Stitch, Smack, Gate Turn), and "relitigating
  choices I've already made" names the failure the decisions web exists to prevent. Both
  halves are first-person and arguable.

Length is about 75 words in three sentences. That is longer than the guide's
one-sentence seed bar, but similar to other records in the album (*Bob Task Events*,
*Model Alias Pools*). For a strict single sentence, use alternative **A**.

### Facts a claim must not get wrong

- Do **not** say the decisions roster is always in context. It loads on demand.
- Do **not** say strands are "inlined" or "in AGENTS.md". Strand bodies never inline.
- Do **not** call decision records editable. They are immutable and superseded.
- Do **not** use "tier" vocabulary (Tier 1/2/3, short/long-term). The project
  deliberately retired it (`decisions:webs-render-in-their-own-section`).
- "Memory web" is the shipped term. "Zettel" was the working name and should not appear
  as a SASE noun.

## 7. Alternatives, ranked

**A. Strict one-sentence seed (best if the guide's bar wins)**

> SASE keeps the two things a cold-started agent most needs and AGENTS.md can't hold —
> what my words mean and why things are the way they are — in a glossary web and a
> decisions web that agents read on demand, one term or decision at a time.

*Pro:* one sentence, meets the seed bar exactly. *Con:* it loses the "what each
prevents" payoff, which is the most quotable part.

**B. Mutable vs. immutable contrast (most original design point)**

> A glossary and a decision log are the two memories every SASE agent needs and neither
> fits in AGENTS.md, so each is a memory web: an always-loaded pointer plus one file per
> entry, read on demand. They differ on purpose — glossary terms are rewritten as my
> vocabulary changes, while decision records are immutable and only ever superseded.

*Pro:* it surfaces a real, non-obvious design choice: the same structure with opposite
edit policies. *Con:* it spends the claim on *how* they differ instead of *why* agents
need them. Better as the Draft's second paragraph.

**C. Memory-taxonomy framing (sets up the next record)**

> If skills are procedural memory, the glossary is semantic memory and the decisions web
> is the project's institutional memory: both live as memory webs whose entries agents
> read on demand, because what words mean and why choices were made are exactly what a
> fresh context window lacks and AGENTS.md can't hold.

*Pro:* it hands off to *Skills should be Procedural Memories*. *Con:* it puts the cart
before the horse, since it references the next record's thesis. "Institutional memory"
is also looser than the cognitive-science terms. Use it only if the post leans into the
taxonomy.

**D. Short and punchy (matches record 1's cadence)**

> The first structure SASE added to agent memory was a glossary and a decisions log.
> Each is a memory web: agents always see what's in it, and read a term or a decision
> only when they need it.

*Pro:* it mirrors "AGENTS.md files are not enough. SASE adds structure…". *Con:* "first"
is only half-true. The glossary came first (2026-04) and decisions came much later
(2026-08). It also states no argument for why these two.

**E. With the evidence (strongest if the post wants numbers)**

> My agents start every session cold, so SASE gives them a glossary (what my words mean)
> and a decisions log (why things are the way they are) as memory webs they read on
> demand. These two webs now account for a fifth of all memory reads in sase and two
> fifths in bob-cli.

*Pro:* it is concrete, checkable, and shows that the pattern generalizes. *Con:* the
numbers date quickly, and a `claim` should outlive a snapshot. Put the numbers in the
Draft.

## 8. Recommendation

Use the §6 claim. If the seed criterion ("one sentence") matters more than the payoff
clause, fall back to **A**. Keep **B**'s mutable/immutable contrast and §3's read-share
numbers for the `## Draft`. Those are the two most interesting things to say about these
webs beyond the claim itself.

```yaml
claim: "Every agent starts cold, knowing neither my project's vocabulary nor why it was built the way it is — and neither fits in AGENTS.md. SASE keeps both in memory webs: a short always-loaded note says what's inside and when to look, and each glossary term or decision record is its own file that agents read on demand (with a logged reason). The glossary keeps agents speaking my language; the decisions web keeps them from relitigating choices I've already made."
```
