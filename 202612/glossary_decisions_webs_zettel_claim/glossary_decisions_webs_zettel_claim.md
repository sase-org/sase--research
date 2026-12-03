# A `claim` for "Glossary and Decisions Memory Webs" — Consolidated Recommendation

> **Research query:** What sentence or few sentences (length left to judgment) would make a
> good `claim` value for the `~/bob/sase_blog_zettel/glossary_and_decisions_memory_webs.md`
> record note, using the bob-cli project's SASE glossary memory web for context, and what is
> the single best recommended value?

![SASE memory webs infographic: every agent starts cold; the glossary keeps one term per note and the decisions web keeps one immutable decision per note; notes are fetched by keyword with a logged reason; only the glossary's term roster stays inline in instructions](glossary_decisions_webs_zettel_claim_infographic.png)

## Bottom line

```text
Every agent starts cold, knowing neither what my project's words mean nor why it's built the way it is. SASE holds both as memory webs: keyed collections of small notes — one term or one immutable decision record apiece — fetched by keyword, with a logged reason, only when the work needs it. The glossary keeps agents speaking my language; the decisions web keeps them from relitigating choices I've already made.
```

Three sentences, 414 characters, 71 words. Problem → mechanism → payoff. Rationale in
[why the recommended claim](#why-the-recommended-claim); how the five reports'
disagreements were resolved in
[resolving the disagreements among the five reports](#resolving-the-disagreements-among-the-five-reports).

## Why the recommended claim

- **Sentence 1 — the problem.** "Starts cold" ties to *Agents Are Single-Turn* (fresh
  context every turn); "what my project's words mean" and "why it's built the way it is"
  introduce the two knowledge kinds with zero jargon and no
  [parent-claim reprise](#where-the-record-sits).
- **Sentence 2 — the mechanism.** "Keyed collections of small notes" is
  `decisions:memory-webs` in blog English; "one term or one immutable decision record
  apiece" names both corpora and bakes in immutability; "fetched by keyword, with a
  logged reason, only when the work needs it" is `<web>:<keyword>` plus audited reads
  plus on-demand loading, and is accurate for both webs without touching the
  [roster asymmetry](#verified-facts-the-claim-rests-on).
- **Sentence 3 — the payoff.** The glossary's job is stopping vocabulary drift ("speaking
  my language" — SASE and Bob both coin their own nouns); the decisions web's job is
  stopping relitigation of settled choices. Each web gets one clause; both are arguable,
  first-person, and quotable.
- **Survives the open questions.** Bryan's own vault asks whether webs should exist at
  all ("Do memory webs even need to exist?", "spec.md files … obsolete the decisions
  memory web?!"). The claim describes what the webs hold and prevent today and avoids
  "right abstraction" / "solves" / "scales" language, so a later record can revise the
  mechanism without falsifying this one.

## What the field must be

All five reports agree on the contract, verified by the lead against
`~/bob/sase_blog_zettel.md` and bob-cli's `glossary:record-note` / `glossary:album-note`
strands:

- The album's summary line is the editorial contract: *"Topic-sized pieces of my SASE
  posts, one claim per record, in my own voice."* `claim` is a required scalar text field.
- `index_facets: [status, claim]` makes the claim the record's blurb in the generated
  album index (`Title — 🌱 Seed · <claim>`), in Record Cards, and in the
  `sase_blog_zettel.base` tables. It must read as a standalone dek, not a topic label.
- One argument per record, present tense, no file paths, YAML keys, byte counts, or exact
  strand counts — evidence belongs in dated `## Notes` and `## Draft`, not the claim.
- Formatting hygiene (gem): single line, no backticks, asterisks, or embedded double
  quotes, so it renders identically in raw YAML, the `[!records]` callout, and Base views.
- Length calibration (gem, measured across all 48 records): median 173 chars, p90 299,
  max 620. Single-invariant zettels land in one sentence; this record introduces a
  mechanism plus two applications, which justifies 2–3 sentences in the ~380–480 range.

## Where the record sits

The record is the middle step of the 🧠 Memory section's walk order:

1. *AGENTS.md Files are Not Enough* — "AGENTS.md files are not enough. SASE adds
   structure to agentic memory."
2. **This record** — must name the structure that actually worked and what each web
   prevents.
3. *Skills should be Procedural Memories* — the retrospective critique.

Consensus consequences: do not re-argue the parent's premise (the claims render adjacent
in the index); do not steal the skills record's memory-taxonomy framing (rejects cld's
alternative C) or the *Memory and Docs are the Same* record's docs-generation story
(rejects any "the same corpus generates the human docs" angle, which is real but owned by
the future-work zettel).

## Verified facts the claim rests on

- **Shape** (`decisions:memory-webs`, `glossary:memory-web`): a memory web is one flat
  descriptor note (`sase/memory/<web>.md`, `web: true`) plus a sibling directory of
  keyword-addressed strand files, read on demand with
  `sase memory read <web>:<keyword> -r "<why>"`. Strand bodies never inline; every read
  is audited with a reason (`memory_reads.jsonl`).
- **The two webs split meaning and reasoning.** Glossary strands hold one term's current
  definition plus aliases, with mention-closure pulling in dependent terms; they are
  edited as vocabulary changes. Decision strands hold Claim / Why / Cost / Reopens-when
  and are immutable once accepted — superseded by a new record with a back-link, never
  edited in place.
- **Roster asymmetry** (`decisions:rosters-load-on-demand`, shipped 2026-11-25): the
  glossary's term roster stays inline in agent instructions (cheap names, high value);
  the decisions roster is replaced by a read-on-demand pointer because it had grown to
  38% of sase's root bundle and 69% of bob-cli's, overflowing Codex's 32 KiB cap.
- **Per-project, not one dictionary** (mus, lead-verified): bob-cli runs the same two
  webs with identical frontmatter but entirely different content — its glossary is Bob's
  product language (Album Note, Record Note, Pomodoro, Task Decay). The pattern is the
  portable thing.
- **Used, not just shipped** (cld, gem, from the audit logs; not independently recounted
  by the lead): the two webs account for roughly 20% of all memory reads in sase and 40%
  in bob-cli; combined strand reads across both projects number in the five figures.
- **Scale at consolidation time:** sase 73 terms / 32 decisions; bob-cli 76 terms /
  ~104–106 decisions (reports sampled hours apart; the moving count is itself a reason to
  keep numbers out of the claim).
- **History worth a `## Notes` bullet, not the claim** (`decisions:corpus-before-mechanism`):
  three speculative retrieval systems were built and deleted in 2026 before the web shape
  was extracted from corpora that already existed; the glossary bounced between core and
  reference tiers four times before webs became their own kind.

### Facts a claim must not get wrong

These are consensus points, lead-verified.

- Do **not** say decision names or the decisions roster sit in every prompt — only the
  glossary roster is inline; the decisions roster loads on demand.
- Do **not** say strands inline into AGENTS.md; bodies are always fetched.
- Do **not** call decision records editable; they are immutable and superseded.
- Do **not** use retired tier vocabulary (core/reference/Tier-N) for the webs.
- "Memory web" is the shipped noun; "zettel" was the working name and must not appear as
  a SASE term.

## Resolving the disagreements among the five reports

- **Voice.** grk argued pure product voice (matching the gate and single-turn claims);
  cld and mus argued Bryan-first-person. The album contract says "in my own voice," and
  the corpus freely mixes registers ("my pocket cockpit," "asking me a question"). The
  consolidation uses product structure with light first person exactly where it pays:
  "my language" and "choices I've already made" are the quotable payoff.
- **grk's one-sentence pick** ("the names sit in every prompt, and a definition or a
  decision is fetched by keyword…") is the tightest wording but asserts the inline-roster
  property for both webs — false for decisions since 2026-11-25, and the exact error
  cld's constraints list forbids. Its "two jobs, one shape" insight survives in the
  recommended mechanism clause; the placement asymmetry is deliberately not claimed at
  all, because it is body material.
- **mus's counts** ("70+ terms," "30+ choices") date quickly and read sase-only, which
  mus's own cross-project finding contradicts. Dropped; counts go in the note body.
- **AGENTS.md mention.** cld and gem lead with "neither fits in AGENTS.md"; grk flags it
  as a reprise of the parent claim one line up in the same index. Resolved by dropping
  the phrase: sentence 1 states the cold-start gap on its own, and the parent record
  keeps ownership of the AGENTS.md thesis.
- **Length.** One sentence (grk) loses the payoff contrast; gem's 482-char three-beat is
  sound but over-budget and leans on "ADRs" and "naming drift" jargon. Three plainer
  sentences at 414 chars keep all three beats.

## Runners-up

**cld's original** — keep if the AGENTS.md continuation is wanted despite the adjacency:

> Every agent starts cold, knowing neither my project's vocabulary nor why it was built
> the way it is — and neither fits in AGENTS.md. SASE keeps both in memory webs: a short
> always-loaded note says what's inside and when to look, and each glossary term or
> decision record is its own file that agents read on demand (with a logged reason). The
> glossary keeps agents speaking my language; the decisions web keeps them from
> relitigating choices I've already made.

**grk's shape-first single sentence, corrected** — keep if the seed bar ("one real
sentence") must win:

> Agents look up terms and cite decisions through the same shape: small keyed notes
> fetched by keyword, with a logged reason, only when the work needs it.

**gem's option C** — keep if the post wants the sharpest web-vs-web contrast in the claim
itself (at the cost of length and "ADRs"):

> A project's vocabulary and architectural history are too big to inline into AGENTS.md
> and too costly to let agents guess. SASE stores both as memory webs: lightweight
> rosters over small, cross-linked strands fetched on demand through audited reads. The
> glossary web stops naming drift by pulling in dependent terms automatically; the
> decisions web stops agents from re-litigating settled choices with immutable ADRs whose
> roster stays out of context until planning or design work.

### Material to save for the note body

Material worth saving for the record's `## Draft` / `## Notes`: the mutable-terms vs
immutable-decisions contrast (cld's alternative B), the read-share telemetry (see
[verified facts](#verified-facts-the-claim-rests-on)), the corpus-before-mechanism origin
story, the bob-cli Codex-cap scaling episode, and grk's figure (`figure.png` in this
directory: both webs feeding one shared shape).

## Question and inputs

**Date:** 2026-12-03 · **Lead:** consolidates five independent reports (`__cdx`, `__cld`,
`__grk`, `__mus`, `__gem`, all in this directory) plus the lead's own verification against
the live vault, the sase checkout at `dcfe8c6e3b`, and the opened `bob-cli` checkout.

**Question:** What should the `claim` field say in
`~/bob/sase_blog_zettel/glossary_and_decisions_memory_webs.md` (currently the placeholder
`"..."`)?

## Sources

- Vault: `~/bob/sase_blog_zettel.md` (album contract, index), the target record and its
  memory-section neighbors, all 48 sibling `claim` values (lead-verified by direct read).
- Audited memory (lead re-read): `decisions:memory-webs`,
  `decisions:webs-render-in-their-own-section`, `decisions:rosters-load-on-demand`,
  `decisions:memory-links-are-authored`, `decisions:corpus-before-mechanism`,
  `roster:decisions`, `sase_artifacts.md`, `obsidian.md`.
- Opened checkouts: bob-cli (`sase/memory/glossary.md` descriptor, `record-note` /
  `album-note` strands; lead-verified), sase at `dcfe8c6e3b`.
- Prior research cited by the reports: `research:202608/glossary_to_memory_webs/…`,
  `research:202611/on_demand_web_rosters/…`.
- External framing (cdx): Fowler's Ubiquitous Language, Nygard's ADR essay, Anthropic's
  context-engineering guidance — antecedents only; SASE's contribution is the integrated
  audited-read workflow, so the claim does not pretend the ideas are new.

## Recommended `claim` value

```text
Every agent starts cold, knowing neither what my project's words mean nor why it's built the way it is. SASE holds both as memory webs: keyed collections of small notes — one term or one immutable decision record apiece — fetched by keyword, with a logged reason, only when the work needs it. The glossary keeps agents speaking my language; the decisions web keeps them from relitigating choices I've already made.
```
