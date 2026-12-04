# Remaining records for the SASE Blog Zettel album (after the 51-seed capture)

> **Research query:** Which records should still be added to `~/bob/sase_blog_zettel.md`
> before drafting the blog post that introduces SASE to the world? Help find or think of
> candidates, and end with a ranked list of recommended new records.

**Date:** 2026-12-04 · **Researcher:** grk · Independent pass against the live album,
the vault hub notes, SASE HEAD, and the 2026-11-25 consolidated album-additions report
(`research:202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions.md`).

## Bottom line

The November 25 swarm was looking at **29 seeds and 8 empty section chips**. That work
landed. The album now holds **51 🌱 Seed zettels across 16 required `section` values**.
Only **`tools` (🛠️ Tools + Compute) is empty**. `fleet` and `demos` were deleted from
the schema; remote machines absorbed the fleet claim; the Demos heading still sits on
the article spine with no album home.

The bottleneck is still **words in `## Draft`, not storage**. Only
`skills_should_be_procedural_memories` has draft prose. Adding another 18 seeds would
repeat the November mistake: filling chips instead of giving Wave 1 something to
dictate. Capture the **eight ranked records below** whose sentences are already in your
voice, whose headings currently have no owner, and whose evidence already exists. Park
everything else as dated `## Notes` or `⏭️ Later`.

The one empty chip that earns a seed is Tools, and the claim is already written in
project memory: expensive commands are ToolRuns, and triage labels failures without
changing an exit code.

## What changed since the November 25 additions report

I treated that consolidation as shared prior research and re-checked the live album
rather than assuming its Tier A list was still open.

**Captured since then (do not recapture):** Plan Mode Is a Gate; A Gate Never Blocks an
Agent; Agents Are Single-Turn; Subagents Are Not Enough; SASE Is a Meta-Harness; Out of
Tokens; Research Swarms; Jobs are Deterministic; Everything is a Plugin; One Workspace
Per Agent; Remote Machines; Mayor vs Cockpit; Inspired by the SASE Paper; SWEs Build the
Software Factory; Glossary and Decisions Memory Webs; Auto-Retry Agent Failure;
Optimal Experience, Not Optimal Performance; Host-owned Completion; Beads and Birds;
Recursive SASE Improvement; Agent Archive; Agents Launch Agents; Delete Stuff; and the
rest of the jump from 29 → 51.

**Schema change to respect:** `fleet` and `demos` keys are gone. Do not revive them to
make a coverage chip honest. `remote_machines` already carries the fleet sentence.
Demos belong as proof attached to other records, plus a regenerate-before-Ready warning.

**New external context since that swarm:** Lei Hua, *Beyond the Agent Harness*
(arXiv:2611.06946, 2026-11-03) is now in the library as a Next read on `sase_blog`
(`sase_blog#^ref-beyond-the-agent-harness`). `sase_is_a_meta_harness` already notes to
cite it. That is a note, not a new zettel.

**HEAD facts at this checkout (re-derive on publish day):**

- `git rev-list --count HEAD` = **17,340** (the November report had 17,235; the spine
  still says "~17K" / "~2.9 million lines").
- Supported provider CLIs in `docs/reference/config/llm-provider-behavior.md`:
  **claude, codex, qwen, opencode, agy, muse, grok** — seven, which matches the spine's
  "Claude, Codex, Muse, Grok, and three others."
- Gate-kind table in `docs/reference/automation/notification-gates.md`: **12 kinds**
  (`plan`, `epic_plan`, `task_triage`, `bead_snooze`, `flag_triage`,
  `bead_stale_cleanup`, `plugins_required`, `question`, `launch`, `hitl`, `sudo`,
  `custom`).
- VHS tapes last generated **2026-09-15**; filenames still say `sase_ace_prompt_input`
  and `sase_ace_prompt_history_stash`.

## The capture rule (still the right test)

The album's own 2026-11-12 unit rule and 2026-11-15 targeting rule still hold, and they
are stricter now that 51 seeds exist.

A missing idea becomes a **new** zettel only when all three are true:

