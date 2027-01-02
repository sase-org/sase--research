# Critique of `sase_delete_things`: what to delete, what to keep, and what is missing

> **Question.** What do I agree and disagree with in the `sase_delete_things` project,
> what major questions remain, and what other user-facing functionality should go?

_Researcher `cld` · measured 2027-01-01 with `sase footprint` data from athena, apollo and
hypnos, 14,841 launched prompts, and sase at `d05da8e87e`._

## Short answer

- **The direction is right, and the list is too short.** Footprint tracks 2,906 commands,
  options, keys, dialogs, macros and skills. Half of them (1,479) have no recorded use by
  you or any agent, and the seven tasks cover only a few.
- **Delete now:** `%repeat`, goals, and the Artifacts Files and Agent panes.
- **Delete with a boundary:** remote machines. The mobile gateway and the SSH helpers must
  stay.
- **Do not delete agent hijack.** You still use it, bead interrupts do not replace it, and
  last week's reboot feature is built on it.
- **Add:** mentors, the Memory and Snippets panels, `tmux-agent`, `repro`, `comments`, the
  TUI's routine and bead editors, and three more directives.
- **The real problem is that nothing starts.** The project was a daily intention on each of
  the last five days, and no work on it was found on the four that have a summary. The
  first step should be tiny: delete `%repeat`.

## Verdict on each task

"You" means use recorded as human on any of the three machines, in the 60 days from
Nov 3 to Jan 1 unless a row says otherwise.

| Task | Verdict | Evidence | Change I would make |
| --- | --- | --- | --- |
| Remove `%repeat` | **Agree, do first** | 0 uses in 14,841 launched prompts since July, and 0 in about 14,000 agent runs since November. Bob's sase blocks already refuse it. | Also remove its `STOP` chain. Make the error say what to write instead. |
| Obsolete the goals ledger | **Agree on deletion, not on the reason** | You never ran `sase goal`. Agents ran it about 40 times, mostly to list. On apollo, no project has a single goal, open or settled. | Just delete it. Bob is your private tool, so it cannot be the public replacement. |
| Delete remote machine integration | **Agree, with a boundary** | One visit to the Machines tab (Nov 16). `%dispatch` typed once (Sep 11). About 20,000 source lines. | Write the keep-list below into the task before launching it. |
| Artifacts tab: only Commits, Patches, Beads | **Partly agree** | You opened the tab 42 times on 23 days, last on Dec 28. Sub-tab counts are unreliable (see below). | Delete Files and Agent now. Decide on Plans and Research separately. |
| Remove ALL unused macros | **Agree, but undefined** | 13 of 22 built-in macros have no recorded use, but sase itself calls some of them. | Split it into personal and built-in macros, with the lists below. |
| Do your first footprint review | **Agree, should come before the epics** | The review has been ready since about Dec 26. No keep or cut decision is saved on any machine. | Limit it to one sitting and about 15 clusters. |
| Delete agent hijack | **Disagree** | 20 uses on 11 days: 13 in November, 7 in December, last on Dec 27. | Cancel it. Consider trimming the recovery options instead. |

## Where I disagree

### Agent hijack should stay

The task says "bead interrupts solve this". They do not:

| | Bead interrupt | Agent hijack |
| --- | --- | --- |
| Stops a running model turn | No, only a monitor | Yes |
| Works without a bead | No | Yes |
| Keeps the workspace so you can change model or start over | No, it restarts the same agent with your note | Yes |

The dependency also runs the other way. These features import the hijack package today:

- **Bead interrupts** (`src/sase/monitor/interrupt.py`).
- **Canceling a bead**, which stops its agents (`src/sase/agent/bead_stop/`).
- **Reboot**, which pauses and continues agents through it (`src/sase/reboot/pause.py`,
  `successor.py`). That landed on Dec 28, five days after you wrote the task.

Deleting hijack would therefore break three other features. It is large, at about 20,000
source lines, so simplifying it is a fair goal. Look first at which recovery
choices you never pick.

### "Artifacts sub-tabs" is being decided on bad data

Footprint cannot tell you which sub-tabs you use:

- **Plans and Research opens are never counted.** Their IDs (`ref:plan`, `ref:research`)
  contain a colon, which Footprint rejects silently.
- **Landing on Commits is never counted,** because it is the default.
- **Files looks like your favorite, at about 1,400 opens.** That is an artifact: on most
  days the count equals the number of times the TUI started.

What is solid: you open the whole tab less than once a day. You opened Beads only 9 times
and have no recorded Patches opens. So the better question is not "which three
sub-tabs?" but "**does this need to be a top-level tab?**"

Two panes need no debate, because the flags that hide them are nearly due: the Agent pane on
Jan 10 and the Files pane on Jan 22. **Watch the Files one.** It is a beta flag, so the
standard removal would turn the pane on for good. Say explicitly that you want the pane
deleted.

