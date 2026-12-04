# Finishing the SASE Blog Post From a Full Zettel Album

> **Research question:** What is the best approach for finishing the SASE blog post now
> that `~/bob/sase_blog_zettel/` is close to full (65 seed zettels across 15 sections)?

## Bottom line

**Stop treating `sase_blog_zettel/` as a 65-file prose factory and pivot to a 5-phase
"Triage → Voice-to-Spine → Highlights Edit → Slim Launch Gate" workflow (~20–28
Pomodoros, ~2–3 weeks at your real pace).**

The album already succeeded at its highest-leverage job: **discovery, scoping, and
voice-authentic claim crystallization** — 65 records holding **1,987 words of sharp
claims** in your own voice. Trying to draft all 65 zettels to `≥150` words via the
current `sase_blog_drafts.md` wave plan is the single biggest threat to shipping:

1. **The math breaks at 65 records.** The November album guide was designed for 12–18
   records (~15 manual pastes). At 65 records, drafting every card to 150–250 words
   produces **9,750–16,250 words** (a short book) and takes **80–120+ Pomodoros**
   (4–6+ months at your observed 15–20 🍅/month `sase_blog` pace), guaranteeing another
   round of SASE terminology and fact drift before you publish.
2. **Your own 6-month behavioral data falsifies blank-box drafting.** Across **47
   `sase_blog` Pomodoros** from Oct 1 to Dec 4, 2026, you flew through Highlights PDF
   annotation (10 🍅 in Dec 3–4 alone), vault tooling, and short claim captures (31
   zettels in two days), while **zero Pomodoros** completed a `Zero-draft ≥150 words`
   or `Draft or cut` task. Wave 1 of `sase_blog_drafts.md` rotted (`Next → Ready` after
   2 keeps) because serial wave dependencies gated your highest-energy sections behind
   low-energy structural stubs (`sase_is_many_abstractions`, `recursive_sase_improvement`).
3. **A second hidden blocker sits right behind `v1-draft`.** `sase_pre_blog.md`
   currently gates launch on **33 blocked tasks** across three project files (including
   adding `pi` and `hermes` providers, a Zensical docs redesign, an eval framework,
   reading all of `adr.github.io`, and already-shipped items like dynamic `AGENTS.md`).
   Even if you finish `v1-draft` this month, an unpurged `sase_pre_blog` will stall
   publication into mid-2027.

**Concrete recommendation (four decisive moves):**

- **Freeze the album at 65** and run **one 1–2 🍅 Highlights triage pass** over a
  generated Album Reading Edition PDF (`bob ref create sase_blog_zettel`) to sort all 65
  records into **Anchor** (~24–28), **Fold** (~18–22), **`⏭️ Later`** (~14–18), and
  **`✂️ Cut`** (~2–4), targeting a **3,800–5,000 word** flagship essay.
- **Delete `sase_blog_drafts.md`** (tracks only 28/65 records in 7 serial waves) and
  replace it with **8 flat, unblocked section-draft tasks** in `sase_blog.md` over a
  consolidated 8-section spine in `sase_blog_contents.md`.
- **Draft straight into the spine using your proven modalities** — split-pane section
  track (`sase_blog_zettel/tracks/section/<sec>.md`) + **WisprFlow spoken walkthrough**
  + a strict **"janitor-only" cleanup pass** (zero invented claims) — then edit the
  complete draft via **`bob ref create sase_blog_contents` in Highlights**, with SASE
  agents restricted to **fact/stat verification**, never ghostwriting.
- **Purge `sase_pre_blog.md` now** from 33 blocked tasks down to a **5-item launch
  gate**, moving feature work to `sase_post_blog.md`.

