---
title: "Mark the SASE blog zettel as anchor, fold, or cut"
date: 2026-12-08
researcher: grk
query: "Help complete ^anchor-fold-cut on sase_blog_v1_draft"
---

# Mark the SASE blog zettel as anchor, fold, or cut

> **Research query:** Finish the work behind `sase_blog_v1_draft#^anchor-fold-cut`: mark every `sase_blog_zettel` record as anchor, fold, or cut, using the 2026-12-08 Highlights annotations, and shape the epic that will do that marking.

## Bottom line

The 73-card 2026-12-08 snapshot is already a complete triage map. Every record has a hidden 🤖 Rec note from 2026-12-07. Bryan highlighted all 73 titles and left comments on **18**. The task says an uncommented highlight means he agrees with the Rec. That splits the work cleanly:

- **55 uncommented records:** apply the Rec as written (15 anchors, 39 folds with named hosts, 1 cut).
- **18 commented records:** critique the note; disagreements become epic `decisions:` (cap 5).
- **1 extra record** (`example_bob_project_cancellation_fix`) postdates the snapshot. Mark it **anchor**. It is the worked example the 2026-12-06 triage already asked for.

Two constraints from Bryan's own notes change the Rec set more than any local host argument:

1. **There will be no other post.** The album's `later` choice is still in the schema, but this pass's title is "anchor, fold, or cut." The seven Recs that say ⏭️ Later cannot park. They must fold, cut, or (rarely) become a short new host.
2. **Marking is not dictation.** `^replace-remote-machines` is in-progress product work. It should gate the *sentence spoken in the sitting*, not the *status write* that this epic performs.

