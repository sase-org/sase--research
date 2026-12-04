# The SASE blog zettel album is a claim inventory, not yet a post

Researcher: `research.7p.grk` (independent). Written 2026-12-04 from the Bob album
`~/bob/sase_blog_zettel/` (65 record notes, all `status: seed`), the album note
`~/bob/sase_blog_zettel.md`, the outline `~/bob/sase_blog_contents.md`, the project
notes `~/bob/sase_blog.md` and `~/bob/sase_blog_drafts.md`, bob-cli glossary strands
for albums and records, SASE glossary and decision records, and live SASE source
(`pyproject.toml`, `src/sase/plugins/inventory.py`, `docs/reference/integrations/plugins.md`,
`src/sase/default_config.yml`, `src/sase/macros/skills/sase_run.md`). I did not read
peer swarm reports.

**Question.** Is the planned SASE blog content — the 65 zettel claims and the outline
that points at them — ready to write from, and what should change first?

**Short answer.** No. The album is a healthy Bob record collection with a working
schema, tracks, and walk. It is not a draft. Every zettel is still `seed`; the
draft-or-cut project is blocked; four of this week's strongest records are missing
from the outline; Future Work names several things SASE already does; and the middle
of the post is still a ten-stop feature catalog that restages the July 2026 launch
post. Freeze new seeds. Unblock cutting. Pick a spine of three jobs and one worked
example, then promote maybe fifteen records to `draft` / `ready` and send the rest
to `later` or `cut`.

Governing decisions: `decisions:single-turn-agents` and
`decisions:handoffs-end-through-host-completion` (the turn/gate/finalizer cluster),
`decisions:gates-never-block` (partly superseded: creating a gate now stages a
handoff), `decisions:host-owned-completion`, `decisions:plugin-commands`,
`decisions:record-before-admit` and
`decisions:triage-annotates-does-not-change-exit-codes` (ToolRuns),
`decisions:goal-ledger` (goals already exist), `decisions:size-alias-effort-ladder`
(model alias pools already exist), `decisions:memory-webs` and
`decisions:readable-agents-md` (memory), `decisions:corpus-before-mechanism` (do not
invent retrieval the post does not need), `decisions:adapters-normalize-harnesses`
(meta-harness claim). Bob-cli glossary: `glossary:album-note`,
`glossary:record-note`, `glossary:album-track`, `glossary:record-card`.

---

## 1. What this corpus is

Bryan is writing claims as Bob **record notes** in an **album**, not as a prose
draft. That distinction matters.

An [album note](glossary:album-note) is a root-level vault note with
`type: "[[album]]"` that owns one record schema and one folder. Its stem is the
folder name and the capture route. `~/bob/sase_blog_zettel.md` is that album:

- `noun: zettel`, `label: Zettel`
- required fields: `status`, `claim`, `section`
- `dated_notes: true`
- `walk_by: section`, `index_group_by: section`
- status choices: seed → draft → ready → placed, plus later and cut
- fourteen section choices that already encode the post outline

A [record note](glossary:record-note) is one durable item in that folder, with
`type: "[[record]]"` and `parent` pointing at the album. Schema fields hold facts;
optional `## Notes` bullets hold observations. Album sync owns the walk line on
the first body line. Capture is `Name @sase_blog_zettel/`.

[Album tracks](glossary:album-track) are generated, Bob-owned pages at
`sase_blog_zettel/tracks/<field>/<key>.md`. This album tracks both `section` and
`status`. Every choice gets a page even when no record matches it, which is why
`tracks/status/draft.md`, `ready.md`, `placed.md`, `later.md`, and `cut.md` exist
as empty teaching pages.

That is the right tool for this job. One claim per record, a status that can
leave Seed, a section that is the post's skeleton, tracks that let Bryan walk the
outline or the editorial queue. The album summary even states the contract:
"Topic-sized pieces of my SASE posts, one claim per record, in my own voice."

The failure is not the tool. The failure is that the tool's editorial half has
never been used.

---

## 2. The album is working; the editorial machine is not

Counts as of 2026-12-04:

| Bucket | Count |
| --- | ---: |
| Record notes | 65 |
| `status: seed` | 65 |
| draft / ready / placed / later / cut | 0 |
| Section tracks with records | 14 / 14 |
| Status tracks with records | 1 / 6 (seed only) |
| Outline links in `sase_blog_contents.md` | 61 |
| Album records missing from the outline | 4 |
| Draft-or-cut tasks in `sase_blog_drafts` | 28 of 65 records |
| Those draft-or-cut tasks that are unblocked | 0 |

The status field is the writing pipeline. Seed means "I might say this." Draft
means "here is the paragraph." Ready means "this can go in." Placed means "it
is in the post." Later and Cut are how a 65-claim inventory becomes a post.
Nothing has left Seed.

