# Triaging the Remaining `sase_blog_zettel` Seed Records (`^triage-seed-records`)

> **Task:** `~/bob/sase_blog_v1_draft.md` (`^triage-seed-records`): *"Select a placement and 'anchor'/'fold' status for each 'seed' `[[sase_blog_zettel]]` record note! All necessary fields should be set in the frontmatter of these records and an excellent new note bullet should be added to each record that was updated."*
>
> **Date:** 2026-12-14 · **Researcher:** `gem` (independent report)

## Executive Summary

An audit of all **76** records in `~/bob/sase_blog_zettel/` confirms that **exactly two** records remain at `status: seed`:

1. **`teach_to_learn_quote`** (`section: intro`) — **Fold** (`status: to_write`, `role: fold`, **no `host`**, `order: 30` via `bob records reorder --after swes_build_the_software_factory`).
2. **`sase_v2_rewrite`** (`section: not_ready`) — **Fold** (`status: to_write`, `role: fold`, `host: "[[sase_blog_zettel/ai_slop]]"`, `order: 30` via `bob records reorder --after mentors`).

Five verified findings shape the plan:

1. **Schema catch (`status` vs. `role`):** After the `bob-cli-xs` prose-album migration, `anchor` and `fold` are no longer `status` values — they live in `role:`. Setting `status: fold` fails with `record_invalid_value`. Active triaged records need `status: to_write`, `role: fold`, `placement:` (one line, `<= 140` chars), `order:` (managed by `bob records reorder`), and `host:` **only** where the section has an active anchor (`not_ready` requires it; `intro` must omit it).
2. **No `→` spine edits:** `bob-cli-xs.13` already retired the `→ [[…]]` link lines from `~/bob/sase_blog_contents.md`. The prose-album beat fields in `sase_blog_zettel/` are now the sole source of story order.
3. **Misquote caught on `teach_to_learn_quote`:** The live claim quotes Richard Bach as *"We teach best what we most need to learn."* (with mismatched curly/straight quotes). Both Bach's *Illusions: The Adventures of a Reluctant Messiah* (1977) and Oliver Burkeman's *Four Thousand Weeks* (2021) read **"You teach best what you most need to learn."** Fixing `"We"` → `"You"` and matching quotes in `claim:` prevents dictating a misquote into the published post.
4. **Cross-section guardrails on `sase_v2_rewrite`:** Making `sase_v2_rewrite` a 200-word anchor would bloat §4, invite Joel Spolsky's *"never rewrite from scratch"* pushback without independent evidence, and contradict §6 (`out_of_tokens`, already placed), which explicitly dropped `"shape v2"` because Bryan's time is shifting toward his job search. As a **1–3 sentence fold closing `ai_slop` after `mentors`**, framed as an honest verdict on accumulated slop rather than a v2 roadmap, it honors Bryan's Dec-14 addition and creates a clean handoff into §5 (`recursive_sase_improvement`: *"building the next SASE"*).
5. **Recommended companion alignment:** Landing `sase_v2_rewrite` at `order: 30` under `ai_slop` leaves minor prose drift in two already-visible Dec-13 cue cards (`ai_slop`'s `Carries:` list omits `SASE v2 Rewrite`, and `mentors` says *"the 2–3 sentences that end the section"*). Refreshing those two cue cards in the same pass keeps `tracks/section/not_ready.md` internally consistent right before Bryan dictates `^v1-why-sase-not-ready`.

---

## Verified Live Vault State (2026-12-14)

Verified directly against `~/bob/`, `bob records check zettel -f json`, `bob records show zettel <stem> -f json`, `bob prose cues sase_blog_contents -f json`, and `bob albums check -f json`:

| Metric | Current Value | Post-Plan Target |
| --- | --- | --- |
| Total `sase_blog_zettel` records | 76 | 76 |
| Status breakdown | 2 `seed` · 66 `to_write` · 5 `placed` · 0 `later` · 3 `cut` | **0 `seed` · 68 `to_write` · 5 `placed` · 0 `later` · 3 `cut`** |
| Prose beat plan (`bob prose cues`) | `5 of 71 placed`, `attention: []` | **`5 of 73 placed`, `attention: []`** |
| `intro` active beats | 2 hostless folds (`10`, `20`), 0 placed | **3 hostless folds (`10`, `20`, `30`), 0 placed** |
| `not_ready` active beats | 2 anchors (`10`, `20`), 4 folds (`10`/`20` each), 0 placed | **2 anchors (`10`, `20`), 5 folds (`ai_slop`: `10`, `20`, `30`), 0 placed** |
| `bob records check zettel` | 0 errors, 0 warnings (1 info: 14 older `to_write` anchors lack `placement`) | **0 errors, 0 warnings** (same 14 out-of-scope anchors untouched) |
| Schema fingerprint | `sha256:2d40499d01da875c0bff5db39c27f23478c6a1a20b4a5ba0cf2985ea27b6ab65` | Unchanged |

### Exact Live Seed Inventory

| Stem | Path | Section | Current Fingerprint | Existing Notes (visible) |
| --- | --- | --- | --- | --- |
| `teach_to_learn_quote` | `sase_blog_zettel/teach_to_learn_quote.md` | `intro` | `sha256:675b2fcf390e091d22af2faed58415e21ecdf493f7ad603382cdb13dc6134e9d` | 1 (`2026-12-11 08:27` — credit `[[book_four_thousand_weeks#^ch-01]]`) |
| `sase_v2_rewrite` | `sase_blog_zettel/sase_v2_rewrite.md` | `not_ready` | `sha256:7c4868c73d29f99b7ba394f13399f258f9a54b5fdad8f84a46fe6f803a6162ef` | 1 (`2026-12-14 18:23` — `"legacy cruft"` references `AI Slop`) |

> **Out-of-scope check:** No other file in `~/bob/sase_blog_zettel/` has `status: seed` or lacks a `status:` key. The 14 existing `to_write` anchors flagged as info (`album_prose_placement_missing`) are already triaged and outside `^triage-seed-records`.

---

## Prose-Album Contract & CLI Constraints

Verified in the opened `bob-cli` checkout (`docs/records.md`, Prose albums & `bob records` sections) and `obsidian.md` memory:

1. **Beat fields for active records (`status: to_write`):**
   - `role` (`anchor` | `fold`): required for every active beat (`prose_role_required`).
   - `host` (link): required when `role: fold` in a section that has an active anchor (`prose_host_required`), must point to an active anchor in the **same** section (`prose_host_section`, `prose_host_invalid`), and **must be omitted** on hostless folds (`intro`) and anchors (`prose_host_on_non_fold`). A hostless fold is valid specifically when a section has no active anchor (`docs/records.md:1085`: *"such as an unheaded opening"*).
   - `placement` (text): one-line cue, **at most 140 characters** (`album_prose_placement_long` warns above 140).
   - `order` (number): story position among siblings; the album's own schema states *"bob manages it, so move beats instead of typing it."* Use `bob records reorder zettel <stem> --after <sibling>` after `bob records update` sets `status`/`role`/`host`.
2. **Signed agent notes (`obsidian.md`):** New note bullets on dated album records (`dated_notes: true`) **must** be appended via `bob records update -n`, never raw-edited, so Bob writes `- *YYYY-MM-DD HH:MM · 🤖 HOST.NAME* — …`. Verified via `-d` dry runs that multi-line `-n` arguments preserve nested `  - **Sub:** …` bullets cleanly.
3. **Hiding absorbed notes:** No CLI verb exists to tag an existing note `#hide`. Following the `close` and `not_ready` precedent (`sase_blog_why_not_ready`, `sase_blog_page9_heading_and_contradiction`), append exact lowercase ` #hide` to the end of an existing root lead line via raw edit **only after** its substance is absorbed into the new signed cue card, then run `bob albums sync` to regenerate the album index and track pages.
4. **No manual vault push:** `bob-vault-sync.service` handles Git sync automatically.

---

## Beat Placement & Cross-Section Arc

<div id="figure-seed-placement">

```mermaid
---
title: "Where do the two seed records land in the post?"
accTitle: "Placement of the two seed zettels across Intro and Section 4"
accDescr: "Teach to Learn Quote lands as a hostless fold at order 30 closing the Intro preamble, echoing Section 6's Tree Shaker stance. SASE v2 Rewrite lands as a fold hosted by AI Slop at order 30 closing Section 4, setting up Section 5's next-SASE thesis while avoiding a roadmap that would contradict Section 6's Out of Tokens."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 250
---
flowchart TB
  subgraph INTRO["Intro preamble (hostless folds)"]
    direction TB
    I1["`**10 · Inspired by SASE Paper**<br/>Namesake and acronym note`"]
    I2["`**20 · SWEs Build Software Factory**<br/>Defines software and master factory`"]
    I3["`**30 · Teach to Learn Quote**<br/>Proposed fold: learning-in-public close`"]
    I1 -->|followed by| I2
    I2 -.->|proposed order 30| I3
  end

  subgraph NOTREADY["Section 4 · AI Slop beat (host + folds)"]
    direction TB
    A2["`**Anchor 20 · AI Slop**<br/>Four slop kinds, one catch each`"]
    F1["`**10 · Fighting Slop**<br/>Whole-codebase tools and gap`"]
    F2["`**20 · Mentors**<br/>Final exhibit: built, unused warning`"]
    F3["`**30 · SASE v2 Rewrite**<br/>Proposed fold: honest rewrite verdict`"]
    A2 -->|hosts folds, in order| F1
    F1 -->|followed by| F2
    F2 -.->|proposed order 30| F3
  end

  S6["`**Section 6 · Placed**<br/>Tree Shaker + Out of Tokens`"]
  S5["`**Section 5 · Placed**<br/>Recursive SASE Improvement`"]

  I3 -.->|"echoes stance"| S6
  F3 -.->|"must not promise v2"| S6
  F3 -.->|"sets up next-SASE"| S5

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3

  class I1,I2,A2,F1,F2 focus
  class I3,F3 outcome
  class I3,F3 proposed
  class S5,S6 muted
  style INTRO fill:none,stroke:#3B78C2
  style NOTREADY fill:none,stroke:#3B78C2
```

*`teach_to_learn_quote` closes the hostless Intro preamble (`order: 30`), echoing the Conclusion's tree-shaker stance; `sase_v2_rewrite` closes the AI Slop beat in §4 (`order: 30`), setting up §5's "building the next SASE" without contradicting §6's job-search close. Rendered with Mermaid CLI 12.0.0 under the PDF-mirroring config (779.1 × 907 px, fit 83.8%, visually inspected).*

</div>

---

## Record 1 Analysis: `teach_to_learn_quote`

### Triage Verdict

- **Status:** `to_write` (from `seed`)
- **Section:** `intro` (unchanged; mapped to `preamble` in `sase_blog_zettel.md`)
- **Role:** `fold`
- **Host:** *(omitted)*
- **Order:** `30` (via `bob records reorder zettel teach_to_learn_quote --after swes_build_the_software_factory`)
- **Placement (84 chars, limit 140):** `close the intro on curiosity, not authority: no expert pose, just learning in public`

### Why Fold (No Host) at `order: 30`

1. **Anchor rubric (0 of 4 criteria met):** Under the `sase_blog_anchor_fold_playbook` four-test bar, an anchor needs at least two of: unique personal episode/receipt, a claim requiring 1–3 paragraphs against senior-engineer pushback, structural necessity for the section, or sibling folds leaning on it. `teach_to_learn_quote` is a 1–2 sentence epistemic-stance aphorism — the playbook's textbook **"Opener / aphorism"** fold archetype.
2. **Intro-frame structural invariant:** `intro` has **no active anchors** (`inspired_by_the_sase_paper` at `order: 10` and `swes_build_the_software_factory` at `order: 20` are both hostless folds). Making *any* `intro` record an anchor would break the intro-frame exception and immediately trigger `album_prose_host_required` warnings on the other two intro folds (`docs/records.md:1149, 1225`). Setting a host in another section (`what`) would fail `prose_host_section`.
3. **Why last in `intro` (`order: 30`):** Paragraph 1 of `sase_blog_contents.md` opens on **pride** (*"it may have just been my pride. My attempt to take back some control…"*). Paragraph 2 introduces `SASE` (`inspired_by_the_sase_paper`, `order: 10`) and sets up the `"software factory"` / `"master factory"` definitions (`swes_build_the_software_factory`, `order: 20`). Putting an *"I'm not an expert"* disclaimer ahead of the hook or definitions blunts the opening and sounds defensive; landing it at `order: 30` balances pride with curiosity right as the intro hands into `## 1. What is SASE?` and sets up the long callback to `tree_shaker_not_a_jelly_maker` in §6.
4. **Why not `cut`:** Bryan explicitly captured this in Google Keep (`2026-12-09`), promoted it to `^we-teach-best` (*"Add … quote to intro!"*, `2026-12-10`), and filed the zettel in `intro` (`2026-12-11`). Keeping it as a fold preserves his intent while retaining the standard fold escape hatch (*drop to `cut` if the intro feels crowded in session 10*).

### Fact-Check & Attribution Findings

1. **Misquote and mismatched quotation marks in `claim:`:**
   - Live claim: `I do not claim to be an expert on any of the topics discussed in this post but, as Richard Bach once wrote, “We teach best what we most need to learn."`
   - Verified original wording in Richard Bach, *Illusions: The Adventures of a Reluctant Messiah* (1977, *Messiah's Handbook*): **"You teach best what you most need to learn."**
   - Verified wording in Oliver Burkeman, *Four Thousand Weeks: Time Management for Mortals* (2021): *"I wrote this book for myself, as much as for anyone else, putting my faith in the words of the author Richard Bach: 'You teach best what you most need to learn.'"*
   - Bryan's Google Keep capture (`We teach best what we most seek to learn`) drifted from memory; creating the zettel fixed `"seek"` → `"need"` but left `"We"` instead of `"You"` and paired a curly opening quote `“` with a straight closing quote `"`.
   - **Recommended claim fix (factual/punctuation only, zero voice change):**
     ```text
     I do not claim to be an expert on any of the topics discussed in this post but, as Richard Bach once wrote, "You teach best what you most need to learn."
     ```
2. **Attribution & chapter verification (`[[book_four_thousand_weeks#^ch-01]]`):**
   - `bob ref find` confirms `Four Thousand Weeks` is in Bryan's library at `ref/books/four_thousand_weeks.md` (`status: wip`, Audible edition, 1/17 chapters read — `ch-intro` completed `2026-12-11`, `ch-01` currently open). Richard Bach's *Illusions* is not in `ref/`.
   - Secondary web citations disagree on whether Burkeman's sentence falls at the end of the Introduction or early in Chapter 1 (around print page 33). Rather than risking a wrong chapter number in the essay, credit the chain cleanly in a footnote (*Richard Bach, Illusions: The Adventures of a Reluctant Messiah (1977), quoted by Oliver Burkeman in Four Thousand Weeks (2021)* — mirroring the Kent Beck / Jesse Jackson footnote in §6) and flag exact chapter/page verification as `[VERIFY on publish]`.
   - *Library check (per `bob_ref`):* 1 of 2 cited works already in your library (`Four Thousand Weeks`, started, 0 finished); *Illusions* not found in `ref/`.

### Exact New Cue Card (`teach_to_learn_quote`)

Pass as one `-n` argument to `bob records update zettel teach_to_learn_quote` (Bob adds the date and agent signature):

```text
📎 Fold → intro frame of [[sase_blog_contents]] · closing 1–2 sentences of the intro, right before What is SASE? — **Job:** close the intro on curiosity, not authority: no expert pose, just learning in public.
  - **Say:** right after the pride paragraph and the SASE / factory definitions, pivot into the post with one plain disclaimer of expertise — you're sharing field notes from a year of figuring this out, not lecturing from a pedestal — and land Richard Bach's line: "You teach best what you most need to learn." Then hand straight into What is SASE? (or the intro's promise sentence).
  - **Claim fixed:** changed "We teach best what we most need to learn" to Bach's actual wording, "You teach best what you most need to learn" (and matched the quotes).
  - **Credit:** footnote the source chain cleanly instead of nesting two attributions in the sentence — Richard Bach, _Illusions: The Adventures of a Reluctant Messiah_ (1977), quoted by Oliver Burkeman in _Four Thousand Weeks_ (2021) (your 2026-12-11 note: [[book_four_thousand_weeks#^ch-01]]).
  - **Pairs with:** the opening pride paragraph (balances pride with humility) and [[sase_blog_zettel/tree_shaker_not_a_jelly_maker|Tree Shaker Not a Jelly Maker]] (which echoes this stance at the close).
  - **Skip:** apologizing for SASE's code quality or readiness (Why SASE falls short of the master factory owns the alpha/not-ready warning), summarizing _Four Thousand Weeks_, or sounding defensive.
  - **Alt:** if the intro feels crowded once the factory definitions land, drop to Cut — the pride paragraph plus Tree Shaker already carry the tone.
  - **[VERIFY on publish]:** exact wording ("You teach best what you most need to learn.") and exact location in your edition of [[ref/books/four_thousand_weeks|Four Thousand Weeks]] (Introduction vs Chapter 1) before citing a chapter number.
```

- **Existing note to `#hide` (1 root):** `- *2026-12-11 08:27* — Give credit to [[book_four_thousand_weeks#^ch-01]] for this quote!` (fully carried in **Credit** above).

---

## Record 2 Analysis: `sase_v2_rewrite`

### Triage Verdict

- **Status:** `to_write` (from `seed`)
- **Section:** `not_ready` (unchanged)
- **Role:** `fold`
- **Host:** `"[[sase_blog_zettel/ai_slop]]"`
- **Order:** `30` (via `bob records reorder zettel sase_v2_rewrite --after mentors`)
- **Placement (102 chars, limit 140):** `close the slop beat honestly: starting clean may beat digging out a year of slop, without promising v2`
- **Claim:** Keep unchanged (`"I think it might make more sense to rewrite SASE from scratch than to attempt to dig out all of the legacy cruft at this point."`) — no factual error or typo, authentic voice, properly hedged (`"might make more sense"`).

### Why Fold (Not Anchor)

Testing `sase_v2_rewrite` against the playbook's four Anchor criteria:

| Criterion | Result | Reasoning |
| --- | --- | --- |
| 1. Unique episode, number, or screenshot behind it | **No** | Every receipt (4.2M LOC, 239/3,755 catalog surfaces, 15K deleted compat lines, 13 `is_relative_to` copies, 10.8K lines of unused Mentors) already lives in Beat 1 (`sase_is_too_complex`) and Beat 2 (`ai_slop`). `sase_v2_rewrite` is a *verdict drawn from those receipts*. |
| 2. Needs 1–3 paragraphs against senior-engineer pushback | **Borderline / Trap** | Senior engineers will immediately think of Joel Spolsky's *"Things You Should Never Do, Part I"* (2000). Expanding into a 200-word defense of rewriting from scratch turns a confession section into an architectural roadmap — and collides with §6's job-search close. One crisp disarming clause inside a fold handles it better. |
| 3. Section loses its reason to exist without it | **No** | §4 already stands on Complexity (why SASE grew unwieldy) + AI Slop (how that shows up). |
| 4. Other cards lean on it as host | **No** | Zero folds depend on it (`breadth_and_depth` + `delete_stuff` belong to `sase_is_too_complex`; `fighting_slop` + `mentors` belong to `ai_slop`). |

Score: **0–1 of 4** (Anchor requires `>= 2`; the album schema also explicitly instructs *"choose Fold when torn"*). Keeping §4 at **two anchors** protects the 400–600 word target (`sase_blog_why_not_ready`) while giving Bryan's Dec-14 insight a sharp 1–3 sentence punchline.

### Why Hosted by `ai_slop` at `order: 30` (Alternatives Evaluated)

| Candidate Placement | Assessment |
| --- | --- |
| **`ai_slop`, `order: 30` (after `mentors`) — RECOMMENDED** | Matches Bryan's own `2026-12-14 18:23` note (*`"legacy cruft" is a reference to [[sase_blog_zettel/ai_slop|AI Slop]]`*). Lands *after* all four slop exhibits, the incomplete toolkit (`fighting_slop`), and the 10.8K-line unused Mentors warning (`mentors`), so the rewrite conclusion feels earned rather than dramatic. Pulls the camera back from Mentors to the whole codebase and hands smoothly into §5 (`recursive_sase_improvement`: *"SASE's purpose is to build the next SASE"*). |
| `ai_slop`, `order: 15` (between `fighting_slop` and `mentors`) | Rejected: splits `ai_slop`'s fourth slop exhibit (`mentors`, *"saved for last"*) away from the list, states the whole-codebase verdict *before* the most concrete unused-subsystem exhibit, and breaks the handoff into §5. |
| `sase_is_too_complex`, `order: 30` (after `delete_stuff`) | Rejected: contradicts Bryan's explicit link to `ai_slop`, arrives before the reader has seen the four kinds of slop, and undercuts Beat 1's closing punchline (`delete_stuff`: *"something you already did, not a promise"*). |
| Move to §5 (`whats_left_for_software_engineers`) | Rejected: §5 is already 100% drafted and `placed` (`3/3`), and Bryan explicitly created `^not-ready-rewrite-record` for `not_ready` after reading the Dec-14 `not_ready` track PDF. |
| Cut / Later | Rejected: Bryan created this record on Dec 14 specifically because he wanted this thought in §4 (explicitly superseding the Dec-12 report's recommendation to skip any rewrite tease in §4). Keep the normal fold escape hatch on the card instead. |

### Key Editorial Guardrails for `sase_v2_rewrite`

1. **Never promise "SASE v2" or a rewrite roadmap:** §6 (`out_of_tokens`, already drafted in `sase_blog_contents.md:89`) explicitly states Bryan is running low on time, money, and tokens and shifting toward his job search 1–2 weeks after publishing (and `out_of_tokens.md:27` intentionally cut *"shape v2"* because it implied a roadmap his time budget contradicts). Keep the prose strictly **diagnostic/conditional** (*"starting over with what I've learned might make more sense than digging this out"*), never a commitment.
2. **Say `"all of this slop"` in prose, not `"legacy cruft"`:** Inside `ai_slop`, `"cruft"` is narrow (kind #1: *backward-compatibility cruft*), whereas Bryan's note explicitly clarifies `"legacy cruft"` refers to **all of `AI Slop`**. Using *"all of this slop"* or *"a year of accumulated slop"* keeps Beat 2's vocabulary unified.
3. **Disarm Spolsky in one clause:** Briefly acknowledge why a solo prototype isn't Netscape — SASE has ~1 user, and the real asset is the distilled lessons (its 33 decision records and working reference implementation), not legacy production edge cases.
4. **Stay off `sase-core`:** Verified `decisions:rust-core-required` — the Rust backend is a permanent architectural boundary for shared cross-frontend logic, not a "v2 rewrite from scratch." Don't muddy this 2-sentence closer by re-explaining the Python/Rust split.

### Exact New Cue Card (`sase_v2_rewrite`)

Pass as one `-n` argument to `bob records update zettel sase_v2_rewrite` (Bob adds the date and agent signature):

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, closing 1–3 sentences after Mentors — **Job:** close the slop beat honestly: starting clean may beat digging out a year of slop, without promising v2.
  - **Say:** step back from the four slop kinds, the missing duplicate check, and a 10K-line subsystem you stopped using: at this point, starting over with what you've learned might yield better results than trying to dig all of this slop out. Use "all of this slop" (or "a year of accumulated slop") in prose rather than "legacy cruft", so readers hear your whole beat — per your 2026-12-14 note, "legacy cruft" means [[sase_blog_zettel/ai_slop|AI Slop]], not just backward-compatibility cruft.
  - **Disarm the rewrite reflex in one clause:** every senior engineer remembers Joel Spolsky's "never rewrite from scratch" rule — note that SASE is a 1-user prototype whose real value is the design lessons (the 33 decision records and a working reference), not legacy user edge cases.
  - **Pairs with:** hands cleanly into What's left for Software Engineers? ("SASE's purpose is to build the next SASE") without stepping on its punchline.
  - **Skip:** calling it "SASE v2", announcing a rewrite roadmap, or promising a timeline — Conclusion ([[sase_blog_zettel/out_of_tokens|Out of Tokens]]) already says you're shifting time toward your job search, so a rewrite commitment here would contradict the close. Also skip a rename tease and re-arguing the Rust core boundary (`sase-core`).
  - **Alt:** if ending §4 on the Mentors warning feels sharper aloud, drop this fold to Cut or fold it into a single parenthetical clause right before Mentors.
```

- **Existing note to `#hide` (1 root):** `- *2026-12-14 18:23* — "legacy cruft" is a reference to [[sase_blog_zettel/ai_slop|AI Slop]]` (fully carried in **Say** above).

---

## Companion Alignment: `ai_slop` and `mentors` (Recommended Default)

Once `sase_v2_rewrite` lands as `### 2.3 SASE v2 Rewrite` under `## 2. AI Slop` on `sase_blog_zettel/tracks/section/not_ready.md`, two existing Dec-13 visible cue cards will have minor prose drift (no frontmatter changes needed; `intro`'s existing two cards have **zero** drift):

- `ai_slop.md:35` currently says `Carries: [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]].` and `~200–280 words with both folds.`
- `mentors.md:37` currently says `Not-ready beat 2 of 2, the 2–3 sentences that end the section` — which would sit immediately above `2.3 SASE v2 Rewrite`!

**Recommendation:** Refresh both visible cue cards in the same sitting (append updated signed card via `bob records update -n`, then `#hide` the Dec-13 23:25 card on each) so the `not_ready` track Bryan is about to read for `^v1-why-sase-not-ready` has zero internal contradictions and maintains the exact 1-visible-card-per-record invariant. (If strict seed-only scope is preferred, skip Step 4 below — `bob records check` and `bob albums check` still pass with 0 errors and 0 warnings.)

### Drop-in Companion Cards (if Option A is taken)

**`ai_slop`** (diff vs. Dec-13 23:25 card: adds `SASE v2 Rewrite` to `Carries:`, notes it closes the beat after Mentors, updates length to `~220–300 words with all three folds`):

```text
⚓ Anchor · Not-ready beat 2 of 2, the evidence · Carries: [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]], [[sase_blog_zettel/sase_v2_rewrite|SASE v2 Rewrite]]. — **Job:** answer "if SASE picks quality over speed, why is its own code sloppy?", then show four kinds of slop, one example each.
  - **Open with:** the contradiction, before a reader finds it. Earlier you said SASE picks quality over speed, and it does, one change at a time. Slop builds up _between_ changes, where few of SASE's checks look. Say what AI slop is in the same breath. Write "earlier", not a section number, because publishing strips the numbers.
  - **Say:** the four kinds from your 2026-12-04 note, one example each. Start with the one that proves the point:
    - **Duplicated logic:** 13 copies of one small helper, `is_relative_to`, which Python's standard library already has. They arrived in 13 separate commits from May to October 2026. Each one looked harmless on its own, and nothing in SASE checks for duplicates.
    - **Backward-compatibility cruft:** the import half of agent syncing. Two generations of it were kept working for no remaining users until you deleted it on 2026-09-05 (about 15,000 lines).
    - **Prompt debt:** explain the term first (stale instructions that agents keep obeying). Your best example is this post: one task you finished by dictating in June became a "dictation is non-negotiable" rule that research agents kept repeating for months ([[ref/chat/why_agents_say_dictate|Why research agents keep telling you to dictate]]).
    - **Unused features:** Mentors, saved as the last exhibit, followed by [[sase_blog_zettel/sase_v2_rewrite|SASE v2 Rewrite]] as the 1–3 sentence closing verdict.
  - **Skip:** "SASE's quality is for _other_ projects". Agents launched by SASE make nearly every commit to SASE, as What's left for Software Engineers? says, so that line makes the contradiction worse. Also skip arguing complexity again (beat 1 owns it), other people's slop, and how any tool works (SASE's Abstractions owns that).
  - **Pairs with:** [[sase_blog_zettel/optimal_experience_not_optimal_performance|Optimal Experience, Not Optimal Performance]], which now admits the slop in one sentence, so this beat reads as the answer.
  - **Length:** ~220–300 words with all three folds. **[VERIFY on publish]:** the importer deletion (`b5b3a984f2`; 15,439 lines, tests included), the 13 copies (`git grep -nE 'def _?is_relative_to\(' -- src` in sase), and their history (`git log -G'def _?is_relative_to\(' -- src`; 13 commits add a copy and 5 more only move one).
```

**`mentors`** (diff vs. Dec-13 23:25 card: updates slot phrase from *"the 2–3 sentences that end the section"* to *"2–3 sentences as the final slop exhibit, right before SASE v2 Rewrite closes the section"*):

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, 2–3 sentences as the final slop exhibit, right before SASE v2 Rewrite closes the section — **Job:** the post's one "don't use this": a feature you finished, stopped using, and don't recommend.
  - **Say:** what mentors are, in half a sentence (background agents that review a commit and leave comments for you to accept or reject one by one). Then that they're fully built, that you deleted your last mentor profiles in August 2026, and that you don't recommend them. The warning is the point (your 2026-12-08 annotation). The reason is noise: an agent fixes every nit a reviewer raises, and each fix means another commit and another review.
  - **Credit:** the noise argument is Addy Osmani's, so quote or footnote [[ref/blogs/solving_code_review_at_anthropic#^h-dcac62073a6d|How the Claude Code team does code review]]. Your part is your 2026-10-23 comment on it: "This feels like the problem I was having with mentors."
  - **Skip:** the usage receipts (kept in a hidden note above), calling mentors a plugin (they're core code), and Anthropic's fixes for the noise, which SASE doesn't have.
  - **Before the post goes up:** SASE's own guide, `docs/guides/get-automated-code-review.md`, still recommends mentors with no warning. Add one.
  - **[VERIFY on publish]:** there are still no mentor profiles in your config, and `21da671e2b` (2026-08-09) is still the commit that removed the last two.
```

---

## Step-by-Step Implementation Plan

Run as a single pass in `~/bob/` via the `bob` CLI (never mutate `~/bob/sase_blog_zettel/tracks/` directly; never add obsolete `→` lines to `~/bob/sase_blog_contents.md`). Both `bob records update` invocations below were verified on 2026-12-14 with `-d` dry runs (`warnings: []`, `error: null`).

### Step 1 — Pre-flight Re-read

Re-read `~/bob/sase_blog_zettel/teach_to_learn_quote.md`, `~/bob/sase_blog_zettel/sase_v2_rewrite.md`, `~/bob/sase_blog_zettel/ai_slop.md`, and `~/bob/sase_blog_zettel/mentors.md`, and verify `bob records show zettel <stem> -f json` confirms no new notes landed since `2026-12-14 18:35`. If any new note landed, absorb it before hiding anything.

### Step 2 — Update Frontmatter & Append Signed Cue Cards on Both Seed Records

Pass each multi-line `-n` block as a single structured argument (avoiding shell backtick/quote mangling). Preview with `-d` first, inspect stdout, then re-run without `-d`:

1. **`teach_to_learn_quote`:**
   ```bash
   bob records update zettel teach_to_learn_quote \
     -s status=to_write \
     -s role=fold \
     -s 'placement=close the intro on curiosity, not authority: no expert pose, just learning in public' \
     -s 'claim=I do not claim to be an expert on any of the topics discussed in this post but, as Richard Bach once wrote, "You teach best what you most need to learn."' \
     -n "$TEACH_CARD" \
     -d
   ```
   *(Remove `-d` after inspecting the dry-run diff. Omit `-s 'claim=...'` only if the claim-fix decision is declined.)*

2. **`sase_v2_rewrite`:**
   ```bash
   bob records update zettel sase_v2_rewrite \
     -s status=to_write \
     -s role=fold \
     -s 'host=[[sase_blog_zettel/ai_slop]]' \
     -s 'placement=close the slop beat honestly: starting clean may beat digging out a year of slop, without promising v2' \
     -n "$REWRITE_CARD" \
     -d
   ```
   *(Remove `-d` after inspecting the dry-run diff.)*

### Step 3 — Set Story Order via `bob records reorder`

Preview each reorder with `-d`, then apply:

```bash
bob records reorder zettel teach_to_learn_quote --after swes_build_the_software_factory -d
bob records reorder zettel teach_to_learn_quote --after swes_build_the_software_factory

bob records reorder zettel sase_v2_rewrite --after mentors -d
bob records reorder zettel sase_v2_rewrite --after mentors
```

Expected frontmatter result: `order: 30` on `teach_to_learn_quote` (after `10`, `20` in `intro`) and `order: 30` on `sase_v2_rewrite` (after `10`, `20` under `ai_slop`).

### Step 4 — Optional Companion Alignment on `ai_slop` and `mentors` (Recommended Default)

Preview with `-d`, then apply:

```bash
bob records update zettel ai_slop -n "$AI_SLOP_CARD" -d
bob records update zettel ai_slop -n "$AI_SLOP_CARD"

bob records update zettel mentors -n "$MENTORS_CARD" -d
bob records update zettel mentors -n "$MENTORS_CARD"
```

### Step 5 — Hide Superseded Roots (Exact Lead-Line Match)

Append exact lowercase ` #hide` to the end of each root lead line below (never alter note text; children ride along automatically):

| Record | Root Lead Line to Match | Scope |
| --- | --- | --- |
| `teach_to_learn_quote.md` | `- *2026-12-11 08:27* — Give credit to [[book_four_thousand_weeks#^ch-01]] for this quote!` | Required |
| `sase_v2_rewrite.md` | `- *2026-12-14 18:23* — "legacy cruft" is a reference to [[sase_blog_zettel/ai_slop\|AI Slop]]` | Required |
| `ai_slop.md` | `- *2026-12-13 23:25 · 🤖 athena.research.6n.plan--code* — ⚓ Anchor · Not-ready beat 2 of 2, the evidence · Carries: [[sase_blog_zettel/fighting_slop\|Fighting Slop]], [[sase_blog_zettel/mentors\|Mentors]]. — **Job:** …` | Only if Step 4 ran |
| `mentors.md` | `- *2026-12-13 23:25 · 🤖 athena.research.6n.plan--code* — 📎 Fold → [[sase_blog_zettel/ai_slop\|AI Slop]] · Not-ready beat 2 of 2, the 2–3 sentences that end the section — **Job:** …` | Only if Step 4 ran |

### Step 6 — Sync Tracks & Verify Invariants

```bash
bob albums sync -d   # inspect planned changes to tracks/status/{seed,to_write}.md, tracks/role/fold.md, tracks/section/{intro,not_ready}.md
bob albums sync
bob records check zettel -f json
bob albums check -f json
bob prose cues sase_blog_contents
git -C ~/bob status
```

**Verification checklist:**
- `bob records check zettel` reports `errors: 0`, `warnings: 0`.
- `bob albums check` reports `sase_blog_zettel` healthy with `tracks.state: "current"` and `walk.state: "current"`.
- `bob prose cues sase_blog_contents` reports `5 of 73 placed`, `intro` `0/3`, `not_ready` `0/7`, `parked.seed: []`, `attention: []`.
- `~/bob/sase_blog_zettel.md` tally shows `76 zettels · ✍️ 68 to write · 📌 5 placed · ✂️ 3 cut` (zero `seed`).
- `~/bob/sase_blog_zettel/tracks/section/intro.md` renders `## 3. Teach to Learn Quote` with 1 visible bullet (1 hidden note) and no `_Not in this draft_` block.
- `~/bob/sase_blog_zettel/tracks/section/not_ready.md` renders `### 2.3 SASE v2 Rewrite` under `## 2. AI Slop` with 1 visible bullet (1 hidden note) and no `_Not in this draft_` block; all 7 `not_ready` records have exactly 1 visible cue card.
- `~/bob/sase_blog_zettel/tracks/status/seed.md` renders as an empty track (`No zettels yet`).
- Do **not** manually `git push` `~/bob` (`bob-vault-sync.service` handles sync).

### Step 7 — Task Close-Out (`~/bob/sase_blog_v1_draft.md`)

Mark `^triage-seed-records` complete (`- [x] ... [completion:: YYYY-MM-DD]`) in `~/bob/sase_blog_v1_draft.md` (or leave to Bryan if preferred by the implementing workflow).

---

## Open Decisions with Recommended Defaults

| Decision | Recommended Default | Alternative |
| --- | --- | --- |
| **1. Refresh `ai_slop` & `mentors` cue cards alongside the two seeds?** | **Yes (Step 4).** Eliminates stale `Carries:` and `"end the section"` drift on `tracks/section/not_ready.md` right before Bryan dictates `^v1-why-sase-not-ready`. | Strict 2-record pass (skip Step 4); schema checks still pass with 0 errors/warnings. |
| **2. Fix Richard Bach's `"We"` → `"You"` misquote directly in `teach_to_learn_quote`'s `claim:`?** | **Yes.** Pure factual + quote-matching correction (preserves Bryan's exact voice; prevents dictating a misquote into the essay). | Leave `claim:` untouched and keep the correction solely inside the new note bullet. |
| **3. Hide the two 1-line author notes after absorbing them into the new cue cards?** | **Yes.** Follows the `close` and `not_ready` 1-visible-card-per-record invariant; original notes stay preserved on disk. | Leave the two 1-line author notes visible above the new cue cards. |
| **4. Regenerate a new Highlights PDF for `not_ready` after sync?** | **No (defer to Bryan).** Do not run `bob ref create` unless asked (`bob_ref` rule); Bryan can print a fresh edition when starting `^v1-why-sase-not-ready`. | Run `bob ref create sase_blog_zettel/tracks/section/not_ready` on request. |

---

## Sources & Verification Log

- **Live Bob vault files read (2026-12-14):** `~/bob/sase_blog_v1_draft.md`, `~/bob/sase_blog_zettel.md`, `~/bob/sase_blog_contents.md`, `~/bob/sase_blog.md`, `~/bob/book_four_thousand_weeks.md`, `~/bob/ref/books/four_thousand_weeks.md`, `~/bob/done/sase_blog_v1_draft_done.md`, `~/bob/sase_blog_zettel/tracks/section/{intro,not_ready}.md`, `~/bob/sase_blog_zettel/tracks/status/seed.md`, and live zettel records (`teach_to_learn_quote`, `sase_v2_rewrite`, `inspired_by_the_sase_paper`, `swes_build_the_software_factory`, `sase_is_too_complex`, `breadth_and_depth`, `delete_stuff`, `ai_slop`, `fighting_slop`, `mentors`, `recursive_sase_improvement`, `swes_only_build_factories_now`, `tree_shaker_not_a_jelly_maker`, `out_of_tokens`, `optimal_experience_not_optimal_performance`, `sase_is_a_meta_harness`, `interfaces`, `bead_lifecycle`).
- **Prior unrelated research context consulted:** `~/bob/ref/chat/sase_blog_anchor_fold_playbook.md` (+ source), `sase_blog_zettel_anchor_fold_triage.md` (+ source), `sase_blog_anchor_fold_cut_verdicts.md` (+ source), `sase_blog_why_not_ready.md` (+ source), `sase_blog_page9_heading_and_contradiction.md` (+ source), `sase_blog_writing_order.md` (+ source), `~/bob/ref/notes/sase_blog_zettel_section_not_ready_261214.md`.
- **Bob CLI & contract verification (read-only):** Opened `bob-cli` via `sase repo open bob-cli` and read `docs/records.md`; ran `bob records check zettel -f json`, `bob records show zettel <stem> -f json`, `bob prose cues sase_blog_contents -f json`, `bob albums check -f json`, `bob ref find` (`bob_ref` logged), and `bob records update ... -d` dry runs for both seed records (zero warnings, zero errors).
- **SASE memory audited (`sase memory read`):** `roster:decisions` (confirmed no SASE ADR governs blog prose; `decisions:rust-core-required` read to verify `sase-core` boundary context) and `obsidian.md` (signed-note rule and vault sync).
- **External quote verification:** Richard Bach, *Illusions: The Adventures of a Reluctant Messiah* (1977) and Oliver Burkeman, *Four Thousand Weeks: Time Management for Mortals* (2021), verified via web search (*"You teach best what you most need to learn."*).
- **Diagram verification:** Mermaid CLI `12.0.0` under the strict PDF-mirroring config (`779.1 × 907 px`, fit `83.8%`, PNG visually inspected).
