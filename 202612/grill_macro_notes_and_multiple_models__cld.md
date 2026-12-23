# Better `#grill`: reviewer notes in sase variables, and more than one reviewer model

> **Research query:** Decide the best way to make `#grill` (1) tell the reviewing agent to
> leave notes about its changes in sase variables and (2) accept one or more model names,
> keeping astra as the single default. Critique the plan and recommend a solution.
>
> **Researcher:** `research.sase-23m.cld` (claude/opus), 2026-12-23. Bead: `sase-23m`.

## Bottom line

Build it. It is one edit to one macro in the chezmoi repo
(`home/dot_config/sase/sase.yml`), with no sase code change. The exact YAML is in
[Recommended solution](#recommended-solution).

- **Notes:** each reviewer sets `grill_notes`, a JSON list of one-line strings, before it
  hands off or proposes. `[]` means "I reviewed it and changed nothing".
- **Models:** one repeatable `models` input. Several models review **in sequence**, and
  the last one proposes the plan.
- **Two traps to avoid**, both reproduced below: a plain string default breaks the
  repeatable input, and two reviewers that both use the name `review` break the chain.
- **Main limit:** the notes will not appear in the plan approval notification. Bryan has
  to open the session in the Agents tab, or run `sase var get`, to see them.

## How `#grill` works today

It is a personal config macro with one input, `model_name` (type `line`, default
`codex/gpt-6.3-astra`). It expands to 41 words telling the planner to hand off to that
model, which reviews, edits if confident, and proposes.

Prompt history holds five launches, all bare `#grill`, all in bob-cli, 18 to 22 December.
All five reached a plan gate:

| Session | Planner | Review time | What the reviewer reported changing |
| --- | --- | ---: | --- |
| `jr` | gemini-4-neon-xhigh | 7m 45s | Verification commands, emoji encoding, stronger walk test |
| `js` | gemini-4-neon-xhigh | 9m 07s | Test expectations, docs coverage, numeric zone comparison |
| `k1` | gemini-4-neon-xhigh | 8m 07s | Lua URL parsing, landing check, jump history, bounded lookup |
| `k2` | gemini-4-neon-xhigh | 12m 16s | Pre-sync checks, rehearsal isolation, rollback safety |
| `kg` | opus | 14m 09s | Confirmation gaps; epic grew from 8 to 11 phases |

Review time is the gap between the review turn and its gate turn (median 9m 07s).

What this shows:

1. **The macro earns its cost.** Every review reported substantive corrections, several
   backed by reproduced failures. These are the reviewers' own claims; I did not re-verify
   them.
2. **The notes gap is real.** Each reviewer explained its changes only in its final reply.
   None set an output variable. The stored notifications for these sessions contain the
   plan or epic approval and, for `k2`, the coder's completion. None came from a review
   turn, so that reply is easy to miss.
3. **All five planners chose `--name review`.** Harmless with one reviewer, fatal with two.
4. **Four of five handoffs inherited the planner's chat**; `kg` used `--fresh`.

## Is this a good idea?

**Notes: yes, clearly.** They answer "what did the second model change?" at almost no
cost, and `sase var list --key grill_notes` later shows whether reviews are worth it. One
caution: notes are the reviewer's own account, not a diff.

**Multiple models: yes, as an option, not a habit.** The first review has five good
results behind it. The second has none. Each extra model probably adds about 8 to 14
minutes, judging only from astra's times.

Outside evidence points the same way, but it is about benchmarks, not plan review, and I
read search summaries rather than the full papers:

- Models correct their own reasoning poorly without external feedback
  ([Huang et al.](https://arxiv.org/abs/2310.01798)), and evaluators tend to favour their
  own output ([Panickssery et al.](https://arxiv.org/abs/2404.13076)). Both support a
  reviewer that is a different model from the planner.
- Extra refinement rounds tend to flatten out after a few
  ([HyperAgent](https://arxiv.org/abs/2510.10611),
  [MARINE](https://arxiv.org/abs/2512.07898)). That argues for two reviewers, not five.

The new notes supply the missing evidence. If a second reviewer keeps returning `[]`, stop
using one.

## Design choices

### How several models should review

| Option | Verdict | Reason |
| --- | --- | --- |
| **In sequence, last one proposes** | **Choose** | One writer at a time, and `sase pipe` already works this way |
| In parallel, then merge | Reject | Needs launch approval, a wait and a merge step to combine edits to one file |
| Model pool, one picked | Reject | That is still one reviewer |
| Separate macro for several models | Reject | Two texts to keep in step |

Order matters. The last model proposes, so **put the strongest last**. A tale or epic plan
proposed from below the `@large` floor can trigger an automatic escalation turn first
(`decisions:escalation-floors`).

Chain length is not a practical limit. `max_agent_pipe_chain` is 8 by default (which
applies in bob-cli) and 40 in the sase project.

### Trap 1: the default must be a list

I bound and rendered both forms with the installed sase:

| `default:` | Bare `#grill` gives | `models \| length` |
| --- | --- | ---: |
| `codex/gpt-6.3-astra` | the bare string, so `join` prints `c, then o, then d…` | 19 |
| `[codex/gpt-6.3-astra]` | a one-item list | 1 |

Explicit values always arrive as a list, but a default is passed through untouched. With
the string form, the most common call would silently take the several-models branch. The
list form also displays correctly in `sase macro show`. `sase macro list` prints it as
`['codex/gpt-6.3-astra']`, which is cosmetic.

### Trap 2: each reviewer needs its own name

`sase pipe --name` uses the name as given. Resolving a second `review` member against the
real `kg` session returned:

```text
AgentSessionAttachError name_taken: Agent session member 'kg--review' already exists.
```

`review2` resolved normally. From reading the code, `sase pipe` does not check this when
it stages. The error comes at adoption, **after the reviewer's turn has ended**, so the
handoff is held and the run ends as failed with the plan unproposed. Since five of five
planners picked `review`, the several-models text must ask for distinct names.

### What to store, and where it shows

`grill_notes` as a JSON list of strings is enough. A map with model, severity and section
would cost prompt words, and sase already records each reviewer's model.

Every reviewer uses the same key. Variables belong to one agent, so nothing is
overwritten, and the session's OUTPUT VARIABLES panel groups them by member.

| Where Bryan looks | Shows `grill_notes`? |
| --- | --- |
| Agents tab, session's OUTPUT VARIABLES | Yes, per reviewer |
| Published agent pages | Yes |
| `sase var get '<session>--review1'`, `sase var list --key grill_notes` | Yes |
| Plan or epic approval notification | **No** |
| Coder's completion message | No, only the coder's own variables |

These come from reading the rendering code, except the CLI display, which I ran with
sample notes. I could not check the Telegram plugin's source.

## Changes to the requirements

1. **Added: `[]` when nothing changed.** Otherwise "no changes" and "forgot" look alike.
2. **Added: say why, not only what.** The reason is what helps at approval time.
3. **Added: distinct handoff names when there are several models.** See trap 2.
4. **Changed: `model_name` becomes `models`, type `model`.** Typos now fail at launch with
   a suggestion instead of reaching the planner. This breaks `#grill(model_name=…)`, which
   no recorded launch uses.
5. **Clarified: "one or more" means in sequence,** with the last model proposing.
6. **Changed: the default expansion grows from 41 to 62 words.** Almost all of the growth
   is the notes instruction. The "high confidence" rule is kept word for word.

## Recommended solution

Replace the `grill` entry in chezmoi's `home/dot_config/sase/sase.yml`, keeping its place
in the `keep-sorted` block:

```yaml
  grill:
    description: Have one or more models review and improve the plan before it is proposed.
    input:
      models:
        type: model
        default: [codex/gpt-6.3-astra]
        repeatable: true
        description: The models that review the plan, in order. The last one proposes it.
    content: |-
      Before proposing your plan, hand it off to {% if models | length > 1 %}these models, one at a time and in this order: {{ models | join(", then ") }}. Each one{% else %}the {{ models[0] }} model, which{% endif %} should review the plan and improve it (iff it can find improvements it has high confidence in). It should then use your `/sase_var` skill to set `grill_notes` to a JSON list of one-line strings, one per change, saying what it changed and why (`[]` if nothing), and {% if models | length > 1 %}hand off to the next model with these same instructions and a new `--name` (`review1`, `review2`, ...). The last model should propose the plan{% else %}propose the plan{% endif %}.
```

It stays a single paragraph because Bryan types `#grill` in the middle of a line.

**`#grill`** (62 words):

> Before proposing your plan, hand it off to the codex/gpt-6.3-astra model, which should
> review the plan and improve it (iff it can find improvements it has high confidence in).
> It should then use your `/sase_var` skill to set `grill_notes` to a JSON list of one-line
> strings, one per change, saying what it changed and why (`[]` if nothing), and propose
> the plan.

**`#grill:opus,codex/gpt-6.3-astra`** (94 words):

> Before proposing your plan, hand it off to these models, one at a time and in this
> order: opus, then codex/gpt-6.3-astra. Each one should review the plan and improve it
> (iff it can find improvements it has high confidence in). It should then use your
> `/sase_var` skill to set `grill_notes` to a JSON list of one-line strings, one per
> change, saying what it changed and why (`[]` if nothing), and hand off to the next model
> with these same instructions and a new `--name` (`review1`, `review2`, ...). The last
> model should propose the plan.

### How to check it

1. Expand `#grill`, `#grill:opus`, `#grill:opus,codex/gpt-6.3-astra` and
   `#grill(nosuchmodel)`. The last must fail with a model error.
2. Run one real plan with bare `#grill`, then one with two models. No live agent has run
   the new text yet, and a chain of two reviewers has not been tried.
3. In each session, confirm that every reviewer has `grill_notes`, that the names differ,
   and that only the last reviewer proposed.

### Follow-ups, not part of this task

I filed no beads for these; the lead or planner should decide.

- **`sase pipe` should reject a taken `--name` when it stages**, while the agent can still
  choose another. This is a bug in its own right and would make trap 2 harmless. If it is
  fixed first, the naming clause can be dropped from the macro.
- **Show `grill_notes` on the plan approval gate.** That is where the notes matter most.
  Wait until a few real runs show they are worth reading.

## What was not verified

- Whether models reliably follow the new text. Only its expansion was tested.
- The value of a second reviewer. No session has had one.
- The end state after a name collision. I reproduced the error itself, but read the
  held-handoff behaviour from the code rather than triggering it.
