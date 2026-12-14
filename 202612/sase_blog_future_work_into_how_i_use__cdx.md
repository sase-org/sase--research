# Merge Future Work into How I Use SASE: keep the argument, remove the detour

Independent research by **cdx** for `sase_blog_v1_draft#^merge-future-into-how-i-use`.

## Recommendation

**Make the merge, but preserve “Bob Task Events” as a distinct closing beat within “How I use SASE.”** Put it after the concrete Bob project-cancellation example, under a short heading such as **“Where I want this to go.”** Keep its three folds attached. Remove the standalone Future Work section after the content and record metadata have moved together.

My default is roughly **150–220 words of ordinary prose**, with an explicit opening that identifies this as a desired extension of the demonstrated workflow. A single, non-collapsing `[!note]` callout is a reasonable presentation alternative. Four callouts, or a collapsed box holding the whole future argument, would weaken the section.

The substantive implementation risk is the concurrent **Prose Albums migration (`bob-cli-xs`)**, not Markdown rendering. Research and writing can proceed in parallel; changes to the shared album, records, and section structure need one coordinated owner.

## Scope and evidence

I read the task, the current article spine and album, the four Future Work records, and the two How I Use anchors. I independently inspected the audited `bob-cli-xs` bead and its approved `plan:202612/prose_albums.md`, the current SASE publishing converter, relevant goal/mirroring/capture documentation and code, and external guidance on notices. I did not consult any other report or researcher from this swarm.

This is a research deliverable. I have not edited the vault, changed bead state, amended the active epic, or published the article. The implementation sequence below is a recommendation, not an executed migration.

Source checkout snapshots were SASE `c341e1a305133f259a0d960438ca871a0650f527` and the opened bob-cli checkout `831df08680a450697797def7581ad1fba2a59413`. Live vault and bead observations are from this research session on the task dated 2026-12-13; they can change independently of those checkouts.

## What the task actually involves

The task asks to merge Future Work into How I Use SASE, considers callouts, and explicitly calls for coordination with `bob-cli-xs`.[L1]

Both article sections currently contain `TODO` plus links to their records. There are no finished paragraphs to concatenate. The immediate work is reorganizing the writing plan, preserving its relationships, and giving the author a useful cue for later drafting.[L2]

The current arrangement is:

| Article section | Anchor | Folds |
| --- | --- | --- |
| How I use SASE | Research Swarms | Areas of Responsibility; Multi-provider Swarms; What Came Before |
| How I use SASE | Example: Bob Project Cancellation Fix | None |
| Future work | Bob Task Events | Bead Lifecycle; Files Not Tracked by a VCS; Goals |

One historical constraint matters. The Bob Task Events record preserves Bryan’s December 8 objection to folding it into Research Swarms: this direction deserves discussion of its own. Later notes explicitly keep the other three future records beside it.[L3] The new task changes **where the beat lives**; it need not reverse the decision that it earns a full beat.

Also distinguish the two epics:

- **`bob-cli-ux`** is the project-cancellation example already selected for the article.
- **`bob-cli-xs`** builds the Prose Albums machinery that manages the article’s records. It is a coordination dependency, not the example being demonstrated.[L4, L5]

## Is this a good idea?

Yes. The future direction becomes easier to understand immediately after the reader sees what Bryan does manually. A real task, the research and planning around it, the implementation, and the result give the proposed Bob-to-SASE connection a concrete purpose. Removing the later roadmap detour also lets the article move more directly from SASE’s limitations into its argument about software engineering.

Three failure modes would make the merge worse:

1. **Blurring current use and aspiration.** “How I use” is a promise of firsthand evidence. A tag that launches work and returns evidence must not sound like part of the preceding demonstration if it is still a wish.
2. **Reducing the important idea to a decorative aside.** A reader should understand why Bryan wants the integration, not encounter four isolated feature requests.
3. **Pulling architecture forward too early.** This section precedes the abstractions tour. Explain the wished-for user experience in everyday language; defer goal-state machines, tracker contracts, and capture policies.

