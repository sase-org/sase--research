# New Records for the SASE Blog Zettel Album (December 2026 Follow-Up)

> **Date:** 2026-12-04 · **Researcher:** `gem` (independent report)
> **Target album:** `~/bob/sase_blog_zettel.md` (51 records, 16 sections)
> **Prior research consulted:** `research:202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions.md` (2026-11-25)

## Executive Summary

Since the 2026-11-25 research pass, your album has crossed a major threshold:

- **Records:** **29 → 51** (+22 added between Nov 28 and Dec 3, including 17 added in a single pass on Dec 3).
- **Sections:** **18 → 16** (`fleet` and `demos` were deliberately removed; `remote_machines` moved into `future`).
- **Coverage:** **15 of 16 sections are now populated.** Only **one** section remains empty: **`tools: 🛠️ Tools + Compute`** (0 records).
- **Drafting reality:** All **51 of 51** records are still `🌱 Seed` (still only `skills_should_be_procedural_memories` has `## Draft` prose), and `sase_blog_drafts.md` only tracks 28 of the 51 records across Waves 1–7.

That changes the bar for adding new records. On Nov 25 the problem was eight empty sections and missing spine pillars. On Dec 4 the danger is **album bloat**: every new zettel is another card you have to draft or cut before `v1-draft` unblocks.

Accordingly, this report applies a stricter filter than Nov 25:

1. **Respect your Dec 3 curation choices.** Do not re-propose `demos`, `fleet`, `naming_things`, `motion_isnt_progress`, or generic disclaimer lists (`prototype_gone_wild`) that you deliberately skipped or dropped.
2. **Fill the lone empty section (`🛠️ Tools + Compute`) properly.** It holds **two** of SASE's most original, empirically measured engineering stories — *Tools* (guarded ToolRuns, inline-then-escalate, witness-backed triage, proof-only receipts) and *Compute* (local host capacity as the real multi-agent bottleneck: weighted runner slots, priority deference, per-tool FIFO caps, pull-evaluated `%hold` barriers, and two-speed verification/CI).
3. **Expose the major real subsystems of Dec 2026 SASE that zero of the 51 zettels mention.** A direct grep across all 51 files returns **zero hits** for `rust` / `sase-core`, `footprint`, `sudo`, `capacity`, `tool run` / `toolrun`, `receipt`, `stitch`, `sandbox`, `corpus`, or `tale` (as plan tier), and zero dedicated coverage for **Monitor turns / staged handoffs**, **Plans & Plan Decisions** (the literal `plan` slug of the Artifacts section!), or **Harness Adapter normalization** across seven CLIs.
4. **Keep incremental details out of new zettels.** Put re-homes, stale-term fixes, lost jokes, and supporting numbers into a short **Strengthen / Re-home** table on existing records instead of inflating the seed count.

**Recommended capture budget:** Add **Tier 1 (Ranks 1–6)** before Wave 1 drafting — that closes `tools`, fills the missing `plan` namesake, completes `turn` and `the_agent_cli`, and upgrades `not_ready` from pure confession into mechanical counter-pressure. Pull from **Tier 2 (Ranks 7–11)** selectively for architectural depth and reader trust, and treat **Tier 3 (Ranks 12–15)** as either sharp short punches or `⏭️ Later` cards for follow-up posts.

---

## Album State & Structural Gap Audit (2026-12-04)

### Section Coverage Matrix

