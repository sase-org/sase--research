# Current commit counts without syncing the checkout

**Research for sase-255 · cdx · 26 December 2026**

**Build this.** When I ran the existing fetch helper against a test checkout, it succeeded and the subsequent statistics query still missed **10 commits**. The checkout was behind, but moving the checkout was unnecessary. The command needed to know exactly which commit to measure.

I would make the ordinary CLI check each selected code repository's remote default, obtain only missing Git objects, then measure the exact commit the remote advertised. No questions, no branch changes. Finish with a single line showing how much of the result was verified and how long the command took.

## What I would change in the brief

| Request or assumption | Proposed contract |
| --- | --- |
| “Always true and current” | Count the history reachable from each default tip observed **during this invocation**. Show explicitly where that was impossible. Independent servers cannot provide one atomic portfolio snapshot. |
| “My commits” and “master” | Keep the current project metric. All authors, all parents including merges, each commit ID once per project and once across the portfolio. Use the default advertised by `origin`, including a local bare origin. Unpushed work and feature branches outside that history do not count. A personal author filter would answer another question. |
| Prompt only when behind | Drop the prompt. Determining whether anything changed already requires remote contact. A changed tip can be a rewind or branch rename. Asking to sync suggests worktree edits and interrupts the command before it can deliver the answer. |
| Runtime at the end | Always show elapsed time on completed human reports. Return a numeric duration inside the single JSON envelope. Include waiting and rendering, distinguish this from agent runtime, and keep the TUI free of CLI timers and network work. |

