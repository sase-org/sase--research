# SASE's thirteen `is_relative_to` helpers and the shared-utility opportunity

Independent research by **cdx**, 2026-12-14. No reports, transcripts, summaries, or findings from the other researchers in this swarm were consulted. This deliverable is research and a proposed consolidation approach; application source was not changed.

**Conclusion.** Yes: the current SASE Python application contains exactly **13 definitions named `is_relative_to` or `_is_relative_to`**. Ten implement the same lexical predicate already supplied by `Path.is_relative_to()`. Three have materially different implementations. There is one additional exact-name helper in test tooling, and at least four equivalent lexical helpers under different names. Delete the redundant wrappers in favor of the standard library; do not create a fourteenth wrapper in a new utility library. The larger shared-library opportunity is atomic file I/O, followed by ordinary file hashing and carefully separated JSON-reading contracts.

## Evidence and scope

The inspected SASE revision is `e563d84c4a876a44ecf4ceed8f43bef332c4fa8b`. The opened `sase-core` checkout and SASE's `sase-core-revision.txt` both identify `3fcd576d58abe77a032f2f403ef7b136dae8dd9e`.

I read the requested `sase_blog_zettel/ai_slop.md` through an independently opened checkout of `bobs-org/bob`, revision `29202d211c3bcd27c57e4295a706beb135a0ff7f`. Its December 12–13 notes claim thirteen copies, accumulated in thirteen additions from May to October 2026, with five further commits moving helpers. Both the current definition count and those history counts check out. However, “thirteen identical copies” would overstate the evidence: ten are the same lexical operation, while the remaining three add resolution or use a different comparison operation.

Source locations below are repository-relative `file:line` references at these revisions. SASE's source is available at [the inspected revision](https://github.com/sase-org/sase/tree/e563d84c4a876a44ecf4ceed8f43bef332c4fa8b); core references are relative to the opened `sase-core` repository. Counts exclude linked repositories unless explicitly stated.

Methods:

- Exact-name search with `rg`, followed by AST inspection of every matching definition and inspection of call sites.
- A broader AST scan of all **6,890 Python files under `src/sase`**, using the checkout's Python 3.14.7 interpreter; no parse errors. It compared top-level function bodies of at most 36 source lines after stripping their initial docstring. Names, annotations, and defaults were not compared; bodies retained their original identifiers. This is candidate discovery, not proof that all matches are interchangeable.
- Focused executable comparisons of the existing lexical functions against `Path.is_relative_to()`, plus path-resolution examples. No application test suite or CI gate was run because no application code changed.
- Read-only inspection of existing shared modules and the required `decisions:rust-core-required` architectural decision. Python's documented path semantics were checked against the [Python 3.12 documentation](https://docs.python.org/3.12/library/pathlib.html#pathlib.PurePath.is_relative_to).

## The exact thirteen

| Production definition | Kind | Recommended treatment |
| --- | --- | --- |
| `bead/cli_work_from_plan_project.py:373` | Plain lexical check | Replace call sites with `path.is_relative_to(root)` |
| `core/disk_footprint_utils.py:344` | `os.path.commonpath()` comparison | Separate compatibility review; see below |
| `doctor/checks_deep_macro_lsp.py:150` | Resolves both paths; catches `OSError` and `ValueError` | Preserve resolution and failure policy |
| `macro/_glossary_catalog_projects.py:211` | Plain lexical check | Use the standard method |
| `macro/macro_sources.py:348` | Expands/resolves root only | Preserve root normalization at its caller |
| `macro/write_targets.py:401` | Plain lexical check | Use the standard method |
| `main/repo_handler_common.py:667` | Plain lexical check | Update `main/repo_handler_open.py:294` and remove import/helper |
| `memory/_read_log_paths.py:287` | Plain lexical check | Use the standard method |
| `migration_kit/operations/util.py:73` | Plain lexical check | Use the standard method; do not make the temporary migration kit a shared dependency |
| `plan_show/load.py:180` | Plain lexical check | Use the standard method |
| `sdd/plan_archive.py:234` | Plain lexical check | Use the standard method |
| `tool/observe.py:632` | Plain lexical check | Use the standard method |
| `uv_tool/preflight.py:134` | Plain lexical check | Use the standard method; retain its deliberately lexical normalization |

