# SASE Blog Post Content Review & Critique (`sase_blog_zettel`)

**Scope reviewed:** All 65 record notes in `~/bob/sase_blog_zettel/`, the album index (`~/bob/sase_blog_zettel.md`) and `.base` view (`~/bob/sase_blog_zettel.base`), the prose outline (`~/bob/sase_blog_contents.md`), project/draft tracking notes (`~/bob/sase_blog.md`, `~/bob/sase_blog_drafts.md`, `~/bob/sase_blog_annotations.md`, `~/bob/done/sase_blog_done.md`), Bob's album/record glossary in `bob-cli`, and factual cross-checks against the live `sase` repository (`docs/`, `pyproject.toml`, `sase/memory/` glossary & `decisions` web).

---

## 1. Executive Summary

### What Is Genuinely Strong
You have the raw material for an **unusually good, memorable, anti-hype engineering essay** — not another generic "how I use coding agents" post:

1. **Voice and intellectual honesty.** The opening pride/identity paragraph in `sase_blog_contents.md` (*"it may have just been my pride. My attempt to take back some control from this thing that seemed like it was coming for a core part of my identity."*), the AI-slop self-indictment (`ai_slop`, `fighting_slop`, `sase_is_too_complex`), and the `tree_shaker_not_a_jelly_maker` framing give the piece an unmistakable human voice that readers on Hacker News, Lobsters, or engineering blogs will trust immediately.
2. **A sharp, differentiated architectural thesis.** Beneath the 65 cards sits one cohesive, non-obvious idea: **a meta-harness around coding-agent CLIs should push everything deterministic — control flow, waits, gates, finalizers, workspaces, command records, scheduling, memory structure — into boring host code, and reserve LLMs strictly for judgment and creation** (`sase_is_a_meta_harness`, `mayor_vs_cockpit`, `agents_are_single_turn`, `a_gate_never_blocks_an_agent`, `jobs_are_deterministic`, `the_machine_is_the_bottleneck`).
3. **Clean Bob album hygiene.** `bob records check sase_blog_zettel` passes cleanly (`65 zettels — 0 errors, 0 warnings`). The album's `status` taxonomy (`seed`, `draft`, `ready`, `placed`, `later`, `cut`) and `section` grouping give you exact machinery for editorial triage.

### The Three Structural Threats That Could Sink the Post

1. **Inventory syndrome & scope bloat (65 records, 15 sections, 0 `cut`, 0 `later`).**
   Right now this is structured as a **15-chapter architecture manual**, not a blog post. At even 150–250 words per zettel, 65 records become **10,000–16,000 words** (a 45–65 minute read), with 42 of the 65 claims stuffed into 10 subsections under `1. What is SASE?`. Worse, `sase_is_many_abstractions` explicitly invites an encyclopedia tour (*"SASE is an aggregate of useful abstractions. The sub-sections below each describe one of these abstractions"*). You built `cut` and `later` statuses into the album schema, yet all **65/65 records are still `seed`** — even `skills_should_be_procedural_memories.md`, which already has a `## Draft` paragraph.
2. **Direct contradictions and stale "shipped vs. future" boundaries.**
   Because records accumulated over three weeks while SASE kept evolving fast, several cards contradict each other (`agent_hijack` vs. `delete_stuff`; `memory` vs. `memory_and_docs_are_the_same`) or misclassify features relative to the actual codebase (`remote_machines`, `goals`, and `agents_launch_agents` sit in `future` despite major shipped implementations; `bead_lifecycle` and `repos_vs_directories` are v2 wishlists sitting inside current Artifacts; `agent_archive` and cross-user `#fork` ignore that `decisions:agents-sync-publish-only` deleted the import leg).
3. **An inverted evidence ratio ("tell, don't show").**
   You have **42 records explaining abstractions** and only **2 thin seeds** in `How I use SASE` (`research_swarms` and a 4-word list in `types_of_tokens`). A reader won't care about `Turn < Session < Clan < Tribe`, `ToolRun`, or `decisions:` frontmatter until they *see* a concrete feature move end-to-end through the machine.

---

## 2. Thesis, Audience, Narrative Arc & Jargon Budget

### 2.1 Thesis vs. Catalog
Your strongest cards all prove one thesis: **boring deterministic orchestration around fast-moving model harnesses beats autonomous LLM-in-the-loop choreography**. Yet the current outline treats every subsystem as an equal peer (`1.1` through `1.10`). That flattens your genuinely original insights (`agents_are_single_turn`, `a_gate_never_blocks_an_agent`, `alternations`, `mayor_vs_cockpit`, `the_machine_is_the_bottleneck`, `glossary_and_decisions_memory_webs`) right next to minor QoL notes (`agent_cli_installs_and_updates`, `commit_tags`, `the_prompt_composer`) and bare TODOs (`microsoft_ceo_thinks_model_agnostic_architecture_is_good`).

**Fix:** Organize the middle around **5–6 big ideas that fell out of the tree**, not a complete map of SASE's modules. Defer implementation tours and secondary subsystems to `status: later` (for follow-up posts, which `sase_blog.md` already lists under `## Later Posts`).

### 2.2 Three Competing Genres in One Draft
The current zettels oscillate across three different audiences:
- **Philosophical SWE essay** (`swes_build_the_software_factory`, `swes_only_build_factories_now`, `tree_shaker_not_a_jelly_maker`, pride intro)
- **Systems-architecture deep dive** (`mayor_vs_cockpit`, `agents_are_single_turn`, `a_gate_never_blocks_an_agent`, `every_command_is_a_record`, `the_machine_is_the_bottleneck`)
- **Personal devlog / roadmap scratchpad** (`the_prompt_composer`, `bob_task_events`, `bead_lifecycle`, `delete_stuff`, `agent_cli_installs_and_updates`, `evals`)

The first two fuse brilliantly ("Why I built a software factory, the 6 architectural primitives that actually held up, how I use it, and how AI slop nearly buried it"). The third dilutes both and belongs mostly in `later`, `cut`, or a brief, punchy closing bullet list.

### 2.3 The Closing Arc Pulls in Four Directions
Look at the four records currently in `close` (in alphabetical walk order):
1. `optimal_experience_not_optimal_performance` — design trade-off claim (belongs in `what`, not `close`!)
2. `out_of_tokens` — call for community help / `type:poll` issues to shape v2
3. `swes_only_build_factories_now` — existential/depressing conclusion about the SWE profession
4. `tree_shaker_not_a_jelly_maker` — humble sign-off ("likely never production-ready, just pointing out what fell out of the tree")

