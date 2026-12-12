# Second Proofread: SASE Blog "Conclusion" Section & Planner Edit Spec

**Target file for planner:** `~/bob/sase_blog_contents.md` (currently `## 6. Conclusion`, lines 155–186)  
**Pass-1 annotations reviewed:** `~/bob/ref/notes/sase_blog_contents_261212.md` (15 highlights + `~/tmp/screenshots/20261212_105059.png`)  
**Context checked:** `~/bob/sase_blog_zettel/` close/intro records, `~/bob/ref/chat/sase_blog_master_factory_conclusion.md`, `~/bob/sase_blog_v1_draft.md`, primary sources (Harjot Gill transcript, Anthropic Scion post PDF), live external URLs, and `mkdocs.yml` footnote rendering.

---

## Executive Summary & Bottom Line

The first proofread caught real structural and voice weaknesses — most notably that `## 6. Conclusion` is currently doing two separate jobs (~640 words across 9 paragraphs), the "jelly" metaphor in paragraph 6 contradicts itself, and the final line ("even if I'm one of the last") is too bleak and clashes with the "Product Engineer" beat two paragraphs earlier.

However, **several Pass-1 suggestions introduce subtle bugs if applied literally**:
1. Naming the split-out section **"Final Thoughts"** right before **"Conclusion"** creates an inverted, redundant ToC (`Final Thoughts` → `Conclusion`). A substantive heading (e.g., `## 6. What's Left for Software Engineers?`) fixes the pacing problem cleanly without synonym clutter.
2. Swapping `"is the"` → `"may be the"` inside `"I think it's more than that: **Building the software factory is the ONLY job we have left.**"` creates an awkward double-hedge (`I think` + `may be` + bold ALL-CAPS `ONLY`).
3. Cutting `"what I mean by 'only'."` literally (`Let me clarify. I mean the jobs...`) creates a momentary antecedent trap where `"the jobs"` looks like it is defining `"building the software factory"` instead of scoping `"only"`.
4. Prepending `"but there's a silver lining"` directly before `"The first thing building a factory taught me is how fast it outgrows you"` sounds contradictory until sentence 3 (outgrowing you sounds like bad news until you frame *why* it's good news: building the factory is still genuinely hard engineering work).
5. Replacing `"whatever goes into the plugins: knowing your users, your product, and your market"` with `"domain knowledge, implemented via plugins that hook into this factory"` breaks the bridge into the very next sentence (`"That sounds a lot more like product management than engineering to me"`), because `"implemented"` sounds like engineering and dropping `"users, product, market"` removes the PM connection.
6. Deleting the 96% self-hosting sentence + `[^self]` throws away the essay's strongest empirical receipt and leaves paragraph 4 sounding abstract/sci-fi; reframing it as incremental self-hosting fixes the honesty concern ("never built a v2 from scratch") without losing the proof.
7. Moving the job-search introduction ask to a footnote has a concrete publishing-stack catch: `sase.sh` (`mkdocs.yml`) uses standard Python-Markdown `footnotes`, which buries footnotes in a numbered block at the very bottom of the page after every citation — not as a sidebar sidenote. A brief `P.S.` after the closing line preserves an uninterrupted literary climax *and* high visibility.

**Independent Second-Proofread Catches (missed in Pass 1):**
- **Broken logged-out contact route (`S1`):** `https://github.com/bbugyi200` hides the profile email from logged-out visitors (verified via unauthenticated fetch — zero email visible, only `@sase-org`, location, `https://sase.sh`, and LinkedIn). Founders/recruiters clicking from HN without a GitHub session will hit a dead end.
- **`[^scale]` forward reference (`S2`):** `[^scale]` attaches to sentence 3 of paragraph 3 *before* Anthropic is mentioned in sentence 4, yet quotes `"Anthropic's source control team agrees: ..."` with no link.
- **Date rot (`S3`):** `"since last summer"` (paragraph 4) ages poorly after the planned January 2027 launch; replace with evergreen `"since June 2026"` if kept.
- **Local word echoes (`S4`):** `the jobs ... — the jobs` (P2), `seems ... seems` (P5), and `## 6. Conclusion` → `depressing conclusion` (if not split).
- **Citation formatting & source verification (`S5`):** All 5 external URLs are live (confirmed `/research/redesigning-source-control` is the canonical 200 URL; `/engineering/...` 308-redirects to it), and all Harjot Gill (`18:44`, `25:15`) and Anthropic Scion quotes/claims match the primary sources verbatim. Minor polish: italicize `_The Pragmatic Engineer_` in `[^gill]` and `[^jackson]` to match `_Still Burning_`.

**Recommended Split for the Planner Agent (`~/bob/sase_blog_contents.md`):**
- **Execute directly (9 low-risk edits: `E1`–`E9`):** Unambiguous cleanups, word-echo fixes, Pass-1 consensus edits, and footnote/link hygiene.
- **Gate behind Plan Decisions (7 high-risk edits: `D1`–`D7`):** Section split & heading, closing lines, tree-shaker metaphor rewrite + tail cut, job-ask placement, self-hosting receipt keep/reframe/cut, bolded thesis hedge, and P3 silver-lining framing / paragraph ordering.

---

## Complete Triage Table (15 Pass-1 Annotations + 6 Pass-2 Catches)

| Ref | Location (Line) | Pass-1 Note / Pass-2 Catch | Verdict | Risk | Action / Decision ID |
| --- | --- | --- | --- | --- | --- |
| `^h-cf06470b6bf9` (A1) | H2 `Conclusion` (L155) | Split out H2 `"Final Thoughts"` before `"Conclusion"` (P6–P9 stay in Conclusion) | Adopt split; push back on `"Final Thoughts"` name | **High** | Decision `D1` (`split_section`) |
| `^h-e8dfc9764a6d` (A2) | P1 `In my search for control and meaning,` (L157) | Remove again? | **Adopt** (smooth sentence start) | Low | Direct edit `E1` |
| `^h-9a6d6105290f` (A3) | P1 `is the` (L157) | Change to `"may be the"`? | Push back (double-hedge risk); let author decide | **High** | Decision `D6` (`thesis_hedge`) |
| `^h-5ec2056ed373` (A4) | P2 `what I mean by "only".` (L159) | Remove? | **Adopt spirit** (`By "only", I mean...`); warn on antecedent trap | Low | Direct edit `E2` |
| `^h-82b6f47428c5` (A5) | P2 `and knowing your market still matters...` (L159) | Remove this? | **Adopt** (removes P5 overlap + tighter rhythm) | Low | Direct edit `E3` |
| `^h-8727005b510c` (A6) | P2 `_us_` (L159) | Deemphasize? | **Adopt** (`_us_` → `us`) | Low | Direct edit `E4` |
| `^h-06995ac87a79` (A7) | P3 `The first thing building` (L161) | Add `"but there's a silver lining"`? Move down 1–2 paragraphs? | Adopt silver lining with framing clause; never move down 1; moving into P5 turn is viable | **High** | Decision `D7` (`silver_lining_and_p3_order`) |
| `^h-fb80ade25cf7` (A8) | P3 `it outgrows you` (L161) | Replace with `"it can outgrow you"`? | **Adopt** | Low | Direct edit `E5` |
| `^h-814e3148958e` (A9) | P4 `SASE already works this way...[^self]` (L163) | Never built a v2 from scratch; remove? | Push back on full delete; **reframe** as incremental self-hosting (or move `[^self]` to §1) | **High** | Decision `D5` (`self_hosting_receipt`) |
| `^h-c667f78b6c52` (A10) | P4 `If I'm honest about what SASE is for, it's this` (L163) | Improve wording somehow | **Adopt** (cut `for` / `purpose` duplication) | Low | Direct edit `E6` (tracks `D5` branches) |
| `^h-f67eac95c47e` (A11) | P5 `whatever goes into the plugins: knowing your users...` (L165) | Replace with `"domain knowledge, implemented via plugins..."`? | **Adopt with synthesis** (keep PM list, drop `"implemented"`) | Low–Med | Direct edit `E7` *(optional 8th decision if strict)* |
| `^h-7f2a0e273258` (A12) | P6 `I've spent the last year shaking this tree...` (L167) | Rethink broken jelly metaphor | **Strongly adopt** (provide 3 clean rewrites) | **High** | Decision `D3` (`tree_shaker_rewrite`) |
| `^h-8015514a3d6b` (A13) | P6 `Take whichever ones you like. You don't need SASE...` (L167) | Remove? | **Adopt** (bundled into `D3`, with 1-clause compromise option) | **High** (with A12) | Decision `D3` (`tree_shaker_rewrite`) |
| `^h-e529ea00be04` (A14) | P8 `If this post rang true...` (L171) | Move to a footnote? | Trade-off (literary flow vs buried bottom footnote on `sase.sh`); recommend `P.S.` | **High** | Decision `D4` (`job_ask_placement`) |
| `^h-795ff66b9053` (A15) | P9 `I'm still proud to call myself a Software Engineer, even if I'm one of the last.` (L173) | Too bleak; contradicts P5 title shift; needs killer last 1–2 lines | **Strongly adopt** (4 distinct closing candidates) | **High** | Decision `D2` (`closing_line`) |
| `S1` (Pass 2) | P8 / Footnote contact (L171) | `github.com/bbugyi200` hides email when logged out | **Flag & fix** contact wording or profile visibility | Low | Direct edit `E9` (tracks `D4`) |
| `S2` (Pass 2) | `[^scale]` (L161, L176) | Quotes Anthropic before Anthropic is linked in next sentence | **Fix** (link Anthropic inside `[^scale]`) | Low | Direct edit `E9` |
| `S3` (Pass 2) | P4 `since last summer` (L163) | Ambiguous after Jan 2027 publish | **Fix** → `since June 2026` (if kept in `D5`) | Low | Direct edit `E9` (tracks `D5`) |
| `S4` (Pass 2) | P2 (L159), P5 (L165), P1/H2 (L155–157) | `the jobs ... — the jobs`; `seems ... seems`; `Conclusion` / `conclusion` | **Fix** local echoes | Low | Direct edits `E2`, `E8` |
| `S5` (Pass 2) | `[^gill]`, `[^jackson]` (L175, L178) | `_Still Burning_` italicized, `The Pragmatic Engineer` not | **Fix** italicization; prune orphan `[^self]` if cut | Low | Direct edit `E9` |
| `S6` (Pass 2) | Cross-section & style (L159–186) | `^define-master-factory` intro dependency; logical quote punctuation; zettel/footnote split placement | **Verify / keep consistent** | Info / Low | Planner hygiene checklist |

---

## Detailed Review of All 15 Pass-1 Annotations

### A1 (`^h-cf06470b6bf9`, Line 155): Split out a "Final Thoughts" H2 before "Conclusion"?
- **Current text:** `## 6. Conclusion` covering P1–P9 (lines 155–186). Screenshot `~/tmp/screenshots/20261212_105059.png` boxes P6–P9 (Tree Shaker, Out of Tokens, Job Ask, Closing Line) as what remains in `Conclusion`.
- **Critique:** The structural diagnosis is spot-on. Currently §6 conflates two distinct genres:
  - **P1–P5 (~380 words):** The essay's intellectual climax — a full argumentative section introducing new evidence (Harjot Gill, Anthropic's Scion), the bootstrapping/RSI thesis, and the "master factory" → "Product Engineer" arc.
  - **P6–P9 (~220 words):** A true closing — framing what the post is (tree shaker), project status & job search, CTA, and callback to paragraph 1.
  Right now the tonal shift between P5 (`I bet it sticks.`) and P6 (`Kent Beck likes to describe himself...`) feels abrupt, and burying the essay's boldest argument inside "Conclusion" undersells it.
