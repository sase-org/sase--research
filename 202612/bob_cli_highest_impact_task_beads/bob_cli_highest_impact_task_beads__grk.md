# Highest-impact bob-cli task beads for a sequential fix epic

**Date:** 2026-12-16
**Researcher:** grk (`research.6x.grk`)
**Question:** Which ready bob-cli task beads should this round fix, in what order, and how should a sequential epic plus lander close them?
**Store:** bob-cli beads sidecar (`issue_prefix: bob-cli`, 4680 issues). Inventory taken 2026-12-16 from `sase bead` against that store.
**Code base:** bob-cli master `93eeda0d` (`fix(snapshots): steady the queued-names lock test and retire stale phase allowances`).

---

## Recommendation

Work **six ready bug beads** this round, one sequential epic phase each, in this order:

| Rank | Bead | Size | Why it is first |
| --- | --- | --- | --- |
| 1 | `bob-cli-xa` | medium | Direct cancel still deletes authored notes under a Pomodoro link. Silent data loss. Contradicts `decisions:consumption-keeps-notes-and-recorded-time`. |
| 2 | `bob-cli-xb` | small | Same `prune.rs`. Cancel of one of two links on a line turns `- [[a]], [[b]]` into `-, [[b]]`, so the surviving live link stops counting. |
| 3 | `bob-cli-xc` | small | Unattended `bob task reconcile` deletes indented paragraphs under a blocked or canceled link. |
| 4 | `bob-cli-xd` | small | Same planner. Reconcile deletes a prose line whose completed-task link is a duplicate, and can delete the Pomodoro that held it. |
| 5 | `bob-cli-xe` | small | One Work Log row with a multi-byte italic lead panics `bob periods brief` (exit 101). Confirmed on `93eeda0d`. |
| 6 | `bob-cli-ye` | small | Same-note Task Split always rolls back. The daily split gesture does nothing but show an error notice. |

The planner should create **one epic with six sequential phases** (phase *n+1* starts only after phase *n* lands). The lander verifies each fix on a scratch vault or the named fixture, then **closes the original task bead** (`sase bead close <id> --note "…"`), then closes the phase. Do not close the parent epic from a phase worker.

Six is the right size: all six are already reproduced, unblocked, small or medium, independent of the running snapshots epic `bob-cli-z0`, and they form two tight file clusters plus two isolated crashes of a daily command or gesture. Adding a seventh (close-field twins, vault gitignore, or CARGO_TARGET_DIR poison) either needs a semantics decision, a coordinated three-host vault operation, or a bob-plugins-only docs-check change that can wait one round.

---

## Ranked work list (this round)

### 1. `bob-cli-xa` — Canceling a task deletes authored notes under its Pomodoro link

- **Type / size / status:** bug / medium / ready, unblocked.
- **Impact:** A Task Card cancel, cancel-label relate, or project cancel drops notes the user wrote under the dedicated Pomodoro link. `bob task reconcile` on the same shape **keeps** those notes (`bob-cli-v8`, `c137627b`). The two paths disagree about the same bullet.
- **Governing decision:** `decisions:consumption-keeps-notes-and-recorded-time` — a consumed link-only bullet with authored child notes keeps the notes and replaces the link with the task's clean display text. `decisions:task-block-anatomy` — those children are note bullets.
- **Still true on `93eeda0d`:** `prune_daily` in `src/native/task_cancel/prune.rs` extends `deleted_lines` over `bullet_line..subtree_end` for every dedicated match (lines 156–168). Callers: `task_cancel/mod.rs`, `project_cancel/cascade.rs`. Epic `bob-cli-x9` left this out on purpose (`direct_cancel_notes = no`); this task is the follow-up.
- **Fix already specified:** give the two cancel callers the keep-notes rule reconcile uses; add vectors to `tests/fixtures/task_cancel/vectors.json` and the bob-plugins copy; pass `keepNotes` at the plugin cancel sites. Leave `task_merge/plan.rs` alone. Deferral keep-notes is a separate decision.
- **Verify:** scratch vault with `- [ ] Later` / `  - [[tasks#^alpha]]` / `    - my authored note`; `bob task relate -o -l "duplicate of" -t tasks:gamma tasks:alpha`; the note remains. Reconcile on the same shape still keeps it.

### 2. `bob-cli-xb` — Cancel prune turns `- [[a]], [[b]]` into `-, [[b]]`

