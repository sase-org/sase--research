# `%auto` on Dec 30: which roles it sets, what changed, and what is left

> **Research query:** What roles can the `%auto` directive configure today? What were the most recent improvements
> to it? What planned work remains?
>
> Updates [`%auto` on Dec 7](auto_directive_status/auto_directive_status.md). Related:
> [Should the new "coder" role become generic?](generic_agent_roles.md)

## Answer

- **Roles: none in the directive itself.** `%auto` sets how much one agent can do without you. Roles live in a config
  setting, `autonomy.roles`, which knows exactly two: `epic_phase` and `epic_land`. There is no `coder` role there.
- **What changed last time:** in October you made `%auto` safe and predictable, then narrowed it so that it never
  answers questions.
- **What is left:** four planned epics (E2 to E5), none started. **I would not build them**, because you no longer type
  `%auto`. One real bug is worth fixing.

![Grid of the two roles and four profiles that autonomy.roles supports today, with a dashed column for custom profiles and a dashed row for custom roles](auto_directive_roles_and_remaining_work_grid.png)

*Both roles are on `standard`, the default. The roadmap would add a column, and your generic-roles idea would add a row.*

## What `%auto` does today

| You write | Tale plan | Epic plan | Legend plan | Question |
| --- | :---: | :---: | :---: | :---: |
| nothing, `%auto:manual`, or `%auto:off` | ✋ | ✋ | ✋ | ✋ |
| `%auto`, `%a`, or `%auto+` | ✅ | ✅ | ✋ | ✋ |
| `%auto:tale` or `%auto:plan` | ✅ | ✋ | ✋ | ✋ |
| `%auto:epic` | ✋ | ✅ | ✋ | ✋ |
| anything else, such as `%auto:overnight` or `%auto(coder=tale)` | ⛔ | ⛔ | ⛔ | ⛔ |

✅ approved and started for you · ✋ waits for you · ⛔ the launch fails with an error

- **Agents you launch** use the `%auto` in your prompt. Their coder and later turns inherit it.
- **Epic workers** ignore your prompt and use `autonomy.roles`. To make new landers ask before they start another epic:

```yaml
autonomy:
  roles:
    epic_land: tale
```

`sase autonomy list` shows the current roles, and `sase autonomy explain -p '<prompt>'` predicts what a prompt will do.

## What you changed

| When (2026) | Change |
| --- | --- |
| Oct 8–9 | **A typo can't turn on full automation.** Unknown spellings now fail, and `%auto:off` really means off. |
| Oct 8–9 | **The `A` key tells the truth.** Turning auto off now stops the agent's next plan from being approved. |
| Oct 9–10 | **One saved record decides everything.** Follow-up turns inherit it, and `sase autonomy` can explain and log each decision. |
| Oct 9 | **`autonomy.roles` was added.** Epic workers start nested epics by default, and you can narrow that. |
| Oct 10 | **Agents are never told** whether they are on auto. |
| Oct 24 | **Questions always wait for you.** |
| Dec 18 | **Legend plans always wait for you.** This came with the legend tier, not the `%auto` roadmap. |

## What is left

### Planned epics: none started

| Epic | What it would add | Phases | My call |
| --- | --- | :---: | --- |
| **E2** See it, stop it | A pause-everything switch, plus alerts when an epic starts on its own | 5 | **Shelve.** Revisit if worker-started epics bother you. |
| **E3** Named profiles | Profiles you define, such as `overnight`, and a picker | 6 | **Drop.** It is built for typing `%auto` by hand. |
| **E4** Steer from anywhere | Change a running agent's profile from Telegram or the CLI | 3 | **Drop.** It was optional and depends on E3. |
| **E5** Bounded delegation | Let an agent launch a limited number of others | ~4 | **Drop.** It was already deferred. |

![Two bar charts by week. Share of typed prompts using %auto falls from 76% in late September to 0% in December. Automatic decisions for epic workers continue every week, 34 in the week of Dec 21](auto_directive_roles_and_remaining_work_usage.png)

*Since Dec 7, every automatic decision on athena was for an epic worker (38 of 39 on apollo), and config already
controls those.*

- **You stopped typing it.** Since Dec 7, none of your typed prompts turned `%auto` on: 0 of 262 on athena, 0 of 185 on
  apollo, and 0 of 9 on the MacBook. The only use was one `%auto:off`.
- **The main risk has eased.** Before Dec 7, 11 of 77 root epics had workers start epics three or more levels deep.
  Since then it is 0 of 17, and none went past two. Three weeks is too short to call that fixed, so I would watch it
  rather than build the depth limit I suggested on Dec 7.

### Small leftovers

| Bead | Problem | My call |
| --- | --- | --- |
| [`sase-1oc`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1oc/README.md) | The log can say "automatic" for a plan you approved yourself. **New:** this happened on Dec 20 and Dec 21. | **Fix.** I added both cases to the bead. |
| [`sase-1jh`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1jh/README.md) | It says that turning auto off with `A` is lost when you restart the agent by hand. | **Close it.** I tested this, and auto stays off. The Dec 7 report was wrong to list it as open work. |
| [`sase-1j8`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1j8/README.md) | The "one saved record" design is not written down as a decision. | **Do it.** It is small. |
| [`sase-1i1`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1i1/README.md) | Under `%auto`, a plan can't get your consent to edit memory. | **You decide.** I would make those plans wait for you. |
| [`sase-1ws`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-1ws/README.md) | The log can't tell agents you launched from workflow agents. | **Close it** if you drop E3. It mainly feeds that choice. |

`sase-11g` is also open, but its `%auto` half is done. Only queue settings remain.

## How this affects generic roles

- **Nothing here blocks that work.** The two ideas are separate: E3 adds profiles, and generic roles adds role names.
- **Share the names, not the settings.** `queue.role_weights` already has `coder`, `epic_phase`, and `epic_land`. I
  would not add `coder` to `autonomy.roles` until you want coders to behave differently.
- **Keep one rule from E3:** a project's config should only be able to *tighten* autonomy. Today it simply overrides
  yours. If you tighten a role for yourself, a project can loosen it again. This matters more once projects can define
  roles.

## Decisions for you

1. **Drop E3 to E5 and shelve E2?** I recommend yes.
2. **Should plans that edit memory always wait for you?** I recommend yes (`sase-1i1`).
3. **Should project config only be able to tighten autonomy?** I recommend yes, as part of generic roles.

## What I checked

Code is `sase` at `eebc94df25`. No SASE code or settings were changed.

- **Behavior:** I ran `sase autonomy explain` on 14 spellings, and tested every accepted mode against tale, epic,
  legend, and question gates.
- **Project config:** a throwaway project's setting replaced the default in `sase autonomy list`.
- **Roadmap:** the
  [October plan](../202610/auto_autonomy_epic_roadmap/auto_autonomy_epic_roadmap.md) with its three amendments. I
  searched the beads and found none for E2 to E5.
- **Usage:** prompt history on all three machines. The charts and epic depths use athena only. The last week of typed
  prompts is small (28).
- **Epic depth:** I counted from the decision log and used the same method for both periods. The Dec 7 report counted
  17 deep roots with a different method, so don't compare its number with mine.
- **`sase-1jh`:** in a throwaway SASE home, I turned auto off and then built the restart prompt. `%auto` was gone, and
  turning auto back on restored it. I did not restart a live agent.
- **`sase-1ws`:** confirmed by reading the current code and the log, which has one `top_level` row in 928.
