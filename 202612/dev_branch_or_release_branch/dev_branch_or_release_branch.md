# Would a `dev` branch solve this instead of PR-only mode?

Research report · 2026-12-27 · bead `sase-25y` · follows up
[PR-only mode: is it a good idea?](../pr_only_mode_go_no_go/pr_only_mode_go_no_go.md)

> **Question:** Isn't the solution to have agents and developers work on a separate `dev` branch,
> and keep `master` in its current role?

I read "treat master the same" as: releases still come from `master`, and work reaches it only
when it is copied over from `dev`.

## Short answer

- **Yes, for frozen releases.** Two branches are the right shape, and a better first step than
  PR-only mode. sase could ship without holding agents.
- **It also skips the hardest part of PR-only mode.** Work still lands in seconds, so epics and
  changes that span repos keep working as they do now.
- **No, for broken commits.** Agents would build on `dev`, and `dev` would break as often as
  `master` does today. It adds no review either.
- **I would swap the names.** Keep agents on `master` and add a `release` branch. You get the same
  result, and a mistake does less damage.
- **bob-cli doesn't need it.** Its release train already ships one tested commit while `master`
  moves.

## The shape you are describing

```mermaid
---
title: "Same two branches, two ways to name them"
accTitle: "A working branch feeding a release branch"
accDescr: "Agents push to a branch that moves all day. A commit that passed every check is copied to a second branch that holds still, is rehearsed, and is published. The version bump merges back."
config:
  flowchart:
    rankSpacing: 30
    nodeSpacing: 40
    wrappingWidth: 260
---
flowchart TB
  A["`**Agents and developers**<br/>push all day, no waiting`"]
  W["`**Moving branch**<br/>yours: dev<br/>mine: master`"]
  Q{{"`**Passed every check?**`"}}
  R["`**Still branch**<br/>yours: master<br/>mine: release`"]
  T["`**Rehearsal**<br/>90 minutes, never interrupted`"]
  P["`**PyPI**`"]
  A ==> W
  W -->|"pick a commit"| Q
  Q -->|"no, pick<br/>a later one"| W
  Q -->|"yes, copy it across"| R
  R --> T
  T -->|"you approve"| P
  R -.->|"version bump<br/>merges back"| W
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class A,W focus
  class Q decision
  class R,T,P outcome
```

*Work goes to a branch that never waits. Releases come from a branch that never moves on its own.
Only the names differ between your version and mine.*

## What it fixes, and what it doesn't

| Your problem | `dev` or `release` branch | Merge queue (PR-only mode) |
| --- | --- | --- |
| Agents are held so sase can ship | **Fixed** | Not fixed |
| "Agent finished" stops meaning "landed" | **Avoided** | The hardest part |
| Agents build on broken commits | Not fixed | **Fixed**, for what the queue tests |
| You want to review before landing | Not fixed | Possible |
| bob-cli's macOS checks fail | Not fixed | Not fixed |

**Why it fixes the freeze:** any push to `master` makes the release PR out of date and voids its
90-minute rehearsal. Over the last 14 days, only 21% of moments were followed by 90 quiet minutes.

![Timeline from the evening of Dec 26 to the afternoon of Dec 27. The master row has a push every half hour or so: 30 more after 8 PM, 9 of them during the agent hold that began at 8 AM. The release branch row is empty after the cut, with a 90-minute rehearsal from 11:31 AM to 1:01 PM.](one_night.png)

*The hold did not keep `master` still, because agents that had already started could still push.
The release branch row is what could have happened, not what did.*

**Why it doesn't fix broken commits:** in the last 7 days, half of the pushes to `master` (114 of
230) failed Master Gate, the quick check that runs on each push. Those pushes would go to `dev`
instead, and the next agent would still start from them.

## The catch: you still need a good commit to copy

![Bar chart of Full CI runs per day from Nov 26 to Dec 27. No run passed every blocking check until Dec 18. From Dec 18, 12 runs did, spread over 6 of 10 days.](releasable.png)

*For three weeks, no tested commit was good enough to release. A second branch would have sat
there waiting. Since Dec 18 there has been about one a day, with a longest gap of 57 hours.*

Two other limits stay:

- **`sase-core` must ship first.** Last night's good commit needed a `sase-core` that reached PyPI
  at 11:31 AM today. A still branch helps here, because its required version stops moving.
- **The rehearsal must pass.** The last three, on Dec 17 to 19, all failed.

## Why I would swap the names

| | Yours: work on `dev`, release from `master` | Mine: work on `master`, release from `release` |
| --- | --- | --- |
| **Agents, clones, epics** | All move to a new branch | No change |
| **Existing clones** | Keep using `master` until each one is repointed | No change |
| **If one is missed** | An agent pushes straight to your release branch | It pushes to `master`, as today |
| **Workflow files to edit** | About 8 | About 5, plus the script that tracks release state |
| **`master` on GitHub means** | The latest release | The latest work |

The clones decide it for me. SASE sends agents to whatever branch a clone recorded as the default
when it was made, and nothing in SASE updates that later. I tested it: after the default branch
changed to `dev`, an existing clone still pointed at `master` after a fetch. This machine alone has
10 sase checkouts, and GitHub only blocks deleting `master` or force-pushing to it.

Your naming works too, and it is the better choice if you want visitors to see released code on
`master`. It needs every clone on all three machines repointed, and pushes to `master` locked,
before the switch.

## What I would do

1. **Finish 0.20.0 the current way.** If today's hold ends at 6:59 PM without a release, use a
   release branch for the next attempt instead of a second hold.
2. **Add the `release` branch to sase.** Each day, copy over the newest commit that passed every
   blocking check. You still approve the publish.
3. **Point the release tools at it.** The tool that opens release PRs, release-please, has a
   `target-branch` setting, and the rehearsal already accepts any branch.
4. **Fix on `master` first, then copy the fix to `release`.** After each release, merge the version
   bump back. Expect some conflicts in `uv.lock` and `pyproject.toml`, which both sides edit.
5. **Lock `release`** so only the release automation can push to it. Agents push with your GitHub
   account, so the automation needs its own identity.
6. **Then look at broken commits again.** If they still hurt, put a merge queue in front of
   `master`. The two ideas work together.

This keeps `decisions:ci-two-speed-split` as it is: a quick check on every push, and the full
checks before a release.

**Your call:** are you happy to keep agents on `master` and call the new branch `release`? Nothing
else has to be decided before this can be planned.

## How sure am I?

- **Measured:** pushes, Master Gate and Full CI results, from GitHub Actions up to 2:50 PM EST
  today. "Good enough to release" means Master Gate and the four blocking jobs (lint and tests on
  Python 3.12, 3.13 and 3.14) passed on the same commit.
- **Tested:** how an old clone behaves, in a scratch repo with git 2.43.
- **Read, not run:** the workflow counts and the release tool settings. No branch was created, and
  no release was rehearsed from one.
- **Not checked:** whether `sase-core` needs the same split. Its release PR also restarts when new
  commits land, so it may.
- **Outside sources agree on the shape.** [Trunk Based
  Development](https://trunkbaseddevelopment.com/branch-for-release/) describes my version: cut the
  branch just in time, keep developers off it, fix on trunk first. The [author of
  git-flow](https://nvie.com/posts/a-successful-git-branching-model/), the best-known `dev` branch
  model, still suggests it for software with explicit versions, which sase is.
