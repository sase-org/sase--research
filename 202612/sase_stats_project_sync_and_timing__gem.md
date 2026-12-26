# Making `sase stats project` Accurate, Fast, Transparent, and Timed

> **Bead:** `sase-255` (`sase.md#^fix-sase-stats-project`)
> **Date:** 2026-12-26
> **Researcher:** `gem` (independent analysis)
> **Governing Decisions:** `decisions:rust-core-required`, `decisions:machine-link-writes-off-primary`, `decisions:project-labels-never-keys`

---

## Executive Summary

Today, `sase stats project` routinely under-reports commits—not for one reason, but because of **three compounding bugs** verified directly against Bryan's 13 enabled projects (25 existing code repositories) on `athena`:

1. **Missing `refs/remotes/origin/HEAD` silently falls back to stale local `HEAD` (the hidden bug):** `src/sase/stats/project/request.py` passes `ref_candidates = ["refs/remotes/origin/HEAD", "HEAD"]`. On `athena`, **14 of 25 code repos (56%) have no `refs/remotes/origin/HEAD` symref**. Five of those repos (`body`, `cash`, `dev`, `love`, and `sase-nvim`—behind by 25 commits) already have up-to-date `origin/main` or `origin/master` refs locally, yet `sase stats project` ignores them and counts stale local `HEAD`. **Even `sase stats project -F` does not fix these repos**, because `git fetch origin` updates `refs/remotes/origin/<branch>`, not `origin/HEAD` or `HEAD`.
2. **Stale remote-tracking refs by default, with a brokenly slow `-F`:** Without `-F`, the command never checks `origin`, so active repos (`fleet`, `sase`) drift within minutes as agents push from ephemeral workspaces or other machines. Passing `-F` calls `build_project_stats_request()` twice (~1.9s wasted), fetches disabled projects, fetches all branches and tags **sequentially** (~15–35s across 25 repos), and rewrites `FETCH_HEAD`—which **busts the Rust history cache** (`cache.rs` checks `self.fetched_at == repo.fetched_at`) even when zero new commits arrived.
3. **A misleading freshness footer:** `fetched_at()` in `src/sase/stats/render/_text.py` takes `max()` across *all* repos—including `beads`/`plans` sidecars that `sidecar_auto_sync` fetches every minute—so the footer prints `refs fetched just now (-F to refresh)` even when code repos are 8+ hours stale.

### Core Design Conclusion (Critique of Prompting)

Bryan's hypothesis—*"prompt the user iff one or more repos need to be synced, with as few keypresses as possible"*—runs into a **Prompt Paradox** once measured empirically:

- Detecting *whether* any repo is behind requires contacting the remote (`git ls-remote --symref origin HEAD`). Running that probe in parallel across all 25 code repos on `athena` takes **1.30s**.
- Once the stale repos are known (typically 1–3 repos, e.g. `fleet` and `sase`), fetching **only their default-branch ref** in parallel (`git fetch --no-tags --no-write-fetch-head origin +refs/heads/<branch>:refs/remotes/origin/<branch>`) takes **~0.6–1.0s**—**faster than a human can read a prompt and press a single key (~2–4s)**—and **never touches any working tree or `HEAD`**.
- **Zero keypresses beats one keypress**, preserves identical accuracy for piped JSON/Markdown/agents (`sase stats project -j | jq ...`), and matches SASE's existing precedent in `sase stitch list` (fresh by default, `-N/--no-fetch` for offline local refs, `-F/--fetch` to force).

**Recommendation:** Make `sase stats project` **accurate by default with zero keypresses** via a parallel probe-then-targeted-fetch pipeline, fix default-branch ref resolution in `sase-core` and Python (which also fixes the TUI `Admin Center → Statistics → Projects` tab automatically), repair the `fetched_at` cache-busting and footer bugs, eliminate the worst request/query latency wastes, and display a clean **total + per-phase runtime line** at the end of output (plus additive `timing` and `sync` metadata in JSON). If Bryan still wants an opt-in interactive confirmation mode, we also provide a fully specified single-keypress (`tty.setcbreak`) alternative below.

---

## 1. Empirical Root-Cause Diagnosis (Measured on `athena`)

Before designing a solution, we inspected the current codebase (`src/sase/main/stats_handler_project.py`, `src/sase/stats/project/`, `sase-core/crates/sase_core/src/project_stats/`) and ran read-only diagnostics against the live 15 configured projects (13 enabled, 2 disabled; 25 existing code repos) on `athena` on 2026-12-26.

### 1.1 Why Commit Counts Are Wrong Today

