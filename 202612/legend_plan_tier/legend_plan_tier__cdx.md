# Legend plans that show what comes next

**Design recommendation for Bob `sase.md#^legend-tier` · 18 December 2026 · cdx**

**Build it.** A legend should let someone approve a set of outcomes that can each ship independently, see which ones still need plans, and find the next decision in seconds. Give it an authored tier, a recognizable review and a live overview. Keep one phase scheduler and the existing bead hierarchy.

The critical distinction is between **what the reviewer agreed to plan** and **how much work agents eventually discovered**. The reference example contains four promised epics and a fifth child epic that emerged from supporting work. A good interface can say “2 of 4 landed” and still show all five work streams. A count of nested beads cannot do that.

## What the example reveals

I read the task with Bob's read-only query interface, the named bead and selected children with `sase bead read`, and the umbrella plan through `sase artifact read plan:202612/bob_loop_umbrella.md`. These observations describe the state at read time. Leave historical files as authored.

- `sase-1yx` is already a `plan` bead with tier `epic`. Its 11 direct phases comprise four XL build phases, three preparatory phases and four go-live checks. Its build dependencies let a later build proceed while a human is away. Rollouts depend on their build and earlier rollout. Keep that graph intact. A linear wizard would lose the most valuable property of this example.
- `sase-1yx.4` (XL dispatch) owned `sase-1yx.4.1`. Both closed. So did `sase-1yx.2` (L rails) and its child `sase-1yx.2.1`. Both parent phases recorded `delegated work landed`. Rails was supporting work in the author's brief. Show its child under Rails without changing the four promised outcomes.
- `sase-1yx.8` had an open child `sase-1yx.8.1`. Phase `.10` was already assigned and `in_progress` but depended on `.8` and had no child yet. Calling both “running” would mislead the user. Seven direct phases had closed, including two promised builds. Neither 7/11 nor 2/4 measures elapsed effort.
- The review included a `child_plans` decision, accepted as automatic, and separate go-live approvals. The difference between authorizing planning, launching implementation and deploying matters. Display the **effective** authority beside the verdict. A prose decision by itself cannot enforce a scheduling rule.

### How often does this arise?

I joined local plan and phase records by `parent_id`, twice, with no title matching. The observation window was 18 November through 17 December inclusive, New York dates. To reproduce, run `sase bead list -s all -t phase -t plan -S 2026-11-18 -u 2026-12-17 -n 0 -f json` in the SASE project. Keep `issue_type=plan,tier=epic` as potential roots and children. Count distinct direct phase IDs that parent at least one such child.

| Observation at read time | Count |
| --- | ---: |
| Epic plan beads / phase beads created in window | 57 / 323 |
| Phases with a child epic | 17 |
| Of those, large / xlarge / smaller | 10 / 7 / 0 |
| Parents with at least two phases that produced epics | 5 |
| Parents with at least two XL phases | 2 |
| Parents with multiple delegating phases but zero XL phases | 3 |

The two multi-XL examples were `sase-1yx` and `sase-1tz`. The latter split a 13-defect audit into four XL packages. That is a useful second fixture for a legend with no supporting phases. Conversely, two of the other three parents were themselves deep inside `sase-1yx`. Automatically turning every branching epic into a legend would obscure its own children.

This is one store, with open work, nested observations and creation-date cutoffs on both ends of the join. The counts show concrete counterexamples. They cannot predict demand. They justify a rare, intentional tier and argue against a new top-level tab, planner size, standalone project tracker or automatic backfill.

### Alternatives tested against the job

| Approach | What it gets right | Why I would pass or proceed |
| --- | --- | --- |
| Ordinary epic with a writing template | Already executes the example | No reliable promise to show in a review, search result or later progress count. A reasonable fallback if only prompt changes are affordable. |
| Infer a legend from XL sizes or actual descendants | Cheap to prototype | Size chooses routing. Children appear late and can be incidental. The classification and denominator could change while the user watches. |
| New legend bead tier and runner | Makes the root easy to query in isolation | Splits launch, recovery and close semantics. Existing storage and work admission explicitly test for epic. No new execution primitive is needed. |
| **New plan tier over an epic graph** | Stable intent and discoverability with existing recovery | Requires disciplined separation of authored tier, consent and execution. Worth paying for if the overview and safeguards ship together. |