1. It is already a one-sentence claim, ideally in your words. Otherwise it stays in
   `sase_blog.md` Requirements.
2. This introduction will actually use it. Otherwise park `later` or delete the section
   key.
3. No existing record owns that sentence. Otherwise append a dated `## Notes` bullet.

Do not mint one filler record per empty chip. Do not mint a second record for a
sentence that belongs as the second half of an existing claim.

![When should a missing idea become a new zettel?](sase_blog_zettel_capture_rule__grk.png)

**Figure 1.** Three questions decide the fate of a leftover idea. A missing idea becomes
a new seed only when it is already a one-sentence claim, this post will use it, and no
existing record owns that sentence. Rendered size 797×784 px; PDF fit 81.9%.

```mermaid
---
title: "When should a missing idea become a new zettel?"
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Already a one-sentence claim?**`"}}
  Q2{{"`**Will this post use it?**`"}}
  Q3{{"`**No record owns that sentence?**`"}}
  LEAVE["`**Keep in Requirements**<br/>sase_blog.md`"]
  LATER["`**Park later**<br/>or drop the section key`"]
  NOTE["`**Dated Notes**<br/>on the existing record`"]
  NEW["`**New seed zettel**<br/>title plus one claim`"]
  Q1 -->|No| LEAVE
  Q1 -->|Yes| Q2
  Q2 -->|No| LATER
  Q2 -->|Yes| Q3
  Q3 -->|No| NOTE
  Q3 -->|Yes| NEW
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2,Q3 decision
  class LEAVE,LATER,NOTE muted
  class NEW outcome
