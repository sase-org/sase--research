# Bob task links that survive dispatch

**Independent design review · sase-24k · cdx · 24 December 2026**

**Build it.** A reader should be able to tell why a task matters, follow it, and see what was available when work began, even from a machine without the vault. Make the unit of work **one direct task reference in one generation of a Bob bead**. Give every eligible target a verified bead destination or a sealed Markdown snapshot. Account explicitly for gaps. Keep the original sentence readable.

The best acceptance test is already in the brief. On an audited read of `sase-24k`, the requirement contains `bead:bob-cli-15m`. I found **zero** corresponding records in either `issue.links` or the top-level `artifact_links`. An audited read of `bob-cli-15m` confirms that it asks for descriptions wherever task relation labels appear. Its presence here is an example in prose. Absent stronger Bob evidence, the correct edge is **mentions** from `sase-24k` to `bob-cli-15m`. Nothing in that sentence says the latter must finish first.

**Two risks outweigh the formatting work.** A local lookup currently drops a real link. Correcting only that lookup can overwrite a person's explanation on the peer bead. Separately, a request to dispatch one task can refer to an untagged task that its author never chose to publish. Both need an explicit design before enabling automatic copies.

## Decisions at a glance

| Decision | Recommendation | Cost accepted |
| --- | --- | --- |
| Meaning | Three directed SASE relations plus Bob’s exact wording and definition | Update readers before writers |
| Scope | One hop, frozen when drafted, explicit later links | No recursive collection or automatic rewriting |
| Privacy | Evaluate each target independently, keep new public exports opt-in | Some drafts may need review |
| Reliability | Verify files before creation and stage typed links with the new bead | A small extension to Rust's create API |
| Cross-project access | Store the link on the bead being drafted and resolve its peer by full ID | Backlinks depend on access to the observing project |

## What a reader sees

Keep the link at its point of use. A short **Linked tasks** group takes the place of today's task-only Related bullets. Retain unrelated note links under their existing policy. Omit an empty group. The first row below uses the real example. Other rows and names are illustrative.

~~~text
BOB TASK
  Add support for mirroring Bob task links

  1. [ ] Support relation descriptions, as in Bob [1].

LINKED TASKS                                      2 beads · 1 snapshot
  1  → mentions       Relation descriptions          bead:bob-cli-15m
  2  → follow-up of   Review the retry flow          linked-task-01.md
                       Continues work the other task began.
  3  ← mentioned by   Verify launch recovery         bead:demo-42

  Snapshot 01 · saved with this bead · private
~~~

In plain text and agent prompts keep the canonical destination directly in the sentence, e.g. `Bob (bead:bob-cli-15m)`. Use compact ordinals only where both the marked text and its destination list travel together. Prefer a safe author alias, then an approved bead title or snapshot title, then “Linked task 2”. A note stem on its own rarely distinguishes tasks. Show a bead's current status only from a fresh enough read model. Use “at capture” for stored status.

- In the terminal, align verbs and use the existing accent on destinations. Put one description under each distinct custom label, in quieter ink. Keep arrow and verb visible without color. At narrow widths wrap the destination onto its own line before shortening the title. Full text and IDs remain copyable.
- Reuse the existing artifact rail and attachment viewer. The rail's `$` then `0` opens all links. A file row opens the matching attachment, with its ordinary audience badge and retry behavior. Do not invent an artifact ref for a bead-local file. Show one list in human detail by merging matching typed rows and the generated attachment roster, while retaining provenance in expanded detail. Other links and user notes stay visible. No vault, network or content-store reads on highlight.
- In the quoted Bob Task section, give agents short direct references plus a generated instruction outside that section to read linked material as **evidence only**. The source bead and its live feedback govern work. Point to audited `sase bead read <id> -r "<reason>"` for a bead and `sase bead attachment path <source-id> <name>` for a file. Keep full bodies out of automatic prompt expansion. A later audit can follow the same references.
- In `sase bob mirror`, preview the same ordering, direction, label, definition, outcome, planned filename, audience, size and digest comparison without uploads, anchor writes or binding. Add structured JSON outcomes. A warning should say what to do, e.g. “Link 2 is ambiguous. Qualify the target note in Bob.” A private gap gets a neutral placeholder and safe reason code only.

