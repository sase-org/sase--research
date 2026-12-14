# Plan to Address Actionable Annotations on `sase_blog_why_not_ready`

> **Research query:** Plan how to address the actionable annotations on
> `sase_blog_why_not_ready.md` (checking whether only Page 9 is actionable) and
> update the `not_ready` album records (`claim:` fields and/or note bullets) as
> necessary.

## Bottom line

**Yes — only Page 9 has open, actionable annotations** (`^h-9b1e1077e865` and
`^h-455c4955415b`). Page 7 is the meta-task wrapper (`^address-actionable`), and
Page 8's two highlights have no comments and reinforce framing that is already
mostly landed in the live vault (with two tiny follow-throughs captured below).

The recommended pass updates **both sides of the two Page 9 problems** — four
core records (`sase_is_too_complex`, `ai_slop`, `fighting_slop` in `not_ready`,
plus `optimal_experience_not_optimal_performance` in `what`), `sase_blog_contents.md`,
and (recommended in the same sweep) the remaining stale `claim:` fields on
`delete_stuff` and `mentors`:

1. **Page 9 #1 (Heading & *Master Algorithm*):** Keep readiness in the H2 —
   **`## 4. Why SASE still isn't ready`** (Option A, recommended) — and put the
   *"master factory"* callback in **sentence 1 of §4's opener** as a
   self-deprecating deflation (*"If the master factory is the north star, SASE
   isn't even close — it isn't ready for anyone else to depend on, and it may
   never be."*). Why: all six `not_ready` zettels argue internal alpha entropy
   (unaudited security, ~1 user, feature bloat, 13 `is_relative_to` copies, dead
   Mentors), not universal domain portability; calling that *"falls short of the
   master factory"* in the H2 invites an HN humblebrag critique and repeats the
   declarative-plus-`?` grammar bug. If you still prefer the master-factory H2,
   **Option B (`## 4. Why SASE falls short of the master factory`**, dropping
   the `?`) works cleanly **provided** sentence 1 immediately deflates it. Put
   the *Master Algorithm* / master-factory definition (explicitly naming
   **plugins** for §5's payoff) in the **Intro** (matching `^define-master-factory`),
   with §1's opening bridge as the clean fallback.
2. **Page 9 #2 (§1 vs §4 contradiction):** Do **not** rely on cld's one-clause
   patch (*"what SASE is built to give other projects"*). That escape hatch
   breaks against §5's already-drafted `96% self-hosting` receipt (9,498 of
   9,931 commits since 2026-06-01 — SASE *is* the main project built with SASE).
   Instead, resolve the contradiction at **both ends**:
   - **In §1 (`optimal_experience_not_optimal_performance`):** Narrow the claim
     from the over-broad outcome `"code quality"` to what SASE's cockpit design
     actually enforces — **operator control, per-change rigor, scalability, and
     token efficiency** — matching its own title (*Optimal Experience, Not
     Optimal Performance*) and its host `Mayor vs Cockpit`, with a one-clause
     forward nod to §4. (Fallback: cut the record — it was a narrow `2F 2C 1L`
     triage vote.)
   - **In §4 (`ai_slop` + `sase_is_too_complex`):** Turn the tension into the
     beat's thesis: *per-change rigor does not prevent codebase-level entropy* —
     every dead feature, compat shim, and duplicated helper passed lint and
     tests on the day it landed.
3. **Live-vault catches on 2026-12-13 (beyond the Dec 12 PDF):**
   - The Dec 12 cue-card pass **already landed** (`2026-12-12 13:00`), and two
     records (`sase_is_too_complex`, `fighting_slop`) now carry dangling
     `2026-12-13 19:46` errata bullets correcting section numbers after Future
     Work merged into §2. Replacing those cards via `bob records update -n` and
     tagging the superseded roots ` #hide` restores **one clean visible cue card
     per `not_ready` record**.
   - **Active conflict found:** `sase_is_too_complex.md` still says
     `Skip: ... the intro's commit and line totals`, which contradicts your
     newer checklist item on `sase_blog_v1_draft.md` (`^v1-why-sase-not-ready`:
     *Move line/commit counts to "SASE is too Complex" beat of not_ready
     section!*, from `ref/notes/sase_blog_zettel_section_not_ready_261212__v2`
     p. 5). Reconciling it here removes the contradiction and clears space in
     the Intro for the *Master Algorithm* / master-factory definition.

---

## 1. Full audit of all 5 annotations in `sase_blog_why_not_ready`

Inspected `ref/chat/sase_blog_why_not_ready.md` (5 highlights, 3 comments,
synced `2026-12-14T00:41:12Z`) and its raw Highlights sidecar
`lib/chat/sase_blog_why_not_ready.md` against the live vault on 2026-12-13:

| Page | Block ID | Highlighted quote | Bryan's comment | Live-vault status (2026-12-13) | Actionable? |
| --- | --- | --- | --- | --- | --- |
| **Page 7** | `^h-80a10db41775` | `5 How to write the section` | `#task Address actionable annotations in this section!` | Tracked as `[/]` task `^address-actionable` in `sase_blog_v1_draft.md`. | **Meta-task only** (mark `[x]` after the pass). |
| **Page 8** | `^h-a4a584551a18` | `Name the obvious objection and answer it: of course a year-old solo tool is messy; the failure is the missing feature policy, not a missing weekend — **the file-size policy existed from day 2 and toobig_split enforces it; it just was not enough.**` | *(none — double-highlighted emphasis)* | Substantively in `sase_is_too_complex`'s 12-12 cue card (with an improved dotfiles timeline: 19 days after first prototype commit, `2025-10-20` → `2025-11-08`, vs standalone sase repo day 2 `8b16865255`, `2026-02-15`). However, `sase_is_too_complex`'s live `claim:` still says `"up-front"`, and the 12-12 card dropped the *"name the obvious objection (not a missing weekend)"* cue. | **No new decision** — endorse updating `sase_is_too_complex`'s `claim:` now and restoring the objection-answer cue in its refreshed card. |
| **Page 8** | `^h-f7776dd565d2` | `5.4 Give each downbeat one forward-facing element` / `Do this because confession without a takeaway is throat-clearing:` | *(none — emphasis highlight; sidecar `<` is a trailing OCR artifact)* | Beat 1's takeaway is already explicit on `delete_stuff` (*"The part readers can steal..."*). Beat 2's `fighting_slop` card answers *"what are you doing about it?"* but doesn't explicitly remind you to frame the four tools as a **stealable toolkit**. | **No new decision** — add a one-clause takeaway cue when refreshing `fighting_slop`. |
| **Page 9** | `^h-9b1e1077e865` | `“Why isn’t SASE ready yet?”` | `Use “Why SASE falls short of the master factory?” heading instead? I intend to reference the “Master Algorithm” book in the intro or “What is SASE” section I think.` | `sase_blog_contents.md` line 139 still reads `## 4. Why SASE is still NOT ready?`; `sase_blog_v1_draft.md` has open task `^define-master-factory` for the Intro. | **Yes — Actionable #1** (§2 below). |
| **Page 9** | `^h-455c4955415b` | `§1 tension: “Optimal Experience, Not Optimal Performance” says SASE chooses code quality; §4 says SASE’s own code has slop. One clause in §1 (“what SASE is built to give other projects”) disarms the obvious comment (cld).` | `Yeah, we need to figure something out to fix/address this contradiction.` | `optimal_experience_not_optimal_performance.md` (in `what`) still claims `"SASE explicitly chooses code quality..."` with a 12-08 `PROPOSED CLAIM` that repeats `"code quality"`. Neither §1 nor §4 cards bridge the tension yet. | **Yes — Actionable #2** (§3 below). |

**Bottom line on scope:** Your memory (`I think only page 9`) is right. Page 8
confirms two rhetorical instincts you liked; Page 9 holds the two real design
decisions.

---

## 2. Page 9 #1: §4 heading and where to define "master factory"

### 2.1 First, a grammar catch on the proposed heading

`"Why SASE falls short of the master factory?"` has the **exact same grammar
mismatch** that `sase_blog_why_not_ready.md` flagged on `"Why SASE is still NOT
ready?"`: it is a declarative `Why`-clause punctuated with a `?`. Look at the
live headings in `sase_blog_contents.md`:

- Title: `Why I built SASE` (declarative `Why`, **no `?`**)
- `## 1. What is SASE?` (true question, `?`)
- `## 2. How I use SASE` (declarative `How`, **no `?`**)
- `## 3. SASE's Abstractions` (noun phrase)
- `## 4. Why SASE is still NOT ready?` ← **the only mismatched heading**
- `## 5. What's left for Software Engineers?` (true question, `?`)
- `## 6. Conclusion` (noun phrase)

Your house style already uses declarative `Why`/`How` headings without a
question mark (`Why I built SASE`, `How I use SASE`). So any `Why SASE ...`
heading should **drop the `?`**, or invert into a true question (`Why isn't SASE
... ?` / `Why does SASE ... ?`).

### 2.2 Comparing the heading options

| Option | Exact H2 | Pros | Risks / costs | Verdict |
| --- | --- | --- | --- | --- |
| **Option A (Recommended)** | `## 4. Why SASE still isn't ready` *(true-question variant: `## 4. Why isn't SASE ready yet?`)* | • Matches all 6 `not_ready` zettels honestly (unaudited alpha, ~1 user, permission bypass, 13 `is_relative_to` copies, dead Mentors).<br>• Preserves exact callbacks to `sase_blog_contents.md` `summary:` (`"why it still isn't ready"`) and §6 line 175 (`"this post was never about SASE being ready"`).<br>• Zero HN humblebrag risk.<br>• Still carries the master-factory thread by putting a crisp deflation in **sentence 1 of §4's opener** (*"If the master factory is the north star, SASE isn't even close — it isn't ready for anyone else to depend on, and it may never be."*). | • Slightly less symmetrical in the Table of Contents than repeating `"master factory"` in §4's H2. | **Best default.** Honest bar, strongest fit to evidence, still bridges cleanly into §5. |
| **Option B (Your proposal, grammar-fixed)** | `## 4. Why SASE falls short of the master factory` *(drop `?`; or `## 4. Why SASE isn't the master factory`)* | • Creates an explicit three-beat arc in the outline: Intro defines *master factory* → §4 checks SASE against it → §5 asks how factories bootstrap it.<br>• Smooths the transition from §4's ending (Mentors) into §5's opening ("Building the software factory may be the ONLY job we have left"). | • **Bar-mismatch / humblebrag trap:** nobody has built the idealized master factory, so saying an unaudited 1-user alpha *"falls short of the master factory"* sounds far too generous unless immediately deflated.<br>• **Evidence mismatch:** none of the 6 `not_ready` zettels discuss multi-company portability or domain-plugin generality; they are all about solo complexity and AI slop.<br>• **Hard prerequisite:** breaks if `^define-master-factory` hasn't landed earlier in the post. | **Workable if you love the arc**, *only* with a mandatory sentence-1 deflation (*"SASE doesn't just fall short of a master factory — it isn't ready for anyone else to use at all..."*) and one bridge clause tying internal entropy to why it can't generalize. |
| **Option C (Hybrid H2)** | `## 4. Why SASE isn't the master factory (or even ready)` | • Disarms the humblebrag inside the heading itself; fits your self-deprecating voice (`prototype gone wild`, `still isn't jelly`). | • Longer and slightly jokier than your other H2s (`What is SASE?`, `How I use SASE`, `SASE's Abstractions`). | **Optional playful alternative** if Option A feels flat and Option B feels too lofty. |

**Recommendation:** Use **Option A** (`## 4. Why SASE still isn't ready`) and
carry the master-factory link in sentence 1 of the §4 opener on
`sase_is_too_complex`. If you prefer **Option B** (`## 4. Why SASE falls short
of the master factory`), the `sase_is_too_complex` cue card in §4 below includes
the exact opening deflation line so either choice is drop-in ready.

### 2.3 Where to place *The Master Algorithm* and the "master factory" definition

Both placements you floated — **Intro** or **§1 ("What is SASE?")** — come
before §4 and §5, so either unblocks referencing `"master factory"` in §4 and
paying it off in §5 (lines 159–161).

- **Recommended primary: Intro** (completing open task `^define-master-factory`
  in `sase_blog_v1_draft.md`, beside `swes_build_the_software_factory`).
  - Why: `swes_build_the_software_factory` already defines *"software factory"*
    once in the Intro. Pairing *"software factory"* + *"master factory"*
    (borrowing the name from Pedro Domingos's *The Master Algorithm*) in 2–3
    sentences right there keeps both definitions in one place and frames the
    entire essay's arc from the start.
  - Space check: the prior consolidated report
    (`research:202612/sase_blog_master_factory_conclusion/sase_blog_master_factory_conclusion.md`)
    noted the Intro was crowded — *but* if you move the commit/LOC counts out of
    Intro line 12 into `sase_is_too_complex` (per your `^v1-why-sase-not-ready`
    checklist sub-item), the Intro frees up room cleanly.
  - **Non-negotiable ingredients for the definition:** (1) name Domingos's *The
    Master Algorithm* as inspiration (not an unverified quote — the book is
    **not** in your Bob `ref/` library, checked via `bob ref find`, so verify
    exact wording if you ever quote it), (2) explicitly name **plugins** as how
    a company injects domain/market knowledge (because §5 line 161 hinges on
    *"the domain knowledge encoded in the plugins that hook into it"*), and (3)
    state plainly that nobody has built one and SASE isn't one.
- **Viable fallback: opening bridge of §1 ("What is SASE?")** (on
  `sase_is_a_meta_harness` — note `swes_build_the_software_factory.md` already
  preserves `Alt: the opening bridge of SASE Is a Meta-Harness`). Choose this
  only if you want the Intro to stay strictly 2–3 tight paragraphs (pride +
  SASE definition + paper namesake).

---

## 3. Page 9 #2: Resolving the §1 vs §4 contradiction

### 3.1 Why cld's one-clause patch fails under contact with §5

In `sase_blog_why_not_ready.md`, cld suggested adding one clause in §1: *"what
SASE is built to give **other** projects."* That patch **does not hold up** once
a reader reaches §5 (already drafted in `sase_blog_contents.md` lines 159 and
167):

- **§1 (with cld's patch):** *"SASE chooses code quality — that's what it's
  built to give other projects."*
- **§5 (already written):** *"SASE already does a small version of this: nearly
  every commit it has received since June 2026 was made by an agent that SASE
  launched"* (`9,498 of 9,931 commits = 96%`).
- **§4 (`not_ready`):** *"SASE's own codebase has 239/3,755 catalog features
  used, 15K lines of dead sync-import cruft, 10.8K lines of unused Mentors, 13
  copies of `is_relative_to`, and prompt debt."*

An HN reader immediately connects those three sentences: **SASE *is* the #1
project built with SASE.** Claiming SASE chooses code quality "for other
projects" while admitting its flagship self-hosted codebase is full of AI slop
sounds like special pleading.

### 3.2 The real resolution: two different scales of quality

The contradiction dissolves — and turns into one of the post's sharpest
engineering lessons — when you separate **per-change rigor** (§1) from
**codebase-level entropy** (§4). Look at every exhibit in `not_ready`:

- **File-size caps (`sase_is_too_complex`):** every file stayed small under
  `pylimit` / `toobig_split`, yet the feature surface still grew to 3,755
  catalog entries / 570 CLI commands.
- **Backward-compatibility cruft (`ai_slop`):** two generations of the
  agents-sync importer (~15,439 lines) stayed green in CI for zero remaining
  users.
- **Unused features (`mentors`):** 10.8K lines across 42 files (18 test files!)
  — well-tested and passing, just unused and unrecommended.
- **Duplicated logic (`ai_slop`):** all 13 hand-written copies of
  `is_relative_to` passed lint and unit tests locally; no per-diff check asked
  whether 12 other modules already had one.
- **Prompt debt (`ai_slop`):** agents faithfully obeyed stale instructions.

**Every single failure mode in §4 slipped right through change-level quality
gates.** And notice a second quirk in `optimal_experience_not_optimal_performance.md`
itself: its title (`Optimal Experience, Not Optimal Performance`, from your
2026-07-16 note *"Sase does not claim optimal performance, but optimal
experience!"*) and its host anchor (`Mayor vs Cockpit`) are really about
**operator control, predictability, and deliberate verification over raw speed**
— NOT a blanket guarantee of a slop-free repository.

<div id="figure-two-scales-quality">

```mermaid
---
title: "Why §1 rigor, §5 self-hosting, and §4 slop do not contradict"
accTitle: "Two scales of code quality across sections 1, 4, and 5"
accDescr: "Section 1 enforces per-change rigor so each commit passes checks; Section 5 repeats that across 96 percent self-hosted commits in the same repo; Section 4 shows codebase-level feature sprawl and four AI slop modes accumulating between clean commits."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TB
  subgraph LOCAL["Section 1: Per-change scale (enforced per diff)"]
    direction TB
    BET["`**Cockpit trade**<br/>Operator control, gates, deterministic checks`"]
    CLEAN["`**Locally clean commits**<br/>Small files, passing lint and tests`"]
    BET -->|enforces per diff| CLEAN
  end

  SELF["`**Section 5: 96% self-hosting**<br/>SASE agents author SASE in the same repo`"]
  CLEAN -->|repeats across ~10K commits| SELF

  subgraph GLOBAL["Section 4: Codebase scale (slips between clean commits)"]
    direction TB
    SPRAWL["`**No feature policy**<br/>239 of 3,755 catalog surfaces used`"]
    SLOP["`**Four AI slop modes**<br/>Cruft, unused features, duplicates, prompt debt`"]
  end

  SELF -->|no system-level pruning| SPRAWL
  SELF -->|each instance passed CI| SLOP

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class BET,SELF focus
  class CLEAN outcome
  class SPRAWL,SLOP risk
  style LOCAL fill:none,stroke:#3B78C2
  style GLOBAL fill:none,stroke:#C0392B
```

_SASE's §1 cockpit trade enforces per-change rigor on every commit, while §5's 96% self-hosting feeds thousands of locally clean commits into the same repository—allowing codebase-level feature sprawl and AI slop (§4) to accumulate between checks._

</div>

### 3.3 Comparing resolution strategies

| Strategy | Change in §1 (`optimal_experience...`) | Change in §4 (`ai_slop` / `sase_is_too_complex`) | Survives §5's 96% self-hosting receipt? | Verdict |
| --- | --- | --- | --- | --- |
| **1. cld's one-clause patch alone** | Keep `"code quality"`, add *"for other projects"*. | None. | **No.** Invites *"SASE built 96% of itself, so why does it have slop?"* | ❌ Reject as sole fix |
| **2. Two-scale reframe + §4 payoff (Recommended)** | Replace blanket `"code quality"` with **`operator control, per-change rigor, scalability, and token efficiency`** (framed as an architectural bet, with a 1-clause forward nod to §4). | Own the irony at the start of Beat 2 (`ai_slop`): *per-change rigor doesn't stop whole-codebase entropy — every dead feature, compat shim, and duplicate helper passed lint and tests on the day it landed.* | **Yes — turns the contradiction into an insight** linking §1, §4, and §5 (and aligns the Intro's hedged *"in an attempt to develop high-quality software at scale"*). | ✅ **Recommended** |
| **3. Keep `"code quality"` hedged as a bet + §4 payoff** | Rewrite as *"bets on deliberate, verified changes and code quality over speed — a bet §4 shows isn't enough on its own."* | Same §4 payoff as #2. | **Yes**, though slightly weaker than #2 because `"operator control and per-change rigor"` also fixes the title-vs-claim drift on *Optimal Experience*. | 👍 Acceptable co-variant |
| **4. Cut the §1 record** | Demote `optimal_experience_not_optimal_performance` `fold → cut`. | None needed (contradiction disappears). | **Yes**, cleanly. Note the 2026-12-07 triage was already borderline (`2F 2C 1L`). | ⚠️ Good fallback if §1 runs long |

---

## 4. Record-by-record update plan

### 4.1 Vault mechanics rule (critical)

Per `obsidian.md` memory, **never raw-edit the text of an existing signed note
bullet** to modify it. Following the verified `out_of_tokens` precedent (and
dry-run tested on `sase_is_too_complex` on 2026-12-13):

- Update `claim:` fields through `bob records update sase_blog_zettel <stem> -s 'claim=...'`.
- Update cue-card bullets by **appending a fresh, complete, signed replacement
  card** via `bob records update sase_blog_zettel <stem> -n '...'` (multiline
  nested sub-bullets work natively with `-n`), then **raw-editing ` #hide`**
  onto the superseded root lead line(s) (children ride along).
- Run `bob albums sync`, `bob records check`, and `bob albums check`.

### 4.2 Scope split: Core pass vs Recommended claim-sync tidy-up

| Record (section) | Scope tier | `claim:` change? | Note bullet action | Why |
| --- | --- | --- | --- | --- |
| **`sase_is_too_complex`** (`not_ready`) | **Core** | **Yes** — drop `"up-front"`, adopt feature-policy claim. | Append replacement card via `-n`; hide 2 roots (`2026-12-12 13:00` card + `2026-12-13 19:46` errata). | Addresses Page 9 #1 (heading/master-factory opener bridge + Intro/§1 prereq), Page 8 #1 (claim sync + *"not a missing weekend"* objection cue), absorbs 12-13 `§6 → §5` errata, and reconciles the live `^v1-why-sase-not-ready` line/commit-counts conflict. |
| **`ai_slop`** (`not_ready`) | **Core** | **Yes** — lift the 4 slop categories into `claim:`. | Append replacement card via `-n`; hide 1 root (`2026-12-12 13:00` card). | Primary §4 home of Page 9 #2's resolution (*per-change rigor ≠ codebase-level hygiene* bridge from §1, explaining how 96%-self-built SASE still grew all 4 slop modes). Drops obsolete `Recommended change:` sub-bullet. |
| **`fighting_slop`** (`not_ready`) | **Core** | **Yes** — swap `toobig_split` for `bead triage`. | Append replacement card via `-n`; hide 2 roots (`2026-12-12 13:00` card + `2026-12-13 19:46` errata). | Absorbs dangling 12-13 `§3 and §5 → §3 and §2` errata bullet (restoring 1 visible card), adds Page 8 #2's stealable-toolkit takeaway cue, drops obsolete `Recommended change:`. |
| **`optimal_experience_not_optimal_performance`** (`what`) | **Core (cross-section)** | **Yes** — replace `"code quality"` with `"operator control, per-change rigor"`. | Append signed resolution note via `-n`; hide 1 root (`2026-12-08 19:17` `PROPOSED CLAIM` that still says `"code quality"`). | Fixes the §1 half of Page 9 #2 so §1 doesn't reintroduce the contradiction when you dictate `what`. |
| **`delete_stuff`** (`not_ready`) | **Recommended tidy-up** | **Yes** — replace stale `"agent hijacking"` claim with two-memory-removals claim. | Append cleaned card via `-n` (dropping the now-applied `Recommended change:` sub-bullet); hide 1 root (`2026-12-12 13:00` card). | Live claim currently clashes with `agent_hijack` being kept in §3.3; applying now keeps the entire `not_ready` track accurate before dictation. |
| **`mentors`** (`not_ready`) | **Recommended tidy-up** | **Yes** — append `"They are fully built, and I don't recommend them."` | Append cleaned card via `-n` (dropping the now-applied `Recommended change:` sub-bullet); hide 1 root (`2026-12-12 13:00` card). | Live claim currently reads like an ad instead of the post's major warning. |
| **`breadth_and_depth`** (`not_ready`) | **Optional polish** | Optional (`"but"` → `"and"`, `"a long ways"` → `"a long way"`). | Leave 12-12 card untouched if `claim:` stays; or refresh & hide `2026-12-12 13:00` if `claim:` is polished. | Zero Page 9 dependency; purely optional voice polish. |
| **`swes_build_the_software_factory`** (`intro`) | **Optional pointer** | No. | Optional short `-n` reminder linking `^define-master-factory` + §4/§5 dependency (must mention **plugins**). | Keeps the *Master Algorithm* / master-factory definition visible on the Intro track until `^define-master-factory` is drafted. |

### 4.3 Exact proposed `claim:` updates

1. **`sase_is_too_complex`** (`not_ready`):
   ```text
   My biggest failure in building SASE was never designing a policy for saying no to a feature. The `toobig_split` routine keeps my files small, but nothing kept the number of features small.
   ```
2. **`ai_slop`** (`not_ready`):
   ```text
   I've noticed four kinds of AI slop (backward-compatibility cruft, unused features, duplicated logic, and prompt debt), and SASE has fallen victim to every one of them.
   ```
3. **`fighting_slop`** (`not_ready`):
   ```text
   Feature flags, custom linters (e.g. `symvision`), bead triage, and feature usage tracking (e.g. `sase footprint`) are useful tools in our "slop fighting" arsenal.
   ```
4. **`optimal_experience_not_optimal_performance`** (`what`):
   ```text
   SASE deliberately trades speed — both of implementation and of response — for operator control, per-change rigor, scalability, and token efficiency, and I pay for that trade in waiting.
   ```
5. **`delete_stuff`** (`not_ready`, recommended tidy-up):
   ```text
   I should delete before I build: SASE already built and then removed two ways for agents to recall old context once it was clear nothing needed them, and more features deserve the same fate.
   ```
6. **`mentors`** (`not_ready`, recommended tidy-up):
   ```text
   Mentors are SASE's automated code reviewers: background agents that review a commit and leave comments for me to accept or reject one by one. They are fully built, and I don't recommend them.
   ```
7. **`breadth_and_depth`** (`not_ready`, optional polish):
   ```text
   I have taken a breadth-first approach with SASE, exploring whichever areas of agentic development that I had use for at the time, and a little attention goes a long way nowadays.
   ```

### 4.4 Ready-to-paste replacement cue cards (via `bob records update -n`)

Pass each block as **one** `-n` argument (newlines + `  - ` sub-bullets are
preserved by `bob records update`, verified via dry-run). Do not include a
leading `- ` or timestamp; Bob prepends and signs the lead line.

#### Card 1: `sase_is_too_complex` (Core)

```text
⚓ Anchor · Not-ready beat 1 of 2, the opener and the diagnosis · Carries: [[sase_blog_zettel/breadth_and_depth|Breadth and Depth]], [[sase_blog_zettel/delete_stuff|Delete Stuff]]. — **Job:** answer the heading for someone deciding whether to install SASE, then own the one structural failure that explains the rest.
  - **Open with (once — the section's only hedge):** bridge from the master-factory ideal straight into reality, then give the warning plainly: SASE isn't just short of the master factory — it isn't ready for anyone else to depend on, and it may never be. It's alpha software with ~1 user (if moving line/commit counts out of the Intro per [[sase_blog_v1_draft#^v1-why-sase-not-ready]], place `~19K commits, ~4.2M lines` right here beside `~1 user` and move `[^b]`), nobody has audited its security, and it launches agents with their permission prompts turned off.
  - **Say:** name the obvious objection and answer it — of course a year-old solo tool is messy; the failure is the missing _feature_ policy, not a missing weekend. You capped file size early (19 days after the first prototype commit in dotfiles, and day 2 of the standalone `sase` repo), and `toobig_split` still enforces that cap — files stayed small and commits stayed clean, but nothing kept the feature list small. Give one dated number: you used about 239 of the 3,755 features in SASE's own catalog from Oct 27 to Dec 12. Then Breadth and Depth as the cause, and Delete Stuff as the fix already under way.
  - **If you want a number that's harder to argue with:** SASE has 570 commands, and 241 of them were never run in those 46 days, by you or by any agent. (The 3,755 counts every setting and command option, and a few keys weren't recorded.)
  - **Cross-section prereq:** if §4's heading or opener names "the master factory", make sure [[sase_blog_v1_draft#^define-master-factory]] (Intro or §1, citing Pedro Domingos's _The Master Algorithm_ and naming **plugins**) lands before publish.
  - **Skip:** whether Fable 5.2 could be the architect (your 2026-11-18 question; a stronger model still needs someone to say no), monorepos (§5, What's left for Software Engineers?, owns them), repeating commit/line totals in both Intro and §4 (pick one home), and any promise to clean up.
  - **Length:** ~200–280 words with both folds. **[VERIFY on publish]:** both usage numbers (`research:202612/sase_footprint_two_machines`), still no security audit, commit/LOC counts if moved here (`[^b]`), and the cap's history (dotfiles prototype `2025-10-20` → `pylimit` `2025-11-08`; standalone `sase` day-2 `8b16865255` on `2026-02-15`).
```

#### Card 2: `ai_slop` (Core)

```text
⚓ Anchor · Not-ready beat 2 of 2, the evidence · Carries: [[sase_blog_zettel/fighting_slop|Fighting Slop]], [[sase_blog_zettel/mentors|Mentors]]. — **Job:** resolve the §1-vs-§4 tension head-on, define AI slop in one sentence, and name four kinds, each with one example you caught in SASE.
  - **Bridge from §1 (fixes the `Optimal Experience` contradiction):** own the irony explicitly — in §1 SASE trades speed for operator control and per-change rigor, and SASE wrote almost all of its own recent code (§5), yet it still accumulated four kinds of AI slop. Why? Because _per-change rigor doesn't stop whole-codebase entropy_: every dead feature, backward-compat shim, and duplicated helper passed lint and tests on the day it landed.
  - **Say:** the four kinds from your 2026-12-04 note, one example each:
    - **Backward-compatibility cruft:** the import half of agent syncing. Two generations of it were kept working for no remaining users until you deleted it on 2026-09-05 (about 15,000 lines; `decisions:agents-sync-publish-only`).
    - **Duplicated logic:** 13 copies of one small helper, `is_relative_to`, which Python's standard library already has.
    - **Prompt debt:** explain the term first (stale instructions that agents keep obeying). Your best example is this post: one task you finished by dictating in June became a "dictation is non-negotiable" rule that research agents kept repeating for months ([[ref/chat/why_agents_say_dictate|Why research agents keep telling you to dictate]]).
    - **Unused features:** Mentors, saved for last.
  - **Skip:** arguing complexity again (beat 1 owns it), other people's slop, pretending SASE gives "other projects" quality it failed to give itself (breaks against §5's 96% self-hosting), and how any tool works (§3 owns that).
  - **Length:** ~200–280 words with both folds. **[VERIFY on publish]:** the importer deletion (`b5b3a984f2`; 15,439 lines, tests included) and the 13 copies (`git grep -nE 'def _?is_relative_to\(' -- src` in sase).
```

#### Card 3: `fighting_slop` (Core)

```text
📎 Fold → [[sase_blog_zettel/ai_slop|AI Slop]] · Not-ready beat 2 of 2, 2–4 sentences woven into the examples, before Mentors — **Job:** answer "so what are you doing about it?" without sounding like it's handled, and give Beat 2 its stealable takeaway (confession without a takeaway is throat-clearing).
  - **Say:** frame these four practices as a stealable slop-fighting toolkit, pairing each with a real catch, then admit the gap:
    - **Feature flags → compatibility cruft.** Every flag comes with a task to delete the old path. 72 of 79 are closed, including the one behind the old importer.
    - **Bead triage → prompt debt.** Agents have filed 63 reports of out-of-date instructions, and about half are closed. (This is your 2026-12-04 "Mention bead triage!" note.)
    - **`symvision` → unused code.** It fails the check when nothing uses a public function. One pass in September flagged 26.
    - **`sase footprint` → unused features.** So far it only tracks them; its first deletion list is due Dec 26. Claim tracking, not results.
    - **The gap:** nothing you've built catches duplicated logic.
  - **Skip:** a list of tools with no catches, `toobig_split` (beat 1 owns it), and how beads work (§2 and §3 own that).
  - **[VERIFY on publish]:** flag and report counts (`sase bead list -T flag -s all -n 0`, then `-T memory`), `47e281b7a0` for the 26, and whether Footprint has led to a deletion by then.
```

#### Card 4: `optimal_experience_not_optimal_performance` (Core, in `what`)

```text
📎 Fold → [[sase_blog_zettel/mayor_vs_cockpit|Mayor vs Cockpit]] · §1 contradiction fix (per 2026-12-13 annotation on [[ref/chat/sase_blog_why_not_ready#^h-455c4955415b]]) — **Job:** state SASE's deliberate speed-vs-rigor trade without contradicting §4's slop confession or §5's 96% self-hosting receipt.
  - **Say:** SASE trades raw speed (implementation and response) for _operator control, per-change rigor, scalability, and token efficiency_, and you pay for that trade in waiting. Frame it as an architectural bet on deliberate, verified diffs (plans, gates, deterministic checks) — and drop one forward clause: _that catches bad commits, though as §4 admits, per-change rigor still doesn't stop codebase-level slop._
  - **Why not "what SASE gives other projects":** §5 notes 96% of SASE's own commits since June 2026 came from SASE agents, so SASE _is_ the main project built with SASE; an "other projects" escape hatch collapses on contact.
  - **Fallback (if §1 runs long):** this record was a narrow `2F 2C 1L` triage vote — cutting it is clean and leaves `Mayor vs Cockpit` intact.
```

#### Cards 5 & 6 (if applying the recommended `delete_stuff` and `mentors` `claim:` updates)

If `delete_stuff` and `mentors` have their `claim:` updated now, refresh their
cue cards identically to the 2026-12-12 text minus the obsolete
`**Recommended change:**` line (and hide their 2026-12-12 roots) so the track
doesn't tell you at dictation time to replace a claim that is already fixed.

---

## 5. Execution plan for the applying agent

### 5.1 Three quick choices to confirm before applying (with defaults)

| # | Decision | Recommended default | Alternative |
| --- | --- | --- | --- |
| **1** | §4 heading in `sase_blog_contents.md` (and optional `not_ready.label` in `sase_blog_zettel.md`) | **Option A:** `## 4. Why SASE still isn't ready` + master-factory deflation in §4 opener | **Option B:** `## 4. Why SASE falls short of the master factory` (drop `?`, mandatory deflation opener) — or **Option C:** `## 4. Why SASE isn't the master factory (or even ready)` |
| **2** | Scope of `claim:` updates in `not_ready` | **All 5 substantive `not_ready` claims** (`sase_is_too_complex`, `ai_slop`, `fighting_slop`, `delete_stuff`, `mentors`) + `optimal_experience_not_optimal_performance` (and optionally `breadth_and_depth` grammar polish) | **Core 4 only** (`sase_is_too_complex`, `ai_slop`, `fighting_slop`, `optimal_experience_not_optimal_performance`) |
| **3** | Adjacent line/commit-counts conflict (`^v1-why-sase-not-ready` sub-item) | **Accept the move into `sase_is_too_complex` cue now** (and drop counts from Intro line 12 when drafting §4/Intro, freeing Intro space for *The Master Algorithm*) | Keep counts in Intro and cancel the `^v1-why-sase-not-ready` sub-item |

### 5.2 Hide manifest (exact targets — match by timestamp + lead text)

After appending the replacement signed notes via `bob records update -n`, append
exact lowercase ` #hide` to the end of these root lead lines (children ride
along):

| Record | Section | Root lead lines to tag ` #hide` | Count |
| --- | --- | --- | ---: |
| `sase_is_too_complex` | `not_ready` | `2026-12-12 13:00 · 🤖 apollo.research.95.plan--code` cue card; `2026-12-13 19:46 · 🤖 apollo.research.98.plan--code` errata | 2 |
| `ai_slop` | `not_ready` | `2026-12-12 13:00 · 🤖 apollo.research.95.plan--code` cue card | 1 |
| `fighting_slop` | `not_ready` | `2026-12-12 13:00 · 🤖 apollo.research.95.plan--code` cue card; `2026-12-13 19:46 · 🤖 apollo.research.98.plan--code` errata | 2 |
| `optimal_experience_not_optimal_performance` | `what` | `2026-12-08 19:17` `PROPOSED CLAIM:` (still says `"code quality"`) | 1 |
| `delete_stuff` *(if tidy-up included)* | `not_ready` | `2026-12-12 13:00 · 🤖 apollo.research.95.plan--code` cue card | 1 |
| `mentors` *(if tidy-up included)* | `not_ready` | `2026-12-12 13:00 · 🤖 apollo.research.95.plan--code` cue card | 1 |
| **Total** | | **6 core / 8 with tidy-up** | **6–8** |

### 5.3 Ordered steps for the applying agent

1. **Re-read target files first** (`sase_blog_zettel/{sase_is_too_complex,ai_slop,fighting_slop,delete_stuff,mentors,breadth_and_depth,optimal_experience_not_optimal_performance}.md` and `sase_blog_contents.md`) to ensure no new Bryan notes landed after 2026-12-13 21:25.
2. **Apply `claim:` and signed `-n` updates** via `bob records update sase_blog_zettel <stem> -s 'claim=...' -n '<card>' -d` (dry-run preview first, then without `-d`), passing card text as structured subprocess args so backticks and quotes are preserved cleanly.
3. **Hide superseded root lead lines** per the Hide Manifest above (exact lowercase ` #hide` at end of root lead line only; never alter signed note text or children).
4. **Update `~/bob/sase_blog_contents.md`:**
   - Line 139: `## 4. Why SASE is still NOT ready?` → chosen heading (`## 4. Why SASE still isn't ready` under Option A, or `## 4. Why SASE falls short of the master factory` under Option B).
   - Line 6 (`summary:`): unchanged under Option A (`"why it still isn't ready"`); optionally align if Option B is chosen.
5. *(Optional, cosmetic)* If aligning the album's section label with the chosen H2, update `not_ready.label` in `~/bob/sase_blog_zettel.md` via `bob albums update sase_blog_zettel` — **keep the section key `not_ready` unchanged** so no record frontmatter or track paths break. (Skipping this is also fine: `close` kept `🏁 Conclusion` after §5 split off.)
6. **Sync and verify the vault:**
   - Run `bob albums sync`, `bob records check`, and `bob albums check` (all must pass with zero errors).
   - Inspect `~/bob/sase_blog_zettel/tracks/section/not_ready.md`: confirm **exactly 6 visible cue cards** (1 per record, zero dangling errata bullets) and updated claims.
   - Inspect `~/bob/sase_blog_zettel/tracks/section/what.md` §8 (`Optimal Experience, Not Optimal Performance`): confirm the updated claim and signed resolution note appear cleanly with the stale `"code quality"` `PROPOSED CLAIM` hidden.
7. **Update task tracking in `~/bob/sase_blog_v1_draft.md`:**
   - Mark `^address-actionable` done (`[x]`).
   - Add a one-line dependency note on `^define-master-factory` (or keep it in Next ahead of drafting §4) so `"master factory"` is defined before §4 is published.
   - Leave `^exhaustive-security` untouched (independent pre-publish audit task; `[VERIFY on publish]: still no security audit` on `sase_is_too_complex` already tracks its outcome).

---

## 6. Sources and verification notes

All inspections were performed read-only on 2026-12-13:

- **Audited artifact reads:**
  - `research:202612/sase_blog_why_not_ready/sase_blog_why_not_ready.md` (the Dec 12 consolidated cue cards & section guidance report).
  - `research:202612/sase_blog_master_factory_conclusion/sase_blog_master_factory_conclusion.md` (prior consolidated report establishing the Intro *Master Algorithm* / master-factory contract and §5/§6 plugins payoff).
- **Bob reference library (`bob ref`):**
  - `bob ref show ref/chat/sase_blog_why_not_ready.md -f json` & `-f markdown`, plus raw sidecar `~/bob/lib/chat/sase_blog_why_not_ready.md` (all 5 highlights, 3 comments, synced `2026-12-14T00:41:12Z`).
  - `bob ref show ref/notes/sase_blog_zettel_section_not_ready_261212__v2.md -c -f markdown` (Page 5 annotations generating `^line-commit-counts` and `^exhaustive-security`).
  - `bob ref show ref/notes/sase_blog_contents_261213__v2.md -f markdown` (confirmed no conflicting §4/§1 annotations).
  - `bob ref find` for `"Master Algorithm"`, `"The Master Algorithm"`, `"Pedro Domingos"` (confirmed `not_found` in `ref/`).
- **Live Bob vault files (read-only):**
  - `~/bob/sase_blog_contents.md`, `~/bob/sase_blog_zettel.md`, `~/bob/sase_blog_v1_draft.md`, `~/bob/sase_blog.md`, `~/bob/gkeep_inbox.md`.
  - All 6 `not_ready` records (`sase_is_too_complex`, `breadth_and_depth`, `delete_stuff`, `ai_slop`, `fighting_slop`, `mentors`) + generated `tracks/section/not_ready.md`.
  - Cross-section records: `optimal_experience_not_optimal_performance`, `mayor_vs_cockpit`, `sase_is_a_meta_harness`, `swes_build_the_software_factory`, `inspired_by_the_sase_paper`, `swes_only_build_factories_now`, `recursive_sase_improvement`, `tree_shaker_not_a_jelly_maker`, `out_of_tokens`, `monorepo_tools_are_trending`.
- **Audited SASE memory reads:** `sase_artifacts.md`, `roster:decisions` (no accepted architectural decision governs blog prose; `decisions:corpus-before-mechanism` and `decisions:agents-sync-publish-only` remain the underlying receipts for `delete_stuff` and `ai_slop`), and `obsidian.md` (signed-note CLI rule).
- **CLI & git verification:**
  - `git show --stat 8b16865255` confirmed `pylimit`/`pyvision` added to `Justfile` and `bin/sase_stop_hook` on 2026-02-15 (day 2 of standalone `sase` repo).
  - `bob records update sase_blog_zettel sase_is_too_complex -s 'claim=...' -n '...' -d` verified YAML quoting, nested multiline sub-bullet preservation, agent signature injection, and stale-index diff detection.
  - Mermaid figure rendered with `@mermaid-js/mermaid-cli@12.0.0` using the PDF-mirroring config (`698×970 px`, `92.0%` PDF fit) and visually inspected via rendered PNG.
