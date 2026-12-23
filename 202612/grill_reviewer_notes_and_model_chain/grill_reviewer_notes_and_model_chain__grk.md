# Grill should note its edits, and extra models should only criticize

Question: how should `#grill` grow a change note and accept more than one model, without making the default expansion worse or the multi-model expansion a wall of text?

Recommendation: keep `#grill` as one prompt-part macro in Bryan's config. Make the model input a repeatable `model` list whose default is still a single Astra reviewer. Have that reviewer edit, record one `grill_note` variable, and propose. When more than one model is named, every model except the last is critique-only, and only the last edits and proposes. Do not build a parallel review workflow.

This is a good idea in that narrower shape. Stacking extra editors on one plan file is not.

## What `#grill` is today

`sase macro show grill` (config source `~/.config/sase/sase.yml`, hosted at `bbugyi200/dotfiles` `home/dot_config/sase/sase.yml` line 118) defines one optional `line` input, `model_name`, default `codex/gpt-6.3-astra`. The body is two sentences: before proposing, hand off to that model; it may edit the plan if it has high confidence; then it proposes.

Measured expansions on the live macro:

| Invocation | Result |
| --- | --- |
| `#grill` | Names `codex/gpt-6.3-astra`. About 42 words. |
| `#grill(codex/gpt-6.3-astra)` and `#grill(#codex)` | Same text. `#codex` is the config macro whose body is `codex/gpt-6.3-astra`, and argument macros expand before the template renders. |
| `#grill:opus` | Substitutes the literal `opus`. |
| `#grill:@xlarge` | Substitutes the literal `@xlarge`. |
| `#grill(codex/gpt-6.3-astra, anthropic/claude-opus-4.6)` and `#grill:opus,sonnet` | Hard error: 2 positionals, 1 declared input. |
| `#grill:#codex` | Does not pass an argument. The trace shows `#grill` with no args, and `:#codex` is left in the prompt. A leading `#` is not a colon-argument. |

The live file is a regular file, not a symlink. Editing only `~/.config/sase/sase.yml` will drift from the dotfiles source that `sase macro show` points at.

The Bob note `sase.md#^better-grill` adds no design beyond the bead. The title asks for notes via sase variables. The checkbox asks for one or more model names, with Astra remaining the default and the expansion staying as good as it is now.

## Constraints that pick the mechanism

`#grill` is a macro invocation: prompt text expanded before the planner sees it. It is not a workflow. The plan file does not exist until the planner writes it, so the review cannot be a launch directive on the planner.

A running agent is one turn (`decisions:single-turn-agents`). `sase pipe` and `sase plan propose` both stage a handoff and end the turn (`decisions:handoffs-end-through-host-completion`). `sase pipe` is explicitly one successor, serially, in the same workspace (`docs/reference/cli/pipe.md`). The planner can start a chain. It cannot fan out, wait, and merge.

Native subagents are the wrong reviewer. Only a host-launched root may propose and declare (`decisions:helpers-return-roots-declare`). The handoff has to be `sase pipe`, which is what `/sase_handoff` already wraps. The expanded prompt should say that, because "hand-off" alone is easy to implement as a helper that is not allowed to propose.

Repeatable inputs already exist. The last positional may set `repeatable: true`, and an explicit value is always a list, including a single value (`docs/reference/macros/arguments.md`). A bare call uses the YAML default as stored, without re-validating it. A one-element list default and a one-argument call therefore have the same shape, which is what the default-expansion requirement needs.

`type: model` accepts a token `%model` would route without the silent default-provider fallback. Probed with the installed binder: `codex/gpt-6.3-astra`, `opus`, `sonnet`, `gpt-6.3-astra`, `@large`, `@xlarge`, `claude/opus@xhigh`, `agy/gemini-4-neon-xhigh`, and `grok/grok-4.7` pass. `astra`, `codex`, `#codex`, `@cheaper`, and `opsu` fail, with a suggestion when one exists. `#grill(#codex)` still works under `type: model`, because the argument expands to `codex/gpt-6.3-astra` before validation. `#grill(#codex, opus)` binds both.

Do not "improve" the default to `@large` or `@xlarge`. Those aliases rotate and fall back across providers (`decisions:size-alias-effort-ladder`). `@xlarge` is Opus, then Astra, then Carbon. The requirement asks for Astra.

The effective `max_agent_pipe_chain` on this machine is 40. A few reviewers fit. The limit is not the design problem.

