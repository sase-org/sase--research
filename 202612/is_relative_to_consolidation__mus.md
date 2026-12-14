# Is `is_relative_to` really duplicated 13 times? Consolidation research

Researcher: mus · Date: 2026-12-14 · Checkout: sase workspace `sase_18`
Context: `~/bob/sase_blog_zettel/ai_slop.md` claims duplicated logic of
"13 copies of one small helper, `is_relative_to`, which Python's standard
library already has", with verify steps
`git grep -nE 'def _?is_relative_to\(' -- src` and
`git log -G'def _?is_relative_to\(' -- src`.

## Verdict

Yes. On this checkout `git grep -nE 'def _?is_relative_to\(' -- src`
returns exactly 13 definitions. Ten are byte-for-byte the same
`try: path.relative_to(root)` guard; three have meaningfully different
semantics and need care in any consolidation. `requires-python = ">=3.12"`
(`pyproject.toml:10`, `target-version = "py312"`), so the stdlib
`Path.is_relative_to` (added in Python 3.9) is unconditionally available.
Dozens of other call sites in the same tree already use the stdlib method
directly, which makes the 13 helpers both redundant and inconsistent.

This report recommends deleting the helpers rather than building a new
shared library around them, with one narrow exception: add at most two
wrappers to the existing shared home `src/sase/core/paths.py` for the
resolve-before-compare and drive-safe variants, then migrate all 13 sites.
A second utility family in the same shape, `_same_path` / `_path_contains`,
should ride the same cleanup. TUI `_display_path` / `_truncate` /
`_format_duration` lookalike families should not be centralized.

## What was checked

- `git grep -nE 'def _?is_relative_to\(' -- src` on the workspace checkout:
  13 hits listed below.
- `git grep -n 'is_relative_to' -- src`: the 13 defs plus ~60 direct
  stdlib `Path.is_relative_to` call sites and 3 re-export/alias sites.
- Bodies via `git grep -n -A 12 -E 'def _?is_relative_to\(' -- src`.
- History via `git log --oneline -G'def _?is_relative_to\(' -- src`
  (18 commits, 2026-05-23 through 2026-10-11) and the same with
  `--diff-filter=A` (16 commits). This matches the blog note's accounting
  of 13 commits adding a copy plus moves/splits touching the pattern again.
- `requires-python`, `Path.is_relative_to` availability, existing shared
  home `src/sase/core/paths.py`, and a duplicate-`def`-name census over
  `src` for sibling utility duplication.

## The 13 definitions

Three are public (`is_relative_to`), ten are private (`_is_relative_to`).
Line numbers are from this checkout and will drift; names are stable.

### The identical ten (plain `relative_to`, `except ValueError`)

All ten are this shape, modulo parameter name (`root` vs `parent`):

```python
def _is_relative_to(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
    except ValueError:
        return False
    return True
```

Sites:

1. `src/sase/bead/cli_work_from_plan_project.py:373`
2. `src/sase/macro/_glossary_catalog_projects.py:211`
3. `src/sase/macro/write_targets.py:401`
4. `src/sase/main/repo_handler_common.py:667` (public `is_relative_to`)
5. `src/sase/memory/_read_log_paths.py:287`
6. `src/sase/migration_kit/operations/util.py:73` (public, has docstring
   "Return whether *path* is equal to or below *root*.")
7. `src/sase/plan_show/load.py:180`
8. `src/sase/sdd/plan_archive.py:234`
9. `src/sase/tool/observe.py:632`
10. `src/sase/uv_tool/preflight.py:134`

These are pure duplicates. Each can be replaced by
`path.is_relative_to(root)` with no behavior change, except for the
well-known stdlib caveat that mixed absolute/relative operands raise
`ValueError` in both forms, so callers that relied on `False` already get
`False` from neither — they get an exception either way. I verified the
stdlib method exists on this tree's interpreter
(`hasattr(Path('.'), 'is_relative_to')` is `True`).

### The three that differ

11. `src/sase/core/disk_footprint_utils.py:344` (public):
```python
def is_relative_to(path: Path, base: Path) -> bool:
    try:
        return os.path.commonpath((os.fspath(path), os.fspath(base))) == os.fspath(base)
    except ValueError:
        return False
```
String-prefix-safe via `os.path.commonpath` instead of `PurePath.relative_to`.
Semantically close to the ten for absolute clean paths, but differs on
trailing separators, `..` segments, and case handling. It is re-exported
through `src/sase/core/disk_footprint.py:33` (`is_relative_to`) with an
alias `_is_relative_to`, and consumed by
`src/sase/core/disk_footprint_inventory.py:41` and
`src/sase/core/disk_footprint_inventory_strays.py:18`.

