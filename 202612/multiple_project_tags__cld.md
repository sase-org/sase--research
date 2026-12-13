# Multiple project tags in one prompt (`+bob +sase`)

Independent research by **cld**, 2026-12-13, for the `^multiple-project-tags` task in `~/bob/sase.md`.

**Recommendation: build it for project tags, with a tighter rule than "shorthand for an alternation". Do not bring back repeated `%m`.**

- **Syntax.** Two or more project tags side by side at the start of a prompt mean "run this whole prompt once in each project". Tags anywhere else keep today's error.
- **Composer.** `Ctrl+F` still switches to exactly one project. `Alt+F` in the same menu adds the highlighted project instead.
- **Models.** Give the `=` and `==` menus the same `Alt+F`, but have it write the existing alternation syntax. That gets you the convenience without reversing the decision you made in June.

This is a research recommendation. Nothing has been implemented. I read the `sase` source at `c341e1a305` and `sase-core` at `3c04c17d`. I also ran read-only probes against the installed launch planner, and no agents were launched.

## Is this a good idea?

Yes, as a small feature. It is not worth a large one.

**For it**

- `+bob +sase do x` is an error today ("Only one workspace target is allowed per launch unit"), so the syntax is free to claim.
- The launch machinery already exists. `%{+bob-cli | +sase} do x` launches two agents today.
- It reads like what it does, once the prompt shows how many agents will start.

**Against it**

Demand is modest. I checked the 12,914 prompts stored since July 6:

| What I looked for | Count |
| --- | --- |
| Alternations made only of projects, `%{+a \| +b}` | 0 |
| Alternations made only of models, `%{%m:a \| %m:b}` | 4 |
| Any `%{...}` at all | 17 |
| Same prompt text launched separately in two projects | 19 |
| ...of those, since October 1 | 10 of 1,271 prompts, about one a week |

Every one of those 19 used exactly two projects. Some may be corrections rather than deliberate pairs: five of the recent ten were relaunched within two and a half minutes. The count only catches identical text, so it can also miss real pairs.

The notation also has a second natural reading. "`+bob +sase do x`" can mean *one* agent working across both projects. Other tools use a list of repos that way: Vibe Kanban puts several repos in one workspace, and a Claude Code feature request asks for `claude --workspace repo-a repo-b`. The design has to make "two agents" obvious before launch.

### Would I take a different approach?

The serious alternative is **composer-only**: add no syntax, and have `Alt+F` write `%{ +bob | +sase }` for you. It is cheaper and covers most of the need. I still prefer real syntax for projects, because two colored chips are much easier to read and edit than an alternation, and they work when typed from the CLI or Telegram. For models I recommend the composer-only version, for the reasons below.

## Changes to your requirements

1. **Only a leading, adjacent group counts.** `+sase port the retry logic from +bob-cli` must stay an error, not launch two agents. The workspace workflow drops the tag from the prompt the agent sees, so fanning out mid-sentence tags would also leave broken sentences.
2. **It means "the whole prompt, once per project", not a literal `%{ | }`.** The two are the same for plain prompts. They differ for macro swarms, where the literal alternation is broken today (next section).
3. **A typo inside the group is an error.** Today `+bob-cli +ssae do x` passes validation and launches only bob-cli, with `+ssae` left in the text. That is tolerable when one tag is allowed and dangerous when two are.
4. **Agents are named after their project.** `audit.bob_cli` and `audit.sase`, not `audit.1` and `audit.2`. This should apply to the written-out alternation as well, so both spellings stay equivalent.
5. **"Replace" means replace the whole group.** With `+bob +sase` in place, `Ctrl+F` on `+dev` leaves only `+dev`. The current code already does this.
6. **No repeated `%m`.** Use the composer-only version.
7. **Added: show the real agent count before launch.** The submit chooser always says "Start one agent with this prompt" for a single pane, which is already wrong for alternations.
8. **Left out: Patches and `#gh:`/`#git:` refs.** A group holds project tags only. Mixed targets can still use `%{+sase | #gh:my_change}`.

### Why not `%m:opus %m:sonnet`?

You removed exactly this on June 23 (`231792b322`). Your prompt said the alternation "makes supporting multiple arguments with `%m`/`%model` confusing and unnecessary". When asked specifically about repeated `%model`, you chose to remove that too.

The reasoning still holds, and models differ from projects in one important way. Macros often carry their own `%m`. Two of them meeting in one prompt is usually a conflict, and today's error catches it. Fanning out instead would quietly double the cost. If you do want to reverse the decision, use the same leading-group rule and detect groups only in text you typed, before macros expand.

## What breaks if it is only a text shorthand

I found these by running the real planner. The first three are bugs in today's alternations, and the fourth looks like one. The new syntax would make all of them easier to hit.