```

## Coverage: chips vs heading promises

| Section | Seeds | Heading promise that still has no owner |
| --- | ---: | --- |
| Intro | 3 | Stats caveat / "motion isn't progress" (spine footnote `[b]`) |
| What is SASE? | 6 | Covered (meta-harness, mayor vs cockpit, recursive purpose) |
| Macros | 4 | Covered as claims; stash screenshots and loop/graph are notes |
| Agent CLIs | 3 | Covered; outage screenshot already sits on auto-retry |
| Memory | 3 | The *deletion* story (mechanism follows corpus) is only a joke-note on `memory` |
| Turn < Session < Clan < Tribe | 6 | Hierarchy definition. `subagents_are_not_enough` is a different sentence |
| Gates | 2 | Covered as *what a gate is* and *what it does not do*. Second half of the 2026-11-12 paste ("gates grow into plans then epics") was dropped from `plan_mode_is_a_gate` |
| Artifacts | 5 | Contents §1.6 "What is a plan?" — the section never names tales/epics |
| VCS | 3 | Covered |
| **Tools + Compute** | **0** | **Empty required chip. ToolRuns is the distinctive fill.** |
| Services | 1 | Covered (jobs/scheduler). Monitors are a note on single-turn unless drafting wants a second seed |
| Plugins | 1 | Covered |
| How I use SASE | 1 | Research swarms is the *peak*. The ordinary-task path and "different types of tokens" are still homeless |
| Why NOT ready | 2 | `ai_slop` and `sase_is_too_complex` diagnose costs. The lede's "prototype gone wild" sentence has no record |
| Future Work | 9 | Over-served. Prefer cutting at draft time over adding more |
| Conclusion | 2 | Covered (`out_of_tokens`, `optimal_experience`) |

The article spine (`sase_blog_contents.md`) still has TODO under every body heading. The
album now *can* feed most of those headings. The remaining spine holes that still lack
an album sentence are **§1.4 sessions/clans/tribes**, **§1.6 plan**, **§2 The Demos**,
the **limitations first line**, footnote **`[1]` naming**, and footnote **`[b]` stats**.
Footnote `[2]` Omnigent is already a note on `sase_is_a_meta_harness`.

## Independent finds the November list could not see

These are the reasons this pass is not a rerun of the 18-item Tier A.

1. **Two annotation conversions marked done never landed as records.**
   `sase_blog_annotations#^zettel-vim-mode-joke` and
   `#^zettel-stashed-prompts` completed 2026-11-21. `rg -i 'vim mode'` over
   `~/bob/sase_blog_zettel/` is empty. The three stash screenshots still exist
   (`img/20260802_144938.png`, `144945`, `144951`) and are mentioned only as a
   one-line note on `layers_of_prompt_management` ("the prompt stash is one level
   above the prompt input widget") with no images. Recover them as **notes**, not
   new records: the Vim joke is a joke, and stash is a layer the macros section
   already claims.

2. **`subagents_are_not_enough` (created 2026-12-03) does not define the hierarchy
   the section is named after.** Its claim is "Agent workflows have coordination and
   visualization needs that traditional subagents can not fulfill." Your 2026-08-01
   sentence is still unused: *"The term “sub-agent" doesn’t cut it when referring to
   agents that other agents run."* Glossary `agent-clan`, `agent-tribe`, `agent-hood`,
   and `clan-wave` plus `docs/reference/agents/agent-clans.md` ("An agent clan is a
   container, never an agent") are the evidence. That is a new record, not a note.

3. **`plan_mode_is_a_gate` dropped the generalization the October outline existed
   for.** Current claim stops at "a durable, command-backed gate." The 2026-11-12
   paste-ready capture was "Plan mode is one instance of a deeper primitive, the
   gate, and gates grow into plans then epics." Strengthen the existing claim (test
   3: same primitive). Do not mint a sibling zettel.

4. **Goals are implemented and still filed under Future.** `decisions:goal-ledger`
   is an accepted record: goals are a Rust-owned domain with identity `goal:<id>`.
   The future-work claim ("should be much more general-purpose") is now half-true.
   Re-section or rewrite at draft time; not a new record.

5. **`sase_blog_drafts` only knows the original 29 records.** The 22 seeds added
   after 2026-11-23 have no draft-or-cut tasks. Wave 1 still blocks on four of the
   oldest cards. If you capture the eight below, add them to a later wave rather
   than expanding Wave 1.

6. **The lede already uses a sentence the album does not own.**
   `sase_blog_contents.md` line 10: "at ~17K commits, ~2.9 million lines … and ~1
   user, sase is also an excellent example of a prototype gone wild." That sentence
   has been in the hub notes since 2026-06-07 ("Create list of limitations!").
   `ai_slop` and `sase_is_too_complex` do not say it.

## Ranked records to consider adding

Format: **Title** (`stem`) · section · suggested status. Claims are drafting prompts in
your register; rewrite them in your voice at capture. All start as `status: seed`
unless marked `later`.

### Tier A — capture before Wave 1 dictation

These eight pass the three-part test. They fill the empty tools chip, the two contents
headings that still have no owner, the lede sentence with no zettel, and the leftover
quotes you have been carrying since August.

1. **A Prototype Gone Wild** (`prototype_gone_wild`) · `not_ready`
   **Claim:** SASE is a prototype gone wild with about one user, so expect sharp edges:
   alpha, POSIX-only, a moving vocabulary, broken hijack and remote machines, no
   security audit yet, stale demos, and an Agents tab that is still the buggiest part
   of the TUI.
   **Why #1:** The spine already publishes this sentence. You asked for a limitations
   list on 2026-06-07, 2026-06-18 (Agents tab), and in the October outline. `ai_slop`
   and `sase_is_too_complex` name costs inside the codebase; this names fitness for
   a stranger. Fold in who it *is* for: developers who already run coding-agent CLIs
   and want an opinionated way to supervise them. Fold in the pre-blog security-audit
   task and "Fix remote machines!" as honesty, not a punchline.
   **Evidence:** spine lede; `sase_pre_blog` security-audit task; `delete_stuff`
   already owns hijack-as-something-to-remove, so mention hijack here as a sharp
   edge and keep `delete_stuff` as the future-work sentence.

2. **Naming Things** (`naming_things`) · `not_ready` (or `what`, if you want it
   earlier)
   **Claim:** I'm bad at naming things, and I worry that points to a deeper problem
   with the design.
   **Why:** Your own quote in `sase_blog.md`. Spine footnote `[1]` is still "TODO:
   pronunciation, acronym, and the Secure Access Something project that conflicts
   with the sase name." The rename ledger is the proof: gai → sase, xprompts →
   macros, ChangeSpec → Patches, AXE → scheduler, Lumberjacks → routines, Chops →
   jobs, gate shell → gate turn, prompt input widget → prompt composer, family →
   session. Pronounce it "sassy." Credit Hassan et al. for the name and the
   direction (`inspired_by_the_sase_paper` already exists; this record is the
   *worry*, that one is the *lineage*).
   **Do not** also mint a "No weasels; just work" record. That sign-off is a note
   on `out_of_tokens`.

3. **Every Command Is a Record** (`every_command_is_a_record`) · `tools`
   **Claim:** Agents run tests constantly, so test runs should be data, not
   scrollback: every expensive command is a ToolRun with owner, fingerprints, and
   output, and triage labels failures NEW / KNOWN / FLAKY / UNKNOWN without ever
   changing an exit code.
   **Why:** The only empty required section, and the claim is load-bearing rather
   than a chip-filler. It answers "when an agent says a check passed, show me what
   ran." It is also how SASE Tools differ from MCP tool-calls (glossary `llm-calls`
   vs `tool-run`).
   **Evidence:** `docs/reference/automation/tools.md`; decisions
   `record-before-admit`, `guarded-recipes`,
   `triage-annotates-does-not-change-exit-codes` ("KNOWN needs an independent
   witness"), `receipts-prove-before-they-skip` (receipts prove, they do not skip —
   keep that as a `## Notes` bullet, too deep for the claim). If assembly does not
   use this section, flip the record to `later` rather than deleting the key.