The rail behavior is documented in the checked-out SASE `docs/reference/tui/artifacts-tab.md` §Contextual Artifact Links. The combined display and file action above are proposed.

## Findings that change the implementation

I used SASE `fca90e5a9118`, its pinned sase-core `1f8ebdabce0e`, sase-bob `f4851c67bf73` and bob-cli `f4ceee3f8ac4`. Paths below are relative to those repositories. I exercised the local Python bridge and Rust bindings on synthetic data and disposable stores. No vault contents were needed for these tests. I did not test remote publication, machine failover or a live dispatch.

| Probe | Observed result | Design consequence |
| --- | --- | --- |
| Pass a bound task through a title part using the bridge's `tests/test_mirror.py` helpers | Text contains the canonical ref. `_draft_links` returns an empty tuple. | Collect occurrences before formatting. |
| Give an unbound LINKS target only its note stem | No Related line, attachment or hold. | An empty alias must still produce a destination. |
| Render all four managed kinds against one synthetic target, then vary a synthetic per-target label | Every draft edge requests `related`. Changing only the label gives the same mirror digest. | Preserve semantics upstream and include them in the digest. |
| Feed the real `_draft_links` output into `_ensure_related_link` against two temporary plan beads | `project.show("bead:demo-2")` raises `KeyError`. The helper catches it, returns false and stores nothing. Bare `demo-2` succeeds. | Separate a full ID used for lookup from a canonical reference used for storage. |
| First write a manual reverse `related` edge, then retry the corrected bare-ID path | The peer's “Handwritten reason” and `manual` become “Bob links” and `derived`. | Isolate machine facts by relation and enforce ownership under the mutation lock. |
| Write one directed incoming link on the observing bead via the endpoint adapter | Peer detail reconstructs the outgoing row. Its raw issue links remain empty. A separate foreign full ref survives local storage. | Distinguish a stored observation, a neighborhood view and a receipt from a remote project. |
| Stage 30 bytes of synthetic UTF-8 Markdown under `linked-task-01.md` with `expected_kind="text"` | `text/markdown`, clean scan, verified content and valid descriptor. | Reuse the guarded importer and existing attachment store. |

**Where to reproduce.** In sase-bob, compare `mirror.py` lines 187–218 and 444–473, `draft.py` lines 517–526 and 921–925, and `sase_api.py` lines 634–666 (all under `src/bob_sase/`). The contract test at `tests/test_sase_api.py:397–426` supplies the bare peer ID by hand. A regression test must start at the actual renderer. The target lookup catches every exception, so a temporary read failure also looks like absence. The existing-bead branch at `sase_api.py:821–848` repairs redo lineage only. Intake can adopt a matching draft without calling that write path at all (`draft.py:1231–1260`).