Moving `optimal_experience_not_optimal_performance` out of `close` leaves a killer 3-beat ending if sequenced intentionally:
1. **`swes_only_build_factories_now`** — brings the opening pride/factory motif full circle (earned by `How I use SASE` showing how little code you hand-write now).
2. **`tree_shaker_not_a_jelly_maker`** — honest expectation reset ("SASE v1 likely isn't your daily driver, and that's fine; here's the fallen fruit").
3. **`out_of_tokens`** — concrete CTA ("I'm out of time/money/tokens to solo-build v2 — break it, steal the ideas, or weigh in on the `type:poll` issues").

### 2.4 Jargon Budget Overload
Across the 65 claims, you introduce **~25 custom or overloaded terms**: *SASE, meta-harness, macros/xprompts, alternations, `%wait`, `%dispatch`, `#fork`, prompt composer, prompt stash, memory webs, strands, turns, sessions, clans, hoods, tribes, agent hijack, finalizers, gates, tales, epics, beads, artifact sidecar repos, commit tags, ToolRun, routines, jobs/chops, mentors, symvision, toobig_split, footprint, bob*.

You noted in `sase_blog.md`: *"I'm bad at naming things but I worry that indicates a deeper problem with the design."* Even where the design is great, readers have a finite jargon budget (~6–8 novel terms per post before they skim). Cutting or translating secondary terms (`hood`, `tale`, `toobig_split`, `bob`, `commit_tags`, `agent_archive`) into plain English — and keeping a crisp 4-row glossary callout only for core terms you truly reuse (`meta-harness`, `turn/session/clan`, `gate`, `memory web`) — will dramatically increase comprehension.

---

## 3. Section-by-Section Structural Audit

| Album Section Key | Label | Records | In `sase_blog_contents.md`? | Diagnosis |
|---|---|---:|---|---|
| `intro` | 🪝 Intro | 3 | 3 | Good hooks, but `what_came_before` overlaps with `research_swarms` and is still a vague stub. |
| `what` | 🧱 What is SASE? | 6 | 6 | Strong core (`sase_is_a_meta_harness`, `mayor_vs_cockpit`, `why_a_tui`). `sase_is_many_abstractions` is a signpost, not a claim. Missing the Rust-core explanation. |
| `macros` | 📜 Prompt language (macros) | 6 | 4 (missing `alternations`, `the_wait_directive`) | High signal (`alternations`, `model_alias_pools`, `layers_of_prompt_management`). Overlaps with `turn` (`#fork` vs `%wait`). `the_prompt_composer` is a quip, not a claim. |
| `the_agent_cli` | 🤖 Agent CLIs | 4 | 4 | Weakest ratio of thesis to filler: 1 TODO (`microsoft_ceo...`), 1 minor feature (`agent_cli_installs_and_updates`), 2 decent operational points (`auto_retry_agent_failure`, `usage_limits_and_api_costs`). Consider folding into `What is SASE?` / `Prompt language`. |
| `memory` | 🧠 Memory | 3 | 3 | Great topic! `glossary_and_decisions_memory_webs` is stellar; `memory` is too generic; `skills_should_be_procedural_memories` is your only drafted body (`## Draft`) and a strong contrarian take. Bridge explicitly to `memory_and_docs_are_the_same`. |
| `turn` | 🔁 Turn < Session < Clan < Tribe | 8 | 7 (missing `agent_hijack`) | Bloated & mixes execution semantics (`agents_are_single_turn`, `finalizers`), naming/hierarchy (`turn_session_clan_tribe`, `subagents_are_not_enough`), prompt syntax (`the_fork_macro`), UI parity (`implemented_before_the_codex_app`), and multi-lab swarms (`multi_provider_swarms`). Also note: `turn_session_clan_tribe` sneaks in a 5th term (`hood`) not in the title/section! |
| `gate` | 🚦 Gates | 2 | 2 | Two razor-sharp claims (`plan_mode_is_a_gate`, `a_gate_never_blocks_an_agent`), but alphabetical order reverses them, and as a 2-card section it belongs tightly paired with `Turn` (execution model) or `Plans`. |
| `plan` | 🎨 Artifacts | 6 | 6 | Identity crisis: key is `plan`, label is `Artifacts`, contents mix Plans (`plans_that_scale`), Beads (`beads_and_birds`, `bead_lifecycle`), Artifact infra (`artifact_links`, `audited_artifact_reads`), and v2 wishlist (`repos_vs_directories`). |
| `project` | 💾 VCS | 4 | 4 | Key is `project`, label is `VCS`. `host_owned_completion` is separated by 3 sections from `finalizers` (its own mechanism!). `monorepo_tools_are_trending` is disconnected from SASE's actual Patch/stitch model. `commit_tags` is a minor implementation detail of `host_owned_completion`. |
| `tools` | 🛠️ Tools + Compute | 2 | 2 | **Two of your best, most original claims** (`the_machine_is_the_bottleneck`, `every_command_is_a_record`). Would pair naturally with `%dispatch` (remote machines) as a standout "Compute & Verification" section! |
| `automation` | ⚙️ Config + Services + Plugins | 3 | Split into `1.9 Services` (1) + `1.10 Plugins` (1); missing `mentors` | **Zero records about Config** despite the title! Drop "Config" from the label (rename to "Automation & Plugins"). All 3 records (`jobs_are_deterministic`, `mentors`, `everything_is_a_plugin`) are solid. |
| `how_i_use_sase` | 🔍 How I use SASE | 2 | 2 | **Severely underbuilt.** Needs the planned end-to-end `bob-cli` walkthrough (`^one-bob-e2e-feature`) and real numbers/workflow narrative to earn the entire post. |
| `not_ready` | 🛑 Why SASE is still NOT ready? | 3 | 3 | One of the best sections in the whole plan (`sase_is_too_complex`, `ai_slop`, `fighting_slop`). Make sure `sase_is_too_complex` leads (as in `sase_blog_contents.md`), followed by the slop taxonomy and countermeasures. |
| `future` | 🔮 Future Work | 9 | 9 | Dumping ground (9 records!). Mixes already-shipped features (`remote_machines`, `goals`, partially `agents_launch_agents`), personal Bob integration (`bob_task_events`), contradiction (`delete_stuff`), and real open questions (`memory_and_docs_are_the_same`, `files_not_tracked_by_a_vcs`, `evals`). Trim to 3–5 genuinely open v2 themes. |
| `close` | 🏁 Conclusion | 4 | 4 | Needs sequencing and relocation of `optimal_experience_not_optimal_performance` up into design principles. |

