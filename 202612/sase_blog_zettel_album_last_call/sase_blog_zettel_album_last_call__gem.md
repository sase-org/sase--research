# SASE Blog Zettel Album — Round 3 Independent Research (`gem`)

> **Research goal:** Identify genuinely missing, unowned, high-signal records worth adding to `~/bob/sase_blog_zettel.md` in preparation for writing the launch blog post introducing SASE to the world, building on the prior consolidation in `research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md` and current album/codebase state (`2026-12-04`, `sase` HEAD `394ad95ba2`).

---

## Executive Summary

Between Round 1 (Nov 25, 29 seeds / 18 sections), Round 2 (early Dec 4, 51 seeds / 16 sections), and right now (Dec 4 afternoon), the album has grown to **65 records — all `🌱 Seed`, across 15 required sections, with 0 empty sections** and only one record (`skills_should_be_procedural_memories`) carrying `## Draft` prose.

Adding 14 records today flipped the editorial problem decisively from *filling empty sections* to *catching the few genuinely distinct SASE abstractions and structural promises that still have zero home* — without bloating the draft backlog or re-pitching ideas you just read and passed over.

Four forensic findings drive the ranking below:

1. **A brand-new structural gap appeared at 11:53 AM today.** Vault commits `70b89d5e8`, `60b27eb65`, and `c94a8a045` deleted `plugins` (`🔌 Plugins`) and renamed `automation` to **`⚙️ Config + Services + Plugins`**. Services (`jobs_are_deterministic`, `mentors`) and Plugins (`everything_is_a_plugin`) are covered; **Config has zero records** — the exact mirror of Round 2's empty `🛠️ Tools + Compute` signal.
2. **Several of SASE's most distinctive shipped capabilities have zero hits across all 65 records.** A full-text scan of `~/bob/sase_blog_zettel/*.md` returns **0 matches** for `rust`, `sase-core`, `bundle`, `drain`, `%auto`, `sudo`, `trust`, `stitch`, `+1`, `snooze`, `doctor`, `restart`, `sandbox`, and `security` — even though paragraph 2 of `sase_blog_contents.md` explicitly hooks the reader with *"~4.2 million lines of Python and Rust code"* and `research_swarms` explicitly cites `--dangerously-skip-permissions`.
3. **Your 13 Round 2 highlights reveal clear editorial taste.** You acted on every highlight (6 new records + `^one-bob-e2e-feature` + notes + hygiene tasks), ran four focused swarms for concrete mechanisms (`mentors`, `the_wait_directive`, `agent_hijack`, `alternations`), and deliberately passed over 7 Round 2 candidates (`prototype_gone_wild`, `supervise_goals_not_agents`, `guardrails_not_permission_prompts`, `mechanism_follows_corpus` [2nd pass], `waiting_without_a_live_model`, `naming_things` [2nd pass], `big_phases_lie`). This report **does not re-rank those passed-over pitches** as-is; where an underlying gap still bites (e.g., zero security/sandbox caveat or `/sase_sudo` + `sase config trust`), it is reframed positively through SASE's actual mechanisms or routed to a targeted note.
4. **Capture discipline matters more at 65 seeds than at 29.** Recommend capturing **Tier 1 (ranks 1–6)** as `🌱 Seed` now, deciding **Tier 2 (ranks 7–11)** at capture time (several have explicit "fold into existing record" escape hatches), and parking **Tier 3 (ranks 12–15)** as `⏭️ Later`. That keeps the live seed budget near ~71–74 rather than exploding past 80.

---

## What Changed Since Round 2 (Forensic Delta)

### 14 New Records Added on Dec 4