| Prompt | What happens today |
| --- | --- |
| `%{+sase \| +bob-cli} #research_swarm: foo` | Only the first swarm member gets the projects. **The other two go to `#git:home`**, with no warning. |
| `%{bob=+bob-cli \| sase=+sase} do x` | A tag right after `=` is not recognized. `#git:home` is inserted into the first branch. A space after `=` avoids it. |
| `%{+bob-cli \| +sase} do x` | The history list shows no project for the prompt, and previews it as `%{ \| } do x`. The spaced form `%{ +bob-cli \| +sase }` is credited to the first project. |
| `%r:2 %{ +a \| +b } do x` | The second round waits on `<name>.1`, but the first round's agents are `<name>.1.1` and `<name>.1.2`. I did not check how that wait resolves at run time. |
| Named project branches plus two models | Model names drop out of the agent names: `bob_cli.1` instead of `bob_cli.cld`. |

The swarm case matters most, since 330 stored prompts mention `#research_swarm`. The fix is an ordering change: split by project first, then expand the swarm. In my prototype, `+sase +bob-cli #research_swarm: foo` then produced two complete three-agent swarms, each in the right project with its own clan.

## Recommended design

### The rule

> Project tags side by side at the start of a prompt run the whole prompt once in each project.

"Start" means after any frontmatter and leading `%directives`, separately for each `---` segment. "Side by side" means only whitespace between them, so one tag per line also works.

| You type | Result |
| --- | --- |
| `+bob-cli +sase do x` | 2 agents |
| `%m:opus +bob-cli +sase do x` | 2 agents, both on opus |
| `+bob-cli +sase %{%m:opus \| %m:gpt-5.5} do x` | 4 agents |
| `+bob-cli +sase #research_swarm: foo` | 2 separate swarms |
| ``+sase do it like `+bob-cli` does`` | 1 agent; backticks mean "just mentioning it" (works today) |
| `+sase port the retry logic from +bob-cli` | Error |
| `+bob-cli +ssae do x` | Error: unknown tag, did you mean `+sase`? |
| `+sase +sase do x` | Error: listed twice (also an error today) |
| `+sase #gh:my_change do x` | Error, as today |

Every error is raised before any agent starts. The two-target error should teach the rule:

```text
Two projects in one prompt: +sase and +bob-cli.
To run one agent in each, put them together at the start: +sase +bob-cli …
To only mention a project, put it in backticks: `+bob-cli`
```

### Composer keys

| Key, with the project menu open | Effect |
| --- | --- |
| `Ctrl+F` (also `Ctrl+L`) | **Switch**: leave exactly this project. Unchanged. |
| `Alt+F` | **Add**: append this project to the leading group. |
| `Ctrl+P` / `Ctrl+N`, menu closed | **Switch** to a recent project, replacing the whole group. Today they replace only the first tag. |

This matches the desktop habit where a click selects one item and Ctrl+click adds another. `Alt+F` also fits the composer already. `Ctrl+F` means "accept" in a menu and "move right" elsewhere. `Alt+F` already means "take one predicted word" at the end of a line and "next word" elsewhere.

Details for `Alt+F`:

- With no project in the prompt, it does the same as `Ctrl+F`.
- If the project is already in the group, it only clears the typed query. No duplicates.
- If the one existing tag is mid-sentence, the whole group moves to the start.
- Patch rows do not offer it.
- It is a single undo step.

Alternatives I rejected:

- **Guessing from position** (typing next to an existing tag adds). A new prompt often opens with `+sase ` filled in and the cursor right after it, so that is exactly where you type when you want to *switch*. This would break your default.
- **`Ctrl+L`**. It is a documented alias for accept in this menu.
- **`Tab` to mark several, as in fzf**. Tab already drives snippets here, and marking is a lot of interface for what has always been two projects.
- **`++query` as an "add" trigger**. It has a precedent in `=` and `==`, and it would work in Neovim, where a second accept key is hard to offer. Keep it as a follow-up for the editor, not the first version.

### What it should look like

The menu has no hint line today. Show one when the prompt already has a project:

```text
+sase +bo▌
╭─ projects & PRs ──────────────────────────────────╮
│ ▸ +bob-cli   GitHub · #gh:bob-cli                  │
│   +body      GitHub · #gh:body                     │
╰─ [^F] switch to +bob-cli   [Alt+F] add → 2 agents ─╯
```

- **In the prompt:** each tag keeps its project color, so the group reads as a row of chips.
- **Menu rows:** a quiet `✓` marks projects already in the group.
- **Submit chooser:** "Launch 2 agents", then "One in each: +bob-cli +sase". The count should come from the launch planner, so it is also right for alternations and swarms.
- **Launch message:** "Launching 2 agents · +bob-cli +sase".
- **History:** store the expanded form, which is valid on every launch path. Display a leading projects-only alternation as `+bob-cli +sase`.

The first tag is the primary project. It drives file completion and glossary lookups, and becomes the current project after launch.

### Where the code goes

