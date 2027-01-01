# Standing task log

*Design research for sase-2ax · cdx · 1 January 2027*

**Build it around the question “Did the fix hold?”** Two real runs of *bob-cli’s daily release keeps landing* illustrate why. Both Bob tasks closed as done. Both agents returned done. The check after the first run still failed. The check after the second passed. Looking only at the two bead returns, Bryan or a future agent would miss the reason for the second run.

The standing task should be the place to see that story. Give its existing run history a way to reach every older entry, the agents who worked on each one, and the evidence behind each verdict. Keep the usual path to an answer short enough to use between other tasks.

## The first screen

This is proposed terminal output using the two real results. Times here are when the beads were created. The check verdicts come from the scheduler on this machine. The date heading assumes the Jan 1 research date.

```text
$ sase standing log bob-cli-1bi

⟳  bob-cli’s daily release keeps landing                         bob-cli-1bi
   Last scheduled check clear · athena                         2 linked tasks

Yesterday · Dec 31 EST
   13:43  ✓ fixed     bob-cli-1bs    Bob returned done
                      1 agent · 3 turns · included a gate
   07:43  ◐ missed    bob-cli-1bj    Bob returned done
                      1 agent · 3 turns · included a monitor

   Inspect a run   sase standing log bob-cli-1bj
```

The title describes the condition the task checks. Below it, show the **current** reason to care, with the source and check age when available. The first word on a settled row answers whether that attempt worked. A second line answers who worked on it. In this example each agent has the same name as its run ID, so repeating it buys little. On other jobs, put the actual names there. Show a short measured change such as `888 → 892 lines` in preference to a generic failure message.

Two other situations need different first lines. These examples illustrate proposed states.

- **A quiet task.** “1 item set aside until Jan 8 · 2 misses” with the affected item and a way to inspect those misses. Show an item-level hold even if work on other items can continue. Show an expiry only when the scheduler can supply it.
- **An incomplete picture.** “Last scheduled check unavailable here · 2 linked tasks.” On a machine without the reviewed verdicts the rows say “Bob returned done · check unknown here.” They must lose both the green tick and the claim of success.

Use existing SASE marks and colors, aligned short labels, generous space between dates and a single unboxed list. Give amber to a miss or wait, red to an actual check failure, and a quiet neutral style to a cancellation or an unknown. Keep the words in monochrome. At 80 columns drop repeated project labels and wrap names onto the second line before truncating the ID, verdict or change. A selected row gets the accent. An older failure should be easy to find without making every historic failure look like a current alarm.

## What I verified

I read the linked E2E guide through `dev-5u` and its registered `research:202701/standing_tasks_guide.md`, then checked the implementation and measured the two run paths. The predecessor is `sase-26h` and its approved `plan:202612/standing_tasks.md`. I used read-only queries and a small in-memory example. No launch, check, pause, vault change or page publication was needed.

| Standing task | Linked beads | Matching local turn records | Distinct agents by session or single name | What the log must preserve |
| --- | ---: | ---: | ---: | --- |
| `sase-29k` · file size | 9 | 8 | 8 | One, `sase-29r`, explicitly reported that nobody started |
| `sase-29l` · docs | 0 | 0 | 0 | A genuine empty history |
| `bob-cli-1b5` · docs | 2 | 4 | 4 | Each miss involved two agents |
| `bob-cli-1bi` · release | 2 | 6 | 2 | One three-turn session each, opposite check results |

**The visibility filter cost 15 of 18 records.** For the 13 IDs returned by audited `sase bead read -N -f json` calls, I queried the local agent index with a batch of exact `launch_bead` candidates per project, cached full history, no recent cap, `ace-run` records, and prompt snippets and steps off. With `include_hidden=True` the matches covered 12 beads and 14 distinct agents. Changing only that flag to false returned three records for SASE and zero for bob-cli. Both queries reported complete local index history. All twelve turn records for the native runs lacked an assignment in `bead_id`. Counting assignees or visible agents would lose exactly the work the feature needs to explain.

The sample covers one host’s retained records. It cannot establish fleet coverage. I matched project and full launch ID and counted `agent_session` when present, otherwise `name`. I also checked the individual returns and matched `read_verdicts` by the review bead’s exact close time. `bob-cli-1bj` was **missed** and `bob-cli-1bs` was **fixed**. On the native path `sase-29x` had resolution `done`, return `partial` and verdict `missed`. These three fields answer different questions.

