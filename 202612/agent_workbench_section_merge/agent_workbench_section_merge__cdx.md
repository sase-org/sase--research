# Should the SASE blog merge “VCS” and “Tools + Compute”?

Independent research by **cdx**, 2026-12-05.

**Recommendation: yes—merge their operational material under “Workspaces, Checks & Commits,” and move “Monorepo Tools are Trending” to Future Work.** The result would contain five existing zettels, each answering part of one reader question: *How does SASE let multiple agents change code, run checks on a shared machine, and leave a traceable commit?*

This is an editorial recommendation for the current corpus, not a claim that version control and tool execution are the same subsystem. Keep their distinctions visible inside the section. A simple concatenation under “Infrastructure” would lose much of the benefit.

I inspected the album’s live schema, all 66 records’ section/status/claim fields, the six affected records’ available list items, Bob’s album glossary and contracts, relevant SASE decisions and documentation, and external writing about agent infrastructure and navigation labels. I did not consult the other researchers’ reports, transcripts, summaries, or findings. I made no changes to the Bob vault.

The conclusion is grounded principally in the authored claims. Every record currently has `status: seed`; this is an assessment of a developing outline, not a measurement of finished chapter length or a line-by-line review of a complete article. The precise name remains an editorial judgment; no reader usability test was performed.

**What the album actually contains**

The album describes its purpose as “Topic-sized pieces of my SASE posts, one claim per record, in my own voice.” Its `section` field is required and single-valued. It has 16 choices; the relevant adjacent choices are `plan` → Artifacts, `project` → VCS, `tools` → Tools + Compute, and `automation` → Config, Plugins, and Services. Both `walk_by` and `index_group_by` are `section`. These labels organize the generated index and navigation, rather than being merely free-form headings. [L1–L3]

| Existing section | Records | What they currently cover |
| --- | ---: | --- |
| VCS (`project`) | 4 | Commit provenance, host-owned completion, a monorepo-tools prediction, workspace isolation |
| Tools + Compute (`tools`) | 2 | Recorded commands and failure triage; contention for a shared machine |
| Config, Plugins, and Services | 4 | Plugins, layered configuration, deterministic jobs, automated reviewers |
| Turn < Session < Clan < Tribe | 8 | Agent lifecycles, finalizers, session continuity, coordination and presentation |
| Artifacts | 6 | Plans, beads, audited reads, links, artifact storage choices |
| Agent CLIs | 4 | Provider installation, retries, model independence, usage limits and API costs |
| Future Work | 9 | Proposed extensions, including archives, external-file snapshots and remote machines |

The sizes support trying a merger: the two sections together have six seeds, comparable to existing six-record categories. But size alone is not a reason to combine them. The stronger evidence is their causal relationship and the fact that the current VCS category already reaches beyond version-control mechanics.

Here is the complete affected inventory and my proposed treatment. Claim summaries below preserve the distinction between an authored assertion and independently verified product behavior.

| Record in `sase_blog_zettel/` | Present home | Current claim, summarized | Proposed role |
| --- | --- | --- | --- |
| `one_workspace_per_agent.md` | VCS | Each agent has an isolated clone and clones other repos locally; stronger separation has infrastructure costs. | Open the new section: where concurrent work happens. |
| `the_machine_is_the_bottleneck.md` | Tools + Compute | Multiple agents compete for workstation capacity, motivating scheduling. | Explain the resource constraint created by parallel work. |
| `every_command_is_a_record.md` | Tools + Compute | Expensive command runs retain ownership, fingerprints and output; failures receive triage labels. | Explain how checks become inspectable evidence. |
| `host_owned_completion.md` | VCS | Host-owned completion grew from a workaround into an asset. | Explain who settles the work and creates commits. |
| `commit_tags.md` | VCS | Commit tags identify the agent and assigned artifacts. | Close with the provenance the workflow leaves behind. |
| `monorepo_tools_are_trending.md` | VCS | Specialized monorepo tools will become more popular. | Move to Future Work; this is a market prediction rather than a step in SASE’s present workflow. |

The monorepo record also contains a reminder to add references from an earlier task. I did not treat its forecast as established market evidence. If it is essential to this section’s argument, keep it as a short closing outlook and supply those references; it should not determine the category’s name. [L1]

