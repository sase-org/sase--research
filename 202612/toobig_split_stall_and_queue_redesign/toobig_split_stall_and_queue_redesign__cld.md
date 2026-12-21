# Fixing the `toobig_split` routine: a success-gated chain turned one quota failure into a five-day stall

*Researcher: cld · 2026-12-21 · Task: `^fix-toobig-split` in `~/bob/sase.md`*

## TL;DR

- **The routine didn't change; one of its old design choices finally failed.** The chop in
  `bugyi-chops` hasn't been touched since 2026-09-09. Since July it has turned each scan into
  one sequential chain: proposal *N+1* has `wait_on=N`. AXE turns that edge into a
  **success-only `%wait`** in the prompt each member runs with. If one member fails, every
  member after it parks forever. The parked members keep the `toobig-` clan "active", and
  that clan blocks every later scan.
- **What it cost:** on 12-16 the first member of a 5-file chain (`toobig-bg`) hit Claude's
  weekly usage limit. None of the 5 files got split, and the routine stayed blocked for **5
  days 6 hours** (12-16 01:17 → 12-21 07:12). Files over 700 lines grew from **5 to 61**.
  Files over the 1000-line hard limit reached master several times, and one of those breaches
  blocked the 0.19.1 release's Master Gate (`sase-20n`).
- **Killing members by hand can't fix it.** The user killed a parked waiter four times. Each
  kill made that waiter the next failed blocker, so the coordinator launched the next member,
  which parked behind it.
- **It is happening again today.** Today's 61-file clan (`toobig-bh`) split 5 files in about
  2.4 hours. Member 6 then failed on an infrastructure error, member 7 parked behind it, and
  after member 7 was killed the coordinator hasn't launched member 8. The most likely reason:
  the coordinator is a 4-hour-old process that can no longer read the agent index after
  today's sase-core bump.
- **Recommendation:** drop the chain. Each scan proposes **one file, the largest first**
  (hard-limit violations first), with no `wait_on`. Run the scan every ~10 minutes behind the
  existing `toobig-` clan guard, and add a per-file retry cooldown. This is a small change in
  `bugyi-chops` plus `sase_athena.yml`, with no sase or sase-core changes. A failure then
  costs one cycle instead of the whole routine. File the platform problems underneath as
  separate sase follow-ups.

## What I examined

- The task note and its clip: "It clearly doesn't seem to be working appropriately or at
  least not the way it used to, since we have so many files that are too big."
- The routine config: `home/dot_config/sase/sase_athena.yml` in chezmoi (`run_every` routine,
  `toobig_split` job, `run_every: 60m`, `inhibit_if: agent_clan: {name_prefix: toobig-}`,
  limits `1000 850 700`, `wait_runners: 5`).
- The chop: `src/bugyi_chops/toobig_split.py` in `gh:bbugyi200/bugyi-chops`. Also its
  README, its tests and its git history.
- The `split_file` macro (`src/sase/macros/split_file.md`) and the `toobig` scanner (strict
  `>` thresholds; `--files-only` lists files over 700).
- AXE run records under `~/.sase/axe/lumberjacks/run_every/chops/toobig_split[sase]/runs/`,
  the typed-admission bundle `~/.sase/typed_launches/axe-chop-20261221T071255_464399/`, the
  members' artifact directories, their output logs and their dismissed bundles.
- The sase docs on `%wait` (`docs/reference/macros/directive-launch.md`) and on typed
  admission, guards and batch recovery for chops
  (`docs/reference/automation/scheduler-jobs.md`). Also the source of
  `launch_admission_runtime.py`, `launch_producer_settlement.py` and
  `chop_proposal_models.py`.
- The master history: I counted files over 700 lines in `src` and `tests` every 6 hours, and
  counted toobig split commits per day.
- Related beads: `sase-20m`, `sase-20n`, `sase-21y`, `sase-1gn`. The decisions roster had
  nothing that directly governs chop waits. Relevant context: `decisions:size-alias-effort-ladder`
  and `decisions:rust-core-required`.

## Evidence

### 1. The backlog grew only while the routine was blocked

Files in `src` and `tests` over 700 lines on master:

| When (EST) | >700 | >850 | >1000 (fails CI) |
| --- | ---: | ---: | ---: |
| Aug 1 → Dec 14, sampled monthly then every 6 h | 0–3 | – | rare |
| 12-15 12:00 | 0 | 0 | 0 |
| 12-16 00:00 | 5 | 0 | 0 |
| 12-17 18:00 | 17 | 2 | 1 |
| 12-18 18:00 | 35 | 10 | 3 |
| 12-19 12:00 | 50 | 13 | 0 |
| 12-20 12:00 | 61 | 18 | 1 |
| 12-21 11:00 (now) | 56 | 17 | 0 |

