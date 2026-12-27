# Should a nightly agent release sase, instead of PR-only mode or a `dev` branch?

Research report · 2026-12-27 · bead `sase-261` · follows up
[Would a `dev` branch solve this?](../dev_branch_or_release_branch/dev_branch_or_release_branch.md)

> **Question:** Could an agent, started every night at about 2 AM, release sase from `master` and
> fix whatever breaks CI on the release PR? What else should it be responsible for?

## Short answer

- **Yes, build it.** Releases need an owner who is there every night, and an agent fits.
- **It replaces PR-only mode as the fix for releases. It doesn't replace the release branch.** The
  agent needs a commit that holds still. Replaying the last 15 nights, `master`'s latest commit was
  clear to ship on 1 of them. A frozen, fully tested commit was clear on 8.
- **It should not fix things on release-please's branch.** That branch is rebuilt from scratch
  about three times a day, which deletes any fix pushed to it.
- **It works best if you approve in advance.** On Dec 18 a release was ready at 4:18 AM and waited
  for your yes. By that evening it was out of date. A frozen release could wait for you safely, but
  it would still sit there until you wake up.
- **Its other big job is repairing `master`,** so that the next night has a tested commit to ship.

## Why it can't just release `master`

![Grid of the 15 nights from Dec 13 to 27. For the latest commit on master, the quick check passed on 6 nights, its sase-core was published on 6, and nobody pushed for 110 minutes on 7. All three held only on Dec 26. For a frozen commit that passed every test, one existed on 10 nights and its sase-core was published on 8 of those.](nights.png)

*Master Gate is the quick check on every push. 110 minutes covers a 20-minute PR refresh and the
90-minute rehearsal, which any push voids. The agent could repair some of the grey squares, but
not the pushes.*

You have already seen the unfrozen version. From Dec 19 to 27, agents spent more than 180 turns
trying to ship the next release this way (`sase-1zz`, `sase-23j`). They fixed one failure after another while
`master` moved on to the next, and nothing shipped.

**Why not fix it on the release PR's branch?**

