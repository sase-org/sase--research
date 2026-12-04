---
title: "Agent Hijack: preserve the work when a turn needs intervention"
researcher: cdx
date: 2026-12-04
task: "sase_blog.md#^agent-hijack-record"
---

The strongest claim is about preserving the user's recovery choices when an agent needs intervention. Agent Hijack makes that concrete by separating the stopped turn from its retained workspace and the successor that may take over. The appropriate section is `turn`, the album's exact value for **🔁 Turn < Session < Clan < Tribe**.

This report was researched independently. I did not consult the other swarm researchers' reports, transcripts, summaries, or findings. I read the shared Bob inputs through read-only Bob commands, consulted both projects' memory through audited SASE reads, inspected SASE documentation and selected implementation/tests, and checked three external primary sources. I did not create or edit a Bob record.

The source task explicitly says: “Add ‘Agent Hijack’ record to ‘turns’ section of [[sase_blog_zettel]]!” The block is `sase_blog.md#^agent-hijack-record`; the query returned no child-note text. This already establishes the intended placement. `bob records show sase_blog_zettel` confirms that the schema requires `status`, `claim`, and `section`, and that the section token is singular `turn`, not `turns`.

The bob-cli `glossary:record-note` strand defines a record as a durable, schema-backed item in its album's folder, with `type: "[[record]]"` and its album as `parent`; observations can live in optional Notes. It does not require the claim to be a slogan or exactly one sentence. Here, three sentences can express the principle, the mechanism, and the recovery distinction without turning the field into a command reference. The corresponding [bob-cli record documentation](https://github.com/bobs-org/bob-cli/blob/e05de38ae8b5673e2054adad77c681c9a8e8beab/docs/records.md) was read locally from the opened checkout.

Existing records make the editorial role clear:

| Existing record | Section | What it already contributes |
| --- | --- | --- |
| `agents_are_single_turn` | `turn` | One provider run is one turn; longer work continues through mechanical handoffs. |
| `turn_session_clan_tribe` | `turn` | Defines the units of execution and organization. |
| `the_fork_macro` | `turn` | Introduces continuation through `#fork`. |
| `finalizers` | `turn` | Describes the supported paths for ending a turn. |
| `delete_stuff` | `future` | Explicitly questions retaining features such as agent hijacking. |

Agent Hijack should add the **human intervention and recovery** case to this group. A second taxonomy definition would repeat existing material. A claim mainly about switching models would understate the retained-workspace behavior and overlap the multi-provider discussion. My suggested narrative position is after the turn/session explanation and near the fork/finalizer notes; this is an editorial suggestion, not a proposed change to album ordering.

The `delete_stuff` record is important counterevidence to a promotional framing. Its claim says Bryan should probably delete features such as agent hijacking before adding more. That is a reason to describe the feature accurately and leave its cost-benefit judgment open. These notes can coexist: one explains the capability; another questions whether its complexity earns its place. There is no evidence here for saying Bryan uses hijacking frequently, that it saves a measured amount of time, or that its current implementation should necessarily survive simplification.

The technical evidence supports a specific, bounded claim. SASE's [Agent Hijack glossary](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/docs/reference/glossary.md#agent-hijack) and [session recovery documentation](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/docs/reference/agents/agent-sessions.md#hijack-recovery) describe these behaviors:

| Behavior | Consequence for the wording |
| --- | --- |
| Hijack stops the occupying turn and retains its workspace claim, uncommitted work, visible row, and recovery evidence. | “Stop the turn and retain the work for recovery” captures the essential mechanism. |
| Continue launches a successor in the held workspace. Instruct changes its continuation prompt; Escalate can select a different model. | Say “continue in a new turn.” The killed process is never resumed. |
| Restart uses a fresh workspace; Dismiss releases the held workspace. Both normally require verified recovery snapshots. | Continuing, starting over, and dismissing are distinct choices. |
| Finalizing turns and certain pending handoffs latch until a safe boundary. | Avoid “instantly stop any agent at any time.” |
| The successor inherits repository responsibilities and context; transcript availability and budget can require a brief. | Avoid “all context is preserved perfectly.” |
| Snapshot capture can fail, and an explicit discard override exists. Holds can expire after snapshot verification. | Avoid “lossless,” “forever,” and unconditional promises that work can never be lost. |