For months the routine kept the count near zero. Split commits ran at about 1–15 per day
(November average ≈ 5). There were **zero** toobig split commits from 12-14 until today's
five. Inflow also rose during the same window: master took 24–38 commits per day on
12-15 → 12-19, against roughly 2–20 before. So the higher inflow made the backlog grow faster,
but the backlog grew because the routine split nothing for 5 days.

### 2. Timeline of the stall

```
12-15 17:07  scan → 1 file → toobig-bf.test_plan_validate.0 (claude) runs 8h, FAILS: weekly limit
12-16 01:17  scan → 5 files → clan toobig-bg (sequential chain, alphabetical)
   m1 sync_git.0                     @medium→claude/opus  FAILED in ~90s ("You've hit your weekly limit")
   m2 commit_expectation_settlement  admitted 01:19, "Waiting for agents: toobig-bg.sync_git.0" … killed by user 12-16 08:03
   m3 test_settlement_followup       admitted 08:04, parks on m2 (killed)                         … killed 12-18 06:17
   m4 test_commit_expectation_accept admitted 06:19, parks on m3 (killed)                         … killed 12-20 06:58
   m5 test_plan_validate             admitted 12-20 07:00, parks on m4 (killed)                   … killed 12-21 07:12
   → 0 of 5 files split. Scans inhibited ("active agent clan toobig-bg"); last coalesced skip record: skip_count=1413
12-21 07:12  scan → 61 files → clan toobig-bh
   units 1–5 succeed: 17, 17, 18, 47, 39 min (commits 5a6cebd0d1, 02541b8b7a, dae704a32d, 5aeb092e6a, 9430ae78df)
   unit 6 statistics_pane_rendering.py FAILED after 36m: AgentArtifactGroupLookupUnavailable (availability=newer_schema)
   unit 7 admitted 10:12 (journal: waited_outcome "failed" → still "eligible"), parks on unit 6; killed 10:35
   unit 8 never dispatched (still none at 11:10); coordinator pid 3451766 alive since 07:13
```

### 3. Three ways a long chain gets stuck

**(a) The chain is success-gated, but the files don't depend on each other.** The SASE docs
describe this behavior: "A structured proposal `wait_on` becomes both a typed admission-order
edge and, for an admitted Agent unit, a restored named-agent `%wait`." The admission edge lets
the next unit go once its predecessor reaches any terminal state. The coordinator's journal
records unit 6 as `failed` and still marks unit 7 `eligible`. The restored `%wait` is
different: it requires a `done.json` outcome of `"completed"`, and "Nothing expires blocked
waiters automatically." AXE re-links waits around *skipped* or *deduplicated* members, but not
around *failed* ones. So the chop asked for "one at a time, in order" and got "each file only
if every earlier file succeeded."

**(b) Killing members doesn't help.** A killed waiter has no successful outcome either, so it
becomes the next blocker. The coordinator then launches the next member, which parks behind
it. The docs say only killing the **clan container** cancels the batch's remaining launches;
"Killing one member does not cancel the batch." The four kills on toobig-bg each used up one
file.

**(c) A long chain outlives the code it started with.** A 61-member chain at about 28 minutes
per member runs for roughly 30 hours, and its admission coordinator stays alive the whole
time. Master took 11–38 commits per day this week, including sase-core pin bumps (10:27–10:28
today) and a tool reinstall (10:36). `named_agent_settlement()` treats
`IndexLookupUnavailable` as "not settled, ask again next poll". So a coordinator loaded with
old code and facing a newer index schema keeps polling and never advances. That matches what
I saw: unit 6 died at 10:12 on `availability=newer_schema`, and unit 8 hadn't been dispatched
35 minutes after unit 7's kill. I didn't confirm this from inside the process, so treat (c) as
likely, not proven.

### 4. Smaller defects in the chop

1. **Order ignores severity.** Proposals are emitted in toobig's path-sorted order: all of
   `src/` alphabetically, then `tests/`. In today's batch the 965-line file was 6th and the
   964-line `tests/test_bead/test_task_image_import.py` was **47th**, behind dozens of
   700–760-line files. A file over 1000 lines in `tests/` would fail CI while it waits a day.
   The report and clan summary sort by size, which makes it look as if the queue is
   prioritized when it isn't.
2. **The floor check is inconsistent.** `%if` admits files with `>= 700` lines, but toobig
   only lists files with `> 700`. The only effect is that a file that shrinks to exactly 700
   while queued still gets an agent.
