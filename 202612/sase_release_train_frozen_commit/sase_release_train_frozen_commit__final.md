# Ship sase 0.20.0 from a frozen commit, after one small repair

Consolidated research report · 2026-12-27, evidence through 23:25 UTC · bead `sase-264`

> **Question:** What is the best way to implement the sase release train? Is it a good idea, and what
> should change about the request?

## Short answer

- **Verdict: build it, but much smaller than the title suggests.** The train was built in October
  (`sase-1n6`). It has never published anything. PyPI is still on 0.18.1, from Oct 25.
- **It is stuck because it ships `master`, and `master` never holds still.** Freeze one commit and tag
  that instead. You don't need PR-only mode, agent holds or a permanent release branch.
- **Repair the last step first.** The job that confirms a release on PyPI cannot pass today. I ran its
  own code against public sase 0.18.1 and it crashed. A tag keeps its own copy of the workflow, so this
  has to be fixed *before* tagging.
- **Then ship 0.20.0 with you watching, attach the proof, and only then automate.**
- **I need one thing from you:** check that PyPI accepts uploads from `release.yml`. All 31 published
  sase versions came from `publish.yml`, and only you can see that setting.

```mermaid
---
title: "How does one commit reach PyPI while master keeps moving?"
accTitle: "Frozen-commit release flow"
accDescr: "Freeze one commit, rehearse it, and ask Bryan once. Only then tag, publish and confirm it. The version bump is copied to master afterwards. A red rehearsal creates no tag, so the version number is not used up."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 28
    wrappingWidth: 260
---
flowchart TD
  FREEZE["`**Freeze one commit**<br/>release PR head plus the confirm repair`"]
  REH{{"`**Rehearsal green?**`"}}
  FIX["`**No tag, nothing used up**<br/>fix master, freeze again`"]
  ASK{{"`**Bryan approves?**`"}}
  PUB["`**Tag, publish, confirm**<br/>the same commit, never master`"]
  PROOF["`**Attach the PyPI proof**`"]
  COPY["`**Copy the version bump to master**<br/>copy it, do not merge it`"]
  FREEZE --> REH
  REH -->|"no"| FIX
  FIX -->|"try again"| FREEZE
  REH ==>|"yes"| ASK
  ASK ==>|"yes, any time"| PUB
  PUB ==> PROOF
  PUB --> COPY
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class FREEZE,FIX,PUB focus
  class REH,ASK decision
  class PROOF,COPY outcome
```

*Everything that can fail cheaply happens before the tag. `master` stays open the whole time, and a
frozen release can wait for your yes.*

## Is this a good idea?

**Yes. Freezing a commit fixes the real problem, and more machinery would not.**

- **Any push makes the current release out of date.** Only about 21% of moments in the last two weeks
  were followed by 90 quiet minutes, which is what a rehearsal needs.
- **Holding agents didn't work.** Today's hold still ended without a release.
- **PR-only mode solves something else.** It keeps broken commits off `master`. When you canceled
  `sase-1zz` you wrote that PR mode would allow release trains. I would reverse that order: the train
  doesn't depend on it.

The risk is building again instead of shipping. Two epics have already done that.

## What must be fixed before the first tag