The project `sase_blog_drafts` was supposed to do that work: "Cut or draft all
records in the sase_blog_zettel album." It currently has 35 blocked tasks, many
already rotten from repeated keeps, and it does not even mention 37 of the 65
records — including this week's hijack, wait, alternations, and mentors records,
and the whole conclusion. A Next task on `sase_blog` is "Delete or re-wire
sase_blog_drafts." Until that is decided, adding seeds is cheaper than cutting
them, so the album grows.

```mermaid
---
title: "Where are the 65 zettels in the writing pipeline?"
accTitle: "Blog zettel editorial pipeline"
accDescr: "All 65 records remain in Seed. The draft-or-cut project is blocked, so nothing has moved to Draft, Ready, Placed, Later, or Cut."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 220
---
flowchart TD
  SEED["`**Seed**<br/>65 zettels`"]
  BLOCK{{"`**Can draft-or-cut run?**`"}}
  DRAFT["`**Draft**<br/>empty`"]
  READY["`**Ready**<br/>empty`"]
  PLACED["`**Placed**<br/>in the post`"]
  PARK["`**Later or Cut**`"]
  SEED ==> BLOCK
  BLOCK -->|"No: 35 blocked tasks"| SEED
  BLOCK -.->|"If unblocked"| DRAFT
  DRAFT -.-> READY
  READY -.-> PLACED
  READY -.-> PARK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class SEED focus
  class BLOCK decision
  class DRAFT muted
  class DRAFT proposed
  class READY muted
  class READY proposed
  class PLACED muted
  class PLACED proposed
  class PARK muted
  class PARK proposed
```

**Figure 1.** Where are the 65 zettels in the writing pipeline?

All 65 records still sit in Seed. The draft-or-cut project is blocked, so the
intended path through Draft, Ready, and Placed has never carried a single zettel.
Rendered size: 450.7 × 740 px; fit scale: 100.0%. Mermaid CLI 12.0.0.

![Editorial pipeline with all 65 zettels remaining in Seed](figure_pipeline.png)

The outline file is also behind the album. `sase_blog_contents.md` still splits
Services and Plugins, still has `TODO` under every heading, and omits four
records that already have sections in the album:

- `alternations` and `the_wait_directive` (macros)
- `agent_hijack` (turn)
- `mentors` (config / services / plugins)

Those four are among the most distinctive claims in the set. A Next task already
exists to reconcile the contents file and another to merge Service and Plugins
into Configuration — work the album schema has already done under
`automation: ⚙️ Config + Services + Plugins`. The outline is the document a
writer would actually follow. It is stale.

---

## 3. Three jobs, sixty-five seeds

The contents file's summary is the post's contract:

> Why I built SASE, my open-source meta-harness for coding agents, what it can
> do, and why it still isn't ready.

That is three jobs:

1. **Why** — pride, the software factory, the Hassan et al. paper, the tmux era.
2. **What** — a small set of distinctive shipped ideas, shown rather than listed.
3. **Not ready** — complexity, slop, the tree-shaker frame, an honest close.

The album currently allocates 65 seeds as if all three jobs were a catalog:

| Section | Records | Job |
| --- | ---: | --- |
| Intro | 3 | Why |
| What is SASE? | 6 | Why / What |
| Prompt language | 6 | What |
| Agent CLIs | 4 | What |
| Memory | 3 | What |
| Turn < Session < Clan < Tribe | 8 | What |
| Gates | 2 | What |
| Artifacts | 6 | What |
| VCS | 4 | What |
| Tools + Compute | 2 | What |
| Config + Services + Plugins | 3 | What |
| How I use SASE | 2 | What (should be the spine) |
| Why SASE is still NOT ready? | 3 | Not ready |
| Future Work | 9 | overflow |
| Conclusion | 4 | Why / Not ready |

Forty-four records sit in the What tour. Two sit in How I use SASE. Nine sit in
Future Work, several of them describing shipped behavior. That ratio will produce
a reference manual with a personal preface, not the essay the summary promises.

A 65-claim tour at even 120 words each is already ~8,000 words before connective
tissue. The published launch post
(`docs/blog/posts/structured-agentic-software-engineering.md`, 2026-07-08) is
about 2,900 words and already covers wrapping agent CLIs, macros, the Agents tab,
and install. This new post has to earn every tour stop that the July post spent.

The inversion that would make the album serve the post: pick **one worked
example** (this research swarm, or the blocked bob-cli showcase) and let
macros, clans, gates, hijack, wait, artifacts, and host-owned completion appear
as they are used. How I use SASE becomes the middle, not a two-bullet appendix.
The catalog shrinks to the stops that example does not make obvious.

Claim length already hints at the same problem. Median claim is 28 words, which
is a good seed size. The outliers are either thesis (`Tree Shaker`, 77 words) or
unfinished design notes (`Bob Task Events`, 109 words, three ideas). Recursive
SASE Improvement is eight words and cannot carry a section. Beads and Birds is
eleven words of metaphor. Microsoft CEO is an instruction to the author.