- release-please has [force-pushed](https://github.com/googleapis/release-please/blob/709df69c70609f7125b44a868e6a0298f512f054/src/manifest.ts#L1118)
  that branch 117 times since Nov 12. It does so whenever the changelog changes.
- The full tests are skipped on that PR, so its green checks don't show that a fix worked.
- Merging it into `master` ships `master`'s latest commit too, tested or not.

With a `release` branch, the agent puts fixes on `release` itself. release-please then rebuilds its
PR from there, and the fixes survive.

## What a night looks like

```mermaid
---
title: "What does the release agent do each night?"
accTitle: "Nightly release agent flow"
accDescr: "The agent looks for a new fully tested commit. If there is one it freezes it, releases sase-core if needed, rehearses, repairs at most twice, and lets the steward merge and publish. Either way it ends by repairing master."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 30
    wrappingWidth: 280
---
flowchart TD
  Q1{{"`**New tested commit?**`"}}
  F["`**Freeze it on the release branch**<br/>release sase-core if needed`"]
  R{{"`**Does it pass<br/>rehearsal?**`"}}
  X["`**Repair, at most twice**<br/>fix master, copy the fix`"]
  S["`**Steward merges and publishes**<br/>the script decides, not the agent`"]
  P["`**Prove it, then report**<br/>version bump goes back to master`"]
  M["`**Repair master**<br/>so tomorrow has a tested commit`"]
  Q1 ==>|"yes"| F
  F ==> R
  R -->|"no"| X
  X -->|"try again"| R
  R ==>|"yes"| S
  S ==> P
  P ==> M
  Q1 -->|"no, skip<br/>the release"| M
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class F,X,M focus
  class Q1,R decision
  class S,P outcome
```

*It ships first and repairs second. A bad night on `master` then delays tomorrow's release, not
today's.*

![Timeline from 2 AM to 9 AM. Releasing sase-core takes about 95 minutes if needed, freezing 20, rehearsal 90, merge 10, the publish run about 100, proof and report 15. The report arrives about 7:30 AM and repair work runs until 9 AM.](one_night_plan.png)

*2 AM is a good start time. If `sase-core` is already out, the report comes at about 6 AM. Each
repair adds roughly two hours, because the rehearsal has to run again.*

## What the agent should own

| Job | Why it needs to |
| --- | --- |
| **Pick the commit, or skip the night** | Ship the newest commit that passed every test. If there is nothing new, say so and stop. |
| **Release `sase-core` first** | Only 73 of the last 443 pushes to `master` used a `sase-core` that was already on PyPI. |
| **Repair the release** | Fix `master`, then copy the fix to `release`. If a new feature is the cause, undo it on `release` only. |
| **Restart stuck Mac runs, once** | GitHub had no free Mac for several `sase-core` releases last week. |
| **Repair `master` afterwards** | Half its pushes since Dec 20 failed Master Gate. 130 flaky-test beads are open, so fix the one that hurt most. |
| **Merge the version bump back** | Otherwise `release` and `master` drift apart. |
| **Check the plugins** | `sase-research-artifacts` has had a release PR open since Oct 15. |
| **Send one morning message** | Shipped, skipped or blocked, and the one thing it needs from you. |

**What it must never do:** hold other agents, weaken or skip a test, merge by hand, reuse a version
number, or work past 9 AM. If it is blocked two nights in a row, it asks you.

**Let the script decide when to merge.** sase already has one, the *release steward*. It merges only
when every required check is green, but its merge switch is off. The agent should
fix things and then start the steward, so it can't talk itself into a bad release. Starting it matters:
GitHub is meant to run it every 15 minutes, and really runs it about every 6 hours.

## Proof that it shipped

Your two checks are right. I would ask for five:

1. The release PR is merged, and the tag points at that merge.
2. The publish run at that tag is green.
3. PyPI lists both files, with the same checksums as the tested ones.
4. A clean install on Linux and on macOS reports the new version.
5. `master` is green after the version bump comes back.

The publish run already checks 3 and 4, so the agent only has to link to it.

## The changelog

Your idea works, with one change: the agent shouldn't edit `CHANGELOG.md`, because release-please
rewrites it. Add a commit type instead, such as `repair:`, with its own **Release repairs** heading in
release-please's `changelog-sections` setting. Today most of these fixes would be hidden, because
`test:` and `ci:` commits are left out.

One side effect: a repair can be listed twice, once in tonight's release and again in the next.

## The standing bug

It fits well, because the goal is a statement that is either true or false: **"PyPI has sase's newest
fully tested commit."** Launch the agent only when that is false.

Standing bugs aren't designed yet, so I wouldn't wait for them. Routines can't start at a set time
either, only every so many hours, so the first version needs a small script that checks the clock.

## What I would do

1. **Add the `release` branch to sase.** This is the same first step as in the last report.
2. **Ship 0.20.0 from it by hand, with you watching.** `6e73fa58e3` is ready to try: it passed every
   test, and its `sase-core` reached PyPI this morning. It leaves out the newest 33 commits.
3. **Let the agent do it nightly,** with the rules above.
4. **Judge it after two weeks.** Keep it if at least 10 of 14 nights shipped or had nothing to ship.
5. **Then decide about PR-only mode.** It is still the only option that stops broken commits before
   they reach `master`. Offer bob-cli the same agent if this one works.

**Your call:** may the steward merge and publish without asking you, once every check is green? I would
say yes after the supervised release in step 2. If you would rather approve each one, the agent can
have it ready when you wake up, and it reaches PyPI about two hours after your yes.

## How sure am I?

- **Measured:** the 15 nights, from GitHub Actions, git and PyPI up to 3:34 PM EST today. A clear night
  means nothing known was in the way. It doesn't prove the rehearsal would have passed.
- **Not proven yet:** the publish workflow has never published a release. All 14 runs since Oct 20
  ended red. Seven of those were expected to, because they rehearsed a version that was already out.
  That is why step 2 is supervised.
- **Correction to the last report:** it said the last three rehearsals all failed. The one on
  [Dec 18](https://github.com/sase-org/sase/actions/runs/50231485257) passed every check that can block
  a release. Only the screenshot check was red.
- **Estimated:** the publish run's 100 minutes, two hours per repair, and the double changelog entry.
- **Read, not run:** release-please's code and settings. I created no branch and started no release.
- **Needs design:** agents don't commit or push themselves (`decisions:host-owned-completion`), so
  freezing a commit and copying a fix need small host-run commands. Each long wait also becomes a new
  turn (`decisions:single-turn-agents`). `decisions:ci-two-speed-split` stays as it is.
- **Others do the same:** [Bazel](https://bazel.googlesource.com/continuous-integration/+show/0731b4d5976e73bc31629cb196b33ff810bfb97c/docs/release-playbook.md)
  cuts releases from a green commit, and [trunk-based
  development](https://trunkbaseddevelopment.com/branch-for-release/) fixes the trunk first, then copies
  the fix to the release branch.