The task should not expand into implementing a Bob integration, designing general autonomous launch policy, or redesigning the publishing system. Those projects are much larger than this editorial change.

### Alternatives

| Approach | Benefit | Cost | Judgment |
| --- | --- | --- | --- |
| Keep Future Work as its own section | Strong separation of present and future | Reintroduces Bob later and interrupts the closing arc | Defensible if the beat grows substantially; unnecessary at present |
| Fold everything into Research Swarms | Shortest outline | Weak conceptual fit; reverses the recorded preference | Reject |
| Scatter one callout per future record | Places each caveat near an example | Fragmented argument, visual clutter, repeated tense changes | Reject |
| Keep a compact future beat after the Bob example | Connects a real workflow to its next missing step | Requires explicit temporal labeling | **Recommended** |
| Remove the future material from this post | Maximum focus on demonstrated use | Loses a direction Bryan explicitly values | Too aggressive |

## Correct the claims before relocating them

Moving stale claims would preserve the wrong distinctions. The article should separate existing machinery, actual personal use, and desired integrations.

| Record | Evidence checked | Recommended framing |
| --- | --- | --- |
| **Bob Task Events** | SASE’s mirroring docs describe external tracker issues becoming `open` task beads, never automatically `ready`. I found no Bob task integration in the inspected mirror/core modules and work-unit docs.[L6] | “I want my Bob tasks to become the starting point for this workflow, with evidence returning to the task.” Treat `#sase` as an illustrative gesture, not a committed interface. Mirroring a task and authorizing its execution are separate decisions. |
| **Bead Lifecycle** | Current triage already has draft/ready states, human Launch/Close/Snooze choices, and direct `sase bead work` entry points.[L6] | Replace “bead lifecycle needs to be designed” with the narrower wish: a deliberate policy for when imported work may start without a separate launch decision. Avoid “every bead always needs a click,” since direct launch exists and epic execution is a different path. |
| **Files Not Tracked by a VCS** | Explicit artifact snapshots and launch-time prompt capture already exist. Current capture code also checks publication eligibility.[L7] | The useful wish is reliable capture of the external inputs actually consumed during work, with appropriate access control. Do not claim snapshots do not exist. Do not equate retaining inputs with fully replaying a nondeterministic agent run. |
| **Goals** | The goal ledger is implemented. Current goals documentation says citations do not bind agents and binding is later work. `decisions:goal-ledger` and `decisions:goals-host-binds` distinguish the domain and intended ownership.[L8] | Describe connecting work to the outcomes Bryan already keeps in Bob. Do not announce a new goal store or treat an accepted binding decision as proof of shipped behavior. |

The December 8 goals note says the ledger was unused then. I did not remeasure live adoption; that historical count should not become a present-tense claim.

The file-capture record needs special care. Its December 8 note describes publication controlled by a secret scan without a source-audience check. **That is no longer an accurate description of the inspected code.** `capture_gate.py` now allows pooled captures to publish only to a verified-private destination or when their bytes are established as already public, with additional policy checks. `protection.py` invokes that gate before copying both text and binary objects; text then undergoes scanning.[L7] This inspection does not certify the entire security system or every deployed host. It does establish that the old allegation must not be copied forward as current fact.

A justified refinement to the snapshot wish is **policy-controlled retention of relevant external inputs**, rather than an unconditional promise to copy every file an agent opens. The latter includes private, huge, transient, or irrelevant data and needs a separate design. Preserve the auditability motive without turning this blog paragraph into a universal capture specification.

## Proposed narrative and presentation

Keep three beats in this order:

1. **Research Swarms:** why Bryan arrived at independent research followed by consolidation, with only enough personal history to make the progression useful.
2. **Bob project-cancellation example:** a concrete problem, the decisions and work, and the visible outcome. Keep SASE the orchestration system and Bob the target application distinct.
3. **Where I want this to go:** the repeated manual handoff from a task in Bob to agent work suggests the next improvement. The result should come back with evidence; permissions to launch, external-input retention, and meaningful outcomes are the constraints that make it more than “add a tag.”

