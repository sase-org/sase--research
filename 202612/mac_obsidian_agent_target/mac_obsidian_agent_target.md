# Running SASE agents on the MacBook from Obsidian (`sase @mac`)

> **Research query:** What is the best way to add support for targeting my MacBook (`@mac`)
> when launching SASE agents from Obsidian tasks? Critique the plan in general: is it a good
> idea, and would you take a different approach? Clearly call out any justified changes to
> the requirements, and end with a recommended solution.

![Infographic titled "Run a MacBook agent from Obsidian": a "sase @mac" task leads to a MacBook, used for work that needs a logged-in session while routine troubleshooting stays on athena over SSH; run one agent at a time on 8 GB of memory, answer gates in Obsidian through the Mac's gateway, check hourly and update at most daily, and keep research mode on so the Mac can arm tasks for athena](mac_obsidian_agent_target_infographic.png)

## Bottom line

**Build it, but keep it small.** Make the Mac a third Bob machine beside athena and
apollo. This needs one bob-cli change, one small `sase update` fix, some configuration,
and [an hourly job that updates SASE](#update-once-a-day-when-it-is-safe) when it is safe.

- **The syntax already works.** `sase @mac` is parsed today, and capture already spells it
  `%sase:mac`. [Only the name is missing](#let-a-bob-machine-list-its-hostnames): Bob
  compares a machine's name with its hostname, and the Mac's is
  `kellys-macbook-pro-local`.
- **You need the gateway to answer gates from Obsidian.** The Mac's own TUI answers them
  without it. Run it anyway: athena's uses about 21 MB.
- **Agents are the memory cost, not the gateway.** Five of the six agent runners on athena
  now use 450 to 720 MB each, before the model's own process. The Mac has 8 GB and is already using
  2.4 GB of swap. Allow one agent at a time.
- **Updating at night is the right idea.** Each December update compiled Rust for 8 to 14
  minutes on the Mac. It needs guards, not a different time of day.
- **Do not turn research mode off on the Mac,** as three of the reports suggest. It would
  [stop you arming research tasks for athena](#why-research-mode-has-to-stay-on) from
  Obsidian on the Mac.

_Consolidated research for bead `sase-254`, 26 December 2026. Merges the cdx, cld, grk and
gem reports with the lead's own checks of the code and the live Mac._

## Is this a good idea?

**Yes, for work that needs your logged-in session.** SASE runs on the Mac as a LaunchAgent
inside your desktop session. SSH cannot reach that session's Keychain or screen.

Three limits are worth accepting up front:

1. **Most Mac troubleshooting should stay on athena over SSH.** That agent survives the Mac
   sleeping, rebooting or having a broken SASE. The cld report found 171 of 2,176 December
   runs on athena already did this.
2. **The Mac goes away.** On battery it sleeps after 1 idle minute. A `@mac` task then
   waits, and no other machine takes it over. That is Bob's existing rule, and it is the
   right one here.
3. **It is not computer use.** It puts an agent in the right session. Controlling apps also
   needs macOS permissions and a tool that works from a SASE agent. Treat it as a separate
   project.

## Your notes, answered

| You wrote | Answer |
| --- | --- |
| "I need the gateway running on my MacBook, right?" | Yes, for the Agent Card in Obsidian. Each card talks only to the gateway of the machine that ran the task. Tailscale already forwards to the right port, but nothing is listening. |
| "As fast as possible" | Expect about two minutes from tag to launch, like athena (median 111 seconds). The limits on the Mac are memory and Rust builds, not polling. |
| "A daily cronjob in the middle of the night" | Yes, as an hourly check that runs at most one update a day. The Mac was awake at 03:30 on 5 of the last 6 nights. |
| "Troubleshooting my MacBook" | Use athena over SSH unless the task needs your session. |
| "Target my MacBook using `@mac`" | Yes. Obsidian and capture read the same machine list, so neither needs code. |

## Changes to your requirements

1. **Narrowed:** `@mac` is for work that needs your desktop session. Use athena for code
   and for ordinary troubleshooting.
2. **Added:** one agent at a time on the Mac.
3. **Changed:** the update checks hourly and
   [runs once a day when it is safe](#update-once-a-day-when-it-is-safe), instead of at one
   fixed time.
4. **Added:** updating SASE must also
   [restart the gateway](#restart-the-gateway-after-an-update). Today `sase update` restarts
   only the scheduler, so the gateway would keep running old code.
5. **Added:** a [short pilot](#finish-the-pilot) that asks before each launch.
6. **Left out:** answering Mac gates from your phone. Obsidian mobile makes no gateway
   calls, and Telegram carries only athena's gates.
7. **Left out:** computer use, moving a task to another machine when the Mac is asleep, and
   waking the Mac.

## Recommended solution

### Check that the Mac can run an agent

**Step 0, for you, about 10 minutes.**

- **Check the Claude login.** SASE last read Claude usage on the Mac on 17 October, while
  Codex, Grok and Muse are current. It is probably signed out.
- **Run one small agent** with `sase run` and watch memory pressure. If one agent makes the
  Mac unpleasant to use, stop and keep using athena over SSH.

### Let a Bob machine list its hostnames

**Step 1, in bob-cli.** Add an optional `hosts` list to each `agents.machines` row,
defaulting to the row's name. Everything that decides ownership then uses the row's
**name**, `mac`. [The hostname-matching diagram](#figure-mac-hostnames) traces how
either Mac hostname would resolve to that name, which Bob would save so Obsidian can
select the Mac gateway.

<div id="figure-mac-hostnames">

```mermaid
---
title: "How would Bob match the @mac target?"
accDescr: "Today the hostname differs from mac. Under the proposal either listed hostname would identify the mac row, whose name directs Obsidian to the Mac gateway."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 24
    wrappingWidth: 262
---
flowchart TB
  subgraph PLAN["Proposed"]
    direction TB
    HOSTS["`**Mac hostnames**<br/>kellys-macbook-pro-local<br/>kellys-mbp`"]
    MAP["`**Bob**<br/>Matches the mac row`"]
    SAVE["`**Saved owner**<br/>dispatch_host = mac`"]
    CARD["`**Obsidian card**<br/>Selects the Mac gateway`"]
    HOSTS -.->|Uses either hostname| MAP
    MAP -.->|Saves the row name| SAVE
    SAVE -.->|Guides gateway choice| CARD
  end
  subgraph NOW["Today"]
    direction TB
    HOST["`**Mac hostname**<br/>kellys-macbook-pro-local`"]
    LOOK["`**Bob**<br/>Compares names directly`"]
    MISS["`**No match**<br/>The target is mac`"]
    HOST -->|Uses the hostname| LOOK
    LOOK -->|Names differ| MISS
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class HOST,LOOK focus
  class MISS risk
  class HOSTS,MAP,SAVE,CARD outcome
  class HOSTS,MAP,SAVE,CARD proposed
  style NOW fill:none,stroke:#3B78C2
  style PLAN fill:none,stroke:#2E7D4F,stroke-dasharray:5 3
```

_The hostname differs from `mac` today, so Bob would use the configured name for both ownership and gateway selection._

</div>

| Where | Change |
| --- | --- |
| `config/agents.rs` | Parse `hosts`. Refuse a hostname that matches two rows. |
| `agents/ownership.rs` | Report the current machine by its row name. |
| `agents/bind.rs` | Save that name as `dispatch_host`. Obsidian uses it to pick the gateway. |
| `vault_sync/marker.rs` | Use it to decide whether this machine is listed. |
| `gkeep/stage.rs`, `gkeep/stage_report.rs` | Show and compare the row name. |
| `agents/queued.rs` and other uses of the hostname | **Leave alone.** The note queue, mail and journals use the real hostname. |

- **Changing only the comparison is not enough.** `bind.rs` saves the hostname separately,
  so the Mac would create a note it could not update.
- **Write a new decision record.** `machine-owns-agent-request` says hosts compare by
  hostname. `servers-queue-note-writes` declined to name the Mac in config because its
  hostname drifted. The hostname is now pinned and the list covers both names seen.
- **If the hostname drifts again,** `sase bob doctor` already reports an error when dispatch
  is on and the machine is not listed.
- **sase-bob and bob-plugins need no code change.** Add a sase-bob test with `mac` as the
  current machine.

### Restart the gateway after an update

**Step 2, in sase.** Make `sase update` restart a running gateway as well as the scheduler
(`src/sase/main/update_restart.py`). Fix it there rather than in the update job, because you
also update from the TUI. athena and apollo benefit too.

### Turn it on

**Step 3, in chezmoi, then on the Mac.** Install the new Bob on the Mac **before**
adding the row. An older Bob there would not recognize itself, and tasks would wait with
no error on them. Older Bobs on athena and apollo ignore `hosts`, but should be updated
too.

In `bob/config.yml`:

```yaml
- name: mac
  hosts: [kellys-macbook-pro-local, kellys-mbp]
  label: MacBook
  color: green
  gateway_url: https://kellys-macbook-pro.tail297af1.ts.net
```

In `sase_kellys_mbp.yml`:

```yaml
max_running_agents: 1
service:
  procs:
    gateway: { enabled: true }
axe:
  routines:
    bob_dispatch: { jobs: { dispatch_tick: { enabled: true } } }
    bob_dispatch_lane: { jobs: { dispatch_lane: { enabled: true } } }
bob_sase:
  allow_public: true
  dispatch: { enabled: true }
  live_updates: { enabled: true }
```

Then, on the Mac:

1. Add and enable the `dev`, `fleet` and `roost` projects. Only `sase` and `bob-cli` are
   enabled now, and tasks for other projects are refused.
2. Restart the SASE scheduler. It reads the fast lane's settings only when it starts.
3. Run `sase mobile gateway pair`, then **Pair SASE gateway** in Obsidian. The code expires
   in five minutes.

### Update once a day when it is safe

**Step 4, in chezmoi.** Add an hourly `mac` job to the `cron:` data. `cronrun` already
prevents overlaps, skips brief background wakes and emails you about failures. The job
exits quietly unless all of these are true:

- the last successful update was more than 20 hours ago
- the Mac is on AC power
- no agent is running
- it is 01:00 to 06:00, **or** the last update was over 36 hours ago and the Mac has been
  idle for 30 minutes

It then runs `sase update -j` and `sase bob doctor`.

- **Treat a deferred update as a skip.** `sase update` exits 1 when a launch blocks it,
  which would otherwise email you.
- **This is allowed.** `decisions:global-install-is-human-only` limits agents and monitors,
  not cron. Use `sase update`, not `just install-dev` as grk suggests.
- **Bob is not included.** `sase update` does not update the `bob` program. Keep installing
  it from its CI builds.

### Finish the pilot

**Step 5.** After about five good launches, wait until no launch is pending. Then turn on
`approved_launch` in the Mac's config and run `sase bob dispatch handoff --apply`. Check
that it reports `authority: approved`, because it exits 0 even when it did nothing.
[The automatic-launch diagram](#figure-automatic-launches) shows where the pilot would stop
short of automatic launches: if one agent makes the Mac hard to use, or if the handoff is
unconfirmed.

<div id="figure-automatic-launches">

```mermaid
---
title: "When can the Mac launch agents automatically?"
accDescr: "Proposed pilot. Stop if one agent makes the Mac unpleasant to use. Otherwise ask first, then verify the handoff after about five good launches and no pending launch."
config:
  flowchart:
    rankSpacing: 12
    nodeSpacing: 26
    wrappingWidth: 244
---
flowchart TD
  OK{{"`**Mac usable with**<br/>**one small agent?**`"}}
  STOP["`**Stop the trial**<br/>Use athena over SSH`"]
  ASK["`**Proposed pilot**<br/>Ask before each launch`"]
  SWITCH["`**Enable approved_launch**<br/>Apply the dispatch handoff`"]
  CHECK{{"`**Does the handoff report**<br/>**authority: approved?**`"}}
  AUTO["`**Automatic launches**<br/>Handoff confirmed`"]
  WARN["`**Unconfirmed**<br/>Exit 0 can mean no change`"]
  OK -.->|No| STOP
  OK -.->|Yes| ASK
  ASK -.->|"After about five<br/>good launches and<br/>none pending"| SWITCH
  SWITCH -.-> CHECK
  CHECK -.->|No| WARN
  CHECK -.->|Yes| AUTO
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class OK,CHECK decision
  class ASK,SWITCH,AUTO outcome
  class STOP,WARN risk
  class OK,STOP,ASK,SWITCH,CHECK,AUTO,WARN proposed
```

_After about five good launches and no pending launch, verify that the handoff reports `authority: approved` because exit code 0 alone proves nothing._

</div>

## How to check it

Use a **new** task. Tags already in the vault when dispatch is first turned on are recorded
but never launched.

1. A `sase @mac` task shows `@mac`, asks to launch, and runs on the Mac.
2. A `#plan` task there raises a gate you can approve from its card.
3. A second `@mac` task waits for the first.
4. With the Mac asleep, a `@mac` task waits and starts after it wakes.
5. A `sase @apollo` task and a plain task still run where they did before.
6. On the Mac, you can still arm a research task for athena.
7. After an update, both the scheduler and the gateway have restarted.

**To back out:** pause dispatch on the Mac, let pending work finish, turn the jobs off, and
remove the `mac` row last.

## Open questions with defaults

| Question | Default |
| --- | --- |
| Which projects go on the Mac? | `dev`, `fleet` and `roost`. Leave out `body`, `cash`, `job` and `love`. |
| Launch automatically after the pilot? | Yes, like athena and apollo. |
| Block research swarms on the Mac? | No. If they become a problem, add a setting that affects only dispatch. |
| Keep the Mac awake during an agent? | Not now. On AC it does not sleep when idle. On battery, or with the lid closed, use a roost session. |

## Where the reports disagreed

| Question | Decision | Why |
| --- | --- | --- |
| How should Bob recognize the Mac? One `host` (cld, grk), a `hosts` list (gem), or a per-machine setting (cdx) | **`hosts` list** | The Mac has used two hostnames (`bob-cli-ew`). A list covers both and keeps the config file identical on every machine. The chezmoi cron data already lists hostnames this way. |
| Turn off research mode on the Mac? (cdx, cld, gem) | **No** | See [why research mode has to stay on](#why-research-mode-has-to-stay-on). |
| Allow public projects? cdx says not at first | **Yes** | Without it, tasks for public projects are refused. It has the same side effect as research mode. |
| One agent or two (grk)? | **One** | Memory, as in [the bottom line](#bottom-line). |
| Launch automatically, or ask first? | **Ask during the pilot, then automatic** | A new machine starts by asking anyway, which tests answering gates. The `approved_launch` flag alone does not change this. It also needs `sase bob dispatch handoff --apply`, which cld and grk leave out. |
| When to update? | **Hourly check, mainly 01:00 to 06:00** | grk and gem say a 3 a.m. job would almost never run. The sleep log says otherwise. grk's daytime slots would put long Rust builds in your working hours. |
| Add the Mac to athena's machine list (grk)? | **No** | Obsidian does not need it. A sleeping laptop would show as stale in athena's TUI. |
| Wake the fast lane for tags typed on the Mac (gem)? | **Not yet** | gem expects 15 to 25 seconds. A tag also has to wait for a full vault sync, which runs once a minute, so I don't expect that. |
| Trim idle SASE processes (gem)? | **Separate task** | SASE uses about 600 MB on the Mac while idle. But gem's main fix skips routines with nothing enabled, and `@mac` enables both Bob routines. |

### Why research mode has to stay on

When you arm a task in Obsidian on the Mac, `sase bob preview` runs **on the Mac, with the
Mac's settings**, even if athena will run the task. A sase-bob commit from today
(`bae7908`) adds an `arming` answer for this case. It ignores only the "wrong machine"
refusal. Its tests confirm that research mode being off still refuses research tasks, and
that a public project is still refused when `allow_public` is off.
[The arming-preview diagram](#figure-arming-on-the-mac) separates the one refusal the
preview ignores for an athena task from the two Mac settings that can still block it.

<div id="figure-arming-on-the-mac">

```mermaid
---
title: "Why can the Mac block a task for athena?"
accDescr: "The planned Task Card uses the Mac’s local arming preview. Only a wrong-machine refusal is ignored. Disabled research or public project access can each block arming."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 14
    wrappingWidth: 220
---
flowchart TD
  TASK["`**Planned Task Card**<br/>Arm a task for athena`"]
  PRE["`**Arming preview**<br/>Uses the Mac’s settings`"]
  TARGET["`**Wrong machine**<br/>Refusal ignored`"]
  RESEARCH["`**Research task**<br/>Refused if<br/>research mode is off`"]
  PUBLIC["`**Public project**<br/>Refused if<br/>allow_public is off`"]
  TASK -.->|Checks on the Mac| PRE
  PRE -->|Target is athena| TARGET
  PRE -->|For research| RESEARCH
  PRE -->|For public projects| PUBLIC
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class TASK,PRE focus
  class TASK proposed
  class TARGET outcome
  class RESEARCH,PUBLIC risk
```

_A task for athena can still be refused on the Mac if research mode or public project access is off._

</div>

The Task Card work in progress (`bob-cli-17y.1`) will use that answer. So:

- `modes.research: false` on the Mac would block research tasks meant for athena.
- `allow_public` is off on the Mac today, so arming a public project's task there would
  be refused too. Whichever work lands first should turn it on.

The one-agent limit already stops a swarm from overloading the Mac. It would only be slow.

## Later, if you want it

- **Stop compiling Rust on the Mac.** `sase-core` already publishes macOS builds to PyPI,
  most recently today. Using them would remove nearly all of the update time and could free
  the 9.2 GB build folder. This would help the Mac more than any other follow-up.
- **Use less memory when idle,** by choosing which SASE routines the Mac needs.
- **Start tags typed on the Mac sooner,** if two minutes proves annoying.

## Found along the way

**athena's login to apollo has expired.** `sase machine status` reports
`credential_expired`, so athena's TUI cannot show or control apollo's agents. `sase machine
repair apollo` with a fresh bundle fixes it. I did not file a bead, because this is an
expired login rather than a defect.

## How sure I am

- **Checked by the lead today:** the hostname, memory and swap, service state, enabled
  projects, sleep log, update times, provider usage dates, and the code paths named above.
  All checks were read-only.
- **Small samples:** 6 nights of sleep log, 12 athena launches, and 7 Rust builds (455 to
  824 seconds, median 584).
- **Estimated:** agent memory on the Mac. The numbers come from athena and count shared
  memory more than once. [Step 0](#check-that-the-mac-can-run-an-agent) measures it properly.
- **Not tested:** a real `@mac` launch, pairing with the Mac's gateway, and Keychain access
  from an agent there.
- **Worth checking in the pilot:** a launch approved over SSH may run in the SSH session
  instead of your desktop session. Answer from Obsidian or the Mac's own TUI.

## Sources

**Code read at:** sase `bfc3ac45f4`, bob-cli `d345828de`, sase-bob `bae7908`, bob-plugins
`b7a3d8d1`, chezmoi `338581b9`.

**Main sources**

- bob-cli decisions `machine-owns-agent-request`, `servers-queue-note-writes` and
  `mac-bob-comes-from-ci-builds`
- sase decisions `global-install-is-human-only` and `gates-never-block`
- sase-bob `docs/dispatch.md` (launch, authority handoff) and `docs/commands.md` (preview)
- bob-plugins `docs/agent-chips.md`, "Inline gateway gate answers"
- `plan:202612/task_card_agent_stage.md`, the Task Card work in progress
- The four source reports beside this file: [`__cdx`](mac_obsidian_agent_target__cdx.md), [`__cld`](mac_obsidian_agent_target__cld.md),
  [`__grk`](mac_obsidian_agent_target__grk.md) and [`__gem`](mac_obsidian_agent_target__gem.md)