The [recovery panel](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/docs/reference/tui/agents-tab-modes.md#hijack-recovery-panel) also offers diff inspection and a shell. Those make the feature intelligible as a place to inspect and choose the next step. The claim needs only “inspect the partial changes”; the keybinding, menu inventory, escalation ladder, and timeout belong in supporting notes or documentation.

This account agrees with the governing SASE decisions `decisions:single-turn-agents`, `decisions:adapters-normalize-harnesses`, and `decisions:handoffs-end-through-host-completion`, read through `sase memory read`. Work outliving a provider turn continues through host mechanisms, and finalization precedes adoption of staged handoffs. Hijack recovery fits that lifecycle: a successor receives retained work, while finalization boundaries still matter.

Selected local code and tests corroborate the contract. [Stop-outcome tests](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/tests/test_agent_hijack_stop_outcomes.py) assert that successful hijacks keep the workspace pinned, surviving processes produce a blocked stop, and snapshot failure can still leave the workspace held. [Release-snapshot tests](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/tests/test_agent_hijack_recover_release_snapshot.py) cover refreshed snapshots and refusal when snapshot verification fails. [Recovery inheritance code](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/src/sase/agent/hijack/_recovery_successor_common.py) keeps predecessor verification verdicts out of the successor. These files were inspected, not executed; this is evidence of the implemented contract and intended checks, not a fresh end-to-end reliability measurement.

External research helps calibrate the general principle without making an unsupported novelty claim:

- Microsoft's human-AI interaction guidelines distinguish easy dismissal from easy correction and recovery. Hijack's stop-and-inspect behavior fits that established design concern. This supports writing about meaningful intervention, but does not prove this particular feature improves outcomes. [Microsoft Research, “Guidelines for human-AI interaction design”](https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design/).
- Anthropic's work on long-running coding agents emphasizes leaving artifacts that allow a fresh session to understand earlier work. That supports distinguishing the lifetime of a run from the continuity of the work. Its examples concern planned session transitions; they do not establish that arbitrary interruptions are harmless. [Anthropic, “Effective harnesses for long-running agents,” November 26, 2025](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents).
- LangGraph already supports persisted state and human intervention through interrupts. Its documentation also explains that the interrupted node begins again on resumption and that preceding side effects need care. This argues against claiming that recoverable interruption is unique to SASE, and reinforces the need to describe SASE's own successor-turn semantics precisely. [LangChain, “Interrupts”](https://docs.langchain.com/oss/python/langgraph/interrupts).

My synthesis is that the useful architectural point is **retaining the work as something the user can inspect and reassign after stopping a run**. This is more specific than “humans remain in control,” and more durable than a list of recovery buttons. It also avoids implying rollback of external effects, successful rescue of every stalled task, or guaranteed improvement from selecting another model.

A short illustrative example could live in Notes: a turn has made several promising edits but is repeating an unproductive approach; the user hijacks it, inspects the diff, and gives a successor revised guidance in the retained workspace. Label this as an example, not an observed incident. The essential choice is whether to build on those changes or start fresh after preserving recovery evidence.

I would omit the full action list from the claim and keep the snapshot detail to one clause. Three sentences are justified here because “continue” and “restart” are easy to confuse. The final wording below describes the normal supported path; the report's caveats explain its limits.

**Recommended claim:**

> Stopping an agent should preserve the option to keep its work. SASE's Agent Hijack stops the current turn and holds its workspace so I can inspect the partial changes, revise the instructions, or continue with a different model. Continuing starts a new turn in that workspace; starting over or dismissing the run requires a verified recovery snapshot before releasing it.

**Recommended section:** `turn` — **🔁 Turn < Session < Clan < Tribe**.