### "In favor of Bob" is the wrong test for a public tool

You want 1,000 stars, and other people will not have your vault. For each deletion, ask
whether sase makes sense **without** the feature, not whether Bob covers it. Goals pass that
test. The external PR and issue mirror does not: it looks unused by you, but it is how
outside contributions reach sase, so keep it.

## Remote machines: what must survive

| Keep | Why |
| --- | --- |
| The mobile gateway: pairing, gate answers, `/api/v1/capacity` | Obsidian's Agent Card answers gates through it. Your config also grants a login to the capacity endpoint, which appears to feed Bob's capacity pacing. |
| The SSH helpers in `src/sase/dispatch/` (`ssh_target.py`, `ssh_login_shell.py`, `validate_ssh_target`) | `sase sudo` and `sase screenshot` import them. Move them out first. |
| Bob's own `@athena` and `@apollo` launches | They use Bob's `dispatch_host`, not sase's `%dispatch`. |

Delete: `%dispatch`, `sase machine`, the Machines tab, remote rows and dialogs, the fleet
and federation code, and the `dispatch` settings.

Three loose ends:

- athena still has apollo enrolled, so athena's TUI may be showing you apollo's agents.
  Footprint cannot see what you only look at.
- `sase_remote` still has nine blocked tasks that build on this feature. Close them in the
  same change.
- `^replace-remote-machines` lists needs that deletion does not meet, such as one machine
  taking over all notifications. Drop them on purpose or keep them as their own task.

## What else should go

Ordered by how sure I am. Line counts are source only, estimated from file names, and leave
out the Rust code in sase-core.

| Feature | Your use | Agent use | Source lines | Recommendation |
| --- | --- | --- | ---: | --- |
| **Mentors**, `sase comments`, `#mentor`, `#fix_hook` | 0, ever | 0 | 6,200 | **Delete.** No active config I found sets up a mentor, yet the scheduler still runs a job that looks for them. |
| **`sase tmux-agent`** | 0, ever | 0 | 3,500 | **Delete.** |
| **`sase repro`** and its two TUI keys | 0, ever | 0 | 2,800 | **Delete.** |
| **Saved queries** | 0, ever | 0 | 450 | **Delete.** |
| **Routine and job editor** in the TUI | 0, ever | 0 | 2,000 | **Delete.** Routines are edited in config. |
| **Bead create, edit, close and snooze** in the TUI | 0, ever | 0 | 1,000 | **Delete.** Keep adding notes, which you use. |
| **Snippets panel** in the TUI | 1 key, once | 0 | 4,000 | **Delete.** Snipstop owns snippets now. Keep "save as snippet" in the composer, used on 13 days. |
| **Memory panel** in the TUI | 1 day (Nov 13) | 0 | 18,400 | **Delete or shrink to read-only.** The biggest single win, but `sase_better_config` plans to move it, so decide that first. |
| **`%tab`, `%hold`, `%hide`, `%if`, `%proc`** | 3 uses since July | 0 in 14,000 runs | small | **Delete the first three.** Check what uses `%if` and `%proc` internally first. |
| **`sase migrate`** | 0 | 8 | 3,500 | **Set an end date.** Its own help calls it temporary. |
| **Extra deck controls**: swap, turn, grow, shrink, lock, other-panel | 0 | 0 | not split out | **Delete.** Keep the two split keys and zoom, which you use. |
| **Unused Patch keys**: mail, checkout, bulk status, ancestor and sibling modes | 0 | 0 | not split out | **Delete.** Keep reword and rebase, which you use. |
| **`sase telemetry`** commands | 0 | 4 | 5,000 | **Delete the commands.** Check what reads the data first. |
| **Statistics tab** in the TUI | 5 days | some | 8,500 | **Decide after the footprint review,** which lives there. `sase stats` is used on 21 days and should stay. |

### The macro lists

**Personal macros** (30 in `sase.yml`). Keep the five used since Nov 3: `beau`, `bea`,
`grill`, `if_so_plan` and `actstat`. The other 25 can go:

- **No use found (11):** `bd/review_tasks`, `codex`, `codex3`, `m_agy_pro_flash`, `m_flash`,
  `m_opus_sonnet`, `m_qwen`, `m_swarm`, `prs/compare`, `rchat`, `research_and_plan`.
- **Not since Nov 3 (14):** `m_agy`, `m_agy_pro`, `m_cheap`, `m_codex`, `m_fable`,
  `m_opus`, `m_opus_codex`, `m_sonnet`, `m_spark`, `nvim`, `perf`,
  `review_research_comments`, `split_epic`, `tale`.

Most are model shortcuts that size aliases such as `@xlarge` replaced.

**Built-in macros.**

