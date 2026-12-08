# Completing `^anchor-fold-cut`: Critique of Bryan's 18 Dec 8 Annotations, Codebase Fact-Checks, and Epic Plan Blueprint

> **Goal:** Help Bryan complete the `^anchor-fold-cut` task in `~/bob/sase_blog_v1_draft.md` by (1) rigorously critiquing all **18 commented annotations** on `ref/notes/sase_blog_zettel_261208` against live SASE/`sase-core`/`bob-cli` ground truth, (2) auditing the **55 uncommented (agreed) annotations** plus the newly added **74th record** for hidden conflicts and ripple effects, (3) supplying the requested **Satya Nadella quotes** and **Artifact Links / Agent Archive / Mentors / Remote Machines** factual caveats, and (4) proposing a collision-safe **epic phase graph and `decisions:` block** ready for `sase plan propose`.

---

## Executive Summary & Paradigm Shift

A full count of the 73 records captured in `ref/notes/sase_blog_zettel_261208` reveals a single coherent story behind Bryan's 18 comments — not 18 isolated tweaks:

| Dec 7 🤖 Rec Verdict | Total in Snapshot | Commented by Bryan | Uncommented (Agreed) | What Changed |
| --- | ---: | ---: | ---: | --- |
| **⚓ Anchor** | 15 | **0** (0%) | **15** (100%) | Complete agreement on all 15 anchors (plus the 74th record added after the snapshot: `example_bob_project_cancellation_fix`). |
| **📎 Fold** | 47 | **8** (17%) | **39** (83%) | 6 of the 8 comments are in `🔮 Future Work`; 2 are host/cut calls (`usage_limits_and_api_costs`, `types_of_tokens`). |
| **⏭️ Later** | 7 | **7** (100%) | **0** (0%) | **100% rejection of `Later`.** The Dec 7 triage assumed a multi-post series; Bryan now declares a **one-shot post premise** (*"There is not going to be another blog post!"*). |
| **✂️ Cut** | 4 | **3** (75%) | **1** (25%) | Only `implemented_before_the_codex_app` stays an undisputed cut; the other 3 are transformed or salvaged. |
| **Total** | **73** (+1 post-snapshot) | **18** | **55** (+1 post-snapshot) | **Zero records remain in `Later`.** |

### Five Structural Headlines

1. **The one-shot post premise is right — and creates a deliberate ~6,000-word budget trade-off.** Rescuing all 7 `Later` records plus `monorepo_tools_are_trending` and `microsoft_ceo_...` while keeping `types_of_tokens` (and the 3-part `interfaces` card) cut pushes the post from the Dec 7 target (~15 anchors / ~4,800–5,400 words) to **19 anchors + ~49 folds (~5,800–6,200 words)** under our recommended defaults (or 20–21 anchors / ~6,500+ words if every rescue becomes a standalone anchor). We keep scope bounded by turning **only 3 rescues into new anchors** (`the_prompt_composer`, `everything_is_a_plugin`, and one compact `Future Work` anchor) and folding the rest cleanly into existing hosts.
2. **Bob natively supports Bryan's `abstractions` empty-parent refactor — and the refactor exposes two empty ghost subsections (`the_agent_cli`, `plan`).** Verified in `bob-cli/docs/records.md`: a root choice with `N = 0` direct records and occupied children renders cleanly as `all in subtracks` and starts child track numbers at `1.`, `2.`, …. However, once folds move to their hosts, `the_agent_cli` (0 records) and `plan` (0 records unless `plans_that_scale` anchors) empty out; the epic must handle both explicitly.
3. **Eight disagreements / architectural forks should become explicit `decisions:` in the epic plan.** The sharpest pushbacks:
   - **No new glue record in `what`** for `sase_is_many_abstractions` (keep the new `abstractions` section, but put the transition sentence in `sase_blog_contents.md` and cut the record).
   - **Keep `🔮 Future Work` as a lean 1-anchor section right before `Conclusion`**, rather than adding a 4th anchor inside `Conclusion`.
   - **Do NOT put `monorepo_tools_are_trending` in `Conclusion`**; rewrite around Bryan's sharp VCS-agnostic-scaling argument and fold it into `Everything is a Plugin` (`automation`) — or into the lean `Future Work` anchor.
   - **Cut `interfaces` as a 3-part card, but DO NOT lose its one irreplaceable confession** (the hastily built 7-CLI adapter boundary) — salvage 1–2 sentences onto `sase_is_a_meta_harness`.
   - **Rewrite `remote_machines` for the pre-blog `^replace-remote-machines` task** (feature-flagged remote agents + unified-notification tmux jump hack), otherwise its present-tense single-TUI claim will be factually false on publish day.
   - **Serialize all epic phases touching `~/bob` and use `size: medium` + `model: @xlarge`** (not literal `size: xlarge` on every phase), preventing vault-lock/fingerprint collisions and avoiding 8–10 nested `#plan` approval gates (`sase_sizes.md`).
4. **Live codebase audits deliver ready-to-paste evidence for the hardest annotations:**
   - **Satya Nadella quotes** with exact timestamps from Bryan's own captured *The Pragmatic Engineer* transcript (especially the `49:42` "acid test" of model-agnostic sovereignty and `43:23` lock-in warning).
   - **Artifact Links** audited on live data (**52,334 rows**: 67.9% projected, 25.6% audited reads, 3.3% derived, 3.1% manual/migrated; **0** `launched` rows, **0** `prompt_prose` rows, only **41** `prompt_ref` rows, only **5** `supersedes` rows, **2,027** queued outbox rows + **25** parked, and `sase artifact doctor` >2.5 min runtime).
   - **Agent Archive & Restore** grounded in `decisions:agents-sync-publish-only` (cross-user import was deleted, not merely buggy) plus local restore fragility (`compile.rs:488`, stale-bundle re-hiding on `sase agent index gc`, 0 events in `sase revive-log`).
   - **Dedicated mobile app** fact-check: `sase_gateway` (Rust HTTP/SSE/FCM gateway in `sase-core`) and an early `sase-android` client already exist in-repo (`docs/reference/integrations/mobile-gateway.md`).
5. **Hidden catches in the 55 agreed annotations + 74th record:** `example_bob_project_cancellation_fix` (added 4 hours after the morning snapshot) must be triaged to `anchor`; `host_owned_completion` requires its agreed hack→asset claim rewrite so `finalizers` and `commit_tags` keep their host; and the Dec 7 Recs contradict themselves on whether `out_of_tokens` or `glossary_and_decisions_memory_webs` hosts `memory_and_docs_are_the_same`.

---

## Critique of All 18 Commented Annotations

Each entry below states: **(a)** the Dec 7 Rec vs Bryan's comment, **(b)** verified codebase/vault facts, **(c)** our critique (**Agree**, **Agree + Refine**, or **Disagree → Epic Decision**), and **(d)** the exact target `status`, `section`, host, and claim/note changes.

### 1. `sase_is_many_abstractions` (p. 6 · Dec 7 Rec: `✂️ Cut`)
- **Bryan's note:** Migrate this to a new root `section` choice right after `what` with no records of its own; move all 9 children of `what` under it; use its claim for a new transition record in `what`.
- **Verified `bob-cli` mechanics (`bob-cli/docs/records.md:87–95, 383–389, 409–416, 715–718`):**
  - **Fully supported.** A root choice (`parent: null`) with `N = 0` direct records and occupied subtracks is a first-class Bob construct: `[!records]` sums descendant counts and omits only empty *subtrees*; the parent track renders `all in subtracks` with no empty-track teaching sentence; `numbered: true` starts child sections cleanly at `1.`, `2.`, … instead of mixing direct records and child subsections in the same counter.
  - `bob albums update` executes `choice.add` + `choice.set` (`parent: abstractions`) + `choice.move` atomically in one JSON envelope; `bob albums sync` moves the child track files from `tracks/section/what/<child>.md` to `tracks/section/abstractions/<child>.md` in one guarded transaction.
- **Critique — SPLIT VERDICT (Strong Agree on the new section; Disagree on the new transition record → Decision `abstractions_transition_record`):**
  - **Agree on splitting `what`:** Today `what` holds 50 of 74 records (68% of the album) and mixes thesis beats (`SASE Is a Meta-Harness`, `Mayor vs Cockpit`) with the 9 deep-dive abstraction subsections. Adding a root `abstractions` choice (`🧩 Core Abstractions`, description: *"The building blocks SASE layers on top of coding agent CLIs, from prompt macros to the TUI."*) immediately fixes the hierarchy, index readability, and track numbering.
  - **Disagree on creating a new transition record in `what`:** `"SASE is an aggregate of useful abstractions. The sub-sections below each describe one of these abstractions."` fails the album's own `claim` rule (*"stated as an assertion a reader could dispute"*). Making a *new* record for 1–2 sentences of table-of-contents glue also creates an awkward status dilemma: it cannot be an `anchor` (100–300 words for a bridge!), and as a `fold` it would have no natural host except awkwardly hanging off `mayor_vs_cockpit` or `sase_is_a_meta_harness`. Put the transition sentence directly in `sase_blog_contents.md` (end of `## 1. What is SASE?` / lede of `## 2. Core Abstractions`) plus the new choice's `description:`, and mark `sase_is_many_abstractions` as `status: cut`. (If Bryan still wants a card as a dictation reminder, repurposing `sase_is_many_abstractions` in place as `status: fold` in `what` is strictly cleaner than cutting it and minting a duplicate record.)
- **Ripple effect caught:** After folds move to their hosts, `the_agent_cli` (0 records) and `plan` (0 records unless `plans_that_scale` anchors) become empty children under `abstractions` (leaving two-line `No zettels yet` stubs in the track). Handled via Decision `artifacts_and_empty_sections`.

---