The useful precedent from [Shape Up's shaping principles](https://basecamp.com/shapeup/1.1-chapter-02) is to bound outcomes while leaving implementation choices open. [Azure Boards' rollups](https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/display-rollup?view=azure-devops) illustrate why the hierarchy behind a count must be explicit. SASE should count the declared outcomes and expose the underlying phase graph on demand. It should never infer a project percentage from an ever-growing tree.

## Proposed contract and changes to the brief

1. **Keep the high threshold and make it testable.** Require at least two direct phases explicitly declaring `plans: epic`. Each must say `size: xlarge`. Require a shared goal and a reason to coordinate now, such as a shared interface, staged rollout or common acceptance test. Two unrelated tickets, a long checklist, one epic plus many releases, or a speculative next epic all fail the human test. Parallel epics qualify.
2. **Add one phase field.** `plans: epic` expresses the expected deliverable. Omission means supporting work. An unmarked XL gets a warning to confirm intent and never counts by implication. An explicit `model` keeps its existing precedence and cannot satisfy the XL rule by itself. Reject unsupported `plans` values and reject the field outside legends in v1. Do not add a parallel `epics:` list to keep in sync.
3. **Clarify the XL rule for discovery.** All *deliberately commissioned* child epics require XL. I would preserve the existing ability for a large supporting phase to discover that it needs a child epic, as Rails did. Require explicit review of that unplanned expansion, even under automatic child policy. It stays under the supporting phase and outside the promised count. This is an intentional exception to a literal “every actual child” rule. If that exception is unacceptable, stop for a revised XL commission before delegation. Never silently upsize or relabel old work.
4. **Require one existing primary `research` reference.** Other evidence belongs in the body or optional typed links. Keep `title`, `goal`, `phases`, IDs, sizes, explicit earlier-sibling dependencies, optional decisions, existing patch metadata and the land-model override. Omit top-level `size`. Require a non-empty `description` on each commissioned phase using the existing `id: ` prefix convention. In its body section identify what that child receives, what it must prove or hand over, and when to stop. Require the author to explain the cross-epic acceptance test and what they changed from the research. Review those in prose. Avoid mandatory budgets, dates, owners, research-provider names, secondary goal IDs or parallel dependency fields.
5. **Bound recursion and consent.** Allow a top-level legend or one attached to a requesting task, including Bob plan delivery. Forbid another legend beneath a phase or plan. Ordinary child epics can delegate as today. Require a human review of the legend itself in v1. This increases friction under automatic profiles but limits the commitment to one deliberate decision. Keep the normal child approval mechanism and reveal its consequences before approval.

**Suggested `/sase_plan` wording**

> Choose the smallest tier that covers the request. Choose a legend only when you can name at least two independent epics now, explain why they need one plan, and cite an existing report you have read. Never create research to qualify. Mark each promised epic with `plans: epic` and `size: xlarge`. Write its outcome and handoff. Let its phase agent design the child plan against the code that exists when the phase starts.

### Example of the proposed authoring format

`study` stands for a configured document provider. This shortened example illustrates two builds and a check that can proceed alongside the second build. It is future syntax.

```yaml
---
tier: legend
title: Bob agent loop
goal: A tagged task starts one worker and returns a reviewable result.
research: "study:202612/agent_loop.md"
phases:
  - id: dispatch
    title: Start one worker per tag
    size: xlarge
    plans: epic
    depends_on: []
    description: "dispatch: prove idempotent pickup and publish the worker identity."
  - id: enforce
    title: Review the returned result
    size: xlarge
    plans: epic
    depends_on: [dispatch]
    description: "enforce: use that identity to bind a review to the exact result."
  - id: pilot
    title: Verify the pilot
    size: small
    depends_on: [dispatch]
    expect_commit: false
    description: "pilot: run a read-only smoke check and record evidence."
---
# Bob agent loop

## Dispatch
Repeat delivery yields the same worker. Ship disabled.

## Enforce
Only an attested result can be accepted. Ship disabled.

## Pilot
Check a fixture tag twice. Report any extra launch.
```

