# PR-only mode for sase and bob-cli: is it a good idea, and where do you start?

Research report · 2026-12-27 · bead `sase-25w` · CI and git data read that afternoon

> **Question:** What are the largest open questions to answer before starting on PR-only mode
> and release trains? What is the hardest part of the migration for sase and bob-cli? Is it
> even a good idea?

## Short answer

- **Is it a good idea? Yes, as an opt-in merge queue. No, as PRs alone, and not as your first
  move.** A merge queue tests each change on top of everything ahead of it, then lands it. PRs
  are only how a change gets in line. PRs without a queue add delay and still let two good
  changes break each other.
- **It won't fix your release pain.** sase agents were held this morning so that 0.20.0 could
  ship. A queue does not remove that need. A release train that picks one tested commit and
  ignores later ones does, and it needs no PRs. bob-cli already works that way.
- **The hardest part is that "agent finished" will stop meaning "on master".** Epics, changes
  that span repos, and your own testing all rely on that today. Opening the PRs is the easy
  part.
- **The first question to answer is which problem you are solving:** frozen releases, broken
  commits on `master`, or reviewing changes before they land. Each has a different fix.
- **Where to begin:** split the task in two. Do the sase release train first, then queue mode.

## Is it a good idea?

| Your problem | PRs alone | Merge queue | Train from one tested commit |
| --- | --- | --- | --- |
| sase agents are held to ship a release | No | No, but it keeps the gate greener | **Yes** |
| bob-cli's train has failed since Dec 16 | No | Only if macOS checks must pass to merge | No, macOS needs fixing |
| Broken commits reach `master` | Partly | **Yes**, for whatever the queue tests | No |
| You want to review before landing | Yes, at about 35 a day per project | Same | No |

![Three horizontal strips showing when each default-branch check passed or failed from Dec 22 to Dec 27. sase Master Gate was red 40% of the time in many short stretches. bob-cli Linux CI was red 27% of the time, mostly one long stretch. bob-cli macOS CI was red 96% of the time.](master_state.png)

*The two projects have different problems. bob-cli's long Linux break came from one commit
(`080a0cad1`, which failed the package check) and lasted 32 hours. A queue would have rejected
it. The macOS failures are what block bob-cli's releases today.*

- **sase:** any new commit on `master` makes the release PR out of date and voids its
  90-minute rehearsal. Only 21% of moments in the last 14 days were followed by 90 quiet
  minutes, so shipping means holding agents.
- **bob-cli:** its train tags the tested commit and merges the version bump back into
  `master`, so moving commits don't hurt it. It has still not shipped since v0.10.0 on Dec 16.
  Its release needs macOS and packaging checks to pass, but a landing does not.

## The hardest part: landing stops being instant

```mermaid
---
title: "When is an agent's work really on master?"
accTitle: "Landing today compared with queue mode"
accDescr: "Today a finished agent is on master in seconds. In queue mode a pull request waits for tests and may be rejected after the agent has ended."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 24
    wrappingWidth: 230
---
flowchart TB
  subgraph PRM["Queue mode (proposed)"]
    direction TB
    A2["`**Agent finishes**<br/>and its turn is over`"]
    Q2["`**Pull request waits**<br/>while the queue tests it`"]
    M2["`**On master**<br/>already tested`"]
    N2["`**Next work starts**<br/>must wait for the merge`"]
    X2["`**Rejected**<br/>no agent left to fix it`"]
    A2 --> Q2
    Q2 -->|"passes, about<br/>12 to 17 min"| M2
    Q2 -->|"fails"| X2
    M2 --> N2
  end
  subgraph NOW["Today"]
    direction TB
    A1["`**Agent finishes**`"]
    M1["`**On master**<br/>tested afterwards`"]
    N1["`**Next work starts**<br/>next phase, other repo, your install`"]
    A1 -->|"seconds"| M1
    M1 --> N1
  end
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  class A1,A2,N1,N2 focus
  class M1,M2 outcome
  class Q2,X2 risk
  style NOW fill:none,stroke:#3B78C2
  style PRM fill:none,stroke:#C0392B
```

*Queue mode adds a wait and a new way to fail, both after the agent has ended. SASE has to
track each landing, hold back dependent work, and start a repair when a PR is rejected.*

![Bar chart comparing sase and bob-cli over 14 days. Commits that are one phase of a larger epic: 55% and 77%. Agents that land in more than one repo: 14% and 29%. Moments followed by 90 quiet minutes: 21% and 26%.](landing_dependence.png)

*This is most of your traffic, not an edge case, and bob-cli depends on it more than sase.*

