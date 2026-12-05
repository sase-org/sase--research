# Gates as executable decisions: a precise AND/OR model for the SASE blog

Independent research by **cdx**, 2026-12-05. Prepared for a new record in the Gates section of `sase_blog_zettel`. No other report or findings from this swarm were consulted. This report proposes writing; it does not add or change vault records.

## Recommendation

Use **“A Gate Is an Executable Decision”** as the new record's title. Keep the AND/OR idea, but describe it as the **composition of choices**, not Boolean evaluation of commands.

The essential distinction is:

> **OR separates alternative branches. AND groups compatible options within a branch. Choose one branch, select one or more of its options, and SASE runs the selected commands in their declared order.**

This is supported by both the live glossary and the implementation. In particular, `A AND B` allows **A alone, B alone, or both**. It does not require both. The selector explicitly accepts a non-empty subset of exactly one branch.[^selection] That qualification belongs in the record itself; relegating it to a footnote would leave the main analogy misleading.

The larger abstraction is a durable decision with executable consequences. Its power comes from combining review material, selectable commands, typed input, repeatable review actions, a recorded outcome, and optional continuation. The AND/OR query explains the choice structure; it does not explain the whole gate.

## What the album needs

I inspected the live album through Bob's read-only schema/query commands and dry-run previews. At inspection it contained **66 records**, with **two** in `section: gate`:

| Existing record | Current claim and role |
| --- | --- |
| **A Gate Never Blocks an Agent** | Explains why a checkpoint does not keep the asking model or its runner slot alive. |
| **Plan Mode is a Gate** | Identifies plan mode as an instance of a durable, command-backed primitive that a human or rule can answer. |

Both records currently contain their frontmatter claim and Bob's navigation line, with no explanatory body. The missing piece is therefore a constructive definition: **what the primitive contains and how its choices compose**. A new abstract record can supply that without repeating the lifecycle argument or expanding into a plan-mode tutorial.

The album describes itself as topic-sized pieces, one claim per record. Its required fields are `status`, `claim`, and `section`; `section: gate` supplies membership in Gates. It has both `walk_by: section` and `index_group_by: section`. The canonical new note belongs in `sase_blog_zettel/`, with `type: "[[record]]"` and `parent: "[[sase_blog_zettel]]"`. Bob maintains the index and navigation; album track pages are generated projections.[^bob]

The recommended title and claim passed `bob records new ... --dry-run --format json` with `status=seed` and `section=gate`. This was a preview only. Use `seed` to match the current collection unless Bryan chooses to promote it to `draft` during editing.

## The composition model, checked against the code

Consider this **illustrative custom gate**, whose commands would need to be supplied by its author:

```text
(export_pdf AND export_html) OR discard
```

The reviewer can export either format, export both, or discard the prepared output. The gate offers one export branch and one discard branch.

| Submitted selection | Valid? | Resulting command order |
| --- | --- | --- |
| `export_pdf` | Yes | PDF |
| `export_html` | Yes | HTML |
| `export_pdf`, `export_html` | Yes | PDF, then HTML |
| `export_html`, `export_pdf` | Yes | PDF, then HTML; submission order is normalized |
| `discard` | Yes | Discard |
| Nothing | No | `empty_selection` |
| Either export together with `discard` | No | `selection_crosses_branches` |

I ran a read-only probe against the checkout's actual parser and selection resolver. It enumerated all eight subsets of the three option IDs, accepted exactly the four choices above, rejected the empty and mixed-branch selections, and normalized reverse submission order. No gate was created and no option command was run.

Precisely, if a query contains branches `B₁, …, Bₙ`, a legal selection `S` satisfies:

```text
S is non-empty, and S is a subset of exactly one Bᵢ.
Execution order is that branch's declared order, restricted to S.
```

This makes “an exclusive choice between groups of compatible commands” a better technical description than “a Boolean formula.” The implementation's `OR` enforces exclusive branch selection; its `AND` supplies a group of selectable members.[^selection]

The parser is deliberately flat:

```text
query  := branch (OR branch)*
branch := option (AND option)*
          optionally wrapped in one pair of parentheses
```

`AND` binds more tightly than `OR`. Nested grouping, OR inside parentheses, duplicate option IDs, `NOT`, and shell operators such as `&&` and `||` are outside this language. My probe also confirmed rejection of `export_pdf AND (export_html OR discard)`, `(export_pdf OR discard)`, repeated IDs, and `export_pdf || discard`.[^query]

**Why the distinction matters:** `test AND deploy` does not encode “deployment requires tests,” because the reviewer may select `deploy` alone. If steps must run together, expose one option whose command implements the required sequence and checks its prerequisites. The query itself is not a dependency graph or an all-or-nothing transaction.

There is also no shell-style fallback: failure of the export branch does not select `discard`. In Bash, `a && b` runs `b` only after success of `a`, while `a || b` runs `b` only after failure of `a`. Those are exit-status control operators, unlike SASE's selection query. See the [GNU Bash manual, Lists of Commands](https://www.gnu.org/software/bash/manual/bash.html#Lists).

