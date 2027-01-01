# Composer Vim audit for the capture panel

> **Question:** What Vim-like behavior does the sase prompt composer support, and which
> of it is unlikely to be needed in Bob Mac Capture's capture panel?

## Short answer

The composer has a near-complete NORMAL mode, plus VISUAL and V-LINE. The capture panel
needs the editing core. It is unlikely to need these seven things:

1. **Search:** `/` `?` `n` `N` `*` `#` `g*` `g#`, and operators up to a match (`d/foo`, `dn`).
2. **Composer commands after `g`:** 22 commands for panes, stash, macros and launching.
   Three more are reachable only through `Ctrl+G`.
3. **Preview and jump:** `K` and `Ctrl+]`.
4. **Half-page scroll:** `Ctrl+D` and `Ctrl+U`.
5. **Number up and down:** `Ctrl+A` and `Ctrl+X`.
6. **Numbered-list upkeep:** renumbering on `o`, `O` and `J`.
7. **Relative line numbers** in NORMAL mode.

![Keyboard map. Most letter keys are marked build first. Search keys, K, composer commands after g, half-page, number and jump keys are marked skip.](composer_vim_audit_for_capture_panel_keys.png)

## Why these can go

Captures are short. Tasks created in the vault since November have a median of 3 lines,
and 95% have fewer than 10. In text that size, `f`, `w` and `j` reach anything quickly.

| Skip | Reason |
| --- | --- |
| Search | Little to search, and it is the composer's second-largest family of code. |
| Commands after `g` | They act on prompt stacks, which the panel does not have. The panel's own extras already live on `Ctrl+G`. |
| `K`, `Ctrl+]` | They look up sase macros, files and beads. The panel already previews the draft as you type. |
| `Ctrl+D`, `Ctrl+U` | Drafts rarely fill a page. In the panel, these keys already delete text, and `Ctrl+D` can also close a question. |
| `Ctrl+A`, `Ctrl+X` | `Ctrl+A` already moves to the line start. `r` changes a single digit. |
| Numbered lists | Capture bullets are `-`, `*` and `+`. |
| Relative numbers | They take width from a small editor to help with jumps of a few lines. |

![Bar chart of lines of Python per family. Core 3,189; search 2,500; preview and jump 1,982; composer commands 1,091; numbered lists 906; VISUAL 883; bullets 558; text objects 297; surround 295; number 51.](composer_vim_audit_for_capture_panel_code.png)

These are whole-file line counts. They show relative size, not the effort to write it in Swift.

**What would change this:** using the panel to write macros or edit long existing tasks.
Search and half-page scroll would then be worth another look.

## What to build

**First:**

- **Modes:** `Esc`, `i` `a` `I` `A` `o` `O`, `v`, `V`.
- **Motions, with counts:** `h j k l`, `w W b B e E`, `0 ^ $`, `f F t T ; ,`, `gg`, `G`.
- **Edits:** `d` `c` `y` with any motion or object, their doubled and capital forms,
  `x` `s` `r` `~` `J` `p` `P`, `u`, `Ctrl+R`, and `.` to repeat.