| | sase | bob-cli |
| --- | --- | --- |
| **Hardest piece** | Epic chains, plus `sase-core`: 37 of the 77 agents that landed in it also landed in sase | Changes that span repos: 89 agents landed in both bob-cli and bob-plugins, 22 in bob-cli and bob-mac-capture |
| **Added wait per landing (simulated)** | 17 min typical, 43 min at the 95th percentile | 12 min typical, 58 min at the 95th percentile, because landings come in bursts |
| **Cost to a 10-phase epic, one phase at a time** | About 3 hours | About 2 hours |
| **False failures today** | Up to 11% of runs | About 1% of runs |

GitHub cannot merge PRs in two repos as one step. If the plugin half lands and the bob-cli
half is rejected, half of the change is live.

## Questions to answer before you begin

The first three block the design. The rest can wait until it is being planned.

1. **Which problem is this for?**
   *My pick:* keeping broken commits off `master`. Handle releases separately, and keep human
   review for the few changes where you ask for it with `#pr`.
2. **What does the next agent build on while a PR waits?** It can wait for the merge, or start
   from the unmerged branch. This is open bead `sase-1r3`.
   *My pick:* wait for the merge. It is simpler, and it adds roughly 15–25% to the current gap
   between phases. Revisit it if epics become too slow.
3. **How do changes that span repos land?**
   *My pick:* put only the main repo behind the queue. Linked repos land first and must keep
   working with the old main repo.
4. **Which checks must pass to merge, and who owns the rest?** bob-cli's macOS run has a
   median of 47 minutes, too slow for every landing.
   *My pick:* only the fast checks block merging. Any other check that can block a release gets
   a named owner and a deadline.
5. **Who may skip the queue?** Agents push with your GitHub account, so an exemption for you
   exempts every agent. bob-cli's release and docs workflows also push straight to `master`.
   *My pick:* no exemption for you, and a separate GitHub App identity for those workflows.
6. **What result would make you stop?**
   *My pick:* don't enforce the queue until false failures are under 3% and 95% of landings
   take under an hour.

## Where to begin

1. **Fix how sase releases.** Let the train pin one tested commit and carry on while `master`
   moves, as bob-cli's does. sase's release PR works differently, so this needs a short design
   first.
2. **Get bob-cli's macOS checks green and give them an owner.** The last pass on `master` was
   Dec 22.
3. **Answer questions 1–3 and record the decision.** It must replace the part of
   `decisions:ci-two-speed-split` that rejected a merge queue. Two bob-cli decisions also name
   a move to PRs as a reason to reopen them: `bob-cli-releases-ride-a-daily-train` and
   `release-bumps-merge-back`.
4. **Build queue mode against a throwaway repo.** Make it a per-project setting that is off by
   default. October's [four-epic
   plan](../../202610/merge_queue_fence_reassessment_and_epic_split/merge_queue_fence_reassessment_and_epic_split.md)
   already covers this as Epic C.
5. **Pilot on bob-cli with standalone tasks, then move to epics, then sase.** October's plan
   covered sase only. I would start with bob-cli because its checks rarely fail by accident, so
   a rejected PR will usually mean a real problem.

**What already exists:** SASE's host can open PRs through `#pr`. Both `sase` and `bob-cli` are
public repos owned by organizations, so GitHub's queue is available to them. One known bug must be
fixed first: `sase-github` reports a PR as merged as soon as `gh pr merge` succeeds, but with
a queue that only means it is in line.

## How sure am I?

- **Measured:** check results, landing rates, epic share and multi-repo share. Sources are
  GitHub Actions runs from Dec 22–27 and 14 days of commits, matched by their `SASE_AGENT` and
  `SASE_BEAD` footers.
- **Simulated:** the added waits. I replayed real push times and check durations through a
  two-at-a-time queue. It leaves out each PR's own first checks, so real waits will be longer.
- **Estimated:** false failures. I counted single failed runs that were followed by a pass.
  Some were real bugs fixed at once, so 11% for sase is a ceiling.
- **Not tested:** no queue was turned on, and I did not design the sase release change.
- **Short window:** sase's gate was failing on nearly every push as recently as Dec 16, so five
  better days are not yet a trend.

**Earlier reports used:** [how the merge queue
works](../../202610/github_native_merge_queue_primer/github_native_merge_queue_primer__final.md),
[whether agents need PRs](../../202610/merge_queue_do_agents_need_prs.md),
[the effect on testing fixes](../../202610/merge_queue_impact_on_testing_agent_fixes.md) and
[what blocks sase 0.20.0](../ship_sase_0_20_0_ci_repairs.md).
