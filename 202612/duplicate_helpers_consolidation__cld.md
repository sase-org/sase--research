# SASE's 13 `is_relative_to` helpers, and the 1,090 other duplicates

> **Research query:** Does SASE really have 13 different helpers named `is_relative_to`?
> If so, help consolidate them, maybe with a shared library. Look for other utility
> functions that should be factored out to shared utilities too. Context: the
> `ai_slop.md` blog record.

_Measured 2026-12-14 at sase `e563d84c4a`. Python under `src/` unless stated otherwise.
Independent report by `cld`. Nothing was changed in sase: the prototype below was tested
and reverted._

## Short answer

- **Yes, 13.** They arrived in 13 separate commits between 2026-05-23 and 2026-10-11, as
  the blog note says. `tests/` has a 14th.
- **They aren't all the same function.** Ten do exactly what Python's
  `Path.is_relative_to` does. The other three behave differently, and replacing one of
  them without care would slow a disk scan 5–8×.
- **You don't need a library for these.** Delete them and call the standard library. I
  prototyped that: 19 files, +22/−137 lines, mypy and Symvision clean, and 1,950 related
  tests passed.
- **The wider problem is much bigger.** 1,090 of 39,270 top-level functions (2.8%) are
  exact structural copies of another one. In March there were 7.
- **Similar names are the trap.** 147 "optional string" helpers have 13 different
  behaviours, and 20 "is this PID alive?" helpers have 11. Merging by name would add
  bugs.
- **Put shared code in small modules under `sase.core`, not in a separate package,** and
  add a check that blocks new copies. SASE has done this once already, for a test helper,
  and it worked.

## The 13 copies

Reproduce with `git grep -nE 'def _?is_relative_to\(' -- src`. I ran all 13 against
`Path.is_relative_to` on 676 path pairs, including `..`, `//`, relative paths, and
symlinks.

| Where (`src/sase/…`) | Same as stdlib? | What to do |
| --- | --- | --- |
| `bead/cli_work_from_plan_project.py:373` | yes | use stdlib |
| `macro/_glossary_catalog_projects.py:211` | yes | use stdlib |
| `macro/write_targets.py:401` | yes | use stdlib |
| `main/repo_handler_common.py:667` | yes | use stdlib; drop the unused alias at `main/repo_handler.py:57` |
| `memory/_read_log_paths.py:287` | yes | use stdlib |
| `migration_kit/operations/util.py:73` | yes | use stdlib; drop from `__all__` |
| `plan_show/load.py:180` | yes | use stdlib |
| `sdd/plan_archive.py:234` | yes | use stdlib |
| `tool/observe.py:632` | yes | use stdlib |
| `uv_tool/preflight.py:134` | yes | use stdlib |
| `macro/macro_sources.py:348` | **no**, resolves the root first | `source.is_relative_to(Path.home().resolve())` |
| `doctor/checks_deep_macro_lsp.py:150` | **no**, resolves both sides | resolve both at the call, or use the shared helper proposed below |
| `core/disk_footprint_utils.py:344` | **no**, uses `os.path.commonpath` | **don't swap**; see the next section |