3. **The chop's tests are broken.** `sase-1gn` (READY since 2026-10-05): four
   `test_toobig_split.py` tests fail on a clean master. They monkeypatch a removed sase
   internal and assert an old wait-runner prompt shape. `pyproject.toml` pins
   `sase>=0.17,<0.18` while athena runs 0.19.0. Nothing would catch a regression in this
   change.
4. **Splits leave lint behind.** `sase-21y`: today's splits left unused-public helpers, which
   breaks `just _lint-symvision` for everyone after them. The probable reason is that symvision
   needs `sase-bob` open, so the split agent's own symvision run failed early and the leftover
   went unnoticed. This is outside the routine itself, but each bad split costs the next agent
   time.
5. **`sase-20m` probably misreads the stall.** It says a toobig-bg waiter is "blocked on a
   dismissed completed predecessor." The artifacts show that predecessor never ran: it was a
   killed waiter with no `done.json`, all the way back to m1's quota failure. The bead can be
   re-pointed at mechanism (a).

### 5. Why it "used to work"

The design has been the same since July. It held up because scans ran hourly, so chains were
short (usually 1–5 files), and members rarely failed. Two things lined up this week: a member
failed on a provider quota, and commit volume roughly doubled. Then the long-standing flaw
showed. The user is right that the routine isn't working as it used to. The fix is still a
design change, not a regression revert.

## Critique of the plan

Fixing the routine is the right priority. Its stall directly caused CI failures on master and
a blocked release. "Fix" should mean **taking the chain out**, not adding ways to recover from
it. Fixes I considered and rejected:

- **Auto-expire parked waiters, or add a staleness timeout to the inhibit guard.** This still
  wastes a cycle per failure, still runs 30-hour batches across live updates, and doesn't fix
  the ordering.
- **Add an order-only wait to sase and keep the 61-file chain.** This is the right platform
  feature, but it spans sase (and possibly sase-core wire types), a release, and a bump of the
  `bugyi-chops` pin. The batch would still be a stale snapshot for a day or more. Use it later
  for small chains if it's ever needed.
- **Parallel batches (top K, no `wait_on`).** More throughput than the routine needs (see
  below), more host load (each split runs `sase tool run check`), and more risk of concurrent
  splits colliding on shared test helpers.

The glossary defines a job as "one short, script-only unit of scheduler automation." A job
that emits one proposal per scan fits that definition; a 30-hour chain doesn't.

**Throughput check.** Successful splits averaged about 28 minutes. One at a time, with about 5
minutes of scan and idle per cycle, that's roughly 40 files per day. Inflow is about 5 per day
normally and about 11 per day at this week's peak. One-at-a-time drains today's 56 files in
about 1.5–2 days and then keeps the count near zero. Parallelism isn't needed.

### Requirement adjustments (my additions)

1. **No single failure may stall the routine for more than one cycle.** Success test: a member
   that fails, is killed, or hits a quota error is followed by the next file within about
   `run_every`, with no human action.
2. **Process files over the hard limit (>1000) first, then by descending line count.** They
   fail CI, so they should never wait behind 700-line files.
3. **No job run should take longer than one agent.** One proposal per scan means no
   long-lived coordinators to break across live updates.
4. **Don't retry a file that keeps failing in a tight loop.** A file that fails repeatedly
   shouldn't hold up the rest.
5. **Repair the chop's test suite (`sase-1gn`) as part of this work.** Otherwise the change has
   no safety net.
6. **Out of scope, unchanged:** the 700/850/1000 thresholds, the 500-line split target, and
   keeping `toobig` out of `just check`. A diff-scoped hard-limit check in `just check` is a
   reasonable separate idea (breaches reached master three times this week), but it would make
   unrelated feature agents split files, so it needs its own decision.

## Recommended solution

### Step 0: clear today's stuck batch (manual, now)

Today's `toobig-bh` batch won't recover on its own. It holds a pending batch, which blocks new
scans, and its coordinator is probably reading the index with stale code. In the TUI, **kill
the `toobig-bh` clan container**, not individual members; that cancels the remaining 54 launch
intents. Confirm that coordinator pid 3451766 exits, and stop it if it doesn't. Do this
whether or not the fix below has landed. Without the fix, the next scan will start another
long chain that will get stuck the same way.

### Step 1: `bugyi-chops` change (`src/bugyi_chops/toobig_split.py`)

- **Remove the chain.** Drop `wait_on=prior_id` and the `prior_id` bookkeeping.
- **Order by priority:** sort entries by `(line_count is None, -line_count, path)`. Hard-limit
  violations come first automatically because they are the largest.
- **Cap proposals per scan** with a new var `max_proposals` (default `1`, env
  `SASE_TOOBIG_SPLIT_MAX_PROPOSALS`). Values above 1 run in parallel; there is never a wait
  edge.