`sase var set` is the right note channel. Each agent has its own map, shown in the TUI and the Telegram completion message. A string leaf is capped at 8 KiB, and a variable at 64 KiB. Notes are small handoff values. The plan body is the wrong place for them: the approval gate already diffs the plan, and a second copy drifts.

A later reviewer does not see the previous note unless the handoff prompt quotes it or the successor knows the previous agent name and runs `sase var get`. Quoting is the contract that survives a model that does not go looking. `--value` does not split on `=`. Prefer `--value-file` so bullets stay bullets.

## Critique

The note is the part worth doing. Today a grill pass can rewrite a plan and leave Bryan with a diff and no judgment. A short `grill_note` ("changed X, refused Y, left Z") is the sentence the diff does not contain. The same config file already tells another macro to record ranked task choices in sase variables, so this matches an existing habit.

The high-confidence bar is also worth keeping. Spell out "if and only if". The current "iff" reads like a typo, and it is the main defense against a reviewer touching the plan to look useful.

Multi-model input is a good power-user switch and a bad default. One strong reviewer (Astra) that may edit, then proposes, matches the current macro and is the right cost. A second and third editor on the same file is order-dependent, slow (the waits add), and likely to undo the previous edit. Independent critiques are the useful part of a second model. File edits should stay with one model.

The current two sentences are also under-specified, even for one model:

- They never say the planner must not call `sase plan propose` itself. A planner that proposes and pipes creates two gates.
- They never name `sase pipe`, so the handoff skill's "user asked me to hand off" trigger is only implied, and a native subagent is an available misreading.
- They never say to omit `--fresh`. The default pipe forks the chat, which is what the reviewer needs. A clean context drops the reasoning that is not in the file.
- They never tell the planner to put the contract inside the pipe prompt. The successor does not see `#grill`. It sees only what the planner copies.

I would not build a new host feature, a clan, or a `%alt` fan-out for this. Those run at launch, before a plan exists, or they require the planner to stay alive and wait, which a turn cannot do. `#research_swarm` is a different shape: several researchers write separate reports, and a lead synthesizes. Grill has one plan file and one proposer. Parallel reviewers would need a synthesizer turn the current handoff tools do not schedule.

I would also not keep `type: line`. A typo then becomes the model name inside a long planning turn. `type: model` fails at expansion. The breakage is small and called out below.

## Adjustments to the requirements

These are narrower than the bead text. Each one is intentional.

1. **One variable, not "some variables".** The key is `grill_note`, a short string of bullets, set by every reviewer on itself. Same key on every hop so a scan of the session is boring. Do not set `artifacts`. Do not invent a JSON schema until something reads one. Do not copy the note into the plan body.
2. **One editor.** With one model, that model may edit, notes, and proposes, as today. With two or more, only the last model may edit, and only the last model proposes. Earlier models leave the files untouched, write a critique note, and pipe onward. This replaces "each extra model reviews and improves the plan" with "each extra model reviews; one model improves."
3. **Rename the input to `models`.** Type `model`, `repeatable: true`, default `["codex/gpt-6.3-astra"]`. Positional `#grill` and `#grill(codex/gpt-6.3-astra)` stay valid. `#grill(model_name=...)` stops working. I found no in-repo caller of the named form. Bare `astra` and bare `codex` start failing validation; neither is a model token the pipe would route. `#grill(#codex)` keeps working.
4. **The planner's turn ends at the first pipe.** It must not propose. The successor must not pass `--fresh`.
5. **No cap inside the macro.** Honor every named model, in order. More than three is usually worse, but a silent slice would drop models Bryan typed. The chain limit of 40 is the only hard stop, and it already exists.
6. **No sase-core change.** This is the config macro. A unit test in the sase repo cannot see `~/.config/sase/sase.yml`.

## Rejected alternatives

- **Every named model edits, last one proposes.** Smallest reading of the checkbox. Produces review thrash. The note would then have to explain other models' edits as well as its own. Rejected.
- **Parallel `sase run` reviewers, planner synthesizes.** The planner cannot wait, and helpers must not propose. Rejected on `decisions:single-turn-agents` and `decisions:helpers-return-roots-declare`.
- **A real workflow that launches reviewers after the plan file exists.** That is a new runtime, not a concise prompt. The bead does not justify it.
- **Expand a full paragraph per model.** Cost grows with N in the planner prompt, which is the thing the checkbox says to keep concise. One contract, plus a joined order sentence, stays flat.
- **Default `@xlarge` or `@large`.** Those are pools, not Astra.
- **Keep `type: line` so any string works.** Saves `#grill(astra)` and delays failure until the pipe. Not worth it.

