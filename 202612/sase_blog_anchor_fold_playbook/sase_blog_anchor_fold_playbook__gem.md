# Why Mark Zettels as Anchor vs. Fold — and What You Do With Each

> **Research query:** `sase_blog_from_album_to_v1.md` recommends marking each
> `sase_blog_zettel` record as `anchor`, `fold`, `later`, or `cut`, and I was planning
> to change the `status` field's `Ready` choice to `Fold` and `Draft` choice to
> `Anchor` — then realized I'm not sure why I'm doing it. What will I actually do with
> an `anchor` record, what will I do with a `fold` record, and how do those actions
> bring me closer to a finished blog post?
>
> **Date:** 2026-12-06 · **Researcher:** `gem` · **Live album state verified:** 70
> `🌱 seed` records across 14 sections (2,150 claim words; 1 `## Draft` stub; 0 cards
> past `seed`).

---

## Bottom line

Pausing before editing the schema was the right instinct — and it obeys
`decisions:corpus-before-mechanism` (*never build or mutate taxonomy unless you know
the downstream action it drives*). The confusion came from a real gap in
`sase_blog_from_album_to_v1.md`: that report retired per-record drafting (making
`draft` and `ready` dead states) and told you to sort every card into
**anchor / fold / later / cut** *"using the album's existing statuses"*, without
showing where `anchor` and `fold` live or what your hands and voice do differently
with each one at the desk.

Here is the plain-English answer:

1. **Why split surviving cards into `anchor` vs. `fold` instead of just "keep"?**
   Because 70 flat cards look like 70 equal writing assignments (~10,000+ words of
   repetitive feature catalog). Splitting surviving v1 cards into **~15–25 Anchors**
   and **~20–25 Folds** establishes *rhetorical hierarchy* before you write a word:
   which ideas get a real stage, and which ideas ride shotgun inside a neighbor's
   paragraph.
2. **What you do with an `anchor` record:** Before drafting, you read all anchors
   together (`tracks/status/anchor.md`) as a 5-minute sanity check of the entire essay's
   spine. During a section sitting, each anchor is your speaking prompt for **one full
   beat (~100–250 words, 1–3 paragraphs)** in `sase_blog_contents.md`: *lived pain →
   SASE move → concrete proof/screenshot → honest trade-off*. Once spoken and cleaned,
   you flip it to **`📌 Placed`**.
3. **What you do with a `fold` record:** A fold **never gets its own `###` subheading
   or standalone setup paragraph.** During the same section sitting, you weave it into a
   host anchor using one of **five concrete moves** (example, citation/proof, opener
   quip, compact list, or transition bridge) in **1–3 sentences**, then flip it to
   `📌 Placed`. Just as important: if a fold stalls your voice or feels like a detour
   when spoken, you drop it guilt-free straight to **`⏭️ Later`** or **`✂️ Cut`**.
4. **Is replacing `Draft → Anchor` and `Ready → Fold` in `status` a good idea? Yes —
   with one mechanical catch.** Because per-card drafting is retired and both `draft`
   and `ready` currently have **0 records**, replacing them in `status` adds zero new
   fields and unlocks Bob's existing UI for free (live `⚓`/`📎` badges on every
   `tracks/section/*.md` teleprompter page, an automatic `tracks/status/anchor.md`
   essay-spine view, an automatic burn-down tally on `sase_blog_zettel.md`, and an
   untouched `sase_blog_zettel.base` view). **The catch:** replace the **stored YAML
   keys** (`draft` → `anchor`, `ready` → `fold`), not just their display labels — and
   put `anchor` before `fold`. Cap the edit at 5 minutes, then triage.