- **Add a per-file retry cooldown.** Keep a small JSON state file keyed by
  `(path, sha256 of the file's bytes)`, for example
  `${XDG_STATE_HOME:-~/.local/state}/bugyi-chops/toobig_split/<project>.json`. Record a
  timestamp each time a file is proposed. Skip a file with ≥2 proposals in the last 24 h. If
  every candidate is cooling down, fall back to the plain priority order. The proposal time is
  enough; the chop doesn't need to know outcomes. A successful split drops the file below the
  floor, and any edit changes the hash and resets the budget. Transient failures (quota,
  infra) still get retried on the next scan. Because `@medium` spans several providers
  (`decisions:size-alias-effort-ladder`), the retry often lands on a different provider.
- **Make the `%if` floor `> floor`**, to match toobig.
- **Keep the backlog visible:** the clan summary header becomes, for example,
  `◆ TOOBIG SPLIT · 1 OF 56 FILES` and still lists the top 10 by size. Each scan is a
  one-member `toobig-@` clan, so the existing inhibit guard and TUI grouping keep working.
- **Update the README:** remove "sequential"/"`wait_on` pointing to the prior file" and
  describe one-per-scan.
- **Tests:** fix the four `sase-1gn` failures and move the pin to the current sase series.
  Add tests for: no proposal carries `wait_on`; a violation sorts first; `max_proposals` is
  honored; a cooling-down file is skipped, with fallback when all are cooling; the `%if` uses
  strict `>`; the summary shows backlog and selection counts.

### Step 2: chezmoi config change (`home/dot_config/sase/sase_athena.yml`)

```yaml
toobig_split:
  script: bugyi_chop_toobig_split
  run_every: 10m            # was 60m; guard skips don't consume cadence
  inhibit_if:
    agent_clan: { name_prefix: toobig- }
  for_each: { source: projects, names: [sase] }
  vars:
    trees: [src, tests]
    limits: ["1000", "850", "700"]
    max_proposals: 1
```

Rewrite the job and routine `description` text. The current text promises "a sequential clan
of `%auto #split_file:<path>` proposals". The new text should say "one largest-first file per
scan". Then run the config/description lints. The scan costs about 40–60 seconds of script
time and only runs when no `toobig-` agent is active.

### Step 3: rollout check

After step 0, run `sase axe job run` once (dry run first) to confirm one proposal with no
`wait_on`, carrying the largest file. For the next day, check the success test from
adjustment 1, and check that the >700 count trends down at about 30 or more files per day.

### Follow-ups (sase platform, separate from this task)

I didn't file these as beads, to avoid four swarm researchers filing duplicates. The lead
should file them after running `/sase_new_task`.

1. **Fail fast on success-gated waits that can no longer succeed** (P1, bug). When a
   typed-admission unit's restored `%wait` names a predecessor that already settled
   unsuccessfully, AXE should record that unit as skipped with reason `dependency_failed`
   (and do the same for its dependents) instead of launching a waiter that will never run.
   Optionally, add an order-only proposal wait mode for chops that want "after" semantics.
   This probably touches wait-resolution wire types; check the `rust-core-required` boundary.
   Re-point `sase-20m` here.
2. **Coordinators must survive agent-index schema bumps** (P1, bug). Today a long-lived
   coordinator fails closed without any notice when the index schema moves past its code.
   Either re-exec when the code identity changes, or surface a notification and bound the
   coordinator's lifetime. The same fault is the likely cause of unit 6's failure.
3. **Kill UX for parked chain members** (P2). The `wait_checks` "Expire waiters" action and
   the kill flow should offer "cancel the rest of this AXE batch", or at least point to the
   clan-container kill. Killing one member only moves the block to the next one.
4. **`refresh_docs` has the same hazard** (P3, check). Its update → polish pair uses
   `wait_on`. `refresh_docs[cash]` runs stayed `launched` for up to about 41 hours after an
   update failed, which fits the same mechanism with a 2-member blast radius. That's correct
   success semantics there, but it should fail fast once item 1 lands.
5. **Split quality** (P3). Make the `split_file` macro's symvision step reliable (open
   `sase-bob` first, or make symvision not need it), so splits stop leaving `sase-21y`-style
   unused-public helpers behind.

## Uncertainties

- Mechanism (c), the coordinator stuck on a newer index schema, is inferred from timing and
  code paths, not from inside the process.
- Agent durations come from one morning (n = 5 successes). Throughput could be about half of
  my estimate and still comfortably beat inflow.
- I didn't check whether `@medium` selection avoids providers with an exhausted usage window.
  The one-per-scan design doesn't depend on it.
