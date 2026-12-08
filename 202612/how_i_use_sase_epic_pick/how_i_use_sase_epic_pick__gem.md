# Choosing the Best `bob-cli` Epic Example for `how_i_use_sase` in `sase_blog_zettel`

**Researcher:** gem (independent swarm report) · **Date:** 2026-12-08
**Goal:** Help choose the strongest `bob-cli` epic(s) to serve as the worked-example anchor record in the `how_i_use_sase` section of `~/bob/sase_blog_zettel.md`, evaluate the tentative `^tracks-subtracks` choice, and recommend a ready-to-use `claim` value.

---

## Bottom line

1. **Your instinct to doubt Tracks & Subtracks (`^tracks-subtracks`) is right.** Tracks and subtracks carry the highest Bob-domain jargon tax of any recent feature (a reader must learn *Album → Record → Choices field → Track → Subtrack* before meeting a single SASE primitive) and are not one or two clean epics — they are a **five-epic, 73-commit, five-day chain** (`bob-cli-tz` → `bob-cli-uc` → `bob-cli-uj` → `bob-cli-v5` → `bob-cli-va`, plus a Dec 8 bugfix `a5d41b83`) whose subtracks Swift breadcrumb commit (`bob-cli-uj.7`) did not even render in the live Mac Record Card until a separate concurrent epic (`bob-cli-uk.6`).
2. **#1 Recommendation: `bob-cli-ux` — *Project cancel takes its work* (2026-12-06).** Out of all **367** `bob-cli` epic-tier beads (and 270 plans carrying `decisions:` frontmatter gates), `bob-cli-ux` is the cleanest, tightest, zero-jargon worked example for a 100–300 word anchor beat — **and it is materially stronger than the Dec 6 triage report knew**. That report looked at `bob-cli-ux` mid-flight and called it a "two-provider epic" that was "one command from finishing." Full cross-repo verification shows:
   - **All five frontier labs participated end to end:** 5 providers in the research swarm (`cdx`, `cld`, `grk`, `mus`, `gem`) and **all 4 build providers** committing code across Rust (`bob-cli`, 7 commits) and JavaScript/Obsidian (`bob-plugins`, 4 commits): `codex/gpt-6-luna` (4), `muse/muse-spark-1.3-contributor` (3), `grok/grok-4.6` (2), and `claude/opus` (2 land commits).
   - **Genuine swarm design value (including a 1-vs-4 minority win):** The swarm split on 6 real forks — rejecting a new `#prj_is_canceled` tag in favor of using the Cancel Log entry as provenance, and overturning a 4-to-1 majority to put the backstop in `bob projects sync` instead of `bob task reconcile`.
   - **A crisp human `decisions:` gate:** You set `live_cancel: bryan` (barring agents from touching your live vault) and overrode `decision_record: false → true`.
   - **Surgical, reader-legible honesty on the failure modes:** The 9-phase DAG finished in **7 hours 17 minutes** (`09:02 → 16:19 EST`), but left **5 real defects** (reopen skipped re-deriving `#prj_is_blocked`, copy drifted across Rust/JS, 2 CLI tests had gone red after phase 5, clippy/dead-code cleanup, and phase 9 forgot to commit the expanded decision record). The `claude/opus` land agent caught and fixed all five, verified 14,684 Rust + 11,447 plugin tests, triaged 4 out-of-scope items into clean task beads (`bob-cli-v6`..`v9`), and respected `live_cancel: bryan`.
   - **The self-closing narrative loop already happened:** At `2026-12-06 21:16 EST` that same night, you canceled `sase_blog_drafts#^prj` in Obsidian — closing **35 rotted blog-drafting tasks** in one reversible gesture and unblocking the very post this zettel belongs to. The breaking change shipped in `bob-cli v0.8.0` on Dec 7.
3. **#2 Alternative (best if you want a non-meta, visual, 4-repo greenfield feature): `bob-cli-s8` — *Gap Time: see and shrink the untracked time inside each day* (2026-11-30 – 12-01).** Zero Bob jargon ("6–9 hours of unaccounted daily gap between my first and last Pomodoro"), spans **four repos and four languages** (Rust `bob-cli`, JS `bob-plugins`, Swift `bob-mac-capture`, Lua/Hammerspoon `chezmoi`), includes a nested sub-epic (`bob-cli-s8.3.1`), cited **17 existing ADRs** and minted **4 new ones**, caught both a naming collision (`#untracked` meant *off-clock*) and a negative-gap interval bug before code was written, and ended with the land agent proposing a human confirmation gate rather than blindly running `chezmoi update` on your Mac.
4. **Best specialized backups (for folds/asides, not the primary beat):** **`bob-cli-vg`** (*Reparent references through one shared residence rule*, Dec 6–7 — 3 repos, 2 nested sub-epics, real-Obsidian CDP screenshots, triggered by reparenting `sase_blog_zettel_anchor_fold_triage`, but bogged down by 33/47 lander debug-churn commits) and **`bob-cli-kd`** (*Bank*, Nov 11–12 — the strongest "4-of-5 swarm vetoed my architecture" anecdote, ideal as a 1-sentence example inside `research_swarms`).