In a full plan the opening brief would explain why these builds must agree on worker identity, which research recommendation changed and how the final land agent verifies the whole loop. The pilot has no commit because it only verifies state. The two planners receive `#plan`. Their subsequent plans own their own commit expectations.

**Useful diagnostics** should include the field path and the repair. For example, `phases[1].size — enforce plans an epic. Set size to xlarge.` and `phases — found one planned epic. Use tier epic or identify a second independent outcome.` Do not coach an agent to inflate scope to pass validation.

I tried this example in disposable files with the installed CLI (`0.19.0+667.gf3c0e1ad8`, core `0.46.9`). With `tier: epic` and both new fields removed it passed with zero warnings. Adding the fields returned three `unknown-key` errors. Switching to `legend` also produced `tier-invalid`, `tale-inert-field` and `tale-size-missing`. This is a useful regression fixture for the schema selector. It also rules out implementing this solely in instructions.

## The experience

A reviewer should immediately be able to answer three questions. **What am I authorizing? What can proceed without me? What evidence led here?** After launch, the same space should answer **What landed, what is waiting, and where do I go next?**

### At review

Use the existing Plan Approval modal. Keep decisions and the docked verdict on the left. Start the document on the right with a compact outline, then the author's brief. Use the same order and titles in the active view. The mockup applies the proposed design to the historical example.

```text
Legend Review   Bob → SASE agent loop
4 planned epics   ·   7 supporting phases   ·   6 waves

Review                                 Outcome                       After
  Child plans    Automatic               1  Dispatch                 Prep
  Dev wording    Short                     2  Enforcement              Dispatch + Rails
  Review style   Inline                     3  Real mix                 Enforcement
  Pilot notes    Brief                     4  Delight                  Real mix

Verdict                                Supporting work
  Launch legend                          Prep, Rails, Pilot, 4 go-live checks
  Child epics can start automatically    Builds can continue while releases wait.
  Rollouts require separate approval
                                       Research   Bob loop umbrella ↗
  Feedback     Reject                   Reviewed revision   83ab71d

<enter> Launch legend    j/k Navigate    h/l Choice    z Sheet    e Edit
```

The revision and the local choices are illustrative. The rollout sentence belongs to this example's brief. Never promise separate deployment gates unless the plan actually supplies them. The historical Delight toggle illustrates a trap. In a new legend, settle scope before proposing if an answer could omit an entire outcome, or re-propose with the revised graph. The existing decision system is for local branches. A reviewer choosing “no” must not leave an obligatory empty epic in the denominator.

- Use “Launch legend” on the primary action. Explain that approval creates the **outer** phases and the land agent. Child plans are written as prerequisites settle. Neither the four XL planners nor all their future workers necessarily start at once. Show wait and capacity in the existing options view and avoid a fictitious total agent or token estimate.
- Keep configured navigation, decision edits, feedback, rejection, edit-and-revalidate, and primary submit. Bind the research title to an explicit read-only preview using existing artifact navigation, with a visible focus target and a return to the exact scroll position and draft choices. No new global key. Keep review edits and request-hash checks authoritative across clients.
- Make child review policy concrete. Show “Child plans require review” or “Child plans can launch automatically” from the effective role policy. Default `epic_phase: standard` can approve and launch child epics. Offer a **review children** restriction in the existing options flow. Show policy once, apart from authored decisions. Persist that restriction with the launch, carry it through retries, and let stricter local policy win. Never make a frontmatter decision ID like `child_plans` a magic permission. Re-review if effective permissions broaden between preview and submission.

