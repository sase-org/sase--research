# Making `sase stats project` show the true commit count

*Researcher cld · 2026-12-26 · for bead sase-255 · measured on athena (git 2.47.3, load average 23–32)*

## Short answer

**Fixing this is a good idea. The prompt is not.** The right number of keypresses is zero.

1. **The main cause is a bug, not missing syncs.** For 14 of your 23 code repos, the command counts whatever the
   local checkout last pulled. It ignores newer commits that git has already downloaded. `-F` does not fix this.
2. **Checking all 23 repos against GitHub takes about half a second** when done in parallel. A prompt would cost you
   more time than the fix does.
3. **So check every time, fetch only what moved, and never ask.** If a repo can't be checked, say so next to the
   number instead of showing a low count as if it were true.
4. **Show the runtime, split by phase.** Counting commits is about 1 s of the run. Most of the rest is matching commits
   to agents and models.

## What went wrong today

Git keeps two relevant pointers in a clone: your checked-out branch (`HEAD`), which moves when you pull, and
`origin/master`, which moves when anything fetches. The report should count from the second one.

`src/sase/stats/project/request.py:182` tries `refs/remotes/origin/HEAD` first, then falls straight through to `HEAD`.
`origin/HEAD` is a small alias for "the remote's default branch". It is missing in 14 of the 23 code repos, so those
are counted from the local checkout.

I replayed the reflogs to see what the report would have shown at 16:37, just before you pulled `bob-mac-capture`
(16:38:10) and `bob-plugins` (16:38:50). The bead was filed at 16:45.

| Repo (last 7 days)            | Would have shown | Already on disk in `origin/*` |
| ----------------------------- | ---------------: | ----------------------------: |
| bob-plugins                   |                0 |                           105 |
| bob-mac-capture               |                0 |                            85 |
| body, cash, dev, love (total) |                5 |                             9 |
| **All 23 repos**              |          **594** |                       **788** |

Those two checkouts had not moved since Dec 6 and Dec 3, while background fetches kept their `origin/master` current. The
report was missing 25% of your commits, and none of them needed a sync. Over the past week, sampled hourly, the
median undercount was 196 commits, and no hour was exactly right. (The replay treats commit time as push time.)

### Four defects

| # | Defect | Evidence |
| - | ------ | -------- |
| 1 | **Wrong branch counted** when `origin/HEAD` is missing. | 14 of 23 code repos. Four are still low right now. Adding the missing fallback alone moved core's total from 780 to 784. |
| 2 | **`-F` can't repair it.** It updates `origin/master`, then the count still reads `HEAD`. | Reproduced in a sandbox with the exact `-F` command: the count stayed at 2 while `origin/master` had 3. Git 2.48+ creates a missing `origin/HEAD` during fetch ([config docs][gitcfg], [release notes][git248]). Athena has 2.47.3, so `-F` can behave differently per machine. |
| 3 | **The freshness stamp hides the problem.** "refs fetched 16:55" is the *newest* fetch across all repos, sidecars included. | `fetched_at()` in `src/sase/stats/render/_text.py:326` returns `max(stamps)`. At that moment 12 of the 23 code repos had last been fetched about 8 hours earlier. |
| 4 | **Some refs really are stale.** | `sase` and `fleet` were each missing 1 commit that only a fetch could bring in (true total: 786). |

The October CLI design already specified "`origin/HEAD`, else the provider's default branch"
(`research:202610/project_stats_cli_design/project_stats_cli_design__final.md`, "Pick the ref"). The "else" half was
not built.

## Critique of the plan

**"Prompt if one or more repos need to be synced" — I'd drop this.**

- To know whether to ask, the command must contact every remote. After that, the remaining work is a sub-second fetch
  of the few repos that moved.
- The answer is always yes. A question with one sensible answer is a delay, not a choice.
- Nothing here needs consent. The fetch updates `origin/*` only. It never pulls, merges, or touches files or branches.
- A prompt can't work in pipes, `-j`, cron, or agent runs, so those would stay wrong.

A prompt would make sense if fixing the count meant pulling your checkouts. It doesn't.

**"Always shows the true number" — not achievable offline, so the promise needs a second half.** The report should
either be verified or visibly say it isn't.

**"Show the runtime" — good, but a bare total only confirms that it was slow.** Naming the phases shows where the time
goes at no extra cost.

**This reverses an earlier choice.** The October design picked offline-by-default because it is "predictable and safe
for agents". I found no decision record that fixes it. A hard time limit and `-N` keep that safety, and the default
has now shown its cost.

## Requirement changes I recommend

| Status | Requirement |
| ------ | ----------- |
| **Changed** | No prompt. Check automatically, every run. |
| **Changed** | "Always true" becomes "verified against origin, or clearly marked as possibly low". |
| **Extended** | Runtime also shows its phases, and appears in Markdown and JSON as well. |
| **Added** | Fix which branch is counted. This is the main fix, and it helps the TUI too. |
| **Added** | Replace the misleading "refs fetched" stamp. |
| **Added** | `-N/--no-fetch` to skip the network, matching `sase stitch list`. |
| **Unchanged** | "Commits" still means commits on the default branch. Unpushed local commits stop counting in the 14 affected repos, which matches the documented definition. |