- **Pushback on the heading name:** Calling §6 `## 6. Final Thoughts` and §7 `## 7. Conclusion` reads redundantly in a Table of Contents (`5. Future work · 6. Final Thoughts · 7. Conclusion`), and "Final Thoughts" normally comes *last*, not *before* Conclusion. A substantive H2 for P1–P5 avoids synonym clash and gives readers a real signpost:
  - **Recommended:** `## 6. What's Left for Software Engineers?` (mirrors the question-heading cadence of `## 1. What is SASE?` and `## 4. Why SASE is still NOT ready?`, and sets up P1 without spoiling the bolded thesis line).
  - **Declarative alternative:** `## 6. Building the Software Factory` (or `## 6. The Software Factory`).
  - **Literal annotation option:** `## 6. Final Thoughts` (kept as an explicit choice in `D1`).
- **Mechanical consequence in `sase_blog_contents.md`:** If split into §6 + §7, move the first three zettel links (`SWEs Only Build Factories Now`, `Monorepo Tools are Trending`, `Recursive SASE Improvement`) and footnotes `[^gill]`, `[^scale]`, `[^self]` (if kept) to the end of §6, matching how the intro and §1–§5 place section-local zettel links and footnotes right beneath each section. Keep `Tree Shaker Not a Jelly Maker`, `Out of Tokens`, and `[^jackson]` under `## 7. Conclusion`.
- **Risk:** **High → Plan Decision `D1` (`split_section`)**.

---

