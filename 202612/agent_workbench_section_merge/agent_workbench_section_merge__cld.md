# Should "💾 VCS" and "🛠️ Tools + Compute" become one section of the SASE Blog Zettel album?

> **Research query:** Bryan is considering merging the "VCS" and "Tools + Compute"
> sections of the `~/bob/sase_blog_zettel.md` album note (open task
> `sase_blog.md ^merge-vcs-tools`, created 2026-12-05). Decide whether merging is the
> right approach. If it is, recommend a name for the merged section. If it is not,
> recommend a different approach.

Researcher: cld · 2026-12-05 · Album state read at vault HEAD `abfa09428` (66 records,
16 section choices); SASE repo HEAD `25d7ede23f`.

## Bottom line

**Yes, merge them.** The two sections are two halves of one mechanism. An agent gets
its own workspace and runs expensive commands as recorded ToolRuns on a shared, scarce
machine. The host, not the agent, then commits the result with SASE tags. That commit
is allowed only when ToolRun verdict receipts still cover the run. The code wires these
together: a `verify` monitor may complete host finalization on a nonzero exit only
when "a covering, unexpired verdict receipt for that exact ToolRun still holds at the
host's precommit recheck" (`src/sase/macros/skills/sase_monitor.md:105-110`). Split
across two headings, the receipt pays off in a different section from the one that
sets it up.

Four more signals point the same way:

- Neither label has ever settled. VCS was renamed five times and Tools three times;
  three of the VCS renames and all three Tools renames came in one ten-minute burst on
  Dec 3.
- The SASE paper's **Agent Execution Environment** already covers five of the six
  records.
- Earlier triage leaves each section with about two surviving beats.
- You merged Services and Plugins yesterday on the same reasoning, and the earlier
  album research expects the tour to shrink toward 8–10 headings.

**Name: `🧰 Agent Workbench`.**

- It covers all six records: the bench (a workspace), the tools on it (ToolRuns), the
  power it draws (compute), and how finished work leaves it (host-owned commits).
- It pairs with "Agent CLIs" in the table of contents.
- It completes the cockpit/workbench contrast your own records already set up. The
  cockpit (the TUI, the "pocket cockpit") is where you sit; the workbench is where the
  agents sit.
- It reuses the paper's description of the AEE: "a workbench built for agents, not
  humans."
- No existing SASE term uses "workbench".

If you'd rather keep your usual list-style name for merged sections, use
**`🧰 Workspaces, Tools, and Compute`**. Either way, **drop "VCS" from the label**: none
of the four records is about version control systems as such. They are about isolation
(whose clone) and authority/provenance (who commits, and what the commit says).

**Mechanics:** keep the `tools` choice key, move the four `section: project` records
to it, remove the `project` choice, then relabel. That is the same three steps (move,
remove, relabel) you used for Services and Plugins on Dec 4, and `bob albums sync`
already removes the orphaned track page.

## What the two sections hold today

| Record | Section now | Claim (abridged) | Prior consensus disposition¹ |
| --- | --- | --- | --- |
| `one_workspace_per_agent` | 💾 VCS (`project`) | Every agent gets its own clone; more isolation than worktrees, at an infrastructure cost | Keep (short); define the isolation, mention `share_git_objects` |
| `host_owned_completion` | 💾 VCS | Started as a hack, became an asset | Keep (rewrite); absorb `finalizers` + `commit_tags` |
| `commit_tags` | 💾 VCS | Every commit names its agent and assigned artifacts | Merge into `host_owned_completion` |
| `monorepo_tools_are_trending` | 💾 VCS | Monorepo tooling is about to get popular | Cut (unanchored prediction; odd next to SASE's polyrepo design) |
| `every_command_is_a_record` | 🛠️ Tools + Compute (`tools`) | Expensive commands are ToolRuns with owner, fingerprints, retained output; triage labels failures | Keep (lead) |
| `the_machine_is_the_bottleneck` | 🛠️ Tools + Compute | With ten agents on one workstation, the machine is the scarce resource; SASE schedules like a cluster | Keep; reconcile the "what is scarce?" story |

¹ From the Dec 4 consolidated claims review
(`research:202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review.md`),
which also says to move the shipped `%dispatch` half of `remote_machines` (now under
Future Work) "next to `the_machine_is_the_bottleneck`."

Section sizes, measured from record frontmatter:

| Section | Records | Claim words |
| --- | --- | --- |
| 💾 VCS | 4 | 101 |
| 🛠️ Tools + Compute | 2 | 62 |
| **Merged** | **6** | **163** |
| For scale: What is SASE? / Prompt language / Artifacts | 6 / 6 / 6 | 184 / 187 / 130 |
| For scale: Turn < Session < Clan < Tribe (largest in the tour) | 8 | 269 |

The merged section would be the same size as three existing tour sections, and smaller
than Turn. Size is not a reason to hold back.

## Evidence for merging

### 1. One pipeline in the code, not two topics

Walk one change through SASE and you touch every record in both sections, in order:

1. **Workspace.** "Each SASE agent claims exactly one workspace until completion"
   (glossary: *Sase Workspace*). → `one_workspace_per_agent`
2. **ToolRun.** Expensive commands in that workspace are recorded "before they are
   admitted", with before/after fingerprints of the tree (`decisions:record-before-admit`,
   glossary: *Tool Run*). → `every_command_is_a_record`
