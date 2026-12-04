# Finishing the SASE essay: move from collecting notes to composing an argument

Independent research by **cdx**, 2026-12-04. Prepared for the five-researcher swarm. No other report from this swarm, peer transcript, or peer summary was consulted.

## Recommendation

**Freeze broad collection for this draft and write one bounded, personal engineering essay from a selected subset of the album.** Use the album as source material and a place to retain unused ideas. Do not require every record to become prose before a complete draft exists.

The best next deliverable is a complete rough essay in Bryan's voice, with explicit holes where evidence is missing. It is not another round of potential additions, a polished version of every card, or a new writing system.

My recommended form is a **roughly 3,500–4,500-word account of what building SASE taught you about operating coding agents**, illustrated by one real workflow and three consequential design choices. That length is an editorial constraint to try, not a research-derived optimum. Preserve the existing broad arc—why I built it, what it does, how I use it, why it remains unfinished—but let readers encounter the machinery through problems it solves.

The strongest organizing tension already exists in your notes: **SASE makes agent work more durable and controllable, while building that control layer has exposed how difficult software complexity remains.** That supports both pride in the work and the candid ending you want.

## What the source material actually says

### The album is substantial; its tracked transition to prose has not started

The read-only album inspection returned **65 records, all marked `seed`**, with populated `claim` and `section` fields. The schema already supports `draft`, `ready`, `placed`, `later`, and `cut`. The claims alone total approximately **1,987 whitespace-delimited words**. These are metadata observations, not proof that every note lacks prose elsewhere.

| Existing section | Records | Existing section | Records |
|---|---:|---|---:|
| Intro | 3 | What is SASE? | 6 |
| Prompt language | 6 | Agent CLIs | 4 |
| Memory | 3 | Turns and agent organization | 8 |
| Gates | 2 | Artifacts | 6 |
| VCS | 4 | Tools + Compute | 2 |
| Config + Services + Plugins | 3 | How I use SASE | 2 |
| Why SASE is not ready | 3 | Future Work | 9 |
| Conclusion | 4 | **Total** | **65** |

The practical-use section has only two records, while Future Work has nine. This does not mean the post needs seven more use-case cards. It means a single developed example is likely to improve the essay more than another feature idea. Likewise, three notes on limitations can carry substantial weight if they contain evidence and consequences.

Source: `bob records show sase_blog_zettel -f json`; query of every album record's path, claim, section, and list items.

### Your stated outcome favors authorship and reflection

The project outcome in `sase_blog.md` is a live post **in your own voice**. Its tasks call for a complete v1, choosing a Bob CLI feature to showcase, and writing the introduction last. The current `sase_blog_contents.md` summary promises why you built SASE, what it can do, and why it still is not ready. `bob prose outline` reports 591 words and an outline dominated by short sections.

The closing records reinforce that intent. `tree_shaker_not_a_jelly_maker` frames SASE as exploration and shared findings; `out_of_tokens` asks others to help shape what comes next; `swes_only_build_factories_now` contains an intentionally strong personal conclusion. A generic product announcement would miss much of the point.

### The current drafting queue rewards expansion

`sase_blog_drafts.md` has seven sequential drafting waves. The first six reviews explicitly ask for new records for the next wave; the last asks that no record remain a seed. The parent outcome is to cut or draft all records. This was a reasonable scaffold for gathering material, but it now creates an expanding completion condition.

The project already contains a task to delete or rewire that drafting project and another to reconcile the contents note. The recommendation is therefore consistent with a change you have already contemplated: replace per-record completion dependencies with whole-essay milestones. This report does not change any tasks or dependencies.

### There is already a public front door

