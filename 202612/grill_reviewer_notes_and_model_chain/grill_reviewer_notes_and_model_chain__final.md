# Better `#grill`: reviewer notes and a chain of reviewer models

> **Question:** How should `#grill` make the reviewer record its changes in sase
> variables and accept one or more models, and is the plan a good idea?
>
> **Lead:** `research.sase-23m.final`, 2026-12-23, bead `sase-23m`. Merges the
> [cdx](grill_reviewer_notes_and_model_chain__cdx.md),
> [cld](grill_reviewer_notes_and_model_chain__cld.md),
> [grk](grill_reviewer_notes_and_model_chain__grk.md) and
> [gem](grill_reviewer_notes_and_model_chain__gem.md) reports with new checks.

## Verdict

**Build it.** It is one edit to one macro in the chezmoi repo
(`home/dot_config/sase/sase.yml`), with no sase code change. The YAML is under
[Recommended solution](#recommended-solution).

- **Notes:** each reviewer sets `grill_notes`, a JSON list of one-line strings. `[]`
  means it reviewed the plan and changed nothing.
- **Models:** one repeatable `models` input. Reviewers run in the order given, each may
  edit, and only the last one proposes.
- **Default:** still one `codex/gpt-6.3-astra` review. The text grows from 41 to 55 words.
- **Handoffs omit `--name`.** A reused name breaks the chain, and plan feedback can
  trigger that even with one reviewer.
- **Main limit:** the notes do not appear on the plan approval screen. Bryan sees them in
  the Agents tab or with `sase var`.

## Is this a good idea?

**Notes: yes.** They are the more valuable half. The approval screen shows neither
output variables nor a diff of the reviewer's edits (I searched the plan gate and modal
code for both). Today the explanation exists only in the reviewer's final reply.

**Several models: yes, as an option.** One review has a good record. A second has none.
Bryan has launched `#grill` five times, always bare, all in bob-cli:

| Session | Planner | Time from review start to gate |
| --- | --- | ---: |
| `jr` | gemini-4-neon-xhigh | 7m 45s |
| `js` | gemini-4-neon-xhigh | 9m 07s |
| `k1` | gemini-4-neon-xhigh | 8m 07s |
| `k2` | gemini-4-neon-xhigh | 12m 16s |
| `kg` | opus | 14m 09s |

The cld report found that all five reviewers described substantive corrections. Those are
the reviewers' own claims. Each extra model probably adds a similar 8 to 14 minutes. If
second reviewers keep recording `[]`, stop using them.

**What I would do differently:** put the notes on the approval screen next. That is where
they would change a decision. It is a sase change, so keep it separate and do it once a
few real notes prove worth reading.

## What the new checks settled

### Omit `--name` on every handoff

All five planners chose `--name review` without being told to. `sase pipe` checks only
the characters and reserved words when it stages the handoff. The "already exists" check
runs at adoption, after the agent's turn has ended. I reproduced the error against `kg`:

```text
name_taken: Agent session member 'kg--review' already exists.
```

- **Two reviewers** can collide if both use `review`, as cld reported.
- **One reviewer** can collide too, which no report noticed. Plan feedback rebuilds the
  next prompt from the original one, which still contains the `#grill` text. The
  replanner is told to hand off again and may pick `review` again.

I traced the feedback path in code and did not trigger it live. Numbered names such as
`review1` would collide the same way on feedback. Without `--name`, SASE picks a free
one. The cost is a generic turn label instead of `review`.

I filed the underlying defect as `sase-23n`. This task does not depend on it.

### Keep the default a plain string and normalize it

Explicit values arrive as a list, but a default is passed through unchanged. Joining a
bare string default prints `c, o, d, e, x, …`. Both proposed fixes render correctly:

| Default | Runtime | Tooling |
| --- | --- | --- |
| `[codex/gpt-6.3-astra]` | Works | The editor validator rejects list defaults for model inputs, and `sase doctor` skips them |
| `codex/gpt-6.3-astra` plus one normalizing line | Works | Accepted, and `sase doctor` checks that the model is still valid |

Choose the string. gem's proposed change to `bind_input_args` would remove the extra
line, but this task does not need it.

### Keep the text short

grk, gem and cdx spell out more of the procedure, such as validation, exact commands or
the plan path. The five stored handoffs show that planners already supply this. They ran
147 to 552 words, and all five named the plan file, asked for validation, limited edits
to high-confidence improvements and told the reviewer to propose. The macro only needs to
state what planners would not guess: the variable, the order, no `--name`, and who
proposes.

### Put a strong model last

A plan proposed by a model below the `@large` floor gets an extra escalation turn first
(`decisions:escalation-floors`). I ran the live policy, assuming the session's model is
not pinned:

| Last reviewer | Result for tale and epic plans |
| --- | --- |
| `codex/gpt-6.3-astra` at xhigh, `opus` at xhigh, `agy/gemini-4-neon-xhigh` | Proposes directly |
| `sonnet` at xhigh, `grok/grok-4.7` at high | Escalates to `claude/opus@high` |
| `codex/gpt-6-luna` at xhigh | Escalates to `codex/gpt-6.3-astra@xhigh` |

## Where the reports disagreed

| Question | Decision | Why |
| --- | --- | --- |
| May every reviewer edit? (grk: only the last) | **Yes** | One rule for everyone, and it matches today's macro. Critique-only notes would not be "changes it made" |
| Parallel reviewers? | **No** | An agent has one turn and cannot wait to merge results (`decisions:single-turn-agents`) |
| Variable shape? (string, list or map) | **List of strings** | Renders as bullets, and `[]` is a clear "no changes". Nothing reads a richer schema |
| Clean context for later reviewers? (gem: yes) | **Leave the default** | Inherited chat carries the original instructions to each reviewer. Four of five past handoffs used it |
| Input name? (cdx: keep `model_name`) | **`models`** | It reads correctly for a list, and no recorded launch used the old name |

## Changes to the requirements

1. **Added:** a reviewer that changes nothing must still record `[]`. Otherwise "no
   changes" and "forgot" look the same.
2. **Added:** notes say why, not only what.
3. **Added:** handoffs omit `--name`.
4. **Clarified:** "one or more models" means one after another, not in parallel and not a
   pool to pick from.
5. **Changed:** the input type goes from `line` to `model`, so typos fail at launch. Bare
   `astra` is rejected because it is only a display name. Use the full ID.
6. **Changed:** `model_name` becomes `models`. An old `#grill(model_name=opus)` call would
   **silently review with Astra**, because unknown named arguments are ignored.

## Recommended solution

Replace the `grill` entry in chezmoi's `home/dot_config/sase/sase.yml`, keeping its place
in the sorted block:

```yaml
  grill:
    description: Have one or more models review a plan, in order, before it is proposed.
    input:
      models:
        type: model
        default: codex/gpt-6.3-astra
        repeatable: true
        description: Reviewer models, in order. The last one proposes the plan.
    content: |-
      {% set reviewers = [models] if models is string else models -%}
      Don't propose your plan yourself. Once it validates, use `/sase_handoff` (omit `--name`) to have it reviewed by `{{ reviewers | join("`, then `") }}`. {% if reviewers | length > 1 %}Each{% else %}The{% endif %} reviewer should make only improvements it has high confidence in, use `/sase_var` to set `grill_notes` to a JSON list of one-line strings saying what it changed and why (`[]` if nothing), and then {% if reviewers | length > 1 %}hand off to the next reviewer with these same instructions. Only the last reviewer proposes the plan{% else %}propose the plan{% endif %}.
```

**`#grill`** (55 words):

> Don't propose your plan yourself. Once it validates, use `/sase_handoff` (omit
> `--name`) to have it reviewed by `codex/gpt-6.3-astra`. The reviewer should make only
> improvements it has high confidence in, use `/sase_var` to set `grill_notes` to a JSON
> list of one-line strings saying what it changed and why (`[]` if nothing), and then
> propose the plan.

**`#grill:opus,codex/gpt-6.3-astra`** (71 words):

> Don't propose your plan yourself. Once it validates, use `/sase_handoff` (omit
> `--name`) to have it reviewed by `opus`, then `codex/gpt-6.3-astra`. Each reviewer
> should make only improvements it has high confidence in, use `/sase_var` to set
> `grill_notes` to a JSON list of one-line strings saying what it changed and why (`[]` if
> nothing), and then hand off to the next reviewer with these same instructions. Only the
> last reviewer proposes the plan.

A third model adds two words.

### How to check it

I rendered this YAML through the installed macro engine under a temporary name. After it
is applied, confirm the same results:

| Call | Expected |
| --- | --- |
| `#grill`, `#grill()` | Astra only, identical text |
| `#grill:opus`, `#grill(opus)`, `#grill(models=opus)` | Opus only, identical text |
| `#grill:opus,codex/gpt-6.3-astra` | Two reviewers, in that order |
| `#grill(astra)`, `#grill(opus,opsu)` | Fails with a model error |

Then run one real plan with `#grill` and one with two models. Every reviewer should have
`grill_notes`, and only the last should have proposed.

### Open questions, with defaults

| Question | Default |
| --- | --- |
| Show notes on the approval screen now? | No. Follow up after a few real runs |
| Wait for `sase-23n`? | No. Omitting `--name` avoids it |
| Change `bind_input_args` in sase? | No |
| Limit the number of models? | No. Two is a sensible maximum in practice, and the pipe chain limit (8 by default, 40 in the sase project) is the backstop |

## Not verified

- No agent has run the new text. Only its expansion was tested.
- No session has ever used two reviewers, so the relay between them is untried.
- Whether a second review improves plans enough to justify the wait.