### Why this belongs in SASE

| Evidence in the checkouts | Design consequence |
| --- | --- |
| SASE `19a725486e` · `src/sase/bead/{standing,cli_detail_resolution,cli_detail_json,run_presentation}.py` and `src/sase/ace/tui/widgets/artifacts/{beads_standing,beads_list}.py` | The CLI already has `runs_total` and a 20-row preview. The TUI groups by project and target, keeps an older active row visible, then renders the older count as a **disabled** option. Make that count usable. |
| sase-core `b0090cb2` · `crates/sase_core/src/bead/{standing,mutation/standing,read_model/queries,read_model/store}.rs` | `bead_runs` already counts and orders reverse `works_on` links. Its database index `issues_runs` covers the target, creation date and ID. The API only takes a limit. A finished run releases its dependency and retains the link. |
| sase-bob `84c89e1` · `src/bob_sase/{standing_review,add,for_bead,bead_task}.py`, `tests/test_standing_review.py` | Review can find an existing Bob task or create one, even a draft without an agent tag. The resulting Bob bead works on the standing task with `close=never`. A manually attached task can use that same relationship. The review hook can initially return just a locator and a created flag. |
| bob-cli `0d121336d` · `src/native/agents/requests/logged.rs` and `docs/task-anatomy.md` | Bob’s Agent Log groups previous attempts **on one Bob task**. It checks the note’s backlink and logging stamp, preserves unsettled cases and excludes the live attempt. Many standing runs have no Bob task at all. |

The Bob task is itself the reviewed run bead. Counting a second synthetic run would inflate the totals. A history written into an Obsidian note would miss ordinary runs, conflate redoing one task with keeping a promise over months, and require another writer. An optional **Open in Bob** should resolve the current note through the plugin’s checked `task_of_bead` path on demand. A moved or private task can lose that affordance without losing its SASE row. No change to bob-cli’s task grammar or sync rules is needed.

### What to take from other automations