---

## 1. Context: Album/Record Contract and What `how_i_use_sase` Needs

### 1.1 Bob's album/record model (from `bob-cli`'s glossary web)

Audited reads of `glossary:album-note`, `glossary:record-note`, `glossary:album-track`, and `glossary:album-subtrack` in `bob-cli`, cross-checked against `~/bob/sase_blog_zettel.md`, establish the exact editorial and technical contract for the new record:

- **One topic-sized claim per record:** `sase_blog_zettel.md` sets `summary: Topic-sized pieces of my SASE posts, one claim per record, in my own voice.` and `index_facets: [status, claim]`, so `claim` renders directly as the record's blurb in `[!records]`, Record Cards, generated section tracks (`sase_blog_zettel/tracks/section/how_i_use_sase.md`), and `sase_blog_zettel.base`.
- **The `claim` contract:** `"The one sentence this zettel argues, stated as an assertion a reader could dispute."` Single-line plain text — no backticks, asterisks, embedded double quotes, file paths, or YAML keys; concrete evidence lives in dated `## Notes` bullets, and article prose is dictated into `~/bob/sase_blog_contents.md`, never into the zettel.
- **Anchor bar (from your highlighted criteria in `sase_blog_anchor_fold_playbook` p. 5):** A record earns `status: anchor` (a dedicated 100–300 word beat) when at least two of four hold: (1) *only you could say it* (a specific episode, number, or artifact stands behind it), (2) *a skeptical senior engineer would push back*, (3) *the post's promise rests on it*, and (4) *sibling cards fold into it*.

### 1.2 Current state of `how_i_use_sase` (from prior blog research)

Across `sase_blog_from_album_to_v1`, `sase_blog_zettel_claims_review`, and `sase_blog_zettel_anchor_fold_triage`, all prior swarms agreed that `how_i_use_sase` (*"My own workflow, from research swarms to the kinds of tokens I spend"*) is the essay's missing concrete centerpiece. Today it holds only three `seed` records:

| Existing record | Triage recommendation | Role |
| --- | --- | --- |
| `research_swarms` | **Anchor** (5A ★) | Personal workflow ladder + multi-provider swarm/critique loop (currently carries 5+ folds — overloaded) |
| `areas_of_responsibility` | **Fold** (5F) | Warm 2–3 sentence workflow color (`+body`, `+dev`, …) — can move onto the new worked-example anchor to relieve `research_swarms` |
| `types_of_tokens` | **Fold / Cut** (split) | One clause differentiating research/build/fix/refactor token spend |

Two tasks in `~/bob/sase_blog.md` point at this exact slot:
- `^one-bob-e2e-feature` (Blocked/scheduled): *"Select one bob-cli feature to showcase in 'How I Use SASE?' section!"*
- `^tracks-subtracks` (In progress, created from your Page 9 highlight comment on `ref/chat/sase_blog_zettel_anchor_fold_triage`): *"Use tracks and subtracks epics to create new how_i_use_sase record in the [[sase_blog_zettel]] album!"*