The repository contains a launch article, `docs/blog/posts/structured-agentic-software-engineering.md`, approximately 2,882 words including metadata and code. The public site also serves it, dated July 8, 2026. It covers provider CLIs, macros, the TUI, and installation. Its existence does not establish that it satisfies your personal writing goal. It does mean another installation-heavy overview would duplicate material readers can already access. [Existing public article](https://sase.sh/blog/posts/structured-agentic-software-engineering/)

Default recommendation: finish the personal essay as a distinct piece and link to the existing introduction or Getting Started where useful. If the intent is instead to replace that article, make that a deliberate publishing choice after the new draft exists. Do not silently treat the public article as the unfinished personal draft.

## Which approach fits best?

| Approach | Main benefit | Main cost in this situation | Judgment |
|---|---|---|---|
| Finish a paragraph for all 65 records, then assemble | Preserves breadth; makes card-level progress visible | Local polish precedes global coherence; potentially thousands of words to discard; current queue keeps growing | Poor default |
| Preserve the entire outline as an exhaustive tour | Gives knowledgeable readers a reference-like overview | Many concepts arrive before readers know why they matter; larger freshness burden | Reasonable only if completeness becomes the explicit reader promise |
| Publish a short announcement, then a promised series | Small first installment | A front-door article already exists; a series creates several unfinished obligations | Optional later, not required for completion |
| Select a thesis and examples; draft the whole personal essay | Matches the stated voice goal; exposes real gaps quickly; has a finite finish | Requires deciding that good notes can remain unused | **Recommended** |
| Ask several models to write competing full essays | Fast production of abundant prose | More synthesis work for Bryan; divergent voices and repeated unsupported claims | Use agents for evidence and critique instead |

If you strongly prefer the full tour, retain the section names but apply a paragraph budget and one example per important cluster. The essential change is still composing toward a reader outcome rather than making every record independently publishable.

The external writing sources support audience selection, bounded explanation, concrete lessons, and revision of a whole draft. They do not empirically prove the word count or outline proposed here. Those are judgments based on your material.

## A concrete editorial brief

**Reader:** An experienced software engineer who has used a coding-agent CLI and is beginning to coordinate several runs, but knows none of SASE's vocabulary.

**Reader payoff:** Understand which coordination problems a layer around agent CLIs can solve, see how one person uses it, and recognize the costs before borrowing the ideas or trying the tool.

**Possible working title:** *What Building SASE Taught Me About Running Coding Agents*.

**Proposed promise, for Bryan to rewrite:** “I built SASE to make work across coding agents easier to coordinate and recover. Here are the ideas that proved useful, the ways I use them, and the complexity I would handle differently next time.”

This is an authoring brief, not suggested finished prose in your voice. Keep your humor, the tree-shaking metaphor, frustration, and convictions where they advance the story.

Google's technical-writing guidance recommends identifying both the audience's role and its existing knowledge. Applied here, readers probably know Git and agent CLIs; they should not need to learn SASE's full taxonomy before understanding its value. [Audience guidance](https://developers.google.com/tech-writing/one/audience)

### A testable structure, with a 3,800-word working budget

| Part | Reader question | Material to draw from | Words |
|---|---|---|---:|
| Opening problem | What became difficult in your actual work? | `what_came_before`; one incident; brief origin and paper attribution | 300 |
| What SASE adds | Where does this layer sit, and why build it? | `sase_is_a_meta_harness`; selected `why_a_tui`; one image of the system | 400 |
| One real piece of work | What does using it look like from request to result? | A completed Bob feature or other small change; `research_swarms`; concrete human decisions | 700 |
| Three design lessons | Which mechanisms made that workflow possible? | Prompt control flow; host-owned handoffs/completion; durable context and evidence | 1,300 |
| Costs and limitations | What still fails, and what did you overbuild? | `ai_slop`; `sase_is_too_complex`; `delete_stuff`; lack of measured eval evidence | 650 |
| Closing judgment and invitation | What should I take away or respond to? | `tree_shaker_not_a_jelly_maker`; `out_of_tokens`; bounded factory thesis; two or three open questions | 450 |
| **Total** | | | **3,800** |

Write the opening last, as your task already says. Start with the concrete workflow or the limitation you can explain most vividly. The existing “How I use SASE” content should arrive early enough to give subsequent abstractions a purpose.

The three design lessons can group many notes without creating a heading for each:

1. **Reusable prompts and explicit coordination:** show one small launch example and explain one dependency. Alternations, waits, and model selection can support the same point.
2. **Work survives the agent that started it:** explain a plan or question, the end of the model turn, host finalization, and the later continuation. The reader needs the consequence before the internal terminology.
3. **Decisions and results remain inspectable:** follow one plan, memory read, test result, or commit back to its reason. Choose the smallest example that makes this concrete.

This is principally explanation: why choices were made, what alternatives cost, and how the pieces connect. Diátaxis explicitly permits perspective and trade-offs in explanation while cautioning against allowing it to absorb reference and procedural instruction. Let the existing docs carry exact commands and exhaustive options. [Diátaxis explanation](https://diataxis.fr/explanation/)

## Turn the album into a finite source set

A record can be useful without receiving a paragraph. For this draft, give it one destination: **central evidence, supporting mention, later, or cut**. The first two can use the existing drafting statuses; the last two already exist. Do not add a new album schema or build another retrieval mechanism.

A practical first selection is **12–18 anchor records**. Additional records may contribute a sentence, a caption, or a link. This is a work limit to test, not a quota that every good essay must obey.

| Record or cluster | Suggested treatment | Reason |
|---|---|---|
| `what_came_before`, `sase_is_a_meta_harness` | Anchors | Establish the problem and boundary |
| `alternations`, `the_wait_directive`, `agent_control_flow` | One combined example | Three notes can explain one reader-visible capability |
| `agents_are_single_turn`, `a_gate_never_blocks_an_agent`, `finalizers`, `host_owned_completion` | One design lesson | Their relationship is more valuable than four definitions |
| `glossary_and_decisions_memory_webs`, `audited_artifact_reads` | Evidence for a durability lesson | Connect recovered context to an actual decision |
| `research_swarms` | Practical example, if a concrete result is available | Show an intervention or disagreement that changed the work |
| `ai_slop`, `sase_is_too_complex`, `fighting_slop`, `delete_stuff` | One candid limitations section | Explain a failure, mitigation, and what remains unresolved |
| `one_workspace_per_agent`, `commit_tags`, `every_command_is_a_record` | Supporting details tied to the chosen case | Avoid a separate architecture tour |
| `the_prompt_composer`, `why_a_tui`, `everything_is_a_plugin` | Brief mention or image caption | Worth showing; unlikely to need a full subsystem explanation |
| `turn_session_clan_tribe` | Accurate diagram or documentation link | Full vocabulary is expensive for newcomers |
| CEO endorsement, implementation-priority comparison with the Codex app, monorepo trend prediction | Usually cut or later | Distracts from firsthand evidence and adds verification work |
| Archive, remote machines, goals, Bob task integration, memory/docs unification | At most two or three selected closing questions | Future-work records mix existing behavior, extensions, and aspirations |
| `swes_only_build_factories_now` | Keep as an attributed personal judgment if central | Its force should come from the preceding story; the project does not prove a universal labor-market claim |

Do not erase useful source notes just because they do not belong in this article. Conversely, do not retain a paragraph solely because an attractive note exists.

Julia Evans describes deriving useful posts from specific problems and what helped resolve them. That supports choosing a small number of explainable lessons rather than trying to report every feature or every struggle. It also allows unresolved areas to remain unresolved. [Blog about what you have struggled with](https://jvns.ca/blog/2021/05/24/blog-about-what-you-ve-struggled-with/)

## What evidence is still worth collecting?

Only collect material that closes a named hole in the selected argument. Three items would materially improve the essay:

1. **One completed workflow:** a small feature, bug fix, or design change with an initial request, visible output, and Bryan's intervention. Your existing task to choose a Bob CLI feature is a strong candidate. Prefer a result useful outside SASE itself if one is readily documented.
2. **One failure with a consequence:** for example, a handoff that lost uncommitted work or a memory mechanism that was built and later removed. The accepted `decisions:handoffs-end-through-host-completion` and `decisions:corpus-before-mechanism` records already describe such experiences. Follow their evidence if used; do not invent a vivid incident.
3. **One legible image:** a current screenshot or small workflow diagram that answers a specific question. Choose an existing candidate before commissioning decorative art. Historical screenshots can illustrate history, but should not imply current UI behavior.

For each candidate example, collect only: the problem, what Bryan chose, the mechanism, the observable result, and the cost or unresolved limitation. A compact evidence row can hold `paragraph claim | source | observation date/version | limitation`.

If a central example cannot be supported within one focused evidence session, choose a simpler example or narrow the claim. Do not turn finishing this article into a new benchmark or infrastructure project. Multiple models agreeing is not itself evidence of improved engineering outcomes.

## A finite way to finish

The following is a proposed working method, not an executed task migration or a promised schedule. Allow more time if writing needs it, but keep the outputs and stopping conditions fixed.

| Working session | Output | Stop when |
|---|---|---|
| 1: Decide and select | Reader/promise paragraph, rough contents, anchor records, parked notes | Each proposed section has a reason to exist and the central example is chosen |
| 2: Assemble evidence | Sources and captions for the central case and lessons | Main claims have support or are explicitly narrowed |
| 3–4: Write through | A complete rough essay | It has a beginning, body, and ending; evidence holes are marked rather than researched immediately |
| 5: Revise structure | Reverse outline and a shorter, coherent draft | Each paragraph advances the promise; repeated and unsupported passages are removed or repaired |
| 6: Verify and package | Fact-checked prose, working links, legible images, author approval | The essay satisfies the publication criteria below |

The largest change to `sase_blog_drafts` should be eliminating the dependency on polished prose for every selected card before integration. Replace the seven waves with a complete-draft milestone and separate revision passes. During revision, new ideas go to `later` unless the current draft cannot be understood or supported without them.

For the structural pass, summarize each paragraph in one sentence and inspect that sequence before editing sentences. This exposes repetition, jumps, and sections that do not support the central point. UW–Madison's reverse-outlining guide describes this method and its use for reorganizing or cutting a draft. [Reverse outlining](https://writing.wisc.edu/handbook/processandstructure/reverseoutlines/)

### Let agents support authorship

Use agents to map source claims, check a bounded factual question, identify unexplained terms, or suggest cuts. Have Bryan write the personal opening, transitions, judgments, and ending. If drafting assistance is useful, supply one section, its evidence, and a sample of prose Bryan endorses; ask for an editable proposal rather than a voice imitation from the entire album.

A useful editorial request is:

> Read this complete draft and the stated audience and promise. Identify the three largest obstacles to understanding it, five specific cuts, and unsupported factual claims. Cite paragraph locations. Separate necessary fixes from optional preferences. Do not rewrite the essay or propose additional topics.

A review is complete when its important observations have been accepted or rejected. It need not produce another review swarm. If an external reader is available, ask what SASE does, which example convinced them, and where they stopped understanding. Agent critique is not a substitute for evidence about real readers.

## Accuracy issues to resolve while drafting

These are bounded editorial checks, not claims that the whole implementation has been audited.

| Source wording or placement | Issue | Treatment |
|---|---|---|
| `Turn < Session < Clan < Tribe` heading | This suggests strict containment. Current glossary definitions make clans parallel containers and tribes labels across clans and sessions. | Use “Turns, sessions, and groups,” or illustrate the real relationships |
| “A turn is one provider run” | Current SASE terminology distinguishes agent turns from monitor and gate turns. | Say “agent turn” when that is what is meant |
| Creating a gate ends the agent | Current accepted decision specifies staged handoff, finalization, then host adoption. | Explain that the model does not remain alive awaiting the answer; do not imply immediate kill-before-finalization |
| `goals` in Future Work | Current accepted decisions describe an existing goal domain and host binding. | Identify the particular future extension; do not present all goals as unimplemented |
| Other Future Work records | A section choice is not a reliable implementation-status field; several claims describe present behavior | Mark current behavior, limitation, and proposal separately |
| “Plans scale better”; competing labs lack comparable swarms | Comparative claims exceed the evidence inspected | Demonstrate the specific benefit observed or remove the comparison |
| “Optimal” token efficiency, performance, or experience | A design preference does not establish measured superiority | Say what you optimize for; give measurements only with a reproducible basis |
| Software factories are the only remaining SWE job | An important personal thesis, not established by this case study | Own it as your current conclusion; keep its scope and uncertainty visible |

The intended conclusion should not be scrubbed into blandness. Distinguishing experience, opinion, and verified behavior usually makes a strong argument more credible.

## Separate a finished essay from a finished product

`sase_pre_blog.md` currently includes a broad mix: provider additions, UI work, release reliability, readings, an eval framework, and an explicit security-audit task. Some tasks may be outdated; their existence is not proof that the work is still missing. Do not automatically inherit the entire list as the writing critical path, and do not silently discard it either.

Review that list once and distinguish:

- **Draft blockers:** missing information needed to explain or support the selected story.
- **Publication requirements:** commitments Bryan still wants satisfied before publishing, including any retained audit requirement and verification of examples readers are invited to run.
- **Product development:** work that can be described honestly as a limitation or future direction without preventing a truthful essay.

A limitation can be publishable subject matter without being fixed. The product need not fulfill every ambition for the essay to be complete. This report recommends reviewing those dependencies; it does not waive any existing requirement or authorize publishing.

### Proposed definition of done

The article is ready for Bryan's publication decision when:

1. Its opening promises what the body actually delivers, for a named reader.
2. It contains one concrete workflow and supported explanations of the selected design choices.
3. Current behavior, past experience, opinion, and proposed work are distinguishable.
4. The main limitations are specific; no unsupported comparative claim carries the argument.
5. The prose is continuous and author-approved, with no unresolved essential placeholders; links and images have been checked.
6. Every remaining album item can stay in `later` or `cut` without preventing publication.
7. Any publication requirements Bryan retains from `sase_pre_blog` are satisfied separately.

A new feature idea, another provider release, an optional citation, or a better joke does not automatically reopen the draft.

## Source notes, confidence, and limits

**Primary material inspected:** all 65 album records' structured claims, sections, statuses, and list items through Bob's read-only interfaces; project tasks from `sase_blog.md`, `sase_blog_drafts.md`, `sase_pre_blog.md`, and `sase_post_blog.md`; the outline and summary of `sase_blog_contents.md`; the local launch article and the public site. The Bob extraction does not constitute a full line-by-line review of all prose bodies, images, linked papers, or the entire vault. I did not inspect the older research reports named in those task lists.

**Relevant SASE memory:** audited decisions roster; `decisions:corpus-before-mechanism`, `decisions:handoffs-end-through-host-completion`, `decisions:goal-ledger`, `decisions:goals-host-binds`; glossary definitions for turns, sessions, clans, tribes, gates, artifacts, macros, jobs, routines, and stitches. These ground terminology and design history; they do not establish product-wide quality or performance. The corpus decision also argues against proposing new retrieval tooling without demonstrated need; the existing album fields suffice for this editorial workflow.

**External sources:** Google's audience guidance, Diátaxis explanation, Julia Evans on lessons from struggle, and UW–Madison on reverse outlines, linked next to their applications above. These are practitioner and instructional sources, not controlled studies comparing blog-completion methods. Reading them is optional; applying one useful step matters more than creating another prerequisite reading queue.

**Library context:** the four exact external URLs were batch-checked with `bob ref find`; none was found in the indexed `ref/` library. A related Diátaxis compass/how-to note is already marked finished, read October 16, 2026, with no recorded annotations. Absence of the exact URLs does not mean Bryan has never read them.

**Confidence:** high that the album is large enough to begin composition and that the current queue encourages further expansion; medium that this particular structure and length best fit Bryan's intended audience. The audience assumption and the choice of a distinct personal essay should be revisited if the real objective is instead an exhaustive handbook or a replacement launch page. There is insufficient evidence here to choose the strongest Bob case study or substantiate productivity gains; those remain bounded evidence-selection tasks.

**Next action:** spend the next writing session selecting the promise, one completed workflow, and the anchor notes, then begin the workflow section. Finish a complete rough draft before seeking another broad round of ideas.

Library check: 0 of 4 candidates already in your library (0 finished).