### While work is active

```text
▤ Legend  Bob agent loop       2/4 epics

Bob → SASE agent loop                                  sase-1yx
2 of 4 epics landed     5 of 7 supporting phases done

    Outcome          State                       Child
 1  Dispatch         Landed                      sase-1yx.4.1
 2  Enforcement      Landed                      sase-1yx.6.1
 3  Real mix         Child open                  sase-1yx.8.1
 4  Delight          Waiting for Real mix        —

    Next             Open Real mix
    Also waiting     Go live 4 needs Real mix
    Supporting work  5 done · 2 waiting     Show all 7
    Research         Bob loop umbrella ↗
```

This is a proposed view based on the observed relationships. Expand Rails to find its additional child. Expand a planned row to see dependencies, the phase, latest child plan and gate, or the reason it stopped. While planning, use “Awaiting plan”, “Planning” only with live evidence, or “Needs review” with the actual pending gate. Prefer an actionable problem or pending decision over a generic next link. If a child is open but liveness is unknown, say “Child open”. On stale or partial load retain the last good snapshot with freshness, or show “Progress unavailable”. A missing record must never manufacture a zero.

The count is of commissioned phases with a successful child and completed handoff. Show canceled and superseded attempts in history. One replacement for the same phase cannot increase the denominator. Show “4 of 4 epics landed · 1 check left” or “Final review” until the outer land agent closes the parent. Read sibling dependencies and resolution separately from agent activity. A closed bead can have a non-success resolution.

### Visual and navigation details

```text
Legend  Bob agent loop  2/4 epics
Waiting   Delight needs Real mix
Next      Open Real mix
```

- Put the tier before a truncatable title. Retain the current proposal diamond and document glyph to communicate row type. Use the word **Legend** in bold apricot, reserve violet for Epic, gold for Tale and cyan for focus. Keep neutral titles, aligned status words and one accent per tier. Avoid a crown, animation or extra progress bar. Show XL only beside a phase. The warm label and repeated child titles make the outline recognizable in both places.
- I checked `#FFAF87` with the relative luminance formula against ACE's installed Flexoki palette (`src/sase/macro/highlight_theme.py`). Contrast was 9.61∶1 on `#1C1B1A` surface and 8.33∶1 on `#282726` panel, but only 3.65∶1 on `#205EA6` primary. Use the selection's contrast foreground there. On unknown or monochrome terminals rely on the text and weight. The [W3C color guidance](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) and [4.5∶1 text benchmark](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) are useful design checks. Actual terminal palettes will vary.
- Rich measured the first list row above at 40 cells, the compact one at 33. Budget in available content cells after borders, scrollbar and project badge. Drop age and wave count first, then elide the middle of the title. Keep the action and scope. The current decision rail has a 50-cell minimum, the decision-free rail 44 (`styles.tcss`). When fewer than about 44 cells remain for the document, stack the summary above a single scrollable body with a docked verdict and access to the existing decision sheet. Test 120×36, 80×24 and 60×18, long CJK titles, remaps, no color and focus restoration.
- In Artifacts → Plans support `tier:legend` and its completion. Keep proposal, active and archived rows in their current groups. Follow a child through the relation panel and preserve selection, filter and back history. On Agents, preserve the independent **BEAD** relationship to the parent phase and **PLAN** relationship to the epic it authored. On Beads show “Legend” from verified linked plan metadata, with “Plan bead · Epic” in technical detail. `sase bead list --tier epic` still finds it. Use “Plan unavailable” when only the execution bead is known.

## Research that survives the planning turn

`research` is a durable assertion of provenance. A prompt citation can be a pointer, and an audited read is evidence of access. Neither alone identifies the foundation of a specific plan.