Prior research also set three explicit editorial guardrails for this beat:
1. **Real completed Bob change, not SASE narrating itself** (avoids navel-gazing while proving SASE on a real multi-repo product).
2. **Center a swarm disagreement that changed the design**, not "five models agreed."
3. **Include one honest counterweight ("deterministic coordination ≠ deterministic correctness"):** show concrete defects that slipped past phase agents and what caught (or didn't catch) them.

---

## 2. Corpus Census and Evaluation Criteria

To avoid anchoring prematurely on either `^tracks-subtracks` or the Dec 6 triage report's pick, I inventoried all **367** `tier: epic` bead pages in `bob-cli--beads`, parsed all **270** epic plans carrying `decisions:` frontmatter gates in `bob-cli--plans`, cross-referenced their research swarm directories in `bob-cli--research`, and verified commit-by-commit `SASE_MODEL` / `SASE_AGENT` / `SASE_BEAD` trailers and LOC diffs across all three code repositories (`bob-cli`, `bob-plugins`, `bob-mac-capture`), separating authored code/test/docs diffs from bundled `main.js` and lockfiles.

Eight editorial criteria decide which epic makes the best `how_i_use_sase` centerpiece:

1. **Reader comprehension tax (highest weight):** How many Bob-specific nouns must an outside engineer learn before understanding what the feature even does?
2. **Swarm value:** Did independent frontier models surface a non-obvious disagreement, factual catch, or architectural inversion that actually changed the build?
3. **Control-plane coverage:** Does one bounded story exercise the real SASE stack — 5-provider swarm → `decisions:` plan gate (with human choice/override) → multi-provider parallel epic DAG → commit tags → memory webs → land agent?
4. **Multi-provider & multi-repo reach:** Did rival labs and multiple repos/languages collaborate on real production changes?
5. **Tightness for a 100–300 word beat:** Can the whole arc be told honestly in ~250 words without hiding follow-on epics or slogging through 30 debug commits?
6. **Legible, honest friction:** Are the defects/limits concrete and easy to explain in 1–2 sentences (supporting *deterministic coordination ≠ deterministic correctness*)?
7. **Narrative payoff:** Does the feature end with a memorable, verified real-world outcome?
8. **Freshness & proof:** Is every claim verifiable from live commits, bead pages, decision records, and a shipped release?

---

## 3. Head-to-Head Comparison of Top `bob-cli` Candidates

All LOC figures below count **authored** additions/deletions across `bob-cli`, `bob-plugins`, and `bob-mac-capture` (excluding compiled `plugins/*/main.js`, lockfiles, and generated `AGENTS.md`/`CLAUDE.md`).

| Candidate epic(s) | Dates & wall-clock | Repos & languages | Code commits & authored LOC | Build providers (+ swarm) | Plan `decisions:` gate & ADRs | Swarm design catch | Honest friction / lander catch | Jargon tax | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **`bob-cli-ux`**<br>*Project cancel takes its work* | Dec 6<br>**7.3 h** (live cancel +5 h later) | **2 repos**<br>Rust, JS | **11** commits<br>`+10,784 / -836`<br>(7.3K code, 2.9K test, 0.6K docs) | **4** (`codex`, `muse`, `grok`, `claude`)<br>**5 total** w/ Gemini | 2 decisions (1 override: `decision_record: false→true`; `live_cancel: bryan`); **16 cited**, **1 minted** | **6 forks; 1-vs-4 minority win** (`projects sync` over `reconcile`); Cancel Log as provenance (no `#prj_is_canceled` tag) | **5 crisp defects fixed by `claude/opus` lander** (restore blocking, 2 red CLI tests, copy drift, clippy/dead code, uncommitted ADR); Mac deferred (`v9`) | **Very low**<br>(1 sentence) | **#1 Primary pick** |
| **`bob-cli-s8`**<br>*Gap Time* | Nov 30 – Dec 1<br>**24.0 h** | **4 repos**<br>Rust, JS, Swift, Lua (`chezmoi`) | **31** (+2 chezmoi)<br>`+24,720 / -1,415`<br>(12.8K code, 10.3K test, 1.6K docs) | **4** (`codex`, `muse`, `grok`, `claude`)<br>**5 total** w/ Gemini | 4 decisions (1 override: `memory_gap_time_records: false→true`); **17 cited**, **4 minted** (partly superseding 2) | **5-for-5 rename** (`#untracked` meant *off-clock*); vault audit caught **negative gap** under `span − sum` → interval union | Concurrent `bob-cli-sg.land` caught search-smoke regression; lander refused blind `chezmoi update` → proposed confirmation gate; later evolved via `t2`/`v3` | **Low**<br>(Pomodoros + gaps) | **#2 Best non-meta / 4-repo pick** |
| **`bob-cli-vg`**<br>*Reparent references through one shared residence rule* | Dec 6 – 7<br>**23.6 h** | **3 repos**<br>Rust, JS, Swift | **47** commits<br>`+30,055 / -1,814`<br>(18.9K code, 10.4K test, 0.8K docs) | **4** (`codex`, `muse`, `grok`, `claude`)<br>**5 total** w/ Gemini | 5 decisions (1 override: `memory_reparent_record: false→true`); **11 cited**, **1 minted** | **5-for-5 architectural inversion:** rejected calling `bob` from `Ctrl+Shift+M` → shared Rust+JS rule w/ golden vectors | **33 of 47 commits** were child-lander debug churn (`.6.1.land` 22 Obsidian harness commits; `.7.1.land` 11 Swift `MainActor` commits); root lander fixed missing ADR + 8,713/8,000 word cap | **Medium**<br>(v2 ref = task + embed + `parent:`) | **#3 Strong nested-epic backup** |
| **`bob-cli-tz` + `bob-cli-uj`** (+ `uc`, `v5`, `va`)<br>*Tracks & Subtracks* | Dec 3 – 7<br>**5 epics / ~48 h active** (+ Dec 8 fix) | 2–3 repos<br>Rust, JS, (1 Swift commit) | **73** across 5 epics (`tz` 15 + `uj` 18 = 33)<br>`+46,879` authored across 5 epics | `tz`: 3 (`codex`, `muse`, `claude`); `uj`: **4** | `tz`: 3 (2 ov); `uj`: 4 (2 ov); **2 ADRs minted** | `tz`: stored projection vs render-time; `uj`: lead debunked `mus`'s false POSIX `turn.md` vs `turn/` claim against 40 live pairs | **5-epic sprawl**: `tz` needed `uc` 4 h later; `uj.7` Mac breadcrumb invisible in Record Card (`uk.6` took it); `v5` for UI authoring; `va` for numbering + Dec 8 fix `a5d41b83` | **High**<br>(5 Bob nouns!) | **Not recommended** (confirms your doubt) |
| **`bob-cli-kd`**<br>*Bank: acknowledge daily, prove weekly* | Nov 11 – 12<br>**23.1 h** | **2 repos**<br>Rust, JS | **17** commits<br>`+29,652 / -567` | **4** (`codex`, `muse`, `grok`, `claude`)<br>**5 total** w/ Gemini | 4 decisions (1 ov glossary; `memory_bank_decision: false`); **4 cited**, **0 minted** | **4-of-5 vetoed "bank album"** using Bob's album rules → monthly Markdown ledgers + weekly QFX balance proof; album saved for Subscriptions | Unrelated `research.49.cld` caught live data-re-dating bug mid-epic; `kd.4.1.land` fixed it before landing; older (Nov 11), no minted ADR | **Low-med** | **Best fold for `research_swarms`** |

### Why two impressive large epics (`bob-cli-s9`, `bob-cli-q5`) lose as primary examples

- **`bob-cli-s9` (*Make Bob operations in Obsidian fast on the 8 GB MacBook*, Nov 30 – Dec 7):** Great diagnostic research (4.5 GB swap, 17.4 MB of plugin JS after 847 Nov commits, 76.7 s lock waits), 4 providers, 49 commits — **but** it ran **169 hours (7 days), 91 beads, 50 agents**, broke the Command Mode status chip mid-flight (`1j8--code`), needed a 4-fix breakage-guard tale (`1ib--code`), and closed with 4 large unmet-goal follow-up tasks (`bob-cli-u8`..`ub`). Its sharpest stats belong in `sase_is_too_complex` / `ai_slop`, not as a crisp 250-word workflow showcase.
- **`bob-cli-q5` (*Snoozed Tasks*, Nov 25 – 28):** Immediately relatable feature across 3 repos and 4 providers — **but** it ballooned to **72.7 hours and 73 beads** and triggered an explicit `BRYAN DIRECTIVE` on `2026-11-27` canceling a 9-question round-2 gate (*"Do not ask Bryan to verify, observe, act, or answer further questions"*). That is an honest anecdote for *Why SASE is still NOT ready* (agent-gate fatigue), not the flagship *How I use SASE* exemplar.

---

## 4. Deep Audit of `^tracks-subtracks`: Why Your Doubt Is Vindicated

It is completely understandable why Tracks & Subtracks jumped to mind when you annotated Page 9 of the triage report: you had just watched SASE build them from Dec 3 to Dec 7, and you piloted subtracks directly on `~/bob/sase_blog_zettel/` itself (nesting the 9 abstraction sub-sections under `🧱 What is SASE?` so `tracks/section/what.md` reads as one 50-zettel chapter).

Inspected cold from the repo history, however, **three structural problems** make Tracks & Subtracks a poor primary example for `how_i_use_sase`:

1. **Five Bob nouns before the first SASE noun.** SASE's essay already spends a strict jargon budget introducing *turn, session, clan, gate, bead, memory web,* and *finalizer*. To make Tracks & Subtracks intelligible, you first have to explain that Bob has (a) *Albums* (schema-owning hub notes), (b) *Records* (frontmatter-driven entries), (c) *Choices fields* (fixed-enum schemas), (d) *Tracks* (Bob-owned read-only Markdown projections of one slice), and (e) *Subtracks* (choice-parent outlines rendering parent tracks as chapters). Any 200–300 word beat would spend half its word budget teaching Bob instead of SASE.
2. **It is a five-epic sprawl, not a clean one- or two-epic showcase.** Showing only `bob-cli-tz` and `bob-cli-uj` hides how much extra machinery it took to make the feature actually usable:
   - **`bob-cli-tz`** (Dec 3–4, 10.0 h, 15 commits, 3 providers): Album tracks — *four hours later*, you had to open **`bob-cli-uc`** (Dec 4, 11.6 h, 18 commits) just to make the Track Card actually own and style the page.
   - **`bob-cli-uj`** (Dec 5, 9.0 h, 18 commits, 4 providers): Album subtracks — its single `bob-mac-capture` commit (`52cc0e3`) mapped breadcrumbs into a fallback list that the live Mac Record Card never rendered (`research.7y.cld` logged it as a `DISCOVERED ISSUE`, handed off to concurrent `bob-cli-uk.6`), and `uj.land` had to launch a landing tale after real-Obsidian acceptance on `athena` failed header absorption (`trackHeaderParseClause` rejected `' or nested under it'`).
   - **`bob-cli-v5`** (Dec 6, 8.7 h, 14 commits): Subtrack authoring in the Schema Card — required because subtracks still couldn't be created, nested, or reordered from Obsidian's UI.
   - **`bob-cli-va`** (Dec 6–7, 8.4 h, 8 commits): Numbered track sections — which *still* needed a standalone Dec 8 bugfix (`a5d41b83`, `fix(albums): number a numbered parent track's own records`) because parent chapters left their own records unnumbered.
   - Combined footprint: **5 epics, 73 code commits, +46,879 authored lines across 5 days** (not counting `bob-cli-k3` Albums, `ts`/`up` Editions, or `uk`/`ur` Described Choices/Fields).
3. **Weakest reader hook compared to `bob-cli-ux` and `bob-cli-s8`.** "I added hierarchical chapter projections to my custom Obsidian record-collection schema" sounds bespoke and esoteric. "My task manager had a bug that unblocked dead tasks when I canceled the 35-task project blocking this blog post" (`bob-cli-ux`) and "My time tracker had a 6-to-9-hour unaccounted gap every day" (`bob-cli-s8`) land in one breath.

**Where Tracks & Subtracks *does* fit:** If you still want a nod to it, it makes a crisp **one-sentence aside** (e.g., inside `not_ready` or `how_i_use_sase`: *"One feature can also sprawl: turning my blog-zettel album into nested, numbered chapter views took five back-to-back epics and a sixth bugfix in five days."*). That turns its exact flaw into honest evidence.

---

## 5. Deep Dive on `#1: bob-cli-ux` (*Project cancel takes its work*)

### 5.1 Why `bob-cli-ux` wins — and what the Dec 6 triage report missed

The Dec 6 triage report nominated `bob-cli-ux` while it was still fresh, describing it as *"a two-provider epic"* that was *"one command from finishing."* Re-verifying every artifact on Dec 8 upgrades the story dramatically:

- **Five frontier providers end to end (four committing code, not two):** Five models researched it (`cdx`, `cld`, `grk`, `mus`, `gem`), and **four competing providers** authored its 11 code commits across Rust (`bob-cli`) and JavaScript (`bob-plugins`).
- **The live loop is already closed and shipped:** You ran the live Task Card cancel on `sase_blog_drafts#^prj` at `2026-12-06 21:16 EST`, canceling all **35 rotted tasks** with `*2026-12-06 21:16* — 📁 project canceled · [[sase_blog_drafts#^prj|sase_blog_drafts]]` (verified in `~/bob/sase_blog_drafts.md`), and the breaking change shipped in **`bob-cli v0.8.0`** on `2026-12-07` (`781fa172`).
- **Zero Bob-domain setup:** Every reader understands a project containing 35 tasks and why canceling the project should cancel its open tasks — and why reopening should restore only the ones you didn't later edit by hand.

### 5.2 Verified end-to-end timeline (all timestamps EST, Sunday 2026-12-06)

| Time (EST) | SASE stage | Verified evidence |
| --- | --- | --- |
| Morning (`^fix-project-cancel`) | **Human pain & task** | Retiring `sase_blog_drafts` (35 rotted tasks blocking `sase_blog#^v1-draft`) hit Bob's documented bug (`docs/projects.md:1317`): canceling `^prj` reused Done-recovery, stripping `#prj_is_blocked` and resurfacing 4 dead tasks as Ticklers while stranding 31 others. You had hand-canceled every resident across all 8 previously canceled projects. |
| ~08:00 – 08:19 | **5-provider research swarm** (`project_cancel_takes_its_work`) | Five independent reports (`__cdx`, `__cld`, `__grk`, `__mus`, `__gem`) + lead consolidation (`d1752ef4`) + infographic & diagrams (`aaef802e`, `36a19a94`). Audited `bob-cli` `14d02c19` and all 104 project notes in `~/bob/`. |
| 08:15 – 09:02 | **Epic plan + human `decisions:` gate** (`athena.1kg`) | 873-line, 9-phase DAG plan (`plan:202612/project_cancel_takes_its_work.md`), citing **16 existing `decisions:` records**. At the plan gate (`09:02`), you chose `live_cancel: bryan` (agents rehearse on a vault clone; only you cancel live in Obsidian) and **overrode `decision_record: false → true`**. |
| 09:02 – 14:18 | **9-phase parallel epic DAG** (`bob-cli-ux.1`..`.9`) | Ran in parallel waves across `codex/gpt-6-luna`, `muse/muse-spark-1.3-contributor`, and `grok/grok-4.6` over `bob-cli` (Rust) and `bob-plugins` (JS). Phase 9 rehearsed cancel, reopen, and hand-reason preservation on a disposable clone of your vault, left the live vault untouched, and logged 5 `PROPOSED FOLLOW-UP`s. |
| 14:18 – 16:22 | **Land agent verification & repair** (`bob-cli-ux.land`, `claude/opus`) | Audited all 9 phases, **caught and fixed 5 epic-caused defects**, authored `decisions:project-cancel-takes-its-work`, ran `just check` (**14,684 passed, 0 failed**), `just docs-check`, and `bob-plugins` `npm test` (**11,447 passed, 0 failed**, 47/47 perf), deployed plugins, and triaged 4 out-of-scope items into task beads (`bob-cli-v6`..`v9`). |
| 21:16 | **Live loop closed by Bryan** | Canceled `sase_blog_drafts#^prj` via Obsidian Task Card: all 35 tasks closed with shared `2026-12-06 21:16` stamp; `sase_blog_drafts.md` flipped to `status: canceled`, unblocking `^v1-draft`. |
| Dec 7 | **Scheduled release train** | Shipped in `bob-cli v0.8.0` (`781fa172`) with `!` breaking-change notes in `CHANGELOG.md`. |

### 5.3 The swarm disagreement story (why five models beat one prompt)

In `project_cancel_takes_its_work__final.md` §3, the five independent researchers split cleanly on **six concrete design forks**:

| Design fork | Independent model split | Consolidated resolution |
| --- | --- | --- |
| **Per-child provenance marker** | `grk` + `gem`: `#prj_is_canceled` tag · `cdx`: new managed row · **`cld` + `mus`: Cancel Log entry** | **Cancel Log entry** (`📁 project canceled · [[NOTE#^prj\|NOTE]]`) — zero new tags, fields, or row kinds |
| **Backstop owner** | `cdx`, `grk`, `mus`, `gem`: `bob task reconcile` · **`cld` alone: `bob projects sync`** | **`bob projects sync` (1-vs-4 minority win!)** — lead verified `sync` owns the `^prj` ↔ `status:` edge; reconcile cannot even see it after sync flips it |
| **Sub-project cascade** | 4 yes vs `mus` no (same-note only) | **Recursive** across open descendant sub-projects |
| **Forward semantics** | `cdx`, `grk`, `gem`: continuous state · **`cld` + `mus`: fire-once event** | **Fire-once** on cancel edge (so hand-rescued tasks stay open); continuous restore only on untouched cascade entries |
| **Recurring residents** | `grk`, `mus`: skip + warn · `cdx`: refuse · **`cld`, `gem`: cancel in place** | **Cancel in place** |
| **Sticky-lane round trip** | `grk`, `mus`, `gem`: derived rank only · **`cld`: `· was Next` tail** | **Preserve lane tail** so reopen restores `Next` / `In Progress` cleanly |

The **1-vs-4 minority win** on `bob projects sync` and the **Cancel Log provenance** call are exact answers to a skeptic asking why a multi-provider swarm beats prompting one model: your own task (`^fix-project-cancel`) literally guessed `(by bob task reconcile?)`, four of five models agreed with that guess, and only the fifth model + lead source verification caught why `reconcile` was the wrong lifecycle owner.

### 5.4 Verified commit & provider ledger for `bob-cli-ux`

| Wave | Bead | Repo | Commit | Model (`SASE_MODEL`) | Deliverable |
| :---: | --- | --- | --- | --- | --- |
| 1 | `ux.1` | `bob-cli` | `cbd68179`, `e9183a11` | `codex/gpt-6-luna` | Pure Rust cascade & restore planner + clippy fix |
| 2 | `ux.2` | `bob-cli` | `e2e9705a` | `muse/muse-spark-1.3-contributor` | `bob projects sync` cascades & restores (`feat(projects)!`) |
| 2 | `ux.3` | `bob-cli` | `73676be1` | `grok/grok-4.6` | Reconcile, archive, Gmail, and move guards |
| 3 | `ux.4` | `bob-cli` | `b0cf3efb` | `muse/muse-spark-1.3-contributor` | `bob projects cancel` & `reopen` transactional CLI |
| 3 | `ux.5` | `bob-cli` | `55c2f49f` | `codex/gpt-6-luna` | Rust cancel writers settle projects (`feat!`) |
| 4 | `ux.6` | `bob-plugins` | `abd6ffa9` | `codex/gpt-6-luna` | `bob-ledger-tools` desktop `api.projectLifecycle` |
| 5 | `ux.7` | `bob-plugins` | `e98fe2db` | `grok/grok-4.6` | Task Card `x` preview, confirm, apply, guarded Undo |
| 5 | `ux.8` | `bob-plugins` | `11195e7a` | `muse/muse-spark-1.3-contributor` | `task-status-cycler` `Alt+[` / `Alt+]` + SV27 vectors |
| 6 | `ux.9` | *(rehearsal)* | *(0 commits)* | *(acceptance agent)* | Disposable-vault `sase_blog_drafts` round-trip proof & follow-ups |
| Land | `ux` | `bob-cli` | `01e231ad` | `claude/opus` | 5 landing fixes + `decisions:project-cancel-takes-its-work` |
| Land | `ux` | `bob-plugins` | `60619a61` | `claude/opus` | Shared `^prj` cancel scope copy + SV27 parity |

- **Totals:** 11 code commits (7 Rust, 4 JS/Obsidian) + 1 plan-done commit (`bob-cli--plans@7149e5f`); **+10,784 / −836 authored lines** (`+7,276` code, `+2,937` tests, `+569` docs) plus `+1,652` bundled `main.js`/generated lines; **4 build providers** (`codex` 4, `muse` 3, `grok` 2, `claude` 2) + Gemini in research = **all 5 frontier providers**.

### 5.5 The honest counterweight (why deterministic coordination ≠ one-shot perfection)

Phase agents did not nail it in one shot. The `claude/opus` land agent caught and fixed **five concrete epic-caused defects** before closing `bob-cli-ux`:

1. **Reopen forgot to re-derive `#prj_is_blocked`:** `ProjectContext` treated a reopened project's still-terminal `status:` as non-project, so residents came back `Ready` instead of `Blocked` (flagged in `ux.9`'s rehearsal; fixed via `ProjectContext::for_note_after_lifecycle` + round-trip CLI test).
2. **Cross-surface copy drift:** Rust capture, offer `⊘`, and the cycler said `takes N open tasks with it` (folding sub-projects into `N`), while Task Card said `takes its N open tasks [and M sub-projects] with it` (unified via shared `project_cancel_scope_phrase` + byte-identical SV27 vectors).
3. **Two CLI integration tests were red since phase 5:** No full suite ran after `ux.5`, leaving `merge_in` and `relations_dependents` stale against the new error code and settle receipts.
4. **Lint and dead-code residue:** A `clippy::collapsible_if` and a blanket `allow(dead_code, unused_imports)` with dead re-exports survived phase commits.
5. **Dropped memory deliverable:** Phase 9 noted that it expanded `decisions:project-cancel-takes-its-work`, **but never committed it** — the land agent caught the missing commit, authored the full record (rule, 6 rejected alternatives, costs, reopen triggers, commit evidence), and ran `sase memory init` + `just docs-gen`.