### 2. `the_prompt_composer` (p. 9 · Dec 7 Rec: `⏭️ Later`)
- **Bryan's note:** Reject `Later` — definitely discuss the prompt composer, update it with the features to cover, probably move to `"TUI and Telegram"` (`tui`), and mention macro LSP support (`sase-nvim`) somewhere (maybe this section).
- **Verified codebase reality (`docs/reference/tui/prompt-input.md`, `docs/reference/macros/cli-and-editor.md`, `sase-core/crates/sase_macro_lsp`):**
  - **Shipped Prompt Composer highlights worth citing:**
    1. Full **Vim modal editing** (`INSERT` / `NORMAL` / `VISUAL` / `V-LINE`) with mode-colored native cursors and `Ln, Col` readout.
    2. **Layered Markdown + SASE syntax highlighting** (`#macros`, `%directives`, `/skills`, typed argument hues, underline diagnostics for unknown/duplicate/wrong-type kwargs) plus gold `TODO:` markers with a stack-wide `TODO N` pill and submit-confirmation guard.
    3. **Raw `<placeholder>` inputs** (`g<` / `Ctrl+G <` fill mode, submit-time Prompt Inputs panel, `Ctrl+L` keep-literal toggle, `gX`/`gL` extraction into reusable or frontmatter-local macros with automatic input inference).
    4. **Multi-pane prompt stacks** (`g-` / literal `---` for launching parallel agents from one composer, stack-global `/` search with count pill).
    5. **Live targeted editing of macros, memory notes, and skills** (`gd` under cursor, double-border clean/dirty/conflict state, `gw` redirects straight to chezmoi sources, follow-up modal offers commit/push/`sase memory init`/`sase skill init`).
    6. **Completion, stashes, and pickers:** `Ctrl+T` structured/word/next-word ghost completion, `Ctrl+R` fuzzy file finder, `Tab` snippet tabstops, `Ctrl+S` / `Ctrl+G s` / pinned stashes `Ctrl+G S`, `Ctrl+K` project-scoped history, `Ctrl+G D` Launch Target (`%dispatch`), `Ctrl+G G` / `Ctrl+G m` Memory/Glossary panel.
  - **Macro LSP & `sase-nvim` (`sase lsp`):** Backed by the Rust `sase_macro_lsp` crate in `sase-core` over stdio (completion, hover, diagnostics, go-to-definition for macros, snippets, and `glossary` semantic tokens underlined in `sase-nvim` via `SaseGlossaryTerm`). Footprint shows `cli:lsp` has **0 recorded uses** (`recency_none=2`) — which makes Bryan's own quote in `~/bob/sase_blog.md:134–136` hilarious and true: *"Goal #1: make editor support for xprompts awesome with LSP. Goal #2: make the prompt input widget so fucking awesome that using any other editor for agent prompts is unthinkable."*