- **Objects:** words, quotes and bracket pairs, such as `ciw`, ``ci` `` and `di[`.
- **In VISUAL:** `d` `c` `y` `p` `o`.

**Later, in this order:**

1. **Surround** (`ys`, `ds`, `cs`, VISUAL `S`). It is already in the composer, Neovim and Obsidian setups.
2. **Paragraph moves** (`{`, `}`, `ip`, `ap`). Blank lines separate capture items, so
   `dap` would delete one whole item.
3. **Blank lines** (`[<Space>`, `]<Space>`), which the Obsidian setup also maps.
4. **The rest:** `ge` `gE` `%` `X`, case operators, indent operators, and `ae` for the whole draft.

**Already in the panel, ready to reuse:**

| Vim | Panel key today |
| --- | --- |
| `W` / `B` | `Ctrl+L` / `Ctrl+H` |
| `w` / `b` | `Ctrl+Shift+L` / `Ctrl+Shift+H` |
| `j` / `k` | `Ctrl+Shift+J` / `Ctrl+Shift+K` |
| `O` | `Ctrl+Shift+O` |
| `o` on a bullet | `Ctrl+J` at the line end |
| `gUU` / `guu` | `Ctrl+G` then `U` |

## Design points to settle

### 1. Esc already hides the panel

Add one layer to it: with text in the draft, Esc goes to NORMAL before it hides. Hiding
from INSERT then takes two presses. On an empty draft it still takes one.

```mermaid
---
title: "What should Esc do in the capture panel?"
accTitle: "Esc layers in a capture panel with Vim mode"
accDescr: "Esc first closes an open card or menu, then leaves INSERT when the draft has text, then clears a selection or half-typed command, and only then hides the panel with the draft kept."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 24
    wrappingWidth: 260
---
flowchart TD
  Q1{{"`**Card or menu open?**`"}}
  Q2{{"`**INSERT, with text?**`"}}
  Q3{{"`**Selection or half-typed command?**`"}}
  CLOSE["`**Close that layer**<br/>as today`"]
  NORMAL["`**Go to NORMAL**<br/>the one new step`"]
  CLEAR["`**Clear it**<br/>stay in NORMAL`"]
  HIDE["`**Hide the panel**<br/>draft kept, as today`"]
  Q1 -->|Yes| CLOSE
  Q1 -->|No| Q2
  Q2 -->|Yes| NORMAL
  Q2 -->|No| Q3
  Q3 -->|Yes| CLEAR
  Q3 -->|No| HIDE
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  class Q1,Q2,Q3 decision
  class CLOSE,HIDE muted
  class NORMAL,CLEAR focus
```

*Proposed: Esc still backs out one layer at a time, and NORMAL mode is one more layer.*

This fits Bob's existing rule that Esc, `Ctrl+[` and `q` each back out one layer
(`decisions:q-and-ctrl-bracket-mirror-esc`). In NORMAL, `q` is not typing, so it should act like Esc.

### 2. Deleting must not touch the clipboard

In the composer, every `d`, `c` and `x` also copies to the system clipboard. In the panel,
`%c` files whatever is on the clipboard, so a stray `x` would change the capture. Let only
`y` write to the system clipboard, and keep deleted text in an internal register for `p`.

### 3. Plain keys already mean something

In the panel, `.` `;` `,` `/` `=` `x` and `s` can trigger Bob's rewrites. NORMAL mode must
take the key before they do. It should also stop caret moves from requesting completion,
which they do today.

### 4. The mode has to be visible

The panel has no custom caret drawing today. Plan a NORMAL label, and a block cursor if it
proves practical.

## Composer quirks not to copy

| In the composer | In Vim |
| --- | --- |
| `j` / `k` forget the column after a short line | They remember it, and so do the panel's own up and down keys |
| `$` rests past the last character, so `$x` does nothing | `$x` deletes the last character |
| `Esc` from INSERT leaves the cursor where it is | It moves one left |
| `"ayiw` types `yiw` into the draft; `m`, `q`, `@` and marks leak the same way | The prefix takes the next key (filed as `sase-2b1`) |

The composer also has no named registers, marks, recordings, block selection, `R`, `gv`,
or sentence and tag objects. None of these looks necessary in the panel either.

## How this was checked

- **Composer** (sase `19a725486e`): I read the key-handling code and drove the real widget
  with about 210 key sequences. They confirmed 147 supported behaviors. The differences
  from Vim that I found are in the table above.
- **Panel** (bob-mac-capture `1247101a30`): I read the code and keyboard docs. I did not run the Mac app.
- **Docs gaps:** the composer's key reference omits `s` and `<Space>` in NORMAL mode. It also
  implies that `ge` and `gE` work in VISUAL, where they do nothing.
- **Limits:** sase does not record which Vim keys get used, so "unlikely to be needed" is a
  judgment from draft size, key conflicts and existing setups. The size figures count 807
  tasks as they look now, including some that did not come from the panel.
