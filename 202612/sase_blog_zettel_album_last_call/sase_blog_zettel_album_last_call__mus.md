# SASE Blog Zettel album, round 3: what is still missing at 65 records

> **Research query:** Help find / think of records that should be added to the
> `~/bob/sase_blog_zettel.md` Obsidian album note, in preparation for writing the
> blog post that introduces SASE to the world. Prior related research:
> `research:202611/sase_blog_zettel_album_additions/...` and
> `research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2.md`.
> End with a ranked list of recommended new records to consider adding.

## Bottom line

The album has grown from 51 records (round 2) to **65 records, all 🌱 Seed**, and the
spine (`sase_blog_contents.md`) has caught up: it now carries the Tools + Compute,
Services, Plugins, How-I-use-SASE, and AI-Slop headings the round-2 report asked for.
Every required `section` value is now populated. The gap is no longer coverage — it is
**load-bearing claims with no record to own them**, plus one recovered approved capture
that is still missing.

I verified the album state directly: 65 `*.md` records under `~/bob/sase_blog_zettel/`
(plus a `tracks/` directory), section counts of intro 3 · what 6 · macros 6 ·
the_agent_cli 4 · memory 3 · turn 8 · gate 2 · plan 6 · project 4 · tools 2 ·
automation 3 · how_i_use_sase 2 · not_ready 3 · future 9 · close 4. Thinnest sections:
`tools` (2), `gate` (2), `how_i_use_sase` (2), `memory` (3), `not_ready` (3),
`automation` (3).

