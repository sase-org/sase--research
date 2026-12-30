# Should the new "coder" role become generic?

> **Research query:** Is it a good idea to make the "coder" role generic, so that a user, company, or project can
> define its own roles? If not, what would work better? If so, what are the blockers and open questions?
>
> Follows [Should coders weigh 4 and planners weigh 1?](role_weighted_queue_capacity.md)

## Answer

**Yes to the direction, but build a smaller version, and not until `sase-286.1` lands.**

- **Build:** one role name saved on every agent turn, which a macro can declare and your settings can look up.
- **Skip for now:** a full role system, where each role bundles a model, a prompt, autonomy, and more. SASE has
  already removed two features like that.
- **Your sase planner example needs no new role.** It needs a `planner` role that every project shares, plus a
  different number in the sase project's config.

**It won't change capacity much by itself.** You currently want only two weights: 4 for agents that build and 1 for
the rest. The gain is one consistent role name, and numbers you can set per project.

## Why macros should declare the role

![Bar chart of what starts agents on athena](generic_agent_roles_who_starts.png)

*Only 1 in 10 agents starts from a prompt you type, so a role declared in a macro would cover nearly all the rest.*

- **Planners can be spotted at launch.** Leaving out landers and researchers, 114 agents submitted a plan, and 111 of
  them had `#plan` or a similar macro in their prompt.
- **Per-project numbers would get used.** 44% of these agents ran outside the sase project, mostly in bob-cli and
  dev.

## Recommended design

```mermaid
---
title: "Proposed: how does an agent get its role, and what uses it?"
accTitle: "Proposed role flow"
accDescr: "A macro can declare a role, and SASE sets the role for agents it launches itself. Both feed one role stored on the turn. The weight and autonomy settings look up that role. Project config can change the value for a role."
config:
  layout: dagre
  flowchart:
    rankSpacing: 40
    nodeSpacing: 22
    padding: 10
    wrappingWidth: 230
---
flowchart TD
  M["`**A macro declares it**<br/>#plan: planner<br/>#research: researcher`"]
  H["`**SASE sets it**<br/>coder, epic_phase,<br/>epic_land`"]
  R["`**One role per turn**<br/>saved at launch`"]
  W["`**queue.role_weights**<br/>arrives with sase-286`"]
  A["`**autonomy.roles**<br/>exists today`"]
  P["`**Project config**<br/>planner: 2 in sase only`"]
  M -.->|"names"| R
  H -.->|"names"| R
  R -.->|"looks up weight"| W
  R -.->|"looks up autonomy"| A
  P -.->|"overrides value"| W
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef muted fill:#F3F4F6,stroke:#6B7280,stroke-width:1.5px,color:#1F2937
  classDef proposed stroke-dasharray:5 3
  class M,R focus
  class M,R proposed
  class H,P muted
  class W,A outcome
