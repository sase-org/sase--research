---
title: "Finishing the SASE blog’s anchor/fold/cut pass: decisions, evidence, and phase boundaries"
researcher: cdx
date: 2026-12-08
source_task: "sase_blog_v1_draft.md#^anchor-fold-cut"
scope: "Independent research for the later epic; no vault edits or epic launch"
---

**Recommendation.** Finish this as a bounded editorial transformation of the existing album, with a complete disposition ledger and an explicit distinction between working features, limitations, and aspirations. Honor the 55 uncommented highlights as accepted recommendations, critique the 18 commented highlights individually, and account for the additional worked-example record created after the annotated snapshot. Assume this is the only post. That eliminates “save it for another post” as a justification, but it does not make every feature an anchor.

My default disposition has **20 anchors, 53 folds, and 2 cuts across 75 records**: the 74 existing records plus one new Future Work anchor. “SASE is many abstractions” remains the existing transition record, rewritten as a fold; its section concept becomes a new parent choice. No record is deleted. The two cuts are “Implemented Before the Codex App” and “Types of Tokens.” These are editorial recommendations, not mutations already performed.

The important disagreements with Bryan are narrow: keep a concrete adapter-interface caveat rather than dropping “Interfaces” entirely; preserve the identity of the existing abstractions record rather than unnecessarily replacing it; keep Future Work as the existing dedicated section unless he prefers to merge it into the conclusion; and replace the monorepo trend prediction with a first-person scaling requirement. The eventual epic should expose these choices in its `decisions:` frontmatter. Factual corrections, such as removing a claim about deleted cross-user import machinery, are not optional editorial choices.

**What the source task actually requires.** The task is in `sase_blog_v1_draft.md`, which is a project/task note. The prose lives in `sase_blog_contents.md`; the record schema lives in `sase_blog_zettel.md`. The task requests one `xlarge` phase for easy notes and one for each remaining note, allowing clearly related notes to share a phase. It explicitly says uncommented annotations mean agreement and asks that disagreements be made reviewable in the final epic plan.

The annotated reference has **73 highlights and 18 comments**, leaving **55 uncommented highlights**. The 55 break down into **15 anchors, 39 folds, and 1 cut** under their existing recommendations. The live album has **74 records, all still `seed`**. Record 74, `example_bob_project_cancellation_fix`, was created at 12:37 on December 8, after the reference capture at 08:18. It is outside the 73-highlight approval set. Do not mistake either the task’s older “26 of 73 highlighted” work-log entry or `bob ref show`’s “18 highlights · 18 comments” summary for the complete current annotation count: I checked the actual Highlights block as well as the CLI summary.

The authoritative source snapshot for this report is Bob commit `67610923ecd09160b05ce45a052f93d1dc328516`; the SASE checkout inspected is `4cb2ec9d0cbe85df3e71a2cd8db6496b400186be`. The reference records annotation synchronization at `2026-12-08T21:22:23Z`. All conclusions were formed independently. No report, transcript, or finding from another researcher in this swarm was consulted. Existing December 7 recommendations embedded in the shared zettel inputs were read as source material.

**Editorial contract.** The album already defines an anchor as a 100–300-word beat, a fold as 1–3 sentences inside a named host, and `placed` as coverage by actual article prose. Preserve those meanings. A copied arrow link, an updated status, or a revised outline does not justify `placed`. Keep one canonical host for each fold; secondary cross-references do not create a second home. A fold should share its host’s `section`. Two accepted introductory folds target the article’s intro frame rather than a record; record that existing exception explicitly instead of inventing an unnecessary intro anchor.

A single-post constraint is compatible with a selective post. Use roughly 4,500–6,000 words as a first drafting budget, not a measured requirement. The 100–300-word anchor budget includes its folds. Several heavily loaded hosts cannot spend three sentences on every fold and stay readable; combine overlapping ideas, use one concrete example, and carry operational detail in a linked reference. Preserve the accepted 15 anchors at this triage stage rather than reopening the whole article’s argument. Make Bryan’s strongest closing claims recognizably his judgments, not established forecasts about all software engineers.

The following 18 decisions cover every commented annotation. Page numbers refer to the December 8 annotated reference.