| Failure Mode | Code Location | Live Evidence on `athena` (2026-12-26) | Fixed by `-F` today? |
| :--- | :--- | :--- | :--- |
| **1. Missing `origin/HEAD` → silent fallback to local `HEAD`** | `src/sase/stats/project/request.py:182` (`["refs/remotes/origin/HEAD", "HEAD"]`), resolved in `sase-core/.../git.rs:106-127` | **14 / 25 code repos (56%)** lack `refs/remotes/origin/HEAD`. Five of them had stale `HEAD` despite fresh `origin/main` or `origin/master`: **`body`** (1 vs 2 commits in 7d), **`cash`** (1 vs 2), **`dev`** (2 vs 3), **`love`** (1 vs 2), and **`sase-nvim`** (**25 commits behind** on `HEAD`). | **No.** `git fetch origin` updates `refs/remotes/origin/<branch>` but never creates `origin/HEAD` and never moves `HEAD`. |
| **2. Stale local `origin/<branch>` when not fetched** | `src/sase/main/stats_handler_project.py:100-104` (only fetches when `query.fetch` is true) | **`fleet`** (`0889bf5` vs remote `35e3b60`, last fetched 7.8h ago) and **`sase`** (`667e4b5` vs remote `6e73fa5`, already stale 15 min after last fetch as agents pushed from numbered workspaces). | Only if user remembers `-F` (at 25–45s cost). |
| **3. Lying freshness footer** | `src/sase/stats/render/_text.py:325-333` (`max()` across `project.repos`) | Prints `refs fetched just now (-F to refresh)` even when 9 code repos were last fetched **7.8h ago**, because `beads`/`plans` sidecars in `project.repos` auto-sync every minute. | No. |
| **4. Plan & agents sidecar lag (secondary)** | `sase-core/.../plans.rs:409` and `directory.rs:547` (both resolve `HEAD`) | 12/12 `plan_store` clones were in sync via `sidecar_auto_sync`; 1/13 `agents` sidecars (`bob-cli`) was behind remote (affects model attribution `?`, not commit totals). | No (`_fetch_code_repos` ignores sidecars). |

> **Critical insight:** Notice why Bryan experienced *"if the corresponding repos are not in sync with master, it looks like I've made less commits than I have."* On `body`, `cash`, `dev`, `love`, and `sase-nvim`, `git status` in the primary checkout literally reports `## main...origin/main [behind 1]` (or `[behind 25]`)—making it *look* as if pulling the primary checkout's working tree is necessary, when in reality `origin/main` already had the commits and `sase stats project` was simply reading the wrong ref (`HEAD`)!

### 1.2 Why `sase stats project` Takes So Long Today

Timing `sase stats project` (default 7d, 13 enabled projects) on `athena` shows **~11s without `-F`** and **~25–45s with `-F`**. Profiling breaks down every second:

| Stage / Bottleneck | Where | Measured Time on `athena` | Why It Happens |
| :--- | :--- | ---: | :--- |
| **Python CLI startup + Rich** | `sase` entrypoint | ~0.8–1.2s | Process boot + imports. |
| **`build_project_stats_request()`** | `src/sase/stats/project/request.py` | **1.84–2.26s** | Inside this single call: `collect_repo_inventory()` runs **twice** (0.63s × 2 = 1.27s) because `globalize_owned_agent_name("project-stats-prefix")` runs *after* `with repo_inventory_session():` exits (1.07s total just to compute `"<user>.<machine>."`). And with `-F`, `build_project_stats_request()` itself is called **twice** (+1.9s). |
| **`query_project_stats()` (warm cache)** | `sase-core/.../project_stats/query.rs` | **5.89–7.64s** | All ~90 repos (25 code + ~60 record sidecars + 13 agents + 12 plan stores) are resolved **sequentially**, each spawning 6–7 `git` subprocesses (`rev-parse`, `rev-list --max-parents=0` because `identity=""` is empty for every code repo!). Breakdown: `runs` SQLite scan **~2.04s**, `record_repos` **~2.30s**, `code_repos` warm **~1.06s**, `agents_sidecars` **~0.57s**. |
| **Cache bust on `FETCH_HEAD` mtime** | `sase-core/.../cache.rs:60` & `records_cache.rs:51` | **+0.4–3s** after any fetch | `HistoryCacheEntry::matches_repo` requires `self.fetched_at == repo.fetched_at`. Touching `FETCH_HEAD` during `-F` invalidates every repo's history cache—skipping even incremental `old..new` walks—and forces full `git log` re-walks even when `tip` did not change. |
| **Sequential full `git fetch` (`-F`)** | `src/sase/main/stats_handler_project.py:110-169` | **~15–35s** (with `-F`) | Loops serially over all projects (including disabled `if_runs` projects!) running `git fetch --quiet --prune origin` (all branches and tags) one repo at a time. |
| **Baseline comparison: parallel probe** | Benchmarked via `ThreadPoolExecutor(12)` | **1.30s** total | `git ls-remote --symref origin HEAD` across all **25 existing code repos** in parallel (~0.40s per repo). |

Also notable during live testing: **19 non-git `attachments`/`attachments-private` directories** fail `git rev-parse --show-toplevel` on every run and dump a 25-line wall of `Issues:` using raw directory keys (`gh_bbugyi200__actstat.attachments`), which violates `decisions:project-labels-never-keys` on display and obscures real issues. (Tracked as a clean adjacent finding below.)

