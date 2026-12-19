# Why sase-21h took nearly 18 minutes to start

**The agent started at 12:21:32 EST on December 19, 2026.** Bob approved
[sase-21h](https://github.com/sase-org/sase--beads/blob/main/pages/sase-21h/README.md)
in 12 seconds. Scheduled triage took nearly eight more minutes to start the
launcher. The launcher then spent most of its time checking agent names.
**No retry is needed.**

## Where the 17m 54s went

```text
12:03:38   Bead created
           ████████████████      8m 00s   Approval and scheduled triage
12:11:38   Launcher started
           ███████████████████▍  9m 42s   Preparing and launching the agent
12:21:20   Launcher exited successfully
           ▍                        12s   Worker startup
12:21:32   Agent running
```

**Before launch.** Bob recorded the grant at 12:03:50. The scheduled
`bead_task_triage` job handles submission separately. Its 12:03:12 pass was
already underway and recorded no admission or reason for this bead. The next
pass began at 12:09:48 and reserved the launch at 12:11:36.

**Inside the launcher.** Two rebuilds of the stale agent-name registry and
a later wait for its lock consumed **71% of the 9m 42s**. The second rebuild
repeated its scan after the registry changed. Each of the three scans parsed
about 108,000 files.

| Launcher time | Seconds | Share |
|---|---:|---:|
| Rebuild the name registry twice | 291.5 | 50% |
| Wait for the name allocation lock during launch | 122.8 | 21% |
| All other work, including publishing the assignment | 168.1 | 29% |

## Why it still looked queued

```mermaid
---
title: "Why did sase-21h survive the timeout?"
accTitle: "Two processes after the launch handoff"
accDescr: "Triage handed off the launch before it timed out. The launcher continued and the agent reached Running."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 26
    wrappingWidth: 235
---
flowchart TD
  A["`**12:11:38 · Handoff**<br/>Triage starts the launcher`"]
  B["`**12:11:49 · Timeout**<br/>Triage hits its 120s limit`"]
  C["`**12:18:39 · Assigned**<br/>Bead enters in_progress`"]
  D["`**12:21:20 · Success**<br/>Launcher exits with code 0`"]
  E["`**12:21:32 · Running**<br/>Agent starts on athena`"]
  A -.->|Triage job| B
  A ==>|Independent launch| C
  C --> D
  D --> E
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class A,C focus
  class B risk
  class D,E outcome
```

*Triage handed off the launch 11 seconds before timing out, so the launcher
continued independently.*

Bob keeps the task **Queued** until it can verify the worker. The bead’s
`in_progress` update recorded assignment. SASE confirmed the running agent
2m 53s later, and Bob’s record showed **Running** by 12:22:44.

**For faster launches**, prioritize reducing repeated full scans during name
checks. The trace measures the lock wait but leaves the holder unidentified.

### Evidence from athena

- `sase bead history sase-21h --format full`, `sase bead approved-launch status --json`
  and Bob’s dispatch record `becb6b5806ae`.
- Triage runs `20261219T120312_085785` and `20261219T120948_956484` (PID 35758),
  matched to
  `sase proc show y8r777p8dbm6 -f json` (same submitting PID, exit 0).
- `~/.sase/logs/tui_launch_timing.jsonl*` · trace `21c6a2b8bcb344849613922822a51519`,
  stages 14, 34 and 61. Nested times counted once.
- `sase agent list -a -j` · live run `20261219121854` in workspace 23,
  verified at 12:25 EST.