| Time (EST) | Record | Section | Origin |
| --- | --- | --- | --- |
| 05:46 | `swes_only_build_factories_now` | `close` | Round 1 reading + Keep note |
| 06:22 | `fighting_slop` | `not_ready` | Round 1 reading (covers Round 2 #15) |
| 06:28 | `plans_that_scale` | `plan` | Round 1 reading (covers Round 2 #5) |
| 06:34 | `the_fork_macro` | `turn` | Round 1 reading |
| 09:04 | `the_machine_is_the_bottleneck` | `tools` | Round 2 #1 (highlighted) |
| 09:06 | `every_command_is_a_record` | `tools` | Round 2 #2 (highlighted) |
| 09:07 | `turn_session_clan_tribe` | `turn` | Round 2 #4 (highlighted) |
| 09:09 | `commit_tags` | `project` | Round 2 #6 (highlighted) |
| 09:21 | `tree_shaker_not_a_jelly_maker` | `close` | Original closer in Bryan's voice |
| 09:24 | `types_of_tokens` | `how_i_use_sase` | Round 2 #10 (highlighted) |
| 12:10 | `mentors` | `automation` | Focused research swarm |
| 12:22 | `the_wait_directive` | `macros` | Focused research swarm |
| 12:25 | `agent_hijack` | `turn` | Focused research swarm |
| 12:28 | `alternations` | `macros` | Focused research swarm |

### Disposition of All 15 Round 2 Recommendations

| Round 2 # | Candidate | Highlighted? | Status Today | Round 3 Action |
| --- | --- | --- | --- | --- |
| #1, #2, #4, #6, #10 | Machine, ToolRuns, Hierarchy, Commit Tags, Token Types | ✅ | Captured | Done |
| #5, #15 | Plans, Fighting Slop | (Pre-captured 06:22–06:28) | Captured | Done |
| #11 | One Ordinary Change, End to End | ✅ | Tracked in `sase_blog#^one-bob-e2e-feature` (scheduled Dec 10) | **Do not duplicate** — mint its `how_i_use_sase` seed once the `bob-cli` feature is picked |
| #3 | A Prototype Gone Wild | ❌ | Lede already owns the sentence; `tree_shaker_not_a_jelly_maker` owns "not ready" | **Do not re-pitch** — only preserve the missing *isolation ≠ sandbox* caveat via a note |
| #7 | Supervise Goals, Not Agents | ❌ | Skipped | **Do not re-pitch** (narrow open task `^escalate-stranded-and-qs` split out as Tier 3 #15) |
| #8 | Guardrails, Not Permission Prompts | ❌ | Skipped | **Do not re-pitch defensively** — surface `sase config trust` in #1, `/sase_sudo` in #4, and exit-2 guards in #5 |
| #9, #13 | Mechanism Follows Corpus, Naming Things | ❌ (twice) | Skipped in both Round 1 & Round 2 | **Retired as standalone pitches** — keep dates as a note on `memory` and naming in footnote `[1]` |
| #12 | Waiting Without a Live Model | ❌ | Skipped; `the_wait_directive` added instead | **Do not re-pitch generic monitors** — only evaluate *Prepared Host Completion* (#10, zero-LLM-turn landing) |
| #14 | Big Phases Lie | ❌ | Skipped | **Retired as standalone pitch** — append overnight epic scorecard as a note on `plans_that_scale` / `sase_is_too_complex` |

---

## Section-by-Section Coverage Audit (65 Records, 15 Sections)

| Section | Count | Current Health | Primary Unowned Gap(s) |
| --- | :---: | --- | --- |
| `🪝 Intro` (`intro`) | 3 | Complete (`^intro-v1` owns pride lede + stats caveat) | None |
| `🧱 What is SASE?` (`what`) | 6 | Strong conceptual framing | Lede promises **Python + Rust** (~717K Rust lines), yet `rust`/`sase-core` appear 0× anywhere (#9) |
| `📜 Prompt language (macros)` (`macros`) | 6 | Strong after today's `alternations` + `the_wait_directive` | Interweaving code & prompts (`---` stacks, `%proc`, `%if`, `sase var` typed outputs) (#8); `%hold` reverse waits (note) |
| `🤖 Agent CLIs` (`the_agent_cli`) | 4 | Covers retries, installs, Nadella, limit display | **Live provider traffic-shaping & auto-drain** (priority / soft-disable / hard-disable + `sase agent drain`) (#2) |
| `🧠 Memory` (`memory`) | 3 | Thin for a core SASE pillar | **Per-invocation compiled instruction bundles & transcript verification** (#3); **90% instruction plateau → exit-2 code guards** (#5) |
| `🔁 Turn < Session < Clan < Tribe` (`turn`) | 8 | Densest body section — guard against bloat | **Zero-LLM-turn prepared completion** (#10, or fold into `host_owned_completion`) |
| `🚦 Gates` (`gate`) | 2 | **Tied for thinnest section** | **Gates as generative just-in-time interfaces** (12 gate kinds, `AND`/`OR`, typed inputs, actions, `/sase_sudo`) (#4); `%auto` graduated autonomy (#12) |
| `🎨 Artifacts` (`plan`) | 6 | Well covered after `plans_that_scale` | **`+1` corroboration bars & evidence-triggered snooze** (#11 — `bead_lifecycle` currently undersells shipped triage) |
| `💾 VCS` (`project`) | 4 | Solid after `commit_tags` | **Patches & proposal stitches `(2a)`** (#13, `later` unless bridging `mentors`); audited `sase repo open` (note) |
| `🛠️ Tools + Compute` (`tools`) | 2 | Filled today (#1/#2 from Round 2) | Healthy at 2; `#5` (guarded recipes) could live here or in `memory` |
| `⚙️ Config + Services + Plugins` (`automation`) | 3 | **Missing its brand-new "Config" third** | **5-layer deep-merge config, Admin Center provenance/chezmoi write-back, & digest-pinned `sase config trust`** (#1); surviving live updates (#14) |
| `🔍 How I use SASE` (`how_i_use_sase`) | 2 | **Tied for thinnest section** (+ Dec 10 `^one-bob-e2e-feature`) | **SASE escaped the IDE** (research swarms → `sase-listen` podcasts, `bob`/Obsidian, `sase-telegram` pocket cockpit) (#6) |
| `🛑 Why SASE is still NOT ready?` (`not_ready`) | 3 | Monothematic (all 3 are about AI slop/bloat) | **Chasing 7 moving CLI targets** (`vendor_drift` maintenance tax) (#7); **unsandboxed / no security audit** caveat (must live here or on `one_workspace_per_agent`) |
| `🔮 Future Work` (`future`) | 9 | Largest section — strict bar | Escalate to `@xlarge` before waking a human (#15, `later`) |
| `🏁 Conclusion` (`close`) | 4 | Punchy and complete after today's additions | None — do not dilute |

---

## Ranked List of Recommended New Records

Format: **Title** (`stem`) · `section` · recommended `status`. Claims are drafting prompts tuned to Bryan's voice; rewrite freely during drafting.

### Tier 1 — Capture Now (`🌱 Seed`)

#### 1. Layered Config with Provenance and Trust (`layered_config_with_provenance_and_trust`) · `automation` · `🌱 Seed`
- **Drafting claim:** *Configuration for a multi-machine, plugin-driven harness shouldn't be opaque YAML you guess at — and repo-local config shouldn't be unreviewed code execution. SASE deep-merges five layers (package → plugins → user → machine overlay → project-local), explains every field's winning layer and writes source-preserving diffs back to chezmoi and Git inside the Admin Center (`#`), and pins executable repo-local hooks and macros behind a human-approved digest (`sase config trust allow`).*
- **Why #1:** At 11:51–11:53 AM today you merged `plugins` into `automation` and renamed the section **`⚙️ Config + Services + Plugins`**, leaving "Config" as the **only** unrepresented noun in any section title. This record fills that hole with two genuinely interesting design ideas instead of boring YAML plumbing: provenance-aware TUI config editing with chezmoi/Git write-back, plus digest-pinned trust boundaries for repo-local commands.
- **Verified evidence:**
  - `docs/reference/config/files-and-merging.md`: five layers (`default_config.yml` → plugin defaults [lists concat] → `~/.config/sase/sase.yml` [lists replace] → machine-selected `sase_<machine>.yml` carrying `id.username`/`id.machine_name` with hostname-guarded `.chezmoiignore` → project-local `sase/sase.yml`, deliberately disabled for `sase tui`'s own process).
  - `docs/reference/config/files-and-merging.md#project-local-command-trust`: active `local_config_command_trust` sunset flag separates plain settings (merge freely) from command-bearing `commit_hooks`, file hooks, and executable bash/python macros, hashing normalized projections into a digest that requires foreground human confirmation (`sase config trust allow`, refusing agents and monitors).
  - `docs/reference/tui/admin-center.md#config-tab`: schema-generated typed editor answering effective value, full provenance stack, write scope, and live source-preserving diff + validation before offering a tracked commit/push/`chezmoi apply` proc.

#### 2. Live Provider Traffic-Shaping and Auto-Drain (`provider_traffic_shaping_and_drain`) · `the_agent_cli` · `🌱 Seed`
- **Drafting claim:** *Model-agnosticism pays off operationally, not just strategically: SASE treats providers like a live routing mesh — temporarily prioritizing a fresh provider (`CODEX ★`), soft-disabling a low-quota one so pools spare it without breaking explicit overrides, or hard-disabling an exhausted provider (manually or automatically on usage-limit errors) to drain stranded agents onto surviving models.*
- **Why #2:** Never surfaced in Round 1 or Round 2, zero overlap with the four existing `the_agent_cli` records (`auto_retry_agent_failure`, `agent_cli_installs_and_updates`, `microsoft_ceo...`, `usage_limits_and_api_costs`), and it answers the skeptic's sharpest question: *"Okay, you wrapped seven CLIs — what can you do at 2 AM that a single-vendor harness can't?"*
- **Verified evidence:**
  - `docs/reference/tui/launch-control.md#provider-routing-controls`: Launch Control (`,m` → `p`) supports TTL-bounded provider **priority**, **soft disable** (spared in round-robin `|` pools while another member can cover, without breaking explicit `%model` or `||` fallback), and **hard disable** (fail-closed routing + automatic durable `agent.drain` proc keyed by `provider-drain:<provider>` that relaunches stranded agents onto surviving providers).
  - `docs/reference/providers/usage.md#usage-limit-auto-disable`: classifies provider exhaustion errors, honors vendor reset-time hints (+60s grace buffer; 48h built-in fallback for Grok), writes a temporary `source: "usage_limit"` hard disable, and drains stranded runs automatically.
  - Zero-token usage probes (`muse serve` `echo` provider; `agy -p /usage`) keep quota visibility cheap.

#### 3. Compiled Instruction Bundles and Delivery Verification (`instruction_bundles_and_verification`) · `memory` · `🌱 Seed`
- **Drafting claim:** *Putting rules in `AGENTS.md` doesn't guarantee an agent CLI loads them cleanly — we caught double-loads, dropped home memory, and leaky vendor auto-memory — so SASE keeps the committed `AGENTS.md` as a readable projection, compiles a frozen SHA-256-manifested instruction bundle per invocation through each CLI's explicit channel (suppressing native duplicates and compacting for byte caps), and audits provider transcripts afterwards (`sase instructions verify`) to prove the bundle arrived.*
- **Why #3:** **4 of SASE's 7 active code feature flags** (`claude/codex/grok/muse_explicit_instructions`) and **2 of its 32 ADRs** (`decisions:instructions-per-invocation`, `decisions:readable-agents-md`) exist for this subsystem, yet `bundle` appears **0 times** across all 65 zettels. Every engineer writing `CLAUDE.md` / `AGENTS.md` assumes the model faithfully reads the file; showing the real cross-vendor delivery bugs SASE caught and the verification tool built to prove delivery is pure tree-shaker gold.
- **Verified evidence:**
  - `decisions:instructions-per-invocation`: verified bugs before cutover included double contract loads on Claude and Codex, a home layer that never reached Grok or Muse, and Grok loading zero project files in untrusted workspaces. Explicit channels: Claude `--append-system-prompt-file` + `claudeMdExcludes` + `autoMemoryEnabled: false` (plus separate helper bundles); Codex `developer_instructions` (32 KiB cap) + `project_doc_max_bytes=0` + shadow home; Grok `--rules` (120 KiB cap) + `GROK_MEMORY=0`; Muse prompt prefix.
  - `decisions:readable-agents-md`: committed `AGENTS.md` + `CLAUDE.md` remain the human-readable standing projection and fallback (low churn: 89 of 3,699 commits in 60 days).
  - `docs/reference/memory/instruction-bundles.md` & `docs/reference/providers/agent-clis.md#verifying-instruction-delivery`: `sase instructions render`, `show <agent>` (SHA-256 verification), `verify -c`, and automatic compaction ladders for Codex/Grok caps.

#### 4. Gates Are Generative Just-in-Time Interfaces (`gates_are_jit_interfaces`) · `gate` · `🌱 Seed`
- **Drafting claim:** *A SASE gate isn't a yes/no popup — it's a generative just-in-time interface an agent or deterministic job constructs from a declarative bundle (`AND`/`OR` branches, typed per-option inputs with secret redaction, repeatable non-terminal actions, and hash-verified commands) that renders identically across TUI, Telegram, mobile, and CLI, powering twelve workflows from plans and questions to triage and terminal-only PAM `sudo` approvals.*
- **Why #4:** `🚦 Gates` currently has only **2 records** (`a_gate_never_blocks_an_agent`, `plan_mode_is_a_gate`), neither of which shows the breadth or technical ingenuity of SASE's gate protocol. The title uses **your own exact phrase** from `~/bob/sase_completion.md#^generative-jit-ux` (*"Enhance gates, which are 'generative just-in-time interfaces'!"*), and it cleanly showcases `/sase_sudo` as the coolest proof of a specialized gate without repeating Round 2's skipped defensive framing.
- **Verified evidence:**
  - `docs/reference/automation/notification-gates.md`: **12 gate kinds** (`plan`, `epic_plan`, `task_triage`, `bead_snooze`, `flag_triage`, `bead_stale_cleanup`, `plugins_required`, `question`, `launch`, `hitl`, `sudo`, `custom`); declarative boolean branches like `(approve AND commit) OR reject OR feedback`; `inputs` compiling to JSON Schema Draft 2020-12 with creation-time answerability checks and `{"$redacted": true}` secret scrubbing; repeatable non-terminal `edit_file` / `run_command` actions with tamper-detecting re-hashing; fast write-once acceptance (`decision_receipt.json`) decoupled from detached execution (`response.json`).
  - `docs/reference/automation/sudo.md`: `/sase_sudo` batches exact `argv`, snapshots executable SHA-256s (locally or over SSH), refuses Telegram/mobile approval, suspends the TUI for a real controlling-terminal PAM prompt (or `ssh -t` remotely), runs via Rust `sase_sudo_runner`, and invalidates the sudo timestamp afterwards.

#### 5. Enforce Invariants in Code, Not Prompts (`enforce_invariants_in_code`) · `memory` (or `tools`) · `🌱 Seed`
- **Drafting claim:** *Prompt instructions plateau around 90% compliance no matter how loudly you capitalize them in `AGENTS.md`: whenever an invariant actually matters — wrapping test runs in `sase tool run`, blocking global reinstalls, gating memory writes, or protecting human-only goal mutations — SASE enforces it mechanically in code and exits 2 instead of asking politely.*
- **Why #5:** This is one of the sharpest, most universally transferable lessons to fall out of a year of running thousands of agent turns, and it is backed by **actual SASE measurements across five separate mechanisms** — yet zero of the 65 records state it. Placed in `memory`, it forms a killer two-step punch with `AGENTS.md Files are Not Enough` (first: flat markdown isn't structured enough; second: even structured prose tops out near ~90%, so hard invariants belong in code).
- **Verified evidence:**
  - `decisions:guarded-recipes`: *"Instruction-led adoption plateaued near 90% wrapped, and the remaining gap is structural"* → dependency-free POSIX `tools/require_tool_run` exits 2 on raw agent `just check` / `just check-full` runs.
  - `decisions:global-install-is-human-only`: banner warnings didn't stop stray `just install-dev` runs from clobbering sibling agents and the scheduler → recipe refuses inside agents/monitors (exit 2) and directs them to `/sase_gate`.
  - `decisions:adapters-normalize-harnesses`: prompt-only "use monitors" failed because Muse's harness itself backgrounded commands → adapter mechanically disables native wake/background primitives.
  - `docs/reference/work-units/goals.md`: `sase goal new/edit/drop/merge` refuse inside agent runs (exit 2).
  - `docs/reference/config/files-and-merging.md`: `sase config trust allow/revoke` refuse agents and monitors.
  - Honest caveat directly from the ADRs: *these are guardrails against habit, not a security sandbox.*

#### 6. SASE Escaped the IDE (`sase_beyond_code`) · `how_i_use_sase` · `🌱 Seed`
- **Drafting claim:** *SASE started for writing code, but the same meta-harness now runs half my non-coding life asynchronously — multi-provider research swarms piped into chaptered private podcasts (`sase-listen`), Obsidian/GTD vault work (`bob`), and plan approvals from my phone (`sase-telegram`) between errands.*
- **Why #6:** `🔍 How I use SASE` currently has only **2 records** (`research_swarms`, `types_of_tokens`) plus the Dec 10 `^one-bob-e2e-feature` task. `everything_is_a_plugin` mentions Telegram and podcasts strictly as *plugin packaging examples*; **no record tells the human story of the asynchronous rhythm** — firing off agents on `athena`/`apollo` in 5-minute bursts, listening to their research on walks via AntennaPod, approving plans from your phone at the playground, and literally using SASE swarms to build this very blog post.
- **Verified evidence:**
  - `~/bob/2026/20261204.md`: real daily log showing 5-minute Pomodoro bursts dispatching `athena agent` and `apollo research` around family life, including researching this post.
  - `AGENTS.md §1.1.3`: `sase-listen` (Markdown → chaptered, loudness-normalized MP3 podcast feeds), `sase-telegram`, `sase-research-artifacts`, `sase--research`.
  - `~/bob/sase_post_blog.md`: `sase-spotify` (playlists and podcast audits) and `bob` vault automation.

---

### Tier 2 — Decide at Capture Time (`🌱 Seed` or Fold into Existing Record)

#### 7. Chasing Seven Moving Targets (`chasing_seven_moving_targets`) · `not_ready` · `🌱 Seed`
- **Drafting claim:** *Wrapping seven frontier labs' agent CLIs means inheriting seven undocumented, fast-moving targets — flags vanish, billing payloads change shape (`vendor_drift`), instruction channels silently double-load or drop context, and keeping every adapter conforming to one contract is an ongoing maintenance tax.*
- **Why #7:** All three existing records in `🛑 Why SASE is still NOT ready?` (`ai_slop`, `fighting_slop`, `sase_is_too_complex`) are about the same thing (internal code bloat). Adding the *external* maintenance tax directly balances `sase_is_a_meta_harness` and preempts the #1 engineering skepticism every reader will feel about wrapping 7 closed CLIs.
- **Verified evidence:** `docs/reference/providers/usage.md` (dedicated `vendor_drift` reason code; Grok unified-billing payload shift), `decisions:adapters-normalize-harnesses` (Muse invisible keep-alive), `decisions:instructions-per-invocation` (7 distinct delivery/suppression hacks), `docs/reference/diagnostics.md` (`llm.cli_shadow` catching `PATH` vs `NVM_BIN` mismatches).

#### 8. Interweaving Code and Prompts (`interweaving_code_and_prompts`) · `macros` · `🌱 Seed` *(or fold into `agent_control_flow`)*
- **Drafting claim:** *A single SASE prompt can interweave LLM turns and deterministic scripts: `---` segments turn one draft into a multi-unit graph, `%proc` runs Bash or Python inline, `%if` gates launches with predicates, and `sase var` passes typed JSON outputs (`{{ agents["build"].report_path }}`) from any producer to every downstream waiter.*
- **Why #8:** Your own earliest blog notes (`~/bob/sase_blog_0_legacy_notes.md` line 9) highlighted *"the inability to interweave LLM agent calls with deterministic code (e.g. bash scripts)"* as Gas Town's fatal flaw. SASE now ships the full prompt-level primitive set (`---` prompt stacks, `%proc`, `%if`, `sase var`, synthesized `plan_file`/`artifacts`/`created_epic`, `{@1}` keyed hood tokens), yet `%proc`, `%if`, and `sase var` have **zero mentions** across all 65 records.
- **Verified evidence:** `docs/reference/macros/directives.md`, `docs/reference/macros/multi-agent-prompts.md`, `docs/reference/tui/prompt-stacks.md`.
- **Fold option:** If `macros` (already 6 records) feels full, add `%proc`/`%if`/`sase var` as the concrete meat inside `agent_control_flow`.

#### 9. The Rust Core Boundary (`the_rust_core_boundary`) · `what` · `🌱 Seed` or `⏭️ Later`
- **Drafting claim:** *SASE didn't add 717K lines of Rust for hype — it drew a cross-frontend litmus test: anything a CLI, mobile gateway, web UI, or editor LSP must agree with the TUI on (beads, goals, queries, prompt stashes, artifact indexes, notifications, staged handoffs, footprint) lives in the required `sase-core` Rust crate with zero Python fallback, while Textual presentation and pluggy plugins stay in Python.*
- **Why #9:** **Unfired Chekhov's gun in paragraph 2.** `sase_blog_contents.md` line 10 explicitly announces *"~4.2 million lines of Python and Rust code"*, yet `rust` and `sase-core` appear **0 times** across all 65 zettels. Readers will ask why Rust is there; `decisions:rust-core-required` + `AGENTS.md §1.3` gives a crisp, stealable boundary rule (and quietly explains how `sase_gateway` / mobile / future web frontends stay consistent with the TUI).
- **Verified evidence:** `sase_blog_contents.md` line 15 (`716,778` tracked Rust lines / `1,798` `sase-core` commits), `decisions:rust-core-required`, `AGENTS.md §1.3`, `docs/contribute/rust-backend.md`, `docs/reference/integrations/mobile-gateway.md`.
- **Park option:** Mark `⏭️ Later` (pointing to `Later Posts: SASE's Architecture`) *only* if you keep a one-line parenthetical in the lede or `why_a_tui`.

#### 10. Zero-LLM-Turn Green Landings (`prepared_host_completion`) · `project` (or `turn`) · `🌱 Seed` *(or make centerpiece of `host_owned_completion`)*
- **Drafting claim:** *An agent shouldn't burn another frontier-model turn just to read `exit 0` from pytest and run `git commit`: `sase final prepare` seals a commit declaration and worktree fingerprint onto a verification monitor, so green checks (or receipt-proven all-KNOWN/FLAKY runs) land directly through the host with zero extra LLM tokens — waking a recovery agent only when something breaks or drifts.*
- **Why #10:** This is the jaw-dropping payoff where `agents_are_single_turn`, `host_owned_completion`, `every_command_is_a_record`, and `decisions:receipts-prove-before-they-skip` snap together. Unlike Round 2 #12 (`waiting_without_a_live_model`, which you skipped), this focuses strictly on the *zero-token landing* invariant — and explains why receipts prove completion without skipping test execution (0 already-passing `check` repeats across 527 measured runs).
- **Verified evidence:** `docs/reference/automation/monitors.md#prepared-host-completion`, `decisions:handoffs-end-through-host-completion`, `decisions:receipts-prove-before-they-skip`, `/sase_final` skill (`accept: "no-new"`).
- **Fold option:** `host_owned_completion`'s current claim is very thin (*"Host-owned completion started as a hack, but has become a powerful asset"*); making Prepared Completion its centerpiece proof avoids adding a 9th record to `turn`.

#### 11. Noise-Resistant Agent Backlogs (`corroborated_bead_triage`) · `plan` · `🌱 Seed` *(or upgrade `bead_lifecycle`)*
- **Drafting claim:** *Letting dozens of agents file every bug and flake they stumble across will bury you in tickets unless the backlog filters itself: SASE withholds `TaskTriage` gates behind per-type `+1` corroboration bars (3 independent sightings for a flake, 1 for a bug) and lets you snooze tasks with a dual trigger — wake in N days or after K more `+1`s, defaulting to "stale, no new evidence" when time wins.*
- **Why #11:** `bead_lifecycle` currently says only *"Bead triage/lifecycle needs to be thoroughly designed in v2,"* which undersells one of SASE's cleverest shipped answers to agent-generated alert fatigue (`+1` and `snooze` both have **0 hits** across all 65 records).
- **Verified evidence:** `docs/reference/work-units/bead-triage.md` & `docs/reference/automation/scheduler-default-routines.md` (`min_plus_ones`: `ci/feature/memory=0`, `bug=1`, `flake=3`; `sase bead snooze -u 7d -p 2`; `BeadSnooze` primary branch **Close**; single-pending-gate invariant owned by `bead_task_triage`).
- **Fold option:** Upgrade `bead_lifecycle` to split "what already works today (`+1` corroboration + dual-trigger snooze) vs what v2 still needs to unify."

---

### Tier 3 — Default to `⏭️ Later` (or Fold as Notes)

#### 12. Graduated Autonomy (`%auto`) (`graduated_autonomy_auto`) · `gate` or `macros` · `⏭️ Later` *(or fold into #4)*
- **Claim:** *Autonomy isn't a global on/off switch: `%auto` lets each launch dial which gates auto-approve (`plan`, `tale`, `epic`, `manual`, `off`), while human-only choke points (`sudo`, triage, unrequested memory writes) refuse automatic resolution and follow-up turns can only narrow autonomy, never widen it.*
- **Evidence:** `docs/reference/macros/directives.md` (`%auto`), `docs/reference/automation/monitors.md` (narrow-only inheritance), `docs/reference/automation/notification-gates.md` (`memory_decision_requires_human`).

#### 13. Patches and Proposal Stitches (`patches_and_proposal_stitches`) · `project` · `⏭️ Later`
- **Claim:** *A Patch is SASE's durable local review record for a PR-sized change — tracking commits (`STITCHES`), semantic `DELTAS`, `HOOKS`, `MENTORS`, and `CHAT` transcripts outside the chat — and a proposal stitch `(2a)` lets an agent or mentor test an alternative diff before you commit it.*
- **Why `⏭️ Later`:** `Patch` is #5 of SASE's 7 core nouns (`docs/concepts/index.md`) and anchors today's new `mentors` record (`stitch` has 0 hits across all 65 zettels), *but* `sase_blog.md` explicitly reserves ChangeSpecs for `Later Posts`. Park `later` and add a 1-sentence Patch gloss inside `mentors` so readers aren't stranded.

#### 14. Surviving Self-Modification (`surviving_live_updates`) · `automation` · `⏭️ Later`
- **Claim:** *When agents constantly update SASE while ten other agents are running inside it, restarts can't kill in-flight work: SASE runs monitors, gates, drains, and updates as detached procs outside the TUI, isolates agents in per-run systemd scopes, and automatically restarts update-skew casualties once behind a storm-breaker pause.*
- **Evidence:** `docs/guides/recover-interrupted-agent.md` (`agent_auto_restart` 1-shot classifier + `sase agent auto-restart resume` storm breaker), `docs/reference/automation/monitors.md` (double-fork + transient `systemd-run --user --scope`).

#### 15. Escalate to `@xlarge` Before Waking a Human (`escalate_before_waking_human`) · `future` · `⏭️ Later`
- **Claim:** *Human attention is the top rung of the model escalation ladder: before a smaller model wakes me with a question, a stranded bead, or an unvetted plan, SASE should escalate the problem to `@xlarge` first.*
- **Why `⏭️ Later`:** One of only **3 open tasks** in `~/bob/sase.md` (`^escalate-stranded-and-qs`, refreshed today `2026-12-04`) — it got buried inside Round 2's skipped Gas Town / Goals bundle (#7), and `future` already holds 9 records. Park `later` or fold into `goals`.

---

## Critical Blind Spot to Watch (Even Without Adding a Record)

Because you passed on both Round 2 #3 (`prototype_gone_wild`) and #8 (`guardrails_not_permission_prompts`), **zero of your 65 records currently contain the words `security`, `sandbox`, or `sudo`** — while `research_swarms` explicitly names `--dangerously-skip-permissions`, `one_workspace_per_agent` emphasizes workspace isolation, and `sase_pre_blog.md` still has an open pre-blog blocker (`Do thorough security audit before releasing the blog post`).

Even if you do not mint a standalone security record:
- Add an explicit two-sentence **"workspace isolation ≠ security sandbox; no security audit yet"** caveat to **`one_workspace_per_agent`** and **`sase_is_too_complex`** (or **`tree_shaker_not_a_jelly_maker`**).
- Let **#1** (`sase config trust`), **#4** (`/sase_sudo` PAM gates), and **#5** (exit-2 guardrails, explicitly labeled *"guardrails against habit, not a sandbox"*) show what choke points *do* exist today.

---

## High-Value Dated Notes to Append to Existing Records (No New Card Needed)

1. **`commit_tags`:** Add the fresh verified HEAD provenance numbers — since 2026-11-01, **669 / 672** (~99.6%) `sase` commits carry `SASE_AGENT=`, and the `SASE_MODEL=` split since 2026-10-17 is **Muse 375 · Codex 365 · Grok 281 · Claude 94 · agy 1** (Claude lands the fewest — instant rebuttal to "just a Claude Code wrapper"; re-derive on publish day).
2. **`one_workspace_per_agent`:** Add audited cross-repo opens (`sase repo open gh:owner/repo -r "<reason>"` — never web-fetching GitHub code; every modified opened repo automatically becomes a commit obligation in `/sase_final`) plus the *isolation ≠ sandbox* caveat above.
3. **`the_wait_directive`:** Note the dual **reverse-wait (`%hold` / `sase agent hold run -- just check-full`)** — pull-evaluated admission barrier with fail-open TTL (`decisions:hold-pull-fail-open`), plus `%wait`'s default epic-following (`for_epic=true`) with deadlock and cycle guards.
4. **`what_came_before`:** Close the loop on `tmux_ai_window` by noting **`sase tmux-agent` (`t` in Launch Control)** — the built-in escape hatch that opens an *unmanaged* interactive CLI tmux window (ignoring automatic-routing disables) when you intentionally *don't* want single-turn orchestration.
5. **`the_prompt_composer`:** Recover the still-lost **Vim-mode joke** (0 hits across all 65 records; conversion task closed 2026-11-21) alongside `g=` Frontmatter Panel and `gX`/`gL` raw `<placeholder>`-to-Jinja conversion.
6. **`layers_of_prompt_management`:** Attach the three stash screenshots (`img/20260802_1449*.png`) and mention **Prompt Stash Trash + append-only `prompt_stash_archive.jsonl`** (zero-loss draft recovery).
7. **`model_alias_pools`:** Add `decisions:size-alias-effort-ladder` (`xhigh` on first appearance from `@xlarge` down, one rung lower per reappearance, multi-provider pools) and Launch Control's **Alias History (`H`)** model-share breakdown.
8. **`goals`:** Update to match shipped reality — the Rust-owned **`sase goal` event ledger is shipped** (`decisions:goal-ledger`, `@goal:<id>`, human-only mutation verbs refusing inside agents), while deterministic host binding (`decisions:goals-host-binds`), claims, and legends remain future.
9. **`fighting_slop`:** Note the live numbers on HEAD — **7 active code-owned flags** (6 sunset, 1 beta) reconciled by `FlagTriage` gates (`Remove / Extend / Keep / Close`), plus **`sase doctor` (113 read-only checks)** and **`sase validate`**.
10. **`mentors`:** Add a one-sentence gloss of **Patches & proposal stitches `(2a)`** if #13 stays `⏭️ Later`, so readers know what mentors are reviewing.

---

## Spine & Hygiene Reminders

- **`sase_blog_contents.md` drift:** Still has `§1.9 Services` and `§1.10 Plugins` as separate sections (needs merging to match today's `⚙️ Config + Services + Plugins`), and is missing links for today's 10 newest records (`alternations`, `the_wait_directive`, `agent_hijack`, `turn_session_clan_tribe`, `plans_that_scale`, `commit_tags`, `every_command_is_a_record`, `the_machine_is_the_bottleneck`, `mentors`, `types_of_tokens`, `fighting_slop`, `swes_only_build_factories_now`, `tree_shaker_not_a_jelly_maker`). Tracked by `sase_blog#^reconcile-sase-blog-contents`.
- **`sase_blog_drafts.md`:** Still covers only ~28 of 65 seeds across Waves 1–7. Tracked by `sase_blog#^plan-sase-blog-drafts`.
- **Dec 10 E2E Walkthrough (`^one-bob-e2e-feature`):** Already scheduled in `sase_blog.md`; mint its `how_i_use_sase` zettel once the concrete `bob-cli` feature is chosen.

---

## Reference & Library Check

Relevant reading already tracked in your vault before drafting the new/updated records above:
- **Lei Hua, *Beyond the Agent Harness*** (`arXiv:2611.06946`, `[[ref/papers/beyond_the_agent_harness]]`) — already in your library (queued since 2026-12-03, Next task in `sase_blog.md`, 1 highlight); key context for `sase_is_a_meta_harness` and #7.
- **Ahmed E. Hassan et al., *Agentic Software Engineering*** (`arXiv:2509.06216`, `[[ref/papers/agentic_software_engineering]]`) — already in your library (queued since 2026-10-07, 2 highlights/comments — including *"Listing 2. A Consultation Request Pack (CRP)... This is a LOT like gates!"* for #4).
- **Anthropic, *Scaling Managed Agents with stable interfaces*** (`[[ref/blogs/managed_agents]]`) — already in your library (queued since 2026-12-04, Next task in `sase.md`); timely comparison for #3/#9/#10.
- **Louis Claxton, *The AI-native SDLC playbook*** (`[[ref/blogs/the_ai_native_sdlc_playbook]]`) — already in your library (queued since 2026-10-28, 8 highlights/comments — including your note comparing `sase/plans/` directories vs sidecar repos and *"Governance is enforced as the AI acts, with hooks as approval gates"* for #4/#5).
- **IBM Prompt Declaration Language (PDL)** (`https://github.com/IBM/prompt-declaration-language`) — absent from `ref/` (mentioned in `~/bob/sase_better_macros.md`); optional prior-art reference if #8 (`interweaving_code_and_prompts`) survives drafting (`bob ref create https://github.com/IBM/prompt-declaration-language`).

Library check: 4 of 5 candidates already in your library (0 finished).