```mermaid
---
title: "Why commits go missing today vs. the proposed sync pipeline"
accTitle: "Current versus proposed project stats sync pipeline"
accDescr: "Side-by-side comparison of today's stale-HEAD fallback and slow sequential fetch against the proposed parallel probe and targeted default-branch fetch."
config:
  layout: dagre
  flowchart:
    rankSpacing: 14
    nodeSpacing: 14
    wrappingWidth: 230
---
flowchart LR
  subgraph TODAY["Today (stale counts & slow -F)"]
    direction TB
    T1["`**Build request**<br/>Ran twice with -F`"]
    T2["`**Sequential fetch (-F)**<br/>All repos & branches`"]
    T3["`**Resolve ref**<br/>origin/HEAD else HEAD`"]
    T4["`**History cache**<br/>FETCH_HEAD busts cache`"]
    T5["`**Count commits**<br/>Misses stale-HEAD commits`"]
    T1 -->|"default skips"| T3
    T1 -.->|"with -F"| T2
    T2 -->|"writes FETCH_HEAD"| T3
    T3 -->|"14/25 lack origin/HEAD"| T4
    T4 -->|"full re-walk"| T5
  end
  subgraph PROP["Proposed (accurate by default)"]
    direction TB
    P1["`**Build request once**<br/>Enabled repos only`"]
    P2["`**Parallel ls-remote**<br/>25 repos in ~1.3s`"]
    P3["`**Targeted fetch**<br/>Stale default branch only`"]
    P4["`**Smart ref resolution**<br/>origin default before HEAD`"]
    P5["`**Tip-keyed cache & report**<br/>True counts + runtime`"]
    P1 ==>|"probe"| P2
    P2 -->|"behind only"| P3
    P2 -.->|"up to date"| P4
    P3 -->|"updated ref"| P4
    P4 -->|"incremental walk"| P5
  end
  TODAY ~~~ PROP
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class T1,T2,T3,T4,T5 risk
  class P1,P2,P3,P4 focus
  class P5 outcome
  class P2,P3,P4,P5 proposed
  style TODAY fill:none,stroke:#C0392B
  style PROP fill:none,stroke:#2E7D4F
```

*Figure 1 (rendered & checked with `mmdc 12.0.0`, 869×717 px, fit 75.1%): Today's pipeline falls back to stale local `HEAD` when `origin/HEAD` is missing and runs slow sequential fetches that bust the history cache; the proposed pipeline probes remotes in parallel, fetches only behind default branches without touching working trees, and keeps history caches warm.*

---

## 2. Critique of the Original Plan & Comparison of Approaches

### 2.1 Honest Critique: Why Prompting on Stale Repos Is the Wrong Default

Bryan asked: *"I was thinking that we should maybe prompt the user iff one or more repos need to be synced? Think hard about how to make this UX as pleasant as possible (with as few keypresses as possible). Also, critique this plan in general. Is this a good idea? Would you take a different approach?"*

Prompting makes strong intuitive sense if you assume two things: (a) syncing is slow or intrusive (like `git pull`), and (b) checking staleness is free. **Both assumptions break down when tested against the actual system:**

1. **The Prompt Paradox (paying the latency, then adding human wait time):**
   - You cannot know *whether* a repo is behind `origin` without contacting the remote (`git ls-remote`). That parallel probe across all 25 code repos takes **1.30s**.
   - Once you know that 2 repos (`fleet`, `sase`) are behind, fetching **only their default branch** in parallel takes **~0.6–1.0s**.
   - Stopping to ask `"2 repos behind origin (fleet, sase). Sync? [Y/n]"` costs **2–4s of human reading + reaction time**—making the command *slower*, not faster, while asking a question whose answer is "yes" 99% of the time (the user literally just asked for current stats!).
2. **Non-destructive operation needs no confirmation gate:**
   - Prompting is vital for destructive or worktree-mutating commands (`sase footprint clear`, `sase sudo`, `git pull`).
   - **We must NEVER `git pull` or touch `HEAD` in a primary checkout.** That violates human worktree ownership (`decisions:machine-link-writes-off-primary`) and fails on dirty trees, feature branches, or detached `HEAD`.
   - A targeted refspec fetch (`git fetch --no-tags --no-write-fetch-head origin +refs/heads/<branch>:refs/remotes/origin/<branch>`) is **100% non-destructive**: it updates only the remote-tracking ref and object database, never touches the working tree, staging index, `HEAD`, local branches, or even `FETCH_HEAD`.
3. **Scripting, pipes, and agent ergonomics break under prompts:**
   - `sase stats project -j | jq ...`, `-f markdown > report.md`, and SASE agents run without a TTY. Under a prompt-required model, non-TTY callers either silently get stale numbers (defeating the headline goal *"always shows the true and current number of commits"*) or fail.
4. **SASE already solved this exact UX problem in `sase stitch list`:**
   - Look at `src/sase/main/parser_stitch.py:259-295` and `src/sase/vcs_provider/plugins/_git_query_ops.py:144-170`: `sase stitch list` **fetches targeted remote refs automatically by default** (using `--no-tags --no-write-fetch-head`), offers **`-N/--no-fetch`** to stay offline/local, and keeps **`-F/--fetch`** to force a fresh fetch. No prompt, zero keypresses, consistent across TTY and pipes.

