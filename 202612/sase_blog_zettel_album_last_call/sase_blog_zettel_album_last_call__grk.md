# SASE Blog Zettel album, round 3: records still worth adding

> **Researcher:** `research.7n.grk` · **Date:** 2026-12-04 · **Independent of this swarm's peer reports.**
>
> **Query:** Help find or think of records that should be added to
> `~/bob/sase_blog_zettel.md` before writing the post that introduces SASE to the
> world. Prior related research:
> `research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md`.

## Bottom line

The album is no longer empty in any required section. It holds **65 🌱 Seed
records across 16 sections**. Round 2's "capture before Wave 1" list mostly
landed today. The danger is album bloat: every new seed is another card to
draft or cut, Wave 1 is still blocked, and `sase_blog_drafts.md` still only
tracks the original ~28 records.

Do **not** re-mint the round-2 list. Bryan read that report, finished it, and
then captured a large slice of it in one sitting. The skips after that pass
are a curation signal. What is still homeless is smaller, and some of it is
**new today**.

**Capture four records** before more drafting. **Decide three more at capture
time.** Everything else in this report is a dated note, a rewrite of an
existing claim, or owned by a task that is not a zettel (`^intro-v1`,
`^one-bob-e2e-feature`).

The four captures:

1. **A Prototype Gone Wild** — the limitations list still has no zettel, even
   though the spine already quotes the sentence.
2. **This Post Is an Album** — the How-I-Use section is still the thinnest
   body section, and today's high-priority Bob-showcase task is the new
   signal.
3. **Guardrails, Not Permission Prompts** — `research_swarms` itself starts
   at `--dangerously-skip-permissions`, and no gate record answers the
   safety question that sentence raises.
4. **Check on Goals, Not Agents** — Bryan's own Gas Town annotation, still
   distinct from the future-tense `goals` record.

## The capture rule

A leftover idea becomes a **new** zettel only when all three hold:

1. It is already a one-sentence claim, ideally in Bryan's words. Otherwise
   leave it in `sase_blog.md` Requirements.
2. This post will actually use it. Otherwise park `⏭️ Later` or keep it on
   the task that already owns it.
3. No existing record owns that sentence. Otherwise append a dated `## Notes`
   entry to that record.

Do not mint one filler per thin chip. Gates, Tools, and How I Use are each
allowed to stay at two records. Future Work is already the fattest section
(9); do not add to it unless the claim is truly future and truly homeless.

<div id="figure-capture-rule">

![When should a leftover idea become a new zettel? Three yes-or-no tests: already a one-sentence claim, this post will use it, and no existing record owns that sentence](sase_blog_zettel_capture_rule__grk.png)

```mermaid
---
title: "When should a leftover idea become a new zettel?"
accTitle: "Album capture rule"
accDescr: "Three yes-or-no tests decide whether an idea becomes a new album record, a dated note, a later seed, or stays on an owned task."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 16
    wrappingWidth: 240
---
flowchart TD
  Q1{{"`**Already a one-sentence claim?**`"}}
  Q2{{"`**Will this post use it?**`"}}
  Q3{{"`**Does a record own that sentence?**`"}}
  REQ["`**Keep in Requirements**<br/>sase_blog.md notes`"]
  LATER["`**Park later or leave**<br/>on the owning task`"]
  NOTE["`**Append a dated note**<br/>to that record`"]
  NEW["`**Mint a new seed**<br/>one claim, one section`"]
  Q1 -->|No| REQ
  Q1 -->|Yes| Q2
  Q2 -->|No| LATER
  Q2 -->|Yes| Q3
  Q3 -->|Yes| NOTE
  Q3 -->|No| NEW
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2,Q3 decision
  class REQ,LATER,NOTE muted
  class NEW outcome
```

_Mint a zettel only when the idea is already a one-sentence claim this post will use and no existing record owns that sentence._

</div>

## What changed since round 2

Round 2 closed against **51 seeds, tools empty**. Today's album:

| Section | Records now | Round-2 hole? |
| --- | ---: | --- |
| 🪝 Intro | 3 | filled |
| 🧱 What is SASE? | 6 | filled |
| 📜 Prompt language (macros) | 6 | filled; alternations + `%wait` added today |
| 🤖 Agent CLIs | 4 | filled |
| 🧠 Memory | 3 | filled |
| 🔁 Turn < Session < Clan < Tribe | 8 | filled; hierarchy + hijack + fork added |
| 🚦 Gates | 2 | still the thinnest load-bearing section |
| 🎨 Artifacts | 6 | plans record landed as `plans_that_scale` |
| 💾 VCS | 4 | `commit_tags` + `one_workspace_per_agent` landed |
| 🛠️ Tools + Compute | 2 | **was empty; both round-2 tools records landed** |
| ⚙️ Config + Services + Plugins | 3 | `plugins` chip removed today; mentors added |
| 🔍 How I use SASE | 2 | still thin; `types_of_tokens` landed |
| 🛑 Why SASE is still NOT ready? | 3 | `fighting_slop` landed; limitations list did not |
| 🔮 Future Work | 9 | fattest section; do not grow it |
| 🏁 Conclusion | 4 | filled |

**Bryan's Dec 4 capture pass is the new evidence.** He finished
`ref/chat/sase_blog_zettel_album_round2` (reading state: finished; the
Highlights snapshot now shows **0 highlights / 0 comments**). The work log
on `sase_blog.md` says he made three highlights for three new records, then
kept capturing. Git on the vault shows the round-2 tools, hierarchy, plans,
commit-tags, tokens, fighting-slop, tree-shaker, fork, mayor, glossary,
inspired-by, retry, optimal-experience, out-of-tokens, and SWEs-only
records landing today, plus four extras he had flagged himself:
`alternations`, `agent_hijack`, `the_wait_directive`, `mentors`.

He **did not** create: prototype-gone-wild, supervise-goals, sudo/guardrails,
mechanism-follows-corpus, naming-things, big-phases-lie, or a monitors
record. `%wait` landed as a macros record instead of "waiting without a live
model." "One ordinary task" did not land as a zettel; it mutated into
today's high-priority PLAN task `sase_blog#^one-bob-e2e-feature` ("Select
one bob-cli feature to showcase in How I Use SASE?", scheduled 2026-12-10).

That pass is why this round's list is shorter.

**Independent measurements at sase HEAD `394ad95ba2`:**

- **17,346** commits on sase. Contents still says "~19K"; footnote `[b]`
  last measured 17,345 sase + 1,798 sase-core on 2026-12-04. Re-derive on
  publish day.
- Since 2026-11-01, **673 `SASE_AGENT=` trailers** on **672** commits
  (every commit names an agent; one commit carries two tags). Since
  2026-10-17 the `SASE_MODEL=` split is **Muse 375 · Codex 364 · Grok 281 ·
  Claude 94 · agy 1**. Claude still lands the fewest. Put this on
  `commit_tags` as a note; do not mint a sibling record.
- Beads: **8,904 total · 8,210 closed · 439 ready · 239 in progress · 13
  open · 1,170 plans · 79 flags · 23 due flags.** `sase flag list` currently
  shows **7 live flags, 6 already at sunset and still on.**
- Vim-mode joke: `rg -i vim ~/bob/sase_blog_zettel/` is still **empty**,
  even though `sase_blog_annotations#^zettel-vim-mode-joke` closed
  2026-11-21. Recover it as a note on `the_prompt_composer`.
- Spine drift: `sase_blog_contents.md` links 61 of 65 records. Missing:
  `agent_hijack`, `alternations`, `mentors`, `the_wait_directive`. Contents
  still has separate Services / Plugins headings after the album merged
  them into `automation`.

## Ranked recommended new records

Format: **Title** (`stem`) · section · status. Claims are drafting prompts
in Bryan's register, to be rewritten in his voice.

### Capture now

1. **A Prototype Gone Wild** (`prototype_gone_wild`) · `not_ready` · seed.

   *SASE is a prototype gone wild with about one user, so expect sharp
   edges.*

   **Why it still wins:** this is Bryan's own sentence, already in the
   `sase_blog_contents.md` lede, and the June 7 note "Create list of
   limitations!" still has no zettel. Round 2 recovered it as an approved
   November highlight that was never created. He skipped it again today
   after finishing round 2. Skip it a third time only if the limitations
   *list* moves into `sase_is_too_complex` notes and `^intro-v1` keeps the
   lede flourish — otherwise the body has no honesty record.

   Fold in, do not sibling: workspace isolation is a working-tree boundary
   (`one_workspace_per_agent` currently says "an extra layer of isolation"
   without the caveat); `guarded-recipes` and `global-install-is-human-only`
   both say the guard "is a guardrail against habit, not a security
   boundary"; "Mention that the agents tab is the buggiest part of the
   TUI!" (2026-06-18); POSIX-only; no security audit yet
   (`sase_pre_blog` still has that task blocked); 23 due flag beads; ~1
   user. Positive-fit sentence: for developers who already run coding-agent
   CLIs and want an opinionated way to supervise them.

   Honesty flag: `^intro-v1` owns the pride paragraph and the stats caveat.
   This record owns the **limitations list**, not the pride lede.