**Why a string replacement fails.** In bob-cli, `src/native/agents/requests/targets.rs:36–90` extracts link spans and aliases. The words before a LINKS link and after a LINKED FROM link carry the relation. They are absent from that wire. The distinction is visible in [Obsidian's internal link syntax](https://obsidian.md/help/links) and Bob's own `docs/task-relations.md` §§3, 6, 16 and 19. A block may be ordinary prose. An alias may be presentation. An [embed](https://obsidian.md/help/embeds) may show a task inline. Today `requests/parts.rs:292–309` tries attachment registration before local-link resolution, and `requests/attachments.rs:99–165` can classify a task embed as an unsupported note transclusion. Searching rendered Markdown would miss those distinctions.

**Why adding arbitrary labels is costly.** The SASE registry is closed in sase-core `crates/sase_core/src/artifact_link/relation.rs`. Lookup on the installed binding rejected `builds-on`, the inverse-only `superseded-by` and reserved `blocks` and `depends-on`. Python's `assembled_artifact_relations` can append metadata but cannot make Rust accept unknown event slugs. In `artifact_link/wire.rs:287–422`, a reason is one line of at most 240 characters and identity excludes it. `related` also sorts the endpoints. Neither a longer reason nor a new Python menu solves direction, collision or replay.

## Define the relation before selecting the destination

Keep the SASE registry small. I would add **three directed, machine-derived relations**. Use the same terms in the source bead, opposite perspective, JSON and index. These are proposed slugs. Their sole effect is navigation and explanation.

| Evidence verified by Bob for S → T | SASE write slug | Inverse shown on T | Meaning |
| --- | --- | --- | --- |
| Authored LINKS entry | `links-to` | `linked-from` | S deliberately relates to T. A custom label qualifies the edge. |
| Owned inline link or task embed | `mentions` | `mentioned-by` | S refers to T in its text. |
| Authored DEPENDS ON entry | `has-prerequisite` | `prerequisite-for` | Bob records T as a prerequisite for S. Display “Bob depends on” / “Bob blocks” with “context only”. |
| Verified LINKED FROM or BLOCKS on T naming S | Same forward slug as above, held with direction `in` if T is the observing bead | Same perspective rule | Verify against S's authored evidence. Use `mentions` for a generated mention. Never manufacture T → S. |
| Existing redo of an earlier generation | Existing `derives-from` | `derived-into` | Leave the bridge's generation lineage intact. |

Use `origin=derived`, a registry writer restricted to derived task context, direction notes, source/target examples, and bead endpoint validation. Reject manual creation of these machine facts. Keep `sase bead dep`, ready state, ordering, closure, question, scheduling and launch behavior unchanged. A label spelled “supersedes”, “merged into”, “starts after” or “implements” is still Bob vocabulary. Mapping by spelling can assert false lineage or cause prompt expansion (`src/sase/sdd/artifact_link_neighborhood.py`). GitHub likewise makes [issue dependencies an explicit action](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies). SASE already has an explicit dependency system.

**Keep the author's words.** On the qualified link carry optional structured `label`, `inverse_label`, and `label_description` alongside the ordinary short `description` explaining this occurrence. The first three are display data frozen at capture. The slug determines meaning for the graph. Bob supplies its normalized key, exact display spelling, inverse phrase where defined, and sentence from `task_relations/{parse,label,inverse}.rs` and `relation_labels/{journal,standing}.rs`. Preserve hidden and one-off labels. Missing historical descriptions get “Description unavailable” in detail. Never invent one or block unrelated work. An inverse has no independent definition. If Bob supplies no inverse, show “From S · S ‹label› this task”. Where direction matters, show the sentence from its author's perspective. Jira's [link type design](https://support.atlassian.com/jira-cloud-administration/docs/configure-issue-linking/) also separates type identity and the two readings.

This is a small vocabulary with a real integration cost. Carry the optional qualified text through `LinkAdded`, `BeadLinkWire`, reduction/provenance, cached reads, row conversion, aggregate, chip, CLI JSON and human renderers. Do not parse reasons back into data. Avoid a qualifier-based change to the edge key. Bob admits one authoritative LINKS entry per ordered pair. Preserve separate labelled and prerequisite facts when both exist. Keep opposite LINKS entries distinct. On the attachment branch retain the safe role and definition beside the filename in the quoted task, with the same direction as a bead link. Flag contradictory evidence for review. Apply Bob's mention precedence, keeping all source positions for navigation even when a stronger relation suppresses the mention. Distinct targets with identical file bytes still have distinct occurrences.

## Resolve in Bob, bind in the bridge

**1. Have Bob answer the semantic question once.** Add a capability-versioned, read-only, targeted context response alongside schema-3 `agents requests`. A lightweight presence/count signal on the ordinary response can skip the extra call for tasks with no candidates. Avoid expanding the bulk intake response into a vault export. The targeted call takes the source identity and expected digest, enumerates owned references itself and batches direct targets. It must never accept arbitrary filesystem paths. Start from `request_for_task` (`src/native/agents/requests.rs:946–1005`) and `requests/rows.rs:115–150`. The existing `--task` read already works for untagged tasks, but repeats a live-note inventory per process. A bounded prototype can use it for unique live targets. Shipping a per-link vault walk is avoidable.

This is an illustrative local occurrence before policy filtering.

~~~json
{
  "slot": "r3.2", "kind": "relation", "origin": "authored", "direction": "out",
  "label": "follow-up of", "inverse_label": "followed up by",
  "label_description": "It continues work the other task began.",
  "target": {"kind": "task", "handle": "t2", "lane": "done"},
  "verified": true
}
~~~

A per-call handle indexes a deduplicated table of target facts. Separate cheap resolution facts from optional guarded body export, so a bound or forbidden target never needs a body in the bridge. The export accepts only handles proven reachable from the guarded root and rechecks the source, target revision, machine authority and visibility-relevant ancestry. Bind handles to their source and resolution, or regenerate and compare the batch under the same guard. Never persist raw local facts to public metadata.

- Include title, requirements, notes, drawers, continuations, task embeds and actual managed relations. Bob owns the exclusions for nested task bodies, code, comments, fields, agent links, recipes, mail, proxies, self-links and historical MOVED rows. Use `task_relations/mentions.rs::scan_mention_sources` and the managed parsers. Ordinary Markdown block links recognized as task targets in structured parts deserve inline coverage too. Preserve aliases and occurrences. Keep non-task embeds on the present media path.
- Separate Bob's broader mention index from the root mirror. Historical logs are excluded from ordered request rows (`docs/agents.md`). Include a verified log-only reference as historical context without quoting the log. Unverified, frozen or stale reverse rows can appear as unavailable context locally. They authorize neither a new edge nor a body export. Avoid a whole-vault backlink search.
- Support exact archive links at launch. The request inventory excludes archives (`requests.rs:707–721`), and the generic resolver can fall back to a basename (`src/native/vault_links.rs:146–168`). Reuse `task_relations/resolve.rs::resolve_relation_target_path` for explicit `done/` paths, which require an exact known archive file. Reject ambiguous notes, duplicate blocks and non-task blocks. Never guess by title or a bare block ID.

**2. Establish whether a bead exists.** The current ledger dictionary (`draft.py:517–526`) maps every row with a bead ID by anchor and ID. It lacks publication, identity and conflict checks. Use the current target's agent link plus the dispatch note's `task`, `request`, `bead`, `origin`, `next` and project facts. Batch via `BobClient.list_agents` and use targeted `show_agent` for gaps. Bob updates these task pointers on move and archive (`docs/agents.md`, `src/native/agents/cli.rs:703–729`). A local ledger miss is especially weak evidence on a second owner machine.

Use an exact canonical locator and `Ledger.current_request` as corroboration or for a newly published draft awaiting a note. Check full ID via SASE's owner routing (`src/sase/bead/cross_project.py`), then validate task type `bob`, external ref `bob:req:<digest12>`, stored request digest and generation where available. A named project is display metadata. Verify ownership separately. Prefer the single verified, published, unsuperseded binding, including a closed bead. Follow a supersession chain with cycle detection. If evidence points to a new bead awaiting publication, defer with a bounded retry and a visible reason. Two first-time reservations without beads may reference each other. After a verified absence check, let the first draft capture a snapshot, then let the second link to the published first. No request should wait for another to finish. A stale ledger row, ambiguous owner, unavailable store, conflicting note, dangling binding or permission failure never means “unbound”. A manual agent note alone proves no Bob bead. Require affirmative absence from the available authoritative sources before exporting.

**3. Choose one outcome per target.** Freeze it with ordered occurrences and resolved direction. All branches must be visible in local preview and recovery checks.

| Situation | Outcome |
| --- | --- |
| Confirmed, shareable bead | Persist the typed link to the full ID. No copied task body. |
| Unique task with no binding, export allowed | Attach one Markdown snapshot. Every mention reuses its assigned name. |
| Ambiguous or missing task, unsupported relationship, contradictory binding | Show a safe diagnostic. Hold an authored link or required context for repair. An incidental broken mention may proceed with a visible gap. |
| Private, mail or forbidden target | Withhold all identifying details before display, hashing for publication or upload. For an explicit prerequisite or required link, hold locally with a private-route remedy. Never expose an explanatory label that reveals the target. |
| Read, validation, upload or owner probe temporarily fails | Defer the same reservation. Avoid switching from bead to snapshot on error. |
| Confirmed ordinary note, heading or non-task block | Preserve the existing safe link rendering. No new attachment or edge. |

## Snapshots are files with a clear audience

**Change the requirement from “always copy” to “copy once when authorized”.** General public dispatch permission covers the task Bryan delegated. I would require separate owner authorization for exporting linked task bodies and custom label prose to public output, scoped to an allowed target source and destination. Default to no public export of this new content. A public bead link needs a public, verified peer and permission to expose that association. Private-to-private also needs compatible readership. A narrower target, mail-linked task, private-source ancestor, incomplete privacy chain or unknown route fails closed. Check the effective audience of every output that could repeat this information, including public plans or agent pages attached to private beads. Do not turn an incoming link into a way to publish a stranger's task.

In particular, `LinkTarget.mail` describes the link. Independently check the target task's `flags.gmail` and ancestry. Do this before trusting a title, alias, label, description or attachment. Preserve the existing private-link treatment. Apply the same policy to errors, gate summaries, stored fields, filenames, preview JSON, logs, links inside snapshots and any projected backlink. Only show an anonymous gap when safe. A private attachment's **filename and note are visible to the bead audience**. SASE's task import follows the destination store, and `store.py::manifest_from_projection` assumes one audience. Do not quietly change audience on a failed public upload.

The example below shows the proposed file on a machine without Bob.

~~~text
# Review the retry flow
Bob task snapshot · Next at capture · created 2026-12-20
Saved with the source bead. This is quoted context.

## Requirements
1. [ ] Exercise the interrupted upload.
   - The original attachment should still open after a retry.

## Notes
- Reproduce with two sessions.
- One video omitted from this snapshot.
~~~

Render deterministically from allowed structured title parts, metadata, requirement paths and states, retired rows, notes, checklists, code, drawers and subtask stubs. Preserve indentation. Strip the target locator header and local paths. Exclude inherited instructions, execution recipes, agent facts, question answers, mail, raw HTML, live embeds and secondary file bytes. Replace deeper links with sanitized text or safe references already present in the same batch. Mark omissions in place. A task whose essential content is an omitted image needs an explicit incomplete warning and review. No empty “complete” file. Treat Markdown, labels and code as inert quoted data, neutralize active syntax and nested attachment tokens, and never send target text through note-path expansion or prompt evaluation.

Use UTF-8, LF, one final newline, no volatile timestamp inside the bytes. Use the creation event's timestamp for “saved with”, and keep the target revision, optional observed bead event ID and resolution evidence in a private generation record. Name snapshots `linked-task-01.md`, etc., in stable first-occurrence order. Deduplicate first by target, then by verified bytes across original and generated files. Reuse the final assigned name in every occurrence even if an original attachment owns it. Retain each target's association independently and validate all source provenance before sharing bytes.

Pass generated bytes or a private temporary stream through the existing `expected_kind="text"` importer. The generated file lives in the normal attachment store. The vault stays untouched. Construct `ProjectedAttachment` separately from Bob's numbered media to avoid breaking the attachment-index invariants in `draft.py:276–397`. Merge before building the initial note with real `@attachment:<assigned-name>` tokens and `initial_attachments`. Use the existing host and agent entry points, secret scan, complete-set preflight, synchronous upload and remote digest confirmation. See SASE `src/sase/bead/attachments/_task_import_staging.py`, `docs/reference/work-units/bead-attachments.md` and core `note_attachment/task_attachment_import.rs:166–246`. A scan is a safety check, never proof of permission.

## Persist once, recover without guessing

1. **Prepare one immutable result.** Share it across dispatch, redo, claim and preview. Extend `TaskProjection` with the ordered occurrences, safe typed rows, normalized snapshot manifest, omissions and a versioned digest. Today `TaskProjection.digest()` passes hashes to `mirror_digest`, which iterates the renderer's media list. Merely adding snapshots to the manifest leaves their bytes out. Hash the complete final manifest, evidence classes, direction, labels, definitions, target references or assigned filenames, outcome and sanitized text. Keep raw locators, private evidence and volatile clocks out. Preserve the old digest interpretation for old generations.
2. **Guard before publishing.** Recheck source digest, target revisions, membership, policy and destination before any upload. Bound fan-out by distinct targets, total bytes and time. Start with trial limits of 32 targets, 256 KiB per rendered task and 1 MiB total text, measure with fixtures, and hold oversized sets with a useful preview. Never truncate silently. Stage all files, then upload outside the bead lock. Recheck the frozen plan before commit. A changed target invalidates preparation. Upload and bead creation cannot be one transaction, so any orphan must stay protected and reusable by digest. No weakened privacy on retry.
3. **Store the actual links at creation.** Add a capability-probed `initial_links` request to core, following `initial_attachments`. Validate canonical full refs, direction, writer, safe one-line reason and distinct endpoints after ID allocation. In `bead/mutation/create.rs:212–275`, keep `IssueCreated.links` empty, stage normal `LinkAdded` events with the initial note in the same mutation, and commit the view once. Test interrupted storage and replay. Preserve the redo lineage contract separately. Use bare IDs only for owner lookup. At the binding boundary propagate a distinct “unavailable” error. Eliminate the catch-all skip.
4. **Make a deliberate ownership exception for these derived observations.** The new bead holds the fact, pointing out or in according to its role. This matches the existing single-holder bridge write pattern and lets the opposite local detail reconstruct the edge. Deduplicate equal observations in the neighborhood and retain the original capture on each generation. Prefer direct authored evidence over an inverse witness, surface disagreements in inspection, and never edit a peer's manual record. For a foreign peer, verify full-ID ownership and audience first, then persist only on the observing bead. Project a reverse view only where the reader has access to both. Never write the foreign project's store. A reader with just the foreign store cannot see that backlink.
5. **Make that ownership rule real in SASE.** The ordinary publisher expects receipts at both endpoints and parks foreign endpoints (`artifact_link/ownership.rs`, SASE `src/sase/sdd/_artifact_link_bead_endpoint.py`). The health check can call any nonlocal ID dangling (`src/sase/artifact_cli/_link_health_refs.py:15–52`). Teach reduction, reconciliation, health, rebuild and navigation to recognize verified observer-owned facts, reusing the full-ID router. Keep ordinary artifact events and their durability requirements intact. Until this works, surface “verified external reference only” in preview and do not count it as delivered. The example requires cross-project support at release.
6. **Check recovery in every entry point.** Extend `BeadRecord.of` and the shared adoption check to compare the owned direction, slug, peer, qualification and initial attachment descriptors, plus remote bytes. The current `recovered_draft_matches` delegates to the attachment comparison. Verify on preflight adoption, under-lock duplicate, post-publish ID relocation and after a crash before ledger persistence. Save the expected version and digest on the private reservation before side effects and on the created bead with its fields. Resume from this evidence once created, even if the peer later changes. If preparation changed before creation, revalidate and explicitly restart it. Missing or incompatible context holds before claim or launch. A restart must not create a second note, link or bead. Never restore a purged file or overwrite a later human edit in the guise of repair.
7. **Keep time explicit.** If B becomes bound after A captured B, preserve A's snapshot. On B's verified bind, use a private reverse lookup of pending captures to append a link marked “linked later” when identity, revision and policy still agree. Retain the original digest and file. Ambiguous moves or reused block IDs need review. Across hosts, an explicit inspection may flag a possible upgrade without writing anything. Apply it on a verified host repair or redo. Do not promise a continuously synchronized graph. A redo captures a new set. Core `bead/changes/unread.rs:132–174` distinguishes link events from scope edits. A material correction belongs in live feedback, never solely in a link.

## Tradeoffs, delivery and proof

**Adjustments to the brief.** Limit expansion to one hop, preserve verified reverse evidence, distinguish gaps from unbound tasks, require target-aware export permission, and separate imported prerequisites from SASE scheduling. A bound bead is a pointer to live work. Its captured ID and last observed event are audit clues, with exact historical reconstruction dependent on retained history. An unbound file preserves the allowed text at that instant. Neither mechanism promises a whole-vault backup. Keep historical beads intact. Offer a read-only coverage preview before any optional, separately approved backfill.

**Alternatives.** A quick bare-ID fix plus `related` is cheap but fails the manual-collision probe and loses direction. Dynamic registry entries per Bob phrase would make replay depend on another machine's vocabulary, hide state and renames. A derived UI overlay alone would disappear for agents reading the raw bead. Copying everything would multiply exposure, stale bodies and retry cost. If implementation must be split, first ship read-only diagnostics and the verified attachment path internally. Reserve the “complete” claim for actual typed links across projects.

**Release order.** Bob owns parsing, exact archives, label vocabulary and guarded export. Extend the targeted contract additively with a capability signal. The bridge currently accepts only requests schema 3. Do not silently change it or infer “no links” from an older response. Rust owns shared link validation, storage, projection, receipt policy, qualifiers and replay. Ship the core and PyO3 tests, ratchet SASE's `sase-core-revision.txt`, then ship the host readers and adapters before enabling the sase-bob writer. Old readers validate relation slugs on replay (`bead/events/wire.rs:535–552`). Require fleet reader compatibility before first write, and roll back by stopping writes while keeping readers. A Python registry entry alone cannot protect an old reader.

Keep these rows read-only in the link panel. Core `artifact_link/index/compile.rs` currently treats every origin except `projected` as writable. Update that predicate narrowly, test `-` and CLI removal, and leave manual links editable. Render from precomputed rows, with public project names from the display snapshot. Do not perform lookups inside render callbacks.

**Decision constraints.** SASE `decisions:rust-core-required`, `decisions:machine-link-writes-off-primary`, `decisions:live-bead-not-snapshot` and `decisions:project-labels-never-keys` govern these boundaries. Bob's `decisions:task-block-anatomy`, `decisions:task-owned-sase-blocks`, `decisions:machine-owns-agent-request`, `decisions:task-deps-are-depends-on-links` and `decisions:relation-label-hide-is-suggestions-only` explain the extraction and ownership choices. Bob remains the authority for renames and reversal. Historical SASE captures keep their original wording.

### Acceptance tests worth gating on

| Fixture | Pass condition |
| --- | --- |
| A synthetic version of the brief, plus repeated aliases in notes | One directed cross-project mention, no snapshot for the bound target, readable without Bob, zero peer mutations and no parked event. |
| Same-note, encoded Markdown, task embed, struck link, unaliased task, stale generated row, exact archive and same-basename live decoy | Resolve only the intended task. No alias-as-label error, accidental note copy or reverse invention. |
| Custom and hidden labels, no inverse, historical missing definition, simultaneous labelled link and prerequisite, opposite authored links | Correct endpoints and descriptions before and after cache deletion and replay. Zero dependency, readiness or redo changes. |
| Untagged closed task with requirements and nested code, duplicated in three places, plus a root image | One accessible Markdown file and one image. Stable names and digest on retry. Same-length target edit changes preview digest. |
| Another owner machine, moved task, generation in flight, ambiguous owner, removed bead, timeout | Verify the correct generation or report a specific gap. No mistaken “unbound” export. |
| Private ancestor, indirect Gmail target, secret in definition, unsafe alias, injected attachment token, private beads with public plans | Zero forbidden values in published bytes, filenames, graph, logs, errors, prompts or gate text. No secondary file reads. |
| Kill after each upload, after store creation and before bind. Retry dispatch, claim and redo. Test a manual reverse edge and purged file. | Same generation and verified bytes, manual reason untouched, mismatch held, no claim of partial work. |
| A ↔ B, later binding, no network, 80-column and narrow terminal, cold index | Finite work, preserved old snapshot, clear state, keyboard navigation, no UI-thread I/O. |

## Recommended solution

Implement a **one-hop, generation-specific record of linked tasks**. Bob identifies the relation and explains it. SASE persists a directed, non-scheduling link for each verified bead, including the cross-project example. The bridge attaches one sanitized Markdown file for each authorized unbound task through the existing verified importer. Make the capture visible before launch and reproducible after a crash. For the release test, open a newly drafted bead without access to Bob, follow the example to its real bead, open the other task's saved requirements, and see why each belongs there.