```mermaid
---
title: "What should happen to a zettel before it enters the post?"
accTitle: "Zettel triage for the SASE blog"
accDescr: "Rewrite reminders into claims, move shipped future items into the tour, and keep only records that serve why, what, or not-ready."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 14
    wrappingWidth: 220
---
flowchart TD
  Q1{{"`**Will the post print this sentence?**`"}}
  Q2{{"`**Is it true of SASE today?**`"}}
  Q3{{"`**Does it serve why, what,<br/>or not-ready?**`"}}
  REWRITE["`**Rewrite**<br/>reminder or metaphor`"]
  FUTURE["`**Future Work**<br/>honest and rare`"]
  TOUR["`**Keep**<br/>thesis or tour stop`"]
  CUT["`**Cut or Later**`"]
  Q1 -->|No| REWRITE
  Q1 -->|Yes| Q2
  Q2 -->|No| FUTURE
  Q2 -->|Yes| Q3
  Q3 -->|Yes| TOUR
  Q3 -->|No| CUT
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  class Q1 decision
  class Q2 decision
  class Q3 decision
  class TOUR outcome
  class REWRITE muted
  class FUTURE muted
  class CUT muted
```

**Figure 2.** What should happen to a zettel before it enters the post?

A printable claim that is true of SASE today and serves why, what, or not-ready
can stay. Reminders and metaphors get rewritten. Shipped "future" items move.
Everything else is Later or Cut. Rendered size: 739.4 × 808 px; fit scale: 88.3%.
Mermaid CLI 12.0.0.

![Triage rule for promoting a zettel into the post](figure_triage.png)

---

## 4. The July launch post already spent the easy tour

The live launch post tells, in order: tmux full of CLIs (`tmux_ai_window`), SASE
wraps agent CLIs rather than model APIs, macros, the Agents tab, install. The
zettel album repeats all four of those beats (`what_came_before`,
`sase_is_a_meta_harness`, the entire macros section, `implemented_before_the_codex_app`,
`why_a_tui`). A reader who already saw July's post will feel the first half of
this one as a remake unless those records are rewritten as *what changed* or
*what I got wrong*.

The new post's unused ammunition is exactly the machinery the July post could not
yet lean on:

- single-turn agents, gates that do not hold a runner slot, host-owned completion
- hijack as the human control story
- `%wait` / `%w` and `%{A | B}` alternations
- glossary and decisions webs
- ToolRuns and the machine as the bottleneck
- deterministic jobs and mentors
- the factory thesis and the tree-shaker close

Those are the tour, if there must be a tour. Wrapping CLIs, "I spent too long on
the composer," and "why a TUI" can be one paragraph of context or a pointer to
July.

---

## 5. Claim jobs mixed in one field

The album asks every record for a `claim`. Several records are not claims. They
are author instructions, metaphors, or table-of-contents glue. Putting them in
the same field as "A SASE agent run is exactly one provider turn" trains the
outline to treat reminders as paragraphs.

**Reminders (the post will not print this sentence):**

- *Microsoft CEO thinks model-agnostic architecture is good* — "Quote the
  Microsoft CEO… Link to podcast!" The Nadella episode
  [Software engineering after code becomes cheap](https://open.spotify.com/episode/5ygCxO9NxH38Ns7ghTBDDm)
  is already finished in the library (`ref/blogs/software_engineering_after_code_becomes_cheap_with_satya_nadella`).
  Fold a real quoted sentence into Intro or Meta-Harness, then `cut` this record.
- *SASE is many abstractions* — "The sub-sections below each describe one of
  these abstractions." That is the outline talking to itself. Cut it. The
  section headings already do this job, and they are the job the July post
  already did.
- *The Prompt Composer* — "I've spent a lot of time polishing the prompt
  composer... Maybe too much time?" A shrug is not a claim. The notes (stash,
  LSP, placeholders, `g<`) are the actual material. Rewrite or fold into Layers
  of Prompt Management.

**Metaphors that are not yet arguments:**

- *Beads and Birds* — "Steve Yegge's beads are to bugs what airplanes are to
  birds." Funny, and true as a feeling, but it does not tell the reader what
  SASE beads *do*. Pair it with Bead Lifecycle or cut it.
- *Recursive SASE Improvement* — "SASE's purpose is to build the next SASE."
  Eight words, plus a note "with a different name than SASE?" Merge into the
  factory thesis or the tree-shaker close.

**Design questions parked in the What tour:**

- *Bead Lifecycle* — "needs to be thoroughly designed in v2." That is Future
  Work, and it understates the present: bead types, tiers, and a status
  lifecycle agents must not hand-edit already exist in project memory.
- *Artifact Links* — "immature, but essential I think." Hedge, not claim.
- *Repos vs Directories* — a configuration question. Future or Later.
- *Plans That Scale* — a comparison with Claude Code plan mode that needs
  evidence, plus typos (`effect` / `affect`, `pla`). Keep the idea, rewrite the
  sentence, show one tale/epic `decisions:` block.