1. **Select.** Require a pre-existing report identified in the request, prior context or a supplied handoff record. The planner reads that exact record with `sase artifact read <ref> "<why>"` before proposing. No creating research, registering one's own prose as prior evidence, launching a swarm, scanning for the newest likely match or manufacturing a stub. If there is no fit, ask for the missing reference when it blocks the work. Offer a single independently useful epic only if that actually meets the user's narrower need.
2. **Parse offline.** One quoted scalar, stored as a bare canonical artifact reference. Use core `artifact_ref::parse_artifact_ref` and canonical rendering. Accept configured report documents such as `research:202612/loop.md` or `study:202612/loop.md` and permanent `file:explicit:<id>` text snapshots. Reject prompt `@`, raw paths, URLs, collections, fragments, operational records, plan self-references and malformed or ambiguous identifiers. Check by supported artifact class and resolution, with no plugin name, filename suffix convention, directory calendar, report status or producer baked into SASE. A project's inline document provider is sufficient.
3. **Resolve before staging.** Keep syntax validation deterministic in all three modes. At proposal, validated edit and first launch, resolve under the target project's artifact context and require one readable, nonempty report. Distinguish “unknown provider”, “missing”, “ambiguous” and “unreadable”. A successful binary metadata card is insufficient. Reject known same-turn creations. Check a matching attributable read for ordinary agent proposals, permitting a verified inherited handoff or a fresh read on revision. A read log cannot prove authorship, relevance or prior knowledge. Make that limitation explicit to reviewers. Human-authored files can be reviewed without inventing an agent read.
4. **Freeze what was reviewed.** Bind the canonical ref and a content hash to the review bundle and accepted launch record. Hash a defined report representation excluding generated link tables so adding a backlink does not invalidate the review. Keep meaningful frontmatter. Prefer a supplied immutable file snapshot when the provider is unavailable in the target project. Do not silently substitute text or create a copy. A meaningful change before acceptance requires refreshed review. Revalidate before first materialization. After launch, resume the accepted graph from its durable association even if the provider is offline. Expose drift or missing evidence and pause work actually dependent on unreadable content. Historical listing, status, cancellation and recovery must still work.
5. **Link.** Derive one `plan:… derives-from <research>` edge using the accepted field. Deduplicate an equivalent `links:` entry and retain other evidence. Preserve `research` in the archived file. Retry an index projection failure visibly and idempotently, without discarding evidence or repeating launch. Use the existing machine-owned link store. Keep the ordinary `implements` bead edge. Provide the evidence link in plan detail even while indexing catches up.

Two easy-to-miss details matter. `artifact_cli/read.py::_strip_managed_text` strips frontmatter as well as generated links. Supply the planned role, parent decisions and research ref explicitly to workers. `artifact_read_log.py::ArtifactReadEvent` records identity, time and ref but has no content digest. Do not claim the current audit row proves byte equality. Add a matching digest at audited read if enforcing that property, or label it as a proposal-time digest. `artifact_links/read_candidates.py` deliberately distinguishes reads from derivation.

## Implementation decisions and failure boundaries

### Separate three meanings of tier

| Authored document | Review identity | Execution |
| --- | --- | --- |
| `tale` | `plan` / `PlanApproval` | Existing single-coder and archive choices |
| `epic` | `epic_plan` / `EpicApproval` | Existing plan bead with `tier=epic`, phases and land |
| `legend` | Proposed `legend_plan` / `LegendApproval` | Same epic execution and recovery, with declared child obligations |

**No new bead type or bead tier.** Core `bead/wire.rs` separates `IssueTypeWire` and `BeadTierWire`. `bead/schema.rs` constrains stored tiers to `plan` and `epic`. `bead/work.rs:51–145` requires an epic plan bead, schedules its phase children and withholds a phase already owning an open plan. The live example proves the hierarchy works. Distinguish the reusable **phased execution** predicate from exact **authored tier** in core. Keep the canonical `plan:` identity, same storage and same child parentage.