```

*The macro says what an agent is, and settings say what that means. Dashed parts are new.*

Build it in this order:

1. **Save one role on every turn.** Work it out in `sase-core` so the CLI, TUI, and gateway agree. Start with
   `coder`, `epic_phase`, `epic_land`, and `planner`, and have both settings read it.
2. **Let a macro declare a role** with a `role:` line. Try it on `researcher`, from the research plugin. It is a real
   custom role, and it covers 24% of the agents above.
3. **Let `role_weights` accept any declared role.** `sase doctor` should warn about a name that no macro declares, so
   a typo doesn't silently do nothing.

**Then stop.** Consider bundled roles only once two custom roles each need two or more settings.

## Blockers

| # | Blocker | What to do |
| :---: | --- | --- |
| 1 | **The coder role hasn't shipped.** All four phases of [`sase-286.1`](https://github.com/sase-org/sase--beads/blob/main/pages/sase-286/sase-286.1.md) are still open, and they change the same launch code. Your note about large phases also changes what `epic_phase` means. | Wait for it to land. Nothing in it needs to change for this. |
| 2 | **No saved role can be trusted yet.** SASE also puts the `plan` label on auto-approved sessions, so 264 of the 494 first turns that carry it never submitted a plan. `sase-286` saves a role only for weights. | Step 1 fixes this. Don't build on the `plan` label. |
| 3 | **The TUI ignores project config, on purpose.** I set a role in a test project: an agent run saw it, and the TUI's mode did not. The new Weight row would show the wrong default for that project. | Make the approval panel read the plan's project for this value. |
| 4 | **The same agent has several names** (table below). | Keep the config names, and map the others to them. |

| Agent | Session label | `autonomy.roles` | `role_weights` (planned) | Macro tag |
| --- | --- | --- | --- | --- |
| Coder | `code` | none | `coder` | none |
| Phase agent | none of its own | `epic_phase` | `epic_phase` | `work_phase_bead` |
| Lander | none of its own | `epic_land` | `epic_land` | `land_epic` |
| Planner | `plan` (unreliable) | none | none | none |
| Researcher | none | none | none | none |

## You have tried this twice

| Dates (2026) | What it was | What happened |
| --- | --- | --- |
| July 6–16 | [Custom session roles in YAML](https://github.com/sase-org/sase--beads/blob/main/pages/sase-5g/README.md): each had a prompt, a place in the plan-to-code chain, and its own rules | Removed after 10 days, deleting about 4,700 lines. The two example roles were never switched on, and the feature complicated plan approval. |
| Until August 10 | `@coder` and per-provider coder model aliases | Retired. A plan's size now picks its coder's model. |

**The lesson:** a role should be a name that settings look up. It should not start agents or choose models.

## Questions for you

| # | Question | My default |
| :---: | --- | --- |
| 1 | **Which custom role would you write first, and what would it change?** If it is only a weight, steps 1–3 are enough. | `researcher` |
| 2 | **What is a large epic phase: a phase or a planner?** An agent can match two roles. | Planner, as your note on `sase-286` says. What the agent does now beats where it came from. |
| 3 | **Can a project's config loosen a role?** If so, a repo you clone could approve its own agents' plans. | Weights: yes. Autonomy: only tighten, as the [autonomy roadmap](../202610/auto_autonomy_epic_roadmap/auto_autonomy_epic_roadmap.md) proposed. |
| 4 | **Should a role choose the model?** | No. Keep choosing by size. |

## Other options

| Option | Verdict |
| --- | --- |
| **Do nothing.** Put `%q(w=2)` or `%m:` in each macro. | Works today and is fine for one-off cases. You can't change the number in one place or per project. |
| **One shared role name** (recommended) | Small, and fixes the naming mismatch even if nobody writes a custom role. |
| **Full role definitions**, like Claude Code [subagents](https://code.claude.com/docs/en/sub-agents) or Codex [custom agents](https://developers.openai.com/codex/subagents) | Too much now. Those bundle a prompt, model, and permissions. SASE macros already carry most of that. |

**One cleanup:** your older task "Make plan/research agents have a weight of 1 and coder/phase agents a weight of 4?!"
is covered by `sase-286` plus step 1, including its per-project request. You can probably close it.

## What I checked

Code is `sase` at `ffd082e23d`. No SASE code or settings were changed.

- **Agent counts:** agent records and prompts on athena only. I sorted agents by name, bead, and prompt text, so
  treat the counts as close, not exact. Coders are missing from the chart because they are never a first turn.
- **Unsubmitted plans:** some of the 264 turns may have been stopped or replaced before they could submit one.
- **Project config test:** I ran SASE's role lookup with project config on, as in an agent run, and off, as in the
  TUI. I did not open the panel itself, because the Weight row doesn't exist yet.
- **`sase-286` details** come from its approved plan, not finished code.
- **Claude Code and Codex:** from search extracts of their docs, not the full pages.
