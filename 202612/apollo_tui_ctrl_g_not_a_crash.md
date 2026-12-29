# Did the TUI Crash on Apollo?

**No. Your TUI is still running. It is paused behind the nvim that `Ctrl+G` opened, and it comes back when nvim closes.** Leave nvim with `:cq`, not `:q`: `:q` would launch an agent you don't want.

![Timeline: the first TUI is paused behind nvim from 19:30:21, and a second TUI starts at 19:34:16](apollo_tui_ctrl_g_timeline.png)

*The first TUI never exited. You now have two running.*

## What to do now

1. **Go to tmux window 4, press `Esc`, then type `:cq` and Enter.** The screen is blank, but nvim is in normal mode and waiting for input. If it doesn't respond, run `kill 578930` on apollo, which also cancels the draft.
2. **Quit that older TUI with `q`**. Keep the newer one in window 5. This frees about 2.4 GiB on a machine with 5.5 GiB available and no swap, and clears the stuck threads described below.

```mermaid
---
title: "Which way out of nvim is safe?"
config:
  flowchart:
    rankSpacing: 28
    nodeSpacing: 40
    wrappingWidth: 260
---
flowchart TD
  K["`**Ctrl+G in the TUI**<br/>opens nvim with the draft +dev`"]
  Q{{"`**How do you leave?**`"}}
  BAD["`**An agent launches**<br/>its whole prompt is +dev`"]
  OK["`**Draft cancelled**<br/>the TUI comes back`"]
  K --> Q
  Q -->|":q"| BAD
  Q -->|":cq"| OK
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  class K,Q focus
  class OK outcome
  class BAD risk
```

*SASE treats a normal exit as "send this prompt", even if you never typed anything.*

## Why it looked like a crash

- **`Ctrl+G` hides the whole TUI.** On the main screen it means "edit the last project tag in your editor". SASE hands the terminal to nvim without printing any message.
- **The nvim screen is blank.** From 19:39 to 19:44 window 4 showed no text at all, although nvim was open with `+dev` loaded.

**I don't know why nvim is blank.** Its own screen buffer is empty, so tmux is not hiding the text. With your nvim config on athena I tried resizing, switching windows, slow starts and opening nvim from a paused TUI, and it drew normally every time. I also can't tell whether it was already blank when you first looked.

## How I know it did not crash

| Check on apollo | Result |
| --- | --- |
| First TUI (process 1460444) | Running since Dec 27, still writing its 5-minute health record at 19:43 |
| What it is doing | Waiting for its child process, nvim, to exit |
| Crash log for this TUI | Empty |
| Freezes since its 18:22 restart | None over 5 seconds; the longest pause was 4.8 seconds |

I only read state on apollo. I did not type into, close or restart anything.

## What I recommend changing

| Change | Why | Status |
| --- | --- | --- |
| Treat an untouched draft as cancelled | An accidental `Ctrl+G` then `:q` should not start an agent | Filed as `sase-26x` |
| Print "waiting for your editor" on `Ctrl+G` | A paused TUI should say so | Suggested in `sase-26x` |
| Fix the stuck Git reads | See below | Already open as `sase-1mb`; I added this case |
| Turn off the main-screen `Ctrl+G` | Only if you never use it | Your choice |

To turn it off, add this to your SASE config. `Ctrl+G` inside the prompt box is separate and keeps working.

```yaml
ace:
  keymaps:
    app:
      start_last_vcs_macro_in_editor: "unbound"
```

**A separate bug in the same TUI:** two background threads have been stuck since 18:23:59, each waiting on a Git process that is waiting on it. This did not cause the blank screen. From the code, some details in the agent panel may stop loading until that TUI restarts.

## How the exits were tested

- **nvim:** real keystrokes in your nvim config on athena. `:q` exits with 0; `:cq` and `kill` exit with 1.
- **SASE:** the real `Ctrl+G` code with the launch step replaced by a recorder. Exit 0 sent `+dev` to launch; exit 1 cancelled. I did not start a real agent.
- **Code:** `_select_and_open_editor_for_home` and `_open_editor_for_agent_prompt` in `src/sase/ace/tui/actions/agent_workflow/`, at `14c543784c`.