| Section key | Label | Count (Nov 25) | Count (Dec 4) | Structural diagnosis |
| --- | --- | ---: | ---: | --- |
| `intro` | 🪝 Intro | 1 | **3** | Solid (`inspired_by_the_sase_paper`, `swes_build_the_software_factory`, `what_came_before`). Lede + stats caveat live in `sase_blog_contents.md`. |
| `what` | 🧱 What is SASE? | 3 | **6** | Strong conceptual core, **but** paragraph 2 of `sase_blog_contents.md` says "Python and Rust" while zero zettels explain `sase-core` or the Rust/Python boundary. |
| `macros` | 📜 Prompt language (macros) | 4 | **4** | Well-balanced. Needs `## Notes` updates (size-alias effort ladder, lost Vim joke, `prompt input widget` → `prompt composer`, `g<` placeholder fill), not new records. |
| `the_agent_cli` | 🤖 Agent CLIs | 2 | **3** | Covers retries, installs/updates, usage limits. Missing the hard engineering reality of **normalizing 7 divergent CLIs** (private waits, foreign memory, instruction channels/caps). Also `microsoft_ceo_...` belongs here, not in `turn`. |
| `memory` | 🧠 Memory | 2 | **3** | `glossary_and_decisions_memory_webs` landed nicely. Missing the transferable law (**Mechanism Follows Corpus**) and **how memory writes & history work** (`/sase_memory_write`, quote-verified decisions, git-native `sase memory history`). |
| `turn` | 🔁 Turn < Session < Clan < Tribe | 3 | **6** | Single-turn, finalizers, Codex-app comparison, swarms, and subagents are in. Missing **Monitor turns** (non-LLM turns + prepared completion) and **Staged Handoffs** (why kill-path handoffs lost commits). `microsoft_ceo_...` is misfiled here. |
| `gate` | 🚦 Gates | 0 | **2** | Both records (`plan_mode_is_a_gate`, `a_gate_never_blocks_an_agent`) are abstract principles. Missing a jaw-dropping concrete example (**`/sase_sudo` hash-bound root gates** + human-only global installs) and the **escalate-before-waking-human** principle. |
| `plan` | 🎨 Artifacts | 5 | **5** | **Namesake gap:** YAML key is `plan`, yet none of the 5 records explain **Plans (Tales vs. Epics) & Typed Plan Decisions**. |
| `project` | 💾 VCS | 2 | **3** | `host_owned_completion`, `monorepo_tools_are_trending`, `one_workspace_per_agent`. Zero mention of **Patches / Stitches / Mentors** (noun #5 in `docs/concepts/index.md`) or the "noise costs more for agent authors" lesson. |
| **`tools`** | **🛠️ Tools + Compute** | **0** | **0** | **ONLY EMPTY SECTION.** Needs two distinct claims matching both halves of its title: **ToolRuns + Triage + Receipts** and **Host Capacity / Local Compute Admission**. |
| `automation` | ⚙️ Services | 0 | **1** | `jobs_are_deterministic` covers the core thesis well. Your Dec 2 open question (*"Routine jobs should never launch agents, only create beads?!"*) is either a note there or paired with Rank #15. |
| `plugins` | 🔌 Plugins | 0 | **1** | `everything_is_a_plugin` is sufficient for the intro post. Put 13 entry-point groups + GitHub `topic:sase--plugin` zero-infra catalog + `plugin-commands` into its `## Notes`. |
| `how_i_use_sase` | 🔍 How I use SASE | 0 | **1** | Yesterday you reshaped `research_swarms` into the 0→4 maturity ladder (great!), which left **no record showing what daily life inside SASE actually looks like** (the away-from-keyboard podcast/PDF/Telegram loop, or one concrete task end-to-end). |
| `not_ready` | 🛑 Why SASE is still NOT ready? | 2 | **2** | Both records (`ai_slop`, `sase_is_too_complex`) are pure confessions. Missing **(a) how SASE fights slop mechanically** (`sase footprint` census + sunset feature flags) and **(b) honest trust/security boundaries** (workspace isolation ≠ security sandbox, no security audit yet, buggy Agents tab). |
| `future` | 🔮 Future Work | 5 | **9** | Already 18% of the album — **do not bloat.** Note that `goals` already has a shipped Rust ledger (`decisions:goal-ledger`), so its framing needs updating rather than another future card. |
| `close` | 🏁 Conclusion | 0 | **2** | Clean two-beat landing (`optimal_experience_not_optimal_performance`, `out_of_tokens`). Complete as-is. |

### Zero-Hit Blind Spot Check Across All 51 Existing Zettels

Running case-insensitive keyword checks across all 51 files in `~/bob/sase_blog_zettel/*.md` confirms that the following load-bearing SASE concepts currently have **zero** dedicated coverage:

- `rust` / `sase-core`: **0 zettels**
- `capacity` / runner slots / `%hold`: **0 zettels**
- `toolrun` / `tool run` / `receipt`: **0 zettels**
- `footprint` / sunset flags (`sase flag`): **0 zettels**
- `sudo` (`/sase_sudo`): **0 zettels**
- `sandbox` / security boundary: **0 zettels**
- `tale` (plan tier) / Plan Decisions: **0 zettels** (`tale` only matched `stale` in `memory_and_docs_are_the_same.md`)
- `patch` / `stitch`: **0 zettels** (`patch` only matched `dispatch`)
- `corpus` (`corpus-before-mechanism`): **0 zettels**
- `monitor` / `handoff`: mentioned only in passing inside `agents_are_single_turn.md`
- `vim`: **0 zettels** (the "never let them disable Vim mode" joke is still unrecovered)

---

## Ranked List of Recommended New Records

Format: **Rank. Title** (`suggested_stem`) · `section` (`status`) — followed by a one-sentence draft claim in your register, why it earns a slot in a 51-record album, and concrete evidence from the codebase, `decisions:*` web, and Bob vault.

### Tier 1 — High-Conviction Gaps (Add Before Wave 1 Drafting)

#### 1. Host Capacity Is the Real Bottleneck (`host_capacity_is_the_bottleneck`) · `tools` (`seed`)

- **Draft claim:** Running ten parallel coding agents on real local hardware saturates CPU and RAM long before it saturates API quotas, so SASE treats host compute as a first-class admission plane: weighted runner slots, priority deference windows, per-tool FIFO concurrency caps, pull-evaluated `%hold` barriers, and two-speed verification.
- **Why #1:** Fills the **sole empty section (`🛠️ Tools + Compute`)** with the `+ Compute` story that the Nov 25 report missed completely — and arguably SASE's most distinctive real-world systems lesson. Almost every 2026 agent framework assumes infinite cloud sandboxes or treats tokens as the only scarce resource. On real boxes (`apollo`, `athena`), a single `just check-full` eats a quarter to half of the machine continuously.
- **Evidence & hooks:**
  - `docs/reference/runner-slots.md` (`max_running_agents`, `%q(w=..., p=..., capacity=...)`, priority deference window `min((priority - 10) * 3, 60)s` so deprioritized waiters yield to dependency-chained successors, `sase agent load` capacity inspector just polished in Dec 2026 commits `9c3ca52d9b` / `7e1664dd68`).
  - `docs/reference/automation/tools.md` (§Admission: per-host FIFO `tool_runs.admission.max_concurrent`, backpressure because waiting monitors keep their runner slot).
  - `docs/reference/agents/agent-holds.md` & `decisions:hold-pull-fail-open` (pull-evaluated, fail-open reverse-wait barriers with 2h default / 12h cap TTL so a corrupted store never freezes the host).
  - `decisions:check-full-is-explicit` & `decisions:ci-two-speed-split` (two-speed local checks and `Master Gate` vs. scheduled 2-hour `Full CI`, because host capacity — not test speed — is the constraint).

#### 2. Test Runs Should Be Data, Not Scrollback (`test_runs_are_data_not_scrollback`) · `tools` (`seed`)

- **Draft claim:** Agents run checks constantly — often against an already-red master — so SASE turns expensive commands into guarded, fingerprinted ToolRuns that escalate past provider timeouts without restarting, triage failures with independent witnesses without ever mutating an exit code, and mint proof-only receipts for completion.
- **Why #2:** The `Tools` half of `🛠️ Tools + Compute`, sharpened well beyond Nov 25's `every_command_is_a_record`. It directly answers two problems every multi-agent developer hits on week one: *(a)* agents burning hours re-discovering a known-red master or getting SIGKILLed at a provider CLI's synchronous timeout, and *(b)* how to trust an agent that says "tests passed" (`sase tool show` replays fingerprints, stage waterfalls, and retained output). Splitting `tools` into Rank #1 (*Compute*) and Rank #2 (*Tools*) matches the section's own title cleanly without overloading either claim.
- **Evidence & hooks:**
  - Real measured waste from `decisions:record-before-admit`: over 14 days on `apollo`, **37.2 hours** of repeated verification commands and **16.24 hours** of `check-full` runs re-discovering a single month-old known-red failure — while the speculative admission-first epic (`sase-zm`) had 14 phases and 0 landed.
  - `decisions:guarded-recipes` (`tools/require_tool_run`: dependency-free POSIX `sh` guard enforcing `sase tool run` routing after instruction-only adoption plateaued at ~90%).
  - `docs/reference/automation/tools.md` (§Inline-then-escalate: hitting a provider's sync ceiling exits `124` without stopping the command and hands the exact same ToolRun id to `sase monitor start -J`).
  - `decisions:triage-annotates-does-not-change-exit-codes` (`NEW` / `KNOWN` / `FLAKY` / `UNKNOWN`, where `KNOWN` requires an independent witness) and `decisions:receipts-prove-before-they-skip` (0 already-passing `check` repeats across 527 fingerprinted runs; receipts authorize prepared `accept: no-new` completion without skipping execution).

#### 3. Plans That Outlive the Chat: Tales, Epics, & Plan Decisions (`plans_tales_epics_and_decisions`) · `plan` (`seed`)

- **Draft claim:** Agent plans shouldn't die inside a chat window: SASE validates plans as typed tales (one agent) or epics (multi-phase DAGs), archives them alongside the prompt that generated them, and lets reviewers lock in structured Plan Decisions that are injected verbatim into every implementing agent.
- **Why #3:** Fixes the most glaring namesake gap in the album. The Artifacts section's YAML key is literally `plan`, yet its five existing zettels (`artifact_links`, `audited_artifact_reads`, `bead_lifecycle`, `beads_and_birds`, `repos_vs_directories`) talk around plans without ever explaining what a SASE Plan is. Typed **Plan Decisions** (interactive toggles and choices in YAML frontmatter rendered consistently in TUI, Telegram, and CLI, with quote-verified provenance for memory edits) are also one of SASE's cleanest original UI/protocol ideas.
- **Evidence & hooks:**
  - `docs/reference/work-units/plans.md` (prompt-archive publication before plan promotion, `YYYYMM/` sidecar layout, durable monitor-backed epic launches).
  - `docs/reference/work-units/plan-format.md` (`tier: tale|epic`, `sase plan validate`, `decisions:` frontmatter compiled into gate schemas, host-stamped Reviewer Decisions block delivered literally to every phase worker).
  - Recent automatic zombie-epic recovery (`a5fde6cd11`, `epic_liveness` routine in `docs/reference/automation/scheduler-default-routines.md`).
  - Your own Bob vault note on `sase_art.md` (`^decisions`): *"plans: already supported"* as the template you want to extend across every artifact type.

#### 4. Monitor Turns & Staged Handoffs: Long Work Without a Live Model (`monitors_and_staged_handoffs`) · `turn` (`seed`)

- **Draft claim:** A SASE session isn't even all LLM turns: long builds, tests, and waits become detached monitor turns that hold the workspace claim at zero token cost — and every turn-ending handoff (gate, plan, question, sudo, monitor) stages while the agent is alive so host finalizers commit its edits before anything transitions.
- **Why #4:** Bridges `agents_are_single_turn`, `finalizers`, and `a_gate_never_blocks_an_agent` with the missing non-human half of single-turn execution. Two killer engineering payoffs live here: *(1)* **prepared host completion** (`sase final prepare` + `sase monitor start -f <ref>`), where a green test monitor lets the host commit and close the bead with **no follow-up LLM turn at all**; and *(2)* the hard-won **staged handoff** reversal (`decisions:handoffs-end-through-host-completion`), born after kill-era handoffs terminated runners before finalizers ran and literally lost commits (lander plan-status edits and a `sase-core` fix).
- **Evidence & hooks:**
  - `docs/reference/automation/monitors.md` (`--mon` member in the same agent session, workspace-claim handoff, `-w 0` pure-wait monitors, `-J` ToolRun joins).
  - `docs/contribute/monitor-completion.md` (prepared `accept: pass` and `accept: no-new` host completion with precommit receipt re-verification).
  - `decisions:handoffs-end-through-host-completion` (unifies all 8 turn-ending handoffs under stage → `/sase_final` → host adoption).

#### 5. Fighting Slop Mechanically: Usage Census & Sunset Feature Flags (`fighting_slop_mechanically`) · `not_ready` (`seed`)

- **Draft claim:** Complaining about AI slop doesn't delete it, so SASE built mechanical counter-pressure: a local usage census (`sase footprint`) with a CI-checked catalog of every surface to expose unused features, plus mandatory sunset feature-flag beads that fire triage gates to force temporary backward-compatibility branches out of the tree.
- **Why #5:** Right now `not_ready` has only two confessions (`ai_slop`, `sase_is_too_complex`), and `future` has `delete_stuff`. Adding this turns `not_ready` into a memorable three-beat engineering arc: *what slop looks like* → *why complexity got ahead of me* → *the automated machinery I built to fight back (and why it's still an uphill battle)*. The line from `docs/contribute/footprint.md` is ready-made blog prose: *"The catalog is the denominator; without it, 'never used' is indistinguishable from 'never measured.'"*
- **Evidence & hooks:**
  - `docs/contribute/footprint.md` (8 namespaces: `cli`, `tui`, `view`, `macro`, `skill`, `config`, `auto`, `plugin`; `just lint` fails if `catalog.jsonl` drifts; 9 lenses including `cold`, `fading`, `agent-only`, `dead-paths`; 60 catalog / 30 active days candidate gate; privacy-safe export governance).
  - `sase/memory/sase_flags.md` (`sase flag new` requires `--when-enabled`, `--when-disabled`, `--remove-when`, plus dual date + release thresholds; `FlagTriage` gate forces Remove / Extend / Keep-as-config / Close).
  - `sase/memory/symvision.md` & `toobig_split` (structural linters paired with `sase_back_policy` history in `sase.md`).

#### 6. Adapters Normalize Harnesses (Taming Seven Unruly CLIs) (`adapters_normalize_harnesses`) · `the_agent_cli` (`seed`)

- **Draft claim:** Wrapping seven coding-agent CLIs sounds like thin subprocess glue until they fight back with invisible background loops, competing auto-memory, tight instruction caps, and double-loaded `AGENTS.md` files — SASE's adapter layer mechanically strips those harness quirks and delivers one verified instruction bundle per invocation.
- **Why #6:** `sase_is_a_meta_harness` argues *why* SASE wraps CLIs; this is the war-story proof of what that actually costs in engineering. Readers building multi-agent tools will immediately recognize these pain points and respect the rigor of solving them mechanically rather than with hopeful prompt prose.
- **Evidence & hooks:**
  - `decisions:adapters-normalize-harnesses` (Muse's invisible unbounded wake keep-alive; disabling native background/wake primitives mechanically and passing `SASE_PROVIDER_SYNC_CEILING_SECONDS`).
  - `decisions:instructions-per-invocation` & `docs/reference/memory/instruction-bundles.md` (explicit channels: Claude `--append-system-prompt-file` + separate helper bundle, Codex `developer_instructions` with `project_doc_max_bytes=0`, Grok `--rules`, Muse prompt prefix; suppressing foreign memory via Claude `autoMemoryEnabled: false`, Codex shadow home, `GROK_MEMORY=0`; compile-time compaction ladder for Codex's 32 KiB and Grok's 120 KiB caps; `sase instructions verify` to prove delivery).
  - `decisions:readable-agents-md` (keeping committed `AGENTS.md` + byte-identical `CLAUDE.md` as a readable projection for humans, GitHub, and legacy-discovery CLIs `agy`/`qwen`/`opencode`).

---

### Tier 2 — Strong, Distinctive Additions (Architecture, Security Trust, & Personal Loop)

#### 7. Python Cockpit, Required Rust Core (`sase-core`) (`python_cockpit_required_rust_core`) · `what` (`seed`)

- **Draft claim:** SASE splits into a Python cockpit (TUI, plugins, process side effects) and a required Rust core (`sase-core`) with no Python fallback — not for premature speed, but so future Web, mobile, CLI, and editor frontends can never silently diverge from the TUI.
- **Why #7:** Your own intro draft (`sase_blog_contents.md` line 10) states `"Python and Rust code"`, yet not a single one of the 51 zettels mentions Rust or `sase-core`. Better yet, there is a concrete architectural lesson inside it: SASE originally ran a Python fallback dispatcher alongside Rust and watched shared logic quietly diverge, so it killed the fallback (`decisions:rust-core-required`) and adopted a crisp litmus test (*if another frontend needs the behavior to match the TUI, it belongs in Rust*).
- **Evidence & hooks:**
  - `decisions:rust-core-required`, `rust_core_backend_boundary.md`, `docs/contribute/rust-backend.md` (PyO3 prebuilt wheels via `sase-core-rs`, owning 20+ deterministic domains: query corpus, beads, goal ledger, footprint SQLite store, ToolRun ledger, memory history, staged handoffs, Macro LSP, mobile gateway).

#### 8. Workspace Isolation Is Not a Security Sandbox (`isolation_is_not_a_sandbox`) · `not_ready` (`seed`)

- **Draft claim:** Giving every agent its own git clone isolates working trees, not security boundaries: SASE's recipe guards stop habit mistakes rather than hostile processes, no security audit has happened yet, and the Agents tab is still the buggiest surface of an alpha POSIX-only cockpit.
- **Why #8:** You rightly skipped Nov 25's catch-all `prototype_gone_wild` disclaimer list on Dec 3, but leaving zero trust-boundary honesty in `not_ready` invites an immediate HN/Lobsters pile-on around `--dangerously-skip-permissions` + full host access. Framing the honesty around a real technical distinction — **filesystem isolation ≠ OS sandboxing** — is far sharper than a generic "it's alpha" bullet list, and directly reflects your own `sase_pre_blog.md` blocker (*"Do thorough security audit before releasing the blog post"*).
- **Evidence & hooks:**
  - `docs/reference/automation/tools.md` & `decisions:global-install-is-human-only` (both explicitly document that `tools/require_tool_run` and install guards are *"a guardrail against habit, not a security boundary"*).
  - `sase_pre_blog.md` (open security-audit blocker; unstable features behind flags).
  - `sase_blog.md` (*"Mention that the agents tab is the buggiest part of the TUI!"*; limitations list requested since 2026-06-07).

#### 9. Reviewed Sudo Without Passwordless Root (`/sase_sudo`) (`reviewed_sudo_gates`) · `gate` (`seed`)

- **Draft claim:** Autonomous agents should never get passwordless `sudo` or touch a password, so SASE turns privileged work into a hash-bound gate: the agent submits exact argv commands, the host snapshots every executable's SHA-256, and only a real local terminal PAM prompt can authenticate and run them.
- **Why #9:** Gives `gate` an unforgettable concrete proof of how far the command-backed gate abstraction stretches — and draws a crisp line between what Telegram *should* approve (plans, questions) and what it *must refuse* (`sudo` approval requires a controlling `/dev/tty`). Pairs cleanly with `decisions:global-install-is-human-only` ("my agents even have to ask through a gate before reinstalling SASE itself").
- **Evidence & hooks:**
  - `docs/reference/automation/sudo.md` (rejects shells, `-c`, nested privilege tools, credential env vars; SHA-256 binary snapshots on the target host; dedicated Rust `sase_sudo_runner` verifies sealed manifest hash and invalidates sudo timestamp immediately after settlement; returns settlement-fitted ledger to the successor).
  - `decisions:global-install-is-human-only` (reinstalling global `sase` inside an agent breaks every sibling agent and the scheduler).

#### 10. The Away-From-Keyboard Loop: Podcasts, PDF Highlights, & Pocket Cockpit (`the_away_from_keyboard_loop`) · `how_i_use_sase` (`seed`)

- **Draft claim:** SASE doesn't chain me to a terminal: my research swarms compile straight into a private podcast feed via `sase-listen`, I listen away from the keyboard, annotate the PDF, approve plans and answer gates from Telegram, and feed those highlights back into the next epic.
- **Why #10:** Yesterday you turned `research_swarms` into your 0→4 progression ladder (which maps cleanly onto the SWE career ladder in its notes). That is a great zettel, **but** it left `how_i_use_sase` without a single card describing your actual daily workflow! The swarm → TTS private podcast → annotated PDF → Telegram gate → next epic loop is completely unlike anyone else's coding-agent setup — it is the single most memorable human story in SASE.
- **Evidence & hooks:**
  - Linked repos in `AGENTS.md`: `sase-listen` (chaptered, loudness-normalized MP3 private podcast feeds), `sase-telegram` ("pocket cockpit"), `sase-research-artifacts` (`research-highlights` file-hook template).
  - `sase_post_blog.md` line 72 (*"Artifact annotations should be auto-read when agents read the artifacts!"*) and `sase_art.md` (`^decisions`) as the next step closing this loop automatically.

#### 11. Mechanism Follows Corpus (Why I Deleted Memory Retrieval Three Times) (`mechanism_follows_corpus`) · `memory` (`seed`) *(or `what`)*

- **Draft claim:** I built dynamic memory retrieval three times before anything needed it and deleted all three; now SASE refuses to ship retrieval, admission, or caching machinery until a real measured corpus proves the need.
- **Why #11:** `memory.md` carries the joke (*"I've implemented memory every wrong way possible"*), and `glossary_and_decisions_memory_webs.md` shows the winning structure — neither states the transferable **engineering law** behind both, nor its cross-cutting proof across SASE. Every builder in 2026 is tempted to add vector RAG, predictive queues, or build caches on day one; your dated deletion ledger is pure gold.
- **Evidence & hooks:**
  - `decisions:corpus-before-mechanism`: keyword-triggered memory built **2026-04-12** / deleted **2026-05-31** (`e8c2f14bb`); episode recall built **2026-05-23** / deleted **2026-06-15** (`37973b8b3`); `keywords:` frontmatter removed **2026-07-13** (`21e1640ee`).
  - The positive proof — `decisions:rosters-load-on-demand`: shipped *only* after `bob-cli`'s decisions roster grew to 25,641 B (69% of its bundle) and forced compaction on every Codex turn (dropping Codex bundle from **30,954 B compacted** to **14,031 B uncompacted**, and `sase`'s `AGENTS.md` from **21,076 B → 13,868 B**).
  - Echoed identically in `decisions:record-before-admit` (`sase-zm` abandoned after 14 phases) and `decisions:receipts-prove-before-they-skip` (0 repeats in 527 runs).

---

### Tier 3 — Sharp Practitioner Lessons & Fresh Dec 2026 Ideas (Consider Now or Park `⏭️ Later`)

#### 12. One Ordinary Task, End to End (`one_ordinary_task_end_to_end`) · `how_i_use_sase` (`seed`)

- **Draft claim:** Before judging SASE by its architecture, watch one ordinary change move end to end — from prompt to plan decision, gate approval, recorded check, and host-owned commit — with the actual human minutes and rough edges left in.
- **Why #12:** Readers in late 2026 are deeply skeptical of unmeasured "10x agentic factory" claims. One honest, modest, timed real task walkthrough grounds the entire middle of the blog post and pairs cleanly with Rank #10 (or stands in for it if you only want two records in `how_i_use_sase`).

#### 13. Gated Memory Writes & Git-Native Memory History (`gated_memory_writes_and_history`) · `memory` (`seed` or `later`)

- **Draft claim:** Agents should never silently rewrite their own standing instructions: SASE gates memory edits behind quote-verified human authorization or memory task beads, and tracks every note's lineage over git with agent and bead provenance.
- **Why #13:** `audited_artifact_reads` covers audited *reads*, and `memory_and_docs_are_the_same` mentions gated writes only in passing under `future`. Nothing in `memory` explains the write side that already works today (`/sase_memory_write`, quote-verified Plan Decisions that reject unrequested memory edits, and `sase memory history`'s git-backed time scrubber with bead/agent/commit jump targets). Strong candidate if `memory` wants a fourth card; otherwise fold into `memory.md`'s notes or park `later` for the dedicated Memory post.

#### 14. Noise Costs More When the Author Is an Agent (`noise_costs_more_for_agent_authors`) · `project` (`seed` or `later`)

- **Draft claim:** Automated code-review mentors failed me for a reason Anthropic later named: a human waves off a nit in seconds, whereas an agent dutifully fixes it and triggers another commit and another review cycle.
- **Why #14:** Directly grounded in your own finished reading annotation on `ref/blogs/solving_code_review_at_anthropic` (2026-10-23: *"This feels like the problem I was having with mentors"*). It is also a much sharper hook into SASE's **Patch / Stitch / Mentor** review layer (currently unmentioned in all 51 zettels despite Patch being noun #5 of `docs/concepts/index.md` and your annotation on `ref/blogs/redesigning_source_control`: *"Changesets are what 'patches' should be!"*) than a dry schema explainer. Park `later` if Patches/Mentors stay wholly in the follow-up ChangeSpec post (`sase_blog.md` line 172).

#### 15. Escalate to `@xlarge` Before Waking a Human (`escalate_models_before_humans`) · `gate` or `future` (`seed` or `later`)

- **Draft claim:** Human attention is scarcer than frontier tokens: cheap or stranded agents should automatically escalate to `@xlarge` before interrupting me with a question or half-baked plan — and background jobs should probably emit triageable beads rather than spawning surprise agents.
- **Why #15:** Captures two razor-sharp ideas straight from your last week of Bob tasks — `sase.md` (`^escalate-stranded-and-qs`, Nov 25 / Dec 1: *"Stranded agents and questions should always be escalated to `@xlarge` before a human! Agents <=large should also escalate before proposing plans!"*) and `sase_pre_blog.md` (`^jobs-create-beads`, Dec 2: *"Routine jobs should never launch agents, only create beads?!"*). Together they articulate a clean v2 design principle for protecting human attention. (If you want to keep `future` lean at 9 cards, place this in `gate` or split the jobs half into a note on `jobs_are_deterministic`.)

---

## Strengthen, Re-home, or Fix — Don't Mint New Zettels

To keep the album lean while upgrading its precision, apply these edits to existing records and companion files instead of creating new zettels:

| Target | Recommended edit | Why not a new zettel? |
| --- | --- | --- |
| `microsoft_ceo_thinks_model_agnostic_architecture_is_good` | **Re-home `section:` from `turn` → `the_agent_cli` (or `what`).** | The Satya Nadella quote is about model-agnostic architecture, not agent turns/clans. |
| `goals` (`future`) | **Update `## Notes` to reflect shipped reality:** `sase goal` already has a Rust-owned immutable-event + live-marker ledger (`decisions:goal-ledger`, `decisions:goals-host-binds`, `docs/reference/work-units/goals.md`) separating *beads* (agent work) from *goals* (person-owned outcomes only a human settles). Keep *binding*, *Legends grouping epics*, and *goal-driven evals* as future. | Prevents factual inaccuracy without splitting Goals across two sections. |
| `the_prompt_composer` (`macros`) | **Recover the lost Vim-mode joke** (still 0 hits across all 51 files) and note the Dec 2026 `g<` composer placeholder-fill panel (`458090dfcd`). | Belongs right inside this record's humor and polish story. |
| `layers_of_prompt_management` (`macros`) | **Rename `"prompt input widget"` → `"prompt composer"`** in `claim` and `## Notes`. | Matches HEAD rename (`1da3a8e154`). |
| `model_alias_pools` (`macros`) | **Add `decisions:size-alias-effort-ladder` to `## Notes`:** `@xlarge` down to `@xsmall` starts each model at `xhigh` on first appearance and descends one effort rung per reappearance, spanning multiple providers. | Tightest proof of how SASE makes alias pools principled rather than arbitrary YAML. |
| `sase_is_a_meta_harness` (`what`) | **Expand your `ref/papers/beyond_the_agent_harness` note** (Lei Hua, arXiv `2611.06946`, currently `[*]` Next in `sase_blog.md`): its crisp operational split between single-run **Agent Harness**, multi-run **Factory Harness**, and **Domain Layer** (plus three-field incident attribution) gives academic grounding to your meta-harness claim. | Already noted on this record yesterday; doesn't need a second meta-harness zettel. |
| `everything_is_a_plugin` (`plugins`) | **Add three concrete proof points to `## Notes`:** **13 entry-point groups**, GitHub `topic:sase--plugin` as a zero-infrastructure live plugin registry, and `decisions:plugin-commands` (plugins mounting top-level `sase <name>` commands). | One plugin zettel is the right budget for an introductory post. |
| `jobs_are_deterministic` (`automation`) | **Add `## Notes`:** `fs`-triggered ticks costing a few `stat()` calls instead of subprocesses, one service host per account (`436e18d9c4`), self-healing routines (`epic_liveness`, `agent_auto_restart`), and your Dec 2 open question (*"Routine jobs should never launch agents, only create beads?!"*). | Keeps `automation` tight unless you promote Rank #15. |
| `audited_artifact_reads` (`plan`) | **Add `## Notes`:** your future-loop vision from `sase_post_blog.md` (*"Artifact annotations should be auto-read when agents read the artifacts!"*) and `sase_art.md` (`^decisions`: decisions on every artifact type). | Natural payoff for why audited reads matter beyond compliance logging. |
| `sase_blog_drafts.md` & `sase_blog_contents.md` | **Reconcile hygiene before Wave 1:** `sase_blog_drafts.md` only tracks 28 of the current 51 zettels (23 recent additions have no wave task yet). `sase_blog_contents.md` still has pre-album headings and stale stats (`~17K commits, ~2.9M lines`); at HEAD (`a083c109c0`), `sase` alone has **17,340 commits** and **3,432,365 tracked lines of Python** across 14,252 `.py` files (before adding `sase-core` Rust) — re-derive both repos on publish day. | Prevents wave-drafting drift and stale launch-day numbers. |

---

## Explicitly Not Recommended (Anti-Bloat Guardrails)

- **Do not re-introduce `demos` or `fleet` sections:** You already deleted both from the album schema and moved `remote_machines` to `future` (consistent with your Dec 3 annotation on the prior report).
- **Do not revive cancelled annotations:** The closet diagram, standalone SWE timeline, hub-note quote, `reads`/`snips` sidecars, standalone finalizer-ideas card, and unformed `AI broccoli` note remain properly cut.
- **Do not add another `close` or `plugins` record:** Both sections are already crisp and complete at their current counts (2 and 1).
- **Do not treat `sase_blog_zettel` as a full reference manual:** If a candidate in Tier 2 or Tier 3 feels like a dedicated follow-up post (such as Patches/Mentors or Gated Memory History), either skip it or capture it with `status: later` so the Base's `🧭 By section` view stays focused on this post.

---

## Quick Summary Table (Ranked 1–15)

| Rank | Tier | Title (`stem`) | Section | Primary gap closed |
| ---: | --- | --- | --- | --- |
| 1 | Tier 1 | **Host Capacity Is the Real Bottleneck** (`host_capacity_is_the_bottleneck`) | `tools` | Fills lone empty section (`+ Compute` half) |
| 2 | Tier 1 | **Test Runs Should Be Data, Not Scrollback** (`test_runs_are_data_not_scrollback`) | `tools` | Fills lone empty section (`Tools` half: ToolRuns, escalation, triage, receipts) |
| 3 | Tier 1 | **Plans That Outlive the Chat: Tales, Epics, & Plan Decisions** (`plans_tales_epics_and_decisions`) | `plan` | Closes literal `plan` namesake gap in Artifacts |
| 4 | Tier 1 | **Monitor Turns & Staged Handoffs: Long Work Without a Live Model** (`monitors_and_staged_handoffs`) | `turn` | Non-LLM turns, prepared host completion, unified staged handoffs |
| 5 | Tier 1 | **Fighting Slop Mechanically: Usage Census & Sunset Feature Flags** (`fighting_slop_mechanically`) | `not_ready` | Upgrades `not_ready` from confession to mechanical cure |
| 6 | Tier 1 | **Adapters Normalize Harnesses** (`adapters_normalize_harnesses`) | `the_agent_cli` | Real cost & engineering of wrapping 7 divergent CLIs |
| 7 | Tier 2 | **Python Cockpit, Required Rust Core (`sase-core`)** (`python_cockpit_required_rust_core`) | `what` | Explains "Python and Rust" promised in intro draft |
| 8 | Tier 2 | **Workspace Isolation Is Not a Security Sandbox** (`isolation_is_not_a_sandbox`) | `not_ready` | Substantive trust/security-boundary honesty |
| 9 | Tier 2 | **Reviewed Sudo Without Passwordless Root (`/sase_sudo`)** (`reviewed_sudo_gates`) | `gate` | Concrete, systems-engineer-grade gate showstopper |
| 10 | Tier 2 | **The Away-From-Keyboard Loop** (`the_away_from_keyboard_loop`) | `how_i_use_sase` | Restores concrete daily workflow (podcast → PDF → Telegram) |
| 11 | Tier 2 | **Mechanism Follows Corpus** (`mechanism_follows_corpus`) | `memory` | Dated 3× deletion receipts + on-demand roster payoff |
| 12 | Tier 3 | **One Ordinary Task, End to End** (`one_ordinary_task_end_to_end`) | `how_i_use_sase` | Concrete timed walkthrough grounding abstract architecture |
| 13 | Tier 3 | **Gated Memory Writes & Git-Native Memory History** (`gated_memory_writes_and_history`) | `memory` | Completes read/write symmetry + git-backed lineage |
| 14 | Tier 3 | **Noise Costs More When the Author Is an Agent** (`noise_costs_more_for_agent_authors`) | `project` | Practitioner lesson from mentors/Patches (or park `later`) |
| 15 | Tier 3 | **Escalate to `@xlarge` Before Waking a Human** (`escalate_models_before_humans`) | `gate` / `future` | Captures Dec 1–3 attention-conservation & bead-only-jobs insights |
