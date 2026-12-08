# Anchor, fold, or cut: a critique of the 18 annotated records in the SASE blog zettel, and a proposed epic

> **Research query:** Help finish the `^anchor-fold-cut` task in `~/bob/sase_blog_v1_draft.md`,
> which is to mark every record in the `sase_blog_zettel` album as anchor, fold, or cut.
> The task's notes say:
> - Annotations in `ref/notes/sase_blog_zettel_261208` with no comment mean Bryan
>   agrees with the agent's recommendation.
> - Annotations with a comment must be thought through and Bryan's plan critiqued.
> - Every disagreement must appear as a decision in the final epic plan.
> - The epic should have one xlarge phase for all the easy records, plus one xlarge
>   phase per commented record (related records may share a phase).
>
> **Researcher:** cld · **Date:** 2026-12-08 · **Inputs read:**
> - The snapshot `ref/notes/sase_blog_zettel_261208` with all 73 highlights and its
>   source markdown.
> - The live album `~/bob/sase_blog_zettel.md` and all 74 record files.
> - The earlier triage critique `ref/chat/sase_blog_zettel_anchor_fold_triage` and its
>   source.
> - The `^replace-remote-machines` task in `~/bob/sase.md`.
> - The transcript of the Satya Nadella podcast.
> - The SASE `decisions` roster.
> - The `bob records` and `bob albums update` contracts in the bob-cli docs.
> - Fact checks against the SASE code, docs, beads, and usage data on apollo.

## Bottom line

1. **"There is not going to be another blog post" changes more than the records you
   commented on.**
   - The Dec 7 recommendations parked seven records as ⏭️ Later "for the
     already-promised post series." Those are the prompt composer, artifact links, bead
     lifecycle, repos vs directories, the plugin record, mentors, and decks.
   - You commented on all seven and moved each one into this post.
   - The task's title already says *anchor, fold, or cut*. The plan should say outright
     that **no record ends this pass as Later**.
   - The July launch post promised a plugin-architecture post. With no second post,
     **Everything is a Plugin has to become an anchor** to keep that promise.
2. **I agree with most of your calls.** I disagree in substance with four:
   - **No generic "Future Work" anchor.** Promote **Bob Task Events** to anchor in the
     Conclusion, and fold Goals, Files Not Tracked by a VCS, and Bead Lifecycle into it.
     A "Future Work" record has no claim of its own. That is the same "table-of-contents
     glue" reason *SASE is many abstractions* was marked Cut, and it brings back the
     roadmap list the Dec 6 critique warned about ("Future Work earns no beats").
   - **Mentors should fold into AI Slop** as the example of an unused feature, rather
     than appear as a feature with a warning attached. Mentors are fully built and have
     zero configured profiles on apollo.
   - **Remote Machines can't be folded until `^replace-remote-machines` lands.** That
     task hides remote agents behind a feature flag, which makes today's claim false.
     No such flag exists yet.
   - **Monorepo Tools does belong in the Conclusion, but as a lesson, not future work.**
     Rewrite it from a forecast ("monorepo tools are trending") into one: when agents
     write the code, a one-person project gets big fast, so be VCS-agnostic and plan
     for scale from day one. SASE is the evidence: 17,379 commits in under ten months,
     about 1.6M lines of Python source plus 1.8M lines of tests, and 0.7M lines of Rust
     in sase-core. Fold it into *SWEs Only Build Factories Now*.