Preserve the default seven-day range and `-r all`. Use one fixed range for the invocation, with inclusive start and exclusive end by **committer** time. Report this range even when a push lands during the scan. A later observation may include commits timestamped beyond that cutoff. Lifetime dates use author time. Project totals can overlap, so the portfolio is a union, never the sum of its rows. This follows `src/sase/stats/{ranges,registry}.py` and core `project_stats/{history,aggregate,output,query}.rs`. [Git's reachability rules](https://git-scm.com/docs/git-rev-list) explain why picking the numerically larger of local and remote counts fails after a rewrite.

## Evidence

I reviewed SASE `6e73fa58e3` and sase-core `4f919d85`. The core statistics and PyO3 statistics directories match the SASE CI pin `5e4d03fb`. Paths below use `src/sase/` in SASE and `crates/sase_core/src/project_stats/` in core.

### Where the wrong number comes from

1. **The command usually never asks Git's server.** `main/parser_stats.py` promises default-branch agreement across machines, but `-F/--fetch` defaults off. `stats/project/request.py` prefers the registered primary path, then an existing numbered clone. For each code repo it supplies `refs/remotes/origin/HEAD`, then `HEAD`. Core `git.rs::resolve_repo` verifies the first working candidate. A stale remote-tracking pointer works perfectly. A missing pointer can select an unrelated checkout. The local [remote HEAD symref is optional](https://git-scm.com/docs/git-remote).
2. **The existing fetch does not prove what gets counted.** `main/stats_handler_project.py::_fetch_code_repos` builds a request, deduplicates literal paths and runs `git fetch --quiet --prune origin` serially, up to 30 seconds each. It follows configured refspecs and can prune unrelated refs. The loader then builds a second inventory and chooses candidates again. Git's [handling of the default symref is configurable](https://git-scm.com/docs/git-config). Even a successful fetch is insufficient evidence.
3. **A recent fetch can mask a stale project.** Core `git.rs::fetch_head_mtime` reads the timestamp of `FETCH_HEAD`. `stats/render/_text.py::fetched_at` takes the maximum across *all* repos, including records. Both human formats show that age. A recent unrelated fetch can make the entire portfolio look fresh. The handler appends fetch failures to `view.issues` only. Markdown omits that list and `stats/envelope.py` exposes the independent `view.data`. A stubbed fetch failure against the real handler with the one-project fixture appeared in Rich alone. All three formats exited 0.
4. **Freshness and completeness are independent.** Core `history.rs` reads a full Git log with commit bodies, caches raw rows, reuses complete equal tips, extends ancestors by a delta and rebuilds after divergence. A shallow repository, failed parse or budget limit can still yield incomplete counts. The request allows 30 seconds and 32 MiB per bounded Git operation. In `query.rs::apply_snapshot`, later code measurement can also worsen a repo's overall status. Use the history outcome and commit coverage for commit warnings, independently of code, plans and run health.

### Reproduction and measurements

I used Git 2.47.3, the workspace's `sase-core-rs` 0.47.2 binding, disposable local Git fixtures, and existing SASE commits. No live project sync or hosted network timing was involved. For the large fixture I used the checkout's Git objects, an older detached HEAD and a local file transport advertising the checkout tip. For the small fixture the server advertised a detached HEAD by ID. The request used the Output facet with a range covering all commits. The independent baseline was `git rev-list --count <advertised-oid>`.

| Input to the actual statistics query | Reported commits | What it demonstrates |
| --- | ---: | --- |
| Local `origin/HEAD` five commits behind | 17,829 | Core returned `ok`, no issues |
| Alias removed, existing `_fetch_one` succeeded, `origin/master` at the advertised tip | 17,824 | Core fell through to the ten-commits-old detached HEAD and reported `ok` |
| Sole candidate set to the remote's full commit ID | **17,834** | Matched the baseline without moving HEAD |
| Same tip, cache disabled, test output cap reduced to 16 KiB | 15 | Core raised `history_truncated`. Remote success alone cannot warrant an exact number |

In a separate three-commit fixture the object was genuinely absent. The targeted fetch below changed the usable count from **1 to 3** when pinned. Local candidates alone still gave **1**. Rewinding the remote to commit two gave **2** when pinned. HEAD, all local refs, the previous `FETCH_HEAD` bytes and dirty worktree status were unchanged. I repeated the fetch with pruning configured, a local tag and a restricted fetch refspec. The same invariants held. This also demonstrates a deliberate cost of leaving refs alone. An offline run can show an older number than the preceding online run.

**Why avoid rewriting `FETCH_HEAD`?** With a fixed tip, identity and cache, I alternated four pairs of fresh Python processes and counted Git log invocations via Git Trace2. Only the timestamp of an unrelated `FETCH_HEAD` changed. Warm samples took 58, 55, 55 and 56 ms with zero history walks. Changed timestamps took 468, 347, 354 and 370 ms with one walk each. Median binding time rose from **55.5 to 362 ms**. This is a small local experiment on one Output-only query, excluding interpreter startup and network. Core `cache.rs::HistoryCacheEntry::matches_repo` compares `fetched_at` before permitting equal-tip or delta reuse. Keep normal stats refreshes out of that file. A general cache redesign can wait.

## Interaction design

Keep the report's layout, project accents and aligned numeric columns. The following excerpts use illustrative numbers and omit the existing detail panels and legends. The thin status line is the **last** line after those sections. Replace the current fetch-age claim with a short definition of the commit scope. Leave the definition of agent time alone.

```text
OUTPUT    501 commits · 99% by agents · 77 plans committed
…
PROJECT       COMMITS    /DAY    AGENT    PLANS
■ sase            412    58.9      99%       61
■ bob-cli          89    12.7      98%       16
total             501    71.6      99%       77
…
✓ 10/10 code repos verified · 2 fetched · Elapsed 3.42 s
```

On a warm run omit “0 fetched”. On a slow run keep the existing delayed spinner on terminal stderr. After 1.5 seconds show one changing line, e.g. `Checking defaults  7/10 · 2.1 s`, then `Measuring projects · 3.0 s`. Clear it before rendering, on cancellation and on failure. No per-repo scrollback, no stdin reads, no progress on redirected stderr. Suppress progress for machine exports.

```text
OUTPUT    494! commits · 99% by agents · 77 plans committed
…
PROJECT       COMMITS    /DAY    AGENT    PLANS
■ sase           405!    57.9      99%       61
■ bob-cli          89    12.7      98%       16
total            494!    70.6      99%       77
…
! sase / library · origin timed out · using local origin/main
  Retry with sase stats project -p sase
9/10 code repos verified · 1 local · Elapsed 12.18 s
```

Use a subdued success line, amber for the warning marker and reason, and plain words in monochrome. Use the display snapshot for project labels, including issue prefixes (`decisions:project-labels-never-keys`). At 50 columns, prefer `9/10 verified · 1 local · Elapsed 12.18 s`. Keep the time visible even if the reason wraps. Coalesce repeated failures by repo and reason. For many failures show a short summary and a route to `-g repo`, which lists every affected source. Export equivalent caveats in Markdown after escaping labels and include elapsed time after its generation credit.

| Commit evidence | Display and meaning |
| --- | --- |
| Exact advertised commit measured with complete history | Plain number, including a genuine zero |
| Verified tip but shallow or truncated history | Existing `≥` convention, or `>=` in ASCII, plus “partial history”. Propagate to project and portfolio when their results are provable lower bounds. |
| Local fallback, stale known tip, conflicting observations or uncertain scope | Retain usable counts with `!` and the reason. A rewind can make an old count too high. Never infer a lower bound from age. |
| No usable history | `—` and JSON `null`. Mark totals missing a source as incomplete even if another repo produced a number. A run-only row has no applicable repo. |
| Explicit offline mode | A single “Local refs · remote checks off” notice plus elapsed time. No alarming marker on every row. Keep genuine coverage warnings. |

The headline, project table, repo breakdown and portfolio total must agree. Use the same annotation on the headline even when grouped by model, patch or language. Keep model attribution's existing `?` distinct. Calculate the footer over unique in-scope code repositories and require both matching tip and complete history for “verified”. A missing source counts against verification. Do not print “0/0 verified”. Verification covers commits alone. Plan stores resolve separately in core `plans.rs`, and runs are machine-local.

## Which approach is worth shipping?

| Approach | Fresh when | Cost and tradeoff |
| --- | --- | --- |
| Local age or a short TTL, as in `vcs_log/fetch_cache.py` | No push since the last observation | Fast but misses the push that prompts an immediate check |
| Prompt once after probing | User accepts and a correct target is selected | Same remote discovery cost, extra keypress, awkward automation. A prompt before probing cannot know which repos changed. |
| Enable today's `-F` by default | Refspec and symref happen to select the right history | Broad side effects, serial waits, cache misses and the demonstrated wrong-answer path |
| Fetch remote HEAD into a private ref each time | Fetch and pin succeed | One remote operation, useful if most repos change on every call. Adds persistent refs visible to other Git operations and requires ownership, concurrency and cleanup rules. |
| **Check remote HEAD, then fetch missing objects only** | **Advertised ID measured completely** | **One probe per source plus a second trip on a miss. No local branch or tracking-ref churn.** |

A provider API would add authentication and pagination concerns and would still leave the local history needed for attribution, deduplication, pace and code snapshots. I would also avoid a second independent commit counter. It could disagree with the breakdown users inspect to understand the total.

## Implementation design

### 1. One inventory, scoped before remote I/O

Use three explicit modes in `main/parser_stats.py` and `main/stats_handler_project.py`.

- **Default** checks each eligible origin on every invocation, including JSON, Markdown, redirected output and historical ranges. History may be rewritten or backdated. Document the change from a local-only default prominently in help and release notes.
- **`-F/--fetch`** still requests a fetch for every selected code source, even if its advertised tip is already available. Narrow it to the measured source. Do not promise to update a user's tracking branches.
- **`-N/--no-fetch`** makes no remote contact, including discovery. Keep it mutually exclusive with `-F` and report usage errors before any I/O. This mirrors `main/parser_stitch.py`. Avoid giving `fetch=False` a new meaning in the shared loader. `stats/loader.py::_project_stats_query` explicitly disables fetch for the TUI.

Resolve selectors and inventory once via `stats/project/request.py`. Let the CLI supply a prepared request to the same measurement path as `stats/project/loader.py`. Reuse its display snapshot, diagnostics, fixed clock and lock discipline. Restrict contact to selected primary and project-declared linked **code** repos. Skip records, plans sidecars, agent sidecars, user-linked and external repos. Missing clones stay in coverage. No auto-clone or workspace repair.

There is a subtle privacy and latency issue here. The default request contains **disabled** projects with `selection=if_runs`. The current fetch loop reaches them before core `runs.rs::include_project` filters them. Use the existing Rust query with `facets=["runs"]` only when conditional entries exist, intersect its selected keys with configured candidates, then release the process-local index lock before network work. Keep the full original request for the final measurement. A newly included conditional row without a check must be marked unverified. This approach can read the run index twice. If that proves costly, expose a prepared selection from core. Never measure the entire report twice or implement a competing selector in Python.

### 2. Establish the exact tip

1. Check the canonical worktree root before any remote operation. A directory test alone allows Git to discover an enclosing checkout for an unpopulated linked path. Follow `_git_worktree.py` with the same scrubbed environment as the remote commands. Resolve the configured fetch origin, reject known identity mismatches and avoid guessing a remote. Limit automatic contact to trusted, registered Git origins, using existing transport policy. Never initiate arbitrary remote helpers from inventory text. Inventory `remote_url` is often absent for primary and linked rows (`repo_inventory.py`), so an absent field alone cannot establish a local-only repo.
2. Run `git ls-remote --exit-code --symref origin HEAD`. Accept only the **exact** tab-separated ref field `HEAD`, and one nonzero full hex object ID of the repository's format. The optional symbolic line supplies a display name such as `refs/heads/release/stable`. An unambiguous ID alone can be labeled “remote HEAD”. Reject ambiguous or malformed replies. My local test also returned `refs/remotes/origin/HEAD` because [patterns match ref tails](https://git-scm.com/docs/git-ls-remote). Picking the last line or stripping the final path component is unsafe.
3. Check availability using `git rev-parse --verify --end-of-options <oid>^{commit}` and require the returned ID to equal the observation. Disable [lazy fetching](https://git-scm.com/docs/git) for local checks. [Git's revision verification](https://git-scm.com/docs/git-rev-parse) distinguishes an available commit from a merely well-formed ID.
4. On an object miss, or on explicit `-F`, request only remote HEAD. This is the tested shape, expressed as a command for readability. Pass arguments directly, with no shell.

```sh
git -c remote.origin.followRemoteHEAD=never fetch \
  --no-prune --no-prune-tags --no-tags --no-recurse-submodules \
  --no-write-fetch-head --no-auto-maintenance --no-write-commit-graph \
  --refmap= origin HEAD
```

[Git fetch](https://git-scm.com/docs/git-fetch) accepts a source without a destination and an empty refmap to bypass configured tracking mappings. Keep `FETCH_HEAD` untouched. This writes Git **objects**, so it needs storage and may download substantial history. Leave pulling, stashing, merging, resetting and repairing symrefs to explicit maintenance commands. This path needs no hidden tracking branch. Unsupported switches must produce an explicit fallback, never a silent broad fetch. With no destination ref, the objects may later be [garbage collected](https://git-scm.com/docs/git-gc). Recheck availability on each invocation.

5. Reverify the observed ID. A destination-free `fetch --porcelain` returned empty stdout in my Git 2.47.3 test, even with verbose output. The preceding probe supplies the ID. Even if HEAD advanced, count the observed snapshot if still available. If the ID disappeared during a rewrite, allow one bounded reprobe and recheck, then report uncertainty. A failed forced fetch with an independently verified, present target merits an operation warning, without discarding that evidence. Pin a successful target as **the only** `ref_candidates` entry. Core already accepts a full ID. Confirm the returned `repo.ref.commit` matches. Never let a failed pin silently select a workspace branch.
6. If offline or a check fails, label local results according to their actual source. Prefer the last known default tracking ref, using the advertised branch if known. A known mismatch is stale. A transport failure leaves freshness unknown. A local-only project may use a known local default with a local label. With only an arbitrary feature or detached HEAD for a remote-backed project, mark default history unavailable. Explicit local mode may retain the old HEAD fallback if clearly labeled. Do not equate a missing remote HEAD with an empty repository. Only a proven empty source earns zero. Core's local empty-repo special case in `git.rs` needs a guard when the expected remote tip could not be measured.

Start with four concurrent repositories, one operation at a time per shared Git common directory, a 12-second per-source budget and a 30-second aggregate **network** deadline. These are tuning proposals. Queue fairly across hosts, charge retries to the same budget and mark unstarted checks explicitly when the deadline expires. The existing per-Git-command measurement limits are separate. Deduplicate equivalent worktree aliases by canonical common directory and effective origin, reusing observations across their project rows. Distinct object stores still require independent availability checks. Preserve deterministic row ordering. Treat inconsistent tips for the same canonical remote as incomplete, never silently union divergent histories as verified.

Keep `_fetch_env` routing scrubs, `non_interactive_git_env`, closed stdin and bounded diagnostics. Disable Git askpass as well, respect the configured transport and prevent interactive SSH prompts. Use process-level deadlines and terminate and reap transport children on cancellation. Timing out only the waiting future can still stall executor shutdown. Report short reason codes and sanitized text without dumping URLs, credentials, paths or control sequences.

### 3. Carry evidence through the shared contract

Under `decisions:rust-core-required`, Python manages CLI intent, Git transport, progress and printing. Core owns what qualifies as a current commit count. Keep the proven history and aggregation algorithms. Pass optional per-source observations into core keyed by project and repo ID. Compare the expected ID to the actual resolved tip and capture history completeness **before** merging code snapshot status. Derive project and portfolio verification alongside existing coverage, preserving per-source issues. Do not feed probe timestamps or elapsed time into the history cache or semantic fingerprint. Keep the actual measured ID in it.

Use additive wire fields for commit verification with sensible local/unobserved defaults. Round-trip them through `crates/sase_core_py/src/project_stats/query.rs`, `core/project_stats_facade.py`, and `stats/project/{models,view}.py`. Move `sase-core-revision.txt` past the core change. Require support for the new evidence before claiming verification. No Python reimplementation of history or fallback backend. Keep the TUI's periodic refresh local. A CLI invocation need not agree numerically with an offline TUI reading a different tip. Same inputs must give the same counts.

For JSON keep the existing schema and raw `.data` passthrough. Put the derived summary on projects and the portfolio inside the core response, expose each repo's observed ID, measured ID, outcome and reason, and place CLI-only operational diagnostics and timing in an additive top-level `execution` sibling. Example excerpt for an incomplete report follows.

```json
{
  "data": {
    "portfolio": {
      "commit_verification": { "exact": false, "verified": 9, "sources": 10 }
    }
  },
  "execution": {
    "mode": "auto",
    "fetched": 2,
    "issues": [
      { "project": "sase", "repo": "library", "code": "remote_timeout" }
    ],
    "elapsed_ms": 12180
  }
}
```

Keep current exit conventions. A usable partial report returns 0 with visible warnings and a machine-checkable `exact` field. Total measurement failure returns 1 and invalid usage returns 2. Preserve interrupt handling. This is an explicit compatibility tradeoff. A script requiring freshness should check for `exact == true`, including when reading older envelopes. If the run index is the only working source, commit counts remain unavailable.

### 4. Time what the user waits for

`main/entry.py` already calls `footprint/_cli.py::begin`, which sets `CliHit.started_ns` using [Python's elapsed-time counter](https://docs.python.org/3/library/time.html#time.perf_counter_ns) even when recording is off. Pass the existing start value through the stats dispatch or a small invocation-clock accessor. Direct handler tests can supply a clock or start at handler entry. Do not turn on telemetry or read its private global from the renderer.

For Rich and Markdown, sample after printing the report body and before writing the last line. For JSON, sample once the envelope is assembled, before final encoding and output. Document that JSON excludes its own serialization and write, and that all modes exclude interpreter startup and final teardown. Round only for presentation, e.g. `Elapsed 84 ms`, `Elapsed 3.42 s`, `Elapsed 1m 04s`. Use stderr for elapsed time on a measurement failure with no report. Skip timers for help, usage errors and broken pipes. Keep the timer outside `stats/render/compose.py` so shared views stay deterministic.

## How to judge the fix

- **Reproduce the bug first.** In local transport fixtures use a stale tracking ref, missing or wrong symref, default branch rename, branch with a slash, restricted refspec, fresh remote with a dirty or detached checkout, a local branch ahead and a force-push rewind. Verify counts against all reachable IDs from the pinned remote tip. For ranges, filter each `git log --format=%H%x20%ct <oid>` row by the same half-open bounds and union IDs. Include a merge, shared commits, different author/committer dates and both boundaries. Check that pace and model rows reconcile with the total.
- **Exercise every failure path.** Include missing clone, nested non-repo, no origin, inaccessible origin, unborn HEAD, stale alias after a successful fetch, timeout, moving HEAD, shallow clone, truncated history, missing objects and a code-only failure. Assert exactness, warning location and JSON null versus zero. Verify no changes to refs, branch, worktree, index contents, tags or `FETCH_HEAD`. Verify no contact on `-N`, TUI reloads, excluded repos, unused disabled projects or invalid arguments.
- **Cover all displays.** Extend `tests/stats/test_{cli,envelope,project_binding,project_request,registry}.py`, parser tests and the Rich/Markdown goldens at 50, 80 and 120 columns. Include single and multi-project, grouped and stacked views, monochrome, long labels and a mixed portfolio. Stub the monotonic clock for the byte-equality test of `-j` and `-f json`. Update the exact envelope-key assertion, `PROJECT_REPORT_CLI_ONLY_OPTIONS`, help fixtures, completion and generated CLI reference. Keep `sase stats usage` untouched.
- **Measure cost separately.** Compare cold and warm runs for local-only, unchanged, one missing tip, many changed tips and an unreachable host. Record median and p95 wall time, remote calls, observed concurrency, history walks and cache hits. Require zero transfer fetches when all advertised commits are present, one check per unique eligible target, no delayed worker leaks and one final duration. Add core tests beside `history.rs`, `query_tests.rs` and `runs_tests.rs`, including unchanged-tip cache reuse and conditional selection. If real histories repeatedly exceed the capture budget, prioritize bounded streaming of complete records in core.

## Recommended solution

Ship **automatic remote verification with exact commit IDs**, targeted object downloads only when needed, and **no sync prompt**. Preserve `-F`, add `-N`, and show the elapsed time at the very end. Make uncertainty visible at the count itself and in exported data. The success criterion is simple. After an in-range push from another machine to a reachable default branch, the next ordinary report includes that commit, leaves the user's checkout alone and tells them how long it took.
