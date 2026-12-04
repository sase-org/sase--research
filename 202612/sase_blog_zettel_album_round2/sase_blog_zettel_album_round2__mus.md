# SASE blog zettel album — round-2 additions (independent research)

> **Research query:** Which records should be added to the `~/bob/sase_blog_zettel.md`
> Obsidian album note, in preparation for the blog post that introduces SASE to the world?
> Help find / think of candidates, and end with a ranked list of recommended new records.
> Prior related research: `research/202611/sase_blog_zettel_album_additions/sase_blog_zettel_album_additions.md`
> (the 2026-11-25 five-swarm consolidation, read as the unsuffixed base file only).

**Date:** 2026-12-04 · **Researcher:** `mus` (independent swarm member) · **Method below in Scope.**

## Bottom line

The album has grown from the 29 records the November consolidation saw to **51 zettels,
all 🌱 seed** (`~/bob/sase_blog_zettel/` holds 51 note files plus a `tracks/` stub).
The November Tier-A capture wave largely landed: `plan_mode_is_a_gate`,
`a_gate_never_blocks_an_agent`, `agents_are_single_turn`, `subagents_are_not_enough`,
`sase_is_a_meta_harness`, `out_of_tokens`, `research_swarms`, `jobs_are_deterministic`,
`one_workspace_per_agent`, `everything_is_a_plugin`, `mayor_vs_cockpit` are all present.

What remains is concentrated, not scattered:

1. **`tools` (`🛠️ Tools + Compute`) is the only completely empty section** (0 of 51).
   The November #10 candidate — every command is a ToolRun record — was never captured,
   and the compute half (runner slots / admission / capacity) has no record at all.
2. Three sections have exactly one record each and each has an obvious second claim
   sitting in the docs: `automation` (only `jobs_are_deterministic`),
   `plugins` (only `everything_is_a_plugin`), `how_i_use_sase` (only `research_swarms`).
3. The honesty/positioning spine the draft contents page still needs —
   `sase_blog_contents.md` lines 10–15 (`prototype gone wild`, footnotes `[1]` name,
   `[2]` Omnigent, `[a]` links, `[b]` recount stats) — has no owning records:
   no `prototype_gone_wild`, no `naming_things`, no `motion_isnt_progress`.
4. The memory section (3 records) still lacks the dated corpus-before-mechanism story
   ("implemented memory every wrong way") that `sase_blog.md` line 137 keeps as an open
   note, and the macros section (4 records) still lacks prompt-history/Stash and the
   per-invocation bundle honesty claim.

