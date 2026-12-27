# The sase release train: ship 0.20.0 from a frozen commit, then automate that

Research report (cld) · 2026-12-27, evidence through about 23:00 UTC · bead `sase-264`

> **Question:** What is the best way to implement the sase release train? Is it a good idea, and what should change about
> the request?

## Short answer

- **The train already exists.** `release.yml`, a sealed-candidate tool and a release steward landed in October
  (`sase-1n6`). It has never published anything. PyPI is still on 0.18.1 from Oct 25, and 1,469 commits are unreleased.
- **One design choice keeps it stuck.** It releases by merging a PR into `master`, so every push to `master` makes the
  release out of date. Freezing one commit fixes that. No agent holds, PR-only mode or permanent second branch are needed.
- **A frozen 0.20.0 candidate exists right now:** `11db3e2829`, the head of release PR 327. It can be rehearsed, tagged
  and published with no code changes.
- **Check one thing first.** PyPI must trust `release.yml` as a publisher for `sase`. I found no proof that it does, and
  only Bryan can see that setting.
- **Then automate the same steps** in a small script, use it for a second release, and only then let the steward run it.

**Recommended:** ship 0.20.0 from `11db3e2829` first. Build second.

## What is really in the way

| Finding | Evidence |
| --- | --- |
| The train has never published | All 14 runs since `release.yml` was added on Oct 19 ended red. The v0.19.0 run failed at `stash`, which was repaired later in `a5e4b812ca` |
| It can qualify a release | Rehearsal [50231485257](https://github.com/sase-org/sase/actions/runs/50231485257) (Dec 18) passed every blocking check in 87 minutes. Only the advisory screenshot job was red |
| `master` does not hold still | The steward treats any new `master` commit as a stale PR and asks for a refresh (`release_steward/policy.rs:915`). An earlier report found only 21% of moments are followed by 90 quiet minutes |
| Holding agents did not work | Today's hold still needed a second `sase-core` release, because one landing moved the core pin after 0.47.3 was cut |
| Nobody owns 0.20.0 now | Bryan canceled `sase-1zz` and `sase-23j` at 17:00 UTC today. No holds are active. `sase-1n6.11.4` ("First steward release") is still marked in progress |
| Merging is switched off | `RELEASE_STEWARD_MERGE_ENABLED` is not set, so the steward can never merge by itself |

## The candidate that exists now

release-please builds its PR as a version bump on top of one `master` commit. That is already a frozen candidate. It
only stops being one when we insist on merging it into a `master` that has moved.

| Check on `11db3e2829` | Result |
| --- | --- |
| Version | 0.20.0 |
| Based on | `314a642d83`, where [Master Gate](https://github.com/sase-org/sase/actions/runs/52157945373) is green |
| Core | Pins `sase-core-rs==0.47.4`, which is on PyPI and contains the required source commit `11490581e7` |
| Required PR checks | All three green |
| Left out | Three newer `master` commits |
| Not yet proven | Full CI has not run on it. The commit just before its base, `cb7574264a`, failed one test of about 72,000 (`test_waiter_prints_counts_then_the_grant_and_records_the_wait`), which looks like a timing flake but is not confirmed |

**This is perishable.** `master` has already moved to a core pin that is not in 0.47.4, and the next `publish.yml` run
will rewrite the PR branch. Pushing a branch at that commit preserves it.

If it is lost or fails for a real reason, wait for the next PR head whose checks are green. At least one appeared on 24
of the last 30 days.

## Is this a good idea?

**Yes, but the request should be narrower than "implement the release train".** Two epics and their follow-ups already
built and repaired it, and nothing shipped. More machinery before the first release would repeat that.

| Approach | Stops the freeze? | Work before 0.20.0 | Verdict |
| --- | --- | --- | --- |
| Merge the PR into a quiet `master` (today) | No | None, but needs luck or holds | Stop |
| PR-only mode with a merge queue | No | Very large | Separate project, for broken commits |
| Permanent `release` or `dev` branch | Yes | Medium: release-please, metadata sync and steward all need retargeting | Works, but more than needed |
| Nightly release agent | Only with a frozen commit | Medium | Useful later for repairs, not for the normal path |
| Replace release-please with a bob-cli style cut | Yes | Large | Not worth it now |
| **Tag the PR's own head, then copy the bump back** | **Yes** | **None** | **Do this** |

The last row is bob-cli's idea (tag the tested commit, let `master` move on) using the commit release-please already
makes.

### One correction to today's earlier reports

Both follow-up reports say to **merge** the version bump back into `master`. With release-please that silently loses
changelog entries.

release-please reads commits newest first and stops at the release tag. After a merge, commits that landed while the
release was running sort *behind* the tag, so it never sees them. I reproduced this in a scratch repo:

| How the bump returns to `master` | What the next release sees |
| --- | --- |
| Merge | Misses both commits that landed during the release, **including a breaking `feat!`**, so the version could be wrong too |
| Merge, plus `last-release-sha` | Same loss |
| Copy as a normal commit | Lists everything new, but repeats already released commits |
| **Copy, plus `last-release-sha` set to the frozen base** | **Exactly the right list** |

So copy the bump, do not merge it, and set `last-release-sha` in the same commit. bob-cli can merge safely because it
uses release-plz, which follows history differently.

## Changes I would make to the requirements

1. **"Implement the train" becomes "ship once, then automate".** The first release is the acceptance test, not the last
   step.
2. **Weekly, not daily, for now.** The docs say daily. `sase-core-rs` has about 2.0 GB left of its 10 GiB on PyPI, and
   each release is about 130 MB, so roughly 15 releases remain. It has been publishing about once a day. Every sase
   release also pins one exact core version, which can then never be deleted.
3. **Approve the publish, not the merge.** A frozen release can wait overnight for a yes. Today's merge approval expires
   with the next push.
4. **Rehearse the first release only.** The tag run repeats every rehearsal check before it uploads. Later releases can
   skip the rehearsal and save about 90 minutes.
5. **A burned version number is acceptable.** If 0.20.0 fails at its tag, 0.20.1 on PyPI should count as done.
6. **PR-only mode is not a prerequisite.** It solves broken commits on `master`, which is a different problem.

## Risks to handle

| Risk | What to do |
| --- | --- |
| **PyPI may not trust `release.yml`.** PyPI matches publishers by workflow filename, and its provenance records show all 31 sase versions came from `publish.yml`. Uploads moved to `release.yml` in October. The bead note calling the PyPI side done inferred it from the workflow file, not from PyPI | Bryan checks PyPI → `sase` → Publishing for `sase-org/sase`, `release.yml`, environment `pypi`. If it is missed, the upload fails with `invalid-publisher`, nothing is published, and `mode=resume` finishes after the fix |
| **`stash`, upload and `confirm` have never succeeded** | Supervise the first release. Rehearsals skip these steps, so a green rehearsal does not prove them |
| **A tag gets one run and one retry.** `rebuild: true` cannot rescue a second failure: the build always seals generation 1, and the evidence check refuses results from two runs (`tools/release_candidate:543`) | Rehearse first for 0.20.0. Fix the generation number afterwards |
| **Creating the tag may start the release.** The live steward dispatches `release.yml` by itself when it sees a new tag with a draft release | Treat the tag as the "go" step. Get approval before it, not after |
| **Tests are flaky.** 14 of 41 Full CI runs since Dec 18 passed all four blocking jobs. Of the 16 red runs since tests were split on Dec 22, 7 had a single failing shard, and `dd52ad9cb` went red then green unchanged | Freezing helps most here: a flake can be retried on the same commit |
| **A copy-back PR can confuse the steward.** It treats any PR with "release" and a version in its title or branch as a release PR, and fails if two are open | Land the copy as a normal commit, or avoid the word "release" |
| **Dev builds will show an old version.** `v0.20.0` will not be an ancestor of `master`, and `sase version` uses `git describe` | Cosmetic. Fix in step 2 if it bothers anyone |

## Recommended solution

### Step 1: ship 0.20.0, with no code changes

1. Bryan confirms the PyPI publisher.
2. Freeze: push `11db3e2829` to a temporary branch, `release/v0.20.0`.
3. Dispatch `release.yml` there with `mode=rehearse`. If only a flaky test fails, run it again. If a real bug appears,
   fix it on `master` and take the next green PR head. Never patch the frozen commit.
4. Bryan approves once, with the green rehearsal in front of him.
5. Tag that same commit `v0.20.0`, create the draft release, and let `release.yml` run with `mode=release`.
6. Copy the bump back to `master` with `last-release-sha: 314a642d83…`. Do this promptly: until then release-please keeps
   proposing 0.20.0. PR 327 then becomes the PR for the next version and is never merged.

Machine time is about 90 minutes to rehearse and, by my estimate, 1¾ to 2 hours for the tag run. `master` stays open
throughout. Agents may not push branches or tags themselves (`decisions:host-owned-completion`), so steps 2, 4 and 5 fit
a SASE gate whose approval runs the commands.

### Proof that it published

Attach one evidence file to `sase-264` containing:

1. The PyPI page and JSON for the version, showing one wheel and one sdist, neither yanked.
2. SHA-256 of both files matching `candidate-manifest.json` on the GitHub release.
3. PyPI provenance naming `release.yml` at the tag.
4. The `release.yml` run with `confirm` green. That job reinstalls from public PyPI on Linux and macOS.
5. Output of `uv tool run --refresh --from sase==0.20.0 sase version -j` from a clean directory.

Use `https://pypi.org/project/sase/0.20.0/` as the bead return's evidence link. A green rehearsal, a tag or a draft
release is **not** proof.

### Step 2: script it, and ship a second release with the script

Add one tool, `tools/release_cut`, with three commands: `freeze`, `tag` and `copy-back`. Test it against scratch repos,
including the lost-changelog case above. In the same change:

- fix the hard-coded generation so `rebuild` works
- add a tag rule on `v*` that blocks moving or deleting tags
- update `docs/contribute/release-train.md`, and record the decision that sase releases ship a frozen commit

### Step 3: let the steward run it

Start only after two real releases.

- Replace the steward's "merge the release PR" action with "cut the PR head". The policy lives in `sase-core`, so this
  needs a core release and a pin bump.
- Trigger the steward when a release or Full CI run finishes. GitHub starts its 15-minute schedule only every 3 to 6
  hours.
- Cut `sase-core` only when a frozen candidate needs it, after freezing. That ends the chase where each core release is
  outdated before sase can use it, and saves PyPI space.
- Optionally move approval to required reviewers on the `pypi` environment, which GitHub allows on public repos.

### Leave out

PR-only mode, a merge queue, a permanent release branch, a nightly agent, and any new test gates. Reuse `sase-1n6.11.4`
for the first-release evidence, or close it in favor of this work, so there is only one owner.

## Decisions for Bryan

1. **Is `release.yml` registered as a PyPI publisher for `sase`?** This blocks publishing.
2. **May the first release leave out the newest `master` commits?** I recommend yes. That is what a train does.
3. **Is weekly often enough until core storage is sorted out?** I recommend yes.
4. **After two supervised releases, may the train publish without asking?** I recommend deciding then.

## How sure am I?

- **Checked directly:** the candidate's parentage, checks, core pin and PyPI core files; Actions history; repository
  variables and `pypi` environment rules (it allows `v*` tags); provenance of every published sase version; PyPI storage totals; steward, release
  and evidence code.
- **Tested:** the changelog loss, in a scratch repo with a small copy of release-please's stopping rule (source at
  `709df69`). GitHub's commit order matched `git log` on 100 bob-cli commits, including four merges. I did not run
  release-please itself.
- **Read, not run:** the steward starting a release from a hand-made tag, and the broken `rebuild` path.
- **Estimated:** the tag run's length and the number of core releases left.
- **Changed nothing:** I created no branch, tag or release, and dispatched no workflow.

## Sources

- Earlier reports: [PR-only mode](pr_only_mode_go_no_go/pr_only_mode_go_no_go.md),
  [dev or release branch](dev_branch_or_release_branch/dev_branch_or_release_branch.md),
  [nightly release agent](nightly_release_agent/nightly_release_agent.md),
  [what blocks 0.20.0](ship_sase_0_20_0_ci_repairs.md)
- sase: `docs/contribute/release-train.md`, `.github/workflows/release.yml`, `publish.yml`, `release-steward.yml`,
  `tools/release_candidate`, `tools/_release_watch_facts.py`
- Beads `sase-1n6`, `sase-1n6.2`, `sase-1n6.9`, `sase-1n6.11.4`, `sase-1zz`, `sase-23j`; core storage alert
  [issue 338](https://github.com/sase-org/sase/issues/338)
- Decisions `ci-two-speed-split`, `host-owned-completion`; bob-cli's `release-bumps-merge-back`
- [PyPI: adding a trusted publisher](https://docs.pypi.org/trusted-publishers/adding-a-publisher/) and
  [troubleshooting](https://docs.pypi.org/trusted-publishers/troubleshooting/)
- [GitHub: deployments and environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)
- [release-please `manifest.ts`](https://github.com/googleapis/release-please/blob/709df69c70609f7125b44a868e6a0298f512f054/src/manifest.ts)