- **Type / size / status:** bug / small / ready. Related to `bob-cli-xa` (same file and vectors).
- **Impact:** The line stops being a list item. The surviving live link no longer counts toward Next or In Progress. The note renders as a stray paragraph.
- **Still true on `93eeda0d`:** `remove_token_and_normalize_gap` (`prune.rs:305`) does `prefix.trim_end()` whenever the character before the removed token is whitespace. That whitespace is the list marker's own space. Reconcile's `link_removal` in `structure.rs` does not have this defect.
- **Why after `xa`:** both edit `prune.rs` and the shared cancel vectors. Sequential avoids a merge fight. `xa` first because data loss outranks a broken list marker.
- **Verify:** day line `  - [[tasks#^alpha]], [[tasks#^beta]]` under an open Pomodoro; cancel alpha; the line remains `  - [[tasks#^beta]]`.

### 3. `bob-cli-xc` — Reconcile deletes indented paragraphs under a blocked or canceled task link

- **Type / size / status:** bug / small / ready. Related to `xa` (what counts as an authored note) and `xd` (same `plan_structural_changes`).
- **Impact:** Unattended. The keep-notes rule counts only child **list items**, so a continuation paragraph indented under the link is deleted with the bullet. A recovery copy exists under the bob state directory; the user never sees the loss.
- **Governing decision:** `decisions:consumption-keeps-notes-and-recorded-time` again. An indented nonblank line is authored note content even when it is not a list item.
- **Fix already specified:** treat any nonblank indented line the pass would otherwise delete as an authored note, in both the canceled-link pass and blocked-link consumption. Keep the removal when only blank lines remain. Update `docs/task-status-hooks.md`.
- **Verify:** `- [-] #task Gone ^gone` with `  - [[tasks#^gone]]` then `    a paragraph I wrote under it`; `bob task reconcile` keeps the paragraph. Control: `    - a note` already kept.

### 4. `bob-cli-xd` — Reconcile deletes a prose line when its completed-task link is a duplicate

- **Type / size / status:** bug / small / ready. Related to `xc` (same planner; fixes can collide).
- **Impact:** Unattended. At `e697024a` the lander saw reconcile report `removed duplicate task-link lines` for `  - wrote it up in [[tasks#^done]]`, delete that line, then remove the emptied Later Pomodoro.
- **Still true on `93eeda0d`:** `plan_structural_changes` still deletes a childless completed-link bullet when every link is already in the destination (`structure.rs:304–327`). The dedicated-or-not-canceled guard is there; the missing test is "the bullet has other text."
- **Fix already specified:** delete the duplicate only when the bullet is a dedicated link. Check `plan_duplicate_line_removals` for the same gap.
- **Why after `xc`:** both change `structure.rs`. Sequential. `xc` first because blocked/canceled consumption is the keep-notes rule; dedupe is the next hole in the same function.
- **Verify:** open Current holds `  - ~~[[tasks#^done]]~~`; open Later holds `  - wrote it up in [[tasks#^done]]`; reconcile keeps the Later line and the Later Pomodoro.

### 5. `bob-cli-xe` — `bob periods brief` panics on a Work Log row whose italic lead has an early multi-byte character

- **Type / size / status:** bug / small / ready.
- **Impact:** One ordinary vault row makes every brief that reads it crash with no output (`end byte index 4 is not a char boundary`, exit 101). Morning GTD review of a week that contains that row is dead.
- **Governing decision:** `decisions:task-log-entries-are-stamped-at-write` — Work Log rows lead with a `YYYY-MM-DD HH:MM` stamp; readers must parse stamps, not slice bytes. Rotten Log already uses `parse_task_log_stamp`.
- **Still true on `93eeda0d`:** `dated_entry_text` in `src/native/periods/brief.rs:2107` does `stamp[..4]` before any char-boundary check:

  ```rust
  if stamp.len() < 10
      || !stamp[..4].chars().all(|ch| ch.is_ascii_digit())
      || stamp[..4].parse::<i32>().is_err()
  ```

  Repro italic `*the—italic lead*` puts U+2014 on byte 4 of the stamp slice.
- **Fix already specified:** parse with `parse_task_log_stamp` (`src/native/task_log_stamp.rs`); treat anything else as undated text. Unit test with an em dash and an emoji in the first four bytes. Scan the same file for other byte slices of stamps.
- **Independent of 1–4.** Place after the note-loss cluster so the lander is not mixing prune/structure diffs with a periods panic.
- **Verify:** one-note vault, Work Log row `- *the—italic lead* then prose`; `bob periods brief 2026-W29 -f json` exits 0 and prints JSON.