- [OpenAI’s Scheduled view](https://learn.chatgpt.com/docs/automations?surface=app) brings findings to an inbox. Borrow the focus on attention. SASE’s existing gates and notifications can carry that signal.
- [Claude Code scheduled tasks](https://code.claude.com/docs/en/routines) open a history item as a full session. Borrow the short path from task to work. SASE needs a run between them because one run can have zero, one or several agents.
- [GitHub Actions logs](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs) expand failed steps and let readers link to precise evidence. Start a missed run’s detail at the remaining finding. Leave long output behind a link.

SASE’s advantage is the check after the work. A reader can see a successful return and a failed verification together, then follow the specific agents and changes involved. A feed of conversations alone cannot supply that explanation.

## How to read a year of work

Use **one row per linked bead**. Make priority and chronology separate.

1. **Now.** Keep the statement, pause or closure reason, last scheduled check and age, and any active work or pending decision at the top. Pin a reference to the active ID even if twenty newer requests pushed it off the page. Show a count and a jump to pending requests. A closed or paused standing task can still have work finishing. These pointers add nothing to the totals.
2. **Recent.** On the first page give the latest three entries their evidence and up to two agent names with a precise overflow count when known. Split rows by local dates, using Today, Yesterday, then calendar dates with the year across a year boundary. Keep the rest of the page to one line each. Even a quarterly job gets useful detail for its last three attempts.
3. **Older.** Show a selectable “Next 20 · 63 older” and keep the current selection stable as more arrive. A filter must operate over history before limiting. Preserve the existing rule that a match on an old run reveals its parent, and a match on the parent permits unfolding closed history. Avoid a success percentage derived from a partial page.
4. **One run.** Show the original finding and remaining items, the check verdict and source, the bead resolution and return, then the agent list, commits, verification and supporting links. Expand a session to see its turns, including the monitor, gate or recorded retry that explains a delay. If a time is unavailable, omit that interval. Creation to closure can include queue, review and verification time. Calling it agent runtime would be misleading.

In **Artifacts → Beads** retain `l` to unfold and `h` to fold. Show the three-entry preview in the standing task’s detail. Selecting a run shows its detail immediately. Let Enter on the older-history control reveal more without moving focus to an unrelated bead. The control needs its own row identity and must never be markable, pausable, closable or launchable. Preserve Enter’s existing meaning on real beads. Use the existing `$` link rail and `$0` panel for agents and evidence, with a read-only, explicitly sourced group for roster links. Follow into the live agent or Archive, then `Ctrl+O` back to the exact row, filter, fold and page. Extend the trail’s saved state for the latter two. Keep `z` and the existing action restrictions unchanged.

On a **run bead** show “For ⟳ …” with a way back to its standing task. On a **job** show the same history entry point for a uniquely resolved target. Keep individual scheduled checks in job history. A scheduled check that finds nothing should update the single last-check line. Give it no rows in the task log.

### An agent should need one small query

Proposed syntax, with the run ID also accepted as a direct way into detail.

```text
sase standing log bob-cli-1bi -n 5 -f json -r "Compare recent release attempts"
sase standing log bob-cli-1bj -f json -r "Inspect the missed release"
sase standing log docs -P bob-cli
```

Resolve IDs in the bead store first. This keeps old histories available when jobs move or disappear. Only job-name lookup needs configured jobs. Ambiguity lists choices. Validate that a run’s target really is standing. Support `-c/--cursor`, `-f/--format`, `-n/--limit` (default 20, bounded), `-P/--project` and `-r/--reason`. Return a copyable next command in text. Preserve `sase standing` and `sase bead read` output compatibility. For discovery add the log hint to human previews and CLI help.

A proposed **row excerpt** for the first reviewed attempt follows. The ID and clock values are real, the field names are proposed.

```json
{
  "bead": "bead:bob-cli-1bj",
  "task_type": "bob",
  "created_at": "2026-12-31T12:43:01Z",
  "closed_at": "2026-12-31T15:11:04Z",
  "status": "closed",
  "resolution": "done",
  "return_outcome": "done",
  "verification": {"verdict": "missed", "source": "local_review", "machine": "athena"},
  "agents": [{"name": "bob-cli-1bj", "turn_count": 3}],
  "agent_coverage": "local_index"
}
```

Return a versioned envelope with the project, standing ID, observation time, timezone, current facts, pointers, total linked beads, ordered rows, next cursor and source warnings. Never count a pinned pointer twice. Supply canonical refs when resolvable. Keep the default small by counting omitted names and making each full roster pageable in detail. Use explicit nulls and reason codes for unknown, pending and inapplicable. A busy index returns usable beads plus a warning. Return nonzero on failed bead reads, invalid cursors or ambiguous targets. An empty history succeeds.

For an agent, require a reason and reuse the audited bead-read machinery for the standing summary and any explicitly opened run. Treat the list like the existing parent preview. Do not acknowledge unseen bead changes or mark linked agents and artifacts as read merely by listing them. Use the existing audited reads to open full content. Escape terminal markup and control characters, keep prose inert, and exclude prompts, recipes, local paths and vault contents from the summary. See `src/sase/bead/{bead_reads,changes/reads}.py`. Add the read-only handler before the human-only branch of `main/standing_handler.py`.

## What counts as associated

| Situation | Treatment |
| --- | --- |
| A bead’s immutable `works_on.bead_id` names this standing task in this project | Include it, regardless of task type, status or remaining dependency. Group by full ID. Preserve prior closes under that row. |
| A ready native request | Show “requested” and the requester separately. Approval can promote that same ID. A check can finish it as `already_true`. A review handoff can cancel it and lead to a separate Bob bead. Never count the requester as a worker by default. |
| A review prepared before a bead exists | If the local scheduler knows, show “Review requested · awaiting task” in Now. No invented run. Only join on explicit identity. A time window, matching title or text in a cancel reason is insufficient. |
| A launch for that run | Include each distinct agent, including swarm members without assignment. Nest its linked turns. Distinguish queued from started. A stopped launch that never ran can still have a name. |
| Work delegated to an epic under that run | Expose an expandable delegated branch using real parent/child links, including phase and land agents by their own launch IDs. Deduplicate by project and identity, guard cycles and show counts separately. |
| Other task beads filed during the attempt | Show as “Filed during this run” only with explicit creation provenance tying them to a participating turn. Link out without changing the run total or adopting all their future workers. |
| Other activity | Surface direct contributions, reads, ordinary blockers and related records with their actual relationship. A mention, same job, shared prefix or clan alone never proves participation. Observe-only launches belong to the job comparison view. |

Call the top-line count **linked tasks** or **entries**, since pending and canceled requests are included. Label a request that never started separately from a failed fix. Use machine-readable promotion history or add a typed handoff link where needed. In `src/sase/axe/standing_start.py`, `_in_review` currently records a reason naming a locator. In `sase-core` the promotion in `bead/mutation/standing.rs` updates the existing request. Neither justifies guessing a second start.

## Implementation choices that affect trust

**Page by the existing key.** Add a cursor-aware read alongside `bead_runs` in sase-core. Use the existing `(created_at DESC, id DESC)` order in cached and replay paths. Seek strictly below the last pair, scope the cursor to the project, standing ID, version and filters, and fetch one extra row. Keep all rows in the logical sequence even when Now points at one. A newly inserted head cannot shift an offset. Older records learned during sync can appear on refresh. Describe the list as a live view. Show creation as “requested” where applicable, and expose the times of start and settlement separately where known. A promoted request can stay far down the sequence, so also link the latest known settlement in Now.

**Load agents for the page together.** Use `query_agent_artifact_index_bounded` with an `any` of exact `launch_bead` predicates, full history and dismissed records included. The Rust index already translates this into SQL. Recheck the resolved project and case-sensitive full ID on hydrated rows. Join the IDs returned **after** publication, which can renumber a bead. Do a bounded second lookup by owner and explicit session/turn relationships for continuations without a copied launch field. Keep distinct sessions distinct when a name is reused. Use the existing agent identity and retry machinery. Treat a name without decisive historical identity as ambiguous.

Separate ordinary dismissal from deliberate hiding and access restrictions. Include dismissed work in its owner’s history. Apply viewer and publication rules before emitting names or counts, with a restricted placeholder if allowed. Keep local evidence off published pages. Do not infer live work from a missing done file or an intentional stop from a disappearance. Do not use the scheduler’s directory walk per row. Useful entry points are `src/sase/agent/launch_bead.py`, `src/sase/axe/{standing_launch,standing_agents}.py`, `src/sase/bead/changes/outlook.py`, `tests/test_launch_bead.py` and core `agent_scan/index/{candidates,index_wire,storage}.rs`.

**Keep the check independent.** Prefer the native task’s `verdict` and `missed_items`. For a reviewed bead use `standing_reviewed.verdict_key` at the exact close, scoped by project and standing key. A closed review awaiting a known recheck can say “awaiting verification.” Missing data alone cannot establish that. Canceled or superseded review work is unjudged. In particular, do not feed the scheduler’s `standing_store._history_entry` back to the UI as a status formatter. It classifies a closed entry without a recognized verdict as canceled for policy purposes. Also keep the trigger’s scope clear. An empty trigger may prove a checkpoint advanced without proving content quality.

Read the scheduler’s latest scheduled, non-dry check for Now. Use the existing decision history window, independent of the visible page, for today’s quota and set-asides. Return `aside_since` and expiry from the Rust policy that already tracks them in `axe_chop/standing.rs`. Two misses, interruption rules, partial fixes and resume boundaries make “last miss plus a week” unsafe. Show pause and resume from bead events on demand. Never replay an old outcome against today’s script. See `src/sase/axe/{standing_inventory,standing_detail,standing_reviewed,standing_settle,standing_store}.py`.

**Be precise about “all.”** A complete list of retained linked beads is feasible immediately. The local index can lack other machines’ records and pruned turns. The scheduler retains at most 500 reviewed verdicts per project and standing key and keys them by `id@closed_at`. On an empty lookup say “agent history unavailable.” Reserve “no agent ran” for positive evidence such as the explicit no-launch settlement in `sase-29r`. Add a structured no-launch fact for new work.

For reliable future history across machines, I would ship one more piece before claiming complete coverage. Persist minimal host-owned facts through the existing bead event store. Use a dedicated additive record along the lines of follower contributions, which can arrive after close without creating a new instruction. Cover both scheduler and plugin dispatch through common launch and completion hooks.

- Record the published run ID, existing stable source turn identity and owner, logical agent reference, role if known, and start or terminal fact. Support queues, retries, partial launch and an explicit indication of whether every launch has been accounted for. Count execution only once a start is confirmed.
- Record reviewed verdict, missed items and check time keyed to the specific close event where available. Keep the existing local cache for scheduler behavior. Do not change Bob’s return, re-close anything, or let a stale verdict apply to a reopen.
- Use idempotent facts keyed by source identity and event kind, a retryable host publication path, and reconciliation after crashes. Mark holes partial until resolved. Preserve evidence of an older close when a bead reopens. Store only facts safe for that project’s audience. No transcripts or private locators.
- Exercise old-reader compatibility before enabling writes. Keep shared reduction, identity, pagination and wire tests in sase-core, expose them via PyO3 and ratchet `sase-core-revision.txt` before adopting the binding. Keep Python responsible for host reads, plugin dispatch and presentation. Defer broad backfill. Recover only records with unambiguous provenance.

This second step costs writes, compatibility work and privacy review. The local read path has immediate value even if that work is deferred. A new global database or per-tick Markdown journal would add another source of truth without fixing missing launch identities.

### Two page failures to cover

`dev-5v` already covers stale publication. `src/sase/bead_pages/publication.py` skips a commit with no `SASE_BEAD` tag. I found an additional problem in the bulk rendering path. Both `bead_pages/refresh.py` and `seeding.py` build `IssueDetailIndex`. Its `resolve` omits `run_history`, so `IssueDetail.runs` falls back to dependencies. In memory, I supplied one standing task and a closed, fixed run with intact `works_on` and no hold. `bead_runs(task.id, issues)` returned one and `render_runs(IssueDetailIndex.from_issues(issues).resolve(task))` returned an empty list. Refresh alone cannot repair that example.

Have bulk rendering build a reverse index once from the full snapshot and share the same ordering, totals and preview rules. Refresh the run and target after relevant committed changes. `bead_pages/associations/_artifacts.py` currently derives a bead from the name, so publishing also needs the real launch relation. Render only shared, audience-safe facts with absolute dates. Test single-page publication, seeding and full refresh against identical settled data before advertising a shareable history.

These choices follow `decisions:run-links-to-its-bead`, `decisions:rust-core-required`, `decisions:agents-sync-publish-only`, `decisions:live-bead-not-snapshot`, `decisions:stop-needs-a-request` and `decisions:project-labels-never-keys`. Bob’s relevant constraints are `decisions:agent-log-keeps-earlier-runs` and `decisions:task-text-stays-live-on-its-bead`. I would keep the existing task and dispatch contracts intact.

## What would convince me it works

| Trial | Pass condition |
| --- | --- |
| Hand someone the two release results | They can explain why the second was needed, open the first agent and return to the same row without reading a transcript. Repeat on a host with no verdict file. There they should say “unknown.” |
| Ask an agent for everyone on the last two docs misses | It retrieves four distinct agents in two groups, including dismissed ones, from structured results. In the release history, two three-turn sessions count as two agents. |
| Seed 0, 1, 20, 21 and 10,000 entries | Reach the oldest result without duplication, including tied timestamps, a newer insertion during paging, an older active run, filters, a late approval and a midnight or DST boundary. Compare cached and replay results. |
| Simulate lost data and edge cases | Offline host, index lock, pruned records, no launch, queued agent, review draft, close/reopen, identical names, duplicate publish, stopped worker and private evidence each show their own defensible result. No read can start work. |
| Exercise the TUI at narrow and wide widths | Verify monochrome labels, long names, keyboard-only navigation and return from Archive. Move quickly across tasks during slow reads. No stale result changes the selection. No history scan, subprocess or disk read runs in a render method or the message pump. |

Use the existing off-thread, selection-checked delivery path in `widgets/artifacts/beads_delivery.py`. Measure first-page latency and number of rows decoded against history size. The initial query should load the visible page and its matches, without iterating every agent directory or fetching Bob notes. Extend `tests/ace/tui/test_standing_tasks.py` and the native and reviewed settlement fixtures. These are proposed acceptance tests. My verification was limited to the reads and in-memory reproduction described above.

## Adjustments to the brief

- “All” covers attributable work, with a stated history boundary. Keep indirect work discoverable under the run and separate from direct participation. Never fill gaps with name guesses.
- Give a stalled task and its reason priority over a strict timeline. Use both recency and a count limit so fast and infrequent jobs remain readable.
- Keep controls, scheduling changes, new notifications, success scores, a new top-level tab and automatic vault writing out of this feature. A new launch or a change to verdict policy needs a separate decision.

## Recommended solution

**Ship a standing task log in the existing Beads pane and as `sase standing log`, backed by one shared read model.** Start with the indexed join, separate return and verification fields, navigable older history and an honest local coverage label. Add durable participation and reviewed-verdict facts for new work, then publish a stable preview once both page paths agree. Use the two release runs as the final test. From a task that looks healthy today, Bryan and an agent should both be able to find yesterday’s failed attempt, see who tried, and explain what proved the next attempt worked.