**A new review identity is worth its smaller cost.** Reuse the phased option builder, validation, decisions, capacity, wait handling, receipts, feedback and launch side effects. Register one additional typed adapter. Today `notification_gates/kind_validation/plan.py` pins the authored tier to the kind, `_plan_gate_command.py` infers the validator from kind, and core `autonomy/evaluate.rs` maps `epic_plan` directly to epic policy. Simply labeling an EpicApproval “Legend” either fails validation or inherits unattended authorization and gives old clients the wrong action. A separate adapter also lets stale clients refuse an unknown action. It costs notification, mobile and Telegram compatibility work. If sharing the existing kind instead, require verified tier-aware admission end to end and prove older clients cannot approve a disguised legend. I prefer the explicit boundary.

- Require `approve OR reject OR feedback` and the registered validated edit operation. No tale conversion, commit-only toggle or coder prompt on a legend. Bind kind, payload tier, resource tier, research digest, effective child policy and plan revision together. Reject mismatch on load, edit, submit, retry or replay. Surface “Approved” separately from “Launch failed” and “Landed”. Preserve existing review choices through feedback and invalidate changed ones on re-review.
- Declare the new kind explicitly human-only in core autonomy. Test bare `%auto`, standard, epic-only, tale-only, manual and recovery. No new auto directive yet. Reuse the epic capability-floor trigger for a phased proposal, retaining actual authored tier through escalation, adoption and fallback. The current configured epic floor is `@large`. Writing a legend is `xlarge` guidance, and commissioned phases require XL. These are distinct from the host's escalation floor.
- A pending CLI approval should require `sase plan approve <proposal> --kind legend` and support dry run and `-D`. Reject omitted and wrong kinds with the exact repair. For a fresh gateless file, allow validation and `sase bead work <file> --dry-run`. Direct a real launch through proposal and approval. Require a host-verifiable accepted request for first launch, including `--yes-to-all`, which the existing host uses internally. A retry with matching evidence or a linked graph is a resume. Do not force reapproval after every reboot. This deliberately tightens gateless behavior for legends only.
- Keep host ownership and staged handoffs (`decisions:handoffs-end-through-host-completion`, `decisions:gates-never-block`). Apply the existing bounded escalation and strand rules (`decisions:escalation-floors`, `decisions:below-floor-strands-escalate`). Use existing size aliases (`decisions:size-alias-effort-ladder`). No planner remains alive waiting for a decision.

### Preserve the graph and prove completion

At acceptance, persist one immutable association for each legend phase with its slug and declared child requirement. Use the validated slug → bead mapping already assembled in `bead/epic_from_plan.py`. An optional, creation-only field on phase records is a reasonable cost for deterministic close and recovery. Round-trip it through creation, events, projections and bindings with absence preserving legacy behavior. A mutable size, a description prefix, the suffix `.1` or the latest matching title is insufficient. Keep the accepted plan revision and child policy available to ID-based rearm. Do not store another editable copy of the legend.

1. Materialize one outer plan and its direct phases only. Pass the frozen brief, decisions, prerequisite results, stable phase identity and research pointer when a planner runs. A commissioned planner must propose an epic parented to that exact phase. Check at proposal **and** before launch, including explicit parent overrides. Reject an accidental tale, detached top-level child, closed or wrong parent and recursive legend. If the task shrank, return for scope review instead of generating a ceremonial epic.
2. Use the existing launch lock and graph publication. The lock keyed to a plan file alone cannot prevent cross-file duplicates. Under the same mutation boundary, prevent a second active primary child for one commission even when concurrent planners choose different filenames. For an unplanned child of a support phase, derive a manual-only gate from the stored phase association. A legacy auto launch or direct file invocation cannot bypass it. On retry reuse the linked child. If superseded, allow a recorded replacement under the same phase. Check identity using accepted revision, parent, tier and normalized graph including research, excluding subsequent machine stamps. The present `cli_work_from_plan_helpers.py::require_matching_plan_identity` compares epic tier and title, too weak for accepting a preserved legend archive.
3. **Guard success in core.** `bead/mutation/close_remove.rs:638–733` checks all children closed. Its additional successful-child check is specific to opted-in task parents. A phase can receive `done` when the last child closes with a non-success resolution. For a commissioned phase, require its accepted child to have landed successfully and no live replacement. Guard direct `done`, batches, automatic parent completion and status updates consistently. A canceled or superseded attempt alone leaves the commission unresolved with a repair action. Do not run dependent work merely because the failed attempt closed. Guard the outer successful close as well, including explicit cancellations of required phases. Preserve intentional non-success termination of the whole tree and the normal reopen path. Regression-test ordinary epics unchanged.
4. Reuse the land agent to verify the cross-epic goal, outstanding rollout gates and evidence. Respect attached task return requirements. Show incomplete handoffs as such, with the existing recovery path. The accepted schedule can have four independent work streams, or four in sequence. Avoid a separate loop that polls children or launches every subplan in advance.

