# Why is dev-4w running at weight 1 instead of 4?

> **Research query:** Why is the `dev-4w` agent running with a weight of 1 instead of 4? Workers should always use 4
> until Better Agent Roles (`sase-29t`) is complete, and workers in `+dev` should keep using 4 after that.

## Answer

**apollo's main `dev` clone is out of date, so sase never saw the `weight: 4` you already have on GitHub.** It is a
rollout gap in Better Agent Roles, not something you typed.

The first phase of that epic is already installed. It stopped reading `queue.role_weights` in your config and now
looks for `roles.worker.weight`, which each project sets for itself. sase reads that from the project's main clone, and
apollo's `dev` clone is from December 15.

```mermaid
---
title: "Where did dev-4w's weight of 4 get lost?"
accTitle: "Weight lookup for the dev-4w coder"
accDescr: "Three places are checked for a worker weight. None has one today, so the default of 1 is used. Updating the clone makes the third place answer 4."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 60
    wrappingWidth: 260
---
flowchart TD
  START["`**dev-4w coder starts**<br/>as a worker`"]
  Q1{{"Weight typed at approval?"}}
  Q2{{"Weight in your config?"}}
  Q3{{"Weight in dev's main clone?"}}
  ONE["`**Weight 1**<br/>the default`"]
  FOUR["`**Weight 4**<br/>what you want`"]
  START --> Q1
  Q1 -->|"No: you typed only 0.75x capacity"| Q2
  Q2 -->|"No: the old queue.role_weights<br/>key is now ignored"| Q3
  Q3 -->|"Today, no: the clone<br/>is from Dec 15"| ONE
  Q3 -.->|"After a pull, yes:<br/>GitHub already has it"| FOUR
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class Q1,Q2,Q3 decision
  class ONE risk
  class FOUR outcome
```

*sase checks three places for a weight. All three came up empty, so the coder got the default.*

## Who is affected

Weight that a new coder gets today:

| Machine | `sase` | `bob-cli` | `dev` | Commits missing from the `dev` clone |
| --- | :---: | :---: | :---: | :---: |
| apollo | ✅ 4 | ✅ 4 | ❌ **1** | 14 |
| athena | ✅ 4 | ✅ 4 | ❌ **1** | 5 |
| hypnos | ✅ 4 | ✅ 4 | ❌ **1** | 6 |

**Every other project I checked on apollo also gives 1.** Only these three projects set a worker weight, and the old
setting that covered the rest no longer works.

`dev-4w` is the only worker I found running at the wrong weight. apollo had 2 of 20 units in use, so it did no harm.

## Fix it

**1. Update the `dev` clone.** Run this on apollo, athena, and hypnos. All three clones are clean, and nothing needs a
restart:

```bash
git -C ~/projects/github/bbugyi200/dev pull --ff-only
```

This fixes `dev` for good, including after the epic lands.

**2. Cover your other projects until the epic lands.** In the chezmoi `sase.yml`, replace the dead
`queue.role_weights` setting with this, then run `chezmoi update` on each machine:

```yaml
roles:
  worker: { weight: 4 }
```

I tried this on a copy of apollo's config, and all five projects I tested gave 4. The epic's last phase must remove the
line again, or it will keep every project at 4.

**Leave `dev-4w` running.** Its weight is fixed once it starts, and its follow-up turns copy it, so neither fix changes
it. To raise a follow-up turn you write yourself, add `%q(w=4)`.

## How it happened

| December 31, EST | Event |
| --- | --- |
| 06:07 | `worker: { weight: 4 }` is pushed to `dev` |
| 07:08 | apollo installs the new roles code. Its `sase` and `bob-cli` clones update; `dev` does not |
| 09:13 | The `dev-4w` planner starts at 1, which is right for a planner |
| 09:30 | You approve the plan with `0.75x` capacity, and the coder starts at 1 |

The day before, `dev` coders on apollo still got 4 from the old setting.

I found nothing in sase that keeps a project's main clone current. apollo's `dev` clone has moved once since
November 8.

**One misleading clue:** `sase agent load` says `explicit weight` next to `dev-4w--code`. Nobody typed one. sase now
marks every worker that way.

## What the epic still needs

Its last phase (`switch`) checks that `dev` workers get 4 on each machine, but never updates the clones. As things
stand, that check would fail on all three. I noted this on `sase-29t.1`.

## How I checked

- **The cause:** I ran the installed sase's own weight rule on apollo with both versions of `dev`'s config. The clone's
  version gives 1, and GitHub's gives 4.
- **The approval:** its saved response has `capacity: 0.75x` and no weight.
- **athena and hypnos:** I read their clones, config, and today's agent records over SSH. I did not run the weight rule
  there.
- I changed nothing on any machine.

**Sources:** sase `4ccfd8195f` (new roles code), dev `2d9e78c` (worker weight), and
`plan:202612/worker_role_requests.md`, which warned that workers would weigh 1 without the project setting.