In addition, four genuinely out-of-scope follow-ups (period-brief Dropped grouping, Done-leftovers offer, a pre-existing reconcile note-drop bug, and Mac Capture `project_cascades` rendering) were cleanly triaged into new task beads (`bob-cli-v6`..`v9`) rather than silently lost or scope-crept into the epic.

---

## 6. When to Choose `#2: bob-cli-s8` (*Gap Time*) Instead

If you decide you would rather showcase a **non-meta, visually striking greenfield product feature** that spans **every repo and language in your Bob stack** (not just a two-repo bug fix tied to the blog itself), choose **`bob-cli-s8` (*Gap Time: see and shrink the untracked time inside each day*, Nov 30 – Dec 1)** — **not** Tracks/Subtracks.

What `bob-cli-s8` uniquely demonstrates:
- **Four repos, four languages, one 24-hour epic:** `bob-cli` (Rust, 23 commits), `bob-plugins` (JS/CSS, 4 commits), `bob-mac-capture` (Swift, 4 commits), and `chezmoi` (Lua/Hammerspoon menu bar, 2 commits) — **+24,720 / −1,415 authored lines** (12.8K code, 10.3K tests, 1.6K docs) across **all 4 build providers** (5 total with Gemini in research).
- **Two sharp pre-code swarm catches:** 5-for-5 caught that your requested term *"untracked time"* collided directly with Bob's existing `#untracked` (= off-clock) flag — a feature where `#untracked` *reduces* untracked time would be a permanent bug magnet — renaming it **Gap Time**; and `gem`'s live-vault audit caught 2 real days with overlapping sessions where naive `span − sum` went **negative**, forcing interval union.
- **Heavier memory & decomposition proof:** Cited **17 existing `decisions:` records**, minted **4 new decision records** via your gate override (`memory_gap_time_records: false → true`, partly superseding 2 older ones — and `decisions:gap-time-is-read-from-the-ledger` was later itself cleanly *partly superseded* by `decisions:empty-gap-bullets-track-unnoted-gaps`), and used a **nested sub-epic** (`bob-cli-s8.3.1`, 4 phases).
- **Cross-epic coordination + safety gate:** Concurrent `bob-cli-sg.land` caught a docs search-smoke regression from `s8.6` and left a `DISCOVERED ISSUE` note directly on `bob-cli-s8`; and `s8.land` refused to autonomously run `chezmoi update -a --force` on your Mac (because it restarts Hammerspoon and rebuilds Neovim), proposing a human confirmation gate instead.