12. `src/sase/doctor/checks_deep_macro_lsp.py:150`:
```python
def _is_relative_to(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
    except (OSError, ValueError):
        return False
    return True
```
Resolves symlinks on both sides and tolerates `OSError`. Used at
`checks_deep_macro_lsp.py:119,124` for interpreter-in-bindir checks.
Replacing with bare `Path.is_relative_to` would change behavior when
symlinks are involved.

13. `src/sase/macro/macro_sources.py:348`:
```python
def _is_relative_to(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root.expanduser().resolve(strict=False))
    except ValueError:
        return False
    return True
```
Half-resolved: root is expanded and resolved, path is not. Call site at
`macro_sources.py:128` checks `source` against `Path.home()`. Behavior
differs from both the plain ten and the fully-resolved doctor variant.
Also note `_glossary_catalog_projects.py:136` calls its own plain copy for
a similar workspace-membership test, so the two macro helpers disagree
with each other today.

Two adjacent near-misses are not counted in the 13 but matter for the fix:

- `src/sase/content_layout.py:514` (`_relative_to` returning
  `Path | None` instead of `bool`).
- `src/sase/axe/image_attachments.py:509`
  (`_is_relative_to_directory(path: Path, directory: str) -> bool`,
  expands `~`, resolves `strict=False`, catches `OSError`).
- `src/sase/monitor/start_lane.py:218`
  (`_path_contains(root: str, path: str)`, resolves both with strict
  `resolve()`, catches `OSError`).

## Inconsistency proof: the tree already uses the stdlib

The same checkout has ~60 direct stdlib uses, for example:

- `src/sase/_linked_repo_workspaces.py:216`
- `src/sase/agents_sync/_publication_state_repair_observations_runs.py:61`
- `src/sase/agents_sync/inventory_sources.py:175`
- `src/sase/agents_sync/v2_io.py:151`
- `src/sase/core/artifact_file_reclaim.py:355,383,384`
- `src/sase/workflows/commit/plan_paths.py:33,44,69,120`
- `src/sase/workspace_provider/reset_replay.py:267,284,301,318`

So new code already does the right thing; only the 13 older pockets keep
local copies. Nothing in SASE checks for this class of duplication, which
is exactly the blog post's point.

## History corroboration

`git log --format='%h %ad %s' --date=short -G'def _?is_relative_to\(' -- src`
spans `039b596689 2026-05-23 feat: add memory read log foundation` to
`0c215c1f4c 2026-10-11 feat(bead): route plan-file work by frontmatter
project`, 18 commits. With `--diff-filter=A` it is 16 commits; the delta
is refactors that move a file without adding a helper
(`e2338d78e1`, `bc604614cf`). Either count is consistent with the zettel's
"13 copies in 13 commits May–October plus a handful of moves" within
ordinary `git log -G` overcounting (a split that copies a file can match
the pattern on both sides). The claim's dates, count, and verify commands
reproduce.

## Consolidation recommendation

Do not create a new `sase.shared` package or a new Rust binding for this.
The right home already exists and the stdlib already solves most of it.

### Recommended shape (respects `decisions:rust-core-required`)

Per the `rust-core-required` decision and the `rust_core_backend_boundary`
litmus in core memory, shared deterministic backend behavior belongs in
`sase-core` (Rust) when another frontend would need it to match. Path
containment is borderline, but these 13 call sites are all Python-side
policy (CLI guards, macro source filtering, plan archive routing,
preflight checks), while the hot cross-frontend path code already calls
stdlib `Path.is_relative_to` directly. Adding a Rust binding plus a
`sase-core-revision.txt` bump for a one-line stdlib call would pay the
two-commit coordination cost with no behavioral gain. Keep this fix in
Python.

Concretely:

1. Add to `src/sase/core/paths.py` (already the widely imported path
   shared home — `sase_home`, `sase_projects_dir`, `is_safe_path_component`,
   `shorten_path`, sharding helpers — with dozens of existing importers):
   - keep recommending bare `Path.is_relative_to` as the default;
   - add `is_within(path, root, *, resolve=False)` only if the audit
     below shows the two resolve variants are truly needed, with explicit
     `resolve` vs `strict` parameters so `checks_deep_macro_lsp` and
     `macro_sources` stop disagreeing silently.
   Alternative with even less new code: no new function at all; inline
   `path.is_relative_to(root)` at the ten plain sites and hand-fix the
   three special sites with two lines of `resolve()` at the call site.
   I favor the two-line inline fix over a new wrapper unless a second
   consumer for the resolving variant appears.