```mermaid
---
title: "How do Anchor and Fold zettels become blog prose?"
accTitle: "From seed zettel through triage into manuscript prose"
accDescr: "A seed zettel enters one triage pass. Cards outside v1 go to Later or Cut. Surviving cards split into Fold, which weaves into a sibling anchor as 1 to 3 sentences (or drops to Later or Cut if it breaks flow), and Anchor, which gets a full 100 to 250 word beat during section dictation. Any covered Anchor or Fold moves to Placed in the manuscript."
config:
  layout: dagre
  flowchart:
    rankSpacing: 22
    nodeSpacing: 22
    wrappingWidth: 220
---
flowchart TD
  SEED["`**Seed zettel**<br/>One claim in album`"]
  Q1{{"`**In v1 essay?**`"}}
  PARK["`**Later or Cut**<br/>Parked outside v1`"]
  Q2{{"`**Carries own beat?**`"}}
  FOLD["`**Fold**<br/>1-3 sentences in sibling`"]
  ANCHOR["`**Anchor**<br/>Full beat, 100-250 words`"]
  DICTATE["`**Section dictation**<br/>Write in manuscript spine`"]
  PLACED["`**Placed**<br/>Covered; edit spine only`"]

  SEED ==> Q1
  Q1 -->|No| PARK
  Q1 ==>|Yes| Q2
  Q2 -->|"No, supports<br/>sibling"| FOLD
  Q2 ==>|Yes| ANCHOR
  FOLD -.->|"Breaks flow<br/>when spoken"| PARK
  FOLD -->|"Example, quote,<br/>or clause"| DICTATE
  ANCHOR ==>|"Pain, claim,<br/>proof, trade-off"| DICTATE
  DICTATE ==>|"Prose lands<br/>in spine"| PLACED

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class SEED,ANCHOR,FOLD,DICTATE focus
  class Q1,Q2 decision
  class PLACED outcome
```

*Figure 1. One triage pass assigns each `seed` zettel its pre-drafting work order —
`anchor` for a full beat, `fold` for 1–3 supporting sentences inside a sibling anchor,
or `later`/`cut` to park outside v1. During section dictation into
`sase_blog_contents.md`, any covered anchor or fold transitions to `placed` (edit the
manuscript from then on), while folds that break flow drop cleanly to `later` or `cut`.
Verified with Mermaid CLI 12.0.0 under the Highlights PDF config (SVG 626.2 × 820 px,
fit 100%).*

---

## 1. Why split surviving cards into `anchor` vs. `fold` at all?

### Where the album actually sits today (2026-12-06)

Between the Dec 4 research report and today, the album kept growing while zero cards
entered prose:

| Live metric (`~/bob/sase_blog_zettel/`) | Dec 4 (`from_album_to_v1`) | Dec 6 (live audit) | Implication |
| --- | ---: | ---: | --- |
| Total zettel records | 65 | **70** | +5 records (`five_layers_of_yaml`, `a_gate_is_an_or_of_ands`, `gate_answers_carry_inputs`, `plan_gates_have_five_outcomes`, `areas_of_responsibility`); 2 more capture tasks still open on `sase_blog.md` |
| Records still `status: seed` | 65 / 65 | **70 / 70** | `draft`, `ready`, `placed`, `later`, `cut` are all still at 0 |
| Album sections (`section:`) | 15 | **14** | `tools` + `project` merged into `🧰 Agent Workbench`; 8 subsections nested cleanly under `what` |
| Total `claim:` words | ~1,987 | **2,150** | A full skeleton of ideas, with only 1 card (`skills_should_be_procedural_memories`) holding any `## Draft` prose |
| Linked in `sase_blog_contents.md` | 61 / 65 | **66 / 70** | Missing the 4 Dec 5–6 cards; `sase_blog_drafts.md` still has 35 blocked tasks |

Notice what happened on Dec 5 in `🚦 Gates`: you went from 2 gate cards to **5 gate
cards** (`plan_mode_is_a_gate`, `a_gate_never_blocks_an_agent`,
`a_gate_is_an_or_of_ands`, `plan_gates_have_five_outcomes`,
`gate_answers_carry_inputs`). That is great *atomic thinking* — and it demonstrates
*why* a binary "Keep vs. Cut" triage breaks down. All five gate claims are true, sharp,
and relevant to v1. If your only choices are "Keep" or "Cut," you either keep all five
at equal weight or throw away real insight.

### Three reasons a flat "Keep" bucket stalls the post

1. **Uniform weight turns an essay into a 10,000-word catalog.**
   The original November `draft` bar (`≥150 unedited words` per card) assumed 12–18
   cards. At 45–50 surviving cards, treating every kept card as a standalone unit forces
   **7,000–11,000 words of zero-draft** and makes you explain shared background four
   separate times inside tightly coupled clusters (the 5 `🚦 Gates` cards, the 8
   `🔁 Turn` cards, the 6 `📜 Macros` cards, the 6 `🧰 Agent Workbench` cards).