### 2.2 Comparing Four Candidate Approaches

| Dimension | Option A: **Auto Probe + Targeted Fetch (Recommended)** | Option B: **Probe + 1-Keypress Prompt iff Stale** | Option C: **Background AXE Sync Chop** | Option D: **Render Local First, Then Offer Refresh** |
| :--- | :--- | :--- | :--- | :--- |
| **Keypresses** | **0** | 1 (`Enter`/`y`/`Space` or `n`/`Esc`) | 0 | 1 (`r`) |
| **Always current to the second?** | **Yes** (probes every run unless `-N`) | Only if user confirms & on TTY | **No** (lags by chop interval; `sase` drifted in 15 min) | Only after re-render |
| **Typical total latency (13 projects, 2 stale)** | **~1.3s probe + ~0.7s fetch + measure** | ~1.3s probe + **2–4s human wait** + ~0.7s fetch + measure | ~0s network (but stale!) | Double measure + double scrollback output |
| **Works in pipes / `-j` / Markdown / agents?** | **Yes, identically** | Splits behavior (must auto-sync or stay stale on non-TTY) | Yes (but stale) | **No** (scrollback/pipe hostile) |
| **Offline behavior** | Degrades cleanly to local refs + footer warning (`-N` skips probe) | Degrades cleanly to local refs + footer warning | Local refs (no warning if chop stuck) | Local refs + warning |
| **TUI compatibility** | Shared ref-resolution + cache fixes benefit TUI immediately | Same | Helps TUI stay fresher passively | Great **for TUI**, bad for CLI |

**Verdict:** **Option A** strictly dominates Options B, C, and D for the CLI. Option C can be considered *later* as an optional complement for the TUI (or a manual `F` refresh hotkey in the TUI Projects tab), never as a replacement for CLI accuracy.

---

## 3. Proposed Requirement Adjustments (Called Out Explicitly)

Every adjustment below is called out transparently against the original bead brief:

| # | Original Brief | Proposed Adjustment | Justification |
| :-: | :--- | :--- | :--- |
| **1** | *"maybe prompt the user iff one or more repos need to be synced (with as few keypresses as possible)"* | **Sync stale remote-tracking refs automatically by default (0 keypresses)**; add **`-N/--no-fetch`** for instant offline/local reads and retain **`-F/--fetch`** to force fetching all repos. *(Full 1-keypress prompt UX is still provided in §5 as Option B if Bryan prefers explicit confirmation.)* | Prompt Paradox (§2.1): parallel `ls-remote` (1.3s) + targeted fetch of stale repos (~0.7s) is faster than reading a prompt, completely non-destructive, matches `sase stitch list`, and keeps `-j`/Markdown/agent output accurate. |
| **2** | Implicit assumption that syncing means updating repos with `master` | **Fix default-branch ref resolution first** (`refs/remotes/origin/HEAD` → unambiguous `origin/main` or `origin/master` → `HEAD`), and **never `git pull` primary working trees**. | 14/25 repos on `athena` lack `origin/HEAD`, causing silent fallback to stale local `HEAD` even *after* fetching. Fixing ref resolution resolves 5 of 7 currently stale repos without touching any working tree and fixes the TUI too. |
| **3** | *"Fix `sase stats project`..."* (commits only) | **Also repair the freshness footer (`fetched_at` over code repos only, showing oldest/sync result) and the `FETCH_HEAD` cache-bust bug in `sase-core`.** | Today's footer falsely claims `refs fetched just now` due to auto-syncing sidecars, and `cache.rs` invalidates history caches on `FETCH_HEAD` mtime changes even when tip OID is unchanged. |
| **4** | *"start timing `sase stats project` and showing its runtime at the end of its output"* | **Show total runtime + compact phase breakdown** (`probe · fetch · measure`) at the end of Rich output, append elapsed time to Markdown's `Generated by` footer, and add additive `timing` + `sync` blocks to the JSON envelope (leaving `envelope["data"]` untouched). | Telling Bryan `Completed in 4.2s (probe 1.3s · fetch 0.7s · measure 2.2s)` immediately reveals *why* a run was slow (network vs local query) while preserving TUI/CLI JSON data parity and all 35 existing render goldens. |
| **5** | *"This command takes a long time to run sometimes"* | **Pair the timer with concrete latency fixes** (single `build_project_stats_request()`, fix duplicate `collect_repo_inventory()`, parallel sync, tip-keyed cache, optional Rust per-repo parallelism). | Measuring a 30s command is useful; turning it into a 3–5s command *and* showing `Completed in 3.8s` is transformative. |

---

## 4. Recommended Solution: Architecture & Detailed UX Design

### 4.1 Architecture Across the `sase-core` / Python Boundary

Following `decisions:rust-core-required` and `AGENTS.md` §1.3:

- **In `sase-core` (deterministic domain logic shared by CLI, TUI, and future frontends):**
  1. **Smart default-branch ref resolution (`crates/sase_core/src/project_stats/git.rs`):**
     - Keep explicit `ref_candidates` authoritative when supplied (e.g., when CLI already resolved the exact remote default branch `refs/remotes/origin/<branch>` from `ls-remote --symref`).
     - Support fallback resolution when `refs/remotes/origin/HEAD` is absent: check whether `refs/remotes/origin/main` or `refs/remotes/origin/master` exists uniquely; if both exist, prefer `@{upstream}` if it is one of them, else choose the more recently committed tip; fall back to `HEAD` only when no `origin` default ref exists (local-only repos).
     - Apply the same remote-tracking preference safely to `plans.rs` and `directory.rs` (when `origin` exists) with `HEAD` fallback so local-only test repos keep passing unchanged.
  2. **Fix cache invalidation (`crates/sase_core/src/project_stats/cache.rs` & `records_cache.rs`):**
     - Remove `self.fetched_at == repo.fetched_at` from `HistoryCacheEntry::matches_repo` and `RecordCacheEntry::matches` / `cache_key`. Commit history and record counts depend strictly on `(identity, common_dir, tip, shallow)`—never on `FETCH_HEAD` mtime.
     - Keep `fetched_at` on `ResolvedRepo` / `ProjectStatsRefWire` purely as display metadata.
  3. **Parallelize per-repo Git work in Rust (`crates/sase_core/src/project_stats/query.rs`):**
     - Use zero-dependency `std::thread::scope` (bounded to `min(8, available_parallelism())`) inside `load_unique_sources` and `records`/`code` measurements, then sort results deterministically by key. No new crate dependency required (`Cargo.toml` stays lean; deterministic output & fingerprints preserved).
     - *(Note: per `AGENTS.md` §1.3, landing changes in `sase-core` requires ratcheting `sase-core-revision.txt` in `sase` before merging callers that depend on new behavior.)*

- **In `sase` Python (`src/sase/main/stats_handler_project.py`, `src/sase/stats/`):**
  1. **Single request build + eliminate duplicate inventory scan (`src/sase/stats/project/request.py` & `loader.py`):**
     - Keep `with repo_inventory_session():` open across `globalize_owned_agent_name()`, or compute the local owner prefix directly from `get_agent_owner_identity()` without scanning every repo's agents sidecars (saves **~1.0s** on every CLI and TUI call).
     - Build `_ProjectStatsRequest` **once** and pass it into both the CLI sync step and `load_project_stats()` (eliminates the ~1.9s double build).
     - Populate `repo.remote_url` (or `identity`) when known so `git.rs` doesn't need an extra `rev-list --max-parents=0` per repo just to synthesize an identity.
  2. **Parallel Probe-Then-Targeted-Fetch Engine (new module `src/sase/stats/project/sync.py`):**
     - **Scope filtering:** Only sync code repos belonging to projects with `selection == "always"` (enabled projects, explicitly selected `-p` projects, or all projects when `-D` is passed) whose directory exists on disk. Never probe uncloned disabled projects (`tailnet-old`, `bob-sase`).
     - **Deduplication:** Deduplicate by canonical git common-dir (so `roost` shared by `fleet`+`roost` and `sase-bob` shared by `sase`+`sase-bob` are probed/fetched once, preventing `.git/*.lock` races).
     - **Local-only repos:** Quick local check `git remote get-url origin`; if no `origin` remote exists, classify as `local_only` (not an error) and skip network.
     - **Phase 1 — Parallel Probe (`max_workers=8`, timeout `6s`):**
       Run `git ls-remote --symref origin HEAD` with scrubbed `GIT_*` env, `GIT_TERMINAL_PROMPT=0`, `GIT_OPTIONAL_LOCKS=0`, and non-interactive SSH (`BatchMode=yes` via `non_interactive_git_env()`).
       - Parse `ref: refs/heads/<branch>` and `<remote_oid>\tHEAD`.
       - Compare `<remote_oid>` to local `git rev-parse --verify refs/remotes/origin/<branch>^{commit}`.
       - **Fail-fast offline guard:** If the first 3 distinct network probes fail with a host-level connectivity error (`Could not resolve host`, `Network is unreachable`, `Connection refused`), cancel remaining queued probes immediately instead of waiting for every repo to time out.
     - **Phase 2 — Targeted Fetch of Stale Repos Only (`max_workers=8`, timeout `20s`):**
       For each repo where `local_oid != remote_oid` (or all repos under `-F/--fetch`):
       ```bash
       git fetch --no-tags --no-write-fetch-head --quiet origin \
         +refs/heads/<branch>:refs/remotes/origin/<branch>
       ```
       *(Fallback without `--no-write-fetch-head` if older Git rejects it, matching `src/sase/vcs_provider/plugins/_git_query_ops.py:163`.)*
       - **Self-healing `origin/HEAD`:** If `refs/remotes/origin/HEAD` is missing on a repo whose remote `HEAD` symref just resolved cleanly, set it locally via `git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/<branch>`. This is a safe, zero-worktree-impact local symref repair that permanently fixes those 14 repos for the TUI, `git`, and every other SASE tool.
       - **Update `ref_candidates`:** Prepend `refs/remotes/origin/<branch>` for each probed repo in the already-built request before invoking `query_project_stats()`.
     - **Optional extension (Plan & Agents Sidecars):** In the same parallel pool, optionally probe/fetch `plan_store` and `agents` sidecar remote-tracking refs (never touching their worktrees, honoring `decisions:machine-link-writes-off-primary`) so plan counts and model attribution stay equally fresh even if `sidecar_auto_sync` is paused.