```mermaid
---
title: "Why did the 65-zettel wave plan stall, and what replaces it?"
accTitle: "Today's stalled wave plan versus proposed triage-and-talk spine workflow"
accDescr: "Left column shows today's stalled workflow: 65 seed zettels, 7 serial waves with 28 of 65 tracked, 65 isolated drafts, and a 33-task pre-blog gate. Right column shows the proposed 20 to 28 Pomodoro workflow: freeze and Highlights triage, 8 unblocked spine sections via track and voice, Highlights full-draft edit, and a 5-item launch gate."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 260
---
flowchart TB
  subgraph NEXT["Proposed: 20-28 Pomodoros"]
    direction TB
    N1["`**Freeze + Highlights triage**<br/>Sort 65: Anchor/Fold/Later/Cut`"]
    N2["`**8 unblocked spine sections**<br/>Track + voice · janitor cleanup`"]
    N3["`**Highlights full-draft pass**<br/>Cut 20% · agent fact-check`"]
    N4["`**5-item launch gate**<br/>Publish sase.sh · defer creep`"]
    N1 -.-> N2 -.-> N3 -.-> N4
  end

  subgraph TODAY["Today: stalled 6 months"]
    direction TB
    T1["`**65 seed zettels**<br/>1 draft · 0 ready`"]
    T2["`**7 serial waves**<br/>28/65 tracked · Wave 1 rotted`"]
    T3["`**65 isolated drafts**<br/>~10K+ words · high rewrite tax`"]
    T4["`**33-task pre-blog gate**<br/>Providers, evals, docs redesign`"]
    T1 --> T2 --> T3 --> T4
  end

  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class T1,T2,T3,T4 risk
  class N1,N2,N3 focus
  class N4 outcome
  class N1,N2,N3,N4 proposed
  style TODAY fill:none,stroke:#C0392B
  style NEXT fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

*Figure 1. Today's workflow stalls on serial per-zettel drafting and a 33-task pre-blog
backlog; freezing the album, triaging in Highlights, drafting 8 unblocked spine sections
by voice from generated track pages, and trimming the pre-blog gate cuts time-to-ship
to ~20–28 Pomodoros. Verified with Mermaid CLI 12.0.0 under the Highlights PDF config
(SVG 712.7 × 505 px, fit 91.6%).*

---

## 1. Ground-Truth Audit (Verified 2026-12-04)

Every metric below was measured directly against `~/bob` and `sase` HEAD (`394ad95ba2`).

### 1.1 State of the Album, Spine, and Drafts Project

| Artifact | Measured State (2026-12-04) | Structural Finding |
| --- | --- | --- |
| `~/bob/sase_blog_zettel/` | **65 zettels**, 15 sections, **1,987 claim words** (avg 30.6 w/zettel; 12 claims are already 40–109 w) | **65/65 are `🌱 seed`**. Only **1** (`skills_should_be_procedural_memories`) has `## Draft` prose (**70 words** total). 21 records have `## Notes` (24 bullets). |
| `~/bob/sase_blog_zettel.md` | `bob records check`: 0 errors. `bob albums check`: **21 stale track pages** warning | Running `bob albums sync` immediately refreshes all 15 `tracks/section/*.md` pages. |
| `~/bob/sase_blog_contents.md` | `bob prose outline`: 591 words, 16 sections (226 w preamble + 15 `TODO` stubs + `→` links) | **Missing 4 Dec 4 zettels** (`agent_hijack`, `alternations`, `mentors`, `the_wait_directive`). Still splits `1.9 Services` + `1.10 Plugins` even though album merged them into `automation`. Unresolved `[1]/[2]/[a]/[b]` footnotes. |
| `~/bob/sase_blog_drafts.md` | **35 blocked tasks** (28 `Draft or cut` + 7 `Wave review`) across 7 rigid serial waves | **37 of 65 zettels are missing** (zero coverage for `gate`, `tools`, `automation`, `how_i_use_sase`, `close`). First 3 Wave-1 tasks already rotted (`Next → Ready` after 2 keeps). |
| `~/bob/sase_pre_blog.md` | **20 blocked tasks** + 2 subprojects (`sase_better_plans`: 10; `sase_projects`: 3) = **33 blocked tasks** | Gated *after* `v1-draft` and *before* publishing. Contains major feature creep + already-shipped items (see §6). |
| `docs/blog/posts/` (`sase` repo) | **1 live post** (`structured-agentic-software-engineering.md`, 2,815 w, 2026-07-08) + **9 `draft: true` posts** (~16,600 w) | Live July 8 post is still linked as "Launch essay" in `docs/index.md` and "Start Here" in `docs/blog/index.md`. Relationship between this post and July 8 is still undecided. |

### 1.2 Six Months of Empirical Pattern Evidence

Your daily logs and `done/sase_blog_done.md` reveal a clear, consistent pattern — not
laziness, but a **modality mismatch** between how you naturally generate sharp thinking
and how previous plans asked you to draft:

- **June–July 2026 (AI ghostwriting failed voice check):** Fable generated a full draft
  (`^fable-draft`, Jul 8); you never proofread it and cancelled proofreading Aug 17.
  Lesson: **agents cannot draft your prose**, because fixing someone else's voice feels
  worse than writing from scratch.
- **August–October 2026 (Blank prose sections stalled):** `why_sase.md` stalled at 1
  paragraph + 5 bullets. October's `Spike S0 + 4 zero-drafts` received **4 Pomodoros**
  (Oct 26–Nov 12) and stalled before producing a single zero-draft, triggering the pivot
  to the zettel album.
- **November–December 2026 (Capture and annotation thrived; per-card drafting rotted):**
  Across **47 `sase_blog` Pomodoros** (Oct: 23, Nov: 8, Dec 1–4: 16), you effortlessly
  produced:
  - **68+ Highlights annotations** across `sase_blog_261116` (21), `album_additions`
    (34), and `album_round2` (13) — **10 Pomodoros in Dec 3–4 alone**.
  - **31 new zettel claims in 48 hours** (Dec 3: 17, Dec 4: 14), including paragraphs
    of pure voice (`tree_shaker_not_a_jelly_maker`: 77 w, `bob_task_events`: 109 w,
    `swes_only_build_factories_now`: 44 w).
  - **Zero completed `Draft or cut` tasks** in `sase_blog_drafts.md`, while 3 of 4
    Wave-1 tasks rotted.

**The diagnostic conclusion is unmistakable:** You do not have an *ideas* problem or a
*tools* problem. You have two specific frictions: (1) staring at an empty `## Draft` box
on low-excitement cards, and (2) an album that quietly grew 4× past the 12–18 record
envelope the November workflow assumed.

### 1.3 Concrete Album Conflicts, Drift, and Structural Imbalances Found

Reading all 65 zettels side-by-side exposed issues that will bite you if you draft
blindly:

1. **Direct contradiction — `agent_hijack` vs `delete_stuff`:**
   - `delete_stuff.md` (`future`, Nov 29): *"I should probably delete a bunch of
     features like agent hijacking before implementing anything new."*
   - `agent_hijack.md` (`turn`, Dec 4): celebrates hijack as a core session primitive
     (*"Stopping an agent and giving up its work should be two different buttons..."*),
     reflecting your Dec 4 annotation *"This might be ready now."*
   - **Fix:** Resolve during triage — keep `agent_hijack` as a real capability (or cut
     it) and remove the hijack swipe from `delete_stuff`.