**Why the merger is more than a convenient umbrella**

The shared subject is the management of work outside the model’s response: where changes live, when expensive commands run, what evidence they produce, who commits, and how the result is attributed. There is a readable progression:

**isolated workspace → capacity for checks → recorded verification → host completion → commit provenance**

This is a proposed explanation order, not a claim that every SASE turn follows a single mandatory pipeline. Research turns, unsuccessful work, and handoffs can follow different paths.

Most significantly, SASE already has an explicit bridge between command execution and version-controlled results. Prepared host completion binds a declaration to an exact verification command and repository observations. Eligible successful verification can lead the host to run finalizers without another model turn. Changed repository state or failed eligibility leads to recovery instead. Verdict receipts can support an explicitly opted-in completion policy for known/flaky failures, but they neither redefine the command’s exit code nor skip execution. This makes verification and completion appropriate neighbors in the explanation. [L4–L5]

The other bridge is capacity. Separate clones isolate edits but still share a machine’s CPU, memory, storage, and other resources. The current tool documentation describes optional per-host concurrency caps for named tools across projects, FIFO waiting, and retained admission evidence. It also documents exemptions and fail-open behavior. Thus the blog can connect workspace isolation to resource management without implying that clones are security sandboxes or that SASE implements an unrestricted cluster scheduler. No tool is capped by default; the draft’s scheduling claim needs that qualification. [L4, L6]

Two external examples help assess this framing. Anthropic’s long-running-agent article groups environment initialization, incremental progress, Git history and testing around reliable work across sessions. That supports telling a lifecycle story rather than organizing solely by tool names. It does not establish SASE’s particular guarantees. [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents).