1. **`sase-core`, `project_tag/`:** add a function that finds the leading group and rewrites it to `%{ +a | +b }`. The inner spaces matter (see the history row above). Add the "add" variant of the accept logic as a new function, so existing bindings do not change. Parsing belongs here under `decisions:rust-core-required`.
2. **`sase`, launch entry points only:** validate, then rewrite, in `sase run`, the launcher, the approval preview, and the provider guard.
   - **Do not** put the rewrite inside `expand_project_tags` or `canonicalize_project_aliases_in_prompt`. The second also runs inside an already launched agent, where a fresh `%{...}` would never be split.
3. **Swarms and repeats:** split by project before expanding a swarm or a `%r`. The launcher, approval preview, and provider guard share `expand_macro_swarms_with_metadata`, so the swarm fix has one main home.
4. **Names:** give `_fanout_suffixes` a project axis that works like its model axis, and keep both when both are present.
5. **Follow-up prompts** continue one agent session, so a group there should be a clear error.

Remote dispatch needs nothing special. Prompts are forwarded as typed, and an older machine rejects the group with today's error.

### Suggested order

1. **Core and launch.** The rule, errors, names, and history. Includes the swarm and repeat ordering fix, because shipping the syntax without it would send agents to the wrong project.
2. **Composer.** `Alt+F`, the menu hint, recent-project cycling, and the submit chooser count.
3. **Models and editor.** `Alt+F` in the `=` and `==` menus, turning `%m:opus` into `%m:%{opus | sonnet}`. Then Neovim support if you want it.

I would stop after step 2 and see whether you use it. I see no need for a feature flag: the new syntax is an error today, and nothing is being deprecated.

### Tests that matter most

- `+a +b do x` and `%{ +a | +b } do x` produce identical launches, names included.
- A group with a three-agent swarm gives six agents, three per project, and none in `home`.
- A group with two models gives four agents whose names show project and model.
- An unknown, disabled, or repeated tag anywhere in the group starts nothing.
- `+sase port … from +bob-cli` is still an error.
- `Ctrl+F` on a group leaves exactly one tag. `Alt+F` never duplicates. One undo reverses either.
- Recalling a group from history and relaunching it gives the same launch.
- Two adjacent tags that appear only after macro expansion inside a running agent fail instead of leaving raw `%{...}` in the prompt.

## Remaining risks

- **Waiting on the group.** A bare `%wait` in the next segment waits only for the *last* agent of a fan-out. That is documented, but `+a +b do x`, then `%w summarize`, would start too early. Until that changes, the docs should say to wait on each agent by name.
- **Cost.** Groups multiply. Three projects with a six-agent swarm is 18 agents. The count in the submit chooser is the safeguard, and it is skipped if you turn off `confirm_on_enter`.
- **`Alt+F` on the Mac** needs a terminal that sends Option as Alt. The existing `Alt+F` binding has the same requirement, so check it there before settling on the key.
- **Commas.** In `+sase, +bob-cli do x`, the first tag is plain text because of the comma, so only bob-cli launches. A specific error would be a cheap addition.

## Decisions for you

1. **Is "one agent per project" the meaning you want for `+a +b`?** Everything here assumes it. If you expect to want one agent across two projects, settle that first, because it is the more natural home for this notation.
2. **Are you happy leaving `%m` alone in the syntax** and getting the convenience through `Alt+F`?
3. **Is `Alt+F` the right key?** Changing it later is easy. Changing what the tags mean is not.

## Sources

**SASE code and records**

- One-target rule: `src/sase/project_tags/tags.py:274`
- Switch behavior: `project_tag/accept.rs:84` in `sase-core`
- Menu keys: `src/sase/ace/tui/widgets/_prompt_text_area_key_handling.py:417`
- Submit chooser text: `src/sase/ace/tui/modals/prompt_submit_choice_modal.py:137`
- Swarm inheritance: `src/sase/agent/macro_swarm.py:129`
- Agent name suffixes: `src/sase/macro/_directive_alt_naming.py:332`
- Plans: `plan:202609/project_tags.md`, `plan:202606/remove_model_directive_multi_arg.md`, and the archived prompt of the same name as the second
- Usage counts: local prompt history, July 6 to December 13, 2026. The same-prompt count ignores directives, cancelled prompts, multi-segment prompts, and texts under four words.

**Outside sources** (read as search summaries, not full pages)

- [Vibe Kanban: multi-repo sessions](https://www.vibekanban.com/docs/workspaces/multi-repo-sessions)
- [Claude Code feature request #35362](https://github.com/anthropics/claude-code/issues/35362)
- [BFIT accessibility handbook: multi-select lists](https://handreichungen.bfit-bund.de/accessible-uie/1.0/mehrfach_auswahlliste.html), for click versus Ctrl+click
- [W3C listbox pattern](https://w3.org/WAI/ARIA/apg/patterns/listbox), which recommends a different model where a plain click toggles and no modifier is needed
- [fzf README](https://github.com/junegunn/fzf/blob/1833670fb91dfa17047af320ce7f015e0d500ba6/README.md), for Tab marking