| Page / record | Recommended disposition | Assessment and bounded work |
|---|---|---|
| 6 — `sase_is_many_abstractions` | **Fold → `sase_is_a_meta_harness`; add parent section `abstractions`** | Agree with separating the overview from the tour. Add a root section immediately after `what`, with no direct records. Reparent the nine current children of `what` beneath it. Keep stable child keys. Reuse and rewrite this record as the transition in `what`; creating another record with the same claim adds no argument. Offer replacement identity as a decision if desired. |
| 9 — `the_prompt_composer` | **Anchor; section `tui`** | Agree that the old Later recommendation misses a central part of daily use. Replace the self-deprecating placeholder claim with a user benefit: turning a draft into reusable, parameterized, multi-agent work without leaving the control surface. Show the features as one short workflow, not a keybinding catalogue. Include placeholders and `g<`, prompt stacks, stash/restore, completion, and promotion into snippets/macros. Mention editor LSP support here as an extension of the same authoring workflow. |
| 11 — `microsoft_ceo_thinks_model_agnostic_architecture_is_good` | **Fold → `sase_is_a_meta_harness`; section `what`** | Agree with Alt. The intended podcast and relevant passage are identified below. Change the claim from an instruction to find a quotation into an assertion about keeping the coordination/context layer independent of one model. Use the quote as framing, not proof that SASE’s particular design works. |
| 11 — `usage_limits_and_api_costs` | **Fold → `sase_is_a_meta_harness`; section `what`** | Agree: provider limits and spending visibility belong beside choosing, retrying, and switching harnesses. The machine-bottleneck anchor may still briefly distinguish token budget, human attention, and local compute, but it should not repeat this fold. Do not promise a universally accurate bill or complete telemetry across all providers. |
| 18 — `artifact_links` | **Anchor; section `plan`** | Agree with rescuing the functioning idea. Give it a disputable claim about durable relationships making work traceable after a chat ends. Host the storage-design fold here. Demonstrate one real plan/agent relationship; distinguish a working path, an unexercised path, and an observed failure. The evidence and a specific implementation boundary are below. |
| 19 — `bead_lifecycle` | **Fold → `plan_mode_is_a_gate`; section `gate`** | Agree: retain a concise caveat where plans and beads are introduced. Explain the gap between tracking work and deciding what work deserves dispatch or human attention. Avoid saying the lifecycle does not exist at all. Mention the remaining policy/design work without requiring a future beads article. |
| 20 — `repos_vs_directories` | **Fold → `artifact_links`; section `plan`** | Agree: the storage trade makes the durable-artifact claim concrete. Discuss separation of code history from bulky/generated evidence, independent sharing, and the resulting synchronization cost. The existing claim’s proposed per-type repository-or-directory configurability needs a targeted capability check before being stated as shipped. Do not confuse a sidecar role, a reference-provider extension, and a selectable storage backend. |
| 21 — `monorepo_tools_are_trending` | **Fold → new `future_work`; section `future`** | Keep the underlying concern, change the argument. Rapid growth in this project motivates scalable tooling for small teams; it does not establish a market trend or prove monorepos are the answer. VCS independence and large-repository tooling are related but distinct concerns. Rename the display title to something like “Small teams, large codebases” and make the claim a design requirement or explicitly labeled prediction. |
| 23 — `everything_is_a_plugin` | **Anchor; section `automation`** | Agree that GitHub users need this explanation in this post. Retitle “An extensible control plane” or “Plugins and integrations”: not everything is a pluggy plugin, and `sase-nvim` is not a Python package entry-point integration. Show GitHub VCS/workspaces as the main practical example, with research/audio/Telegram as concise examples. Details below. |
| 24 — `mentors` | **Fold → `ai_slop`; section `not_ready`** | Agree with mentioning them with a substantial qualification, but place the qualification beside the quality/review story rather than implying they are a proven part of the extension system. The December 7 recommendation reports zero recorded runs in 98 days; this is inherited historical evidence, not a fresh census. Describe documented review machinery without claiming measured effectiveness or declaring it broken solely because it was unused. |
| 24 — `decks_cards_and_blocks` | **Fold → `why_a_tui`; section `tui`** | Agree on showing the Agents tab; disagree with leading with a data-model lecture. Use a concrete transition from an agent’s reply to its diff and tool output, with folding/drilldown. Decks are presentation groupings, not owners of agent data. Keep this as a vivid fold with a screenshot/caption; the composer gets the second TUI anchor. Put Telegram and the desired mobile app in this TUI beat, with the former as today’s compromise and the latter as intent. |
| 26 — `types_of_tokens` | **Cut** | Agree. The categories label activities but currently establish no different budget, policy, measured result, or reader decision. Keep the source record. If cost evidence later matters, attach it to the concrete workflow rather than restoring a token taxonomy by default. |
| 28 — `agent_archive` | **Fold → `agents_are_single_turn`; section `turn`** | Agree with the fold, but strengthen the correction. Durable publication and local continuation are distinct from portable restoration. Cross-user import machinery was removed under `decisions:agents-sync-publish-only`; it is misleading to describe that path merely as unreliable. Attribute remaining local restore complaints to Bryan unless reproduced, and avoid restoring the obsolete “any agent / any user” promise. |
| 28 — `bob_task_events` | **Fold → new `future_work`; section `future`** | Agree that this is important and is not adequately hosted by Research Swarms. Make it the concrete motivating example for a new future-work anchor: declared intent → scoped work → evidence → human review. The key missing work is the policy at each transition, not merely detecting a note change. Preserve the current manual launch pattern as present tense and the automatic bridge as future tense. |
| 29 — `files_not_tracked_by_a_vcs` | **Fold → new `future_work`; section `future`** | Agree that it belongs next to Bob tasks. Define the gap as preserving exact external input revisions and appropriate access boundaries. Explicit output snapshots already exist; “SASE cannot snapshot files” would be false. Bob itself is now Git-synced, so the relevant distinction is outside the target project’s checkout/history, not that all Obsidian notes are unversioned. |
| 30 — `goals` | **Fold → new `future_work`; section `future`** | Agree with its future-work destination, but split the shipped ledger from desired end-to-end workflow integration. Goals have an implemented identity and storage contract. A goal is not a task-bead subtype. Human settlement remains a governing design constraint; an agent’s completion claim is not automatic human acceptance. The checked docs and newer decision differ on rollout stage, so verify the release before describing universal launch binding as shipped. |
| 30 — `interfaces` | **Fold → `sase_is_a_meta_harness`; section `what`** | Recommend retaining one concrete sentence. Drop the three-way UX/provider/plugin redesign checklist, but keep the adapter maintenance cost: harnesses evolve independently, and SASE has to make their behavior conform to a common lifecycle. This qualification is essential to the meta-harness argument. Expose keep-versus-cut as an epic decision. |
| 31 — `remote_machines` | **Fold → `the_machine_is_the_bottleneck`; section `project`** | Agree with the host, conditional on the implementation that actually exists at publication. The pending task is a simplification: hide remote agents, centralize notifications on one machine, and use configurable tmux navigation. It is not a promise to finish a transparent distributed agent cockpit. Do not present the planned replacement as already complete or promise machine-pool scheduling. |