### Where implementation is likely to miss a branch

Paths below are relative to `src/sase/` in SASE and `crates/sase_core/src/` in core unless specified. Audit each use of “epic” for its meaning before changing it.

| Area | Work and regression risk |
| --- | --- |
| Schema and read model | Extend core `plan/validate.rs`, `plan/wire.rs`, `plan/read.rs::plan_kind_from_tier`, search and PyO3 contracts. Unknown canonical tiers currently fall back to tale. No legacy size fallback for a newly authored legend even in launch mode. Keep new fields optional on older payloads. Mirror in `sdd/plan_validate.py`, `sdd/plan_tiers.py`, `main/plan_explain.py` and committed validation. The Python adapter checks plan wire version 3 exactly. Coordinate incompatible changes across Rust, Python and version checks. Ratchet `sase-core-revision.txt` before calling new bindings (`decisions:rust-core-required`). |
| Staging and persistence | `main/plan_propose_handler.py` chooses a schema and escalation trigger. `main/_plan_propose_archive.py` stamps parentage. `sdd/plan_archive.py` writes the caller's tier. `bead/_cli_work_from_plan_transaction.py` passes literal epic. `bead/cli_work_from_plan.py` and `bead/epic_from_plan.py` validate as epic. Thread the actual tier through every pass, including decision stamping, dry run and archive collision. Never rewrite legend to get through validation. |
| Review and subsequent plans | Cover `plan_gate.py`, `_plan_gate_*`, `plan_gate_turn/create.py`, `notification_gates/{adapter_registry,adapter_plan,approval_projection,validation,model_turn}.py`, `plan_approval_choices.py`, direct and pending CLI resolution, stale reviews, replay, escalation and `sdd/plan_decision_handoff.py`. The latter hardcodes epic on several reads. Preserve accepted decisions and the frozen sibling through subsequent phases and land. Show “Inherited from legend” where appropriate in core `plan/decisions/sheet.rs`. |
| Discovery | `main/parser_plan.py`, inventory counts, `main/plan_show_render.py`, `plan_search/facade.py::RESERVED_KINDS`, `completion/candidates/catalog_plans.py`, `artifact_ref_entries.py`, prompt completion preview and `sdd/associations/_plans.py`. Test `plan list --tier legend`, `plan search --source repo --kind legend`, show, JSON, links, archive doctor and parent rollups. Keep local search semantics. A provider named `legend` must be disambiguated or reported before enabling the new search token. A plan must still copy as `plan:…`. |
| ACE | Share `plan_tier_presentation.py`, `sdd/_plan_display_*` and `sdd/plan_summary.py`. Add planned count and research identity to the notification summary without parsing YAML in a toast. Cover `widgets/artifacts/plans_{data_sources,navigation,rendering,detail}.py`, filter hints and `ace/query_profile/profiles/_plans.py`. Both source loading and exact jump hydration currently enumerate two tiers. Exercise gate modals, custom approval options, banners, toasts, help, Agent summaries, relation targets and return navigation. |
| Other clients | Update core `notifications/{mobile,pending_actions,tabs}.rs`, `fleet_owner_facts.rs`, gateway `routes/support.rs`, SASE's mobile attachments and action projections. In `sase-telegram` cover formatting, keyboard, inbound completion, receipt and PDF routing. `formatting.py` currently revalidates as epic. Use one reviewed identity and request hash everywhere. Unsupported clients should direct users to a capable reviewer. No extra editor syntax was evident in `sase-nvim`. Verify completion end to end. |
| Counts | `project_stats/plans.rs` filters tiers then defaults non-epic rows to tale. Extend that reader and `project_stats/aggregate.rs`, agent gate scans and `stats/_view_builders.py`. Report legend counts separately from epic counts and guard existing phases-per-epic metrics. Count actual child plans once as epics. |
| Authoring and plugins | Update the **source** `macros/skills/sase_plan.md`, size guidance, setup templates, validator examples, phase and land instructions and help together. Preview generated skills, then deploy from a landed revision. In `sase-research-artifacts`, `xprompts/research_plan.md` step 7 currently says to plan only the first epic. Permit a qualified legend when supported. Step 8 allows dropping an optional lineage link on failure. Never drop the required field. Keep lead selection and `file:explicit:` fallback. `provider.py` uses pointer expansion, so mere expansion does not establish availability. In `sase-bob` update `draft.py` and verify `harvest.py` task returns. Keep these plugin updates independent of core installation. |

