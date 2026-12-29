# Whose memory did the agent read?

**Design research for sase-27k · cdx · 29 December 2026**

**Build it.** Extend `sase memory read` so an agent can ask for the instructions of
the exact checkout it just opened. Keep the open and the read as two observable
actions. Show the source project next to foreign reads everywhere an operator
makes a decision.

The release test is simple. An agent working in `sase` opens
`bob-cli`. Both projects have `roster:decisions` and `cli_rules.md`. Bryan should
see which version of each the agent asked for, why, and which checkout supplied
it. Opening the repo alone should never give the appearance that the agent read
either roster.

The proposed first read is `sase memory read -o OPEN_ID -i -r "Review project guidance"`.
That same `-o` selects the checkout for subsequent notes. Today's `-p` flag
already audits reference reads against a registered workspace. It cannot
identify the exact open or request its core instructions.

## What happens today

I followed the deployed skills from a SASE workspace. Three real opens exposed
three different needs.

| Open | What I got | What the agent still needs |
| --- | --- | --- |
| `research` | Path only | No instruction read. Sidecar documents have their own audited artifact reader. |
| `sase-core` | A request to read a hand-written `AGENTS.md` | Preserve its build and binding rules, including the prohibition on bare Cargo runs. |
| `bob-cli` | A request to read generated `AGENTS.md` plus a suggested `sase memory read -p bob-cli …` | Project guidance, then selected notes and webs from the checkout just opened. |

I used the suggested `-p` form for `roster:decisions cli_rules.md`. The enabled
project resolver returned a root **different from the open path**. The Rust
audit query for my run found that batch in the Bob log and zero copies in the
SASE log. It was one `web` event with empty `resolved_path` and `scope_origin`
and with blob evidence. This demonstrates a root mismatch and a visibility gap.
I did not establish that those two checkouts had different note contents.

### How often it matters

I joined pre-existing local audit metadata for host `sase` from
2026-12-22 06:00 UTC through 2026-12-28 00:00 UTC, end exclusive. This starts
after the new hint landed in `8a9be0ea51`. I excluded this task, interactive
events and rows without an artifacts directory. No transcript analysis was
needed.

| Observation | Count | Design consequence |
| --- | ---: | --- |
| Repo-open rows | 1,898 | 778 were inherited commit responsibilities. Counting these as agent opens would distort compliance. |
| Remaining opens | 1,120 across 540 run directories | 675 linked, 117 external, 328 sidecar. Opening a sidecar often needs no project instructions. |
| Linked and external opens beyond the first per run and path | 7 of 792 | A persistent cache across sessions would optimize a rare case and could hide changed rules. |
| Memory events for those 540 directories | 1,454 in host log, 105 elsewhere | 46 directories had foreign rows. Six had only foreign rows. A host-only view can look empty. |
| Foreign rows with an earlier open matching the exact project name in the same run | 99 of 105 | Existing references are already audited. The current schema cannot establish an exact checkout join. |
| Runs requesting the same target name locally and elsewhere | 29 | All 29 shared `roster:decisions`. Three also shared `cli_rules.md`. Grouping by selector alone loses meaning. |

Method for replication. Select the host's `repo_opens.jsonl`, exclude the
`Inherited opened-repository responsibility` reason prefix used by
`llm_provider/commit_finalizer_inheritance.py`, and group by
`(artifacts_dir, path)`. For the same time window, intersect artifacts directories
with `*/memory_reads.jsonl`. Compare **requested** `resolved_targets` across log
owners. Of the 105 foreign rows, 104 were in the Bob project and one in
`sase-bob`. Of the 540 runs, 494 needed no additional log, 45 needed one and
one needed two. Only seven foreign rows had a nonempty resolved path. For 70
others even the recorded cwd was outside all their opened paths. A cwd join
cannot recover provenance.

These are counts from one machine and a workload concentrated in one other
project. An artifacts directory can contain multiple provider invocations.
An absence of audit events says nothing conclusive about native loads, shell
reads, or which notes were relevant. Use these figures to assess discoverability. They cannot quantify agent mistakes.

