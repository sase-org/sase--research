# Freeze the album and write in `sase_blog_contents`

> **Research query:** Now that `~/bob/sase_blog_zettel/` is close to full and there is little left to add, what is the best approach for finishing the SASE blog post?

**Date:** 2026-12-04 · **Researcher:** grk · Independent pass against the live album, the hub notes, `sase_blog_contents.md`, `sase_blog_drafts.md`, SASE HEAD in this checkout, Matuschak's directed writing method, and prior research on authorship, writers' block, and the directed zettelkasten.

## Bottom line

The album has done its job. It holds **65 records across all 15 `section` keys**, every one still `status: seed`. **31 of those 65 were created on 2026-12-03 or 2026-12-04.** Concatenating the claims would produce about **1,940 words of bullets** — enough *coverage* for a 2,000–2,500 word post, and no *manuscript*. One record has a `## Draft` section. The article file still has **226 words of owned intro prose**, **16 headings**, **20 `TODO` lines**, and **61 zettel arrows**.

Finishing is no longer a capture problem. It is a **compile-and-rewrite** problem that a 35-task, 7-wave "draft or cut every record" project has been blocking. That chain covers **28 of 65** records, has never produced a paragraph, and is itself blocked on today's PLAN `^plan-sase-blog-drafts` (*Delete or re-wire `sase_blog_drafts`*). Completing the waves as designed would still leave **37 records** without a draft-or-cut task.

**Recommended approach: freeze the album, collapse the wave chain, cut a spine in one sitting, and dictate into `sase_blog_contents.md`.** The album stays a workbench of claims. Contents stays the only manuscript. Status updates (`placed` / `later` / `cut`) follow prose; they do not precede it. Agents fact-check. They do not write sentences.

