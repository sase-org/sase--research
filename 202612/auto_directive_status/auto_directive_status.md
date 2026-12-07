# `%auto` on Dec 7: the safety half shipped, the "more powerful" half never started

> **Research query:** Help me understand the current state of our attempts to improve the
> `%auto` directive. Context:
> `research:202610/auto_directive_autonomy_policy/auto_directive_autonomy_policy.md`.

![Roadmap status: P0 "Truthful %auto" (sase-1id) and E1 "One autonomy record" (sase-1ip) shipped Oct 8–10; three later reversals by you (workers launch epics, agents are not told, questions always wait) amended them; E2, E3, E4 and E5 have not started](figure.png)

_P0 and E1 shipped in three days. Three later decisions of yours rewrote parts of them, and
none of E2–E5 has started._

## Bottom line

- **The safety work is done.** Two epics shipped on Oct 8–10: P0 "Truthful `%auto`"
  (`sase-1id`, 6 phases) and E1 "One autonomy record" (`sase-1ip`, 7 phases).
  - `%auto` no longer fails open.
  - The `A` toggle now does what it shows.
  - Every automatic gate decision now comes from one Rust `evaluate()` over a single
    per-agent record.
  - `sase autonomy explain | log | list | show` shows exactly why each decision happened.
- **After that, you narrowed `%auto` three times.** Epic workers launch nested epics by
  default (Oct 9). Agents are never told their autonomy (Oct 10). `%auto` never answers
  questions (Oct 24).
- **The "make it much more powerful" half never started.** E2 (pause brake and alerts)
  and E3 (named profiles such as `overnight`, and `%auto(q=ask)`) have no beads. `%auto`
  has four built-in profiles and no config profiles. Any other spelling is a launch error.
- **Usage changed under the plan.** `%auto` appeared in **76%** of the prompts you typed in
  early October, but only about **2%** in November. It is now almost entirely an
  epic-worker setting: **74%** of automatic decisions since Oct 9 came from epic phase or
  land workers. The October premise, that `%auto` is "the main way to tune permissions",
  no longer describes how you work.
- **One roadmap trigger has fired.** The roadmap said to act if worker-launched epics
  chain "more than about two deep". **17 root epics did, the deepest to 16 levels.**