### 6. `bob-cli-ye` — Same-note Task Split always rolls back

- **Type / size / status:** bug / small / ready.
- **Impact:** Every same-note Task Split in Obsidian restores the source and shows "Split task anchor could not be resolved; the split was rolled back." The gesture cannot land.
- **Root cause (bob-plugins):** `applyTaskSplitSameNote` takes `stagedTaskText` from `taskSplitLines(after)`, which keeps each line's trailing `\n`. `getTrailingBlockId` does not allow that newline, so the anchor is null. Unchanged since `0e8c70b7f` (2026-11-25). Confirmed by the `bob-cli-y6.11.1` lander at bob-plugins `be303867`, and on clean base `0e1378b8`.
- **Fix already specified:** strip the ending (`taskSplitStripEnding`) before the block-ID lookup and the identity text; add a gesture test through a settled write; confirm live in Obsidian.
- **Repo:** linked `bob-plugins` (navigation-hotkeys `653-plugin-task-split.js` and `256-task-split-plan.js`). The bob-cli lander still closes `bob-cli-ye`.
- **Verify:** split a bullet into a task in the same note; the new `#task` line stays; no rollback notice.

---

## Sequential epic shape

```mermaid
---
title: "In what order should the sequential epic land these six beads?"
accTitle: "Sequential bob-cli bug-fix epic"
accDescr: "Six phases run one after another. Cancel prune first, then reconcile structure, then the periods panic, then Task Split. The lander verifies each fix and closes the original task bead."
config:
  flowchart:
    rankSpacing: 14
    nodeSpacing: 18
    wrappingWidth: 220
---
flowchart TD
  P1["`**Phase 1 · bob-cli-xa**<br/>Keep notes on direct cancel`"]
  P2["`**Phase 2 · bob-cli-xb**<br/>Do not trim the list marker`"]
  P3["`**Phase 3 · bob-cli-xc**<br/>Keep indented paragraphs`"]
  P4["`**Phase 4 · bob-cli-xd**<br/>Keep prose on duplicate links`"]
  P5["`**Phase 5 · bob-cli-xe**<br/>Parse Work Log stamps`"]
  P6["`**Phase 6 · bob-cli-ye**<br/>Same-note split lands`"]
  LAND["`**Lander**<br/>Verify each fix, close the six task beads`"]
  P1 ==>|"same prune.rs"| P2
  P2 ==> P3
  P3 ==>|"same structure.rs"| P4
  P4 ==> P5
  P5 ==> P6
  P6 ==> LAND
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class P1,P2,P3,P4,P5,P6 focus
  class LAND outcome
```

**Caption:** Work the cancel-prune pair, then the reconcile-structure pair, then the two isolated daily-tool failures. Each arrow is "phase N closed and verified before phase N+1 starts."

### Planner obligations

- Cite `decisions:consumption-keeps-notes-and-recorded-time`, `decisions:task-block-anatomy`, and `decisions:task-log-entries-are-stamped-at-write` on the epic plan. Cite `decisions:bob-cli-releases-ride-a-daily-train` for the lander's CI-on-exact-SHA closeout. Do not bump `Cargo.toml` or `CHANGELOG.md`.
- One phase per ranked bead. Phase descriptions must start with the phase slug and `: ` (beads memory). Example: `keep-cancel-notes: give direct cancel the reconcile keep-notes rule for authored children under a dedicated Pomodoro link (bob-cli-xa).`
- Sequential `phases:` order is the work order. Do not fan out. `xa` before `xb`; `xc` before `xd`.
- Link each phase to its source task bead (`sase artifact link add bead:<phase> related bead:bob-cli-xa "…"`). Do not close or snooze the six task beads at plan time.
- Size the epic as six small/medium phases. Default work model `@medium` is enough; `xa` may use `@medium`, the rest `@small`.
- Stay off epic `bob-cli-z0` (Universal note snapshots, owned and running). Do not pick the 2026-12-16 snapshot/prose beads (`bob-cli-zz`, `zy`, `101`, `103`, `zs`, `zn`, `zo`, `zp`).
- `bob-plugins` is in play for `xa` (keepNotes + vectors) and `ye` (split). Open it with `sase repo open bob-plugins`.

### Lander obligations