- **Critique — AGREE + REFINE (Promote to Anchor in `tui`, rewrite claim, fold `sase lsp` / `sase-nvim` in here):**
  - Under the one-shot post premise, the Prompt Composer is one of SASE's most original, tangible features and gives `🎮 TUI and Telegram` real weight.
  - **Required claim rewrite:** Replace the shrug (*"I've spent a lot of time polishing the prompt composer... Maybe too much time?"*) with a real assertion: *"Once prompts carry macros, directives, `<placeholder>` inputs, and multi-agent stacks, a chat box isn't enough — SASE embeds a Vim-modal prompt IDE with syntax diagnostics, live macro editing, stashes, and a shared Rust LSP (`sase lsp` / `sase-nvim`) for external editors."*
  - **Why `sase-nvim` / `sase lsp` belongs right here:** The two-goal quote from `sase_blog.md` ties `sase lsp` / `sase-nvim` directly to the Prompt Composer as a punchline about why Bryan built an LSP and then made the in-TUI composer so rich he rarely needs it.
  - **Target:** `status: anchor`, `section: tui` (moved `macros → tui`), with the verified feature checklist and two-goal quote added to `## Notes`. (Pairs with #11 under Decision `tui_anchor_budget`.)

---

### 3. `microsoft_ceo_thinks_model_agnostic_architecture_is_good` (p. 11 · Dec 7 Rec: `✂️ Cut`, Alt: `📎 Fold → SASE Is a Meta-Harness`)
- **Bryan's note:** Go with the `"Alt"` suggestion; search hard for one or more appropriate quotes so he doesn't need to hunt for them.
- **Verified source & verbatim quotes (found directly in Bryan's own vault capture `ref/blogs/software_engineering_after_code_becomes_cheap_with_satya_nadella`, *The Pragmatic Engineer* with Gergely Orosz, Nov 16, 2026, `https://open.spotify.com/episode/5ygCxO9NxH38Ns7ghTBDDm`):**
  1. **Best primary quote — The "Acid Test" of Model-Agnostic Sovereignty (`49:42–50:15`, *Owning your AI infrastructure*):**
     > "How are you making sure your context is separate from the models and you're using multiple models? Your harness is separate from the context and the models because that, I think, is the only way you can assure yourself that you can replace any model. In fact, my acid test for that is you should be able to replace any model and still hill climb on an eval that's your private eval. If you can't do that, then you have to ask yourself, how are you a sovereign firm? That means you do not have control of your own output."
  2. **Punchiest short quote — Coupled-stack lock-in warning (`43:23–43:54`, *Open models*):**
     > "If you really got your harness, your model, your memory and all coupled, how would you ever get out? Right? In fact, what are you doing and what do you own versus what is owned by the model? Because the model will basically collapse into it everything it sees."
  3. **Supporting architectural quote — The decoupled four-layer stack (`45:51–46:56`, *Owning your AI infrastructure*):**
     > "So you have a harness, you can use multiple models as endpoints. You can have your context layer that is completely separate, right? Your memory and context is yours then... Oh, by the way, the action space with all the plugins and skills and connectors, right? All separate from any given model... So I think a good sort of classic middle-tier platform is emerging even for model-first development where you're not just captured."
  4. **Bonus quotes from the same episode useful on OTHER anchors if desired:**
     - *For `Research Swarms` / `Multi-provider Swarms` (`16:43–17:27`):* "There's so much to be said about having a separate model family... how do you use a critique to ensure that one model family's challenge doesn't become your challenge?"
     - *For `Mayor vs Cockpit` / `Host-owned Completion` (`50:22–50:55`):* "Right now we're getting more and more capable and less and less reliable, which is the most dangerous place to be in. And so that means you have to separate out architecturally authority from intelligence."
- **Verification caveat:** The vault `source.md` is an automated transcript (other spots contain minor ASR glitches like "Gurge" / "clock code"). Add `[VERIFY AUDIO @ 49:42 / 43:23]` so Bryan listens to the 20-second clip before publishing verbatim quotation marks.
- **Critique — STRONG AGREE:** Matches Bryan's own Playbook fold archetype (*"Proof / citation: Nadella quote inside `sase_is_a_meta_harness`"*).
- **Target:** `status: fold`, `section: what` (moved `the_agent_cli → what`), host: `sase_is_a_meta_harness`. Rewrite `claim:` from the TODO into a real claim: *"Decoupling harness, memory, and action space from any single model vendor is how you keep control of your own output — Satya Nadella's 'acid test' is replacing any model and still hill-climbing on your own evals."* Store quotes + timestamps + Spotify URL in `## Notes`.

---

### 4. `usage_limits_and_api_costs` (p. 11 · Dec 7 Rec: `📎 Fold → The Machine Is the Bottleneck`)
- **Bryan's note:** Probably fold this into `SASE Is a Meta-Harness`, right?
- **Verified codebase reality:** SASE tracks subscription usage windows / rate-limit cooldowns across multiple wrapped CLIs (plus active epic `sase-n4: Auto-disable LLM providers on usage-limit errors` and weighted fallback in `model_alias_pools`). The Dec 7 triage itself already listed *"usage-window steering"* as one of `sase_is_a_meta_harness`'s core bullets!
- **Critique — AGREE + REFINE:**
  - Bryan's instinct is better than the Dec 7 Rec here. Displaying usage windows and steering/retrying around provider quotas is an **Agent-CLI / multi-provider wrapper** concern that sits naturally beside `model_alias_pools`, `auto_retry_agent_failure`, and `agent_cli_installs_and_updates` inside `SASE Is a Meta-Harness`.
  - Meanwhile, `The Machine Is the Bottleneck` does **not** need to host this record to keep Bryan's bolded **scarcity-triad sentence** (*"tokens cap my month, the machine caps my hour, attention caps everything"*) — leave a 1-line note on `the_machine_is_the_bottleneck` keeping that sentence as a cross-reference between `SASE Is a Meta-Harness` and `Out of Tokens`.
  - **Accuracy check on claim:** Verify before publish day whether live dollar API-cost counters ship in the TUI alongside subscription usage-window indicators; narrow wording to *"usage limits (and API spend where exposed)"* if dollar metering isn't live.
- **Target:** `status: fold`, `section: what` (moved `the_agent_cli → what`), host: `sase_is_a_meta_harness`.

---

### 5. `artifact_links` (p. 18 · Dec 7 Rec: `⏭️ Later`)
- **Bryan's note:** Transform to cover the parts of artifact links that **do** work (e.g., links to/from plan files and agent sidecar files), plus add a disclaimer listing the parts that seem unused, broken, or partially implemented.
- **Verified live codebase & data audit (`sase artifact link list -l 0 -j`, `docs/reference/artifact-links.md`, `decisions:machine-link-writes-off-primary`, `~/bob/sase_art_links.md`, audited 2026-12-08):**
  - **What DOES work (52,334 live links in `sase`):**
    1. **Computed projections (`35,545` rows — 67.9%):** `agent implements bead` (`13,232`), `stitch produced-by agent` (`9,782`), `agent awaits bead` (`7,884`), `stitch implements bead` (`3,860`), `bead produced-by agent` (`787`) — automatically projected from commit trailers (`SASE_AGENT`/`SASE_BEAD`), bead metadata, and `%wait(bead=…)`.
    2. **Audited reads (`13,390` rows — 25.6%):** `sase artifact read` records `agent read bead` (`8,835`), `agent read research` (`3,268`), `agent read plan` (`1,089`), `agent read file` (`197`).
    3. **Deterministic derived links (`1,743` rows — 3.3%):** `plan implements bead` (`1,236`), `agent cites plan` (`293`), `research derives-from research` (`214`, research-swarm sibling lineage).
    4. **Managed Markdown tables & TUI browsing:** Managed `## Links` (top) and `## Referenced By` (bottom) tables rendered into plan, research, and agent sidecar files via hidden host-owned clones (`decisions:machine-link-writes-off-primary`), plus the TUI `$` link rail, Links panel, `RECORD → Links` card, and 32-hop `Ctrl+O` cross-tab jump trail.
    5. **Deliberate manual / migrated links (`1,615` rows — 3.1%):** `bead related bead` (`983`), `bead related file` (`338`), `plan derives-from research` (`22`), transient `links:` frontmatter inlet in `sase plan propose`.
  - **What is UNUSED, BROKEN, OR PARTIALLY IMPLEMENTED (ready-to-use disclaimer inventory):**
    1. **`launched` relation (`job → agent`) has 0 rows (`0 / 52,334`)** despite being one of the 9 closed-registry relations.
    2. **`prompt_prose` origin has 0 rows and `prompt_ref` (`cites`) has only 41 rows (`0.08%`)** — live prompt-citation tracking barely fires compared to header backfill.
    3. **Hand-authored semantic edges are tiny:** `manual` is 2.4% of rows (overwhelmingly `related`), with only **5 `supersedes` links in the entire repo** — meaning `sase artifact read`'s supersession warning and prompt-time one-hop `(linked: …)` expansion (`implements` / `derives-from` / `supersedes`) rarely trigger from manual authoring.
    4. **Outbox congestion:** `~/.sase/projects/gh_sase-org__sase/artifact-link-outbox.jsonl` currently has **2,027 queued events** waiting on durability receipts (plus **25 parked** in `artifact-link-outbox-parked.jsonl`).
    5. **Operational weight & open gaps:** `sase artifact doctor` failed to finish within 2.5 minutes on the 52K-link store; the dual storage/cutover machinery (frozen legacy `links/` + immutable `link-events/v1/` + `STORE.json` fleet fences + hidden-clone write lanes to stop primary sidecar dirt) carries heavy complexity for a graph that is 93.5% computed projections and read logs; and `~/bob/sase_art_links.md` still has 5 blocked tasks (stale Research artifact tab bug, `#research_swarm` lead not systematically linking prior research, `.sase/artifacts/` path unification, post-commit `sase artifact create` hook).
- **Critique — AGREE on rescue & transformation; choose host carefully (Decision `artifacts_and_empty_sections`):**
  - Replace the non-claim (*"Artifact links (including agent links) are immature, but essential I think"*) with a real, honest claim: *"Typed artifact links automatically stitch plans, beads, commits, research reports, and agent sidecar pages into browsable Markdown tables and a TUI jump rail — though in practice 93%+ of the graph comes from computed projections and audited reads, while manual authoring, job-launch links, outbox durability, and `doctor` performance remain rough."*
  - **Recommended host:** `status: fold` → **`Host-owned Completion`** (`section: project`), right beside `commit_tags` (because `Host-owned Completion` is the lightest technical anchor at only 2 folds and owns the commit-trailer provenance that generates most of those 35.5K projected links!).
  - **Alternative (in Decision `artifacts_and_empty_sections`):** If Bryan wants `🎨 Artifacts` (`plan`) to survive as its own subsection under `abstractions` (and relieve `Plan Mode is a Gate`'s 8-fold load), promote `plans_that_scale` to Anchor in `plan` and fold `artifact_links` + `beads_and_birds` + `bead_lifecycle` into it.

---

### 6. `bead_lifecycle` (p. 19 · Dec 7 Rec: `⏭️ Later`)
- **Bryan's note:** Assume there will be no other blog post; keep this and fold it somewhere beads are discussed as a disclaimer / future-work note.
- **Verified codebase reality (`sase_beads.md`, `sase_sizes.md`):** SASE already ships a structured bead state machine (`open` → `ready` → `TaskTriage` gate / `snoozed` → `claimed` → `in_progress` → `closed`, typed `task(<slug>)`, `+1` corroboration promoting `open` → `ready`, required `--size`). What is genuinely unresolved is the **end-to-end triage & auto-launch policy**: which external events/jobs create beads vs launch agents (`sase_pre_blog#^jobs-create-beads`), how stale/duplicate beads decay, and when a bead can safely auto-launch an agent without human `TaskTriage` (directly linking to #14 `Bob Task Events`).
- **Critique — STRONG AGREE (1–2 sentence disclaimer fold):**
  - **Target:** `status: fold` → **`Plan Mode is a Gate`** (`section: gate`, moved `plan → gate`), placed directly after the `beads_and_birds` / `plans_that_scale` bead sentences (or into `plans_that_scale` if Decision `artifacts_and_empty_sections` promotes it).
  - **Claim refinement:** Narrow from vague *"needs to be thoroughly designed in v2"* to *"SASE's bead store tracks work states cleanly, but end-to-end bead triage — deciding when a bead decays, deduplicates, or auto-launches an agent without human review — still needs a thorough v2 design."* Cross-link `bob_task_events`.
  - **Fold-load warning:** Putting `bead_lifecycle` on `Plan Mode is a Gate` brings that anchor to **8 folds** (the heaviest in the entire essay). Either keep `gate_answers_carry_inputs` + `a_gate_is_an_or_of_ands` to 1 clause each, or adopt the alternative in Decision `artifacts_and_empty_sections` (`plans_that_scale` as Anchor in `plan`, dropping `gate` to 5 folds).

---

### 7. `repos_vs_directories` (p. 20 · Dec 7 Rec: `⏭️ Later`)
- **Bryan's note:** Important design decision I had to make — probably fold it in somewhere.
- **Verified codebase reality (`docs/reference/upgrading/configuration.md:82–96`, `docs/reference/work-units/bead-storage.md:15–67`):**
  - **Major claim-staleness catch!** The existing claim is written as a future wish (*"should be configurable... choice between sidecar repos and artifact directory should also be configurable by each project"*). In reality:
    1. SASE **already ships** configurable sidecar repos (`repos.sidecar.builtin` for `plans`, `beads`, `agents`, `attachments`, `attachments-private`, plus `repos.sidecar.custom` for `research`, etc.) checked out under gitignored `sase/repos/<role>`.
    2. SASE **removed** the old per-project storage toggle (`sdd.storage` / `sdd.version_controlled`) — today the workspace provider selects the layout (`bare_git` uses in-tree `sdd/beads/`; `sase-github` uses split sidecar repos `<owner>/<repo>--plans`, `<owner>/<repo>--beads`, etc., while restoring local-sidecar opt-in is parked in `sase_post_blog.md:52`).
    3. **Why the decision matters:** Separating plans, beads, research, and agent archives into **dedicated sidecar git repos** instead of directories inside the main repo keeps 10 concurrent agents from polluting the main `git log`, isolates hot bead write-locks from plan commits (`--beads` split from `--plans`), and lets private attachments mirror primary repo visibility — at the steep cost of managing multiple GitHub repos, nested `sase/repos/` checkouts, and hidden-clone sync machinery.
- **Critique — AGREE + REQUIRED CLAIM REWRITE:**
  - **Target:** `status: fold` → **`The Machine Is the Bottleneck`** (`section: project`, moved `plan → project`), placed directly beside **`One Workspace Per Agent`** (which already introduces `sase/repos/` and the GitHub/infra cost!).
  - **Why this host wins:** Once `usage_limits_and_api_costs` moves to `SASE Is a Meta-Harness`, `The Machine Is the Bottleneck` has a clean 4-fold budget (`one_workspace_per_agent`, `repos_vs_directories`, `every_command_is_a_record`, `remote_machines`) — all about workspace/repo/compute infrastructure trade-offs. Rewrite the claim into present-tense design-decision voice.

---

### 8. `monorepo_tools_are_trending` (p. 21 · Dec 7 Rec: `✂️ Cut`)
- **Bryan's note:** Good fit for Future Work or Conclusion; important to emphasize being VCS-agnostic and thinking about scaling much sooner because small teams (or even a single individual) grow codebases very large very fast when agents write the code.
- **Verified vault evidence:**
  - **Harjot Gill** (`ref/blogs/software_factories_and_code_reviews_with_harjot_gill`, timestamp `18:44–19:35`): *"The way Netflix, Facebook used to ship with thousands of engineers and the kind of tooling they needed, like all the way from the process on merge queues and everything... teams of 30, 40 people if they use the agents in the right way... they're going to ship as much as Facebook."*
  - **Satya Nadella** (`ref/blogs/software_engineering_after_code_becomes_cheap_with_satya_nadella`, timestamp `21:45–22:16`): *"Suddenly all these coding agents showed up at work at GitHub and the scale has gone through the roof... so therefore we have to fundamentally change the entire Git protocol, the storage system."*
  - **SASE's own receipt:** ~1 user, ~19K commits, ~4.2M lines of Python + Rust in under a year (and `sase_post_blog#^cyan` exploring a CitC/Scion-inspired agent-native VCS).
- **Critique — AGREE WITH THE NEW ARGUMENT; DISAGREE WITH PLACING IT IN `Conclusion` (Decision `monorepo_vcs_placement`):**
  - The Dec 7 swarm voted `4C 1L` because the *old* claim was a generic forecast disconnected from SASE. Bryan's comment turns it into a genuinely strong, SASE-proved thesis!
  - **Why NOT `Conclusion`:** `Conclusion` already has 3 cohesive philosophical/emotional beats (`SWEs Only Build Factories Now`, `Tree Shaker Not a Jelly Maker`, `Out of Tokens`). Inserting a VCS-architecture argument into Conclusion breaks the ending's momentum.
  - **Recommended placement (default in Decision `monorepo_vcs_placement`):** Rewrite the claim (*"When agents write the code, even a solo project hits monorepo-scale VCS pain far sooner than headcount predicts (~19K commits and ~4.2M lines for ~1 user), which is why a software factory has to stay VCS-agnostic rather than hard-coding GitHub."*), and **`status: fold` → `Everything is a Plugin`** (`section: automation`, moved `project → automation`) — explaining *why* making VCS/workspaces pluggable (`sase_vcs` / `sase_workspace`) isn't over-engineering!
  - **Alternative:** Fold into the lean **`Future Work`** anchor (pairing with `sase_post_blog#^cyan` and next-gen agent VCS tooling). Either way, attach the Harjot Gill (`18:44`) and Nadella (`21:45`) timestamps to `## Notes`.

---

### 9. `everything_is_a_plugin` (p. 23 · Dec 7 Rec: `⏭️ Later`)
- **Bryan's note:** We need to talk about SASE's plugin architecture; users need to know about `sase-github` as a practical matter; there is not going to be another blog post!
- **Verified codebase reality (`docs/reference/integrations/plugins.md`, `decisions:plugin-commands`):**
  - **13 entry-point groups:** `sase_vcs`, `sase_workspace`, `sase_llm`, `sase_macros`, `sase_config`, `sase_artifact_refs`, `sase_file_hooks`, `sase_finalizers`, `sase_task_types`, `sase_dispatch`, `sase_commands`, `sase_pager_history`, `sase_plugin_manifest`.
  - **Core vs plugins:** Core `sase` ships `bare_git`, 7 built-in LLM adapters (`agy`, `claude`, `codex`, `grok`, `muse`, `opencode`, `qwen`), and `plan` refs.
  - **Practical GitHub install reality:** GitHub PRs/workspaces/issues live in `sase-github` (`uv tool install "sase>=0.18" --with sase-github` or `sase plugin install github` / Admin Center Updates tab `#`).
  - **Zero-infra registry:** GitHub repository topic `topic:sase--plugin` queried via `gh api` (`sase plugin list`).
  - **Other official packages & accuracy fix:** `sase-research-artifacts` (research macros/refs/file hooks) and `sase-listen` (`sase_commands: listen` per `decisions:plugin-commands`) are Python entry-point plugins; **`sase-telegram` (CLI job scripts) and `sase-nvim` (Neovim files, not in the `topic:sase--plugin` catalog) are companion packages, NOT pluggy entry-point plugins!** The current claim inaccurately groups Telegram as a pluggy plugin and must be corrected.
- **Critique — STRONG AGREE (Promote to Anchor in `automation`!):**
  - Bryan is completely right: without a follow-up plugin post, readers need to understand the core-vs-`sase-github` split and the 13-entry-point / `topic:sase--plugin` model.
  - **Bonus structural win:** Making `Everything is a Plugin` a compact (~150-word) **Anchor** in `⚙️ Config, Plugins, and Services` (`automation`) keeps that subsection alive under `abstractions`, naturally re-homes **`Five Layers of YAML`** (*"A plugin is mostly a config layer"*) from `Mayor vs Cockpit` back into `automation`, and gives rewritten **`Monorepo Tools are Trending`** (VCS-agnostic scaling) its sharpest home!
- **Target:** `status: anchor`, `section: automation`, rewritten claim fixing the Telegram/pluggy inaccuracy; hosts `five_layers_of_yaml` and (under our default) `monorepo_tools_are_trending`.

---

### 10. `mentors` (p. 24 · Dec 7 Rec: `⏭️ Later`)
- **Bryan's note:** These should be mentioned somewhere, just with a major warning/disclaimer.
- **Verified codebase & vault reality (`ref/chat/mentors_zettel_record`, `ref/blogs/solving_code_review_at_anthropic`, Footprint):**
  - ~10K LOC (~5.4K code + ~4.5K tests, ~234 commits) still ships at HEAD (`src/sase/config/mentor.py`, `mentor_checks` job).
  - **Dormant with receipts:** Bryan deleted his `gotchas` and `complete` mentor profiles on 2026-08-09 (`21da671e2b`); **0 configured profiles**, **0 uses across all 14 mentor surfaces** in `sase footprint`, and **0** `MENTORS:` entries in archived Patches.
  - **Why Bryan turned them off:** On Addy Osmani's *How the Claude Code team does code review* (`^h-dcac62073a6d`), Bryan highlighted *"Noise costs more when the author is an agent. A person can wave off a nit in seconds. An agent fixes it, which means another commit and another round of review"* and wrote: **"This feels like the problem I was having with mentors."** Compounded by moving SASE dev to direct trunk commits, and moving surviving `gotchas` rules *upstream* into Core Memory (where the SASE paper's ATME "mentorship-as-code" belonged all along!).
- **Critique — STRONG AGREE, WITH HOST REFINEMENT (Decision `mentors_section_host`):**
  - Do **not** leave a turned-off, dormant feature in `⚙️ Config, Plugins, and Services` with a giant warning box — that makes the core-abstractions tour feel broken.
  - Instead, **move `section: automation → not_ready` and `status: fold` → `AI Slop`** (the exact section converged on by the Dec 4 `mentors_zettel_record` swarm!). There, `Mentors` becomes the **single strongest exhibit in `🛑 Why SASE is still NOT ready?`**: concrete proof of `ai_slop`'s *"unused features"* category (~10K dormant LOC caught by `sase footprint`), concrete proof of the Anthropic review-noise lesson, and a crisp bridge back to Core Memory!
  - **Required claim rewrite:** *"Mentors are SASE's automated code reviewers — profile-matched background agents that leave structured review comments for me to accept or reject one by one — and I eventually turned them off because review noise costs more in an agentic loop."*

---

### 11. `decks_cards_and_blocks` (p. 24 · Dec 7 Rec: `⏭️ Later`)
- **Bryan's note:** Zoom through the coolest features of the TUI's `"Agents"` tab — Decks/cards/blocks probably qualify, right? Also talk about `sase-telegram`, noting it is not ideal and a dedicated mobile app is preferred (and planned).
- **Verified codebase reality (`docs/reference/tui/agent-statuses.md:284–470`, `agents-main-deck.md`, `agents-deck-panels.md`, `docs/reference/integrations/mobile-gateway.md`):**
  - **Yes, Decks / Cards / Blocks qualifies — as a UI navigation model, NOT as a wire-format RFC!** The shipped Agents-tab highlights worth zooming through:
    - **5 Decks:** `Main` (`Context` + `Reply`/`Output`), `Files` (diffs & extra files), `Tools` (`⚒ Runs` ToolRun ledger + cross-provider normalized `LLM Calls`), `FINAL` (`⊛ FINAL` finalizers), and `RECORD` (`≡ RECORD`: Lifecycle, Provenance, Relations, Links).
    - **Adaptive layout & splits:** Automatically renders `spread` (one scrollable document) when content fits within `1.5×` viewport height, or `paged` (`Ctrl+J`/`Ctrl+K`) when tall (`P` cycles, `B` locks); `\` and `|` create up to 3-pane splits (7 geometries); `Z` zooms full-width; `Ctrl+S` collapses the left list into a fixed 22-cell Node Rail; `z` keymaps (`za`/`zA`/`zz`/`zZ`) fold metadata and lanes.
    - **Card Blocks (accuracy scope!):** The third tier (`deck → card → card block`, `(`/`)`, newest-block landing + arrival dots) applies specifically to **session `Reply` cards** (one block per turn) and the Tools deck's **`⚒ Runs` card** (one block per ToolRun) — **not** every card.
    - **Other standout Agents-tab features:** Sticky identity header with `RAW PROMPT` card (`d`), bottom Jump panel (`0–9` direct jump to turns/clans/neighbors), structured Boolean search (`/`), `,X` undo-a-premature-Enter, `,r` multi-repo agent revert, `,a` Archive.
  - **Mobile fact-check (`sase-telegram` vs dedicated mobile app):** `sase-telegram` runs via AXE job scripts (`sase_job_tg_inbound`/`sase_job_tg_outbound`). Crucially, a dedicated mobile app isn't merely "planned" on paper: SASE **already ships a Rust workstation mobile gateway (`sase_gateway` in `sase-core`, `sase mobile gateway start`, SSE + FCM push hints) and an early `sase-android` MVP** (`docs/contribute/mobile-mvp-runbook.md`). Say *"a dedicated mobile app is preferred — and a Rust mobile gateway (`sase_gateway`) + early Android client is already underway to replace Telegram"* (or keep it high-level as *"planned / early prototype underway"*).
- **Critique — AGREE WITH REFRAME + ANCHOR-BUDGET CHECK (Decision `tui_anchor_budget`):**
  - **Reframe the claim:** Drop the dry serialization RFC language (*"efficiently store and transmit this data (TUI <-> TUI? Web server?)"*) and rewrite it around the visual Agents-tab drill-down model + Telegram-to-mobile honesty.
  - **Recommended status (default in Decision `tui_anchor_budget`):** `status: fold` → **`Why a TUI?`** (`section: tui`), paired with **`The Prompt Composer`** as the second `tui` anchor. Keeping `tui` at **2 anchors** (instead of 3) prevents the UI section from outweighing Gates, Memory, or Macros, while turning `Why a TUI?` from a short justification beat into a rich visual payoff (*why a TUI → Agents-tab decks/cards/blocks + `z`-folding + splits → Telegram stopgap & dedicated mobile app*).
  - **Alternative:** Promote `Decks, Cards, and Blocks` (retitled *The Agents Tab: Decks, Cards, and Blocks*) to a 3rd `tui` anchor (~250 words) if Bryan wants a dedicated screenshot-heavy Agents-tab walkthrough.

---

### 12. `types_of_tokens` (p. 26 · Dec 7 Rec: `📎 Fold → Research Swarms`, Alt: `✂️ Cut`)
- **Bryan's note:** We can probably just cut this, right?
- **Critique — STRONG AGREE (`status: cut`):** Zero notes, zero per-type policy or cost data, and `🔍 How I use SASE` already has two strong anchors (`Research Swarms` + `Example: Bob Project Cancellation Fix`) plus 3 rich folds (`what_came_before`, `multi_provider_swarms`, `areas_of_responsibility`). Clean cut that recovers word budget for the rescued `Later` cards.
- **Target:** `status: cut` (no section move needed; fits cleanly in the "easy notes" phase!).

---

### 13. `agent_archive` (p. 28 · Dec 7 Rec: `📎 Fold → Agents Are Single-Turn`, Alt: `✂️ Cut`)
- **Bryan's note:** Fold as recommended, but add a disclaimer about agent restore not working correctly in many cases.
- **Verified codebase reality (`decisions:agents-sync-publish-only`, `docs/reference/tui/files-and-preview.md:12–75`, `docs/reference/tui/agents-tab.md:355–362`, `sase-core/crates/sase_core/src/agent_archive/corpus/compile.rs:488`):**
  - Three distinct facts make the disclaimer razor-sharp instead of vague:
    1. **Cross-user / cross-machine import was deliberately deleted**, not just broken (`decisions:agents-sync-publish-only`, epic `sase-ws`). The `agents` sidecar is **publish-only** (prompts, agent/family pages, provenance outward); the claim's parenthetical *"(including agents run by different users)"* MUST be removed or explicitly marked retired.
    2. **Local Archive browsing & forking works** (`,a` opens the searchable Rust-backed `in:archive` corpus with full decks, chat open, and `#fork`).
    3. **Local restore-to-inbox (`Enter → Restore` / `!R`) is genuinely fragile:** a row is only `restorable` when `durably_revivable != 0` AND its dismissed bundle under `~/.sase/dismissed_bundles/` exists and parses (`compile.rs:488`); lingering revived bundles previously caused `sase agent index gc` to **re-hide revived agents** (`agents-tab.md:355–362`); deferred prompt archives can fail with `missing chat.md`; and local `sase revive-log` shows **0 recorded events** (`cli:agent.archive.rebuild-index` = 0 uses in Footprint).
- **Critique — STRONG AGREE + REQUIRED CLAIM REWRITE:**
  - **Target:** `status: fold`, `section: turn` (moved `future → turn`), host: `agents_are_single_turn`.
  - **Rewritten claim:** *"Dismissed local agents move into a searchable Archive (`,a`) for inspection and `#fork`, while an agents sidecar publishes prompts and provenance outward — though restoring archived agents back into the live inbox still breaks in many cases, and cross-user import was deliberately deleted (`agents-sync-publish-only`)."*

---

### 14. `bob_task_events` (p. 28 · Dec 7 Rec: `📎 Fold → Research Swarms`, Alt: `⏭️ Later`)
### 15. `files_not_tracked_by_a_vcs` (p. 29 · Dec 7 Rec: `📎 Fold → Host-owned Completion`, Alt: `⏭️ Later`)
### 16. `goals` (p. 30 · Dec 7 Rec: `📎 Fold → Research Swarms`, Alt: `⏭️ Later`)

*(Analyzed together because Bryan explicitly linked all three around one shared `"Future Work"` anchor proposal!)*

- **Bryan's notes:**
  - **`Bob Task Events`:** Very important future direction — lately many launches are just asking agents to work Obsidian tasks; integrating GTD/Obsidian with beads (+ establishing when/how beads auto-launch agents) enables auto-launching from tasks. Doubts folding into `Research Swarms`; asks if `Conclusion` should have a `"Future Work"` anchor record.
  - **`Files Not Tracked by a VCS`:** Related to `Bob Task Events` and should be mentioned next to / inside that prose.
  - **`Goals`:** Again, maybe in a `"Future Work"` anchor record in the `Conclusion` section?
- **Verified codebase reality across all three:**
  1. **`Bob Task Events` (`docs/reference/work-units/bead-mirroring.md`, `~/bob/sase_pre_blog.md:73`):** `external_issue_mirror` (`sase bead sync-external`) **already ships** (9,702 automation ticks on the 15-minute `external_mirror` routine, though flagged as unstable in `sase_pre_blog.md:73`) and mirrors GitHub issues into `small`/`open` task beads — never `ready`, so it doesn't flood `TaskTriage`. Treating Obsidian/Bob GTD tasks as another external tracker + formalizing bead-to-agent auto-launch + writing goal/research evidence back as Obsidian task sub-bullets (`sase_goals.md:17`) is genuinely unbuilt and genuinely compelling!
  2. **`Files Not Tracked by a VCS` (`docs/reference/config/artifacts.md:98–133`, `sase_artifacts.md`):** **Nuance needed so the post doesn't understate what already ships!** SASE already ships launch-time `@file:<path>` snapshotting into `.sase/artifacts/pool/` with allow-listed `artifact_refs.file.roots` glob exclusions (`!private/**`) AND manual explicit snapshots via `sase artifact create`. What is **still missing** — and directly blocks the `Bob Task Events` vision! — is **automatic read-time snapshotting** (with private-file access control) when an agent discovers and reads non-VCS files mid-turn (like `~/bob/*.md` vault notes or local transcripts).
  3. **`Goals` (`docs/reference/work-units/goals.md`, `decisions:goal-ledger`, `decisions:goals-host-binds`, Footprint):** **Nuance needed here too!** The Rust **Goal Ledger** (`sase goal new/list/show/edit/drop/reopen/merge`, `goal:<id>`, `@goal:<id>` citations, `goals/` inside the beads sidecar) **already ships** (`cli.goal`: 4 of 28 surfaces used in 30d, 0 in 7d). What remains **Future Work** (`goals.md:97–101`) is **deterministic host binding of every LLM turn to a goal** (`decisions:goals-host-binds` is an accepted invariant, not yet wired end-to-end), agent claims with verification, local drafts, the TUI Goals tab, and the attention cutover — plus Bryan's distinctive thesis that SASE goals span both tiny single-question tasks and multi-month projects (outliving epics and feeding evidence back to `Bob Task Events`).
- **Critique — STRONG AGREE ON GROUPING ALL THREE INTO ONE COMPACT `"Future Work"` ANCHOR; DISAGREE ON MOVING THAT ANCHOR INSIDE `Conclusion` (Decision `future_work_placement`):**
  - **Agree on NOT folding `Bob Task Events` into `Research Swarms`:** Bryan is 100% right — `Bob Task Events` + read-time external-file snapshots + host-bound `Goals` form **one tight, coherent vision** ("closing the loop from human GTD tasks → beads → auto-launched agents → verified goal outcomes → task sub-bullets, with private non-VCS file snapshots").
  - **Disagree on putting the `"Future Work"` anchor inside `Conclusion` (`close`):**
    1. `Conclusion` already has **3 anchors** (`SWEs Only Build Factories Now`, `Tree Shaker Not a Jelly Maker`, `Out of Tokens`). Adding a 4th anchor turns the ending into a ~950-word mashup of concrete system-architecture specs and philosophical farewell.
    2. `🔮 Future Work` (`section: future`) **already exists** right between `🛑 Why SASE is still NOT ready?` and `🏁 Conclusion`! Shrinking `future` from its old bloated 10-record wishlist down to **1 compact anchor (`whats_next` / *What's Next, If There's a v2*, ~200–250 words) + 3 tightly linked folds (`bob_task_events`, `files_not_tracked_by_a_vcs`, `goals`)** keeps the section lean AND creates the exact dramatic setup for `Conclusion`: *"Here are the two big loops still left unclosed (GTD-to-bead automation with non-VCS snapshots, and host-bound goals)... and here's why I'm probably not the one finishing them: I'm out of tokens."*
    3. All 6 other records formerly in `future` (`agent_archive`, `agents_launch_agents`, `delete_stuff`, `evals`, `memory_and_docs_are_the_same`, `remote_machines`) still move out to their live hosts as agreed.
- **Target:** Create one compact anchor (`whats_next` in `section: future` — or in `section: close` if Bryan overrides Decision `future_work_placement`) hosting `bob_task_events`, `files_not_tracked_by_a_vcs`, and `goals` (with `files_not_tracked_by_a_vcs` explicitly updated to distinguish shipped launch-time `@file:` / `sase artifact create` from missing mid-turn read-time snapshots, and `goals` distinguishing the shipped Rust ledger from unbuilt host-binding/TUI).

---

### 17. `interfaces` (p. 30 · Dec 7 Rec: `📎 Fold → SASE Is a Meta-Harness`)
- **Bryan's note:** *"I was actually thinking this one could be dropped? Think hard about this before agreeing with me!"*
- **Deep evaluation (both sides tested against codebase + decisions):**
  - **Why dropping the 3-part card makes strong sense:**
    1. **UX (TUI / Mobile / Web)** is now fully covered by `Why a TUI?` + `Decks, Cards, and Blocks` (Telegram stopgap + dedicated mobile app).
    2. **Plugin interfaces** are now fully covered by rescuing `Everything is a Plugin` (13 entry-point groups, `sase-github`, companion packages).
    3. **Anthropic Managed Agents** (from the Dec 6 note) directly fights SASE's local-CLI meta-harness bet, and Bryan already wrote *"I'm not sure this is a good idea anymore"* on `sase_blog.md#^managed-agent-record` (2026-12-05).
    4. *"need to be thought out and put on paper before v2"* is generic engineering boilerplate.
  - **What you LOSE if you drop it carelessly — the one irreplaceable nugget:**
    - Buried in the Dec 6 note is a confession that appears **nowhere else in all 74 records**: *"SASE's agent CLI interface was built in haste early on in my journey. The interface is both crucial and poorly thought out (or understood at least — either way, not a great combo)."*
    - Our codebase audit proves how load-bearing this confession is: SASE wraps **7 fast-moving agent CLIs** (`agy`, `claude`, `codex`, `grok`, `muse`, `opencode`, `qwen`) with wildly divergent streaming schemas (`docs/reference/tui/agents-deck-panels.md:46–75`: Muse omits tool arguments; Grok uses custom tool names; Claude mixes hooks + streams), incompatible wait/wake semantics (`decisions:adapters-normalize-harnesses`: Muse's unbounded keep-alive wake), and split instruction delivery (`decisions:readable-agents-md`: per-invocation bundles vs native `AGENTS.md` for `agy`/`qwen`/`opencode`).
    - On Hacker News / Lobsters, *"Isn't wrapping 7 undocumented agent CLIs brittle duct tape?"* will be the **#1 pushback** against `SASE Is a Meta-Harness`. Owning that exact weakness upfront makes the meta-harness thesis *more* credible, not weaker.
- **Critique — NUANCED AGREE WITH MANDATORY SALVAGE (Decision `interfaces_disposition`):**
  - **Recommended default (`cut_with_adapter_note`):** Mark `interfaces` as **`status: cut`** (agreeing with Bryan to drop the redundant 3-part card and close `^managed-agent-record`), **AND** copy one crisp dated note onto `sase_is_a_meta_harness` preserving the adapter-boundary confession (*"Honesty clause: the 7-CLI adapter layer is the most load-bearing and most hastily designed interface in SASE — Muse's unbounded wakes and argument-less streams, mixed `AGENTS.md` delivery, 7 JSON schemas; stabilizing a real agent-CLI contract is the hardest open problem for any meta-harness"*).
  - **Alternative (`fold_narrowed_adapter_claim`):** Keep `interfaces` as `status: fold` → `SASE Is a Meta-Harness` (`section: what`), stripped down exclusively to that single agent-CLI adapter-boundary confession so the track explicitly prompts Bryan to dictate it.

---

### 18. `remote_machines` (p. 31 · Dec 7 Rec: `📎 Fold → The Machine Is the Bottleneck`)
- **Bryan's note:** *"I agree, but keep in mind that I plan to complete the `^replace-remote-machines` task in the `~/bob/sase.md` file before this blog post."*
- **CRITICAL FACTUAL COLLISION VERIFIED IN `~/bob/sase.md:124–127`:**
  ```markdown
  - [*] #task Replace remote machines (temporarily)! [created::2026-12-07] ^replace-remote-machines
    - [ ] Use feature flag to hide remote agents!
    - [ ] One machine should be able to take over ALL notifications (replace notification bar on slave machine with short message?)!
    - [ ] Notifications should use tmux hack (with config) to jump to correct tmux tab (and select agent somehow?)!
  ```
  - **Why this changes the claim completely:** Once `^replace-remote-machines` ships before publication, `remote_machines.md`'s present-tense claim (*"One TUI launches, observes, and answers gates across apollo, athena, and the Mac over a remote machine provider (ex: Tailscale) with `%dispatch`"*) will be **factually false about Bryan's active workflow** — remote agents will be hidden behind a feature flag!
  - Meanwhile, the *underlying systems story* actually gets **more honest and more interesting**: once one machine saturates, you spill across machines (`apollo`, `athena`, Mac); Bryan built cross-machine `%dispatch` and remote TUI rows (`dispatch.md`), then temporarily hid remote agents behind a feature flag in favor of a simpler controller-takes-all-notifications + tmux-tab-jump stopgap while stabilizing single-machine SASE, keeping true *"treat machines as a pool like model aliases"* as future work.
- **Critique — AGREE ON HOST, REQUIRE FULL CLAIM REWRITE + PRE-BLOG GATE:**
  - **Target:** `status: fold`, `section: project` (moved `future → project`), host: `the_machine_is_the_bottleneck`.
  - **Rewrite `claim:`** to match the post-`^replace-remote-machines` reality (built `%dispatch` + remote TUI rows over Tailscale, temporarily feature-flagged remote agents in favor of unified notifications + tmux jump; machine-as-a-pool remains future work), and add a `[PRE-PUBLISH CHECK: verify ^replace-remote-machines landed]` note so publish-day prose matches HEAD.

---

## Audit of the 55 Agreed Annotations, 74th Record, and Ripple Effects

Bryan specified that uncommented highlights mean full agreement with the 🤖 Rec. The "easy notes" epic phase should execute all 55 cleanly without re-litigating them — **while handling these 5 concrete catches so nothing slips through the cracks:**

1. **74th record missed by the morning snapshot (`example_bob_project_cancellation_fix`):**
   - Created `2026-12-08T12:37:06-0500` (`status: seed`, `section: how_i_use_sase`) with a placeholder draft claim and a `PROPOSED CLAIM` note from `ref/chat/how_i_use_sase_epic_pick`.
   - **Action in Phase 2:** Set `status: anchor`, promote the `PROPOSED CLAIM` (or a clean Bryan-voiced tightening of it) into `claim:`, and verify `sase_blog#^one-bob-e2e-feature` can be closed.
2. **Conditional anchor `host_owned_completion` + its folds (`finalizers`, `commit_tags`):**
   - All three are uncommented (agreed), and all three carry *"conditional on claim rewrite hack → asset."* Phase 2 MUST actually rewrite `host_owned_completion`'s 12-word teaser claim (*"Host-owned completion started as a hack, but has become a powerful asset"*) into the concrete mechanism (agents declare intent via `/sase_final`; the host validates provenance, runs commit/PR/bead side effects, stamps `SASE_AGENT`/`SASE_BEAD` trailers, and enforces safety boundaries).
3. **Internal host conflict in the Dec 7 Recs (`out_of_tokens` vs `memory_and_docs_are_the_same`):**
   - `out_of_tokens`'s Rec says *"Hosts `interfaces`, `memory_and_docs_are_the_same` as closing questions,"* while `memory_and_docs_are_the_same`'s own Rec says *"Fold → Glossary and Decisions Memory Webs · Move `future → memory`."*
   - **Resolution:** Keep `memory_and_docs_are_the_same` folded into `glossary_and_decisions_memory_webs` (`section: memory`, with unread-citation hedge), and clean `out_of_tokens`'s host note to remove both `interfaces` and `memory_and_docs_are_the_same` (rewriting `out_of_tokens` without `type:poll` GitHub issues).
4. **All 20 agreed `Fix:` claim rewrites inside the 55 uncommented records MUST be applied in Phase 2** (not skipped by only flipping `status:`):
   - **Anchors (6):** `agent_control_flow` (present tense; `deterministicly`), `host_owned_completion` (hack→asset), `research_swarms` (swarms claim; merge ladders), `ai_slop` (lift 4 categories into claim; typos), `out_of_tokens` (drop polls; real venue), `tree_shaker_not_a_jelly_maker` (delete `"or even individual use"`). *(Plus move `why_a_tui` `what → tui`!)*
   - **Folds (14):** `inspired_by_the_sase_paper` ("named after and shaped by", disambiguate Secure Access Service Edge), `model_alias_pools` (present tense; `deterministicly`; `macros → what`), `multi_provider_swarms` (drop labs-don't-have-access; `turn → how_i_use_sase`), `the_fork_macro` (drop cross-user tail per `agents-sync-publish-only`), `turn_session_clan_tribe` (fix `<` title/claim; 3 terms + diagram), `a_gate_never_blocks_an_agent` (staged-handoff wording), `plan_gates_have_five_outcomes` (`approve` not `accept`; tale plans only), `plans_that_scale` (drop better-than-Claude-Code; typos; `plan → gate`), `commit_tags` ("SASE-authored"; `55c2f49f`), `every_command_is_a_record` ("commands routed via `sase tool run`"), `one_workspace_per_agent` (checkout ≠ credential isolation), `jobs_are_deterministic` (note `^jobs-create-beads`; `automation → what`), `delete_stuff` (replace hijack with `decisions:corpus-before-mechanism`; `future → not_ready`), `optimal_experience_not_optimal_performance` (one named trade; `scalabiliity`; `close → what`), plus `agents_launch_agents` (present-tense `LaunchApproval`, only ungated policy-spawn is future; `future → turn`), `beads_and_birds` (`plan → gate`, plain-words opener note), `memory_and_docs_are_the_same` (hedge unread citation; `future → memory`), and `five_layers_of_yaml` (keep in `automation` under `everything_is_a_plugin` instead of moving `automation → what`, and fix layer 4 = selected overlays).
5. **Two intro folds (`inspired_by_the_sase_paper`, `swes_build_the_software_factory`) intentionally have no anchor in `intro`:** Both fold into the existing intro frame of `sase_blog_contents.md` (`section: intro`); Phase 2 should preserve that without creating a synthetic `intro` anchor. *(Also note today's new sibling task `sase_blog#^projects-in-memory-sect` about mentioning `+foo` projects in Memory — track as a dictation note on `glossary_and_decisions_memory_webs` or `areas_of_responsibility`, out of scope for creating new records.)*

---

## Resulting Post Architecture & Word-Count Budget (Under Recommended Defaults)

| Top-Level Section | Subsection (`parent: abstractions`) | Anchors | Folds Hosted | Est. Words |
| --- | --- | --- | --- | ---: |
| **🪝 `intro`** | — | *(intro prose in `sase_blog_contents.md`)* | `inspired_by_the_sase_paper`, `swes_build_the_software_factory` (2) | ~350 |
| **🧱 `what`** | — | **2:** `sase_is_a_meta_harness`, `mayor_vs_cockpit` | **7:** `model_alias_pools`, `auto_retry_agent_failure`, `agent_cli_installs_and_updates`, `microsoft_ceo_…`, `usage_limits_and_api_costs` *(+ salvaged adapter-interface note)*; `jobs_are_deterministic`, `optimal_experience_…` | ~700 |
| **🧩 `abstractions`** *(NEW, 0 direct records)* | **📜 `macros`** | **1:** `agent_control_flow` | **4:** `alternations`, `the_wait_directive`, `layers_of_prompt_management`, `evals` | ~360 |
| | **🧠 `memory`** | **1:** `glossary_and_decisions_memory_webs` | **4:** `memory`, `skills_should_be_procedural_memories`, `audited_artifact_reads`, `memory_and_docs_are_the_same` | ~360 |
| | **🔁 `turn`** | **1:** `agents_are_single_turn` | **6:** `turn_session_clan_tribe`, `the_fork_macro`, `subagents_are_not_enough`, `agent_hijack`, `agent_archive`, `agents_launch_agents` | ~450 |
| | **🚦 `gate`** | **1:** `plan_mode_is_a_gate` | **8** *(5 if `plan` anchors)*: `a_gate_is_an_or_of_ands`, `a_gate_never_blocks_an_agent`, `gate_answers_carry_inputs`, `plan_gates_have_five_outcomes`, `the_auto_directive`, `plans_that_scale`, `beads_and_birds`, `bead_lifecycle` | ~500 |
| | **🧰 `project`** | **2:** `host_owned_completion`, `the_machine_is_the_bottleneck` | **7:** `finalizers`, `commit_tags`, `artifact_links`; `one_workspace_per_agent`, `repos_vs_directories`, `every_command_is_a_record`, `remote_machines` | ~680 |
| | **⚙️ `automation`** | **1:** `everything_is_a_plugin` | **2:** `five_layers_of_yaml`, `monorepo_tools_are_trending` *(rewritten)* | ~280 |
| | **🎮 `tui`** | **2:** `why_a_tui`, `the_prompt_composer` | **1:** `decks_cards_and_blocks` *(Agents tab + Telegram/mobile)*; `the_prompt_composer` carries `sase lsp`/`sase-nvim` | ~480 |
| **🔍 `how_i_use_sase`** | — | **2:** `research_swarms`, `example_bob_project_cancellation_fix` | **3:** `what_came_before`, `multi_provider_swarms`, `areas_of_responsibility` | ~580 |
| **🛑 `not_ready`** | — | **2:** `sase_is_too_complex`, `ai_slop` | **4:** `breadth_and_depth`, `delete_stuff`; `fighting_slop`, `mentors` | ~560 |
| **🔮 `future`** | — | **1:** `whats_next` *(NEW compact anchor)* | **3:** `bob_task_events`, `files_not_tracked_by_a_vcs`, `goals` | ~320 |
| **🏁 `close`** | — | **3:** `swes_only_build_factories_now`, `tree_shaker_not_a_jelly_maker`, `out_of_tokens` | **1:** `recursive_sase_improvement` | ~550 |
| **Total (75 records)** | **7 occupied subtracks** *(pruning empty `the_agent_cli`, `plan`)* | **19 Anchors** | **52 Folds · 0 Later · 4 Cut** (`sase_is_many_abstractions`, `implemented_before_the_codex_app`, `types_of_tokens`, `interfaces`) | **~6,170** |

*(Math check: 19 anchors + 52 folds + 4 cuts = **75 records** = 73 snapshot records + 1 post-snapshot `example_bob_project_cancellation_fix` + 1 new `whats_next` anchor. Every single record accounted for; 0 seeds left!)*

---

## Epic Plan Blueprint (Phases, Concurrency Safety, and `decisions:` Block)

### Critical Operational Findings for the Epic Planner

1. **Serialize every phase that writes to `~/bob` (`depends_on:` linear chain).**
   - In SASE, independent epic phases execute in parallel across separate `sase_<N>` workspaces — **yet all of them mutate the exact same shared Obsidian vault (`~/bob`) via `bob albums update` / `bob records update` / `bob records new` / `bob albums sync`!**
   - Per `bob-cli/docs/records.md:761, 1255`, every `bob` write acquires the shared vault lock, checks preimage/schema fingerprints (`expect`), rewrites `sase_blog_zettel.md`'s `[!records]` index, and commits to `~/bob`'s git repo. Parallel phases will race on `stale_record` / fingerprint mismatches and lock contention.
   - **Rule:** Every phase must mutate `~/bob` exclusively through `bob` CLI commands (never raw edits to `sase_blog_zettel.md` or record frontmatter), use `--dry-run` first where appropriate, and declare strict linear `depends_on:` ordering.
2. **Critique of `size: xlarge` on every phase (`sase_sizes.md`):**
   - `^anchor-fold-cut` says: *"one xlarge phase to handle easy notes ... and one xlarge for each other note (unless two or more have a clear relation--then a single xlarge phase can be used for those notes)."*
   - **Important SASE gotcha (`sase_sizes.md`):** `large` and `xlarge` epic phases receive `#plan` and trigger a **human `PlanApproval` / `EpicApproval` gate before implementing** (and `xlarge` is designed for workers that spawn nested sub-epics!). Putting literal `size: xlarge` on 9 phases would hit Bryan with **9 sequential sub-plan approval gates** just to run `bob records update`!
   - **Clean fix (`sase_sizes.md`):** *"An explicit `model` always wins over size-derived routing."* Declaring **`size: medium` + `model: @xlarge`** gives Bryan the exact `@xlarge` frontier model pool on every phase with direct execution and **zero nested approval gates** — expressed as Decision `phase_sizing_strategy` below so Bryan explicitly picks `medium` + `@xlarge` vs literal `size: xlarge`.
3. **Also verify which project launches the epic:** Since all mutations target `~/bob` via `bob` CLI (which makes its own commits in `~/bob`), no tracked files in `sase` itself change; phases should be explicitly instructed that their deliverable is committed vault updates via `bob` CLI (and `sase_blog_contents.md` reconciliation in the final phase).

### Recommended 9-Phase Serial Epic Graph

All 18 commented notes, all 55 agreed notes, and the 74th record map cleanly into **9 tightly related phases** (zero unmapped notes, zero overlap):

| # | Phase Slug | Depends On | Records & Scope | Commented Notes Covered |
| --- | --- | --- | --- | --- |
| 1 | `section-hierarchy` | — | Add `abstractions` root choice right after `what` and reparent its 9 child choices via one `bob albums update` envelope; apply Decision `abstractions_transition_record` to `sase_is_many_abstractions`. | #1 (`sase_is_many_abstractions`) |
| 2 | `agreed-triage-sweep` | `section-hierarchy` | **"Easy notes" phase:** Apply all 55 uncommented 🤖 Recs (15 anchors, 39 folds, 1 cut) including all 20 verified `Fix:` claim rewrites (including `host_owned_completion` hack→asset and `out_of_tokens` polls-free CTA), move `why_a_tui` `what → tui`, triage the 74th record `example_bob_project_cancellation_fix` (`status: anchor` + proposed claim), and cut `types_of_tokens`. | #12 (`types_of_tokens`) + 55 agreed + 74th record |
| 3 | `meta-harness-cluster` | `agreed-triage-sweep` | Complete `SASE Is a Meta-Harness`'s fold cluster: rewrite & fold `microsoft_ceo_…` with the verified Satya Nadella quotes/timestamps; fold `usage_limits_and_api_costs` (`the_agent_cli → what`) + add scarcity-triad cross-note on `the_machine_is_the_bottleneck`; apply Decision `interfaces_disposition` to `interfaces` (salvaging the 7-CLI adapter-boundary confession onto `sase_is_a_meta_harness`). | #3 (`microsoft_ceo_…`), #4 (`usage_limits_and_api_costs`), #17 (`interfaces`) |
| 4 | `tui-and-composer` | `meta-harness-cluster` | Move `the_prompt_composer` `macros → tui`, promote to `anchor`, rewrite claim with verified Prompt Composer feature inventory + `sase lsp`/`sase-nvim` two-goal quote; reframe `decks_cards_and_blocks` (Agents-tab zoom tour + accurate block scope + Telegram stopgap & `sase_gateway`/Android mobile app) and apply Decision `tui_anchor_budget`. | #2 (`the_prompt_composer`), #11 (`decks_cards_and_blocks`) |
| 5 | `artifacts-and-beads` | `tui-and-composer` | Transform `artifact_links` with live 52K-row breakdown (what works + explicit unused/broken/outbox/doctor disclaimer); rewrite & fold `bead_lifecycle` (triage/auto-launch v2 caveat); rewrite & fold `repos_vs_directories` (sidecar repos vs in-tree trade-off, dropping removed `sdd.storage` wish); apply Decision `artifacts_and_empty_sections`. | #5 (`artifact_links`), #6 (`bead_lifecycle`), #7 (`repos_vs_directories`) |
| 6 | `plugins-and-vcs-scaling` | `artifacts-and-beads` | Promote `everything_is_a_plugin` to `anchor` in `automation` (fixing pluggy vs companion-package accuracy for `sase-telegram`/`sase-nvim`, highlighting `sase-github`, 13 entry points, `topic:sase--plugin`, re-homing `five_layers_of_yaml` under it); rewrite `monorepo_tools_are_trending` around Bryan's VCS-agnostic scaling thesis (citing Harjot Gill `18:44`, Nadella `21:45`, 4.2M-LOC solo proof) and place per Decision `monorepo_vcs_placement`. | #8 (`monorepo_tools_are_trending`), #9 (`everything_is_a_plugin`) |
| 7 | `honest-caveats-and-limits` | `plugins-and-vcs-scaling` | Rewrite & fold `mentors` (dormant ~10K LOC + Anthropic review-noise lesson + Core Memory inversion, placed per Decision `mentors_section_host`); rewrite & fold `agent_archive` (`future → turn` → `agents_are_single_turn`, adding restore-fragility + `agents-sync-publish-only` disclaimer); rewrite & fold `remote_machines` (`future → project` → `the_machine_is_the_bottleneck`) for pre-blog `^replace-remote-machines` reality. | #10 (`mentors`), #13 (`agent_archive`), #18 (`remote_machines`) |
| 8 | `future-work-anchor` | `honest-caveats-and-limits` | Create compact `whats_next` (`Future Work`) anchor in `future` (or `close` per Decision `future_work_placement`); update and fold `bob_task_events` (GTD/Obsidian tracker + bead auto-launch), `files_not_tracked_by_a_vcs` (distinguishing shipped launch-time `@file:` from missing read-time non-VCS snapshots, paired right beside `bob_task_events`), and `goals` (distinguishing shipped Rust ledger from unbuilt host-binding/TUI). | #14 (`bob_task_events`), #15 (`files_not_tracked_by_a_vcs`), #16 (`goals`) |
| 9 | `sync-and-spine-reconcile` | `future-work-anchor` | Prune empty `section` choices (`the_agent_cli`, plus `plan` if dissolved) via `bob albums update` (`choice.remove`); run `bob albums sync`, `bob albums check`, `bob records check`; verify **0 `seed` records** remain; reconcile `~/bob/sase_blog_contents.md` headings (`## 2. Core Abstractions`, updated subsections, pedagogical `→` order, bridge prose if Decision 1 = default); print the whole-essay read-through of `tracks/status/anchor.md`. | Schema cleanup + spine + verification |

*(Note: If Bryan strongly prefers giving `mentors`, `agent_archive`, and `remote_machines` separate phases instead of grouping them in Phase 7, Phase 7 splits cleanly into 3 serial phases with no other graph changes.)*

### Ready-to-Embed `decisions:` Frontmatter Block for the Epic Plan

Every disagreement with Bryan's annotations and every open structural fork is expressed below in valid `sase plan validate` YAML syntax (ordered by impact):

```yaml
decisions:
  phase_sizing_strategy:
    ask: Should epic phases execute directly with @xlarge models instead of triggering nested xlarge sub-plan gates?
    choices:
      medium_with_xlarge_model: Run each phase at size medium with explicit model @xlarge (direct execution, zero nested approval gates)
      literal_xlarge_phases: Keep literal size xlarge on each phase (every phase opens its own #plan approval gate before editing)
    default: medium_with_xlarge_model
    why: medium + explicit @xlarge gets the exact same frontier model reasoning without 9 sequential sub-plan gates for vault record edits
  future_work_placement:
    ask: Should the new compact Future Work anchor live in its own lean future section right before Conclusion?
    choices:
      lean_future_section: Keep future as a 1-anchor section before Conclusion (hosts bob_task_events, files_not_tracked_by_a_vcs, goals)
      anchor_inside_close: Dissolve future and add the Future Work anchor inside Conclusion alongside the 3 existing closing anchors
    default: lean_future_section
    why: Keeps Conclusion's 3-beat philosophical arc focused while using the 1-anchor Future Work section to set up Out of Tokens
  abstractions_transition_record:
    ask: Should sase_is_many_abstractions be cut and replaced by spine bridge prose instead of creating a new transition record in what?
    choices:
      cut_and_bridge_in_spine: Create the new abstractions parent section, put the transition sentence in its description and sase_blog_contents.md, and mark sase_is_many_abstractions cut
      keep_fold_in_what: Create the new abstractions parent section and repurpose sase_is_many_abstractions in place as a fold in what
    default: cut_and_bridge_in_spine
    why: Table-of-contents glue is not a disputable zettel claim and belongs in section metadata and the prose spine
  artifacts_and_empty_sections:
    ask: Should the empty the_agent_cli and plan subsections dissolve after triage instead of promoting plans_that_scale to anchor plan?
    choices:
      dissolve_empty_subsections: Fold artifact_links into host_owned_completion and repos_vs_directories into the_machine_is_the_bottleneck, then prune empty the_agent_cli and plan choices (19 anchors total)
      anchor_plans_in_artifacts: Promote plans_that_scale to anchor in plan (hosting beads_and_birds, bead_lifecycle, artifact_links), pruning only the_agent_cli (20 anchors total; relieves gate from 8 to 5 folds)
    default: dissolve_empty_subsections
    why: Keeps total anchor count under 20 and leaves all 7 remaining abstraction subsections cleanly occupied
  monorepo_vcs_placement:
    ask: Should the rewritten VCS-agnostic scaling record fold into Everything is a Plugin rather than Future Work?
    choices:
      fold_into_plugins: Fold into everything_is_a_plugin in automation to explain why SASE keeps VCS pluggable as solo repos hit monorepo scale early
      fold_into_future_work: Fold into the compact Future Work anchor alongside next-generation VCS ideas like cyan
    default: fold_into_plugins
    why: Gives the plugin architecture a concrete architectural rationale and avoids putting infrastructure scaling into Conclusion
  interfaces_disposition:
    ask: Should interfaces be cut while salvaging its 7-CLI adapter-boundary confession onto sase_is_a_meta_harness?
    choices:
      cut_with_adapter_note: Mark interfaces cut and copy the hasty 7-CLI adapter-boundary confession onto sase_is_a_meta_harness Notes
      fold_narrowed_adapter_claim: Keep interfaces as a narrowed fold into sase_is_a_meta_harness covering only the agent-CLI adapter boundary
      clean_cut: Mark interfaces cut without copying its adapter-boundary note
    default: cut_with_adapter_note
    why: Drops the redundant UX/plugins/Managed-Agents parts while preserving the one confession skeptical readers will ask about on meta-harness
  tui_anchor_budget:
    ask: Should the TUI and Telegram section stay at two anchors by folding Decks, Cards, and Blocks into Why a TUI?
    choices:
      two_tui_anchors: Anchor why_a_tui (hosting decks_cards_and_blocks plus Telegram/mobile) and the_prompt_composer (hosting sase lsp/sase-nvim)
      three_tui_anchors: Promote decks_cards_and_blocks to a third tui anchor dedicated to the Agents tab walkthrough and Telegram/mobile
    default: two_tui_anchors
    why: Keeps TUI proportional to Gates, Memory, and Macros while giving Why a TUI a concrete visual payoff
  mentors_section_host:
    ask: Should Mentors move to not_ready and fold into AI Slop as a dormant-feature and review-noise lesson?
    choices:
      fold_into_ai_slop: Move mentors to not_ready and fold into ai_slop with its turned-off receipts and Anthropic review-noise lesson
      fold_into_automation_with_warning: Keep mentors in automation under everything_is_a_plugin with a prominent dormant/noisy warning
    default: fold_into_ai_slop
    why: Turns a turned-off ~10K-LOC subsystem into the sharpest exhibit in Why SASE Is Still NOT Ready instead of cluttering Core Abstractions
```

---

## Pre-Publish Verification Checklist Added by This Pass

Carry these forward (do **not** let them block `^anchor-fold-cut` triage!):

1. **`^replace-remote-machines` (`~/bob/sase.md:124`):** Verify whether it landed before dictating `remote_machines` so the feature-flag + unified-notification tmux-jump reality matches HEAD.
2. **Satya Nadella & Harjot Gill audio verification:** Spot-check `49:42`, `43:23`, `45:51` (Nadella) and `18:44` (Gill) against the Spotify audio before publishing verbatim quotation marks (vault sources are ASR transcripts).
3. **Publish-day Artifact Links & Footprint recount:** Re-run `sase artifact link list -l 0 -j`, outbox line counts, and `sase footprint` at publish SHA before printing exact numbers (52,334 links, 2,027 outbox rows, 0 `launched` rows, 0/14 mentor surfaces, 0 `cli:lsp` uses).
4. **Usage-limits dollar-cost check:** Verify whether TUI displays live API dollar spend or only subscription usage windows before dictating `usage_limits_and_api_costs`.
5. **Sibling open tasks to close or reconcile alongside/after this epic:** Close `sase_blog#^one-bob-e2e-feature` (fulfilled by `example_bob_project_cancellation_fix`), close `sase_blog#^managed-agent-record` (if `interfaces` drops Managed Agents), and decide `sase_blog#^projects-in-memory-sect` (`+foo` projects in Memory) during dictation.

---

## Provenance & Governing Decisions Checked

- **Vault inputs read (read-only):** `~/bob/sase_blog_v1_draft.md`, `~/bob/ref/notes/sase_blog_zettel_261208.md`, `~/bob/.bob/ref-sources/notes/sase_blog_zettel_261208--f621412991ba/source.md`, `~/bob/sase_blog_zettel.md`, `~/bob/sase_blog_zettel/example_bob_project_cancellation_fix.md`, `~/bob/sase_blog_contents.md`, `~/bob/sase_blog.md`, `~/bob/done/sase_blog_done.md`, `~/bob/sase_pre_blog.md`, `~/bob/sase_post_blog.md`, `~/bob/sase.md`, `~/bob/sase_art_links.md`, `~/bob/sase_goals.md`, `~/bob/sase_remote.md`, `~/bob/sase_decks.md`, `~/bob/.bob/ref-sources/chat/sase_blog_zettel_anchor_fold_triage--1ea42e274c8d/source.md`, `~/bob/.bob/ref-sources/chat/mentors_zettel_record--f32b7ec1868a/source.md`, `~/bob/.bob/ref-sources/blogs/software_engineering_after_code_becomes_cheap_with_satya_nadella--47dd67a555e0/source.md`, `~/bob/.bob/ref-sources/blogs/software_factories_and_code_reviews_with_harjot_gill--e41aa6736536/source.md`.
- **SASE & linked repositories audited:** Primary `sase` checkout (`docs/reference/artifact-links.md`, `docs/reference/tui/prompt-input.md`, `docs/reference/macros/cli-and-editor.md`, `docs/reference/integrations/plugins.md`, `docs/reference/tui/agent-statuses.md`, `docs/reference/tui/agents-main-deck.md`, `docs/reference/tui/agents-deck-panels.md`, `docs/reference/tui/files-and-preview.md`, `docs/reference/tui/agents-tab.md`, `docs/reference/tui/agents-tab-modes.md`, `docs/reference/integrations/mobile-gateway.md`, `docs/reference/config/artifacts.md`, `docs/reference/upgrading/configuration.md`, `docs/reference/work-units/bead-storage.md`, `docs/reference/work-units/bead-mirroring.md`, `docs/reference/work-units/goals.md`, `src/sase/ace/tui/actions/agents/_archive_restore_keys.py`), linked `sase-core` (`crates/sase_core/src/agent_archive/corpus/compile.rs`, `crates/sase_macro_lsp/`), and external `bob-cli` (`docs/records.md`).
- **Audited SASE memory & decisions consulted:** `sase_artifacts.md`, `sase_beads.md`, `sase_sizes.md`, `dispatch.md`, `tui.md`, `roster:decisions`, plus `decisions:adapters-normalize-harnesses`, `decisions:agents-sync-publish-only`, `decisions:corpus-before-mechanism`, `decisions:goal-ledger`, `decisions:goals-host-binds`, `decisions:machine-link-writes-off-primary`, and `decisions:plugin-commands`.
