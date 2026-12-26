# Running agents on the MacBook from Obsidian (`sase @mac`)

_Research for bead `sase-254` · researcher cld · 26 December 2026_

## Short answer

**Build it, but keep it narrow.** Most of it already exists. Bob tasks can already name a
machine: `sase @apollo` has worked since 22 December. The Mac needs one small Bob change,
some configuration, and one provider login.

- **What blocks `@mac` today is a name.** Bob compares a machine's name with its hostname.
  The Mac's is `kellys-macbook-pro-local`, so a machine called `mac` would never match.
- **You need the gateway only for answering from the Obsidian card.** The Mac's own TUI
  answers gates without it. Run it anyway: athena's uses 21 MB of memory.
- **The agent is the expensive part, not the gateway.** SASE already uses about 650 MB on
  the Mac while running no agents. One agent adds roughly 550 MB, on an 8 GB machine that
  is already swapping.
- **Most Mac troubleshooting doesn't need this.** Agents on athena already reach the Mac
  over SSH, and that keeps working when the Mac sleeps or restarts. `@mac` earns its place
  for work that needs your logged-in session.
- **It doesn't give you computer use.** Claude Code's version is unavailable in the `-p`
  mode that SASE uses.

## Your questions

| You wrote | Finding |
| --- | --- |
| "I need the gateway running on my MacBook, right?" | Only for the card in Obsidian. Each card talks to the gateway of the machine that launched the run, so a Mac run needs a Mac gateway. The Tailscale route to it already exists. It returns 502 because nothing is listening. |
| "As fast as possible since my MacBook has low resources" | Polling adds almost nothing: both Bob dispatch processes already run on the Mac with their jobs switched off. Limit the Mac to one agent, with no research swarms. |
| "A daily cronjob in the middle of the night" | Good idea, but a fixed time will miss nights. The Mac was fully awake at 03:30 on 5 of the last 6 nights. Last night the battery ran out. |
| "A step towards computer use?" | A small one. An agent started by SASE on the Mac runs in your desktop session, which SSH can't reach. Controlling apps is a separate project. |
| "Target my MacBook using `@mac`" | Yes, after the name fix. The capture menu and Obsidian pills read the same list, so they need no change. |

## What is already there

I checked athena, apollo and the Mac live. The Mac was awake, so these are readings.

| Piece | State on the Mac |
| --- | --- |
| SASE, sase-bob | Same versions as apollo; `sase bob doctor` reports 0 errors |
| SASE service | Running as a LaunchAgent in your desktop session (`gui/503`) |
| Bob dispatch jobs | Installed, switched off |
| Gateway | Installed, switched off; Tailscale Serve already points at port 7629 |
| GitHub over SSH | Works |
| Codex, Grok, Muse | Usage readings are minutes old, so these logins work |
| **Claude** | **Probably signed out.** Its last good usage reading is 69 days old. SSH can't read the Keychain, so confirm this on the Mac. |
| Enabled projects | Only `sase` and `bob-cli`; `dev`, `fleet` and `roost` are missing |

Apollo was added with configuration alone (chezmoi `659fa3d5`), because its hostname is
already `apollo`.

## Is this a good idea?

**Yes, for a small set of jobs.** SSH sessions on the Mac run in macOS's `Background`
session. They get "User interaction is not allowed" from the Keychain and have no desktop.
An agent started by SASE's LaunchAgent avoids that limit. That is the real benefit.

**The plan has four weak spots:**

1. **Troubleshooting is mostly solved.** In the last 14 days, 171 of 2,176 December agent
   runs on athena ran an `ssh`, `scp` or `rsync` command against the Mac. An agent fixing
   the Mac is safer running somewhere else, because it survives a sleep, reboot or crash.
2. **The Mac goes away.** On battery it sleeps after 1 minute idle, and SASE has no sleep
   protection on macOS. No other machine takes over a waiting task, by design.
3. **Coding work doesn't fit.** Seven recent SASE updates on the Mac took 7 to 14 minutes
   each. An agent building `sase` or `bob-cli` there would hurt whatever you are doing.