2. Migrate in one pass:
   - Ten plain sites → `path.is_relative_to(root)`.
   - `checks_deep_macro_lsp.py:119,124` →
     `path.resolve().is_relative_to(parent.resolve())` (preserves
     `OSError` handling at the call site or inside the new wrapper).
   - `macro_sources.py:128` → decide: resolve both sides (match doctor)
     or neither (match the other ten). Today it resolves only root,
     which looks accidental; resolving both is the safer membership test.
   - `disk_footprint_utils.py:344` → replace `commonpath` with
     `Path.is_relative_to` after confirming no caller depends on
     `commonpath` normalization quirks; its two re-export shims in
     `disk_footprint.py:55` and `disk_footprint_inventory.py:200`
     (`_is_relative_to = is_relative_to`, monkeypatched onto inventory
     objects) collapse away.
   - Fold `_is_relative_to_directory` and `_path_contains` call sites
     into the same wrapper if one is added.
3. Delete all 13 defs. Verify with the blog's own command returning empty:
   `git grep -nE 'def _?is_relative_to\(' -- src` should print nothing.
4. Add a lint guard so the class stays fixed. Cheapest durable option is a
   `git grep` assertion in the relevant test or a Symvision rule (see
   `symvision` reference memory before touching its config): forbid new
   `def _?is_relative_to` under `src/`. Without a guard this recurs —
   the history shows one copy per feature commit for five months.

### What not to do

- Do not preserve three public names (`repo_handler_common`,
  `disk_footprint_utils`, `migration_kit/operations/util`) as aliases.
  They have at most a handful of importers each; update the importers.
- Do not "share" by picking one of the 13 modules and importing from it
  (for example `from sase.tool.observe import _is_relative_to`). That
  creates a false dependency between unrelated features. The shared home
  is `sase.core.paths` or nothing (stdlib).
- Do not move this to Rust. See above.

## Other utility families worth the same treatment

A duplicate-`def` census (`git grep -E '^def (_?[a-z0-9_]+)\(' -- src`,
grouped by name) surfaces mostly intentional per-module codecs
(`main`, `_run`, `_optional_str`, `_read_json`) that should not be
centralized. Within that noise, two families match the `is_relative_to`
pattern (same domain, same drift risk, shared-home-shaped):

1. `_same_path` — 11+ definitions with at least four semantics:
   `Path.resolve(strict=False)` equality
   (`bead/cli_work_from_plan_project.py:367`,
   `bead/cli_work_from_plan_helpers.py:47`,
   `macro/loader_skills.py:98`);
   strict `resolve()` with `OSError` fallback
   (`completion/install_targets.py:387`, `monitor/start_lane.py:211`,
   `service/host_registry.py:332`);
   string `normpath`/`normcase` comparison
   (`agent/hijack/_recover_reconcile_observation.py:608`,
   `_recovery_successor_bootstrap_validation.py:340`,
   `_recover_confirm_utils.py:13`);
   store-key comparison (`bead/operation_context.py:673`).
   Same fix shape as above: one `paths_equal` in `core/paths.py` with an
   explicit normalization parameter, or at minimum two functions
   (filesystem-identity vs display-string equality) so callers stop
   mixing them.
2. JSON object readers — `read_json_object` (16 sites, e.g.
   `ace/tui/actions/agents/_directive_persistence_io.py:13`) and
   `_read_json` / `_read_json_object` / `_read_meta` variants that differ
   only in default-on-missing vs raise and `{} vs None` returns. These
   already have a de facto shared implementation; pick one under
   `sase.core` and alias the rest away.

Explicitly out of scope (leave decentralized):

- TUI `_display_path` (5+ variants with different signatures:
  `Path->str`, `str->str`, width-limited, workspace-relative). These are
  presentation-only per the Rust boundary note; centralizing them buys
  coupling across unrelated panes.
- `_truncate` / `_format_duration` / `_relative_age` families: same text
  shape, different units (cells vs chars, seconds vs datetimes vs
  `m:ss`). Unifying the spelling while units differ creates bugs.
- `_run_git` / `run_git` (18 + 10 sites): per-domain git runners carry
  different timeout/env/policy wrappers; share the lowest-level runner
  only, not the domain shims.

## Reproduction evidence (this checkout)

- `git grep -nE 'def _?is_relative_to\(' -- src` → 13 lines (listed above).
- `git log --oneline -G'def _?is_relative_to\(' -- src | wc -l` → 18.
- `python3 -c "from pathlib import Path;
  print(hasattr(Path('.'), 'is_relative_to'))"` → `True`.
- `grep -n requires-python pyproject.toml` → `>=3.12`.
- `grep -n "^def " src/sase/core/paths.py` → existing shared path home
  with no `is_relative_to` yet, many `sase.core.paths` importers.

## Follow-ups (not done here)

- File the `_same_path` consolidation as a `task_types:bug`-adjacent
  cleanup bead only if the lead wants it; per swarm rules I did not file
  beads from this research turn.
- The Symvision/lint guard for `def _?is_relative_to` needs the
  `symvision` reference note read before editing its config; left for the
  implementing turn.
- Confirm `macro_sources.py:350` half-resolve is accidental with the
  macro owner before changing membership semantics.