Compute progress from a batched snapshot of just the declared phases, direct children, dependencies and gate facts, with shared semantics in core. Reuse the wave display and the existing cycle-safe association traversal for drill-down. Hydrate details in the background, key by project, plan revision and bead generation, discard late results after navigation and never resolve a provider in render. Use the display snapshot for project names (`decisions:project-labels-never-keys`). Machine link writes stay off the primary checkout (`decisions:machine-link-writes-off-primary`).

## How I would ship and verify it

1. **Readers first.** Add Rust fixtures and shared tier capabilities, then the binding and readers across CLI, ACE and other clients. Before enabling proposals, prove a stored legend survives list, search, archive validation, linked navigation, stats and unsupported-client handling. Leave legacy documents untouched.
2. **One complete vertical test.** Run the small example with an inline provider and no research plugin. Propose, edit, refresh a stale second reviewer, approve once, crash after graph publication, then resume. Verify one parent, three phases, the right first child, one later planner, the independent pilot, decisions retained, no direct coder for the root, and final closure only after successful children. Repeat with a permanent snapshot and a simulated missing provider. Test wrong sizes, duplicate slugs, forward dependencies, wrong parent, duplicate launches, cancellation, replacement, recovery by ID, and forged or mismatched approval identities.
3. **Prove the user experience.** Use synthetic equivalents of both observed graphs, including a large supporting phase that expands, preassigned waiters and an offline provider. Add to `tests/test_plan_display.py`, `tests/test_plan_summary.py`, the plan approval reliability and decision handoff suites, `tests/plan_chain_golden/` and ACE visual tests. Compare CLI, mobile and Telegram labels, policy and counts. Check that an operator can identify what launches, the next blocker and the source report without scrolling through the Markdown. Then publish skill guidance and enable authorship together. If the rollout must be smaller, defer decorative detail and live drill-down before compromising evidence, review or recovery.

**Scope of evidence.** Inspected SASE `daba74c645`, core `8203e7cd` (SASE pin `1185cadc`), research plugin `b9aecfc0`, Telegram `bd5fe9f8`, Bob `e581c1a7` and Neovim `b0b48f43`. The core validator, scheduler and close paths inspected matched the pin. Measurements above are from read-only queries, a validator probe and cell/contrast calculations. The mockups are designs. I did not launch a graph, perform a usability study or test a deployed legend client.

## Recommended solution

Ship **`tier: legend` with one existing research reference and at least two explicitly commissioned XL epics**. Make the approval explain exactly what may run unattended. Use the existing epic bead, phase graph and land agent, with durable per-phase obligations and a success check that survives cancellation and retry. Give the reviewer one compact outline that becomes the live progress view. The test of success is whether someone returning after a week can see which promises landed, which one needs them and what evidence justified the work.