All paths in this table have the prefix `src/sase/`. There are three public names without an underscore and ten private names. `tests/_test_selection_manifest.py:91` is a fourteenth exact-name definition outside production code and is also lexical. `axe/image_attachments.py:509` defines `_is_relative_to_directory`, a different name that expands/resolves the directory and catches errors; it is not part of the thirteen.

The ten plain helpers are variations of:

```python
try:
    path.relative_to(root)
except ValueError:
    return False
return True
```

Their replacement at call sites is simply:

```python
path.is_relative_to(root)
```

The method has existed since Python 3.9; SASE requires Python `>=3.12` in `pyproject.toml:10`. It includes equality and operates lexically, without filesystem access or special handling of `..`. Existing uses such as `workflows/commit/plan_paths.py:33` establish that this is already an accepted application idiom. [Python reference](https://docs.python.org/3.12/library/pathlib.html#pathlib.PurePath.is_relative_to).

**The claim also understates the pattern.** Four separately named helpers implement the same plain predicate:

- `workspace_provider/_ownership_types.py:90`, `path_is_within(path, root)`.
- `memory/inventory_references.py:95`, `_inside_root(root, path)` — note its reversed argument order.
- `doctor/_primary_sidecar_link_dirt.py:275`, `_is_nested_under(path, root)` — despite “nested,” equality returns true.
- `core/artifact_capture_policy.py:437`, `_is_within(path, directory)`.

Thus there are at least **14 plain lexical production helpers** to remove, counting the ten exact-name definitions and these four additional examples. This is a verified lower bound, not an exhaustive count of all containment-related functions.

## Preserve the three different behaviors

**Macro provenance.** `macro/macro_sources.py:348` compares against `root.expanduser().resolve(strict=False)`. Its caller `_resolve_definition_repo`, at line 114, already expands/resolves the source path at line 121 before comparing it against the home directory. Replacing the helper with a direct method call must retain normalization of the home directory. Using `source.is_relative_to(Path.home())` alone could regress behavior when home has a symlinked ancestor.

**Doctor classification.** `doctor/checks_deep_macro_lsp.py:150` resolves both operands and converts `OSError`/`ValueError` into `False`. It can use the standard predicate inside that existing error boundary. If retained as a domain helper, name it to reveal its resolution semantics. Do not silently add `expanduser()`, change strictness, or broaden its exception handling as part of a mechanical deduplication. Python-version differences in symlink-loop errors also belong in focused follow-up tests, not an accidental contract change.

**Disk footprint.** `core/disk_footprint_utils.py:344` uses `commonpath`, not `relative_to`. An executable comparison found these differences on the local Linux interpreter:

| Path | Base | Current `commonpath` helper | `Path.is_relative_to()` |
| --- | --- | --- | --- |
| `a/b` | `.` | false | true |
| `.` | `.` | false | true |
| `//root/a` | `//root` | false | true |

Its observed production caller, `core/disk_footprint_inventory_strays.py:163`, normalizes both operands through `normalize_path_no_follow()` before testing exclusions. This narrows the relevant domain, but does not justify declaring the helpers universally equivalent: POSIX double-leading-slash paths still deserve a fixture. Preserve the no-symlink-following behavior of this inventory. Treat a change in edge-case results as an explicit behavior decision.

A filesystem probe also confirmed why a universal “helpful” resolver is wrong: a path under `inside/escape/missing`, where `escape` links outside `inside`, passes lexical containment and fails resolved containment. A nonexistent ordinary child still passes resolved containment with `strict=False`. Different callers need different operations. Neither a lexical predicate nor a preflight `resolve()` check alone provides race-free filesystem authorization.

For the ten production lexical helpers and the test-tool helper, I extracted their actual AST definitions and compared each against the standard method on thirteen cases: equality, child, sibling-prefix collision, outside root, relative roots, `.`, mixed absolute/relative operands, `..`, and double-leading-slash paths. **All 143 comparisons passed.** This supports the mechanical conversion; it does not replace caller-level regression tests for an implementation change.

## Other utility families worth consolidating

### 1. Atomic writes and directory fsync: highest maintenance value

There is already a suitable starting point: [`core/atomic_json.py`](https://github.com/sase-org/sase/blob/e563d84c4a876a44ecf4ceed8f43bef332c4fa8b/src/sase/core/atomic_json.py#L17) provides `write_text_atomic`, `write_json_value_atomic`, and `write_json_marker_atomic`. It writes a same-directory temporary file, fsyncs the file, replaces the destination, and cleans up failures. Its parent-directory durability is not equivalent to every other writer.

Concrete parallel implementations include:

| Implementation | Material distinction |
| --- | --- |
| `procs/runtime.py:277` | Nearly the same marker writer; cleanup catches `OSError`, whereas core catches `Exception` |
| `finalizers/declaration_store.py:403,408` | Adds a JSON newline; temporary name contains PID but no per-write unique component |
| `agent/_user_kill_intent.py:27` | Adds newline and UUID temp component; suppresses cleanup errors |
| `agents_sync/io.py:27,41` | Uses exclusive `mkstemp`; UTF-8 JSON with `ensure_ascii=False`, `allow_nan=False`, newline |
| `history/_atomic_json.py:12` | Returns false on filesystem errors while serialization errors propagate |
| `notification_gates/durability.py:68` | Fsyncs parent directory, supports exclusive publication with `os.link`, reaps stale temps |
| `migration_kit/atomic.py:25` | Byte writer with directory fsync and migration-specific filesystem rules |
| `file_hooks/runner.py:36` | Simpler replacement writer; no explicit fsync or cleanup in the function |

The AST scan also found **eight identical directory-fsync function bodies**, including `ace/dismissed_agents_bundles.py:269`, `migration_kit/atomic.py:119`, `migration_kit/journal.py:88`, `dispatch/follow_store.py:315`, `dispatch/attention_notices.py:419`, and three SDD helpers. These return silently if opening the directory fails but propagate a later `fsync` failure. That mixed policy needs a name and documentation, not automatic reuse everywhere.

**Recommendation:** consolidate the ordinary replacement mechanism around the existing core I/O module or a small sibling implementation, keeping JSON encoding and caller error translation in wrappers. A lower-level bytes writer can support both text and serialized JSON. Keep durable exclusive publication separately named and tested; do not reduce it to `os.replace`. Document creation of parent directories, file mode, temp-file uniqueness, cleanup behavior, file fsync, directory fsync, and replacement versus create-only semantics.

Atomic visibility and crash durability are different contracts. Changing `mkstemp` to `Path.open` can also change permissions. More fsync calls can affect frequent-write paths. Consolidate one contract-compatible caller family first, then migrate the others deliberately.

### 2. Ordinary file hashing: a small, useful shared I/O primitive

Four implementations read binary files in chunks and return a SHA-256 hex digest:

- `core/artifact_file_helpers.py:151`, `hash_file`.
- `migration_kit/hashing.py:14`, `sha256_file`.
- `agents_sync/_git_sync_ops_payload.py:341`, `_sha256_file`.
- `agents_sync/_publication_protection_scan.py:356`, `_sha256_file`.

`dev_update/prebuild_cache.py:343` does the same but returns `None` on `OSError`. `instructions/cache.py:116` reads the entire file and also returns `None` on `OSError`.

**Recommendation:** one small host-I/O `sha256_file(Path) -> str` implementation that raises I/O errors; leave optional-result behavior in the caller. Reuse a low-dependency module rather than importing the large artifact helper module into unrelated code. The standard hashing library remains the implementation; no external package is needed.

**Important exception:** `notification_gates/durability.py:44` explicitly opens a regular file without following its final symlink. Replacing it with ordinary `Path.open('rb')` would weaken an intentional check. Keep that opener or expose a stream-level hash primitive underneath both open policies. Do not combine file hashing with domain-specific directory digests, canonical JSON fingerprints, or truncated identity hashes merely because they also use SHA-256.

### 3. JSON-object reading: share mechanics, keep failure meaning explicit

Near-duplicates include `procs/runtime.py:295`, `monitor/resume_support.py:128`, `core/artifact_file_helpers.py:168`, and `instructions/_readout_shared.py:44`. They read UTF-8 JSON, require a dictionary, and otherwise often return `{}`.

But the names hide real differences:

- `core/wait_dependency_resolution/_json_io.py:10` offers a nullable reader.
- `notification_gates/durability.py:95` requires an object and raises structured `GateError` failures.
- `agents_sync/v2_validation.py:160` has an explicit byte limit.
- The readout helper catches `ValueError`, which includes decoding failures that `json.JSONDecodeError` alone does not cover. Other helpers may deliberately propagate invalid UTF-8.

**Recommendation:** explicit contracts such as required-object versus optional-object reads, with domain wrappers preserving error messages and distinctions between absent, invalid, and empty data. Start with demonstrated equivalent callers. Avoid a generic reader with many boolean flags, and never route required approval/state data through a reader that silently substitutes an empty object.

### 4. Process liveness: valuable architectural consolidation, not a quick rename

Repeated `os.kill(pid, 0)` implementations appear throughout lifecycle code. Their semantics already diverge:

- `core/occupancy_guard.py:54`: rejects nonpositive PIDs; permission denial counts as alive.
- `file_hooks/runner.py:58`: `OSError`, including permission denial, counts as false.
- `core/code_swap_epoch.py:224`: checks Linux zombie state.
- `ace/hooks/processes.py:39`: checks zombies and uses a portable `ps` fallback.
- `tool/liveness.py:81`: retains an unknown outcome for permission errors and compares recorded/current process identity.

Existing ownership pieces are `core/process_identity.py` in Python and `crates/sase_core/src/host_liveness.rs` in Rust, including `observe_owner_process` at line 245 and zombie-state parsing at line 327.

**Recommendation:** reuse and extend these owners with a common observation vocabulary, preserving alive/dead/unknown, zombie state, and PID-reuse evidence. Domain callers decide how uncertainty affects retries or recovery. Do not make every caller import ACE's helper, and do not flatten richer observations to a single boolean. This is a separate cross-repository change because shared lifecycle interpretation belongs in Rust under `decisions:rust-core-required`.

### 5. Timestamp formatting: consolidate only identical wire formats

Nine short functions have the identical body `datetime.now(UTC).isoformat().replace('+00:00', 'Z')`, including five in `procs`, `agent/_staged_handoff_store.py:349`, and `sdd/_store_records.py:365`.

Other families differ: `monitor/resume_support.py:136`, `monitor/delivery.py:419`, and `monitor/delivery_receipts.py:171` remove microseconds and use `Z`; `monitor/_proc_adapter_helpers.py:90` and `monitor/_supervise_shared.py:30` preserve fractional seconds and use the UTC offset representation. Meanwhile `core/time.py` already owns configured-local display and arithmetic conventions.

**Recommendation:** share format-compatible clock adapters, with names documenting precision and representation. Preserve persisted formats and test clock injection. Keep UTC storage formatting separate from configured-local display parsing. Do not globally replace datetime parsing with `parse_local`: some stored naive timestamps are interpreted as UTC, while that display API treats them as configured local time.

### 6. Scalar wire adapters: substantial repetition, lower priority than I/O

The AST scan found **47 identical bodies** implementing `return value if isinstance(value, str) and value else None`, under names including `optional_str`, `_string_value`, `_text`, and `_str_or_none`. Examples are `continuation_capture/_storage.py:492`, `integrations/_mobile_agent_common.py:117`, and `agent/_restart_reads.py:38`.

The same name also means other things: `doctor/checks_providers.py:660` trims whitespace; `artifact_ref_wire.py:92` converts non-`None` values to strings. Thus `42`, `''`, and `'   '` produce different answers across helpers.

**Recommendation:** consider a small shared wire-adapter vocabulary for strictly typed nonempty strings, trimmed strings, and coercion only where necessary. Prefer moving actual domain validation into its Rust wire owner. These tiny predicates are a lower priority than duplicated durable-write code; importing one helper can cost more complexity than a clear one-line expression. Do not pursue a zero-duplication metric.

## Where the shared code should live

A new third-party dependency or standalone utility repository is not justified by these findings. SASE already has the relevant standard-library primitives and internal shared modules.

The governing decision is **`decisions:rust-core-required`**: shared deterministic backend/domain behavior belongs in the `sase_core` crate, consumed through required `sase_core_rs` bindings; Python has no fallback implementation of a ported operation. It explicitly leaves Python filesystem/process side effects, plugin dispatch, and presentation outside a wholesale Rust rewrite.

Apply that boundary concretely:

- Direct standard-library path predicates at Python call sites remove duplication without creating a new backend API.
- Small Python host-I/O primitives can own opening, reading, hashing streams, writing, replacing, and collecting process observations.
- Rust owns shared decisions about allowed paths, process ownership, recovery eligibility, domain identity, and persisted domain contracts. Rust's existing `disk_inventory.rs:423` also has a domain-local containment predicate; it is outside the thirteen Python definitions and is not evidence that a Python shim should be exported as a new generic core API.
- Keep wire serialization and identity fingerprints under their established domain owners. A byte-for-byte “canonical JSON” change can alter durable identifiers even when parsed JSON is equal.
- Any new binding needs core implementation/tests and binding registration/tests, then SASE's `sase-core-revision.txt` pin moved beyond the implementing core commit before callers land. Existing Python-only wrapper deletion needs no new binding or pin bump.

## Suggested implementation order and verification

1. **Small standard-library cleanup.** Convert the ten plain exact-name helpers, the test-tool helper, and the four additional confirmed lexical helpers. Remove dead imports/exports. Preserve operand order, equality, and normalization already performed by callers. Keep the three specialized definitions separate for focused review.
2. **Resolve the specialized path cases.** Inline the normalized-home comparison in macro provenance; retain the doctor's resolution/error policy; explicitly decide and test disk-footprint edge behavior. Review the image-directory helper independently.
3. **Consolidate ordinary hashing and one atomic-write family.** Reuse existing shared code, add focused contract tests, and migrate a bounded group of callers. Follow with required/optional JSON reading where policies match.
4. **Handle lifecycle and wire policy in separate changes.** Reuse Rust ownership rather than growing an unrelated Python utility module. Leave timestamp-format and scalar-adapter cleanup for groups with clear contracts and worthwhile maintenance savings.

For the implementation, useful tests are caller-level path classification with symlinked ancestors, missing children and sibling-prefix roots; atomic readers never seeing partial data; injected serialization/replace/fsync failures; temp cleanup; unchanged serialization and permissions; exclusive-create races; and unchanged nullable versus raising behavior. Liveness consolidation needs permission-denied, zombie, reused-PID, boot-change, and unavailable-platform observations. Run the repository-required verification for each source change; the probes in this report are not a substitute.

For prevention, make the thirteen-helper cleanup a review rule: use `Path.is_relative_to` for the lexical operation and describe any resolver explicitly. Start clone detection as an advisory changed-code report with manually reviewed exceptions. The broad AST scan produced **181 candidate groups of at least three identical bodies**, but includes legitimate lazy-module plumbing, formatting, and tiny accessors. Failing CI on that raw number would encourage superficial rewrites. Ratchet a few accepted duplication classes instead, after confirming the desired semantics and ownership.

## Reproducing the central claim

Run from the SASE repository at the recorded revision:

```sh
rg -n '^def _?is_relative_to\(' src/sase
rg -n '^def _?is_relative_to\(' tests tools
git log --format='%h %ad %s' --date=short \
  -G 'def _?is_relative_to\(' -- src
```

The first command yields thirteen production definitions; the second yields one test-tool definition. The history query yields eighteen commits: thirteen with one net addition and five with one addition plus one removal. The addition dates span **2026-05-23 through 2026-10-11**. For example, `039b596689` introduced the memory-read helper, `3a8eea0c28` introduced repository-open support, and `0c215c1f4c` introduced plan-file project routing. The five balanced changes are the doctor, repository-handler, glossary-catalog, memory-read-log, and disk-footprint module splits.

Suggested precise wording for the blog: **“SASE accumulated thirteen helpers named `is_relative_to` across separate changes. Ten reimplemented a predicate Python already provides; the other three mixed in path-handling policy.”** The additional differently named duplicates strengthen the underlying point without pretending every similarly named function is interchangeable.