The standard-library method has existed since Python 3.9, and SASE requires 3.12. It is
[purely lexical](https://docs.python.org/3.12/library/pathlib.html#pathlib.PurePath.is_relative_to):
it doesn't touch the filesystem or interpret `..`. So callers that need symlink safety
must still resolve first, as most of these already do.

SASE already knew about the method. `src/` had 4 direct calls to it before the first copy
was written, and has 38 calls in 23 files today.

### Don't swap the `commonpath` copy

`core/disk_footprint_inventory_strays.py:163` calls this copy for every visited folder
and every excluded root. The scan is capped at 50,000 nodes and 5 seconds. I timed the
check alone on synthetic paths, scaled up from 5,000:

| Excluded roots | `commonpath` (today) | `Path.is_relative_to` | `str.startswith(tuple)` |
| ---: | ---: | ---: | ---: |
| 5 | 0.8 s | 4.1 s | 0.01 s |
| 20 | 2.5 s | 16.4 s | 0.01 s |
| 40 | 5.1 s | 32.5 s | 0.02 s |

The excluded list gets one entry per owned row, so it grows with the number of
workspaces; athena has 163 workspace directories. The standard-library version could use
up the time limit before the scan gets far. Even today's version may be using much of it.

**Fix:** build the prefixes once, then test each path with
`p in exact_roots or p.startswith(prefixes)`, where each prefix ends in `os.sep`. That
removes the copy and speeds up the scan. The paths are already absolute and normalized at
that point, so string prefixes are safe. I didn't time a real scan; do that when making
the change.

### The same check also hides under other names

Six more functions matched the standard library on all 169 pairs I tried:

- `core/artifact_capture_policy.py:437` `_is_within`
- `doctor/_primary_sidecar_link_dirt.py:275` `_is_nested_under`
- `workspace_provider/_ownership_types.py:90` `path_is_within`
- `core/state_write_guard.py:243` `_is_at_or_below`
- `memory/inventory_references.py:95` `_inside_root` — **arguments are reversed**
- `workspace_provider/lookup.py:74` `_contains` — **arguments are reversed, and are strings**

So the true count of exact reimplementations is at least 16, of which 10 carry the famous
name. A find-and-replace that misses the reversed arguments would silently invert two
path checks.

A second group resolves both paths before comparing: `agent/auto_restart/probe.py:223`,
`monitor/start_lane.py:218`, the doctor copy above, and four inline blocks in
`macro/_catalog_sources.py`. That group deserves one real shared helper, for example
`resolved_is_within(path, root)` in `sase/core/paths.py`. Decide its error handling on
purpose: today some callers catch `OSError` and some don't.

### What the prototype checked

I replaced all 13, removed the re-exports and the two lines that re-assign the helper
between `disk_footprint*` modules, and ran:

- `ruff check`: clean, with no new unused imports
- mypy on the 18 changed source files: clean
- `just _lint-symvision`: clean
- 198 related test files: 1,950 passed, 1 skipped

I didn't run full `just check` or the visual tests. The prototype also swapped the
`commonpath` copy, and every test still passed, so **the tests won't warn you about that
slowdown**. One test needs editing: `tests/test_macro_sources.py:111` patches
`_is_relative_to` by name. Patching `Path.home` instead works and tests more.

## The wider problem

I compared every top-level function in `src/` after removing docstrings and type hints
and renaming parameters and local variables. Two functions count as copies only if
everything else is identical. I skipped trivial bodies and the `__getattr__`/`__dir__`
hooks that Python requires in each module.

| First of month | Functions | Redundant copies | Per 1,000 functions |
| --- | ---: | ---: | ---: |
| March | 1,013 | 7 | 6.9 |
| May | 2,471 | 20 | 8.1 |
| June | 5,295 | 88 | 16.6 |
| July | 7,424 | 156 | 21.0 |
| August | 13,591 | 322 | 23.7 |
| September | 21,630 | 617 | 28.5 |
| November | 35,795 | 1,027 | 28.7 |
| Dec 14 | 39,270 | 1,090 | 27.8 |

The rate quadrupled by September, then levelled off. The count still grows with the code.

**Don't sell the cleanup as a size win.** All the redundant copies add up to about 6,900
lines out of 1.6 million, or 0.4%. The cost is drift: copies that began alike and now
disagree, where nobody can tell which difference was intended.

### Why it happens

The evidence supports the first two points. The third is my inference.

1. **Almost nothing looks for it.** `just check` has no duplicate check for `src/`. Ruff
   as configured has none either.
2. **The copies are mostly private.** 82% of the functions in these copy groups start
   with `_`.
3. **Copying is the easy path.** Symvision rejects importing another file's private
   helper. An agent that finds one must rename it, move it, and edit a second module, or
   paste six lines. Pasting always passes.

Symvision's rule is good. It just needs a counterweight.

## What else to consolidate

"Behaviours" means distinct results when I imported the real functions and ran them on
the same inputs. Counts marked ≈ come from pattern matching, so treat them as estimates.

| Family | Copies | Behaviours | Recommendation |
| --- | ---: | ---: | --- |
| Path containment | 16+ | 1 | stdlib, as above |
| Is this PID alive? | 20 | 11 | **first: one policy-aware helper** |
| Atomic file write | ≈181 | many | **first: widen `core/atomic_json.py`** |
| Fsync a directory | 18 | 2 | merge with atomic writes |
| Read a JSON object | ≈247 | 3 main kinds | shared readers, migrate gradually |
| Optional string | 147 | 13 | four clearly named functions |
| Optional int / float | 77 / 36 | 27 / 9 | same module as strings |
| SHA-256 of text / bytes | 11 / 11 exact | 1 each | easy, mechanical |
| "Now" as a UTC string | ≈34 | 5 formats | one per format, in `core/time.py` |
| Does this callable accept a keyword? | ≥11 | 4 bodies | one helper; today spread over `finalizers`, `ace`, and `main` |
| Duration text | 42 | 26 | needs your design decision |
| File-size text | 26 | 12 | needs your design decision |

### 1. PID liveness: worth fixing first

These helpers decide whether a lock, claim, or agent is abandoned. They disagree on cases
that matter:

| Case | Say "alive" | Say "dead" |
| --- | ---: | ---: |
| Zombie process | 13 | 7 |
| PID `0` or `-1` | 11 | 9 |
| Process owned by another user | 18 | 2 |

`os.kill(0, 0)` signals the caller's own process group, so it always succeeds. A helper
without a guard would treat a record holding PID 0 as alive forever. Two files in the
same package disagree on exactly this: `workspace_provider/_ownership_claims.py:73` says
alive and `workspace_provider/occupancy_conflicts.py:339` says dead. I found no path that
actually stores PID 0, so this is a latent risk and not a confirmed bug.

Put `pid_is_alive(pid, *, zombie_is_alive)` in `core/process_identity.py`, which already
handles the related problem of reused PIDs. Make the zombie choice a required argument,
so each caller has to state it. Some differences may be deliberate, so review each one.

### 2. Atomic writes

A shared module exists (`core/atomic_json.py`, used by 38 files), yet about 181 functions
hand-write the temp-file-then-rename pattern. About 105 skip the fsync, and about 33
don't clean up the temp file after a failure.

About 18 looked like they use a fixed temp-file name. I read two, and both do:
`sdd/_store_records.py:95` and `workflows/commit/checkpoint.py:125`. With a fixed name,
two writers at once can publish each other's half-written file. I didn't check whether
either can really run twice at once.

Extend the shared module with a `durable` option, bytes support, and one `fsync_dir`. The
18 directory-fsync helpers split two ways: 8 let an fsync error propagate and 10 swallow
it. Fix the fixed-name writers first, then move the others when you next touch them.

### 3. Value coercion

Four behaviours cover 122 of the 147 optional-string helpers:

| Suggested name | `"  "` | `" x "` | `5` | Copies |
| --- | --- | --- | --- | ---: |
| `stripped_str_or_none` | `None` | `"x"` | `None` | 46 |
| `nonempty_str_or_none` | `"  "` | `" x "` | `None` | 43 |
| `text_or_none` (keeps `""`) | `"  "` | `" x "` | `"5"` | 18 |
| `nonempty_text_or_none` | `"  "` | `" x "` | `"5"` | 15 |

`_optional_str` is the name used for at least five of the 13 behaviours, so name the
shared versions after what they do. Put them in a new `core/coerce.py`. These are easy to
move, but only by matching behaviour and never by matching names.

### 4. Display formats: a design choice, not a refactor

3,661 seconds currently renders 14 ways, including `1h 1m`, `61m01s`, `1h1m1s`, `1h01m`,
`1:01:01`, and `3661s`. File sizes mix `KiB`, `KB`, `kB`, and `K`. Users can see this.

Pick two or three house styles for each, extend `duration_presentation.py` (already used
by 13 files), and add a sibling for sizes. Screenshots will change, so keep this separate
from the mechanical work.

### 5. Larger copies

Fewer copies each, but more logic to drift:

- `_agent_plan_roots` / `_guard_plan_roots`, 38 lines: `sdd/plan_decision_handoff.py:254`
  and `finalizers/commit_memory_guard.py:310`
- `_ancestor_chain`, 34 lines: `ace/tui/actions/agents/_node_finder_finalize.py:25` and
  `ace/tui/models/_node_finder_filter.py:440`
- `load_artifact_records`, 33 lines: `bead_pages/associations/_artifacts.py:29` and
  `sdd/associations/_artifacts.py:29`
- `_call_resume_runner`, 29 lines, three times in `finalizers/`
- `_take_cells`, 15 lines, four times in `ace/tui/`
- `_project_name_for_agent`, 11 lines, five times in `ace/tui/`

Each belongs beside its feature, not in a general utilities module.

## Why not a separate library?

- **Too few outside users.** In `sase-github`, `sase-telegram`, `sase-listen`, and
  `sase-research-artifacts` I found 1, 3, 4, and 0 helpers from these families. The first
  two already depend on `sase` and can import from it.
- **It adds a release to coordinate** for code that is mostly two to ten lines long.
- **Importing from `sase.core` is cheap.** Its package init is lazy, and
  `core/atomic_json.py` imports in about 10 ms, nearly half of which is `pathlib`.

Avoid a single `utils.py`. Small modules named by topic are easier to find and don't pull
in unrelated imports. These helpers are Python glue, so the Rust core boundary doesn't
apply. The exception is any rule another frontend must match, which may include how PID
liveness decides who owns a claim.

## Keep it from coming back

Consolidation without a check won't hold. SASE has a natural experiment:

| Helper | Aug 7 | Today | Check? |
| --- | ---: | ---: | --- |
| `_wait_until` in tests | 8 | 1, plus a test fixture string | `tools/check_test_wait_helpers`, since Aug 8 |
| `is_relative_to` in `src/` | 7 | 13 | none |

Copy that pattern for `src/`, with two rules:

1. **Reserved names.** Map a helper name to its replacement and fail on any new
   definition. `is_relative_to` → `Path.is_relative_to` is the first entry. This rule
   would have blocked all 12 later copies. Add a name only after its family is clean.
2. **No new structural copies.** Record today's copies as a baseline, and fail when a
   change adds a function that matches an existing one. Print the location of the match.
   Going by today's code, this would have caught 8 of the 12, and it also catches
   copies under a new name.

Allow an exception comment with a reason, because some copies are right. The script in the
appendix covers `src/` in 14 seconds on one core. Symvision already parses every file, so
rule 2 might be cheaper there.

Off-the-shelf tools fit less well:

- **Pylint's `symilar`** (4-line minimum) reported only some of the 13, as pairs. It
  compares text, so renamed parameters defeat it. On `src/sase/core` alone it took 28
  seconds and printed 130 matches.
- **[jscpd](https://github.com/kucherenko/jscpd)** skips blocks under 50 tokens by
  default. This helper has 29 by Python's tokenizer.
- **[Arid](https://pypi.org/project/arid/)** is a Rust replacement for Pylint's check and
  supports baselines. I didn't run it.

I wouldn't add a memory note telling agents to look for shared helpers. It costs tokens
every turn, and a failing check says the same thing only when it matters.

## Suggested order

| Step | Work | Size | Risk |
| --- | --- | --- | --- |
| 1 | Path containment: 12 of the 13, the six aliases, and the reserved-name check | small | low |
| 2 | Prefix test for the disk scan, timed before and after | small | low |
| 3 | Structural-copy check with a baseline | small–medium | low |
| 4 | PID liveness, reviewed caller by caller | medium | **medium: affects locks and claims** |
| 5 | Atomic writes: fixed temp names first, then the shared module | medium | medium |
| 6 | Hashing and coercion, one behaviour at a time | medium | low |
| 7 | Duration and size styles | medium | visible changes |

Steps 1–3 make one good task or short epic. Don't run one large codemod across every
family. I didn't file any beads, since five researchers are answering this request.

## For the blog post

Two claims in `ai_slop.md` need adjusting:

- **"13 copies of one small helper, `is_relative_to`, which Python's standard library
  already has."** The 13 is right, but three of them do something slightly different.
  Safer: _"13 helpers named `is_relative_to`. Ten do exactly what Python's standard
  library already does."_
- **"Nothing in SASE checks for duplicates."** True for `src/`, but one test helper has
  had a check since August. Safer: _"nothing in SASE checks its own source for
  duplicates."_

If you want a stronger line: _"About 1 in 36 of SASE's functions is a copy of another one,
identical except for names and comments."_ If you fix this before publishing, write it in
the past tense and pin the commit.

For outside context, GitClear
[reports](https://www.gitclear.com/ai_assistant_code_quality_2025_research) that
copy-pasted lines rose from 8.3% to 12.3% of changed lines between 2021 and 2024. It sells
code-analysis tools and counts something different, so don't set its number beside yours.

## Limits

- The 1,090 covers top-level functions only. Methods and near-copies are excluded, so it
  is a floor.
- Structural matching can pair functions that are alike by coincidence. Not every copy
  should be merged.
- Behaviour counts depend on my probe inputs. More inputs could split groups further.
- Some families only include helpers that take one argument, so totals run low.
- No real disk scan, concurrent write, or lock failure was reproduced.

## Appendix: the copy counter

Run with the project's Python: `.venv/bin/python -I clones.py <repo root>`. Python 3.11
can't parse about 115 of SASE's files and would undercount. It prints totals only; call
`census()` to get the list of copies.

<details>
<summary><code>clones.py</code></summary>

```python
"""Fast structural clone census of top-level functions in a tree (arg: root dir containing src/)."""
import ast,sys,os,hashlib,collections,re
def names(fn):
    a=fn.args; out=[x.arg for x in [*a.posonlyargs,*a.args,*([a.vararg] if a.vararg else []),*a.kwonlyargs,*([a.kwarg] if a.kwarg else [])]]; s=set(out)
    for b in fn.body:
        for n in ast.walk(b):
            x=n.id if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store) else n.name if isinstance(n,ast.ExceptHandler) and n.name else None
            if x and x not in s: s.add(x); out.append(x)
    return {n:f"v{i}" for i,n in enumerate(out)}
def ser(n,m,out):
    if isinstance(n,list):
        out.append("[");[ser(x,m,out) for x in n];out.append("]");return
    if not isinstance(n,ast.AST): out.append(repr(n));return
    t=type(n)
    if t is ast.Name: out.append("N:"+m.get(n.id,n.id));return
    if t is ast.arg: out.append("A:"+m.get(n.arg,n.arg));return
    if t is ast.AnnAssign and n.value is not None: out.append("Assign([");ser(n.target,m,out);out.append("]");ser(n.value,m,out);return
    out.append(("Assign" if t is ast.Assign else t.__name__)+"(")
    for f in n._fields:
        if f in("type_comment","returns","ctx","kind"): continue
        v=getattr(n,f,None)
        if f=="name" and isinstance(v,str): v=m.get(v,v)
        ser(v,m,out)
    out.append(")")
def census(root):
    g=collections.defaultdict(list);tot=loc=nf=0
    for d,ds,fs in os.walk(os.path.join(root,"src")):
        ds[:]=[x for x in ds if x!="__pycache__"]
        for f in fs:
            if not f.endswith(".py"): continue
            p=os.path.join(d,f); s=open(p,encoding="utf-8").read(); nf+=1; loc+=s.count("\n")
            try:t=ast.parse(s)
            except SyntaxError: continue
            for n in t.body:
                if not isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)): continue
                tot+=1
                b=n.body
                if isinstance(b[0],ast.Expr) and isinstance(b[0].value,ast.Constant) and isinstance(b[0].value.value,str): b=b[1:]
                if not b or sum(1 for x in b for _ in ast.walk(x))<12: continue
                if n.name in("__getattr__","__dir__"): continue
                m=names(n);o=[];ser(n.args,m,o);ser(b,m,o);ser(n.decorator_list,m,o)
                g[hashlib.sha1("".join(o).encode()).hexdigest()].append((os.path.relpath(p,root),n.lineno,n.name,n.end_lineno-n.lineno+1))
    return nf,loc,tot,g
if __name__=="__main__":
    import time
    t=time.time();nf,loc,tot,g=census(sys.argv[1]); c={k:v for k,v in g.items() if len(v)>1}
    red=sum(len(v)-1 for v in c.values())
    print(sys.argv[2] if len(sys.argv)>2 else "",f"files={nf} loc={loc} funcs={tot} groups={len(c)} redundant={red} per_1k_funcs={1000*red/tot:.1f} per_10kloc={1e4*red/loc:.2f} redundant_lines={sum((len(v)-1)*v[0][3] for v in c.values())} groups>=3={sum(len(v)>=3 for v in c.values())} t={time.time()-t:.1f}s")
```

</details>
