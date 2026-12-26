# Making `sase stats project` show the true commit count

> **Research query:** What is the best way to make `sase stats project` always show the true, current number of
> commits for each project, and its own runtime, in a way that is intuitive, reliable, and beautiful? Is the current
> plan, including the idea of prompting when repos need to be synced, a good one, or would you take a different
> approach? Call out any justified changes to the requirements, and end with a recommended solution.

![Infographic titled "Where did the commits go?": over 7 days on athena the command reported 776 commits while 780 were already on disk, and GitHub had more in 4 repos. The proposed fix checks the default branch on every run without a prompt, fetches only branches that moved, flags counts that may be low, and shows the runtime at the end.](stats_project_confirmed_commit_counts_infographic.png)

## Bottom line

**Build it, [without the prompt](#why-there-is-no-prompt).** All four researchers reached this answer separately, and my
own checks agree.

1. **The main cause is [a bug](#what-goes-wrong-today), not missing syncs.** In 14 of your 23 code repos, the command
   counts your checked-out branch and ignores newer commits that git has already downloaded.
2. **Checking all 23 repos against GitHub takes about half a second.** The command itself takes
   [8–10 seconds](#why-it-is-sometimes-slow). A prompt would cost you more time than the fix.
3. **So [check on every run](#how-each-repo-is-confirmed), fetch only what moved, and never ask.** If a repo can't be
   checked, [mark its count](#what-you-see) instead of showing a low number as if it were true.
4. **End with [the runtime, split into three parts](#timer),** so a slow run also tells you what was slow.

This needs [one plan](#notes-for-the-planner), not an epic, and no sase-core change.

*Consolidated research for sase-255 · 26 December 2026 · measured on athena unless noted*

## What goes wrong today

### The count reads the wrong branch

A clone holds two pointers that matter here. `HEAD` is your checked-out branch and moves when you pull.
`origin/master` (or `origin/main`) moves whenever anything fetches. The report should count from the second.

The code (`src/sase/stats/project/request.py:182`) tries `origin/HEAD`, an optional alias for the remote's default
branch, and then falls straight back to `HEAD`. When the alias is missing, you get whatever you last pulled.

| At 17:15 today, last 7 days | Commits |
| --- | ---: |
| What the command reported | 776 |
| Already on this machine, on the remote's branch | 780 |
| True total | higher: GitHub had commits this machine lacked in 4 repos (`sase`, `bob-cli`, `sase-bob`, `fleet`) |

The gap was much larger shortly before you filed the task. Researcher cld replayed the git logs to 16:37 and got 594
reported against 788 on disk. `bob-plugins` and `bob-mac-capture` showed 0 commits instead of 105 and 85. You pulled
both a minute or two later.

### Related defects

Three more defects surround that one:

- **`-F` doesn't fix it.** It updates `origin/master`, then the count still reads `HEAD`. In my test clone, `-F`
  finished, the remote branch had 5 commits, and the rule still counted 2.
- **The freshness note is misleading.** "Refs fetched just now" reports the *newest* fetch across all repos, including
  background-synced plan and bead stores. Your code repos were typically 8 hours old.
- **Refs go stale within minutes,** because agents push all day.

[The fetch-and-count diagram](#figure-fetch-count-source) follows the same `-F` fetch down today's branch choice and the
proposed one, showing where two commits become five.

<div id="figure-fetch-count-source">

```mermaid
---
title: "Why can -F count only 2 of 5 commits?"
accTitle: "Counting after a fetch when origin/HEAD is missing"
accDescr: "In the test clone, the checkout had two commits and the fetched branch had five. Today's fallback counts the checkout. The proposed rule counts the remote default branch."
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 28
    wrappingWidth: 255
---
flowchart TD
  subgraph FIX["Proposed"]
    direction TB
    D["`**Fetch with -F**<br/>Update origin/master`"]
    E["`**Read origin/master**<br/>Remote default branch`"]
    F["`**Expected count**<br/>5 commits`"]
    D -.->|"No origin/HEAD alias"| E
    E -.-> F
  end
  subgraph NOW["Today"]
    direction TB
    A["`**Fetch with -F**<br/>Update origin/master`"]
    B["`**Read HEAD**<br/>Checked-out branch`"]
    C["`**Reported count**<br/>2 commits`"]
    A -->|"No origin/HEAD alias"| B
    B --> C
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class A,D focus
  class B,C risk
  class E,F outcome
  class D,E,F proposed
  style NOW fill:none,stroke:#C0392B
  style FIX fill:none,stroke:#2E7D4F
```

_In the test clone, the proposed fix would count all five commits on `origin/master` while the checkout stays at two._

</div>

## Is the plan a good idea?

### Why there is no prompt

The goal is right. The prompt isn't, for four reasons:

- To know whether to ask, the command must already contact every repo. What remains is a fetch of about a second.
- The answer is always yes. A question with one sensible answer is only a delay.
- Nothing needs your consent. The fetch updates `origin/*` and never touches your files, branches, or checkout.
- A prompt can't work in pipes, `-j`, cron, or agent runs, so those would stay wrong.

A prompt would make sense if the fix had to pull your checkouts. It doesn't.

### Changes to your requirements

| | Requirement | Why |
| --- | --- | --- |
| **Changed** | No prompt. Check automatically on every run. | Zero keypresses, and it works everywhere. |
| **Changed** | "Always true" becomes "confirmed against origin, or visibly marked". | Nothing can be confirmed offline. |
| **Extended** | The runtime shows its three parts, and also appears in Markdown and JSON. | A bare total only confirms it was slow. |
| **Added** | Count the right branch when the alias is missing. | This is the main fix. The TUI gets it too. |
| **Added** | `-N/--no-fetch` skips the network. | Same flag as `sase stitch list`. |
| **Added** | Replace the misleading freshness note. | It hid this bug. |
| **Unchanged** | "Commits" means all commits on the remote's default branch, by any author. | Unpushed work still doesn't count. |

This reverses the October design's offline-by-default choice, made to be "predictable and safe for agents". No
decision record fixes it. Time limits and `-N` keep that safety.

## Recommended design

### What you see

Numbers below are illustrative. **On a normal run**, the report ends with two lines:

```text
✓ Commits match origin · 23 repos checked · new commits in sase, fleet
Took 8.4s · setup 2.6s · check 1.1s · measure 4.7s
```

If nothing was new, the first line stops after "checked".

**When a repo can't be checked,** the number itself changes, so even a screenshot is honest. The `≥` appears on the
headline, the total, and that repo's and project's rows:

```text
│ OUTPUT   ≥776 commits · 98% by agents · …

⚠ Commit counts may be low · fleet not checked (timed out) · last checked 9 h ago
  Run again, or use -F to wait longer
Took 12.6s · setup 2.6s · check 5.3s · measure 4.7s
```

**Offline** gets one line, not 23 errors. **With `-N`** the line is neutral and nothing is marked, because you chose it:

```text
⚠ Offline · counts come from local copies, last checked 9 h ago
Not checked (-N) · counts come from local copies, last checked 9 h ago
```

**While it runs,** the existing delayed spinner names the step on stderr: `Checking 23 repos · 17 done`, then
`Measuring 13 projects`. It clears itself, and stays silent when stderr isn't a terminal.

Style rules:

- These lines go last, below the `Issues:` paragraph, which held 22 messages when I ran it.
- Green, amber, and dim support the words but never replace them. ASCII fallbacks are `OK`, `!`, and `>=`.
- Under 80 columns, show only `Took 8.4s`.

### How each repo is confirmed

```mermaid
---
title: "How is each repo's commit count confirmed?"
accTitle: "Per-repo check before counting commits"
accDescr: "Each repo's origin is asked for its newest default-branch commit. If it is already here the count is confirmed, if not that one branch is fetched, and anything that cannot be confirmed is counted from the local copy and marked."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 34
    wrappingWidth: 240
---
flowchart TD
  ASK["`**Ask origin**<br/>newest default-branch commit?`"]
  Q1{{"`**Did origin answer?**`"}}
  Q2{{"`**Already on this machine?**`"}}
  FETCH["`**Fetch that branch**<br/>checkout is never touched`"]
  Q3{{"`**Is it here now?**`"}}
  OK["`**Confirmed count**<br/>shown as 395`"]
  LOW["`**Local copy counted**<br/>shown as ≥395, repo named`"]
  ASK --> Q1
  Q1 -->|yes| Q2
  Q1 -->|no| LOW
  Q2 -->|yes| OK
  Q2 -->|no| FETCH
  FETCH --> Q3
  Q3 -->|yes| OK
  Q3 -->|no| LOW
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class ASK,FETCH focus
  class Q1,Q2,Q3 decision
  class OK,LOW outcome
  class LOW proposed
```

*A count is plain only when the remote's newest commit is on this machine. Every other path marks it.*

For each distinct clone, all in parallel (up to 24 at once), after one shared setup pass:

1. **Ask.** `git ls-remote --symref origin HEAD` returns the default branch's name and newest commit in one round trip.
   Accept only the line whose ref is exactly `HEAD`. Limit: 5 seconds.
2. **Compare** with `refs/remotes/origin/<branch>`. If that ref already contains the commit, skip the fetch.
3. **Fetch** only that branch, with a 30-second limit:

   ```sh
   git fetch --quiet --no-tags --no-write-fetch-head --no-auto-maintenance --no-recurse-submodules \
     origin +refs/heads/<branch>:refs/remotes/origin/<branch>
   ```

4. **Measure** `refs/remotes/origin/<branch>` as the only candidate.
5. **Confirm from the result.** Core already returns the commit it measured. The count is confirmed when that commit
   equals or contains the one from step 1.

**Never judge the fetch by its exit code.** When I raced eight of these fetches, seven exited 1 although the branch was
correct. Background jobs fetch these clones all day, so collisions will happen.

In the same test, `HEAD`, branches, tags, the index, dirty files, and `FETCH_HEAD` were all unchanged.

When a check fails, and for `-N` and the TUI, use `origin/HEAD` → `origin/master` → `origin/main` → `HEAD`. That is the
order `get_default_branch` already uses in `workspace_provider/_utils_git.py`.

### Flags

| Flag | Behavior |
| --- | --- |
| *(none)* | Check every repo and fetch what moved. |
| `-F`, `--fetch` | Fetch every repo even if it looks current, and wait up to 30 s for each answer. |
| `-N`, `--no-fetch` | No network at all. Can't be combined with `-F`. |

A failed check still exits 0, because the report is useful. Scripts should read the JSON status. This needs no
feature flag: `-N` is a permanent user choice, which the flag policy excludes.

### JSON output

Add two blocks beside `data`, never inside it. A test requires `data` to match the TUI's payload.

```json
"freshness": {
  "status": "confirmed",
  "repos": [
    {"repo": "fleet", "branch": "main", "status": "updated",
     "remote_commit": "35e3b60…", "counted_commit": "35e3b60…", "reason": null}
  ]
},
"timing": {"total_seconds": 8.4, "setup_seconds": 2.6, "check_seconds": 1.1, "measure_seconds": 4.7}
```

The overall `status` is `confirmed`, `partial`, `offline`, or `skipped`. Counts stay plain integers.

### Timer

Start from the stamp the CLI already takes at launch (`footprint/_cli.py`, `started_ns`), not from the handler. About
0.65 s passes before the handler runs, and you wait for that too. "Setup" is everything before the check and "measure"
is everything after it, so the parts always add up. Reuse `format_duration` in `stats/render/primitives.py`.

### The last-checked age

**The reports missed one trap here.** The [fetch above](#how-each-repo-is-confirmed) deliberately leaves `FETCH_HEAD`
alone, but the "fetched N ago" age is read from that file. Left as is, `-N` would say "9 h ago" right after a successful
check. Record each confirmed check in the existing fetch cache (`src/sase/vcs_log/fetch_cache.py`), and take the age from
the *oldest* code repo there. Fall back to `FETCH_HEAD` when there is no entry. Write all entries at once, because the
current helper rewrites the whole file for each repo. [The last-checked-time diagram](#figure-last-checked-time) traces
the order: a cached time or `FETCH_HEAD` fallback for each code repo, then the oldest of them as the age `-N` would show.

<div id="figure-last-checked-time">

```mermaid
---
title: "Which check would set the age shown by -N?"
accTitle: "Proposed source of the last checked time"
accDescr: "Save confirmed checks together. On a later run with network checks disabled, use the cached time or fall back to FETCH_HEAD for each code repo. Show the oldest time across the code repos."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 26
    wrappingWidth: 250
---
flowchart TD
  WRITE["`**Online check**<br/>Save confirmed times together`"]
  CACHE{{"`**Time cached for this repo?**`"}}
  HIT["`**Fetch cache**<br/>Use confirmed check time`"]
  MISS["`**Fallback**<br/>Use FETCH_HEAD time`"]
  AGE["`**Last checked**<br/>Oldest time across code repos`"]
  WRITE -.->|"Later with -N<br/>For each code repo"| CACHE
  CACHE -.->|Yes| HIT
  CACHE -.->|No| MISS
  HIT -.-> AGE
  MISS -.-> AGE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class WRITE,HIT,MISS focus
  class CACHE decision
  class AGE outcome
  class WRITE,CACHE,HIT,MISS,AGE proposed
```

_The oldest check among code repos sets the displayed age, with `FETCH_HEAD` supplying the time only where a cache entry is missing._

</div>

## Why it is sometimes slow

| Step | Time |
| --- | ---: |
| Setup: find projects and repos | 2.0–2.2 s |
| Check 23 repos, nothing fetched | 0.45–0.84 s |
| Measure, warm cache (5 runs) | 6.0–7.9 s |
| **Measure, empty cache** | **40.4 s** |

Two runs today took 26 and 30 seconds. A partly discarded cache is the likely reason, though I haven't proved it. Core
throws away a repo's cached results whenever its `FETCH_HEAD` file is touched, even if nothing changed. Background
syncs had touched 31 of 48 record repos and all 12 plan stores in the previous five minutes.

That is a separate sase-core fix, now [filed as sase-256](#filed-separately). **I would do it right after this one,**
since it probably does the most for speed. The new [runtime line](#timer) will show whether it worked.

## Where the reports disagreed

| Question | Decision | Reason |
| --- | --- | --- |
| Update `origin/<branch>`, or count a bare commit ID and leave refs alone (cdx)? | **Update it**, then confirm by commit ID | Otherwise the TUI and `-N` would still show the old, lower number after a correct run. |
| Skip the check for 60 seconds after a fetch (grk)? | **No** | It saves half a second and can miss the push you are checking for. |
| Count unpushed local commits (grk)? | **No** | Totals would differ by machine. None of the 23 repos has any today. |
| `≥` (cld), or a neutral `!` in case history was rewritten (cdx)? | **`≥`** | The reflogs of these 23 branches show no forced updates in 3,920 entries. The report already uses `≥` for partial history. |
| One 8-second limit for everything (cld)? | **No, limit each step** | Git can't resume a killed fetch. A clone far behind would fail on every run and never catch up. |
| Also create the missing `origin/HEAD` alias (gem)? | **No** | The new fallback order makes it unnecessary. |
| Change sase-core in this plan (cdx, gem)? | **No** | Core already accepts the branch and returns the measured commit. |
| 23 code repos, or 25 (gem)? | **23** | `roost` and `sase-bob` each belong to two projects. |

## Confidence

- **High:** the cause, `-F` not helping, the [misleading exit codes](#how-each-repo-is-confirmed), and the check time. I
  reproduced or measured each.
- **Medium:** the [594 against 788 figure](#the-count-reads-the-wrong-branch). It is cld's reconstruction and treats
  commit time as push time.
- **Medium:** fetch time. Two researchers estimated 0.6–1.2 s for the few repos that move. I didn't fetch into your
  clones.
- **Unknown:** your Mac and apollo, which nobody measured.

## Open questions and defaults

| Question | Default |
| --- | --- |
| Is network access on every plain run acceptable, including runs by agents? | Yes. `-N` opts out. |
| What about disabled projects? | Check any that have a clone, but report only on projects shown. |
| What about a repo with no `origin`? | Count its local branch, unmarked, and leave it out of "repos checked". |
| Should the TUI also check when the Projects tab opens? | Not now. Consider it once the CLI version has settled. |
| Should Markdown repeat both closing lines? | Yes, as plain text after the "Generated by" credit. |

## Notes for the planner

### What changes where

| Change | Where |
| --- | --- |
| Fallback branch order | `src/sase/stats/project/request.py:182` |
| Check and fetch, with no UI code | new `src/sase/stats/project/refresh.py`, replacing `_fetch_code_repos` |
| One setup pass shared by check and measure (`-F` does it twice today) | `load_project_stats` accepts a prepared request |
| `-N`, spinner steps, timer | `src/sase/main/parser_stats.py`, `stats_handler_project.py` |
| Closing lines and `≥` | `src/sase/stats/render/` (`legend.py`, `card.py`, `tables.py`, `repos.py`, `markdown*.py`) |
| `freshness`, `timing` | `src/sase/stats/envelope.py` |

**Reuse** `non_interactive_git_env` and the current scrubbed git environment. If an older git rejects
`--no-write-fetch-head`, retry without it, as `_git_query_ops.py` does.

### Order of work

1. The branch order and its test.
2. Check, closing line, and `-N`.
3. The timer.

Step 1 is a few lines and can ship alone.

### Test churn

**Expect test churn.** The old freshness note appears in 44 of 47 files under `tests/stats/golden/render`. The help
goldens, the CLI-only option list in `registry.py`, and `docs/reference/tui/machines-and-tools.md` also change.
`docs/reference/cli/stats.md` is generated by `just fix`.

### TUI behavior

**The TUI stays offline.** It gets the branch fix through the shared request. Its footer should stop suggesting `-F`,
which does nothing there.

### Tests that matter

1. No `origin/HEAD`, checkout behind the remote branch: counts the remote branch. **This is the regression test.**
2. Remote ahead of this machine: one fetch, correct count, repo named.
3. Fetch exits 1 but the commit is present: confirmed.
4. One remote hangs: the run finishes in time, `≥` appears, and the other repos stay confirmed.
5. All remotes fail: one offline line, exit 0.
6. `HEAD`, local branches, index, files, and `FETCH_HEAD` never change.
7. `-N` and the TUI start no network command.
8. `-j` prints one valid JSON object, and `data` is unchanged.
9. A branch name containing a slash works.

## How to check the result

Push a commit from another machine, then run `sase stats project`. The commit should be counted with no prompt, and
the last line should be the runtime. To compare exact numbers, use a fixed range, because the 7-day window slides:

```sh
sase stats project -p bob-cli -r 2026-12-20..2026-12-25 -g repo
git -C ~/projects/github/bobs-org/bob-plugins log --oneline \
  --since='2026-12-20 00:00:00' --until='2026-12-25 23:59:59' origin/master | wc -l
```

I ran this today and both gave 88.

## Filed separately

- **sase-256:** cached results are discarded when nothing changed ([the speed problem above](#why-it-is-sometimes-slow)).
- **sase-257:** plan counts have the same stale-branch bug, inside sase-core.
- **sase-258:** 18 of the 22 `Issues:` messages are false alarms about attachment stores, and all use raw project keys.

## Sources

Independent reports, in this directory:
[cdx](stats_project_confirmed_commit_counts__cdx.md) (commit-ID proof, cache experiment),
[cld](stats_project_confirmed_commit_counts__cld.md) (reconstruction, wording of the closing lines),
[grk](stats_project_confirmed_commit_counts__grk.md) (per-repo survey, `stitch list` precedent),
[gem](stats_project_confirmed_commit_counts__gem.md) (time breakdown, one-key prompt design if you still want one).

Git behavior: [git-ls-remote](https://git-scm.com/docs/git-ls-remote), [git-fetch](https://git-scm.com/docs/git-fetch).
Earlier design: `research:202610/project_stats_cli_design/project_stats_cli_design__final.md`.