2. **Flat cards pull you into "knowledge-telling" instead of "knowledge-transforming."**
   In cognitive writing research, Bereiter & Scardamalia (1987) distinguish
   *knowledge-telling* (reciting what you know topic by topic in a flat sequence) from
   *knowledge-transforming* (subordinating facts, mechanisms, and examples to a smaller
   set of persuasive claims shaped for a reader). A flat list of 50 kept zettels puts
   your brain in knowledge-telling mode: feature 1, then feature 2, then feature 3.
   That produces the exact reference-manual sprawl flagged in
   `blog00_launch_post_review_consolidated` — and echoes your own literature note on
   Bob Doto's *A System for Writing* (`~/bob/lit/system_for_writing.md`, p. 146):
   *"Ideas need to earn their place. Choose only those that enhance the piece, which
   may not be the same as those that enhance the ego."*
3. **Deciding weight *while* speaking overloads working memory.**
   Ronald Kellogg's experimental studies on writing and working memory (Kellogg, 1988;
   1990) show that **planning** (deciding scope, structure, and relative importance)
   and **translating** (turning ideas into natural sentences) compete for the same
   limited executive capacity. When you sit down with a microphone facing five unmarked
   `🌱 Seed` cards in `🚦 Gates`, you have to ask *mid-sentence*: *"Wait — do I explain
   `OR of ANDs` as its own mini-section here, or just mention it in passing? If I go
   deep here, is the post going to hit 9,000 words?"* That micro-hesitation is what
   killed Wave 1. Labeling `anchor` vs. `fold` once — while you can see all 70 cards in
   one view — **pre-computes the proportionality decision** so your drafting session is
   purely *translating*.

---

## 2. What you actually do with an `Anchor` record

An **Anchor** is a **load-bearing beat** of the essay. If you deleted it, the post
would lose a pillar of its argument or its personal arc.

### How a card earns `anchor` (the 3-question test)

Mark a card **`⚓ Anchor`** only when at least two of these are true:

1. **A skeptical senior engineer could push back on it**, so it *needs* 1–3 paragraphs
   of reasoning to earn agreement (not just a quick assertion).
2. **You have lived evidence only you can tell** — a specific failure, a scar, a
   screenshot, a decision-record story, or a real trade-off.
3. **Removing it breaks the section's point** (not merely trims a nice detail).

**Budget rule:** Aim for **~15–25 Anchors across the whole post** (roughly **1–3 per
section**). If a section ends up with 5 Anchors, either two of them are really Folds
or the section is doing two jobs. For reference, the 9 cards all prior triage maps
unanimously called Anchors (`sase_is_a_meta_harness`, `mayor_vs_cockpit`, `why_a_tui`,
`research_swarms`, `sase_is_too_complex`, `ai_slop`, `tree_shaker_not_a_jelly_maker`,
`out_of_tokens`, `swes_only_build_factories_now`) all pass all three questions easily.

### What your hands and voice do with an `anchor` at each stage

| Stage | Concrete action for an `⚓ Anchor` record | What you do **NOT** do |
| --- | --- | --- |
| **1. Before writing (whole-post check)** | Open `tracks/status/anchor.md` after triage and read all ~15–25 Anchor claims top-to-bottom in 5 minutes. Ask: *"If these ~20 beats were the entire essay, would it hang together?"* Re-balance any crowded or empty section here. | Do not open individual zettel files to polish claim wording or run more research swarms. |
| **2. Opening a section sitting** | Open `tracks/section/<sec>.md` in a split pane next to `sase_blog_contents.md`. Scan the `⚓ Anchor` cards first: those are the **2–3 main stops** you will walk through in this sitting. | Do not draft prose inside the zettel's `## Draft` section. Prose lives only in `sase_blog_contents.md`. |
| **3. Dictating / writing the beat** | Give each Anchor **~100–250 words (1–3 paragraphs)** straight into `sase_blog_contents.md` using the 4-part beat shape: **(a) Pain** (what broke or annoyed you), **(b) SASE move** (translate the claim into spoken English), **(c) Proof** (one episode, number, or screenshot — drop `[VERIFY: ...]` instead of stopping to look it up), **(d) Trade-off** (what it costs or what's still rough). | Do not copy-paste the `claim:` sentence verbatim as finished prose (Ahrens' "translate, don't copy"). |
| **4. Closing the sitting** | Flip the covered Anchor from `anchor` → **`📌 Placed`** (`bob records update zettel <stem> -s status=placed`). | Never edit the zettel again for prose changes; from now on, `sase_blog_contents.md` owns it. |