- **Delete now:** `eval_ifs_loops` and `eval_parallel`. Only a test and a docs page mention
  them.
- **Delete with mentors:** `mentor`, `make_mentor_changes`, and `fix_hook` with its runner
  in `src/sase/axe/`.
- **Keep, even though you never type them:** `fork_by_chat`, `with_feedback`,
  `with_q_and_a`, `propose`, `commit`, `summarize`, `json` and `sync`. Sase calls them
  itself. For example, its automation last ran `propose` on Jan 1 and `commit` on Dec 22.
- **Keep until the review is done:** `footprint_review`, which the review launches.
- **Check, then probably delete:** `split_file`, `pr`, `t` and `tribe`, which you last typed
  in July or August, and `file`, which has no recorded use. Code still refers to `pr` and
  `t` by name.

## Concerns about the project itself

1. **It will not shrink sase.** Source grew by about 172,000 lines in December alone. The
   listed deletions, without hijack, remove roughly 35,000, or about six days of that
   growth. Adding my table more than doubles it. Delete for clarity and for fewer things to
   explain in the blog post, and do not expect a smaller codebase.
2. **Nothing keeps it going.** You canceled "delete the 3 largest unused features every day"
   on Jan 1, with the reason cut off at "I". Daily was too often, because zero-use evidence
   needs 60 days. A weekly recurring task that cuts one cluster would fit.
3. **The vault disagrees with itself.** `sase_goals` and `sase_remote` are still planned for
   after the blog post, while this project deletes both features.
4. **Two accepted decisions are in the way.** `decisions:goal-ledger` and
   `decisions:goals-host-binds` need a new record that supersedes them. Otherwise agents
   will keep citing them.
5. **The task sizes are too mixed.** `%repeat` is about 400 source lines and remote machines
   about 20,000, yet both sit in Next. One big epic would make the easy ones wait.

## Open questions for you

1. **Do you look at apollo's agents in athena's TUI?** If so, what replaces that?
2. **Do you open Plans or Research in the Artifacts tab?** Nothing recorded can answer this.
3. **Do goals come back after the blog post?** If they do, delete the current version anyway
   and close `sase_goals` until then.
4. **Does a zero-use feature still need a sunset flag?** The flag rules require one while
   callers migrate. I suggest an exception: no recorded use on any machine in 60 days means
   direct deletion with a clear error message.
5. **Are Patch hooks still useful?** They share the 5-second scheduler lane with mentors. I
   did not find enough evidence either way.
6. **Should this finish before the blog post?** I think so for anything a reader could try,
   especially mentors, which still have their own guide.

## Recommended order

1. **Today:** delete `%repeat`, the two `eval_*` macros and the 25 personal macros. Cancel
   the hijack task.
2. **Next:** do the footprint review in one sitting, using the table above as the list. Mark
   each cluster keep, later or cut.
3. **Epic A, small cuts:** goals, the Files and Agent panes, mentors, `tmux-agent`, `repro`,
   saved queries, and the routine and bead editors. They look independent enough to run in
   parallel.
4. **Epic B, remote machines:** move the SSH helpers out, then delete.
5. **Epic C, TUI panels:** Memory and Snippets, after you settle `sase_better_config`.
6. **Weekly:** one cluster from Footprint's Cold list.

## How far to trust this

- **Live recording began in late October,** so "0, ever" means about 66 days for commands
  and TUI use. Prompt history goes back to July on athena and to about September on the
  others.
- **Many TUI keys were only counted correctly from Dec 13.** Footprint will not judge those
  until Feb 11. Where I recommend deleting one sooner, the related dialog or tab also shows
  no use, and dialogs were counted throughout.
- **"You" includes scripts that run as you.** Some `sase stats` runs may come from a Bob
  plugin.
- **Only your use is measured.** Nothing here shows what other people use.
- **Line counts are estimates** from file names. Expect real diffs to differ.
- **Footprint has three bugs worth fixing before the review:** document pane opens are
  dropped, the Files pane is counted at every start, and the coverage strip shows dialogs as
  unrecorded when they are recorded.

### Sources

- `sase footprint` ledgers on the three machines, read-only, with no decisions changed.
- Prompt history on the three machines, and run prompts since November on athena and apollo.
- Vault notes: `sase_delete_things`, `sase`, `sase_bob`, `sase_goals`, `sase_remote`, and the
  daily notes for Dec 28 to Jan 1.
- Docs: `docs/reference/footprint.md`, `docs/reference/work-units/bead-changes.md`,
  `docs/reference/integrations/mobile-gateway.md`, `docs/reference/upgrading/tui.md`.
- Decisions: `goal-ledger`, `goals-host-binds`, `canceled-bead-stops-agents`.
- Earlier research: "How you use sase on athena and apollo" (Dec 12) and "No gateway needed
  on the MacBook" (Dec 23).