### The Alphabetical Walk-Order Trap
In `sase_blog_zettel.md`, `walk_by: section` sorts records **alphabetically by title within each section** (per Bob's `glossary:record-note`). When you copied those links into `sase_blog_contents.md`, nearly every section inherited alphabetical order instead of pedagogical order:
- `turn`: `Agent Hijack` appears *before* `Agents Are Single-Turn` and `Turn, Session, Clan, Tribe` (which comes last!).
- `gate`: `A Gate Never Blocks an Agent` appears *before* `Plan Mode is a Gate`.
- `what`: `Breadth and Depth` and `Mayor vs Cockpit` appear *before* `SASE Is a Meta-Harness`.
- `macros`: `Agent Control Flow` and `Alternations` appear *before* `Layers of Prompt Management`.
- `plan`: `Artifact Links` and `Audited Artifact Reads` appear *before* `Beads and Birds` and `Plans That Scale`.

**Recommendation:** Keep the album as a claim bank (it's great for that!), or add an optional numeric `order` / `priority` field if you want Bob walks to match reading order; either way, **explicitly sequence every link inside `sase_blog_contents.md`**.

---

## 4. Internal Contradictions & Codebase Fact-Checks

Every item below was verified directly against the current `sase` repository (`sase_16`), `docs/`, and SASE's `decisions` / `glossary` memory webs.

### 4.1 Direct Contradictions Across Records
1. **`agent_hijack.md` (Dec 4, `turn`) vs. `delete_stuff.md` (Nov 29, `future`).**
   - `agent_hijack` pitches hijacking as a smart UX primitive (*"Stopping an agent and giving up its work should be two different buttons..."*).
   - `delete_stuff` says: *"I should probably delete a bunch of features like agent hijacking before implementing anything new."*
   - **Resolution:** Either cut `agent_hijack` (or pick a genuinely unused feature from `sase footprint` for `delete_stuff`), OR intentionally weave them into one great self-aware beat ("Even features I'm proud of designing, like hijack, have to earn their complexity budget"). Never leave them contradicting each other unacknowledged.
2. **`memory.md` + `glossary_and_decisions_memory_webs.md` (`memory`) vs. `memory_and_docs_are_the_same.md` (`future`).**
   - §1.3 argues `AGENTS.md` isn't enough and champions structured memory webs; §4 concedes recent research suggests plain documentation alone may beat agent instruction files.
   - **Resolution:** Bridge them explicitly! Make §1.3 state what worked (glossary + decisions webs, audited reads) and plant a forward pointer ("I'm not even sure memory should stay separate from docs — more in §4").
3. **`optimal_experience_not_optimal_performance.md` — Title / Claim / Placement Mismatch.**
   - Title: *"Optimal Experience, Not Optimal Performance"*.
   - Claim: *"SASE explicitly chooses code quality, scalabiliity, and token efficiency over speed of implementation and/or response."*
   - Neither "code quality / scalability / token efficiency" nor "speed" matches "Experience vs. Performance" cleanly — and placing "Optimal Experience" right beside `tree_shaker_not_a_jelly_maker` ("never claimed SASE is ready even for individual use") invites instant skepticism.
   - **Resolution:** Move to `what` and retitle accurately (e.g., *"Quality and Control Over Raw Speed"* or *"Optimizing for the Operator, Not Benchmarks"*), and clarify what you actually trade off.
4. **`recursive_sase_improvement` + `out_of_tokens` (v2) vs. `tree_shaker_not_a_jelly_maker` ("likely never ready").**
   - Reconcile explicitly in one crisp sentence: SASE v1 proved the abstractions and built itself, likely won't become a polished daily driver as-is, and the poll issues are for anyone who wants to steal the ideas or co-design a cleaner v2.

### 4.2 Codebase Fact-Checks & "Shipped vs. Future" Misplacements
1. **`remote_machines.md` is in `future`, but `%dispatch` is ALREADY shipped.**
   - Look at `docs/reference/integrations/remote-dispatch.md` and `sase/memory/dispatch.md`: `%dispatch:<alias>`, `sase_gateway`, tailnet HTTPS bootstrap (`sase machine init`), remote stop/retry/fork, and TUI visibility across enrolled machines are **implemented**. Even your claim is written in present tense (*"One TUI launches, observes, and answers gates across apollo, athena, and the Mac... with `%dispatch`"*). Only *machine alias pools* (treating machines as a load-balanced pool like model aliases) is future work.
   - **Action:** Move `%dispatch` / fleet execution into `tools` (right next to `the_machine_is_the_bottleneck` — a killer one-two punch: "one workstation saturates → dispatch across your fleet"), and keep only *machine pools* as a 1-sentence future note.
2. **`goals.md` is in `future`, but the Rust Goal Ledger is ALREADY shipped.**
   - `docs/reference/work-units/goals.md`, `decisions:goal-ledger`, and `decisions:goals-host-binds` show `sase goal new|list|show|edit|drop|reopen|merge` and `@goal:<id>` citations are already live, with deterministic turn binding, claims/verification, and the Goals tab as the remaining epics. Frame it accurately as "early ledger shipped; full binding & multi-epic scope is v2/next" rather than purely hypothetical.
3. **`agents_launch_agents.md` is stale against `/sase_run`.**
   - Claim: *"Sase agents should (one day) be able to launch other sase agents using macros."*
   - Reality: `sase launch request` (the `/sase_run` skill) ALREADY lets agents compose full SASE prompts — with `%` directives and `#` macros — and launch other agents through a `LaunchApproval` gate! What's actually future work is *policy-governed autonomous spawning* (without human gate approval on every launch) or inline macro-triggered fan-out. Update the claim so readers who browse the repo don't think your post is out of date.
4. **`bead_lifecycle.md` and `repos_vs_directories.md` are v2 wishlists sitting inside current `plan` (Artifacts).**
   - `bead_lifecycle` literally says *"needs to be thoroughly designed in v2"* (even though `docs/reference/work-units/bead-lifecycles.md` and `bead-triage.md` already document an extensive lifecycle + triage system!).
   - `repos_vs_directories` is written entirely in normative future tense (*"should be configurable... should create..."*) with an open design question in its Notes.
   - **Action:** State what SASE actually does today (sidecar repos + declarative `sase_artifact_refs` providers + bead triage), and move the open v2 design questions to `future` (they're prime candidates for your `type:poll` GitHub issues!).
5. **`agent_archive.md` & `the_fork_macro.md` vs. `decisions:agents-sync-publish-only`.**
   - Both claims promise cross-user / cross-machine agent restoration/forking. In the live codebase, epic `sase-ws` (`decisions:agents-sync-publish-only`) **deleted the entire `agents_sync` import leg** (`v1`, `v2`, and the ACE import UI) and made `agents_sync` publish-only!
   - **Action:** Don't imply cross-user restoration works yet. In fact, briefly noting *"we built an import leg, realized three overlapping sync special cases were an AI-slop maintenance trap, and deleted the whole thing — publish-only for now"* is **gold** for your honesty/slop narrative!
6. **Verify and contextualize the `~4.2M LOC` / `~19K commits` headline stat in `sase_blog_contents.md`.**
   - Verified in this checkout: `sase` has **17,346 commits** and **3,433,779 tracked lines of `.py`** across 14,257 files — split cleanly into **1,579,697 lines in `src/`** (6,804 files), **1,830,051 lines in `tests/`** (7,415 files), and **24,031 lines in `tools/`** (38 files), plus `sase-core`'s ~1.8K commits and ~717K lines of Rust.
   - **Editorial warning:** Dropping "4.2 million lines" on Hacker News without qualification will invite instant "bet it's generated fixtures/vendored junk" cynicism. Adding one parenthetical — *(~1.6M lines of Python source, ~1.8M lines of Python tests, and ~717K lines of Rust)* — pre-empts the cynicism AND makes `sase_is_too_complex` hit twice as hard.
7. **`everything_is_a_plugin.md` — Minor precision tweak.**
   - Verified in `docs/reference/integrations/plugins.md`: yes, SASE has **13 entry-point groups** and uses GitHub `topic:sase--plugin` as a zero-infra registry.
   - Small factual correction: not all integrations are `pluggy` plugins — runtime providers use `pluggy`, resource/command plugins use Python entry points, and `sase-telegram` specifically ships as CLI job scripts rather than pluggy entry points (while `sase-nvim` is standalone Neovim files). Say *"pluggy hooks, Python entry points, and companion packages"* to stay 100% accurate.
8. **`one_workspace_per_agent.md` — Anticipate the "why not git alternates?" objection.**
   - SASE ALREADY defaults `workspace.share_git_objects: true` (borrowing the primary checkout's Git object DB via SASE-managed alternates, per `docs/reference/config/repositories.md`). Mentioning that in one clause shows engineering rigor while keeping your honest point about GitHub/clone/workspace-store overhead.
9. **7 agent CLIs claim in `sase_blog_contents.md` — Verified accurate.**
   - `pyproject.toml` registers 7 real `sase_llm` providers (`agy`, `claude`, `codex`, `grok`, `muse`, `opencode`, `qwen`) plus `fakey` for testing — matching "Claude, Codex, Muse, Grok, and three others." (Note: if you name `agy`/Antigravity, `opencode`, and `qwen` explicitly as planned in `sase_blog#^intro-v1`, readers won't wonder why Gemini isn't named.)
10. **Check `plans_that_scale.md` terminology (`tale` / `decisions:`).**
    - Both `tier: tale | epic` and the `decisions:` frontmatter map (up to 5 choices/toggles rendered as a Decision Sheet in TUI/Telegram/CLI) are verified live in `docs/reference/work-units/plan-format.md`. Just fix the two typos (`effect` → `affect`, `pla` → `plan`) and explain what a "tale" is in 5 words (or simply call them "single-agent plans and multi-phase epics" in prose to save a jargon slot!).

---

## 5. Complete Record-by-Record Triage (All 65 Records)

To get from **65 seeds** to a **publishable ~30–35 claim v1 post** (roughly 4,500–6,500 words — still substantial and flagship-worthy, without collapsing into a textbook), here is a concrete disposition for every single record in `~/bob/sase_blog_zettel/`.

**Legend:**
- **Keep (Core)** = Spine of v1; draft as a real beat (21 records)
- **Keep (Rewrite)** = Strong idea, but current `claim:` needs rewriting/sharpening or relocation (12 records)
- **Merge** = Fold into a stronger sibling record rather than giving it its own beat (10 records)
- **Defer (`later`)** = Good material, but belongs in a follow-up post (`status: later`) (14 records)
- **Cut (`cut`)** = Non-claim, redundant, or low-value for v1 (`status: cut`) (8 records)

*Totals: 33 active v1 records (21 Keep + 12 Rewrite) · 10 Merged into those 33 · 14 Deferred (`later`) · 8 Cut (`cut`) = 65.*

### 🪝 Intro (3)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `inspired_by_the_sase_paper` | **Keep (Core)** | Essential origin story (arXiv:2509.06216). Mention your neat annotation insight from `bob ref`: the paper's Consultation Request Pack (CRP) closely anticipates SASE gates! |
| `swes_build_the_software_factory` | **Keep (Core)** | Strong thesis opener that sets up the `swes_only_build_factories_now` closing callback. |
| `what_came_before` | **Keep (Rewrite)** | Fix typo (`starting to attempting`). Narrow specifically to your **tooling** progression (single CLI → `tmux_ai_window` → SASE) so it doesn't duplicate `research_swarms` (which is your **delegation** progression). |

### 🧱 What is SASE? (6)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `sase_is_a_meta_harness` | **Keep (Core)** | **Lead `what` with this!** Sharpest definition of SASE in the entire album. Fold the Satya Nadella quote (`microsoft_ceo...`) and Omnigent / `beyond_the_agent_harness` citations here. |
| `mayor_vs_cockpit` | **Keep (Core)** | Fantastic contrast with Gas Town; crystallizes your whole philosophy in one sentence. |
| `why_a_tui` | **Keep (Core)** | Honest, grounded, relatable. Briefly mention the Rust `sase-core` + Python/Textual boundary here (or add a dedicated beat) so the 717K lines of Rust aren't a mystery. |
| `breadth_and_depth` | **Keep (Rewrite)** | Too vague right now ("a little attention goes a long ways"). Reframe sharply: agents let a solo dev explore 10 subsystems fast — which is why SASE uncovered real abstractions *and* why it became too complex. |
| `recursive_sase_improvement` | **Merge** | Punchy 8-word line, not a standalone section. Fold into `what` opener or `close` (`out_of_tokens` / `tree_shaker_not_a_jelly_maker`). |
| `sase_is_many_abstractions` | **Cut (`cut`)** | Pure structural signpost, not a claim. Replace with a 1-sentence transition in `sase_blog_contents.md`. |

### 📜 Prompt language (macros) (6)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `layers_of_prompt_management` | **Keep (Core)** | **Lead `macros` with this!** Great framing ("prompts as code": composer → stash → templates → multi-step macro workflows). |
| `alternations` | **Keep (Core)** | **Standout feature!** `%{A | B}` turning everyday prompting into side-by-side "vibe evals" with zero harness boilerplate will make readers pause and say "I want that." |
| `model_alias_pools` | **Keep (Core)** | Fix typo (`deterministicly`). Great meta-harness primitive (weighted pools + fallbacks + effort ladder per `decisions:size-alias-effort-ladder`). |
| `agent_control_flow` | **Keep (Rewrite)** | Fix typo (`deterministicly`). Merge `the_wait_directive` (and optionally `#fork` syntax) as concrete examples inside this beat so you don't split one idea across 3 micro-cards. |
| `the_wait_directive` | **Merge** | Concrete mechanism for `agent_control_flow` — combine them! Include your screenshot (`20260616_115015.png`). |
| `the_prompt_composer` | **Defer (`later`)** | Currently a rhetorical quip ("Maybe too much time?"). Your `sase-macro-lsp` + placeholders + Vim-mode-forever joke is awesome, and already fits a dedicated "Prompt Widget & Neovim" follow-up post (or a 2-sentence mention inside `layers_of_prompt_management`). |

### 🤖 Agent CLIs (4)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `auto_retry_agent_failure` | **Keep (Core)** | Concrete, deterministic, and backed by your Claude outage screenshot (`20260616_140429.png`). |
| `usage_limits_and_api_costs` | **Keep (Rewrite)** | Currently a bare assertion. Connect it to *multi-provider economics*: steering across subscription usage windows vs. API meters, feeding `model_alias_pools` and retries. |
| `microsoft_ceo_thinks_model_agnostic_architecture_is_good` | **Cut (`cut`)** | **Not a claim — a TODO instruction!** Move the Satya Nadella podcast quote/link into `sase_is_a_meta_harness` Notes and cut this record. |
| `agent_cli_installs_and_updates` | **Cut (`cut`)** | Reads like a changelog item. Either cut completely or fold into 1 sentence in `sase_is_a_meta_harness` about the *meta-harness tax* of wrapping 7 fast-moving CLIs. |

### 🧠 Memory (3)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `glossary_and_decisions_memory_webs` | **Keep (Core)** | **One of the best claims in the album.** Immediately intuitive, concrete, and solves two pain points every reader has experienced ("cold agents inventing vocabulary" and "relitigating settled decisions"). |
| `skills_should_be_procedural_memories` | **Keep (Core)** | Strong, spicy, contrarian engineering take — and your only record with drafted prose! Fix `"unconcious"` → `"unconscious"` and update `status: draft`. |
| `memory` ("AGENTS.md Files are Not Enough") | **Keep (Rewrite)** | Current claim is too generic. Rewrite to state SASE's concrete taxonomy (always-loaded core vs. on-demand audited reference vs. keyed webs) and include your hilarious note ("implemented memory every wrong way possible, so I must be converging soon, right?"). |

### 🔁 Turn < Session < Clan < Tribe (8)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `agents_are_single_turn` | **Keep (Core)** | **Lead `turn` with this!** Foundational invariant (`decisions:single-turn-agents` + `handoffs-end-through-host-completion`). |
| `turn_session_clan_tribe` | **Keep (Rewrite)** | Move right after `agents_are_single_turn`. **Drop `hood` from v1** (4 terms is already your jargon ceiling, and `hood` isn't even in the title!) and fold `subagents_are_not_enough` into *why* this hierarchy exists. |
| `finalizers` | **Keep (Core)** | Great metaphor ("guided choose-your-own-adventure doors"). Pair directly with `host_owned_completion` so the reader sees *what* walks through those doors! |
| `multi_provider_swarms` | **Keep (Core)** | **Headline differentiator** — the quote about competing frontier labs not having access to cross-lab swarms is electric. Follow through on your note to add 1 real example where Neon + Opus caught different things! |
| `agent_hijack` | **Keep (Rewrite) OR Cut** | Great claim, **direct contradiction with `delete_stuff`**. Resolve cleanly: either keep it and remove hijack from `delete_stuff`, or cut/defer it (`later`) to trim this 8-card section. |
| `subagents_are_not_enough` | **Merge** | Too thin as a standalone claim; fold into `turn_session_clan_tribe` or `multi_provider_swarms` with 2 concrete subagent limits (single-provider lock-in, opaque nesting / lost lifetime). |
| `the_fork_macro` | **Merge / Defer (`later`)** | Syntax belongs with `agent_control_flow`; the cross-user/cross-machine promise conflicts with `decisions:agents-sync-publish-only`. Mention `#fork` briefly in `macros`, defer deep cross-machine forking to `future`/`later`. |
| `implemented_before_the_codex_app` | **Cut (`cut`)** | Defensive framing ("I built it first!"). Keep the useful part (*how SASE's Agents tab differs from Codex App*) as a 2-sentence comparison inside `why_a_tui` or `turn_session_clan_tribe`, with "pre-dated the Codex app" as a playful parenthetical. |

### 🚦 Gates (2)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `plan_mode_is_a_gate` | **Keep (Core)** | **Put FIRST in `gate`!** Brilliant abstraction insight (and links nicely to the SASE paper's CRP). |
| `a_gate_never_blocks_an_agent` | **Keep (Core)** | **Put SECOND in `gate`!** Completes the single-turn execution model cleanly. |

### 🎨 Artifacts (`plan`, 6)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `plans_that_scale` | **Keep (Core)** | Fix typos (`effect` → `affect`, `pla` → `plan`). The `decisions:` frontmatter / Decision Sheet rendered across TUI, Telegram, and CLI is a genuinely killer feature! |
| `audited_artifact_reads` | **Keep (Rewrite)** | Rewrite to drop the hedging ("seems valuable"). State *why*: provenance, link graphs, enforcing read-before-edit — and include your screenshot (`img/20260824_141701.png` showing an agent reading 4 prior plans!). |
| `beads_and_birds` | **Keep (Rewrite)** | Clever hook, needs an actual explanation of what beads are (git-backed, agent-native work units) and how SASE uses them *less* than Gas Town (per your `sase_blog.md` note). |
| `artifact_links` | **Merge** | Too hedged ("immature, but essential I think"). Fold into `audited_artifact_reads` as the payoff of audited reads + artifact markdown pages. |
| `bead_lifecycle` | **Defer (`later`)** | Literally a v2 roadmap note, not a current Artifacts claim. Move to `later` (for the "Beads and SDD" follow-up post) or a 1-line note under `future`. |
| `repos_vs_directories` | **Defer (`later`)** | Normative v2 wishlist + open question. Great candidate for a `type:poll` GitHub issue and a "Beads / Sidecars" follow-up post, too in-the-weeds for the flagship post. |

### 💾 VCS (`project`, 4)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `host_owned_completion` | **Keep (Rewrite)** | Huge architectural pillar (`decisions:host-owned-completion`), currently just a 12-word teaser! Explain *why* it started as a hack and *why* it's a superpower (agents never mangle branches/PRs, commits are uniform/receipt-backed). Consider moving right next to `finalizers` or cross-linking explicitly. |
| `one_workspace_per_agent` | **Keep (Core)** | Strong trade-off discussion (full clones + `sase/repos/` isolation vs. worktrees + infra cost). Mention `workspace.share_git_objects: true` (Git alternates) to pre-empt HN nitpicks. |
| `commit_tags` | **Merge** | 1-sentence implementation detail; fold directly into `host_owned_completion` as how provenance survives into `git log`. |
| `monorepo_tools_are_trending` | **Defer (`later`)** | Untethered industry prediction right now; belongs in a dedicated "ChangeSpecs / VCS / Patches" follow-up post unless you tie it directly to SASE's `Patch`/`stitch` model. |

### 🛠️ Tools + Compute (2)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `the_machine_is_the_bottleneck` | **Keep (Core)** | **Lead `tools` with this!** Memorable, counter-intuitive insight that only someone actually running 10 concurrent agents discovers. |
| `every_command_is_a_record` | **Keep (Core)** | Concrete, compelling (`ToolRun` + `NEW/KNOWN/FLAKY/UNKNOWN` triage + `decisions:triage-annotates-does-not-change-exit-codes`). |

### ⚙️ Config + Services + Plugins (`automation`, 3)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `jobs_are_deterministic` | **Keep (Core)** | Directly reinforces the core thesis (`mayor_vs_cockpit` applied to background automation). |
| `mentors` | **Keep (Core)** | Very relatable feature (profile-matched async code reviewers with accept/reject workflow). |
| `everything_is_a_plugin` | **Keep (Core)** | Strong extensibility story (13 entry-point groups, `topic:sase--plugin` zero-infra registry, Telegram "pocket cockpit", `sase-listen` podcasts). Tweak wording so you don't call `sase-telegram` a `pluggy` plugin. |

### 🔍 How I use SASE (2)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `research_swarms` | **Keep (Core)** | Awesome 5-stage maturity ladder (`(0)` manual perms → `(4)` multi-provider research swarms) + your brilliant SWE-level mapping in Notes! |
| `types_of_tokens` | **Keep (Rewrite)** | Currently just a 4-word list. Unpack the *so what?* (matching token categories to models, effort ladders, swarms vs. routines) — AND **add 1 new centerpiece record** for the end-to-end `bob-cli` feature showcase (`^one-bob-e2e-feature`)! |

### 🛑 Why SASE is still NOT ready? (3)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `sase_is_too_complex` | **Keep (Core)** | **Lead `not_ready` with this!** Honest postmortem of lacking an upfront complexity policy. |
| `ai_slop` | **Keep (Core)** | Fix grammar (`each of this` → `each of these`). Your 4 slop categories in Notes (*unnecessary backward compatibility, unused features, duplicated logic, prompt debt*) are **gold** — promote them into the claim/draft! |
| `fighting_slop` | **Keep (Core)** | Concrete countermeasures (`sase_flags`, `symvision`, `toobig_split`, `sase footprint`, bead triage). Pairs brilliantly with `ai_slop`. |

### 🔮 Future Work (9)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `remote_machines` | **Keep (Rewrite) & Move** | **Already shipped (`%dispatch`)!** Move shipped fleet dispatch into `tools` (after `the_machine_is_the_bottleneck`); leave only *machine alias pools* as a future bullet. |
| `memory_and_docs_are_the_same` | **Keep (Core)** | Genuinely thought-provoking v2 research direction (diataxis + audited reads solving stale docs). |
| `files_not_tracked_by_a_vcs` | **Keep (Rewrite)** | Interesting, concrete gap (snapshotting external inputs with access control). Good compact future item. |
| `goals` | **Defer (`later`)** | Already half-shipped (Rust Goal Ledger); full binding/legends/myths vision is too big for a 1-paragraph Future bullet and risks jargon overload. Defer to a dedicated Goals/SDD post (or mention in 2 sentences under Future Work). |
| `agent_archive` | **Defer (`later`)** | Conflicts with `decisions:agents-sync-publish-only` unless explained carefully. Better as a dedicated v2/sync post or a 1-line note on why you deleted the import leg. |
| `agents_launch_agents` | **Defer (`later`)** | Stale against `/sase_run` (`LaunchApproval` already exists). If kept, rewrite specifically as *ungated/policy-governed recursive spawning*; otherwise defer. |
| `bob_task_events` | **Defer (`later`)** | 109 words of deep Bob/Obsidian inside-baseball. Amazing material for a dedicated **"Bob + SASE"** post; jarring in a flagship SASE launch post unless compressed to 1 sentence ("mirroring personal GTD tools as external issue trackers"). |
| `evals` | **Cut (`cut`) or Merge** | Currently a bare placeholder ("SASE lacks evals"). Mention in 1–2 sentences inside `not_ready` or `future` rather than giving it its own record unless you name concrete evals. |
| `delete_stuff` | **Cut (`cut`) or Merge** | Directly contradicts `agent_hijack` as written! The real insight ("ruthless feature deletion before v2") belongs inside `fighting_slop` (using `sase footprint` to prune dead weight) or `out_of_tokens`, not as a stray Future bullet. |

### 🏁 Conclusion (4)
| Record | Disposition | Critique & Concrete Guidance |
|---|---|---|
| `swes_only_build_factories_now` | **Keep (Core)** | Powerful emotional callback to the Intro. |
| `tree_shaker_not_a_jelly_maker` | **Keep (Core)** | Unforgettable metaphor and disarming, honest framing. |
| `out_of_tokens` | **Keep (Core)** | Great concrete call to action (`type:poll` GitHub issues). |
| `optimal_experience_not_optimal_performance` | **Keep (Rewrite) & Move** | Fix typo (`scalabiliity`), fix title-vs-claim mismatch, and move UP into `what` (as a design principle) rather than ending on it. |

---

## 6. Major Blind Spots (What Readers Will Immediately Ask)

1. **No end-to-end concrete walkthrough.**
   You already spotted this (`sase_blog.md` has `^one-bob-e2e-feature`: *"Select one bob-cli feature to showcase in 'How I Use SASE?' section!"*). **Do not skip this.** Walk one real feature through 5 short beats: *Research Swarm (multi-provider) → Validated Plan Gate with `decisions:` → Parallel Epic Clan → Automated Mentor review → Host-owned Commit/PR*. That single walkthrough validates 80% of the abstractions in the post.
2. **The Bitter Lesson / "Lab Commoditization" objection is unanswered.**
   Every experienced engineer reading this will ask: *"Aren't Anthropic, OpenAI, and Google going to swallow half of this in 6 months?"* Address it head-on in `What is SASE?`: explicitly separate what labs *will* commoditize (single-provider subagents, plan mode, basic worktrees, skills) from what **no single frontier lab is incentivized to build** (multi-provider swarms across rival labs, weighted model-alias pools, cross-provider usage-window steering, local workstation batch scheduling, VCS/artifact auditability independent of any vendor).
3. **The missing 717K-line Rust core (`sase-core`).**
   Your intro boasts `~4.2M lines of Python and Rust`, yet not one zettel mentions Rust! Add a brief, punchy beat (either in `why_a_tui` or as a compact architectural note) citing your actual litmus test from `decisions:rust-core-required`: *if a CLI, web app, mobile client, or LSP needs identical behavior to the TUI, it goes in `sase-core` (Rust + PyO3); Python stays for pluggy plugins, process glue, and Textual UI.*
4. **Safety boundaries under `--dangerously-skip-permissions`.**
   Running 10 concurrent agents in skip-permissions mode sounds reckless unless you show the containment walls you built: isolated workspace clones (`one_workspace_per_agent`), non-blocking human gates (`sase_gate` / `LaunchApproval` / `sase_sudo`), host-owned commits (`host_owned_completion` — agents never run raw `git push` or create PRs directly), and human-only global installs (`decisions:global-install-is-human-only`). Framing these as your **safety model** turns scattered features into a persuasive systems argument.
5. **Real numbers on cost, concurrency, and ROI.**
   With `4.2M LOC`, `out_of_tokens`, and `usage_limits_and_api_costs` all in play, one honest paragraph with rough orders of magnitude (subscription spend vs. API spend over the year, typical concurrent agents on Apollo/Athena/Mac, what earned its tokens vs. what burned them) will be the paragraph everyone quotes.
6. **Reconciling with the 10 existing posts in `docs/blog/posts/`.**
   `sase` already contains `docs/blog/posts/structured-agentic-software-engineering.md`, `why-coding-agents-need-orchestration.md`, and 8 other posts on `sase.sh`. Decide before publishing whether this human-voiced post **replaces** `structured-agentic-software-engineering.md` as the flagship "Start Here" essay while the existing deep dives become linked companion references (or get archived/pruned).

---

## 7. Proposed Tighter Outline (15 Sections → 7 Cohesive Chapters)

Collapsing the 10 micro-subsections under `1. What is SASE?` into **4 thematic pillars** makes the whole post read like an essay instead of a feature matrix:

1. **🪝 Intro — Pride, the SASE Paper, and the Software Factory**
   - Opening pride paragraph + qualified stats (`~1.6M src + ~1.8M tests Python, ~717K Rust, ~19K commits, ~1 user`)
   - `inspired_by_the_sase_paper` → `swes_build_the_software_factory` → `what_came_before` (short tooling ramp)
2. **🧱 What Is a Meta-Harness? (The Thesis)**
   - `sase_is_a_meta_harness` (incl. Satya Nadella quote + Bitter Lesson / what labs won't build) → `mayor_vs_cockpit` → `why_a_tui` (+ Rust `sase-core` boundary) → `optimal_experience_not_optimal_performance` (rewritten!) → `breadth_and_depth`
3. **🧩 The Abstractions That Fell Out of the Tree (4 Focused Pillars, not 10 Subsections)**
   - **Pillar A — Prompts as Code & Multi-Provider Steering:** `layers_of_prompt_management` → `alternations` → `agent_control_flow` (with `%wait` & `#fork` examples) → `model_alias_pools` → `usage_limits_and_api_costs` + `auto_retry_agent_failure`
   - **Pillar B — Single-Turn Execution, Non-Blocking Gates & Host-Owned Completion:** `agents_are_single_turn` → `turn_session_clan_tribe` (drop `hood`, fold `subagents_are_not_enough`) → `plan_mode_is_a_gate` → `a_gate_never_blocks_an_agent` → `finalizers` + `host_owned_completion` (with `commit_tags`) → `multi_provider_swarms` *(+ optional `agent_hijack` if resolved)*
   - **Pillar C — Structured Memory & Durable Artifacts:** `memory` (rewritten) → `glossary_and_decisions_memory_webs` → `skills_should_be_procedural_memories` → `plans_that_scale` → `beads_and_birds` → `audited_artifact_reads` (with `artifact_links`)
   - **Pillar D — Workstations, Workspaces & Deterministic Automation:** `one_workspace_per_agent` → `the_machine_is_the_bottleneck` → `every_command_is_a_record` → `remote_machines` (shipped `%dispatch`!) → `jobs_are_deterministic` → `mentors` → `everything_is_a_plugin`
4. **🔍 How I Actually Use SASE (The Centerpiece Proof)**
   - `research_swarms` (5-stage maturity ladder) → `types_of_tokens` (rewritten) → **NEW: End-to-End Feature Walkthrough (`bob-cli` showcase)** + 1 paragraph of honest cost/token numbers
5. **🛑 Why SASE Still Isn't Ready (and What AI Slop Actually Looks Like)**
   - `sase_is_too_complex` → `ai_slop` (the 4 categories) → `fighting_slop` (flags, `symvision`, `toobig_split`, `sase footprint`, deleting dead legs like `agents_sync` import)
6. **🔮 Open Questions & What Comes Next (Short & Crisp)**
   - `memory_and_docs_are_the_same` → `files_not_tracked_by_a_vcs` → brief bullets for *machine alias pools*, *binding goals*, *evals*, and *GTD/issue-tracker mirroring*
7. **🏁 Conclusion**
   - `swes_only_build_factories_now` → `tree_shaker_not_a_jelly_maker` → `out_of_tokens` (with links to `type:poll` GitHub issues)

---

## 8. Vault, Workflow & Copy-Edit Hygiene

### 8.1 Sync Drift & Workflow Stall
- **`sase_blog_contents.md` is out of sync with `sase_blog_zettel.md`:**
  - Missing 4 newly added records: `agent_hijack`, `alternations`, `mentors`, `the_wait_directive`.
  - Still splits `1.9 Services` and `1.10 Plugins` instead of the merged `automation` section.
  - Footnote bug on lines 10–15: prose uses `[1]` and `[2]`, while `[a]` and `[b]` are defined below with no in-text markers.
- **`sase_blog_drafts.md` is obsolete and blocking progress:**
  - Covers only **28 of 65 records** (missing 37 records!), has 35 blocked tasks, and Wave 1 tasks already accrued rotten-log decay (`🍂 Next → Ready`).
  - Rather than maintaining a parallel 65-task waterfall in `sase_blog_drafts.md`, **let the Bob album itself be the tracker**: triage records into `cut`/`later`/`seed`, walk `tracks/status/seed.md` or `tracks/section/*.md`, flip each record's `status` to `draft` as you dictate/write its `## Draft` body, and delete `sase_blog_drafts.md` (your open task `^plan-sase-blog-drafts` is already leaning that way!).
- **Status bug:** `skills_should_be_procedural_memories.md` already contains a `## Draft` section, yet its frontmatter still reads `status: seed` instead of `status: draft`.

### 8.2 Typos & Mechanics Found in Record Claims / Notes
| File | Current Text | Fix |
|---|---|---|
| `agent_control_flow.md` | `deterministicly` | `deterministically` |
| `model_alias_pools.md` | `deterministicly` | `deterministically` |
| `ai_slop.md` (claim) | `each of this "slop categories”` | `each of these "slop categories"` |
| `ai_slop.md` (Notes) | `compatability` | `compatibility` |
| `optimal_experience_not_optimal_performance.md` | `scalabiliity` | `scalability` |
| `plans_that_scale.md` | `effect the plan ... top of the pla` | `affect the plan ... top of the plan` |
| `what_came_before.md` | `when starting to attempting to adopt` | `when starting to adopt` |
| `skills_should_be_procedural_memories.md` (`## Draft`) | `unconcious` | `unconscious` |
| `multi_provider_swarms.md` (Notes) | `effected the design` | `affected the design` |
| `agents_launch_agents.md` | `Sase agents ... sase agents` | Standardize capitalization (`SASE` vs `sase`) |
| Multiple records | Mixed straight/smart quotes (`"slop categories”`, `"goals”`) | Normalize quotes during drafting |

---

## 9. Ranked List of Changes & Concrete Next Steps

### Ranked Changes (Highest Impact First)

1. **[P0] Ruthlessly triage the 65 seeds down to ~30–35 v1 records BEFORE drafting prose.**
   Use Bob's existing `status: cut` (~8 records) and `status: later` (~14 records) plus ~10 merges (Section 5 table). Right now, adding seeds is functioning as procrastination against cutting and drafting. Cutting in half is the single highest-leverage edit you can make.
2. **[P0] Resolve the direct contradictions and stale shipped-vs-future classifications.**
   Specifically: settle `agent_hijack` vs. `delete_stuff`; move shipped `%dispatch` (`remote_machines`) out of `future` into `tools`; move `bead_lifecycle` and `repos_vs_directories` out of current Artifacts into `later`/`future`; update `agents_launch_agents` and `goals` against what's shipped; acknowledge `decisions:agents-sync-publish-only` on `agent_archive`/`#fork`.
3. **[P0] Build out `How I use SASE` with one concrete end-to-end walkthrough + real numbers.**
   Unblock `^one-bob-e2e-feature` (your `bob-cli` feature showcase) and add a new zettel for it, plus 1 honest paragraph on token/dollar cost and concurrency. Without a concrete walkthrough, 30+ architectural claims feel abstract.
4. **[P1] Collapse the 10 subsections of `1. What is SASE?` into 4 thematic pillars and fix reading order.**
   Drop "Config" from `automation` (0 config records); pair `finalizers` + `host_owned_completion` and `agent_control_flow` + `%wait`; fix every section's alphabetical walk order inside `sase_blog_contents.md` (especially `turn`, `gate`, `what`, `macros`, `plan`).
5. **[P1] Rewrite the ~12 weak/hedged/non-claim seeds so every surviving record asserts a sharp, falsifiable point.**
   Convert `host_owned_completion`, `audited_artifact_reads`, `memory`, `beads_and_birds`, `breadth_and_depth`, `types_of_tokens`, `usage_limits_and_api_costs`, and `optimal_experience_not_optimal_performance` from teasers/shrugs into real claims; move `optimal_experience_not_optimal_performance` out of `close` into `what` and sequence the 3 remaining closing cards (`swes_only_build_factories_now` → `tree_shaker_not_a_jelly_maker` → `out_of_tokens`).
6. **[P1] Add three short missing beats that pre-empt smart technical skepticism.**
   (a) The Bitter Lesson / what frontier labs won't build, (b) one paragraph explaining the Python/Rust (`sase-core`) boundary plus the `src/` vs. `tests/` split of your 4.2M LOC stat, and (c) framing your isolation + gates + host-owned completion as the safety model for `--dangerously-skip-permissions`.
7. **[P2] Enforce a strict jargon budget.**
   Drop `hood`, `tale`, `toobig_split`, `bob`, and `agent_archive` as headline concepts in v1 (translate to plain English where mentioned); add a tiny 4-row vocabulary table only for the terms you genuinely reuse.
8. **[P2] Retire `sase_blog_drafts.md`, reconcile `sase_blog_contents.md`, and decide what happens to `docs/blog/posts/`.**
   Delete the stale 28-record wave checklist in `sase_blog_drafts.md` and drive drafting straight from the album's `status` tracks; sync `sase_blog_contents.md` with the triaged album; fix `skills_should_be_procedural_memories.md` (`status: draft`) and the 10 typos in Section 8.2; decide how this post replaces or links to `docs/blog/posts/structured-agentic-software-engineering.md`.

### Immediate Next Steps (Recommended Sequence)
1. **1-session triage pass (30–45 min, zero prose):** Open `sase_blog_zettel.base` (`📇 All Zettels`), apply `cut` / `later` / merges to drop active v1 `seed` records from 65 to ~30–35, flip `skills_should_be_procedural_memories` to `draft`, and resolve `agent_hijack` vs. `delete_stuff`.
2. **Reconcile the scaffold (15 min):** Delete `sase_blog_drafts.md`, rename `automation` in `sase_blog_zettel.md` (dropping "Config"), update `sase_blog_contents.md` to the collapsed 7-chapter outline in **narrative** (not alphabetical) order, and fix the `[a]`/`[b]` intro footnote markers.
3. **Add the missing anchor before drafting anything else (30 min):** Pick your `bob-cli` showcase feature (`^one-bob-e2e-feature`) and create its record note in `how_i_use_sase` (plus gather 1 concrete Neon-vs-Opus multi-provider swarm example and rough cost/concurrency numbers).
4. **Draft in high-leverage clusters using `tracks/section/*.md`:** Draft the **spine first** (`how_i_use_sase` → `not_ready` → `what` → `close`), *then* draft the 4 abstraction pillars (`macros`, `turn`+`gate`, `memory`+`plan`, `tools`+`automation`), updating each record's `status: draft` as you go. Drafting the proof (`how_i_use_sase`) and postmortem (`not_ready`) *before* the abstraction catalog naturally keeps the abstractions concrete and tight.
5. **Final pre-publish fact/link pass:** Re-run commit & line-count metrics (`src/` vs. `tests/` vs. `sase-core`), verify screenshots/GIFs (`20260616_140429.png`, `20260616_115015.png`, `20260619_214831.png`, `img/20260824_141701.png`), open the `type:poll` GitHub issues referenced in `out_of_tokens`, and wire the post into `sase.sh` cleanly alongside/replacing `docs/blog/posts/`.
