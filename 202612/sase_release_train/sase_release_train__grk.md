# Ship sase 0.20.0 on the train that already exists

Research report · 2026-12-27 · researcher grk · bead `sase-264`

> **Question:** What is the best way to implement the sase release train, is that
> plan a good idea, and what should change in the requirements before anyone
> builds it?

The Bob task is "Implement the sase release train!" (`sase.md#^release-train`).
Its notes ask for a pragmatic release, with proof that the next sase version
(maybe v0.20.0) really landed on PyPI, and they point at the PR-only note and
at `ref/chat/nightly_release_agent` as context. Bryan wrote that he likes the
nightly-agent report so far and that it might be follow-up work.

## Short answer

- **Keep the train that is already in the repo.** `release.yml` builds one
  sealed candidate, exercises it on Linux and macOS, qualifies it against the
  published `sase-core-rs`, uploads those exact bytes, and confirms them from
  PyPI before it un-drafts the GitHub release. A second publisher would
  duplicate that.
- **The idea is sound. The task title describes work that is already done.**
  What is missing is one finished publish. PyPI `sase` is still **0.18.1**
  (2026-10-25). There is no 0.19.0 and no 0.20.0. The v0.19.0 GitHub release
  is an abandoned draft from 2026-11-11.
- **Ship 0.20.0 from the newest commit that already passed Full CI, after a
  rehearsal, and only then create the tag.** That commit is
  `6e73fa58e3f7529df5d207499969b6235dfc868b` (2026-12-26). Its `sase-core` pin
  is already inside published `sase-core-rs` 0.47.3 and 0.47.4. Master's tip
  is 35 commits later, its Full CI is red, and its core pin is not in 0.47.4.