| Problem in `release.yml` | How I know | Fix |
| --- | --- | --- |
| **The install check crashes.** It treats the package list from `sase version -j` as a dictionary | Ran the step on public 0.18.1: `AttributeError` | Look packages up by name |
| **The family check always fails.** It expects three plugins that the job never installs | Ran it: `sase-github is not installed` | Install all three. With them added, the same check passed |
| **A red screenshot test may skip confirmation.** That test is only advisory, but GitHub skips later jobs when an earlier one failed | Read, not run: [GitHub docs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-jobs) and a [matching open bug](https://github.com/actions/runner/issues/2205). `mode=resume` has the same risk | Make both confirm jobs depend only on the job before them |

Without these fixes, 0.20.0 would reach PyPI but the run would end red and the GitHub release would stay
a draft. Running it again at the same tag would fail the same way.

The two bugs that stopped 0.19.0 in November are already fixed (`a5e4b812ca`).

## Which commit to ship

**Use the current release PR head, `11db3e2829`, plus the repair.** Rehearse exactly that.

| Candidate | For | Against |
| --- | --- | --- |
| **`11db3e2829`** (PR 327 head) | Already says 0.20.0. Its `sase-core` 0.47.4 is on PyPI. Only 4 commits behind `master` | Full CI hasn't run on it. The commit before its base failed one test, which matches a known flake (`sase-20o`) |
| `6e73fa58e3` | Passed Full CI | 36 commits behind, and someone must write the version bump by hand |
| `master` now | Newest | Needs a `sase-core` that isn't published yet |

The rehearsal runs the full tests on the exact commit, so an earlier Full CI pass is only a hint. If a
newer PR head contains the repair and has a published core by then, use that instead.

## Where the four reports disagreed

| Question | Answer |
| --- | --- |
| **Can 0.20.0 ship with no code changes?** (cld and grk yes, cdx no) | **No.** cdx was right about the confirm step |
| **Merge the version bump back, or copy it?** (cdx, gem and grk merge, cld copy) | **Copy it**, while we keep release-please. See below |
| **Does PyPI already trust `release.yml`?** (gem yes, others unsure) | **Unproven.** The bead gem cites inferred it from the workflow file |
| **Rewrite the train as one new workflow?** (gem) | **Not now.** Its best idea, testing before tagging, is what the rehearsal gives us |
| **Extend the release steward in Rust?** (cdx, and cld later) | **Not now.** Leave it as a watcher until two releases have shipped |

**Why copy the bump.** I ran the real release-please (17.13.1) on scratch repos:

| How the bump returns to `master` | What the next release's notes contain |
| --- | --- |
| Merge | **Loses every commit that landed before the bump commit was made**, even a breaking change, so the version is wrong too |
| Merge, plus `last-release-sha` | Same loss |
| Copy | Complete, but repeats commits already shipped |
| **Copy, plus `last-release-sha` set to the frozen base** | **Exactly right** |

With grk's plan, all 36 commits after `6e73fa58e3` would vanish from the next notes.

**New: the 0.20.0 notes are already incomplete.** release-please reads only 500 commits back by default,
and 991 have landed since 0.19.0. PR 327 leaves out 350 of 690 features and fixes. The one marked breaking
change is included. I would say so in the release text rather than delay for it.

## Changes I would make to the request

1. **"Implement the train" becomes "ship once, then automate".** The first release is the test.
2. **The confirm repair is added to the scope.**
3. **0.20.0 will not include the newest commits.** That is how a train works.
4. **If 0.20.0 fails after tagging, 0.20.1 on PyPI counts as done.** Version numbers can't be reused.
5. **You approve the publish, not a merge.**
6. **Weekly, not daily, for now.** Each sase release pins one `sase-core` version that can then never be
   deleted. About 2 GB of PyPI's 10 GiB is left, or roughly 15 core releases
   ([issue 338](https://github.com/sase-org/sase/issues/338)).
7. **PR-only mode and the nightly agent stay out of this bead.**

## Recommended solution

### Step 1: repair and prepare

1. Fix the three problems above in one commit on `master`. Test the checks against a real public install,
   because today's tests only compare text in the workflow file. Also set the isolated install folders
   inside the install step itself. Today they only take effect in later steps.
2. Bryan checks PyPI → `sase` → Publishing for owner `sase-org`, repository `sase`, workflow
   `release.yml`, environment `pypi`. If this is wrong, the upload is refused and nothing is published.
   After correcting it, `mode=resume` can finish the release.

### Step 2: ship 0.20.0, supervised

1. **Pause the release steward workflow.** It runs live. It can start a release when it sees a new tag,
   and it marks a version abandoned after at most one retry.
2. **Freeze.** Push `11db3e2829` plus the repair as `release/v0.20.0`.
3. **Rehearse** with `mode=rehearse`, about 90 minutes. Judge the `qualify` and `exercise` jobs, not the
   overall colour. If a flaky test fails, rerun the failed jobs. If it is a real bug, fix `master` first,
   then freeze again.
4. **Bryan approves once.** Then tag that same commit `v0.20.0`, create the draft release, and run
   `mode=release`. I estimate about two hours, because it repeats the tests.
5. **Copy the six version files to `master`**, with `last-release-sha` set to the frozen base,
   `314a642d83d7a2948a15c458220be87be8a093cd`. PR 327 then becomes the next version's PR. Never merge it.
6. **Turn the steward back on. Keep its merge switch off.**

Agents may not push branches or tags (`decisions:host-owned-completion`), so items 1, 2, 4 and 6 belong in
SASE gates. Item 5 is an ordinary commit.

**Expect a flaky test.** Only 14 of 41 Full CI runs since Dec 18 passed every blocking check. This is where
freezing helps most, because you retry the same commit.

### Step 3: script it, then ship a second release

Add one small tool, `tools/release_cut`, that picks, freezes, tags and copies back. It should refuse to
continue when more than 500 commits are unreleased. In the same change:

- block moving or deleting `v*` tags
- update `docs/contribute/release-train.md`
- record the decision that sase releases ship a frozen commit

Ship the second release with it, and check that the notes list every new commit exactly once.

### Step 4: hand it to the nightly agent

This is the follow-up you liked, and it still fits. Three things in that report change:

- It calls `release_cut` instead of managing a permanent `release` branch.
- It copies the version bump back instead of merging it.
- Its proof is that the tag points at the frozen commit, not at a merge.

If two releases go well, consider publishing the rehearsal's own files instead of rebuilding them at the
tag. That would save about 90 minutes and stop failed tests from using up version numbers.

## Proof that it published

Attach one evidence file to `sase-264`, and use `https://pypi.org/project/sase/0.20.0/` as the return's link.

1. PyPI's JSON for 0.20.0 lists one wheel and one source archive, neither withdrawn.
2. Both SHA-256 values match `candidate-manifest.json` from the GitHub release.
3. PyPI's provenance names `release.yml`.
4. The release run is green through `confirm`, including clean installs on Linux and macOS.
5. A fresh install outside the repo reports 0.20.0:
   `uv tool run --refresh --from sase==0.20.0 sase version -j`.

A rehearsal, a tag or a draft release is **not** proof.

## Decisions for Bryan

| Question | Default if you don't say |
| --- | --- |
| Does PyPI accept `release.yml`? | None. **This blocks publishing** |
| May 0.20.0 leave out the newest commits? | Yes |
| Is weekly often enough for now? | Yes, until PyPI grants more core storage |
| May later releases publish without asking you? | Decide after two supervised ones |
| What happens to `sase-1n6.11.4` ("First steward release")? | Close it with this release's evidence |

## How sure am I?

- **Ran:** both broken confirm checks and their fixes, on public packages; release-please on four
  merge-or-copy cases; the count of missing notes; provenance for all 31 versions; 41 Full CI runs.
- **Read, not run:** the skipped-confirmation risk, how the steward reacts to a tag, and rerunning failed
  jobs more than once.
- **Not proven by anyone:** the upload and confirm steps have never succeeded. A green rehearsal doesn't
  test them, which is why the first release is supervised.
- **Will go stale:** the candidate. Recheck it on the day.
- **Changed nothing:** no branch, tag, release or workflow run was created.

## Sources

- Researcher reports: [cdx](sase_release_train_frozen_commit__cdx.md) (confirm-step defects, recovery),
  [cld](sase_release_train_frozen_commit__cld.md) (frozen PR head, copy-back),
  [grk](sase_release_train_frozen_commit__grk.md) (rehearse before tagging, scope),
  [gem](sase_release_train_frozen_commit__gem.md) (single-workflow alternative)
- Earlier reports: [PR-only mode](../pr_only_mode_go_no_go/pr_only_mode_go_no_go.md),
  [dev or release branch](../dev_branch_or_release_branch/dev_branch_or_release_branch.md),
  [nightly release agent](../nightly_release_agent/nightly_release_agent.md)
- sase: `.github/workflows/release.yml`, `publish.yml`, `release-steward.yml`, `tools/release_candidate`,
  `tools/check_family_install`, `tools/_release_watch_facts.py`; sase-core `release_steward/policy.rs`
- Runs: [0.19.0 failure](https://github.com/sase-org/sase/actions/runs/43224322324),
  [Dec 18 rehearsal](https://github.com/sase-org/sase/actions/runs/50231485257);
  [PR 327](https://github.com/sase-org/sase/pull/327)
- Decisions: `host-owned-completion`, `ci-two-speed-split`, `rust-core-required`
- [PyPI: adding a trusted publisher](https://docs.pypi.org/trusted-publishers/adding-a-publisher/)