4. **Turn, Session, Clan, Tribe** (`turn_session_clan_tribe`) · `turn`
   **Claim:** The term "sub-agent" does not cut it for agents that other agents
   run: a turn is one provider run, a session is a sequential chain, a clan is a
   parallel container, a hood is a shared name prefix, and a tribe is a label
   across those.
   **Why:** Contents §1.4 is still TODO. The section is named after a hierarchy no
   record defines. Distinct from `subagents_are_not_enough` (coordination and
   visualization) and from `agents_are_single_turn` (the single-turn invariant).
   **Evidence:** your 2026-08-01 note; glossary `sase-turn`, `sase-agent-session`,
   `agent-clan`, `agent-hood`, `agent-tribe`, `clan-wave`;
   `docs/reference/agents/agent-clans.md` ("An agent clan is a container, never an
   agent"). The agents-observability tape is the proof, after it is regenerated.

5. **Plans Outlive the Chat** (`plans_outlive_the_chat`) · `plan`
   **Claim:** A SASE plan is a schema-validated tale or epic that outlives the
   chat that wrote it: tales are work one agent implements, epics split into
   phases, and both pause on the same gate primitive.
   **Why:** Contents §1.6 is "What is a plan? TODO: Include artifacts!" The
   Artifacts section currently has links, audited reads, beads, bead lifecycle,
   and repos-vs-directories — never the thing the heading is named for. Hassan
   highlight "This is a LOT like gates!" plus `img/20260824_141701.png` (an agent
   read four related plans) are the bridge. Put "gates grow into plans then epics"
   here **or** restore it as the second sentence of `plan_mode_is_a_gate`, not
   both.
   **Evidence:** `docs/guides/plan-multi-agent-change.md`;
   `docs/reference/work-units/plan-format.md` (`tier: tale | epic`); gate kinds
   `plan` / `epic_plan`.

6. **Mechanism Follows Corpus** (`mechanism_follows_corpus`) · `memory`
   **Claim:** I built memory retrieval three times before anything needed it and
   deleted all three; SASE now ships no retrieval mechanism until a real corpus
   demands it.
   **Why:** `memory` owns "AGENTS.md files are not enough" plus a joke-note
   ("I've implemented memory every wrong way possible…").
   `glossary_and_decisions_memory_webs` owns the *current* shape. Neither owns the
   dated deletion policy, which is the memorable story and the decision record
   `corpus-before-mechanism`.
   **Evidence:** keyword memory built 2026-04-12, removed 2026-05-31 (`e8c2f14bb`);
   episode recall built 2026-05-23, removed 2026-06-15 (`37973b8b3`); `keywords:`
   metadata removed 2026-07-13 (`21e1640ee`). Constructive half (core vs reference
   notes, per-invocation bundles, on-demand rosters) goes in `## Notes` here or
   stays on the glossary zettel.

7. **Motion Isn't Progress** (`motion_isnt_progress`) · `intro`
   **Claim:** SASE's commit and line counts are a lot of motion, and motion isn't
   progress.
   **Why:** The lede undercuts itself unless this caveat sits next to the stats.
   Spine footnote `[b]` is still "TODO: Update commit/line counts!" `what_came_before`
   is the adoption ladder, not this. Confirm the Latent Space attribution (Akshay
   Nathan, 2026-07-28) before crediting. Re-derive numbers on publish day: **17,340
   commits** at this checkout; do not recycle "~2.9 million lines" without a fresh
   `sase` + `sase-core` count.

8. **Spending Different Types of Tokens** (`different_types_of_tokens`) ·
   `how_i_use_sase`
   **Claim:** I spend different types of tokens on purpose: size aliases pick a
   pool, the effort ladder drops a model's reasoning rung each time it reappears,
   and the TUI shows the usage windows I actually care about.
   **Why:** Explicit leftover in `sase_blog.md` since 2026-08-03 ("Explain how you
   use the different types of tokens!"). Distinct from `usage_limits_and_api_costs`
   (an IDE *must display* limits) and from `model_alias_pools` (a prompt *can
   specify* a pool). This is the operator's practice, which is why it lives in
   How I use SASE rather than Agent CLIs.
   **Evidence:** decision `size-alias-effort-ladder`; usage-window config in
   `docs/reference/config/llm-provider-behavior.md`. Put the effort-ladder
   mechanics as `## Notes` on `model_alias_pools` as well, or only here — not a
   third record.

### Tier B — capture only if a wave review still feels the hole

9. **One Ordinary Task, End to End** (`one_ordinary_task`) · `how_i_use_sase`
   **Claim:** Here is one modest real task from request through gate, diff,
   validation, and my disposition, with human minutes and elapsed time recorded
   and missing measurements labeled.
   **Why:** `research_swarms` is the peak of the progression (and already maps onto
   a SWE-career ladder in its notes). A stranger still cannot see an ordinary
   Tuesday. Do this **instead of any speedup claim**. METR's July 2025 study
   measured a 19% slowdown for early-2025 coding agents and the February 2026
   follow-up says concurrent-agent timing is unreliable; neither measures SASE, so
   a labeled case study beats a causal number.
   **Cost:** You have to pick a real task and time it. If you will not, leave this
   uncaptured.

10. **Monitors Own the Long Tail** (`monitors_own_the_long_tail`) · `tools` or
    `automation`
    **Claim:** Waiting is a host job: a monitor turn runs the long command under a
    detached supervisor, the agent that started it ends, and a follow-up starts
    only when the command settles.
    **Why:** `agents_are_single_turn` implies this and already names "waiting,
    monitoring, planning." Prefer a `## Notes` bullet plus the `%wait` screenshot
    (`~/tmp/screenshots/20260616_115015.png`, still on disk) on that record.
    Promote to its own seed only if the Tools section wants a second paragraph
    after ToolRuns.

11. **Fighting Slop Mechanically** (`fighting_slop_mechanically`) · `not_ready`
    **Claim:** Confession is not a policy: feature-flag beads with FlagTriage
    gates, `toobig_split` / Symvision, and `sase footprint` are how I try to keep
    SASE from accumulating the slop categories I just named.
    **Why:** Upgrades `ai_slop` from inventory to cure. `sase_is_too_complex`
    already names `toobig_split` as "not enough." Verify `sase footprint` against
    the still-open `sase_pre_blog#^verify-footprint` task before drafting this as
    a brag. First move: add the four slop categories (backward compatibility,
    unused features, duplicated logic, prompt debt) as notes on `ai_slop`, then
    decide if the cure deserves its own record.

12. **Reviewed Sudo Without Passwordless Root** (`reviewed_sudo_gates`) · `gate`
    **Claim:** Agents can request privileged commands without ever seeing a
    password: they submit exact argv, I review a sudo gate, and authentication
    happens in a real terminal.
    **Why:** `docs/reference/automation/sudo.md` is a showstopper for systems
    engineers and a concrete gate kind (`sudo`, marked beta). Too deep for the
    introduction unless the Gates section wants a third example after plan-mode
    and never-blocks. Otherwise a `## Notes` bullet on `a_gate_never_blocks_an_agent`
    plus `global-install-is-human-only` ("agents have to ask permission to
    reinstall themselves").

13. **Hoods, Not a Pile of Chats** (`hoods_not_chats`) · `turn` or `project`
    **Claim:** Hoods, the agents sidecar, and artifacts let me manage agent work
    as a project instead of a pile of chats.
    **Why:** This was a guessed claim in the 2026-11-12 wave-2 paste. `one_workspace_per_agent`
    owns isolation; `implemented_before_the_codex_app` owns the Agents-tab layout.
    Only mint this if drafting the Turn section still has no sentence for "project
    vs chat pile."

14. **The Demos Are the Proof** (`the_demos_are_the_proof`) · `later` (no `demos`
    key remains)
    **Claim:** The GIFs are not a product tour; each one is a scripted, re-runnable
    VHS tape proving a generalization the post argues.
    **Why:** Contents still has "2. The Demos / TODO" after the album deleted the
    `demos` key. Do not revive the key to soothe a chip. Capture as `status: later`
    with no section, or attach each tape to the record it proves after regenerating
    against HEAD. Tapes last generated 2026-09-15 and still use pre-rename names.

### Claim rewrites (not new records)

Do these in the same sitting as the Tier A captures. They are cheaper than seeds and
they stop the album from lying.

- **`plan_mode_is_a_gate`:** restore "and gates grow into plans then epics" unless
  record #5 takes that sentence.
- **`layers_of_prompt_management`:** the claim still says "prompt input widget." HEAD
  says prompt composer. Add the stash screenshots here (the layer already named in
  notes).
- **`the_prompt_composer`:** recover the Vim-mode joke and the PIW goal #1/#2 quote
  (LSP vs making any other editor unthinkable). One home, not also in the close.
- **`model_alias_pools`:** effort ladder as notes if record #8 does not absorb it.
- **`ai_slop`:** paste the four categories from `sase_blog.md`; keep "a failure I
  had" separate from "all agent code is slop."
- **`multi_provider_swarms`:** replace "even labs don't have this" with an observable
  claim about *your* workflow. Diversity is a hypothesis about useful disagreement.
- **`microsoft_ceo_thinks_model_agnostic_architecture_is_good`:** re-section from
  `turn` to `the_agent_cli`. The quote is about owning the product, not about turns.
  The claim is still an instruction ("Quote the Microsoft CEO… Link to podcast!") —
  rewrite it as a sentence before it goes ✍️ Draft.
- **`goals`:** recheck `future`. The ledger exists; the remaining claim is range
  (questions to multi-month work) and "a goal should outlive an epic" / "legends
  group epics."
- **`evals`:** add the measurement question (does SASE reduce human effort per
  accepted outcome?) and the vibe-evals screenshot
  (`~/tmp/screenshots/20260619_214831.png`, still on disk).
- **`auto_retry_agent_failure`:** already holds the Claude-outage screenshot. Do not
  mint "An Outage Is a Non-Event."
- **`sase_is_a_meta_harness`:** already notes Omnigent and
  `ref/papers/beyond_the_agent_harness`. Skim both before drafting that record so
  "meta-harness" matches 2026 usage. The Omnigent ref task was cancelled 2026-11-21;
  the post still lives at
  `lib/blogs/introducing_omnigent_meta_harness_combine_control_and_share_your_agents`.
- **`what_came_before`:** already notes `tmux_ai_window`. That is the right home;
  the 2026-11-16 annotation conversion to a *turns* zettel is the wrong home.
- **`out_of_tokens`:** "No weasels; just work" and a Getting Started link (not an
  install walkthrough) as notes.
- **`memory` / `memory_and_docs_are_the_same`:** the "docs can replace instruction
  files" half cites Gao & Chen, arXiv:2608.20195, which is in the library, queued,
  scheduled 2027-01-02, with **zero highlights**. Do not publish that clause until
  the paper is actually read.

### Do not capture (cuts you already made, or not yet a claim)

Leave these where they are. The November 22 cancel log and the 2026-11-12 "Left in
place on purpose" list still apply.

- Closet diagram, SWE timeline-as-zettel, hub-note quote, `reads`/`snips` as their
  own sidecar story (`files_not_tracked_by_a_vcs` already covers snapshots),
  separate finalizer-ideas record.
- **AI broccoli** — still no one-sentence claim. Keep it a note on
  `prototype_gone_wild` until it has one.
- **Loop engineering vs graph engineering** — a mention you asked for, not a claim.
  Note on `agent_control_flow`.
- **Agent hijack as a brag** — `delete_stuff` already says delete it. The UX (freeze
  at a safe boundary, keep the workspace, continue on a stronger model) is a
  limitations bullet in record #1.
- **Rust core boundary**, **Telegram as zero-UI mobile**, **Patches / stitches /
  mentors**, **PyPI release reliability** — later-post drafts already exist
  (Architecture, Mobile, ChangeSpec). `everything_is_a_plugin` already names
  Telegram as the pocket cockpit.
- **Vibe evals as a macros record** — screenshot goes on `evals` or
  `agent_control_flow`.
- Pride paragraph, "why vs that I left Google," Getting Started walkthrough — those
  belong in `sase_blog_contents.md` at intro-v1 time, not as zettels. The 2026-11-12
  guide said so: Waves R, I, and P create no new topics.

## Hygiene to fix alongside capture

1. **Empty tools chip vs closed `^at-least-one-rec-in-sect`.** That task completed
   2026-11-24 with its "Create one task for every empty section!" sub-bullet still
   unchecked. After the 51-seed capture, tools is the leftover. Record #3 closes it,
   or delete the key.

2. **Spine drift.** `sase_blog_contents.md` still has no Tools / Plugins / How I use
   headings, still has a Demos heading the album no longer names, and still carries
   TODO under every body section. After each Tier A capture, add
   `→ [[sase_blog_zettel/<stem>|Title]]` under the matching spine heading. Reconcile
   vocabulary in the same sitting.

3. **`sase_blog_drafts` is stale.** It depends on the November annotations project
   (done) and on `sase#^ref-sase-blog-zettel-album-additions`. It does not list the
   22 seeds created after 2026-11-23, including every gate, turn-invariant,
   meta-harness, and close record. Expand the waves after capturing Tier A; do not
   stuff new seeds into Wave 1.

4. **Inbox status.** `sase_blog#^add-inbox-status` completed 2026-11-29. The live
   album `status` values are seed / draft / ready / placed / later / cut — no
   inbox. Either the value was reverted or the task completed without a schema
   change. Check before relying on it.

5. **Demo staleness.** Regenerating tapes is a Ready-gate for any record that cites
   a GIF, not a reason to mint a Demos zettel.

6. **`sase_blog_drafts` vs this research.** The drafts project is the right place to
   attach "draft or cut" tasks for the eight new seeds. This report does not create
   those tasks.

## Sources

- Live album `~/bob/sase_blog_zettel.md` and the 51 record files under
  `~/bob/sase_blog_zettel/` (all `status: seed`; 18 have `## Notes`; 1 has `## Draft`).
- Hub notes: `sase_blog.md`, `sase_blog_contents.md`, `sase_blog_0_legacy_notes.md`,
  `sase_blog_annotations.md`, `sase_blog_drafts.md`, `sase_pre_blog.md`,
  `done/sase_blog_done.md`.
- Album-process research already in the vault: `lib/chat/sase_blog_zettel_album_guide.md`
  (2026-11-12 unit rule), `lib/chat/sase_blog_drafting_in_records.md` (one record per
  claim; spine owns order), `lib/chat/sase_blog_zettel_wave_captures.pdf` (paste-ready
  captures, several still unused), `lib/chat/sase_blog_zettel_section_schema.pdf`.
- Prior swarm consolidation:
  `research:202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions.md`
  (read via `sase artifact read`). Used as shared input; conclusions below are from
  the 51-record album, not from that 29-record snapshot.
- Project memory: glossary strands `tool-run`, `usage-window`, `prompt-stash`,
  `agent-clan`, `agent-tribe`, `agent-hood`, `clan-wave`, `agent-hijack`, `receipt`,
  `feature-flag`, `flag-bead`, `failure-signature`, `sase-scheduler`, `job`,
  `routine`; decisions `corpus-before-mechanism`, `guarded-recipes`,
  `record-before-admit`, `receipts-prove-before-they-skip`,
  `size-alias-effort-ladder`, `global-install-is-human-only`, `plugin-commands`,
  `rust-core-required`, `goal-ledger`.
- SASE HEAD docs: `docs/reference/automation/{tools,sudo,notification-gates}.md`,
  `docs/guides/plan-multi-agent-change.md`,
  `docs/reference/work-units/plan-format.md`,
  `docs/reference/agents/agent-clans.md`,
  `docs/reference/config/llm-provider-behavior.md`.
- Screenshots still on disk: stash trio under `bob/img/20260802_1449*.png`;
  `%wait` and vibe-evals under `~/tmp/screenshots/20260616_115015.png` and
  `20260619_214831.png`; Claude outage already transcluded on
  `auto_retry_agent_failure`.

## Library check

Library check: 4 of 7 URL candidates already in your library (0 finished).

| Candidate | Verdict |
| --- | --- |
| Hassan et al., arXiv:2509.06216 | in library, queued, blocked on `sase_blog#^v1-draft`; 2 highlights (including "This is a LOT like gates!"). Legacy `ref/ai/agent_ref/agent_swe` is superseded by this note. |
| Lei Hua, *Beyond the Agent Harness*, arXiv:2611.06946 | in library, queued (Next), captured 2026-12-03, 0 annotations. Already a note on `sase_is_a_meta_harness`. |
| Gao & Chen, arXiv:2608.20195 (agent-friendly docs) | in library, queued, scheduled 2027-01-02, 0 highlights. Do not let `memory_and_docs_are_the_same` cite it as settled. |
| Harness engineering (Hugo Bowne-Anderson) | in library (queued since 2026-03-29, legacy backlog `ref/ai/agent_ref/harness_engineer`). |
| Diátaxis (diataxis.fr) | not in `ref/` |
| adr.github.io | not in `ref/` (there is a `sase_pre_blog` task to read it, created 2026-12-03) |
| Omnigent Databricks post | not found under `ref/` by name; captured as `lib/blogs/introducing_omnigent_meta_harness_combine_control_and_share_your_agents`; the dedicated ref task was cancelled 2026-11-21 |

Recommend no new reading for the eight Tier A captures except: skim Hua and the
Omnigent post before drafting `sase_is_a_meta_harness` (already on that record's
notes), and actually read Gao & Chen before the docs-can-replace-instruction-files
clause ships. Propose `bob ref create https://diataxis.fr` and
`bob ref create https://adr.github.io` only if those citations survive draft.

## Recommended capture order

1. Paste the eight Tier A seeds (records 1–8).
2. In the same sitting, do the claim rewrites and recover the Vim joke plus stash
   screenshots onto existing records.
3. Wire `→ [[sase_blog_zettel/<stem>|Title]]` under the matching
   `sase_blog_contents.md` headings.
4. Add draft-or-cut tasks for the new seeds onto a later `sase_blog_drafts` wave,
   not Wave 1.
5. Stop. The next writing work is dictating `## Draft` into Wave 1, which still has
   no draft words except the skills record.