## The power that the query alone leaves out

| Capability | What it contributes to the abstraction | How much the record needs |
| --- | --- | --- |
| Reviewed material | A proposal can include previews and attachments, with hashes binding the bundle and its command resources. | “Review the proposal and its concrete consequences.” |
| Command-backed options | An option names an executable command. Selected commands run sequentially in query order. | Essential; explains how a choice becomes work. |
| Typed input and feedback | Options can request values such as an environment, path, count, or note. The shared executor validates inputs and structured results. | One short sentence; gates can collect decisions richer than yes/no. |
| Repeatable review actions | Inspect a diff, edit an accepted editable resource, or run a preview without answering the gate. Actions are distinct from terminal options. | One sentence; this shows the review loop. |
| Durable decision and execution records | The accepted choice is recorded before slower execution; the terminal result and journal record what happened. | Essential; approval and completion are separate facts. |
| Shared gate identity | TUI, CLI, Telegram, and mobile can address the same request through a shared execution path. Some gate kinds restrict particular actions to an appropriate surface. | “The decision belongs to the request, not a particular UI.” |
| Optional gate turn and continuation | A gate turn outlives its creating agent turn and can deliver the outcome to the configured successor. | One sentence and a link to the existing lifecycle record. |
| Eligible automatic decisions | A configured policy can answer a gate when its kind and adapter support that behavior. | Optional short qualification; do not imply every gate can auto-approve. |

These are current capabilities, not proposals. The gate documentation describes the bundle, inputs, actions, shared clients, and lifecycle; policy eligibility is explicit in the creation service.[^gates][^auto]

An option is an executable interface, not arbitrary prose that a later model must interpret. The executor launches the reviewed command as an argv array with `shell=False`, supplies JSON on stdin, checks its exit status, parses one JSON result, and validates the result schema. An authored executable can itself be a script. Thus the small query language can offer commands that do substantial work without becoming a general workflow language itself.[^runner][^execution]

Two details keep the abstract explanation honest:

1. **Accepted does not mean completed.** Decision acceptance has a separate receipt and lock; execution and terminal publication happen afterward. Identical accepted decisions can replay the receipt, while conflicting live decisions are rejected. Failed or abandoned attempts have explicit recovery semantics. Avoid saying that every command executes “exactly once.”[^receipt]
2. **A group is not an atomic transaction.** If a later selected command fails, earlier commands may already have taken effect. Execution stops at the failure. Resume skips options recorded complete and retries the remaining work; restart can rerun the selected sequence. The existing integrity tests explicitly cover this. No generic rollback is promised.[^execution][^retry]

A gate turn contains no LLM. Agent-side creation stages the handoff, the creating turn completes through host finalization, and then the host adopts it. A pending gate turn can retain the session's workspace claim, even though it does not keep the provider process or a runner slot alive. This nuance is compatible with the existing “never blocks” record, but rules out claiming that a pending gate holds **no resources at all**.[^lifecycle]

## Proposed record

The following is an editorial draft. Bob should supply creation metadata and its managed walk line when the record is eventually created. The content inside the draft is intentionally much shorter than this research report.

```yaml
parent: "[[sase_blog_zettel]]"
type: "[[record]]"
title: "A Gate Is an Executable Decision"
status: seed
claim: "A gate is a durable, executable choice: OR separates alternatives, AND groups compatible options, and the selected commands run in order."
section: gate
```

**Suggested body:**

A gate packages a decision together with the commands that carry it out. It gives the reviewer something to inspect, choices to make, and concrete consequences for those choices.

For example, a custom gate could offer:

```text
(export_pdf AND export_html) OR discard
```

`OR` separates alternative branches: export or discard. `AND` groups compatible options: export PDF, export HTML, or export both. You choose one branch and at least one option within it. When you select both exports, SASE runs their commands in the order shown. Here, `AND` means the options **can be combined**; it does not mean every option is mandatory.

A choice can also ask for typed input or feedback. Separate review actions let you inspect, edit, or preview the proposal repeatedly before deciding. Once you submit, SASE records your choice, runs its commands, and records their outcome. Approval and successful execution are separate facts; a later command can fail after an earlier one has taken effect.

The request persists independently of the interface used to answer it. When it belongs to a gate turn, it also outlives the asking agent turn and can pass its outcome to a configured successor. This makes the same primitive useful for a question, a plan review, or a custom operational decision. Eligible gates can also be answered by a configured policy.

See [[sase_blog_zettel/plan_mode_is_a_gate|Plan Mode is a Gate]] and [[sase_blog_zettel/a_gate_never_blocks_an_agent|A Gate Never Blocks an Agent]].

**End of suggested body.**

This draft gives each paragraph one job: definition, composition, richer review and durable execution, then lifetime and reuse. The syntax is an example that the reader can understand rather than the definition they must memorize. The non-mandatory meaning of `AND` is demonstrated immediately.

