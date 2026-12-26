# Research: Copiable Text Support Across All SASE Gates (`sase-259`)

**Date:** 2026-12-26  
**Bead:** `sase-259`  
**Task Brief:** *"Add support to all sase gates for copiable text like question gates already support!"* (with screenshot `image-1.png` showing a `CustomGate` modal instructing the user to run a wrapped `sase run '%m:@xlarge ...'` command in a Mac terminal)

---

## Executive Summary & Verdict

**Is this a good idea? Yes — the user pain in `image-1.png` is real, frequent, and directly analogous to the problem `sase-1vd` solved for question gates.** Copying a wrapped 132-character command out of a Textual modal inside tmux is error-prone and hostile, and agent-authored `custom` gates (such as machine-readiness checklists, manual verification steps, deploy approvals, and troubleshooting gates) are the primary non-question surface where an agent hands the reviewer exact commands, URLs, paths, or IDs to run before deciding.

**Would I take a slightly different approach than a literal 1-to-1 copy of question gates? Yes — with six concrete adjustments.** Most of the heavy machinery is already built and reusable (`sase_core::question_copy`, `CopyAsModal`, `QuestionCopyShelf`'s pre-built `direct=False` chord mode, `question_pane_cues`, and `sase-telegram`'s `CopyTextButton` helpers). However, treating all 12 gate kinds as identical copies of `UserQuestionModal` runs into five concrete traps verified in the codebase:

1. **Keybinding safety collision:** In `UserQuestionModal`, bare digits `1`–`9` copy snippets. In `CustomGateModal` and `PlanApprovalModal`, bare digits `1`–`9` **immediately submit top-level decision branches** (`build_gate_numbered_branch_bindings()`). On `image-1.png`, pressing `1` executes `Ready`! Non-question branch modals **must** use the chord model (`y` opens the copy panel; shelf pills show `y1`, `y2`, …; clicking a card copies directly).
2. **`y` is not yet reserved against custom gate action keys — and reserving it naively will break in-flight bundles:** `RESERVED_GATE_ACTION_KEYS` (`src/sase/notification_gates/action_keys.py`) omits `"y"`, and `GATE_ACTION_FALLBACK_KEYS` includes `"y"`. Worse, `GateOperation.from_mapping()` calls `validate_gate_action_key()` during **bundle reads** (`load_gate_actions`, `sase gate show`), so simply adding `"y"` to `RESERVED_GATE_ACTION_KEYS` would make any existing on-disk gate whose action declared `key: "y"` fail to load instead of gracefully reassigning at render time.
3. **`PlanApprovalModal` already binds `y` (Copy path) and `Y` (Copy all contents):** Replacing `y` carelessly breaks muscle memory; preserving `Y` for 1-keystroke full-plan copy while routing `y` to the unified copy panel with `yy` = plan path (mirroring `UserQuestionModal`'s `yy` = Q&A export) resolves the conflict cleanly.
4. **Gate authoring asymmetry:** Only `question` and `custom` gates are directly agent-authored. The other 10 registered gate kinds (`plan`, `epic_plan`, `sudo`, `launch`, `hitl`, `task_triage`, `bead_snooze`, `flag_triage`, `bead_stale_cleanup`, `plugins_required`) are code-generated with structured fields. All 12 kinds should support the universal `presentation.copy` envelope contract and the `y` copy panel, but **each dedicated modal should surface its natural structured copy targets** (e.g., reviewed `argv` commands and `sase sudo answer <id>` on `SudoRequestModal`; plan path/contents/research refs on `PlanApprovalModal`) rather than blindly scraping noisy inline tokens from 500-line plans or inventing new plan frontmatter syntax.
5. **Nested `VerticalScroll` trap in `CustomGateModal`:** `QuestionCopyShelf` subclasses `VerticalScroll` with `max-height: 35%`, which works in `UserQuestionModal` because its parent `#user-question-right` is a plain `Vertical`. Inside `CustomGateModal`, `#custom-gate-review-scroll` (compact) and `.gate-review-actions` (preview) are **already `VerticalScroll` containers** — nesting a `VerticalScroll` shelf inside them creates scroll-wheel fighting and broken percentage sizing.
6. **Surface scope clarity:** Neither `sase_gateway` (`MobileActionDetailWire` / `MobileQuestionItemWire`) nor Fleet (`FleetAttentionEntryWire` / `RemoteAttentionModal`) carries `copy` metadata today — **not even for `UserQuestion`**. Shipping full parity with question gates means **Gate Schema/Validation + Shared Core Facade + All 5 Remaining TUI Gate Modals + `sase-telegram` + `sase gate show` + `/sase_gate` Skill & Docs**, while keeping Mobile Gateway and Fleet `RemoteAttention` as an explicit, separate follow-up phase rather than muddying this effort.

---

## 1. Anatomy of the Trigger (`image-1.png`) and Existing Machinery

### 1.1 What Happened in `image-1.png`

The attached screenshot shows a pending compact `CustomGateModal` (`custom-58372110-2502-4b96-b122-70762caffd7d`, titled *"Is the MacBook ready to run agents for @mac tasks?"*, chip `mac`, sender `mac-bob-machine`) with:
- **Context** (`presentation.notes`): 7 lines including five backtick-wrapped shell commands, notably step 3 (boxed in red):
  ```
  `sase run '%m:@xlarge What is using the most memory on this Mac? Only read: ps and vm_stat, change nothing, and answer in five lines.'`
  ```
  Plus `claude auth status`, `claude auth login`, `sase tui`, and `sase agent list -a`.
- **Actions:** `s 🔍 Show the Mac's memory and agents`
- **Decision:** `1 ✅ Ready`, `2 ✋ Stop here`, `Cancel`
- **Footer:** `j/k navigate  Space toggle  Enter=Ready  Ctrl+S submit  i note/inputs  s Show the Mac's memory and agents  d debug  q cancel`

Two notable observations from the screenshot:
1. Even **without** agent-declared copy metadata, all 5 commands in `image-1.png` are backticked and would match `sase_core::question_copy::detect_question_copy_candidates` verbatim (`claude auth status`, `claude auth login`, the 132-char `sase run '...'`, `sase tui`, `sase agent list -a`), while short prose tokens like `` `mac` `` and `` `@mac` `` are cleanly filtered out by `is_worth_copying_inline_code`.
2. In `CustomGateModal._notes()` (`src/sase/ace/tui/modals/custom_gate_modal.py`), `presentation.notes` is currently rendered as plain, unstyled `Text` — backticks aren't even given the muted inline-code well that `question_pane_cues.py` renders.

### 1.2 Inventory of What Question Gates Already Have

Question copy was implemented across `sase-core`, `sase`, and `sase-telegram` (epic `sase-1vd` plus follow-up commit `7ca81b8ef6`). Almost every primitive is already domain-agnostic under the hood:

| Layer | Existing Implementation | What It Already Provides | Coupling to Questions |
|---|---|---|---|
| **Rust Core** (`sase-core`) | `crates/sase_core/src/question_copy/{wire,normalize,detect}.rs` + `crates/sase_core_py/src/question_copy/mod.rs` | `normalize_question_copy` (≤20 unique items, ≤4 KiB UTF-8, ≤48-char single-line label, strips trailing `\n`, rejects bidi & control chars except `\n`/`\t`), `display_question_copy` (tolerant display + `unavailable` count), `detect_question_copy_candidates` (fenced code, filtered inline code, `scheme://` URLs, valid artifact refs; max 5; deduped against declared items) | **Naming only** (`question_copy`, error code `"invalid_question_copy"`). Logic is 100% generic text/snippet handling. |
| **Python Facade** (`sase`) | `src/sase/core/question_copy_facade.py` | `QuestionCopyItem`, `QuestionCopyDisplay`, `QuestionCopyCandidate`, `normalize_questions_copy`, `display_question_copy_items`, `detect_question_copy_candidates` | Loops over `questions: list[dict]` and formats `question[i].copy[j].field`. |
| **TUI Copy Palette** | `src/sase/ace/tui/modals/copy_as_{types,modal}.py`, `question_copy_modal.py`, `question_copy_items.py` | Generic sectioned `CopyAsModal` with 6-line (3-line narrow) preview pane, `✓` marker gutter, stable 29-key pool (`1-9`, `0`, `b..z` minus `a j k o q t y`), path middle-truncation, `+N lines` badge, ordered clipboard delivery | `QuestionCopyModal` is a 16-line `CopyAsModal` subclass; `question_copy_items.py` builds question-specific rows (`t`/`o`/`y`). |
| **TUI Copy Shelf & Cues** | `src/sase/ace/tui/modals/question_copy_shelf.py`, `question_pane_cues.py`, `user_question_modal_copying.py` | Prose teal/green chips + inline-code wells (`build_question_prose_text`), keyed shelf cards with labels, zebra wells, green `✓` + 0.8 s flash, click-to-copy, responsive `-stacked` layout, **`direct=False` chord mode ALREADY implemented** (`y1`…`y0`, `"Copy · y then key, or click"`!) | `QuestionCopyShelf` hardcodes `SHELF_DIRECT_KEYS = True` and subclasses `VerticalScroll`; mixin reads `self._questions[self._current_idx]`. |
| **Telegram** (`sase-telegram`) | `src/sase_telegram/formatting.py` (commit `c99da27`) | `CopyTextButton(text=...)` rows (≤256 chars, paired 2/row when label ≤20 chars) + `*Copyable*` MarkdownV2 code blocks for items >256 chars or omitted from text + unavailable notice; version-skew safe via `import_module` | Wired only into `render_question_message`, not `_format_gate` / `render_gate_keyboard` / `_format_plan_approval` / `_format_launch_approval` / `_format_hitl`. |
| **Mobile Gateway & Fleet** | `crates/sase_core/src/notifications/mobile.rs`, `crates/sase_core/src/fleet_attention.rs`, `remote_attention_modal.py` | `MobileActionDetailWire`, `MobileQuestionItemWire`, `FleetAttentionEntryWire` | **Neither exposes `copy` today — not even for `UserQuestion`.** |

### 1.3 Complete Inventory of All 12 Registered Gate Kinds & Their Surfaces

From `src/sase/notification_gates/adapter_registry.py` and `src/sase/ace/tui/actions/agents/_notification_dispatch.py`:

| # | Gate Kind | Notification Action | TUI Modal | Existing `y`/`Y` | Existing Digit Keys | Telegram Formatter | Authoring Source |
|---|---|---|---|---|---|---|---|
| 1 | `question` | `UserQuestion` | `UserQuestionModal` | `y` = Copy panel (**done**) | `1`–`9`,`0` = direct snippet copy | `render_question_message` (**done**) | Agent (`sase questions`) |
| 2 | `custom` | `CustomGate` | `CustomGateModal` | None | `1`–`9` = submit branch | `_format_gate` + `render_gate_keyboard` | **Agent (`sase gate create`) — Primary target** |
| 3 | `task_triage` | `TaskTriage` | `CustomGateModal` (`generic_form`) | None | `1`–`9` = submit branch | `_format_gate` | AXE `bead_task_triage` |
| 4 | `bead_snooze` | `BeadSnooze` | `CustomGateModal` (`generic_form`) | None | `1`–`9` = submit branch | `_format_gate` | AXE `bead_task_triage` |
| 5 | `flag_triage` | `FlagTriage` | `CustomGateModal` (`generic_form`) | None | `1`–`9` = submit branch | `_format_gate` | AXE `bead_task_triage` |
| 6 | `bead_stale_cleanup` | `BeadStaleCleanup` | `CustomGateModal` (`generic_form`) | None | `1`–`9` = submit branch | `_format_gate` | AXE `bead_stale_cleanup` |
| 7 | `plugins_required` | `PluginsRequired` | `CustomGateModal` (`generic_form`) | None | `1`–`9` = submit branch | `_format_gate` | AXE `plugins_required` |
| 8 | `plan` | `PlanApproval` | `PlanApprovalModal` | **`y` = Copy path, `Y` = Copy all** | `1`–`9` = submit branch | `_format_plan_approval` | Agent (`sase plan propose`) |
| 9 | `epic_plan` | `EpicApproval` | `PlanApprovalModal` | **`y` = Copy path, `Y` = Copy all** | `1`–`9` = submit branch | `_format_plan_approval` | Agent (`sase plan propose`) |
| 10 | `sudo` | `SudoRequest` | `SudoRequestModal` | None (`d` = Deny, not Debug) | None (`Space`/`Enter`) | `_format_gate` | Agent (`sase sudo request`) |
| 11 | `launch` | `LaunchApproval` | `LaunchApprovalModal` | None | None (`a`/`Enter`/`r`) | `_format_launch_approval` | Agent (`sase launch request`) |
| 12 | `hitl` | `HITL` | `WorkflowHITLModal` | None | None (`a`/`Enter`/`x`/`e`/`r`) | `_format_hitl` | Workflow `HITL` step |

Note also four adjacent non-answer surfaces:
- **`NotificationModal` detail pane** (`notification_modal.py`, `notification_modal_gate.py`): Binds `y` = confirm dismiss and `Y` = copy file path. Like `notification_modal_question.py`, this is a read-only inbox preview (user presses `Enter` to enter the gate review modal).
- **`GateDebugModal`** (`gate_debug_modal.py`): Already binds `y` = copy active tab and `Y` = copy bundle path.
- **`GateActionOutputModal`** (`gate_action_output_modal.py`): Already binds `y` = copy action output.
- **`RemoteAttentionModal`** (`remote_attention_modal.py`): Minimal cross-machine fallback backed by `FleetAttentionEntryWire` (no `copy` wire support for either questions or gates).

---

## 2. Architectural Design Decisions & Tradeoffs

### 2.1 Schema Placement: `presentation.copy` vs. Top-Level `copy` vs. `payload.copy`

| Option | Pros | Cons | Verdict |
|---|---|---|---|
| **`presentation.copy`** | Matches every other reviewer-facing gate attribute (`title`, `icon`, `color`, `notes`, `tags`, `files`, `preview`, `chip`, `panel`, `panel_icon`, `origin_agent`, `snooze_until`). Still hashed inside `request_sha256(envelope)` (tamper-evident). Strictly additive on `schema_version: 3` — no bump to v4, no top-level `reject_unknown_fields` change. Naturally excluded from option commands and `gate_turn` successor prompts. | Exact-equality checks in `kind_validation/{task_triage,bead_snooze,flag_triage}.py` compare `spec.presentation != expected`; works seamlessly because omitted/empty `copy` adds no key, and any built-in producer that later declares `copy` updates its expected dict. | **Recommended** |
| **Top-level `copy`** | Mirrors `query`/`options`/`operations`. | Blurs the boundary between the decision/execution contract and reviewer presentation; requires widening top-level `reject_unknown_fields` in `GateSpec.from_mapping`; implies `copy` affects execution semantics when it does not. | Reject |
| **`payload.copy`** | Mirrors `payload.questions[i].copy`. | `payload` is kind-owned arbitrary JSON (`payload.sudo`, `payload.dispatch`, custom author payloads). A universal field in `payload` collides with custom gate authors' payload schemas. | Reject |

**Interaction with `question` gates (`payload.questions[i].copy`):**
- Question gates are multi-question forms where each snippet belongs to a specific question `payload.questions[i]`. Keeping `payload.questions[i].copy` unchanged avoids breaking every existing question producer, test, and bundle.
- On `kind == "question"`, `validate_question_spec` should explicitly reject `presentation.copy` with a targeted error directing authors to `payload.questions[i].copy`, preventing ambiguous dual storage.

**Normalization & Hashing Lifecycle:**
- Normalize `presentation.copy` in `GateSpec.from_mapping()` (via the Rust core binding) so that:
  1. String shorthand (`"claude auth status"`) and objects (`{"label": "Check auth", "text": "claude auth status\n"}`) canonicalize immediately to `[{"text": ..., "label": ...}]` with trailing `\n` stripped.
  2. Empty `copy: []` or `copy: null` is omitted from `spec.presentation` (identical to question gates, and keeps `spec.presentation == expected` green for built-in gates with no copy items).
  3. Invalid entries fail fast at `sase gate create` (and before staging a gate turn) with `GateError("invalid_gate_copy", "presentation.copy[i].<field>", reason)`.
  4. `GateSpec.to_dict()` (used by staged gate turns), `spec_fingerprint()`, `build_gate_envelope()`, and `request_sha256()` all operate on the canonical form.
- Also re-verify canonical `presentation.copy` in `validate_gate_spec()` in case a caller constructs `GateSpec` directly in Python without `from_mapping()`.
- **Never copy `presentation.copy` into `notifications.jsonl` (`Notification.action_data`).** Up to 20 × 4 KiB = 80 KiB per gate would bloat the hot notification store polled on every tick. All gate modals, `load_gate_summary`, `sase gate show`, and Telegram already read `request.json` off the UI thread.

**Should `sase gate create` get a `--copy` CLI flag?**
- **No.** Unlike `sase questions` (which takes a single JSON positional argument), `sase gate create` reads the full gate specification from stdin JSON (`presentation.title`, `presentation.notes`, `presentation.chip`, `options`, `operations` are all JSON-only). Adding `--copy` would either omit labels or force fragile delimiter parsing (`label=text`) that breaks on shell commands containing `=` (e.g., `SASE_FOO=1 cmd` or `--model=opus`). Keep `presentation.copy` declarative in JSON.

### 2.2 Rust Core Boundary (`decisions:rust-core-required` & `sase-core` Semver Rules)

Governing decision `decisions:rust-core-required` requires shared backend behavior to live in `sase-core` with no Python reimplementation. Meanwhile, `sase-core/AGENTS.md` states:
> *"Mark a breaking change with `feat!:`/`fix!:` or a `BREAKING CHANGE:` footer. That covers removing or renaming a Python binding, and any wire change that old readers reject, because released sase accepts every core in its `sase-core-rs` minor window."*

We have two options:
- **Option A — Reuse existing `sase_core_rs` bindings through a generalized Python facade (`src/sase/core/gate_copy_facade.py`) — Recommended for MVP:**
  - `normalize_question_copy`, `display_question_copy`, and `detect_question_copy_candidates` already exist in `sase_core_rs` and are already pinned in `sase-core-revision.txt`.
  - A thin `src/sase/core/gate_copy_facade.py` wraps those exact Rust bindings for `presentation.copy` (formatting error targets as `presentation.copy[i].<field>`), and `question_copy_facade.py` can share the dataclasses (`CopyItem`, `CopyDisplay`, `CopyCandidate` with backward-compatible `QuestionCopy*` aliases).
  - Multi-source detection (e.g., scanning `notes` first, then `preview_text` up to cap 5) is 6 lines of deduplicating glue over `detect_question_copy_candidates`, keeping 100% of parsing/validation/detection logic in Rust!
  - **Advantages:** Zero `sase-core` breaking change, zero `sase-core-revision.txt` ratchet wait, single-repo delivery for the core + TUI + CLI + skill work (plus the small `sase-telegram` PR).
- **Option B — Refactor `sase_core::question_copy` → `sase_core::copy_items` (keeping `question_copy` re-exports & old PyO3 names) + ratchet pin:**
  - Cleaner internal Rust module naming if and when `sase_gateway` (`MobileActionDetailWire`) or `fleet_attention` starts calling `display_copy_items` directly in Rust.
  - **Verdict:** Defer Option B until mobile/fleet copy support is scheduled; do not block TUI + Telegram delivery on a cosmetic Rust rename.

### 2.3 Keybinding Architecture Across Gate Modals

This is the sharpest UX and safety constraint in the entire design:

1. **Chord mode (`direct=False`) on branch-actionable modals:**
   - In `CustomGateModal` and `PlanApprovalModal`, bare `1`–`9` submit numbered branches.
   - `question_pane_cues.py` **already implements** `direct=False`:
     - Shelf title: `Copy · y then key, or click` (collapses to `Copy` when `< 48` cols)
     - Shelf pills: `y1`, `y2`, …, `y0`, `yb`, … (4-cell pill width `-pill-4`)
     - Clicking any card copies immediately and restores focus to the gate's primary control widget (without submitting!).
   - In `SudoRequestModal`, `LaunchApprovalModal`, and `WorkflowHITLModal`, bare digits are currently unbound, **but** using the same `y` + chord model (`direct=False`) across **all** non-question gates keeps muscle memory consistent and prevents accidental confusion between "digits select branches" vs. "digits copy" on different gate modals.

2. **Reserving `"y"` against custom gate action keys without breaking in-flight bundles:**
   - Today (`src/sase/notification_gates/action_keys.py`):
     - `RESERVED_GATE_ACTION_KEYS = {"q", "d", "g", "G", "1".."9"}` — `"y"` is missing!
     - `GATE_ACTION_FALLBACK_KEYS` includes `"y"`!
   - **Trap verified in code:** `GateOperation.from_mapping()` calls `validate_gate_action_key()` during both creation (`GateSpec.from_mapping`) AND read paths (`load_gate_actions`, `cli_show._operations`). Adding `"y"` unconditionally to `RESERVED_GATE_ACTION_KEYS` would break loading any existing on-disk bundle whose action declared `key: "y"`.
   - **Clean solution:**
     1. Remove `"y"` from `GATE_ACTION_FALLBACK_KEYS` immediately (so render-time reassignment never picks `"y"`).
     2. Add `("y", "open_copy_panel", "Copy…")` to `_CUSTOM_GATE_STATIC_BINDINGS` so `gate_modal_taken_keys()` always marks `"y"` as taken at render time — any legacy bundle with `key: "y"` loads cleanly and gets reassigned to a free fallback key!
     3. Enforce `"y"` as reserved at **creation time** (e.g., `CREATION_RESERVED_GATE_ACTION_KEYS = RESERVED_GATE_ACTION_KEYS | {"y"}` checked in `validate_gate_spec._validate_operations()`, or an `allow_legacy_keys: bool = False` flag passed by read paths `load_gate_actions` / `cli_show`).
   - Also check `src/sase/default_config.yml` (`ace.keymaps.gate`): `"y"` is not used by any default `GateModalKeymaps` binding (`j`, `k`, `space`, `enter`, `ctrl+s`, `i`, `tab`, `shift+tab`, `l/right`, `h/left`, `r`, `R`, `z`). If a user remaps a gate keymap to `"y"`, `y` as a static binding behaves identically to `q`/`d`/`g`/`G`.

3. **Resolving the `PlanApprovalModal` `y`/`Y` Conflict:**
   - Today in `PLAN_GATE_STATIC_BINDINGS` (`src/sase/ace/tui/modals/plan_approval_gate_data.py:30-31`):
     - `y` → `copy_plan_path` (*"Copy path"*)
     - `Y` → `copy_plan` (*"Copy all contents"*)
   - Three options:
     - **Option 1 (Recommended): `y` opens the Copy panel; inside the panel `y` = Plan path (`yy` copies plan path!), `c` = Plan contents, `r` = Research ref(s) (when present), plus `SNIPPETS` (`1-9,0,b..z`, `a` all) and `FOUND IN TEXT`; keep `Y` as direct 1-keystroke "Copy all contents".**
       - Mirrors the exact precedent set when `UserQuestionModal` upgraded `y` from direct Q&A copy to the copy panel with `yy` = Q&A copy!
       - Preserves 1-keystroke `Y` for copying the full plan.
       - Keeps `y` universally meaning *"Copy…"* on **every single gate modal in SASE**.
     - **Option 2:** Keep `y` = Copy path and `Y` = Copy all contents on `PlanApprovalModal`, and only open the copy panel on `y` when `presentation.copy` is non-empty (or bind a different key like `ctrl+y`).
       - Rejected: modal-dependent key meanings (`y` copies directly on most plans, opens a modal on some plans) or a divergent shortcut (`ctrl+y`) hurts discoverability and breaks the "all sase gates work like question gates" expectation.
     - **Option 3:** Put `Copy path` on `p` and `Plan contents` on `y` inside the panel.
       - Slightly breaks existing `y` → path muscle memory compared to `yy` → path; keeping `y` = Plan path (`yy` copies path) and `c` = Plan contents (with direct `Y` still copying full contents!) is the least-surprise mapping.

### 2.4 Per-Modal Copy Panel & Shelf Design Across All 6 TUI Gate Modals

Rather than forcing one rigid layout onto six structurally different modals, unify the **interaction contract** (`y` opens the wide `GateCopyModal` palette; `GateCopyShelf` renders declared `presentation.copy` snippets when present; `CopyDeliveryOutcome.VERIFIED`/`OSC52_ONLY` marks progress per bundle on `app._gate_copy_progress`) while tailoring the **modal-specific section** and **detection sources** to each gate kind:

| Modal | Declared `presentation.copy` Shelf | Inline Prose Cues | `y` Panel Sections & Structured Keys | Auto-Detection (`FOUND IN TEXT`) Source |
|---|---|---|---|---|
| **`UserQuestionModal`** *(existing)* | Direct shelf (`1`–`9`,`0`, `yb`…) | Teal/green chips + inline code in `#user-question-text` | `SNIPPETS` (`1..`), `FOUND IN TEXT`, `QUESTION` (`t` text, `o` option, `y` Q&A) | Question text (cap 5) |
| **`CustomGateModal`** *(covers `custom` + 5 AXE generic gates)* | **Chord shelf (`y1`, `y2`…, click-to-copy)** inside Context rail, non-scrolling `Vertical` with 5-card inline cap + `+N more — press y` | **Yes!** Apply shared prose cues (inline code wells + teal/green snippet chips) to `#custom-gate-notes`! | `SNIPPETS` (`1..`, `a` all), `FOUND IN TEXT`, `GATE` (`t` context notes, `p` preview text when present, `m` full gate markdown/summary) | `notes` first, then `preview_text` for remaining slots up to 5 *(catches `image-1.png` commands + `plugins_required` install commands automatically!)* |
| **`PlanApprovalModal`** (`plan`, `epic_plan`) | Chord shelf in left rail **only when `presentation.copy` is non-empty** (hidden by default — zero visual noise on ordinary plans!) | None on Rich Syntax plan body (would conflict with callout/fold spans) | `SNIPPETS` (when declared), `FOUND IN TEXT` (from `notes` only — never scrapes 500-line plan body!), `PLAN` (`y` plan path → `yy`, `c` all plan contents, `r` research ref(s) when present). Direct `Y` preserved! | `presentation.notes` only (avoids noisy code-identifier scraping on long plans) |
| **`SudoRequestModal`** (`sudo`) | Chord shelf **only when `presentation.copy` is non-empty** | Optional on `reason` | `SNIPPETS` (when declared), `COMMANDS` (`1..` each `shlex.join(cmd.argv)`), `SUDO` (`s` `sase sudo answer <id>`, `w` cwd, `h` manifest sha256, `j` details JSON) | None needed (commands & metadata are already structured; avoids duplicate clutter) |
| **`LaunchApprovalModal`** (`launch`) | Chord shelf above preview **only when `presentation.copy` is non-empty** | None on tag-styled markdown preview | `SNIPPETS` (when declared), `FOUND IN TEXT`, `LAUNCH` (`p` launch prompt, `w` cwd, `t` preview markdown, `r` request ID) | Launch prompt / preview text (cap 5) |
| **`WorkflowHITLModal`** (`hitl`) | Chord shelf above Output **only when `presentation.copy` is non-empty** | None on Rich Syntax YAML | `SNIPPETS` (when declared), `FOUND IN TEXT`, `HITL` (`o` output YAML, `f` path-typed file path(s) when present) | Step output strings / notes (cap 5) |

#### Fixing the Nested `VerticalScroll` Trap in `CustomGateModal`

In `CustomGateModal`:
- **Compact mode** (no `preview_text`, like `image-1.png`): `#custom-gate-review-scroll` is a `VerticalScroll` dynamically fitted by `_fit_compact_review_scroll()`.
- **Wide preview mode** (has `preview_text`): `.gate-review-actions` (left rail, 35% width, 42–72 cols) is also a `VerticalScroll`.

If we mounted `QuestionCopyShelf` (`VerticalScroll`, `max-height: 35%`) inside `#custom-gate-review-scroll`, Textual would create nested scrollable regions that fight mouse-wheel events and resolve `35%` unpredictably inside an `auto`-height scroll parent.

**Recommended widget refactor:**
- Extract the card rendering and layout logic (`_CopyCard`, responsive `-stacked` label/value layout, progress chrome, zebra wells, flash-on-copy, `direct: bool` toggle) into a shared `CopyShelfMixin` / `GateCopyShelf(Vertical)` (non-scrolling) + keep `QuestionCopyShelf(VerticalScroll)` using the same card engine!
- For non-scrolling `GateCopyShelf` inside `CustomGateModal` (and other scroll-hosted modals), cap inline rendered cards at **5** (`_INLINE_SHELF_MAX_CARDS = 5`) and append a clickable dim overflow footer (`+N more snippets · press y to view all`) when `len(items) > 5`. That guarantees:
  1. Zero nested `VerticalScroll` widgets.
  2. On typical gates (1–5 snippets, including `image-1.png`), every snippet is visible and 1-click copiable right below Context without burying `Actions` or `Decision`.
  3. On dense gates (6–20 snippets), `Decision` buttons remain reachable while `y` opens the full scrollable palette.

### 2.5 Telegram (`sase-telegram`) Integration

`sase-telegram` already implemented question copy buttons in commit `c99da27` (`src/sase_telegram/formatting.py`). Extending it to all gates is remarkably clean (~80–120 lines):

1. **`GateView` (`src/sase_telegram/gate_flow.py`):** Already loads and verifies the gate `envelope` in `load_gate_view()`. Add `copy_items: tuple[Any, ...] = ()` and `copy_unavailable: int = 0`, populated via the same version-skew-safe `import_module` guard (`display_gate_copy_items(envelope)`).
2. **Keyboard (`render_gate_keyboard` in `src/sase_telegram/formatting.py`):**
   - Reuse existing `_copy_button_rows(short_items)` (items ≤ 256 chars, `CopyTextButton(text=item.text)`, paired 2/row when label ≤ 20 chars).
   - Append copy button rows at the bottom of `render_gate_keyboard` (below decision/AND controls), **skipping them while a modal plan-decision choice sub-keyboard is open** (`progress.open_choice_index is not None`) so sub-keyboards stay focused.
   - Because `render_gate_keyboard` is what callback handlers re-render on AND-group expansion/toggles, placing copy buttons inside `render_gate_keyboard` ensures they **survive keyboard edits** instead of disappearing when the user toggles a checkbox!
3. **Message body (`_format_gate`, `_format_plan_approval`, `_format_launch_approval`, `_format_hitl`):**
   - Reuse existing `_question_copy_section` (generalized to `_copy_items_section(body_text, items, unavailable)`) so any declared item > 256 chars (exceeding Telegram's `CopyTextButton` limit) or omitted from the message prose renders in a `*Copyable*` fenced code block, and malformed stored entries show the italic unavailable note — respecting `_ensure_message_budget` (4096-char Telegram limit).
4. **Auto-detected items on Telegram?**
   - Match question gates: Telegram renders **declared** `copy` items as `CopyTextButton`s (not auto-detected prose items), keeping Telegram inline keyboards uncluttered and respecting Telegram's button/message budgets.

### 2.6 CLI (`sase gate show`), Skills (`/sase_gate`), and Documentation

1. **`sase gate show` (`src/sase/notification_gates/cli_show.py`):**
   - Add `"copy"` (canonical list of `{text, label?}`, plus `"copy_unavailable"` when > 0) to the `--json` payload when present (or `[]` consistently — keep additive so existing JSON consumers don't break).
   - Render a **Copy** section in `print_human_gate()` when declared items or unavailable items exist, showing each item's label (if any) and verbatim text — fulfilling `sase gate show`'s documented purpose as the author's verification tool.
2. **Agent Authoring Guidance (`src/sase/macros/skills/sase_gate.md`):**
   - Document `presentation.copy` right alongside `presentation.notes`, `presentation.chip`, and `inputs`/`operations` — reusing the battle-tested authoring rules from `src/sase/macros/skills/sase_questions.md`:
     - Declare `presentation.copy` for every command, path, URL, ID, or exact value the reviewer must run or paste before deciding, in the order they should use them.
     - Label long or opaque values (≤48 chars).
     - Keep `presentation.notes` readable on its own (short values in prose too; long multi-line commands may live only in `presentation.copy`).
     - Bounds: ≤20 unique items, ≤4 KiB each, no control chars except `\n`/`\t`, no bidi overrides, trailing `\n` stripped.
     - Include a concrete example in the JSON request template.
   - Per `sase/memory/generated_skills.md`, edit `src/sase/macros/skills/sase_gate.md` only; deploy via `sase skill init --force` **after** the change lands on the canonical branch.
3. **Reference Docs:** Update `docs/reference/automation/notification-gates.md` (promote *"Copy items in user questions"* → *"Copy items in gates"*, noting `presentation.copy` for all non-question gates and `payload.questions[i].copy` for question gates, plus `"y"` in reserved action keys) and `docs/reference/tui/notifications-modal.md` (document the shared gate copy panel and chord shelf `y1`/`y2`).

### 2.7 Security & Integrity Considerations

Copying text from **agent-authored** custom gates directly into a user's terminal is a higher-stakes trust boundary than copying a URL from a question:
- **Control & bidi filtering already enforced by `sase_core::question_copy`:** `normalize.rs` rejects every control character except `\n` and `\t` (blocking ESC `0x1B` ANSI injection, `\r` carriage-return overwrites, NUL, etc.) AND rejects Unicode bidirectional controls (`U+202A..=U+202E`, `U+2066..=U+2069`). Trailing `\n` is stripped (`trim_end_matches('\n')`) so single-line commands do not auto-execute on paste.
- **Hash integrity:** Because `presentation.copy` lives inside `request.json` and `request_sha256(envelope)` hashes the entire envelope (excluding `hashes.request`), a gate's copy items are cryptographically sealed at creation and verified by `load_and_verify_bundle()` before any surface displays them.
- **No secret leakage / no prompt bloat:** `presentation.copy` is omitted from `notifications.jsonl` and from `gate_turn` follow-up prompts (add explicit regression test).
- **Multi-line terminal paste awareness:** Multi-line declared snippets (containing internal `\n`) already show the `+N lines` badge in the copy panel and up to 6 lines in the preview pane (and up to 8 lines on the shelf). That existing preview-before-copy behavior is important to preserve for command snippets.
- **CRLF edge case in auto-detection:** `normalize.rs` rejects `\r` (`U+000D`), so a preview file with Windows CRLF line endings would cause `validate_candidate` in `detect.rs` to silently drop multi-line fenced code blocks. Normalizing `\r\n` → `\n` on input text passed to `detect_question_copy_candidates` (only for auto-detected prose, never mutating declared `copy`!) avoids silent misses on CRLF preview files.

---

## 3. Critique & Proposed Adjustments to the Requirements

Below is an explicit ledger of adjustments to the literal brief (*"Add support to all sase gates for copiable text like question gates already support!"*):

| # | Literal Interpretation | Proposed Adjustment | Justification |
|---|---|---|---|
| **A1** | Bare digits `1`–`9`, `0` copy snippets on all gates like `UserQuestionModal` | **Use `y` + chord mode (`direct=False`: `y1`, `y2`…, plus 1-click shelf cards) on all non-question gates; keep bare `1`–`9` exclusively for branch submission.** | Bare `1`–`9` submit branches in `CustomGateModal` and `PlanApprovalModal`. Overriding them breaks muscle memory and risks executing an unintended branch (e.g., approving a deploy/install when trying to copy snippet 1). `question_pane_cues.py` already built `direct=False` for this exact reason. |
| **A2** | Add a uniform Copy shelf everywhere, including `PlanApprovalModal` / `SudoRequestModal` / `LaunchApprovalModal` / `WorkflowHITLModal` | **Show the inline Copy shelf ONLY when `presentation.copy` has declared (or unavailable) items; cap inline shelf at 5 cards in non-scrolling `Vertical` containers (with `+N more · press y`).** | Prevents nested `VerticalScroll` bugs in `CustomGateModal`, avoids cluttering ordinary plans/sudo/triage modals with zero declared snippets, and keeps `Decision` buttons above the fold while preserving 1-keystroke `y` access to all items + auto-detected candidates. |
| **A3** | Keep `y`/`Y` unchanged on `PlanApprovalModal` or replace both | **Make `y` open the unified Copy panel on `PlanApprovalModal` with `y` = Plan path (`yy` copies plan path) and `c` = Plan contents, while keeping direct `Y` = Copy all plan contents.** | Unifies `y` = Copy panel across all 6 gate modals (matching `UserQuestionModal`'s `yy` precedent) while preserving 1-keystroke `Y` full-plan copy. |
| **A4** | Add `copy:` frontmatter to plan files / add `--copy` flag to `sase gate create` / auto-populate `copy` in all 10 built-in gate producers | **Do NOT add plan frontmatter `copy:` or `--copy` CLI flag yet; rely on universal `presentation.copy` + modal-native structured copy targets (`Sudo` commands, `Plan` path/contents/research, `Launch` prompt/cwd, `HITL` output/files) + auto-detection on `notes`/preview.** | Follows `decisions:corpus-before-mechanism`: no corpus shows plans need declared `copy:` frontmatter; `--copy` breaks on `=` in commands; structured copy targets + auto-detection already cover built-in gates (including `plugins_required` install commands and `sudo` commands) without churning 10 strict `kind_validation` modules. |
| **A5** | Reserve `"y"` in `RESERVED_GATE_ACTION_KEYS` unconditionally | **Remove `"y"` from `GATE_ACTION_FALLBACK_KEYS`, reserve `"y"` at creation time, and tolerate `"y"` when reading legacy on-disk bundles (letting `gate_modal_taken_keys` reassign it at render time).** | Prevents crashing `load_gate_actions` / `sase gate show` on existing in-flight bundles whose actions declared `key: "y"`. |
| **A6** | Include Mobile Gateway (`sase_gateway`) and Fleet (`RemoteAttentionModal`) in the same deliverable | **Explicitly defer Mobile Gateway and Fleet `RemoteAttention` copy support to a follow-up bead/phase.** | Verified in `crates/sase_core/src/notifications/mobile.rs` and `fleet_attention.rs`: neither carries `copy` even for `UserQuestion` today, and no mobile client consumes it yet (`decisions:corpus-before-mechanism`). Deferring avoids unnecessary `sase-core` contract churn and keeps the implementation focused on every surface where question copy actually exists today (TUI, Telegram, CLI, Skills). |

---

## 4. Recommended Solution & Implementation Plan

### 4.1 Architecture Overview

```text
  Agent / Producer
    ├─ sase questions          ──► payload.questions[i].copy  (unchanged)
    └─ sase gate create (v3)   ──► presentation.copy          (NEW, universal for non-question gates)
                                          │
                                          ▼
                     sase.core.gate_copy_facade (thin wrapper)
                       └──► sase_core_rs (existing Rust bindings:
                             normalize_question_copy,
                             display_question_copy,
                             detect_question_copy_candidates)
                                          │
          ┌───────────────────────────────┼───────────────────────────────┐
          ▼                               ▼                               ▼
   Gate Spec & Bundle             TUI Gate Modals (6/6)              Telegram & CLI
   • GateSpec.from_mapping        • Shared GateCopyShelf (Vertical,  • sase-telegram GateView +
     normalizes presentation.copy   direct=False chord pills y1..)     render_gate_keyboard
   • validate_gate_spec enforces  • Shared GateCopyModal (CopyAs)      CopyTextButton rows +
     canonical form + rejects     • Shared GateCopyMixin               *Copyable* fallback
     presentation.copy on         • CustomGateModal (+ prose cues)   • sase gate show (human
     question + reserves "y"      • PlanApprovalModal (y→panel,        & --json)
     action key at creation         yy→path, Y→all contents)         • /sase_gate skill + docs
   • Hashed by request_sha256     • SudoRequestModal (structured
   • Excluded from                  cmds + sase sudo answer)
     notifications.jsonl and      • LaunchApprovalModal
     gate_turn follow-ups         • WorkflowHITLModal
                                  • UserQuestionModal (unchanged UX)
```

### 4.2 Phased Delivery Breakdown

This fits cleanly as a **4-phase epic** (or 3 phases in `sase` + 1 phase in `sase-telegram`):

#### Phase 1 — Universal Gate Copy Contract, Facade, CLI & Action-Key Reservation (`sase`)
- **Shared Core Facade:** Add `src/sase/core/gate_copy_facade.py` (wrapping existing `sase_core_rs` bindings `normalize_question_copy`, `display_question_copy`, `detect_question_copy_candidates`, with `normalize_gate_copy`, `display_gate_copy_items`, `detect_gate_copy_candidates` supporting ordered multi-source detection with `\r\n` normalization). Share `CopyItem` / `CopyDisplay` / `CopyCandidate` types with `question_copy_facade.py` (preserving all existing `QuestionCopy*` exports).
- **Schema & Validation:**
  - `src/sase/notification_gates/model_request.py`: Normalize optional `presentation.copy` in `GateSpec.from_mapping()` (omitting empty lists / `None`, rejecting malformed entries with `GateError("invalid_gate_copy", "presentation.copy[i].<field>", ...)`).
  - `src/sase/notification_gates/validation.py`: Re-verify canonical `presentation.copy` on all gates; reserve `"y"` for new action keys in `_validate_operations()`.
  - `src/sase/notification_gates/action_keys.py`: Remove `"y"` from `GATE_ACTION_FALLBACK_KEYS`; separate creation-time reserved set (includes `"y"`) from legacy read-time validation in `model_operations.py` so existing on-disk bundles still load cleanly.
  - `src/sase/notification_gates/kind_validation/question.py`: Reject `presentation.copy` on `kind == "question"` with guidance to use `payload.questions[i].copy`.
- **CLI & Summary:**
  - `src/sase/notification_gates/cli_show.py`: Emit declared `copy` (and `copy_unavailable`) in `show_gate()` JSON and render a `Copy` section in `print_human_gate()`.
  - `src/sase/notification_gates/summary.py` & `notification_modal_gate.py`: Optionally project `copy_count` on `GateSummary` so the inbox detail pane shows a subtle read-only cue (e.g., `📋 3 snippets`) when a pending gate declares copy items.
- **Tests:** Creation normalization/rejection, canonical hashing & `spec_fingerprint` idempotency, staged handoff round-trip (`GateSpec.to_dict()`), legacy `"y"` action-key read tolerance vs. creation rejection, `gate_turn` follow-up prompt omission regression test, `sase gate show` human & JSON tests.

#### Phase 2 — Shared TUI Gate Copy Layer + `CustomGateModal` (`sase`)
- **Shared TUI Components:**
  - Refactor `question_copy_shelf.py` and `question_pane_cues.py` so card rendering, responsive `-stacked` layout, progress tracking, teal/green prose chips, and `direct: bool` (`y1`/`y2` chord vs. `1`/`2` direct) are shared between `QuestionCopyShelf(VerticalScroll)` (unchanged behavior for questions) and `GateCopyShelf(Vertical)` (non-scrolling, `direct=False`, inline cap of 5 cards with clickable `+N more · press y` overflow row).
  - Extract shared palette builder helpers (`gate_copy_items.py`, `gate_copy_modal.py` subclassing `CopyAsModal`, `gate_copy_mixin.py` managing `app._gate_copy_progress[bundle_key]`, `schedule_copy_delivery(..., ordered=True)`, and `%` copy-mode guards).
- **`CustomGateModal` (`custom_gate_modal.py` & `_notification_custom_gate.py`):**
  - Load `copy_display = display_gate_copy_items(envelope)` in `_load_custom_gate_modal_data()` (off-pump) and pass `copy_items`, `copy_unavailable`, and `copy_bundle_key=str(bundle.root)` on `CustomGateModalData`.
  - Render `#custom-gate-notes` through `build_question_prose_text()` (renamed/aliased `build_prose_copy_text()`) so inline backtick code gets the muted well and declared snippets get teal/green progress chips!
  - Mount `GateCopyShelf` directly below `#custom-gate-notes` (hidden when no declared/unavailable items). Clicking a card copies immediately and restores focus to `GateBranchControls`.
  - Add `("y", "open_copy_panel", "Copy…")` to `_CUSTOM_GATE_STATIC_BINDINGS` and add `y copy` to `_footer_text()`.
  - Inside `y` panel: `SNIPPETS` (`1..`, `a` all), `FOUND IN TEXT` (scanning `notes` first, then `preview_text`), and `GATE` (`t` context notes, `p` preview text when present, `m` full gate summary).
  - Covers **6 gate kinds immediately**: `custom`, `task_triage`, `bead_snooze`, `flag_triage`, `bead_stale_cleanup`, and `plugins_required`.
- **Tests & Visual Snapshots:** Unit tests for chord shelf, 5-card overflow, click-to-copy focus restoration, prose chips, `FOUND IN TEXT` notes-before-preview priority, legacy `key: "y"` action reassignment, plus PNG visual snapshots (compact custom gate like `image-1.png` with declared snippets, and `GateCopyModal` dark/light).

#### Phase 3 — Dedicated Gate Modals: `PlanApproval`, `SudoRequest`, `LaunchApproval`, `WorkflowHITL` (`sase`)
- **`PlanApprovalModal` (`plan_approval_modal.py`, `plan_approval_gate_data.py`, `plan_approval_modal_controls.py`, `_plan_approval_view_layout.py`, `plan_approval_footer.py`, `_notification_plan_gate_load.py`):**
  - Load `copy_display` from verified `envelope` in `load_neutral_plan_modal_data()`.
  - Mount `GateCopyShelf` in left rail when declared/unavailable items exist.
  - Route `y` to `action_open_copy_panel` with `PLAN` section (`y` = Plan path so `yy` copies path, `c` = Plan contents, `r` = Research ref(s) when present), `SNIPPETS` (when declared), and `FOUND IN TEXT` (from `presentation.notes` only). Keep direct `Y` = Copy all plan contents!
  - Update footer hint (`y=Copy…  Y=Copy all`).
- **`SudoRequestModal` (`sudo_request_modal.py`, `_notification_sudo.py`):**
  - Pass `copy_display` and `copy_bundle_key` from verified `envelope`.
  - Mount `GateCopyShelf` only when declared/unavailable items exist; bind `y` to open `GateCopyModal` with structured `COMMANDS` (`1..` `shlex.join(cmd.argv)`), `SNIPPETS` (when declared), and `SUDO` (`s` = `sase sudo answer <id>`, `w` = cwd, `h` = manifest sha256, `j` = details JSON). Guard `y` when `#sudo-deny-feedback` has focus!
- **`LaunchApprovalModal` (`launch_approval_modal.py`, `_notification_launch_approval.py`):**
  - Load optional `copy_display`, `prompt`, `cwd` from verified bundle envelope (graceful fallback for legacy launch requests).
  - Mount `GateCopyShelf` when declared/unavailable items exist; bind `y` to open `GateCopyModal` with `SNIPPETS`, `FOUND IN TEXT` (prompt/preview), and `LAUNCH` (`p` prompt, `w` cwd, `t` preview, `r` request ID).
- **`WorkflowHITLModal` (`workflow_hitl_modal.py`, `_notification_hitl_modal.py`):**
  - Load `copy_display` from neutral HITL envelope (empty on legacy `hitl_request.json`).
  - Mount `GateCopyShelf` when declared/unavailable items exist; bind `y` to open `GateCopyModal` with `SNIPPETS`, `FOUND IN TEXT`, and `HITL` (`o` output YAML, `f` path-typed file path(s)).
- **Tests:** Focused modal copy-panel tests for each of the 4 modals, explicitly testing `SudoRequestModal` text-input focus guard and `PlanApprovalModal` `yy` vs `Y` behavior.

#### Phase 4 — Telegram Copy Buttons (`sase-telegram`), `/sase_gate` Skill & Reference Docs (`sase`)
- **`sase-telegram`:**
  - `src/sase_telegram/gate_flow.py`: Populate `GateView.copy_items` / `copy_unavailable` via version-skew-safe `import_module("sase.core.gate_copy_facade")`.
  - `src/sase_telegram/formatting.py`: Generalize `_question_copy_section` → `_copy_items_section`; render copy sections in `_format_gate`, `_format_plan_approval`, `_format_launch_approval`, and `_format_hitl` (within `MAX_MESSAGE_LENGTH`); append `_copy_button_rows` for ≤256-char items inside `render_gate_keyboard` (omitted when `open_choice_index is not None`).
  - Tests in `sase-telegram/tests/test_formatting.py` covering custom/plan/launch/hitl copy buttons, >256-char code-block fallback, AND-group toggle persistence, decision sub-keyboard suppression, and older-`sase` graceful degradation.
- **Skill & Docs (`sase`):**
  - Update `src/sase/macros/skills/sase_gate.md` with `presentation.copy` schema, authoring guidelines, and example (deploy with `sase skill init --force` post-merge per `generated_skills.md`).
  - Update `docs/reference/automation/notification-gates.md` and `docs/reference/tui/notifications-modal.md`.

### 4.3 Governing Decisions Cited
- **`decisions:rust-core-required`**: All copy normalization, display parsing, and candidate detection remain exclusively in `sase_core` with no Python reimplementation.
- **`decisions:corpus-before-mechanism`**: Avoids speculative plan frontmatter `copy:` syntax, speculative `--copy` CLI parsing, and speculative `sase_gateway` / `FleetAttention` wire churn ahead of consumers.
- **`decisions:gates-never-block`** & **`decisions:handoffs-end-through-host-completion`**: Normalization runs before staged handoff serialization (`GateSpec.from_mapping` / `to_dict`), so malformed `presentation.copy` fails synchronously at `sase gate create` rather than at post-finalizer host adoption.
- **`decisions:global-install-is-human-only`**: Agents propose reinstalls and other host-side actions through `/sase_gate`; giving custom gates first-class copiable snippets makes those human-in-the-loop verification and handoff commands dramatically smoother to execute.

---

## 5. Open Questions Worth Confirming Before Implementation

1. **`PlanApprovalModal` `y` shortcut:** Confirm that shifting `PlanApprovalModal`'s `y` from direct path-copy to the Copy panel (with `yy` copying the plan path and direct `Y` still copying full plan contents) matches Bryan's preference, vs. keeping `y` direct on plans without `presentation.copy`.
2. **Inline shelf card cap:** Confirm whether capping `GateCopyShelf` at 5 inline cards (with `+N more · press y`) is preferred over showing all cards inline inside the outer `VerticalScroll` of `CustomGateModal`.
3. **Auto-detected items cap (`MAX_DETECTED_CANDIDATES = 5`):** `image-1.png` had exactly 5 inline-code spans. Decide whether to keep cap 5 (zero `sase-core` change, encouraging agents to declare `presentation.copy` via `/sase_gate`) or raise the cap to 8 in `sase-core` for longer custom-gate notes.