**The structural change is small if identifiers stay stable.** Add the `abstractions` section immediately after `what` and reparent these existing choices: `macros`, `the_agent_cli`, `memory`, `turn`, `gate`, `plan`, `project`, `automation`, and `tui`. Keep each leaf’s identifier. Move record section values only when its chosen fold host moves. The new parent has zero direct records, as requested. The original transition record stays in `what` with a stronger one-sentence bridge, for example: “The value of the meta-harness is in the common rules for prompts, memory, checkpoints, and durable work that survive a change of model.”

After the folds, `the_agent_cli` has no active independent beat. Do not manufacture prose to fill it. Retain the classification key if it is useful for historical records, but omit empty leaf headings from the article. The `plan` and `automation` sections earn space again through Artifact Links and the plugin anchor. The TUI section currently exists in the album schema but is absent from the prose spine; it needs to appear in the reconciled outline. Track pages are generated by `bob albums sync`; they are not the place to hand-edit the hierarchy.

**The Nadella quotation is resolved.** Bryan’s reference is *Software engineering after code becomes cheap with Satya Nadella*, The Pragmatic Engineer, November 16, 2026. Bob records it as already read on November 17. The reference points to [this Spotify episode](https://open.spotify.com/episode/5ygCxO9NxH38Ns7ghTBDDm). The [publisher’s episode page](https://newsletter.pragmaticengineer.com/p/software-engineering-after-code-becomes) independently summarizes the recommendation to separate harness, memory, and model. The relevant passage is in the answer beginning at 44:12, just before the 45:39 “Owning your AI infrastructure” chapter, rather than exclusively inside that later chapter.

A suitable short quotation is:

> “if you’ve really got your harness, your model, your memory and all coupled, how would you ever get out”

This is a 19-word excerpt, with typographic apostrophes normalized, from the [time-aligned transcript](https://ulisten.ai/channels/pragmatic-engineer/software-engineering-after-code-becomes-cheap-with-satya-nad_0NE89Nzfk20/transcript). Link the article to the [original interview starting at 44:12](https://www.youtube.com/watch?v=0NE89Nzfk20&t=2652s). The exact sentence occurs within that answer; 44:12 is the answer start, not a claimed word-level timestamp. I checked the transcript and publisher’s summary, not the audio waveform. This distinction should stay in the research provenance, not become clutter in the eventual article.

Suggested integration: Nadella’s warning frames why provider independence matters. SASE pursues it by retaining coordination and durable context above several agent CLIs. That flexibility comes with adapter work whenever those CLIs change. This does not establish that wrapping CLIs is the only way to achieve independence, nor that SASE owns or can export every provider’s private runtime state. One quotation is enough; collecting more celebrity endorsements adds little.

**The technical checks change several claims.** The table separates evidence I actually obtained from validation still needed for the final blog. Source paths refer to the SASE revision recorded above; they can be inspected independently of this report.

| Topic | Evidence obtained | Safe conclusion / limit |
|---|---|---|
| Artifact relationships | `docs/reference/artifact-links.md`; read-only `sase artifact link list plan:202610/sase_listen.md -d both -l 20 -j` returned 9 rows: 8 `read`, 1 `implements` | There are real relationships in the current local index for a known plan. This sample does not establish fresh projection, resolved endpoints, or fleet-wide health. I did not run repair or mutate graph state. |
| Research lineage | `src/sase/artifact_links/derive/_research_lineage.py:8` defines `_SWARM_SUFFIXES = ("__a", "__b")`; the routine checks exact same-stem siblings | Automatic lineage from this routine does not cover arbitrary researcher suffixes such as `__cdx`. Other explicit citation/manual-link paths can still record the relationship. This is a concrete automation limit, not a claim that all research links fail. |
| Graph semantics | The same artifact-links reference documents durable relationships, computed projections, queued reads awaiting publication, and separate bead dependencies | A `read` edge proves recorded access, not comprehension. A projection’s existence is not proof of successful execution. Scheduling dependencies are separate from contextual links. These are meaningful limitations to explain. |
| Archive | Audited read of `decisions:agents-sync-publish-only` | Publication survives, import was deleted. Published prompts/pages/provenance do not imply portable session restoration. Do not advertise cross-user restore. |
| Composer | Audited glossary plus `docs/reference/tui/prompt-stacks.md`, `docs/reference/tui/prompt-input.md`, and `docs/reference/tui/prompt-completion.md` | Prompt stacks, raw placeholders, fill-without-launch using `g<`, stash, shared frontmatter, and editing reusable definitions are documented. This is feature inventory evidence, not a usability study or live UI test. |
| LSP | `docs/guides/setup-completion-editor.md:36` and `docs/reference/macros/fields.md:78` | `sase lsp` supplies macro/directive/model/artifact completion and other editor assistance. Keep the LSP capability distinct from the Neovim client integration. |
| Decks/cards/blocks | Audited `glossary:deck`, `glossary:card`, and `glossary:card block` | A deck is presentation only; cards organize detail; optional blocks do not nest. Rewrite the record’s suggestion that these are the storage/transport ownership model. |
| Plugins | `docs/reference/integrations/plugins.md`; `decisions:plugin-commands` | `sase-github` provides GitHub VCS/workspaces; core has bare Git support. Telegram is documented as CLI job scripts, Neovim as standalone editor files, and only selected provider classes use pluggy. Avoid “everything is pluggy.” |
| Goals | `docs/reference/work-units/goals.md`; `src/sase/core/goal_ledger_facade.py`; `decisions:goal-ledger`, `decisions:goals-host-binds` | The durable ledger exists. The checked reference describes binding and claims as later work, while the newer decision specifies the desired binding contract. I did not establish that every launch path implements that contract at this checkout. |
| External files | `docs/reference/artifact-references.md:360` documents explicit immutable copies | Output snapshot creation exists. Automatic, complete, access-aware capture of every external input is a different claim and was not demonstrated. |
| Mentors | `docs/reference/automation/mentors.md` describes matching, scheduler triggers, structured review, and apply workflows | Mechanism is documented. The old usage census and Bryan’s desired warning do not demonstrate present reliability; do not turn them into an unsupported global failure claim. |
| Remote simplification | Bob `sase.md#^replace-remote-machines`, lines 124–127 at the inspected revision | The task is still pending and explicitly proposes hiding remote agents plus notification/tmux handoff. Publication wording must be based on its actual completion state. |

A useful Artifact Links disclaimer is therefore specific: some links come from durable observations, some are derived views, unpublished agents can delay read edges, automatic lineage covers only particular naming conventions, and a link does not prove a result. For anything called “broken,” attach a reproducible symptom and version. For anything called “unused,” attach a dated observation window. Do not fill those categories with guesses just to satisfy the wording of the annotation.

The same discipline matters for the broader proposed future-work anchor. A draft claim could be: “The next step is to connect the work I track in Bob to scoped agent work, preserved evidence, and an explicit human judgment about the result.” Its folds are Bob Task Events, External Input Snapshots, Goals, and Small Teams/Large Codebases. The through-line is what completing a real task requires, not four unrelated product wishes. It belongs in the existing `future` section by default; the conclusion can point back to it without repeating it.

The design discussion should distinguish four things: a Bob task as the person’s source of intent; a bead as scoped machine work; a goal as the durable desired outcome; and evidence as what supports a completion claim. Do not map every Bob task to a `bug` bead, automatically convert every task into a goal, or treat a watcher firing as authorization for arbitrary recurring work. The future integration still needs explicit policies for eligibility, duplicate events, scope changes, and how results return to the person. Those are research conclusions about the missing design, not instructions to implement the integration in this editorial epic.

For the new worked example, recommend an anchor in `how_i_use_sase`, next to Research Swarms. Its current notes name `bob-cli-ux` and suggest concrete numbers: 35 stalled tasks, seven hours, and five defects. Those numbers were not independently verified in this report. Use them only after reading the relevant durable evidence. The cancelled `tracks-subtracks` task should not silently become a mandate to resurrect the older example; the new cancellation-fix record is the live candidate. Keep Research Swarms about the method and let the example show one actual outcome.

**Choices the eventual epic should expose.** These are suggested decision contents, not a submitted plan. The lead should adapt them to the validated epic schema rather than treating this research file as a runnable plan.

| Decision ID | Recommended default | Alternative and consequence |
|---|---|---|
| `interface_caveat` | `retain`: keep Interfaces as one fold about provider-adapter maintenance in the meta-harness beat | `cut`: mark the record cut and omit that separate design caveat; the article is shorter but its independence claim gets less qualification |
| `transition_identity` | `reuse`: preserve `sase_is_many_abstractions` as the rewritten transition fold and add the separate section choice | `replace`: create a fresh transition record, mark the old one cut, and repair its inbound references; retain no duplicate active claim |
| `future_home` | `dedicated`: keep the new anchor in the existing `future` section before the conclusion | `closing`: put it in `close`, move its four folds to `close`, and remove the now-empty Future Work heading from the spine |
| `scaling_claim` | `requirement`: replace the monorepo market prediction with a scoped scaling requirement from Bryan’s experience | `prediction`: retain it only as a clearly labeled personal forecast, without presenting this report as evidence of a market trend |
| `agents_tab_weight` | `fold`: fold Decks/Cards/Blocks into Why a TUI, supported by one screenshot/caption | `anchor`: give the concrete Agents-tab tour its own 100–300-word beat; total anchors rises by one and the article needs that extra budget |

The plugin-type correction, goal/bead distinction, publish-only archive boundary, and pending remote replacement are factual constraints. They should not be offered as “publish the inaccurate version” choices. Similarly, accepting an old disposition does not freeze stale wording. The existing `Fix:` notes are part of the accepted recommendation: narrow “every command” to commands routed through the tool runner, remove unsupported lab-access/chronological-superiority claims, use staged-handoff language, and retain qualifications on old census figures.

**Suggested phase ownership.** The task explicitly requests `xlarge`; every row below respects that instruction. Canonical size guidance says `xlarge` normally causes further planning and is reserved for very large work. That is an execution-cost implication to make visible, not a reason to silently substitute smaller sizes. This table is research for the later epic, not an epic launch. Dependencies below are editorial dependencies; no helper agents were launched for this report.

| Slug / size | Owned records and result | Depends on |
|---|---|---|
| `section_structure` / xlarge | Abstractions annotation, parent-choice move, transition identity decision, stable section/host contract | None |
| `accepted_and_easy` / xlarge | The 55 accepted records plus Usage Limits and Types of Tokens; apply dispositions and accepted Fix notes, record evidence checks still owed, no indiscriminate full prose drafting | `section_structure` |
| `tui_authoring` / xlarge | Composer + Decks/Cards/Blocks, LSP mention, Telegram qualification, concrete demo outline | `section_structure` |
| `provider_independence` / xlarge | Nadella quote + Interfaces; they share the same meta-harness argument and adapter-cost caveat | `accepted_and_easy` |
| `durable_evidence` / xlarge | Artifact Links + Repos vs Directories + Agent Archive; common question is what survives a turn and can be reconstructed | `section_structure` |
| `bead_caveat` / xlarge | Bead Lifecycle fold in the plan/gate explanation; distinguish existing machinery from desired policy | `accepted_and_easy` |
| `plugin_story` / xlarge | Practical plugin anchor and accurate integration taxonomy | `section_structure` |
| `mentor_caveat` / xlarge | Mentor mention, status of the evidence, warning in AI Slop | `accepted_and_easy` |
| `task_to_outcome` / xlarge | New Future Work anchor + Bob Task Events + External Inputs + Goals + scaling requirement | `section_structure` |
| `remote_reality` / xlarge | Remote Machines based on the replacement task’s actual status; leave a publication recheck note if it remains pending | `accepted_and_easy` |
| `example_and_reconcile` / xlarge | The 74th record’s evidence/disposition, sole final spine edit, generated navigation/index reconciliation, final completeness checks | All preceding phases |

Do not let all phases rewrite the album schema or prose spine independently. Give schema ownership to `section_structure` and final spine/generated-view reconciliation to `example_and_reconcile`. Other phases own record files and proposed host text. Bob commands may update shared generated indices and take a vault-wide lock even when source records differ; serialize those mutations or collect proposals for a single controlled application pass. Disjoint record ownership alone is not a guarantee that concurrent CLI mutations are safe.

Use the Bob schema/record interfaces where practical. `bob albums update <stem> --dry-run --input <envelope>` previews schema changes; `bob records update <type> <stem> --dry-run --set ... --note ...` previews record changes. The guarded JSON form of record update supports an expected fingerprint. Read the current command contract before applying, and use only the checkout/access workflow approved for the implementation turn. This report ran no mutating Bob commands.

Completion should be observable: every source highlight maps to one record; every one of the 18 comments has a disposition and rationale; the 74th record has an explicit choice; no scoped record remains `seed`; no scoped record is deferred solely to an imaginary second post; every fold has one existing anchor or the explicit intro-frame exception; fold and host sections agree; no fold cycles exist; the new parent has no direct records; moved track references still resolve; and schema/record checks pass. Rebuild generated views, reconcile the prose spine, and check that `placed` was not used prematurely. If the optional transition replacement or Agents-tab promotion is selected, update the record/status totals accordingly.

Before publishing prose, recheck the few claims tied to deployment or measured usage: remote replacement, local restore behavior, goal binding rollout, mentor usage, artifact-link health, and any copied historical counts. This is distinct from finishing the triage task; the marking work should not stay open merely because publication will occur later.

**Complete disposition ledger.** Stems below identify `sase_blog_zettel/<stem>.md` in Bob. “Accepted” means a highlighted recommendation with no user comment; it does not mean every old sentence is already accurate. “Comment” means one of the 18 annotations assessed above. “New input” is the post-capture record. The intro frame is the existing `sase_blog_contents.md` opening.

| Record stem | Status | Host | Basis |
|---|---|---|---|
| `a_gate_is_an_or_of_ands` | fold | `plan_mode_is_a_gate` | Accepted |
| `a_gate_never_blocks_an_agent` | fold | `plan_mode_is_a_gate` | Accepted |
| `agent_archive` | fold | `agents_are_single_turn` | Comment |
| `agent_cli_installs_and_updates` | fold | `sase_is_a_meta_harness` | Accepted |
| `agent_control_flow` | anchor | — | Accepted |
| `agent_hijack` | fold | `agents_are_single_turn` | Accepted |
| `agents_are_single_turn` | anchor | — | Accepted |
| `agents_launch_agents` | fold | `agents_are_single_turn` | Accepted |
| `ai_slop` | anchor | — | Accepted |
| `alternations` | fold | `agent_control_flow` | Accepted |
| `areas_of_responsibility` | fold | `research_swarms` | Accepted |
| `artifact_links` | anchor | — | Comment |
| `audited_artifact_reads` | fold | `glossary_and_decisions_memory_webs` | Accepted |
| `auto_retry_agent_failure` | fold | `sase_is_a_meta_harness` | Accepted |
| `bead_lifecycle` | fold | `plan_mode_is_a_gate` | Comment |
| `beads_and_birds` | fold | `plan_mode_is_a_gate` | Accepted |
| `bob_task_events` | fold | `future_work` | Comment |
| `breadth_and_depth` | fold | `sase_is_too_complex` | Accepted |
| `commit_tags` | fold | `host_owned_completion` | Accepted |
| `decks_cards_and_blocks` | fold | `why_a_tui` | Comment |
| `delete_stuff` | fold | `sase_is_too_complex` | Accepted |
| `evals` | fold | `agent_control_flow` | Accepted |
| `every_command_is_a_record` | fold | `the_machine_is_the_bottleneck` | Accepted |
| `everything_is_a_plugin` | anchor | — | Comment |
| `example_bob_project_cancellation_fix` | anchor | — | New input |
| `fighting_slop` | fold | `ai_slop` | Accepted |
| `files_not_tracked_by_a_vcs` | fold | `future_work` | Comment |
| `finalizers` | fold | `host_owned_completion` | Accepted |
| `five_layers_of_yaml` | fold | `mayor_vs_cockpit` | Accepted |
| `gate_answers_carry_inputs` | fold | `plan_mode_is_a_gate` | Accepted |
| `glossary_and_decisions_memory_webs` | anchor | — | Accepted |
| `goals` | fold | `future_work` | Comment |
| `host_owned_completion` | anchor | — | Accepted |
| `implemented_before_the_codex_app` | cut | — | Accepted |
| `inspired_by_the_sase_paper` | fold | intro frame | Accepted |
| `interfaces` | fold | `sase_is_a_meta_harness` | Comment |
| `jobs_are_deterministic` | fold | `mayor_vs_cockpit` | Accepted |
| `layers_of_prompt_management` | fold | `agent_control_flow` | Accepted |
| `mayor_vs_cockpit` | anchor | — | Accepted |
| `memory` | fold | `glossary_and_decisions_memory_webs` | Accepted |
| `memory_and_docs_are_the_same` | fold | `glossary_and_decisions_memory_webs` | Accepted |
| `mentors` | fold | `ai_slop` | Comment |
| `microsoft_ceo_thinks_model_agnostic_architecture_is_good` | fold | `sase_is_a_meta_harness` | Comment |
| `model_alias_pools` | fold | `sase_is_a_meta_harness` | Accepted |
| `monorepo_tools_are_trending` | fold | `future_work` | Comment |
| `multi_provider_swarms` | fold | `research_swarms` | Accepted |
| `one_workspace_per_agent` | fold | `the_machine_is_the_bottleneck` | Accepted |
| `optimal_experience_not_optimal_performance` | fold | `mayor_vs_cockpit` | Accepted |
| `out_of_tokens` | anchor | — | Accepted |
| `plan_gates_have_five_outcomes` | fold | `plan_mode_is_a_gate` | Accepted |
| `plan_mode_is_a_gate` | anchor | — | Accepted |
| `plans_that_scale` | fold | `plan_mode_is_a_gate` | Accepted |
| `recursive_sase_improvement` | fold | `swes_only_build_factories_now` | Accepted |
| `remote_machines` | fold | `the_machine_is_the_bottleneck` | Comment |
| `repos_vs_directories` | fold | `artifact_links` | Comment |
| `research_swarms` | anchor | — | Accepted |
| `sase_is_a_meta_harness` | anchor | — | Accepted |
| `sase_is_many_abstractions` | fold | `sase_is_a_meta_harness` | Comment |
| `sase_is_too_complex` | anchor | — | Accepted |
| `skills_should_be_procedural_memories` | fold | `glossary_and_decisions_memory_webs` | Accepted |
| `subagents_are_not_enough` | fold | `agents_are_single_turn` | Accepted |
| `swes_build_the_software_factory` | fold | intro frame | Accepted |
| `swes_only_build_factories_now` | anchor | — | Accepted |
| `the_auto_directive` | fold | `plan_mode_is_a_gate` | Accepted |
| `the_fork_macro` | fold | `agents_are_single_turn` | Accepted |
| `the_machine_is_the_bottleneck` | anchor | — | Accepted |
| `the_prompt_composer` | anchor | — | Comment |
| `the_wait_directive` | fold | `agent_control_flow` | Accepted |
| `tree_shaker_not_a_jelly_maker` | anchor | — | Accepted |
| `turn_session_clan_tribe` | fold | `agents_are_single_turn` | Accepted |
| `types_of_tokens` | cut | — | Comment |
| `usage_limits_and_api_costs` | fold | `sase_is_a_meta_harness` | Comment |
| `what_came_before` | fold | `research_swarms` | Accepted |
| `why_a_tui` | anchor | — | Accepted |
| `future_work [new]` | anchor | — | Proposed host |

The ledger contains no fold-to-fold chain and gives every existing record a disposition. Its counts apply to the recommended defaults, including reuse of the transition identity and the Agents-tab fold.

**Source and verification record.** The primary task, reference annotation block, schema, all 74 record files, prose spine, and remote replacement task were read from the opened Bob checkout. The source files are `sase_blog_v1_draft.md`, `ref/notes/sase_blog_zettel_261208.md`, `sase_blog_zettel.md`, `sase_blog_zettel/*.md`, `sase_blog_contents.md`, and `sase.md`. The relevant [Bob task snapshot](https://github.com/bobs-org/bob/blob/67610923ecd09160b05ce45a052f93d1dc328516/sase_blog_v1_draft.md) and [annotation snapshot](https://github.com/bobs-org/bob/blob/67610923ecd09160b05ce45a052f93d1dc328516/ref/notes/sase_blog_zettel_261208.md) require access to Bryan’s repository.

For reproducibility, the main checked SASE sources are the [artifact-link reference](https://github.com/sase-org/sase/blob/4cb2ec9d0cbe85df3e71a2cd8db6496b400186be/docs/reference/artifact-links.md), [research-lineage implementation](https://github.com/sase-org/sase/blob/4cb2ec9d0cbe85df3e71a2cd8db6496b400186be/src/sase/artifact_links/derive/_research_lineage.py), [plugin inventory](https://github.com/sase-org/sase/blob/4cb2ec9d0cbe85df3e71a2cd8db6496b400186be/docs/reference/integrations/plugins.md), and [goal reference](https://github.com/sase-org/sase/blob/4cb2ec9d0cbe85df3e71a2cd8db6496b400186be/docs/reference/work-units/goals.md). Repository files were read locally after the required repository-open workflow, not fetched through those URLs.

Audited memory reads covered the decisions roster, `decisions:agents-sync-publish-only`, `decisions:goal-ledger`, `decisions:goals-host-binds`, `decisions:handoffs-end-through-host-completion`, `decisions:adapters-normalize-harnesses`, `decisions:plugin-commands`, and `decisions:corpus-before-mechanism`, plus relevant glossary strands. These govern factual recommendations; this research proposes no changes to those memories. The later epic should cite the governing decisions explicitly.

No code tests or UI demonstrations were run: this was a source-and-contract investigation with one read-only artifact-link sample. “Documented,” “observed in the index,” “user-reported,” and “proposed” have intentionally different meanings throughout. The report does not claim a clean end-to-end artifact graph, working remote replacement, successful archive restoration, or universal goal binding.

The intended next deliverable is a validated epic using the chosen decisions and the coverage ledger, followed by the authorized editorial changes. This report itself does not mark the Obsidian task complete or launch that work.
