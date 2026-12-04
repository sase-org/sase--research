# SASE Blog Zettel album, round 2: the records still worth adding

> **Research query:** Help find or think of records that should be added to the
> `~/bob/sase_blog_zettel.md` Obsidian album note, in preparation for writing the blog
> post that introduces SASE to the world, building on the prior related research in
> `sase_blog_zettel_album_additions.md`. End with a ranked list of recommended new
> records to consider adding.

![Infographic summarizing the round-2 album research: the album grew from 29 to 51 records across 16 sections with only Tools + Compute empty; ranked records 1–8 are grouped as filling the tools gap, recovering approved captures, making durable work visible, and putting judgment in the right place; 1–8 capture before Wave 1, 9–12 decide at capture, 13–15 park for later](sase_blog_zettel_album_round2_infographic.png)

## Bottom line

The [November swarm's work landed](#what-changed-since-the-november-25-report): the album
grew from 29 to **51 records, all 🌱 Seed, across 16 required sections**, and only
**`tools` (🛠️ Tools + Compute) is still empty**. All five researchers agree the danger
has flipped from under-capture to album bloat — every new seed is another card to draft
or cut before `v1-draft` unblocks, and only one record has any `## Draft` prose today.

[The lead's decisive new evidence this round](#lead-verification): **Bryan's 27
highlights on the November report are capture marks, and they map almost one-to-one onto
the 22 records captured Nov 28 – Dec 3.** Two highlighted (approved) records were never
created — **"A Prototype Gone Wild"** and **"'Sub-agent' Doesn't Cut It"** — they fell
through the cracks and are the two safest captures available. Conversely, four November
candidates were read and *not* highlighted (ToolRuns #10, Motion #15, Naming #17,
Mechanism Follows Corpus #18), which demotes "you already approved this" arguments for
them — though the `tools` section was kept, required, and renamed three times toward
"Compute" on Dec 3, which is its own strong signal about what Bryan wants there.

**Recommendation:** capture [ranked records **1–8**](#capture-before-the-wave-1-review)
below before the Wave 1 review (two of them are recoveries of already-approved captures),
treat [**9–12**](#decide-at-capture-time) as strong candidates to decide at capture
time, and park [**13–15**](#default-to-later) as `⏭️ Later` or decide during wave
reviews. Everything in [Notes instead of records](#notes-instead-of-records) is an
append to an existing record. [Two popular candidates are
**rejected**](#parked-and-rejected-this-round): the pride-lede record and a standalone
Motion Isn't Progress record, because Bryan's own `^intro-v1` task ("Intro v1 (**write
last**): pride paragraph + stats caveat + …", blocked on `v1-draft`) already owns both
sentences, so a zettel would duplicate an owned home.

## Ranked recommended new records

Format: **Title** (`stem`) · section · status. Claims are drafting prompts in Bryan's
register, to be rewritten in his voice. Capture 1–8 before the Wave 1 review; decide
9–12 at capture time; 13–15 default to `⏭️ Later`.

### Capture before the Wave 1 review

1. **The Machine Is the Bottleneck** (`the_machine_is_the_bottleneck`) · `tools` ·
   seed. *Once ten agents share one workstation, the scarce resource isn't tokens or my
   attention — it's the machine, so SASE schedules agents and their test runs the way a
   cluster schedules batch jobs.* Fills the only empty section's "Compute" half, the one
   the Dec 3 renames settled on. Evidence: runner slots (`max_running_agents` 10,
   `cap 5/8` header, `%queue(priority/weight/capacity)`, parked entries, no-ETA
   disclaimer); the `two-speed-verification` measurement (200–400 full-suite runs/day
   against ~46,000 worker-minutes, ~61 worker-minutes each); `hold-pull-fail-open`;
   and the October apollo OOM wipe-out (one unscoped query grew ~25 GiB in <50 s on a
   31 GiB swapless host and the kernel's one kill took down every TUI-scoped agent;
   fixed by per-agent scopes + FIFO tool admission on Nov 21; apollo OOMed again
   Dec 2). Hook in Bryan's voice: "My laptop has a job scheduler now." One paragraph,
   one anecdote; runner-slot depth belongs to a later post.
2. **Every Command Is a Record** (`every_command_is_a_record`) · `tools` · seed. *Agents
   run tests constantly, so test runs should be data, not scrollback: every expensive
   command is a ToolRun with owner, fingerprints, and retained output, and triage labels
   failures NEW/KNOWN/FLAKY/UNKNOWN without ever changing an exit code.* Four of five
   researchers ranked it top-3; it answers the reader's trust question ("when an agent
   says a check passed, show me what ran"), distinguishes SASE Tools from MCP, and
   carries the measured waste that motivated it (37.2 h repeated verification;
   16.24 h re-discovering one known-red failure). KNOWN requires an independent
   witness; receipts prove, they never skip. Honesty flag: Bryan didn't highlight this
   claim in November — if assembly wants a single `tools` record, fold this into #1 as
   its mechanism rather than deleting the key.
3. **A Prototype Gone Wild** (`prototype_gone_wild`) · `not_ready` · seed. *SASE is a
   prototype gone wild with about one user, so expect sharp edges.* **Recovered
   approved capture** — highlighted with its full claim on Nov 25, never created, and
   the lede already publishes the sentence. Fold in: the isolation boundary ("a
   workspace per agent isolates working trees, not security domains — the recipe guard
   is a guardrail against habit, not a security boundary"), the fit sentence (for
   developers who already run coding-agent CLIs and want an opinionated way to
   supervise them), and fresh measured bullets: 449 open task beads vs 1,099 closed,
   23 feature flags past sunset, no security audit yet, Agents tab buggiest, POSIX
   only, seven inherited CLI vendors. Draft alongside (or after) the pre-blog security
   audit; if the audit hasn't happened by then, say so in the record.
4. **Turn, Session, Clan, Tribe** (`turn_session_clan_tribe`) · `turn` · seed. *The
   term "sub-agent" doesn't cut it for agents that other agents run: a turn is one
   provider run, a session a sequential chain, a clan a parallel container, a hood a
   shared name prefix, a tribe a label across them.* **Recovered approved capture** —
   highlighted Nov 25, never created; `subagents_are_not_enough` owns a different
   sentence (needs, not vocabulary), and the section is named after a hierarchy no
   record defines. Evidence: the 2026-08-01 note verbatim; glossary
   clan/tribe/hood/clan-wave; "An agent clan is a container, never an agent."
5. **Plans That Outlive the Chat** (`plans_outlive_the_chat`) · `plan` · seed. *A SASE
   plan is a schema-validated tale (one agent) or epic (a graph of phased agents) that
   outlives the chat that wrote it, carrying typed reviewer decisions to every
   implementing agent.* All five reports flagged the Artifacts section's namesake gap:
   five records about links, reads, beads, and storage, none about plans. cld's
   vocabulary evidence (tales/epics/**legends**/**myths** recurs in four notes since
   August; "No goal milestones. Use legends"; `recursive_sase_improvement` already
   claims the first myth) belongs inside — mark legends and myths explicitly future.
   Evidence: `plan-format.md` (`tier: tale|epic`, `decisions:` frontmatter), gate kinds
   `plan`/`epic_plan`, the Hassan annotation "Tale/epic plan frontmatter is missing
   'why'?", 1,166 plans recorded / 1,036 closed. Put "gates grow into plans then
   epics" here **or** restore it to `plan_mode_is_a_gate` — not both.
6. **Every Commit Names Its Agent** (`every_commit_names_its_agent`) · `project` ·
   seed. *Since October, over 99% of SASE's commits were landed by SASE agents, and
   every one names the agent session and model that wrote it.*
   [Lead-verified](#lead-verification) exactly: 671/671 since Nov 1; Muse 372 · Codex
   368 · Grok 283 · Claude 93 · agy 1 since the model trailer appeared. The most
   citable proof stat in the post; it ties together `host_owned_completion`,
   `agent_archive`, `multi_provider_swarms`, and the Nadella record, and the
   Claude-lands-fewest detail defuses the "Claude Code wrapper" reading. Say "landed,"
   re-run on publish day.
7. **Supervise Goals, Not Agents** (`supervise_goals_not_agents`) · `how_i_use_sase`
   (or `future`) · seed. *Steve Yegge says to stop and read every finished agent's
   response; with dozens of agents that doesn't scale — I should be checking on goals,
   not individual agents.* Bryan's own Gas Town annotation, and the consolidated
   attention cluster: fold in cdx's "which decision needs me next" operator framing and
   gem's Nov 25/Dec 1 notes ("stranded agents and questions should escalate to
   `@xlarge` before a human"). Evidence: `goal-ledger` and `goals-host-binds` (the
   ledger is shipped and Rust-owned; binding/claims/attention UX are still future —
   section the claim by how true it is today).
8. **Guardrails, Not Permission Prompts** (`guardrails_not_permission_prompts`) ·
   `gate` · seed. *My agents run with permission prompts off, so SASE puts the human
   back in at the few choke points that matter — root, reinstalling SASE itself,
   trusting a repo's config commands — and each one is a gate.* `research_swarms`
   itself lists `--dangerously-skip-permissions` as step 1, so the post raises the
   safety question; nothing answers it, and it's the first question every HN thread
   asks. Evidence: `/sase_sudo` (exact argv, SHA-256 snapshots of every executable,
   PAM in a real terminal, `SUDOED`/`DENIED`); `global-install-is-human-only` ("my
   agents have to ask permission to reinstall themselves"); the digest-pinned
   `sase config trust` CLI (Nov 12). State plainly that these are judgment choke
   points, not a sandbox (that caveat lives in #3). Most HN-sensitive record — draft
   with or after the security audit.

### Decide at capture time

9. **Mechanism Follows Corpus** (`mechanism_follows_corpus`) · `memory` · seed. *I
   built memory retrieval three times before anything needed it and deleted all
   three; SASE now ships no retrieval mechanism until a real corpus demands one.*
   Three researchers independently re-upped it; the dated receipts are verified
   (built 04-12 → deleted 05-31; built 05-23 → deleted 06-15; `keywords:` removed
   07-13) and the episode-recall deletion alone removed a CLI family, a wire layer, a
   modal, a doctor check, and a docs page. The strongest learning-in-public record
   after #3. Honest flag: Bryan read this proposal in November and didn't mark it —
   if that was a real pass, append the dated ledger to `memory`'s notes instead.
10. **Different Types of Tokens** (`different_types_of_tokens`) · `how_i_use_sase` ·
    seed. *I spend different types of tokens on purpose: frontier tokens on plans,
    cheaper ones on code, the cheapest on cleanup routines — size aliases pick the
    pool, the effort ladder drops a rung on each reappearance, and usage windows
    decide who gets which job.* Bryan asked for this twice ("Explain how you use the
    'different types of tokens'!") and wrote his own gloss on the outline ("cleanup
    (routines) · plan/code · size model aliases?"). Distinct from
    `usage_limits_and_api_costs` (displaying limits) and `model_alias_pools`
    (specifying pools); this is the operator's spending practice. Real anecdote:
    "Stashed research prompt on apollo (7m until Gemini 5h window resets)" (Dec 1).
11. **One Ordinary Change, End to End** (`one_ordinary_task`) · `how_i_use_sase` ·
    seed **only if a real task gets timed**. *The clearest way to explain SASE is to
    follow one modest real change from request to a result I inspected and accepted —
    human minutes and elapsed time recorded, missing measurements labeled.* cdx's
    flagship, endorsed by mus/grk/gem as the alternative to any speedup claim (METR's
    2025 study measured a 19% slowdown; its 2026 follow-up says concurrent-agent
    timing is unreliable; neither measures SASE). Include the inconvenient step. If
    Bryan won't pick and time a real task, leave this uncaptured rather than staging
    one.
12. **Waiting Without a Live Model** (`waiting_without_a_live_model`) · `automation` ·
    seed or note. *Waiting is not an agent in a loop: a monitor is a named proc that
    outlives the turn that launched it, keeps the workspace claim, and wakes exactly
    one follow-up when the command settles — nothing burns tokens while it waits.*
    One record max for the monitors/staged-handoffs cluster; gem's prepared-completion
    payoff (a green test monitor lets the host commit with no follow-up LLM turn at
    all) is the best detail. Default alternative: a dated note plus the `%wait`
    screenshot on `agents_are_single_turn`.

[The monitor-completion diagram](#figure-monitor-completion) shows record 12's branch
after the launching turn ends: the monitor wakes one follow-up, or a green test's
prepared completion can let the host commit without one.

<div id="figure-monitor-completion">

```mermaid
---
title: "How does waiting outlive an agent turn?"
config:
  layout: dagre
  flowchart:
    rankSpacing: 32
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart TD
  TURN["`**Launching turn**<br/>Starts the monitor`"]
  MON["`**Monitor outlives turn**<br/>Keeps workspace claim<br/>No model tokens while waiting`"]
  NEXT["`**Exactly one follow-up**<br/>Another model turn`"]
  HOST["`**Host can commit**<br/>No follow-up model turn`"]
  TURN -->|launches| MON
  MON -->|ordinary command settles| NEXT
  MON -.->|prepared completion: green test| HOST
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class TURN,MON focus
  class NEXT,HOST outcome
```

_Monitors outlive their launching turn; prepared completion after a green test can let the host commit without a follow-up model turn._

</div>

### Default to Later

13. **Naming Things** (`naming_things`) · `not_ready` or `what` · seed,
    medium-confidence. *I'm bad at naming things, and I worry that points to a deeper
    problem with the design.* Three proponents; footnote `[1]` (pronunciation "sassy",
    the Gartner Secure-Access collision) is still TODO and the rename ledger keeps
    growing (gai→sase, xprompts→macros, ChangeSpec→Patches, AXE→scheduler,
    Lumberjacks→routines, Chops→jobs, prompt input widget→prompt composer). Not
    highlighted in November — if it stays unminted, the footnote must own
    pronunciation and the Hassan attribution instead.
14. **Big Phases Lie** (`big_phases_lie`) · `not_ready` or `how_i_use_sase` · seed or
    later. *My agents are reliable on small work and overconfident on big work: every
    phase my planners sized large needed a rescue after claiming it was done.* cld's
    unique find with a scorecard: in the overnight epic-chain audit, all 3 large
    phases needed rescue, all 14 small/medium landed cleanly; the sase chain closed 0
    of 5 target beads in 22 h while bob-cli closed 15 of 20 — an honest "SASE works
    better on simpler codebases than on itself" lesson that pairs with
    `sase_is_too_complex`.
15. **Fighting Slop Mechanically** (`fighting_slop_mechanically`) · `not_ready` ·
    **later**. *Confession is not a policy: sunset feature-flag beads with triage
    gates, `toobig_split`/Symvision, and the `sase footprint` usage census are how I
    fight the slop categories I just named.* gem ranks it Tier 1 but mus/grk/cld all
    say later-or-note, and `sase_pre_blog#^verify-footprint` is still open — capture
    the sentence as `later`, verify footprint before it ever brags. First move either
    way: paste the four slop categories as notes on `ai_slop`.

### Parked and rejected this round

**Parked / rejected this round:** `just_my_pride` and `motion_isnt_progress`
(owned by `^intro-v1`; see [Lead verification #3](#lead-verification));
`isolation_is_not_a_sandbox` and `who_should_try_this_prototype` (folded into #3);
attention-queue and escalate-before-waking-human (folded into #7);
`adapters_normalize_harnesses` (strong war story, Tier B — note the Muse invisible-keep-alive
example on `sase_is_a_meta_harness` and promote only if the Agent CLIs wave feels thin);
Rust core / away-from-keyboard loop / SASE-isn't-just-for-code / hoods-not-chats /
prompt history & stash / bundles-rendered-verified / preserved-disagreement /
when-one-agent-is-enough / failed-run-recovery (all better as notes, later posts, or
cdx-style depth inside the records above); demos (key deleted — attach regenerated
clips to the records they prove, never a revived section).

## Notes instead of records

Consensus appends to existing records, consolidated from all five reports; do these in
the same sitting as capture:

- **`the_prompt_composer`:** recover the still-lost Vim-mode joke (zero hits across all
  51 files; its conversion task was closed 2026-11-21) and the Dec 2026 `g<`
  placeholder-fill panel.
- **`layers_of_prompt_management`:** claim still says "prompt input widget" — renamed
  to prompt composer 2026-11-25; add the three stash screenshots
  (`img/20260802_1449*.png`), the other lost conversion.
- **`model_alias_pools`:** add the `size-alias-effort-ladder` decision (xhigh on first
  appearance, one rung lower per reappearance, multi-provider pools) unless
  [#10](#decide-at-capture-time) absorbs it.
- **`ai_slop`:** paste the four slop categories (backward compatibility, unused
  features, duplicated logic, prompt debt); keep "a failure I had" separate from "all
  agent code is slop."
- **`multi_provider_swarms`:** replace "even labs don't have this" with the observable
  claim about Bryan's workflow; provider diversity is a hypothesis about useful
  disagreement, not a guarantee (cdx). The #6 trailer split is this record's evidence.
- **`goals`:** update for shipped reality — the Rust goal ledger exists
  (`goal-ledger`); binding/claims/legends stay future. Don't let the record claim less
  than what shipped or more than what did.
- **`microsoft_ceo_thinks_model_agnostic_architecture_is_good`:** re-section from
  `turn` to `the_agent_cli` (or `what`), and rewrite the claim from an instruction
  into a sentence before it drafts.
- **`memory`:** add the dated deletion ledger (if #9 isn't minted) and
  `corpus-before-mechanism` as the lesson; add the guarded-recipes ~90% plateau as
  evidence that instructions alone cap out.
- **`plan_mode_is_a_gate`:** restore "and gates grow into plans then epics" unless
  [#5](#capture-before-the-wave-1-review) takes the sentence.
- **`agent_control_flow`:** home for the loop-engineering / graph-engineering mention
  and the `%wait` screenshot (if [#12](#decide-at-capture-time) isn't minted).
- **`evals`:** add the measurement question (does SASE reduce human effort per
  accepted outcome?) and the vibe-evals screenshot; keep elapsed time separate from
  active human minutes.
- **`out_of_tokens`:** the legacy sign-off "No weasels; just work" and a Getting
  Started link (never an install walkthrough).
- **`everything_is_a_plugin`:** 13 entry-point groups, GitHub `topic:sase--plugin` as
  the zero-infra registry, `plugin-commands` decision.
- **`sase_is_a_meta_harness`:** skim *Beyond the Agent Harness* (queued, 0 annotations)
  and the Omnigent post before drafting; full provider list is seven
  (agy/claude/codex/grok/muse/opencode/qwen) vs the spine's "and three others."
- **`memory_and_docs_are_the_same`:** the docs-replace-instruction-files clause cites
  Gao & Chen (arXiv:2608.20195), queued with zero highlights, scheduled 2027-01-02 —
  do not ship that clause until the paper is actually read.

## Hygiene to fix alongside capture

1. **Wire the drafts plan:** add draft-or-cut tasks for the 22 post-Nov-23 seeds and
   any new captures to later waves (not Wave 1), and create a tools wave — otherwise
   the only empty section stays empty by process default.
2. **Reconcile the spine:** `sase_blog_contents.md` still has the October headings (no
   Tools/Plugins/How-I-use; a Demos heading the album deleted), stale stats ("~17K
   commits, ~2.9M lines" — HEAD is 17,340 commits and ~3.4M tracked Python lines in
   sase alone, Rust in `sase-core` uncounted), and the 5-vs-7 CLI mismatch. After each
   capture add `→ [[sase_blog_zettel/<stem>|Title]]` under the matching heading.
3. **`swes_build_the_software_factory`** is sectioned `intro`, but the task that
   created it says the idea belongs in the **conclusion** — re-section or note the
   callback.
4. **Regenerate the annotation snapshot** (`ref/notes/sase_blog_zettel_261203`,
   blocked on `bob#^fix-ref-album-notes`) after capturing, so the next annotation pass
   sees the new records.
5. **Status-values check:** `sase_blog#^add-inbox-status` completed Nov 29 but the live
   album has no `inbox` status value — either reverted or closed without the schema
   change; check before any workflow relies on it.
6. **Demo staleness:** tapes last generated 2026-09-15 with pre-rename names;
   regenerating is a ✅ Ready gate for any record that cites a GIF.
7. **Publish-day stats discipline:** re-derive commit counts, line counts
   (sase + sase-core separately), trailer splits, and bead counts; confirm the Latent
   Space attribution (Akshay Nathan, 2026-07-28) before crediting; label METR citations
   with their dates.

## Reading before drafting

Consolidated from the sub-reports' library checks (grk: 4 of 7 candidates in library;
cdx: 1 of 6; cld: 1 of 4; none finished): the only *required* reads are **Hua,
*Beyond the Agent Harness*** and the Omnigent post before drafting
`sase_is_a_meta_harness`, and **Gao & Chen** before `memory_and_docs_are_the_same`
ships its docs clause. Optional context: Böckeler's harness-engineering article
(guidance-vs-feedback vocabulary for #2/#8), Anthropic's multi-agent research-system
post and CooperBench (decomposition costs, for `research_swarms` notes), and the
already-queued harness-design-long-running-apps piece. Propose
`bob ref create https://addyosmani.com/blog/loop-engineering/` and
`https://arxiv.org/abs/2608.21156` only if the loop/graph-engineering mention survives
drafting. Library check: 1 of 1 candidates already in your library (0 finished).

## Evidence behind the ranking

### What changed since the November 25 report

- **29 → 51 records** (+22 between Nov 28 and Dec 3); 11 of November's 18 Tier A ideas
  are now records, several renamed. All 51 are still `🌱 Seed`; only
  `skills_should_be_procedural_memories` has draft prose.
- **18 → 16 sections.** `fleet` and `demos` were deliberately deleted (vault commits
  `7737a2138`, `deb3805d1`); `remote_machines` carries the fleet claim under `future`.
  Do not revive either key.
- **`tools` was renamed repeatedly on Dec 3** (three `choice.set section/tools` album
  commits; cld reconstructs the sequence as Tools → Tools + Machines → Tools + Capacity
  → **Tools + Compute**) and left empty. The rename trail is the clearest statement of
  intent for the one remaining gap.
- **The drafts plan is stale:** `sase_blog_drafts.md` tracks only ~28 of 51 records
  across Waves 1–7; the 22 new seeds (every gate, turn-invariant, meta-harness, and
  close record) have no draft-or-cut task, and no tools wave exists.
- **New external context:** Lei Hua, *Beyond the Agent Harness* (arXiv:2611.06946) is
  queued in the library and already noted on `sase_is_a_meta_harness`.

### Lead verification

What I checked myself this round, beyond re-reading the album (51 seeds confirmed, tools
empty confirmed):

1. **The November report's annotations** (`bob ref show ref/chat/sase_blog_zettel_album_additions.md`,
   snapshot 2026-12-03, 27 highlights + 1 comment; reading still `started`). The
   highlights cover November Tier A #1–#9, #11–#14, #16, plus Tier B's Optimal
   Experience and the outage screenshot. Cross-referencing against what was captured:

   | November candidate | Highlighted? | Captured? | Verdict |
   | --- | --- | --- | --- |
   | #7 A Prototype Gone Wild (title **and** full claim) | ✅ | ❌ | **Approved capture, lost — recover it** |
   | #4 "Sub-agent" Doesn't Cut It | ✅ | ❌ (`subagents_are_not_enough` is a different claim) | **Approved capture, lost — recover it** |
   | #14 The Demos Are the Proof | ✅ | ❌, then `demos` key deleted Dec 3 | Deliberate later reversal; keep demos as proof attached to records |
   | #13 One Fleet (comment: "future") | ✅ | ✅ as `remote_machines` under `future` | Done, annotation honored |
   | #10 Every Command Is a Record | ❌ | ❌ | Read and passed over — but the kept-and-renamed `tools` chip signals the section still wants something |
   | #15 Motion Isn't Progress, #17 Naming Things, #18 Mechanism Follows Corpus | ❌ | ❌ | Read and not marked; weaker standing than their December proponents assumed |

   This settles the swarm's biggest factual disagreement: gem's "respect your Dec 3
   curation — you deliberately skipped `prototype_gone_wild`" is **wrong** for
   prototype_gone_wild (it was highlighted with its full claim) and only arguably right
   for naming/motion; cld/grk's "still open" reading was closer, and cld's
   "one annotation on the Fleet item" undercounted the highlights.
2. **Commit provenance (cld's signature stat), re-measured at HEAD `a083c109c0`:**
   since 2026-11-01, **671 of 671** sase commits carry `SASE_AGENT=` (cld reported
   668/671 — the claim only gets stronger), and the `SASE_MODEL=` split since
   2026-10-17 is exactly **Muse 372 · Codex 368 · Grok 283 · Claude 93 · agy 1**.
   Claude lands the fewest — a clean rebuttal to "SASE is just a Claude Code wrapper."
   Re-derive on publish day; say "landed," not "designed."
3. **The pride lede and its owner.** `sase_blog_contents.md` opens with the pride
   paragraph and the "prototype gone wild" sentence verbatim, and
   `sase_blog.md ^intro-v1` reads: *"Intro v1 (write last): pride paragraph + stats
   caveat + promise sentence + Getting Started link; decide 'why' vs 'that' I left
   Google; full provider list"*, blocked on `v1-draft`. The pride paragraph (cld's
   `just_my_pride`) and the stats caveat (grk/mus's `motion_isnt_progress` as an intro
   record) are therefore **already owned by a write-last task**, not homeless. Minting
   zettels for them would violate the album's own test 3 (no other owner).
4. **Decision-record numbers cited by the swarm** (one audited batch read):
   `guarded-recipes` — "instruction-led adoption plateaued near 90% wrapped, and the
   remaining gap is structural"; the guard is "a guardrail against habit, not a
   security boundary." `corpus-before-mechanism` — keyword memory 2026-04-12 →
   2026-05-31 (`e8c2f14bb`), episode recall 2026-05-23 → 2026-06-15 (`37973b8b3`),
   `keywords:` metadata removed 2026-07-13 (`21e1640ee`). `record-before-admit` — on
   apollo over 14 days, 37.2 h of repeated verification commands and 16.24 h of
   `check-full` re-discovering one month-old known-red failure; admission-first epic
   `sase-zm` closed with 14 phases, zero landed. All quoted correctly by gem/grk/cld.
5. **Wave structure:** 7 wave-review tasks exist, each dictating `## Draft` prose for
   3–5 of the *original* records; none covers the 22 new seeds. "Capture before Wave 1,
   then add draft-or-cut tasks on a later wave" is procedurally right (grk, gem).

### Conflicts resolved

1. **One `tools` record or two?** Two (mus, gem) beats one-with-fold (cld, grk, cdx) —
   the section title has two halves, both have distinct claims and distinct evidence,
   and the thinnest sections elsewhere hold 1–2 records comfortably. The compute claim
   leads: Bryan declined to highlight plain ToolRuns in November, then renamed the
   section toward "Compute." If only one record survives assembly, it's the machine
   record, with ToolRuns folded in as its mechanism.
2. **`prototype_gone_wild` vs `isolation_is_not_a_sandbox`.** Capture
   `prototype_gone_wild` (it was approved); make gem's isolation-≠-sandbox distinction
   its sharpest bullet rather than a sibling record, alongside cdx's positive-fit
   sentence. One honesty record, not three.
3. **Pride record and Motion record: rejected** per
   [lead verification #3](#lead-verification). Motion's one surviving piece — *only
   publish the commit stats if you can explain the 80% pace drop (May 3,428 → Nov
   643)* — goes in the `^intro-v1` task notes or the assembly bench, not a zettel.
4. **The attention cluster** (cdx's "I Need an Attention Queue," cld's "Supervise
   Goals, Not Agents," gem's "Escalate to `@xlarge` Before Waking a Human") is one
   claim: human attention is the scarce resource and goals are the unit it should be
   spent on. Capture cld's version — it's Bryan's own Gas Town annotation ("This feels
   wrong! You need to check on goals, not individual agents!") — and keep the other two
   as notes inside it.
5. **Monitors/waiting:** mus wants an `automation` record, gem a `turn` record with
   staged handoffs, grk and cdx prefer a note on `agents_are_single_turn`. Middle
   ground: one optional record max, and only if a wave review feels the hole; the
   `%wait` screenshot plus a dated note on `agents_are_single_turn` is the default.
6. **Naming Things:** three proponents (grk #2, cld #11, mus #7) vs gem against and a
   non-highlight in November. Keep it ranked, but mid-list and explicitly
   medium-confidence: footnote `[1]` is still TODO and the rename ledger keeps growing,
   so *something* must own pronunciation/attribution — if not a record, then the
   footnote itself.
7. **Mechanism Follows Corpus:** not highlighted in November, but three researchers
   independently re-upped it and the dated deletion receipts are verified and
   memorable. Ranked, with the honest flag that Bryan passed on it once already.

## About this report

**Research query, as the lead stated it:** Help find / think of records that should be
added to the `~/bob/sase_blog_zettel.md` Obsidian album note, in preparation for the blog
post that introduces SASE to the world. Prior related research: the 2026-11-25
consolidation
`research:202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions.md`.

**Date:** 2026-12-04 · **Lead:** consolidation of five independent swarm reports
(`__cdx`, `__cld`, `__grk`, `__mus`, `__gem`, in this directory) plus the lead's own
verification pass against the album, the vault, Bryan's annotations, project memory,
and sase HEAD (`a083c109c0`).

### Where the five reports stand

| Report | Angle | Distinct contribution |
| --- | --- | --- |
| `__cdx` | Evidence standards; first-reader journey | Checks-are-evidence framing; attention-queue claim; preserved-disagreement and when-one-agent-is-enough records; external sourcing discipline (METR, CooperBench, Anthropic) with explicit limits |
| `__cld` | Vault archaeology + git provenance | The commit-trailer stat (verified above); the Tools rename history; the overnight epic audit ("Big Phases Lie"); the pride-lede gap; Gas Town "check on goals" annotation |
| `__grk` | Album governance; strictest filter | The capture rule restated; two lost annotation conversions (Vim joke, stash screenshots); hierarchy-record evidence; claim-rewrite table; library check (4 of 7 in library) |
| `__mus` | Docs-grounded section audit | Two-record `tools` split; monitors/prompt-history/instruction-bundle candidates with exact doc anchors; "do not restore deleted keys" governance |
| `__gem` | Deepest HEAD/decisions dive | Adapter-normalization war stories; sudo gate mechanics; footprint/sunset-flag machinery; Rust-core and away-from-keyboard candidates; **but** its "deliberately skipped" premise is partly falsified above |