3. **Machine.** Those runs, and the agents themselves, compete for one host: runner
   slots (`max_running_agents: 10` in `default_config.yml`), FIFO tool admission, and
   per-agent scopes after the October OOM. → `the_machine_is_the_bottleneck`
4. **Receipt → completion.** A verdict receipt "proves that a named verification ran
   with a trustworthy verdict on an exact fingerprint, so host-owned prepared completion
   can consult it" (`decisions:receipts-prove-before-they-skip`). The agent never
   commits; host finalizers do (`decisions:host-owned-completion`).
   → `host_owned_completion`
5. **Tagged commit.** The commit the host lands carries the provenance. Since
   2026-11-01, **677 of 677** sase commits carry `SASE_AGENT=` and `SASE_TYPE=`, 676
   carry `SASE_MODEL=`, **447 (66%)** carry `SASE_BEAD=`, and 37 carry `SASE_PLAN=`
   (measured at `25d7ede23f`). → `commit_tags`

Today the post would explain ToolRuns and triage in 1.8, after already explaining
host-owned commits in 1.7. The best sentence either section can print is "the host
commits only when the receipts check out", and it needs both halves to make sense.
Merged, steps 1–5 read as one story from clone to commit.

### 2. Both labels have churned, which means neither fits its contents

From the album's git history (`albums: update … choice.set section/…` commits):

- **`project`:** 📁 Project → 📁 Projects → 💾 VCS (Nov 17) → 💾 Projects + VCS →
  💾 VCS + Projects → 💾 VCS (Dec 3, 14:31–14:36).
- **`tools`:** 🛠️ Tools (Nov 25) → Tools + Machines → Tools + Capacity → Tools + Compute
  (Dec 3, 14:32–14:40). In the same window the 💥 Fleet section was deleted and
  `remote_machines` moved to Future Work.

You were reworking these two labels together, inside the same ten minutes. The `tools`
key was even kept empty until Dec 4 so it could hold the "Compute" half. The churn says
the line between the two sections is in the wrong place. It does not say the material
is weak.

### 3. The paper the post claims as its lineage already groups them

Hassan et al., *Agentic Software Engineering: Foundational Pillars and a Research
Roadmap* (arXiv:2509.06216, v4, §4.3.2 "An Optimized Workbench for the Agent: The AEE"),
defines the Agent Execution Environment as "a workbench built for agents, not humans,"
and lists what it needs:

| AEE requirement (paper, §4.3.2 / §4.2.4) | Album record |
| --- | --- |
| "each agent should have an isolated, reproducible workspace with scoped credentials" | `one_workspace_per_agent` |
| test runners should "provide diagnostics, test results, and runtime traces in machine-readable formats" | `every_command_is_a_record` |
| "monitoring infrastructure … flagging agents that are incurring unexpectedly high computational costs" | `the_machine_is_the_bottleneck` |
| the AEE "returns the CRPs and MRPs for human review" | `host_owned_completion` |
| a "'frozen' audit trail, including versioned links to the exact BriefingScript/MentorScript, tools, and agent trajectory" | `commit_tags` |
| — | `monorepo_tools_are_trending` (no match; it is an industry prediction) |

