# Merge "VCS" and "Tools + Compute" into one section: yes — call it 🧰 Agent Workbench

> **Research query:** Should the "VCS" and "Tools + Compute" sections of the
> `~/bob/sase_blog_zettel.md` album note be merged? If not, what different approach is
> better; if so, what should the merged section be called?

![Infographic summarizing the recommendation to merge the VCS and Tools + Compute album sections into one Agent Workbench section](agent_workbench_section_merge_infographic.png)

## Bottom line

**Merge them.** Rename the surviving section **[🧰 Agent Workbench](#primary-name)**
(literal fallback: **[Workspaces, Checks & Commits](#fallback-name)**). Move
`monorepo_tools_are_trending` out — the Dec 4 claims review already marked it **Cut**,
and it should neither anchor the section nor influence its name
([what the merged section holds](#what-the-merged-section-holds)).

This is an *editorial* merge for an album whose stated purpose is producing blog prose
("Topic-sized pieces of my SASE posts"), not a claim that version control and tool
execution are one subsystem. The [dissenting reports](#if-you-decide-not-to-merge) are
right that they are two layers in the code — repo-global change vs machine-local
execution — and the section's prose must keep that distinction visible. But the blog
reader's question spans both halves: *how do ten agents change code on one machine and
leave commits I can trust?* No sentence either section can print answers that alone; the
best one needs both — "the host commits only when the receipts check out."

The swarm split 2–2. [Three verified tiebreakers](#why-merging-breaks-the-tie), none of
which any single report had in full, break the tie toward merging.

One point of **unanimous agreement across all four reports, including both dissenters:
the "VCS" label is wrong** regardless of the merge decision. None of the four records is
about version control as such; they are about isolation (whose clone) and
authority/provenance (who commits, and what the commit says). Whatever else you decide,
"VCS" goes.

## Why merging breaks the tie

1. **Triage has already gutted VCS.** The Dec 4 consolidated claims review (which
   predates this question and was not written to argue it) disposes: `commit_tags` →
   **merge into `host_owned_completion`**; `monorepo_tools_are_trending` → **cut**;
   `finalizers` → **fold into `host_owned_completion`**; the shipped `%dispatch` half of
   `remote_machines` → **move next to `the_machine_is_the_bottleneck`**. Once those
   land, "VCS" holds two beats and "Tools + Compute" holds two or three — two thin
   adjacent headings telling one continuous story. The anti-merge reports evaluated the
   pre-triage 4 + 2 shape.
2. **The "freeze" does not block this.** mus weighed a freeze cost against the merge,
   but the from-album-to-v1 plan's freeze targets *capture and schema growth* (no new
   seeds, no new fields, no exporter). The same plan tasked the Services/Plugins merge
   as a bounded rewire and forecast landing "nearer 8–10 sections than 16." The album
   also demonstrably isn't frozen against section rework: the 🗑️ Slop section was split
   out and ⚙️ automation relabeled within the last two days, and you opened
   `^merge-vcs-tools` yourself on Dec 5, the day `^merge-service-plugins` closed.
3. **The seam card proves the boundary is forced.** The two keep-the-split reports could
   not agree where `host_owned_completion` belongs: mus moves it to `tools`, grk moves
   it to `turn` — and grk's placement would explain commits *before* the tour reaches
   workspaces, ToolRuns, or receipts (turn is §1.4-ish; VCS is §1.7), while the claims
   review resolves the finalizers overlap in the opposite direction (fold `finalizers`
   into `host_owned_completion`, "the host picks the door"). Any two-section boundary
   forces an awkward home for this card. In a merged section it simply ends the story.

Supporting signals, verified: both labels churned in the same ten-minute window on Dec 3
(`project`: five renames since birth; `tools`: three), which reads as an unsettled
*boundary*, not just unsettled wording; and the receipt bridge cld found is real — a
`verify` monitor may complete host finalization on a KNOWN/FLAKY failure only when "a
covering, unexpired verdict receipt for that exact ToolRun" still holds
(`src/sase/macros/skills/sase_monitor.md:108`, confirmed at the current checkout). The
section that sets up ToolRun receipts and the section where they pay off should not be
two sections.

## What the merged section holds

| Record | From | Disposition (claims review + this swarm) |
| --- | --- | --- |
| `one_workspace_per_agent` | VCS | Keep — opens the section: the bench (isolation, and its cost to SASE and GitHub; `share_git_objects: true` is the mitigation to mention). |
| `every_command_is_a_record` | Tools + Compute | Keep — the tools on the bench: ToolRuns, fingerprints, NEW/KNOWN/FLAKY/UNKNOWN triage. Scope the quantifier to commands routed through `sase tool run`. |
| `the_machine_is_the_bottleneck` | Tools + Compute | Keep — the power supply: runner slots (`max_running_agents: 10`), FIFO admission, the OOM story. Pull the shipped `%dispatch` half of `remote_machines` in here; leave machine-pooling in Future Work. |
| `host_owned_completion` | VCS | Keep (rewrite) — how work leaves the bench; absorbs `commit_tags` and (per the claims review) `finalizers`. Receipts gate commits; commits name their agent and artifacts. |
| `commit_tags` | VCS | Folds into `host_owned_completion`. |
| `monorepo_tools_are_trending` | VCS | Out. Claims review: **Cut** ("unanchored prediction; sits oddly next to SASE's polyrepo design"). If you can't part with it, Future Work or a closing one-liner — cdx and cld both reached the same "don't let it shape the section" conclusion independently. |

### Narrative order

Narrative order for the spine: **workspace → recorded checks → machine capacity →
host-owned completion with tagged commits**. Two caveats the pro-merge reports agree on:

- **A merged album section will not produce that order.** Records walk alphabetically by
  title within a section group, so the generated track opens with `commit_tags`. The
  narrative order lives in `sase_blog_contents.md`, not the album. A category merge is
  not a substitute for editing prose order.
- **Keep the locality distinction in the prose.** A commit tag is a fact about a shared
  repository; a ToolRun is "the durable, *machine-local* record" (glossary). grk's
  two-layer figure (moved here as `figure_layers.png`) is a good drafting aid for that
  paragraph even though the album headings merge.

### Size and position

Section size after the merge: 4–5 beats, ~160 claim words — the same scale as What is
SASE?, Prompt language, and Artifacts (6 records each), smaller than Turn (8). Position:
where VCS sits now (§1.7, after Artifacts — commit tags naming plans and beads make the
natural bridge); Config, Plugins, and Services becomes §1.8.

## The name

Criteria (from your own rename history and the claims review's jargon budget): cover all
surviving beats including commits; parse in a TOC for a reader who has never heard of
SASE; short noun phrase matching the album's style; no collision with SASE/bob terms
(*Sase Project*, *Sase Workspace*, *Sase Scheduler*, bob's *Project Note*).

### Primary name

**Primary: `🧰 Agent Workbench`** (cld's candidate; the stem of this report).

- One head noun instead of a list — the Services/Plugins precedent only settled once
  "Config" became the head noun, and this pair finally gets one.
- Covers every beat: the bench (workspace), the tools on it (ToolRuns), the power it
  draws (compute/machine), how finished work leaves it (host-owned, tagged commits).
- Pairs with "Agent CLIs" in the TOC and completes the cockpit/workbench contrast your
  records already set up (the TUI as cockpit; the workbench is where agents sit).
- Echoes the SASE paper's Agent Execution Environment — "a workbench built for agents,
  not humans" — which maps onto five of the six records (cld's table) and ties back to
  `inspired_by_the_sase_paper` in the intro. **Hedge:** the paper is still queued in
  your library and the claims review already flagged "the paper, unread." The name
  stands alone as plain English; read §4.3.2 (about a page) before any sentence that
  *cites* the AEE.
- 🧰 is unused by the other fifteen sections and reads "workbench" more clearly than the
  current 🛠️; keeping 🛠️ is also fine.

### Fallback name

**Fallback: `Workspaces, Checks & Commits`** (cdx's candidate) if you prefer labels that
enumerate their contents — it is the most *predictive* candidate for scanning and
capture, at the cost of being a three-noun list that leaves compute implied (cdx pairs
it with a one-sentence scope line). cdx deliberately chose "Checks" over "Tools":
both current tool records are about test/verification runs, and "Checks" won't stretch
to cover unrelated future material the way "Tools" invites.

### Rejected names

Rejected (consolidated from all four reports): *VCS, Tools + Compute* (concatenation;
keeps the misleading VCS; the automation label only settled once a head noun existed);
*Infrastructure / Runtime / Execution Environment* (bland or jargon, weak boundary
against Config/Plugins/Services); *Code & Compute* (mus's merged-case pick — reasonable,
but drops verification, the section's best material); *Workspaces and machines* (grk's
forced-merge pick — honest about locality but leaves ToolRuns and commits unnamed);
*Sandboxes / Isolation* (invites a security claim SASE doesn't make — workspaces isolate
working trees, not security domains); *Factory Floor / Substrate* (metaphor overload;
"factory" already names all of SASE in the thesis).

## How to do it in Bob

Same three-step shape as the Dec 4 Services/Plugins merge (`choice` moves, remove,
relabel), observing `decisions:album-tracks-are-stored-projections` — never hand-edit
tracks:

1. **Retarget 2 records:** set `section: project` on `every_command_is_a_record` and
   `the_machine_is_the_bottleneck` (`bob records update` or the record cards). Keeping
   `project` as the surviving key is the cheap direction — 2 edits instead of 4; keys
   are invisible to readers, and you already tolerate a key/label mismatch
   (`automation` → "Config, Plugins, and Services"). (cld preferred keeping `tools`
   because `project` collides with *Sase Project* — defensible, but costs 4 record
   edits for hygiene nobody sees.)
2. **Re-home `monorepo_tools_are_trending`:** `section: future`, or execute the claims
   review's Cut at triage time.
3. **Remove the empty choice:** `choice.remove section/tools` (dry-run with `-d` first),
   then **relabel** `project` → `🧰 Agent Workbench`.
4. **`bob albums sync`:** rebuilds the index, walk lines, and tracks; expect it to
   delete the orphaned `tracks/section/tools.md` the way it deleted `plugins.md` on
   Dec 4 (`90cf7cd82`). Sync also clears the already-stale automation track title grk
   and cld both spotted.
5. **Spine edit in the same sitting:** collapse `### 1.7 VCS` and `### 1.8 Tools +
   Compute` (both currently `TODO`) into `### 1.7 Agent Workbench` with the `→` links in
   [narrative order](#narrative-order); renumber §1.8. Yesterday's spine reconcile
   lagged the album — don't repeat that.
6. Close `^merge-vcs-tools`.

## If you decide not to merge

The dissent is worth preserving because its diagnosis is correct even though its
prescription lost: grk and mus both showed the two sections map to different glossary
clusters (*Sase Workspace / Patch / Stitch* vs *Tool Run / Tool Catalog / Job*),
different code subsystems (`src/sase/vcs_provider/`, `workspace_provider/` vs
`src/sase/tool/`), and different docs homes. If the album outlives this post as a
long-term *reference taxonomy* — rather than being the drafting corpus for one essay —
the sharper classification wins, and the move is:

- Rename `project` → **💾 Workspaces & Commits** (both dissenters converged on dropping
  "VCS"); keep `tools` (grk: as-is after a three-rename hunt you'd be discarding two
  days later; mus: copy-fix to "Tools & Compute").
- Optionally combine only in the spine: one `###` with two `####` subheads (grk's
  option B) — the prose groups, the album classifies.

Two of its supporting arguments did not survive verification, which is why it loses the
overall call: the freeze objection (see [tiebreaker 2](#why-merging-breaks-the-tie)) and
the idea that triage might leave both sections healthy
([tiebreaker 1](#why-merging-breaks-the-tie) — the dispositions already exist and thin
VCS to two beats). mus's "15 sections" count was also stale: the live album has 16
choices / 66 records (the 🗑️ Slop section split out of not-ready after the Dec 4
review's count of 15/65).

## Open questions only you can answer

1. **AEE citation:** does the section's opening sentence name the paper's
   [Agent Execution Environment](#primary-name) (read §4.3.2 first), or only borrow
   "workbench"?
2. **`finalizers`:** execute the claims-review fold into `host_owned_completion` now
   (shrinking Turn to 7), or keep it in Turn with a forward reference?
3. **`monorepo_tools_are_trending`:** Cut vs Future Work.
4. **No Pull Requests** (proposed in the last-call round, never captured): if captured,
   it belongs in this section's completion beat — one more card the merged section
   absorbs without a new heading.

## Question and inputs

Should the `💾 VCS` (`project`, 4 records) and `🛠️ Tools + Compute` (`tools`, 2 records)
sections of the `~/bob/sase_blog_zettel.md` album note be merged? If not, recommend a
different approach. If so, recommend a new name.

Lead consolidation of four independent reports — `__cdx` (merge), `__cld` (merge),
`__grk` (keep), `__mus` (keep) — plus the lead's own verification pass, 2026-12-05.
Album read live at 66 records / 16 section choices, all 🌱 seed.

## Sources

- The four swarm reports, read via their registered artifact references and filed
  beside this report as `agent_workbench_section_merge__{cdx,cld,grk,mus}.md` (grk's
  `figure_layers.*` / `figure_decision.*` move with it).
- Live album `~/bob/sase_blog_zettel.md` (66 records / 16 choices, all seed; VCS 4,
  Tools + Compute 2) and spine `~/bob/sase_blog_contents.md` §§1.7–1.8 (both `TODO`);
  `~/bob/sase_blog.md` tasks `^merge-vcs-tools` (open, 2026-12-05) and
  `^merge-service-plugins` (done 2026-12-05). Read 2026-12-05.
- Prior consolidated research, read via `sase artifact read`:
  `research:202612/sase_blog_zettel_claims_review/sase_blog_zettel_claims_review.md`
  (dispositions for all six records; finalizers fold; jargon budget) and
  `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md` (freeze
  scope; 8–10 section forecast; section-per-sitting drafting unit).
- bob-cli glossary via `sase memory read -p bob-cli`: *Album Note*, *Record Note*,
  *Album Track* (walk order: choice groups in declared order, then title order —
  the [alphabetical-track caveat](#narrative-order)).
- Lead code verification at sase `25d7ede23f`:
  `src/sase/macros/skills/sase_monitor.md:108` (receipt-gated prepared completion),
  `src/sase/default_config.yml` (`max_running_agents: 10`, `share_git_objects: true`).