Conversely, Anthropic’s Managed Agents account separates the session log, harness and execution environment behind distinct interfaces. It is useful counterevidence to an indiscriminate “everything is infrastructure” merger: mechanisms can participate in one workflow while retaining different responsibilities. An editorial merger should expose those responsibilities, not suggest an architectural consolidation. [Scaling Managed Agents: Decoupling the brain from the hands](https://www.anthropic.com/research/managed-agents).

**The name should help you find the records**

My first choice is **🛠️ Workspaces, Checks & Commits**. “Workspaces” identifies isolation, “Checks” anchors both verification records and the compute they consume, and “Commits” identifies completion and provenance. It is slightly longer than the existing labels, but much more predictive than a generic umbrella. A one-sentence scope description can make the compute aspect explicit:

> How SASE isolates parallel code changes, manages the machine capacity needed to check them, and records the resulting commits.

“Checks” is intentionally narrower than “Tools.” Both current tool-category claims center on tests and their execution. If that category later fills with unrelated actions—browser operations, media processing, external-service calls—this title should be reconsidered rather than stretched to cover them.

| Candidate | Assessment |
| --- | --- |
| **Workspaces, Checks & Commits** | Best fit for these records and for scanning the album. Compute needs the scope sentence or a subheading. |
| **From Workspaces to Commits** | Strong alternative for a published chapter title. Communicates progression, but makes verification less visible in navigation. |
| **Execution & Verification** | Good for tools, checks and capacity; weaker for commit attribution and repository isolation. |
| **Engineering Infrastructure** | Broad enough, but also seems to include plugins, configuration, services, providers and artifacts. Weak boundary against neighbors. |
| **Runtime** or **Execution Environment** | Suggests where code executes; does not clearly promise completion policy or provenance. |
| **Control Plane** | Already describes much of SASE in the “What is SASE?” material; too broad for this one category. |
| **VCS, Tools & Compute** | Preserves keywords, but leaves the reader to infer the common argument. |

This preference is consistent with Nielsen Norman Group’s guidance that category labels should predict their contents and that forced parallel wording can reduce clarity. That guidance concerns navigation; applying it to a private writing album is an analogy, not experimental evidence for this exact title. [3 Common IA Mistakes](https://www.nngroup.com/articles/3-ia-mistakes/).

**A concrete outline and its boundaries**

For the eventual prose, I would use three internal movements:

1. **Workspaces: isolate the changes.** Explain the per-agent workspace and the cost of clones. Establish the concrete problem of several agents working simultaneously.
2. **Checks and compute: share capacity and retain evidence.** Introduce the machine bottleneck, then recorded executions and triage. Make clear that an execution record, a failure classification, and a completion decision are different things.
3. **Commits: let the host finish and preserve provenance.** Explain host-owned completion, with prepared verification as the connecting example, and finish with commit tags.

A possible opening, offered as draft wording rather than a quotation from your notes:

> Running several agents creates two problems: keeping their edits separate and sharing the machine they run on. SASE gives the work its own workspace, records the expensive checks, and lets the host finish the turn’s commits. Those commits then point back to the agent and its assigned artifacts.

This outline requires a boundary against nearby categories:

| Neighbor | Keep there | Mention here only to connect the argument |
| --- | --- | --- |
| Turn / Session / Clan / Tribe | Definitions, continuation, agent coordination, general finalizer protocol | The agent’s declaration hands completion to the host. Avoid retelling the whole finalizer mechanism. |
| Gates | Human decisions and their handoffs | Any approval required by a particular workflow. |
| Artifacts | Plans, beads, links, audited reads, sidecar/directory policy | Commits can identify the artifacts associated with the work. |
| Config, Plugins, and Services | How behavior is configured or extended; jobs and reviewers | A named-tool capacity cap is configurable. Leave configuration-stack mechanics in their current home. |
| Agent CLIs | Provider installation, retries, model usage and cost | Distinguish local command capacity from model-token availability. |
| Future Work | Predictions and proposed extensions | Point forward to monorepo tooling without presenting the forecast as implemented SASE behavior. |

In particular, leave `finalizers.md` in the lifecycle category and `host_owned_completion.md` in the merged category. The former answers “How does a turn end?”; the latter should answer “Why is committing the result a host responsibility?” If their eventual prose duplicates, shorten the former to the protocol and cross-reference the latter’s worked example.

Do not move `remote_machines.md` merely because it mentions compute, or `repos_vs_directories.md` merely because it mentions repositories. Their current claims concern future fleet operation and artifact-storage policy respectively. Categorize the argument, not the nouns.

**The strongest alternative is to keep two sections with clearer names**

If preserving a small, searchable taxonomy matters more than constructing a blog narrative, keep the split and rename:

- VCS → **Workspaces & Commits**: workspace isolation, host completion, commit tags.
- Tools + Compute → **Checks & Compute**: recorded runs, failure triage, machine capacity.

Move the monorepo prediction to Future Work in this alternative too. Add a short transition from recorded checks to host-owned completion. This is preferable to a vague merged “Infrastructure” bucket.

| Criterion | Keep present labels | Rename and keep separate | Merge as recommended |
| --- | --- | --- | --- |
| Fit to the current five operational claims | Uneven: VCS is narrower than its contents | Strong | Strong |
| One continuous explanation of parallel work | Reader supplies the connection | Needs an explicit transition | Strongest |
| Separate lookup of checks vs commits | Strong | Strongest | Good if the name and prose structure stay concrete |
| Distinction from configuration/services | Mostly clear | Clear | Clear with the stated scope; poor with “Infrastructure” |
| Cost now | None | Two labels and one reclassification | One surviving label, three record reclassifications, retired choice |
| Fit if unrelated tool topics accumulate | Flexible tools bucket | Flexible tools bucket | Would need a revised name or another split |

For this particular album, I favor the merger because it exists to assemble topic-sized writing claims, all six affected records are seeds, and five already form a coherent explanation. The rename-only alternative remains defensible if your everyday use is primarily rapid retrieval rather than drafting.

**What adopting the recommendation would entail in Bob**

This is a change to a schema and record membership, not a manual rewrite of generated headings. Bob’s glossary and `decisions:album-tracks-are-stored-projections` establish that tracks are read-only projections owned by `bob albums sync`. [L2–L3]

The smallest migration would retain the existing stored choice key `project`, change its display label to “🛠️ Workspaces, Checks & Commits,” reassign the two `tools` records to `project`, and reassign `monorepo_tools_are_trending` to `future`. Once no record uses `tools`, remove that choice. Retaining `project` avoids an unnecessary key/path rename; the album already separates keys from display labels (`plan` displays as Artifacts, for example).

That produces **15 section choices, five records in the merged section, ten in Future Work, and still 66 records overall**. No claims need to be merged or deleted.

The documented schema API supports changing a choice’s label and removing an unused choice. It explicitly refuses a direct choice merge or key rename. Reassign records through the record writer before removing the now-empty choice; inspect previews and fresh fingerprints when implementing. Refresh the index, walks and generated tracks afterward. Links to the retired `tracks/section/tools.md` projection would need checking; do not assume the retired path becomes an alias. None of these changes was performed by this research. [L3]

One subtle limitation matters for the writing decision: **merging the category will not arrange its records into the proposed narrative order**. Bob groups by declared choice order and sorts records within a group by title. The generated merged track would therefore not automatically open with workspace isolation. Use the causal sequence above when composing the actual post; a category merger is not a substitute for editing its prose order. No new ordering machinery is needed to decide this question. [L2–L3]

A quick trial is enough before committing to the structure: preview these five claims together in a separate writing outline, then try locating (a) why checks wait, (b) who commits, and (c) how a commit identifies its author and artifacts. If the proposed name makes all three predictable and the opening paragraph carries the five claims without a digression, adopt the merger. If checks become an independent, substantial essay or the label keeps drawing unrelated integration material, use the two renamed sections instead. This is a proposed qualitative check, not a test already conducted.

**Evidence and reproducibility**

- **L1 — Live Bob input, 2026-12-05.** Read through `bob props show sase_blog_zettel.md -f json`, `bob records show sase_blog_zettel`, a scoped `bob query` table of `section`, `status`, and `claim` for `type = [[record]]` under `"sase_blog_zettel"`, a scoped `file.lists` query for `project`/`tools`, and `bob records show sase_blog_zettel one_workspace_per_agent -f json`. Album fingerprint observed: `sha256:c6ee5e9afccad9b6e4e6d85b870e016fb26bb82152ca1827b014678b1f72e14f`; schema fingerprint: `sha256:bba551fcb1c39953256740b2564e1395adead6c72191fdd691b39df6b7431219`. The query returned 66 records, independently matching the records API. Queries emitted ambiguity warnings for unrelated vault links; the selected target paths and counts matched.
- **L2 — Audited Bob memory reads.** `glossary:album-note`, `glossary:album-track`, `glossary:record-note`, and `decisions:album-tracks-are-stored-projections`, through `sase memory read` in the opened bob-cli checkout. The decisions roster was consulted before recommending changes.
- **L3 — Bob album contract.** [bob-cli `docs/records.md`](https://github.com/bobs-org/bob-cli/blob/2c83b5b72434ecbbb32d4a79836136c37ec5a11d/docs/records.md), especially grouping, album tracks, updating an album schema, and record walks. Read from the checkout opened by `sase repo open bob-cli`; revision `2c83b5b72434ecbbb32d4a79836136c37ec5a11d`.
- **L4 — Audited SASE memory reads.** Glossary entries for Tool Run, Receipt, SASE Workspace, SASE Monitor, Stitch and Patch; decisions `handoffs-end-through-host-completion`, `receipts-prove-before-they-skip`, `record-before-admit`, `triage-annotates-does-not-change-exit-codes`, and `corpus-before-mechanism`. Supersession notices were retained in interpreting historical decisions. The corpus-first decision favors evaluating these actual seeds rather than inventing a larger taxonomy in anticipation of hypothetical material.
- **L5 — Prepared completion.** [SASE monitor documentation](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/docs/reference/automation/monitors.md#prepared-host-completion), read from the current checkout at revision `25d7ede23fe53bb568283b7fb90f8b758c9ac304`. Used for the completion mechanism, not as a command recipe; current finalizer instructions govern actual execution.
- **L6 — Tool capacity.** [SASE tools documentation, Admission](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/docs/reference/automation/tools.md#admission), same revision. This supports the narrower claims about optional per-host named-tool caps and their limitations.
- **External sources**, accessed 2026-12-05: Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents), 2025-11-26; Anthropic, [Scaling Managed Agents: Decoupling the brain from the hands](https://www.anthropic.com/research/managed-agents), 2026-04-08; Page Laubheimer / Nielsen Norman Group, [3 Common IA Mistakes](https://www.nngroup.com/articles/3-ia-mistakes/), 2023-04-16. These are supporting sources, not a personalized reading list.