Until those are rewritten or recategorized, walking the album by section feels
like walking a mixed inbox.

---

## 6. Future Work is the most inaccurate section

Future Work has nine records. Several describe behavior that already ships.
Leaving them in 🔮 Future Work will make the post lie in a way readers who try
SASE will notice immediately.

| Record | Album section | Reality |
| --- | --- | --- |
| Agents Launch Agents | future | Agents already request launches through `LaunchApproval` / `sase launch request`. Macros, alternations, clans, and `#fork` already start other agents. The remaining future is *ungated* agent-to-agent spawn, which is a smaller claim. |
| Agent Archive | future | Overlaps The Fork Macro's "should eventually continue ANY known session, including other users on other machines." One future, two records. |
| Files Not Tracked by a VCS | future | `sase artifact create` already snapshots files; this report is being registered that way. The remaining gap is policy (private files, non-VCS reads as a first-class corpus), not "agents cannot snapshot." |
| Goals | future | `decisions:goal-ledger` already makes a goal its own Rust-owned domain, with `@goal:` citations. The record's wish (small questions through multi-month projects) is closer to a scope statement than a missing feature. |
| Remote Machines | future | `%dispatch`, `sase_dispatch`, and `builtin@tailnet` exist. The first sentence is present tense. The future is only "treat machines as a pool the way model aliases treat models." |
| Evals | future | True for a regression/eval harness. False as a blanket if Alternations is allowed to call itself "vibe evals." Pick one story. |
| Delete Stuff | future | Names agent hijacking as something to delete, in the same album that just added Agent Hijack as a Turn-section feature (2026-12-04). |
| Memory and Docs are the Same | future | Honest research direction. The note says "Link to research papers" and does not. Both cited papers are still `queued`. |
| Bob Task Events | future | Three claims in one record (mirroring exists, GTD is an issue tracker, Obsidian `#sase` should file a bug bead). Split or cut. |

The tense problem is not limited to Future Work. Several What-section claims
still say "should be able" for behavior that ships:

- *Model Alias Pools* — `default_config.yml` already documents `@xsmall`–`@xlarge`,
  `A \| B` round-robin, `A \|\| B` fallback, and integer weights. Rewrite in the
  present tense.
- *Agent Control Flow* — "should be able to be specified deterministicly in the
  prompts." That is macros, clans, `%wait`, and alternations, which already do
  this. Merge or cut.

---

## 7. Contradictions a lead will have to resolve

These are not taste conflicts. They are two sentences the same post cannot print
without a rewrite.