2. **Non-claims and pure signposts disguised as zettels:**
   - `sase_is_many_abstractions` (`what`, 16 w): *"The sub-sections below each describe
     one of these abstractions."* Not an argument; forcing 150 words creates filler.
   - `microsoft_ceo_thinks_model_agnostic_architecture_is_good` (`the_agent_cli`): still
     a TODO command (*"Quote the Microsoft CEO... Link to podcast!"*), not a claim.
3. **Factual drift inside `future` and `macros`:**
   - `goals` (`future`) describes goals as purely future, whereas the Rust-owned
     `goal-ledger` already shipped (`decisions:goal-ledger`); only host binding/claims
     and attention UX remain future (`decisions:goals-host-binds`).
   - `files_not_tracked_by_a_vcs` (`future`) asks for non-VCS file snapshots; note that
     explicit `sase artifact create` snapshots already ship, while automatic capture of
     arbitrary external reads remains future.
   - `memory_and_docs_are_the_same` (`future`) cites Gao & Chen (queued, unread,
     scheduled 2027-01-02) — defer to `⏭️ Later` so an unread paper cannot block v1.
   - `sase_blog_contents.md` preamble says `"Claude, Codex, Muse, Grok, and three others"`
     without listing all 7 (`agy`, `qwen`, `opencode`), and `^intro-v1` explicitly notes
     listing the full provider set.
4. **Heavy section skew & encyclopedia risk:**
   - `1. What is SASE?` currently nests **10 numbered subsections (`1.1`–`1.10`) holding
     44 of your 65 zettels** (68% of the album!) before a reader ever sees `2. How I use
     SASE` (2 zettels).
   - `4. Future Work` holds **9 zettels** (326 claim words — the largest single section
     in the album!), including a 109-word Bob-specific GTD sync design (`bob_task_events`)
     that reads like its own post.
   - Remember `blog00_launch_post_review_consolidated.md`: a 5,400-word, 20-section
     feature inventory felt like homework. Your own literature notes on Bob Doto's *A
     System for Writing* (`~/bob/lit/system_for_writing.md`, p. 146) state the rule:
     **"Ideas need to earn their place. Choose only those that enhance the piece, which
     may not be the same as those that enhance the ego."**

---

## 2. Comparing the Four Viable Approaches

| Criterion | A. Re-wire `sase_blog_drafts` & Draft Zettel-by-Zettel | B. Triage → Section-Level Typing Directly in Spine | C. Triage → Voice/Interview to Spine + Highlights Edit | D. Split Into Tight Manifesto + Linked Deep-Dive Series |
| --- | --- | --- | --- | --- |
| **Core unit** | 65 individual zettel `## Draft` files (7+ serial waves) | 8–10 consolidated sections typed directly in `sase_blog_contents.md` | 8–10 consolidated sections spoken via WisprFlow from track pages → janitor cleanup → Highlights PDF edit | Tight 3.5K–5K flagship essay now; ~15–20 zettels explicitly `⏭️ Later` for follow-up posts |
| **Target length** | 9,500–15,000+ words (book-length) | 4,000–6,000 words | 3,800–5,000 words | 3,500–4,800 words (flagship) + series |
| **Est. Pomodoros to live** | **80–120+ 🍅** (4–6+ months) | **30–45 🍅** (6–10 weeks) | **20–28 🍅** (2–3 weeks) | **18–26 🍅** for flagship |
| **Voice authenticity** | High, if finished | High | **Very high** — spoken cadence matches your best existing claims (`tree_shaker`, `swes_only_build`) | Very high |
| **Fit with your observed habits** | **Poor** — Wave 1 already rotted; blank `## Draft` friction | **Medium** — kills file-switching, but still asks for cold typing | **Excellent** — turns drafting into talking + Highlights PDF editing, your two highest-velocity loops | **Excellent** — cuts the encyclopedia sprawl without throwing away any zettel |
| **Rewrite & staleness risk** | **Severe** — 65 isolated prose blocks repeat context; SASE drifts over months | Low-Medium | **Low** — finishes within weeks while HEAD is fresh | **Low** |
| **Failure mode** | Burnout / abandonment in Wave 2–3 | Slow start on dry sections (`tools`, `project`) | Letting the janitor LLM over-polish your voice if constraints aren't strict | Emotional hesitation to move favorite niche zettels to `⏭️ Later` |