SASE's own docs already use this pairing. `docs/contribute/acknowledgements.md` and the
draft `why-coding-agents-need-orchestration` post say the TUI echoes the paper's ACE
and AXE echoes the AEE. Your intro (`inspired_by_the_sase_paper`) introduces the paper,
so a section shaped like the AEE ties the tour back to the intro at no cost.

*Hedge:* your reading task for the paper is still queued and the ref has two highlights.
The claims review already flagged "the paper, unread." Before the section names the AEE
explicitly, read §4.3.2 (about a page). The name "Agent Workbench" stands on its own as
plain English either way.

### 4. After triage, two thin sections become one solid one

If the Dec 4 dispositions hold, VCS keeps two beats: workspace, and host completion
(with commit tags folded in). Tools + Compute keeps two: ToolRuns and the machine. Two
headings with two beats each make for a choppy tour. One heading with four beats, plus
the shipped `%dispatch` half of `remote_machines`, carries a real argument. The merge
also holds whatever triage decides: whether or not `commit_tags` folds in or `monorepo`
is cut, the merged section stays coherent.

### 5. You already have a precedent and a forecast

- **Precedent:** `^merge-service-plugins` (done 2026-12-05) merged two thin
  infrastructure sections into one compound section without loss.
- **Forecast:** the Dec 4 "from album to v1" consolidation said: "Expect to land nearer
  8–10 sections than 16." Merging VCS and Tools is one of the cheapest steps toward that.

## Evidence against, and why it doesn't outweigh the case for merging

| Objection | Weight | Response |
| --- | --- | --- |
| The sections answer different reader questions: "can I trust what lands?" vs "how do ten agents fit on one machine?" | Medium | Both questions are about the agent's working environment. The receipt mechanism is where they meet: trust in what lands *depends on* recorded commands. Keep both questions as beats in one section. |
| Two-record sections are normal in this album (Gates, Slop, How I use SASE) | Low | True, so size alone doesn't force the merge. The merge rests on the shared mechanism, not on size. |
| "VCS" has a trust story waiting for it: the Dec 4 "last call" round proposed a **No Pull Requests** record (5,219 commits without a code-review PR since 2026-08-10), still uncaptured | Medium | It fits the merged section well, as the "how work leaves the bench" beat next to host completion and commit tags. You can also park it in `not_ready` as an honesty beat. It doesn't need its own heading. |
| Naming the section after the paper's AEE over-claims lineage you haven't read | Medium | Handled by the hedge above. "Agent Workbench" doesn't cite the paper. Only the optional opening sentence does. |
| `monorepo_tools_are_trending` doesn't fit a "workbench" frame | Low | It doesn't fit "VCS" well either; it is a prediction. Keep it as the section's closing line (many agents committing to one repo means merge and review pain, so monorepo tooling will boom), or move it to Future Work. |

## Alternatives considered

| Option | Verdict | Why |
| --- | --- | --- |
| **A. Merge into one section (recommended)** | ✅ | Shared mechanism, one-sentence thesis, paper-shaped, holds up under triage. |
| B. Keep both as they are | ❌ | Leaves the receipt → commit payoff split across headings, keeps two churn-prone labels, and works against the 8–10 section target. |
| C. Dissolve VCS instead: move `host_owned_completion` + `commit_tags` to Turn (next to `finalizers`), move the workspace record to Tools, rename Tools "Workspaces + Compute" | ❌ | Turn is already the largest tour section (8 records / 269 claim words), and it would grow to 10. It also explains commits *before* the reader has met the receipts that gate them. Host completion ends the turn, but its mechanism lives in workspaces, receipts, and commits. Consider the reverse instead: fold `finalizers` into `host_owned_completion` in the merged section, as the claims review suggests ("the host picks the door"). |
| D. Merge only Tools + Compute into Agent CLIs (a "scarcity" cluster with `usage_limits_and_api_costs`) | ❌ | It resolves the "what is scarce?" contradiction neatly ("tokens cap my month, the machine caps my hour"), but ToolRuns have nothing to do with agent CLIs. Handle scarcity with one cross-reference sentence instead. |
| E. Merge Tools + Compute into Config, Plugins, and Services | ❌ | That section is about how SASE is configured and extended. Compute and ToolRuns are runtime behavior. It would also undo a merge you finished this morning. |
| F. Merge under the literal concatenation "VCS, Tools + Compute" | ⚠️ | Accurate to the past, but it keeps the misleading "VCS" and reads like an inventory, not an abstraction. |

