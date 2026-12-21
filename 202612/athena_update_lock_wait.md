# Should You Worry About Athena's Stuck `sase update`?

**Not about the wait in your screenshot, but the update needs one small repair.** The wait was harmless and ended by itself at 16:50 on Dec 21, after 26 minutes. The update then failed for an unrelated reason: the shared cache that speeds up Rust builds on athena is broken. SASE still works, but Rust builds that use the cache will keep failing until you restart it.

![Timeline of three athena updates, each waiting while an escalation agent held the update lock](athena_update_lock_wait_timeline.png)

*In all three cases the update moved on within seconds of the escalation agent finishing. Only the latest one then failed.*

## Where things stand

| Part of athena | State at about 16:52 |
| --- | --- |
| SASE and plugin code | ✅ Updated and installed |
| SASE's Rust core | ✅ Works. The rebuild failed, so the existing 0.46.14 build stayed in place |
| SASE background services | ✅ Running, restarted at 16:50 |
| Your open TUI | ⚠️ Still on the older code until you restart it |
| Rust builds that use the cache | ❌ Failing, for agents as well as updates |

## What to do

**1. Restart the build cache on athena.** This can interrupt a build in progress, but builds that use the cache are failing anyway. I have not run it.

```bash
bash -c 'source ~/lib/poseidon_cache.sh && normalize_sccache_env && sccache --stop-server; TMPDIR=/tmp sccache --start-server'
```

**2. Run the update again** from the TUI. If it waits with the same message, an escalation agent is running: leave it alone. After 30 minutes the update gives up without changing any code, and you can retry later.

## Problem 1: the long wait

An update needs sole use of a lock, so that it never swaps SASE's code in the middle of a launch. Launches normally hold that lock only briefly. Escalation agents, which SASE starts to rescue stranded work, keep it by mistake for their whole run. This time it was `dev-1g--esc_7c7d4920`.

```mermaid
---
title: "Why does an escalation agent block updates?"
accTitle: "How the update lock leaks into an escalation agent"
accDescr: "A launch helper takes the shared update lock. When it starts sase bead work, that command adopts the lock and frees it once agents are launched, so updates proceed. When it starts sase run for a strand escalation, nothing adopts the lock, the agent inherits it, and updates wait until the agent exits."
config:
  flowchart:
    rankSpacing: 26
    nodeSpacing: 40
    wrappingWidth: 260
---
flowchart TD
  BOOT["`**Launch helper**<br/>takes the update lock`"]
  Q{{"`**What does it start?**`"}}
  BW["`**sase bead work**<br/>adopts the lock`"]
  RUN["`**sase run**<br/>ignores the lock`"]
  A1["`**Agent works**<br/>lock already freed`"]
  A2["`**Agent works**<br/>still holds the lock`"]
  U1["`**Update proceeds**`"]
  U2["`**Update waits**<br/>agent exit or 30 min`"]
  BOOT --> Q
  Q -->|"epic launch"| BW
  Q -->|"strand escalation"| RUN
  BW -->|"frees it after launch"| A1
  RUN -->|"agent inherits it"| A2
  A1 --> U1
  A2 --> U2
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class BOOT,Q focus
  class BW,A1,U1 outcome
  class RUN,A2,U2 risk
```

*An epic launch frees the lock once its agents start. An escalation launch passes the lock to the agent, which keeps it until it exits.*

The odd message, "one or more active readers did not record their identity", has the same cause: `sase run` never records itself as the holder, so the update has no name to show.

## Problem 2: the failed build

1. At 16:14 a build in agent `bob-cli-11x.4` happened to start the shared cache server (`sccache`), using a throwaway temp folder.
2. That folder was later deleted, but the server kept running and still tries to use it.
3. Every build sent to the server now fails with "Failed to create temp dir". Agents `dev-1e.1.2` and `sase-22a--code` hit this from 16:32, before your update did.

The TUI's error starts with a note about `sase-core` being "ahead of sase's compatibility window". Ignore that part; the note itself says no action is needed.

## Permanent fixes

| Bead | Problem | Fix |
| --- | --- | --- |
| `sase-22h` (new) | Escalation agents keep the update lock | `sase run` frees the lock once the agent has launched |
| `sase-1sp` (existing, evidence added) | A broken cache server breaks every build | Build without the cache when the server fails, and give the server a lasting temp folder |

## Evidence

- **Lock holder:** the agent's runner (PID 1807049) had the lock file open, and the kernel listed a shared lock on it. The runner finished at 16:50:06 and the update took the lock at 16:50:08.
- **Lock bug:** `strand_escalation_launch.py:371` starts `sase run` through a helper that hands over the lock, but only `sase bead work` ever accepts it. This dates from Dec 12 (`40c461f40d`). A small test with a temporary lock file showed the same behavior.
- **Cache bug:** the server (PID 3158237) has `TMPDIR=~/.cache/bob-short-tmp-3158130`, which no longer exists. A one-line test compile failed with the same error at 16:51.
- **Earlier waits:** 297 seconds on Dec 20 and 702 seconds on Dec 21. These are total update time minus logged command time, matched to when each agent finished. I did not observe the lock itself on those runs.