**Decision rule between `#1` and `#2`:**
- Pick **`bob-cli-ux` (default)** for the tightest ~250-word beat, zero Bob jargon, the 1-vs-4 swarm minority win, the 5-defect land-agent rescue, and the unforgettable self-closing loop (the factory unblocking the essay describing the factory).
- Pick **`bob-cli-s8`** if you specifically want a visual, non-meta greenfield feature that proves 4-repo/4-language orchestration (Rust + JS + Swift + Hammerspoon) and a human deploy confirmation gate — accepting ~50–80 extra words of setup and a larger 24 h / 31-commit surface.

If you pick **`bob-cli-s8`** instead of **`bob-cli-ux`**, use this alternate claim:

> Turning six hours of daily unaccounted gaps into a calm ribbon across Rust, Obsidian plugins, a Swift Mac app, and Hammerspoon took boring coordination machinery, not one clever prompt: a five-model swarm caught a naming trap and a negative-gap math bug before any code existed, four rival providers shipped 31 commits in 24 hours across four repos, and the land agent stopped short of touching my Mac dotfiles behind a confirmation gate.

---

## 7. Practical Record Blueprint (Ready to Create in `~/bob/sase_blog_zettel/`)

- **Suggested title:** `One Feature, End to End` *(or `Canceling the Project That Blocked This Post`)*
- **Suggested slug:** `one_feature_end_to_end.md` *(or `canceling_the_blog_drafts_project.md`)*
- **Frontmatter:** `section: how_i_use_sase`, `status: anchor` *(or `seed` if triaging in one sweep)*
- **Tasks resolved:** Closes both `sase_blog#^one-bob-e2e-feature` and `sase_blog#^tracks-subtracks`.
- **Fold balancing:** Move `areas_of_responsibility` (and optionally `commit_tags`'s `55c2f49f` / `01e231ad` trailer exhibit) under this host if `research_swarms` stays heavy at 5+ folds.
- **Four-part dictation outline (~240 words in `sase_blog_contents.md`):**
  1. **Pain (2 sentences):** `sase_blog_drafts` stalled with 35 tasks blocking `^v1-draft`; canceling it in Bob hit a bug that unblocked dead tasks into tomorrow's morning review.
  2. **Swarm + Gate (3 sentences):** Sunday morning 5-provider swarm split on 6 design forks — reusing the Cancel Log instead of adding a `#prj_is_canceled` tag, and a 1-vs-4 minority win putting the backstop in `bob projects sync` instead of `reconcile`; at the plan gate I kept the live cancel for myself (`live_cancel: bryan`) and flipped `decision_record` on.
  3. **Epic + Land Agent Honesty (3 sentences):** Over 7 hours, 4 rival providers shipped 11 tagged commits across Rust and Obsidian plugins, then a `claude/opus` land agent caught 5 real defects the phases missed (broken reopen blocking, 2 red CLI tests, copy drift, dead-code lint, and an uncommitted decision record) and verified 26K+ tests.
  4. **Payoff + Limit (2 sentences):** That night at 21:16, one Obsidian gesture retired all 35 tasks and unblocked this post — while Mac Capture stayed out of scope as a triaged follow-up bead (`bob-cli-v9`), because deterministic coordination buys auditability and recovery, not one-shot perfection.

---

## 8. Sources and Verification Ledger

- **Obsidian vault (`~/bob/`):** `sase_blog_zettel.md` (album schema, all 73 records), `sase_blog.md` (`^tracks-subtracks`, `^one-bob-e2e-feature`, `^re-parent-bob-ref`), `sase_blog_contents.md`, `sase_blog_zettel/{areas_of_responsibility,research_swarms,types_of_tokens}.md`, `sase_blog_drafts.md` (35 tasks canceled `2026-12-06 21:16`), `done/bob_done.md` (`^fix-project-cancel`, `^cancel-sase-blog`, `^album-tracks`, `^track-cards`), `bob.md` (`^album-subtracks`, `^better-ref-reparent`), `sase_blog_zettel/tracks/section/what.md`, `ref/chat/{sase_blog_zettel_anchor_fold_triage,sase_blog_from_album_to_v1,sase_blog_anchor_fold_playbook}.md`, `.bob/ref-sources/chat/sase_blog_zettel_anchor_fold_triage--1ea42e274c8d/source.md`.
- **SASE prior research (audited reads via `sase artifact read`):** `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1__final.md`, `research:202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review__final.md`, `research:202612/glossary_decisions_webs_zettel_claim/glossary_decisions_webs_zettel_claim__final.md`.
- **SASE memory (audited reads):** `sase` `roster:decisions`, `sase_artifacts.md`; `bob-cli` `roster:decisions`, `glossary:album-note`, `glossary:record-note`, `glossary:album-track`, `glossary:album-subtrack`, `decisions:project-cancel-takes-its-work`, `decisions:album-tracks-are-stored-projections`, `decisions:album-subtracks-nest-by-choice-parent`, `decisions:reference-parent-is-projected-eagerly`, `decisions:gap-time-is-read-from-the-ledger`.
- **Opened external repositories (via `sase repo open`):**
  - `bob-cli` (`CHANGELOG.md` `v0.7.0`/`v0.8.0`, git commits `cbd68179`, `e9183a11`, `73676be1`, `e2e9705a`, `55c2f49f`, `b0cf3efb`, `01e231ad`, `a5d41b83`, `781fa172`, `sase/repos/plans/202612/project_cancel_takes_its_work.md`, and 270 plans with `decisions:` frontmatter).
  - `gh:bobs-org/bob-plugins` (`abd6ffa9`, `11195e7a`, `e98fe2db`, `60619a61`, plus cross-repo numstat verification across 20 finalists).
  - `gh:bobs-org/bob-mac-capture` (cross-repo numstat & commit-trailer verification across `bob-cli-vg`, `bob-cli-uj`, `bob-cli-s8`, `bob-cli-t2`, `bob-cli-q5`).
  - `gh:bobs-org/bob-cli--beads` (all 367 epic README pages; deep reads of `bob-cli-ux` + `.1`..`.9`, `bob-cli-tz`, `bob-cli-uj`, `bob-cli-v5`, `bob-cli-va`, `bob-cli-vg`, `bob-cli-s8`, `bob-cli-t2`, `bob-cli-kd`, `bob-cli-q5`, `bob-cli-s9`).
  - `gh:bobs-org/bob-cli--research` (consolidated reports & timelines for `project_cancel_takes_its_work`, `gap_time_tracking`, `ref_reparent_shared_residence_rule`, `album_track_notes`, `album_subtrack_hierarchy`, `bank_daily_acknowledgment`, `snoozed_tasks`, `bob_obsidian_mac_latency`).

---

## Recommended `claim`

```text
Retiring the 35 stalled tasks blocking this post took boring coordination machinery, not a clever prompt: a five-model swarm caught the design traps, a plan gate set my boundaries, four rival providers built the Rust and plugin fix in seven hours, and a land agent fixed five defects they left behind.
```