### 4.2 Sync Mode Routing Table

| CLI Invocation | Probe (`ls-remote`) | Targeted `git fetch` | Offline / Error Handling | Footer Copy |
| :--- | :--- | :--- | :--- | :--- |
| `sase stats project` *(default)* | Parallel on all enabled code repos (~1.3s) | **Only repos behind `origin`** (~0.7s) | Fail open to local refs + amber `⚠` warning + `Issues:` | `✓ synced with origin (all 25 up to date)` or `✓ synced with origin (2 updated: fleet, sase)` |
| `sase stats project -F` / `--fetch` | Skip diff check (or resolve default branch) | **All enabled code repos** in parallel | Fail open per repo + amber `⚠` warning | `✓ fetched 25 code repos from origin` |
| `sase stats project -N` / `--no-fetch` | **Skipped** (0 network I/O) | **Skipped** | Fully offline | `local refs (oldest fetch 7 h ago · omit -N to sync)` |
| `sase stats project -p sase` | Only `sase`'s 8 code repos (~0.45s) | Only behind repos in `sase` | Same fail-open | `✓ synced with origin (1 updated: sase)` |
| TUI (`Admin Center → Statistics → Projects`) | Never blocks TUI load | None on auto-load (future: `F` hotkey) | Local refs (now using fixed `origin/<default>`) | `local refs (oldest fetch 7 h ago)` |

### 4.3 CLI Flags (`sase/memory/cli_rules.md` Compliant)

Options stay alphabetically sorted and every public long option carries a short alias (`-N` mirrors `sase stitch list` directly):

```text
  -D, --include-disabled    Also include disabled projects when no -p is given
  -F, --fetch               Force-fetch every in-scope code repo's default branch
  -f, --format {json,markdown,rich}
                            Output format (default: rich)
  -g, --group-by {language,model,patch,project,repo}
                            Breakdown table, like the TUI's g key
  -j, --json                Shorthand for --format json
  -N, --no-fetch            Skip remote sync; measure from local refs only
  -p, --project PROJECT     Project name, alias, key, or +tag; repeatable
  -r, --range RANGE         today, 24h, 7d, 30d, 90d, all, ... (default: 7d)
```

`-F/--fetch` and `-N/--no-fetch` live in an `argparse` mutually exclusive group (matching `src/sase/main/parser_stitch.py:259-295`). Update `PROJECT_REPORT_CLI_ONLY_OPTIONS` in `src/sase/stats/registry.py` to include `"-N"` and regenerate `docs/reference/cli/stats.md` via `just fix`.

### 4.4 Designing a Beautiful, Informative Visual Experience

#### A. Transient Live Progress on `stderr` (TTY-only, zero stdout pollution)

Replace the current static 1.5s-delayed `"Measuring project statistics…"` spinner with a crisp, transient Rich status line on `stderr` (0.25s delay so fast cached `-N` runs never flicker; automatically suppressed when stderr is non-TTY, `SASE_AGENT` is set, or `-j`/`-f markdown` is redirected):

```text
⠋ Checking 25 repos against origin…   18/25 · 0.9s
⠋ Syncing 2 repos (fleet, sase)…       1/2 · 1.6s
⠋ Measuring project statistics…              2.4s
```

When the report is ready, the transient line clears cleanly and the report prints to `stdout`.

#### B. Truthful Sync Status + Runtime Line at the End of Rich Output

Fix `fetched_at()` in `src/sase/stats/render/_text.py` to consider **`tier == "code"` repos only** and report the **oldest** (`min`) code-repo timestamp (not `max` over sidecars) whenever live sync did not run.

At the very bottom of `sase stats project` (Rich format), show sync transparency on the `Commits:` line and the new **runtime line** as the crisp final line of output:

```text
Model recorded for 764 of 764 agent commits (100%)
Commits: code repos' default branches, by commit time · ✓ synced with origin (2 updated: fleet, sase)
Plans: first committed to the plan store, credited to the proposing model · Runs: this machine (athena) only
Commits = default-branch commits in code repos, by committer time in range  ·  Per day = ...
More: -g repo · -g language · -g patch · -g model · -r all · -N · -j        Definitions: sase stats project -h
Completed in 4.2s  (probe 1.3s · fetch 0.7s · measure 2.2s)
```

