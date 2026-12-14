# Forensic Audit: `is_relative_to` Duplication and Shared Utility Consolidation Across `sase`

**Snapshot:** `sase` commit `e563d84c4a` (2026-12-14) — 6,890 Python files, 1,601,608 lines, 39,270 top-level functions under `src/sase/`
**Context:** Verifying the duplicated-logic claim in `~/bob/sase_blog_zettel/ai_slop.md`, deciding how to consolidate `is_relative_to`, and auditing the rest of `src/sase/` for utility functions that should (and should not) be factored into shared libraries.
**Governing architectural decisions consulted:** `decisions:rust-core-required` (and `rust_core_backend_boundary`).

---

## Executive Summary

1. **Yes — `sase` really does have 13 helpers named `is_relative_to` / `_is_relative_to` in `src/` (plus a 14th in `tests/`), and the blog note's git-history claim checks out verbatim.**
   - `git grep -nE 'def _?is_relative_to\(' -- src` returns **exactly 13** definitions.
   - `git log -G'def _?is_relative_to\(' -- src` returns **exactly 18** commits between **2026-05-23** (`039b596689`) and **2026-10-11** (`0c215c1f4c`): **13 commits** that each introduced a new copy, and **5 refactor commits** that only moved an existing copy during file splits.
   - Worse, **13 is only the named tip of the iceberg**: a whole-repo AST scan finds **12 more** standalone boolean path-containment helpers in `src/` under other names (`_is_within`, `path_is_within`, `_path_is_within`, `_is_nested_under`, `_is_nested`, `_inside_root`, `_contains`, `_is_under`, `_is_relative_to_directory`, `_path_contains`, `_path_is_inside`, `_path_is_same_or_inside`) plus **1 more in `tests/`** (`tests/pager/_rendered_link_tree.py:_is_under`) — **25 helpers in `src/` (27 with `tests/`)**, alongside **42 inline standalone `.relative_to()` calls** that discard the return value just to test containment.

2. **Do _not_ consolidate `is_relative_to` into a shared library wrapper — delete it and call Python's stdlib `Path.is_relative_to()` directly.**
   - `pyproject.toml` sets `requires-python = ">=3.12"` (and `target-version = "py312"`). `PurePath.is_relative_to()` has been in Python's standard library since **Python 3.9**, and **81 call sites** in `sase` (38 in `src/`, 36 in `tests/`, 7 in `tools/`) already use it directly.
   - **10 of the 13 `src/` helpers** (plus the 1 in `tests/` and 6 of the 12 renamed aliases) are byte-for-byte reimplementations of `Path.is_relative_to()`. A 11th (`src/sase/core/disk_footprint_utils.py:344`) uses `os.path.commonpath` on already-normalized lexical `Path`s, making `path.is_relative_to(base)` semantically identical. Only **2 of the 13** (`checks_deep_macro_lsp.py`, `macro_sources.py`) and **6 of the 12 aliases** add path expansion/resolution before the check — and those are cleaner as `resolve_soft(path).is_relative_to(resolve_soft(root))` (or one small resolving `is_path_within` helper in `src/sase/core/paths.py`), not a wrapper around the non-resolving stdlib method.
   - **Migration gotcha caught:** `tests/test_macro_sources.py:111` monkeypatches `sources._is_relative_to` directly (`lambda path, root: True`), and `disk_footprint.py` / `repo_handler.py` re-export `is_relative_to` as `_is_relative_to`. Those seams must be updated in lockstep when deleting the helpers.