### Where duplication actually occurs

I compared the two committed instruction projections, `sase` at `095228b070`
and `bob-cli` at `cd15f6ffa0`. Bob's file is 14,612 bytes. Two contiguous
spans match byte for byte across the files. The SASE Memory subsection accounts
for 1,442 bytes. The shared repository policy through the final declaration
accounts for another 1,984. Together that is **3,426 bytes, or 23.4%** of Bob's
file. Its entire generated `sase` section is 5,193 bytes and also contains a
different repository inventory. Dropping everything named `sase.md` loses
project-specific rules.

This is an opportunity estimate from committed projections. Runtime wrapping,
numbering and overrides differ. Billed token savings remain unmeasured.
Never use a text diff to decide which rules to drop.

## Why another project flag would miss the problem

Python paths below are relative to `src/sase/` unless otherwise indicated.

- **Discovery.** `src/sase/main/repo_handler_open.py`, especially
  `_maybe_print_agents_hint` and `_verified_memory_project`, preserves path-only
  stdout, skips the caller's own checkout and checks for `AGENTS.md` before it
  checks for canonical memory. It verifies matching origins for `-p`. Origins
  establish repository identity, while revisions and dirty files can differ.
  `record_repo_open` currently warns on audit failure and returns no event ID.
- **Resolution.** `memory/cli_common.py` and
  `macro/_glossary_catalog_projects.py` select an enabled project's registered
  workspace. `memory/selector.py` prefers it over a supplied project root,
  otherwise uses the supplied root or cwd. Notes fall back to home, webs merge
  per strand, and `home_root=None` actually selects the user's home.
  `memory/_read_log_paths.py` rejects core notes and web descriptors because
  it assumes they were delivered at launch. That assumption stops at the
  launch project's boundary.
- **Accounting.** `memory/cli_read.py` requires an agent and reason, resolves
  the batch, logs once and then emits. `memory/_read_log_events.py` appends
  under a lock to the selected project's log. `memory/cli_log.py` starts from
  cwd. `ace/tui/memory_reads.py` asks one workspace-derived log about an agent
  or session. In contrast, `instructions/_readout_build.py` scans project logs.
  Two correct queries can tell Bryan different stories.