---

## 3. What you actually do with a `Fold` record

A **Fold** is **subordinate material** that makes a nearby Anchor sharper, funnier, or
more concrete — without deserving its own setup paragraph or subheading.

### How a card earns `fold`

Mark a card **`📎 Fold`** when:

- Its point belongs in v1, **and**
- Giving it 150+ words would either **repeat a sibling Anchor's setup**, **drift into
  API/reference docs**, or **stretch a 1-sentence quip/example into filler**.

### The 5 concrete Fold moves (how a Fold actually lands in prose)

"Fold into a sibling" feels vague until you see the five actual shapes a Fold takes
when you sit down to speak a section:

| Fold move | How it lands in `sase_blog_contents.md` | Target length | Live example from `sase_blog_zettel/` |
| --- | --- | --- | --- |
| **1. Example fold** | Parent Anchor states the principle; Fold supplies the concrete instance right after *"For example…"* | 1–2 sentences | `the_wait_directive` inside `agent_control_flow` (plus the `%wait` screenshot); `plan_gates_have_five_outcomes` inside `plan_mode_is_a_gate` |
| **2. Proof / citation fold** | Parent Anchor makes the bold bet; Fold supplies the external quote, metric, or receipt. | 1 sentence | `microsoft_ceo_thinks_model_agnostic_architecture_is_good` (Nadella quote) inside `sase_is_a_meta_harness`; `commit_tags` inside `host_owned_completion` |
| **3. Opener / aphorism fold** | Fold becomes the punchy opening or closing line of its parent Anchor's paragraph. | 1 sentence | `subagents_are_not_enough` opens `turn_session_clan_tribe`; `beads_and_birds` (*"beads are to bugs what airplanes are to birds"*) opens `plans_that_scale`; `memory` (*"every wrong way possible"*) opens `🧠 Memory` |
| **4. Compact list fold** | 3–4 low-drama sibling Folds collapse into one tight summary paragraph or a 3-bullet list showing unglamorous chores. | 1–2 lines per card | `auto_retry_agent_failure` + `usage_limits_and_api_costs` + `agent_cli_installs_and_updates` inside `🤖 Agent CLIs` (or the 4 surviving Future Work bullets) |
| **5. Transition / bridge fold** | Fold acts as the 1–2 sentence connective tissue carrying the reader from Anchor A to Anchor B. | 1–2 sentences | `finalizers` (*"choose-your-own-adventure doors that end a turn"*) bridges `agents_are_single_turn` into `host_owned_completion` |

### What your hands and voice do with a `fold` during and after a sitting

