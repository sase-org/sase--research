---
title: Thirteen is_relative_to helpers and what to share
date: 2026-12-14
researcher: grk
query: Does sase really have 13 different helpers named is_relative_to? If so, can they be consolidated using a shared library? What other utility functions should be factored out?
---

# Thirteen `is_relative_to` helpers and what to share

> **Research query:** The AI-slop zettel (`~/bob/sase_blog_zettel/ai_slop.md`) claims SASE has 13 copies of one small helper, `is_relative_to`, which Python's standard library already has. Verify that claim, decide whether a shared library is the right consolidation, and look for other utilities that belong in shared code.

Governing decisions: `decisions:rust-core-required` (shared backend lives in sase-core when every frontend must match; Python stdlib and `sase.core` stay for host glue). The zettel's other slop example, the deleted agents-sync import leg, is already settled by `decisions:agents-sync-publish-only`.

## Bottom line

- **The zettel's count is exact.** `git grep -nE 'def _?is_relative_to\(' -- src` returns **13** definitions. They arrived in **13 add commits** from 2026-05-23 to 2026-10-11, and **5 later commits only moved** a copy. That matches the 2026-12-13 zettel note's verification commands.
- **They are copies of one idea, with three implementations.** Eleven of the thirteen are the pre-3.9 `try: path.relative_to(root) / except ValueError` wrapper, which is what `Path.is_relative_to` has been since Python 3.9 (2020). SASE has required Python `>=3.12` since project scaffolding (`pyproject.toml`). One copy resolves both sides first. One uses `os.path.commonpath`.
- **A new shared library is the wrong consolidation.** Call `Path.is_relative_to` at the eleven lexical sites. Add one `is_under` helper to the existing `sase.core.paths` module for symlink-aware containment. Keep that helper out of sase-core: other frontends already have their language's path APIs, and this fails the rust-core litmus test.
- **The same copy-paste pattern is larger than this name.** Cousins exist under other names (`_is_under`, `_is_within`, `_is_relative_to_directory`). `sase.core.atomic_json` already exists and is imported by 35 files, yet 24 modules still define their own atomic writers. Those are the next factor-outs that pay for themselves.

**Recommendation:** one small cleanup in the sase Python tree. Delete the lexical wrappers. Add `is_under` next to `is_safe_path_component`. Add a `tools/check_*` grep so a fourteenth copy cannot land. Leave sase-core and a new package alone.

## The zettel claim, checked

The 2026-12-13 note in `ai_slop.md` says to verify:

```sh
git grep -nE 'def _?is_relative_to\(' -- src
git log -G'def _?is_relative_to\(' -- src
```

Run on this workspace's sase checkout:

| Check | Result |
| --- | --- |
| `git grep` definitions in `src/` | **13** |
| Extra definition in `tests/` | 1 (`tests/_test_selection_manifest.py`) |
| `git log -G` on `src/` | **18** commits = 13 adds + 5 moves |
| `Path.is_relative_to` method calls already in `src/` | **38** |

The blog sentence "13 copies of one small helper" is true for the command it names. "13 different helpers" overstates distinctness: eleven bodies are the same four-line wrapper.

## The thirteen definitions

| # | File | Name | Body | Call-site posture |
| --- | --- | --- | --- | --- |
| 1 | `src/sase/memory/_read_log_paths.py` | `_is_relative_to` | `relative_to` + `ValueError` | Caller resolves both sides, then asks the helper |
| 2 | `src/sase/doctor/checks_deep_macro_lsp.py` | `_is_relative_to` | **resolves both**, then `relative_to` | Containment of the macro-LSP binary |
| 3 | `src/sase/main/repo_handler_common.py` | `is_relative_to` | `relative_to` + `ValueError` | Caller resolves cwd and host primary |
| 4 | `src/sase/sdd/plan_archive.py` | `_is_relative_to` | `relative_to` + `ValueError` | Caller resolves source and plans root |
| 5 | `src/sase/uv_tool/preflight.py` | `_is_relative_to` | `relative_to` + `ValueError` | Caller uses `os.path.abspath` (collapses `..`, no symlink follow) |
| 6 | `src/sase/macro/macro_sources.py` | `_is_relative_to` | expands/resolves **root only** | Caller already resolved the path |
| 7 | `src/sase/plan_show/load.py` | `_is_relative_to` | `relative_to` + `ValueError` | Classifies a plan as repo vs local vs file |
| 8 | `src/sase/macro/write_targets.py` | `_is_relative_to` | `relative_to` + `ValueError` | Caller resolves read/home/source |
| 9 | `src/sase/macro/_glossary_catalog_projects.py` | `_is_relative_to` | same, `return True` in the `try` | Caller resolved workspace and candidate |
| 10 | `src/sase/core/disk_footprint.py` → `disk_footprint_utils.py` | `is_relative_to` | **`os.path.commonpath`** | After `normalize_path_no_follow` (no symlink follow) |
| 11 | `src/sase/migration_kit/operations/util.py` | `is_relative_to` | `relative_to` + `ValueError` | Symlink-escape scan; caller resolved both |
| 12 | `src/sase/tool/observe.py` | `_is_relative_to` | `relative_to` + `ValueError` | Caller resolved both; used as a sandbox |
| 13 | `src/sase/bead/cli_work_from_plan_project.py` | `_is_relative_to` | `relative_to` + `ValueError` | Fallback cwd-in-primary check |

Public vs private is noise: `repo_handler.py` re-exports `is_relative_to` as `_is_relative_to` for old imports. `disk_footprint.py` does the same.

### Add commits (13)

| Date | Commit | What landed |
| --- | --- | --- |
| 2026-05-23 | `039b596689` | `feat: add memory read log foundation` |
| 2026-07-08 | `7fbfc56206` | `feat(doctor): add xprompt and terminal deep checks` |
| 2026-07-13 | `3a8eea0c28` | `feat(cli): add audited repository open command` |
| 2026-07-15 | `a6c5c69a64` | `feat(cli): launch epic work from plan files` |
| 2026-07-18 | `185469e09d` | `fix(plugins): preflight stale local install sources` |
| 2026-08-02 | `cb90eaf00a` | `feat(xprompt): capture definition provenance at launch` |
| 2026-08-06 | `2c11c4eb85` | `feat(cli): add sase plan show detail command` |
| 2026-08-08 | `7a9a56b85c` | `feat: route xprompt edits through write targets` |
| 2026-08-08 | `1d77fab2d9` | `feat(xprompt): expose editor glossary catalogs` |
| 2026-09-05 | `bea92ce928` | `feat(migration-kit): add driver operation catalog` |
| 2026-09-13 | `8f7dad695b` | `feat(disk): add pressure footprint reporting` |
| 2026-09-19 | `1f6adf43bb` | `feat(tool): capture ToolRun fingerprints` |
| 2026-10-11 | `0c215c1f4c` | `feat(bead): route plan-file work by frontmatter project` |

### Move commits (5)

| Date | Commit | Move |
| --- | --- | --- |
| 2026-07-08 | `bc604614cf` | doctor split → `checks_deep_xprompt_lsp.py` (later `checks_deep_macro_lsp.py`) |
| 2026-07-16 | `e2338d78e1` | repo handler split → `repo_handler_common.py` |
| 2026-08-18 | `2c6050e247` | glossary catalog split |
| 2026-08-29 | `da1da7aea4` | memory read-log split → `_read_log_paths.py` |
| 2026-09-14 | `620d872547` | disk footprint split → `disk_footprint_utils.py` |

The later xprompt→macro path rename (`117f5779d3`, 2026-10-03) moved copies again without changing the function body, so `-G` does not list it. The 2026-08-10 test helper (`9fddbbe770`) is a fourteenth copy outside `src/`.

Each add is a feature commit that needed "is this path under that root?" and wrote four lines locally. Module splits then carried the helper along. Nothing in `just check` forbids a new `def _is_relative_to`.

## What the standard library actually does

`pathlib.PurePath.is_relative_to` has existed since Python 3.9. On the interpreters this repo cares about (CPython 3.12.11 and the project's 3.14.7 venv), it is the boolean form of `relative_to`:

```text
Path("/foo/bar").is_relative_to("/foo")           True
Path("/tmp/../etc/passwd").is_relative_to("/tmp") True   # result would be ../etc/passwd
Path("/tmp/../etc/passwd").resolve().is_relative_to(Path("/tmp").resolve())
                                                  False  # /etc/passwd vs /tmp
```

The eleven `try`/`except ValueError` wrappers are this lexical check. They return true when `other` is a prefix of `self.parts`, including when `self` still contains `..`. Containment requires resolving both sides first.

Sites that need containment already resolve first (`memory/_read_log_paths.py`, `tool/observe.py`, `migration_kit/operations/util.py`, `doctor/checks_deep_macro_lsp.py`). The helper at those sites is a bool conversion around a check the caller has already made safe.

`disk_footprint_utils.is_relative_to` uses `os.path.commonpath`. Callers pass paths through `normalize_path_no_follow` (`os.path.abspath` + `normpath`, no symlink follow), so the extra `commonpath` is a second lexical prefix test after `..` has been collapsed. `Path.is_relative_to` on those already-normalized paths is enough.

sase-core's own convention, in its `AGENTS.md`, is: canonicalize both sides of a path comparison, or neither side. A helper that resolves only one argument (the `macro_sources.py` body) is the case that convention forbids.

## Cousins the zettel grep misses

These do the same job under other names:

| File | Name | Notes |
| --- | --- | --- |
| `src/sase/axe/image_attachments.py` | `_is_relative_to_directory` | expands/resolves the directory string, then `relative_to` |
| `src/sase/agent/auto_restart/probe.py` | `_is_under` | resolve both, then `relative_to` (the containment form) |
| `src/sase/core/artifact_capture_policy.py` | `_is_within` | lexical `relative_to` wrapper |
| `src/sase/monitor/settlement_fresh_owner.py` | `_is_within` | `==` or `startswith(parent + sep)` on normalized strings |
| `src/sase/main/init_memory/git_state.py` | `_is_under` | POSIX-string prefix on relative git paths |
| `src/sase/content_layout.py` | `_relative_to` | returns `Path \| None` instead of `bool` |

Newer code already calls `Path.is_relative_to` directly: 38 hits under `src/` in agents-sync, workspace_provider, completion, artifact reclaim, commit plan paths, and tests. The wrappers and the stdlib method have coexisted since about September 2026. Agents kept pasting the wrapper.

## Consolidation: call the stdlib, then one `is_under`

![What should a SASE author call for a path check?](is_relative_to_helpers_consolidation__grk_containment.png)

**Caption.** Resolved containment belongs in one `is_under` helper that canonicalizes both sides. A boolean under-root test is `Path.is_relative_to`. A single path component that must not escape is `is_safe_path_component`, already in `sase.core.paths`. Anything else is inlined.

Rendered size: 683.7 × 760 px; fit scale: 95.5%. Mermaid CLI 12.0.0, PDF-mirroring config.

```mermaid
---
title: "What should a SASE author call for a path check?"
config:
  flowchart:
    rankSpacing: 10
    nodeSpacing: 8
    wrappingWidth: 180
---
flowchart TD
  Q1{{"`**Resolved containment?**`"}}
  Q2{{"`**Under-root bool?**`"}}
  Q3{{"`**Safe component?**`"}}
  UNDER["`**is_under**<br/>Resolve both sides`"]
  STDLIB["`**Path.is_relative_to**<br/>Lexical stdlib`"]
  SAFE["`**is_safe_path_component**<br/>sase.core.paths`"]
  INLINE["`**Inline it**<br/>No new helper`"]
  Q1 -->|Yes| UNDER
  Q1 -->|No| Q2
  Q2 -->|Yes| STDLIB
  Q2 -->|No| Q3
  Q3 -->|Yes| SAFE
  Q3 -->|No| INLINE
```

### Proposed `is_under`

Add to `src/sase/core/paths.py`, next to `is_safe_path_component`:

```python
def is_under(path: Path, root: Path) -> bool:
    """Return whether *path* is *root* or a descendant, after resolving both.

    Both sides use ``expanduser().resolve(strict=False)``. ``OSError`` is
    ``False``. This is the containment check; ``Path.is_relative_to`` is the
    lexical one.
    """
    try:
        resolved_path = path.expanduser().resolve(strict=False)
        resolved_root = root.expanduser().resolve(strict=False)
    except OSError:
        return False
    return resolved_path.is_relative_to(resolved_root)
```

Use it at the security-sensitive call sites (memory read-log escape, tool-run symlink escape, migration-kit symlink escape, doctor binary origin, auto-restart probe). Leave `disk_footprint` on `normalize_path_no_follow` plus `Path.is_relative_to`, because that inventory must not follow symlinks.

## Where the helper should live

![Where should a shared path helper live?](is_relative_to_helpers_consolidation__grk_ownership.png)

**Caption.** `is_relative_to` is already in the Python stdlib, so the wrappers go away. A resolved-containment helper that only Python host code needs extends `sase.core.paths`. sase-core is for behavior a web app, CLI, editor, and TUI must share. A new package is extra machinery for four lines.

Rendered size: 737.6 × 960 px; fit scale: 88.5%.

`sase.core.paths` already owns SASE home layout, YYYYMM sharding, and `is_safe_path_component` / `require_safe_path_component`. Those last two prevent traversal by rejecting `..` in a single component. `is_under` is the matching check for a full path. Putting it there reuses a module agents already import.

`decisions:rust-core-required` puts shared *backend* in sase-core when a web app, CLI, editor, or another frontend would need the behavior to match the TUI. Path containment for Python filesystem glue does not. sase-core's own files compare canonicalized `Path` / `starts_with` in Rust (`sase_gateway` artifact-root checks, `launch_scratch_liveness`). Binding a Python `is_under` through PyO3 would add a pin bump for a one-liner.

## Alternatives considered

| Option | What it does | Cost |
| --- | --- | --- |
| **A. Inline `Path.is_relative_to` + `sase.core.paths.is_under` + a check script** (recommended) | Deletes 11 wrappers; one named containment helper; `tools/check_*` fails on `def _?is_relative_to(` | One small Python PR. Agents can still paste `_is_under` until the check also lists cousin names. |
| **B. One shared `is_relative_to` in `sase.core.paths` wrapping the stdlib** | Every caller imports the wrapper | A wrapper around a stdlib method is the slop being removed. Flags for "resolve or not" hide which check the caller got. |
| **C. New installable library** (`sase-pathutils` or similar) | A package just for path helpers | Release, pin, and import overhead for four lines. Agents will not discover it. |
| **D. Port to sase-core** | Rust function + PyO3 binding + pin ratchet | Two-repo change. Violates the frontend-match litmus test. sase-core `AGENTS.md` already tells authors to canonicalize both sides in Rust. |
| **E. Leave the copies** | Blog example stays true forever | Fine as a published illustration; a check script still stops copy fourteen. |

## Other utilities that should move into existing shared modules

A body-normalized scan of short `src/sase/**/*.py` helpers, plus name counts, shows the same paste pattern. Ranked by "already have a home" and "wrong copy can corrupt state":

| Pattern | Copies (order of magnitude) | Existing home | Why it matters | Action |
| --- | --- | --- | --- | --- |
| `def _?is_relative_to` | 13 in `src/`, plus cousins | **stdlib** `Path.is_relative_to`; `sase.core.paths` for `is_under` | Sandbox vs lexical mix-up | This cleanup |
| Atomic write (`os.replace` + `fsync`) | **24** local `def atomic_write*` / `_atomic_write*` | **`sase.core.atomic_json`**: `write_text_atomic`, `write_json_value_atomic`, `write_json_marker_atomic` (already imported by **35** files) | A copy that skips `fsync` or `replace` can tear JSON markers | Adopt the existing module; delete local writers that match it |
| `_same_path` | 11+ | None yet | Bodies **diverge**: `normpath` vs `resolve(strict=False)` vs `resolve()` vs `None` on error vs `os.path.normcase` | Write a spec first (`same_path` vs `same_file`). Then one helper in `sase.core.paths` |
| UTC ISO-Z now | **27** `.isoformat().replace("+00:00", "Z")`; 9 identical one-liners | `sase.core.time` is configured-local; it has no `utc_now_iso` | Mixed naive/aware clocks are a real class of bugs; this repo already documents that in `sase.core.time` | Add `utc_now_iso()` next to `local_now()` |
| `expanduser().resolve(strict=False)` | 8 named helpers including `disk_footprint_utils.resolve_soft` | `resolve_soft` already exported | Low | Call `resolve_soft` or inline |
| `_fsync_dir` / `_fsync_parent` | 8 | `sase.core.atomic_json` / `migration_kit/atomic.py` | Durability | Fold into the atomic-write module |
| `hashlib.sha256(text.encode("utf-8")).hexdigest()` | 8 named wrappers; 62 encode call sites | `sase.core.artifact_file_helpers.hash_text` | Low | Optional import |
| `_display_path` | 13 defs | `sase.content_layout.display_path` (and `sase.core.paths.shorten_path` delegates to it) | Display drift (`~` vs project-relative) | Point TUI copies at `display_path` |
| `_optional_str` / `_optional_int` | **52** / 22 | None; these are JSON-wire coercions | One-liners. Import cycles are the reason they stay local | Leave them. A clone detector would be noisier than the duplication |
| `_read_json` / `_read_json_object` | 15–16 each | `artifact_file_helpers.read_json_object` and several domain IO modules | Error policy differs (`{}` vs `None` vs raise) | Share only when the failure policy is the same |

The atomic-write row is the one that looks like `is_relative_to` a year from now: a correct shared function exists, and agents still write a local one next to the new feature.

`_same_path` is the cautionary twin of `is_relative_to`. Folding those copies into one function without picking a semantics would hide bugs. Canonicalize both sides with `expanduser().resolve(strict=False)`, matching sase-core's rule, unless the caller is comparing git-style relative strings (the `init_memory/git_state.py` prefix check).

## Suggested landing sequence

1. **PR 1 (this claim):** replace the eleven lexical wrappers with `path.is_relative_to(root)` at the call site; add `is_under` to `sase.core.paths`; switch memory, observe, migration-kit, doctor, and the auto-restart probe to it; add `tools/check_no_local_is_relative_to` (the repo already has targeted `tools/check_*` scripts) that fails on `def _?is_relative_to(` and `_is_relative_to_directory`. Tests that imported the old helpers follow the call sites.
2. **PR 2:** migrate atomic writers that already match `write_text_atomic` / `write_json_value_atomic`. Leave writers with extra policy (`exclusive=True` in `notification_gates/durability.py`, image bytes, chmod 0644) until that policy lives on the shared function.
3. **PR 3:** `utc_now_iso()` on `sase.core.time`, then replace the identical Z-suffix one-liners.
4. **Later, with a spec:** `_same_path` and `_display_path`.

Keep each PR inside the sase Python tree so the work needs no sase-core pin bump and no new package.

## What this means for the blog sentence

The duplicated-logic example is fair. The copies are real, they arrived one feature at a time, and SASE still has no duplicate check. The sentence can stay:

> 13 copies of one small helper, `is_relative_to`, which Python's standard library already has.

Useful precision if the paragraph has room: eleven of those thirteen *are* the standard library method, handwritten. Two add resolve or `commonpath`. Thirty-eight other call sites already use `Path.is_relative_to` directly. The interesting failure is the missing check, not the missing library.

## Sources

- `~/bob/sase_blog_zettel/ai_slop.md` (2026-12-12 and 2026-12-13 notes; verification commands)
- This workspace's sase tree: `git grep -nE 'def _?is_relative_to\(' -- src tests`; `git log -G'def _?is_relative_to\(' -- src tests`; bodies extracted 2026-12-14
- `pyproject.toml` `requires-python = ">=3.12"` (present since `a9a8ec70d4`, 2026-02-15)
- CPython 3.12.11 and 3.14.7 pathlib experiments in this session (`is_relative_to` vs `relative_to` vs `os.path.commonpath` vs `resolve()`)
- [PurePath.is_relative_to](https://docs.python.org/3/library/pathlib.html#pathlib.PurePath.is_relative_to) (lexical, no filesystem access)
- `src/sase/core/paths.py`, `src/sase/core/atomic_json.py`, `src/sase/core/time.py`, `src/sase/content_layout.py`
- Linked sase-core `AGENTS.md` (canonicalize both sides of a path comparison)
- `decisions:rust-core-required`
- Body-normalized duplicate scan of short helpers under `src/sase/` (this session)
