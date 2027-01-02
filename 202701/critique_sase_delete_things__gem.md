---
title: "Critique and Expansion of the sase_delete_things Project"
date: 2027-01-01
researcher: gem
bead: sase-2bb
---

# Critique and Expansion of `sase_delete_things`

> **Bottom line:** `sase_delete_things` targets real dead weight—its current 7 items cover **~170k+ LOC** (production + tests across `sase` and `sase-core`) of mostly unused machinery—but it needs three major corrections before execution:
> 1. **Fix three dangerous traps inside the current 7 items:** (a) deleting `agent_hijack` blindly breaks your in-review Seamless Reboots epic (`sase-252`), which piggybacks on hijack custody; (b) deleting `sase_gateway` blindly during remote-machine removal breaks your active Obsidian (`bob-ledger-tools`) bridge and `/sase_sudo`; and (c) naive "remove all unused macros" breaks programmatically invoked built-ins that Footprint misreports as zero-use (`#split_file`, `#with_feedback`, `#with_q_and_a`, `#fork_by_chat`, `#commit`, `#pr`).
> 2. **Reframe two items:** drop the `"in favor of bob task beads"` framing on Goals (SASE is public; replace with plain SASE beads, not Bob-specific coupling, and pause `groups/` before repeating the same mistake), and replace the rotting 1,400-row manual Footprint review with resolving `sase-1p8` (Footprint's own go/no-go) and cutting Footprint's unused human review UI while keeping its collector/CLI for agent-driven audits.
> 3. **Add the biggest missing user-facing deletions:** Mentors (`~10.8k LOC`, already "do not recommend" in your blog), Patch/Agent Revert & Restore (`~7.1k+ LOC`, 0 uses), the Temporary Migration Kit (`sase migrate`, `~6.9k LOC`), the `:` Command-Line Panel (`~4.7k LOC`, 0 uses since Sept 2026), User-Managed Agent Tribes (`~6.4k LOC`, 0 human uses), all 7 already-on `sunset` feature flags, Hidden Agents (`%hide`/`.`), legacy CLI aliases (`changespec`, `artifact-file`, `task`, `vcs`), dead TUI Statistics/Admin/modal surfaces (**126 unused modals = 20,428 LOC**; **10/10 `view:stats.*` sub-views = 0 hits**), and zero-use provider adapters (`qwen`, `opencode`).

---

## 1. Empirical Baseline: The Size of the Surface-Area Problem

All claims below were verified directly on `apollo` against the live codebase (`sase` + `sase-core`), `footprint.sqlite` (`2026-08-30` → `2027-01-01`, catalog rev `c5273340d69e`), `agent_artifact_index.sqlite` (**13,011 agent runs**), **22,546 prompts** (2,024 local `prompt_history` + 20,522 archived multi-machine agent prompts), `~/bob/sase*.md`, SASE's 43 accepted decision records, and the Dec 12 two-machine census (`research:202612/sase_footprint_two_machines`).

| Dimension | Measured Scale (2027-01-01) | Observed Use (apollo) |
| --- | ---: | ---: |
| `src/sase/*.py` production code | 1,752,480 LOC (`ace/` alone: 658,462 LOC) | — |
| `tests/*.py` test code | 2,079,459 LOC | — |
| `sase-core` Rust crates | 811,660 LOC | — |
| **Combined `sase` + `sase-core`** | **2,564,140 prod / 4,643,599 total LOC** | ~1 user |
| Cataloged Footprint features | 3,932 (8 surfaces) | 233 human (60d); 1,117 everyone (all-time) |
| Cold Footprint review candidates | 1,429 (844 CLI opts, 208 cmds, 199 TUI actions, 102 modals, 43 mode keys, 19 macros, 14 views) | **0 review decisions recorded** |
| Top-level CLI commands (+ plugins) | 75+ (+ 3 plugin commands) | 9 command families have 0 uses all-time |
| TUI modals (`view:modal.*`) | 189 cataloged | 63 used / **126 unused (20,428 LOC)** |
| TUI keymaps (`default_config.yml`) | ~450+ across 14 scopes (`app`: 192, `memory`: 40, `leader`: 33, `statistics`: 28, `projects`: 26, `command_line`: 24, `snippets`: 23…) | Top 10 actions = ~78% of human TUI use |
| `config.ace` config leaves | 623 | 1 overridden/used |

> **Single-machine caveat:** Live SQLite counts come from `apollo` (plus multi-machine archived prompts and the Dec 12 `athena` + `apollo` census). Features that differ by machine role—e.g. `athena` does more plan approvals/copying, `hypnos` (MacBook) runs interactive tmux/Obsidian—are explicitly flagged in Section 3 (Tier 3: "Verify on `athena` and `hypnos` Before Deciding").

---

## 2. Item-by-Item Critique of the Current 7 Tasks

### Summary Scorecard

| # | Task in `sase_delete_things.md` | Verdict | Est. Deletable Scope | Key Nuance / Trap |
| --- | --- | --- | --- | --- |
| 1 | `^delete-remote-machine` — Delete remote machine integration | **Strong Agree** | **~100k+ LOC** (prod + tests) | **Surgical boundary:** cut fleet/federation in `sase_gateway` (17.5k LOC), **preserve** mobile/HTTP leg (active Obsidian `bob-ledger-tools` client!) and `sase_sudo_runner`. |
| 2 | `^repeat` — Remove `%repeat` directive | **Strong Agree** | ~1–2k LOC across 20+ touchpoints | 0 uses in 22,546 prompts; 0 `STOP` vars in 3,537. Removes cross-cutting `repeat_stopped` / Jinja / `sase_var` / swarm-guard tax. Keep YAML workflow `repeat:` unless also audited. |
| 3 | `^obsolete-goals` — Obsolete goals ledger in favor of bob task beads | **Agree on Cut, Disagree on Framing** | **~16.4k LOC** (13.7k prod + 2.7k tests) | **0 goals exist across all 11 projects.** Cut before `goals-host-binds` lands—but replace with **standard SASE beads**, not Bob-specific coupling, and pause `groups/` (`sase#^task-groups`). |
| 4 | `^artifacts-sub-tabs` — Keep only Commits, Patches, Beads | **Mostly Agree (2 caveats)** | **~17.4k prod LOC** (51% of Artifacts TUI!) | Immediately cut retired `agents` pane (2.9k LOC) + disabled beta `files` pane (4.3k LOC). Confirm TUI browse fallback for Plans/Research before deleting 10.2k LOC provider-pane compiler. |
| 5 | `^remove-unused-macros` — Remove ALL unused macros | **Partial Agree (High footgun)** | ~10 built-ins + ~15–20 personal macros | Footprint misses programmatic callers (`#split_file` 212×, `#commit` 79×, `#pr` 34×, `#with_feedback`, `#with_q_and_a`, `#fork_by_chat`). Split into 4 ownership buckets first. |
| 6 | `^do-first-footprint-review` — Do your first Footprint review | **Disagree (as designed)** | Cut ~5–8k LOC review UI (or all ~13k) | 1,308 / 1,485 atomic rows (59% CLI flags!) won't get manually reviewed; 0 decisions recorded; `view:tab.files` has 522 false hits; 17,185 unknown IDs. Resolve `sase-1p8` and switch to agent-driven subsystem audits. |
| 7 | `^delete-agent-hijack` — Delete Agent hijack (bead interrupts solve this) | **Agree on UX Cut, Disagree on Premise & Blind Delete** | **~45–54k LOC** (30.4k prod + 23.5k tests) | **Hidden blocker:** `sase reboot` (`sase-252`, in Review) depends directly on `agent_hijack` custody/ledger! Also, `kill_and_edit` (247×) + `kill_agent` (139×)—not bead interrupts—displaced hijack (2 uses total, last Dec 5). |

---

### 2.1 `^delete-remote-machine` — Delete Remote Machine Integration (**Strong Agree — with Surgical Boundary**)

**Why I strongly agree:**
- **Highest-ROI cut in the entire project:** Remote dispatch / fleet / federation / `sase machine` spans **~19.1k LOC** in `sase_core` (`fleet_contract` 12,282 + `fleet_attention_context` 2,455 + `fleet_attention` 2,404 + `machine_setup` 1,958), **17,487 LOC** of fleet/federation code inside `sase_gateway` (`federation_worker` 5,450 + `fleet_reads` 5,213 + `fleet_auth` 1,336 + `fleet_handlers` 846 + `fleet_attention_handlers` 877 + `fleet_launch`/`fleet_attention`/`fleet_mutations`), **22,194 LOC** in `src/sase/` (`dispatch/` 11,188 + CLI + TUI), and **42,065 LOC** in Python tests—roughly **~100k+ LOC** total.
- **Zero live human use:** On apollo, human uses are **0** across all 18 `cli:machine.*` commands, all 13 `tui:machines.*` actions, `view:admin.machines`, and all 6 `tui:app.*remote*` actions. Across 22,546 prompts, `%dispatch` appeared once as prose—**zero real `%dispatch` launches**. In `agent_artifact_index.sqlite`, `source_machine` and `imported_owner_machine` are NULL for all **13,011 rows**.
- **Already partially retired:** `decisions:agents-sync-publish-only` (epic `sase-ws`) already deleted the agents-sync import leg. Meanwhile, your real multi-machine workflow already works *without* SASE fleet RPC: Bob `sase @athena`/`@apollo`/`@mac` blocks + git-synced sidecars + one Telegram bot per machine (`decisions:one-telegram-bot-per-machine`).

**Critical boundary / concern (DO NOT over-delete!):**
- `crates/sase_gateway` (**39,352 LOC**) bundles **three** distinct subsystems into one crate:
  1. **Fleet/federation (`17,487 LOC` + fleet routes/contract):** **Delete.**
  2. **Mobile/HTTP gateway (`2,648 LOC` + shared router/storage/bridge):** **ACTIVE—DO NOT DELETE BLINDLY!** `~/.sase/mobile_gateway/devices.json` has an active paired client: **`Obsidian (bob-ledger-tools)`** (paired `2026-12-22`, last seen `2026-12-31`), executing `mobile.notification-bridge.gate-action` and reading `mobile_gateway.capacity_logins`. Deleting `sase_gateway` wholesale would break Obsidian gate approvals and capacity reporting!
  3. **`sase_sudo_runner` (`5,555 LOC`):** **ACTIVE—DO NOT DELETE!** (`cli:sudo` 424 uses, `skill:sase_sudo` 95 uses).
- **Secondary cleanup unlocked:** Deleting remote machines also retires **Machine Tabs (`⌨ <alias>`)** and `sase/memory/dispatch.md` and resolves `[[sase#^replace-remote-machines]]` (decide explicitly whether cross-machine notification aggregation / tmux jump is still wanted as a small standalone hack or closed too).

---

### 2.2 `^repeat` — Remove the `%repeat` Directive (**Strong Agree**)

**Why I strongly agree:**
- **Zero usage anywhere:** **0 occurrences** of `%repeat` or `%r` across **22,546 prompts**, and **0 `STOP` output variables** across all **3,537 rows** in `agent_output_variables`.
- **Disproportionate cross-cutting complexity:** Even though `%repeat` sounds small, it leaks into **every layer of SASE**:
  - `done.json` schema (`repeat_stopped` marker) across `sase_core/agent_run_state`, `sase_core/agent_scan`, `sase_core/fleet_owner_facts`, `wait_dependency_resolution`, and `stranded_facts_members`.
  - A reserved `STOP` output variable documented in `/sase_var` solely for aborting repeat chains.
  - Special Jinja template variables, hover docs, and diagnostics in `sase_core/editor/jinja/{catalog,scope,assist,docs,hover,wire}.rs`.
  - Special refusal/exclusion guards in `%hold`, `sase_core/editor/sase_block/analyze.rs`, `work_sase_swarm.py`, and `_work_sase_block_probe.py`.
- **Small clarification:** Keep this strictly scoped to the `%repeat` / `%r` **prompt directive** (and its `repeat_stopped` / `STOP` / Jinja vars). YAML workflow step `repeat:` loops (`workflow.schema.json`) are a separate mechanism; don't accidentally tangle them unless you choose to prune YAML workflow loop features separately.

---

### 2.3 `^obsolete-goals` — Obsolete the Goals Ledger in Favor of Bob Task Beads (**Agree on Deletion; Disagree on Framing**)

**Why I agree on deleting the Goals Ledger now:**
- **Complete zero-corpus feature:** `sase goal list -a -s all` returns **zero goals (active OR settled) across all 11 enabled projects** (`bob-cli`, `body`, `cash`, `dev`, `fleet`, `gtd`, `job`, `love`, `nut`, `sase`, `yogi-interview`). Human CLI uses = **0**. TUI views = **0**.
- **Significant dead weight:** **13,708 production LOC** (`10,789` Rust in `sase_core/goal/` + `640` PyO3 in `sase_core_py/goals/` + `2,279` Python in `src/sase/goals/`) + **2,669+ Python test LOC** = **~16.4k LOC**, plus sidecar auto-sync hooks and `@goal:` artifact provider wiring.
- **Peak cheap moment to cut:** Only **21 Python files** reference `goals` today, meaning `decisions:goals-host-binds` (mandatory host binding on every LLM turn) has **not** yet been wired across all launch paths. Cutting G1 *before* G2 binds every launch avoids an order-of-magnitude harder removal later, and directly honors `decisions:corpus-before-mechanism`.

**What I disagree with / major concerns:**
1. **Drop `"in favor of bob task beads"` from SASE's architecture.** Your top-level SASE goal is a public open-source project (`sase.sh`, `>=1000` GitHub stars), whereas **Bob is your private Obsidian system** (`sase-bob` is an optional plugin). Core SASE must not depend on or conceptually defer to Bob task beads. The clean framing is: **obsolete the Goals Ledger in favor of standard SASE task/plan/epic beads** (which `sase-bob` bridges to Obsidian tasks for you, while non-Bob SASE users still have a coherent, self-contained bead model).
2. **Watch out for `sase#^task-groups` recreating Goals under a new name!** In `done/sase_done#^q-project-beads` (`sase-26y`, Dec 28), research recommended building a brand-new Rust-owned `groups/` store *"outside `beads/events/` (like `goals/`)"*. Deleting `goals/` only to immediately build `groups/` with the exact same architecture risks repeating `corpus-before-mechanism`—unless you first prove a real corpus of multi-bead initiatives that plain beads/epics cannot express.
3. **Supersede the two decision records cleanly:** Mark `decisions:goal-ledger` and `decisions:goals-host-binds` superseded by a new decision record explaining why beads (not a second ledger) own outcomes.

---

### 2.4 `^artifacts-sub-tabs` — Artifacts Tab Should Just Have: Commits, Patches, Beads (**Mostly Agree — Two Verification Caveats**)

**What actually exists on the Artifacts tab today (`34,144 LOC` total across `src/sase/ace/tui/`):**

| Artifacts TUI Component | Current Status | Production LOC | Recommendation |
| --- | --- | ---: | --- |
| `agents` pane (`agents_*.py`, `artifacts_agents.py`) | **Retired** behind sunset flag `artifacts_agent_pane_retired` (`sase-1kb`, default ON) | **2,928** | **Delete immediately** (+ retire sunset flag) |
| `files` pane (`files_*.py`, `artifacts_files.py`) | **Disabled** behind beta flag `artifacts_files_pane` (`sase-1nu`, default OFF) | **4,304** | **Delete immediately** (+ retire beta flag) |
| Dynamic document-provider panes (`Plans`, `Research`, etc.: `plans_*.py`, `artifacts_plans.py`) | Live dynamic tabs (`ref:plan`, `ref:research`) | **5,056** | **Delete if TUI browse fallback is confirmed** |
| Provider discovery + capability compiler + OKLCH palette (`_artifact_tab_*.py`, `artifact_tabs.py`) | Powers dynamic panes & capability verdicts | **5,109** | **Shrink/delete** (~90% unnecessary for 3 fixed tabs!) |
| Core panes (`Commits` / `Patches` / `Beads` + shared widgets) | Live | **16,747** | **Keep** (and audit usage of `Patches`/`Commits`) |

**Why this cut is huge:** Dropping `agents`, `files`, and dynamic provider panes eliminates **~17,397 production LOC (51% of the entire Artifacts tab)**—including an entire capability-verdict compiler (`PaneCapability`, `CapabilityVerdict`), background provider-discovery thread, and 9-color OKLCH perceptual-distance hue allocator built just to color dynamic sub-tabs! Removing `current_files_subtab` also fixes a live Footprint bug where the retired `watch_current_files_subtab` compatibility watcher logs **522 fake `view:tab.files` hits** (one on every TUI startup!).

**Two caveats / open questions:**
1. **Confirm your TUI fallback for browsing Plans and Research reports:** Footprint does *not* catalog dynamic `ref:plan` / `ref:research` panes, so we cannot measure how often you opened them. Before deleting `plans_pane.py`, confirm you're comfortable accessing past plans and research exclusively via: (a) the **Beads** sub-tab (plan/epic beads link plans + research; `v` opens attachments), (b) the **Agents** tab Archive/detail deck (`Artifacts` lane), (c) plan-approval notifications, and (d) `sase plan` / `sase artifact` / `sase pager` CLI. (If you still want fast fuzzy-open of any plan/research file from the TUI, a tiny 100-LOC picker modal beats 10,165 LOC of dynamic sub-tab infrastructure.)
2. **Bigger question about the remaining 3 sub-tabs:** On apollo, `view:tab.artifacts` was only opened **19 times across 66 days** (`view:tab.beads`: 1, `view:tab.patches`: 0, `view:tab.stitches`: 0 [note: default sub-tab doesn't fire the change watcher on tab entry]). Check `athena` too, and check how this interacts with `[[sase#^vcs-tab]]` (your older idea to split Commits/Patches into a VCS tab).

---

### 2.5 `^remove-unused-macros` — Remove ALL Unused Macros! (**Partial Agree — High Footgun Without Separating Ownership & Programmatic Callers**)

**Why naive execution is dangerous:**
`sase macro list` resolves **135 macros** (84 non-memory/non-skill macros + 26 `memory/*` auto-macros + 25 `skill/*` macros). Footprint **only catalogs 22 built-in package macros** and reports **18 of 22 as zero-use**—yet scanning 22,546 real prompts and `src/sase/` callers proves Footprint misses heavily used programmatic macros!

| Ownership Bucket | Count | Clearly Safe to Delete Now | **DO NOT Blindly Delete** (Programmatic / Active) |
| --- | ---: | --- | --- |
| **1. Built-in package macros (`src/sase/macros/`)** | 22 | **`#eval_ifs_loops`** (test fixture! 0 refs/uses), **`#eval_parallel`** (test fixture! 0 refs/uses), **`#file`** (0 uses, hardcodes `bb/sase/file`!), **`#mentor`** & **`#make_mentor_changes`** (0 uses, delete with Mentors), **`#footprint_review`** (0 uses, if review UI cut), **`#t`** (0 uses, trivial `%wait(time=...)` wrapper), **`#tribe`** (0 uses, delete with User Tribes) | `#split_file` (**212 runs** via `toobig_split`!), `#commit` (**79**), `#pr` (**34**), `#propose` (**4**), `#git` (**26**), `#coder` (**140**), `#fork` (**5,598**), `#fork_by_chat` (5 code callers), `#with_feedback` (2 code callers), `#with_q_and_a` (1 code caller), `#summarize` (5 code callers), `#json` (used by `#summarize`/structured steps), `#sync` (3), `#fix_hook` (3 runs, 7 code callers) |
| **2. `default_config.yml` macros** | 13 | Verify & cut 0-use / 0-code-ref ones: **`#bd/review/plan`**, **`#bd/review/prompt`**, **`#prompt/approve`**, **`#prompt/review`**, **`#x`** (`@$(sase_xcmd ...)`, 0 uses), **`#review`** (0 uses), **`#epic`** (0 uses; confirm docs/habits) | `#bd/work_phase_bead` (**5,811**), `#plan` (**785**), `#bd/land_epic` (**637**), `#bd/work_task` (**188**), `#if_not_plan` (**20**), `#bd/land_task` (1 — brand-new swarm land default!) |
| **3. Personal `config` macros (chezmoi `sase.yml`)** | 30 | Separate repo (`chezmoi`)! Dead/stale model aliases & 0-use macros: **`#codex3`** (`gpt-5.3-codex`), **`#m_spark`** (`gpt-5.3-codex-spark`), **`#m_qwen`** (0 runs), **`#m_fable`**, **`#m_agy`**, **`#m_agy_pro`**, **`#m_agy_pro_flash`**, **`#m_flash`**, **`#m_codex`**, **`#bd/review_tasks`**, **`#nvim`**, **`#prs/compare`**, **`#rchat`**, **`#research_and_plan`**, **`#review_research_comments`**, **`#tale`** | `#beau` (**2,054**), `#if_so_plan` (**49**), `#actstat` (**19**), `#m_opus` (9), `#grill` (6), `#bea` (5), `#split_epic` (2), `#m_sonnet` (2), `#perf` (1), plus new swarm shortcuts `#m_opus_sonnet`, `#m_opus_codex`, `#m_swarm` |
| **4. Home (`~/sase/macros/`), Project (`sase/macros/`), Plugins** | 19 | Audit 0-use ones: `#pick_plan` (home), `#sase/reads` & `#sase/sync` (project), `#research/more`, `#research/plan`, `#research/prompt` (`sase-research-artifacts`) | `#gh` (**17,875**), `#research` (**2,993**), `#research/image` (**558**), `#research_swarm` (**414**), `#research/diagrams` (**360**), `#sshot` (**329**), `#research/audio` (**27**), `#bob`/`#for`, `#pr_diff`/`#prdd` (plugin hook tags) |

**Actionable recommendation:** Split `^remove-unused-macros` into (a) **SASE repo cleanup** (immediately delete the two leaked test fixtures `eval_ifs_loops` & `eval_parallel`, hardcoded `file.yml`, dead `default_config` macros, and mentor/tribe/footprint macros) and (b) **Chezmoi personal macro cleanup** (prune the ~15 stale personal `sase.yml` macros). Never delete any macro carrying a system `tags:` hook or referenced in `src/sase/` without removing its caller.

---

### 2.6 `^do-first-footprint-review` — Do Your First "Footprint" Review! (**Disagree With Doing It Manually as Designed**)

**Why this task keeps rotting (3× in `ROTTEN LOG`, 0 rows in `reviews`):**
1. **Unreviewable granularity:** Your screenshots show **1,308 candidates on `athena`** and **1,485 on `apollo`** (currently **1,429** on `apollo`), of which **844 (59%) are individual CLI options** (`--format`, `--limit`, etc.). Manual item-by-item triage of 1,400+ leaves is a UX dead end.
2. **Footprint fails its own go/no-go test (`sase-1p8`, due since Dec 27):**
   - `sase-1p8` explicitly states: *"The plan requires that Footprint pass its own test: none of its surfaces are overlay-protected... Decide whether the view, the review loop, and `#footprint_review` earned their keep."*
   - On apollo, **every human-facing Footprint review surface has ZERO uses all-time**: `view:stats.footprint` (**0**), `cli:footprint.decide` (**0**), `macro:footprint_review` (**0**), `tui:statistics.finish_footprint_review` (**0**), all 3 footprint review modals (**0**), `cli:footprint.import` (**0**), `cli:footprint.backfill` (**0**), `cli:footprint.clear` (**0**), `cli:footprint.mode` (**0**). The *only* Footprint usage was **agents** running `cli:footprint.list`/`show`/`status` (184 calls across 6 days in Dec 9–17) to research SASE usage!
3. **Serious data-quality leaks still distort the Cold list:**
   - **17,185 unknown-ID faults** (504 in the last 7 days alone: `plugin:~third_party`, `tui:app.cancel`, `tui:app.next_option`, `tui:gate.submit_numbered_branch`, `tui:gate.cancel`, etc.).
   - **`view:tab.files` recorded 522 false-positive hits** from a retired watcher (`watch_current_files_subtab`) firing on every TUI launch.
   - **`view` surface coverage shows `· · · · · · ·`** in `sase footprint status` (and is missing from the `coverage` table).
   - **Two-machine blind spot:** `export`/`import` omits CLI options and the current week, so a single-machine review falsely flags surfaces used on the other machine.

**Recommended pivot:**
- **Do NOT spend hours clicking through 1,400 rows in the TUI.**
- **Resolve `sase-1p8` now:** Keep Footprint's **lean local collector + SQLite ledger + `sase footprint list/show/status` CLI** (it proved genuinely useful—this very critique relies on it!), and **delete Footprint's entire unused human-review UI and ceremony** (`view:stats.footprint`, the 3 footprint TUI modals, `cli:footprint.decide`, `backfill`, `export`/`import`, `macro:footprint_review`, `finish_footprint_review` keymap).
- Replace the manual review ritual with an **agent-driven quarterly subsystem audit** (like this report) that aggregates `footprint.sqlite` across machines by **subsystem/area × LOC**, ignoring atomic CLI flags.

---

### 2.7 `^delete-agent-hijack` — Delete Agent Hijack Implementation (**Agree on Deleting Interactive UX; Disagree on Premise & Blind Full-Module Delete**)

**Why interactive Agent Hijack should go:**
- **Near-zero real use despite huge maintenance cost:** `agent_hijack` is **30,414 production LOC** (`20,293` Python across **74 files** in `src/sase/agent/hijack/` + `8,732` Rust in `sase_core/agent_hijack/` + `1,389` PyO3) plus **23,461+ Python test LOC** = **~54,000 LOC**.
- Yet on apollo across 4 months:
  - `tui:leader.hijack_agent` (`,k`): **2 uses total**, last on **2026-12-05** (~1 month ago).
  - `done_outcome = 'hijacked'` in `agent_artifact_index.sqlite`: **0 rows out of 13,011 agents**.
- **What actually displaced it (correcting the premise):** The task note says `"(bead interrupts solve this)"`, which is only half-true:
  - Bead edits (`decisions:live-bead-not-snapshot`) only fire **at end-of-turn** (finalizer refusal), not mid-turn; bead cancel (`decisions:canceled-bead-stops-agents`) stops immediately but cancels the bead; and ad-hoc non-bead runs exist (`no_bead` = 2,867 of 3,950 Dec runs in `agent_artifact_index`, including sub-turns).
  - What *actually* replaced hijack in your daily habit is **`tui:leader.kill_and_edit` (203 uses, last Dec 30) + `tui:leader.kill_and_edit_last` (44 uses, last Dec 31) + `tui:app.kill_agent` (139 uses, last Jan 1)** + bead notes/cancels! Stopping an agent and re-steering it is already solved by `kill_and_edit` + recovery snapshots without a 54k-LOC custody/latch/escalation state machine.

**CRITICAL HIDDEN BLOCKER discovered in code:**
- **Your in-review Seamless Reboots epic (`sase-252`, created Dec 26) IS BUILT DIRECTLY ON TOP OF `agent_hijack`!**
- `sase_core/src/agent_hijack/reboot.rs` (`agent_hijack_reboot_pause`, `agent_hijack_reboot_expiry`) and `sase_core/src/machine_restart/{transition,hold,facts,after,before}.rs` directly depend on `AgentHijackRecordWire`, `HIJACK_HELD`, and `HIJACK_RESOLVED` to park running workspaces across a reboot and resume them after boot.
- **You cannot blindly delete `agent_hijack` without deciding `sase-252` at the same time.**

**Two clean paths forward:**
1. **Option A (Recommended if keeping `sase reboot`):** Delete the entire **user-facing interactive Hijack surface** (`,k`, `sase agent hijack`, hijack recovery modal/escalation ladder, pending-latch UI, `config.agent_hijack.*`, and pull the `agent_hijack` fold out of `sase_blog_zettel/agents_are_single_turn.md`), and collapse the surviving backend into a minimal internal `restart_pause` custody helper (~10–15% of current LOC, deleting ~45k+ LOC).
2. **Option B (Cleanest if `sase reboot` can use recovery snapshots):** Have `sase reboot` snapshot dirty diffs and relaunch cleanly after boot without holding live workspace claims through a hijack ledger, then delete **all ~54k LOC** of `agent_hijack`.

---

## 3. What Other User-Facing Functionality Should Probably Go Too?

Focusing strictly on **user-facing functionality** (TUI tabs/modes/modals/keymaps, CLI commands, prompt directives, skills, providers, and config surfaces), here are the strongest deletion candidates **currently missing from `sase_delete_things.md`**, ranked by `(Code + Cognitive Tax) × Confidence`.

### Tier 1 — High-Confidence Deletions (Zero/Near-Zero Use, Clear Proof, Low Risk)

| # | User-Facing Feature | Code Footprint | Live Usage Evidence (apollo) | Why It Should Go |
| --- | --- | ---: | --- | --- |
| **1** | **Mentors & Automated Review Comments** (`sase comments`, `mentor.yml`, `make_mentor_changes.yml`, `mentor_review` modal, `,m`/`,M` leader keys, `mentor_checks` job, `docs/guides/get-automated-code-review.md`) | **~10.8k+ LOC** (6.2k src + 4.5k tests + 33 `sase-core` refs + 637-LOC modal) | **0/12** Footprint surfaces; **0 profiles** since `2026-08-09` (`21da671e2b`); **0 runs** in 10,296+ agents | You literally wrote in `sase_blog_zettel/mentors.md`: *"They are fully built, and I don't recommend them."* Keeping dead, unrecommended core code actively misleads readers of `sase.sh`. |
| **2** | **Patch/Agent Revert & Restore** (`sase revert`, `sase restore`, `sase patch revert/restore`, `sase agent revert`, `,R`, `confirm_revert_agent` modal, `toggle_hide_reverted`) | **~7.1k+ prod LOC** (~8.2k w/ tests; 355-LOC modal) | **0 uses all-time** across all **12** revert/restore surfaces (only prompt-stash restore is used: 157×) | Pure relic of Google's `fig`/`hg` CL workflow (pruning a CL and archiving its diff). On Git/GitHub, `git revert` and reopening PRs replace it completely. |
| **3** | **Temporary Migration Kit** (`sase migrate`, `src/sase/migration_kit/`, `sase_core/migration/`) | **~6.9k LOC** (3.5k Py + 3.4k Rust/PyO3) | **0 human uses** (6 agent checks); `sase-x7.14` stuck 3+ months | Its own help text says *"Temporary offline migration kit... deleted in its entirety once the cutover completes."* Finish/close `sase-x7` and remove it from `sase --full-help`. |
| **4** | **TUI `:` Command-Line Panel** (`sase_core/command_line/`, `command_line` modal, 24 keymaps, `run_cmd` leader key) | **~4.7k+ LOC** (3.4k Rust/PyO3 + 1.3k Py + 456-LOC modal) | **0/26** Footprint uses; **`command_line_history.json` has 2 entries total, both from Sept 26–27, 2026** | Completely abandoned for 3+ months. **Timely warning:** your in-progress task `sase-2ba` (*Show Bead Keymap on Agents Tab*) considers reviving `:` for one action—don't keep a 4.7k-LOC frozen command-line grammar parser alive for a single keybind! |
| **5** | **User-Managed Agent Tribes** (`#tribe`, `sase agent tribe`, `AgentTribeModal`, `%id(tribe=...)`) | **~6.4k LOC** (`*tribe*` + 241-LOC modal) | **0/8** Footprint uses; **0 `#tribe` uses** in 22,546 prompts; **0 custom tribes** in 13,011 agents (only system tags `epic` & `research`) | SASE has too many overlapping agent-grouping axes (Sessions, Clans, Hoods, Tribes, Tabs). Replace user-managed tribes with a tiny read-only system clan kind (`epic`/`research`) and delete the user-facing Tribe CRUD/modal/CLI/macro surface. |
| **6** | **7 Already-On `sunset` Feature Flags + Abandoned Beta Flag** (`artifacts_agent_pane_retired`, `{claude,codex,grok,muse}_explicit_instructions`, `local_config_command_trust`, `scheduled_agents_require_standing_task`, `artifacts_files_pane`) | Cross-cutting Off branches in every provider + TUI + scheduler | All 7 sunset flags default ON (`sase-1kb`, `1kv`, `1ks`, `1kt`, `1ku`, `1sc`, `29v`); `artifacts_files_pane` (`sase-1nu`) OFF | Per `sase/memory/sase_flags.md`, retiring sunset flags deletes dead Off branches and makes the On path unconditional. Low-risk, high-clarity debt payoff. |
| **7** | **Hidden Agents (`%hide` directive + `.` keymap)** | Cross-cutting TUI filter/row state | **0 `%hide` uses** in 22,546 prompts; 4 toggle hits in Footprint | Already queued in `sase_better_tui#^remove-hidden-agents` (currently buried at P3 until Mar 2027). Pull it into `sase_delete_things` and ship it. |
| **8** | **Legacy CLI Aliases & Zero-Use Utility Commands** (`sase changespec`, `sase artifact-file`, `sase task`, `sase vcs`, `sase axe` vs `sase scheduler`, **`sase repro`**, **`sase file-history`** CLI) | ~1.5k+ LOC + parser/help/completion surface | `cli.repro`: **0** (and 2 dead leader keys); `cli.file-history`: **0**; dual aliases bloat 75+ top-level CLI commands | `sase task` actively collides mentally with task beads (it's an alias for `proc`!). `changespec` and `artifact-file` are retired nouns. Note: keep Rust `sase_core/file_history` (used by editor/LSP) even if removing the unused `sase file-history` CLI command. |

### Tier 2 — Major Consolidation / Redesign Candidates (Huge Surface Reduction; Requires a Product Call)

| # | User-Facing Feature | Code Footprint | Live Usage Evidence (apollo) | Product Tradeoff & Recommendation |
| --- | --- | ---: | --- | --- |
| **9** | **TUI Statistics Dashboard (10 `view:stats.*` sub-views) + Footprint TUI Review Loop** | **~38.5k+ LOC** (`src/sase/stats/` 14.8k + `sase_core/{project_stats,agent_stats}` 23.7k) + **~13k LOC** Footprint | `view:admin.statistics`: **3 hits on 1 single day (Nov 7)**; **all 10 `view:stats.*` views = 0 hits**; `tui.statistics`: 1/29 keys used; `cli.stats`: 24 agent uses | Keep a lean `sase stats` CLI (used by agents for reports/questions) and delete the entire interactive 10-view TUI Statistics/Footprint dashboard + 550-LOC `statistics_view_picker` modal + 28 keymaps. |
| **10** | **Custom Agent Tabs (`%tab`, `AgentTabPickerModal`, `LaunchTabPickerModal`, `agent_tab_strip`)** | Multi-file TUI + `sase_core_py/agent_tab` | **0/11** Footprint uses; **1 `%tab`** across 22,546 prompts | Once Remote Machine Integration deletes Machine Tabs (`⌨ <alias>`), custom `%tab` loses its primary justification. Evaluate deleting Agent Tabs so users only learn Sessions + Clans + Hoods! |
| **11** | **Admin Center Bloat + Dead TUI Modes + Unused Modals** | **126 unused modals = 20,428 LOC**; ~140+ unused keymaps | `tui.bang` (`!`): **0/5**; `tui.saved_query`: **0/13**; `tui.tool_runs`: **0/16**; `tui.bead_issue`: **0/6**; `view:admin.{machines,tools,updates}`: **0**; `tui.memory`: 4/40 (last Nov 13); `tui.projects`: 1/28 (last Nov 30); `tui.leader`: **16/33 unused** | Shrink Admin Center from 8 tabs to **3–4 tabs** (`Config`, `Procs`, `Logs`, optionally `Updates`). Cut Bang mode, Saved Queries, TUI Memory CRUD forms (`memory_note_form` 273 LOC + `memory_strand_form` 224 LOC—you edit memory in Neovim/agents), and top dead modals (`axe_entry_editor` 592 LOC, `agent_action_chooser` 568 LOC, `saved_agent_group_revival` 529 LOC, `macro_select` 528 LOC, `runners` 503 LOC, `alias_history` 474 LOC, `agent_run_log` 461 LOC, `unified_macro_save` 454 LOC, `selector_builder` 435 LOC, `node_finder` 396 LOC, `agent_grouping` 351 LOC). |
| **12** | **Zero-Use Built-in LLM Provider Adapters (`qwen`, `opencode`)** | **1,395 LOC** (`qwen.py`, `opencode.py`, subprocess + tool-call parsers) | **0 runs out of 13,011 agents** (live usage is `codex` 4,521, `claude` 4,100, `muse` 1,948, `grok` 1,652, `agy` 735) | Either delete unused adapters or adopt a policy that non-core providers live as plugins (never bundled in core SASE unless actively used). |
| **13** | **Unused Directives & Skills: `%hold`, `%proc` directive, `skill:sase_escalate`** | `%hold`: **3,490 Rust+PyO3 LOC**; `%proc`: parser/docs; `sase_escalate`: 1 skill | `%hold`: **0 local prompts** (4 archive mentions; E2E task still open since Oct 11; note `cli:agent.hold` has 27 agent uses—check who calls it!); `%proc` directive: **0 local / 1 archive** (distinct from active `sase proc` runtime: 171 runs); `skill:sase_escalate`: **0 uses** (sole unused skill of 20!) | Automatic below-floor escalation (`decisions:below-floor-strands-escalate`) already handles escalation without agents self-invoking `/sase_escalate`. Audit whether `%hold` prompt syntax and `%proc` prompt syntax earn their grammar/documentation weight. |
| **14** | **Unused Mobile Gateway Sub-Surfaces** (FCM Push + `mobile.agent-bridge` + `mobile.helper-bridge`) | `push.rs` (**674 LOC**) + 7 `fcm_*` config keys + 15 zero-use bridge CLI subcommands | **0 mobile phones paired** (only desktop Obsidian `bob-ledger-tools`); **0 uses** across all 8 `agent-bridge` and 7 `helper-bridge` commands | Keep the lean HTTP/pairing/gate/capacity endpoints that Obsidian uses; drop Firebase/FCM push plumbing and unused phone-app bridges until a mobile app actually exists (`corpus-before-mechanism`). |
| **15** | **Config & Copy-Palette Explosion** (`623` `config.ace` leaves; `78` Copy-as targets) | Massive schema/config/test surface | `config.ace`: **1/623** overridden; Copy-as palette opened 210× (Dec 12 census), target clock restarted Dec 13 (`sase-1x7`) | Wait until **Feb 11, 2027** (60d after `sase-1x7`), then prune the bottom ~60 unused Copy-as targets. Freeze adding new `ace.keymaps.*` config knobs unless a user actually rebinds them. |

### Tier 3 — Verify on `athena` and `hypnos` Before Deciding (Single-Machine Bias Checks)

1. **`sase tmux-agent`** (`2,474 LOC` + `362-LOC` modal): **0 uses on `apollo`**, but its help mentions `bind A run "sase tmux-agent"`—verify whether you actively use it on `hypnos` (MacBook) or `athena` before cutting.
2. **Prompt Composer Next-Word N-Gram Prediction (`sase_core/prompt_prediction`: `9,493 LOC`)**: Enabled by default (`next_word: auto`), yet `tui.prompt_completion` recorded only **1 hit** on apollo (Dec 15). Verify whether ghost-text acceptance is uninstrumented or genuinely ignored—9.5k LOC of custom Rust stupid-backoff n-gram modeling is a huge cut if you don't use it!
3. **SASE Built-in Snippets (`src/sase/snippet/` + TUI Snippets: `9,759 LOC`)**: You *do* actively use snippets (`25` human + `26` agent Footprint hits, dozens of user snippets in `sase snippet list`), *and* you're migrating `snipstop` → `sase-org/sigla` (`sase#^sigla`). **Do not delete SASE snippets today**, but plan a single clean cutover to `sigla` and trim the **22/23 unused TUI snippet-editor keymaps** (`snippet_form` 308 LOC).

### Explicitly DO NOT Cut (False-Positive Guards Verified in Live State)

- **`sase_macro_lsp` (`29,303 Rust LOC`):** `cli:lsp` shows 0 Footprint hits only because Neovim launches the `sase-macro-lsp` binary directly; `~/.sase/macro_lsp/` catalogs were refreshed minutes before this audit (`2027-01-01 23:29`). Actively used.
- **`sase_gateway` HTTP/Obsidian leg & `sase_sudo_runner`:** Powers Obsidian (`bob-ledger-tools`) gate approvals + capacity logins and `/sase_sudo` (424 CLI / 95 skill uses).
- **`autonomy` runtime (`%auto`):** Actively evaluating gates (`501` entries in `~/.sase/autonomy/decisions.jsonl`, latest `2027-01-01`).
- **`src/sase/agent_clis/` library:** Even though standalone `sase agent-cli` has 0 direct CLI calls, the library actively powers `,U` comprehensive updates (`513` human presses!). Only the standalone CLI entry point could be hidden/trimmed.
- **Programmatically invoked macros** listed in Section 2.5 (`#split_file`, `#fork_by_chat`, `#with_feedback`, `#with_q_and_a`, `#summarize`, `#commit`, `#pr`, `#propose`, `#bd/*`, `#pr_diff`, `#prdd`).

---

## 4. Major Open Questions & Meta-Concerns About `sase_delete_things`

1. **The project still lacks the "policy for saying no" that your own blog diagnoses.**
   In `sase_blog_zettel/sase_is_too_complex.md`, you wrote: *"My biggest failure in building SASE was never designing a policy for saying no to a feature."* Right now `sase_delete_things` is a flat list of 7 ad-hoc cleanup tasks—all rotting (`ROTTEN LOG` keeps accumulating)—while new subsystems (`groups/`, `reboot`, `roles`, `:` command-mode ideas in `sase-2ba`) keep landing faster than old ones leave. Consider adopting **two hard rules**:
   - **One-in, one-out (or delete-first) gate:** Before adding any new top-level CLI command, TUI tab/modal, directive, or Rust store (`groups/`), require either deleting an obsolete surface or writing an explicit `corpus-before-mechanism` justification.
   - **90-day sunset-by-default for new UX experiments:** Every new TUI modal/panel/directive gets a lightweight usage check after 60–90 days; zero human use = auto-candidate for deletion without ceremony.
2. **Blog alignment (`sase_blog`):** Your upcoming `sase.sh` blog post currently features **Agent Hijack** (`sase_blog_zettel/agent_hijack.md`) as a kept highlight and **Mentors** (`sase_blog_zettel/mentors.md`) as a "fully built, don't use" warning. Deleting Mentors and Hijack *before* publishing turns the "Delete Stuff" beat into a much stronger story (from "I deleted 20k lines once" to "I deleted 150k+ lines of complexity I stopped using")—just make sure the blog drafts are updated to match!
3. **Coupled decisions that must be made *together*:**
   - **`^delete-agent-hijack` ↔ `sase-252` (Seamless Reboots):** Decide whether `reboot` keeps a tiny extracted pause-custody helper or switches to snapshot+relaunch so all 54k LOC of hijack can go.
   - **`^obsolete-goals` ↔ `sase#^task-groups`:** Don't delete `goals/` on Tuesday and ship an identical Rust-owned `groups/` store on Wednesday without proving a concrete corpus first.
   - **`^delete-remote-machine` ↔ `sase_gateway` (Obsidian) ↔ `^replace-remote-machines` ↔ Agent Tabs (`%tab`):** Carve out fleet/federation cleanly while keeping Obsidian's HTTP bridge intact, and decide whether `%tab` survives without Machine Tabs.
   - **`^artifacts-sub-tabs` ↔ `^vcs-tab`:** Confirm whether Plans/Research browse fallback (Beads + Agents Archive + CLI/pager) covers 100% of your TUI needs, and whether Commits + Patches even need to live on the Artifacts tab long-term.
4. **`sase-core` breaking-change discipline:** Deleting `goal`, `fleet_contract`, `fleet_attention`, `machine_setup`, `migration`, `command_line`, and `agent_hijack` PyO3 bindings in `sase-core` requires coordinated `feat!:` / `BREAKING CHANGE:` commits (per `sase-core` `AGENTS.md`) and ratcheting `sase-core-revision.txt` in `sase`. Batching related Rust removals into 1–2 planned breaking minor bumps avoids churn on `release-plz`.
5. **Cross-machine verification before Tier 2/3 cuts:** Before cutting `tmux-agent`, `prompt_prediction`, Copy-as targets, or `Patches`/`Commits` Artifacts sub-tabs, run one read-only SQLite summary on `athena` (and check `hypnos` habits) so apollo's read-heavy bias doesn't hide an athena-only workflow.

---

## 5. Recommended Execution Order (4 Waves)

Instead of leaving 7 mismatched tasks rotting in `Ready`/`Next`, reorganize `sase_delete_things` into four dependency-clean waves:

1. **Wave 1 — Quick, Zero-Risk Wins (~40k+ LOC, immediate momentum):**
   - Retire all 7 already-on `sunset` feature flags + `artifacts_files_pane` beta flag (deletes `agents` & `files` Artifacts panes: **7.2k LOC** + fixes `view:tab.files` false hits).
   - Remove `%repeat` directive (`^repeat`).
   - Delete shipped dead built-in macros (`eval_ifs_loops`, `eval_parallel`, `file`, dead `default_config` macros) + prune stale personal chezmoi macros separately.
   - Delete **Mentors + `sase comments`** (**10.8k+ LOC**), **Revert/Restore** (**7.1k+ LOC**), **Temporary Migration Kit `sase migrate`** (**6.9k LOC**), **Hidden Agents `%hide`/`.`**, **`sase repro`**, and legacy CLI aliases (`changespec`, `artifact-file`, `task`, `vcs`).
2. **Wave 2 — Clean Ledger & TUI Surface Cuts (~60k+ LOC):**
   - Delete **Goals Ledger** (`^obsolete-goals`, **16.4k LOC**; supersede `decisions:goal-ledger` & `goals-host-binds`, defer `groups/`).
   - Finish **`^artifacts-sub-tabs`** (drop 10.2k-LOC dynamic provider-pane compiler after confirming Plans/Research fallback).
   - Resolve **`sase-1p8`**: cut the 10-view **TUI Statistics + Footprint Review UI** (**~38.5k+ LOC** stats TUI/core + Footprint review modals/CLI) while retaining the lean collector + CLI for agent audits.
   - Delete **`:` Command-Line Panel** (**4.7k LOC**), **User-Managed Agent Tribes** (**6.4k LOC**), **Bang mode**, **Saved Queries**, **TUI Memory CRUD forms**, and top unused modals/leader keys.
3. **Wave 3 — Major Surgical Architecture Cuts (~150k+ LOC):**
   - Delete **Remote Machine Integration** (`^delete-remote-machine`, **~100k+ LOC** across `sase`, `sase_core`, and `sase_gateway`'s fleet leg)—explicitly preserving `sase_gateway`'s Obsidian HTTP routes + `sase_sudo_runner`—and decide the fate of custom Agent Tabs (`%tab`).
   - Decide `sase-252` + **`^delete-agent-hijack`** together (**~45–54k LOC**), deleting interactive Hijack UX and either extracting a tiny `restart_pause` helper or moving `reboot` to snapshot+relaunch.
4. **Wave 4 — Cross-Machine Verified Polish & Policy:**
   - Check `athena`/`hypnos` usage for `tmux-agent`, `prompt_prediction` (**9.5k LOC**), `qwen`/`opencode` adapters, `%hold`/`%proc` directives, `skill:sase_escalate`, FCM push/unused mobile bridges, and (after Feb 11, 2027) the 78 Copy-as targets.
   - Add an explicit **feature-addition / 90-day sunset policy** (e.g., as a `decisions:` record) so SASE stops re-accumulating what this project deletes.