1. **At the start of a sitting:** Glance at the `📎 Fold` cards on
   `tracks/section/<sec>.md` and mentally attach each one to its host `⚓ Anchor`
   (*"When I talk about `plan_mode_is_a_gate`, I'll mention the 5 outcomes and typed
   inputs in two quick sentences."*).
2. **While dictating:** Drop it inline while speaking the host Anchor. **Never start a
   new `###` subheading for a Fold**, and never explain the surrounding subsystem a
   second time just to introduce it.
3. **At the end of the sitting — use the Fold Escape Hatch:**
   - If you naturally wove the Fold into the section → flip it to **`📌 Placed`**.
   - If you forgot to mention it while talking, or mentioning it felt like a tangent →
     **do NOT force a paragraph onto the page just to check a box.** Flip it straight
     to **`⏭️ Later`** or **`✂️ Cut`**. Folds are explicitly **permission to shed
     without guilt** — keeping an essay fast matters more than batting 1.000 on your
     own note cards.

### Side-by-side summary of all four triage buckets

| Triage label | Essay role | Prose budget | Own heading? | What you do in a sitting | Status after sitting |
| --- | --- | --- | --- | --- | --- |
| **`⚓ Anchor`** | Load-bearing pillar | ~100–250 words (1–3 ¶) | Yes (or clear beat) | Dictate full 4-part beat (pain → move → proof → trade-off) | `📌 Placed` |
| **`📎 Fold`** | Supporting detail / proof / quip | ~15–60 words (1–3 sentences) | **No** | Weave into a host Anchor via one of the 5 Fold moves | `📌 Placed` (or drop to `⏭️ Later` / `✂️ Cut` if it breaks flow) |
| **`⏭️ Later`** | Future post fuel | 0 words in v1 (or 1-line link) | No | Skip completely during v1 drafting | Stays `⏭️ Later` |
| **`✂️ Cut`** | Out of scope / signpost / stale | 0 words | No | Skip completely; kept on record in album | Stays `✂️ Cut` |

---

## 4. Worked examples from your live album

### Worked example A: `🚦 Gates` (5 live cards, updated Dec 5)

Look at what is actually sitting in `tracks/section/what/gate.md` right now:

1. `plan_mode_is_a_gate` — *"Plan mode is one instance of a deeper primitive — a durable, command-backed gate that pauses work until a human or rule answers."*
2. `a_gate_never_blocks_an_agent` — *"Creating a gate ends the agent's turn; the host owns the wait, so a human checkpoint never holds a live model or a runner slot hostage."*
3. `a_gate_is_an_or_of_ands` — *"OR names mutually exclusive ways out; AND names the independently selectable commands on one way. Answering runs a non-empty subset of exactly one branch in order."*
4. `plan_gates_have_five_outcomes` — *"A plan gate can be represented as `(accept AND commit) OR reject OR feedback` and thus has five possible answers (accept, commit, accept+commit, reject, or feedback)."*
5. `gate_answers_carry_inputs` — *"A gate's answer can carry inputs that are configured by the gate and set by a human when answering the gate. These are how a plan gate's coder options and decisions work, for example."*

**Without Anchor vs. Fold (5 equal cards):** You stare at 5 `🌱 Seed` cards and feel
obligated to write 5 mini-essays (~150–200 words each = **800–1,000 words on Gates
alone**). You end up re-explaining what a gate is five times, spending 200 words on
Boolean algebra before the reader cares why gates exist, and drifting into schema
documentation for `gate_answers_carry_inputs`.

**With Anchor vs. Fold (2 Anchors + 3 Folds → ~300–350 words in one 🍅):**

- **Beat 1 — `⚓ Anchor`: `plan_mode_is_a_gate` (~160 words)**
  - *Pain → Move:* Every agent CLI ships "plan mode" as a special one-off feature;
    building SASE convinced me it's actually one instance of a general primitive — a
    durable, command-backed gate that pauses work until a human or rule answers.
  - **`📎 Fold` (`a_gate_is_an_or_of_ands` + `plan_gates_have_five_outcomes`,
    Example/Mechanism Fold, ~45 words woven right into Beat 1):** Under the hood, a
    gate is just an OR of ANDs — mutually exclusive ways out, each carrying
    independently selectable commands — which means a plan gate reduces to
    `(accept AND commit) OR reject OR feedback`, giving five real outcomes from one
    tiny algebra.
  - **`📎 Fold` (`gate_answers_carry_inputs`, Detail Fold, ~25 words — or drop to
    `⏭️ Later` if it feels too spec-y while talking):** Because a gate's answer can
    also carry typed inputs (which coder model to dispatch, which plan decisions I
    toggled), answering hands structured state straight to the next step.
- **Beat 2 — `⚓ Anchor`: `a_gate_never_blocks_an_agent` (~130 words)**
  - *Pain → Move → Proof → Trade-off:* The crucial design rule is that creating a gate
    stages the handoff and **ends the agent's turn** — the host owns the wait, so
    walking away from the keyboard for three hours never holds a live provider session
    or a runner slot hostage *(note: describe the current staged-handoff + host-adoption
    path per `decisions:handoffs-end-through-host-completion`, not the old kill-era
    path)*. Trade-off: every continuation has to survive across a cold turn boundary.

**Result:** All 5 cards land cleanly in `sase_blog_contents.md`, all 5 flip to
`📌 Placed` (or 4 `Placed` + 1 `Later`), the section reads like a sharp engineering
insight instead of an API manual, and it takes **one Pomodoro instead of four**.

### Worked example B: `🧠 Memory` (3 live cards, updated Dec 6)

In `tracks/section/what/memory.md`:

- **`📎 Fold` (Opener Fold): `memory`** (*"AGENTS.md files are not enough"* + your note
  *"I've implemented memory every wrong way possible, so I have to be converging on a
  solution soon, right?... Right?!"*) → **2-sentence opening hook** for the section,
  setting self-aware tone instead of padding 150 words around a 10-word claim.
- **`⚓ Anchor`: `glossary_and_decisions_memory_webs`** (~200 words) → Core beat
  explaining cold-start agents, keyword-fetched memory webs with logged reasons, and
  your **brand-new Dec 6 concrete receipt** (`[[bob#^ref-wip-vs-waiting]]` +
  `img/20261206_095016.png` — a research swarm citing an existing decision record to
  push back on a change you proposed!).
- **`⚓ Anchor` (or `📎 Fold`): `skills_should_be_procedural_memories`** (~90–130 words)
  → You **already wrote 70 words of pure voice** in its `## Draft` section; bring it
  into `sase_blog_contents.md` as the closing beat (or honest mistake aside) of Memory
  and flip all 3 cards to `📌 Placed`.

---

## 5. Evaluating your schema plan: changing `Draft` → `Anchor` and `Ready` → `Fold`

You planned to repurpose the `status` field's `Draft` choice into `Anchor` and its
`Ready` choice into `Fold`. Checking that idea against the `bob-cli` album contract
(`docs/records.md`, verified in the opened `bob-cli` checkout) and
`decisions:corpus-before-mechanism` shows it is **actually a sharp improvement** over
the vague wording in `sase_blog_from_album_to_v1.md` — provided you handle three small
mechanics cleanly.

### Comparing the three ways to store Anchor/Fold

| Option | How it works | What you get for free in Bob | Costs / trade-offs | Verdict |
| --- | --- | --- | --- | --- |
| **A. Replace dead `draft` & `ready` in `status` with `anchor` & `fold`** *(your plan, cleaned up)* | `status` becomes `seed → anchor / fold → placed` (+ `later` / `cut`). Zero new fields. | **1.** Live `⚓`/`📎` badges on every `tracks/section/*.md` teleprompter page.<br>**2.** Auto-generated `tracks/status/anchor.md` = 1-page whole-essay spine.<br>**3.** Live album burn-down tally (`70 seed` → `20 anchor · 22 fold · 22 later · 6 cut` → `42 placed`).<br>**4.** `sase_blog_zettel.base` (`🧭 By section`) already hides `cut`/`later` and keeps everything else visible with zero edits. | `placed` overwrites whether a card started as `anchor` or `fold` (harmless — see below). Retires per-card `draft`/`ready` (already unused at 0/70). | **Recommended** if you want triage visible inside Bob tracks & tallies. |
| **B. Keep `status` untouched; mark `· A` / `· F` inline in `sase_blog_contents.md`** | `status` stays pure lifecycle (`seed → placed / later / cut`); weights live as text markers next to `→` links in the spine. | Zero album YAML edit; works right inside the file where you write. | `tracks/section/*.md` pages stay blind (`🌱 Seed` on every card); no `tracks/status/anchor.md` whole-spine view; `draft`/`ready` sit as dead choices; 4 Dec 5–6 cards aren't even in `sase_blog_contents.md` yet. | Viable zero-schema fallback if you want to skip editing `sase_blog_zettel.md` altogether. |
| **C. Add a new `weight`/`tier` field beside `status`** | 4th album field (`anchor`/`fold`) + existing 6-choice `status`. | Preserves `anchor`/`fold` metadata even after `status: placed`. | Extra field to maintain on 70 files; redundant `tracks/weight/` pages; keeps dead `draft`/`ready` states alive; violates `decisions:corpus-before-mechanism`. | **Not recommended** (mechanism ahead of need). |

### Three mechanical details to get right if you choose Option A

1. **Change the stored YAML keys, not just the display labels.**
   Per `bob-cli/docs/records.md`, `choice.set` only edits `label`, `emoji`, and
   `description` — it **never renames the stored choice key**. If you merely relabel
   `draft` → `⚓ Anchor`, every record still writes `status: draft`, the track file
   stays `tracks/status/draft.md`, and `bob records update zettel <stem> -s status=anchor`
   will fail. Because `draft` and `ready` both currently have **`count = 0`**, you can
   cleanly delete both unused keys and add real `anchor` and `fold` keys (directly in
   `sase_blog_zettel.md` YAML, or via `choice.remove` + `choice.add` in
   `bob albums update`), then run `bob albums sync`.
2. **Order `anchor` before `fold`, and update `placed`'s description.**
   Don't keep `ready`'s old slot if it puts `fold` ahead of `anchor` — declare the
   exact workflow order: `seed` → `anchor` → `fold` → `placed` → `later` → `cut`. That
   way every album and track tally reads cleanly left-to-right (`⚓ 20 anchor · 📎 22 fold · 📌 10 placed …`),
   and `tracks/status/seed.md` emptying to 0 is your unmistakable triage-complete
   signal. Also change `placed`'s description from *"Pasted into the article spine"* to
   *"Covered in the article spine"*, since you are dictating rather than pasting.
3. **Treat "`placed` overwrites `anchor`/`fold`" as a feature, not a flaw.**
   `anchor` and `fold` are **pre-drafting work orders** (*"how much room does this idea
   get when I open the mic?"*). Once a section's prose exists in
   `sase_blog_contents.md`, the manuscript itself — not album metadata — is the
   authority for how big each idea is. You never need a card that is already `placed`
   to remember its pre-drafting tier.

### Drop-in `status:` block (compliant with `bob albums check`)

Every description below follows `bob-cli/docs/records.md` (single present-tense
sentence, ≤140 chars, no restated label/emoji):

```yaml
    status:
      required: true
      values:
        seed:
          label: 🌱 Seed
          description: A title and a real one-sentence claim; not yet triaged for this post.
        anchor:
          label: ⚓ Anchor
          description: Carries a dedicated 100–250 word beat with a story, proof, or trade-off in v1.
        fold:
          label: 📎 Fold
          description: Weaves into a sibling anchor as 1–3 sentences, a clause, or a bullet in v1.
        placed:
          label: 📌 Placed
          description: Covered in the article spine; from now on, edit the article, not this zettel.
        later:
          label: ⏭️ Later
          description: Kept for a future post, not this one.
        cut:
          label: ✂️ Cut
          description: Dropped from this post, but kept on record.
      description: Triage each seed to anchor, fold, later, or cut; move used cards to placed once covered in the spine.
```

**Guardrail against productive procrastination:** Changing those ~15 lines of YAML and
running `bob albums sync` takes **under 5 minutes**. Do not build new Bob features,
Base formulas, or scripts around it — make the edit once and immediately triage the
70 seeds.

---

## 6. How these actions bring you closer to a completed blog post

Labeling `anchor` and `fold` is **not** extra bookkeeping — it is the single pivot
that turns an unfinishable 70-card collection into a finishable 4,000–5,500-word essay:

1. **It cuts your actual writing surface by ~65–70% before you write word one.**
   Right now your brain looks at `🌱 70 seed` and feels a 10,000-word mountain. After
   one 30–45 minute triage pass, the tally drops to something like
   `⚓ 20 anchor · 📎 22 fold · ⏭️ 22 later · ✂️ 6 cut`. You no longer have 70 pieces to
   write — you have **~20 beats across ~8–12 short dictation sittings**.
2. **It kills mid-sitting paralysis by separating deciding from speaking.**
   When you open `tracks/section/what/gate.md` beside `sase_blog_contents.md` and see
   two `⚓ Anchor` badges and three `📎 Fold` badges, you know the exact job before you
   press the WisprFlow hotkey: spend your energy telling the two real stories, weave in
   the supporting clauses where they fit, and drop any fold that breaks your flow.
3. **It turns `sase_blog_zettel.md` into an honest finish line.**
   For three weeks, adding seeds felt like progress while the manuscript stayed at 0
   new body sections. Once `seed = 0`, every single writing sitting visibly burns down
   `anchor` and `fold` into `placed`. **When `seed = 0`, `anchor = 0`, and `fold = 0`,
   the full v1 body draft is done.**
4. **It prevents the post from turning into reference docs on the first pass.**
   Putting an explicit cap on Anchors (~15–25) forces every big slot to carry tension,
   lived experience, and honest trade-offs, while subordinating mechanics and edge
   cases into Folds (or `sase.sh` links and `⏭️ Later` follow-up posts). That saves you
   from writing 5,000 words of architecture catalog only to cut half of it later.

### Immediate next sitting (no more research required)

1. **5 minutes:** Swap `draft`/`ready` → `anchor`/`fold` in `~/bob/sase_blog_zettel.md`
   and run `bob albums sync`. Stop capturing new seeds (hold `^tui-section` and
   `^interfaces-record-future` as `later` or `## Notes` unless they displace an
   existing card).
2. **1 🍅 (25–45 min):** Triage all 70 `🌱 seed` cards into `anchor`, `fold`, `later`,
   or `cut` (start by marking the 9 unanimous anchors from your own Highlights note on
   `ref/chat/sase_blog_from_album_to_v1`, then sweep section by section until
   `tracks/status/seed.md` hits **0**).
3. **5 minutes:** Skim `tracks/status/anchor.md` top-to-bottom. If you have >25 Anchors,
   demote the weakest 5–8 to `fold` or `later`.
4. **Next 🍅:** Open `tracks/section/close.md` or `tracks/section/not_ready.md` beside
   `sase_blog_contents.md`, hit WisprFlow, speak the Anchors with their Folds woven in,
   and mark the first 3–4 cards **`📌 Placed`**.

---

## Sources and verification trail

### Internal primary material (audited 2026-12-06)

- **Prior research reports (audited `sase artifact read`):**
  - `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md` plus its
    underlying swarm reports `__cld.md` (A/B/C tier model, claim skeleton), `__gem.md`
    (Anchor/Fold/Later/Cut definitions, 65-card cheat sheet, Pomodoro ledger),
    `__cdx.md` (12–18 anchor essay brief), and `__grk.md` (spine vs. mention cut pass).
  - `research:202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review.md`
    (thesis, credibility checks, contradiction catches).
- **Live Bob vault audit (read-only):** `~/bob/sase_blog_zettel.md`,
  `~/bob/sase_blog_zettel.base`, `~/bob/sase_blog.md`, `~/bob/sase_blog_drafts.md`,
  `~/bob/sase_blog_contents.md`, all 70 records under `~/bob/sase_blog_zettel/` (count,
  statuses, sections, claim words, `## Draft`, `## Notes`, spine link diff), generated
  track pages under `~/bob/sase_blog_zettel/tracks/`, Bryan's Highlights annotations in
  `ref/chat/sase_blog_from_album_to_v1.md`, `lib/chat/sase_blog_drafting_in_records.md`,
  `lib/chat/sase_blog_zettel_album_guide.md`, and Bryan's literature notes in
  `~/bob/lit/system_for_writing.md` and `~/bob/lit/zettel_method.md`.
- **Bob album contract (`sase repo open bob-cli`, read-only):** `docs/records.md`
  (Grouping field rules, `tracks/` generation, `choice.set` vs. key removal/addition,
  choice description lint rules) and `docs/highlights-create.md` (Album Reading Edition
  rendering).
- **SASE memory (audited `sase memory read`):** `roster:decisions` (governing records
  `decisions:corpus-before-mechanism` and
  `decisions:handoffs-end-through-host-completion`) and `sase_artifacts.md`.

### External method grounding (context only — no new reading recommended)

- **Bereiter, C., & Scardamalia, M. (1987).** *The Psychology of Written Composition.*
  Lawrence Erlbaum Associates. (Knowledge-telling vs. knowledge-transforming and
  rhetorical subordination.)
- **Kellogg, R. T. (1988).** "Attentional overload and writing performance: Effects of
  rough draft and outline strategies." *Journal of Experimental Psychology: Learning,
  Memory, and Cognition*, 14(2), 355–365; and **Kellogg, R. T. (1990).** "Effectiveness
  of prewriting strategies as a function of task demands." *American Journal of
  Psychology*, 103(3), 327–342. (Separating structural planning from text translation
  to relieve working-memory overload.)
- **Doto, B. (2024).** *A System for Writing.* Already finished in Bryan's library
  (`ref/zorg/system_for_writing/system_for_writing_ref.md`, 10/10 chapters; notes in
  `~/bob/lit/system_for_writing.md`, p. 146: *"Ideas need to earn their place"*).
- **Ahrens, S.** *How to Take Smart Notes* (via Matuschak / prior SASE blog research:
  "translate, don't copy").

*Library check (`bob ref find`, 2026-12-06): 1 of 4 cited method works already in your
library (1 finished: Bob Doto's A System for Writing); the remaining 3 are cited strictly
as empirical context, with zero new reading recommended before v1.*