The third beat should start by making its future status explicit in ordinary words. A possible cue—not proposed final prose—is: **“The workflow above is what I use today. The next step I want is to start it from the task I already have in Bob.”** Bryan should write the paragraph in his own voice.

Give the four records different jobs rather than equal space:

- **Bob Task Events:** the central experience and motivation.
- **Bead Lifecycle:** one sentence separating marking work ready from permitting it to run.
- **External inputs:** one sentence about knowing which note contents informed the work, with privacy preserved.
- **Goals:** one sentence about judging the outcome rather than merely observing that an agent finished.

The 150–220-word budget is my editorial recommendation, not a constraint established by research. If the beat cannot fit, first remove implementation detail. Splitting it into a new roadmap should be a deliberate second choice.

### Ordinary prose is the better default

Google’s documentation guidance recommends drafting information in normal text before deciding whether to offset it, warns that readers may skip notices, and discourages adjacent notices. It also treats content that naturally continues the preceding argument as ordinary flow. That fits this proposed closing beat. These are documentation heuristics, not experimental proof about this essay’s readers. [Google’s notice guidance](https://developers.google.com/style/notices)

GOV.UK similarly recommends sparing use of inset text and warns that important content can be missed on visually busy pages. Its details component is intended for material only some readers need; it advises against hiding information needed by most readers. I would therefore avoid a collapsed future beat, especially given Bryan’s explicit desire to discuss it. [Inset text](https://design-system.service.gov.uk/components/inset-text/), [Details](https://design-system.service.gov.uk/components/details/)

### If a callout feels better in the finished section

Use one standard, full-width, non-collapsing note, with an explicit title. This example demonstrates syntax only:

```markdown
> [!note] Where I want this to go
> This part describes a direction I want to take next.
```

The existing converter maps it to:

```markdown
!!! note "Where I want this to go"
    This part describes a direction I want to take next.
```

No new CSS, parser support, or custom callout type is needed. `mkdocs.yml` already enables admonitions, details, and superfences. Material supports custom titles and optional collapsibility; neither requires a new semantic type. [Material admonitions](https://squidfunk.github.io/mkdocs-material/reference/admonitions/)

I exercised the converter directly with a synthetic note and confirmed that the title and text survive into the portable Markdown form as an ordinary blockquote. I also confirmed that custom `[!future]` and `[!summary]` inputs produce structural errors.[L9] Do not choose them merely because they look attractive in Obsidian. Avoid relying on color or an icon to communicate that the capability is future work.

This smoke check validates syntax and conversion, not the appearance of the eventual article in every browser, PDF, or reading app.

## Coordinate with bob-cli-xs before shared writes

The audited epic was in progress. It introduces separate `status`, `role`, `host`, `placement`, and `order` fields, a `prose:` binding from album to article, and a Beats interface. Its pilot migration reads the existing arrow lines and verdict notes to derive relationships. Its final phase removes the arrow lines only after comparing them with `bob prose cues`.[L5]

Consequently, editing only the article’s arrows now can break the migration’s evidence. Editing only a record’s section can break the requirement that a fold and its host share a section. Reintroducing arrows after retirement would restore the very second source of truth the epic removes.

**Default execution approach: prepare the editorial decision now, then perform the shared structural changes immediately after the pilot migration, through the new typed operations.** This serializes a short mutation window, not the entire research or writing effort. The approved epic itself says the post does not have to wait for the tooling.

If the pilot migration has not started and its owner accepts an amendment, it can instead incorporate the same four-record move in its existing migration envelope. That is a coordinated variation, not permission for two agents to write the same records concurrently. Re-read the actual deployed contract before choosing commands; the installed CLI I checked still showed the older single-record `update` interface, so the planned batch API must not be assumed available yet.

The desired post-migration state is:

| Record | Section | Role | Host | Placement cue |
| --- | --- | --- | --- | --- |
| `bob_task_events` | `how_i_use_sase` | `anchor` | None | After the Bob example: the next handoff I want to remove. |
| `bead_lifecycle` | `how_i_use_sase` | `fold` | `bob_task_events` | Separate importing a task from permission to launch it. |
| `files_not_tracked_by_a_vcs` | `how_i_use_sase` | `fold` | `bob_task_events` | Retain the external inputs used, with privacy and provenance. |
| `goals` | `how_i_use_sase` | `fold` | `bob_task_events` | Connect evidence to the outcome I wanted in Bob. |

Set the anchor after `example_bob_project_cancellation_fix` and order its folds lifecycle → inputs → goals. Let the tooling assign valid order values; do not hard-code numbers copied from a changing outline. Under the proposed schema, these still-unwritten records should be `status: to_write`, with their roles independent of that status. Moving links or metadata does not make them `placed`.

### Suggested coordination note for the lead to append

> Editorial coordination for `sase_blog_v1_draft#^merge-future-into-how-i-use`: recommended target is to move `bob_task_events` and its three folds (`bead_lifecycle`, `files_not_tracked_by_a_vcs`, `goals`) from `future` to `how_i_use_sase`, with Bob Task Events still an anchor after the project-cancellation example. Preserve the three host relationships and all dated notes. Please coordinate this with `migrate_pilot` and `finish` before consuming or deleting arrow lines. The old Future Work heading/choice should disappear only with the coordinated article/record update. This is an editorial proposal, not a request to implement Bob task integration or alter the epic’s product scope.

This report has not appended that note. One synthesized note from the lead, after choosing the final shape, avoids multiple researchers issuing competing migration instructions.

## Requirements I would adjust

1. **Clarify “merge”: move the beat, not merely its four links.** Preserve the anchor and folds, and eventually draft a coherent transition. This respects both the new task and the earlier objection to folding into Research Swarms.
2. **Make a callout optional.** Default to a short prose subsection. If the final visual balance favors a box, use one open standard note rather than custom markup or multiple boxes.
3. **Narrow future claims to genuine gaps.** Existing mirroring, triage, explicit captures, and the goal ledger are not future inventions. Present the Bob connection and its policy decisions as the desired extension.
4. **Treat parallelism as parallel preparation with coordinated writes.** The task should not require uncoordinated mutation during `bob-cli-xs.12` and `.13`.
5. **Separate structural completion from prose completion.** The immediate task can establish the new section/record structure and writing cues. `placed` should wait until the text actually covers each record and the author accepts it.
6. **Retire the section consistently.** After no record—including parked records—still needs `future`, remove the unused section choice, its relevant heading mapping if present, and the empty article heading/TODO. Refresh generated indexes and tracks through Bob; do not hand-edit those projections.
7. **Keep scope editorial.** No goal-store replacement, universal file interception, auto-launch implementation, new Markdown extension, or publication is required to complete this task.

## Implementation and acceptance checks

The implementing turn should first re-read the live task, article, album, and epic status; the migration may have completed since this report. Choose one owner for the structural changes and preserve the original record identities.

Perform the four-record section move together under the migrated contract, preserving host relationships and dated notes. Add a new attributed editorial note through `bob records update -n` if needed to supersede the old placement guidance; retain the historical notes instead of rewriting them. Remove the obsolete section choice only when no records reference it. Make the approved article edit separately, preserving author-owned prose and letting the normal prose formatter handle section numbering.

Validation should establish:

- All four records remain represented exactly once; Bob Task Events remains an anchor and the three folds still point to it in the same section.
- The final story order is Research Swarms → Bob example → future direction. The old Future Work section is gone, and no unrelated prose changed.
- `bob albums check`, `bob records check`, and—once deployed—`bob prose cues` show no new structural findings. The old arrow representation is not recreated after the epic retires it.
- Generated album indexes/tracks reflect the new structure through the approved sync path. A second sync preview proposes no further changes.
- Links to old section headings and relevant section-track pages are checked in the scoped blog material. Avoid a blanket vault rewrite; fix actual inbound links or preserve a destination deliberately.
- Once prose exists, a reader can distinguish what the example demonstrated from what Bryan wants next, even without the callout’s visual styling.
- Preview the eventual article with the established `just blog-preview /path/to/note.md --build-only` workflow. Check the chosen presentation at phone width and in the actual proof/export route; inspect the portable Markdown too. Existing unrelated TODOs should be reported separately from new conversion problems.[L10]

This research made no product-code changes. Its executed validation was the small converter smoke check, source inspection, CLI help checks, and a read-only outline inspection—not a full article build or migration rehearsal.

## Source register and limits

Local sources are listed explicitly so the implementing agent can re-read the current versions rather than treating this report as timeless.

- **[L1]** `~/bob/sase_blog_v1_draft.md`, task `^merge-future-into-how-i-use`; `~/bob/sase_blog.md`, project objective and Contents pointer.
- **[L2]** `~/bob/sase_blog_contents.md`, §§2 and 5; `~/bob/sase_blog_zettel.md`, schema and generated record inventory. `bob prose outline sase_blog_contents` was also inspected.
- **[L3]** `~/bob/sase_blog_zettel/{bob_task_events,bead_lifecycle,files_not_tracked_by_a_vcs,goals}.md`, claims and dated notes. These record prior preferences and measurements; historical technical assertions were not assumed current.
- **[L4]** `~/bob/sase_blog_zettel/{research_swarms,example_bob_project_cancellation_fix}.md`. The earlier example’s timing and provider-count claims were not independently re-audited here.
- **[L5]** Audited `sase bead read bob-cli-xs` and `sase artifact read plan:202612/prose_albums.md` in the opened bob-cli repository; especially “The fields,” “Rules on typed writes,” “Phase migrate_pilot,” and “Phase finish.” This is the governing shared input, not another report from this swarm. Also read `decisions:prose-notes-are-owned-prose`; the plan’s new decisions remain planned until implemented.
- **[L6]** SASE `docs/reference/work-units/bead-mirroring.md` and `bead-triage.md`; targeted search of `src/sase/external_mirror`, `src/sase/core`, and the work-unit docs. This supports the documented workflow, not an exhaustive absence proof across all plugins or installations.
- **[L7]** SASE `src/sase/core/{artifact_capture_policy,prompt_artifact_staging_stage,artifact_file_defaults,prompt_capture_provenance}.py`; `src/sase/agents_sync/prompt_archive/{capture_gate,protection}.py`; audited `sase_artifacts.md` memory. The Rust policy implementation and all live publication paths were not security-audited in this turn.
- **[L8]** SASE `docs/reference/work-units/goals.md`; audited `decisions:goal-ledger`, `decisions:goals-host-binds`, and `glossary:goal`.
- **[L9]** SASE `tools/blog_import`, notably `_convert_callout`, `_portable_admonitions`, and `MATERIAL_ADMONITION_TYPES`; `mkdocs.yml`; direct synthetic conversion assertions.
- **[L10]** SASE `docs/contribute/writing-docs.md`, “Publishing an author-owned blog note.”

The external sources cited inline inform presentation choices. They do not determine the ideal word count or prove that one layout will outperform another for this audience.

## Recommended solution

**Merge Future Work into How I use SASE as a short, explicitly future-facing closing beat after the Bob example. Keep Bob Task Events as its own anchor with its three folds, update the stale claims, and use ordinary prose under “Where I want this to go” by default. Coordinate one four-record migration with `bob-cli-xs`, then remove the obsolete section and its metadata.** This preserves the idea Bryan wants to discuss, improves the article’s flow, and uses the publishing tools already in place.
