# Finishing the SASE blog post: stop collecting zettels, start writing sections

> **Research query:** Help me decide on the best approach for finishing the blog post
> for sase now that the `~/bob/sase_blog_zettel/` album is close to full (I'm running
> out of things to add to it).
>
> **Date:** 2026-12-04 · **Researcher:** cld (one of five independent swarm reports)

## Bottom line

**The album is finished when it works as a checklist. That is true now. Change the unit
of drafting from the zettel to the section.**

1. **Close the album today.** Adopt a one-in, one-out rule: a new zettel must replace or
   merge an existing one. New ideas go into an existing zettel's `## Notes`.
2. **Do one triage pass (about one 🍅).** Give every zettel a depth tier, or move it to
   ⏭️ Later or ✂️ Cut. Not every zettel needs 150 words: 24 of the 65 claims can ship
   as a single edited bullet. A proposed tier for all 65 is
   [below](#proposed-starting-tiers-for-all-65-zettels).
3. **Have code paste every claim into the spine.** A script copies each zettel's
   `claim` under its `→` link in `sase_blog_contents.md`. The whole post then exists as
   an ugly, roughly 2,000-word skeleton on day one, and you never wrote a word of it.
4. **Write one section per session, by dictation, directly in the spine.** Use the
   claims as paragraph prompts. A zettel goes from 🌱 Seed straight to 📌 Placed,
   ⏭️ Later, or ✂️ Cut. ✍️ Draft and ✅ Ready become optional, kept only for the few
   claims you want to reuse in later posts.
5. **Replace the 35-task wave plan in `sase_blog_drafts.md`** with about 12 section
   tasks and one whole-read checkpoint. The current plan covers 31 of the 65 zettels
   and has stalled at Wave 1.
6. **Split the work three ways.** Code assembles; you write every sentence; models only
   check (facts, names, links, a reader-panel critique). This is the split the post
   itself argues for in "Mayor vs Cockpit", with one change: because "in my own voice"
   is a requirement, writing stays with you.
7. **Pick a publish date and keep the launch gate small.** `sase_pre_blog` has 20
   blocked tasks, including new providers and a docs redesign. Most of them should move
   after launch, because the post's own message is "SASE isn't ready; steal the ideas."

If all 65 zettels survive at the proposed tiers, the post lands around 7,400 words
(about 31 minutes at the 238 wpm average for non-fiction). I recommend trimming toward
~6,000 words during triage.

## Where the post actually stands

All figures verified in the vault, the research repo, and sase HEAD on 2026-12-04.

| Fact | Value | Source |
| --- | --- | --- |
| Project age | Created 2026-06-11, about 6 months ago | `sase_blog.md` `^prj` |
| Album size | **65 zettels, all 🌱 Seed**, across 15 sections | `sase_blog_zettel.md` tally |
| Zettels with any `## Draft` prose | **1** (`skills_should_be_procedural_memories`, ~70 words) | body scan |
| Zettels that are claim-only (no Notes, no Draft) | **43 of 65** | body scan |
| Total claim text | **~1,990 words** (median claim 27 words, max 109) | `claim:` fields |
| Capture rate | **31 of 65 zettels created on Dec 3–4** (17 + 14) | `created:` fields |
| Spine (`sase_blog_contents.md`) | ~315 words of prose, **20 `TODO`s**, links to 61 of 65 zettels | file scan |
| Zettels missing from the spine | `alternations`, `the_wait_directive`, `agent_hijack`, `mentors` (all added today) | link diff |
| Drafting plan | `sase_blog_drafts.md`: 35 blocked tasks in 7 waves, covering **~31 zettels** | project note |
| Wave 1 status | 4 "Draft or cut" tasks deferred repeatedly; their rotten logs show "kept 2× in Next" (Nov 27–28), then a decay to Ready (Nov 29, Dec 2) | `sase_blog_drafts.md` |
| Launch gate | `sase_pre_blog`: **20 blocked tasks**, all waiting on `^v1-draft` | project note |
| Already published | July launch post (2,882 words, live since 2026-07-08) and 9 `draft: true` series posts from May (~16.7K words, using old names: AXE, ChangeSpecs) | `docs/blog/posts/` |

Two observations follow from the table.

- **The album has turned into an annotated outline.** Its 65 claims, read in section
  order, are a ~2,000-word skeleton of the post's argument. That is valuable: the hard
  thinking (what is the claim?) is mostly done. Almost none of the prose exists yet.
- **Capture has become the activity, and it has been accelerating.** Dec 3–4 added 31
  records. Five of them each got a dedicated five-researcher swarm (plus a lead) just to
  word one claim (`agent_hijack_record_claim`, `alternations_vibe_evals_record`,
  `mentors_zettel_record`, `the_wait_directive_record`,
  `glossary_decisions_webs_zettel_claim`), plus an album "round 2" swarm. The Nov 12
  research that designed this album named "productive procrastination" as "the single
  biggest risk in the plan," and the Dec 4 round-2 report said "the danger has flipped
  from under-capture to album bloat." Your own sense that you are "running out of
  things to add" is the right trigger to switch modes. This report should be the last
  planning step before writing.

## Why the current plan stalls

The plan in `sase_blog_drafts.md` comes from the Nov 12 album guide. Every zettel goes
Seed → Draft (≥150 unedited words) → Ready → Placed, in waves of 3–5, with a review
after each wave. It made sense with ~15 records. With 65, four structural problems
appear.

### 1. Claims are atomic, but prose is not

The album rule ("one record per claim, never one per outline section") is right for
*thinking*. It is wrong as the unit of *drafting*, because many claims only make sense
together:

- **Turn mechanics:** `agents_are_single_turn`, `a_gate_never_blocks_an_agent`,
  `finalizers`, and `agent_hijack` all describe one mechanism from four angles.
- **Agent control flow:** `agent_control_flow`, `the_wait_directive`, and
  `the_fork_macro` are one idea plus two examples.
- **The progression ladder:** `what_came_before` (intro) and `research_swarms` (How I
  use SASE) both describe the same "stages of progression" ladder.
- **Memory:** `memory`, `glossary_and_decisions_memory_webs`,
  `skills_should_be_procedural_memories`, and `memory_and_docs_are_the_same` form one
  argument.

Drafting each zettel alone means writing the shared context four times and cutting it
three times. The album guide anticipated this: its fallback trigger was "if after
Wave 1 most pieces feel inseparable … continue in the article." For these clusters, you
can already see they are inseparable without spending Wave 1 to find out.

### 2. Uniform depth inflates the job

The status ladder asks for "≥150 unedited words" per zettel. 65 × 150 means **at least
9,750 words of zero-draft before the first full read-through**, plus 7–9 wave reviews.
Many claims don't deserve 150 words. "Beads are to bugs what airplanes are to birds" is
a one-line joke. Most of the nine Future Work claims belong in a bulleted list. The
Agent CLIs section is a list of chores a meta-harness has to own.

### 3. Every word gets handled three times

Per-zettel drafting means: write in the zettel, paste into the spine, then rewrite it
there for flow. Ahrens' standard advice for turning notes into a manuscript is not to
copy notes in but to "translate them into something coherent and embed them into the
context of your argument." The album guide itself warned that "'Mostly rearranging' is
an illusion." Writing directly in the spine skips the middle step.

### 4. The plan no longer matches the album

The waves were wired on Nov 23 and cover about 31 zettels. The 34 added since then have
no draft-or-cut task. The pending task "Delete or re-wire `sase_blog_drafts`" would need
roughly 40 new tasks to rewire as designed. That is more scaffolding to build before any
writing happens.

## Options compared

| Option | Words to write before the first whole read | Est. sessions to v1 | Voice risk | Main risk | Verdict |
| --- | --- | --- | --- | --- | --- |
| **A. Keep per-zettel waves** (rewired for 65) | ≥ 9,750 | 25–35 | Low | Already stalling; triple handling; ~40 tasks to rewire first | Not recommended, except for the few tier-A zettels you want to reuse |
| **B. Section-first in the spine** (claim skeleton + dictation) | **0** (code writes the ~2,000-word skeleton) | **~12 drafting + ~3 rewrite** | Low | Big sections may need two sittings | **Recommended** |
| **C. AI ghost-draft, then edit** | 0 | ~5, plus heavy editing | **High** | Homogenized voice; repeats the July experience | Never for prose; fine for checks |
| **D. Ship a short core post now, series later** | ~2,500 | ~6 | Low | Tour material orphaned; a series of 9 drafts has sat unpublished since May | **Fallback only** (see milestone M3) |
| **E. Long talk-through monologue** (record 2–3 long takes, transcribe, edit) | 0 | ~4 takes + heavy cleanup | Low | Transcripts wander; cleanup can cost more than it saves | Optional speed-up for B if a section stalls |

The session counts are my estimates, not measurements.

Notes on the evidence behind the table:

- **Voice (option C).** In a controlled study of 38 writers, essays co-written with an
  instruction-tuned model (InstructGPT) were measurably more similar to each other, in
  both wording and content, than essays written alone. Co-writing with the base GPT-3
  model showed no significant drop
  ([Padmakumar & He, ICLR 2024](https://arxiv.org/abs/2309.05196)). A later
  USC-led study found that LLM rewriting narrows the range of style and
  personalization in writing ([USC summary](https://today.usc.edu/?p=73788)). The vault
  also suggests the July launch post came from the "Use Fable to generate first draft"
  task: that task was completed on 2026-07-08, the post is dated the same day, and the
  proofread task was later cancelled. This post's distinct value is your voice, so a
  model must not write its sentences.
- **Series fragility (option D).** Nine series posts (`[00]`–`[09]`) have sat in
  `docs/blog/posts/` as `draft: true` since May and now use stale names. "Publish the
  rest later as a series" has already failed once. Use it only as an emergency
  fallback.
- **Dictation (options B and E).** You already did a WisprFlow brain-dump in June. On
  phones, speech input was ~3× faster than typing for transcription tasks
  ([Ruan et al., Stanford 2016](https://news.stanford.edu/stories/2016/08/stanford-study-speech-recognition-faster-texting)).
  A desktop keyboard narrows that gap, and critics note the study measured texting, not
  composing ([Language Log](https://languagelog.ldc.upenn.edu/nll/?p=27785)). The bigger
  win is register. Your existing lede ("I've always been proud to call myself a
  Software Engineer…") is already conversational, and Paul Graham's
  "[Write Like You Talk](https://paulgraham.com/talk.html)" is the standard argument
  that spoken language reads better.

## Recommended approach, step by step

### Step 0: Close the album (5 minutes)

- New rule: **one-in, one-out.** A new zettel is created only if it replaces or merges
  an existing one. Everything else is a dated note on an existing zettel.
- Hold off on new research swarms and new bob tooling until v1 exists. The one
  exception is the reader-panel critique in step 6. In particular, **don't add a `tier`
  field to the album schema.** Tiers are presentation decisions, and the spine owns
  presentation (your highlight on the Nov 12 research: the spine is "the only
  authority for order and transitions").

### Step 1: Triage pass (one 🍅)

For each zettel, choose one:

| Tier | Meaning | Target length | Sign it fits |
| --- | --- | --- | --- |
| **A** | A real sub-section with a story | ~200–300 words | Only you could say it; there is a specific episode, incident, or screenshot |
| **B** | A paragraph | ~60–120 words | It matters, but one reason plus one example covers it |
| **C** | A bullet or sentence: the claim, edited into your voice | ~15–40 words | It fits a list, a quip, or an aside |
| ⏭️ Later | Another post | 0 | Better as the seed of a follow-up post |
| ✂️ Cut | Gone | 0 | It doesn't serve the promise sentence |

Mark the tier on the spine's `→` line (for example
`→ [[sase_blog_zettel/alternations|Alternations]] · A`), and set ⏭️/✂️ in the album
immediately. Merges are decided here too. A
[proposed starting tier for all 65](#proposed-starting-tiers-for-all-65-zettels) is
below so you only have to react to it.

### Step 2: Reconcile the spine and paste the claim skeleton (agent work, ~0 minutes of yours)

1. Make the spine's headings match the album's 15 sections. The album already merged
   Services and Plugins into "⚙️ Config + Services + Plugins", but the spine still has
   separate §1.9 Services and §1.10 Plugins. Add `→` links for the four zettels created
   today. This covers your WIP task "Reconcile `sase_blog_contents`" and the Next task
   "Merge Service and Plugins sections."
2. **Deterministically paste each zettel's `claim`** under its `→` line, for example as
   a `> [!claim]` callout, in the order the triage chose. This is a mechanical
   transform with no model in the loop, so no machine-written prose enters the post.
   Paste literal text instead of `![[...]]` embeds: the Nov 12 research found that
   embeds hide prose from `bob articles` word counts.
3. Read the whole skeleton once, top to bottom (~10 minutes). This is the "assemble
   early" read the album guide recommended, available on day one instead of after
   Wave 1. Gaps, repetition, and a weak argument are cheapest to fix now.

### Step 3: One section per session, by dictation

**Session recipe (1–2 🍅):**

1. Open the spine at the section. Its claim callouts are your paragraph prompts.
2. Spend 3 minutes confirming the order and tiers.
3. Spend 20–25 minutes dictating straight through, one claim at a time, to the default
   reader (an engineer who already uses a coding-agent CLI and has never heard of
   SASE). Don't edit while you talk.
   - **A:** tell the story of one specific time it mattered. Use the screenshot or
     incident in the zettel's Notes. For turn, gate, and completion topics, the
     matching decision record has the "Why" incidents already written down. For
     example, `handoffs-end-through-host-completion` describes the kill-era path losing
     uncommitted work.
   - **B:** why it matters, plus one example, in 3–4 sentences.
   - **C:** read the claim aloud and fix it until it sounds like you.
4. Spend 5 minutes deleting covered claim callouts and setting each zettel to
   📌 Placed, ⏭️, or ✂️. End with a `NEXT:` line (your Oct 26 highlight on the
   writers-block plan).

**Session order.** Start with the parts only you can write and that set the voice and
thesis, and leave the intro for last as you already planned (`^intro-v1`):

| # | Session | Why this position |
| --- | --- | --- |
| 1 | 🏁 Conclusion | Sets the thesis ("building the factory is the only job left") and the sign-off voice ("tree shaker, not a jelly maker") |
| 2 | 🛑 Why SASE is still NOT ready | The most honest, most personal section; calibrates tone for everything else |
| 3 | 🧱 What is SASE? | Frames the tour: meta-harness, plus Mayor vs Cockpit as the design rule |
| 4 | 🔁 Turn < Session < Clan < Tribe | The biggest tour section; most original material |
| ✔ | **Whole-read checkpoint** | Read sessions 1–4 together with the skeleton. Does it read as one argument? If not, re-tier and demote before continuing |
| 5 | 🚦 Gates + 🎨 Artifacts | Plan mode as a gate leads naturally into plans that scale |
| 6 | 📜 Prompt language (macros) | Alternations as "vibe evals" is the most demoable claim |
| 7 | 🧠 Memory | Glossary/decisions webs, plus "every wrong way possible" |
| 8 | 🤖 Agent CLIs + 🛠️ Tools + Compute | Mostly B and C: a fast session |
| 9 | 💾 VCS + ⚙️ Config + Services + Plugins | Mostly B and C: a fast session |
| 10 | 🔍 How I use SASE | Research swarms, multi-provider swarms, the bob-cli showcase |
| 11 | 🔮 Future Work | A bulleted list of edited claims; ~20 minutes |
| 12 | 🪝 Intro (last) | Pride paragraph, stats caveat, promise sentence, Getting Started link |

Split any session that runs past 2 🍅 into two. Don't let a session expand to fill an
afternoon.

### Step 4: Rewrite pass (2–3 sessions)

- Read the whole draft **aloud** and fix whatever doesn't sound like you (Graham's own
  method).
- Write the transitions in the spine. Remove the leftover duplicated explanations,
  which the skeleton read should already have caught.
- Check `bob articles outline sase_blog_contents` against the
  [word budget](#word-budget). Cut tour sections before cutting the personal ones.

### Step 5: Machine checks (agent work)

Agents help most here, and never touch the prose:

| Check | Why it matters now |
| --- | --- |
| **Names and mechanics vs sase HEAD** | The decisions web shows `gates-never-block`, `single-turn-agents`, and `host-owned-completion` are *partly superseded* by `handoffs-end-through-host-completion`. The principles stand, but the mechanics changed (staged handoffs adopted after finalizers settle). Claims written weeks ago may describe the old kill-era path. Also check Macros vs xprompts, Patches vs ChangeSpec, and agent session vs family. |
| **Stats re-derivation** | Your own note `[b]` says to re-derive the commit and line counts on publish day. |
| **Links, screenshots, citations** | Footnotes `[1]`, `[2]`, `[a]` in the spine are TODOs: pronunciation and naming, an Omnigent link, links in general. |
| **Obsidian → MkDocs conversion** | `mkdocs.yml` enables `admonition` and `pymdownx.details` but **not the `footnotes` extension**. Either add `footnotes` or convert the spine's footnote markers before running `mkdocs build --strict`. |
| **One reader-panel critique** | Run a multi-provider research swarm over the assembled draft once. Ask for confusion points, repetition, and claims that need evidence, not rewrites. You choose what to apply. (It also doubles as a live example for the "Research Swarms" section.) |

### Step 6: Keep the launch gate small, then publish

Split `sase_pre_blog`'s 20 tasks into two groups:

- **Must happen before publishing:** the security audit (the post invites strangers into
  the repo), stats re-derivation, `mkdocs build --strict`, and a working
  install / Getting Started path.
- **After launch:** the pi and Hermes providers, ETAs on nodes, the zensical-style docs,
  an eval framework, the agent-history end-to-end test, reading the whole ADR site, and
  the like.

The post's own conclusion is "Out of Tokens" and "Tree Shaker Not a Jelly Maker": SASE
is explicitly not ready, and readers are invited to break it and steal ideas. Feature
completeness is therefore not a launch criterion, and adding providers first would
quietly contradict that framing.

For the two reading tasks currently in Next: read *Beyond the Agent Harness* only as
far as you need to cite it in the meta-harness paragraph, during session 3. The ADR
site can wait until after launch.

## Proposed starting tiers for all 65 zettels

This is a starting point for your one-🍅 triage. Override freely. The four "moves" put a
zettel in the section where it reads best.

| Section | A (~250 words) | B (~90 words) | C (bullet or aside) | Target words |
| --- | --- | --- | --- | --- |
| 🪝 Intro | `what_came_before` (absorbs the progression ladder) | `inspired_by_the_sase_paper`, `swes_build_the_software_factory` (setup for the conclusion's payoff) | — | ~650, including the existing lede |
| 🧱 What is SASE? | `sase_is_a_meta_harness`, `mayor_vs_cockpit` | `why_a_tui`, `breadth_and_depth`, `recursive_sase_improvement` | `sase_is_many_abstractions` (becomes the transition into the tour) | ~850 |
| 📜 Macros | `alternations` | `agent_control_flow`, `model_alias_pools`, `layers_of_prompt_management`, `the_prompt_composer` | `the_wait_directive`, `the_fork_macro` (**moved** from Turn; both are examples of control flow) | ~750 |
| 🤖 Agent CLIs | — | `microsoft_ceo_thinks_model_agnostic_architecture_is_good` | `auto_retry_agent_failure`, `agent_cli_installs_and_updates`, `usage_limits_and_api_costs` | ~250 |
| 🧠 Memory | `glossary_and_decisions_memory_webs` | `memory` ("every wrong way possible"), `skills_should_be_procedural_memories` | — | ~500 |
| 🔁 Turn < … < Tribe | `turn_session_clan_tribe`, `agents_are_single_turn` | `finalizers`, `implemented_before_the_codex_app` | `subagents_are_not_enough` (folds into the turn/session vocabulary), `agent_hijack` | ~750 |
| 🚦 Gates | `plan_mode_is_a_gate` | `a_gate_never_blocks_an_agent` | — | ~350 |
| 🎨 Artifacts | — | `plans_that_scale`, `audited_artifact_reads` | `beads_and_birds` (a quip), `artifact_links`, `repos_vs_directories` | ~300 |
| 💾 VCS | — | `one_workspace_per_agent`, `host_owned_completion` | `commit_tags` | ~250 |
| 🛠️ Tools + Compute | — | `the_machine_is_the_bottleneck`, `every_command_is_a_record` | — | ~200 |
| ⚙️ Config + Services + Plugins | — | `jobs_are_deterministic` (calls back to Mayor vs Cockpit), `everything_is_a_plugin` | `mentors` | ~220 |
| 🔍 How I use SASE | `research_swarms` | `multi_provider_swarms` (**moved** from Turn; it is a usage story), `types_of_tokens`, plus the bob-cli showcase from your Next task | — | ~600 |
| 🛑 Not ready | `sase_is_too_complex`, `ai_slop` | `fighting_slop` | — | ~650 |
| 🔮 Future Work | — | — | `agent_archive`, `agents_launch_agents`, `bob_task_events` (trim to one sentence), `evals`, `files_not_tracked_by_a_vcs`, `goals`, `memory_and_docs_are_the_same`, `remote_machines`, `bead_lifecycle` (**moved** from Artifacts), `monorepo_tools_are_trending` (**moved** from VCS), and `delete_stuff` as the punchline ("…but first I should delete agent hijacking") | ~350 |
| 🏁 Conclusion | `swes_only_build_factories_now`, `tree_shaker_not_a_jelly_maker` | `out_of_tokens` (call to action with the `type:poll` issues), `optimal_experience_not_optimal_performance` | — | ~700 |
| **Total** | **13** | **28** | **24** | **≈ 7,400** |

### Word budget

- **Everything in, at these tiers:** ≈ 7,400 words, about **31 minutes** at the
  238 wpm average silent reading rate for non-fiction
  ([Brysbaert 2019](https://www.Gwern.net/doc/psychology/linguistics/2019-brysbaert.pdf)).
- **My recommended cap: ~6,000 words (~25 minutes).** To get there, demote about 10 B's
  to C during triage. Good candidates: fold `breadth_and_depth` and
  `recursive_sase_improvement` into the conclusion; turn
  `microsoft_ceo_thinks_model_agnostic_architecture_is_good` into one quote inside the
  meta-harness section; and reduce `implemented_before_the_codex_app`,
  `plans_that_scale`, `host_owned_completion`, and `types_of_tokens` to single
  sentences.
- **Is 6,000 too long?** Medium's well-known 2013 analysis found that total reading time
  peaked at about a 7-minute post
  ([Medium Data Lab](https://medium.com/data-lab/74b9f41509b)). Even its authors warned
  against forcing posts to that length, and later summaries treat it as a weak guide
  ([Buffer summary](https://buffer.com/resources/the-ideal-length-of-everything-online-according-to-science/)).
  Long personal essays about agent tooling are normal in this genre: Yegge called his
  Gas Town post "25+ pages." The real constraint is that the narrative spine (intro,
  what, not ready, conclusion: about 2,850 words) has to carry readers who skip the
  tour.
- **Optional presentation trick:** sase.sh already enables `pymdownx.details`, so tour
  deep-dives can be collapsible `???` blocks. Skimmers get a ~3,000-word essay, and
  curious readers can expand the rest. Use this to make the post *feel* shorter, not as
  permission to write more.
- **Overlap with the July post.** That post already tells the `tmux_ai_window` story
  and gives the install walkthrough. Link to it ("I told the tmux story in July")
  instead of retelling it. This also settles the open question from Nov 12 ("replace or
  accompany the July post?") in favor of **accompany**.

## Proposed schedule

Evenly spaced milestones, not one far-off date. In Ariely & Wertenbroch's proofreading
study, evenly spaced deadlines beat self-imposed ones, and a single end deadline did
worst ([Psych. Science 2002](https://pubmed.ncbi.nlm.nih.gov/12009041/)). Replications
have been mixed, so treat this as a nudge, not a law
([2026 replication context](https://journals.sagepub.com/doi/full/10.1177/09567976261460772)).
Short daily sessions also beat binge writing in Boice's studies of academic writers,
though a 1,323-person survey found most productive academics don't write daily
([critique](https://www.research.ucsb.edu/sites/default/files/RD/docs/Write-every-day-a-mantra-dismantled.pdf)).
Use whichever cadence you will actually keep.

| Milestone | By | Done when |
| --- | --- | --- |
| **M1** | Sun Dec 6 | Album closed; triage done; spine reconciled; claim skeleton pasted and read once; `sase_blog_drafts` rewired |
| **M2** | Fri Dec 11 | Sessions 1–4 drafted; whole-read checkpoint done |
| **M3** | Sat Dec 19 | Sessions 5–12 drafted, intro last; album tally shows **0 🌱 Seed** |
| **M4** | Sat Dec 26 | Rewrite pass done; machine checks done; must-do launch tasks done |
| **Publish** | A weekday in the first full week of January (e.g. Tue Jan 5, 2027) | Live on sase.sh |

**Fallback at M3.** If tour sessions are still open on Dec 19, ship a **core cut**: the
intro, What is SASE?, Not ready, Future Work (as a list), the conclusion, and only the
tier-A tour material. Move the rest to ⏭️ Later. Publishing beats a perfect tour. The
fallback applies only on that date, so the main plan doesn't quietly turn into it.

When a task is phrased as a cue plus an action ("after my first coffee, I dictate the
next section"), people complete their goals measurably more often. A meta-analysis of
94 tests found a medium-to-large effect, d = 0.65
([Gollwitzer & Sheeran 2006](https://www.socmot.uni-konstanz.de/publications/implementation-intentions-and-goal-achievement-meta-analysis-effects-and-processes)).
Put that cue in each section task.

## How to rewire the Bob projects

These are recommendations only; I made no vault edits.

- **`sase_blog_drafts` `^prj`:** change "Cut or draft all records" to **"Place, later,
  or cut every zettel."** The done signal becomes the album tally reaching 0 🌱. Replace
  the 35 wave tasks with: one S0 task (triage, spine reconcile, skeleton), 12 section
  tasks in the session order above, and one checkpoint task after session 4. This
  satisfies your Next task "Delete or re-wire `sase_blog_drafts`."
- **Status semantics (convention only, no schema change):** 🌱 → 📌 directly is the
  normal path. Use ✍️/✅ only for a claim you are deliberately writing up for reuse in a
  later post. The ✅ fact-check gate moves to the single whole-post check in step 5.
- **`^v1-draft`:** keep it blocked on `sase_blog_drafts`. **`^intro-v1`:** unchanged
  (written last).
- **Next tasks:** "Reconcile `sase_blog_contents`" and "Merge Service and Plugins" fold
  into S0. "Select one bob-cli feature" moves into session 10. The *Beyond the Agent
  Harness* reference becomes cite-only, during session 3.
- **`sase_pre_blog`:** split into "before publish" and "after launch" as described in
  step 6.

## Risks and how to handle them

| Risk | Sign | Mitigation |
| --- | --- | --- |
| Capture or tooling relapse | A new swarm, schema field, exporter, or "one more record" before M3 | The one-in, one-out rule; no new tooling until v1 (the Nov 12 research also said no exporter until two posts have shipped) |
| A section won't fit one sitting | Session runs past 2 🍅 | Split it; or record one rambling monologue take (option E) and edit the transcript |
| Facts drift between drafting and publishing | Old mechanics in turn, gate, or completion prose | The step 5 check against decisions and HEAD; re-derive stats on publish day |
| Length creep | Section word counts over budget | Cut tour sections first; use collapsible deep-dives |
| Voice drift from AI help | Sentences you wouldn't say out loud | Models never write prose; read aloud during the rewrite |
| Launch-gate creep | Feature tasks pulled in front of publishing | The `sase_pre_blog` split |

## Open questions for you

1. **Publish date.** Is the first full week of January right, or do you want it out
   before the holidays (which compresses M2–M4 into about 10 days)?
2. **Where does the progression ladder live?** In the intro (`what_came_before`) or in
   How I use SASE (`research_swarms`)? I recommend the intro tells the journey and
   research swarms shows the top rung in practice.
3. **Agent hijack:** keep it (as a C aside, with `delete_stuff` as the self-aware
   punchline) or cut it?
4. **Collapsible deep-dives or a flat post?**
5. **The nine `draft: true` series posts from May:** leave them, delete them, or treat
   them as homes for ⏭️ Later zettels? This doesn't block the post.

## Sources

### Internal (read 2026-12-04)

- Bob vault: `~/bob/sase_blog.md`, `sase_blog_contents.md`, `sase_blog_drafts.md`,
  `sase_pre_blog.md`, `sase_post_blog.md`, `sase_blog_annotations.md`,
  `sase_blog_0_legacy_notes.md`, `why_sase.md`, `done/sase_blog_done.md`,
  `sase_blog_zettel.md`, and all 65 records under `sase_blog_zettel/`.
- Bryan's highlights via ref notes: `ref/chat/sase_blog_zettel_album_guide.md`,
  `ref/chat/sase_blog_drafting_in_records.md`,
  `ref/chat/sase_blog_writers_block_task_plan.md`, and the album guide and
  drafting-in-records source reports under `~/bob/.bob/ref-sources/chat/`.
- Prior research (not this swarm): `research:202612/sase_blog_zettel_album_round2/sase_blog_zettel_album_round2__final.md`;
  the existence of the per-record swarms `202612/{agent_hijack_record_claim,alternations_vibe_evals_record,mentors_zettel_record,the_wait_directive_record,glossary_decisions_webs_zettel_claim}`.
- sase repo at HEAD `394ad95ba2`: `docs/blog/posts/*.md` (word counts, `draft:` flags,
  dates), `mkdocs.yml` (blog plugin, `admonition`, `pymdownx.details`, no `footnotes`).
- SASE decisions web: roster, plus `decisions:handoffs-end-through-host-completion`.

### External

- Ahrens, *How to Take Smart Notes*: "translate, don't copy" (summaries:
  [Rufus Pollock excerpts](https://rufuspollock.com/post/ahrens-how-to-take-smart-notes),
  [Matuschak's notes on the book](https://notes.andymatuschak.org/How_to_Take_Smart_Notes_-_Ahrens)).
- Matuschak, working notes on speculative outlines and incremental writing:
  [§Note-writing systems](https://notes.andymatuschak.org/%C2%A7Note-writing%5Fsystems).
- Padmakumar & He, "Does Writing with Language Models Reduce Content Diversity?" (ICLR
  2024): [arXiv:2309.05196](https://arxiv.org/abs/2309.05196).
- USC / *Nature Human Behaviour* coverage of LLM homogenization:
  [USC Today](https://today.usc.edu/?p=73788).
- Paul Graham, "[Write Like You Talk](https://paulgraham.com/talk.html)" (2015).
- Ruan et al., speech vs typing on mobile (Stanford 2016):
  [Stanford News](https://news.stanford.edu/stories/2016/08/stanford-study-speech-recognition-faster-texting);
  critique at [Language Log](https://languagelog.ldc.upenn.edu/nll/?p=27785).
- Brysbaert (2019), reading-rate meta-analysis (238 wpm non-fiction):
  [PDF](https://www.Gwern.net/doc/psychology/linguistics/2019-brysbaert.pdf).
- Medium Data Lab, "The Optimal Post is 7 Minutes" (2013):
  [medium.com/data-lab](https://medium.com/data-lab/74b9f41509b); context and counter-evidence:
  [Buffer](https://buffer.com/resources/the-ideal-length-of-everything-online-according-to-science/).
- Yegge's "Welcome to Gas Town" length ("25+ pages") via a feed mirror:
  [drss.io](https://drss.io/feed/npub1na2ppcvpx7m7dg4d2rqelpq4xdj9z40cxu3avh4qcdq8dtupdcmqahmfge/welcome-to-gas-town).
- Ariely & Wertenbroch (2002), "Procrastination, Deadlines, and Performance":
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/12009041/); replication context:
  [Psychological Science 2026](https://journals.sagepub.com/doi/full/10.1177/09567976261460772).
- Boice on brief daily writing sessions, and the critique "Write every day: a mantra
  dismantled":
  [UCSB PDF](https://www.research.ucsb.edu/sites/default/files/RD/docs/Write-every-day-a-mantra-dismantled.pdf).
- Gollwitzer & Sheeran (2006), implementation-intentions meta-analysis (d = 0.65):
  [Konstanz](https://www.socmot.uni-konstanz.de/publications/implementation-intentions-and-goal-achievement-meta-analysis-effects-and-processes).
- Launch-post tone (plain, personal, concrete before abstract):
  [YC HN page](https://news.ycombinator.com/yli.html),
  [Lucas Costa, HN launch guide](https://www.lucasfcosta.com/hn-launch).