## Recommended macro

Edit the chezmoi source for `home/dot_config/sase/sase.yml` and apply it, so the live config and the dotfiles repo match. Replace the `grill` entry. The `macros` map is keep-sorted; the key stays `grill`.

```yaml
grill:
  input:
    models:
      type: model
      default: ["codex/gpt-6.3-astra"]
      repeatable: true
      description: Reviewer models, in order. Bare #grill is one Astra reviewer.
  content: |-
    {%- set ns = models if models is sequence and models is not string else [models] -%}
    {%- if ns|length == 1 -%}
    Before proposing your plan, hand off to {{ ns[0] }}. Use your /sase_handoff skill: `sase pipe --model {{ ns[0] }}`. Do not pass `--fresh`. Do not propose on this turn.

    The handoff prompt must name the plan file and say: edit the plan only for an improvement you have high confidence in; otherwise leave the files unchanged. Record one short note with `sase var set grill_note --value-file -` (what you changed, or that you changed nothing, and anything you refused; a few bullets, not a copy of the plan). Then propose with `sase plan propose`.
    {%- else -%}
    Before proposing your plan, hand the plan through these reviewers, in order: {{ ns|join(', then ') }}. Use your /sase_handoff skill to `sase pipe --model {{ ns[0] }}` only. Do not pass `--fresh`. Do not propose on this turn.

    The handoff prompt must name the plan file and carry this contract, including the order ({{ ns|join(', then ') }}):
    - Only {{ ns[-1] }} may edit the plan, and only for an improvement it has high confidence in. Every earlier reviewer leaves the files unchanged.
    - Each reviewer records one short note with `sase var set grill_note --value-file -`: what you recommend or changed, or that you had nothing to add, and anything you refused. A few bullets, not a copy of the plan. Paste your note into the next handoff prompt.
    - If you are not {{ ns[-1] }}, pipe to the next model with this same contract. Only {{ ns[-1] }} proposes, with `sase plan propose`.
    {%- endif -%}
```

The string-guard on `models` matters. In Jinja a string is a sequence, and a scalar default would otherwise be joined character by character. The list default makes the guard idle on the paths above. Keep it.

I rendered this template through the real binder, using `--value` instead of `--value-file`. The two forms differ by those words only.

| Call | Expansion |
| --- | --- |
| `#grillx` | 86 words, 543 characters. Names Astra once as the pipe target and once as the reviewer. |
| `#grillx(codex/gpt-6.3-astra)` | Byte-identical to the bare call. |
| `#grillx(@xlarge)` | Same one-model branch, target `@xlarge`. |
| `#grillx(opus, codex/gpt-6.3-astra)` | 142 words, 897 characters. Pipes only to `opus`. Only Astra may edit or propose. |
| `#grillx:opus,sonnet,grok/grok-4.7` | Same multi branch. Order is opus, then sonnet, then grok. Length stays flat as names are added. |
| `#grillx(#codex)` and `#grillx(#codex, opus)` | Bind `codex/gpt-6.3-astra`, then opus on the second call. |
| `#grillx(astra)` and `#grillx(opus, astra)` | Expansion error from `type: model`, before a planner starts. |

The bare expansion is longer than today's 42 words. The added sentences are the pipe command, the ban on proposing twice, the ban on `--fresh`, and the exact variable command. That is the improved default, not a second essay. The multi-model text does not repeat the contract per model.

The note command the contract should show:

```bash
sase var set grill_note --value-file - <<'EOF'
- changed: <one line, or "nothing">
- refused: <one line, or "nothing">
EOF
```

## How to check it

After the config is applied:

- `sase macro expand '#grill'` and `sase macro expand '#grill(codex/gpt-6.3-astra)'` print the same Astra text, including `grill_note` and `sase plan propose`, and do not mention a second model.
- `sase macro expand '#grill(opus, codex/gpt-6.3-astra)'` names opus first, says only Astra may edit, and says only Astra proposes.
- `sase macro expand '#grill:opus,sonnet'` succeeds.
- `sase macro expand '#grill(#codex)'` still resolves through the `codex` macro.
- `sase macro expand '#grill(astra)'` fails at expansion.
- `sase macro show grill` reports `models…?: model` and the Astra default.

No sase repo test covers this file. Do not add one.

## What the planner should not do

Do not change Rust, the macro binder, or pipe. Do not add a workflow. Do not launch a clan. Do not put grill notes in plan frontmatter. Do not switch the default off `codex/gpt-6.3-astra`.