Styling details (consistent with existing `STATS_ACCENT = "#FF87D7"`, `GREEN = "#5FD75F"`, `UNKNOWN_STYLE = "dim #D7AF5F"`, `DIM = "dim"`):
- `✓ synced with origin` in `GREEN`, details `(2 updated: fleet, sase)` in `DIM` (capped at 4 repo names + `+N more`; ASCII fallback: `synced with origin` / `! 24 synced, 1 offline`).
- Runtime line: `Completed in ` (`dim`), `4.2s` (`bold`), `  (probe 1.3s · fetch 0.7s · measure 2.2s)` (`dim`).
- Narrow terminals (`ctx.width < 80`): collapse to `Completed in 4.2s`.
- `-N/--no-fetch` run: `Completed in 2.3s  (local refs)`.
- Duration formatting: `< 1s` → `420ms`; `1s–59.9s` → `4.2s` / `12.4s` (always 1 decimal below 60s so slow runs are easy to compare, matching `src/sase/update_progress/styles.py`); `≥ 60s` → `1m 14s`.

#### C. Markdown (`-f markdown`) and JSON (`-j` / `-f json`) Parity

- **Markdown:** Append sync status to the `Commits:` line and elapsed runtime to the final `Generated by` footer line—no ANSI, pipe-safe:
  ```markdown
  Commits: code repos' default branches, by commit time · synced with origin (2 updated: fleet, sase)
  ...
  Generated by `sase stats project` · sase 0.41.0 · sase_core 0.31.0 · 4.2s (probe 1.3s · fetch 0.7s · measure 2.2s)
  ```
- **JSON (`src/sase/stats/envelope.py`):** Add two **additive** top-level fields on the CLI envelope while leaving `envelope["data"]` completely verbatim (preserving `test_cli_json_data_matches_projects_tui_worker_payload`):
  ```json
  "sync": {
    "mode": "auto",
    "checked": 25,
    "up_to_date": 23,
    "updated": ["fleet", "sase"],
    "failed": [],
    "local_only": []
  },
  "timing": {
    "total_seconds": 4.218,
    "request_seconds": 0.412,
    "probe_seconds": 1.296,
    "fetch_seconds": 0.684,
    "measure_seconds": 1.810,
    "render_seconds": 0.016
  }
  ```
- **Golden Test & TUI Isolation:** Pass `sync_summary: ProjectStatsSyncSummary | None = None` and `timing: ProjectStatsTiming | None = None` as optional parameters to the CLI footer renderer (default `None`), with an injectable monotonic `clock: Callable[[], float] = time.monotonic` in `handle_stats_project` (matching `src/sase/main/update_handler.py`). All 35 existing width-pinned golden tests and the TUI pane stay clean and deterministic, while new unit tests cover every sync state and timing format with a pinned clock.

---

## 5. Alternative B (If Bryan Still Prefers Interactive Prompting)

If Bryan wants explicit confirmation before any `git fetch` runs (for example, to retain visibility/control on metered networks or before syncing many repos), here is the cleanest possible **1-keypress** design—with zero wasted motion:

1. **Still fix Bug 1 (`ref_candidates`) first** so already-fetched repos (`body`, `cash`, `dev`, `love`, `sase-nvim`) never trigger false-positive prompts.
2. **Probe in parallel first (~1.3s).** If 0 repos are behind → **zero prompt**, render immediately.
3. **If ≥1 repo is behind on an interactive TTY** (`stdin.isatty() and stderr.isatty() and output_format == "rich" and not os.environ.get("SASE_AGENT")`):
   - Print a compact Rich notice to `stderr` (listing project label + repo name, honoring `decisions:project-labels-never-keys`):
     ```text
     ⚠ 2 repos behind origin: fleet, sase
       Sync default branches before measuring? [Y/n]  (Enter/y = sync · n/Esc = local refs)
     ```
   - Read **one single character** using `tty.setcbreak(stdin_fd)` + `termios` (already used in `src/sase/ace/tui/graphics/_viewer_video_input.py`) with `try/finally` restoration:
     - **`Enter`, `y`, `Y`, or `Space`** → **1 keypress (no Return needed)** → parallel targeted fetch of those 2 repos!
     - **`n`, `N`, or `Esc`** → **1 keypress** → skip fetch, render with local refs and `⚠ 2 repos behind origin (skipped)` in the footer.
     - **`Ctrl-C`** → abort cleanly (exit 130).
   - **Exclude prompt wait time from reported runtime!** Pause the monotonic timer during human input so stepping away for 5 minutes does not report `Completed in 5m 04s` (or show `Completed in 3.9s (waited 2.1s for prompt)`).
4. **Non-TTY / `-j` / `-f markdown` / `SASE_AGENT`:** Never hang waiting for stdin. Either auto-sync (recommended so scripted stats stay accurate) or require `-F`/`-N`.
5. **Why Option A is still better:** Even this perfected 1-keypress flow costs 1 extra keystroke + ~2–4s of human attention to approve a 0.7s non-destructive fetch that the user wants ~99% of the time. If desired, Option B could exist as an opt-in config knob (`stats.project.sync_mode: prompt`, default `auto`)—though shipping `auto` + `-N/--no-fetch` + `-F/--fetch` without extra config complexity is cleaner unless a clear need arises.

---

## 6. Edge Cases & Adjacent Findings Worth Accounting For

