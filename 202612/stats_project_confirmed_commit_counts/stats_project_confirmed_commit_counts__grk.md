---
title: "Count the real default branch, then tell the time"
description: "sase stats project undercounts commits because most code repos have no origin/HEAD, so it walks the checkout. Fetch when stale, never prompt, and print the runtime."
---

# Count the real default branch, then tell the time

_Independent swarm report · researcher `grk` · 2026-12-26 · bead `sase-255`_

**Verdict.** Build it. The goal is right: the default `sase stats project` view should show the commits that are actually on each code repo's default branch, and it should say how long it took. The note's prompt is the wrong mechanism. On this machine the command is already short by four commits in the default 7-day total, and `-F` does not fix that, because a fetch never creates the missing `origin/HEAD` and never moves the checkout the counter falls back to.

Count the tip that contains the other: the remote-tracking default branch when the checkout is behind, the local branch when it has unpushed commits. Fetch that remote ref when it is older than 60 seconds, with no question and no rebase. Print one dim runtime line at the end. Peer reports from this swarm were not read.

## What the task asks

Bob task `sase.md#^fix-sase-stats-project`, bead `sase-255`, type FIX, created 2026-12-26:

- `sase stats project` must show the true, current commit count for each project.
- Time the command and show that runtime at the end of its output.
- The note says a repo that is not in sync with master makes the count look low, and suggests prompting only when one or more repos need a sync, with as few keypresses as possible.

## What the command does today

`sase stats project` is the Admin Center Statistics → Projects report. Output commits are commits on each code repo's default branch, by committer time. The same tip is the tree used for code size, languages, and age. Run counts stay machine-local and are a different number. The default range is `7d`.

The shared request builder gives core one ordered list and core walks the first ref that resolves to a commit. There is no fall-through to a later ref once an earlier one resolves, and there is no implicit `HEAD` after that:

```182:182:src/sase/stats/project/request.py
"ref_candidates": ["refs/remotes/origin/HEAD", "HEAD"],
```

`resolve_repo` in `sase-core` `project_stats/git.rs` implements that first-match rule. `history_for_resolved` then runs `git log` on that single tip. The history cache stores one tip and extends it only when the cached tip is an ancestor of the new one.

`-F` / `--fetch` is off by default. It runs `git fetch --quiet --prune origin` in the CLI handler before the load, 30 seconds per repo, sequential, `GIT_TERMINAL_PROMPT=0`. A failed fetch becomes an issue and the count uses whatever local ref the resolver still picks. The TUI loader passes `fetch=False` on purpose. `ProjectStatsQuery` says fetch is a CLI preflight and the loader only reads local sources.

The footer line "refs fetched …" is the **newest** `FETCH_HEAD` mtime across every repo row in the report, including sidecars (`fetched_at()` takes `max`). "Just now" means under 60 seconds (`format_relative_age`).

SASE's workspace sync is a different operation. `vcs_sync_workspace` fetches `origin` and then rebases the current branch onto `origin/<default>`. That can stop on conflicts in a checkout someone is using. It is not what the counter needs.

`sase stitch list` already has the freshness policy worth copying: refresh a remote ref that has not been fetched in 60 seconds (`DEFAULT_FRESH_TTL_SECONDS` in `src/sase/vcs_log/fetch_cache.py`), force it with `--fetch`, skip it with `-N` / `--no-fetch`, and keep the progress line on stderr so stdout stays pipe-clean.

## Evidence on this machine

Survey of the 23 code repos the request builder would measure for the 13 enabled projects (primary repos and project-declared linked repos; sidecars excluded). Read-only. No fetch was run, so these gaps are commits this machine already has.

| Fact | Count |
| --- | ---: |
| Code repos | 23 |
| No `refs/remotes/origin/HEAD` | 14 |
| Checkout not on its default branch | 0 |
| Checkout ahead of `origin/<branch>` | 0 |
| Both `origin/master` and `origin/main` present | 0 |
| `HEAD` missing commits that are on the remote-tracking default branch | 8 |

Those 8 split into two groups.

**Already counted.** Three repos have `origin/HEAD`, so today's resolver walks that tip, which is ahead of the checkout: CV by 11, nut by 2, fleet by 1. They are not the bug.

**Hidden.** Five repos have no `origin/HEAD`, so the resolver walks `HEAD` and ignores `origin/<branch>`:

| Repo | Checkout | Missed commits | Latest missed commit | Inside the default 7-day window? |
| --- | --- | ---: | --- | --- |
| sase-nvim | `master` at 2026-07-16 | 25 | 2026-12-19 00:24 EST | No. The window opened at 17:01 that day. The code snapshot is still the July tree. |
| body | `main` | 1 | 2026-12-25 08:49 EST | Yes |
| cash | `main` | 1 | 2026-12-25 08:50 EST | Yes |
| dev | `main` | 1 | 2026-12-25 08:50 EST | Yes |
| love | `main` | 1 | 2026-12-25 08:51 EST | Yes |

The four December 25 commits are the live undercount. A full `sase stats project` from this tree, with no `-F`, finished in **9.61s** (exit 0) and reported **777** commits for the last 7 days. Those four commits are on `origin/main` and not on the checkout, so they are absent from that 777. Each is a real default-branch commit this machine has already fetched. body, cash, and love would each gain one; dev would gain one.

`FETCH_HEAD` at survey time was present for all 23 code repos: minimum 0.2 h, median 7.8 h, maximum 7.8 h, and 12 of 23 were older than one hour. The timed run's footer still said "refs fetched just now (-F to refresh)". That sentence can be true of a single sidecar fetched in the last minute and false of the code repos whose commits are on screen. One shared git common directory showed up among the 23 paths, so a fetch deduped only by checkout path can fetch the same objects twice.

`-F` does not close the gap. `git fetch` updates `origin/main` and `origin/master`. It does not create a missing `origin/HEAD`, and it does not move `HEAD`. The resolver then still skips the missing symbolic ref and walks the same checkout. The December 25 commits stay invisible until the counted ref changes.

## Is the prompt a good idea?

The symptom reading is right. "Not in sync with master" on this machine means the checkout's `main` or `master` is behind `origin/<branch>`, not that the count is looking at a feature branch. Zero checkouts were on another branch. Zero checkouts were ahead of origin. Prompting to sync would, if the user said yes and the rebase was a fast-forward, drag `HEAD` up to the commits the counter already ignored. The number would become true only as a side effect of rewriting the working branch.

That is a poor way to get there.

- A prompt costs a keypress on the common path. The pleasant version of "as few keypresses as possible" is zero. The answer is almost always yes, because the requirement is a true count.
- A declinable prompt cannot satisfy "always." The number stays wrong when the answer is no.
- The help examples pipe JSON to `jq` and redirect Markdown. A prompt there hangs or fails. Agents run this command the same way. `GIT_TERMINAL_PROMPT=0` is already set so git itself will not ask for a password; the stats command should not invent a second question.
- Finding out that a repo "needs sync" by asking the network, then fetching only if the user agrees, pays for a round trip before the question. The objects are required anyway if the count is going to include them.
- SASE sync rebases the checkout. A conflict stops the command in a repo the user did not ask to modify. The count only needs the remote-tracking tip.

Keep the working trees where they are. Move the ref the counter walks.

## Requirement adjustments

These are deliberate changes to the note. The two written requirements stay: the count is the real default-branch count, and the runtime is visible at the end.

1. **Do not prompt, and do not rebase.** No `y`/`n`, no Enter-to-accept, no call to `vcs_sync_workspace`. Fetch remote-tracking refs only. Checkouts stay on their current commits, dirty or clean.
2. **Fix the ref before adding network.** The undercount is already on disk. Preferring `origin/<default>` over `HEAD` makes the four December 25 commits appear with no fetch. `-F` alone cannot do that while `origin/HEAD` is missing.
3. **Current means fetched within 60 seconds, not fetched on every invocation.** Same window as `sase stitch list`. A warm full report was 9.6s before any network. Refetching every code repo on each `-g` or `-r` retry would make the command worse to re-run. `-F` forces a fetch when a push just landed. `-N` keeps today's offline behavior for scripts.
4. **The runtime is part of the report.** Rich and Markdown get one dim line after the legend. JSON gets `runtime_ms` and `fetch_ms` on the envelope, not a trailing text line. The envelope is already documented as additive-only, so the schema version stays 1.
5. **The TUI does not start fetching.** It already passes `fetch=False`. The ref fix is in the shared request builder, so the TUI picks up commits that are already in `origin/<branch>`. Opening Admin Center stays local. The CLI is the surface that guarantees "current."
6. **The same tip corrects code size, languages, and age.** sase-nvim's snapshot is the 2026-07-16 checkout while `origin/master` is 2026-12-19. That correction comes along with the ref change. It is not a new metrics project.
7. **A diverged default branch is reported, not union-walked.** Zero repos here have commits on both sides. The history cache holds one tip and only extends an ancestor. Counting both sides is a core change for a case this machine does not have. When neither tip contains the other, walk the remote-tracking tip and add an issue, `default_branch_diverged`, so local-only commits are not silent. Revisit a union walk in core if that issue starts appearing.
8. **One fresh sidecar must not vouch for every code repo.** The footer stops using the maximum `FETCH_HEAD` across all repo rows. It reports code-repo freshness.