2. **This Post Is an Album** (`this_post_is_an_album`) · `how_i_use_sase` ·
   seed.

   *I'm assembling this post the way I now assemble software: one claim per
   Bob-album record, agents help fill the album, I walk by section and
   draft or cut.*

   **Why it is new this round:** How I Use SASE has two records
   (research-swarm progression, types of tokens). Today Bryan filed
   `sase_blog#^one-bob-e2e-feature` at high priority, scheduled 2026-12-10,
   to pick one bob-cli feature to showcase in that section. The showcase is
   already happening: this album *is* a Bob album, today's live bob work
   includes `bob#^tracks-are-album-children` and `bob#^track-cards`, and
   the daily note's first line is "Read new sase_blog_zettel research (with
   new recommended records)!". Round 2's "one ordinary task" never got a
   timed SASE change; this claim does not need a stopwatch.

   If `^one-bob-e2e-feature` picks **albums/tracks**, this record *is* that
   showcase — do not mint a second Bob zettel. If it picks something else
   (vault-sync, GTD morning review, capture), keep this record for the
   writing method and put the other feature in the decide-at-capture slot
   below.

   Distinct from `bob_task_events` (future bead-mirroring) and from the
   rejected hub-note quote (zettelkasten theory). This is operator
   practice for *this* post.

3. **Guardrails, Not Permission Prompts** (`guardrails_not_permission_prompts`)
   · `gate` · seed.

   *My agents run with permission prompts off, so SASE puts me back in at
   the few choke points that matter — root, reinstalling SASE itself,
   trusting a repo's config — and each one is a gate.*

   **Why:** `research_swarms` already publishes the progression
   `(0) Manual permissions (1) --dangerously-skip-permissions …`. That
   sentence is the first question a public post will get, and neither gate
   record answers it. `plan_mode_is_a_gate` says what a gate *is*;
   `a_gate_never_blocks_an_agent` says a checkpoint does not hold a runner
   slot. This says **which** checkpoints remain when permission prompts are
   off.

   Evidence: `/sase_sudo` (exact argv, SHA-256 snapshots of every
   executable, PAM in a real terminal, `SUDOED`/`DENIED`, never logs a
   password); `global-install-is-human-only` (`just install` / `just
   install-dev` refuse inside agents); `local_config_command_trust` is a
   sunset flag still on; `guarded-recipes` (~90% instruction-led plateau,
   then a mechanical guard). Keep the honesty bullet: these are
   guardrails against habit, not a sandbox. Isolation-≠-sandbox lives on
   record 1.

   Constructed-claim flag: this wording is assembled from decisions and
   docs, not a verbatim Bryan sentence. The *question* is raised by his
   own `research_swarms` claim. If that feels too constructed at capture,
   append a "permission prompts off → remaining gates" note to
   `plan_mode_is_a_gate` instead of minting.