## Options compared

| Option | Correct? | Keypresses | Added time | Verdict |
| ------ | -------- | ---------: | ---------- | ------- |
| Prompt when stale | Only if you say yes, and only in a terminal | 1+ | Check, plus you | Reject |
| Fix the branch only, stay offline | Up to the last fetch | 0 | None | Necessary, not sufficient |
| Fetch everything, one repo at a time (today's `-F`, made default) | Not without the branch fix | 0 | ~10 s of network time, plus a second ~2 s setup pass | Reject |
| Reuse a 60 s freshness window, like `stitch list` | Up to 60 s behind | 0 | Usually none | Reject: saves half a second, breaks "always" |
| Background job keeps refs fresh | Up to one interval behind | 0 | None | Doesn't prove anything at report time |
| Ask GitHub's API for counts | Yes | 0 | Small | GitHub-only, and can't attribute models |
| **Check all in parallel, fetch what moved** | **Yes, and proven per repo** | **0** | **~0.5–1.5 s** | **Recommend** |

Measured check time for 23 repos: 1.33 s with 8 workers, 0.88 s with 16, 0.47 s with 24. The two single-branch
fetches needed took 0.7 s and 1.2 s and can overlap.

## Where the time goes

A full run took 29.6 s the first time and about 9–10 s on later runs, on a busy machine.

| Work (warm, `output` facet only) | Time |
| -------------------------------- | ---: |
| Matching commits to agents and models | ~3.9 s |
| Plans and record repos | ~2.0 s |
| **Counting commits** | **~0.9 s** |

Finding the projects and repos takes another 1.8–3.4 s before any of this. Two traps follow:

- **`-F` does that setup twice today**: once to find repos to fetch, once to measure. The new check must reuse one
  setup pass, or it will cost ~2–3 s instead of ~0.5 s.
- **Any normal `git fetch` discards that repo's cached history**, even when nothing is new, because the cache compares
  the `FETCH_HEAD` timestamp (`project_stats/cache.rs:68` in sase-core). This is a small cost: 0.24 s became 0.54 s for
  your two largest histories. Fetching with `--no-write-fetch-head` avoids it.

I did not explain the 29.6 s outlier. The phase timings are how you would catch the next one.

## Recommended solution

### What you see

**Normal run.** The last two lines of the report:

```text
✓ Matches origin · 23 repos checked · new commits in sase +1, fleet +1
Took 9.3s · setup 1.9s · check 0.9s · measure 6.5s
```

If nothing was new, the first line is just `✓ Matches origin · 23 repos checked`.

**One repo can't be checked.** The number itself changes, so a screenshot can't mislead. A stale count can only be too
low (barring rewritten history), so `≥` is accurate. It also appears on that project's row.

```text
│ OUTPUT   ≥ 785 commits · 98% by agents · …

⚠ Counts may be low · 1 of 23 repos not checked: fleet (timed out, last fetched 9h ago)
  Run again with -F to wait longer
Took 16.4s · setup 1.9s · check 8.0s · measure 6.5s
```

**Offline.** One line, not 23 errors:

```text
⚠ Offline · counts come from local copies, the oldest fetched 9h ago (sase-nvim)
```

**While it runs**, a spinner on stderr names the phase: `Checking 23 repos · 17 done`, then
`Measuring 13 projects · 4s`. It clears itself and stays silent when stderr is not a terminal.

Design rules:

- The verdict goes last, on its own line. Today a failure would be buried in the `Issues:` paragraph, which currently
  holds 22 unrelated messages.
- Green, yellow, and dim carry the state, but `✓`, `⚠`, and the words carry it without color. ASCII fallbacks are `OK`,
  `!`, and `>=`.
- Remove "(-F to refresh)". There is nothing left to remember to do.

### Flags

| Flag | Behavior |
| ---- | -------- |
| *(none)* | Check every repo and fetch what moved. Stop waiting after 8 s in total. |
| `-F`, `--fetch` | Same, but wait up to 30 s per repo. Existing scripts keep working. |
| `-N`, `--no-fetch` | No network. Prints `Not checked (-N)` with the age of the oldest copy. |

The exit code stays 0 when a check fails, because the report is still useful. Scripts should read the JSON status. I
would not add a feature flag: `-N` is a permanent user choice, which the flag policy says should not be a flag.

### How the check works

For each code repo, in parallel (up to 24 at once), after one shared setup pass:

1. Run `git ls-remote --symref origin HEAD`. One round trip returns the default branch name and its newest commit ID.
2. If `refs/remotes/origin/<branch>` already equals that ID, the repo is verified. No fetch.
3. Otherwise fetch only that branch:
   `git fetch --quiet --no-tags --no-write-fetch-head --no-auto-maintenance origin +refs/heads/<b>:refs/remotes/origin/<b>`
4. **Decide success by comparing commit IDs, not by exit code.** In a sandbox, 5 of 6 simultaneous fetches exited 1
   with "cannot lock ref" although the ref was already correct. Background jobs fetch these clones through the day, so
   collisions are likely. A ref that is *newer* than step 1's ID also counts as verified.
5. Measure `refs/remotes/origin/<branch>` using the branch name from step 1.

Offline and `-N` runs use the order `origin/HEAD` → `origin/master` → `origin/main` → `HEAD`, matching the existing
default-branch helper. `HEAD` then applies only to repos with no usable remote branch. All 14 affected code repos have
exactly one of `master` or `main`, so this order is unambiguous today.

Drop `--prune` from the current fetch. A stats command should not delete branch pointers.

### JSON

Add two top-level blocks beside `data`. Keep them out of `data`, because a test requires `data` to match the TUI's
payload.

```json
"freshness": {
  "status": "verified",
  "mode": "auto",
  "repos_checked": 23,
  "updated": [{"repo": "sase", "new_commits": 1}],
  "unverified": []
},
"timing": {"total_seconds": 9.3, "setup_seconds": 1.9, "check_seconds": 0.9, "measure_seconds": 6.5}
```

`status` is `verified`, `partial`, `offline`, or `skipped`. Counts stay plain integers.

### Where the code goes

| Change | Place |
| ------ | ----- |
| Fallback order | `src/sase/stats/project/request.py:182` |
| Check and fetch, free of any UI code so the TUI can reuse it | new `src/sase/stats/project/refresh.py`, replacing `_fetch_code_repos` in the CLI handler |
| One setup pass, shared by check and measure | `load_project_stats` accepts a prepared request |
| Timer, spinner phases, `-N` | `src/sase/main/stats_handler_project.py`, `parser_stats.py` |
| Verdict and runtime lines, `≥` marker | `src/sase/stats/render/legend.py`, `card.py`, `tables.py`, `markdown*.py` |
| `freshness` and `timing` | `src/sase/stats/envelope.py` |

No sase-core change is needed, so there is no revision pin to move. Network git already lives on the Python side, and I
found no fetch code in sase-core. Expect edits to the footer golden files, the generated CLI docs, and the registry's
list of CLI-only options.

The timer should use a monotonic clock, start when the handler starts, and print after the report renders. That misses
about 0.2 s of Python startup, which is not worth the plumbing.

### Tests that matter

1. `origin/HEAD` missing and checkout behind `origin/master`: counts `origin/master`. **This is the regression test.**
2. Remote ahead of the local ref: one fetch, correct count, `+N` shown.
3. Fetch exits 1 but the ref is correct: verified.
4. One remote hangs: finishes within the limit, `≥` shown, other repos still verified.
5. All remotes fail: one offline line, exit 0.
6. The check never changes `HEAD`, local branches, the index, or files.
7. `-N` starts no network command. `-j` prints valid JSON with nothing else on stdout.

### Order of work

Do this as one plan rather than an epic: (1) the branch fix and its test, (2) check, verdict, and `-N`, (3) timing.
Step 1 is a few lines and would have restored 194 of today's missing commits, so it can ship alone if the rest stalls.

### Leave for follow-up tasks

- **Plan counts have the same bug.** sase-core reads plan stores from `HEAD` (`project_stats/plans.rs:448`). One of 12
  plan stores was behind its remote when I checked. This needs a core change.
- **The TUI never checks remotes.** It gets the branch fix for free. A check when the Projects view opens would close
  the gap, but should not run on its 30 s refresh.
- **Speed.** Agent and model matching is the largest part of the `output` pass I measured.
- **Issues noise.** The attachment-repo messages drown out real problems.

### How to check the result

Compare a fixed range, not `7d`. The 7-day window slides, and I watched the total fall from 781 to 777 in a few minutes
as old commits aged out.

```bash
sase stats project -r 2026-12-19..2026-12-26 -g repo
git -C ~/projects/github/bobs-org/bob-plugins fetch origin
git -C ~/projects/github/bobs-org/bob-plugins log --oneline \
  --since='2026-12-19 00:00' --until='2026-12-26 23:59:59' origin/master | wc -l
```

**Until it ships:** running `git remote set-head origin -a` once in each affected clone creates the missing alias, and
`-F` then works. I tested this in a sandbox only and changed none of your clones.

## Confidence and limits

- **High:** the cause, the 594 vs 788 reconstruction, `-F` not helping, and the exit-code race. All were measured or
  reproduced.
- **Medium:** timings. They come from one busy machine on a good network. The parallel check was run once per worker
  count.
- **Not measured:** your Mac. With fewer background fetches there, defect 4 may matter more than it does on athena.

[gitcfg]: https://sources.debian.org/src/git/1%3A2.50.1-0.1/Documentation/config/remote.adoc
[git248]: https://www.kernel.org/pub/software/scm/git/docs/RelNotes/2.48.0.adoc