3. **Whole-codebase AST + semantic audit reveals far bigger, actively bug-drifting utility duplication across `src/sase/`.**
   The problem is not merely aesthetic — copy-pasted utilities have already diverged into real defects:
   - **Atomic file writes & `fsync_dir` (41 atomic writers in 34 files + 19 `fsync_dir` helpers):** `src/sase/core/atomic_json.py` already exists (36 importers), yet **33 other files** hand-rolled atomic writes. **10** use PID-only temp filenames (`.name.<pid>.tmp`) that race across threads in the same process, **18** omit `os.fsync()` on the file, and **37** omit parent-directory `fsync`.
   - **Defensive JSON reads & payload coercion (71 JSON readers + ~300 primitive coercers + 32 `agent_meta.json` readers):** `src/sase/core/artifact_file_helpers.py:read_json_object` and `src/sase/axe/agent_meta.py:read_live_agent_meta` already exist, yet dozens of modules reimplemented them. Among **79 integer-coercion helpers**, **27 fail to reject `bool`** (silently coercing `True -> 1` and `False -> 0` because `bool` subclasses `int`).
   - **PID liveness & process-group signaling (13 liveness helpers + 12 signal helpers):** `src/sase/ace/hooks/processes.py:is_process_running` checks zombie state but **omits `pid <= 0`** (`os.kill(0, 0)` signals the caller's process group and returns `True`); 7 other copies check `pid <= 0` but **ignore zombies**; `src/sase/file_hooks/runner.py:58` treats `PermissionError` as dead.
   - **Path display / home-shortening (21 helpers):** `src/sase/content_layout.py:display_path` explicitly warns *"without substring replacement"*, yet two TUI modals (`agent_workspace_tmux_modal.py:232`, `tmux_agent_modal.py:67`) hand-rolled `if home and path.startswith(home): return "~" + path[len(home):]`, which mangles `/home/bryan2/foo` into `~2/foo`.
   - **Human formatting (39 duration formatters, 22 relative-age formatters, 20 byte formatters, 8 Rich cell-truncators):** Byte formatters split across base-1024 `KiB` (18 copies) vs base-1000 `KB` (`_viewer_video_media.py:209`), even though `disk_footprint_utils.py:format_bytes` already exists.
   - **Verbatim multi-file clones caught by AST hashing:** `callable_accepts_keyword` (7 verbatim 14-line copies), `_is_lock_unavailable` (4 verbatim copies), plugin-discovery `_disabled_env_for_group` + `_entry_point_package` (4 verbatim copies across 4 packages), `_subtract_months` (3 verbatim copies), `float_env` / `_positive_float_env` (5 verbatim copies), and `_take_cells` (8 copies in TUI/presentation).

4. **Why it keeps happening — and how to stop it cheaply.**
   SASE's 14 lint gates (`Justfile`) enforce file size (`toobig src 1000 850 700`) and forbid cross-file `_private` imports (`symvision`), while burying shared helpers inside domain-named modules (`artifact_file_helpers.py`, `disk_footprint_utils.py`, `ace/hooks/processes.py`, `content_layout.py`). For an agent inside a 6,890-file repo, writing a 6-line `_helper()` locally has zero friction while discovering or promoting a shared helper has high friction. The fix is three small structural changes: (a) consolidate high-leverage Python utilities into small, dependency-light leaf modules under `src/sase/core/` (staying on the Python side of `decisions:rust-core-required`), (b) expose a short, scannable catalog of those shared helpers in agent memory, and (c) add a fast AST gate in `tools/` — following the exact precedent of `tools/check_test_wait_helpers` — that blocks retired idioms (starting with `def _?is_relative_to(` and bare `.relative_to()` boolean wrappers).

---

## Part 1: Forensic Verification of `is_relative_to`

### 1.1 Verification Against `ai_slop.md`

Every factual claim in `~/bob/sase_blog_zettel/ai_slop.md` (`[VERIFY on publish]`) holds at `e563d84c4a`:

| Claim in `ai_slop.md` | Verified Reality | Notes |
| --- | --- | --- |
| 13 copies in `src/` (`git grep -nE 'def _?is_relative_to\(' -- src`) | **Exact match: 13** | Plus **1 more** in `tests/_test_selection_manifest.py:91` (14 total in repo). |
| Arrived in 13 separate commits from May to October 2026 | **Exact match: 13 adds** | First: `039b596689` (2026-05-23). Last: `0c215c1f4c` (2026-10-11). |
| `git log -G'def _?is_relative_to\(' -- src`: 13 add + 5 move-only | **Exact match: 18 commits (13 add, 5 split-move)** | All 5 moves are `refactor(...): split ...` commits driven by module splitting. |
| Python's stdlib already has it | **Exact match** | `PurePath.is_relative_to()` shipped in Python 3.9; `sase` requires `>=3.12` and already calls `.is_relative_to()` directly at **81 sites** (38 `src/`, 36 `tests/`, 7 `tools/`). |

Complete commit timeline for `src/` (newest first):

| Date | Commit | Kind | File |
| --- | --- | --- | --- |
| 2026-10-11 | `0c215c1f4c` | ADD (13) | `src/sase/bead/cli_work_from_plan_project.py` |
| 2026-09-19 | `1f6adf43bb` | ADD (12) | `src/sase/tool/observe.py` |
| 2026-09-14 | `620d872547` | MOVE (5) | `disk_footprint.py` -> `src/sase/core/disk_footprint_utils.py` |
| 2026-09-13 | `8f7dad695b` | ADD (11) | `src/sase/core/disk_footprint.py` |
| 2026-09-05 | `bea92ce928` | ADD (10) | `src/sase/migration_kit/operations/util.py` |
| 2026-08-29 | `da1da7aea4` | MOVE (4) | `memory/read_log.py` -> `src/sase/memory/_read_log_paths.py` |
| 2026-08-18 | `2c6050e247` | MOVE (3) | `glossary_catalog.py` -> `_glossary_catalog_projects.py` |
| 2026-08-08 | `1d77fab2d9` | ADD (9) | `src/sase/xprompt/glossary_catalog.py` (now `macro/`) |
| 2026-08-08 | `7a9a56b85c` | ADD (8) | `src/sase/xprompt/write_targets.py` (now `macro/`) |
| 2026-08-06 | `2c11c4eb85` | ADD (7) | `src/sase/plan_show/load.py` |
| 2026-08-02 | `cb90eaf00a` | ADD (6) | `src/sase/xprompt/xprompt_sources.py` (now `macro/macro_sources.py`) |
| 2026-07-18 | `185469e09d` | ADD (5) | `src/sase/uv_tool/preflight.py` |
| 2026-07-16 | `e2338d78e1` | MOVE (2) | `main/repo_handler.py` -> `src/sase/main/repo_handler_common.py` |
| 2026-07-15 | `a6c5c69a64` | ADD (4) | `src/sase/sdd/plan_archive.py` |
| 2026-07-13 | `3a8eea0c28` | ADD (3) | `src/sase/main/repo_handler.py` |
| 2026-07-08 | `bc604614cf` | MOVE (1) | `doctor/checks_deep.py` -> `checks_deep_xprompt_lsp.py` |
| 2026-07-08 | `7fbfc56206` | ADD (2) | `src/sase/doctor/checks_deep.py` |
| 2026-05-23 | `039b596689` | ADD (1) | `src/sase/memory/read_log.py` |

Note the temporal clustering in August 2026: three `xprompt` (now `macro`) files added `_is_relative_to` within 6 days (`cb90eaf00a`, `7a9a56b85c`, `1d77fab2d9`), showing both pre-Python-3.9 LLM training priors and intra-package local pattern copying.

### 1.2 Per-File Semantic Audit & Disposition of All 14 `is_relative_to` Definitions

Crucially, the 13 `src/` definitions are **not** all identical: 10 are pure stdlib equivalents, while 3 carry distinct behavior or indirection seams.

| # | Location | Visibility | Implementation | Callers & Seams | Recommended Action |
| --- | --- | --- | --- | --- | --- |
| 1 | `src/sase/bead/cli_work_from_plan_project.py:373` | `_is_relative_to` | Pure `path.relative_to(root)` | Line 264: `_same_path(invocation_cwd, primary) or _is_relative_to(invocation_cwd, primary)` (both already `.expanduser().resolve()`d at lines 227, 233) | **Delete.** Replace line 264 with `invocation_cwd.is_relative_to(primary)` (drops redundant `_same_path` too). |
| 2 | `src/sase/macro/_glossary_catalog_projects.py:211` | `_is_relative_to` | Pure `path.relative_to(parent)` | Line 136 | **Delete.** Use `resolved_workspace.is_relative_to(candidate)`. |
| 3 | `src/sase/macro/write_targets.py:401` | `_is_relative_to` | Pure `path.relative_to(root)` | Lines 95, 97, 380 | **Delete.** Use `.is_relative_to(...)` directly. |
| 4 | `src/sase/main/repo_handler_common.py:667` | `is_relative_to` (public) | Pure `path.relative_to(root)` | `repo_handler_open.py:294`; re-exported as `_is_relative_to` in `repo_handler.py:22,57` (no test patches it) | **Delete** from `repo_handler_common.py` and `repo_handler.py`; use `cwd_path.is_relative_to(host_primary)` in `repo_handler_open.py:294`. |
| 5 | `src/sase/memory/_read_log_paths.py:287` | `_is_relative_to` | Pure `path.relative_to(root)` | Line 153 | **Delete.** Use `resolved.is_relative_to(allowed_root)`. |
| 6 | `src/sase/migration_kit/operations/util.py:73` | `is_relative_to` (`__all__`) | Pure `path.relative_to(root)` | Only line 68 (same file); zero external importers | **Delete** (and drop from `__all__`); use `resolved_target.is_relative_to(root_resolved)`. |
| 7 | `src/sase/plan_show/load.py:180` | `_is_relative_to` | Pure `path.relative_to(root)` | Lines 165, 167 | **Delete.** Use `path.is_relative_to(roots[0])` / `roots[1]`. |
| 8 | `src/sase/sdd/plan_archive.py:234` | `_is_relative_to` | Pure `path.relative_to(root)` | Lines 39, 90 | **Delete.** Use `source.is_relative_to(plans_root)`. |
| 9 | `src/sase/tool/observe.py:632` | `_is_relative_to` | Pure `path.relative_to(root)` | Lines 618, 625 | **Delete.** Use `resolved.is_relative_to(root_resolved)`. |
| 10 | `src/sase/uv_tool/preflight.py:134` | `_is_relative_to` | Pure `path.relative_to(root)` | Line 47 | **Delete.** Use `candidate.is_relative_to(store_root)`. |
| 11 | `src/sase/core/disk_footprint_utils.py:344` | `is_relative_to` (`__all__`) | `os.path.commonpath((fspath(path), fspath(base))) == fspath(base)` | `disk_footprint_inventory_strays.py:163` (both inputs already passed through `normalize_path_no_follow`); re-exported in `disk_footprint.py:33,55,165` & `disk_footprint_inventory.py:41,200` (no test patches it) | **Delete** + remove the `_is_relative_to` patch-seam plumbing in `disk_footprint.py` and `disk_footprint_inventory.py`; use `resolved.is_relative_to(excluded)` directly. Because both paths are already normalized absolute lexical paths, `Path.is_relative_to()` is 100% equivalent on POSIX and avoids `os.fspath` round-tripping. |
| 12 | `src/sase/doctor/checks_deep_macro_lsp.py:150` | `_is_relative_to` | `path.resolve().relative_to(parent.resolve())` catching `(OSError, ValueError)` | Lines 119, 124 (un-resolved `path`, `python_bin_dir`, `sibling_core / "target"`) | **Replace** with shared resolving helper `is_path_within(path, parent)` in `sase.core.paths` (or inline `resolve_soft` + `.is_relative_to()`). Preserves `OSError` safety. |
| 13 | `src/sase/macro/macro_sources.py:348` | `_is_relative_to` | `path.relative_to(root.expanduser().resolve(strict=False))` | Line 128 (`_is_relative_to(source, Path.home())`). **Gotcha:** `tests/test_macro_sources.py:111` calls `monkeypatch.setattr(sources, "_is_relative_to", lambda path, root: True)`! | **Delete** and use `source.is_relative_to(resolve_soft(Path.home()))`, **and** update `tests/test_macro_sources.py:111` to patch `Path.home` (or `HOME`) to `tmp_path / "home"` instead of patching a private helper. |
| 14 | `tests/_test_selection_manifest.py:91` | `_is_relative_to` | Pure `candidate.relative_to(root)` | Line 74 | **Delete.** Use `candidate.is_relative_to(root)`. |

### 1.3 Beyond the 13: Renamed Aliases, Inline Copies, and Redundant Equality Checks

Searching by AST structure rather than name alone reveals that path containment was reinvented **far more than 13 times**:

1. **12 renamed standalone boolean containment helpers in `src/` (+1 in `tests/`):**
   - **6 pure stdlib equivalents** (replace directly with `Path.is_relative_to()`):
     - `src/sase/core/artifact_capture_policy.py:437` — `_is_within(path, directory)`
     - `src/sase/doctor/_primary_sidecar_link_dirt.py:275` — `_is_nested_under(path, root)`
     - `src/sase/memory/inventory_references.py:95` — `_inside_root(root, path)` *(reversed arg order)*
     - `src/sase/workspace_provider/_ownership_types.py:90` — `path_is_within(path, root)`
     - `src/sase/workspace_provider/lookup.py:74` — `_contains(root: str, target: str)` *(reversed arg order)*
     - `src/sase/doctor/checks_config_artifact_refs.py:143` — `_is_nested(path, parent)` *(strict descendant: `path != parent and path.is_relative_to(parent)`)*
   - **6 resolving / expanding / `commonpath` variants** (consolidate onto `resolve_soft` + `.is_relative_to()`, or one shared `is_path_within` in `sase.core.paths`):
     - `src/sase/agent/auto_restart/probe.py:223` — `_is_under(filename: str, root: str)`
     - `src/sase/axe/image_attachments.py:509` — `_is_relative_to_directory(path: Path, directory: str)`
     - `src/sase/monitor/start_lane.py:218` — `_path_contains(root: str, path: str)` *(reversed arg order)*
     - `src/sase/llm_provider/commit_finalizer_baseline.py:478` — `_path_is_inside(child: str, parent: str)` *(also has a redundant `child_path == parent_path` branch)*
     - `src/sase/sdd/_commit_store.py:357` — `_path_is_within(path: Path, root: Path)`
     - `src/sase/ace/tui/widgets/prompt_panel/_agent_commits.py:273` — `_path_is_same_or_inside(child: str | None, parent: str | None)` *(uses `os.path.commonpath`)*
   - Plus `tests/pager/_rendered_link_tree.py:208` — `_is_under(path, root)`.

2. **42 inline standalone `.relative_to()` calls in `src/`** whose return value is discarded solely to catch `ValueError` (e.g., `src/sase/_plan_archive_approval.py:292`, `src/sase/amd/_config.py:129`, `src/sase/bead/background_store.py:188,196`, `src/sase/macro/_catalog_sources.py:180,191,198,259`, `src/sase/workflows/commit/commit_tracking.py:247`, `src/sase/bead/cli_location.py:379`, plus `tools/_sase_install_env.py:147`).

3. **9 redundant equality checks paired with direct `.is_relative_to()` calls** — `PurePath.is_relative_to(self)` is already `True`, so expressions like `cwd == clone_path or cwd.is_relative_to(clone_path)` (`src/sase/agents/cli_prompts.py:269`, `src/sase/agents_sync/_commit_publication_queue.py:311`, `src/sase/agents_sync/links.py:54`, `src/sase/completion/install_targets.py:223`, `src/sase/core/artifact_file_reclaim.py:432`, `src/sase/llm_provider/_codex_home.py:57`, `src/sase/sdd/hosted_links.py:429`, `src/sase/workspace_provider/reset_replay.py:284,318`) can drop the `==`/`!=` half. *(Care: the 4 strict-descendant checks at `_linked_repo_workspaces.py:216`, `managed_tmp_roots.py:137`, `_utils_checkout_clone.py:82`, and `reset_replay.py:301` are intentional and must keep `!=`/`==`.)*

### 1.4 Answer to "Consolidate Using a Shared Library Maybe?"

**No shared wrapper for plain containment.** A shared `sase.core.paths.is_relative_to(path, root)` would simply wrap a single Python 3.9+ stdlib method call, add an unnecessary import, and invite argument-order confusion (`(path, root)` vs `(root, path)` — notice 3 of the 12 aliases flipped the argument order!). Instead:

- **Plain containment (already `Path`, no resolution needed):** call `path.is_relative_to(root)` directly.
- **Resolving / `str | Path` containment (8 helpers across `src/`):** add two tiny primitives to `src/sase/core/paths.py` — `resolve_soft(path: str | Path) -> Path` (`expanduser().resolve(strict=False)` with `OSError` fallback) and `is_path_within(path: str | Path, root: str | Path, *, strict: bool = False) -> bool` (resolves both safely, returns `False` on `OSError`, calls `.is_relative_to()`, plus `!=` when `strict=True`). Call sites with pre-resolved `Path`s still use stdlib `.is_relative_to()`.

---

## Part 2: Codebase-Wide Audit of Other Duplicated Utility Functions

To find every other consolidation opportunity systematically — including functions duplicated under different names — we parsed all **6,890 `.py` files (39,270 top-level functions)** under `src/sase/` using Python 3.14's `ast` module (0 parse errors) and clustered by:
1. Normalized function names (`name.lstrip("_")`),
2. Exact alpha-renamed AST fingerprints (docstrings and type annotations stripped, local variable names canonicalized),
3. Loose AST fingerprints (string/numeric literals also normalized), and
4. Semantic utility families with behavioral-drift audits.

### 2.1 Overview of Top Duplicated Utility Families in `src/sase/`

| Priority | Utility Family | Functions / Files / Pkgs | Existing Canonical Home (Underused!) | Verified Bug / Behavioral Drift |
| --- | --- | --- | --- | --- |
| **P0** | Atomic file/JSON writes + `fsync_dir` | **41** writers (34 files) + **19** `fsync_dir` (19 files) | `src/sase/core/atomic_json.py` (36 importers) + `atomic_temp.py` + `memory/atomic_write.py` | **10** use PID-only `.tmp` names (intra-process thread race); **18** omit `os.fsync()`; **37** omit `fsync_dir`; some `fsync_dir` copies omit `O_DIRECTORY` or fail to catch `OSError` on `os.fsync(fd)`. |
| **P0** | PID liveness + process-group signaling | **13** liveness (8 pkgs) + **12** signal-pg (8 pkgs) | `src/sase/ace/hooks/processes.py:is_process_running` (33 importers) + `src/sase/core/process_identity.py` | `ace/hooks/processes.py` **omits `pid <= 0`** (`os.kill(0, 0)` returns `True`); **7** copies ignore zombies; `file_hooks/runner.py:58` treats `EPERM` as dead; `ace/tui/bgcmd.py:135` calls destructive `waitpid(WNOHANG)` and treats `EPERM` as dead. |
| **P0** | Defensive JSON reading + primitive coercion | **71** JSON readers (24 pkgs) + **298** coercers (34 pkgs) | `src/sase/core/artifact_file_helpers.py:read_json_object` (5 importers) & `coerce_str_list` | **27 of 79** int coercers omit a `bool` guard (`isinstance(True, int) == True`), silently turning `True -> 1` and `False -> 0`. |
| **P0** | Path containment (`is_relative_to` + aliases) | **25** helpers (`src/`, 17 pkgs) + 2 (`tests/`) + 42 inline | **Python 3.9+ stdlib `Path.is_relative_to()`** (already used at 81 sites) | Mixed argument order (`(path, root)` vs `(root, path)`), mixed symlink resolution, redundant `==` checks. |
| **P1** | `agent_meta.json` reading | **32** funcs (32 files, 14 pkgs) | `src/sase/axe/agent_meta.py:read_live_agent_meta` | Divergent exception tuples (some catch `UnicodeError`, some don't), `dict` vs `Mapping`, `str` vs `Path`. |
| **P1** | Path display / normalization / equality | **21** `display_path` + **27** `normalize_path` + **14** `same_path` | `src/sase/content_layout.py:display_path` (2 importers) & `src/sase/core/paths.py:shorten_path` (9 importers) | **2 TUI modals** (`agent_workspace_tmux_modal.py:232`, `tmux_agent_modal.py:67`) use `path.startswith(home)` prefix slicing — mangles `/home/bryan2/...` into `~2/...`. `same_path` splits between lexical `normpath` vs symlink-resolving `resolve(strict=False)`. |
| **P1** | Byte / duration / age formatting | **20** bytes + **39** durations + **22** relative ages | `src/sase/core/disk_footprint_utils.py:format_bytes` (1 subsystem); `src/sase/ace/hooks/timestamps.py:format_duration` | Byte formatters split across base-1024 `KiB` (18) vs base-1000 `KB` (`_viewer_video_media.py:209`). Duration/age formatting drifts in spacing (`1m 23s` vs `1m23s`), zero handling, and unit cutoffs. |
| **P1** | UTC timestamps & ISO parsing + `_subtract_months` | **40** UTC-now + **31** timestamp parsers + **3** `_subtract_months` | `src/sase/core/time.py` (`parse_local`, `format_local`, `local_now`) | Mix of `+00:00` vs `Z`, microsecond vs second precision, and naive-treated-as-UTC vs naive-treated-as-configured-tz (`core/time.py` contract!). |
| **P1** | `run_git` subprocess wrappers | **32** funcs (31 files, 14 pkgs) | `src/sase/git_lock_retry.py` + `src/sase/core/shell.py` | **21 of 32** bypass `run_with_git_lock_retry`; **12 of 32** omit `timeout`; inconsistent `GIT_PAGER`/`GIT_TERMINAL_PROMPT` env sanitation. |
| **P2** | Verbatim surgical clones (cross-package) | **7** `callable_accepts_keyword`, **4** `_is_lock_unavailable`, **4×2** plugin discovery, **5** `float_env`, **8** `_take_cells`, **3** `_deep_merge` | Scattered (none centralized) | Zero intentional divergence — literally verbatim 5–16 line copy-pastes across modules. |
| **P2** | Cache/digest/CLI micro-utilities | **18** `stat_token`/`mtime_ns`, **22** `sha256`/blake2b digests, **13** `dedupe`, **15** `print_json`, **10** deadline helpers, **13** span/range overlap | Partial (`memory/atomic_write.py:content_digest`) | `mtime_ns` error sentinels drift (`0` vs `-1` vs `None`); 5 TUI modules copy-pasted identical `blake2b(..., digest_size=16)` digests. |

---

### 2.2 Detailed Findings by Category

#### Category A (P0): Atomic File & JSON I/O + `fsync_dir`

`src/sase/core/atomic_json.py` already provides `write_text_atomic`, `write_json_value_atomic`, and `write_json_marker_atomic` (imported by 36 modules), alongside `src/sase/core/atomic_temp.py:reap_stale_atomic_temps`. Yet **33 other modules** across 15+ packages rolled their own atomic writers — including entire parallel atomic-IO modules (`src/sase/memory/atomic_write.py`, `src/sase/migration_kit/atomic.py`, `src/sase/history/_atomic_json.py`, `src/sase/agents_sync/io.py`, `src/sase/notification_gates/durability.py`, `src/sase/axe/state.py`), plus **19 separate copies** of `fsync_dir` / `_fsync_directory` / `_fsync_parent` across 10 packages.

**Why callers bypassed `core/atomic_json.py`:**
1. Its module docstring pigeonholes it as *"Shared atomic JSON marker writes for launch admission and monitor coordination."*
2. It lacks four options real callers need: `write_bytes_atomic`, `fsync_dir: bool = False`, `trailing_newline: bool = True` / `ensure_ascii: bool = False`, and `create_only: bool = False` (`os.link` race-safe create from `memory/atomic_write.py`).

**Concrete drift & latent bugs found:**
- **10 writers use PID-only temp names** (`f".{path.name}.{os.getpid()}.tmp"`), which collide if two threads in the same process write concurrently:
  - `src/sase/ace/tui/screenshot_export.py:106`
  - `src/sase/completion/deploy_chezmoi.py:159`
  - `src/sase/dev_update/prebuild_cache.py:336`
  - `src/sase/file_hooks/runner.py:36`
  - `src/sase/finalizers/artifacts.py:60`
  - `src/sase/finalizers/declaration_store.py:408`
  - `src/sase/finalizers/plan.py:466`
  - `src/sase/llm_provider/commit_finalizer_baseline.py:576`
  - `src/sase/workflows/commit/hook_utils.py:96,112`
- **18 of 41 skip `os.fsync()`** before `os.replace()` (leaving crash-window zero-byte truncation risks on ext4/APFS).
- **19 `fsync_dir` copies** disagree on `os.O_DIRECTORY` (`ace/hooks/output_capture.py:82` passes it; `ace/dismissed_agents_bundles.py:73` does not) and on whether `os.fsync(fd)` suppresses `OSError` (which fails on some virtual/network filesystems).

**Recommendation:** Promote `src/sase/core/atomic_json.py` + `atomic_temp.py` into a clean, zero-domain **`src/sase/core/fs.py`** (keeping backward-compatible re-exports in `atomic_json.py` until callers migrate) providing:
- `fsync_dir(directory: Path) -> None`
- `write_bytes_atomic(path: Path, data: bytes, *, fsync: bool = True, sync_dir: bool = False, create_only: bool = False) -> None`
- `write_text_atomic(path: Path, text: str, *, encoding: str = "utf-8", fsync: bool = True, sync_dir: bool = False, create_only: bool = False) -> None`
- `write_json_atomic(path: Path, value: object, *, indent: int | None = 2, sort_keys: bool = True, ensure_ascii: bool = False, allow_nan: bool = True, trailing_newline: bool = True, fsync: bool = True, sync_dir: bool = False) -> None`

Always generate unique sibling temp names via `tempfile.NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp", delete=False)` (or PID + `time.time_ns()` + monotonic counter) and unlink in `except`/`finally`.

---

#### Category B (P0): Process Liveness & Process-Group Signaling

Process liveness is scattered across **13 functions in 8 packages**, and process-group signaling across **12 functions in 8 packages**:

- **The canonical `is_process_running(pid)` lives in the wrong layer:** `src/sase/ace/hooks/processes.py:39` (imported by 33 modules, including `sase/agent/` and `sase/core/`!). Worse, it checks `/proc/<pid>/status` and `ps` for zombie state (`Z`) and handles `PermissionError`, **but omits `if pid <= 0: return False`**. Passing `0` or `-1` from corrupted metadata sends signal `0` to the caller's process group / all processes and falsely returns `True`.
- **7 other `_pid_is_alive` / `pid_is_alive` copies** (`axe/_state_inflight.py:68`, `core/occupancy_guard.py:54`, `main/_workspace_handler_maintenance_shared.py:13`, `running_field/_occupant.py:67`, `workspace_provider/_ownership_claims.py:73`, `workspace_provider/occupancy_conflicts.py:339`, `file_hooks/runner.py:58`) check `pid <= 0`, **but never check for zombie (`Z`) state**, so unreaped zombies hold locks/occupancy claims until timeout.
- **`src/sase/file_hooks/runner.py:58`** catches `(OSError, ValueError)` and returns `False`, misclassifying `PermissionError` (a live process owned by another UID) as dead.
- **`src/sase/ace/tui/bgcmd.py:135`** calls `os.waitpid(pid, os.WNOHANG)` (mutating child-process state during a query!) and also misclassifies `PermissionError` as dead.
- Meanwhile, **`src/sase/core/process_identity.py`** already owns boot-aware PID identity (`process_identity_token`, `process_identity_matches`, `pid_is_thread`), forcing callers like `src/sase/agent/launch_producer_settlement.py:277` to stitch `ace.hooks.processes` and `core.process_identity` together manually.
- Similarly, **12 `_kill_process_group` / `_signal_process_group` helpers** (`ace/tui/session_proc_reporter.py:143`, `axe/clan_summary_script.py:400`, `dev_update/stream_command.py:351`, `finalizers/bounded_subprocess.py:292`, `monitor/reconcile.py:392`, etc.) repeat the same `os.killpg` -> `ProcessLookupError` -> `OSError` fallback-to-`process.kill()` dance.

**Recommendation:** Add `pid_is_alive(pid: int | None, *, check_zombie: bool = True) -> bool`, `process_is_live(pid: int | None, recorded_identity: object = None) -> bool`, and `signal_process_group(pid_or_proc, sig, *, fallback_kill: bool = True) -> None` to **`src/sase/core/process_identity.py`** (or a sibling `src/sase/core/process.py`), fix the `pid <= 0` guard in `ace/hooks/processes.py:is_process_running` by delegating to it, and collapse the 12+11 duplicates.

---

#### Category C (P0): Defensive JSON Reading, Payload Coercion & `agent_meta.json`

By sheer volume, defensive JSON deserialization is the single largest source of copy-paste boilerplate in `src/sase/`:

| Helper Group | Count in `src/` | Packages | Notes |
| --- | --- | --- | --- |
| `read_json_object` / `read_json` / `read_json_dict` / `load_json*` | **71** (68 files) | 24 | `src/sase/core/artifact_file_helpers.py:read_json_object` already exists (only 5 external importers!). |
| `read_meta` / `read_agent_meta` / `load_agent_meta` | **32** (32 files) | 14 | `src/sase/axe/agent_meta.py:read_live_agent_meta` already exists! |
| `optional_str` / `optional_text` / `optional_string` / `str_or_none` / `nonempty_str` | **130** (129 files) | 34 | Largest exact AST clone clusters in the entire repo (25 files + 15 files + 10 files + 9 files + 8 files). |
| `optional_int` / `int_or_none` / `positive_int` / `nonnegative_int` / `parse_int` | **79** (76 files) | 27 | **27 of 79 accept `bool` as `int`!** |
| `string_list` / `str_list` / `string_tuple` / `str_tuple` | **44** (43 files) | 19 | `artifact_file_helpers.py:coerce_str_list` already exists. |
| `optional_float` / `finite_float` / `float_or_none` | **27** (27 files) | 12 | Some check `math.isfinite`, others accept `NaN`/`inf` or `bool`. |
| `optional_bool` / `coerce_bool` / `parse_bool` | **18** (18 files) | 9 | Inconsistent truthy string sets. |

**Concrete `bool`-as-`int` bug drift verified in 27 of 79 integer coercers:**
- Safe (`isinstance(value, bool)` check): 40 functions.
- Safe (`type(value) is int` / `is not int`): 9 functions.
- String-only parsers: 3 functions.
- **Unsafe (silently turns `True` into `1` and `False` into `0`):** **27 functions**, including:
  - `src/sase/ace/dismissed_bundle_index/_bundle_io.py:80` (`optional_int`)
  - `src/sase/ace/tui/repro/schema.py:40` (`_optional_int`)
  - `src/sase/agent/_agent_session_attach_launch.py:342` (`_int_or_none`)
  - `src/sase/artifact_ref_wire.py:99` (`optional_int`)
  - `src/sase/axe/_chop_lifecycle_keys.py:182` (`_int_or_none`)
  - `src/sase/axe/_chop_typed_admission_utils.py:23` (`int_or_none`)
  - `src/sase/axe/error_digest.py:362` (`_nonnegative_int`)
  - `src/sase/continuation_capture/_storage.py:509` (`optional_int`)
  - `src/sase/core/finalizer_wire.py:587` (`_optional_int`)
  - `src/sase/core/tool_run_views.py:23` (`_optional_int`)
  - `src/sase/dispatch/federation/_settings.py:100` (`_positive_int`)

**Recommendation:**
1. Create a tiny, zero-dependency leaf module **`src/sase/core/json_io.py`** (or `src/sase/core/payload.py`):
   - `read_json_object(path: Path) -> dict[str, Any]` (catches `(OSError, UnicodeError, json.JSONDecodeError)`, returns `{}` or `None` via `read_json_object_or_none`)
   - `read_json_array(path: Path) -> list[Any]`
   - Strict JSON-boundary coercers (all rejecting `bool` for numeric types): `optional_str(value, *, strip=True)`, `optional_int(value, *, parse_str=False)`, `nonnegative_int(value)`, `positive_int(value)`, `optional_float(value, *, finite=True)`, `optional_bool(value)`, `coerce_str_list(value, *, strip=False)`, `coerce_str_tuple(value, *, strip=False)`.
2. Move `read_agent_meta(artifacts_dir: str | os.PathLike[str]) -> dict[str, Any]` into a low-level module (`src/sase/core/agent_meta.py` or alongside `agent_meta_update.py`) so `agent/`, `ace/`, `axe/`, `core/`, `monitor/`, and `finalizers/` don't import from `sase.axe.agent_meta` (which pulls in `axe` and risks circular imports) and don't hand-roll 32 private copies.

---

#### Category D (P1): Path Utilities Beyond `is_relative_to`

Three additional path helpers are widely duplicated alongside `is_relative_to`:

1. **`display_path` / `_compact_path` / `shorten_path` (21 functions across 8 packages):**
   - `src/sase/content_layout.py:452` ALREADY implements `display_path(path, *, project_root=None, home_root=None)` with the docstring *"Render a project-relative or `~/` path without substring replacement"*, and `src/sase/core/paths.py:297` (`shorten_path`) delegates to it.
   - Yet 19 other files wrote their own `_display_path` / `_compact_path`. Two of them — `src/sase/ace/tui/modals/agent_workspace_tmux_modal.py:232` and `src/sase/ace/tui/modals/tmux_agent_modal.py:67` — wrote `if home and path.startswith(home): return "~" + path[len(home):]`, which **corrupts sibling home prefixes** (`/home/bryan2/foo` -> `~2/foo`).
   - **Fix:** Promote `display_path` into `src/sase/core/paths.py` (re-exporting from `content_layout.py`) with optional `workspace_root` / `max_len` (or pair with a shared ellipsizer in TUI), and eliminate the buggy `_compact_path` copies.

2. **`normalize_path` / `normalized_path` / `_canonical_path` / `resolve_soft` (27 functions across 14 packages):**
   - Split cleanly into two intentional semantics that should have **distinct, explicit names** in `src/sase/core/paths.py`:
     - `resolve_soft(path: str | Path) -> Path`: `expanduser().resolve(strict=False)` (follows symlinks; catches `(OSError, RuntimeError)` falling back to `abspath`).
     - `normalize_path_lexical(path: str | Path) -> Path`: `Path(os.path.abspath(os.path.normpath(os.fspath(Path(path).expanduser()))))` (already in `disk_footprint_utils.py:304` as `normalize_path_no_follow`, does not follow symlinks).

3. **`same_path` (14 functions across 9 packages):**
   - Currently splits silently between lexical (`os.path.normcase(os.path.normpath(...))` in `agent/hijack/`) and symlink-resolving (`expanduser().resolve(strict=False)` in `bead/`, `agent/wait_watch/`, `completion/`).
   - **Fix:** Expose `same_path(left: str | Path | None, right: str | Path | None, *, resolve: bool = True) -> bool` in `src/sase/core/paths.py`.

---

#### Category E (P1): Formatting (Bytes, Durations, Relative Ages, Cell Width)

| Family | Count in `src/` | Notable Exact Clones & Drift |
| --- | --- | --- |
| `format_bytes` / `human_size` / `humanize_file_size` | **20** (9 pkgs) | **5 exact 11-line AST clones** (`files_rendering.py`, `listing.py`, `prune.py`, `trash.py`, `agent_artifact_run_prune_review.py`) + **3 exact 7-line clones** (`reclaim.py`, `stats.py`, etc.) + `disk_footprint_utils.py:318`. Meanwhile `_viewer_video_media.py:209` uses **base-1000 `KB/MB`** while the rest use **base-1024 `KiB/MiB`**. |
| `format_duration` / `humanize_duration` / `format_shell_duration` / `compact_duration` | **39** (37 files, 19 pkgs) | Includes a **4-file 112-node exact clone** (`monitor/_proc_adapter_artifacts.py:74` et al.), a **3-file 117-node exact clone** (`ace/tui/llm_calls/_entry.py:228`, `slow.py:31`, etc.), and a **3-file 74-node exact clone** (`main/update_state.py:48` et al.). |
| `format_age` / `relative_age` | **22** (11 pkgs, avg 14.2L) | Different cutoffs (`<60s -> "just now"` vs `"<1m"` vs `"42s ago"`), different input types (epoch float vs ISO string vs `YYmmdd_HHMMSS`). |
| `_take_cells` / `_truncate_cells` | **8** (3 pkgs, avg 13.8L) | **4 exact 15-line, 98-node AST clones** iterating `rich.cells.cell_len(char)` inside `ace/tui/` + `llm_provider/model_label.py:48` + `task_type_gate_presentation.py:206`. |
| `_truncate` | **13** (8 pkgs) | Note bug-prone discrepancy: `ace/tui/tool_runs/blocks.py:49` docstrings says *"so it fits `max_cells` cells"* but calls `len(text)` (codepoints, not terminal cells!) instead of `cell_len`. |

**Recommendation:**
- Create **`src/sase/core/formatting.py`** (or `humanize.py`) containing:
  - `format_bytes(size_bytes: int, *, binary: bool = True) -> str` (promoted from `disk_footprint_utils.py`, replacing 19 copies).
  - `format_duration(seconds: float, *, style: Literal["compact", "spaced", "clock"] = "compact") -> str` and `format_duration_ms(ms: int) -> str` (explicit style parameter avoids forcing TUI video clock `MM:SS` and CLI `1h2m3s` / `1m 23s` into an unwanted single layout, while still eliminating ~30 redundant implementations).
  - `format_relative_age(seconds: float, *, suffix: str = " ago") -> str`.
- Put `take_cells(text: str, width: int, *, from_right: bool = False) -> str` and `truncate_cells(text: str, max_cells: int, *, ellipsis: str = "…") -> str` in **`src/sase/ace/tui/util/text.py`** (or `sase.core.term_text` since `llm_provider/model_label.py` and `task_type_gate_presentation.py` are non-TUI Rich callers!).

---

#### Category F (P1): UTC Timestamps, ISO Parsing & Date Arithmetic

`src/sase/core/time.py` is already the authoritative home for SASE's configured-timezone contract (`get_timezone`, `local_now`, `to_local`, `parse_local`, `format_local`, `generate_timestamp`). However, it does **not** export UTC helpers or month arithmetic, which caused widespread reinvention:

- **40 `utc_now` / `utc_now_iso` / `utc_timestamp` / `now_iso` helpers** across 21 packages (splitting inconsistently between `.isoformat()` with `+00:00` vs `.isoformat(timespec="seconds").replace("+00:00", "Z")`).
- **31 `parse_timestamp` / `parse_time` / `parse_iso*` helpers** across 17 packages — many of which duplicate `datetime.fromisoformat(value.replace("Z", "+00:00"))`, and several of which silently treat naive timestamps as UTC (`parsed.replace(tzinfo=UTC)` in `logs_pane_toasts.py:135` and `saved_agent_group_revival_rendering.py:381`) — directly contradicting `sase/core/time.py`'s documented rule that naive stored timestamps represent configured-tz wall time unless explicitly UTC!
- **3 verbatim 6-line `_subtract_months` clones** (`ace/query/profile_reference_support.py:164`, `ace/tui/widgets/artifacts/files_filtering.py:369`, `prompt/search/dates.py:127`).

**Recommendation:** Extend `src/sase/core/time.py` with `utc_now()`, `utc_now_iso(*, zulu: bool = False, timespec: str = "auto")`, `parse_utc(value)` (explicitly distinct from `parse_local`), and `subtract_months(moment, months)`.

---

#### Category G (P1): `run_git` Subprocess Wrappers

**32 functions named `run_git` / `_run_git`** exist across 31 files and 14 packages (average 17.7 lines):
- **21 of 32** bypass `src/sase/git_lock_retry.py:run_with_git_lock_retry` (note: read-only probes like `axe/image_attachments.py:386` intentionally skip lock retry and comment why, whereas several mutating/mixed helpers forgot it).
- **12 of 32** omit a `timeout`, creating hang risks under stuck git/credential/network operations.
- Only some sanitize `GIT_PAGER=cat` / `GIT_TERMINAL_PROMPT=0`.

**Recommendation:** Add one thin, flexible `run_git(repo: str | Path, args: Sequence[str], *, timeout: float | None = 30.0, retry_locks: bool = False, check: bool = False, env: Mapping[str, str] | None = None) -> subprocess.CompletedProcess[str]` in `src/sase/core/shell.py` (or `src/sase/git_lock_retry.py`). Keep domain-specific error-class wrappers thin (2–3 lines delegating to `run_git`) rather than re-specifying `subprocess.run`, `GIT_PAGER`, and lock retry 32 times.

---

#### Category H (P2): High-Precision Verbatim Clones (Fastest Surgical Wins)

Our AST clone detector caught several smaller, **zero-ambiguity verbatim clones** that take minutes to consolidate with virtually zero behavioral risk:

1. **`callable_accepts_keyword(fn, name) -> bool` — 7 verbatim 14-line copies across 3 packages:**
   - `src/sase/finalizers/commit_checkpoint_recovery.py:321`
   - `src/sase/finalizers/commit_dispatch_followup.py:241`
   - `src/sase/finalizers/commit_dispatch_support.py:284`
   - `src/sase/finalizers/commit_repair_conflict.py:457`
   - `src/sase/finalizers/commit_unpushed_resume.py:268`
   - `src/sase/main/update_handler_support.py:63`
   - `src/sase/ace/tui/modals/plugins_browser_operations.py:201`
   -> Consolidate into `src/sase/core/introspect.py` (or `src/sase/core/compat.py`).

2. **`_is_lock_unavailable(exc: OSError) -> bool` — 4 byte-for-byte identical copies across 4 packages:**
   - `src/sase/core/artifact_file_retention_pass.py:362`
   - `src/sase/gate_turn/lane_lock.py:64`
   - `src/sase/memory/locks.py:82`
   - `src/sase/notification_gates/durability.py:249`
   -> Consolidate into `src/sase/core/fs.py` (alongside `fsync_dir` and atomic writes).

3. **Plugin entry-point discovery boilerplate — 4 verbatim copies across 4 packages:**
   - `_disabled_env_for_group` + `_entry_point_package` (+ `_metadata_value`) are duplicated verbatim in:
     - `src/sase/plugins/inventory.py:152,184`
     - `src/sase/artifact_providers/_discovery.py:203,214,242`
     - `src/sase/dispatch/provider_inventory.py:340,361`
     - `src/sase/task_types/_discovery.py:171,182`
   -> Export `disabled_env_for_group`, `entry_point_package`, and `metadata_value` from `src/sase/plugins/inventory.py` (or `src/sase/plugins/_discovery_shared.py`).

4. **Positive/general float env-var parser (`float_env` / `_positive_float_env`) — 5 verbatim 9-line copies across 3 packages:**
   - `src/sase/ace/tui/util/_gc_telemetry_lifecycle.py:188`
   - `src/sase/ace/tui/util/_stall_watchdog_config.py:72`
   - `src/sase/ace/tui/util/heap.py:51`
   - `src/sase/github_cli.py:541`
   - `src/sase/sdd/_git_config.py:36`
   -> Consolidate into `src/sase/core/env.py` (or `sase.core.payload`).

5. **TUI/cache `blake2b(..., digest_size=16)` content digests — 5+ verbatim copies:**
   - `src/sase/ace/tui/util/frontmatter_syntax.py:24`
   - `src/sase/ace/tui/util/lazy_syntax.py:62`
   - `src/sase/ace/tui/util/macro_syntax.py:76`
   - `src/sase/ace/tui/widgets/file_panel/_scroll_anchor.py:53`
   - `src/sase/ace/tui/widgets/prompt_panel/_agent_tribe_prompts.py:182`
   -> Consolidate into `src/sase/ace/tui/util/text.py` (or `sase.core.hashing` alongside `sha256` helpers).

6. **File stat tokens (`_stat_token` / `_stat_signature` / `_mtime_ns`) — 18 functions across 9 packages:**
   - `(st.st_mtime_ns, st.st_size)` returning `None` on `OSError` -> add `file_stat_token(path)` to `src/sase/core/fs.py`.

7. **`_deep_merge` — 3+ verbatim copies** (`src/sase/_sidecar_ref_normalization.py:370`, `src/sase/config/file_hooks.py:389`, `src/sase/task_types/_project_config.py:278`, plus richer list-strategy merge in `src/sase/config/loading.py:112` and `src/sase/fakey/scenario.py:59`).

---

### 2.3 What _Not_ to Consolidate (Anti-Over-Abstraction Guardrails)

Consolidation should never turn `sase` into a kitchen-sink `utils.py` or replace clear 1-liners with opaque indirection. Leave these local or inline:

1. **Pure stdlib 1-liners:**
   - `is_relative_to` -> `path.is_relative_to(root)`
   - Plain order-preserving string deduplication (`_dedupe` in `agent_artifact_run_retention_candidates.py:339`) -> `list(dict.fromkeys(values))`
   - `_yes_no(value)` (7 identical 2-line copies: `"yes" if value else "no"`) -> inline or keep local; importing a helper for a 5-token ternary adds more noise than it saves.
   - Simple `_plural` (2-line `singular if count == 1 else f"{singular}s"`) -> keep local unless irregular-plural rules grow.
   - Simple `print_json` (many of the 15 copies build domain-specific envelopes, like `agents/cli_hijack.py:133`; only the 3-line `print(json.dumps(payload, indent=2, sort_keys=True))` stubs overlap, which are already 1 line).
2. **Module lazy-export shims (`__getattr__` / `__dir__`):** 40 / 33 files have these by Python packaging design (PEP 562) to preserve import-time budgets (`tui_import_closure`). They are intentionally per-package boilerplate, though a tiny `make_lazy_getattr(exports_map)` factory could optionally trim 8 identical 11-line copies in `ace/query_profile/`.
3. **Domain-named callbacks (`main`, `run`, `handle_list`, `handle_show`, `summary`, `print_pretty`):** Name collisions only — completely different domain logic.
4. **Intentionally divergent domain merges:** `src/sase/config/loading.py:_deep_merge` supports `list_strategy="concatenate"|"replace"` with debug logging; keep it separate from plain mapping overlay merges unless cleanly parameterized.

---

## Part 3: Architectural Placement & the Rust Core Boundary

Per **`decisions:rust-core-required`** and `rust_core_backend_boundary`, the litmus test for Rust (`sase-core` / `sase_core_rs`) vs Python (`src/sase/core/`) is:

> *"If a web app, CLI, editor integration, or another frontend would need the behavior to match the TUI, treat it as core backend logic [and put it in `sase-core`]."*
> *"Rejected alternatives: ... move the whole application into Rust (throws away Python's plugin dispatch, filesystem/process side effects, and TUI presentation, none of which belong in a deterministic core)."*

Applying that litmus test cleanly resolves placement:

| Utility Category | Belongs in Rust (`sase-core`) or Python (`src/sase/core/`)? | Rationale |
| --- | --- | --- |
| `is_relative_to`, `resolve_soft`, `same_path`, `display_path` | **Stdlib / Python (`sase.core.paths`)** | OS path manipulation & display presentation. |
| Atomic file writes, `fsync_dir`, `_is_lock_unavailable`, `file_stat_token` | **Python (`sase.core.fs`)** | Filesystem side effects; Python callers own the file descriptors and temp-file lifecycles. |
| `pid_is_alive`, `signal_process_group`, `run_git` | **Python (`sase.core.process_identity`, `sase.core.shell`)** | Process/signal/subprocess OS side effects. |
| `read_json_object`, `optional_str`/`optional_int`, `read_agent_meta` | **Python (`sase.core.json_io`, `sase.core.agent_meta`)** | Python boundary deserialization of `dict[str, Any]` payloads (and PyO3 wire dicts!). |
| `callable_accepts_keyword`, `float_env`, plugin entry-point discovery | **Python (`sase.core.introspect`, `sase.core.env`, `sase.plugins.inventory`)** | Python runtime reflection, env parsing, and `importlib.metadata` plugin dispatch. |
| `take_cells`, `truncate_cells`, blake2b TUI cache digests | **Python (`sase.ace.tui.util` / `sase.core.term_text`)** | Rich/Textual terminal presentation. |
| `format_bytes`, `format_duration`, `format_relative_age`, `subtract_months` | **Python (`sase.core.formatting`, `sase.core.time`) for now** | Presentation formatting; note `sase_core_rs` already owns domain-specific formatters/parsers where cross-frontend parity is mandated (e.g., `provider_usage_format_remaining_text`, `parse_proc_duration_seconds`, `finalizer_json_digest`). Keep general Python CLI/TUI formatters in `sase.core.formatting` unless another non-Python frontend needs exact byte-for-byte parity. |

### Circular-Import Constraint (Critical!)

Notice comments like `src/sase/core/agent_hold_liveness.py:532` and `src/sase/memory/atomic_write.py:34` documenting real circular-import hazards inside `src/sase/`. Every proposed shared utility module under `src/sase/core/` **must be a strict leaf module** importing **only Python stdlib** (and optionally `rich.cells` for `term_text`), with **zero imports from `sase.ace`, `sase.agent`, `sase.axe`, `sase.config`, `sase.bead`, or `sase.core.*` facades**. That guarantees any package in the repo can import them at module top level without cycle risk or import-footprint bloat (`tools/tui_import_closure`).

Proposed leaf-module layout under `src/sase/core/`:
- `src/sase/core/paths.py` *(existing — add `resolve_soft`, `normalize_path_lexical`, `same_path`, `is_path_within`, and promote `display_path`)*
- `src/sase/core/fs.py` *(new leaf — `fsync_dir`, `write_bytes_atomic`, `write_text_atomic`, `write_json_atomic`, `is_lock_unavailable`, `file_stat_token`; `atomic_json.py` re-exports from it)*
- `src/sase/core/json_io.py` *(new leaf — `read_json_object`, `read_json_array`, strict bool-safe primitive coercers)*
- `src/sase/core/process_identity.py` *(existing — add `pid_is_alive`, `process_is_live`, `signal_process_group`; `ace/hooks/processes.py` delegates to it)*
- `src/sase/core/time.py` *(existing — add `utc_now`, `utc_now_iso`, `parse_utc`, `subtract_months`)*
- `src/sase/core/formatting.py` *(new leaf — `format_bytes`, `format_duration`, `format_duration_ms`, `format_relative_age`)*
- `src/sase/core/shell.py` *(existing — add unified `run_git` wrapper over `git_lock_retry`)*
- `src/sase/core/introspect.py` & `src/sase/core/env.py` *(optional tiny leaves — `callable_accepts_keyword`, `float_env`/`positive_float_env`, or combine small stdlib helpers into one cleanly scoped `sase/core/runtime_utils.py`)*

---

## Part 4: Why Duplication Accumulates in `sase` — and Prevention Guardrails

The blog zettel (`ai_slop.md`) diagnoses the core paradox sharply: *"SASE picks quality over speed, and it does, one change at a time. Slop builds up between changes, where few of SASE's checks look."* Inspecting `Justfile`, `pyproject.toml`, and `sase/memory/` reveals the **exact four mechanisms** behind this drift:

1. **Discoverability collapse at 6,890 files (1.60M LOC):** Existing shared helpers are hidden inside domain-named modules (`artifact_file_helpers.py`, `disk_footprint_utils.py`, `ace/hooks/processes.py`, `content_layout.py`, `axe/agent_meta.py`), and `AGENTS.md` lists no shared-utility map. An agent starting a task in `src/sase/plan_show/` or `src/sase/tool/` has no reason to know `disk_footprint_utils.py` exports `format_bytes` or `artifact_file_helpers.py` exports `read_json_object`.
2. **The `toobig` + `symvision` one-way ratchet:** `toobig src 1000 850 700` splits large files into small modules (accounting for 5 of the 18 commits touching `is_relative_to`), while `symvision` forbids importing `_private` functions across files and rejects speculative public exports without immediate non-test consumers. Writing a private 6-line `_helper()` at the bottom of the new file always passes both gates cleanly; extracting and naming a shared public utility costs extra search, cycle-checking, and cross-file edits.
3. **LLM pre-3.9 muscle memory:** `PurePath.is_relative_to()` arrived in Python 3.9, yet `try: path.relative_to(root); return True except ValueError: return False` remains deeply ingrained in LLM priors — and once a few copies exist in `src/sase/`, in-context retrieval amplifies them into a local convention.
4. **No duplicate-utility or retired-idiom gate in `just lint`:** `ruff` (`UP`, `B`, `C4`, `E`, `W`, `F`, `TC004`) has no rule catching hand-rolled `Path.relative_to()` wrappers, hand-rolled `fsync_dir`, or cross-file function clones.

### Concrete Prevention Guardrails (Low Cost, High Leverage)

1. **Add `tools/check_shared_utilities` wired into `just lint` — modeling directly on `tools/check_test_wait_helpers`:**
   `sase` already proved this pattern works for retired test wait helpers (`_wait_until`). A ~150-line AST checker in `tools/` can run in <2 seconds inside `just lint` and reject newly introduced regressions with an actionable error naming the replacement (and a `# sase-shared-util: <reason>` pragma for legitimate edge cases):
   - Ban `def _?is_relative_to(` and any small function whose body is solely `try: ...relative_to(...) except ValueError: return False` -> *"Use stdlib `Path.is_relative_to()` (Python 3.9+) or `sase.core.paths.is_path_within()`."*
   - Ban new private `def _?fsync_dir(ectory)?(` outside `sase.core.fs` -> *"Import `fsync_dir` from `sase.core.fs`."*
   - Ban new private `def _?callable_accepts_keyword(` / `def _?is_lock_unavailable(` / `def _?pid_is_alive(` outside their canonical `sase.core.*` module -> *"Import from `sase.core.*`."*
   - Flag unsafe `isinstance(x, int)` without `bool` guard inside coercion helpers, or PID-only `.tmp` atomic-write patterns (`getpid()` without `time_ns`/`uuid`/`NamedTemporaryFile`).
   - Optionally include a lightweight **periodic clone-audit script** (run as a scheduled chop or manual `just` tool, not a noisy blocking gate) using the exact alpha-renamed AST hashing approach from this audit to surface new ≥4-file exact clones before they reach 13 copies.

2. **Add a 15-line "Shared Python Utilities" pointer to core/reference memory (via `/sase_memory_write`):**
   A tiny reference note (or short table in `gotchas` — ~10 lines pointing to `sase.core.{paths,fs,json_io,process_identity,time,formatting,shell}`) solves the discoverability gap at negligible token cost so agents reach for the canonical leaf module on the first try.

---

## Part 5: Recommended Consolidation Roadmap (Incremental, Low-Risk Waves)

Consolidate in small, independently verifiable PRs/beads rather than one mega-refactor:

1. **Wave 1 — `is_relative_to` cleanup + lint ratchet (lowest risk, directly resolves the blog example):**
   - Delete the 11 stdlib-equivalent `is_relative_to` helpers in `src/` (10 pure + `disk_footprint_utils.py`, cleaning up the `disk_footprint.py` and `repo_handler.py` re-exports) and the 1 in `tests/_test_selection_manifest.py`.
   - Add `resolve_soft` and `is_path_within` to `src/sase/core/paths.py`; migrate `checks_deep_macro_lsp.py`, `macro_sources.py` (fixing `tests/test_macro_sources.py:111`), and the 12 renamed path-containment aliases (+ `tests/pager/_rendered_link_tree.py:_is_under`), plus the 9 redundant `x == y or x.is_relative_to(y)` checks.
   - Ship `tools/check_shared_utilities` (starting with the `is_relative_to` rule) in `just lint`.
2. **Wave 2 — Bug-fixing P0 primitives (highest correctness payoff):**
   - Create `src/sase/core/fs.py` (`fsync_dir`, unified `write_{bytes,text,json}_atomic`, `is_lock_unavailable`, `file_stat_token`); fix the 10 PID-only temp-name writers and consolidate the 19 `fsync_dir` + 4 `_is_lock_unavailable` copies.
   - Consolidate `pid_is_alive` + `signal_process_group` in `src/sase/core/process_identity.py`; fix `ace/hooks/processes.py`'s missing `pid <= 0` guard and the zombie/`EPERM` discrepancies.
   - Create `src/sase/core/json_io.py`; migrate the **27 bool-unsafe int coercers** first, then sweep `read_json_object` (71 copies) and `optional_str` / `coerce_str_list`.
3. **Wave 3 — High-volume P1 utilities:**
   - Consolidate `read_agent_meta` (32 copies), `display_path` (fixing the 2 `startswith(home)` prefix bugs!) + `same_path` (14 copies), `format_bytes` (20 copies) / `format_duration` (39 copies) / `format_relative_age` (22 copies), `sase.core.time` UTC helpers + `subtract_months`, and `run_git` (32 copies).
4. **Wave 4 — Verbatim P2 surgical cleanups:**
   - Consolidate `callable_accepts_keyword` (7 copies), plugin-discovery helpers (4×2 copies), `float_env` (5 copies), `_take_cells` (8 copies), and TUI `blake2b` `content_digest` (5 copies).
   - Expand `tools/check_shared_utilities` after each wave so consolidated idioms stay retired.