4. **Phone answers won't work.** Obsidian on mobile makes no gateway calls, and only athena
   runs the Telegram connection. You answer Mac gates at the Mac.

A waiting gate costs nothing. The agent's turn ends when it raises one
(`decisions:gates-never-block`), so the Mac can sleep until you answer.

## Options

| Option | Load on the Mac | Reaches your desktop session | Verdict |
| --- | --- | --- | --- |
| **A. Add the Mac as a third Bob machine** | One agent at a time | Yes | **Recommended** |
| B. Agent on athena, commands over SSH | Almost none | No | Keep as the default for troubleshooting. Works today. |
| C. athena launches with `%dispatch:mac` | One agent, plus polling from athena | Yes | Reject. Bob refuses `%dispatch` in task blocks, and it needs a login that expires every 90 days. |
| D. Set the Mac's hostname, or `HOSTNAME`, to `mac` | Same as A | Yes | Reject. Bob also uses that name for the note queue, sync conflicts and Gmail. |
| E. Make `@mac` secretly mean option B | Almost none | No | Reject. The label would say the wrong machine, and it can't do the one thing SSH can't. |

## Changes I would make to the requirements

These differ from what you wrote:

1. **Changed: `@mac` is for desktop-session work, not general work.** Use athena with SSH
   for ordinary troubleshooting, and athena or apollo for code.
2. **Added: one agent at a time, and no research swarms on the Mac.** A swarm runs several
   agents at once. Plans stay allowed, but an approved epic would run its phases on the
   Mac, so don't plan large work there.
3. **Changed: the update runs "once a day when it can", not at a fixed time.** It checks
   hourly and runs only when it is safe.
4. **Changed: the update must also restart the gateway.** `sase update` restarts only the
   scheduler, so the gateway would keep running old code.
5. **Added: stop the Mac idling to sleep while an agent runs.**
6. **Left out: phone and Telegram answers for Mac gates, and computer use.**
7. **Left out: enrolling the Mac in athena's machine list.** Obsidian doesn't need it. It
   would add polling, and the work that stops that polling from overloading a gateway
   (`sase-1j1`) has one phase left.

## Recommended solution

### 1. Prove the Mac can run an agent

Do this before writing code. On the Mac, sign in to Claude, then run one small agent with
`sase run` and watch memory. If one agent makes the Mac unpleasant to use, stop here and
use option B.

### 2. Let a Bob machine have a different hostname (bob-cli)

Add an optional `host` to each `agents.machines` row, defaulting to `name`:

```yaml
- name: mac
  host: kellys-macbook-pro-local
  label: MacBook
  color: green
  gateway_url: https://kellys-macbook-pro.tail297af1.ts.net
```

| Where | Change |
| --- | --- |
| `config/agents.rs` | Parse `host`; refuse duplicates and clashes with another row's name |
| `agents/ownership.rs` | Report the current machine by its configured name |
| `agents/bind.rs` | Save that name as `dispatch_host`, which picks the card's gateway |
| `vault_sync/marker.rs` | Use it when checking whether this machine is listed |
| `agents/queued.rs` | **Leave alone.** The note queue is enrolled under the real hostname. |
| `gkeep/stage.rs` | Show the configured name; it prefers the raw `host` today |

- **Safe to roll out in stages.** Bob and the Obsidian plugins ignore unknown keys in a
  machine row. An older Bob on the Mac would refuse to dispatch, not misroute.
- **Needs a new decision record in bob-cli.** `machine-owns-agent-request` says hosts
  compare by hostname slug, and accepted records are not edited.
- **sase-bob probably needs only tests and docs.** It takes the current machine from Bob.

### 3. Turn it on (chezmoi)

Add the row above to `bob/config.yml`, and this to `sase_kellys_mbp.yml`:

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
  allow_public: true # same authority as athena and apollo
  dispatch: { enabled: true }
  modes: { research: false } # refuses #research_swarm on the Mac
  live_updates: { enabled: true }