- After each phase, re-run that phase's Verify recipe above. Close the **task bead** with `sase bead close bob-cli-<id> --note "<what you verified>"` only when that recipe holds on the landed SHA. Then close the phase.
- Closing does not cascade. Unclosed descendants block a parent close. Never close the parent epic from a phase worker.
- Re-check `just check` on the exact SHA before calling the epic done (`decisions:bob-cli-releases-ride-a-daily-train`). Agents mark CLI/JSON contract breaks with `!`.
- If a phase finds the defect already gone, close the task bead as `done` with the proving SHA; do not invent extra scope.
- Proposed follow-ups from phase workers stay as `PROPOSED FOLLOW-UP:` notes on the phase bead. The lander files new task beads only through `/sase_new_task`.

---

## Why these six, and why not the rest

### Selection rule

Rank ready **bugs** that (1) lose user bytes, crash a daily command, or disable a daily gesture, (2) still reproduce on `93eeda0d` or have a lander reproduction plus code still matching the write-up, (3) are unblocked and not owned by a live epic, (4) are small or medium enough for one sequential phase. Corroboration (`+1`) is a tie-break, not the primary sort: the highest-`+1` ready beads in this store are flakes and already-fixed clippy, which do not move Bob's daily vault.

### Inventory (2026-12-16)

| Slice | Count |
| --- | --- |
| Total beads | 4680 |
| Ready tasks | 483 (482 unblocked per `sase bead ready`) |
| Ready by type | feature 212, bug 152, ci 40, flake 39, memory 39, untyped 1 |
| Ready by size | small 194, large 168, medium 110, xsmall 11 |
| In-progress **tasks** | 0 |
| In-progress **epics** | 16 (5 zombies with every descendant closed, 1 owned: `bob-cli-z0`) |
| Open (draft) tasks | 1 (`bob-cli-hh`) |
| Snoozed tasks | 15, all features with a wait-and-see clock |
| Ready with `+1 ≥ 1` | 73; max is `bob-cli-3w` flake at +36 |

There is no in-progress task worker to collide with. The 16 live epics are almost all stale; `bob-cli-z0` is the one actually running.

### GitHub CI (context for CI beads)

Latest **successful** master CI: SHA `02f9dc36`, 2026-12-16T04:35Z. Current master `93eeda0d` was still queued at research time. The daily train is not currently stuck on a red `just check`. High-`+1` CI beads whose notes already say "looks fixed" are close-candidates, not this epic's work.

### Next round (do not put in this epic)

| Bead | Type | Why it waits |
| --- | --- | --- |
| `bob-cli-yk` | bug / small | Done over an unclosed `[cancelled::` drops the new completion date **and authored text**. Real, but rarer than cancel/reconcile note loss. Pair with `yl`. |
| `bob-cli-yl` | bug / medium | Cancelled Done lines keep stale `[completion::]`. Needs an explicit Cancel-clears-completion decision (linked `bob-cli-yu`). |
| `bob-cli-wx` | bug / small / +2 | bob-plugins `docs-check.sh` inherits `CARGO_TARGET_DIR`, so a cache clone of master poisons the caller's `bob` binary. Two independent agent reproductions. Developer-integrity, not vault-byte loss. Related `bob-cli-zw` (concurrent cache race). |
| `bob-cli-y4` | bug / medium | Plugin-run bob commands still `fs::read_to_string` a note while Obsidian has emptied it (`props/cli.rs:756` on `93eeda0d`). Fails loud and writes nothing. Helper `saved_note` exists; wiring the rest is medium and overlaps `z0`'s snapshot reads. |
| `bob-cli-cd` | bug / small / +5 ↺ | Vault `.gitignore` still omits `.obsidian/plugins/bob-emoji/` after bob-articles was fixed. Five +1s through 2026-12-01. This is a **coordinated three-host `git rm --cached`**, not a bob-cli code change. Wrong vehicle for a sequential code epic. |
| `bob-cli-ew` | bug / small / +3 | chezmoi gcal writer host label. Config/host, not bob-cli Rust. |
| `bob-cli-yh` | bug / large | Lifecycle settle after capture/relate cancel of a `^prj` leaves cascaded residents ungrouped. Large; not a one-phase fix. |
| `bob-cli-xz` | bug / medium | Single-record `bob records update` `inverse_ops` refuse on replay (empty string / invalid choice). Undo fails; the forward edit is safe. |
| `bob-cli-tp` | bug / small | Mac Capture never shows the Gap Note card (`CaptureGapNoteBead` requires `running`, which bob omits). Thin-client (`decisions:mac-capture-is-a-thin-client`): bob-cli JSON first, then the app. |
| `bob-cli-hh` | bug / medium / **open** | Mac Capture numeric close lists. Still a draft. Do not put an `open` bead in a ready epic. |