The one remaining collection that belongs is **one lived episode** for *How I use SASE* (today's PLAN `^one-bob-e2e-feature`), told as a story, not minted as a 66th seed.

```mermaid
---
title: "Now that the album is full, which path produces the post?"
accTitle: "Finishing route after a full SASE blog zettel album"
accDescr: "If a spoken claim has no card, add one seed. Otherwise freeze the album, cut a spine, dictate into contents, review with word counts, and polish the intro last. The stalled 7-wave drafts chain is deleted into the cut pass."
config:
  layout: dagre
  flowchart:
    rankSpacing: 10
    nodeSpacing: 16
    wrappingWidth: 200
---
flowchart TD
  Q1{{"`**Missing a spoken claim?**`"}}
  SEED["`**Add one seed**<br/>Then freeze`"]
  FREEZE["`**Freeze the album**<br/>65 cards, workbench only`"]
  CUT["`**Cut pass**<br/>spine, mention, later, cut`"]
  DICTATE["`**Dictate into contents**<br/>one section per sitting`"]
  REVIEW["`**Wave review**<br/>word counts decide the rest`"]
  V1["`**v1 draft**<br/>intro last, agents fact-check`"]
  WAVES["`**7-wave drafts chain**<br/>draft or cut all 65`"]
  Q1 -->|Yes| SEED
  Q1 -->|No| FREEZE
  SEED --> FREEZE
  FREEZE ==> CUT
  CUT ==> DICTATE
  DICTATE ==> REVIEW
  REVIEW -->|heading earns space| DICTATE
  REVIEW -->|body exists| V1
  WAVES -.->|delete this chain| CUT
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class Q1 decision
  class SEED,FREEZE,CUT,DICTATE,REVIEW,V1 outcome
  class WAVES risk
```

![Rendered finishing route](figure.png)

**Caption.** Freeze the album, delete the 7-wave drafts chain, cut a spine of claims, and dictate into `sase_blog_contents.md`. Word counts at each wave review decide whether remaining headings earn space. Minting more zettels, waiting on `sase_pre_blog`, and letting an agent write the manuscript stay in the comparison table; they are the paths that have already failed this post.

Rendered size: 536.7 × 868 px; fit scale: 100%. Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`.

## Verified state of the desk (2026-12-04)

Re-derived from the live vault and this checkout. Commands in Appendix A.

| Item | Verified value | Consequence |
| --- | ---: | --- |
| Album records | **65** `type: record` files | Every `section` key has at least two cards |
| `status: seed` | **65 / 65** | The seed → draft → ready → placed machine has never been used |
| Records with `## Draft` | **1** (`skills_should_be_procedural_memories`) | Concatenate-the-notes has nothing to concatenate |
| Records with dated `## Notes` | **21** | Almost always a single reminder bullet |
| Album file word count | **4,565** words including YAML | Median note is a title, a claim, and wiki-links |
| Claim-words if concatenated | **~1,937** | Coverage for a short post; no scenes or transitions |
| Created 2026-12-03 | **17** | |
| Created 2026-12-04 | **14** | Half the album is two days old |
| `sase_blog_contents.md` | **620** words; **226** before the first H2 | The intro is the only owned prose |
| Contents headings | **16** (`##` / `###`) | Catalog of abstractions, still a tour |
| Contents `TODO` lines | **20** | October's "TODO stubs → 0" metric is still the v1 done-check |
| Contents → zettel arrows | **61** | Four cards added today are unlinked: `agent_hijack`, `alternations`, `mentors`, `the_wait_directive` |
| `sase_blog_drafts` blocked tasks | **35** (28 draft-or-cut + 7 wave reviews) | Wave 1 has rotten logs; keeps with no reason |
| Album cards with no drafts task | **37** | The wave plan froze against a smaller album |
| `sase_pre_blog` blocked tasks | **20** | Engineering freeze wired as a launch gate |
| Published July post | **2,882** words | Still on disk; prior research called it docs re-narrated |
| HEAD commits (this checkout) | **17,346** | Contents footnote last measured 17,345 sase + 1,798 sase-core |

Section occupancy (album `section:` field):

| Section key | Cards | Notes |
| --- | ---: | --- |
| `future` | 9 | Already a later-posts list in `sase_blog.md` |
| `turn` | 8 | Vocabulary dump; too large for v1 |
| `what`, `plan`, `macros` | 6 each | |
| `the_agent_cli`, `project`, `close` | 4 each | |
| `intro`, `memory`, `automation`, `not_ready` | 3 each | `automation` already merges services + plugins |
| `tools`, `how_i_use_sase`, `gate` | 2 each | *How I use SASE* is the thin section that still needs an episode |

Live PLAN tasks on `sase_blog.md` (all created today):

- `^merge-service-plugins` — album schema already uses `automation`; contents still has `### 1.9 Services` and `### 1.10 Plugins`.
- `^reconcile-sase-blog-contents` — in progress. The useful reconcile is to stop treating contents as a second index of all 65 cards.
- `^plan-sase-blog-drafts` — *Delete or re-wire*. This report's answer: **delete the 35-task chain**; keep a two-task writing project.
- `^one-bob-e2e-feature` — the only capture still on the critical path, and it is a story, not a zettel.

`^v1-draft` is blocked on `sase_blog_drafts#^prj`. `^intro-v1` is blocked on `^v1-draft` (write the intro last — still correct). `sase_pre_blog#^prj` is blocked on `^v1-draft`.

## Why adding more zettels cannot finish the post

The directed method that created this album is Matuschak's **directed** executable strategy, quoted and adopted in August (`research:202608/directed_zettelkasten_first_post/directed_zettelkasten_first_post.md`):

1. Review notes related to the topic.
2. Write an outline.
3. Attach existing notes to each point; write new notes as needed.
4. Concatenate the note texts to get an initial manuscript.
5. Rewrite it.

Step 3 is done. The outline exists (`sase_blog_contents.md`). Every heading has cards. The November drafting research, which Bryan highlighted, already fixed the roles: *one record per topic/claim, never one per outline section. A section can draw on several records, and a record can feed one paragraph or nothing. `sase_blog_contents.md` stays the manuscript, the spine, and the only authority for order and transitions. The album is a workbench, never a second outline.*

Step 4 cannot run. The "note texts" are one-sentence `claim:` fields. Matuschak and the zettelkasten.de fragment pipeline both assume **bodies** — paragraphs you would say out loud. The August definition of done per note was: *one paragraph, ≤150 words, title states a claim, contains a date/number/name, names its section, you would say it out loud.* That definition was never applied. The album filled with titles instead.

Christian Tietze's collector's fallacy names the last two days exactly: collecting is self-rewarding, and a stack of unread copies becomes an alibi for the work. 31 seeds in 48 hours is the copier. Running out of things to add is the signal that the cycle should have flipped from capture to use.

`decisions:corpus-before-mechanism` says the same thing in SASE's own language. The corpus exists. Building more capture machinery — more section chips, more waves, more research swarms to invent records — is mechanism ahead of use.

Bryan already wrote the cutting rule into the close of the post:

- `tree_shaker_not_a_jelly_maker`: the post points at interesting things that fell out of a year of shaking; it does not have to be production jelly.
- `out_of_tokens`: time, money, and tokens are the constraint; the ask is poll issues, not a complete product tour.
- `sase_is_too_complex`: the failure mode of the *product* is also the failure mode of a 16-heading tour.

A 65-card catalog fights those three claims.

## Four finishing approaches

| Approach | What it does | Cost on this desk | Verdict |
| --- | --- | --- | --- |
| **A. Keep filling the album** | Mint records until every stray idea has a card | User already reports the well is dry; 15/15 section keys occupied; 4 contents-unlinked cards are today's captures | Capture phase is over |
| **B. Honor `sase_blog_drafts` as designed** | 7 serial waves of "draft or cut" on 28 records, then invent waves for the other 37 | Wave 1 has been kept and rotten since 2026-11-27 with no reason given; `^v1-draft` waits on the whole project | This is the current stall |
| **C. Fill `## Draft` on every seed, then concatenate** | The August method, applied to 65 files | 65 dictation targets; filing during composition; the outline is already unstable (`^merge-service-plugins`) | Right method, wrong unit. Dictate into the article, split out only what wants to live as a reusable paragraph |
| **D. Freeze, cut, dictate into contents** | Album frozen as a card index. One 25-minute cut pass. Dictate section-by-section into `sase_blog_contents.md` with claims as talking points. Mark `placed`/`later`/`cut` after the paragraph exists | Requires killing the 35-task chain and living with a shorter tour | **Recommended** |

Two nearby traps, already diagnosed:

- **Agent-written manuscript.** July's authorship-gap report (`research:202607/first_post_authorship_gap/first_post_authorship_gap.md`): every task where an agent produces text completed; every task where Bryan must own text stalled. Three launch cycles of *replace rather than own*. The WisprFlow brain-dump is still the one blog writing task the ledger finished on time. R6 voice checklist still applies. `ai_slop` and `fighting_slop` are now album claims.
- **Reading as a precondition of writing.** October's writers-block report (`research:202610/sase_blog_writers_block_task_plan/sase_blog_writers_block_task_plan.md`): 520 minutes of BLOG/WRITE Pomodoros, 45 to writing, 450 to reading. `[[ref/papers/beyond_the_agent_harness]]` is queued on `sase_blog` as `[*]`. `[[ref/papers/agentic_software_engineering]]` is blocked on `^v1-draft`. Keep it blocked. Cite from notes already on the cards (`inspired_by_the_sase_paper`, `sase_is_a_meta_harness`).

## Recommendation: Freeze, Cut, Dictate into Contents

### 1. Freeze the album today

Close the capture loop. A new zettel is allowed only when all three are true during dictation:

1. The sentence came out of your mouth, in your words.
2. This introduction will use it.
3. No existing `claim:` already owns it.

Otherwise it is a dated `## Notes` bullet on the nearest card, or it is `later`. Do not run another album-additions swarm. Do not add the four missing contents arrows unless those four cards survive the cut.

The unused status vocabulary (`seed` / `draft` / `ready` / `placed` / `later` / `cut`) is the right bookkeeping **after** prose exists.

### 2. Delete the 7-wave drafts chain

Answer `^plan-sase-blog-drafts` by **deleting** the 35 blocked tasks. They invert the work: task graph first, sentences later. Wave 1 (`what_came_before`, `recursive_sase_improvement`, `sase_is_many_abstractions`, `why_a_tui`) has been in Ready/Next since 2026-11-23 and has produced zero drafts. The chain also omits the cards the post actually needs for a definition (`sase_is_a_meta_harness`), for gates (`plan_mode_is_a_gate`, `a_gate_never_blocks_an_agent`), and for *How I use SASE* (`research_swarms`).

Replace the project with two writing tasks:

1. **Cut pass** (one sitting, ~25 minutes): classify 65 cards as spine / mention / later / cut. Scratch list in `sase_blog.md` notes or a single heading on contents. Do not retitle 65 files first.
2. **Dictate v1 into contents** (waves of at most two Pomodoros, then a review). Done-check: surviving headings have no `TODO` stub. Then `^intro-v1` last.

Keep the project id `sase_blog_drafts__prj` only if a link depends on it; point `^v1-draft`'s `dependsOn` at the new done-check.

### 3. Reconcile contents as the manuscript

`^reconcile-sase-blog-contents` should:

- Merge `### 1.9 Services` and `### 1.10 Plugins` to match album `automation` (same work as `^merge-service-plugins`).
- Stop listing every zettel under every heading. Spine cards can stay as `→` links; mention-tier cards live in the paragraph; later/cut cards leave the article.
- Keep the 226-word intro as v0. Footnotes `[1]` pronunciation, `[2]` Omnigent / Beyond the Agent Harness, `[b]` re-derive counts on publish day remain agent work.
- Leave `## 2. How I use SASE` as a hole for one episode, not two claim bullets.

The Reddit hub-note quote already on `sase_blog.md` (2026-09-01) is the rule: a hub is a slice of topics at a glance; turning it into a structure note riddles it with commentary. `sase_blog_zettel.md` is the hub. `sase_blog_contents.md` is the structure note / manuscript. Do not merge them.

### 4. Dictate from claims, into the article

October's wave shape is still right. Its destination was wrong.

- **Unit of work:** one article heading, one sitting, WisprFlow. Talking points are the spine claims plus the three-question grid from July (high value, untapped opportunity, lesson learned) and August's two extras (*what is still bad?* *what is funny only because it happened?*).
- **Destination:** `sase_blog_contents.md` under that heading. Note Refactor can split a reusable paragraph back into a zettel *after* it exists.
- **Wave 1** (the four sections every October report agreed on): Prompt language, Agent CLIs, Why a TUI (inside *What is SASE?*), Gates.
- **Wave 1 review:** with real word counts, decide whether Memory, Turns, Artifacts, VCS, Tools, and Config get a full section, a series-map paragraph, or a cut. Do not decide this in a spike or let an agent decide it.
- **Wave 2:** *How I use SASE* (research-swarm progression + one bob-cli episode) and *Why SASE is still NOT ready?* (`sase_is_too_complex`, `ai_slop`).
- **Wave 3:** Future work as a short list, then the close (`tree_shaker_not_a_jelly_maker`, `out_of_tokens`, `swes_only_build_factories_now`).
- **Last:** `^intro-v1` — pride paragraph is already there; add the promise sentence, Getting Started link, and the Google "why" vs "that" decision once the body exists.

Agents, per July R4 and October's agent lane: verify commands, re-derive `[b]` counts, restore screenshots, render diagrams. They do not write post prose.

### 5. Decouple `sase_pre_blog` from the draft

`sase_pre_blog` currently holds a security audit, an eval framework, pi and hermes providers, "docs as nice as zensical.org", dynamic `AGENTS.md`, and PyPI-release reading. Those are product goals. The post's own thesis is that SASE is a prototype gone wild and may never be ready in this form. Wiring twenty engineering tasks as a launch gate repeats the reading-gates-writing defect at the scale of a roadmap.

v1 done-check: surviving TODOs in contents are gone, in your voice. Publishing can still wait on install/docs hygiene. Writing cannot.

## Candidate spine (a starting cut, not a decree)

October already deferred the 4-vs-7 heading decision to Wave 1 review. The list below is a **candidate** so the 25-minute cut pass is not a blank page. Final membership is yours, with word counts in hand.

**Spine — a paragraph in v1**

| Card | Why it earns a paragraph |
| --- | --- |
| `sase_is_a_meta_harness` | The definition. Contents already wants Omnigent / Hua here |
| `why_a_tui` | October consensus section; personal and specific |
| `the_prompt_composer` | Already in your voice ("maybe too much time?") |
| `agent_control_flow` or `layers_of_prompt_management` | The macros frame; pick one, mention the other |
| `plan_mode_is_a_gate` | October consensus; your own "canonical example of a deeper primitive" note |
| `a_gate_never_blocks_an_agent` | The cost of the primitive; maps to `decisions:gates-never-block` |
| `usage_limits_and_api_costs` + `auto_retry_agent_failure` | Agent CLIs as lived constraint, one outage screenshot |
| `microsoft_ceo_thinks_model_agnostic_architecture_is_good` | Ownership punch; needs the podcast link in a Note |
| `research_swarms` | The only *How I use* card that is a progression |
| `sase_is_too_complex` + `ai_slop` | The not-ready argument |
| `tree_shaker_not_a_jelly_maker` | Closing stance |
| `out_of_tokens` | The ask |
| `swes_only_build_factories_now` | Closing thesis; already a completed task on `sase_blog.md` |

**Mention — a clause inside someone else's paragraph**

`what_came_before` (tmux_ai_window), `inspired_by_the_sase_paper` (footnote), `swes_build_the_software_factory` (intro/close), `mayor_vs_cockpit`, `alternations` (vibe evals), `glossary_and_decisions_memory_webs`, `skills_should_be_procedural_memories` (the one drafted paragraph — paste it), `multi_provider_swarms` (the lab-envy quote already in Requirements), `fighting_slop`, `every_command_is_a_record`, `jobs_are_deterministic`, `everything_is_a_plugin`.

**Later — already listed under Later Posts, or Future Work as titles only**

`beads_and_birds`, `bead_lifecycle`, `goals`, `evals`, `memory` as a full section, `memory_and_docs_are_the_same`, `remote_machines`, `agent_archive`, `agents_launch_agents`, `files_not_tracked_by_a_vcs`, `mentors`, `bob_task_events`, `delete_stuff`.

**Likely cut from v1** (name in a series map if at all)

Most of the eight `turn` cards as a vocabulary sidebar at most; `repos_vs_directories`, `commit_tags`, `one_workspace_per_agent`, `plans_that_scale`, `artifact_links`, `audited_artifact_reads`, `the_wait_directive`, `the_fork_macro`, `agent_hijack`, `implemented_before_the_codex_app`. Several of those are good later posts. Hijack even has a *Delete Stuff* card arguing for removal.

*How I use SASE* stays at two seeds until `^one-bob-e2e-feature` is a scene: one bob-cli path, one sitting, what broke, what the swarm changed. That scene is the human layer the July report said the tour was missing.

## What this approach costs

- **Some cards will not appear in v1.** That is the point of `later` and `cut`, and of `tree_shaker_not_a_jelly_maker`.
- **The 16-heading catalog will shrink.** The October "?" on "The Other Four" gets answered with word counts, which means Wave 1 has to happen first.
- **You will sit with a heading and a microphone.** The ledger says that is the shape that finishes. Filing 65 `## Draft` sections is the shape that stalls.
- **Research on the post's shape should stop.** October already called itself the fifteenth blog-related report and asked to be the last on shape before v1. This report is about *process after a full album*, not a new outline. Another swarm on remaining records would be collection.

## 7-day sequence (if the next sitting is writing)

Approximate; the stop condition is v1 TODOs gone, not the calendar.

| When | Action | Output |
| --- | --- | --- |
| Sitting 0a (~15 min) | Freeze album; cancel leftover add-record work; answer `^plan-sase-blog-drafts` by deleting the 35-task chain | Writing project with two tasks |
| Sitting 0b (~25 min) | Cut pass on 65; merge 1.9/1.10; strip non-spine arrows from contents | Spine list + a manuscript that can receive prose |
| Sitting 1 (2 Pomodoros) | Dictate Prompt language + Gates, or Why a TUI + Agent CLIs, into contents | First owned body sections |
| Sitting 2 (review) | Snapshot, annotate, decide remaining headings | Wave 2 list or cuts |
| Sitting 3 | *How I use SASE* episode + not-ready | The human layer |
| Sitting 4 | Close + future-work list; intro last | v1 |
| Agent lane (parallel, after sitting 1) | Counts, screenshots, diagram briefs, pronunciation / Omnigent footnotes | Verification, no sentences |

If only one sitting happens this week, make it Sitting 1. July R8 still holds: start with the section whose punchline you already know (the Agents tab is the buggiest part of the TUI; plan mode is a gate). One heading of owned prose turns the next sitting into editing, which is the kind of blog task the ledger completes.

## Governing decisions and prior research

- **`decisions:corpus-before-mechanism`** — The album is the corpus. Further capture machinery waits until this corpus has been used.
- **`research:202607/first_post_authorship_gap/first_post_authorship_gap.md`** — Ownership gap; R1 grid; agents as fact-checkers; more research as failure mode; WisprFlow as the method that finishes.
- **`research:202608/directed_zettelkasten_first_post/directed_zettelkasten_first_post.md`** — Directed zettelkasten in `~/bob`; atomicity is the one mechanism that transfers; concatenate then rewrite; one-week stop; do not build a compiler.
- **`research:202610/sase_blog_writers_block_task_plan/sase_blog_writers_block_task_plan.md`** — Waves of four, intro last, TODO stubs as the metric, reading-gates-writing, four consensus sections. Destination of each wave should have been contents.
- **`ref/chat/sase_blog_drafting_in_records`** (captured 2026-11-12; Bryan's highlights 2026-11-16) — Contents is the manuscript; album is a workbench; a record may feed one paragraph or nothing.
- Album summary in `sase_blog_zettel.md`: *Topic-sized pieces of my SASE posts, one claim per record, in my own voice.*

## Library check

Checked with `bob ref find` before citing outside reading. **1 of 8 candidates already in the library (0 finished).**

| Candidate | Verdict |
| --- | --- |
| Lei Hua, *Beyond the Agent Harness* (arXiv:2611.06946) | Already in library, queued since 2026-12-03, parent `sase_blog` (`[*]`). Cite from `sase_is_a_meta_harness` notes; do not read it as a writing gate |
| Hassan et al., *Agentic Software Engineering* (arXiv:2509.06216) | Already in library, queued, **blocked on `^v1-draft`**. Leave it there |
| Matuschak, *Executable strategy for writing* | `not_found` in `ref/`. Already quoted and applied in the August research. Do not add a reading task |
| zettelkasten.de collector's fallacy; Matuschak evergreen/atomicity URLs; zettelkasten.de overview | `not_found`. Cited here as method sources; they do not belong on the writing critical path |

No new reading is recommended before v1.

## Appendix A: Verification commands

```bash
ls ~/bob/sase_blog_zettel/*.md | wc -l
rg -l '^## Draft' ~/bob/sase_blog_zettel --glob '*.md' | wc -l
rg -N --no-filename '^status:' ~/bob/sase_blog_zettel --glob '*.md' | sort | uniq -c
rg -N --no-filename '^section:' ~/bob/sase_blog_zettel --glob '*.md' | sort | uniq -c
rg -N --no-filename '^created:' ~/bob/sase_blog_zettel --glob '*.md' \
  | sed 's/created: "//;s/T.*//' | sort | uniq -c
wc -w ~/bob/sase_blog_contents.md ~/bob/sase_blog_zettel/*.md \
     docs/blog/posts/structured-agentic-software-engineering.md
git rev-list --count HEAD
```

Claim-word total: parse each record's `claim:` field (63 single-line claims; `sase_is_many_abstractions` and `sase_is_too_complex` use wrapped YAML).

## Appendix B: Source locations

| What | Where |
| --- | --- |
| Album | `bob:sase_blog_zettel/` (65 records) + `bob:sase_blog_zettel.md` |
| Manuscript | `bob:sase_blog_contents.md` |
| Wave chain | `bob:sase_blog_drafts.md` |
| Project / PLAN tasks | `bob:sase_blog.md` |
| Pre-launch engineering | `bob:sase_pre_blog.md` |
| Post-launch ideas | `bob:sase_post_blog.md` |
| Published July post | `docs/blog/posts/structured-agentic-software-engineering.md` |

## Sources

**Method** — [Matuschak: Executable strategy for writing](https://notes.andymatuschak.org/Executable_strategy_for_writing) (directed version, fetched 2026-12-04) · [zettelkasten.de: Preparing Fragments Helps You to Ease Into Writing](https://zettelkasten.de/posts/ease-into-writing/) · [Tietze: The Collector's Fallacy](https://zettelkasten.de/posts/collectors-fallacy/) · [Ahrens: *How to Take Smart Notes*](https://www.soenkeahrens.de/en/takesmartnotes) (via Matuschak's references; not re-read)

**Internal, this pass** — `~/bob/sase_blog{,_zettel,_contents,_drafts,_pre_blog,_post_blog}.md` · `~/bob/sase_blog_zettel/*.md` via `bob query` and direct reads · `docs/blog/posts/structured-agentic-software-engineering.md` · `decisions:corpus-before-mechanism`

**Prior research (audited `sase artifact read`)** — `research:202607/first_post_authorship_gap/first_post_authorship_gap.md` · `research:202608/directed_zettelkasten_first_post/directed_zettelkasten_first_post.md` · `research:202610/sase_blog_writers_block_task_plan/sase_blog_writers_block_task_plan.md`

**Bryan's own highlights** — `ref/chat/sase_blog_drafting_in_records` (2026-11-16: contents stays the manuscript; a record may feed one paragraph or nothing)