## Recommended solution

```mermaid
---
title: "Which ref should the commit count walk?"
accTitle: "Default-branch tip chosen for project stats"
accDescr: "After a stale fetch, the count walks the remote-tracking default branch when it contains the local branch, the local branch when it contains the remote, and reports divergence instead of prompting."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 18
    wrappingWidth: 240
---
flowchart TD
  FETCH["`**Fetch when stale**<br/>older than 60 seconds`"]
  NAME["`**Name the default branch**<br/>origin/HEAD, else checkout`"]
  Q{{"`**Which tip contains the other?**`"}}
  REMOTE["`**Walk the origin branch**<br/>fetched commits included`"]
  LOCAL["`**Walk the local branch**<br/>unpushed commits included`"]
  SPLIT["`**Walk the origin branch**<br/>report that they diverged`"]
  FETCH ==> NAME
  NAME --> Q
  Q -->|"remote contains local"| REMOTE
  Q -->|"local contains remote"| LOCAL
  Q -->|"neither contains the other"| SPLIT
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class FETCH,NAME focus
  class Q decision
  class REMOTE,LOCAL,SPLIT outcome
```

One answer leaves the decision. The thick arrow is the setup that always happens first. Rendered with Mermaid CLI 12.0.0 at 832×612 px, fit 78.5%.

The caption: a stale remote ref is fetched, the default branch is named, and the walk follows whichever tip contains the other. Divergence is labeled. Nothing asks the user to sync.

### Name the branch, then pick the tip that contains the other

Do this in `build_project_stats_request` (`src/sase/stats/project/request.py`), which is the only producer of `ref_candidates`. Both the CLI and the TUI call it. Core keeps walking one tip. `decisions:rust-core-required` would move this choice into core if a second frontend called `project_stats_query` with its own candidates. That frontend does not exist. The reopen condition on that decision is duplicated adapters, not a preference for Rust. Leave the single-tip cache alone.

For each code repo path:

1. Read `git symbolic-ref --quiet refs/remotes/origin/HEAD`. If it names `refs/remotes/origin/<name>`, that `<name>` is the default branch.
2. Otherwise, if `HEAD` is a branch and `refs/remotes/origin/<that>` exists, use that name. This is the path that fixes the 14 repos with no `origin/HEAD`.
3. Otherwise try `master`, then `main`, and use the first name that has a remote-tracking ref or a local branch.
4. Reject a name that is empty, starts with `-`, contains `..`, or fails `^[A-Za-z0-9._/-]+$`. Fall through to `HEAD` rather than passing it to git.
5. Resolve `refs/remotes/origin/<name>` and `refs/heads/<name>`.
   - Only one exists: that ref is the sole candidate.
   - `git merge-base --is-ancestor` says the local tip is contained in the remote tip: candidate is the remote ref. This is body, cash, dev, love, and sase-nvim.
   - The remote tip is contained in the local tip: candidate is the local ref, so unpushed commits count. None of the 23 repos are in this state today.
   - Neither contains the other: candidate is the remote ref, and the request records issue code `default_branch_diverged` naming both refs. The rich Issues line already renders request issues.
6. If nothing resolved, the candidate list stays `["HEAD"]`, which is today's last resort.

Pass that one ref as `ref_candidates`. Core's first-match rule then has nothing to get wrong.

### Fetch when the ref is stale, on stderr, without a question

Stay in `handle_stats_project`. Do not teach the TUI loader to fetch.

| Invocation | Behavior |
| --- | --- |
| `sase stats project` | Fetch each code repo whose `FETCH_HEAD` is missing or older than 60 seconds. Skip the ones fetched more recently. |
| `-F` / `--fetch` | Fetch every code repo now. |
| `-N` / `--no-fetch` | Do not contact origin. Same letters as `sase stitch list`. |
| `-F` and `-N` together | Usage error, exit 2. |

Fetch `origin` the way `-F` already does (`--quiet --prune`, the non-interactive env, stdin `/dev/null`, 30 second timeout). Dedupe by checkout path and by `git rev-parse --git-common-dir`, so two worktrees of one repo fetch once. Run up to four fetches at a time.

If the first completed fetch fails because the network is unreachable, the name does not resolve, or the connection times out, cancel the rest. Record one issue, `fetch_unavailable`, with the message "Could not reach origin; using local refs". A dead network must not turn a 9.6s report into six waves of 30 second timeouts. Any other per-repo failure stays an issue for that repo and the count uses the best local tip from the rule above. The command still exits 0 when a measurement exists, which is what `-F` does today.