**Why Approach A loses decisively:** Zettelkasten practitioners (Ahrens, *How to Take
Smart Notes*; Matuschak on incremental writing; Doto's *A System for Writing*) all warn
of the exact same trap: once atomic notes give you critical mass, **you must switch
from bottom-up collection to top-down manuscript assembly and editing**. Drafting 65
isolated mini-essays *after* you already know the argument doubles your work — you write
isolated setups 65 times, then delete half of them when stitching them together.

**Why combining B + C + D wins:**
- **D** solves the **scope problem** (turning a 65-card encyclopedia into a sharp
  3,800–5,000 word flagship essay while preserving ~15–18 zettels as `⏭️ Later` fuel for
  the existing `Later Posts` and 9 `draft: true` posts).
- **B** solves the **structural & tracking problem** (deleting the broken 7-wave
  `sase_blog_drafts.md` and replacing it with 8 unblocked section tasks in the spine).
- **C** solves the **activation-energy problem** (leveraging your brand-new Dec 3–4
  Bob features — section track pages and Album/Prose Reading Edition PDFs — alongside
  WisprFlow voice walkthroughs and Highlights editing).

---

## 3. Recommended Execution Plan: Five Phases (20–28 🍅 Total)

### Phase 0: Freeze, Decide, Triage, and Unblock (3–4 🍅)

Complete all five steps below before drafting a single new paragraph:

1. **Hard-freeze `sase_blog_zettel/` for v1.** No more research swarms for new zettels.
   Run `bob albums sync` to clear the 21 stale track warnings. Any stray future idea goes
   directly into a zettel marked `status: later`, never `seed`.
2. **Finish your 3 tiny Dec 4 `bob plan` items (cap at 1 🍅 total):**
   - Pick the **one `bob-cli` feature** for `How I Use SASE` (`^one-bob-e2e-feature`) —
     pick one that already has clean git/bead/plan receipts (for instance, `album tracks`
     or `album reading editions`, both fresh in memory from Dec 3–4, or a tidy `bob-cli`
     feature with one clear epic!).
   - Finish skimming `ref/papers/beyond_the_agent_harness` — **cap at 1 🍅** and take at
     most one citation note onto `sase_is_a_meta_harness` (its already-highlighted
     Page 1 quote — *agent harness vs. factory harness vs. domain layer* — is already
     90% of what you need!).
   - Skip micro-reconciling `1.9 Services` / `1.10 Plugins` separately — the consolidated
     8-section spine in §4 resolves it in one edit.
3. **Make the one positioning decision (5 minutes):**
   - **Recommended call:** Ship this as a **new flagship personal essay** (e.g., *"Why I
     Built SASE (and Why It Still Isn't Ready)"* or *"A Year of Shaking the SASE Tree"*),
     promote it to the top of `docs/blog/index.md` and the `Launch essay` slot in
     `docs/index.md`, and keep the July 8 post (`structured-agentic-software-engineering.md`)
     in the blog archive as the earlier product tour.
   - **Why this unlocks drafting:** Because `docs/start/`, `docs/concepts/`, and the
     July 8 post already explain installation, CLI flags, and basics, **this essay does
     not have to be a manual.** Whenever a section starts drifting into reference docs,
     drop a link to `sase.sh/concepts/...` or `sase.sh/reference/...` and move on.
4. **Run ONE Album Triage Pass in Highlights (1–2 🍅):**
   - Generate the brand-new Album Reading Edition PDF (`bob ref create sase_blog_zettel`
     — `bob#^fix-ref-album-notes` just shipped today!) and read all 65 claims in one
     sitting in Highlights on the Mac.
   - Mark every zettel with one letter in a Highlights comment: **`A`** (Anchor: gets a
     dedicated 100–200 w beat), **`F`** (Fold: 1–3 sentences inside a sibling), **`L`**
     (`⏭️ later`: follow-up post), or **`C`** (`✂️ cut`). Use §4.2 below as your starter
     cheat sheet so you only override where you disagree.
   - Immediately update the `L` and `C` records (`bob records update zettel <stem> --set
     status=later` or `cut`) so the album's `[!records]` counter drops from `🌱 65 seed`
     to `🌱 ~42–46 seed · ⏭️ ~16 later · ✂️ ~3 cut` on Day 1!
5. **Delete `sase_blog_drafts.md` and purge `sase_pre_blog.md` (30 minutes):**
   - Delete or archive `sase_blog_drafts.md` (`^plan-sase-blog-drafts`) and remove its
     dependency from `sase_blog#^v1-draft`.
   - Add **8 flat, unblocked section-draft tasks** directly to `sase_blog.md` (blocking
     `^v1-draft`, with **zero dependencies between sections**).
   - Purge `sase_pre_blog.md` down to the 5 launch-day items in §6.

### Phase 1: Voice-First Section Drafting Straight Into the Spine (8–12 🍅)

Do **not** draft `## Draft` inside 65 separate zettel files. Draft straight into the 8
sections of `sase_blog_contents.md` (or use `bob prose extract sase_blog_contents -s
"<Section>"` if you want a distraction-free single-section tab, then `bob prose inline`
when finished).

**The 1-Pomodoro Section Ritual:**

1. **Minutes 0–3 (Open the teleprompter):** Open the matching generated track page(s)
   (`sase_blog_zettel/tracks/section/<sec>.md`) in an Obsidian split pane next to
   `sase_blog_contents.md`. Every claim and note for that section is already rendered in
   one scroll. Glance only at your **`A` (Anchor)** and **`F` (Fold)** items.
2. **Minutes 3–13 (Speak the section aloud):** Start **WisprFlow** (or a voice memo) and
   explain the section out loud as if talking to an ex-Google engineer who uses Claude
   Code daily. Don't worry about transitions or typos; hit:
   - The lived pain (`😈`) → the SASE abstraction (`😇`)
   - One concrete episode, number, or screenshot (`PROOF`)
   - One honest trade-off or sharp edge
   - *Anti-stall trigger:* If a section feels dry, answer three questions out loud:
     *(1) What broke the last time I needed this? (2) Why didn't the simpler native CLI
     feature cut it? (3) What's still janky about my version?*
3. **Minutes 13–22 (Strict-Janitor Cleanup — optional LLM assist, zero ghostwriting):**
   Either tighten the transcript yourself or run it through a locked-down janitor prompt
   (below). Re-read immediately and restore any blunt phrasing, jokes, or rough edges
   the janitor over-smoothed. Leave `[VERIFY: ...]` tags for stats, commit counts, or
   screenshots — **never stop mid-Pomodoro to look up a number or find a PNG.**
4. **Minutes 22–25 (Burn down the tally):** Mark the section's used zettels `status:
   placed` (`bob records update`). Watching `🌱 → 📌` climb in `sase_blog_zettel.md`
   gives real momentum without double-writing.

> **Strict Anti-Slop Janitor Prompt (for cleaning your spoken WisprFlow transcript)**
>
> *"Clean up this spoken transcript into tight Markdown prose for my technical blog
> post. Hard rules: (1) Use ONLY the ideas, arguments, examples, jokes, and caveats I
> actually spoke or that appear in the attached zettel claims — invent zero new claims,
> metaphors, or transitions. (2) Keep my direct, slightly self-deprecating senior-SWE
> voice and contractions; do not sound like marketing copy or an AI essay. (3) Banished
> filler/AI-isms: delve, testament, realm, crucial, leverage, tapestry, game-changer,
> 'it's not just X, it's Y' cadence spam, and gratuitous bullet lists where a paragraph
> reads better. (4) Remove verbal stumbles ('um', false starts, repeated clauses) and
> fix obvious dictation mis-transcriptions of SASE terms (SASE, macros, patches, beads,
> Textual, pluggy, Tailscale, Gas Town). (5) Wherever I mention a stat, link, paper, or
> screenshot without exact details, insert `[VERIFY: <what to check>]` inline."*

**Draft in energy order, NOT outline order:**
Start your first two sessions with the sections bursting with voice:
- Session 1: **§7 Why SASE Is Still NOT Ready** (`sase_is_too_complex`, `ai_slop`, `fighting_slop`) + **§8 Conclusion** (`tree_shaker_not_a_jelly_maker`, `swes_only_build_factories_now`, `out_of_tokens`) — half of §8 is already written in your claims!
- Session 2: **§6 How I Actually Use SASE** (`research_swarms` 5-stage ladder, `types_of_tokens`, `bob-cli` walkthrough).
- Sessions 3–8: **§1 through §5** in whichever order grabs you that morning.
- **Last:** **`^intro-v1`** (Preamble/Intro) — you already wisely marked this "write
  last" so the promise sentence and stats caveat match what you actually wrote.

### Phase 2: The Highlights Full-Draft Editorial Pass (3–4 🍅)

Once all 8 sections + Intro exist in `sase_blog_contents.md`:

1. Run `bob prose format sase_blog_contents` to normalize numbering and layout.
2. Generate ONE reading edition PDF of the complete manuscript:
   `bob ref create sase_blog_contents` (add `-L` if you want to listen to cadence and
   catch verbal repetition on a walk — optional, since you cancelled the podcast task).
3. **Read the entire post in Highlights on the Mac** — your single highest-leverage
   editing environment. Mark:
   - Duplicate explanations across sections (especially across `macros`, `turn`, `gate`,
     and `project`)
   - Paragraphs that read like docs instead of an essay → replace with a 1-sentence
     pointer to `sase.sh/concepts/...` or `sase.sh/reference/...`
   - Weak transitions between sections
   - Missing `[VERIFY: ...]` items
4. **Apply the 20% Cut Rule:** Aim to cut ~15–20% of raw spoken word count while
   tightening transitions. Every remaining paragraph should earn its slot.

### Phase 3: Agent-Assisted Fact-Check & Selective Media Pass (2–3 🍅)

This is where SASE agents shine **without touching your prose voice**:

1. **Read-only Fact & Terminology Audit (1 SASE agent):** Point an agent at
   `sase_blog_contents.md` and `sase` HEAD to:
   - Resolve every `[VERIFY: ...]` tag (publish-day commit counts across `sase` +
     `sase-core`, tracked Python + Rust LOC, `SASE_AGENT=` and `SASE_MODEL=` trailer
     splits, 7 providers list, open/closed bead & plan counts).
   - Catch terminology drift (`Macros` not `Xprompts`, `Patches` not `ChangeSpec`,
     `Prompt Composer` not `PIW`, `routines`/`jobs` not `Lumberjacks`/`Chops` unless
     explicitly referencing rename history).
   - Verify every external URL, quote, and paper attribution (Satya Nadella podcast,
     Hassan et al. SASE paper, Omnigent, Lei Hua *Beyond the Agent Harness*, Steve
     Yegge Gas Town, Harjot Gill / Pragmatic Engineer).
2. **One bounded adversarial review (optional, strict cap = 1 round, NO new sections):**
   Ask 1–2 agents to play a skeptical Hacker News reader and flag *only* (a) unsupported
   claims, (b) undefined jargon before first definition, and (c) logical contradictions
   (such as `agent_hijack` vs `delete_stuff`). Explicitly forbid suggesting new sections.
3. **Selective media (4–6 visuals max — don't boil the ocean):**
   Reuse existing high-signal screenshots first instead of spending weeks recording new
   VHS tapes:
   - `~/tmp/screenshots/20260616_140429.png` (Claude outage auto-retries)
   - `~/tmp/screenshots/20260619_214831.png` (Alternations / vibe evals)
   - `~/tmp/screenshots/20260616_115015.png` (`%wait` directive)
   - `~/bob/img/20260824_141701.png` (Agent reading 4 related plans via `sase artifact read`)
   - `docs/images/blog/sase_ace_multi_model_fanout_still.png` (or 1 refreshed clip only
     if visibly stale; note `demos/tapes/` were last generated Sep 17, 2026)
   - Optional: 1–2 simple stick-figure/architecture illustrations *only* if they don't
     delay shipping by more than 1 🍅 (your `sase_post_blog` already notes image-gen
     tooling is post-blog).

### Phase 4: Convert, Wire Polls, Build, Ship (2 🍅)

1. Open the 3–5 `type:poll` GitHub issues in `sase-org/sase` referenced in
   `out_of_tokens` and paste their live URLs into the Conclusion.
2. Copy `sase_blog_contents.md` into `docs/blog/posts/<slug>.md` with standard MkDocs
   blog frontmatter (modeled on `structured-agentic-software-engineering.md`).
3. Convert Obsidian syntax in one mechanical pass (agent-assisted is fine here):
   wikilinks → `sase.sh` relative links, embeds → `../../images/blog/...`, footnotes →
   `[^1]`, remove `[a]/[b]` TODOs and `→ [[sase_blog_zettel/...]]` spine stubs.
4. Update `docs/blog/index.md` and `docs/index.md` to feature the new essay.
5. Run `mkdocs build --strict`, spot-check the rendered post locally in a browser, merge,
   and deploy to `sase.sh`.

---

## 4. Proposed Spine Consolidation & Starter 65-Zettel Triage Map

### 4.1 Consolidating 15 Sections (10 Under §1) Into 8 Narrative Chapters

The current `sase_blog_contents.md` nests **10 subsections (`1.1`–`1.10`)** under
`1. What is SASE?`, making the post read like a system specification before the reader
sees how you use it. Collapsing into **8 clean chapters** preserves every core idea
while giving the essay narrative momentum:

| Proposed Chapter | Absorbs Current Album Sections | Target Words | Role in Argument |
| --- | --- | ---: | --- |
| **Intro** *(write last)* | Preamble + `intro` (3) | 400–500 | Pride hook, stats + caveat, promise, `tmux_ai_window`, SASE paper, software factory setup |
| **1. A Meta-Harness, Not an LLM Mayor** | `what` (6) + `the_agent_cli` (4) | 600–750 | Core thesis: wrap CLIs not APIs, deterministic cockpit vs. Gas Town Mayor, why a TUI, CLI ergonomics |
| **2. How I Actually Use SASE** *(consider placing here!)* | `how_i_use_sase` (2) + `bob-cli` feature | 500–650 | **Concrete before abstract:** 5-stage progression, token types, and 1 real `bob-cli` feature end-to-end |
| **3. Prompts as Control Flow** | `macros` (6) + `multi_provider_swarms` (1) | 550–700 | Prompt language, `%wait`, `%{A\|B}` alternations ("vibe evals"), model alias pools, multi-provider swarms |
| **4. Single-Turn Agents & Non-Blocking Gates** | `turn` (7) + `gate` (2) | 550–700 | Single-turn invariant, gates never block, plan mode as a gate, Turn/Session/Clan/Tribe, finalizers |
| **5. State That Outlives the Chat** | `memory` (3) + `plan` (6) + `project` (4) | 650–800 | Memory webs (glossary + decisions), skills as procedural memory, scaling plans, audited reads, workspaces + host-owned commits (`671/671`) |
| **6. When One Laptop Becomes a Cluster** | `tools` (2) + `automation` (3) | 450–550 | Machine as bottleneck, ToolRuns as data + triage, deterministic jobs + mentors, pluggy plugins |
| **7. Why SASE Is Still NOT Ready (and What's Next)** | `not_ready` (3) + `future` (9) | 500–650 | Complexity confession, 4 AI slop categories + slop-fighting tools, compact 4-bullet Future Work |
| **8. Conclusion: Tree Shaker, Not a Jelly Maker** | `close` (4) | 350–450 | Optimal experience, "SWEs only build factories now" callback, tree shaker, out of tokens + polls |
| **Total** | **All 15 sections / 65 zettels** | **4,550–5,750** *(~3,800–4,800 after 20% edit cut)* | **16–22 minute read** |

*Structural tip:* Notice moving **"How I Actually Use SASE"** up to **Chapter 2** (right
after "What is SASE?") instead of burying it after 10 architecture subsections. Showing
one concrete `bob-cli` feature built end-to-end early gives readers a mental model that
makes Chapters 3–6 twice as easy to follow. (If you prefer keeping it as Chapter 6, the
rest of the plan works identically.)

### 4.2 Starter Triage Cheat Sheet (All 65 Zettels Accounted For)

Use this as a starting baseline during your Phase 0 Highlights pass — adjust freely,
keeping **Anchor** ≤ ~28 so the post stays crisp.

- **A — Anchor (28 zettels; ~100–160 w beat each; trim 2–4 to Fold if aiming strictly under 4,200 words):**
  - *Intro (2):* `what_came_before`, `swes_build_the_software_factory`
  - *Ch 1 (3):* `sase_is_a_meta_harness`, `mayor_vs_cockpit`, `why_a_tui`
  - *Ch 2 (2):* `research_swarms`, `types_of_tokens` *(+ 1 `bob-cli` walkthrough)*
  - *Ch 3 (4):* `agent_control_flow`, `alternations`, `model_alias_pools`, `multi_provider_swarms`
  - *Ch 4 (4):* `agents_are_single_turn`, `plan_mode_is_a_gate`, `a_gate_never_blocks_an_agent`, `turn_session_clan_tribe`
  - *Ch 5 (5):* `memory`, `glossary_and_decisions_memory_webs`, `skills_should_be_procedural_memories`, `plans_that_scale`, `host_owned_completion`
  - *Ch 6 (3):* `the_machine_is_the_bottleneck`, `every_command_is_a_record`, `jobs_are_deterministic`
  - *Ch 7 (2):* `sase_is_too_complex`, `ai_slop`
  - *Ch 8 (3):* `tree_shaker_not_a_jelly_maker`, `swes_only_build_factories_now`, `out_of_tokens`

- **F — Fold (21 zettels; 1–3 sentences woven inside an Anchor beat):**
  - *Intro (1):* `inspired_by_the_sase_paper` (into Intro/Ch 1)
  - *Ch 1 (5):* `breadth_and_depth`, `recursive_sase_improvement`, `auto_retry_agent_failure` (with outage screenshot), `usage_limits_and_api_costs`, `microsoft_ceo_thinks_model_agnostic_architecture_is_good` (as a 1-sentence Nadella quote inside `sase_is_a_meta_harness`)
  - *Ch 3 (3):* `layers_of_prompt_management` (fix stale PIW term), `the_prompt_composer` (with Vim joke + `g<` + LSP link), `the_wait_directive` (with `%wait` screenshot inside `agent_control_flow`)
  - *Ch 4 (4):* `subagents_are_not_enough` (opener for `turn_session_clan_tribe`), `finalizers` (bridges to `host_owned_completion`), `the_fork_macro`, `agent_hijack` *(only after resolving contradiction with `delete_stuff`!)*
  - *Ch 5 (4):* `audited_artifact_reads` (with 4-plans screenshot inside `plans_that_scale`), `beads_and_birds` (aphorism opener), `one_workspace_per_agent` (2–3 sentences before `host_owned_completion`), `commit_tags` (671/671 + model-split proof stat inside `host_owned_completion`)
  - *Ch 6 (2):* `everything_is_a_plugin` (compact paragraph), `mentors` (concrete example inside `jobs_are_deterministic`)
  - *Ch 7 (1):* `fighting_slop` (paired tightly right after `ai_slop`; stay honest about `sase footprint` maturity)
  - *Ch 8 (1):* `optimal_experience_not_optimal_performance` (1–2 sentences framing the close or Ch 1)

- **`⏭️ L` — Later (14 zettels; explicitly mark `status: later` for follow-up posts):**
  - `agent_cli_installs_and_updates` (operational detail; docs/Agent CLIs post)
  - `implemented_before_the_codex_app` (sidebar-UI comparison; keep as a 1-clause aside or TUI post)
  - `artifact_links` (self-labeled "immature"; Beads & SDD / Artifacts post)
  - `bead_lifecycle` (self-labeled "needs to be thoroughly designed in v2"; Beads & SDD post)
  - `repos_vs_directories` (sidecar storage config detail; Architecture post)
  - `monorepo_tools_are_trending` (industry take + `cyan`; VCS/Patches post)
  - `agent_archive` (cross-user replay; overlaps `#fork`, fits Architecture/VCS post)
  - `agents_launch_agents` (1-bullet future mention or Macros v2 post)
  - `bob_task_events` (109 w Bob-specific GTD sync — strong standalone Bob+SASE post)
  - `evals` (1-sentence mention in Ch 7 future bullet; full treatment in Evals post)
  - `files_not_tracked_by_a_vcs` (external-file snapshotting; Artifacts post)
  - `goals` (1-bullet mention in Ch 7 noting shipped `goal-ledger` vs future UX; Goals post)
  - `memory_and_docs_are_the_same` (blocked on unread Gao & Chen paper; Memory post)
  - `remote_machines` (1-bullet mention in Ch 7; Mobile/Remote post)
  *(Note: The 4 future zettels `goals`, `remote_machines`, `evals`, and `agents_launch_agents` can each get **one crisp bullet sentence** in Chapter 7's compact Future Work list while still staying `status: later` for full essay treatment!)*

- **`✂️ C` — Cut (2 zettels; mark `status: cut`):**
  - `sase_is_many_abstractions` (pure structural signpost; no standalone claim)
  - `delete_stuff` (contradicts Dec 4 `agent_hijack`; fold the honest "I should delete half of SASE before building more" sentiment into `sase_is_too_complex` without contradicting hijack)

*(Exact total verified: 28 Anchor + 21 Fold + 14 Later + 2 Cut = **65 / 65 zettels**.)*

---

## 5. What About `sase_pre_blog.md`? (Defusing the Post-Draft Launch Trap)

Right now `sase_pre_blog.md` depends on `^v1-draft` and blocks launching the post — with
**33 blocked tasks** (20 direct + 10 in `sase_better_plans` + 3 in `sase_projects`).
Wait to address those 33 tasks and the finished draft will sit unpublished for months.
Because your own conclusion explicitly states *"I never claimed that SASE is ready for
production use... This post was never about that"*, **feature completeness is not a
prerequisite for publishing this essay.**

| Disposition | Tasks in `sase_pre_blog` (+ Subprojects) | Why |
| --- | --- | --- |
| **Close / Already Shipped (2)** | `^dynamic-agents-md` ("Generate AGENTS.md dynamically at launch!"); `sase_projects`: `"Statistics" tab powered by sase stats` | Already landed: `decisions:instructions-per-invocation` & `decisions:readable-agents-md` settled per-invocation bundles; `sase_projects.md` itself notes `0f2052be6a` wired `sase stats`. |
| **Move to `sase_post_blog` (29)** | 17 direct tasks (`^pi-llm`, `^ref-pi-sase-provider-design`, `^hermes-llm`, `^ref-hermes-agent-sase-provider`, `^docs-like-zen`, `Create eval framework`, `^read-adr-site`, `^q-research-guides`, `^jobs-create-beads`, `^ref-pypi-release-reliability-design-and`, `^agent-etas`, `^ref-memory-and-instruction-file-inspiration`, `^e2e-test-agent-history`, `^reply-rrimps-pr`, `Remove branch_or_workspace_name`, `^put-all-unstable`, `^verify-footprint` — keep honest caveat in post instead of blocking) + **all 10 tasks in `sase_better_plans`** + **2 remaining tasks in `sase_projects`** (`^chezmoi`, `^new-projects`) | Massive engineering/reading scope that does not affect whether an honest field report can be published. Moving them unblocks launch immediately while keeping every idea safe in `sase_post_blog`. |
| **Keep / Replace With 5-Item Launch Gate (2 kept/scoped down + 3 launch checks)** | Kept/scoped from existing `sase_pre_blog` (2): (1) Review `sase_post_blog` titles once for Ch 7 Future Work bullets *(15 min)*; (2) Replace `Do thorough security audit` with a lightweight **public-post & README sanity check** (secrets/paths/install command check) and explicitly state "unaudited prototype" in Ch 7. Added launch-day mechanical checks (3): (3) Publish-day fact/stat/terminology verification against `sase` HEAD; (4) Open `type:poll` GitHub issues + wire URLs; (5) Copy/check the 4–6 embedded screenshots/GIFs. | Accounts for all 33 existing blocked tasks (2 close + 29 move + 2 keep/scope-down) while leaving a crisp 5-item launch gate that clears in 1–2 days after `v1-draft`. |

---

## 6. Key Open Decisions for Bryan

Only **four quick calls** are needed to start Phase 0 today:

1. **Length target:** Aim for the **Tight Flagship (~3,800–4,800 w)** by marking ~14–18
   zettels `⏭️ Later`, or accept a **Long-Form Field Report (~5,500–7,000 w)**? *(Default
   recommendation: Tight Flagship.)*
2. **Positioning vs. July 8 post:** Publish as a **new flagship personal essay**
   featured ahead of `structured-agentic-software-engineering.md`, or replace/unpublish
   the July 8 post? *(Default recommendation: new featured essay; keep July 8 in archive
   and lean on `sase.sh/concepts/` + `start/` for mechanics.)*
3. **Chapter order:** Keep **"How I Actually Use SASE"** at Chapter 6 (after architecture)
   or pull it up to **Chapter 2** so readers see one real `bob-cli` feature built
   end-to-end before the abstractions? *(Default recommendation: Chapter 2.)*
4. **`agent_hijack` vs `delete_stuff`:** Keep `agent_hijack` as a real session feature
   (removing the contradiction from `delete_stuff`), or cut hijack from the post?

---

## 7. Sources & Evidence Trail

- **Live Bob vault audit (2026-12-04):** `~/bob/sase_blog.md`, `~/bob/sase_blog_zettel.md`,
  `~/bob/sase_blog_zettel.base`, all 65 record files under `~/bob/sase_blog_zettel/` and
  generated tracks under `~/bob/sase_blog_zettel/tracks/`, `~/bob/sase_blog_contents.md`,
  `~/bob/sase_blog_drafts.md`, `~/bob/sase_pre_blog.md`, `~/bob/sase_post_blog.md`,
  `~/bob/sase_better_plans.md`, `~/bob/sase_projects.md`, `~/bob/done/sase_blog_done.md`,
  `~/bob/lit/system_for_writing.md` (notes on Bob Doto's *A System for Writing*),
  `~/bob/lit/zettel_method.md`.
- **Bob CLI & Pomodoro telemetry (read-only):** `bob prose outline sase_blog_contents`,
  `bob albums check`, `bob records check`, `bob ready sase_blog`, `bob stats -r 14d`,
  `bob plan`, and daily-note Pomodoro tally across `~/bob/2026/202610*.md`–`20261204.md`
  (47 `sase_blog` Pomodoros; 0 completed `Draft or cut` tasks).
- **Prior SASE blog research & annotations:** `ref/chat/sase_blog_drafting_in_records`,
  `ref/chat/sase_blog_zettel_album_guide`, `ref/chat/sase_blog_writers_block_task_plan`,
  `ref/chat/sase_blog_zettel_album_additions`, `ref/chat/sase_blog_zettel_album_round2`,
  `ref/chat/blog00_launch_post_review_consolidated`, `ref/chat/sase_launch_post_outline`,
  `ref/chat/album_reading_editions`, `ref/chat/album_track_notes`, and
  `ref/papers/beyond_the_agent_harness`.
- **SASE repo & audited decisions (`394ad95ba2`):** `docs/blog/index.md`,
  `docs/blog/posts/` (1 live + 9 draft posts), `docs/index.md`, `mkdocs.yml`,
  `docs/reference/footprint.md`, `demos/tapes/`, `docs/images/blog/`, and audited memory
  reads of `roster:decisions`, `sase_artifacts.md`, `decisions:goal-ledger`,
  `decisions:instructions-per-invocation`, and `decisions:readable-agents-md`.
- **External methodology grounding:** Sönke Ahrens (*How to Take Smart Notes*) & Andy
  Matuschak (Evergreen notes / incremental writing: bottom-up capture → top-down
  outline-and-edit pivot); voice-first technical drafting workflows (WisprFlow / spoken
  walkthrough → constrained structural-janitor cleanup preserving author voice). No new
  external reading is recommended before drafting.