3. **The one cascade you didn't comment on.** Once Everything is a Plugin is an
   anchor, *Five Layers of YAML* (whose claim begins "A plugin is mostly a config
   layer") should fold into it rather than into Mayor vs Cockpit. This overrides a
   recommendation you implicitly accepted, so it has to be a plan decision.
4. **I found the Nadella quotes you asked for.** They are timestamped, already
   captured in your vault, and match the published transcript. A strong secondary
   quote is in the Nov 2025 Dwarkesh interview. The best line is his **"acid test"
   (49:44–50:07)**: "you should be able to replace any model and still hill climb on
   an eval that's your private eval." It fits the Meta-Harness anchor exactly. It also
   lets the post admit that SASE passes the swap half and fails the eval half, which
   ties the Evals record in honestly. See the [quote pack](#nadella-quote-pack).
5. **Epic shape.** One easy phase covering 55 snapshot records plus the new
   worked-example record, then seven grouped phases for the 18 commented records, then
   one final integration phase. The integration phase is a deviation from your spec:
   parallel phases share one album schema and its generated tracks, so one phase has to
   own the schema cleanup and the single `bob albums sync`.

## The current state

- **The album now has 74 records, all 🌱 Seed** (`bob records check sase_blog_zettel`
  reports 0 errors and 0 warnings). The Dec 8 snapshot has 73. The extra record is
  `example_bob_project_cancellation_fix` (added 12:37 Dec 8, section `how_i_use_sase`).
  It is the worked example the Dec 6 triage said to create "at status: anchor," and it
  has no annotation, so the easy phase must cover it explicitly.
- **18 snapshot records have comments. The other 55 do not**, so for those you accept
  the 🤖 Rec note.
- **The tools needed already exist:**
  - `bob records update sase_blog_zettel <stem> -s status=… -s section=… -n "…"` sets
    status, moves the section, and adds a dated note in one write.
  - `bob albums update sase_blog_zettel -i envelope.json` edits the schema. It
    supports `choice.add` (with `parent` and `position`), `choice.set` (to reparent),
    `choice.move`, and `choice.remove` (only when the choice has no records and no
    children).
  - A parent section whose records all sit in subsections renders as "all in
    subtracks," so the "section with no records of its own" you asked for is
    supported.
  - Reparenting moves subtrack pages. Hand-written links to
    `tracks/section/what/<x>` will break; links to records are safe.
- **Two terms from your earlier triage question:**
  - The *host note* is the dated note on a 📎 Fold record naming the anchor it folds
    into.
  - A *cross-section move* means changing that fold's `section:` to match its host,
    because "a fold shares its host's section."

## Findings that affect several decisions

### 1. The "Carries" lists on anchor recommendations are stale

Each anchor's 🤖 Rec note lists what it "carries." Several of those lists contradict
the recommendations on the records themselves:
- *Out of Tokens* claims to carry `interfaces` and `memory_and_docs_are_the_same`. The
  records' own recommendations send them to Meta-Harness and Glossary.
- *The Machine Is the Bottleneck* lists `usage_limits_and_api_costs`, which you are
  moving to Meta-Harness.
- *Host-owned Completion* lists `files_not_tracked_by_a_vcs`, which I recommend moving
  to Bob Task Events.

**Rule for the plan:** the fold record's own recommendation, as amended by your
comments and the plan's decisions, decides its host. Each phase rebuilds the carry
list from its fold notes and never trusts the anchor's list.

### 2. The anchor budget is going up, so keep demotion options

| Source | Anchors |
| --- | --- |
| Dec 7 recommendations (⚓) | 15: Mayor vs Cockpit, Meta-Harness, Why a TUI, Agent Control Flow, Glossary & Decisions Webs, Agents Are Single-Turn, Plan Mode is a Gate, Host-owned Completion (conditional), The Machine Is the Bottleneck, Research Swarms, AI Slop, SASE is Too Complex, Out of Tokens, SWEs Only Build Factories Now, Tree Shaker |
| Dec 6 triage | +1: Example: Bob Project Cancellation Fix |
| Your comments (as I recommend handling them) | +4: Everything is a Plugin, The Prompt Composer, Artifact Links, Bob Task Events |
| **Total** | **20 anchors**, about 4,000 words of anchor prose plus about 1,300 words of folds |

The Dec 6 target was 14–16 anchors and 4,500–5,500 words. Going over is defensible
now that this is the only post. Still, each phase should record a **demotion option**
so the dictation checkpoint can cut back:
- *Why a TUI* folds into the TUI beat. The triage already named it the first demotion
  candidate.
- *Artifact Links* folds into the worked example. The example's chain (swarm → plan →
  epic → commits with trailers) is exactly what links make traceable.
- *The Prompt Composer* shrinks to a feature sentence inside Why a TUI.

### 3. Propose claim rewrites; don't overwrite claims

The album promises "one claim per record, in my own voice." The worked-example record
already uses this convention: a dated `PROPOSED CLAIM (see …)` note, with the `claim:`
field left as Bryan wrote it. Every phase that needs a new claim should do the same,
except for pure typo fixes.

Rewrites are needed for Artifact Links, Prompt Composer, Repos vs Directories, Bead
Lifecycle, Monorepo, Microsoft, Goals, Remote Machines, Agent Archive, Usage Limits,
and the abstractions bridge. Drafts are in the [per-record section](#critique-of-each-commented-record).

Records whose anchor status depends on a rewrite get the status anyway, plus the
proposed claim and the condition. Host-owned Completion is the main case ("Anchor
only once the claim is rewritten hack → asset").

### 4. Facts that have changed since the Dec 6–7 triage

These were checked on apollo at `4cb2ec9d0c`, 2026-12-08.

| Fact | Evidence | Records affected |
| --- | --- | --- |
| Goals shipped 2026-09-28 (`9b69949d98`, epic `sase-1bu`). **0 goals exist** across 10 projects on apollo. Binding agents to goals is unshipped ("binding is a later epic", `docs/reference/work-units/goals.md:61`) even though decision `goals-host-binds` is accepted. | `sase goal list -a -s all` | Goals |
| **The TUI shows provider usage windows** for Claude, Codex, Grok, Muse, and Antigravity: a header indicator (`provider_usage_indicator.py`), Launch Control `u`, `sase usage list`, and Telegram `/usage`. **It shows no dollar costs.** | `docs/reference/providers/usage.md:34-46` | Usage Limits |
| **A dedicated mobile app already exists as a private MVP**, beyond "planned": an Android APK (`sase-android`) talks to a Rust gateway (`sase mobile gateway start/pair`) over Tailscale Serve, with optional FCM push. There is no app-store release and no iOS app. | `docs/reference/integrations/mobile-gateway.md`, `docs/contribute/mobile-mvp-runbook.md` | Decks / Telegram |
| **No feature flag hides remote agents yet**: `sase flag list` shows 7 flags, none of them remote. Remote bugs are still open: `sase-1j2` (remote `F` fork launches locally; confirmed in code at `_launch_procs.py:82`), `sase-1j3` (no remote transcripts), `sase-1t7` (remote hijack isn't routed), `sase-1ul`/`sase-1w2` (lost or doubled notification dismissals). | `sase flag list`, beads | Remote Machines |
| **Mentors are implemented but unused.** They are core config driven by the `mentor_checks` routine, not plugins. On apollo, 0 of 14 `.sase` files contain `MENTORS:` and no `mentor_profiles` are configured. The code was last touched 2026-08-09, for a rename. | `docs/reference/automation/mentors.md`, `default_config.yml:1361-1375` | Mentors |
| **Agents can launch agents today**, behind a human approval: `/sase_run` creates a LaunchApproval gate. So *Agents Launch Agents*' "(one day)" contradicts both the July post and the code. | `docs/reference/agents/agent-launches.md:16-35` | Agents Launch Agents (easy phase; needs a Fix) |
| **"Restore" in the archive only un-dismisses.** Continuing the work is **Fork** (`F`). Scope is this machine only: decision `agents-sync-publish-only` deleted the import leg, and remote rows cover only 7 days or 200 rows. | `docs/reference/tui/files-and-preview.md:40-60` | Agent Archive |
| **Bead mirroring is one-way (GitHub → beads).** It runs as the `external_issue_mirror`/`external_pr_mirror` jobs for 10 projects with about 9.7k job runs, and has about 126 tests using a fake VCS. sase has 7 mirrored beads. | job config, tests | Bob Task Events |
| **Bead triage is behind**: 441 task beads await triage, against 1,103 closed. 1,329 TaskTriage gates have been raised; **0** were answered through the gate, and 790 were cancelled on re-presentation. *Verify before publishing.* | bead store, gate bundles | Bead Lifecycle |

## Critique of each commented record

Verdicts: **Agree**, **Agree with changes**, **Disagree** (each disagreement becomes a
plan decision).

| # | Record | Your call | Verdict | Recommended outcome |
| --- | --- | --- | --- | --- |
| 1 | SASE is many abstractions | New root section after "What"; claim becomes a bridge record | **Agree with changes** | New root section `abstractions` (no records of its own); the 9 subsections move under it. **Reuse this record** as the bridge (no new record). 📎 Fold → Mayor vs Cockpit. Proposed claim below. |
| 2 | The Prompt Composer | Keep; expand features; move to TUI; mention the macro LSP | **Agree** | ⚓ Anchor in `tui`; the LSP goes here. |
| 3 | Microsoft CEO… | Take the Alt; find quotes | **Agree** | 📎 Fold → SASE Is a Meta-Harness; rename; quotes below. |
| 4 | Usage Limits and API Costs | Fold into Meta-Harness? | **Agree with changes** | 📎 Fold → Meta-Harness; drop "API costs," which isn't shown. |
| 5 | Artifact Links | Rewrite to what works, plus a disclaimer | **Agree** (status unspecified) | ⚓ Anchor of 🎨 Artifacts, carrying Repos vs Directories. Demotion option: fold into the worked example. |
| 6 | Bead Lifecycle | Keep as a beads disclaimer / future-work note | **Agree with changes** | 📎 Fold → **Bob Task Events** (the future-work beat about beads). |
| 7 | Repos vs Directories | An important design decision; fold somewhere | **Agree** | 📎 Fold → Artifact Links; rewrite as the decision it actually was. |
| 8 | Monorepo Tools are Trending | Future Work or Conclusion; VCS-agnostic and scale | **Agree with changes** | 📎 Fold → SWEs Only Build Factories Now (`close`); claim rewritten from forecast to lesson. |
| 9 | Everything is a Plugin | Must cover plugins and sase-github | **Agree** | ⚓ Anchor of ⚙️ Config, Plugins, and Services; also picks up Five Layers of YAML (cascade). |
| 10 | Mentors | Mention with a major warning | **Disagree on placement** | 📎 Fold → **AI Slop** as the unused-features exhibit. Alt: one warned clause in the plugin anchor. |
| 11 | Decks, Cards, and Blocks | Tour the Agents tab; Telegram is not ideal; mobile app planned | **Agree with a factual correction** | 📎 Fold → Why a TUI (the Agents-tab tour). The mobile app is a **private MVP**, not just planned. |
| 12 | Types of Tokens | Cut? | **Agree** | ✂️ Cut. Process note: it can ride in the easy phase. |
| 13 | Agent Archive | Fold as recommended, plus a restore disclaimer | **Agree with changes** | 📎 Fold → Agents Are Single-Turn. Drop the cross-user clause and make the disclaimer specific. |
| 14 | Bob Task Events | Very important; maybe a Future Work anchor in the Conclusion | **Disagree on mechanism** | ⚓ **Anchor itself** in `close`, carrying Goals, Files Not Tracked, and Bead Lifecycle. No generic Future Work record. |
| 15 | Files Not Tracked by a VCS | Sits next to Bob Task Events | **Agree** | 📎 Fold → Bob Task Events (moves from `future` to `close`). |
| 16 | Goals | Maybe a Future Work anchor in the Conclusion | **Agree with changes** | 📎 Fold → Bob Task Events, framed honestly (shipped, 0 goals, binding unshipped). |
| 17 | Interfaces | Drop? Think hard | **Agree, with one condition** | ✂️ Cut. The Meta-Harness beat must absorb the "CLI adapter built in haste" admission as its adapter-tax sentence. |
| 18 | Remote Machines | Agree with the fold; finish `^replace-remote-machines` first | **Agree with changes** | 📎 Fold → The Machine Is the Bottleneck. This phase **waits on** `^replace-remote-machines`; the claim is rewritten for the flagged-off reality. |

### 1. SASE is many abstractions → a new root section plus a bridge fold

**What you proposed.** Add a section choice with no parent, positioned right after
"What," and move every "What" subsection under it. The record's claim becomes a "What"
record that bridges into the new section. (Your note's last sentence is garbled — "all
of the 'what' section's children should be made children of the 'what' section should
be made a child of this section instead." I read it as: the nine subsections are
reparented to the new section.)

**Why it's right.**
- "🧱 What is SASE?" holds **50 of 73** records ("Section 2 of 6 · 50 zettels"). It is
  doing two jobs: the thesis (meta-harness, deterministic cockpit) and a tour of
  abstractions.
- Splitting them makes the outline read Intro → What → Abstractions → How I use →
  Not ready → Conclusion, which matches the argument's actual order.
- After the triage moves, "What" keeps two anchors (Mayor vs Cockpit, Meta-Harness)
  and their folds. That is a clean thesis section.

**Changes I recommend.**
1. **Reuse the existing record rather than creating a new one.** A new record plus
   cutting the old one leaves a duplicate claim on file. Keep
   `sase_is_many_abstractions` in `what` and mark it **📎 Fold**: a bridge is 1–3
   sentences and doesn't earn a 100–300-word beat.
2. **Give it a disputable claim.** The current text is pure navigation ("The
   sub-sections below each describe one of these abstractions"), which is why all five
   triage researchers cut it. Proposed claim: *"SASE isn't one big idea; it's a dozen
   small abstractions, and each one is worth stealing on its own."* That sets up the
   tour and plants the "steal the ideas" ask that Out of Tokens and Tree Shaker pay off.
3. **Host it under Mayor vs Cockpit.** Mayor vs Cockpit promises that everything
   deterministic goes "into boring code"; the abstractions tour is that boring code.
   Meta-Harness is already the busiest host in "What." In the spine, run Meta-Harness
   first and Mayor vs Cockpit second so the bridge closes the section. That reverses
   the triage's "Mayor = What lead," which is a spine-ordering choice, not a status.
4. **Schema envelope** (one `bob albums update` call):
   - `choice.add` with field `section`, label `🧩 The Abstractions` (key
     `abstractions`), position 2 (after `intro` and `what`), and a description such as
     *"SASE one abstraction at a time: prompts, memory, turns, gates, artifacts, the
     workbench, plugins, and the TUI."*
   - `choice.set` `parent: abstractions` for each of `macros`, `the_agent_cli`,
     `memory`, `turn`, `gate`, `plan`, `project`, `automation`, and `tui`. Their
     declared order already sits right after the new key, which keeps pre-order valid.
   - `choice.set` on `what` to update its description to the thesis only, e.g. *"SASE
     as a whole: a meta-harness around agent CLIs, and the deterministic bet behind
     its shape."*
5. **Plan for the subsections that empty out.** After all the moves:
   - `the_agent_cli` is empty, because all four records go to "What" through the
     Meta-Harness folds.
   - `future` is empty except for cut records.

   The integration phase should `choice.remove` empty choices. A cut record keeps its
   section, so before `future` can be removed, give *Interfaces* the section its rec
   host used (`what`).

### 2. The Prompt Composer → ⚓ Anchor in `tui`

**Agree.**
- "Later" no longer exists.
- Your notes already call for it ("Mention the sase-macro-lsp", "Mention placeholders
  and `g<`").
- It is one of the most polished surfaces in SASE.
- Its features are widget features, so `tui` is the right section.

The current claim ("I've spent a lot of time polishing the prompt composer... Maybe too
much time?") is an honest cost line, not a claim. Keep it as the beat's closing
self-critique, which also echoes *Breadth and Depth* and *SASE is Too Complex*.

**Proposed claim:** *"If prompts are code, they deserve a real editor: SASE's prompt
composer is vim-modal, keeps a stack of prompts and a stash, completes every macro,
project, directive, and artifact ref, fills `<placeholders>` with `g<` — and `sase lsp`
gives Neovim the same smarts."*

**Feature inventory for the rewrite** (verified in docs):

| Feature | Where to verify |
| --- | --- |
| Vim modes (INSERT/NORMAL/VISUAL/V-LINE), surround, `.` repeat, `d/foo` | `docs/reference/tui/prompt-modes.md:11-67` |
| **Prompt stacks**, one pane per agent: `g-` add, `gj`/`gk` move, `gJ`/`gK` reorder, `g<enter>` launch one pane | `prompt-stacks.md:53-61` |
| `Ctrl+T` completion: `#macro`, `+project`, `#gh:owner/repo`, `/skill`, typed macro args, `%directives` with the live model catalog, `=alias`/`==model`, `@` refs, placeholders, files | `prompt-completion.md:16-343` |
| Next-word **ghost text** drawn from your own history | `prompt-completion.md:358-372` |
| **`g<`** opens the Prompt Inputs panel to fill every raw `<placeholder>` across panes; the same panel runs at submit | `prompt-input.md:252-272` |
| **Stash**: `Ctrl+S` stashes a pane, `gs` the stack; `@` restores (`@@` pops); Prompts overlay with Stash/History/Trash | `default_config.yml:1057`, `prompts-overlay.md:12-20` |
| `$EDITOR` round-trip (`Ctrl+G g`); a trailing ` @` returns you to review | `prompt-input.md:103` |
| Edit macros in place: `gd` edit, `gw` write back, `gX` save as macro, `K` preview, `Ctrl+]` jump to definition | `prompt-stacks.md:55-75` |
| Alternation `%{A \| B}` highlighting, brace pairing, `\|` normalization | `prompt-input.md:399-447` |
| `gD` picks a `%dispatch` target, `gf` formats with Prettier, a TODO-marker launch guard | `prompt-input.md:112,129,234` |

The `gD` dispatch picker interacts with Remote Machines: if remote agents are flagged
off, leave it out.

**Where the macro LSP goes: here, not in the plugin anchor.**
- `sase lsp` runs the Rust `sase-macro-lsp` over stdio. It provides completion, hover,
  diagnostics, quick fixes, semantic tokens, go-to-definition, and on-type formatting.
  It works in any LSP editor (`docs/reference/integrations/editor.md:10-85`).
- sase-nvim is a Neovim plugin installed from its repo. It is **not** a sase pluggy
  plugin and is not in the `sase--plugin` catalog, so it doesn't belong in *Everything
  is a Plugin*.
- The composer and the LSP share the same completion vocabulary, so one sentence
  covers both: "the composer and your editor are two front ends to one prompt
  language."
- Alt: one clause in Agent Control Flow ("a language gets an LSP").

**Caveats:**
- The composer's own keys are hard-coded in the widget, not in `default_config.yml`.
  Don't claim they are configurable.
- Whether a plain `uv tool install sase` ships the LSP binary is unverified. The docs
  build it from sase-core with `just rust-lsp-install`.
- `sase repo open sase-nvim` failed here because there is no primary workspace for it.

### 3. Microsoft CEO → 📎 Fold → SASE Is a Meta-Harness (the Alt)

**Agree.** This was a placeholder TODO; now it has a quote.
- Rename it **"Nadella's Acid Test."**
- **Proposed claim:** *"Satya Nadella's acid test for owning your AI stack — swap any
  model and still hill-climb on your own private eval — is the bet behind SASE's
  meta-harness; SASE passes the swap half and, without evals, fails the other."*

Admitting the failed half is deliberate. It ties honestly into *Evals* (which folds
into Agent Control Flow as "vibe evals today"), and it keeps the quote from reading as
an appeal to authority.

**A subtlety worth getting right.** Nadella says "your harness is separate from the
context and the models." SASE doesn't own the harnesses — it wraps the labs' CLIs.
What SASE keeps outside any one model *and* any one harness is the context, memory,
and action space: memory webs, beads, plans, macros, plugins. That is precisely
Nadella's list ("my context and memory and my action space separate from any one
model"), so quote that line rather than implying SASE owns the harness. See the
[quote pack](#nadella-quote-pack) for wording, timestamps, and URLs.

**Two more quotes from the same episode** that fit other records:
- **Intro, SWEs Build the Software Factory** (15:27): "The fundamental
  transformation as I understand it is… code is gone from being input to output."
  Then (16:03): "that means specification and intent."
- **Multi-provider swarms → Research Swarms** (16:43): "How do you have the
  critique? There's so much to be said about having a separate model family… how do
  you use a critique to ensure that one model family's challenge doesn't become your
  challenge?" This answers the "find good examples" TODO's framing.

### 4. Usage Limits and API Costs → 📎 Fold → Meta-Harness

**Agree.** Usage windows are a cross-provider concern, and the meta-harness is the
cross-provider story:
1. The header shows five providers' windows side by side.
2. Alias pools route around an exhausted subscription.
3. Auto-retry handles the usage-limit error when it happens anyway.

Those three folds form one coherent "chores" sentence, which the triage already
called the meta-harness "chore list." The Machine Is the Bottleneck can still write
its scarcity sentence ("the scarce resource isn't tokens…") without hosting this
record.

**Changes:**
- Drop "API costs," or say plainly that dollar costs aren't shown. Only token counts
  are saved per run, in `usage.json`; no TUI surface displays them.
- Proposed claim: *"A meta-harness has to show every provider's usage windows in one
  place, because the limit you hit is always on someone else's subscription; SASE's
  header tracks five."*

**Host load.** Meta-Harness would carry model_alias_pools, auto_retry,
agent_cli_installs, usage_limits, and the Nadella quote: five folds once Interfaces is
cut. Compress installs, retry, and usage into one sentence.

### 5. Artifact Links → ⚓ Anchor of 🎨 Artifacts

**Agree with the rewrite.** The evidence supports a clear working half and a long
disclaimer. These figures come from the apollo link index (52,334 rows) and
`sase footprint` since 2026-08-30; athena is not included.

**What works and is used:**
- **Commit trailers become links.** There are 3,860 commit→bead `implements` rows from
  `SASE_BEAD`, and 9,782 commit→agent `produced-by` rows from `SASE_AGENT`.
- **Plan → bead `implements`.** 1,251 rows, with complete coverage in recent months
  (202611: 75/75, 202612: 8/8).
- **Agent → bead.** 13,232 `implements` rows and 7,884 `awaits` rows.
- **Audited reads.** 13,390 `read` rows. `sase artifact read` is the most-used
  artifact command, with 6,675 calls.
- **Agent sidecar pages are link targets.** Rendered rows point at `sase--agents`
  pages, and the commit trailers resolve to them.
- **Manual links.** 1,239 rows, mostly bead↔bead `related` and file→bead from
  `artifact create --bead`.

**The disclaimer (unused, broken, or partial):**
- **`launched` produces 0 rows.** The rule matches only jobs in the live AXE config,
  and `refresh_docs` isn't in it.
- **Plan "Referenced By" tables stopped on 2026-09-10**, after the event cutover
  (`a8d99d2952`). Legacy writes are fenced, but the docs still promise the tables.
- **Citation edges have mostly stopped.** `cites` per plan month: 261 → 32 → 7 → 1.
  The `prompt_prose` writer has produced 0 rows.
- **Research lineage derivation is broken** (`sase-15r`). It still looks for `__a`/`__b`
  drafts, which swarms no longer write.
- **Agent pages show no links table.** 0 of 21,871 agent READMEs have one, despite the
  glossary.
- **Agent→agent waits get no link** (`sase-17s`).
- **Health is not clean.** `sase doctor -C project.artifact_links_aggregate` reports
  ERROR with 787 drifted `produced-by` rows. About 2k events sit in the outbox.
  `sase artifact doctor` did not finish within 280 s.
- **The TUI link-following actions have essentially no use.** `$` follow-link: 0 uses.
  Marked-link actions: 0. Relation panel: 1.
- **The two big link epics are still open**: `sase-yy` and `sase-w3`.

**Proposed claim:** *"In SASE, every commit, plan, bead, and audited read is linked,
so I can walk from a line of code back to the bead, the plan, and the agent that
produced it — though half of the link graph is still scaffolding."*

Optional honest aside that feeds *SASE is Too Complex*: links span about 40k lines of
source and about 48k lines of tests.

**Why anchor rather than fold.**
- After the triage moves, 🎨 Artifacts keeps only Artifact Links and Repos vs
  Directories. Plans and beads go to Plan Mode; audited reads go to Memory.
- Plan Mode is a Gate is already the busiest host, with 7 folds, so it can't absorb
  more.
- The provenance-graph claim stands on its own and is what makes the worked example's
  chain clickable.

**Demotion option:** fold into the Example anchor if the post runs long.

### 6. Bead Lifecycle → 📎 Fold → Bob Task Events

**Agree** that it stays, as a beads disclaimer or future-work note, which is what you
asked for. **The host matters, though.** Your Bob Task Events note already says what
the lifecycle work is: "a little more work on SASE's end to establish when/how beads
result in agents being auto-launched." That *is* the bead-lifecycle design gap, so
fold it there.

- **Proposed claim:** *"Agents file follow-up beads faster than I triage them — 441
  are waiting — so the next SASE needs a bead lifecycle that decides when a ready bead
  launches its own agent."* (Re-count before publishing.)
- **Alternatives rejected:**
  - *Plan Mode is a Gate* (with Beads and Birds): already overloaded.
  - *AI Slop* (via Fighting Slop's "Mention bead triage!"): it would frame lifecycle as
    slop rather than as next work.

### 7. Repos vs Directories → 📎 Fold → Artifact Links

**Agree** that it was an important design decision. **The claim describes the wish,
not the decision**, and reality differs:
- Custom artifact types exist: any role under `repos.sidecar.custom`, with an inline
  or plugin `ref:` provider.
- **Every role is its own Git repo** (`<project>--<role>`).
- The directory layout is chosen once per project by the provider (`in_tree`,
  `separate_repo`, `sidecar_repos`, `local`), **not per type**.
- Sidecars are tied to the main repo through config, `.sase/sdd-store.json`,
  `sase/repos/<role>` checkouts, and hidden host-owned clones. That answers your
  2026-11-22 question ("What is the best way to associate sidecar repos…?").
- Decision `machine-link-writes-off-primary` is part of the "why."

**Proposed claim:** *"Every artifact type gets its own sidecar Git repo rather than a
folder in the code repo, so plans, research, and agent transcripts keep their own
history, visibility, and sync — at the cost of a handful of extra repos per project."*

The visibility point is real: the agents sidecar is public; plans and research are
separate repos.

**Host:** Artifact Links, since both are about where artifacts live and how they
connect. Alt: *One Workspace Per Agent*'s `sase/repos/` sentence inside The Machine Is
the Bottleneck.

### 8. Monorepo Tools are Trending → 📎 Fold → SWEs Only Build Factories Now

**Agree that it belongs in the Conclusion.** It doesn't belong in a "Future Work"
anchor. Your point is a lesson for anyone building factories, not a SASE roadmap
item, and SASE is already VCS-agnostic.

**The claim must change.** The triage cut it as an "unanchored forecast beside [a]
polyrepo design," and that objection holds against the forecast wording. It doesn't
hold against your real point.

**Proposed claim:** *"When agents write the code, a one-person project gets big fast —
SASE reached 17,379 commits, ~1.6M lines of Python, and ~0.7M lines of Rust in under
ten months — so a software factory has to be VCS-agnostic and built for scale from day
one."* These are raw `wc -l` counts from `git ls-files` (6,816 `src/*.py` files plus
1.84M lines of tests). First commits were 2026-02-14 for sase and 2026-04-28 for
sase-core.

**Mechanism cross-reference.** SASE's VCS-agnosticism is delivered by the `sase_vcs`
and `sase_workspace` plugin entry points: `bare_git` in core, `github` from
sase-github, and `hg` recognized but needing a provider plugin. The plugin anchor can
carry one clause pointing back to this.

**Rejected:** folding into *SASE is Too Complex* (scale arrives early). It is
tempting, but that anchor already carries Breadth and Depth plus Delete Stuff.

### 9. Everything is a Plugin → ⚓ Anchor of ⚙️ Config, Plugins, and Services

**Agree.** With no second post, this post has to deliver the plugin story the July
post promised. Facts for the beat:
- **Plugin mechanism:** pluggy plus Python entry points, with **13 groups**
  (`src/sase/plugins/inventory.py:17-31`): `sase_artifact_refs`, `sase_commands`,
  `sase_config`, `sase_dispatch`, `sase_file_hooks`, `sase_finalizers`, `sase_llm`,
  `sase_macros`, `sase_pager_history`, `sase_plugin_manifest`, `sase_task_types`,
  `sase_vcs`, `sase_workspace`.
- **Discovery:** the GitHub topic `sase--plugin`. sase-org repos count as built-in.
  The catalog lists github, listen, research-artifacts, spotify, and telegram, plus
  community `bugyi-chops`.
- **The practical callout for users:** **PRs require `sase-github` and the `gh`
  CLI.** Without it, a GitHub remote falls back to `bare_git`, which commits but
  can't open PRs (`docs/reference/vcs/providers.md:17-20`). Install with
  `uv tool install "sase>=0.18" --with sase-github` (`INSTALL.md:131`) or
  `sase plugin install github`. Caveat: `--with` *replaces* the plugin set
  (`INSTALL.md:137-140`).
- **Decision:** `plugin-commands` (plugins may mount top-level `sase <name>`
  commands).

**Cascade: Five Layers of YAML should fold into this anchor, not Mayor vs Cockpit.**
- The Dec 7 recommendation sent it to Mayor vs Cockpit ("Torn, folds by default").
  That made sense when the plugin record was Later.
- Its first clause is a definition of plugins ("A plugin is mostly a config layer and
  a service is a config entry").
- The five layers are package, plugins, user, overlays, and project
  (`docs/reference/config/files-and-merging.md:166-198`). The Admin Center Config tab
  really does show the provenance stack with the winning layer marked
  (`admin-center.md:47-49`).
- Moving it also unloads Mayor vs Cockpit, which carries jobs, optimal experience, the
  Rust-core sentence, and now the bridge.
- **This overrides a recommendation you implicitly accepted, so it must be a plan
  decision.**

**Telegram goes in the TUI beat** (item 11). This anchor names it only as one of the
plugins.

### 10. Mentors → 📎 Fold → AI Slop

**Your requirement:** mention mentors, with a major warning. **My placement:** make
the warning the content. AI Slop's categories (from its note) are backward
compatibility, unused features, duplicated logic, and prompt debt. Mentors are the
cleanest example of an unused feature you have:
- profile-matched reviewer agents, fully built (`docs/reference/automation/mentors.md`);
- zero configured profiles and zero `MENTORS:` sections on apollo;
- code untouched since August.

Placing mentors as a feature inside Config/Plugins, with a warning attached, spends
words advertising something you have never run. The Dec 6 note said the same: "don't
feature a reviewer you haven't run." Folding into AI Slop still mentions them and makes
the disclaimer intrinsic.

- **Proposed claim:** *"Mentors — profile-matched reviewer agents that leave
  structured comments — are fully built, and I have never configured one."*
- **Alt (if you want readers to try them):** one clause in Everything is a Plugin,
  e.g. "…and mentors, config-defined reviewers I've built but never run." They aren't
  plugins, but they share the config/services section.

### 11. Decks, Cards, and Blocks → 📎 Fold → Why a TUI (the Agents-tab tour)

**Agree:** zoom through the Agents tab, and decks qualify.

**Host.** Use *Why a TUI* (your pre-picked anchor, moving `what → tui`) as the tour's
host. Making Decks a third TUI anchor would cost another 100–300 words. Rewrite the
claim from a design memo ("We need to be able to associate…TUI <-> TUI? Web server?")
to what a reader sees.

**Proposed claim:** *"Every agent's output is a deck of cards of blocks, so I can drill
from a whole tribe down to one turn's reply with the same few keys."*

**Tour material** (verified):
- **Decks:** Main, Files, Tools, FINAL. `Ctrl+N`/`Ctrl+P` cycle decks, `(`/`)` step
  blocks (one per turn).
- **Deck panels:** `\` and `|` splits, up to 3; `Z` zooms.
- **`z` folding:** `zz` cycles levels, `z1`–`z4`; sessions have 2 levels,
  clans/agents 3, tribe panels 4.
- **Hijack** `,k`, with a recovery panel.
- **`F` fork / `W` wait** on agents, clans, and `@tribes`.
- **Tribe panels**, and the 22-cell **node rail** (`Ctrl+S`).
- **Inbox** `i`, where `Enter` jumps to the pending gate.

**Salvage** (optional, no status change): the dropped *Implemented Before the Codex
App* record had the right framing for this tour — "the magic is in how SASE's agent
interface differs" — without the precedence claim, which the repo dates can't prove.

**Correction to your note on Telegram and mobile.**
- **Telegram works today.** It answers plan, epic, HITL, and question gates, and gives
  custom gates one button per branch. Free text or a photo launches an agent, with
  `%{…|…}` fan-out. Slash commands include `/list /show /kill /fork /changes /macros
  /bead /usage /update`.
- **The dedicated mobile app is a private Android MVP, not just "planned"**: Rust
  gateway plus an APK, no store release, no iOS.
- Suggested wording: "Telegram is my pocket cockpit today and it's clumsy; a real app
  exists as a private Android MVP."
- If you'd rather not mention the MVP, "planned" is still true for a public app. Say
  which, and the phase writes it.

### 12. Types of Tokens → ✂️ Cut

**Agree.** The record names four kinds (research, build, fix, refactor) and says
nothing about how they differ. The recommendation's own Alt was "Cut if no per-type
difference," and Research Swarms is already the second-busiest host.

**Process note.** There is nothing to research or rewrite, so a dedicated xlarge phase
would be wasted. Let it ride in the easy phase. Your spec says one phase per commented
note, so this is a recorded deviation.

### 13. Agent Archive → 📎 Fold → Agents Are Single-Turn, with a disclaimer

**Agree with the fold and the disclaimer.** Two changes:

1. **The claim overstates the scope.** "Any agent that has previously made commits to
   this project (including agents run by different users)" contradicts
   `decisions:agents-sync-publish-only`; the import leg is deleted. Restore is this
   machine only, and remote rows only cover a 7-day / 200-row window. It's also
   ambiguous: in the TUI, **Restore only un-dismisses**, and **Fork (`F`) continues**.

   **Proposed claim:** *"Any agent this machine has run can be reopened from the
   archive and forked to pick up where it left off — when restore works."*
2. **Make the disclaimer specific.** Documented failure modes:
   - Restore refuses when a row is no longer listed, a bundle is unreadable ("Archive
     entry unreadable — Record only"), or a bundle lacks the metadata to rebuild it.
   - Saved groups skip missing bundles.
   - Fork isn't offered for containers or for runs with no name, chat path, or
     retained reply.
   - Older archives can re-hide revived agents until `sase agent index gc -r`.
   - The docs contradict each other on whether revive purges the bundle
     (`agents-tab.md:357` vs `agent-statuses.md:210-212`).
   - Remote fork silently launches locally (`sase-1j2`).
   - `sase-1s5.3` (dismissed-bundle lookup by exact run identity) was reopened.

   On apollo, `sase revive-log --all` records **no** revive events, so the "many cases"
   you've hit are probably on another machine. **Question for you:** which failures
   have you actually seen? The disclaimer should name those, in one sentence.

### 14–16. Bob Task Events, Files Not Tracked, Goals → one ⚓ anchor in the Conclusion

**Where I disagree.** You proposed a "Future Work" anchor record in the Conclusion
that these three fold into. I recommend making **Bob Task Events itself the anchor**,
for three reasons:
1. **A "Future Work" record has no claim.** The album's rule is "the one sentence this
   zettel argues." A container record is exactly what got *SASE is many abstractions*
   cut as "table-of-contents glue."
2. **You already decided against a roadmap beat.** On Dec 6 you marked every future
   record as Fold after the critique "Future Work earns no beats… reads as a roadmap
   from someone whose close says they are out of tokens." A generic future-work anchor
   reopens that list.
3. **Bob Task Events has a real, disputable claim, and present-day evidence.** You
   write that "many of my prompts to launch SASE agents lately have been to just ask
   them to work Obsidian tasks." This research swarm is one of them: its prompt is
   "help me complete the work associated with the ^anchor-fold-cut task in
   ~/bob/sase_blog_v1_draft.md." The post can say so.

**Proposed anchor claim** (section `future → close`): *"My task manager is my real
agent dispatcher: a GTD system is just another issue tracker, so marking an Obsidian
task ready should file a bead and launch an agent — today I do that by hand in nearly
every prompt."*
- The infrastructure exists one-way today: GitHub → beads mirroring, about 9.7k job
  runs.
- The original claim packs in three ideas ("three claims in one card," per the
  triage). Keep the dispatcher idea and fold the evidence sub-bullet mechanics into
  dictation.

**Folds:**
- **Goals.** Don't present it as future work; it shipped on 2026-09-28. Present it
  honestly: *"I built a goal ledger in September and have created zero goals, because
  my real goals already live in Obsidian; the missing piece is binding agents to those
  tasks, not a second goal store."* Binding is the unshipped part of `goals-host-binds`.
  This also answers your 2026-11-18 parenthetical, "evidence (mirrored from goals?)."
  Alt: SASE is Too Complex, as a corpus-before-mechanism example.
- **Files Not Tracked by a VCS.** Agents working Obsidian tasks read and write
  `~/bob`, which is outside the project's Git history (the vault has its own git
  sync). Snapshots exist: `sase artifact create -p <path>` has 2,850 successful
  calls, kept locally under `~/.sase/artifacts`. **Access control is the gap you
  flagged**:
  - Only bead attachments have `--private`/`--local-only` flags plus a private
    attachments repo.
  - The fact-checking agent reported that `@file` captures outside bytes into the
    agents sidecar, which `gh api` confirms is **public**, and found no
    sensitive-path guard in `artifact_capture_policy.py`. I confirmed the repo is
    public and that the capture policy has no sensitivity check. **I could not
    confirm that captured bytes are actually published.** Verify before the post says
    anything about privacy; if confirmed, it deserves a bug bead.
- **Bead Lifecycle** (item 6).

**Section bookkeeping.**
- Bob Task Events, Goals, and Files Not Tracked move from `future` to `close`.
- The Conclusion order becomes Bob Task Events (what's next) → Out of Tokens (the ask)
  → SWEs Only Build Factories Now (with Monorepo) → Tree Shaker.
- Optimal Experience moves to `what` per its recommendation.
- An alternative home is the last beat of 🔍 How I use SASE (practice → direction). It
  sits near *Areas of Responsibility*, which also cites GTD. I'd still follow your
  Conclusion instinct, because the claim is a forward bet.

### 17. Interfaces → ✂️ Cut (agreeing, after thinking hard)

The record bundles three questions, and each already has a better home:

| Component | Better home |
| --- | --- |
| "UX (TUI? Web?)" | *Why a TUI*, whose v2 doubt the triage already moved to the close |
| "Plugin interfaces need to be put on paper" | *Everything is a Plugin*, now an anchor; one honest clause there that 13 entry-point groups grew organically |
| "Agent CLI interface built in haste… crucial and poorly thought out" | *SASE Is a Meta-Harness*, whose recommendation already promises "adapter-tax honesty." `decisions:adapters-normalize-harnesses` (each adapter bends its CLI to the single-turn contract) is that tax. |

The one idea that exists only here is "a redesign might use something like Anthropic's
Managed Agents." It collides with the Meta-Harness thesis ("wraps agent CLIs, not model
APIs"); the triage flagged the same collision. Raising it in passing undercuts the
anchor without resolving anything.

**Condition on the cut:** the Meta-Harness phase must make sure the anchor's
adapter-tax sentence admits the CLI adapter layer was built in haste and is the
weakest part. That admission is the honest content of this record. Then nothing is
lost.

For bookkeeping, set its section to `what` (its rec host's section) so `future` can be
removed.

### 18. Remote Machines → 📎 Fold → The Machine Is the Bottleneck, gated on `^replace-remote-machines`

**Agree with the host.** The record's second sentence ("treat machines as a pool the
way model aliases treat models") is the natural answer to "the machine is the
bottleneck."

**The claim will be false at publication.** `^replace-remote-machines` in
`~/bob/sase.md` ("Replace remote machines (temporarily)!") has three subtasks:
- use a feature flag to hide remote agents;
- let one machine take over all notifications;
- jump to the right tmux tab from notifications.

Once that lands, "One TUI launches, observes, and answers gates across apollo, athena,
and the Mac… with `%dispatch`" describes a flagged-off feature. Today no remote flag
exists, and the remote bug list (fork, transcripts, hijack, notification dismissals)
explains why you're pulling it.

**Proposed post-replacement claim:** *"`%dispatch` let one TUI drive agents on three
machines, but cross-machine forks, hijacks, and notifications were flaky enough that I
flagged it off; the right model — machines as a pool, like model aliases — is still the
one I'd build."*

This also gives *Fighting Slop* (feature flags as a slop-fighting tool) a live example
for free.

**Plan mechanics:** this phase depends on `^replace-remote-machines`, which is outside
the epic. Mark the phase blocked on it, or let it record the fold now with a
`PROPOSED CLAIM (pending ^replace-remote-machines)` note and leave the final wording
for dictation.

## Cascades into records you didn't comment on

Handle these in the named phase, as decisions where they override a recommendation.

- **Five Layers of YAML** → fold into *Everything is a Plugin* (Phase 6). This
  overrides its accepted recommendation (item 9).
- **The worked example** (`example_bob_project_cancellation_fix`, not in the
  snapshot) → ⚓ Anchor, per the Dec 6 triage. Per its fold-load advice, move two of
  Research Swarms' folds to it. Areas of Responsibility is the best candidate (its own
  rec says "Inside Research Swarms *or worked example*"). The example already carries
  a `PROPOSED CLAIM` note. (Easy phase.)
- **Agents Launch Agents**: easy phase, but its Fix must reflect that agents launch
  agents today through LaunchApproval, so "one day" goes.
- **Host-owned Completion** stays a conditional anchor. Its proposed hack→asset claim
  (easy phase):

  *"Host-owned completion started as a hack to keep agents from committing
  half-finished work; it became SASE's safety boundary: an agent only declares what
  it did, and the host validates it and performs every commit, PR, and handoff."*
  (`decisions:host-owned-completion`, `handoffs-end-through-host-completion`)

  Its carries drop Files Not Tracked, which moves to Bob Task Events.
- **Out of Tokens** keeps `memory_and_docs_are_the_same` as one closing question only
  if that record's own recommendation (fold → Glossary) changes. Otherwise its carry
  list is just stale; see the [stale carry lists](#1-the-carries-lists-on-anchor-recommendations-are-stale).
- **Implemented Before the Codex App** stays ✂️ Cut. Its framing is salvaged in the
  TUI tour (item 11).
- **Evals** stays 📎 Fold → Agent Control Flow. The Nadella acid test gives it one
  more honest sentence in the Meta-Harness beat; that is a cross-reference, not a
  second host.

## Proposed epic shape

Every phase uses `bob records update sase_blog_zettel <stem>` with `-s status=`,
`-s section=` (a fold's section = its host's section), and one dated note per
decision. Note formats:
- Fold: `📎 Fold → [[sase_blog_zettel/<host>|<Host>]] — <why>`
- Anchor: `⚓ Anchor — carries: …`
- Rewrite: `PROPOSED CLAIM: …`

Only the final phase runs `bob albums sync`. All phases edit `~/bob` directly, so
agents must run on a machine with the vault, and the vault's git sync carries the
changes.

| Phase | Size | Records | Depends on | Acceptance |
| --- | --- | --- | --- | --- |
| **P1 Easy** | xlarge | The 55 uncommented snapshot records, plus `example_bob_project_cancellation_fix` (⚓) and `types_of_tokens` (✂️, decision D12). Apply each 🤖 Rec's status and section move. Use the Alt only where a decision says so. Add PROPOSED CLAIM notes for every Fix that changes meaning. **Hold `five_layers_of_yaml` for P6.** | — | Every handled record is non-seed. Each fold's host note names an anchor whose final status is ⚓. `bob records check` is clean. |
| **P2 Abstractions** | xlarge | `sase_is_many_abstractions`, plus the schema envelope (new `abstractions` root, 9 reparents, `what` description) | — | The `bob albums update -d` preview is reviewed, then applied. The bridge record is 📎 Fold → Mayor vs Cockpit with a PROPOSED CLAIM. |
| **P3 Meta-Harness** | xlarge | `microsoft_ceo_…` (rename + quote), `usage_limits_and_api_costs`, `interfaces` (✂️) | — | The quote with its timestamp and URL is captured on the record. An adapter-tax admission is noted on `sase_is_a_meta_harness`. |
| **P4 TUI** | xlarge | `the_prompt_composer` (⚓, move to `tui`), `decks_cards_and_blocks` (📎 → Why a TUI) | — | The feature inventory and LSP are noted. The Telegram/mobile wording is settled (question Q2). |
| **P5 Artifacts** | xlarge | `artifact_links` (⚓), `repos_vs_directories` (📎) | — | The works/broken lists are captured as notes with counts dated "apollo, 2026-12-08." |
| **P6 Config/Plugins** | xlarge | `everything_is_a_plugin` (⚓), `mentors` (📎 → AI Slop, section `not_ready`), `five_layers_of_yaml` (📎 → plugin anchor) | P1 (hand-off of five_layers) | The sase-github install callout is noted. Mentors' zero-use evidence is noted. |
| **P7 Next & close** | xlarge | `bob_task_events` (⚓, → `close`), `goals`, `files_not_tracked_by_a_vcs`, `bead_lifecycle` (📎 → Bob Task Events), `monorepo_tools_are_trending` (📎 → SWEs Only Build Factories Now) | — | Counts are re-verified (441 untriaged, 0 goals). The `@file` publication question is resolved or explicitly hedged. |
| **P8 Agent Archive** | xlarge | `agent_archive` (📎 → Agents Are Single-Turn) | — | The claim scope is fixed, and the disclaimer names the failure modes Bryan confirms (question Q1). |
| **P9 Remote Machines** | xlarge | `remote_machines` (📎 → The Machine Is the Bottleneck) | `^replace-remote-machines` (external) | The claim matches the flagged-off reality. |
| **P10 Integration** | large | Album-wide | P1–P9 | Empty choices removed (`the_agent_cli`, `future`); carries reconciled; one `bob albums sync`; `tracks/status/anchor.md` read top to bottom as the whole-essay test; anchor and word count reported against the budget. |

### Decisions for the plan's `decisions:` block

Each decision records where it departs from Bryan's stated plan or from a
recommendation he accepted.

| ID | Decision |
| --- | --- |
| D1 | **No record ends as ⏭️ Later.** The single-post premise removes Later's destination. Every Later recommendation becomes Anchor, Fold, or Cut. |
| D2 | **No generic "Future Work" record.** Bob Task Events becomes the Conclusion anchor, and Goals, Files Not Tracked, and Bead Lifecycle fold into it. *(Departs from Bryan's suggestion.)* |
| D3 | **Mentors fold into AI Slop** as the unused-features exhibit. *(Departs from "mention with warning" as a feature; alt recorded.)* |
| D4 | **Remote Machines is gated on `^replace-remote-machines`**, and its claim is rewritten to the flagged-off state. |
| D5 | **Monorepo is rewritten as a lesson and hosted by SWEs Only Build Factories Now**, not Future Work. |
| D6 | **Five Layers of YAML folds into Everything is a Plugin.** *(Overrides an accepted recommendation.)* |
| D7 | **The abstractions bridge reuses the existing record** (no new record), with status Fold under Mayor vs Cockpit. |
| D8 | **Claim changes are PROPOSED CLAIM notes**; only typo fixes edit `claim:`. |
| D9 | **Carry lists come from fold notes**, never from an anchor's 🤖 Rec "Carries" text. |
| D10 | **Interfaces is cut on condition** that the Meta-Harness phase records the adapter-tax admission. |
| D11 | **Decks folds into Why a TUI** (tour host) rather than becoming a third TUI anchor. The mobile wording reflects that a private Android MVP exists. |
| D12 | **Types of Tokens rides in P1.** *(Departs from one phase per commented note.)* |
| D13 | **Add P10 Integration.** *(Departs from Bryan's phase list; needed because phases share the schema and generated tracks.)* |
| D14 | **Bead Lifecycle folds into Bob Task Events**, not Plan Mode or Artifacts. |
| D15 | **Artifact Links is an anchor with a recorded demotion option**, folding into the worked example. |

## Nadella quote pack

**Primary source:** *The Pragmatic Engineer* with Gergely Orosz, "Software engineering
after code becomes cheap with Satya Nadella," 2026-11-16.
- Newsletter: <https://newsletter.pragmaticengineer.com/p/software-engineering-after-code-becomes>
- YouTube: <https://www.youtube.com/watch?v=0NE89Nzfk20>
- Spotify: <https://open.spotify.com/episode/5ygCxO9NxH38Ns7ghTBDDm>
- Vault copy: `ref/blogs/software_engineering_after_code_becomes_cheap_with_satya_nadella`.
  Its source markdown has the full timestamped transcript.
- The two main passages match Substack's published transcript word for word.
  Timestamps are from the audio. Substack's transcript is auto-generated: listen
  before quoting, and keep the ellipses honest.

| Use | Timestamp | Quote |
| --- | --- | --- |
| **Best single line (Meta-Harness)** | 49:44–50:07 | "How are you making sure your context is separate from the models and you're using multiple models? Your harness is separate from the context and the models because that, I think, is the only way you can assure yourself that you can replace any model. In fact, my acid test for that is you should be able to replace any model and still hill climb on an eval that's your private eval." *(Next line: "If you can't do that, then you have to ask yourself, how are you a sovereign firm?")* |
| Lock-in, and the decision engine ≈ alias pools | 43:30–43:50 | "Everyone has a model system. In fact, it starts with even a decision engine, which says which model to use for what task. And then I have my context and memory and my action space separate from any one model. Because otherwise, you have a complete lock-in. … if you really got your harness, your model, your memory and all coupled, how would you ever get out?" |
| Own your context | 46:18 | "So you have a harness, you can use multiple models as endpoints. You can have your context layer that is completely separate, right? Your memory and context is yours then." |
| Choice over one family | 58:08–58:23 | "This idea that, oh, I'm wedded to one model family may not be true if there are choices. … Our goal is to give more choice as opposed to just one model family." |
| Intro / software factory | 15:27, 16:03 | "…one is code is gone from being input to output." / "that means specification and intent, right?" |
| Multi-provider critique | 16:43 | "How do you have the critique? There's so much to be said about having a separate model family… how do you use a critique to ensure that one model family's challenge doesn't become your challenge?" |

**Secondary sources** (primary transcripts, older):
- **Dwarkesh Podcast, "Satya Nadella — How Microsoft is preparing for AGI,"
  2025-11-12** (<https://www.dwarkesh.com/p/satya-nadella-2>). From the answer
  starting about 00:13:25:

  > "Sometimes I describe it as the cable TV of all these AI agents because I'll have,
  > essentially packaged into one subscription, Codex, Claude, Cognition stuff, anyone's
  > agents, Grok, all of them will be there. So I get one package and then I can
  > literally go issue a task and steer them so they'll all be working in their
  > independent branches. I can monitor them."

  This is close to SASE's own pitch: one cockpit over several vendors' agents, each
  in its own workspace. The same answer has "the commodity there will be models," but
  he hedges it ("time will tell"), so quote it fairly if at all.
- **No Priors × Latent Space, live at Microsoft Build, 2026-06-03**
  (<https://www.latent.space/p/satya-2026>). An earlier version of the same acid test
  (about 00:11–00:12). It shows he has held this view consistently. Its transcript has
  machine speaker labels, so tidy the wording carefully.

## Questions for Bryan

These change wording only, not structure.

1. **Agent Archive:** which restore failures have you actually hit? On apollo there
   are no revive events at all. The disclaimer should name your cases in one sentence.
2. **Mobile:** should the post say the Android app exists as a private MVP, or only
   that a mobile app is "planned"?
3. **Mentors:** is a fold into AI Slop acceptable, or do you want them presented as
   usable (the plugin-anchor alternative)?
4. **Remote Machines timing:** block P9 until `^replace-remote-machines` is done, or
   record the fold now with a pending proposed claim?

## Evidence and verification notes

- **Counts are from apollo only**, on 2026-12-08: the link index, footprint since
  2026-08-30, goals, beads, mentors, and revive log. Athena wasn't checked. Re-run them
  on publish day, as the Dec 6 census advice already says.
- **Verified directly by me:**
  - the snapshot and live album contents;
  - the schema and envelope operations (bob-cli `docs/records.md`);
  - `bob records check` is clean;
  - the `^replace-remote-machines` subtasks;
  - the vault transcript passages and timestamps;
  - the repo size and first-commit dates;
  - that `sase--agents` is public;
  - that `artifact_capture_policy.py` has no sensitivity check.
- **Verified by delegated fact-checks with file:line evidence, not re-checked line by
  line:** the artifact-link counts and broken parts, the prompt composer, LSP,
  Agents-tab, Telegram, mobile, plugin, and config facts, and the goals, mentors,
  usage-window, remote-bug, and archive-restore facts.
- **Unverified:**
  - whether `@file` captures are published to the public agents repo;
  - whether `uv tool install sase` ships the LSP binary;
  - the sase-nvim feature set beyond what the sase docs describe;
  - whether `sase artifact doctor` ever finishes.
- **Decisions consulted:** `agents-sync-publish-only`, `adapters-normalize-harnesses`,
  `corpus-before-mechanism`, `goal-ledger`, `goals-host-binds`,
  `host-owned-completion`, `handoffs-end-through-host-completion`,
  `machine-link-writes-off-primary`, `plugin-commands`.