- **Delivery.** A root bundle is frozen per invocation. Native discovery
  differs across tools. [OpenAI documents a startup instruction chain](https://learn.chatgpt.com/docs/agent-configuration/agents-md).
  [Claude Code documents conditional subdirectory discovery](https://code.claude.com/docs/en/memory#how-claudemd-files-load).
  Neither can stand in for an attributable, provider-independent read at
  checkout time.

The governing SASE records are `decisions:instructions-per-invocation`,
`decisions:readable-agents-md`, `decisions:helpers-return-roots-declare`,
`decisions:memory-webs`, `decisions:webs-render-in-their-own-section`,
`decisions:rosters-load-on-demand`, `decisions:memory-links-are-authored`,
`decisions:corpus-before-mechanism`, `decisions:project-labels-never-keys`
and `decisions:rust-core-required`.

## Proposed interaction

Keep the successful stdout of `sase repo open` exactly one path. Keep human hints available. For an
attributed agent, replace the raw file instruction on stderr with **one
runnable next step**. The IDs and shortened text below are illustrative.

```text
$ sase repo open bob-cli -r "Review command naming for capture"
…/bob-cli

bob-cli · Project instructions available
Before inspecting files, run
  sase memory read -o 9bc814f3027a -i -r "Apply bob-cli guidance for this checkout"
```

```text
bob-cli   /   Project instructions                      from sase
Applies inside this checkout · open 9bc814f3027a

Core
  Gotchas                                        [body follows]
  Related repositories                           [target entries]

Read when relevant
  cli_rules.md             Adding commands or options
  docs.md                  Editing docs or user-visible help

Decisions
  Read the roster before research, planning or governed changes.
  sase memory read -o 9bc814f3027a roster:decisions -r "<why>"

Shared SASE instructions already in this invocation · 2 sections
```

The real output preserves authored triggers and bodies. The example abbreviates
them to show hierarchy. The visible project comes first, the host appears once,
and the open ID functions as a copyable argument. Use quiet secondary text,
the existing project color and one accent for the next command. Markdown
stays legible without color. Rich output should wrap the command on its own
line and keep names intact. JSON carries structured fields, including the
source, host, open ID, overview units, omissions and event ID.

### Contract

1. Add `-o/--open OPEN_ID` as a mutually exclusive alternative to `-p/--project`
   and `-i/--instructions` as the explicit request for the opened root's
   overview. Require `-o` with `-i` in the first release. Leave empty ordinary
   reads invalid. Require the existing `-r/--reason` and agent identity.
   Generate the hint from validated data and shell-quote arguments. Do not
   interpolate free-form repo content or echo the open's private reason into it.
2. Allow ordinary selectors with `-o`, retaining batch resolution, link depth,
   alias handling and the on-demand bare-web guard. Permit `-i` plus selectors
   for an agent that already knows what is needed. Resolve all before logging.
   Print each requested body once. A header or reference description never
   satisfies a body request. Reject meaningless combinations such as
   `-i -a` with no selectors.
3. Keep existing `-p` for explicit registered-project lookups. For work inside
   an opened checkout, teach `-o` throughout the skills. Preserve a distinct
   `registered` source mode on `-p` events. If a matching open exists at a
   different root, give a concise warning with its exact alternative. Never
   silently retarget a command. Keep `show` as an unaudited human preview and
   `instructions show` as launch evidence.
4. Keep `-o` reads project-only, including inline links and roster resolution.
   Use an explicit scope policy throughout discovery. The Memory panel’s
   `record_memory_panel_strand_read` already passes the same root for both
   layers. Test this against every selector type before reusing it.
   Missing foreign notes fail clearly even when home has a file of that name.
   For deliberate home reads, use the existing local reader in a home context.
   Preserve project-over-home behavior on legacy reads and record the real
   origin per item. Thread scope into generated child,
   roster, linked-reference and error suggestions. A bare command quoted inside
   authored prose remains literal. State once that its selectors require the
   displayed `-o` prefix for this checkout.

**Why two steps?** Today the second step is usually opening `AGENTS.md`.
Replace that step with an audited read. Automatically printing instructions
to stderr would bury large bodies among diagnostics and give scripts,
redirects and materialization-only jobs misleading credit. Injecting every
linked project's instructions at launch would spend context before a target
was chosen. A separate `sase project context` family would duplicate selectors,
rendering and log policy. If measured misses remain high, experiment with an
explicit combined open-and-read mode using the same backend.

### When an agent should read

| Situation | Expected behavior |
| --- | --- |
| Launch checkout | Keep its existing bundle or native path. No new read for reopening it. |
| First substantive inspection, research, planning or edit in a foreign checkout | Read `-i` immediately after opening, before other files. Follow the target's declared triggers as the task develops. Batch the known references for that one checkout. |
| Known reference or roster needed first | Combine `-i` and the selectors. Fail with the exact combined command when a managed overview is required and the agent requests only selectors without a prior overview for that open. A reference read cannot substitute for the overview. |
| Metadata lookup, materializing a checkout for later, repo mention or inherited finalizer marker | No automatic body and no synthetic read. A successor doing substantive work gets a fresh prompt to open and read. |
| Sidecar document | Keep `sase artifact read`. A sidecar with its own guidance can have an overview when doing repository work. Never walk its documents looking for memory. |
| Different workspace, including another clone of the same repo | Use the exact observed checkout. Preserve read-only labeling and ownership. Never grant commit scope by reading memory. |
| New helper, new invocation, resumed work with uncertain context, or changed guidance | Read again when needed. A parent or predecessor event cannot prove what this consumer has. |

Apply this in `macros/skills/sase_repo.md` and `sase_memory_read.md`,
the packaged `main/init_memory/templates/memory-sase.template.md` repository
rule, and `llm_provider/templates/claude_helper_instructions.md`. Update CLI
help, examples, generated CLI reference, workspaces and memory docs, and
`sase_plan` examples that discuss target rosters. Keep the startup addition
to one sentence. Route any generated memory changes through the plan's memory
decisions and generator. Deploy skills from the landed source.

## What the overview contains

**Managed memory.** Build a target-only projection from the opened worktree.
Reuse `collect_memory_root_units` in `amd/memory_units.py` and the web preparation
in `instructions/compile.py`. Include ordered project core, top-level reference
descriptions, authored web descriptors and the correct roster format. Preserve
`roster_read_when`. A generated pointer to 183 decisions in the Bob checkout
must stay a pointer. Keep the target's linked inventory and custom project
rules. Never import the host home layer a second time or install another
provider, helper, workspace or completion contract. Foreign instructions are
scoped to repository work. The host still owns the agent lifecycle.

**Hand-written instructions.** A plain `AGENTS.md` such as `sase-core`'s is
valuable in its own right. Return its content intact as a labeled repository
document with its own digest. Keep this distinct from a managed overview.
For mixed documents preserve hand-written additions. Recognize managed
documents with `amd/_agents_doc.py` plus validated memory inputs and projection
coverage. Structural anchors alone cannot prove that dropping text is safe.
If coverage is uncertain, display the intact root document with a warning.
If it is provably stale, show current validated units and identify any
unreconciled document as a separate, labeled fallback. Never silently mix
conflicting instructions.

**Missing or malformed inputs.** A valid canonical memory tree can supply the
overview even without the projection. A stray top-level `memory/` alone is
insufficient. If neither exists, stay quiet and record the discovery result
on the open. Distinguish absent, unreadable, invalid and too large. Fail with
a repair action when there is no safe complete view. Keep nested native
instruction handling intact. Report the boundary as the repository root,
without claiming coverage of nested instructions.

### How to remove duplication safely

- Assemble once from structured units. Never concatenate a full bundle, its
  generated `AGENTS.md` and its provider copy. Split the generated contract
  into lifecycle, shared policy and target data **before** comparing sections.
  `sections_package.py` currently groups repository inventory and policy.
  Give those parts separate identities in the projection. Do not depend on
  the `generated_contract` boolean alone, which depends on injected short notes.
- For shared, known generated units only, compare the logical section ID and
  digest of the same rendered form against included, equivalent sections of
  this invocation. Verify the active bundle and delivery mode. Check actual
  section bytes after compaction. A source file hash or shared slug is
  insufficient. Preserve any unknown or changed target text. Keep the
  applicability of target triggers visible even when the wording is identical.
- Maintain suppression within a mixed batch using the selector resolver.
  On reopen, a matching prior overview in the same proven consumer and
  checkout with unchanged content can replace the reminder with a small
  “Already read · run again if needed” hint. An explicit read always returns
  the body and gets its own event. Offer `-F/--full` for an unsuppressed
  project view. Never infer reuse solely from an agent name, artifacts
  directory, open ID, Git HEAD, or inherited environment. Without reliable
  consumer identity, err toward redisplay. Log omitted sections and why.
- Do not introduce a session-spanning cache, fuzzy prose matcher or semantic
  retrieval service. Start by saving the recurring shared bytes on the first
  foreign read. Measure actual emitted bytes and repeat rates.

## One read, two ways to find it

### Bind to the open

Return the existing open event ID from the configured and external branches
of `main/repo_handler_open.py`, through `main/repo_handler.py`. Extend the
open record with a typed origin (direct, inherited or legacy), observed state,
actual repo identity after redirects, normalized checkout identity, instruction
discovery state and the actor's run binding. Index direct IDs in the run so
`-p` and `-w` opens that change the open-log owner still resolve. Do not rely
on the most recent open, name or cwd. The existing marker maps used for
commit ownership are deliberately lossy. Keep those responsibilities separate.

Look up a full ID in the run's trusted records, validate actor and workspace
binding, revalidate the checkout identity, root and containment, and take
the worktree bytes at read time. Reject ambiguous, stale, foreign-run or
inherited IDs, symlink escapes (including a symlinked memory root), layout
collisions and swapped checkouts. Allow legitimate changes to the same tree
and record the new digests. Neither origin equality nor a guessed basename
authorizes a different root. In particular a provider ref redirected to a
linked checkout must resolve there. Treat the ID as a locator, never a secret
or authorization token.

Keep an ordinary open usable if open logging fails, but emit no unusable ID.
Tell an agent to retry the open before proceeding. A failed read or log append
emits no memory body. Bind host identity from the launch record, using the
precedence in `finalizers/project_identity.py` as a starting point. The current
project chip and cwd are display or navigation state.

Treat untrusted repo text as scoped data. Parse without executing foreign
templates, plugins, macros, links or shell snippets. Validate input paths before
discovery, bound file size and recursion, escape terminal controls, and
avoid crossing into home through links. Custom text cannot override host tool
policy. [OWASP identifies repository documentation as an indirect input channel](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html#indirect-prompt-injection).

### Keep the existing log owner

**Retain one authoritative event in the selected project's log** for a
verified registered project. This preserves the target's Memory panel,
existing selectors and existing audit files. For an unregistered or
unverified source, use the actor host's log with an explicit repo identity,
never a new project guessed from a path. A same-name repo must not inflate
the host's file counts. Keep legacy `project` meaningful as the log owner.
Expose distinct actor and source fields so clients need never infer them.

For fast agent views, persist a small, rebuildable set of additional **log
keys** per run. Register the key before the first cross-project append
under that owner, using an atomic union under lock. Cover `-p` and cwd-based
agent reads too, even when there is no associated open. Leave human previews
out of the agent index. It contains no read
bodies, reasons or counts. A crash before append leaves an empty lookup,
which cannot fabricate a read. Fail the new read if its required locator
cannot be written. Restrict keys to validated project log locations.
Derive this index for older runs in an off-path maintenance pass or on
explicit history lookup, using exact artifacts-directory matches. Surface
incomplete coverage if the index or a source is unavailable. This adds one
small index and avoids both mirrored log entries and a scan of every project's
log on each selection.

Query host plus indexed owners in a worker. In Rust apply directory-first
member matching, merge by descending time with a stable tie break, collapse
only duplicate event identities, then cap globally. Do not match a foreign
historical row by agent name alone. Key caches by the locator set and every
source's file identity. Keep one event per request and count distinct
requested subjects by `(source identity, origin, canonical target)`.
Separate included context, displayed descriptions and suppressed units.
Two reads of the same version for different reasons remain two events.

### Data and versioning

Extend the event schema to v4 and add an `instructions` kind. A combined
request has one event with an overview component and requested selectors.
Retain the existing note, web and strand fields for ordinary reads.

| Fact | Required evidence |
| --- | --- |
| Who and why | Event ID, UTC time, actor project key, existing agent and artifacts identity, invocation or consumer ID when available, reason |
| Where | Log owner, source project key if verified, display snapshot, canonical repo identity and kind, open ID and owning project, actual root, observed state, selection mode |
| What | Requested selectors and depth, canonical resolved and included targets, origin per item, overview mode, ordered units and disposition, suppression basis |
| Which version | Per-item source digests with hash basis, Git commit if available, digest and byte count of rendered content, renderer version, completeness |

Hash the same buffered content being served. Keep source bytes separate
from rendered content. Today's `memory/cli_read.py` hashes whole flat notes,
strand bodies and sometimes the descriptor for a roster. The descriptor
alone cannot identify every displayed roster entry. Keep existing OIDs for
history and add a digest over the actual roster or overview. Do not put
memory bodies in the audit log. Use an available verified blob or protected
snapshot for exact playback. Otherwise provide recorded metadata and a
clearly labeled current view. `memory/memory_read_report.py` currently
re-resolves via the project and can retry cwd. Disable that fallback for
bound reads. A reused workspace could now contain an entirely different tree.

Prepare and validate the full response, append one event before output,
then write stdout. The durable claim is **SASE recorded the response before
attempting delivery**. A broken pipe or a model's later choices are outside
that claim. A previous log row alone cannot justify withholding an explicit
retry. Keep failed attempts separate from successful read counts.

Ship readers first. Python's `_read_log_events.py`, `_read_log_query_facade.py`
and Rust's `crates/sase_core/src/audit_query.rs` all restrict versions or kinds.
An isolated writer change would make rows disappear. Support v1–v3 unchanged,
leave unknown provenance unknown and skip corrupt rows individually. Update
`MemoryReadWire`, PyO3 in `crates/sase_core_py/src/memory_history/mod.rs`,
the query schema contract, wheel validation, fixtures and
`sase-core-revision.txt` before enabling v4 writes. The checked core
`a08d086ce5` contains the SASE pin `e83db1f5a1`. Their audit query and activity
files were identical.

Rust should own identity validation, event semantics, omission decisions,
aggregation, joining and query contracts. Keep filesystem orchestration,
the existing discovery and Markdown composition adapters, CLI and Textual
rendering in Python. Pass structured units across the boundary. Avoid a
second selector implementation.

## How it should look

Preserve a quiet local case. Use a project prefix only where it resolves
ambiguity. One source of truth feeds the detail view, session and clan.
Here is a compact example in the existing Agents → Main → Context card.

```text
WORKSPACES   1 open
  10:04  bob-cli  ›  …/bob-cli              instructions [4]

MEMORY       1 overview · 2 reads · 3 requested
  launch   ◇  Instructions as launched
  10:06  [3]  bob-cli  /  roster:decisions, cli_rules.md
              Check capture command conventions
  10:04  [4]  bob-cli  /  Project instructions   2 shared
              Review repository guidance
  10:02  [5]  roster:decisions                        ≡ now
              Check SASE architecture
```

The workspace pointer jumps to the same event. It never adds another read.
Reserve the existing launch glyph for launch. Use the existing memory color
for selectors, a restrained project accent and dim separators. At narrow
widths keep the project and first selector, append `+N` and move reason and
status to the next line. Use explicit text for stale or incomplete evidence,
with amber reserved for action. Keep read-only workspace badges visible.
Use project display names from the shared snapshot and qualify unregistered
repos by provider and owner when necessary. Never present a directory key
as the project label.

| Surface | Behavior |
| --- | --- |
| `sase memory log` | Keep the default project summary. Add `-p/--project` to select the owner and `-A/--all-projects` for explicit cross-log lookup with `--agent`, `--path` or `--id`. Qualify all-project rows. Show host → source, version, reason, omitted units and open link on drill-down. Preserve deterministic JSON and ambiguous-ID errors. |
| `sase repo log` and WORKSPACES | Show `Instructions recorded`, `No read recorded`, `No instructions found` or `Unknown` only when evidence supports it. Distinguish inherited records. Link the first matching read by open ID. Never infer absence from the five visible rows. |
| Agent, session, clan, metadata pager | Keep role labels, numbered hints and the five-visible / fifty-retained limits. Group by source and subject. Compute counts and overview coverage before truncation or explicitly label a partial list. Change `_agent_clan_disk_aggregation.py` as well as `_agent_memory_reads.py`. |
| Pager, history and file actions | Resolve each item in its recorded scope. `_agent_memory_versions.py` currently prefers the project workspace. Pin verified versions. For unavailable bytes show metadata. Allow copy or editor actions only on a validated live source and distinguish it from historical content. |
| Memory panel and repo preview | Show incoming host on the selected target's last-read card. Keep human preview distinct from agent activity, including the audited strand preview in `memory_panel_load.py`. Repo mentions and history browsing add no read credit. |
| Statistics and diagnostics | Split overview count from content-read count in `instructions readout`. Keep `instructions verify` about launch. Rust `agent_stats/activity.rs` groups by `canonical_path` today. Qualify by source, count one event per request, fan out requested subjects for per-subject summaries and exclude inline-only targets. No new dashboard or keybinding. |

## Changes I would make to the brief

1. **Define the unit of work as an opened checkout.** A registered project,
   linked repo and unregistered external can all supply guidance. Preserve the
   difference between reading a named project and consulting a specific tree.
2. **Define “without duplication” in three places.** Keep a single authored
   source, omit only known shared instruction material, and store one event
   with two query perspectives. Never suppress different projects' same-named
   notes. Allow an intentional re-read after compaction or a failed delivery.
3. **Require discovery before work and selective reads at the authored
   trigger.** An overview earns no credit for unrequested references, webs
   or decisions. Avoid expanding every linked repo, every roster or every body.
4. **Measure omissions before adding enforcement.** Report missing evidence
   neutrally. A shell, an inherited open and an automatic provider load have
   different semantics. Blocking finalization cannot correct a late read and
   can create incentives to log meaningless ones.

## Verification and release

I ran 90 existing tests, all passing, across
`tests/main/test_repo_handler_open_agents_hint.py`,
`tests/main/test_memory_read_selectors.py`,
`tests/main/test_memory_read_list.py`, `tests/memory/test_memory_cli_common.py`,
`tests/memory/test_memory_audit_query.py`, `tests/test_memory_read_report.py`,
`tests/ace/tui/test_memory_reads_loader_context.py` and
`tests/ace/tui/widgets/test_agent_memory_reads_summary.py`. These characterize
current behavior. The proposed commands and screens are designs.

**Release order.** Land schema readers, identity and query support in core,
then the binding, SASE pin and Python readers. Wire the scoped resolver,
audited output and source lookup into CLI and TUI. Switch the open hint and
agent guidance together once every emitted command works on installed hosts.
If an unfinished phase is exposed or the old behavior must remain selectable
during migration, apply SASE's feature flag rules. Preserve old log records
without rewriting them. Roll back by reverting hints and writes while keeping
readers compatible.

**Acceptance tests for the new behavior**

- Give a registered primary, an opened dirty clone, the host and home four
  different bodies for the same selector. Change cwd after open. Verify
  target bytes, origin and digest, exact hint replay, one global event and
  one entry through each lookup. Repeat with an alias, linked redirect,
  missing origin, same basename, disabled project and observed checkout.
- Exercise managed, custom, mixed, stale, missing, malformed, oversized and
  symlinked inputs. Preserve target inventory, changed core, web triggers and
  hand-written text. Test identical shared units, compacted or missing
  manifests, helpers sharing environment, concurrent opens, retries after a
  broken pipe and a changed source with unchanged HEAD.
- Cover unknown selectors in an otherwise valid batch, ambiguous keywords,
  closure cycles, missing agent or reason, missing locator, corrupt log,
  append failure and concurrent writers. Assert zero leaked bodies on
  pre-output failure. Test read-only access without ownership changes.
- Query mixed v1–v4 logs with colliding names and more than 50 events.
  Check labels, counts, version pins after checkout reuse, missing-source
  states and role grouping. Capture narrow, wide and colorless views. Verify
  a local-only agent consults one log, no unrelated projects are scanned
  during navigation, and the existing large-log tests remain green.

**Pilot measure.** For a week, group by provider and checkout kind. Count
direct opens with guidance, linked overview reads, time to first recorded
read, repeats and bytes omitted. Separately inspect a sample with actual
foreign file work, including read-only research. Where independent tool
timing exists, compare the first overview with the first file access.
Use “timing unknown” elsewhere. Exclude inherited and materialization-only
opens from the work sample. Compare with a controlled task that requires a
specific roster and note. Treat any wrong-root result, suppression of a
changed rule, double count or disclosure before logging as a release blocker.
If agents still begin substantive work before reading, prioritize an explicit
combined command over additional reminder text.

## Recommended solution

Ship **`sase memory read --open ID --instructions -r "…"`** as the first read after
a foreign open, then reuse **`sase memory read --open ID SELECTOR… -r "…"`**
for targeted work. Keep stdout compatibility for `repo open`, bind
both reads to its actual checkout, and retain a single source-owned audit
event discoverable from the agent's run. Show the project beside each foreign
subject and preserve the launch row. This addresses the observed wrong-root
risk and the missing agent history while keeping the common local workflow
unchanged.
