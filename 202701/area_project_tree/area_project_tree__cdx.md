# A project tree you can explain from one checkout

Independent research for `sase-2b7` · cdx · 1 January 2027

**Build it.** A project should name its parent, accept a small set of shared defaults and show exactly what it took. Make `sase init` the place where people review that choice. Tomorrow's launch should see the same inherited rules as today's launch from the same commit, even on a machine that has never seen the parent.

The most important design choice is **who controls a change**. Dev offers a worker weight of 4. The child accepts a particular version, may set its own value in its ordinary config, and can explain both choices. Changing Dev tomorrow makes an update available. It never silently changes a running project or a historical checkout.

## What I found in the actual projects

| Observation | Consequence |
| --- | --- |
| The checked-out [dev](https://github.com/bugyi-life/dev/blob/a3c23ce125f77e6f95264c057061965d80d0bc01/sase/sase.yml#L1-L4), [sase](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/sase/sase.yml#L1-L24) and [bob-cli](https://github.com/bobs-org/bob-cli/blob/5bdc7df5e88ffd3d1598a3a0195562feddb88c28/sase/sase.yml#L1-L10) each declare `roles.worker.weight: 4`. All three reported 4 from project config. The registered `sase-bob` reported 2 from built-ins. All four had a user capacity of `0.75x`. | The first three can share a default without changing their worker weights. Converting the fourth would double its worker claim unless it overrides 4. Keep capacity independent. |
| On this host, 16 distinct primary projects all have the user-declared `chezmoi` link. Among those projects I counted 12 project-declared links, including seven in SASE. `sase-bob` is both a primary and a SASE link. `sase-core` is auto-cloned with a revision pin. | A link says how another checkout is used. Family membership says who can offer defaults. Removing links can break builds. A user's home link is poor input for a published README. |
| The storage key for Dev still encodes its former owner. The opened repo's Git origin is `bugyi-life/dev`. | Store a portable provider reference and verify repository identity. Deriving an owner from the key would already be wrong. |
| The Telegram checkout has its own build rules, architecture notes and credential-handling guidance in a hand-written `AGENTS.md`, with no `sase/sase.yml`. The integration plugin `sase-bob` has a tools catalog without the management marker. | Neither becomes a managed child by editing SASE's link list. Preview adoption and preserve authored instructions before generating anything. |
| SASE and Bob have 76 and 107 glossary entries, and 43 and 196 decisions, respectively. Both define **Task Type**. SASE means the kind of task bead. Bob means a category of work used for time tracking. Even **Standing Task**, a genuinely shared concept, has different local guidance. | Share the rules for authoring a web separately from its entries. Matching titles are insufficient evidence that a definition should move upstream. |

These observations cover the opened checkouts and this host. The last row comes from audited rosters and the `glossary:task-type` and `glossary:standing-task` entries in both projects. The two local Decisions introductions also carry different scope and evidence rules. A wholesale replacement would drop Bob's instructions about citing evidence.

### One name mismatch changes the design

A read-only Bob query of the named notes found `dev` under the untyped vault root `life`, and **three siblings** under Dev — `sase_bob`, `sase`, and `bob`. Only `bob` supplied a project name alias, `bob-cli`. None supplied `sase_project`. The proposed intermediate parent is a future arrangement.

I passed those three chains, the enabled project list and the effective route overrides to the opened plugin's `route_request` in memory. The table shows how the plugin routed each chain without a leading project override.

| Bob residence | Winning signal | SASE destination |
| --- | --- | --- |
| `sase_bob` | Ancestor stem `dev` | `+dev` |
| `sase` | Own stem | `+sase` |
| `bob` | Own alias | `+bob-cli` |

This exercised the routing function only. It neither dispatched a task nor predicted where a task with an explicit launch recipe would go. **Do not silently bind `sase_bob` to `sase-bob`.** The latter already names the integration plugin. Record a deliberate mapping if the owner chooses that repo for the group. A separate coordination repo is also possible. The hierarchy feature can ship without settling that linked task.

[Bob constructs a bounded, residence-first chain](https://github.com/bobs-org/bob-cli/blob/5bdc7df5e88ffd3d1598a3a0195562feddb88c28/src/native/agents/requests.rs#L2334-L2372). [The plugin matches overrides, frontmatter, stems and aliases](https://github.com/bobs-org/sase-bob/blob/84c89e1d73fbc02f69039ea144d76617975daee8/src/bob_sase/scan.py#L272-L316), [checks exposure across the chain](https://github.com/bobs-org/sase-bob/blob/84c89e1d73fbc02f69039ea144d76617975daee8/src/bob_sase/scan.py#L522-L597), and [renders inherited Bob instructions broadest first](https://github.com/bobs-org/sase-bob/blob/84c89e1d73fbc02f69039ea144d76617975daee8/src/bob_sase/mirror.py#L759-L813). Leave this path alone. Copying Bob instructions into repo memory would duplicate authority and risk publishing private text. Registering a new enabled area can already change a fallback route even if no routing code changes. Preview affected destinations and privacy refusals per host before onboarding. Never auto-register `life` to make the tree look complete.

## Requirements I would change

1. **Two kinds, one parent.** Use `repo_type: area` for a continuing responsibility and `repo_type: project` for a project. A subproject is a project whose immediate parent is a project. Areas can sit under areas or start trees. Projects in the tree have exactly one area or project parent. Allow multiple roots. Bob's reporting flag `root: true` and its vault root have no SASE management effect.
2. **Make joining explicit.** Require a parent for Bryan's migrated projects. For independent installations allow an explicit `parent: null` on a standalone project, with no inheritance. An omitted parent on a newly authored project is a validation error with a choice of parent or standalone. This narrow exception avoids a fictitious area for single-repo users. A standalone project can still offer defaults to its own children. Legacy checkouts continue working during migration.
3. **Keep operational relationships.** Parent, linked checkout and artifact sidecar are distinct. Show a cross-cutting link as “Related” where appropriate. A linked child appears once, with its checkout behavior intact. No automatic registration, clone, worker assignment, access grant, combined bead store or cascade on disable/delete. Sidecars and system `home` never participate.
4. **Share selected content only.** Start with one setting, explicitly selected authored notes, reusable web descriptions/rules, and specific strands. Keep local decisions immutable. Never import an entire parent bundle, home memory, arbitrary parent config or the vault.
5. **Publish a Project map.** One generator should give people orientation and agents a short routing hint. A complete private inventory belongs in a local view. A repository may expose a smaller, approved map.

These choices preserve the useful parts of the December discussions in `bob-cli-19u` and `bob-cli-19x` while giving the new inheritance requirement a concrete implementation. I checked both closed questions and their registered December reports. Neither supplied an approved implementation plan. The supplied reparenting, area-worker and sidecar-badge tasks remain separate.

## Why copy at initialization

| Approach | Benefit | Main failure |
| --- | --- | --- |
| Resolve the chain at every launch | Immediate parent edits | Results depend on available clones, permissions and branch tips. Native instruction files, CI and scheduler decisions can diverge. |
| Copy files once into ordinary editable child content | Simple first run | A later refresh cannot distinguish a deliberate override from an abandoned copy or hand edit. |
| Fetch pinned inputs on demand | Reproducible when accessible | A clean checkout still needs credentials or a populated cache. Native readers lack the full result. |
| **Commit selected content with its provenance** | Offline launches, reviewable updates, reproducible reads and rollback | Updates travel through child commits. Someone must review drift and withdrawals. |

Three useful precedents address different parts. [Cargo](https://doc.rust-lang.org/cargo/reference/workspaces.html#the-package-table) constrains which fields can be inherited. [Maven](https://maven.apache.org/guides/introduction/introduction-to-the-pom.html#project-inheritance-vs-project-aggregation) separates parent configuration from operating on a group of projects. [Go vendoring](https://go.dev/ref/mod#vendoring) pairs local content with a manifest and checks consistency. Go also documents the limits of detecting edited copies. For agent instructions, check the bytes too.

SASE already [commits a generated task-type snapshot](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/main/init_memory/root_rendering_task_types.py#L39-L59) and [checks committed instruction projections before regenerating project files](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/.github/workflows/ci.yml#L225-L240). A child-local snapshot fits both the per-invocation bundle and the native fallback. It adds no ancestry traversal at launch.

## What an author would write

Proposed syntax, using today's direct Dev relationship as a small example. All declarations live in the owning repo's `sase/sase.yml`. The shared notes and decision below are examples.

```yaml
# Dev
repo_type: area
roles:
  worker: { weight: 4 }
share:
  settings: [roles.worker.weight]
  notes: [review.md]
  webs:
    glossary: []                 # share just the descriptor
    decisions: [review-evidence] # descriptor plus one exact strand slug
```

```yaml
# SASE, after reviewing the proposed import
repo_type: project
parent: gh:bugyi-life/dev
# The local weight can now be removed if the owner wants it to track Dev.
share:
  settings: [roles.worker.weight] # forward this default to my own children
  webs:
    glossary: [sase-project]       # offer a local term under the shared rules
```

The child chooses the parent and reviews a concrete diff. The parent's `share` block is the maximum offer. By default, accept that offer at the reviewed revision. Use `inherit.exclude` for exceptions (for example, `[review.md, "decisions:review-evidence"]`) and `inherit: false` for a map-only relationship. A newly offered core note always appears as an instruction change needing review. Nothing automatically flows beyond one edge. A project can explicitly offer an accepted item to its children. Dev's onboarding template can preselect forwarding the weight and shared rules, with the choices visible in the diff.

For `Dev → Integration → SASE`, Integration accepts Dev's 4, re-exports the same setting, and may select one Integration decision. SASE can then take both. If Integration sets 3 locally and exports the field, 3 is the nearest offered default. If it omits the export, SASE receives no weight through that edge. No search past a parent's boundary. A read-only bulk preview should flag missing forwarding on expected branches, so Dev's owner can see which descendants would actually receive 4.

### One checkout must answer “why?”

Commit **one generated `sase/inheritance.lock.json`** plus imported Markdown at ordinary child memory paths. The lock is a versioned record of the accepted inputs. Settings live in it as typed values, outside the child's authored YAML. Keep flat notes and strands as single readable files. Keep shared descriptor source separate from the generated roster. Never import generated parent rosters or provider files.

For each entry retain the source repo identity, full commit, path and YAML key or canonical memory selector, source digest, selection rule, forwarding chain, destination, and digest of the owned content. Deduplicate source records and reference them by ID. Record the child parent declaration and import filter digest. Exclude timestamps, local paths, operator config, unrelated commits, secrets and machine names. Keep local overrides derived from current authored config so changing an override needs no parent fetch. Use the lock as an additional source in the instruction manifest and render cache. A source revision is evidence for the chosen export, never proof that it is still current.

For example, the proposed `decisions:review-evidence` row can read **Shared by Dev · accepted via Integration · edit `sase/memory/decisions/review-evidence.md` in Dev**. Expanding it shows that Dev selected the slug in `share.webs.decisions`, Integration forwarded it, and the child accepted it at the recorded revision.

Show the short origin at the point of use. In a file use a generated, renderer-stripped comment outside authored text. In `sase memory read` and the memory README show “Shared by Dev via Integration” and the upstream edit location. In `sase role list` show the winning source. Extend `sase project show` with a drill-down, for example the following proposed view.

```text
$ sase project show sase --why roles.worker.weight

Worker weight    2 units                  Local override
    SASE          2       sase/sase.yml · roles.worker.weight
    Integration   4       forwarded from Dev
    Dev           4       sase/sase.yml · share.settings
    Built-in      2

Remove the SASE value to use 4.  Current machine capacity stays unchanged.
```

A parallel memory view should answer “Why is this here?”, “Where do I edit it?” and “What would disappear if I changed parent?” Include the exact upstream revision, selector, and each forwarding decision in JSON. Offer a direct source link where visibility permits. During review show additions, changes, withdrawals, local masks and the effect on instruction bytes. An unchanged effective value can still be a meaningful provenance change.

### Settings have their own precedence

Only `roles.worker.weight` has a demonstrated shared use today. Use a small Rust registry of supported field paths, validators, precedence, reset behavior and display labels. Expand it with real examples. Reject whole objects, arbitrary dotted keys and lists. Never inherit management, identity, parents, repository inventory, plugins, tools, hooks, macros, templates, routes, credentials, visibility, sidecar settings or the host's available capacity.

For the **worker role configuration**, strongest first, keep machine overlays, user settings, child-local YAML, the accepted parent value, and plugin/built-in values. Preserve explicit per-turn queue behavior separately. Omission follows the offer. A positive finite local number wins over the offer, even if the two are equal. A local `null` keeps its existing meaning of falling through to the `default` role, which is 1 in the shipped config. Removing the local key restores inheritance. Reject zero, booleans, negative or non-finite weights on export/import. Warn when a valid weight cannot fit the machine's effective capacity. Never export a user or machine override, nor re-export a reset by resolving it against the publisher's machine.

This is easy to get subtly wrong. Both [Python](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/config/loading.py#L416-L454) and [Rust](https://github.com/sase-org/sase-core/blob/63aa51d059fbc5bd966a380e6c886cdb08cd83c4/crates/sase_core/src/config/merge.rs#L77-L113) special-case roles, gated by whether a local roles block exists. **The first successful migration may remove the last local role.** Feed inherited settings into the ordered layers before user and overlay values, and exercise the no-local-roles case. Use the same policy in [config provenance](https://github.com/sase-org/sase-core/blob/63aa51d059fbc5bd966a380e6c886cdb08cd83c4/crates/sase_core/src/config/provenance.rs#L49-L94), ordinary and explicit-project loaders, and [role source reporting](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/main/role_handler.py#L184-L235). The existing JSON `inherited` bit means fallback to the default role. Add separate origin data.

[Admission reads the target project's primary checkout and caches by source tokens](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/core/runner_slots/_queue_weight.py#L109-L160). Include the lock in that cache and the general config cache. A workspace preview must distinguish its proposed weight from the primary's live weight. No change to running claims. A lock-only update in the primary must reach the next scheduling decision.

### Web inheritance needs finer control than file copying

- **Descriptor.** Share the portable description, authoring rules and compatible web fields, including roster policy and read triggers. Strip the upstream managed roster. Support a single bounded shared section inside the child's descriptor, with clearly local prose outside it. Forward only the shared section by default. Keep the local web title and scoped guidance where desired. For conflicting structural options require a choice in the preview. Never concatenate two complete descriptors. Hash the shared section and owned fields independently of child text and the generated roster.
- **Strands.** Share exact slugs only. The child adds its own strands beside imported ones. Rebuild one roster from the union and retain on-demand behavior. For a descriptor with zero strands, track a small non-Markdown placeholder in the sibling directory, or defer activating the descriptor until the first strand. I prefer the placeholder so the authoring guidance is visible immediately. [The validator requires that directory](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/memory/web/validation.py#L45-L104) and [discovery ignores non-Markdown files](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/memory/web/discovery.py#L114-L143).
- **Collisions.** Check file names, case folding, normalized slug, keyword and effective aliases across the combined web. Show both owners. On conflict keep the existing files and require exclusion, renaming upstream, or explicit adoption of identical content. Treat `task-type` in these two projects as a negative fixture. Never silently shadow an accepted decision. Supersede at its origin or author a distinct local decision stating scope.
- **Dependencies.** Validate the combined candidate tree before applying. Enforce flat-note parent reachability, descriptor presence, required inline links, declared supersession targets and unambiguous existing links. Explain missing dependencies and let the author select them. Never export other notes just because a link or implicit glossary mention reaches them. Detect changed implicit matches in preview. Preserve ordinary link warnings where the current contract permits them.
- **Ownership.** Guard imported flat notes, descriptor sections and strands in mutation APIs as well as init. Give an edit-at-source hint. For local adaptation, exclude the item and explicitly detach a copy in one reviewed diff. Preserve child-owned content on removal. Retain project-over-home behavior and existing reader-owned audit logs. Record remote origin as supplemental metadata on the same read.

Use the existing [web planning and projection split](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/main/init_memory/root_planning.py#L261-L324) over the candidate file set. A separate `sase/memory/inherited/` directory would currently look like a web with a missing descriptor. Reuse current discovery and auditing. Reserve all generator-owned paths, especially `sase.md`, `task_types`, the memory README and agent instruction files.

## Refresh, validation and recovery

**Use one reviewed operation per child.** The existing [init registry](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/main/init_registry.py#L31-L78) runs memory before repo initialization. A parent cannot depend on the later linked-checkout step. Resolve the selected parent via the provider and audited repo access during explicit import. Read committed blobs at a verified revision as data. Refuse dirty upstream content as a source and show the exact commit being used. Never run parent code, hooks or templates. Keep child config trust checks in place. Parent memory can itself contain instructions, an instance of [OWASP's indirect prompt injection risk](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html#remoteindirect-prompt-injection). Show text and policy changes before accepting them.

| Event | Proposed behavior |
| --- | --- |
| First setup or reparent | Preview the parent identity, path, all exports, losses, overrides and visibility. Confirm this specific revision before writing. No generic unattended yes for new instruction sources. |
| Ordinary init or `sase memory init` | Render from accepted local inputs. On first interactive setup offer import. A changed parent with an old lock needs reconciliation. No implicit move to a newer upstream revision. |
| `sase init --check --diff` and CI | Local deterministic check of declarations, lock schema, digests, combined memory and generated outputs. The inheritance check needs no parent or network access. Report “locally consistent · upstream unchecked”. |
| Explicit refresh, e.g. proposed `sase init -U/--update-parent` | Offer a read-only check/diff mode and a separately accepted apply. Compare the selected export digest. If nothing relevant changed, preserve the old pin and write nothing. Show “unavailable” when freshness cannot be checked. |
| Launch, ordinary read, native projection | Consume the child's accepted files. No new repo opens. A missing parent clone has no effect. A corrupt local import or mixed generation fails preflight with a repair hint before new work uses it. Preserve existing provider fallback for ordinary adapter failures. |
| Parent withdraws a note or child changes family | Preview removals. Delete only content still matching prior ownership and digest. Block on edits, broken dependencies or orphaned local strands. Offer detach or restore. Revert the child's accepted change to roll back. |

For a multi-level tree, a child imports **the immediate parent's committed offer**, including any accepted upstream contributions the parent chose to forward. Check ancestry by stable identity, reject duplicate parents, self-links, loops, invalid area edges and excessive depth. On first join or reparent validate the current chain, including the new child's identity, against verified sources. Detect a cycle introduced by concurrent reparenting in a later full graph check. A local pin proves only the recorded chain. Show which ancestor still needs refresh and offer parent-first previews for known descendants. Failure on one branch leaves its last accepted content intact. A source revocation needs an explicit affected-child list and follow-up review. It cannot reach every disconnected clone immediately.

Prefer identity by provider, host and repository ID when available. SASE already obtains a [provider repo ID](https://github.com/sase-org/sase-github/blob/412a3b8fd79b6182bbcfed98f7fc8abb7ca167f7/src/sase_github/workspace/onboarding.py#L520-L530) and [compares it during recovery](https://github.com/sase-org/sase-core/blob/63aa51d059fbc5bd966a380e6c886cdb08cd83c4/crates/sase_core/src/project_onboarding/plan.rs#L925-L951). Keep the human-authored provider ref as a locator. On move, verify identity and propose a locator correction. If identity changed, require a new binding. For bare Git use a portable explicit ID with a locally bound source when no stable provider ID exists. Never follow an ambiguous alias or a newly occupied old path. Show display names, with explicit identity only in diagnostics and JSON.

**Avoid constant churn.** First-parent history for December 2026 in New York time showed 19 Dev commits, 182 integration plugin commits, 729 SASE commits and 885 Bob CLI commits. Only 2, 2, 3 and 2 respectively touched `sase/sase.yml`. These are measures of activity. A future export might also change when a memory file changes. Hash the selected, normalized export including relevant rule and forwarding changes. Pin a full verified commit when that changes. Keep observation timestamps and latest-seen tips out of committed files. A parent's README change must never churn its children's locks.

**Apply safely.** The [current file writer](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/main/init_memory/root_application.py#L15-L56) writes files sequentially. Build a complete candidate overlay first. Hold a checkout lock, recheck source and destination digests, reject symlink escapes and traversal, journal before-images, stage sibling files, atomically replace each and publish the lock last. Readers must detect an interrupted transaction. Resume or restore only if expected bytes still match. Never overwrite concurrent edits. Integrate with [existing dirty-file ownership](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/main/init_memory/project_deploy.py#L262-L284) and host finalization. Keep unrelated README edits out of automatic commits. Local checks establish consistency. A separate explicit upstream verification can reproduce the lock at its pinned commit. A digest written beside editable files cannot authenticate the author.

## The Project map

**Make it useful in one screen.** Show the path to the current project, its direct children with a short purpose, then approved related links. Let the ancestor names act as navigation. Bold the current project. Omit empty groups and collapse a long tail in native Markdown. Avoid global trees, counts of hidden nodes, badges, directory keys and descriptions copied from operational instructions.

An illustrative README excerpt after a future adoption might read as follows.

> ### Project map
>
> [Dev](https://github.com/bugyi-life/dev) › **SASE**
>
> | Child project | What lives there |
> | --- | --- |
> | [SASE Telegram](https://github.com/sase-org/sase-telegram) | Notifications and replies from Telegram |
>
> **Related** · [Bob integration](https://github.com/bobs-org/sase-bob) connects tasks to agents.

This example assumes explicit publication approval and deliberately leaves the intermediate group undecided. In agent instructions use the existing Repositories section with a single compact line such as `Dev › SASE · Child: sase-telegram · Related: sase-bob`. Preserve operational advice and the repo-open rules. Reserve `+name` hints for runtime views that can verify a launchable target. Keep the locally known tree and explanations in a proposed `sase project tree` command and `project show`. The [existing list](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/main/init_memory/config.py#L295-L368) intentionally skips auto-cloned repos and hidden or bead sidecars. It is incomplete as a family index. Extend [the template input](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/main/init_memory/root_rendering_notes.py#L51-L88) compatibly, including custom templates and the invocation cache. Keep detailed origin records off the recurring context budget.

**Solve reverse discovery explicitly.** A parent checkout cannot infer all children offline. The child declaration is authoritative. Index verified declarations from known repos locally and label coverage “known on this machine”. An explicit map refresh can accept a child ref absent from the registry. For publication, require child opt-in and parent review. Commit a small generated catalogue of approved direct edges, safe display names, one-line summaries and URLs in the parent. Validate the reverse link at refresh. Use a digest of the relationship facts, excluding generated maps and lock pins to prevent circular updates. Both generated memory and a bounded root README block render from that same catalogue and the accepted ancestry. A sparse machine must never erase children it cannot see. Mark unavailable entries unverified for the operator and require a live check before republishing. Removing a child takes an explicit removal or a verified changed edge.

Use one opt-in marker pair in the **root** README. Refuse duplicate, reversed or unmatched markers. Preserve everything outside the block, escape Markdown, validate link schemes, allow a preview for a missing marker pair, and leave custom files untouched until opted in. The separate generated `sase/memory/README.md` can list origin and edit links for each shared note.

**Treat all committed output as disclosure.** Public parent with private child is fine. Keep the child name, count, URL, revision and relationship out of the parent's tracked files and public diagnostics. For a public child with a private parent, even the authored parent locator leaks. Refuse a public tracked edge and import. Offer a private machine-local association with no published lineage or shared content. Apply the same test to every upstream origin and forwarding hop. For private-to-private copying verify compatible audiences or require explicit sharing authorization. Unknown visibility blocks new disclosure. Recheck before visibility transitions. [GitHub documents why removal cannot recall existing clones](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository#about-sensitive-data-exposure).

## Migration and proof

The riskiest change is replacing a local authorization check. [SASE reads only the local mapping](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/project_management.py#L49-L91). There are also direct tests in `_linked_repo_config_defaults.py:102` and `_linked_repo_config_entries.py:123`, plus regular expressions in [bare Git](https://github.com/sase-org/sase/blob/2d92de7087f51a1766102bb17284ac0fcb53b159/src/sase/workspace_provider/plugins/bare_git_workspace.py#L118-L141) and [GitHub onboarding](https://github.com/sase-org/sase-github/blob/412a3b8fd79b6182bbcfed98f7fc8abb7ca167f7/src/sase_github/workspace/onboarding.py#L408-L433). Changing one helper alone risks inconsistent sidecar creation, enrollment, flags and provider instruction delivery.

| Local declarations | Proposed outcome |
| --- | --- |
| Neither field, or legacy false alone | Unmanaged. A tools-only file remains tools-only. |
| Legacy true alone | Managed, unclassified. Keep behavior and offer migration without guessing a parent. |
| Valid typed declaration alone or with legacy true | Managed. Both kinds retain current project capabilities. |
| Legacy false plus kind, duplicate keys, unknown kind, invalid shape or misplaced parent | Explain and refuse new management effects. Preserve existing resources for repair. |
| Any managed marker from user, plugin, parent or generated layer | No authority. Only the repository's own declaration can opt it in. |

Keep local authorization separate from external graph health. No offline parent check can deactivate a valid managed repo. First land consistent readers, including provider probes and setup journal recovery. Then offer reviewed writes with a transitional true marker for old readers. Do not remove the last local weight until every scheduler consuming that checkout understands the lock. Use the project's sunset flag process for the temporary compatibility branch. Retire legacy writes and later the old reader only after upgrade evidence and a supported migration. Preserve explicit enrollment with `-M`, setup previews and recovery from interrupted onboarding. A preview must show changes to sidecars and hand-authored agent files before anyone adopts a previously unmanaged repo.

**Implementation boundary.** Put typed declarations, graph checks, selection, precedence, provenance, disclosure decisions and deterministic change sets in `sase_core`, with versioned PyO3 contracts. Update the Python binding checks and `sase-core-revision.txt`. Python handles provider I/O, config adapters, Markdown, CLI and existing memory publication. Coordinate the `sase-github` probe release. Reuse the same resolver for CLI, scheduler, wizard, validation and future UI. No new Bob schema or dispatch change is necessary. The code locations above use SASE `2d92de7087` and opened core `63aa51d059`. SASE's CI pin was `2b62fa2b19`. Host readings used SASE `0.20.0+190.g19a725486` and core `0.50.0`.

The governing SASE records are `decisions:rust-core-required`, `decisions:project-labels-never-keys`, `decisions:instructions-per-invocation`, `decisions:readable-agents-md`, `decisions:audit-rows-belong-to-the-reader`, `decisions:memory-webs`, `decisions:webs-render-in-their-own-section`, `decisions:rosters-load-on-demand`, `decisions:memory-links-are-authored` and `decisions:corpus-before-mechanism`. Bob's `decisions:areas-hang-from-the-vault-root`, `decisions:vault-root-file-is-configured` and `decisions:decision-rules-are-read-at-planning-time` explain the separate root and roster contracts. A subsequent implementation plan should identify each real memory change for review, including the source of generated guidance.

### Acceptance checks for a pilot

1. A three-generation fixture accepts one shared reference, both web descriptors, one strand and the weight. A fresh child-only clone reproduces the projections, memory reads and explanation with zero parent I/O. Check runtime and committed projections for one copy of each rule, correct on-demand rosters and byte-identical `AGENTS.md` and `CLAUDE.md`. Run init twice with zero second diff.
2. Verify worker claims and reported sources agree for 4 inherited, 2 local, explicit null, user and machine overrides, a missing local roles block, a lock-only change and a different current working directory. Preserve explicit queue requests. Test an undersized machine.
3. Change one rule, remove one export and separately make an unrelated parent commit. Only the first two offer changes. Simulate parent outage, renamed remote, repository replacement, a cycle, disabled project, lost dependency, edited copy, stale preview, concurrent refresh and interrupted writes. Each must preserve recoverable local work.
4. Reproduce the Task Type collision, empty web, alias conflict, private sentinel text and hand-authored Telegram instructions. No overwrite, no public leakage in any tracked output or preview intended for publication. Verify an absent child on a second host cannot delete an approved edge.
5. Compare Bob routing, exposure refusals, project identity, linked opens, revision pins and sidecar behavior before and after the pilot. Show proposed route differences before any new area enrollment. Keep the linked work independent.

**Evidence limits.** This was source research with read-only host observations, Git counts, a metadata-only Bob query and an in-memory routing probe. I did not test a new implementation, verify all hosts or infer publication approval. Earlier context came from audited reads of Bob CLI's `research:202612/sase_project_family_tree.md` and `research:202612/area_project_note_aliases/area_project_note_aliases.md`, SASE's `research:202612/leaf_projects_and_aliases.md`, and the linked snapshots on `sase-2b7`. Current code and the new request take precedence over those earlier proposals.

## Recommended solution

**Adopt a single-parent project tree with reviewed, child-owned snapshots.** Pilot Dev and one already-managed child with the worker weight, one shared web rule and one deliberately selected strand. Prove that removing the duplicate 4 changes only its displayed origin, then show the exact diff and rollback of a parent update. Ship the compact Project map from verified, publishable edges. Expand to Bob and a linked child only after the pilot preserves their local instructions, task routing and checkout behavior. Keep the grouping decision for `sase_bob` explicit. The success criterion is simple — a person looking at one checkout can tell what applies, where it came from, who can change it and what the next refresh will do.