- **Leave PR-only mode and the nightly release agent out of this bead.** They
  solve later problems. Merging the open release PR,
  [#327](https://github.com/sase-org/sase/pull/327), would tag master's tip,
  which is the commit that cannot ship today.
- **Proof is the confirm job plus the PyPI JSON**, not a screenshot of the
  project page. Attach both URLs to the bead return.

```mermaid
---
title: "When does 0.20.0 get a tag?"
accTitle: "Tag 0.20.0 only after a green rehearsal"
accDescr: "Freeze the last fully tested commit, bump it to 0.20.0, and rehearse. Tag and publish only if that rehearsal is green, then merge the version bump back. A red rehearsal does not create the tag."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 18
    wrappingWidth: 220
---
flowchart TD
  FREEZE["`**Freeze the green commit**<br/>6e73fa58, core already published`"]
  BUMP["`**Bump that commit to 0.20.0**<br/>leave master out of the tree`"]
  REH{{"`**Rehearsal green?**`"}}
  TAG["`**Tag and publish those bytes**<br/>confirm from PyPI JSON`"]
  BACK["`**Merge only the bump back**<br/>the tag stays put`"]
  HOLD["`**Do not tag**<br/>0.20.0 stays unburned`"]
  FREEZE --> BUMP --> REH
  REH ==>|yes| TAG
  TAG --> BACK
  REH -->|no| HOLD
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class REH decision
  class FREEZE,BUMP,TAG,BACK outcome
  class HOLD risk
```

*Create the tag only on the heavy arrow, after the rehearsal is green. A red
rehearsal leaves 0.20.0 unburned. The frozen commit is the last one that
passed Full CI, and its core is already on PyPI.*

Rendered with Mermaid CLI 12.0.0 at 520×820 px, fit 100%.

## The train is already built

`docs/contribute/release-train.md` matches the code. `release.yml` has three
dispatch modes:

| Mode | When | Uploads to PyPI |
| --- | --- | --- |
| `rehearse` | a branch | never; `publish` only checks the plan |
| `release` | a `v*` tag | yes, after qualify and exercise |
| `resume` | the same tag, with passing evidence already stashed | the missing files only; it does not rebuild |

The promotion rule is one function, `tools/release_candidate evaluate`: the
tag, the SHA, and the version agree; the sealed files are still the hashed
bytes; every blocking check has evidence for this candidate; the published
core satisfies the pin; nobody has vetoed it. Missing or skipped evidence is
red. `visual-test` is advisory in `.github/release-qualification.json`.
`test (3.12)`, `test (3.13)`, and `test (3.14)` are blocking.

`publish.yml` is no longer an uploader. Its own header says release creation
and release-PR metadata only. The steward dispatches it to refresh
release-please after a stale head or a changed pin. Upload, confirm, and
un-draft live in `release.yml`.

The release steward on master runs `tools/release_watch --tick --live`. Merge
authority is a separate repository variable,
`RELEASE_STEWARD_MERGE_ENABLED`. The workflow comment says it stays unset
until a human sets it to the literal `true`. The 21:04 UTC run on 2026-12-27
logged that variable empty
([run 52171209595](https://github.com/sase-org/sase/actions/runs/52171209595)).

This shape is the usual good one: build the candidate once, test those bytes,
publish those bytes, and treat a bad release as yank-and-fix-forward.
`docs/contribute/release-safety.md` already says a version number is never
reused, and that PyPI has no yank API, so a yank stays a human step. I would
keep all of that.

## Why 0.20.0 is not on PyPI

The blocker is which commit the train is willing to tag.

release-please tracks **master**. Open PR
[#327](https://github.com/sase-org/sase/pull/327), "chore(master): release
0.20.0", is mergeable, and its required PR checks are green: `prepare`,
`Conventional PR title`, and `release-core-floor-smoke`. The real test jobs
on that PR are skipped. That is the inventory's merge gate, and it is a
narrow gate on purpose. The exhaustive test happens later, inside
`release.yml`, at the tag.

`tools/_release_watch_facts.py` sets `stale_head` when GitHub's compare of
the release PR head to master is `ahead` or `diverged`. The steward then
refuses to treat the PR as releasable and dispatches a metadata refresh.
At 21:08 UTC the same run logged primary state `waiting`, reason "release
PR head or pin needs metadata refresh", and it executed
`dispatch_publish_metadata` for PR 327. Master was
`c77b5e9e253d` at 21:14 UTC, three commits ahead of the PR's base
`314a642d83d7`, and the pins differ:

| Commit | Role | Version in tree | `sase-core` pin | Inside `sase-core-rs` 0.47.4 |
| --- | --- | --- | --- | --- |
| `6e73fa58e3f7` | newest Full-CI-green commit, 2026-12-26 21:49 UTC | 0.19.0 | `5e4d03fbe0e1` | yes (also inside 0.47.3) |
| `11db3e282903` | PR 327 head | 0.20.0 | `11490581e779` | yes |
| `c77b5e9e253d` | master tip, 2026-12-27 21:14 UTC | 0.19.0 | `37a8d4d9db04` | no |

Master is **35 commits** ahead of `6e73fa58e3f7`. Full CI on that commit
succeeded
([run 52026543192](https://github.com/sase-org/sase/actions/runs/52026543192)),
and Master Gate on it succeeded
([run 52013711949](https://github.com/sase-org/sase/actions/runs/52013711949)).
The three Full CI runs after it failed. The newest,
[run 52155584943](https://github.com/sase-org/sase/actions/runs/52155584943)
on `cb7574264aa8`, failed one test:
`tests/tool/test_admission.py::test_waiter_prints_counts_then_the_grant_and_records_the_wait`
on Python 3.13. I did not debug that test. One red blocking test is enough
to keep the tip off the tag, and the unpublished core pin is a second,
independent reason. `release.yml` will not seal a candidate whose pin is
missing from PyPI (`CORE_LAG`).

The breaking change that makes this a minor bump is already inside the frozen
commit. `c36f70375d` (`feat(bead)!: remove legacy research prompt rewriter`,
2026-12-21) is an ancestor of `6e73fa58e3f7`. I found no `feat!:` subject in
the 35 commits after it. Calling the frozen cut **0.20.0** matches
release-please's reading of that history. The manifest on master is still
`0.19.0` because 0.19.0 never published.

A rehearsal can pass without uploading. On 2026-12-18,
[run 50231485257](https://github.com/sase-org/sase/actions/runs/50231485257)
ran on `release-please--branches--master`. `qualify` and `publish` succeeded,
`confirm` was skipped, and the workflow was still red because advisory
`visual-test` failed. That is a green promotion predicate in rehearse mode.
It is not an upload. The next day,
[run 50453492856](https://github.com/sase-org/sase/actions/runs/50453492856),
exercise passed on all four legs and blocking `test (3.14)` failed, so
`qualify` and `publish` failed and `confirm` was skipped. Since 2026-10-20
every `release.yml` run I listed ended with a failed workflow conclusion.
The only tag dispatch in that window is the abandoned v0.19.0 run. PyPI
confirms the outcome: `GET /pypi/sase/0.19.0/json` and
`/pypi/sase/0.20.0/json` both return 404. `0.18.1` returns 200 and is not
yanked.

Tagging before that rehearsal is how 0.19.0 got burned. The tag-frozen
workflow rule says a bad candidate is abandoned, never rebuilt in place, and
the safety runbook says the version number stays burned even when PyPI has
no files. Rehearse on the branch first. Create `v0.20.0` only after the
blocking jobs and the exercise legs are green.

`.github/workflows/release.yml` did not change in those 35 commits, so a tag
whose parent is `6e73fa58e3f7` still runs this train. The only
`pyproject.toml` change after the freeze is a new script entry,
`sase_job_reboot_recovery`. The version line on master is still `0.19.0`.

## Is this a good idea?

**Yes, as a sealed release from one commit that holds still.** That is what
the docs already specify, and it is what the Dec 18 rehearsal almost did.
Trunk-based release branches and Bazel's "cut from a green commit" practice
exist because a moving trunk cannot be both the integration line and the
thing you are hashing for an hour and a half.

**Implementing a new train is a bad idea.** The failure since October is
that the candidate never sits still long enough to be tagged, and the one
tag that was cut (v0.19.0) was abandoned. More workflow would not have
published 0.18.1's successor.

**Shipping master's tip tonight is a bad idea**, even though Master Gate on
`c77b5e9e253d` is green
([run 52172468038](https://github.com/sase-org/sase/actions/runs/52172468038)).
`decisions:ci-two-speed-split` keeps the exhaustive lane off the push path
and makes a fresh Full CI result part of release readiness. The tip has
neither a green Full CI nor a published core. Holding every agent until
master goes quiet long enough for a 90-minute rehearsal is the steady state
this bead should retire. A quiet window can still be the fallback if Bryan
refuses a release branch. It should not be the design.

**Turning `RELEASE_STEWARD_MERGE_ENABLED` on today is a bad idea.** The
steward would then be allowed to merge PR 327 once the refresh catches the
tip. That merge tags the tip. Leave the switch off until 0.20.0 has
confirmed, and turn it on only after the candidate the steward merges is a
frozen branch rather than moving master.

Two decisions bound the implementation:

- `decisions:host-owned-completion`. An agent does not create the release
  branch, the tag, or the GitHub dispatch by hand. The plan should put those
  on a human gate or an existing host command. The tag is the dangerous one:
  it can burn 0.20.0.
- `decisions:global-install-is-human-only`. The proof install is the
  `confirm-install` job, which uses an isolated tool directory. It is not
  `just install` on athena.

`decisions:ci-two-speed-split` stays as it is for this bead. A merge queue
was one of the alternatives that decision rejected for the CI split. Adopting
PR-only mode reopens that record. Shipping a frozen tag does not.

## Critique of the nearby plans

I read three earlier reports as input and then remeasured the live repo,
PyPI, and GitHub. I agree with their split of the problems, and I would
sequence this bead more tightly than the nightly report does.

**PR-only mode** (`research:202612/pr_only_mode_go_no_go/pr_only_mode_go_no_go.md`).
The useful claim is that a merge queue and a release train fix different
things. A queue keeps a bad commit off master. It does not give the release
a commit that holds still, and sase's release pain is the moving commit.
PRs without a queue add wait and still let two green changes break each
other. I would not start PR-only mode here. The hardest part of that
migration, which the report names well, is that "the agent finished" would
stop meaning "it is on master." Epics and cross-repo landings depend on
that. That design can wait until a release has actually reached PyPI, and
it needs its own decision record because it reopens
`decisions:ci-two-speed-split`.

**The nightly release agent**
(`research:202612/nightly_release_agent/nightly_release_agent.md`).
The useful claim is that someone has to own the night, that the owner
should freeze a tested commit instead of editing the release-please branch
(release-please force-pushes that branch whenever the changelog changes),
and that the agent should repair master after the release attempt rather
than instead of it. I would build that agent **after** one supervised
publish, not as the way this bead gets to PyPI. The report's own evidence
says the current publish path has not completed a release. Automating a
path that has never reached `confirm` is how a version gets burned while
Bryan is asleep. The same report is right that the agent must not merge by
hand: the workflow decides. It is also right that
`decisions:host-owned-completion` and `decisions:single-turn-agents` mean
the freeze, the cherry-pick, and each long wait need host commands and
monitor turns. Those are real design costs. They are follow-up costs.

Where I measure differently from that report, as of about 21:15 UTC:

- The gap from `6e73fa58e3f7` to master is **35** commits, not 33.
- I checked ancestry myself. Pin `5e4d03fbe0e10f5d045181a85ef1ea13951f0623`
  is contained in `sase-core` tags `v0.47.3` and `v0.47.4`. Pin
  `37a8d4d9db04195c418d2d6855bc80f7b5ed25c9` on master is in neither.
- I would rehearse and only then tag. "Ship it by hand while you watch" is
  right; creating the tag at the start of the watch is the step I would
  delay.
- I would not flip the steward's merge switch in the same change as the
  first upload.

**The 2026-12-22 repair note**
(`research:202612/ship_sase_0_20_0_ci_repairs.md`) is partly overtaken.
Master Gate on the tip is green now, so the startup-budget failure it
centered on is not today's blocker. Its durable point still holds: repairs
on master do not by themselves publish a release, because every new master
commit invalidates the release PR. I would not open a second qualification
epic beside the one that note already names.

## Requirement adjustments

These are changes to the Bob task as written. Each one is a deliberate
narrowing or a correction.

1. **Change "implement the release train" to "publish 0.20.0 with the train
   that already exists."** New jobs, a new uploader, or a rewrite of
   `tools/release_candidate` are out of scope unless a rehearsal shows a
   specific hole. The docs page is the spec.
2. **Pin the version at 0.20.0.** The question mark in the note can go.
   0.19.0 is an abandoned draft and must not be reused. 0.20.0 is what
   release-please already computed, and the breaking commit is inside the
   frozen history.
3. **Accept that 0.20.0 will not contain master's tip.** The tag's tree is
   `6e73fa58e3f7` plus a version-and-changelog commit. The 35 later commits
   ship in the next release. Say that in the GitHub release body so the
   changelog does not look truncated by accident. Re-check the "newest green
   SHA" on the day of the cut. If a newer commit has a green Full CI **and**
   a pin inside a published core, prefer that newer commit. The rule matters
   more than this particular SHA.
4. **Define proof as five links, all produced by the existing confirm path.**
   - The tag `v0.20.0` peels to the bump commit, and that commit's
     `pyproject.toml` version and `__version__` are both `0.20.0`.
   - The `release.yml` run dispatched at that tag is green through
     `confirm`.
   - `https://pypi.org/pypi/sase/0.20.0/json` lists the wheel and the sdist,
     `yanked` is false, and each `sha256` matches the sealed manifest.
   - `confirm-install` passed on Linux and macOS, so a clean
     `sase==0.20.0` install reports that version and the sealed core.
   - The GitHub release is not a draft and is marked latest.
   Put the PyPI URL, the Actions URL, and the two digests on the bead
   return. A picture of the PyPI project page is optional. The JSON is the
   proof Bryan asked for.
5. **Rehearse before the tag exists.** A red `release` dispatch burns
   0.20.0 even if PyPI never sees a file. If the rehearsal is red on a
   blocking job, fix master, copy that fix onto the release branch, and
   rehearse again. Do not tag. If the tag run dies after a partial upload,
   use `mode=resume` at the same tag. Do not rebuild and do not mint
   0.20.1 for a partial upload of 0.20.0.
6. **Do not merge PR 327 as the publish button.** After the bump commit is
   merged back to master, release-please should see manifest `0.20.0` and
   close or replace that PR on its own. Merging 327 first publishes the
   wrong tree.
7. **Keep the steward's merge switch off for this cut.** Dispatch
   `release.yml` with `mode=rehearse` on the release branch, then
   `mode=release` on the tag, through a gate. Turn the switch on in a
   follow-up, once confirm has succeeded and the steward's "stale" check
   compares against the release branch rather than against moving master.
8. **Leave the nightly agent, the standing release branch, and PR-only mode
   as follow-ups.** Bryan already marked the nightly report as possible
   follow-up. This bead ends when 0.20.0 is confirmed on PyPI. The follow-up
   that makes the next night boring is: point release-please and
   `stale_head` at a `release` branch, keep repairing master on master, and
   only then let an agent prepare the next freeze. PR-only mode stays a
   separate decision.
9. **Do not hand-edit `CHANGELOG.md`.** release-please owns it
   (`CONTRIBUTING.md`). The bump commit carries the notes for the frozen
   range. Merging it back may conflict with later changelog edits; resolve
   that by keeping the frozen release notes on the tag and letting the next
   release-please run describe the 35 commits. The new
   `sase_job_reboot_recovery` entry on master's `pyproject.toml` must
   survive that merge.
10. **Do not cut a new `sase-core` for this release.** The frozen pin is
    already published. A core cut is required only if the chosen SHA's pin
    is not an ancestor of a complete PyPI release. That path already exists
    and is human-gated. Master's current pin would need one. That is a
    reason to avoid the tip, not a reason to start a core release inside
    this bead.

## Recommended solution

Do this once, with Bryan approving the tag. No new publish pipeline.

1. **Pick the commit the morning of the cut.** Start from
   `6e73fa58e3f7529df5d207499969b6235dfc868b`. Replace it only with a newer
   SHA that has a green Full CI run, a green Master Gate, and a
   `sase-core-revision.txt` pin that `git merge-base --is-ancestor` places
   inside a published `sase-core` `v*` tag. Record the three URLs.
2. **Branch `release` at that commit.** Add one child commit that sets
   `pyproject.toml`, `src/sase/__init__.py`,
   `.release-please-manifest.json`, and `CHANGELOG.md` to **0.20.0**, in
   the shape release-please already uses. Do not merge master into the
   branch. The identity rule in `release.yml` refuses a tag whose version
   does not match, and the frozen tree still says 0.19.0, so the bump has
   to exist before the rehearsal.
3. **Dispatch `release.yml` with `mode=rehearse` on that branch.** Wait for
   `qualify` and `exercise`. Advisory red, including `visual-test`, may
   leave the GitHub workflow conclusion red while those two jobs are green.
   That is acceptable, and it is what happened on Dec 18. A red blocking
   job or a red exercise leg means stop, fix master, copy the fix onto
   `release`, and rehearse again. There is still no tag, so 0.20.0 is not
   burned.
4. **Then, and only then, tag `v0.20.0` on the bump commit and dispatch
   `mode=release` at the tag.** Leave `rebuild` false. `confirm` polls PyPI
   until every sealed file is listed with the manifest's SHA-256, runs the
   family canary in exact mode, un-drafts the GitHub release, and writes
   the confirmation observation. If the upload is partial, dispatch
   `mode=resume` at the same tag.
5. **Attach the five proofs from the adjustments list to bead `sase-264`.**
   The implementation is done when those five are true, including
   `https://pypi.org/pypi/sase/0.20.0/json`.
6. **Merge only the bump commit back to master** so the manifest says
   0.20.0 and the tag does not move. Keep master's
   `sase_job_reboot_recovery` entry. Leave the 35 commits on master for the
   next release. Do not move the tag.
7. **File the follow-ups, and stop.** Standing `release` branch, steward
   stale-check aimed at that branch, merge switch, nightly preparer, then
   a separate decision if Bryan still wants PR-only mode. None of those are
   required to call 0.20.0 published.

## How sure I am

- **Measured on 2026-12-27, from about 21:00 to 21:30 UTC.** PyPI JSON for
  `sase` and `sase-core-rs`, GitHub releases, PR 327, the steward log on run
  52171209595, Full CI and Master Gate runs, `release.yml` job conclusions
  for the Dec 18 and Dec 19 rehearsals, and `git merge-base --is-ancestor`
  in the linked `sase-core` checkout against tags `v0.47.2`, `v0.47.3`, and
  `v0.47.4`.
- **Read in this repo.** `release.yml` header and inputs, `publish.yml`
  header, `release-please-config.json`, `.release-please-manifest.json`,
  `.github/release-qualification.json`, the `stale_head` assignment in
  `tools/_release_watch_facts.py`, and `docs/contribute/release-train.md`.
- **Not done.** I did not dispatch a rehearsal, create a branch, or upload
  anything. I did not run `tools/release_watch` locally; the steward log is
  the decision I used. I did not diagnose the Python 3.13 admission-test
  failure. I did not re-simulate the 15 nights in the nightly report; I
  used that report for the design argument and replaced its counts where I
  measured again.
- **Could go stale overnight.** Master moved during this research. Step 1
  of the recommendation is a re-check for that reason. The rule (newest
  fully tested commit whose core is already on PyPI) is the part that
  should survive the night.

Prior reports used as input:
[PR-only go/no-go](../pr_only_mode_go_no_go/pr_only_mode_go_no_go.md),
[nightly release agent](../nightly_release_agent/nightly_release_agent.md),
and
[what blocked 0.20.0 on 2026-12-22](../ship_sase_0_20_0_ci_repairs.md).