1. **Hijack is a feature and hijack should be deleted.** Turn-section Agent
   Hijack (2026-12-04) matches the SASE glossary: stop the occupying turn, keep
   the workspace, choose the next model. Future-section Delete Stuff (2026-11-29)
   still says to delete hijacking before building anything new. Decide. If hijack
   stays, Delete Stuff needs a different example (or becomes "I keep shipping
   features I meant to delete," which is a slop story, not a future).

2. **Agents cannot launch agents, and this post is being written by agents that
   launch agents.** Research Swarms, Alternations, The Fork Macro, and
   `sase_run` / LaunchApproval all exist. Agents Launch Agents as "one day" is
   stale.

3. **SASE has no evals, and everyday prompting is vibe evals.** Alternations
   vs Evals. Either alternations are the eval story, or evals remain a real
   hole and alternations stop using the word.

4. **A SASE agent run is exactly one provider turn, and a SASE agent is a
   sequence of turns.** `decisions:single-turn-agents` uses "agent run" to mean
   one provider turn. The glossary says a sase agent owns an ordered sequence of
   sase turns (agent, monitor, or gate). Turn, Session, Clan, Tribe then adds
   hood and tribe. The blog has to teach this naming once, carefully, or the
   single-turn claim will look like it forbids sessions.

5. **Creating a gate ends the agent's turn immediately.**
   `decisions:gates-never-block` is partly superseded by
   `decisions:handoffs-end-through-host-completion`: creating a gate stages a
   handoff, the creator finishes through `/sase_final`, and the host adopts the
   gate after finalizers settle. The no-blocking principle stands. The "ends
   immediately" wording does not.

6. **Finalizers are a choose-your-own-adventure.** Host-owned completion says
   the agent submits one declaration from a constrained template and never
   commits, branches, or opens PRs. The doors are real; the host walks through
   them. Merge Finalizers into Host-owned Completion and drop the adventure
   metaphor, or keep it only as "the host, not the model, picks the door."

7. **Goals should exist; goals exist.** See §6.

8. **The post was never about production use, and How I use SASE is a section.**
   Tree Shaker says SASE likely never will be ready even for individual use.
   How I use SASE is the author's own individual use. That tension is
   productive if it is named (I use it; I would not hand it to you). It is a
   contradiction if both sentences are left unmodified.

9. **Inspired by the SASE paper, unread.** Hassan et al.,
   [arXiv:2509.06216](https://arxiv.org/abs/2509.06216), is `queued` and blocked
   on finishing the v1 draft. Two annotations exist (plan `why` frontmatter;
   consultation packs look like gates). The project took the paper's acronym.
   Claiming to "realize the SASE vision set out by" that paper, without having
   finished it, and without distinguishing Hassan-SASE from this SASE from
   Secure Access Service Edge, is the intro's biggest factual risk. The contents
   file already has a TODO for the name collision.

10. **Out of Tokens will open `type:poll` GitHub issues.** A search of
    `sase-org/sase` for poll issues returned none. The claim is a planned
    gesture. Either file the issues before the sentence ships, or write it as
    intention.

---

## 8. Accuracy notes on shipped claims worth keeping

These records are close to true and close to distinctive. They need tightening,
not deletion.

**Single-turn, gates, hijack, wait.** The cluster is the post's actual
contribution. Hijack's claim already matches `glossary:agent-hijack`. Wait's
claim should mention both `%wait:` and `%w(...)`, because launch skills document
the short form. Gate's claim should say "stages a handoff the host adopts after
finalizers," not "ends the turn" as a kill.

**Meta-harness.** True: adapters wrap CLIs (`claude`, `codex`, `qwen`,
`opencode`, `agy`, `grok`, `muse`, plus `fakey`). The contents line "Claude,
Codex, Muse, Grok, and three others" matches the seven real providers. Cite
Omnigent and `ref/papers/beyond_the_agent_harness` (queued since 2026-12-03,
already in the library) as promised in the notes. Do not imply SASE wraps model
APIs.

**Glossary and decisions webs.** This is the best-written claim in the album.
It is also dogfooded by every agent that ran this swarm. Keep it. Pair it with
AGENTS.md Are Not Enough; the latter is currently a slogan.

**Skills should be procedural memories.** The only record with a `## Draft`
body. Status is still `seed`. The draft's punchline — skills are muscle memory,
maybe they should not be a memory type — is interesting and fights the rest of
the product, which generates and deploys skills as a first-class path. Promote
the status to `draft` and decide whether this is a confession (I copied
AGENTS.md/skills too faithfully) or a v2 proposal.

**Everything is a Plugin.** The note's "13 entry-point groups" is exact:
`ENTRY_POINT_GROUPS` in `src/sase/plugins/inventory.py` and the plugins
reference page list thirteen groups. Telegram and nvim are *not* pluggy entry
points (CLI scripts and a Neovim plugin). The claim's "and more are implemented
as pluggy plugins, which are installed as separate Python packages" overstates
those two. Name the groups, then name the exceptions.

**Jobs are deterministic / Mentors / Every command is a record / The machine is
the bottleneck.** This is the other distinctive cluster, and it is thin in the
outline (two tools records, three automation records). Mentors are in the album
and missing from contents. ToolRuns really do record before admit, and triage
really does annotate NEW/KNOWN/FLAKY/UNKNOWN without changing exit codes. Keep
the cluster; show one ToolRun and one mentor comment. Do not explain the whole
scheduler.

**Commit tags.** True of host-owned agent stitches. "Every commit" is too
strong for human commits that never passed a finalizer.

**One workspace per agent.** True, and the glossary agrees. The cost sentence
("infrastructure cost to SASE and GitHub") needs one concrete number or it reads
as vibe.

**Installs and Updates / Auto-Retry / Usage limits.** `sase agent-cli
{install,list,update}` exists. Usage windows exist (`usage_metrics` in default
config). These are real and also ordinary. One short Agent CLIs section can hold
all three plus the Nadella quote. They should not be four peer records with
Memory and Turn.

**Mayor vs Cockpit.** Strong contrast, and it is the right contrast for a
reader who has heard of Gas Town. Keep it next to Meta-Harness. Do not let it
become a Gas Town review.

---

## 9. Voice, tense, and typos

The project note `sase_blog.md` has the voice: pride, identity, "prototype gone
wild," funny asides. Most zettel claims sound like decision-record titles. The
close section (`Tree Shaker`, `SWEs Only Build Factories Now`, `Out of Tokens`)
is the only place the album currently sounds like the author of the project
note. If the middle stays in architecture-voice, the close will feel glued on.

Tense: rewrite "should be able" to "does" wherever SASE already does it
(aliases, control flow, dispatch, goals, artifacts). Keep "should" for real
futures.

Typos and grammar in claims that will otherwise be pasted into the post:

- `scalabiliity` → scalability (`optimal_experience`)
- `deterministicly` → deterministically (`agent_control_flow`, `model_alias_pools`)
- `this "slop categories"` → these categories (`ai_slop`)
- `effect the plan` → affect; `the pla` → the plan (`plans_that_scale`)
- `compatability` in the slop notes → compatibility
- `unconcious` in the skills draft → unconscious
- `starting to attempting to adopt` (`what_came_before`)
- `Sase agents` (`agents_launch_agents`)
- `fu` was truncated in an older track render; the record itself is complete

One-claim-per-record is mostly held. Breakers: Bob Task Events (three claims),
Remote Machines (present-tense capability plus future pooling), The Fork Macro
(what `#fork` does plus an archive wish), Delete Stuff (a mood, not a claim).

The skills record puts draft prose under `## Draft` while leaving `status:
seed`. Bob's record contract wants observations under `## Notes`. If that body
is the start of the post paragraph, set `status: draft`. If it is a note, move
it under `## Notes`.

---

## 10. Section-by-section

**Intro.** Keep the factory sentence and What Came Before (with `tmux_ai_window`,
already in the July post — make it "that is where I started," not a retell).
Hedge the paper. Move Nadella here if the quote is about owning the product /
software factory; it does not belong in Agent CLIs.

**What is SASE?** Meta-Harness + Mayor vs Cockpit + Breadth and Depth (one
paragraph: I went wide on purpose). Cut Many Abstractions. Fold Recursive SASE
into the factory thesis. Why a TUI is a footnote; Claude Code's TUI traction is
already a July beat.

**Macros.** This can be the first distinctive tour stop the July post did not
fully spend: Layers (composer < stash < macros < workflows), then Alternations,
then Wait, then aliases in the present tense. Agent Control Flow duplicates
that. Composer becomes a sentence inside Layers.

**Agent CLIs.** Collapse to one short section: we install and update them, we
retry known failures, we show usage, Nadella says own your stack. Four peer
records is too many.

**Memory.** Glossary/decisions is the keeper. AGENTS.md Are Not Enough is the
setup sentence. Skills is the confession. That is a good three if Skills is
actually drafted.

**Turn / Gates / VCS completion.** This is the spine of What. Teach naming
once (turn, session, clan, hood, tribe). Then single-turn, hijack, wait (already
in macros — cross-link, do not retell), gates, host-owned completion. Fork is
the continuation verb. Multi-provider swarms and Subagents Are Not Enough
overlap How I use SASE; keep one.

**Artifacts.** Audited reads are the keeper (the notes even remember
screenshots). Plans That Scale needs evidence. Beads: one record, not two, and
not "v2" if the lifecycle already exists. Links / repos-vs-directories are
Later.

**Tools + Config.** Merge into the machine story: ToolRuns, admission, mentors,
deterministic jobs, plugins. Mentors must appear in the outline.

**How I use SASE.** Two records cannot carry a named section. Either this
*is* the middle of the post (research swarm as the worked example, types of
tokens as the budget story, plus the blocked bob-cli showcase) or it is a
sidebar. The SWE-journey mapping in the research-swarm notes is good and
currently unused.

**Not ready.** Slop categories are listed in a note (backward compatibility,
unused features, duplicated logic, prompt debt) and should be in the claim, with
one SASE example each. Fighting Slop names real tools (`symvision`,
`toobig_split`, `sase footprint`, flags). Too Complex is the honest failure
mode. Together they are enough if Future Work stops dumping shipped features
here.

**Future Work.** After the cleanups in §6, this section should be short: Bob
as an issue tracker, memory/docs unification, a real eval harness, machine
pools, maybe an agent archive if Fork does not absorb it. Delete Stuff belongs
in Not ready (slop), not here.

**Conclusion.** Tree Shaker is the title of the post. SWEs Only Build Factories
Now is the argument. Optimal Experience is a values sentence that should appear
earlier, once. Out of Tokens is the ask, once the polls exist.

---

## 11. Ranked changes

1. **Stop adding seeds. Unblock draft-or-cut.** Re-wire or replace
   `sase_blog_drafts` so every record has a draft/cut task, including the 37
   currently unassigned. Use the status field. Empty Ready/Placed/Cut tracks are
   currently a lie the album tells about its own process.
2. **Pick the spine before another research swarm.** Three jobs (why / what /
   not-ready) and one worked example (this swarm, or one bob-cli feature). How I
   use SASE becomes the middle. Target roughly 12–18 `placed` records, not 65.
3. **Fix Future Work so it does not describe the present.** Move or rewrite
   Agents Launch Agents, Goals, Files Not Tracked, Remote Machines, and the
   overlap of Archive with Fork. Resolve Hijack vs Delete Stuff in one
   sentence.
4. **Put this week's four records in the outline.** Alternations, Wait, Hijack,
   Mentors. Reconcile `sase_blog_contents.md` with the album's merged
   Config + Services + Plugins section.
5. **Rewrite non-claims.** Microsoft CEO → a quoted sentence in Intro.
   Many Abstractions → cut. Prompt Composer → fold. Beads and Birds → fold or
   cut. Recursive SASE → fold. Bead Lifecycle / Artifact Links / Repos vs
   Directories → Later or Future, in honest tense.
6. **Do not remake the July launch post.** Treat wrapping CLIs, basic macros,
   the Agents tab, and Why a TUI as one paragraph of "what you already know if
   you read the first post," then spend the words on single-turn, gates,
   hijack, wait, alternations, memory webs, ToolRuns, and the factory close.
7. **Hedge the paper, or finish it.** Distinguish Hassan-SASE, this project, and
   Secure Access Service Edge. The intro currently claims to realize a vision
   from a paper still marked `queued`.
8. **Teach turn/session/clan/hood/tribe once**, with the glossary's three turn
   kinds (agent, monitor, gate), then let Hijack, Gates, and Finalizers be
   stories on that diagram instead of independent abstractions.
9. **Collapse Agent CLIs and the ordinary What stops.** Install, retry, usage,
   composer polish, monorepo-tools-are-trending, implemented-before-Codex: one
   cluster, few words.
10. **Put slop categories in the claim, with examples.** The 2026-12-04 note
    already lists them. Fighting Slop should mention bead triage, as its own
    note asks.
11. **File the poll issues before Out of Tokens ships**, or write the sentence
    as intention.
12. **Fix typos and present-tense shipped claims** listed in §9 and §6 before
    any paragraph is drafted from them. Promote the Skills body to `status:
    draft` or move it under `## Notes`.
13. **Show, then name.** Audited reads already remember screenshots. Alternations
    already remember `~/tmp/screenshots/20260619_214831.png`. Hijack, wait,
    ToolRuns, and mentors need the same. A claim without a picture in this post
    will read as a design doc.

Changes I would not make: do not add a new album field for "kind" yet
(`decisions:corpus-before-mechanism`). Status plus an honest claim sentence is
enough. Do not wait for a bob-cli schema change. Do not keep growing Future Work
as a parking lot for unfinished thoughts that belong in `later`.

---

## 12. Next steps

1. Decide the fate of `sase_blog_drafts` (the existing Next task), then run one
   pass of Figure 2 over all 65 records and set `status` to `draft`, `later`, or
   `cut`. Aim to leave Seed empty.
2. Reconcile `sase_blog_contents.md` with the album (four missing records, merged
   automation section, drop the TODO stubs once a heading has a placed claim).
3. Write the spine as three paragraphs before any tour: factory why, one worked
   day, tree-shaker not-ready. If those three paragraphs do not want a zettel,
   that zettel is Later.
4. Rewrite the Future Work five that are already shipped, and the Hijack/Delete
   pair, as a single editing session — they interact.
5. Finish or explicitly hedge Hassan et al.; pull one Nadella sentence into
   Intro; add the paper/Omnigent/Beyond-the-Harness citations the notes already
   ask for.
6. File poll issues, or drop that clause.
7. Then, and only then, draft prose into `## Notes` (or `status: draft` bodies)
   for the 12–18 keepers.

### Suggested keep list for v1 (18, still generous)

Why: Inspired by the SASE Paper (hedged), SWEs Build the Software Factory, What
Came Before (short), SASE Is a Meta-Harness, Mayor vs Cockpit.

What, as used: Layers of Prompt Management, Alternations, The Wait Directive,
Glossary and Decisions Memory Webs, Turn/Session/Clan/Tribe, Agents Are
Single-Turn, Agent Hijack, A Gate Never Blocks an Agent (updated), Host-owned
Completion, Every Command Is a Record, Jobs are Deterministic, Mentors, Research
Swarms.

Not ready / close: SASE is Too Complex, AI Slop + Fighting Slop (can merge),
SWEs Only Build Factories Now, Tree Shaker Not a Jelly Maker, Out of Tokens
(after polls).

Everything else is Later, Cut, or a sentence inside one of the above.

---

## Appendix: per-record verdict

| Record | Section | Verdict | Note |
| --- | --- | --- | --- |
| Inspired by the SASE Paper | intro | rewrite | Hedge; paper still queued |
| SWEs Build the Software Factory | intro | keep | Spine |
| What Came Before | intro | keep-short | Do not retell July |
| Breadth and Depth | what | later | Process note |
| Mayor vs Cockpit | what | keep | Pair with meta-harness |
| Recursive SASE Improvement | what | fold | Into factory / tree-shaker |
| SASE Is a Meta-Harness | what | keep | Spine of What |
| SASE is many abstractions | what | cut | TOC glue |
| Why a TUI? | what | later | July already did this |
| Agent Control Flow | macros | fold | Into layers / wait / clans |
| Alternations | macros | keep | Missing from outline |
| Layers of Prompt Management | macros | keep | Include stash, composer, LSP |
| Model Alias Pools | macros | rewrite | Present tense; it ships |
| The Prompt Composer | macros | fold | Not a claim |
| The Wait Directive | macros | keep | Missing from outline; mention `%w` |
| Auto-Retry Agent Failure | the_agent_cli | fold | One Agent CLIs cluster |
| Installs and Updates | the_agent_cli | fold | Same |
| Microsoft CEO… | the_agent_cli | rewrite | Quote in Intro; cut record |
| Usage Limits and API Costs | the_agent_cli | fold | Same cluster |
| AGENTS.md Files are Not Enough | memory | keep-short | Setup for webs |
| Glossary and Decisions Memory Webs | memory | keep | Best claim in the album |
| Skills should be Procedural Memories | memory | draft | Promote status; decide confession vs v2 |
| Agent Hijack | turn | keep | Missing from outline; contradicts Delete Stuff |
| Agents Are Single-Turn | turn | keep | Teach naming |
| Finalizers | turn | fold | Into host-owned completion |
| Implemented Before the Codex App | turn | later | Anecdote |
| Multi-provider Swarms | turn | fold | Into Research Swarms |
| Subagents Are Not Enough | turn | fold | Into clans / How I use |
| The Fork Macro | turn | keep-short | Split archive wish out |
| Turn, Session, Clan, Tribe | turn | keep | One diagram, then stories |
| A Gate Never Blocks an Agent | gate | rewrite | Staging + host completion |
| Plan Mode is a Gate | gate | keep | Best gate example |
| Artifact Links | plan | later | Hedge |
| Audited Artifact Reads | plan | keep | Use the screenshots |
| Bead Lifecycle | plan | later | "v2" understates present |
| Beads and Birds | plan | cut or fold | Metaphor |
| Plans That Scale | plan | rewrite | Evidence + typos |
| Repos vs Directories | plan | later | Config question |
| Commit Tags | project | keep-short | Not every human commit |
| Host-owned Completion | project | keep | Merge finalizers |
| Monorepo Tools are Trending | project | cut | Prediction |
| One Workspace Per Agent | project | keep-short | Add a cost fact |
| Every Command Is a Record | tools | keep | ToolRun + triage |
| The Machine Is the Bottleneck | tools | keep | Pair with ToolRuns |
| Everything is a Plugin | automation | rewrite | 13 groups yes; Telegram/nvim exceptions |
| Jobs are Deterministic | automation | keep | |
| Mentors | automation | keep | Missing from outline |
| Research Swarms | how_i_use_sase | keep | Make this the worked example |
| Types of Tokens | how_i_use_sase | keep | Needs the actual budget story |
| AI Slop | not_ready | rewrite | Put categories in the claim |
| Fighting Slop | not_ready | keep | Add bead triage |
| SASE is Too Complex | not_ready | keep | |
| Agent Archive | future | fold | Into Fork, or one future |
| Agents Launch Agents | future | rewrite | LaunchApproval already exists |
| Bob Task Events | future | split or later | Three claims |
| Delete Stuff | future | move | Not-ready / slop; pick a non-hijack example |
| Evals | future | keep-short | Do not collide with vibe evals |
| Files Not Tracked by a VCS | future | rewrite | Artifacts already snapshot |
| Goals | future | rewrite or cut | Goal ledger ships |
| Memory and Docs are the Same | future | keep | Cite the papers |
| Remote Machines | future | rewrite | Dispatch ships; pooling is the future |
| Optimal Experience… | close | fold | One values sentence, earlier |
| Out of Tokens | close | keep | After polls exist |
| SWEs Only Build Factories Now | close | keep | Spine |
| Tree Shaker Not a Jelly Maker | close | keep | Title of the post |

---

## Sources

- Album and records: `~/bob/sase_blog_zettel.md`, `~/bob/sase_blog_zettel/*.md`,
  generated tracks under `~/bob/sase_blog_zettel/tracks/`
- Outline and projects: `~/bob/sase_blog_contents.md`, `~/bob/sase_blog.md`,
  `~/bob/sase_blog_drafts.md`
- bob-cli glossary (read from the bob-cli checkout): album note, album card,
  album track, record note, record card, prose note
- SASE glossary: agent hijack, agent turn, artifact, artifact reference, sase
  gate, sase monitor, macro, goal, instruction bundle, feature flag
- SASE decisions as listed in the header
- SASE source: `src/sase/plugins/inventory.py` (`ENTRY_POINT_GROUPS`, 13),
  `docs/reference/integrations/plugins.md`, `src/sase/default_config.yml`
  (providers and model aliases), `src/sase/macros/skills/sase_run.md`,
  `docs/blog/posts/structured-agentic-software-engineering.md`
- Library: Hassan et al. arXiv:2509.06216 (queued, blocked); Hua
  arXiv:2611.06946 (queued); Nadella / Lenny's podcast (finished)

Library check: 3 of 3 candidates already in your library (1 finished). Hassan
et al. and Beyond the Agent Harness are already queued; Omnigent was not in
`ref/` when searched by name. Propose `bob ref create` for Omnigent only if it
will be cited as the meta-harness sibling the notes already name.