Progress matches stitch and stays off stdout. A terminal gets the existing dots spinner, with the label "Fetching 12 code repos…" and then "Measuring project statistics…". The spinner still waits 1.5 seconds before it appears, so a fast repeat stays quiet. Redirected stderr gets one durable line, `↻ Fetching 12 code repos`, not one line per repo.

### Show the time at the end, and tell the truth about freshness

Start a monotonic clock at the beginning of `handle_stats_project`, including fetch.

Rich and Markdown, dim, after the legend, using the Statistics duration formatter (`format_duration` in `src/sase/stats/render/primitives.py`):

```text
9.6s
```

When a fetch ran:

```text
18s · fetched 12 code repos
```

When some of those fetches failed for a reason other than a dead network:

```text
18s · fetched 10 of 12 code repos
```

JSON, on the envelope next to `generated_at`:

```json
"runtime_ms": 9610,
"fetch_ms": 0
```

`fetch_ms` is 0 when nothing was fetched. No extra bytes on stdout after the JSON.

Replace the commits-source suffix:

| Situation | Suffix |
| --- | --- |
| This run fetched the code repos | `· code refs fetched just now` |
| `-N`, or every code ref was already inside the window | `· local code refs · -F to fetch` only when the oldest code-repo `FETCH_HEAD` is older than 60 seconds; otherwise `· code refs fetched <age>` |
| No `FETCH_HEAD` on a counted code repo | `· code refs never fetched · -F to fetch` |

Age is the **oldest** code-repo `fetched_at`, not the max across sidecars. "Just now" keeps its current meaning, under 60 seconds.

The commit total stays the bold number in the card. The time is one quiet line. Fetch errors do not grow the existing sidecar issue wall by one row per repo; a total network failure is the single `fetch_unavailable` issue, and individual non-network failures keep today's issue style.

### Files

- `src/sase/stats/project/request.py` — choose the one ref and the divergence issue.
- `src/sase/main/stats_handler_project.py` — auto-fetch, parallelism, fail-fast, clock.
- `src/sase/main/parser_stats.py` — `-N` / `--no-fetch`, and help text that describes the 60-second default. `-F` becomes "fetch every code repo now."
- `src/sase/stats/project/query.py` — let `fetch` distinguish force, skip, and auto. The TUI keeps an explicit skip.
- `src/sase/stats/render/legend.py`, `src/sase/stats/render/markdown.py` — oldest-code-ref suffix and the runtime line.
- `src/sase/stats/envelope.py` — `runtime_ms`, `fetch_ms`.
- `docs/reference/tui/machines-and-tools.md` — the paragraph that says measurement uses local `origin/HEAD` and falls back to `HEAD`. Say it uses the default-branch tip that contains the other, and that the CLI fetches that ref when it is older than 60 seconds.
- `docs/reference/cli/stats.md` — regenerated by `just fix` from the argparse text. Do not hand-edit it.

No sase-core change, no feature flag, no TUI key, no prompt.

### Tests that lock the bug

- A repo with no `origin/HEAD`, local `main` behind `origin/main` by one commit whose committer time is inside the range: that commit is in the count. This is the December 25 case.
- `origin/HEAD` present and pointing at `main`: that name wins even if `origin/master` also exists.
- Local `main` one commit ahead of `origin/main`: the unpushed commit is in the count.
- Diverged tips: the counted commit is the remote tip, and the issue code is `default_branch_diverged`.
- `FETCH_HEAD` older than 60 seconds causes a fetch; younger does not. `-N` never fetches. `-F` always fetches. `-F` with `-N` exits 2.
- A failed fetch exits 0, records an issue, and still counts the best local tip.
- The first network-unreachable failure does not start the remaining fetches.
- JSON parses and contains `runtime_ms` and `fetch_ms`. Rich output contains the duration and does not contain a prompt or read stdin.
- The freshness suffix follows the oldest code repo, so a sidecar fetched just now cannot hide an 8-hour-old code ref.

## What stays as it is

Definitions stay. A commit counts once across repos. Shallow history stays a lower bound (`≥`). Agent share, plans, and this machine's runs are untouched. Sidecar `rev-parse` failures in the Issues line are a separate mess; this change must not add a fetch row per repo on top of them. The TUI `r` refresh keeps reading local objects.

The check Bryan can run after it lands: on a checkout whose `main` is behind `origin/main` and which has no `origin/HEAD`, `sase stats project -p <project> -r 7d` includes the commits on `origin/main`. The last line is a duration. `sase stats project -j` is still a single JSON object, and it has `runtime_ms`.