### A2 (`^h-e8dfc9764a6d`, Line 157): `In my search for control and meaning,` → "Remove again?"
- **Current text:** `In my search for control and meaning, what I got after about a year of building SASE is a somewhat depressing conclusion.`
- **Critique:** **Strongly adopt.** History confirms this is the second time this callback has failed (`sase_blog_master_factory_conclusion.md` rejected `"I opened this post by admitting that SASE may have been my attempt to take back some control"`). Worse, paragraph 1 of the intro mentions `"pride"`, `"control"`, and `"identity"` — it never mentions `"meaning"`, so `"control and meaning"` slightly misquotes the intro and sounds more melodramatic than Bryan's dry, grounded voice.
- **Concrete rewrite (`E1`):**
  > `After about a year of building SASE, I've come to a somewhat depressing conclusion.`
  *(Don't just delete the 7 words literally, because `"What I got after about a year of building SASE..."` retains `"got"` left over from the deleted `"What I got instead"`.)*
  - *Interaction with `D1`:* If `D1 = keep_single` (heading stays `## 6. Conclusion`), `"depressing conclusion"` right under `## 6. Conclusion` creates a minor heading echo; either accept it or use `"After about a year of building SASE, I've landed on a somewhat depressing thesis."` When `D1` splits §6 out, `"somewhat depressing conclusion"` is echo-free and matches Bryan's original zettel wording.
- **Risk:** **Low → Direct edit `E1`**.

---

### A3 (`^h-9a6d6105290f`, Line 157): `is the` → "Change to 'may be the'?"
- **Current text:** `I think it's more than that: **Building the software factory is the ONLY job we have left.**`
- **Critique:** **Push back gently; gate as a Plan Decision.** The instinct (avoiding pedantic HN pushback like "what about kernel devs?") is understandable, and P5 already uses `"may be"` (`"the only expertise that keeps its value may be..."`). However, swapping `"is the"` → `"may be the"` inside this exact sentence creates two problems:
  1. **Double-hedging + mixed typography:** `"I think"` + `"may be"` whispers a guess while **bold** + ALL-CAPS **`ONLY`** shouts a manifesto.
  2. **Redundant softening:** `"I think it's more than that:"` already marks the claim as personal conviction, and P2 immediately narrows `"only"` to SWE-exclusive jobs.
- **Options for `D6` (`thesis_hedge`):**
  - `keep_categorical` *(default)*: Keep `I think it's more than that: **Building the software factory is the ONLY job we have left.**`
  - `hedge_clean`: Drop the redundant `"I think"` and soften ALL-CAPS so the hedge reads intentionally: `It goes further than that: **building the software factory may be the only job we have left.**`
  - `hedge_literal`: Literal Pass-1 swap: `I think it's more than that: **Building the software factory may be the ONLY job we have left.**`
- **Risk:** **High → Plan Decision `D6` (`thesis_hedge`)** (changes the essay's bolded central thesis).

---

### A4 (`^h-5ec2056ed373`, Line 159): `what I mean by "only".` → "Remove?"
- **Current text:** `Let me clarify what I mean by "only". I mean the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned.`
- **Critique:** **Adopt the diagnosis, refine the fix.** The current opening is undeniably wordy and repeats `mean ... I mean` across consecutive sentences. **However**, deleting `what I mean by "only"` literally produces:
  > `...Building the software factory is the ONLY job we have left.`  
  > `Let me clarify. I mean the jobs a Software Engineer was once uniquely needed for — ...`
  Because P1 ends on a *singular* noun (`"the ONLY job"` = building the factory), starting P2 with `"Let me clarify. I mean the jobs..."` without anchoring `"only"` momentarily makes `"the jobs"` read as defining *building the software factory*, rather than defining the set of old jobs that `"only"` excludes!
- **Concrete rewrite (`E2`, also fixing Pass-2 catch `S4` `the jobs ... — the jobs`):**
  > `By "only", I mean the jobs a Software Engineer was once uniquely needed for — the ones a Product Manager was traditionally never assigned.`
  *(Cuts 4 words of throat-clearing, removes both `mean / I mean` and `the jobs / the jobs`, and keeps the referent 100% unambiguous.)*
- **Risk:** **Low → Direct edit `E2`**.

---

### A5 (`^h-82b6f47428c5`, Line 159): `and knowing your market still matters as much as it ever did.` → "Remove this?"
- **Current text:** `Talking to users was never one of those jobs (a good PM was always doing it too), and knowing your market still matters as much as it ever did.`
- **Critique:** **Strongly adopt.** Two clean wins: (1) P2 is listing *jobs* (`writing`, `reviewing`, `debugging`, `shepherding`, `talking to users`); `"knowing your market"` is knowledge, not a job, so tacking it onto `"never one of those jobs"` muddies the category. (2) Removing it here eliminates overlap with P5 (`knowing your users, your product, and your market`), making P5 hit harder.
- **Concrete rewrite (`E3`):**
  > `Talking to users was never one of those jobs (a good PM was always doing it too).`
- **Risk:** **Low → Direct edit `E3`**.

---

### A6 (`^h-8727005b510c`, Line 159): `_us_` → "Deemphasize?"
- **Current text:** `But the work that used to need _us_ is turning into parts of the factory.`
- **Critique:** **Strongly adopt.** P1–P2 already carry bold text, ALL-CAPS `ONLY`, an em-dash, and a parenthetical. Italicizing `_us_` adds a slightly melodramatic/defensive stress; plain `us` reads calmer, drier, and more confident.
- **Concrete rewrite (`E4`):** `But the work that used to need us is turning into parts of the factory.`
- **Risk:** **Low → Direct edit `E4`**.

---

### A7 (`^h-06995ac87a79`, Line 161): `The first thing building` → Silver lining lead-in + maybe move P3 down 1–2 paragraphs?
- **Current text (P3):** `The first thing building a factory taught me is how fast it outgrows you. When agents write the code, even a one-person project runs into monorepo problems in months. Small teams are about to need the kind of tooling that companies like Netflix and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The team of seven that [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months admits that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude "no".`
- **Critique (Part 1 — "silver lining" bridge):** The missing transition is real! P1–P2 sound bleak ("old SWE work is turning into factory parts"), and P3 pivots abruptly to `"The first thing building a factory taught me is how fast it outgrows you."` Without a bridge, a reader doesn't realize P3 is *good news for SWEs* (building factories is deep, hard systems engineering) until sentence 3.
  - **Trap to avoid:** Prepending `"But there's a silver lining."` directly before `"how fast it outgrows you"` feels jarring — a factory outgrowing you sounds like a *headache*, not a silver lining! Adding a 9-word explanatory clause makes the transition click immediately without repeating `"building"`:
    > `There's a silver lining, though: this is still genuinely hard engineering work. The first thing building a factory taught me is how fast it can outgrow you.`
- **Critique (Part 2 — moving P3 down 1 or 2 paragraphs):**
  - **Moving P3 down 1 (P1 → P2 → P4 → P3 → P5): DO NOT DO.** P5 opens with `"Follow that chain far enough and you reach the master factory."` Inserting P3 between P4 and P5 severs `"that chain"` from P4's bootstrapping chain.
  - **Keeping P3 in place (P1 → P2 → P3 → P4 → P5):** Lower churn; immediately grounds "building the factory" in concrete engineering reality (monorepo scale + Anthropic's team of 7) right after P2 defines what's gone, and preserves P5 (`Product Engineer ... I bet it sticks.`) as the natural closer of §6. Minor downside: the emotional arc goes Down (P1–P2) → Up (P3) → Down (P4–P5a) → Up (P5b).
  - **Moving P3 into P5's `"But we're not there yet"` turn (P1 → P2 → P4 → P5a → P3 → P5b):** Genuinely compelling structural alternative! It keeps the entire depressing thesis unbroken (only job is building factories → factories bootstrap themselves → master factory leaves only domain/PM knowledge), then turns once on `"But we're not there yet."`, uses P3 as concrete proof of *why* hard engineering work still remains today, and lands on `"Until then, the industry seems to have taken a liking to the title 'Product Engineer'... I bet it sticks."` Eliminates the Down-Up-Down-Up seesaw, at the cost of splitting P5 and lightly re-bridging P3's first sentence (`"There's a silver lining in how far away that still is..."`).
- **Risk:** **High → Plan Decision `D7` (`silver_lining_and_p3_order`)** (default: keep P3 in place with the silver-lining framing clause; offer the P5-turn reorder and no-bridge options).

---

### A8 (`^h-fb80ade25cf7`, Line 161): `it outgrows you` → "Replace with 'it can outgrow you'?"
- **Current text:** `The first thing building a factory taught me is how fast it outgrows you.`
- **Critique:** **Adopt.** More accurate (not every team's factory explodes to 4.2M lines on day one) and reads just as smoothly without weakening the sentence.
- **Concrete rewrite (`E5`):** `The first thing building a factory taught me is how fast it can outgrow you.`
- **Risk:** **Low → Direct edit `E5`**.

---

### A9 (`^h-814e3148958e`, Line 163): `SASE already works this way...[^self]` → "SASE has never built a v2 of itself from scratch. Should we remove this?"
- **Current text (P4):** `...with each factory's most important product being a slightly better factory. SASE already works this way: nearly every commit it has received since last summer was made by an agent that SASE launched.[^self] If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😄).`
- **Critique:** **Important tension — don't blindly delete!**
  - **Why the proofreader flinched:** Putting `"SASE already works this way:"` right next to `"build the next SASE"` makes it feel like claiming SASE already built a clean-slate v2 from scratch (which it hasn't).
  - **Why the analogy actually holds — and what full deletion costs:** The previous sentence uses a **self-hosting compiler** analogy (`"the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory"`). Self-hosting compilers improve themselves commit-by-commit, not by writing a v2 from scratch — and 7,980 / 8,331 commits (96%) carrying `SASE_AGENT=` IS a real, verified self-hosting receipt! Deleting it removes the post's sharpest empirical proof and leaves P4 sounding abstract and slightly "AI-takeoff"-ish (earlier triage specifically required an outward receipt to earn keeping `Recursive SASE Improvement`).
- **Three clean options for `D5` (`self_hosting_receipt`):**
  - `reframe_in_place` *(recommended default)*: Replace `"SASE already works this way:"` with honest incremental framing (and fix `S3` date rot):
    > `SASE already does a small version of this: nearly every commit since June 2026 was made by an agent SASE launched.[^self]`
  - `relocate_to_sec1`: Cut the sentence from P4 and park the verified `[^self]` stat as a `TODO` note under `## 1. What is SASE?` (where self-hosting also explains how `~1 user` produced `~19K commits`), removing the `[^self]` footnote from §6 so no orphan remains.
  - `remove_completely`: Cut both the sentence and `[^self]` entirely.
- **Risk:** **High → Plan Decision `D5` (`self_hosting_receipt`)**.

---

### A10 (`^h-c667f78b6c52`, Line 163): `If I'm honest about what SASE is for, it's this` → "Improve this wording somehow."
- **Current text:** `If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😄).`
- **Critique:** **Adopt.** Currently clunky for two reasons: (1) `"what SASE is for"` and `"SASE's purpose"` say the exact same thing back-to-back, and (2) `"If I'm honest..."` sounds unnecessarily confessional and adds a third `"this"` in one short paragraph (`where does this end`, `this way`, `it's this`). Keep `(RSI = Recursive SASE Improvement 😄)` — Bryan explicitly requested that parenthetical in the previous pass.
- **Concrete rewrite (`E6`, works cleanly across all `D5` branches):**
  - If `D5 = reframe_in_place` *(default)*:
    > `Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).`
    *(Or shorter: `That's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).` — Note how `"Taken further"` cleanly bridges incremental self-hosting today to building a successor SASE tomorrow, further easing A9's v2 concern!)*
  - If `D5 = relocate_to_sec1` or `remove_completely`:
    > `That's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).`
- **Risk:** **Low → Direct edit `E6`** (branch-coordinated with `D5`).

---

### A11 (`^h-f67eac95c47e`, Line 165): `whatever goes into the plugins: knowing your users, your product, and your market` → "Replace with 'domain knowledge, implemented via plugins that hook into this factory.'?"
- **Current text (P5):** `Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be whatever goes into the plugins: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me.`
- **Critique:** **Adopt the upgrade, reject the two traps in the literal replacement!**
  - **What's better in the annotation:** `"domain knowledge"` + `"plugins"` is sharper and more concrete than vague `"whatever goes into the plugins"`, and aligns directly with the planned intro definition of `"master factory"` (`^define-master-factory`).
  - **Two traps if applied literally:**
    1. **`"implemented"` undercuts the thesis:** Saying `"implemented via plugins"` sounds like *engineering work* (implementing plugins), which collides head-on with the very next sentence (`"That sounds a lot more like product management than engineering to me"`). Use `"encoded in"` or `"fed into"` instead of `"implemented via"`.
    2. **Dropping `"knowing your users, your product, and your market"` severs the bridge to `"product management"`:** Generic `"domain knowledge"` could mean chemistry, tax law, or avionics — not PM! The trio `users, product, market` is what makes `"That sounds a lot more like product management than engineering to me"` immediately click (and because `E3` just deleted `"knowing your market"` from P2, there is zero repetition left!).
- **Recommended synthesis (`E7`):**
  > `Once it exists, the only expertise that keeps its value may be the domain knowledge encoded in the plugins that hook into it: knowing your users, your product, and your market.`
  *(Shorter variant: `...the domain knowledge fed into its plugins: knowing your users, your product, and your market.` Note `"it"` / `"that factory"` rather than `"this factory"`, since Sentence 1 introduces `"the master factory"`.)*
- **Risk:** **Low–Medium → Direct edit `E7`** (planner may optionally offer a lightweight decision if it wants Bryan to confirm keeping the `: knowing your users, your product, and your market` tail).

---

### A12 (`^h-7f2a0e273258`, Line 167) & A13 (`^h-8015514a3d6b`, Line 167): Rethink the Tree-Shaker / Jelly Metaphor + Cut Final Two Sentences
- **Current text (P6):**
  > Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. **I've spent the last year shaking this tree, and this post was my attempt at making some jelly anyway. I hope it tasted good** but, if not, I'm okay with that. This post was never about SASE being ready. It was about the interesting things that fell out of the tree. **Take whichever ones you like. You don't need SASE to use them.**
- **Critique of A12:** **100% spot-on catch.** Current P6 trips over three contradictions:
  1. Sentence 2 defines **jelly** as `"something that keeps"` (a finished, durable product).
  2. Sentence 3 calls **this post** `"making some jelly anyway"` — contradicting Sentence 5 (`"It was about the interesting things that fell out of the tree"`, i.e., the loose fruit, not jelly!).
  3. Sentence 4 says `"I hope it tasted good but, if not, I'm okay with that"` — accidentally saying Bryan is okay if his *blog post* was bad (when what he's actually okay with is *SASE not being a polished, production-ready tool*).
  *(Mechanical watch-out: the PDF highlight stops right before `but, if not, I'm okay with that.`, which is part of the same broken sentence — the rewrite must cover that entire clause so no fragment is stranded.)*
- **Critique of A13:** **Agree with cutting the two choppy sentences.** Ending P6 on `"It was about the interesting things that fell out of the tree."` lands with much better cadence; `"Take whichever ones you like. You don't need SASE to use them."` over-explains the metaphor and feels preachy. If Bryan still wants an explicit nod to borrowing ideas without SASE (the original zettel cue), a single light clause at the end of the previous sentence beats two extra sentences.
- **Options for `D3` (`tree_shaker_rewrite`):**
  - `pure_tree_shaker` *(recommended default — zero contradiction, cleanest ending)*:
    > `Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and I'm okay with not being the one who makes the jelly. This post was never about SASE being ready. It was about the interesting things that fell out of the tree.`
  - `pure_tree_shaker_keep_permission` *(keeps explicit borrowing permission in one clause)*:
    > Same as above, ending: `...It was about the interesting things that fell out — whether or not you ever touch SASE.`
  - `not_jelly_explicit` *(explicitly labels SASE as not-jelly)*:
    > `Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree. SASE isn't jelly, and I'm okay with that. This post was never about SASE being ready; it was about the interesting things that fell out of the tree.`
- **Risk:** **High → Plan Decision `D3` (`tree_shaker_rewrite`)**.

---

### A14 (`^h-e529ea00be04`, Line 171): Move Job-Search Introduction Ask to a Footnote?
- **Current text (P8):** `If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (my email is on [my GitHub profile](https://github.com/bbugyi200)).`
- **Critique:** **High-stakes trade-off between essay craft and career conversion.**
  - **Why the instinct is right:** Right now P8 sits between P7 (honest project status) and P9 (emotional closing line), inserting a recruiting pitch right before the essay's final beat.
  - **Critical publishing-stack fact (checked `mkdocs.yml`):** `sase.sh` uses standard Python-Markdown `- footnotes`, NOT Tufte margin sidenotes. That means a footnote attached to `my job search.[^hire]` renders at the **very bottom of the entire rendered page** after every citation from the intro through §7 — where skimmers and mobile/HN readers rarely look!
  - **Best-of-both-worlds option (`P.S.`):** Putting the introduction ask as a brief italicized `P.S.` *after* the closing line removes 100% of the tonal interruption between P7 and the closing line while keeping 100% visibility (postscripts are among the highest-read lines in personal essays).
  - **Combine with Pass-2 Catch `S1`:** Regardless of placement, fix the logged-out GitHub email dead end (see `S1` below).
- **Options for `D4` (`job_ask_placement`):**
  - `ps_after_close` *(recommended default)*: Move to an italicized `P.S.` directly beneath the final closing line.
  - `footnote_on_job_search`: Move into a footnote attached to `my job search.[^hire]` in P7 (cleanest body text; lower visibility on `sase.sh`).
  - `keep_inline`: Keep in the body (either folded lightly into P7 right after `my job search` or left as standalone P8).
- **Risk:** **High → Plan Decision `D4` (`job_ask_placement`)**.

---

### A15 (`^h-795ff66b9053`, Line 173): Rethink the Final Line(s)
- **Current text (P9):** `I'm still proud to call myself a Software Engineer, even if I'm one of the last.`
- **Critique:** **Strongly adopt — this needs a genuinely memorable finish.**
  1. `"even if I'm one of the last"` ends an energetic, curious essay on a funeral note (especially jarring right next to a job search).
  2. It directly contradicts both P3 (`"building it still takes Software Engineers"`) and P5 (`"we're not there yet... 'Product Engineer'... I'm still an engineer! 🎉 I bet it sticks"`): the essay argues the *work and title are evolving*, not that engineers are going extinct tomorrow.
  3. **What the closer must do:** Mirror paragraph 1 (`"I've always been proud to call myself a Software Engineer... My attempt to take back some control from this thing that seemed like it was coming for a core part of my identity"`), harmonize with P5's title evolution, stay true to Bryan's dry, honest, non-cheesy voice (zero LinkedIn optimism), and land with finality.
- **Four Distinct Closing Candidates for `D2` (`closing_line`):**
  1. **`build_factory` *(recommended default — crisp phonetic upgrade of current line + ties pride, title shift, and core thesis together)*:**
     > `I'm still proud to call myself a Software Engineer, even if the title doesn't last. Whatever we call it next, someone still has to build the factory.`
     *(Flips `"I'm one of the last"` → `"the title doesn't last"` — preserving Bryan's cadence while shifting from extinction to title evolution — and ends on an active, grounded mission that also naturally sets up the `P.S.` job ask.)*
  2. **`pride_arc` *(warmest — directly closes paragraph 1's pride/identity/control tension)*:**
     > `I built SASE to hold onto a job I was proud of. The job changed anyway, and the title probably will too — turns out I'm just as proud of the new one.`
  3. **`minimal` *(tightest single-line callback, lowest surface change)*:**
     > `I'm still proud to call myself a Software Engineer — whatever we end up calling the job next.`
  4. **`product_eng_callback` *(wry/lighter callback to P5's `"Product Engineer"` beat)*:**
     > `I'm still proud to call myself a Software Engineer — at least until "Product Engineer" finishes taking over the title. Either way, there's still a factory to build.`
- **Risk:** **High → Plan Decision `D2` (`closing_line`)**.

---

## Independent Second-Proofread Catches (Missed in Pass 1)

### S1. Broken Logged-Out Contact Route on `github.com/bbugyi200` (High Practical Value)
- **Where:** Line 171 (`my email is on [my GitHub profile](https://github.com/bbugyi200)`).
- **Finding:** Verified via unauthenticated HTTP fetch of `https://github.com/bbugyi200`: GitHub hides the profile email field from logged-out visitors. The public sidebar shows `@sase-org`, `Cranford, NJ`, `https://sase.sh`, and a **LinkedIn** social link — **zero email address anywhere in the page HTML**.
- **Impact:** A founder, VP of Engineering, or recruiter clicking through from Hacker News, Lobsters, or a forwarded link without an active GitHub login will see no email and bounce.
- **Recommended fix (`E9`):** Update the parenthetical to either `(you can reach me via LinkedIn or email — both are linked on [my GitHub profile](https://github.com/bbugyi200), though GitHub requires sign-in to show email)` — or, much cleaner, `(you can reach me via [my GitHub profile](https://github.com/bbugyi200) or LinkedIn)` *and* add a pre-publish note to either put the email visibly in the GitHub bio/profile README or link directly to LinkedIn/a `mailto:` contact page on `sase.sh`.

### S2. Forward Reference in `[^scale]` Before Anthropic Is Introduced
- **Where:** Line 161 (`thousands of engineers,[^scale]`) and Line 176 (`Anthropic's source control team agrees: "we anticipate..."`).
- **Finding:** `[^scale]` is placed in sentence 3 of P3, *before* sentence 4 introduces or links Anthropic's Scion post, yet the footnote refers to `"Anthropic's source control team agrees"` with no link.
- **Recommended fix (`E9`):** Link `[Anthropic's source control team](https://www.anthropic.com/research/redesigning-source-control)` inside `[^scale]` so the footnote is self-contained when clicked from sentence 3.

### S3. Time-Relative Wording (`since last summer`) Ages Out After Launch
- **Where:** Line 163 (`nearly every commit it has received since last summer`).
- **Finding:** Target launch is January 2027 (`sase_blog_v1_draft.md`), and `[^self]` measures from `2026-06-27`. By mid-2027, `"since last summer"` becomes ambiguous.
- **Recommended fix (`E9`, when `D5 = reframe_in_place`):** Replace `"since last summer"` with `"since June 2026"` (evergreen and matches `[^self]`).

### S4. Local Word Echoes
- **P2 (Line 159):** `the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned.` → Change the second `the jobs` to `the ones` (`E2`).
- **P5 (Line 165):** `Until then, the industry seems to have taken a liking to the title "Product Engineer". That seems honest enough from my perspective...` → Back-to-back `seems ... seems`. Change the second to `That feels honest enough` (`E8`).
- **P3 (Line 161, if silver lining added):** Avoid repeating `building` in the new lead-in sentence (`this is still genuinely hard engineering work` instead of `building the factory is still genuinely hard engineering work`), since `building a factory` and `building it` follow immediately.
- **P1 vs H2 (Lines 155–157):** `## 6. Conclusion` → `...a somewhat depressing conclusion.` Automatically disappears if `D1` splits §6 out under a substantive title; noted as a fallback if `D1 = keep_single`.

### S5. Citation & Source Verification + Footnote Formatting Hygiene
- **Primary-source verification completed:**
  - **URLs:** All 5 external URLs checked live. Confirmed `https://www.anthropic.com/research/redesigning-source-control` returns HTTP 200 (canonical — `/engineering/redesigning-source-control` 308-redirects to it). `github.com/bbugyi200`, `stillburningpodcast.com/episodes/nobody-knows.html`, `share.transistor.fm/s/32f34c78/transcript.txt`, and both Pragmatic Engineer URLs resolve cleanly.
  - **Harjot Gill quotes/timestamps:** Verified verbatim against local transcript (`~/bob/.bob/ref-sources/blogs/software_factories_and_code_reviews_with_harjot_gill--.../source.md`): `25:15` (`"the human code review is dead, but the human review is not dead"`) and `18:44` (`"Netflix, Facebook ... is something that small teams are going to need now with AI"`). `"Facebook"` + `"once built"` matches Gill's past-tense phrasing accurately — keep `"Facebook"`, do not change to `"Meta"`.
  - **Anthropic Scion post:** Verified verbatim against `~/bob/lib/blogs/redesigning_source_control.pdf` (pp. 12–13, 16): `"team of seven"`, `"five months"`, `"rate Claude as better at writing code than them"`, `"tell Claude 'no'"`, and `"we anticipate that this class of problems will become more commonplace over the next six to 12 months"`.
- **Formatting polish (`E9`):**
  - Italicize `_The Pragmatic Engineer_` in `[^gill]` (line 175) and `[^jackson]` (line 178) for consistency with `_Still Burning_` (line 178).
  - **Orphan-footnote guard:** If `D5` removes the self-hosting sentence from P4, also delete or move the `[^self]` footnote definition (line 177) so MkDocs doesn't carry an unused definition.

### S6. Non-Blocking Style & Cross-Section Awareness Notes
- **Intro forward dependency (`^define-master-factory`):** P4 and P5 refer to `"the master factory"` and `"the plugins"` with definite articles. Those land smoothly only once the intro task `^define-master-factory` in `~/bob/sase_blog_v1_draft.md` defines `"master factory"` with plugins supplying domain knowledge. Keep the wording aligned when drafting the intro.
- **Quotation punctuation convention:** Lines 159, 161, 165 put periods outside quoted terms (`"only".`, `"no".`, `"Product Engineer".`) while full-sentence quotes (`"maker."`, `[^gill]`, `[^scale]`) put periods inside. This is standard logical/technical punctuation; keep it consistent rather than flipping one quote at random (or standardize all to American punctuation in a final whole-post copyedit).
- **Pre-publish verification reminders already tracked:** `[^self]` commit recount (if kept), `/issues/new/choose` check from a non-collaborator account, and logged-out contact visibility (`S1`).

---

## Planner Blueprint: Direct Edits & Ready-to-Use Plan Decisions

The downstream planner can implement this as a **`tale` (`size: small`)** targeting `~/bob/sase_blog_contents.md`, executing `E1`–`E9` directly and gating `D1`–`D7` via `decisions:` frontmatter.

### 1. Direct Edits (Execute Unconditionally — Low Risk)
- **`E1` (P1 opener, A2):** Replace `In my search for control and meaning, what I got after about a year of building SASE is a somewhat depressing conclusion.` with `After about a year of building SASE, I've come to a somewhat depressing conclusion.`
- **`E2` (P2 opener + echo, A4 + S4):** Replace `Let me clarify what I mean by "only". I mean the jobs a Software Engineer was once uniquely needed for — the jobs a Product Manager was traditionally never assigned.` with `By "only", I mean the jobs a Software Engineer was once uniquely needed for — the ones a Product Manager was traditionally never assigned.`
- **`E3` (P2 trim, A5):** Delete `, and knowing your market still matters as much as it ever did` from P2.
- **`E4` (P2 emphasis, A6):** Replace `_us_` with `us`.
- **`E5` (P3 nuance, A8):** Replace `it outgrows you` with `it can outgrow you`.
- **`E6` (P4 closer wording, A10):** Replace `If I'm honest about what SASE is for, it's this: SASE's purpose is to build the next SASE (RSI = Recursive SASE Improvement 😄).` with `Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).` (or `That's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).` if `D5` cuts the `[^self]` sentence).
- **`E7` (P5 plugin phrasing, A11 synthesis):** Replace `whatever goes into the plugins: knowing your users, your product, and your market.` with `the domain knowledge encoded in the plugins that hook into it: knowing your users, your product, and your market.`
- **`E8` (P5 echo, S4):** Replace `That seems honest enough` with `That feels honest enough`.
- **`E9` (Footnote & link hygiene, S1/S2/S3/S5):**
  - Italicize `_The Pragmatic Engineer_` in `[^gill]` and `[^jackson]`.
  - Link `[Anthropic's source control team](https://www.anthropic.com/research/redesigning-source-control)` inside `[^scale]`.
  - If `D5 = reframe_in_place`, use `since June 2026` instead of `since last summer`; if `D5` removes the sentence from P4, delete or move `[^self]` to `## 1. What is SASE?`.
  - Update the contact parenthetical (in whichever slot `D4` chooses) so logged-out readers aren't sent to an invisible GitHub email — e.g., `(you can reach me via LinkedIn or email — both are on [my GitHub profile](https://github.com/bbugyi200), though GitHub hides email unless signed in)` or keep `(my email is on [my GitHub profile](https://github.com/bbugyi200))` paired with a `TODO` to expose the email publicly on GitHub/LinkedIn before publish.

### 2. Recommended `decisions:` Frontmatter Block (7 Risky Edits, Ordered by Importance)

```yaml
decisions:
  split_section:
    ask: Should the software-factory argument (paragraphs 1–5) split into its own H2 section before Conclusion?
    choices:
      substantive_h2: Split into "## 6. What's Left for Software Engineers?" and "## 7. Conclusion", moving the first three zettel links and section footnotes under §6
      final_thoughts_h2: Split into "## 6. Final Thoughts" and "## 7. Conclusion" per the Pass-1 note, moving the first three zettel links and section footnotes under §6
      keep_single: Keep everything under "## 6. Conclusion" (preserving the 6-section outline)
    default: substantive_h2
    why: Separates the essay's climax argument from the closing wrap-up without putting "Final Thoughts" redundantly before "Conclusion"

  closing_line:
    ask: Which closing beat should replace the bleak final line?
    choices:
      build_factory: End on title evolution plus the core mission ("I'm still proud to call myself a Software Engineer, even if the title doesn't last. Whatever we call it next, someone still has to build the factory.")
      pride_arc: Close paragraph 1's pride/identity arc directly ("I built SASE to hold onto a job I was proud of. The job changed anyway, and the title probably will too — turns out I'm just as proud of the new one.")
      minimal: Keep a short single-line callback ("I'm still proud to call myself a Software Engineer — whatever we end up calling the job next.")
      product_eng_callback: Echo the Product Engineer beat lightly ("I'm still proud to call myself a Software Engineer — at least until 'Product Engineer' finishes taking over the title. Either way, there's still a factory to build.")
    default: build_factory
    why: Mirrors line 1, resolves the contradiction with P5's title change, and lands on an active thesis callback without sounding cheesy

  tree_shaker_rewrite:
    ask: How should paragraph 6 fix the broken jelly metaphor and handle the final two borrowing sentences?
    choices:
      pure_tree_shaker: Own being a tree shaker (neither SASE nor the post is jelly) and remove the two choppy final sentences
      pure_tree_shaker_keep_permission: Own being a tree shaker and replace the two final sentences with one clause ("— whether or not you ever touch SASE")
      not_jelly_explicit: Explicitly state "SASE isn't jelly, and I'm okay with that" and remove the two final sentences
    default: pure_tree_shaker
    why: Eliminates the jelly/post contradiction cleanly and lets the paragraph land on "the interesting things that fell out of the tree"

  job_ask_placement:
    ask: Where should the software-factory introduction ask live?
    choices:
      ps_after_close: Place as a brief italicized P.S. directly beneath the final closing line
      footnote_on_job_search: Move into a footnote on "my job search" in paragraph 7 (renders at the very bottom of the page on sase.sh)
      keep_inline: Keep in the main body (standalone paragraph 8 or folded into paragraph 7)
    default: ps_after_close
    why: Keeps the closing arc uninterrupted without burying a career-relevant ask in MkDocs's bottom-of-page footnotes block

  self_hosting_receipt:
    ask: How should paragraph 4 handle the 96% self-hosting commit sentence and footnote [^self]?
    choices:
      reframe_in_place: Soften the lead-in to honest incremental self-hosting ("SASE already does a small version of this...") and keep [^self]
      relocate_to_sec1: Remove the sentence from paragraph 4 and park [^self] as a TODO under "## 1. What is SASE?"
      remove_completely: Delete both the sentence and [^self] entirely
    default: reframe_in_place
    why: Resolves the "never built a v2 from scratch" concern while keeping the post's strongest empirical receipt grounding paragraph 4

  thesis_hedge:
    ask: Should the bolded central thesis soften "is the" to "may be the"?
    choices:
      keep_categorical: Keep "is the ONLY job we have left" (already framed by "I think" and scoped by paragraph 2)
      hedge_clean: Change to "may be the only job we have left" and drop "I think" to avoid double-hedging
      hedge_literal: Swap only "is the" to "may be the" while keeping "I think" and ALL-CAPS "ONLY"
    default: keep_categorical
    why: Preserves punchy conviction on the thesis line without creating an "I think ... may be ... ONLY" mixed signal

  silver_lining_and_p3_order:
    ask: Should paragraph 3 add a silver-lining bridge and stay in place or move into paragraph 5's turn?
    choices:
      silver_lining_in_place: Keep paragraph 3 after paragraph 2 and prepend "There's a silver lining, though: this is still genuinely hard engineering work."
      move_p3_into_p5_turn: Move paragraph 3 after P5's "But we're not there yet." turn (before the Product Engineer closer) to remove the Down-Up-Down-Up seesaw
      no_silver_lining: Keep paragraph 3 in place without adding a silver-lining lead-in
    default: silver_lining_in_place
    why: Clarifies immediately why scale problems are good news for SWEs while preserving paragraph 5 as the natural section closer
```

### 3. Key Branch Interactions for the Planner
- **`split_section` × zettel links & footnotes:** Both `substantive_h2` and `final_thoughts_h2` split the footnotes and zettel blocks between §6 and §7; `keep_single` leaves them consolidated at the end of §6 (and optionally adjusts P1's `"depressing conclusion"` echo).
- **`self_hosting_receipt` × `E6` (A10) × `[^self]`:**
  - `reframe_in_place` keeps `[^self]`, updates `"since last summer"` → `"since June 2026"`, and uses `"Taken further, that's really what SASE is for: ..."` for `E6`.
  - `relocate_to_sec1` / `remove_completely` drops `"Taken further,"` (`"That's really what SASE is for: ..."`) and removes `[^self]` from §6 (moving it as a `TODO` under `## 1. What is SASE?` in the relocate branch).
- **`silver_lining_and_p3_order = move_p3_into_p5_turn`:** Splits P5 at `"But we're not there yet."`, placing P3 right after it with a matching opener (`"There's a silver lining in how far away that still is: building a factory can outgrow you fast. When agents write the code..."`), followed by a short closing paragraph (`"Until then, the industry seems to have taken a liking to the title \"Product Engineer\". That feels honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks."`).
- **`job_ask_placement = footnote_on_job_search`:** Attaches `[^hire]` to `my job search.[^hire]` in P7 and places `[^hire]: If this post rang true...` directly beneath `[^jackson]`.

---

## Drop-In Preview (All Recommended Defaults Applied)

```markdown
## 6. What's Left for Software Engineers?

After about a year of building SASE, I've come to a somewhat depressing conclusion. It is not enough to say that understanding how to build software factories is crucial for modern Software Engineers. I think it's more than that: **Building the software factory is the ONLY job we have left.**

By "only", I mean the jobs a Software Engineer was once uniquely needed for — the ones a Product Manager was traditionally never assigned. Writing the code. Reviewing it. Debugging it. Shepherding it into production. Talking to users was never one of those jobs (a good PM was always doing it too). But the work that used to need us is turning into parts of the factory. Code review, for example, is already drifting away from reading diffs line by line and towards checking plans and outputs.[^gill]

There's a silver lining, though: this is still genuinely hard engineering work. The first thing building a factory taught me is how fast it can outgrow you. When agents write the code, even a one-person project runs into monorepo problems in months. Small teams are about to need the kind of tooling that companies like Netflix and Facebook once built for thousands of engineers,[^scale] and building it still takes Software Engineers. The team of seven that [built Anthropic's in-house replacement for git](https://www.anthropic.com/research/redesigning-source-control) in five months admits that Claude writes better code than they do, but it was still their job to understand the whole system and, very often, to tell Claude "no".

So where does this end? I don't think anyone sits down and designs the master factory. I think it gets bootstrapped, the way a compiler eventually compiles itself, with each factory's most important product being a slightly better factory. SASE already does a small version of this: nearly every commit since June 2026 was made by an agent SASE launched.[^self] Taken further, that's really what SASE is for: building the next SASE (RSI = Recursive SASE Improvement 😄).

Follow that chain far enough and you reach the master factory. Once it exists, the only expertise that keeps its value may be the domain knowledge encoded in the plugins that hook into it: knowing your users, your product, and your market. That sounds a lot more like product management than engineering to me. But we're not there yet. Until then, the industry seems to have taken a liking to the title "Product Engineer". That feels honest enough from my perspective, while keeping my ego intact (I'm still an engineer! 🎉). I bet it sticks.

[^gill]: Harjot Gill on _The Pragmatic Engineer_: [Software factories and code reviews](https://newsletter.pragmaticengineer.com/p/software-factories-and-code-reviews) (2026-11-18). His short version (around 25:15): "human code review is dead, but the human review is not dead."
[^scale]: Harjot Gill again, around 18:44 in the same episode: the tooling Netflix and Facebook needed to ship at scale "is something that small teams are going to need now with AI." [Anthropic's source control team](https://www.anthropic.com/research/redesigning-source-control) agrees: "we anticipate that this class of problems will become more commonplace over the next six to 12 months."
[^self]: TODO: Re-derive on publish day! Last measured 2026-12-12 at sase revision `bb33511081`: 7,980 of the 8,331 commits since 2026-06-27 (96%) carry a `SASE_AGENT=` marker, including 725 of the 728 since 2026-11-01. The markers record agent provenance, not the absence of human direction.

→ [[sase_blog_zettel/swes_only_build_factories_now|SWEs Only Build Factories Now]]
  → [[sase_blog_zettel/monorepo_tools_are_trending|Monorepo Tools are Trending]]
  → [[sase_blog_zettel/recursive_sase_improvement|Recursive SASE Improvement]]

## 7. Conclusion

Kent Beck likes to describe himself with a line he borrowed from the Reverend Jesse Jackson: "I'm a tree shaker, not a jelly maker."[^jackson] Some people knock the fruit loose; others turn it into something that keeps. I've spent the last year shaking this tree, and I'm okay with not being the one who makes the jelly. This post was never about SASE being ready. It was about the interesting things that fell out of the tree.

I'm running too low on time, money, and tokens to keep working on SASE at the pace I have been. To be clear, I'm not winding it down — it's still how I write software every day — but a week or two after this post goes up, most of my time will shift towards my job search. If you hit a bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new/choose).

I'm still proud to call myself a Software Engineer, even if the title doesn't last. Whatever we call it next, someone still has to build the factory.

_P.S. If this post rang true and your company could use help building its software factory, I'd be grateful for an introduction (you can reach me via LinkedIn or email — both are linked on [my GitHub profile](https://github.com/bbugyi200), though GitHub requires sign-in to show email)._

[^jackson]: Beck credits Jackson whenever he repeats the line: at 37:14–37:20 of [_Still Burning_ S1E1 "Nobody Knows"](https://stillburningpodcast.com/episodes/nobody-knows.html) ([publisher transcript](https://share.transistor.fm/s/32f34c78/transcript.txt)) and around 2:22:33 of [_The Pragmatic Engineer_](https://newsletter.pragmaticengineer.com/p/how-kent-beck-shapes-the-software).

→ [[sase_blog_zettel/tree_shaker_not_a_jelly_maker|Tree Shaker Not a Jelly Maker]]

→ [[sase_blog_zettel/out_of_tokens|Out of Tokens]]
```

---

## Sources Checked

- `~/bob/sase_blog_contents.md` (lines 1–186; intro + `## 6. Conclusion`)
- `~/bob/ref/notes/sase_blog_contents_261212.md`, `~/bob/lib/notes/sase_blog_contents_261212.md`, and `~/bob/lib/notes/sase_blog_contents_261212.pdf` (exact visual highlight spans on pages 3–4)
- `~/tmp/screenshots/20261212_105059.png` (boxed split boundary for `Conclusion`)
- `~/bob/sase_blog_v1_draft.md`, `~/bob/done/sase_blog_v1_draft_done.md`, `~/bob/sase_blog.md`
- `~/bob/ref/chat/sase_blog_master_factory_conclusion.md` and its consolidated source
- `~/bob/sase_blog_zettel/{swes_only_build_factories_now,monorepo_tools_are_trending,recursive_sase_improvement,tree_shaker_not_a_jelly_maker,out_of_tokens,swes_build_the_software_factory}.md`
- Primary citation checks: `~/bob/.bob/ref-sources/blogs/software_factories_and_code_reviews_with_harjot_gill--e41aa6736536/source.md`, `~/bob/lib/blogs/redesigning_source_control.pdf`, live HTTP checks on all 5 external URLs + unauthenticated `https://github.com/bbugyi200`
- `mkdocs.yml` (`markdown_extensions: footnotes`) and SASE decisions roster (`sase memory read roster:decisions`, confirming no accepted engineering decision governs blog prose)