My ranked list below ([Ranked recommendations](#ranked-recommendations)) proposes **14
new records**: 4 that fill `tools`/`automation` with the control-plane claims only SASE
can make, 4 honesty/positioning records the intro and conclusion need, and 6 that give
thin sections their second load-bearing claim. Every item passes the November capture
rule (already a one-sentence claim, this post will use it, no existing record owns it) —
with the two explicitly flagged exceptions where I recommend a `⏭️ Later` status or a
`## Notes` addition instead of a new record.

## What I checked (and what changed since November)

Album state (verified 2026-12-04 in this session):

- `~/bob/sase_blog_zettel.md` — album definition; `section` enum is now **16 values**
  (`intro`, `what`, `macros`, `the_agent_cli`, `memory`, `turn`, `gate`, `plan`,
  `project`, `tools`, `automation`, `plugins`, `how_i_use_sase`, `not_ready`,
  `future`, `close`), all `required: true`, `walk_by: section`.
  The old `fleet` and `demos` keys are gone; `remote_machines` now lives under `future`.
- Record counts by section (from the album `[!records]` block plus `ls
  ~/bob/sase_blog_zettel/`): intro 3, what 6, macros 4, the_agent_cli 3, memory 3,
  turn 6, gate 2, plan (Artifacts) 5, project (VCS) 3, **tools 0**, automation 1,
  plugins 1, how_i_use_sase 1, not_ready 2, future 9, close 2 = **51**.
- Spine `~/bob/sase_blog_contents.md` is still the October skeleton: sections 1.1-1.8
  plus Demos / NOT-ready / Future / Conclusion — nearly every subsection is still
  `TODO`. Line 10's lede sentence (17K commits, ~2.9M lines, prototype gone wild) has
  no owning record; footnotes `[1]` (pronunciation / Secure Access collision), `[2]`
  (Omnigent link), `[a]` (links), `[b]` (recount stats) are all still `TODO`.
- `~/bob/sase_blog.md` open notes that still have no record: "bad at naming things"
  (line 80), "different types of tokens" (line 100), Gates-Plans-Epics and
  forks/waits/queues and Routines-and-Jobs (lines 106-115), "memory every wrong way"
  (line 137), "legends not milestones" (line 140), three screenshots (lines 156-159:
  outage retry, `%wait`, questions/retries/tales), Vim-mode joke (line 119 — converted
  per `sase_blog_annotations.md` but no Vim record exists in the album).
- `~/bob/sase_blog_drafts.md` is a 35-task wave plan (waves 1-7) stopping at
  `memory_and_docs_are_the_same`; no `tools` wave exists because the section was empty
  when the plan was written.

Docs and code grounded against (SASE HEAD in this workspace):

- `docs/reference/automation/tools.md` — ToolRuns: catalog provenance (`tools:` in
  `sase/sase.yml` only), duration classes (`short`/`long`/`unbounded`), project
  identity, stage/demand recording, `sase tool run/show/runs`.
- `docs/reference/runner-slots.md` — admission: `QUEUED` vs `RUNNING`, `cap 5/8`,
  `%queue(weight=)`, `%queue(capacity=)`, `%queue(priority=)`, parked accent,
  `N ahead` ladder, no-ETA disclaimer.
- `docs/reference/automation/monitors.md` — monitor turn as named proc (`--mon`),
  staged-then-host-activated, workspace-claim retention, follow-up inherits tree,
  `stopped`/`lost` do nothing, finalizer-owned turns cannot hand off.
- `docs/reference/automation/scheduler.md` — orchestrator/routine/job split,
  `sase service` (host) vs `sase scheduler` (service proc), default routine table.
- `docs/reference/automation/sudo.md` — typed argv batch, SHA-256 snapshot,
  durable `sudo` gate, `sase sudo answer` in a real terminal, `SUDOED`/`DENIED`.
- `docs/reference/footprint.md` — local census (`$SASE_HOME/footprint/spool/`),
  records command ID + up to 16 option names + actor/source/outcome, never
  args/values/prompts/paths/names/hosts/pids; `mode off/local`, hourly fold.
- `docs/reference/prompt-history.md` — monthly shards, 5-word floor, Stash vs history
  vs Trash vs archive, human-only writes, swarm and `%r:N` rules.
- `docs/reference/memory/instruction-bundles.md` — per-invocation bundle + manifest,
  root vs native helper, explicit vs legacy delivery, `render/show/readout/verify`.
- `docs/reference/glossary.md` (73 entries, from `sase/memory/glossary/*.md`).
- Memory decisions roster (read 2026-12-04): `gates-never-block`,
  `handoffs-end-through-host-completion`, `single-turn-agents`,
  `helpers-return-roots-declare`, `record-before-admit`, `guarded-recipes`,
  `triage-annotates-does-not-change-exit-codes`, `corpus-before-mechanism`,
  `host-owned-completion`, `instructions-per-invocation`, `readable-agents-md`,
  `plugin-commands`, `global-install-is-human-only`.
- `git log --oneline -30` to 2026-12-03: capacity/model-identity work, reasoning-effort
  reporting, `agy` streaming/thinking tail, prompt-input placeholders, hijack
  soft-disabled recovery. The capacity/model-identity thread is the freshest unclaimed
  evidence.

## Ranked recommendations

Format: **Title** (`stem`) · `section` · claim + why + evidence. All `status: seed`
unless marked. Stems verified absent from `~/bob/sase_blog_zettel/` on 2026-12-04.

### 1. Every Command Is a Record (`every_command_is_a_record`) · `tools`

**Claim:** Agents run tests constantly, so test runs should be data, not scrollback:
every expensive command is a ToolRun with owner, fingerprints, and output, and triage
labels failures NEW/KNOWN/FLAKY/UNKNOWN without ever changing an exit code.
**Why #1:** The only empty section in a 51-record album, and the most SASE-distinctive
control-plane claim left unclaimed. It answers the trust question ("when an agent says
a check passed, show me what ran") and disambiguates SASE Tools from MCP.
**Evidence:** `docs/reference/automation/tools.md` (catalog provenance, duration
classes, project identity, `sase tool run/show/runs`); decisions
`record-before-admit`, `guarded-recipes`,
`triage-annotates-does-not-change-exit-codes` ("KNOWN needs an independent witness");
`src/sase/` tool-run writers; hook: agents inherit a red master and need to know which
failures are theirs.

### 2. Waiting Without a Live Model (`waiting_without_a_live_model`) · `automation`

**Claim:** Waiting is not an agent sitting in a loop: a monitor is a named proc that
outlives the turn that launched it, keeps the workspace claim, and wakes exactly one
follow-up when the command settles — so nothing burns tokens while it waits.
**Why:** Gives `automation` its second record and pairs with #1 and with
`agents_are_single_turn`: single-turn explains the rule, monitors explain the escape
hatch. Concrete and demoable (`%wait`, long tests, outage retries).
**Evidence:** `docs/reference/automation/monitors.md` (staged-then-host-activated,
claim retention, follow-up inherits tree, `stopped`/`lost` do nothing);
`sase_blog.md` lines 157-158 (`~/tmp/screenshots/20260616_115015.png` for `%wait`,
`20260616_140429.png` for the <30m outage); decisions `single-turn-agents`,
`handoffs-end-through-host-completion`, `helpers-return-roots-declare`.

### 3. Runner Slots Are Admission (`runner_slots_are_admission`) · `tools`

**Claim:** Parallel agents are admitted, not just spawned: each launch claims capacity
against a machine budget, waits QUEUED with explicit priority/weight/capacity, and the
TUI shows the queue ladder — including the parked entries and the no-ETA disclaimer.
**Why:** The compute half of "Tools + Compute" and the freshest HEAD evidence
(Dec 2026 capacity + per-row model/role work) with no owning record. Makes the
`cap 5/8` header and the `QUEUE` ladder legible to first-time readers.
**Evidence:** `docs/reference/runner-slots.md` (budgets, `%queue(weight=|capacity=|
priority=)`, parked accent, `N ahead`, no-ETA); Dec 2026 commits (`capacity: flow
model identity`, `capacity inspector Model/Role layout`, `agent load … recorded
model`); `agent_cli_installs_and_updates` covers installs, not admission.

### 4. Reviewed Sudo Without Passwordless Root (`reviewed_sudo_without_password`) · `gate`

**Claim:** My agents have to ask permission to reinstall themselves: an agent batches
exact argv, SASE snapshots every executable, a durable gate waits up to a day, and I
answer through the real sudo prompt in a real terminal — approved runs launch one
successor with the ledger, denied runs launch nothing.
**Why:** The showstopper for systems engineers and the funniest permission inversion
in the project. Third `gate` record alongside the two primitives; keeps the
`global-install-is-human-only` punchline out of a footnote.
**Evidence:** `docs/reference/automation/sudo.md` (four steps, contract table,
`SUDOED`/`DENIED`, remote flow); generated `/sase_sudo` skill; decision
`global-install-is-human-only`; `sase_sudo_runner` in the Rust core.

### 5. A Prototype Gone Wild (`prototype_gone_wild`) · `not_ready`

**Claim:** SASE is a prototype gone wild with about one user: alpha, POSIX-only, a
moving vocabulary, half-broken remote machines, no security audit, stale demos, and the
Agents tab still the buggiest part of the TUI — and that is why this post is an
introduction, not a launch.
**Why:** The lede's own sentence (`sase_blog_contents.md` line 10) with no owning
record; `sase_blog.md` lines 75-76, 106 ("limitations list" ×3, "Agents tab is
buggiest") are the receipts. `ai_slop` and `sase_is_too_complex` diagnose code costs,
not adoption honesty; fold in the positive-fit sentence (developers who already run
coding-agent CLIs and want supervision) so it reads as scoping, not apology.
**Evidence:** contents line 10; `sase_blog.md` lines 75, 106; `delete_stuff`,
`remote_machines` ("Fix remote machines!" still open), demos staleness
(`demos/out/last_generated_date.txt` = 2026-09-15 per November verification).

### 6. Motion Isn't Progress (`motion_isnt_progress`) · `intro` or `close` (pick one at capture)

**Claim:** SASE's commit and line counts are a lot of motion, and motion isn't
progress: the numbers earn the "wild prototype" lede its credibility only if they are
re-derived on publish day and labeled for what they exclude.
**Why:** Footnote `[b]` ("update commit/line counts") is still TODO and the spine's
"~2.9M lines of Python and Rust" is already stale (November measured ~3.39M Python
lines in sase alone; Rust lives in `sase-core`). Without this record the lede invites
the exact HN thread it fears.
**Evidence:** `sase_blog_contents.md` lines 10, 15; November HEAD measurements
(17,235 commits); `sase-core-revision.txt` pin + linked `sase-core` repo for the Rust
half; Latent Space attribution (Akshay Nathan, 2026-07-28) to confirm before crediting.

### 7. Naming Things (`naming_things`) · `what` (or `not_ready` if the tone needs it)

**Claim:** I'm bad at naming things, and I worry that points to a deeper problem with
the design — so here is the ledger: gai to sase, xprompts to macros, ChangeSpec to
Patches, AXE to scheduler, Lumberjacks to routines, Chops to jobs, gate shell to gate
turn, prompt input widget to prompt composer — plus how to say "sassy" and which Secure
Access Something I am not.
**Why:** Footnote `[1]` is still TODO; `sase_blog.md` line 80 is the verbatim claim;
the rename trail is the most charming honesty device in the whole album and it
currently lives nowhere. Carry the Hassan et al. attribution here (name comes from the
SASE paper; note one concept adopted and one built differently) so the intro's
intellectual honesty has a home.
**Evidence:** `sase_blog.md` line 80; contents footnote `[1]`; scheduler migration
notes (`docs/reference/upgrading/automation.md` — routine/job renames);
`docs/reference/automation/scheduler.md` (AXE = scheduler aliases); glossary slugs as
the after-picture.

### 8. Mechanism Follows Corpus (`mechanism_follows_corpus`) · `memory`

**Claim:** I built memory retrieval three times before anything needed it and deleted
all three; now SASE ships no retrieval mechanism until a real corpus demands one —
memory webs, core vs reference notes, and per-invocation bundles are what survived.
**Why:** The dated joke behind "I've implemented memory every wrong way" (`sase_blog.md`
line 137) with no owning record; `memory`, `glossary_and_decisions_memory_webs`, and
`skills_should_be_procedural_memories` cover what memory *is*, not what was *deleted*
to get there. Strongest "learning in public" record after #5.
**Evidence:** `sase_blog.md` line 137; decision `corpus-before-mechanism`;
`docs/reference/memory/` (current `history`/`instruction-bundles`/`memory` only —
retrieval is conspicuously absent); dated removals (keyword memory 2026-04-12→05-31,
episode recall 2026-05-23→06-15, `keywords:` metadata 2026-07-13 per November).

### 9. Prompts Are Data: History and Stash (`prompt_history_and_stash`) · `macros`

**Claim:** Prompts are managed like code and remembered like shell history: submitted
prompts land in monthly shards with replay, search, and prune, while unsent drafts live
in a Stash with Trash and an archive — and machine-generated reuses never pollute
either, because only human submissions write history.
**Why:** Fills the hole `layers_of_prompt_management` itself names ("the prompt stash
is one level above the prompt input widget") and the `sase_blog.md` line 101-104
stashed-prompt screenshots with no owning record. Pairs with #10: history is the
*corpus*, bundles are the *delivery*.
**Evidence:** `docs/reference/prompt-history.md` (shards, 5-word floor, Stash/Trash/
archive, `typed`> `generated`, swarm/`%r:N` rules, `sase prompt` group);
`docs/reference/tui/prompt-stacks.md`, `prompt-modes.md`;
`layers_of_prompt_management` ## Notes (stash level); `sase_blog.md` lines 101-104.

### 10. Rendered Every Turn, Verified Against Reality (`bundles_rendered_verified`) · `memory` (or `macros`)

**Claim:** Every agent gets a freshly rendered instruction bundle with a manifest of
digests — and SASE can show you what the provider actually loaded, because rendering a
bundle never proved it was read.
**Why:** The per-invocation-bundles architecture is the memory story's punchline and
its honesty clause in one sentence; no record owns the "rendering is not loading" gap,
and the provider table (explicit Claude/Codex/Grok/Muse vs legacy agy/Qwen/OpenCode)
is the concrete model-agnosticism evidence the `what` section keeps asserting without
showing.
**Evidence:** `docs/reference/memory/instruction-bundles.md` (bundle+manifest,
`SASE_INSTRUCTIONS_FILE`, root vs helper, explicit vs legacy, `render/show/readout/
verify`); decisions `instructions-per-invocation`, `readable-agents-md`;
`docs/reference/providers/agent-clis.md` (verifying delivery).

### 11. One Ordinary Task, End to End (`one_ordinary_task`) · `how_i_use_sase`

**Claim:** No speedup numbers: follow one modest real task from request through gate,
diff, validation, and my disposition — with human minutes and elapsed time recorded and
missing measurements labeled — because concurrent-agent timing is unreliable and SASE
has never been measured.
**Why:** Gives the thinnest section (1 record) its second claim and sets the post's
evidence standard before anyone asks for evals. The METR grounding (July 2025: 19%
slowdown; Feb 2026: concurrent timing unreliable) is the reason to do a transparent
case study *instead of* a causal number.
**Evidence:** `sase_blog.md` lines 154, 157-159 (screenshots as the raw material);
November cdx rationale (no productivity numbers without a labeled case study);
`evals` record (concedes no agent evals) as the pointer, not the container.

### 12. Spending Different Kinds of Tokens (`spending_different_kinds_of_tokens`) · `how_i_use_sase` or `the_agent_cli`

**Claim:** Tokens are not one thing: there are model tokens, wall-clock tokens (queue
and wait time), human-attention tokens (gates, reviews, interrupts), and money tokens
(usage limits, API costs) — and the meta-harness should price and budget each kind,
not just count the first.
**Why:** `sase_blog.md` line 100 ("different types of tokens") is still open;
`usage_limits_and_api_costs` covers display and `model_alias_pools` covers pools, but
nothing owns the spending taxonomy or the size-alias effort ladder (`@xlarge` =
first appearance at xhigh, one rung lower per reappearance). Decide placement at
capture; merge, don't duplicate.
**Evidence:** `sase_blog.md` line 100; `model_alias_pools` + `usage_limits_and_api_costs`
claims (the two halves); `docs/reference/runner-slots.md` (wait as a priced resource);
Dec 2026 capacity/model-identity commits (who spent what, where shown).

### 13. Fighting Slop Mechanically (`fighting_slop_mechanically`) · `not_ready` — `status: later` unless drafting needs it

**Claim:** Slop has a cure, not just a confession: sunset flag beads with triage gates,
`toobig`/`symvision` splits, and a local usage census that shows which surfaces I
actually use — `ai_slop` names the disease, this names the treatment.
**Why:** Strongest unclaimed November Tier-B find; upgrades `ai_slop` from confession
to cure without bloating it. `later` because it is the deepest cut for an intro post —
capture the seed so the sentence exists, let the wave review decide.
**Evidence:** `docs/reference/footprint.md` (census); `toobig_split` routine,
`symvision` lint; flag-bead triage gates (`docs/reference/automation/`); `ai_slop`
(four slop categories, `sase_back_policy` example) as the linked diagnosis.

### 14. Plans That Outlive the Chat (`plans_that_outlive_the_chat`) · `plan`

**Claim:** Plans are the Artifacts section's literal namesake that no record defines:
schema-validated tales and epics with typed `decisions:` frontmatter and
quote-verified provenance for memory edits — the paper trail that lets a goal outlive
its epic and an epic outlive its chat.
**Why:** Sixth `plan` record and the only one that says what a plan *is* as data;
bridges `bead_lifecycle`, `beads_and_birds`, and the `goals`/`legends` future
(`sase_blog.md` lines 136, 140: goals smaller than questions and larger than months;
legends group epics). Keep it one seed; depth belongs to the later Beads/SDD post.
**Evidence:** `sase_blog.md` line 125 (plan frontmatter "why" annotation);
`artifact_links`, `audited_artifact_reads`, `bead_lifecycle` (siblings, not
duplicates); `sase_blog_contents.md` §1.6 (`TODO: Include artifacts!`).

## Explicitly not new records (notes or later instead)

- **Demos-as-proof:** the `demos` key is deleted from the schema and the tapes are
  stale (2026-09-15, pre-rename names). Do not mint a record; add the
  regenerate-before-ready warning to `## Notes` of whichever `what` record the clips
  embed inside (November assembly advice stands).
- **Vim-mode joke:** still missing from the album (grep finds nothing). One line in
  `the_prompt_composer` ## Notes or the `close` record — not its own zettel, per the
  November consensus I independently agree with.
- **Agent hijack UX** (`freeze at a safe boundary, keep the workspace, continue on a
  stronger model`): great story, but "Fix agent hijacking!" is still a top open task
  and `delete_stuff` already frames hijacking as a deletion candidate. Note inside
  `one_workspace_per_agent`, not a brag record.
- **Forks-not-chats / inline-then-escalate / vibe-evals / mentors-too-noisy /
  decision-records-as-memory:** all real, all better as dated `## Notes` on
  `agent_control_flow`, `auto_retry_agent_failure`, `evals`, `sase_is_too_complex`,
  and `glossary_and_decisions_memory_webs` respectively — the album's one-claim rule
  does not need five more `turn`/`memory` siblings for an intro post.
- **Telegram-as-pocket-cockpit / Rust-core-boundary / mobile-and-web / live-fleet-vs-
  publish-only:** all have in-tree later-post drafts; park `later` with the key intact
  rather than minting intro seeds.

## Hygiene to fix alongside capture

1. The `tools` section has no wave in `sase_blog_drafts.md`: add a tools wave (or fold
   #1 + #3 into the nearest wave review) when the first tools seed lands, or the
   section will stay empty by process default.
2. Spine vs album vocabulary is still drifted: `sase_blog_contents.md` predates the
   16-value schema (no Tools/Fleet/Plugins/How-I-use headings) and carries the stale
   "~2.9M lines" and 7-CLI/5-CLI mismatch. Reconcile in the same sitting that captures
   #5-#7, and add each `-> [[sase_blog_zettel/<stem>|Title]]` line under its spine
   heading at capture time.
3. Section history still matters: `fleet`/`demos` keys were deliberately deleted and
   `remote_machines` moved to `future` — do not "restore" them by minting intro seeds;
   use `status: later` + the Base `By section` filter (which hides `later`/`cut`) as
   the knob, per the November governance I re-verified.
4. Stats discipline: re-derive commits + Python lines + Rust lines on publish day
   (include/exclude `sase-core` explicitly); confirm the Latent Space attribution
   before crediting; label the METR citations with their dates so they read as
   methodology, not modesty.

## Scope and sources

**Question:** Which records should be added to `~/bob/sase_blog_zettel.md` before
drafting the blog post that introduces SASE to the world?

**Inputs used:** `~/bob/sase_blog_zettel.md` (16-value schema + 51-record index);
`ls ~/bob/sase_blog_zettel/` (51 files + `tracks/`); `~/bob/sase_blog.md` (open notes
and screenshots); `~/bob/sase_blog_contents.md` (October spine);
`~/bob/sase_blog_drafts.md` (35-task wave plan); `~/bob/sase_blog_annotations.md`
(what was converted vs cancelled); November base consolidation
(`research/202611/.../sase_blog_zettel_album_additions.md` — unsuffixed base only);
SASE HEAD docs (`automation/tools`, `runner-slots`, `automation/monitors`,
`automation/scheduler`, `automation/sudo`, `footprint`, `prompt-history`,
`memory/instruction-bundles`, `glossary`, providers) plus the decisions roster
(`sase memory read roster:decisions`); `git log --oneline -30` to 2026-12-03.

**Not consulted:** any `__cdx` / `__cld` / `__grk` / `__gem` report from this
December swarm (neither filenames' contents nor chat/transcript summaries); only
filenames were listed to avoid overwriting my own `__mus` output.

**Verification:** stems checked absent via `ls`; section counts derived from the
album's own `[!records]` block cross-checked with directory listing; doc claims
quoted from the cited pages' headings and command tables, not from memory; no record
contents were invented — claims are drafting prompts in Bryan's register to be
rewritten in his voice.