**Recommendation:** capture ranked records **1–6** below (one is a recovery of an
already-approved capture), decide **7–9** at capture time, default **10** to `⏭️ Later`.
Everything in [Notes instead of records](#notes-instead-of-records) is a rewrite or an
append to an existing record. The bottleneck remains words in `## Draft`, not storage —
and the drafts plan still tracks only the original wave records, so wire any new capture
into a later wave, not Wave 1.

## Ranked recommended new records

Format: **Title** (`stem`) · section · status. Claims are drafting prompts in Bryan's
register, to be rewritten in his voice.

### Capture now

1. **A Prototype Gone Wild** (`prototype_gone_wild`) · `not_ready` · seed.
   *SASE is a prototype gone wild with about one user, so expect sharp edges.*
   **Recovered approved capture** — highlighted with its full claim in the November
   annotation pass, never created, and the lede already publishes the sentence
   ("at ~19K commits, ~4.2 million lines of Python and Rust code, and ~1 user, sase is
   also an excellent example of a prototype gone wild"). Still absent from the album:
   `not_ready` holds only `ai_slop`, `fighting_slop`, `sase_is_too_complex` — diagnosis
   and cure, but not the adoption honesty itself. Fold in: the isolation boundary
   (a workspace per agent isolates working trees, not security domains), the fit
   sentence (developers who already run coding-agent CLIs and want an opinionated way
   to supervise them), and fresh honesty bullets (no security audit yet, Agents tab
   still the buggiest part of the TUI, POSIX only, seven inherited CLI vendors).
   Draft alongside or after the pre-blog security audit; if the audit hasn't happened
   by then, say so in the record.

2. **Waiting Without a Live Model** (`waiting_without_a_live_model`) · `automation` ·
   seed. *Waiting is not an agent in a loop: a monitor is a named proc that outlives
   the turn that launched it, keeps the workspace claim, and wakes exactly one
   follow-up when the command settles — nothing burns tokens while it waits.*
   The only lifecycle primitive with no record. `agents_are_single_turn` states the
   invariant, `the_wait_directive` covers `%wait` dependency parking, and neither
   defines monitors. Evidence: `docs/reference/automation/monitors.md` (starter turn /
   monitor turn / supervisor / follow-up; staged `sase monitor start` + host
   activation; `stopped`/`lost` do nothing), `monitor-operations.md` (prepared host
   completion), the lean waiter + `wait_checks` heartbeat work, and the `%queue`
   admission-queue rendering across CLI, monitors, and TUI. Best detail: a green
   test's prepared completion can let the **host commit with no follow-up LLM turn at
   all** — the payoff line for the whole single-turn architecture. One record max for
   the monitors/staged-handoffs cluster.

3. **Guardrails, Not Permission Prompts** (`guardrails_not_permission_prompts`) ·
   `gate` · seed. *My agents run with permission prompts off, so SASE puts the human
   back in at the few choke points that matter — root, reinstalling SASE itself,
   trusting a repo's config commands — and each one is a gate.*
   `research_swarms` lists `--dangerously-skip-permissions` as step 1, so the post
   raises the safety question; nothing answers it, and it is the first question every
   HN thread asks. Evidence: `docs/reference/automation/sudo.md` (typed argv batches,
   SHA-256 snapshots of every executable, PAM in a real terminal, `SUDOED`/`DENIED`
   ledger, successor prompt on approval, no follow-up on denial),
   `global-install-is-human-only` (`just install` refuses inside agents; reinstalls go
   through `/sase_gate`), and the digest-pinned `sase config trust` CLI. State plainly
   that these are judgment choke points, not a sandbox — that caveat lives in #1.
   Most HN-sensitive record; draft with or after the security audit.

4. **Plans That Outlive the Chat** (`plans_outlive_the_chat`) · `plan` · seed. *A SASE
   plan is a schema-validated tale (one agent) or epic (a graph of phased agents) that
   outlives the chat that wrote it, carrying typed reviewer decisions to every
   implementing agent.* The Artifacts section's namesake gap: six records about links,
   reads, beads, storage — none about plans themselves. `plans_that_scale` owns a
   different, comparative claim ("scale better than Claude Code plan mode," with a
   typo in "effect the plan") and never defines what a plan *is*. Evidence:
   `docs/reference/work-units/plan-format.md` (`tier: tale|epic`), gate kinds `plan` /
   `epic_plan` with `decisions:` frontmatter locked at gate time, the Hassan
   annotation ("Tale/epic plan frontmatter is missing 'why'?"), ~1,100+ plans
   recorded. Put "gates grow into plans then epics" here or restore it to
   `plan_mode_is_a_gate` — not both. Mark tales/epics/**legends**/**myths** explicitly
   future (`recursive_sase_improvement` already claims the first myth).

5. **Supervise Goals, Not Agents** (`supervise_goals_not_agents`) · `how_i_use_sase`
   · seed. *With dozens of agents running, I don't check on agents — I check on
   goals: which decision needs me next.* Bryan's own Gas Town annotation ("This feels
   wrong! You need to check on goals, not individual agents!"), and the operator
   practice the TUI actually implements. Evidence: the `goal-ledger` decision
   (Rust-owned goal domain, immutable events + live markers — shipped) vs.
   `goals-host-binds` (binding/claims/attention UX — still future; section the claim
   by how true it is today), the `NEEDS ATTENTION` callout + failure cause chips +
   failure-aware session rollups on Agents rows, and the stranded-agent coalescing
   work. Distinct from `goals` (generic future-work statement) and `research_swarms`
   (the decision workflow): this is the daily operating posture. The `how_i_use_sase`
   section has only 2 records; this earns the third.

6. **Prompts Are Data Too** (`prompts_are_data`) · `macros` · seed. *Every prompt I
   submit is recorded, replayable, and recoverable: submitted prompts land in monthly
   history shards, unsent drafts live in Stash (discards go to Trash, permanent
   departures are archived), and `g<` fills placeholders back into the composer.*
   No record owns it: `the_prompt_composer` is about polishing the widget ("Maybe too
   much time?"), `layers_of_prompt_management` is the abstraction ladder. Evidence:
   `docs/reference/prompt-history.md` (monthly `~/.sase/prompt_history/YYMM.json`
   shards; machine-originated launches write no history and don't bump `last_used`;
   Stash vs. Trash vs. `prompt_stash_archive.jsonl`; one submission records one row
   even for swarms), the December `g<` placeholder-fill panel work, and the stash
   screenshots (`img/20260802_1449*.png`) still waiting for a home. The least
   glamorous record in this list and one of the most differentiating: no agent CLI
   treats the prompt itself as versioned user data.

### Decide at capture time

7. **Instruction Bundles Are Rendered Per Invocation**
   (`instruction_bundles_rendered`) · `memory` · seed. *No agent runs on a static
   AGENTS.md: each invocation gets a freshly rendered bundle (project + home + SASE
   instructions) with a manifest of sections and digests, delivered by the provider
   adapter — and `sase instructions verify` checks what the provider actually
   loaded.* No record owns the mechanism behind the memory story: `memory` says
   AGENTS.md files are not enough; `glossary_and_decisions_memory_webs` says what
   agents fetch; neither says how instructions reach the model. Evidence:
   `docs/reference/memory/instruction-bundles.md` (`SASE_INSTRUCTIONS_FILE`,
   `instructions/` bundle + manifest recording, native-delivery fallback),
   `instructions-per-invocation` and `readable-agents-md` decisions (per-invocation
   bundles through adapters; committed AGENTS.md stays a readable projection; agy /
   Qwen / OpenCode on legacy delivery), and the December on-demand roster work
   (`roster_loading: on_demand`, `sase memory read roster:<web>`). Capture if the
   Memory wave feels thin at three records; otherwise fold the manifest/verify
   sentence into `glossary_and_decisions_memory_webs` notes.

8. **Every Commit Names Its Agent** (`every_commit_names_its_agent`) · `project` ·
   seed. *Since November, essentially every SASE commit was landed by a SASE agent,
   and every one names the session and model that wrote it.* The most citable proof
   stat in the post. My fresh count at HEAD: **673 of 673** commits since 2026-11-01
   carry `SASE_AGENT=`, with a `SASE_MODEL=` trailer naming the model
   (e.g. `muse/muse-spark-1.3-contributor`) and an agent-archive link. It ties
   together `host_owned_completion`, `agent_archive`, `multi_provider_swarms`, and
   the Nadella record — and the provider split defuses the "just a Claude Code
   wrapper" reading. `commit_tags` owns the schema but carries no numbers; either
   mint this (and re-derive on publish day — say "landed," not "designed") or paste
   the stat as dated notes on `commit_tags`. Prefer the note if the capture budget
   binds; prefer the record if the post needs a proof anchor in VCS.

9. **One Ordinary Change, End to End** (`one_ordinary_task`) · `how_i_use_sase` ·
   seed **only if a real task gets timed**. *The clearest way to explain SASE is to
   follow one modest real change from request to a result I inspected and accepted —
   human minutes and elapsed time recorded, missing measurements labeled.* The
   alternative to any speedup claim: METR's 2025 study measured a 19% slowdown and
   its 2026 follow-up says concurrent-agent timing is unreliable, so a transparent
   case study beats a causal number. Include the inconvenient step. If Bryan won't
   pick and time a real task, leave this uncaptured rather than staging one.

### Default to Later

10. **Mechanism Follows Corpus** (`mechanism_follows_corpus`) · `memory` · `later`.
    *I built memory retrieval three times before anything needed it and deleted all
    three; SASE ships no retrieval mechanism until a real corpus demands one.* The
    strongest learning-in-public record after #1, with dated receipts verified in the
    decision record (`corpus-before-mechanism`: keyword memory built 04-12 → removed
    05-31; episode recall built 05-23 → removed 06-15, deleting a CLI family, a wire
    layer, a modal, a doctor check, and a docs page; `keywords:` metadata removed
    07-13). Honest flag: Bryan read this proposal in November and didn't mark it, so
    default to `later` — and if it stays unminted, paste the dated deletion ledger as
    notes on `memory`.

## Notes instead of records

Consensus appends to existing records, in the same sitting as capture:

- **`types_of_tokens`:** the claim is still a stub ("research, build, fix, refactor").
  Rewrite to the operator's spending practice: frontier tokens on plans, cheaper ones
  on code, cheapest on cleanup routines — size aliases pick the pool, the effort
  ladder (`size-alias-effort-ladder`: xhigh on first appearance, one rung lower per
  reappearance, multi-provider pools) drops a rung per reappearance, and usage
  windows decide who gets which job. Real anecdote: "stashed research prompt on
  apollo (7m until Gemini 5h window resets)" (Dec 1).
- **`commit_tags`:** if #8 isn't minted, paste the 673/673 stat + trailer shape as
  dated notes; re-derive on publish day.
- **`the_machine_is_the_bottleneck`:** add the December capacity-inspector notes
  (Model/Role columns, recorded-model flow into cap-chip tooltips, `QUEUE` ladder
  with parked accent, priority/FIFO + deference window) — runner-slot depth belongs
  to a later post.
- **`remote_machines`:** add the December dispatch notes (remote attention
  verification, direct remote toasts through inbox projection, fleet attention
  context over the mobile gateway) without changing the "and it half works" honesty.
- **`multi_provider_swarms`:** replace the "even labs don't have this" speculation
  with the observable claim about Bryan's workflow; provider diversity is a hypothesis
  about useful disagreement, not a guarantee. The commit-trailer split is this
  record's evidence.
- **`microsoft_ceo_thinks_model_agnostic_architecture_is_good`:** re-section to
  `the_agent_cli` (or `what`) and rewrite the claim from an instruction into a
  sentence before it drafts.
- **`goals`:** update for shipped reality — the Rust goal ledger exists; binding /
  claims / legends stay future.
- **`evals`:** add the measurement question (does SASE reduce human effort per
  accepted outcome?) and the vibe-evals screenshot; keep elapsed time separate from
  active human minutes.
- **`the_prompt_composer`:** recover the still-lost Vim-mode joke (zero hits across
  all 65 files; conversion task closed 2026-11-21) and the December `g<`
  placeholder-fill panel.
- **`layers_of_prompt_management`:** claim still says "prompt input widget" —
  renamed to prompt composer 2026-11-25; add the three stash screenshots.
- **`model_alias_pools`:** add the size-alias effort ladder unless #6/`types_of_tokens`
  absorbs it.
- **`ai_slop`:** paste the four slop categories (backward compatibility, unused
  features, duplicated logic, prompt debt); keep "a failure I had" separate from
  "all agent code is slop."
- **`memory`:** add the dated deletion ledger (if #10 isn't minted) and
  `corpus-before-mechanism` as the lesson; add the guarded-recipes ~90% plateau as
  evidence that instructions alone cap out.
- **`out_of_tokens`:** the legacy sign-off "No weasels; just work" and a Getting
  Started link (never an install walkthrough).
- **`sase_is_a_meta_harness`:** skim Hua's *Beyond the Agent Harness* and the
  Omnigent post before drafting; full provider list is seven
  (agy/claude/codex/grok/muse/opencode/qwen).
- **`memory_and_docs_are_the_same`:** the docs-replace-instruction-files clause cites
  Gao & Chen (arXiv:2608.20195), queued with zero highlights — do not ship that clause
  until the paper is actually read.

## Hygiene to fix alongside capture

1. **Wire the drafts plan:** the 65 seeds still ride the original ~28-record wave
   plan; the post-Nov-23 captures and any new captures need draft-or-cut tasks on
   later waves, and there is still no tools wave.
2. **Stats discipline:** re-derive commit counts, line counts (sase + sase-core
   separately), trailer splits, and bead counts on publish day. My session counts:
   673/673 `SASE_AGENT=` since 2026-11-01; spine footnote (Dec 4) reads 17,345 sase +
   1,798 sase-core commits, ~3.44M tracked Python + ~717K Rust lines. Confirm the
   Latent Space attribution (Akshay Nathan, 2026-07-28) before crediting; label METR
   citations with their dates.
3. **`swes_build_the_software_factory`** is sectioned `intro`, but the task that
   created it says the idea belongs in the **conclusion** — re-section or note the
   callback.
4. **Regenerate the annotation snapshot** after capturing, so the next annotation
   pass sees the new records.
5. **Demo staleness:** tapes last generated 2026-09-15 with pre-rename names;
   regenerating is a ✅ Ready gate for any record that cites a GIF.
6. **Publish-day honesty check:** if the pre-blog security audit hasn't happened,
   records #1 and #3 must say so.

## About this report

**Date:** 2026-12-04. **Method:** independent section-by-section audit of the live
album (65 records read via index + claim spot-checks), the spine
(`sase_blog_contents.md`), the vault notes (`sase_blog.md` Notes/Screenshots), sase
HEAD docs (`docs/reference/automation/monitors.md`, `monitor-operations.md`,
`sudo.md`, `prompt-history.md`, `memory/instruction-bundles.md`,
`macros/directive-composition.md`), and the decision roster
(`single-turn-agents`, `handoffs-end-through-host-completion`, `goal-ledger`,
`size-alias-effort-ladder`, `corpus-before-mechanism`, `global-install-is-human-only`,
`guarded-recipes`, `record-before-admit`, `triage-annotates-does-not-change-exit-codes`).
Commit provenance re-measured in-session (673/673 since Nov 1). No peer report from
this swarm was opened, read, or consulted; prior-swarm consolidations (November
additions, round 2) were used only as shared input material and checked against the
live album rather than trusted.