### Close after a re-check (not this epic's implementation work)

These ready CI beads have lander notes that they already passed on later SHAs. A lander or a tiny hygiene pass should re-check and `sase bead close` them. Putting them in the sequential epic would send a phase worker to "fix" green lint.

- `bob-cli-tf` (+6, clippy `collapsible_if` in `clip_placement.rs` / `pomodoro_close.rs`): notes #1–#4 from `bob-cli-tv`, `tu`, `ts`, `x9` say `48400385` collapsed the sites and later lint jobs passed (including `e697024a` run 49048423670).
- `bob-cli-ss` (unused capture-language code): notes #1–#2 say `79633645` and `bob-cli-sr.5.1` removed the diagnostics; lint passed on `e697024a`.

### Explicitly out of scope this round

- **152 other ready bugs**, including the 2026-12-16 snapshot/prose cluster owned by running epic `bob-cli-z0`.
- **212 ready features.** A sequential bug epic is the wrong queue.
- **39 flakes** (including `bob-cli-3w` at +36). Master CI was green this morning; flakes are a different epic.
- **Zombie epics** (`bob-cli-28`, `66`, `87`, `9k.8`, `d2`): all descendants closed, recovery eligible via `sase bead work <id>`. Tracker hygiene, not task-bead fixes. Do not mix lander-recovery into this bug epic.

---

## Governing decisions

Read before the planner writes the epic (bob-cli `roster:decisions`, 2026-12-16):

- `decisions:consumption-keeps-notes-and-recorded-time` — keep authored notes when a Pomodoro Task Link is consumed; only-emptied cleanup; identity by `(path, block id)`. Directly requires `xa`/`xc`/`xd` to match capture and reconcile.
- `decisions:task-block-anatomy` — note bullets are the authored-prose role; writers carry notes byte for byte across split/merge/move. `ye` is a split writer that currently carries nothing because it rolls back.
- `decisions:task-log-entries-are-stamped-at-write` — Work Log stamps are parsed, not sliced. `xe`.
- `decisions:bob-cli-releases-ride-a-daily-train` — ship only after full CI on the exact SHA; never edit version or changelog; `!` on contract breaks. Lander closeout.
- `decisions:mac-capture-is-a-thin-client` — why `tp`/`hh` wait: grammar and JSON in bob-cli first.
- `decisions:release-bumps-merge-back` — partly supersedes the train's fast-forward-only cost; still no agent-authored version bump.

---

## Sources

- `sase bead stats`, `sase bead ready`, `sase bead list --type task --status ready --format json --limit 0`, `sase bead list --type plan --tier epic --status in_progress`, `sase bead zombies` against the bob-cli store (2026-12-16).
- Audited `sase bead read` of `bob-cli-xa`, `xb`, `xc`, `xd`, `xe`, `ye`, `yk`, `yl`, `y4`, `wx`, `cd`, `ew`, `tf`, `ss`, `hh`, `tp`, `yh`, `xz`.
- bob-cli checkout `93eeda0d`: `src/native/task_cancel/prune.rs` (`prune_daily` subtree delete, `remove_token_and_normalize_gap`), `src/native/task_status_hooks/structure.rs` (`plan_structural_changes` completed-link dedupe), `src/native/periods/brief.rs` (`dated_entry_text` `stamp[..4]`), `src/native/props/cli.rs:756` (`fs::read_to_string` on update).
- `gh run list` on `bobs-org/bob-cli`: last green master CI `02f9dc36` (2026-12-16); `93eeda0d` queued.
- Audited bob-cli memory: `sase_beads.md` (via host project), `sase_sizes.md`, `roster:decisions`, and the decision strands named above.

---

## What the lead should take from this report

1. **This round = six sequential phases on `xa → xb → xc → xd → xe → ye`.** Lander verifies and closes those six task beads.
2. **Do not spend this epic on high-`+1` flakes or on CI beads whose notes already claim a green lint job.**
3. **Do not touch the snapshots epic's beads while `bob-cli-z0` is running.**
4. **Next round after this lands:** `yk`+`yl` (close-field twins, `yl` needs a decision), then `wx` (wrong-binary tests), then `y4` (empty-read) if `z0` has not already wired `saved_note` through the remaining single-note commands.
5. **Separate hygiene, not this epic:** close `tf`/`ss` after a lint re-check; recover or close the five zombie epics; keep `bob-cli-cd` as a gated vault operation.