1. **Offline / flaky network:** Short probe timeout (`6s`), fetch timeout (`20s`), `GIT_TERMINAL_PROMPT=0`, `BatchMode=yes`, and fast-fail after 3 connectivity errors. Always degrades gracefully to local refs (exit 0) with an inline `⚠` footer caveat and per-repo details in `Issues:`.
2. **Local-only repos (no `origin` remote):** Detected locally via `git remote get-url origin` before probing; skipped silently and counted from `HEAD` with no warning.
3. **Local unpushed commits on default branch:** Because `sase stats project` defines commits as *"each code repo's default branch [matching] on every machine"*, counting `refs/remotes/origin/<default>` preserves cross-machine consistency across `athena`, `apollo`, and `mac`. (Local commits appear as soon as pushed.)
4. **Shallow clones:** Targeted single-branch fetch advances the shallow tip cleanly without unshallowing history; `git.rs` keeps reporting `shallow: true` (`≥` lower bound).
5. **Repos with both `origin/main` and `origin/master`:** Online `ls-remote --symref origin HEAD` resolves the true remote default unambiguously (even for custom names like `trunk` or `develop`). Offline, only an unambiguous single match (`main` XOR `master`) or `@{upstream}` is auto-picked.
6. **Adjacent hygiene issues noticed on `athena` (recommended separate follow-ups, not blockers):**
   - `attachments` / `attachments-private` non-git dirs emit 19 `git rev-parse --show-toplevel did not succeed` errors on every `sase stats project` run, drowning the `Issues:` line.
   - `legend.py:72` formats `Issues:` using `issue.project` (raw directory keys like `gh_bbugyi200__actstat`) instead of `view.display_snapshot.get(issue.project, issue.project)` (`decisions:project-labels-never-keys`).

---

## 7. Phased Implementation Roadmap

### Phase 1 — `sase-core` (Correctness + Cache Integrity + Speed)
1. **`crates/sase_core/src/project_stats/git.rs`:** Add safe fallback default-branch resolution when `refs/remotes/origin/HEAD` is missing (unambiguous `origin/main` / `origin/master` / `@{upstream}` before `HEAD`).
2. **`crates/sase_core/src/project_stats/cache.rs` & `records_cache.rs`:** Remove `fetched_at` from `matches_repo()` / `matches()` / `cache_key()` so fetching unchanged repos never busts history or record caches.
3. **`crates/sase_core/src/project_stats/plans.rs` & `directory.rs`:** Prefer remote-tracking default ref before `HEAD` when `origin` exists (preserving `HEAD` fallback for local-only repos).
4. **`crates/sase_core/src/project_stats/query.rs`:** Parallelize per-repo resolution/walks in `load_unique_sources` and `records`/`code` using `std::thread::scope` with deterministic result ordering.
5. Verify with `sase tool run check` in `sase-core` and ratchet `sase-core-revision.txt` in `sase` (`just ratchet-core-revision`).

### Phase 2 — `sase` Python (Sync Engine + CLI + Timing + Beauty)
1. **`src/sase/stats/project/request.py` & `loader.py`:** Fix duplicate `collect_repo_inventory()` inside `build_project_stats_request()` (~1.0s win); accept a prebuilt request in `load_project_stats()` so syncing never rebuilds it (~1.9s win); pass canonical `remote_url` identity when available.
2. **`src/sase/stats/project/sync.py` (new):** Implement parallel `ls-remote --symref` probe + targeted `--no-tags --no-write-fetch-head` fetch for behind repos only, self-healing missing `origin/HEAD`, deduplication by git common-dir, enabled-only scoping, and offline fail-fast.
3. **`src/sase/main/parser_stats.py` & `src/sase/stats/registry.py`:** Add `-N/--no-fetch` (mutually exclusive with `-F/--fetch`), update `-h` help copy and examples, and regenerate `docs/reference/cli/stats.md` via `just fix`.
4. **`src/sase/main/stats_handler_project.py`:** Wire injectable monotonic clock (`time.monotonic`), multi-phase transient Rich stderr progress (`Checking…` → `Syncing…` → `Measuring…`), sync summary, and phase timing (`request`, `probe`, `fetch`, `measure`, `render`, `total`).
5. **`src/sase/stats/render/_text.py`, `legend.py`, `markdown.py`, `src/sase/stats/envelope.py`:**
   - Fix `fetched_at()` to use `min()` across `tier == "code"` repos only.
   - Render truthful sync summary (`✓ synced with origin (...)` / `⚠ ...`) and final runtime line (`Completed in 4.2s  (probe 1.3s · fetch 0.7s · measure 2.2s)`).
   - Append runtime to Markdown footer and add additive `sync` + `timing` objects to JSON envelope without touching `data`.
6. **Tests:** Add unit tests in `tests/stats/test_cli.py`, `tests/stats/test_sync.py` (new), and `tests/stats/test_render_project.py` covering missing `origin/HEAD`, parallel probe/fetch, offline fail-fast, `-N`/`-F` flags, deterministic pinned-clock runtime rendering across Rich/Markdown/JSON, and golden stability.