Recommended epic: **12 xlarge phases** (the user's requested size). First wave: `many-abstractions` (independent Cut) plus `easy-notes` (the 55). Then **10 annotated phases in parallel**, grouped where the notes share a host. After this epic, `seed` is 0, every fold names a host, and dictation can start from `tracks/status/anchor.md`.

Proposed v1 budget after this pass: **18 anchors** (the 15 Rec anchors + plugin short beat + Future Work close beat + the bob-cli worked example), plus folds. That sits on the playbook's 15–20 dial.

## Verified state (2026-12-08)

| Fact | Value |
| --- | --- |
| Album records | **74**, all `status: seed` |
| 261208 snapshot | **73** records / 73 highlights (`highlights_count: 73`, synced 21:22Z) |
| Records with 🤖 Rec notes | **73** (the 74th was created 2026-12-08 12:37 and has no Rec) |
| Rec mix | **15 anchor, 47 fold, 7 later, 4 cut** |
| Commented highlights | **18** (listed below) |
| Schema | `anchor` / `fold` / `later` / `cut` already exist; the playbook rename is done |
| `^anchor-fold-cut` | WIP, depends on done `^ref-sase-blog-zettel-261208` |
| `^tracks-subtracks` | **canceled** 2026-12-08; the worked-example record already exists |
| `^replace-remote-machines` | In progress (`[*]`): hide remote agents behind a flag, notification takeover, tmux jump |

Governing prior research (audited reads): `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md` (freeze, ~15–20 anchors, 4,000–6,000 words, agents never draft prose) and `research:202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook.md` (anchor = 100–300 word beat in `sase_blog_contents.md`; fold = 1–3 sentences inside a named host; host note at triage).

Governing decisions: `decisions:corpus-before-mechanism` (no new album machinery), `decisions:plugin-commands` (plugins mount `sase <name>`), `decisions:agents-sync-publish-only` (import/restore leg is gone), `decisions:goal-ledger` (goals already shipped as a Rust domain), `decisions:host-owned-completion`.

## How to read a 261208 annotation

**Reader question:** How should a 261208 highlight be marked?

**Answer:** No comment means apply the Rec. A comment is a critique, and a Later Rec is not allowed to park.

![How should a 261208 highlight be marked?](sase_blog_anchor_fold_cut_marking_epic__grk_route.png)

*Uncommented highlights apply the 2026-12-07 Rec. Commented highlights are critiqued. Recs that said Later become fold, cut, or a rare new host, because this pass does not park cards for a later post. Rendered with Mermaid CLI 12.0.0 under the Highlights PDF config (SVG 575.4 × 826 px, fit 100%).*

The Rec note lives on the zettel as a `#hide` bullet, for example:

```text
- *2026-12-07 12:57* — 🤖 **Rec: ⚓ Anchor** · ★ 5A · triage p.8 #hide
  - **Why:** …
  - **Where:** … Carries …
  - **Alt:** …   # optional
```

Vote suffixes (`5A`, `4F 1L`, `★`) are the 2026-12-06 triage swarm's counts. They are evidence, not a second vote in this epic.

## The 55 easy notes

Apply each Rec with `bob records update`. Do not draft prose. Do not invent hosts. Copy the Rec's **Where** / **Alt** into the `--note` using the playbook formula: *Fold into **[host]**, to do **[job]**.* When the Rec says "Move `section` → X", also `--set section=X` so the fold appears on the host's track page.

### Easy anchors (15)

These include the nine unanimous starter set from the playbook plus six more Recs that Bryan did not comment on.

| Stem | Rec host load |
| --- | --- |
| `sase_is_a_meta_harness` | ★ 5A. Carries model alias pools, auto-retry, CLI installs |
| `mayor_vs_cockpit` | ★ 4A 1F. Carries jobs, five YAML layers, optimal-experience rewrite |
| `why_a_tui` | ★ 3A 1F 1L. Move `what` → `tui`. First demotion candidate at checkpoint |
| `agent_control_flow` | 1A 4F. Sole macros beat. Carries alternations, wait, layers, evals |
| `glossary_and_decisions_memory_webs` | 5A. Memory lead |
| `agents_are_single_turn` | 5A. Turn lead |
| `plan_mode_is_a_gate` | 5A. Gate lead |
| `host_owned_completion` | 3A 1F 1L. Conditional on hack→asset claim rewrite |
| `the_machine_is_the_bottleneck` | 4A 1F. Workbench scarcity triad |
| `research_swarms` | ★ 5A. How-I-use lead |
| `ai_slop` | ★ 3A 2F. Carries fighting_slop |
| `sase_is_too_complex` | ★ 5A. Carries breadth_and_depth, delete_stuff |
| `out_of_tokens` | ★ 4A 1F. Close ask |
| `swes_only_build_factories_now` | ★ 4A 1C. Close thesis |
| `tree_shaker_not_a_jelly_maker` | ★ 4A 1F. Close tone |

### Easy folds (39)

Host is already on the Rec. Section moves that easy-notes must apply:

| Stem | New `section` |
| --- | --- |
| `agent_cli_installs_and_updates`, `auto_retry_agent_failure` | `what` |
| `model_alias_pools` | `what` |
| `audited_artifact_reads`, `memory_and_docs_are_the_same` | `memory` |
| `beads_and_birds`, `plans_that_scale`, `the_auto_directive` | `gate` |
| `breadth_and_depth`, `delete_stuff` | `not_ready` |
| `evals` | `macros` |
| `five_layers_of_yaml`, `jobs_are_deterministic` | `what` |
| `multi_provider_swarms`, `what_came_before` | `how_i_use_sase` |
| `optimal_experience_not_optimal_performance` | `what` |
| `recursive_sase_improvement` | `close` |
| `finalizers` | `project` |
| `agents_launch_agents` | `turn` |
| `why_a_tui` (anchor) | `tui` |

`inspired_by_the_sase_paper` and `swes_build_the_software_factory` fold into the intro frame of `sase_blog_contents` (not a zettel host). Keep `section: intro`. Apply the Rec's **Fix** on the paper card while marking: "named after and shaped by," plus the Secure Access Service Edge disambiguation.

`the_auto_directive` Rec postdates the 2026-12-06 triage. Fold into `plan_mode_is_a_gate` after the who-answers-checkpoint sentence. Leave `[VERIFY: 76% → 0–4% human %auto]` in the note; do not publish that number from this epic.

`host_owned_completion` stays an anchor. If its hack→asset rewrite is refused at dictation, the Rec's Alt folds it into `agents_are_single_turn`. That Alt is a checkpoint move, not a marking move.

### Easy cut (1)

`implemented_before_the_codex_app` — Rec ✂️ Cut (~5C). No comment. Cut.

### Extra card on easy-notes (not in the 73)

`example_bob_project_cancellation_fix` — created 2026-12-08, claim still a placeholder. The 2026-12-06 triage's NEW record said create it at `status: anchor`. The canceled `^tracks-subtracks` task was the old path to the same card. Mark **anchor**, `section: how_i_use_sase`, and put the proposed claim from its own notes into `claim:`:

> Retiring the 35 stalled tasks that blocked this post took boring coordination machinery, not a clever prompt: a five-model research swarm caught the design traps, a plan gate set my boundaries, three rival providers built the fix in seven hours, and a fourth landed it by fixing the five defects they left behind.

## Critiques of the 18 commented notes

Agree with Bryan unless a row says **Disagree**. Disagreements are the five epic decisions below.

### 1. `sase_is_many_abstractions` — Rec ✂️ Cut (5C)

**Bryan:** Make a new top-level section with no parent, sit it after `what`, keep this claim as a transition record in `what`, and reparent every current child of `what` onto the new empty section.

**Disagree.** Cut the record. Put one transition sentence in the spine. Do not add an empty section choice.

The Rec is right that this card is table-of-contents glue, not a disputable claim. An empty parent section with no records fights `walk_by: section` and the track pages. Reparenting `macros`, `gate`, `tui`, and the rest is album-schema work the freeze report already forbade (`decisions:corpus-before-mechanism` by analogy; the v1 report's "no new schema fields"). A heading in `sase_blog_contents.md` can introduce the tour without a zettel.

Decision `tour-section`, default `cut`.

### 2. `the_prompt_composer` — Rec ⏭️ Later

**Bryan:** No. Keep it, update the record with the composer features, move it to TUI and Telegram, mention macro LSP / sase-nvim.

**Agree** that Later is the wrong bucket. **Do not** make it an anchor. The current claim is a joke ("Maybe too much time?"), not an assertion a reader can dispute. Fold into `why_a_tui` as the "I polished the prompt bar" example (placeholders, `g<`, LSP). Rewrite `claim:` while marking so the fold has a real sentence. Move `section` → `tui`.

### 3. `microsoft_ceo_thinks_model_agnostic_architecture_is_good` — Rec ✂️ Cut (5C), Alt 📎 Fold into meta-harness once a quote exists

**Bryan:** Take the Alt. Search hard for quotes.

**Agree.** The Rec called it a TODO, not a claim. The quotes exist; the Alt now fires. Fold into `sase_is_a_meta_harness` as proof/citation. Rewrite `claim:` to a real assertion. Primary source is already in the library (finished): [[ref/blogs/software_engineering_after_code_becomes_cheap_with_satya_nadella]] (Pragmatic Engineer, 2026-11-16). Usable lines from that transcript:

- 43:23: "if you really got your harness, your model, your memory and all coupled how would you ever get out?"
- 49:42: "my acid test for that is you should be able to replace any model and still hill climb on an eval that's your private eval. If you can't do that, then you have to ask yourself, how are you a sovereign firm?"
- 46:21: "You can have your context layer that is completely separate, right? Your memory and context is yours then."

Secondary, not in the library, from Nadella on CNN *Fareed Zakaria GPS* (2026-07-26), as quoted by Superintelligence News:

> "By keeping the harness separate from the model and the context and memory separate from the model, you absolutely can use multiple models for what they're great at. At the same time, any one model can go away, and you can still continue to be in control of your own destiny."

The CNN line is the closest match to SASE-as-meta-harness. Prefer the Pragmatic Engineer transcript for the post (already captured, already linked from the zettel). Use the CNN line only if Bryan captures it first (`bob ref create` of the interview), because this epic must not put an uncaptured quote in the album.

Phase `nadella-quote` writes the fold note, the rewritten claim, and the two transcript citations. It does not paste the quote into `sase_blog_contents.md`.

### 4. `usage_limits_and_api_costs` — Rec 📎 Fold → `the_machine_is_the_bottleneck` (4F 1L)

**Bryan:** Fold into "SASE Is a Meta-Harness" instead.

**Disagree.** Keep the Rec host.

Meta-harness is "we wrap CLIs, not model APIs." Usage/cost is the scarcity-triad clause (tokens cap the month) that the machine-bottleneck Rec already carries: `usage_limits`, `one_workspace`, `every_command_is_a_record`, `remote_machines`. Auto-retry and installs already fold into meta-harness as the chore list. Putting cost on meta-harness mixes two beats. Move `section` → `project`.

Decision `usage-limits-host`, default `machine`.

### 5. `artifact_links` — Rec ⏭️ Later

**Bryan:** Rewrite to the parts that work (links to/from plan files and agent sidecar files). Add a disclaimer for unused, broken, or half-implemented link types.

**Agree** Later is dead. Fold into `plan_mode_is_a_gate` (the heaviest host already carrying plans/beads). Job: one working example plus a one-line disclaimer. Do not make it an anchor; the claim still says "immature." Move `section` → `gate`.

### 6. `bead_lifecycle` — Rec ⏭️ Later

**Bryan:** There will be no other post. Keep it and fold it wherever beads are discussed, as a disclaimer / future-work note.

**Agree.** Do not fold into `research_swarms`. Host: the new Future Work close beat (see notes 14–16). One sentence: triage/lifecycle is not designed for v2 yet. Move `section` → `close`.

### 7. `repos_vs_directories` — Rec ⏭️ Later

**Bryan:** Important design decision. Fold it somewhere.

**Agree.** Fold into `the_machine_is_the_bottleneck` next to `one_workspace_per_agent` (isolation vs infra cost, sidecar vs directory). Not an anchor. Move `section` → `project`.

### 8. `monorepo_tools_are_trending` — Rec ✂️ Cut (4C 1L)

**Bryan:** Future work or conclusion. Emphasize VCS-agnostic scaling, because agent coding makes small projects large fast.

**Mostly agree with the Rec.** Cut the "trending" forecast; it sits beside a polyrepo design. Salvage one VCS-agnostic scaling clause into `out_of_tokens` or `tree_shaker_not_a_jelly_maker`. That salvage is a fold note on the cut card, not a keep.

### 9. `everything_is_a_plugin` — Rec ⏭️ Later

**Bryan:** Talk about the plugin architecture. Users need `sase-github` as a practical matter. There is not going to be another blog post.

**Agree** it cannot be Later. **Promote to a short anchor** in `automation` (~120 words), because it will host Telegram, mentors, and the GitHub required-plugin clause. Fold-only into `why_a_tui` overloads a beat the Rec already marks as the first demotion candidate.

`decisions:plugin-commands` is the one-sentence mechanism: plugins mount `sase <name>`. Name `sase-github` as the required VCS plugin. Telegram is the pocket cockpit with a dedicated-app disclaimer (see decks).

Decision `plugin-weight`, default `short-anchor`.

### 10. `mentors` — Rec ⏭️ Later (zero recorded runs in 98 days)

**Bryan:** Mention somewhere, with a major warning.

**Agree.** Fold into the plugin short anchor. The warning *is* the zero-runs fact. Not an anchor, not Later.

### 11. `decks_cards_and_blocks` — Rec ⏭️ Later

**Bryan:** Zoom through the coolest Agents-tab features (decks/cards/blocks probably qualify). Mention sase-telegram, and say it is not ideal; a dedicated mobile app is preferred and planned. (The 2026-12-06 note on the record, not the 261208 comment, already says discuss `z` keymap folding.)

**Agree.** Fold into `why_a_tui`: Agents-tab drilldown as the "coolest features" pass. The 2026-12-06 note on the same record already says discuss folding via the `z` keymap; keep that in this fold. Telegram is one clause with the dedicated-app disclaimer. Move `section` → `tui`. If `plugin-weight` is the short-anchor path, put the Telegram clause on the plugin beat so `why_a_tui` stays short.

### 12. `types_of_tokens` — Rec 📎 Fold → `research_swarms` (split), Alt ✂️ Cut

**Bryan:** We can probably just cut this, right?

**Agree with Cut.** The claim is a taxonomy, not a dispute. The Rec already offered Cut if there is no per-type difference. There isn't one that earns a sentence in the swarm ladder.

### 13. `agent_archive` — Rec 📎 Fold → `agents_are_single_turn` (2C 3L), Alt ✂️ Cut (publish-only)

**Bryan:** Fold as recommended, add a disclaimer that restore does not work correctly in many cases.

**Agree.** Fold + disclaimer. Strengthen the disclaimer with `decisions:agents-sync-publish-only`: cross-user restore is not coming back through the deleted import leg. Move `section` → `turn`.

### 14. `bob_task_events` — Rec 📎 Fold → `research_swarms`, Alt ⏭️ Later

**Bryan:** Important future direction. Many recent launches are "work this Obsidian task." Beads + auto-launch would close that loop. Folding into Research Swarms is the wrong host. Maybe a Future Work anchor in the conclusion.

**Agree with Bryan against the Rec host.** Research swarms is the critique-loop ladder. Bob-task → bead → auto-launch is a different claim. Host: one short **Future Work** close anchor (not the old 10-card `future` section). The 2026-12-06 triage said "Future Work earns no beats" because ten records read as a roadmap from someone whose close says they are out of tokens. One ~150-word close beat that hosts four related wishes is not that dump.

### 15. `files_not_tracked_by_a_vcs` — Rec 📎 Fold → `host_owned_completion`

**Bryan:** Mention next to / in whatever prose we add for Bob Task Events.

**Agree.** Same Future Work host. The Rec's host (host-owned completion) is the commit/finalizer safety story. Vault snapshots are the Bob-task story. Note the partial ship: explicit `sase artifact create` already snapshots files; the missing piece is vault/private files with access control. Move `section` → `close`.

### 16. `goals` — Rec 📎 Fold → `research_swarms` or `out_of_tokens`, Alt ⏭️ Later

**Bryan:** Maybe the same Future Work close anchor.

**Agree.** Same host. Do not treat goals as vapor: `decisions:goal-ledger` already shipped the Rust domain. The remaining wish is the span (a question to a months-long project) and host-binding UX (`decisions:goals-host-binds`). One closing question, not a "we should invent goals" sentence. Move `section` → `close`.

### 17. `interfaces` — Rec 📎 Fold → `sase_is_a_meta_harness` (one closing question)

**Bryan:** Thinking of dropping it. Think hard before agreeing.

**Disagree with dropping.** Keep the Rec: one hedged question inside meta-harness. The 2026-12-06 note on the card is a lived episode (CLI interface built in haste; maybe Anthropic Managed Agents). That is exactly the "adapter tax" honesty the meta-harness Rec wants. Dropping it loses the only admission that wrapping CLIs includes wrapping a messy interface. If the meta-harness beat is already full at the checkpoint, then cut. Marking should fold.

Decision `interfaces`, default `fold-question`.

### 18. `remote_machines` — Rec 📎 Fold → `the_machine_is_the_bottleneck` (4F 1L)

**Bryan:** Agree, but complete `sase.md#^replace-remote-machines` before the blog post.

**Agree with the fold. Disagree that this epic waits on that task.** Marking writes `status: fold` and a host note. Dictation of the clause should describe the post-replace design (flag-hidden remotes, notification takeover, tmux jump) and can wait on the Bob task. Blocking 12 xlarge phases on unfinished product work repeats the pre-blog trap the v1 report already killed. Move `section` → `project`. Add `[VERIFY: post-replace remote UX]` on the fold note.

Decision `remote-mark-now`, default `mark-now`.

## Where the seven Later recs go

**Reader question:** Where do the seven Later recs go if there is no other post?

**Answer:** They land in this post as folds, except the plugin card, which earns a short host.

![Where do the seven Later recs go if there is no other post?](sase_blog_anchor_fold_cut_marking_epic__grk_later.png)

*Later is off for this pass. Composer and decks fold into Why a TUI; GitHub, Telegram, and mentors land on a short plugin anchor; working artifact links fold into Plan Mode; sidecar vs directory folds into the machine-bottleneck beat; bead lifecycle is a Future Work close caveat. Rendered with Mermaid CLI 12.0.0 (SVG 547.1 × 462 px, fit 100%).*

## Epic to propose

Author `sase_plan_sase_blog_anchor_fold_cut.md` as `tier: epic`, then `sase plan validate` / `sase plan propose`. The user's task asked for xlarge phases; `sase_sizes.md` says xlarge is rare because the worker plans before implementing. That is the right shape here: easy-notes is 55 mechanical updates plus section moves, and each annotated cluster has to encode a critique as a host note.

**Reader question:** Which marking phases can run in parallel?

**Answer:** `many-abstractions` and `easy-notes` start together. The ten annotated phases wait only on `easy-notes`, then run in parallel.

![Which marking phases can run in parallel?](sase_blog_anchor_fold_cut_marking_epic__grk_epic.png)

*First wave marks the uncommented Recs and independently cuts the TOC-glue card. After hosts exist, ten annotated xlarge phases run in parallel. Rendered with Mermaid CLI 12.0.0 (SVG 530.8 × 403 px, fit 100%).*

Each phase `description` must start with that phase's slug and `: ` (bead convention, for example `easy-notes: Apply Recs on the 55 uncommented 261208 highlights.`). Dependencies may only name earlier phases. Honor the requested `xlarge` size: each worker plans before marking. The parent epic already holds the marking table, so those nested plans should be short execution plans, not a second research pass. The authored plan also needs a `> [!decision] <id>` callout for every decision or validation warns.

```yaml
tier: epic
title: Mark sase_blog_zettel as anchor, fold, or cut
goal: Every sase_blog_zettel record is anchor, fold, or cut; every fold names a host; seed count is 0
phases:
  - id: many-abstractions
    title: Cut SASE is many abstractions; no new section
    description: "many-abstractions: Cut the TOC-glue card; spine sentence only; no new section."
    depends_on: []
    size: xlarge
  - id: easy-notes
    title: Apply Recs on the 55 uncommented 261208 highlights
    description: "easy-notes: Apply Recs on the 55 uncommented highlights plus the bob-cli example card."
    depends_on: []
    size: xlarge
  - id: later-surfaces
    title: One-post routing for plugin, TUI, composer, mentors
    description: "later-surfaces: Route plugin, composer, mentors, and decks off Later into this post."
    depends_on: [easy-notes]
    size: xlarge
  - id: future-work
    title: Future Work close beat for Bob tasks, files, goals, beads
    description: "future-work: One close beat hosts Bob tasks, untracked files, goals, and bead lifecycle."
    depends_on: [easy-notes]
    size: xlarge
  - id: artifact-arch
    title: Fold working artifact links and repos-vs-directories
    description: "artifact-arch: Fold working plan/agent links into Plan Mode; sidecar vs directory into the machine beat."
    depends_on: [easy-notes]
    size: xlarge
  - id: nadella-quote
    title: Fold Nadella quotes into the meta-harness beat
    description: "nadella-quote: Fold the Pragmatic Engineer Nadella quotes into the meta-harness beat."
    depends_on: [easy-notes]
    size: xlarge
  - id: usage-limits
    title: Fold usage limits into the machine-bottleneck beat
    description: "usage-limits: Fold usage limits into the machine-bottleneck beat, not meta-harness."
    depends_on: [easy-notes]
    size: xlarge
  - id: monorepo-forecast
    title: Cut the monorepo forecast; salvage a VCS-agnostic clause
    description: "monorepo-forecast: Cut the trending-monorepo forecast; salvage one VCS-agnostic clause."
    depends_on: [easy-notes]
    size: xlarge
  - id: agent-archive
    title: Fold agent archive with a restore disclaimer
    description: "agent-archive: Fold agent archive into single-turn with a restore/publish-only disclaimer."
    depends_on: [easy-notes]
    size: xlarge
  - id: remote-machines
    title: Fold remote machines now; gate dictation on the replace task
    description: "remote-machines: Mark fold now; leave ^replace-remote-machines as a dictation VERIFY tag."
    depends_on: [easy-notes]
    size: xlarge
  - id: types-of-tokens
    title: Cut types of tokens
    description: "types-of-tokens: Cut the token-type taxonomy; no per-type difference earns a swarm sentence."
    depends_on: [easy-notes]
    size: xlarge
  - id: interfaces
    title: Fold interfaces as one meta-harness question
    description: "interfaces: Fold interfaces as one hedged question inside the meta-harness beat."
    depends_on: [easy-notes]
    size: xlarge
```

`artifact-arch` covers the two commented `plan`-section Later cards: `artifact_links` (fold into Plan Mode) and `repos_vs_directories` (fold into the machine-bottleneck beat). They share the "parked for an architecture post" Rec, which this pass cannot honor.

### Five plan decisions (disagreements with Bryan)

Plan format allows at most five. These are the disagreements; agreements live in phase bodies.

```yaml
decisions:
  tour-section:
    ask: Cut "SASE is many abstractions" and use a spine sentence instead of a new empty album section?
    default: true
    why: The card is TOC glue; an empty parent breaks walk_by and repeats freeze-forbidden schema work.
  usage-limits-host:
    ask: Which host should "Usage Limits and API Costs" fold into?
    choices:
      machine: Fold into The Machine Is the Bottleneck (scarcity triad)
      meta: Fold into SASE Is a Meta-Harness (Bryan's note)
    default: machine
    why: Cost is the month-cap clause the machine beat already carries; meta-harness hosts the CLI chores.
  plugin-weight:
    ask: Should "Everything is a Plugin" become a short automation anchor?
    default: true
    why: It hosts GitHub, Telegram, and mentors; Why a TUI is already the first demotion candidate.
  interfaces:
    ask: Keep "Interfaces" as one closing question inside the meta-harness beat?
    default: true
    why: The hasty CLI is the adapter-tax admission; dropping it loses that lived episode.
  remote-mark-now:
    ask: Mark Remote Machines as fold in this epic, and leave ^replace-remote-machines as a dictation VERIFY tag?
    default: true
    why: This epic writes statuses, not prose; waiting on product work recreates the pre-blog gate.
```

Boolean `true` means do the work as asked. `plugin-weight: true` is the short-anchor path. The plan body should include these callouts:

```markdown
> [!decision] tour-section Cut the card and use a spine sentence.

> [!decision] tour-section = no Add an empty parent section after what.

> [!decision] usage-limits-host = machine Fold into The Machine Is the Bottleneck.

> [!decision] usage-limits-host = meta Fold into SASE Is a Meta-Harness.

> [!decision] plugin-weight Promote Everything is a Plugin to a short automation anchor.

> [!decision] plugin-weight = no Fold plugins into Why a TUI.

> [!decision] interfaces Keep Interfaces as one closing question in the meta-harness beat.

> [!decision] interfaces = no Drop Interfaces.

> [!decision] remote-mark-now Mark Remote Machines fold now; VERIFY the replace task at dictation.

> [!decision] remote-mark-now = no Wait on ^replace-remote-machines before marking.
```

### Mechanical recipe (easy-notes)

Dry-run every write. Then `bob albums sync` once at the end of the phase (not per card).

```bash
bob records update zettel plan_gates_have_five_outcomes \
  --set status=fold \
  --note "Fold into [[sase_blog_zettel/plan_mode_is_a_gate]], to do the inline five-outcomes example after anatomy." \
  -d
```

With a section move:

```bash
bob records update zettel what_came_before \
  --set status=fold \
  --set section=how_i_use_sase \
  --note "Fold into [[sase_blog_zettel/research_swarms]], to do the tmux-to-swarms ladder." \
  -d
```

Do not edit `## Draft` sections. Do not touch `sase_blog_contents.md` except the two intro-frame folds' notes pointing at it. Land checks: `seed` count 0; every `fold` note names a `[[sase_blog_zettel/...]]` host; `later` count 0.

### What this epic must not do

- Dictate beats into `sase_blog_contents.md`.
- Create new album fields or a new section choice (unless `tour-section` is flipped).
- Wait on `^replace-remote-machines`, `^put-date-calendar`, or pre-blog riders.
- Reopen `^tracks-subtracks`.
- Resolve `agent_hijack` vs `delete_stuff` (easy-notes applies both Recs: hijack folds into single-turn, delete_stuff folds into too-complex). That contradiction is a dictation checkpoint, already listed in the v1 report.

## Recommended marking table (annotated 18 + extra)

| Stem | Rec | This report | Host / note |
| --- | --- | --- | --- |
| `sase_is_many_abstractions` | Cut | **Cut** | Spine sentence only |
| `the_prompt_composer` | Later | **Fold** | `why_a_tui`; rewrite claim; section `tui` |
| `microsoft_ceo_…` | Cut (Alt fold) | **Fold** | `sase_is_a_meta_harness`; transcript quotes |
| `usage_limits_and_api_costs` | Fold → machine | **Fold → machine** | Disagree with meta-harness host |
| `artifact_links` | Later | **Fold** | `plan_mode_is_a_gate` + broken-parts disclaimer |
| `bead_lifecycle` | Later | **Fold** | New Future Work close beat |
| `repos_vs_directories` | Later | **Fold** | `the_machine_is_the_bottleneck` |
| `monorepo_tools_are_trending` | Cut | **Cut** | Salvage one VCS-agnostic clause on a close anchor |
| `everything_is_a_plugin` | Later | **Anchor** (short) | Hosts GitHub, Telegram, mentors |
| `mentors` | Later | **Fold** | Plugin short anchor, zero-runs warning |
| `decks_cards_and_blocks` | Later | **Fold** | `why_a_tui` (plus `z` from the 2026-12-06 note); Telegram on plugin beat |
| `types_of_tokens` | Fold (Alt cut) | **Cut** | |
| `agent_archive` | Fold | **Fold** | `agents_are_single_turn` + restore/publish-only disclaimer |
| `bob_task_events` | Fold → swarms | **Fold** | Future Work close beat, not swarms |
| `files_not_tracked_by_a_vcs` | Fold → completion | **Fold** | Same Future Work beat |
| `goals` | Fold → swarms | **Fold** | Same Future Work beat; ledger already shipped |
| `interfaces` | Fold → meta | **Fold** | One question in meta-harness; do not drop |
| `remote_machines` | Fold → machine | **Fold** | Mark now; `[VERIFY]` replace-remote-machines |
| `example_bob_project_cancellation_fix` | none | **Anchor** | How I use SASE worked example |

## Appendix: easy-notes table (55 uncommented Recs)

`easy-notes` applies this table, then marks `example_bob_project_cancellation_fix` as **anchor** (`section: how_i_use_sase`, proposed claim from its 2026-12-08 note). The `memory` stem is the record titled "AGENTS.md Files are Not Enough". `keep` means leave `section` unchanged.

| Stem | Mark | Host | Section |
| --- | --- | --- | --- |
| `a_gate_is_an_or_of_ands` | fold | `plan_mode_is_a_gate` | keep |
| `a_gate_never_blocks_an_agent` | fold | `plan_mode_is_a_gate` | keep |
| `agent_cli_installs_and_updates` | fold | `sase_is_a_meta_harness` | what |
| `agent_control_flow` | anchor | — | keep |
| `agent_hijack` | fold | `agents_are_single_turn` | keep |
| `agents_are_single_turn` | anchor | — | keep |
| `agents_launch_agents` | fold | `agents_are_single_turn` | turn |
| `ai_slop` | anchor | — | keep |
| `alternations` | fold | `agent_control_flow` | keep |
| `areas_of_responsibility` | fold | `research_swarms` | keep |
| `audited_artifact_reads` | fold | `glossary_and_decisions_memory_webs` | memory |
| `auto_retry_agent_failure` | fold | `sase_is_a_meta_harness` | what |
| `beads_and_birds` | fold | `plan_mode_is_a_gate` | gate |
| `breadth_and_depth` | fold | `sase_is_too_complex` | not_ready |
| `commit_tags` | fold | `host_owned_completion` | keep |
| `delete_stuff` | fold | `sase_is_too_complex` | not_ready |
| `evals` | fold | `agent_control_flow` | macros |
| `every_command_is_a_record` | fold | `the_machine_is_the_bottleneck` | keep |
| `fighting_slop` | fold | `ai_slop` | keep |
| `finalizers` | fold | `host_owned_completion` | project |
| `five_layers_of_yaml` | fold | `mayor_vs_cockpit` | what |
| `gate_answers_carry_inputs` | fold | `plan_mode_is_a_gate` | keep |
| `glossary_and_decisions_memory_webs` | anchor | — | keep |
| `host_owned_completion` | anchor | — | keep |
| `implemented_before_the_codex_app` | cut | — | keep |
| `inspired_by_the_sase_paper` | fold | intro frame of `sase_blog_contents` | keep |
| `jobs_are_deterministic` | fold | `mayor_vs_cockpit` | what |
| `layers_of_prompt_management` | fold | `agent_control_flow` | keep |
| `mayor_vs_cockpit` | anchor | — | keep |
| `memory` | fold | `glossary_and_decisions_memory_webs` | keep |
| `memory_and_docs_are_the_same` | fold | `glossary_and_decisions_memory_webs` | memory |
| `model_alias_pools` | fold | `sase_is_a_meta_harness` | what |
| `multi_provider_swarms` | fold | `research_swarms` | how_i_use_sase |
| `one_workspace_per_agent` | fold | `the_machine_is_the_bottleneck` | keep |
| `optimal_experience_not_optimal_performance` | fold | `mayor_vs_cockpit` | what |
| `out_of_tokens` | anchor | — | keep |
| `plan_gates_have_five_outcomes` | fold | `plan_mode_is_a_gate` | keep |
| `plan_mode_is_a_gate` | anchor | — | keep |
| `plans_that_scale` | fold | `plan_mode_is_a_gate` | gate |
| `recursive_sase_improvement` | fold | `swes_only_build_factories_now` | close |
| `research_swarms` | anchor | — | keep |
| `sase_is_a_meta_harness` | anchor | — | keep |
| `sase_is_too_complex` | anchor | — | keep |
| `skills_should_be_procedural_memories` | fold | `glossary_and_decisions_memory_webs` | keep |
| `subagents_are_not_enough` | fold | `agents_are_single_turn` | keep |
| `swes_build_the_software_factory` | fold | intro frame of `sase_blog_contents` | keep |
| `swes_only_build_factories_now` | anchor | — | keep |
| `the_auto_directive` | fold | `plan_mode_is_a_gate` | gate |
| `the_fork_macro` | fold | `agents_are_single_turn` | keep |
| `the_machine_is_the_bottleneck` | anchor | — | keep |
| `the_wait_directive` | fold | `agent_control_flow` | keep |
| `tree_shaker_not_a_jelly_maker` | anchor | — | keep |
| `turn_session_clan_tribe` | fold | `agents_are_single_turn` | keep |
| `what_came_before` | fold | `research_swarms` | how_i_use_sase |
| `why_a_tui` | anchor | — | tui |

Fold notes use the playbook formula *Fold into **[host]**, to do **[job]**.* Copy **Where** from the Rec. For `inspired_by_the_sase_paper`, also apply the Rec **Fix**: "named after and shaped by," plus the Secure Access Service Edge disambiguation.

## Sources

- `~/bob/sase_blog_v1_draft.md` `^anchor-fold-cut` and `^ref-sase-blog-zettel-261208`
- `~/bob/ref/notes/sase_blog_zettel_261208.md` (73 highlights, 18 comments)
- `~/bob/sase_blog_zettel.md` plus every record's 🤖 Rec note
- `~/bob/sase.md` `^replace-remote-machines`
- Audited `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`
- Audited `research:202612/sase_blog_anchor_fold_playbook/sase_blog_anchor_fold_playbook.md`
- Audited `roster:decisions`; strands `plugin-commands`, `agents-sync-publish-only`, `goal-ledger`, `size-alias-effort-ladder`, `machine-link-writes-off-primary`
- `sase/memory/sase_sizes.md`, `sase_beads.md`, `docs/reference/work-units/plan-format.md` (max five decisions; unique phase slugs; `depends_on` only earlier phases)
- Nadella: [[ref/blogs/software_engineering_after_code_becomes_cheap_with_satya_nadella]] transcript (in library, finished); CNN *Fareed Zakaria GPS* 2026-07-26 via Superintelligence News (not in library)

Library check: 1 of 4 Nadella candidates already in your library (1 finished). The Pragmatic Engineer episode is enough for the fold. Capture the CNN interview before quoting it in the post.