If the album is staying strictly at its current claim-only seed stage, add only the frontmatter claim above and retain this body as material for expansion. For a fleshed-out record, the body is the recommended treatment. Avoid adding a schema dump, filesystem layout, keybindings, a full custom-gate script, or the lifecycle status vocabulary; those belong in reference documentation.

## Editorial boundaries and confidence

**High confidence:** the AND subset rule, exclusive OR branches, ordering, flat grammar, command/result interface, separation of repeatable actions, and partial-failure behavior. These are supported by local source, existing tests, and the read-only parser/selector probe.

**High confidence:** fit to the album. The live schema, two existing Gates records, and proposed new metadata were inspected through Bob. A no-change `bob records update --dry-run` preview of each existing record returned `changed: []` and exposed its complete current Markdown. The new-record dry run exited zero; no vault write was performed.

**Interpretive recommendation:** “executable decision” is the proposed explanatory phrase, not a new official SASE term. “Compatible options” describes what authors should group together; the selector enforces branch membership, not semantic independence or safety of arbitrary command implementations.

**Deliberate limits:** this research did not create a live gate, execute illustrative export commands, run the full test suite, or inspect other swarm reports. Tests cited below were read as evidence, not represented as newly run. The read-only probe exercised the actual local parser and resolver. I consulted the Rust acceptance policy as well as the Python gate implementation; the query and subset resolver inspected here live in Python in this revision.

The governing SASE decisions were read through audited memory: `decisions:gates-never-block` and its partial superseder `decisions:handoffs-end-through-host-completion`. The Bob decision `decisions:album-tracks-are-stored-projections` establishes that generated track pages are not the authoring location. No implementation or memory change is recommended as part of this writing task.

## Source ledger

Repository claims are pinned to the checkouts inspected, rather than floating `main` links:

- SASE: `25d7ede23fe53bb568283b7fb90f8b758c9ac304`.
- sase-core: `9311bc4b1bff8dad8cc013484d2d988ae19ea163`.
- bob-cli: `2c83b5b72434ecbbb32d4a79836136c37ec5a11d`.
- Live Bob material: `bob records show sase_blog_zettel`, the two named records, a scoped gate-record Dataview query, and dry-run previews on 2026-12-05. The source note identities are `sase_blog_zettel.md`, `sase_blog_zettel/a_gate_never_blocks_an_agent.md`, and `sase_blog_zettel/plan_mode_is_a_gate.md`.
- Audited memory: SASE gate glossary and decisions roster; the two gate lifecycle decisions; Bob album/record glossary, decisions roster, and stored-projection decision.

[^selection]: [SASE selection resolver](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/notification_gates/selection.py), `resolve_selection`: validates non-empty selection, membership in one branch, and query-order execution.

[^query]: [SASE query parser](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/notification_gates/query.py) and [parser contract tests](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/tests/test_gate_option_query.py).

[^gates]: [Command-backed interaction gates](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/docs/reference/automation/notification-gates.md), especially “Gate inputs,” “Gate actions,” and “Fast decision acceptance.” The overview also lists typed gate kinds and client restrictions.

[^runner]: [Command runner](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/notification_gates/command_runner.py), `run_owned_command`, and [option attempt execution](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/notification_gates/attempts.py), `execute_one_option`.

[^execution]: [Gate executor](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/notification_gates/executor.py), `execute_gate_selection`, including its documented recovery contract and the selected-option loop; [execution tests](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/tests/test_notification_gate_execution.py).

[^retry]: [Executor integrity tests](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/tests/test_gate_executor_integrity.py), `test_partial_and_branch_offers_resume_and_restart` and `test_restart_reruns_every_option_in_the_branch`. These show that resume retries the failed option after replaying the earlier recorded result. The broad prose bullet in the overview about retrying archive preparation alone should not be generalized to command-stage failures.

[^receipt]: [Decision receipt adapter](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/notification_gates/decision.py) and [Rust acceptance policy](https://github.com/sase-org/sase-core/blob/9311bc4b1bff8dad8cc013484d2d988ae19ea163/crates/sase_core/src/gate_decision/policy.rs).

[^auto]: [Automatic gate evaluation](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/src/sase/notification_gates/service_evaluation.py), especially `should_auto_execute`: explicit enabling, policy outcome, and adapter acceptance are all required.

[^lifecycle]: [Gate turns and continuation](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/docs/reference/automation/notification-gates.md#gate-turns-and-continuation), read alongside the audited governing decisions named above.

[^bob]: [Bob albums and record notes](https://github.com/bobs-org/bob-cli/blob/2c83b5b72434ecbbb32d4a79836136c37ec5a11d/docs/records.md), especially “Albums,” “Album tracks,” and “bob records,” plus the live schema and previews described in the source ledger. Bob owns generated indexes, walk lines, and track pages; the record is the durable authored item.
