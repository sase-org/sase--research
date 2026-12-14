# Thirteen `is_relative_to` helpers: verification and consolidation plan

> **Research query:** Does sase really have 13 different helpers named `is_relative_to`
> (see `~/bob/sase_blog_zettel/ai_slop.md` for context)? If so, can they be consolidated,
> maybe using a shared library? Also look for any other examples of utility functions that
> should be factored out to shared utilities.

![Infographic of the is_relative_to duplication audit: 13 helpers split into 10 lexical duplicates and 3 semantic variants, the proposed consolidation, the disk-scan benchmark, the lint gate, and the follow-up priorities](thirteen_is_relative_to_helpers_infographic.png)

## Bottom line

**Verdict: BUILD — but it is a deletion, not a library.**

**Yes, the claim is exactly true.** `git grep -nE 'def _?is_relative_to\(' -- src`
returns exactly [**13 definitions**](#the-13-definitions-and-their-disposition)
(verified first-hand; all five researchers agree). They arrived in **13 separate feature
commits from 2026-05-23 to 2026-10-11**, and **5 more refactor commits only moved a copy
during module splits** (18 total `git log -G` hits, verified first-hand). A 14th copy
lives in `tests/_test_selection_manifest.py:91`.

**[Do not build a shared library](#why-not-a-shared-library).** All five researchers
independently reached the same conclusion: Python's stdlib `Path.is_relative_to()`
(available since 3.9; sase requires `>=3.12` per `pyproject.toml:10`) already is the
shared implementation, and `src/` has **38 call sites that already use it directly**.
The consolidation is:

1. Delete the 10 pure-duplicate wrappers (plus the test copy and ~6 renamed lexical
   cousins) and call `path.is_relative_to(root)` at the call sites.
2. Add **one** resolving helper,
   [`is_under(path, root)`](#one-new-helper-in-an-existing-module), to the existing
   `src/sase/core/paths.py`, and migrate the ~8 resolve-first variants onto it.
3. Replace the hot `commonpath` copy in the disk-footprint scan with a precomputed
   string-prefix test ([performance-verified
   below](#the-disk-footprint-copy-is-a-performance-trap)) — **not** a naive stdlib
   swap.
4. Add a [retired-idiom lint gate](#how-to-keep-the-next-copy-out) in `tools/` (modeled
   on the existing `tools/check_test_wait_helpers`) so copy fourteen can never land.

A prototype of essentially this change (by researcher cld) touched 19 files at
+22/−137 lines and passed ruff, mypy, Symvision, and 1,950 related tests — this is a
small, low-risk cleanup.

**The wider audit found other families worth factoring out.** Its three P0 families are
atomic writes, PID liveness and signaling, and JSON readers and coercers;
[the ranked table](#families-ranked-by-priority) gives the full order. They belong in
[follow-up task beads](#waves-2-to-4), separate from the
[Wave 1 plan](#wave-1) that answers this request.

All facts in this report were measured at sase commit `e563d84c4a` unless stated
otherwise; [Provenance](#provenance) says how they were checked.

## Is the claim true

Yes. This section gives the verified facts: what each of the 13 copies does, how they
arrived, and which near-copies the name search misses.

### The 13 definitions and their disposition

Ten are byte-equivalent variations of the pre-3.9 idiom (`try: path.relative_to(root)
/ except ValueError: return False`); three carry different semantics. (Researcher grk's
"eleven plain" phrasing is a miscount contradicted by its own table; the lead re-read
all three variant bodies first-hand: the split is **10 + 3**.)

| # | `src/sase/…` | Kind | Disposition |
| --- | --- | --- | --- |
| 1 | `bead/cli_work_from_plan_project.py:373` | plain lexical | `path.is_relative_to(root)` at call site (line 264; operands already resolved) |
| 2 | `macro/_glossary_catalog_projects.py:211` | plain lexical | stdlib at call site (line 136) |
| 3 | `macro/write_targets.py:401` | plain lexical | stdlib at call sites (lines 95, 97, 380) |
| 4 | `main/repo_handler_common.py:667` (public) | plain lexical | stdlib at `repo_handler_open.py:294`; delete the `_is_relative_to` re-export alias in `repo_handler.py:22,57` |
| 5 | `memory/_read_log_paths.py:287` | plain lexical | stdlib (caller resolves both sides already) |
| 6 | `migration_kit/operations/util.py:73` (public, in `__all__`) | plain lexical | stdlib; drop from `__all__`; zero external importers |
| 7 | `plan_show/load.py:180` | plain lexical | stdlib at lines 165, 167 |
| 8 | `sdd/plan_archive.py:234` | plain lexical | stdlib at lines 39, 90 |
| 9 | `tool/observe.py:632` | plain lexical | stdlib at lines 618, 625 |
| 10 | `uv_tool/preflight.py:134` | plain lexical | stdlib at line 47 (keep its deliberately lexical `os.path.abspath` normalization) |
| 11 | `core/disk_footprint_utils.py:344` (public) | `os.path.commonpath` comparison | **do not naive-swap** — hot path; see [the performance trap](#the-disk-footprint-copy-is-a-performance-trap) |
| 12 | `doctor/checks_deep_macro_lsp.py:150` | resolves **both** sides, catches `(OSError, ValueError)` | migrate to the new `is_under` (preserves resolution + error policy) |
| 13 | `macro/macro_sources.py:348` | resolves **root only** (half-resolved) | resolve both sides via `is_under`; see [test gotcha](#migration-gotchas) |
| 14 | `tests/_test_selection_manifest.py:91` | plain lexical | stdlib |

### How the copies arrived

History (verified first-hand): 18 `git log -G` commits; the 5 non-adds are all
`refactor(...): split ...` module splits (`bc604614cf` doctor, `e2338d78e1` repo
handler, `2c6050e247` glossary catalog, `da1da7aea4` memory read-log, `620d872547`
disk footprint). First add `039b596689` (2026-05-23, memory read log); last add
`0c215c1f4c` (2026-10-11, bead plan-file routing). Three of the adds landed within six
days in the same `xprompt` (now `macro`) package in August — in-repo copies amplify
themselves as local convention. The `toobig` file-size lint drove the five splits that
carried copies into new modules, and Symvision's (correct) ban on cross-file private
imports makes pasting six lines cheaper than promoting a shared helper: the gates
themselves shape the slop.

### The claim understates the duplication

Duplication goes beyond the name. Union of the five reports, spot-verified by the lead:

- **~13 renamed boolean containment helpers in `src/`** doing the same job:
  pure-lexical equivalents — `_is_within` (`core/artifact_capture_policy.py:437`),
  `_is_nested_under` (`doctor/_primary_sidecar_link_dirt.py:275`), `_inside_root`
  (`memory/inventory_references.py:95`, **reversed argument order** — verified),
  `path_is_within` (`workspace_provider/_ownership_types.py:90`), `_contains`
  (`workspace_provider/lookup.py:74`, **reversed, string operands**), `_is_nested`
  (`doctor/checks_config_artifact_refs.py:143`, strict-descendant), `_is_at_or_below`
  (`core/state_write_guard.py:243`, `parents`-membership form behind an lru-cached
  resolving wrapper — verified); resolve-first variants — `_is_under`
  (`agent/auto_restart/probe.py:223`), `_is_relative_to_directory`
  (`axe/image_attachments.py:509`), `_path_contains` (`monitor/start_lane.py:218`,
  reversed), `_path_is_inside` (`llm_provider/commit_finalizer_baseline.py:478`),
  `_path_is_within` (`sdd/_commit_store.py:357`), `_path_is_same_or_inside`
  (`ace/tui/widgets/prompt_panel/_agent_commits.py:273`, commonpath), plus
  `tests/pager/_rendered_link_tree.py:208`.
- **~42 inline `.relative_to()` calls** that discard the result just to catch
  `ValueError` (gem's AST scan; e.g. `macro/_catalog_sources.py:180,191,198,259`).
- **9 redundant `x == y or x.is_relative_to(y)` expressions** — `is_relative_to`
  already includes equality. Four other strict-descendant checks keep their `!=` on
  purpose (`_linked_repo_workspaces.py:216`, `managed_tmp_roots.py:137`,
  `_utils_checkout_clone.py:82`, `workspace_provider/reset_replay.py:301`).

The reversed-argument cousins are the sharpest migration hazard: a mechanical
find-and-replace that misses them silently **inverts two path checks**.

## Why not a shared library

Rejected alternatives (unanimous or near-unanimous across reports):

| Option | Why rejected |
| --- | --- |
| New installable package (`sase-pathutils` etc.) | Release/pin/import overhead for four-line functions; plugin repos use these families 0–4 times each and the ones that need sase code already depend on `sase`. Conflicts with `decisions:corpus-before-mechanism`. |
| Shared lexical wrapper in `sase.core.paths` | A wrapper around a one-call stdlib method *is* the slop being removed, and invites argument-order confusion (three existing cousins flip `(path, root)` to `(root, path)`). |
| Port to sase-core (Rust) | Fails the `decisions:rust-core-required` litmus test: Python filesystem glue, no cross-frontend parity need. Would cost a two-repo change plus a `sase-core-revision.txt` pin bump for a one-liner. |
| Leave the copies | A check script is still warranted; history shows roughly one new copy per month of feature work without one. |

## How to consolidate the copies

### One new helper in an existing module

Add to `src/sase/core/paths.py` (already the shared path home: `sase_home`,
`is_safe_path_component`, `shorten_path`; verified it has no containment helper today):

```python
def is_under(path: Path, root: Path) -> bool:
    """Return whether *path* is *root* or a descendant, after resolving both.

    Both sides use ``expanduser().resolve(strict=False)``; ``OSError`` is
    ``False``. This is the symlink-aware containment check;
    ``Path.is_relative_to`` is the lexical one.
    """
    try:
        resolved_path = path.expanduser().resolve(strict=False)
        resolved_root = root.expanduser().resolve(strict=False)
    except OSError:
        return False
    return resolved_path.is_relative_to(resolved_root)
```

Decision rule for authors (and for the lint gate's error message):

- **Resolved containment** (sandbox/escape checks) → `sase.core.paths.is_under`.
- **Lexical under-root test** on already-normalized paths → `Path.is_relative_to`.
- **Single component that must not escape** → existing `is_safe_path_component`.
- Anything else → inline; no new helper.

This matches the sase-core `AGENTS.md` convention "canonicalize both sides of a path
comparison, or neither side" — which the half-resolved `macro_sources.py` copy currently
violates. mus's condition for adding the helper ("a second consumer for the resolving
variant") is met several times over: doctor, macro_sources, and at least six
resolve-first cousins migrate onto it. [The resolution-path
diagram](#figure-resolving-containment-errors) traces the proposed `is_under` flow: both
operands are resolved before the containment test, and an `OSError` from either one
returns `False`.

<div id="figure-resolving-containment-errors">

```mermaid
---
title: "Proposed is_under: resolution and failure paths"
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 22
    wrappingWidth: 260
---
flowchart TD
  PATH["`**Resolve path**<br/>expanduser; resolve(strict=False)`"]
  ROOT["`**Resolve root**<br/>expanduser; resolve(strict=False)`"]
  CONTAINS{{"`**Equal or descendant?**`"}}
  YES["`**True**<br/>Contained after resolution`"]
  NO["`**False**<br/>Error or outside root`"]
  PATH -.->|Success| ROOT
  PATH -.->|OSError| NO
  ROOT -.->|"Success: both resolved"| CONTAINS
  ROOT -.->|OSError| NO
  CONTAINS -.->|Yes| YES
  CONTAINS -.->|No| NO
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class PATH,ROOT focus
  class CONTAINS decision
  class YES,NO outcome
  class PATH,ROOT,CONTAINS,YES,NO proposed
```

_The proposed is_under resolves both operands, returns False on OSError, and includes equality in containment._

</div>

Per `decisions:rust-core-required`, this stays in Python: path containment here is
host-side filesystem glue; no other frontend needs byte-identical behavior, and
sase-core's Rust already does its own canonicalized `starts_with` checks internally.

### The disk-footprint copy is a performance trap

This is not a free swap, and it is the one real conflict between reports. gem called the
`commonpath` copy "100% semantically identical" on its normalized inputs and recommended
a direct swap; cld measured the swap as a 5–8× slowdown. **The lead re-benchmarked and
cld is right.** On 5,000 synthetic absolute paths × 20 excluded roots (the shape of
`core/disk_footprint_inventory_strays.py:163`, which tests every visited node against
every excluded root inside a scan capped at 50,000 nodes / 5 seconds):

| Implementation | Time |
| --- | ---: |
| current `os.path.commonpath` helper | 0.30 s |
| `Path.is_relative_to` | 2.12 s (~7× slower) |
| precomputed `str.startswith(prefix_tuple)` + exact-match set | 0.0015 s (~200× faster) |

The excluded list grows with workspace count (athena has 163 workspace directories), so
the naive swap could eat the scan's whole time budget — and cld confirmed **the test
suite passes either way, so tests will not catch the regression**.

**Recommended fix:** build `exact = {roots}` and `prefixes = tuple(root + os.sep)` once,
then test `p in exact or p.startswith(prefixes)`. Inputs are already absolute and
normalized via `normalize_path_no_follow` (verified at the call site), so string
prefixes are safe and the inventory keeps its deliberate no-symlink-following behavior.
cdx additionally found `commonpath` vs stdlib edge-case differences (`.` vs `.`,
POSIX `//root` paths) — moot after normalization, but worth a fixture. Time a real scan
before/after as part of the change.

### Migration gotchas

All of these gotchas are verified.

1. **`tests/test_macro_sources.py:111`** monkeypatches the private helper
   (`monkeypatch.setattr(sources, "_is_relative_to", lambda path, root: True)`).
   Patch `Path.home` (or `HOME`) to a tmp dir instead — tests more, breaks less.
2. **Re-export shims:** `main/repo_handler.py:22,57` and `core/disk_footprint.py:33,55`
   re-export/alias the helpers (`_is_relative_to = is_relative_to`);
   `disk_footprint_inventory.py:41,200` threads the alias further. Delete them with the
   helpers.
3. **`__all__`:** `migration_kit/operations/util.py` exports its copy; drop it.
4. [**Reversed-argument cousins**](#the-claim-understates-the-duplication)
   (`_inside_root`, `_contains`, `_path_contains`): swap operand order deliberately at
   each call site; do not pattern-replace.
5. **Half-resolve decision:** `macro_sources.py:348` resolves only the root. The caller
   (line ~121) already resolves the source, so resolving both sides is the
   behavior-preserving *and* convention-compliant choice. Treat it as the default;
   flag it in the PR description rather than blocking on the macro owner.
6. **Do not** "share" by importing one feature's private helper into another
   (e.g. `from sase.tool.observe import _is_relative_to`) — Symvision forbids it and it
   couples unrelated features.

### Checks after the change

Verification for the implementing agent: the blog's own command
`git grep -nE 'def _?is_relative_to\(' -- src` must return empty afterward; run the
repo-required checks (read `sase/memory/lint_and_test.md` first); edit nothing under
other agents' checkouts.

## How to keep the next copy out

The prevention is a retired-idiom gate, grounded in a natural experiment.

sase already ran this experiment once (cld's find, lead-verified that the tool exists):

| Helper | Aug 7 | Dec 14 | Guard? |
| --- | ---: | ---: | --- |
| `_wait_until` in tests | 8 copies | 1 | `tools/check_test_wait_helpers`, since Aug 8 |
| `is_relative_to` in `src/` | 7 copies | 13 | none |

Add `tools/check_shared_utilities` (name per gem; shape per the existing checker) wired
into `just lint`:

- **Reserved-name rule:** fail on any new `def _?is_relative_to(` (and the known cousin
  names), with an error naming the replacement (`Path.is_relative_to` /
  `sase.core.paths.is_under`). By cld's measurement this one rule would have blocked
  all 12 later copies.
- **Retired-idiom rule (optional, same pass):** flag small functions whose body is
  solely `try: ….relative_to(…) except ValueError: return False`.
- Support an exception pragma with a reason; grow the name map only after each family
  is actually consolidated.

Two prevention ideas the researchers disagreed on, with recommended defaults:

- **Structural-clone baseline check** (cld: record today's ~1,090 AST-identical copies,
  fail on new ones): **defer**. It would have caught 8 of the 12 copies, but raw clone
  counts include legitimate boilerplate (cdx found 181 candidate groups full of
  lazy-module plumbing), and `decisions:corpus-before-mechanism` counsels against
  machinery ahead of demonstrated need. Revisit after the reserved-name gate has run for
  a while; cld's ~40-line census script is preserved in its report's appendix.
- **Memory note cataloging shared utilities** (gem: yes, small; cld: no, a failing check
  says it when it matters): **default no** for core memory (per-turn token cost); if
  discoverability still hurts after [Wave 2](#waves-2-to-4), a one-line pointer in the
  existing `gotchas` note via `/sase_memory_write` is the cheap version.

## Which other utilities should be shared

### How much duplication there is

Context for scale (cld's AST census, methodology in its report): **1,090 of 39,270
top-level functions in `src/` (2.8%) are exact structural copies** of another, up from
7 in March; the *rate* plateaued around 28/1,000 in September while the absolute count
grows with the code. Total redundant lines ≈ 6,900 of 1.6M (0.4%) — the cost is drift,
not size: copies that began identical now disagree in ways nobody chose.

### Families ranked by priority

Ranked by (verified bug impact) × (existing shared home already being bypassed). Counts
vary by methodology across reports; where they differ, the AST-based count (gem) is
given first with cld's broader pattern estimate in parentheses.

| Priority | Family | Scale | Existing home (bypassed) | Verified defects |
| --- | --- | --- | --- | --- |
| **P0** | Atomic writes + `fsync_dir` | 41 writers / 34 files (cld est. ≈181 incl. inline) + 18–19 `fsync_dir` copies | `core/atomic_json.py` (36 importers) | ~10 writers use PID-only temp names → same-process thread race (e.g. `finalizers/declaration_store.py:408`, `file_hooks/runner.py:36`, two confirmed fixed-name writers `sdd/_store_records.py:95`, `workflows/commit/checkpoint.py:125`); ~18 omit file fsync; `fsync_dir` copies split 8 propagate / 10 swallow `OSError` |
| **P0** | PID liveness + process-group signaling | 13–20 liveness + 12 signal helpers | `ace/hooks/processes.py:is_process_running` (33 importers — wrong layer) + `core/process_identity.py` | `is_process_running` **omits the `pid <= 0` guard** (`os.kill(0,0)` always succeeds → corrupt metadata reads as alive-forever); 7 copies ignore zombies; `file_hooks/runner.py:58` and `ace/tui/bgcmd.py:135` treat `EPERM` (live, other UID) as dead; bgcmd calls destructive `waitpid` in a query; two files in `workspace_provider/` give opposite answers for PID 0 |
| **P0** | JSON readers + primitive coercers | 71 readers + ~300 coercers (incl. 130–147 optional-str with ~13 behaviors, 79 optional-int) | `core/artifact_file_helpers.py:read_json_object` (5 importers) | **27 of 79 int coercers accept `bool`** (`True→1`; lead-verified `artifact_ref_wire.py:99`); error policy drifts silently between `{}` / `None` / raise |
| **P1** | Path display / `same_path` / normalize | 21 `display_path` + 14 `same_path` + 27 normalize | `content_layout.py:display_path` (docstring explicitly warns against substring replacement) | Two TUI modals hand-rolled `startswith(home)` slicing that mangles `/home/bryan2/foo` → `~2/foo` (lead-verified both `_compact_path` copies exist: `agent_workspace_tmux_modal.py:232`, `tmux_agent_modal.py:67`); `same_path` splits lexical vs resolving with no stated intent |
| **P1** | UTC timestamps | ~34–40 utc-now helpers, 5+ formats; 31 parsers | `core/time.py` (configured-local only; no UTC API) | Some parsers treat naive stamps as UTC, contradicting `core/time.py`'s documented contract |
| **P1** | File hashing | 4 chunked sha256-file + 11/11 text/bytes one-liners + 5 verbatim TUI blake2b digests | `core/artifact_file_helpers.py:hash_text` (partial) | Mostly benign; exception: `notification_gates/durability.py:44` deliberately refuses to follow a final symlink — must not be flattened into a generic opener |
| **P1** | `run_git` wrappers | 32 across 14 packages | `git_lock_retry.py` + `core/shell.py` | 21 bypass lock retry (some intentionally — read-only probes comment why); 12 omit `timeout`; inconsistent `GIT_PAGER`/`GIT_TERMINAL_PROMPT` hygiene. Share the lowest-level runner only; keep domain shims thin (mus + gem converge here) |
| **P2** | Verbatim micro-clones | `callable_accepts_keyword` ×7, `_is_lock_unavailable` ×4, plugin entry-point discovery ×4, `float_env` ×5, `_take_cells` ×8, `_subtract_months` ×3, `_deep_merge` ×3 | none | Zero intentional divergence; minutes each to consolidate |
| **P2** | Duration / byte / age formatting | 39 duration (14 renderings of 3,661 s!) + 20 bytes (KiB vs KB vs kB) + 22 ages | `duration_presentation.py`, `disk_footprint_utils.py:format_bytes` | User-visible inconsistency; needs a house-style **design decision** first, and screenshots will change — keep separate from mechanical work |

### What not to consolidate

**Do not consolidate** (consensus): stdlib one-liners (`_yes_no`, `_plural`, simple
dedupe → `dict.fromkeys`), PEP 562 lazy-module `__getattr__`/`__dir__` boilerplate
(required per-module for import budgets), domain-named callbacks that merely share a
name (`main`, `_run`, `handle_show`), intentionally divergent domain merges
(`config/loading.py:_deep_merge` with list strategies), and TUI `_display_path`
width/signature variants beyond pointing them at `display_path`. grk's caution stands
for coercers too: merging by *name* adds bugs; merge only by measured behavior.

### Where shared helpers should live

**Placement rules** (all five reports agree, per `decisions:rust-core-required`):
everything above is Python-side host glue → small, **strict leaf modules** under
`src/sase/core/` importing stdlib only (real circular-import hazards are documented in
the tree, e.g. `memory/atomic_write.py:34`). Proposed homes: extend `core/paths.py`,
`core/time.py` (`utc_now_iso`), `core/process_identity.py` (liveness + signaling);
new leaves `core/fs.py` (atomic writes, `fsync_dir`, `is_lock_unavailable`,
`file_stat_token`; `atomic_json.py` re-exports during migration) and `core/json_io.py`
(readers + bool-safe coercers). Only cross-frontend *domain* rules (e.g. whether a
liveness verdict decides claim ownership) would ever move to Rust, as a separate
deliberate change.

## What to do now and what to defer

This is the recommended plan shape for `research.6p.plan`.

### Wave 1

**This is the plan to write now.** It is small and low risk, and it directly answers the
request:

1. Replace the 10 plain wrappers + the test copy + the ~7 pure-lexical renamed cousins
   with direct `Path.is_relative_to` calls; drop the 9 redundant `==` halves; delete
   re-export shims and `__all__` entries.
2. Add `is_under` to `src/sase/core/paths.py` with focused tests (symlinked ancestor,
   missing child, sibling-prefix root, `OSError`); migrate doctor, macro_sources (+ [fix
   `tests/test_macro_sources.py:111`](#migration-gotchas)), and the resolve-first
   cousins.
3. Disk footprint: replace the `commonpath` helper with the precomputed prefix-tuple
   test; add `.`/`//` fixtures; time a real scan before/after.
4. Ship `tools/check_shared_utilities` with the reserved-name rule, wired into
   `just lint`.

cld's reverted prototype (19 files, +22/−137, all checks green, 1,950 tests passed) is
an existence proof for steps 1–2; its one test edit and the per-site tables in the cdx
and gem reports give the implementer exact call-site lists.

### Waves 2 to 4

**File Waves 2–4 as follow-up task beads, not this plan:** (2) `core/fs.py` atomic
writes — fixed-temp-name writers first — plus the `pid <= 0` / zombie / EPERM liveness
fixes and the 27 bool-unsafe int coercers; (3) `read_agent_meta`, `display_path` (fixes
two real rendering bugs), `same_path`, UTC time helpers, `run_git`; (4) verbatim
micro-clones and the formatting house-style decision. Each wave extends the lint gate's
reserved-name map as its family lands.

### Open questions and recommended defaults

| Question | Recommended default |
| --- | --- |
| Swap vs keep the disk-footprint `commonpath` copy? | Replace with prefix-tuple test (fastest, removes the copy); keep `normalize_path_no_follow` semantics; benchmark a real scan in the PR. Never the naive `Path.is_relative_to` swap. |
| `macro_sources` half-resolve: accidental or deliberate? | Treat as accidental; resolve both sides via `is_under` (matches doctor + sase-core convention). Note it prominently in the PR for review instead of blocking. |
| Name/signature of the resolving helper? | `is_under(path: Path, root: Path) -> bool` in `core/paths.py`; no `strict`/flag params until a caller needs one (strict-descendant sites keep their explicit `!=`). |
| Include renamed cousins in Wave 1? | Yes — per-site review, never pattern-replace; reversed-argument sites (`_inside_root`, `_contains`, `_path_contains`) get explicit operand swaps. |
| Structural-clone baseline CI check? | Defer (corpus-before-mechanism); reserved-name rule now, revisit after Wave 2. |
| Shared-utilities memory note? | No for now; one-line `gotchas` pointer via `/sase_memory_write` only if bypassing recurs after Wave 2. |
| New package or Rust port for any family? | No. Python leaf modules under `src/sase/core/`. |
| Wave 2+ scope inside this plan? | Out — separate beads. One plan per wave keeps review and rollback tractable. |

## Corrections for the blog post

These corrections apply to `ai_slop.md`.

The duplicated-logic example survives scrutiny and is, if anything, understated. Three
precision fixes before publishing:

1. **"13 copies of one small helper"** — true by the note's own verify command, but
   three of the thirteen differ semantically. Safer: *"13 helpers named
   `is_relative_to`; ten do exactly what Python's standard library has had since 3.9."*
   The renamed cousins (~13 more) and 42 inline copies strengthen the point if a
   sentence has room.
2. **"Nothing in SASE checks for duplicates"** — false as stated:
   `tools/check_test_wait_helpers` has guarded one retired test idiom since August
   (and took its family from 8 copies to 1). Safer: *"nothing in SASE checks its
   source for duplicates."* The contrast actually sharpens the argument.
3. The `[VERIFY on publish]` numbers hold at `e563d84c4a`: 13 defs, 18 `-G` commits
   (13 adds + 5 moves), May 23 – Oct 11. If the cleanup lands before publishing, write
   the example in past tense and pin this commit. Optional stronger line (cld):
   *"about 1 in 36 of SASE's functions is a structural copy of another."*

## Provenance

Consolidated report by the lead researcher, 2026-12-14, merging five independent swarm
reports (`__cdx`, `__cld`, `__grk`, `__mus`, `__gem` in this directory) plus the lead's
own verification. All facts in this report were measured at sase commit `e563d84c4a`
unless stated otherwise; every load-bearing claim was either verified first-hand by the
lead or confirmed by at least two independent researchers.

- Per-suffix reports in this directory; grk's two rendered figures keep their original
  filenames (`is_relative_to_helpers_consolidation__grk_*.{png,svg}`) so its image
  references resolve. grk's containment-decision flowchart is a useful one-page visual
  for the plan.
- Lead's first-hand verification at `e563d84c4a`: the 13-definition grep; the 18-commit
  `git log -G` history and 13/5 add/move split; bodies of all three variant helpers;
  the containment micro-benchmark (commonpath 0.30 s vs `Path.is_relative_to` 2.12 s vs
  prefix-tuple 0.0015 s on 5,000 paths × 20 roots); `tests/test_macro_sources.py:111`;
  both `_compact_path` copies; `artifact_ref_wire.py:99` bool-unsafe `optional_int`;
  `_inside_root` reversed args; `_is_at_or_below`; `path_is_within`;
  `core/paths.py` current exports; the strays-scan call site; `tools/` checker roster.
- Unique contributions: **cdx** — per-copy semantic audit, 143-case equivalence matrix,
  commonpath edge cases, hashing/JSON/liveness family nuances, symlink-policy
  exceptions; **cld** — reverted prototype, performance measurements, clone census +
  trend, `_wait_until` natural experiment, behavior-probe counts, blog wording;
  **grk** — `is_under` design, decision figures, add/move commit tables, cousin list,
  landing sequence; **mus** — `_same_path` family, public-alias and false-dependency
  anti-patterns, what-to-leave-decentralized; **gem** — broadest AST audit (renamed
  cousins, inline copies, redundant `==`), per-site disposition table, verified-defect
  inventory (PID-only temp names, `pid <= 0`, bool-as-int, `~2/foo`), leaf-module
  layout, gate design.
- Governing decisions: `decisions:rust-core-required`,
  `decisions:corpus-before-mechanism`; context: `~/bob/sase_blog_zettel/ai_slop.md`.