## The name

**Criteria** (drawn from your own rename history):

1. It must cover all six records, including commits.
2. A reader who has never heard of SASE should get it from the table of contents.
3. It must match the album's style. You drop articles ("The Agent CLI" → "Agent CLI",
   Nov 17; "The Demos" removed) and prefer short noun phrases ("Gates", "Artifacts",
   "Memory", "Agent CLIs").
4. It must not collide with existing SASE or bob terms (*Sase Project*, *Project Note*,
   *Sase Workspace*, *Sase Scheduler*).
5. Ideally it ties into the thesis or the intro.

| Candidate | Covers all 6 | Clear in TOC | Style fit | Collision-free | Thesis tie | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| **🧰 Agent Workbench** | ✅ bench, tools, power, outbox | ✅ | ✅ pairs with "Agent CLIs" | ✅ ("workbench" appears only in one CSS comment) | ✅ paper's AEE; cockpit ↔ workbench | **Recommended** |
| 🧰 Workspaces, Tools, and Compute | ⚠️ commits only implied | ✅ | ✅ matches "Config, Plugins, and Services" | ⚠️ "workspace" is a precise SASE term for just one of the four beats | — | **Fallback** |
| 🏭 Factory Floor | ✅ | ⚠️ cute | ❌ metaphor; section labels are plain | ✅ | ⚠️ overloads the "software factory" thesis, which names *all* of SASE | Runner-up for a record title, not a heading |
| Agent Execution Environment | ✅ | ❌ jargon | ❌ long | ⚠️ docs map it to AXE | ✅ | Use in the opening sentence, not the heading |
| VCS, Tools + Compute | ⚠️ | ⚠️ | ⚠️ | ✅ | — | Avoid ("VCS" misdescribes) |
| Infrastructure / Runtime | ✅ | ⚠️ bland | ✅ | ✅ | — | Avoid (says nothing SASE-specific) |
| Sandboxes / Isolation | ❌ misses compute and commits | ✅ | ✅ | ✅ | — | Avoid. The round-2 research noted that a workspace "isolates working trees, not security domains." "Sandbox" invites a security claim SASE doesn't make |
| Projects (+ anything) | ❌ | ❌ | — | ❌ collides with *Sase Project* and bob's *Project Note* | — | Avoid (you already backed it out on Dec 3) |

**Why 🧰:** it is not used by any other section (🪝 🧱 📜 🤖 🧠 🔁 🚦 🎨 💾 🛠️ ⚙️ 🔍 🛑 🗑️
🔮 🏁), and a toolbox reads as "workbench" more clearly than 🛠️. Keeping 🛠️ is fine
too if you'd rather the emoji not change.

**A thesis sentence to test the merge** (a drafting prompt for you to rewrite in your
own voice, not finished prose):

> Every agent gets a workbench, not just a terminal: its own clone of the repo, a
> recorder on every expensive command, a fair share of one overloaded machine, and a
> host that commits on its behalf only when the receipts check out.

If that sentence reads right to you, the merge is right. Every clause is one record.

## Recommended order inside the section

Records walk alphabetically (title order within the `walk_by: section` group), so the
**narrative order belongs in the outline (`sase_blog_contents.md`)**, not the album:

1. `one_workspace_per_agent`: the bench (isolation, and what it costs GitHub and SASE).
2. `every_command_is_a_record`: the tools on the bench (ToolRuns, triage; "KNOWN needs
   an independent witness").
3. `the_machine_is_the_bottleneck`: the power supply (runner slots, OOM story).
   Optionally pull in the shipped `%dispatch` half of `remote_machines` here ("when one
   workstation saturates, dispatch across the fleet") and leave pooling in Future Work.
4. `host_owned_completion` (absorbing `commit_tags`, and optionally `finalizers`): how
   work leaves the bench. Receipts gate commits, and commits name their agent and
   artifacts. Coming right after 1.6 Artifacts, commit tags (which name plans and beads)
   make a natural bridge.
5. `monorepo_tools_are_trending`: optional closing prediction, or move it to Future Work.

Keep the section where VCS is now (1.7, after Artifacts). Config, Plugins, and Services
becomes 1.8.

## How to do it

This repeats the Dec 4 Services/Plugins merge (vault commits `40fb1c24c` → `70b89d5e8`
→ `60b27eb65`, about one minute apart):

1. **Move the four records:** set `section: tools` on `commit_tags`,
   `host_owned_completion`, `monorepo_tools_are_trending`, and
   `one_workspace_per_agent` (Record Card editor or `bob records update`).
2. **Remove the empty choice:** `choice.remove section/project` through the album's
   Schema cabinet, or `bob albums update sase_blog_zettel` with a JSON envelope. Dry-run
   with `-d` first.
3. **Relabel:** `choice.set section/tools` → `🧰 Agent Workbench`.
4. **Sync:** `bob albums sync` rebuilds the index, walk lines, and tracks. On Dec 4 it
   deleted the orphaned `tracks/section/plugins.md` by itself (`90cf7cd82`), so expect
   it to remove `tracks/section/project.md` the same way. Nothing else in the vault
   links to either section track.
5. **Update the outline:** in `sase_blog_contents.md`, collapse `### 1.7 VCS` and
   `### 1.8 Tools + Compute` into `### 1.7 Agent Workbench` with the arrow lines in the
   order above, and renumber Config, Plugins, and Services to 1.8.
6. Close `^merge-vcs-tools`.

**Why keep `tools` rather than `project` as the key:** keys are invisible to readers,
but `project` is a leftover from "📁 Project" and clashes with *Sase Project* and bob's
*Project Note*. `tools` is at least near the content. You tolerated a key/label mismatch
before (`automation` → "Config, Plugins, and Services"), so a new `workbench` key isn't
worth moving all six records.

Minor housekeeping spotted along the way: `tracks/section/tools.md` still links its
neighbor as "⚙️ Config + Services + Plugins", the pre-Dec 5 label. The sync in step 4
fixes it.

## Open questions only you can answer

1. **Paper citation:** will the section's opening sentence name the AEE (read §4.3.2
   first), or only borrow the word "workbench"?
2. **`finalizers`:** fold it into `host_owned_completion` here (and shrink Turn to 7),
   or keep it in Turn as the agent-side "doors" with a forward reference?
3. **`monorepo_tools_are_trending`:** closing prediction for this section, or Future
   Work?
4. **No Pull Requests** (proposed in the last-call round, not captured): if you capture
   it, it belongs in this section's completion beat, not in a revived VCS heading.

## Sources

- `~/bob/sase_blog_zettel.md` (schema and generated index), its six records under
  `~/bob/sase_blog_zettel/`, and `tracks/section/{project,tools}.md`.
- Vault git history: `git log -p -- sase_blog_zettel.md` (every `choice.*` section
  edit, Nov 16 – Dec 5) and `git log -p -- 'sase_blog_zettel/*.md'` (every record
  `section:` change); `90cf7cd82` for orphan-track cleanup.
- `~/bob/sase_blog.md` (`^merge-vcs-tools`, `^merge-service-plugins`) and
  `~/bob/sase_blog_contents.md` (outline 1.7/1.8).
- bob-cli glossary (`sase memory read -p bob-cli`): *Album Note*, *Record Note*,
  *Album Track*, *Link Walk*.
- SASE memory: `decisions:host-owned-completion`, `decisions:record-before-admit`,
  `decisions:receipts-prove-before-they-skip`; glossary *Receipt*, *Tool Run*,
  *Sase Workspace*, *Sase Scheduler*, *Stitch*.
- SASE repo at `25d7ede23f`: `src/sase/macros/skills/sase_monitor.md` (receipt-gated
  prepared completion), `src/sase/default_config.yml` (`max_running_agents: 10`,
  `share_git_objects: true`), `docs/contribute/acknowledgements.md`, and
  `docs/blog/posts/why-coding-agents-need-orchestration.md` (ACE/AEE mapping); commit-tag
  counts from `git log --since=2026-11-01`.
- Prior research (earlier swarms, read through `sase artifact read`):
  `research:202612/sase_blog_zettel_album_round2/…`,
  `…/sase_blog_zettel_album_last_call/…`, `…/sase_blog_from_album_to_v1/…`,
  `…/sase_blog_zettel_claims_review/…` (canonical reports).
- Hassan et al., arXiv:2509.06216 v4, HTML version: §4.3.2, §4.2.4, §5.2–5.4 (fetched
  2026-12-05). Bryan's annotations via `bob ref show ref/papers/agentic_software_engineering`
  (2 highlights, reading queued).