4. **Check on Goals, Not Agents** (`check_on_goals_not_agents`) ·
   `how_i_use_sase` · seed.

   *Steve Yegge says to stop and read every finished agent's response; with
   dozens of agents that doesn't scale — I should be checking on goals, not
   individual agents.*

   **Why it is still homeless:** the `goals` zettel owns a different
   sentence ("much smaller and much larger than agent-CLI goals") and sits
   under `future`. Bryan's Gas Town annotation on
   `ref/blogs/gas_town_emergency_user_manual` is verbatim: "This feels
   wrong! You need to check on goals, not individual agents!" The live
   `sase.md` task `^escalate-stranded-and-qs` ("Stranded agents and
   questions should always be escalated to `@xlarge` before a human!") is
   the same attention cluster.

   Evidence: `goal-ledger` (shipped, Rust-owned); `goals-host-binds` (host
   binds every turn; only a human settles). Section it `how_i_use_sase`
   because the claim is operator practice *today*, and rewrite `goals` so
   it no longer pretends the ledger is unbuilt.

   Fold in, do not sibling: attention queue, escalate-to-`@xlarge` before
   waking a human, hijack's Escalate action (already a turn record).

### Decide at capture time

5. **The Same Gate From My Phone** (`same_gate_from_my_phone`) ·
   `how_i_use_sase` or `gate` · seed **or** a note on
   `everything_is_a_plugin` + `plan_mode_is_a_gate`.

   *The same gate bundle is answerable from the TUI, from Telegram (my
   pocket cockpit), and from the CLI, so a human checkpoint can land hours
   later with the laptop closed.*

   "Pocket cockpit" is already inside the `everything_is_a_plugin` claim.
   The 2026-06-25 outline wanted a Telegram subsection. Glossary
   `sase-gate`: one bundle under `~/.sase/interaction_requests/`, answered
   identically from TUI / Telegram / mobile / CLI. Mint this only if How I
   Use still feels thin after records 2 and 4; otherwise the note is
   enough. Do not also mint a monitors record.

6. **Naming Things** (`naming_things`) · `not_ready` or `what` · seed,
   medium-confidence.

   *I'm bad at naming things, and I worry that points to a deeper problem
   with the design.*

   Verbatim in `sase_blog.md` notes. Footnote `[1]` on the spine (sassy /
   Gartner Secure-Access collision) is still `TODO`. Rename ledger: gai →
   sase, xprompts → macros, ChangeSpec → Patch, AXE → scheduler,
   Lumberjacks → routines, Chops → jobs, prompt input widget → prompt
   composer. `recursive_sase_improvement` already asks "With a different
   name than SASE?". Not highlighted in November; not captured after round
   2. If it stays unminted, **the footnote must own pronunciation and the
   Hassan attribution** — something has to.

7. **One Bob Feature, End to End** (`one_bob_feature`) · `how_i_use_sase` ·
   seed **only after** `^one-bob-e2e-feature` picks the feature, and
   **only if** that feature is not the album itself.

   Round 2's "one ordinary SASE change, timed" is still the right evidence
   standard and still has no timed task. Today's PLAN task narrowed it to
   bob-cli. Do not mint a blank record. If the pick is albums, merge with
   #2. If the pick is something else, write the claim in Bryan's voice
   after the plan, with human minutes and elapsed time labeled separately,
   and no speedup number (METR 2025 measured a 19% slowdown on a different
   tool; it does not measure SASE).

### Default to later, or notes

These fail at least one capture-rule test. They are listed so the lead
does not have to rediscover them.

- **Isolation is not a sandbox** — fold into #1; add a one-line caveat to
  `one_workspace_per_agent`.
- **Mechanism follows corpus** — the dated deletion ledger (keyword memory
  2026-04-12 → 2026-05-31 `e8c2f14bb`; episode recall 2026-05-23 →
  2026-06-15 `37973b8b3`; `keywords:` 2026-07-13 `21e1640ee`) belongs as
  notes on `memory`, which already has "I've implemented memory every
  wrong way possible." Bryan passed on this in November and again today.
- **Waiting without a live model** — `%wait` is now a macros record;
  `agents_are_single_turn` already names monitoring as a mechanical
  handoff. Prepared completion (green test → host commit, no follow-up
  LLM turn) is a dated note on `agents_are_single_turn` or
  `host_owned_completion`.
- **Big phases lie** — overnight epic-chain scorecard is a note on
  `sase_is_too_complex`, not a new confession record.
- **A Patch is the review record** — `docs/concepts/work-units.md` still
  draws Goal → Plan → Beads → Patch, and no zettel names Patch or stitch.
  There is no Bryan sentence. Rewrite `host_owned_completion` (current
  claim is "started as a hack, but has become a powerful asset") to carry
  the Patch/stitch payoff instead of minting a sibling.
- **Instruction bundles / readable AGENTS.md** — the how of
  `memory` ("AGENTS.md files are not enough"). Note, not a fourth memory
  record. Decisions `instructions-per-invocation` and `readable-agents-md`.
- **Adapters normalize harnesses** — Muse invisible keep-alive story is a
  note on `sase_is_a_meta_harness`.
- **Rust core is required** — later engineering post. Litmus test is
  already core memory; the intro does not need it.
- **Size-alias effort ladder / spending practice** — `types_of_tokens`
  landed with a *different* claim (research / build / fix / refactor). Put
  frontier-vs-cheap and `@xlarge` → drop-a-rung on `types_of_tokens` and
  `model_alias_pools`, not a third tokens record.
- **Prompt stash** — already a note on `layers_of_prompt_management`.
  Attach the three August screenshots (`img/20260802_1449*.png`); the
  conversion task closed 2026-11-21 with the screenshots still off the
  record.
- **Demos / fleet chips** — deleted on purpose Dec 3. `remote_machines`
  carries fleet under `future`. Attach regenerated GIFs to the records
  they prove.
- **AI broccoli, hub-note quote, closet diagram, reads/snips, separate
  finalizer-ideas record** — still cuts.

## Notes instead of records

Do these in the same sitting as any capture. They are higher leverage than
a 66th seed.

- **`the_prompt_composer`:** recover the Vim-mode joke (still zero hits
  across 65 files). Keep the existing notes (sase-macro-lsp; placeholders
  and `g<`).
- **`layers_of_prompt_management`:** attach the three stash screenshots;
  the claim already names the composer (the old "prompt input widget"
  wording is gone).
- **`commit_tags`:** add the trailer split (Muse 375 · Codex 364 · Grok
  281 · Claude 94 · agy 1 since 2026-10-17; 672/672 commits since Nov 1
  name an agent). Say "landed." Re-derive on publish day. This is the most
  citable proof stat in the post and it currently lives nowhere on a
  zettel.
- **`one_workspace_per_agent`:** one sentence that isolation is a
  working-tree boundary, not a security domain.
- **`host_owned_completion`:** rewrite the claim so it names the payoff
  (agent declares, host stitches / patches / PRs). Current claim is a
  vibe.
- **`goals`:** update for shipped reality (`goal-ledger` exists;
  binding/claims/legends stay future). Do not let it claim less than what
  shipped.
- **`delete_stuff`:** the claim still says "delete a bunch of features
  like agent hijacking" on the same day hijack became a proud turn
  record. Pick a different example, or the two records argue in public.
- **`plan_mode_is_a_gate`:** restore "gates grow into plans then epics"
  unless assembly puts that sentence in `plans_that_scale`.
- **`plans_that_scale`:** fix "pla"; consider adding "a plan outlives the
  chat that wrote it."
- **`microsoft_ceo_thinks_model_agnostic_architecture_is_good`:** rewrite
  from an instruction ("Quote the Microsoft CEO… Link to podcast!") into
  a sentence before it drafts. Already sectioned `the_agent_cli`.
- **`ai_slop`:** categories note is already there (backward compatibility,
  unused features, duplicated logic, prompt debt). Keep "a failure I had"
  separate from "all agent code is slop."
- **`fighting_slop`:** already names flags, Symvision, `toobig_split`,
  footprint. Add bead triage (note already says so). `sase_pre_blog#^verify-footprint`
  is still open — do not brag until that task closes.
- **`sase_is_a_meta_harness`:** still needs Omnigent (footnote `[2]`) and
  Hua, *Beyond the Agent Harness* (queued, 1 highlight, parent
  `sase_blog`). Full provider list is seven
  (agy / claude / codex / grok / muse / opencode / qwen) vs the spine's
  "and three others."
- **`memory_and_docs_are_the_same`:** Gao & Chen (arXiv:2608.20195) is
  queued with **zero highlights**, scheduled 2027-01-02. Do not ship the
  "docs can replace instruction files" clause until that paper is actually
  read.
- **`multi_provider_swarms`:** replace "even labs don't have this" with
  the observable workflow claim; the trailer split is this record's
  evidence. Existing note already asks for Neon+Opus examples.
- **`out_of_tokens`:** legacy sign-off "No weasels; just work"; Getting
  Started link, never an install walkthrough.
- **`agent_control_flow`:** loop-engineering / graph-engineering mention
  (2026-08-11 note) if it survives drafting.
- **`evals`:** measurement question (does SASE reduce human effort per
  accepted outcome?); vibe-evals screenshot lives on `alternations`.
- **`everything_is_a_plugin`:** 13 entry-point groups, GitHub
  `topic:sase--plugin`, `plugin-commands` — already noted 2026-12-04.

## Parked and rejected this round

**Rejected as new records** (owned elsewhere):

- Pride lede and "motion isn't progress" / commit-pace caveat — `^intro-v1`
  ("write last": pride paragraph + stats caveat + promise sentence +
  Getting Started link). Contents already publishes both sentences.
- "Sub-agent doesn't cut it" as a second hierarchy record —
  `turn_session_clan_tribe` now owns the vocabulary;
  `subagents_are_not_enough` owns the needs claim.
- Fighting slop mechanically — captured today as `fighting_slop`.
- Types of tokens — captured today; remaining spending-practice bullets
  are notes.
- Plans that outlive the chat / every commit names its agent / the machine
  is the bottleneck / every command is a record — captured today, some
  under shorter titles.

**Do not revive:** `fleet` and `demos` chips (deleted Dec 3);
`plugins` as its own chip (removed today, merged into `automation`). The
in-progress task `sase_blog#^merge-service-plugins` should reconcile the
spine headings with the album, not split the album back apart.

## Hygiene to fix alongside capture

These are not zettels. They will bite assembly if ignored.

1. **Wire the four missing spine links** (`agent_hijack`, `alternations`,
   `mentors`, `the_wait_directive`) and finish
   `sase_blog#^reconcile-sase-blog-contents`. Contents still has October
   Services / Plugins headings.
2. **Rewire `sase_blog_drafts.md`.** It still only draft-or-cuts the
   original wave list. The 22 November seeds plus today's extras have no
   draft-or-cut task. Put new captures on a later wave, not Wave 1. Wave 1
   is already blocked on four rotten draft-or-cut tasks.
3. **Status-values check.** `sase_blog#^add-inbox-status` completed Nov 29;
   the live album has no `inbox` value. Confirm before any workflow relies
   on it.
4. **Demo staleness.** Tapes last generated 2026-09-15 with pre-rename
   names. Regenerating is a ✅ Ready gate for any record that cites a GIF.
5. **Publish-day stats.** Re-derive commit counts (sase + sase-core
   separately), line counts, trailer splits, bead counts, and the provider
   list. Confirm the Latent Space attribution before crediting. Label METR
   citations with dates if they survive drafting.
6. **`swes_build_the_software_factory`** is sectioned `intro`; the task
   that created the stronger sibling said the factory-only conclusion
   belongs in the close. The callback is `swes_only_build_factories_now`.
   Keep both; do not merge.

## Reading before drafting

Library check of candidates this report actually leans on:

| Candidate | Verdict |
| --- | --- |
| Hua, *Beyond the Agent Harness* (arXiv:2611.06946) | in library, queued, 1 highlight, parent `sase_blog` |
| Gao & Chen (arXiv:2608.20195) | in library, queued, 0 highlights, blocked until 2027-01-02 |
| Böckeler / harness-engineering | in library (queued since 2026-03-29, legacy backlog) |
| Anthropic, *Building effective agents* | in library, started (legacy fleeting notes) |
| Omnigent | possible title match only; footnote `[2]` still TODO |
| Addy Osmani, loop-engineering | not in `ref/` |
| METR 2025 study | not in `ref/` |
| arXiv:2608.21156 | not in `ref/` |

**Required before those records draft:** Hua (and a confirmed Omnigent
cite) before `sase_is_a_meta_harness`; Gao & Chen before
`memory_and_docs_are_the_same` ships its docs clause. Do not propose
`bob ref create` for loop-engineering or METR unless those mentions
survive drafting.

Library check: 4 of 8 candidates already in your library (0 finished).

## Evidence behind the ranking

### Why this list is short

Round 1 (Nov 25) filled empty chips. Round 2 (this morning) filled Tools
and recovered two lost November highlights; Bryan then captured most of
that list. A third swarm that re-ranks the same fifteen ideas would be
ignoring the capture pass he just made.

The capture rule, applied to what is *still* sitting in `sase_blog.md`
notes, Gas Town annotations, live tasks, and thin sections, yields four
homeless sentences this post will use, plus three maybes. That is the
whole capture budget.

### Section-by-section leftover audit

**Intro (3).** Paper, factory, what-came-before. Pride/stats owned by
`^intro-v1`. `tmux_ai_window` is already a note on `what_came_before`.
Nothing new.

**What (6).** Meta-harness, mayor-vs-cockpit, recursive, breadth, many
abstractions, why-a-TUI. Naming could live here; it is honest as
`not_ready`. Adapter war stories are notes on meta-harness.

**Macros (6).** Control flow, alternations, layers, alias pools,
composer, `%wait`. Stash is a note. Loop/graph-engineering is a note.
Do not add a seventh macros record.

**Agent CLIs (4).** Retry, installs, Nadella, usage. Weakest claim in the
album is Nadella (still an instruction). Rewrite, don't sibling.

**Memory (3).** AGENTS.md-not-enough, glossary/decisions, skills-as-
procedural. Corpus-before-mechanism and instruction bundles are notes on
the first. A fourth memory record would be the reference manual.

**Turn (8).** Fattest body section after Future. Hijack landed today.
Do not add monitors, hoods-not-chats, or a second hierarchy record.

**Gates (2).** This is the remaining load-bearing thin section. Record 3
is the one new gate that answers a question the post already raises.
Questions-as-gates and launch-approval are reference material. Telegram
answering is record 5 or a note.

**Artifacts (6).** Plans landed. Beads, links, audited reads, sidecar vs
directory. Patch/stitch is a rewrite of `host_owned_completion`.

**VCS (4).** Commit tags, host-owned completion, monorepo-tools,
one-workspace. Trailer stats go on `commit_tags`. Isolation caveat goes
on `one_workspace_per_agent`.

**Tools (2).** Both round-2 recommendations landed. Receipts-prove-
before-they-skip and holds are notes on `every_command_is_a_record` /
`the_machine_is_the_bottleneck`. The section can stay at two.

**Automation (3).** Plugins, jobs, mentors. Mentors landed today. Jobs
already carry "deterministic, not an always-on LLM." A monitors record
here duplicates `agents_are_single_turn`.

**How I use (2).** This is where new work belongs. Records 2 and 4, maybe
5 and 7. Not a third tokens record.

**Not ready (3).** Slop, fighting slop, too complex. Record 1 is the
missing honesty list. Naming is the maybe. Do not add "big phases lie"
as a fourth confession.

**Future (9).** Already too big. Goals rewrite; don't add a second goals
record under future. Remote machines already carries fleet. Agents-launch-
agents, archive, evals, files-not-tracked, memory=docs, bob-task-events,
delete-stuff all exist.

**Close (4).** Optimal experience, out of tokens, factory-only, tree
shaker. Nothing new.

### Conflicts I am calling

1. **Respect today's capture pass.** Re-proposing "every command is a
   record" or "the machine is the bottleneck" would be noise. Re-proposing
   prototype-gone-wild is different: it is still a verbatim homeless
   limitations list, and the spine already quotes it.
2. **One Bob showcase, not two.** Album-as-method can be captured now.
   The PLAN task may replace or merge it on Dec 10. Do not pre-create a
   blank "ordinary task" card.
3. **Gates stay at two unless sudo/guardrails ships.** A third gate
   record is justified only because `research_swarms` already raised the
   permission-prompts question. Questions, launch, HITL, custom, and
   flag-triage are too many kinds for an intro.
4. **`goals` vs `check_on_goals_not_agents` are different sentences.**
   One is the record's scope (small questions to month-long projects).
   The other is how Bryan spends attention. Keep both; rewrite the first
   for shipped reality.
5. **`delete_stuff` vs `agent_hijack` currently contradict.** That is a
   rewrite, not a reason to cut hijack (he captured it today after a
   dedicated research swarm).

## About this report

**Question:** Which records should still be added to
`~/bob/sase_blog_zettel.md` after the round-2 captures landed?

**Sources:** the live album and all 65 record files; `sase_blog.md`,
`sase_blog_contents.md`, `sase_blog_drafts.md`, `sase_blog_0_legacy_notes.md`,
`sase_pre_blog.md`, `sase.md`, `bob.md`, `sase_projects.md`; vault git
since 2026-12-03; `bob query` over `sase_blog_zettel/`; `bob ref show` on
the round-1 and round-2 reports; `bob ref find` on the reading list;
audited `sase memory read` of the capture-relevant glossary strands and
decision records; SASE docs (`work-units`, `landing`, `automation`,
`sudo`, documentation map); sase HEAD `394ad95ba2` trailer, bead, and
flag measurements.

**Prior research used:** the named round-2 consolidation
`research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md`
and the November consolidation
`research:202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions.md`.
Peer reports from this swarm (`research.7n.cdx/cld/mus/gem`) were not
opened.

**Not used as capture justification:** constructed "SASE should have a
record for every glossary term" coverage. Prompt stash, data cards,
instruction bundles, receipts, holds, launch approval, named procs, and
usage windows are real machinery. They are notes or later posts until
Bryan writes a one-sentence claim this intro will use.
