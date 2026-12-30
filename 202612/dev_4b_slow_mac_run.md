# Why did `dev-4b` take so long on the MacBook?

> **Research query:** Why did the `dev-4b` sase agent (on my macbook) take so long to run?
>
> 30 December 2026. Follows the 28 December finding that a remote `bob` build was slowing the same Mac.

## Answer

**It spent 51 of its 55 minutes waiting for `bob` to compile, and the compile never finished.** The Mac has 8 GB of
memory. Compiling `bob`'s main crate has needed about 9 GB there, so the Mac swaps to disk and the build crawls. athena
does the same build in a little over 3 minutes.

The agent tried twice and hit its own time limit both times. You stopped it at 12:15, before it had written any of its
report. `dev-4b` is still open and needs a new run.

![Timeline of the dev-4b run. The agent worked for under 3 minutes, waited 30 minutes on a first build, worked for about a minute, then waited 21 minutes on a second build until it was stopped at 12:15.](dev_4b_slow_mac_run_timeline.png)

| Where the 55m 24s went | Time | Share |
| --- | ---: | ---: |
| Waiting on two build commands | 51m 18s | 93% |
| All other commands | 1m 46s | 3% |
| Model thinking and writing | 1m 27s | 3% |
| Starting up | 0m 54s | 2% |

The model, the queue and the Mac going to sleep were not the problem.

## What went wrong

```mermaid
---
title: "Why did the build never finish?"
accTitle: "Cause chain for the unfinished build"
accDescr: "The agent starts a debug build of bob and nothing on the Mac stops it. The bob_cli compile needs about 9 GB, the Mac has 8 GB, so it swaps and the compile outlasts the time limit. The compiler is killed, its work is lost, and the agent starts the same compile again."
config:
  flowchart:
    rankSpacing: 22
    nodeSpacing: 40
    wrappingWidth: 260
---
flowchart TD
  A["`**Agent starts a debug build**<br/>for extra end-to-end tests`"]
  B["`**Compiler loads bob_cli**<br/>1.2M lines at once, ~9 GB`"]
  C["`**The Mac runs out of memory**<br/>8 GB in total, so it swaps`"]
  D["`**Command hits its time limit**<br/>30 min, then 20 min`"]
  E["`**Compiler is killed**<br/>unfinished work is lost`"]
  A ==>|"no guard on the Mac"| B
  B ==>|"needs more than exists"| C
  C ==>|"slows the compile"| D
  D ==>|"stops"| E
  E -.->|"agent tries<br/>again, once"| B
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class A,B focus
  class C,D,E risk
```

*The build could not fit in memory, so a longer wait or a second try was unlikely to help.*

1. **The crate is too big for this Mac.** `bob_cli` is about 1.2 million lines, and Rust compiles a crate as one unit.
   The libraries took 72 seconds. Then the compiler spent almost 26 minutes just reading and checking `bob_cli`.
2. **Nothing stopped it.** athena and apollo queue this crate until enough memory is free; athena asks for 14 GB. The
   Mac has no such check. The 28 December report advised keeping `bob` builds off the Mac, but no rule or guard followed.
3. **The second try repeated the first.** A killed compile leaves nothing to resume. The agent turned off debug
   information to save time, but that mostly shortens the last step, not the 26-minute one. It also ran two test suites
   alongside.
4. **The wait blocked everything else.** Two small commands sent with the first build sat behind it for 30 minutes. One
   of them needed 0.05 seconds.

![Two bar charts. Memory: the Mac has 8 GB, the bob_cli compile peaked at 8.8 GB, athena requires 14 GB free. Build time: athena 3m 16s, the Mac on 28 December 14m 12s, the Mac on 30 December over 30 minutes and unfinished.](dev_4b_slow_mac_run_memory.png)

*The Mac did finish a `bob` build on 28 December, in 14 minutes, so other load on the day matters too.*

**One extra load is confirmed.** An agent on apollo (`bob-cli-1ax.1.9`) ran a 6-minute Swift build on the Mac over SSH,
from 11:41 to 11:47, during the first build.

**The build was also optional.** Your request was for a report on a finished feature, and the installed `bob` already
had it. The agent wanted a debug build for its crash tests. It ran those against the installed `bob` anyway, and all 9
failures were tests that only a debug build can pass. The same suite took about 2 minutes on athena and 10 on the Mac.

## What to do

| | Action | Effect |
| --- | --- | --- |
| **Now** | Run `dev-4b` again on athena. If it must run on the Mac, add "use the installed `bob`, do not compile it" to the prompt. | Removes the 51-minute wait |
| **Next** | Add a build guard on the Mac: refuse the four largest crates when an agent starts them, and say to build on athena. Leave your own installs and `sase update` alone. Filed as `sase-29g`. | Stops this for every agent, local or over SSH |
| **Not worth it** | Longer time limits, fewer build jobs or less debug information. | One compiler process needs the memory, so none of these fix it |

## How sure is this?

- **Measured:** the time split, both cut-offs, the build stages (from file times), the 0.05-second command, the test
  failures and the Swift build.
- **Inferred:** that memory caused the slowdown. Nothing recorded the compiler's memory during this run. The 8.8 GB is
  macOS's own record of an optimized build of the same crate on 28 December; a debug build may need somewhat less. Two
  signs from this run agree: macOS shut down 100 idle background processes at 11:35–11:36, and 5.4 GB was in swap just
  after the first build died.
- **Side effect:** 33 SASE jobs on the Mac timed out between 11:40 and 12:19, after none from 09:50 to 11:39. This may
  help explain `sase-27a`.
- **athena's time** is for a nearly identical version, with some libraries already cached. `bob_cli` itself is never
  cached there.

## Sources

- The run's transcript, tool log and build folder on the Mac, plus macOS's kernel log and diagnostic reports.
- `bead:dev-4b`, `bead:sase-27a` and `bead:fleet-4g`, whose report is `research:202612/mac_cpu_load_remote_agents.md` in
  the `fleet` project.
- [Cutting SASE's CPU use on the MacBook](macbook_sase_cpu_diet/macbook_sase_cpu_diet__final.md), which set remote Rust
  builds aside as a separate task.
- Build queue and per-machine Cargo settings: `home/bin/executable_sase-rustc-wrapper` and
  `home/dot_cargo/config.toml.tmpl` in `chezmoi`.
