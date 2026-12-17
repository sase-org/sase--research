# Athena moved `sase-1yx.10` from Claude to Codex

_17 December 2026 · 07:29 EST_

**Yes, the drain worked. No manual restart is needed.** SASE relaunched `sase-1yx.10`
under the same name with Codex (`gpt-6.3-astra`, xhigh). It was waiting before the
switch, so there was no Claude conversation to resume. It can start model work once
`sase-1yx.8` finishes, its bead closes and runner capacity is available.

```mermaid
---
title: "What changed for sase-1yx.10?"
accTitle: "The same dependency before and after the provider switch"
accDescr: "The original Claude waiter and its Codex replacement both require phase .8. Phase .8 in turn requires phase .6."
config:
  flowchart:
    nodeSpacing: 50
    rankSpacing: 26
    wrappingWidth: 240
---
flowchart TD
  OLD["`**Before · Claude**<br/>Opus · PID 125509`"]
  NEW["`**After · Codex**<br/>Astra · PID 1621397`"]
  EIGHT["`**Phase .8**<br/>Also routed to Codex`"]
  SIX["`**Phase .6**<br/>Work in progress`"]
  OLD -->|waited for| EIGHT
  NEW ==>|still needs| EIGHT
  EIGHT -->|needs| SIX
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  class OLD muted
  class NEW outcome
  class EIGHT,SIX decision
```

_The drain replaced the process but kept the dependency. Phase .8 still needs phase .6
to close._

**A second launch explains the current PID.** At 07:28, a separate `sase bead work`
launch replaced the drain's process. The new .10 (PID 1859422) also chose Codex and
entered `WAITING` at 07:28:54. Its recorded blocker is .8. There was only one Claude
drain.

## Why the switch looked slow

At 07:00:21,
[disabling Claude in the TUI](https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/docs/reference/tui/launch-control.md#automatic-provider-drain)
triggered the drain. The hard disable lasts until 20:00 EST on 19 December unless
changed. Claude's weekly all-model allowance showed 0% remaining. The prompt used
`@xlarge`, so SASE could choose Codex without a manual override. It
[restarted one agent at a time](https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/src/sase/agent/_drain_execute.py#L17-L29).
**`sase-1yx.10` was fourth of five.** Its new process entered the wait at 07:15:55.

| Agent in `sase-1yx` | Recovery saved | Codex launch submitted | At 07:22           |
| ------------------- | -------------: | ---------------------: | ------------------ |
| `.6.1.12.1.land`    |       07:02:04 |               07:04:52 | Running            |
| `.6.1.land`         |       07:05:09 |               07:08:29 | Waiting            |
| `.land`             |       07:08:44 |               07:11:35 | Waiting            |
| **`.10`**           |   **07:11:51** |           **07:14:41** | **Waiting for .8** |
| `.8`                |       07:15:23 |               07:17:48 | Waiting for .6     |

The drain finished at **07:18:06** with **5 relaunched, 0 skipped, 0 failed**.
`sase agent drain claude --dry-run` found zero remaining moves. At 07:22 only the first
replacement had invoked Codex. For .10, `llm_provider=codex` records the route. The host
sets
[`exec_llm_provider`](https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/src/sase/llm_provider/_invoke_provider_setup.py#L82-L91)
at invocation, and the field was absent on both .10 replacements.

## What to fix

1. **Correct the status display.** `sase agent show`
   [labels every unfinished agent RUNNING](https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/src/sase/agents/cli_show.py#L41-L56).
   I saw this on both .10 and .8. Use the same status and blocker as
   `sase agent list -j`, and test that both views agree before and after release.
2. **Show progress and measure the delay.** The five intervals in the table total **14m
   13s of 17m 44s** (80%). They include
   [stopping the old runner and releasing its name](https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/src/sase/agent/_restart_execute.py#L40-L112).
   The records cannot separate those costs. Show the current agent, position and step
   timings in Procs. Keep
   [JSON output](https://github.com/sase-org/sase/blob/a83f10217fbf3d2e024ca4e44f8995a9a121f21e/src/sase/agents/cli_drain.py#L204-L224)
   as a single result. Show “4/5 · .10 relaunched on Codex · waiting for .8” once the
   new runner confirms its state.

**Evidence on Athena.** The completed result is available with
`sase proc show 3s63w4nzgn7e --all-lines --output-only`. The original .10 metadata
survives in `~/.sase/restarts/20261217071151-sase-1yx.10/agent_meta.json`. The later
launch replaced the first Codex run's directory. Under
`~/.sase/projects/gh_sase-org__sase/artifacts/ace-run/202612/17/`, the live
`20261217072815/agent_meta.json` records `prompt_source_surface=bead_work`. The
`waiting.json` files in `20261217072815` and `20261217072813` confirm the two
dependencies.