feature_flags: { approved_launch: true }
```

Then:

1. Install the new Bob everywhere, then apply the config on athena, the Mac and apollo, in
   that order.
2. Enable the projects that Mac tasks will use, probably `dev`, `fleet` and `roost`.
   Without this, those tasks are refused.
3. Restart the scheduler. It reads the fast lane's settings only at startup.
4. Run `sase mobile gateway pair` on the Mac and pair Obsidian with it once.

**Expected start time:** about two minutes. Athena's median is 112 seconds and apollo's is
126. A tag typed on the Mac skips the fast lane, which wakes only for changes that arrive
by sync, so it waits for the once-a-minute check. Leave that alone unless it annoys you.

### 4. Keep the Mac awake during a run (sase)

On macOS, have the agent runner hold `caffeinate -i` until it exits. This helps any Mac
user. It does not cover a closed lid, so use a roost session for that.

### 5. Update once a day when it is safe (chezmoi)

Add an hourly Mac job through the existing `cron:` data and `cronrun`. Cron never makes up
a run it slept through, so an hourly check is the simple fix. `cronrun` already skips brief
background wakes, prevents overlaps and emails you about failures.

The script exits quietly unless **all** of these hold:

- the last successful update was over 20 hours ago
- the Mac is on AC power
- no agent is running
- it is between 01:00 and 06:00, or the last update was over 36 hours ago and the Mac has
  been idle for 30 minutes

It then runs `sase update`, restarts the gateway and checks `sase bob doctor`. Update the
`bob` binary in the same job, because sase-bob depends on its data format. Skip plugin
deployment, which can ask you to restart Obsidian.

This fits `decisions:global-install-is-human-only`, which restricts agents and monitors,
not cron. **The risk is an unattended update to a broken `master`.** A macOS install
failure was filed only today (`sase-253`), so keep the final check.

### How to check it

1. A `sase @mac` task starts on the Mac, and its chip says `@mac`.
2. A `#plan` task there raises a gate that you can approve from the card.
3. A `sase @apollo` task and a plain task still run where they did before.
4. A second `@mac` task queues instead of starting.
5. With the Mac asleep, a `@mac` task added elsewhere waits, then starts after wake.

## Later, if you want it

- **Computer use.** Anthropic's docs say it "isn't available in non-interactive mode with
  the `-p` flag". It also needs Accessibility and Screen Recording permission. A separate
  test should find a tool that works from a SASE agent, and which program macOS grants the
  permission to.
- **A lighter idle SASE.** The Mac runs 13 scheduler processes totalling about 480 MB. Two
  are the Bob ones, which use 72 MB with nothing enabled. Not starting a routine that has
  no enabled jobs would help every machine.

## Found along the way

**athena's login to apollo has expired.** `sase machine status` reports
`credential_expired`. These logins last 90 days, and this one dates from 9 September. Until
it is repaired, athena can't show or answer apollo's gates. Fix: `sase machine repair
apollo` with a fresh bundle. I did not file a bead, so the lead can avoid four duplicates.

## How sure I am

- **Measured today:** hostnames, versions, service state, memory, sleep log, update times
  and network routes. All checks were read-only.
- **Estimated:** memory per agent. It comes from agents on athena and apollo (runner about
  400 MB, `claude` about 140 to 180 MB). macOS may differ, so step 1 measures it.
- **Small samples:** the sleep log covers 6 nights. The start times cover 11 launches on
  athena and 8 on apollo.
- **Not tested:** a real `@mac` launch, Keychain access from an agent on the Mac, and
  pairing with a Mac gateway.

**Code read at:** sase `fe7f2fae5e`, bob-cli `d345828de`, sase-bob `392f904`, bob-plugins
`532a4b7f`, chezmoi `338581b9`.

**Main sources**

- sase-bob `docs/dispatch.md`: the tick, the short lane, `sase_block` dispatch
- bob-cli `docs/agents.md`, "Machine ownership"; decision `machine-owns-agent-request`
- bob-plugins `docs/agent-chips.md`, "Inline gateway gate answers"
- sase `docs/reference/integrations/remote-dispatch.md` and `plugins-update.md`
- [Claude Code: computer use](https://code.claude.com/docs/en/computer-use)
- [Apple: Scheduling Timed Jobs](https://developer.apple.com/library/mac/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html),
  on cron jobs missed during sleep