- **Recommendation:** [drop E3 as scoped, bound nested-epic depth, and close the small
  leftovers](#what-i-would-do-next).

## What `%auto` does today

I checked each row on Dec 7 with `sase autonomy explain -p '<prompt>'`.

| You write | Tale plan | Epic plan | Question |
| --- | --- | --- | --- |
| no `%auto` | ✋ waits | ✋ waits | ✋ waits |
| `%auto`, `%a`, `%auto+` (profile `standard`) | ✅ approve + archive | ✅ approve + launch the epic's agents | ✋ waits |
| `%auto:tale`, `%auto:plan` | ✅ approve + archive | ✋ waits | ✋ waits |
| `%auto:epic` | ✋ waits | ✅ approve + launch the epic's agents | ✋ waits |
| `%auto:manual`, `%auto:off` | ✋ waits | ✋ waits | ✋ waits |
| `%auto:overnight`, `%auto(q=ask)`, anything else | ⛔ launch error: "parenthesized arguments are not supported yet" / "unknown auto mode" | | |
| epic phase or land worker (set by `autonomy.roles`, default `standard`) | ✅ approve + archive | ✅ approve + launch the epic's agents | ✋ waits |

Every inspect view ends with "Covers host checkpoints only · the agent's shell is not
restricted". That is the coverage line the October report asked for. `%auto` decides who
answers a gate. It still does not limit what an agent can do.

## Scorecard against the October report

| # | October defect | Status | How it was resolved |
| --- | --- | --- | --- |
| D1 | `%auto(...)` failed open, granting full automation | ✅ Fixed | Fail-closed grammar in Python, Rust, and the LSP (`sase-1id.1`; closed `sase-1hg`) |
| D2 | `%auto:off` turned auto **on** | ✅ Fixed | `:off` and `:manual` now mean Manual |
| D3 | Bare `%auto` archived tales because of a UI default | ✅ Root cause fixed | The behavior stays, now named `approve_archive` and chosen by explicit option IDs, not by `default_selected` (`sase-1ip.6`) |
| D4 | `:tale`/`:epic` auto-answered questions | ✅ No longer applies | No profile answers questions (Oct 24) |
| D5 | Turning `A` off did not stick | ✅ Fixed | The live record is the only source; the env snapshot was retired (`sase-1id.2`, closed `sase-15s`; legacy readers retired in `sase-1j0`) |
| D6 | Inheritance worked differently on each path | 🟡 Mostly fixed | Every successor inherits structurally (`sase-1ip.5`). Manual `,x` and `sase agent restart` still use the original prompt (`sase-1jh`). The `%queue` half is still open (`sase-11g`) |
| D7 | Epic workers had a literal `%auto` in code | ↩️ Moved to config; default kept | `autonomy.roles`, default `standard`. You chose to let workers launch nested epics |
| D8 | Questions were answered blind | ✅ No longer applies | Questions always wait |

**Requirements (R1–R11):**

- **Done:** autonomy policy, not permissions, with a coverage line (R1); explicit option
  IDs (R2); fail closed at launch (R5); config roles for workers (R6); one record, read
  live, one inheritance rule (R7); Rust core owns it (R10); sudo, custom, and launch gates
  never auto-resolve (R11).
- **Partly done:** visibility (R9). CLI `explain`, `log`, and `show` and the agent-list
  column shipped. E2's TUI profile chip, alerts, and Telegram surfaces did not.
- **Reversed by you:** agent awareness (R8).
- **Not started:** named config profiles (R3) and inline overrides (R4). Rollout phases
  P3–P5 (bounded launch delegation, standing approvals, hard permissions) also have not
  started.

## What the data shows since E1

### You stopped typing `%auto`

![Weekly share of typed prompts containing %auto: 76% the week of Sep 28, 68% Oct 5, 26% Oct 12, 22% Oct 19, 5% Oct 26, then 0–4% through November](fig_typed_auto_share.png)

The drop started the week after E1 landed, before the question reversal. The data does
not show why. One likely cause: Plan Decisions (`sase-1hi`) gave plan review real choices
to make, and a `%auto` approval silently accepts every default.

<details><summary>Data table</summary>

| Week of | Sep 28* | Oct 5 | Oct 12 | Oct 19 | Oct 26 | Nov 2 | Nov 9 | Nov 16 | Nov 23 | Nov 30 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Typed prompts | 99 | 157 | 99 | 136 | 112 | 142 | 99 | 94 | 105 | 97 |
| With `%auto` | 75 | 107 | 26 | 30 | 6 | 5 | 0 | 3 | 0 | 2 |

\*Oct 1–4 only. Prompt history before October mixes typed and generated prompts, so this
series starts in October.

</details>

### Epic workers now drive almost all automation

![Plan and epic-plan gates answered per month, split into answered by a human, auto-approved for an epic worker, and auto-approved for any other agent. Auto share: Jul 24%, Aug 20%, Sep 43%, Oct 72%, Nov 49%, Dec 1–7 39%](fig_gate_answers.png)

The teal segment is `%auto` on everything that is not an epic worker, which is mostly your
own agents. It peaked at 212 gates in October and fell to 7 in November. The orange segment,
epic workers, stayed at about 300 a month. The decision log tells the same story: of 780
logged decisions since Oct 9, 574 (74%) came from epic workers.

<details><summary>Data table</summary>

| Month | Human | `%auto`: epic worker | `%auto`: other agents | Auto share |
| --- | ---: | ---: | ---: | ---: |
| Jul | 486 | 130 | 21 | 24% |
| Aug | 777 | 195 | 1 | 20% |
| Sep | 377 | 225 | 60 | 43% |
| Oct | 195 | 294 | 212 | 72% |
| Nov | 354 | 334 | 7 | 49% |
| Dec 1–7 | 83 | 51 | 2 | 39% |

</details>

### Worker-launched epics nest deeply

![Root epics by the deepest epic their workers auto-launched: 52 at depth 1, 2 at depth 2, 9 at depth 3–4, 6 at depth 5–7, 2 at depth 8 or deeper](fig_nesting_depth.png)

This is the October report's nested-epic loop (D7). You allowed it on purpose on Oct 9,
and it is still happening. Since then, epic workers auto-approved and launched 203 child
epics. Most stayed one level deep, but 17 root epics chained three or more levels. A
typical "Finish…" ladder, where each land agent approves the next epic:

`sase-1lh` "ship v0.18.0" → `.7` Repair → `.7.5` Finish → `.7.5.4` Finish → `.7.5.4.3`
Restore → `.7.5.4.3.3` Green → `.7.5.4.3.3.4` Repair → `.7.5.4.3.3.4.4` Finish

Not every deep chain is a problem. `bob-cli-an`'s 16 levels are a deliberate chain of
"Backlog batch N" epics. The root and batch 16 are both closed. `tailnet-1e`, 11 levels deep, is still in
progress.

## Still open

| Bead | What | Size |
| --- | --- | --- |
| `sase-1j8` | Record the "autonomy is one record evaluated in core" decision in memory | small (memory) |
| `sase-1jh` | Manual `,x` and `sase agent restart` should follow the live autonomy record | medium |
| `sase-11g` | The `%queue` half of continuation-state inheritance (the `%auto` half shipped) | large |
| `sase-1i1` | Memory decisions under `%auto` can never get human consent | large (your call) |
| `sase-1u2` | Test-order fixture bug involving `tests/test_autonomy_roles.py` | test-only |
| `sase-1ws` (new, filed today) | The decision log cannot tell your agents from workflow agents. Human-launched agents (e.g. `10m`) carry a `workflow_name`, so `_creator_role_for_meta` (`src/sase/autonomy/gates.py:123`) files them as `workflow`. `top_level` appears once in 780 rows. The roadmap's "human-typed vs. worker" watch metric depends on this split. | medium |

## What I would do next

1. **Drop E3 as scoped.** Named profiles, the override grammar, and the `,a` picker were
   designed for someone typing `%auto` on 70% of prompts. You now type it on about 2%. The
   roadmap's own off-ramp applies: "If only `standard` plus one profile see use… collapse."
   Revisit only if you start using `%auto` by hand again.
2. **Decide how deep worker epics may nest.** This is the one live risk. The options:
   - **Do nothing.** The release ladders did eventually ship, and the batch chains are
     intentional.
   - **Set `autonomy.roles.epic_land: tale`.** This is one config line. Every "Finish…"
     epic then waits for you, but deliberate batch chains also stall overnight.
   - **Pull E3's `epic: approve(max_depth=N)` forward as a single tale (recommended).**
     Workers keep launching shallow child epics, and only the deep ones wait for you. That
     targets the 17 deep chains without slowing the 52 shallow ones.
3. **Build E2 only if worker fan-out bothers you, and shrink it** to a host-wide pause
   brake plus an alert when a worker auto-launches an epic. Skip the TUI chip, the
   Telegram chooser, and the announcement taxonomy.
4. **Close the cheap leftovers:** `sase-1j8`, `sase-1jh`, and `sase-1ws` (the `creator_role` fix).

## Method and sources

- **Prior research** (read with `sase artifact read`):
  - the October policy report (`auto_directive_autonomy_policy.md`);
  - the epic roadmap (`202610/auto_autonomy_epic_roadmap/auto_autonomy_epic_roadmap.md`),
    which carries your three amendments.
- **Beads** (read with `sase bead read`):
  - `sase-1id` and `sase-1ip` with all their phases;
  - `sase-1hg`, `sase-1hh`, `sase-11g`, `sase-1i1`, `sase-1j8`, `sase-1jh`, `sase-1u2`;
  - the `bob-cli-an`, `tailnet-1e`, and `sase-1lh` chains.

  No E2 or E3 bead exists among the 3,695 beads in this project's store created since Sep 15.
- **Commits:**
  - `0ac86ad40c` (fail-closed grammar);
  - `c70ee9af3d` (live meta);
  - `771127db29` (a tier mismatch asks);
  - `166e34eae9` (E1 landing);
  - `274c65ec53` (`autonomy.roles`);
  - `7f6fc3a980` (no autonomy text);
  - `5235b17274` (retired `autonomy_record_only`);
  - `602ff33c1b` (questions wait).
- **Live checks:** `sase autonomy list` and `sase autonomy explain -p …` at sase
  `af4254f967`.
- **Data** (athena only; apollo is not included):
  - `~/.sase/autonomy/decisions.jsonl`: 780 rows, Oct 9 – Dec 7;
  - gate bundles under `~/.sase/interaction_requests/{plan,epic_plan,question}`;
  - `~/.sase/prompt_history/2610–2612.json`.

  Charts were made with throwaway scripts outside the repo. A worker is an agent named
  `<bead>.<n>` or `<bead>.land`. Depth is the nesting level of the launched epic under its
  root.
- **Cross-check:** December's `plan_gates_in_gate_algebra.md` (apollo, Sep–Dec) found that
  99% of plan gates take the default branch whoever answers. So moving from `%auto` to
  manual review changes who presses Enter more than it changes the outcome.
