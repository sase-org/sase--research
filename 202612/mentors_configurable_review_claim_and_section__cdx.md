---
title: "Mentors: a configurable review workflow — claim and section recommendation"
date: 2026-12-04
researcher: cdx
scope: "Independent research for sase_blog.md#^record-mentors"
---

# Mentors: a configurable review workflow

My recommendation is to give **Mentors** a short record in **VCS**, whose current schema value is **`project`**. The useful claim is that SASE makes the review process configurable, carries findings into an interface where the user can select them, and passes the accepted findings to a separate implementation agent. This explains a concrete capability without claiming measured improvements in code quality.

This report was researched independently. I did not locate or consult the other four researchers’ reports, chats, or findings. I read the shared task and relevant existing zettel through Bob’s read-only commands, the bob-cli glossary through audited memory reads, SASE’s local implementation and documentation, and two external primary sources. No Bob note was created or modified.

## 1. What the record needs to accomplish

The active task in `sase_blog.md#^record-mentors` says: “Add a record for ‘Mentors’ to [[sase_blog_zettel]]!” It does not prescribe a thesis or section. Its immediate child is a work-log drawer. An older entry under **Later Posts → ChangeSpec** lists Hooks, Mentors, and Reviewer Comments. That is useful evidence of the feature’s conceptual neighborhood, but the newer explicit request to add a record means the older list should not prevent making this recommendation.

The bob-cli `glossary:record-note` strand defines a record as a durable item in an album’s folder, with schema-defined fields and optional observations in Notes. It does not impose a special philosophical definition of a zettel or require a one-sentence claim. The live `bob records show zettel -f json` schema requires `status`, `claim`, and `section`; the claim is text and the section is an enumerated choice. A two-sentence claim therefore fits both the requested task and the actual format.

At inspection, the album contained 61 records. Relevant neighboring claims included:

- **VCS (`project`):** `host_owned_completion`, `one_workspace_per_agent`, `commit_tags`, and `monorepo_tools_are_trending`.
- **Services (`automation`):** `jobs_are_deterministic`.
- **Why SASE is still NOT ready? (`not_ready`):** `fighting_slop`, `ai_slop`, and `sase_is_too_complex`.
- **How I use SASE (`how_i_use_sase`):** `research_swarms` and `types_of_tokens`.

The current `sase_blog_contents` outline still has separate Services and Plugins subsections. Another active task, `^merge-service-plugins`, proposes merging those into Configuration. That makes Services a particularly unstable home for a note whose subject is the review of a tracked code change.

**Input provenance:** read-only `bob query` queries against `sase_blog.md` and `sase_blog_zettel/`; `bob prose outline sase_blog_contents`; `bob records show zettel -f json`; audited `sase memory read glossary:record-note glossary:album-note -d 0` from the opened bob-cli checkout. Both projects’ decision rosters were consulted. No decision found prescribed an editorial section for mentors.

## 2. What mentors actually do

I inspected SASE at commit `dc4887d32fbc40e18008b712354daf457bde077b`. The documentation and the principal implementation paths support the following account.

| Part of the workflow | Verified behavior | Implication for the claim |
| --- | --- | --- |
| Select a change | Profiles match changed file paths, diff content, commit/amend notes, or the first regular commit; multiple criteria use OR logic, with project scoping available. | Say which changes trigger review, without implying every commit is reviewed. |
| Define the review | A profile has one or more mentors, each with a role and named focus areas. | The user controls both when review runs and what it examines. |
| Schedule the work | The scheduler launches eligible reviews in the background after the relevant hook-readiness checks and capacity checks. | “Background review” is accurate; “always-on AI supervisor” is misleading. |
| Produce findings | The review prompt asks for actionable comments on changed code within the assigned focus areas and explicitly allows no comments. Output includes file, line, description, severity, and focus area. | Structured, line-level findings are the useful user-facing result. |
| Decide what to change | The TUI lets the user accept individual findings. Accepted comments are supplied to a separate apply workflow, with proposal or commit modes. | Selection and implementation are separate steps; the reviewer does not automatically rewrite the code. |
| Retain context | Mentor entries belong to regular change records; stale running reviews are killed when a newer commit appears. File snapshots support viewing comment context. | This is part of a change lifecycle, which favors VCS as its editorial home. |

Sources: [Mentors reference](https://sase.sh/reference/automation/mentors/), [automated-review guide](https://sase.sh/guides/get-automated-code-review/), [profile configuration implementation](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/src/sase/config/mentor.py#L41), [review prompt](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/src/sase/macros/mentor.yml#L45), [comment schema](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/src/sase/ace/mentor_output.py#L24), and [apply-agent launch](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/src/sase/ace/tui/actions/agent_workflow/_mentor_review.py#L127). GitHub links identify files inspected locally, not files fetched through the web.

Several qualifications matter when choosing wording:

1. **Hook readiness does not mean every test passed.** The implementation admits some handled failure states; it also waits when hooks are absent or all skipped. “After the tests pass” would be a misleading simplification. This machinery belongs in supporting notes, not in the short claim. See [hook-readiness implementation](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/src/sase/ace/scheduler/mentor_checks.py#L48).
2. **A successful review is not proof of correctness.** `PASSED` means a successful run produced no comments. It is not a verified assertion that no defect exists. See [runner status assignment](https://github.com/sase-org/sase/blob/dc4887d32fbc40e18008b712354daf457bde077b/src/sase/axe/mentor_runner.py#L110).
3. **A review-only prompt is not a filesystem sandbox.** The prompt instructs mentors not to modify files. I would describe their intended review role, without claiming a hard technical prohibition on writes.
4. **Capability is not adoption or effectiveness.** These reads establish that the workflow exists. They do not establish how often Bryan uses it, how many defects it catches, or whether it saves time. “I can” is justified; “this catches the bugs I miss” would need a concrete example or evaluation.
5. **Implementation and landing remain distinct.** The applicable `decisions:host-owned-completion` and `decisions:handoffs-end-through-host-completion` keep final repository operations host-owned. The claim should say that another agent implements the accepted findings; it need not explain finalizers or imply the model itself performs a direct Git commit.

## 3. What the external evidence changes

Automated review, specialized reviewers, and even mixed-provider review are not safe novelty claims. GitHub’s November 30, 2026 engineering article describes independent reviewers, complementary models, and aggregation that removes duplicates and false positives. That makes a broad “SASE lets AI review AI” claim too generic, and a uniqueness claim about multiple reviewers untenable without a much narrower comparison. The source is evidence about GitHub’s system, not an evaluation of SASE. [GitHub: More agents, fewer blind spots](https://blog.github.com/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/).

GitHub’s application card also describes missed problems, false positives, and incorrect suggested fixes. This supports keeping the acceptance step visible in the wording. It does not prove SASE’s acceptance interface solves those problems. [GitHub Copilot Agents application card, limitations](https://docs.github.com/en/copilot/responsible-use/agents#7-limitations).

The defensible emphasis is therefore **how review fits into SASE’s own workflow**: explicit matching rules, explicit review scope, structured findings, and an explicit choice about which findings become implementation work. This is useful even if other products support analogous mechanisms. No comparative benchmark or superiority claim is needed for this record.

## 4. Choosing the section

| Candidate | Why it is plausible | Judgment |
| --- | --- | --- |
| **VCS — `project`** | Mentors consume tracked changes, attach review state to them, and feed accepted findings back into an amendment or proposal. The older ChangeSpec grouping points here too. | **Best fit.** Place after the explanation of a tracked change, near host-owned completion. |
| Services — `automation` | The scheduler drives automatic mentor checks. | Reasonable if the paragraph’s thesis becomes event-driven review. Weaker for this claim, and Services is already slated for a structural merge. |
| How I use SASE — `how_i_use_sase` | A real review-and-fix example could make a strong personal workflow story. | Best as a cross-reference once there is a specific anecdote; available evidence currently establishes capability. |
| Why SASE is still NOT ready? — `not_ready` | Review can contribute to the discussion of code quality and slop. | Use only for a separate, evidenced claim about review limitations or failure. The present note explains a feature. |
| Turn / Session / Clan / Tribe — `turn` | Review and apply are separate agent runs. | That explains execution mechanics, but not why a reader would use mentors. |

Use the **actual current field value `project`**, even though the visible section name is VCS. Do not invent `mentors`, `review`, `vcs`, or `configuration` as a schema value. If the blog later grows a dedicated review section, the record can move then.

## 5. Choosing the claim

The final claim should do four jobs in order: identify the capability, explain the controls, name the useful output, and show what happens next. Two sentences are enough.

I would avoid these alternatives:

- **“Mentors are automated AI code reviewers.”** Correct but mostly a definition; it omits the workflow that makes the feature worth a record.
- **“Mentors scale my judgment.”** An attractive slogan, but it implies successful transfer of judgment without explaining either the mechanism or its limits.
- **“Mentors are probabilistic linters.”** A possible analogy in supporting prose, but it blurs structured review with deterministic checks and can imply that silence is a clean bill of health.
- **“Mentors stop AI slop.”** An outcome claim unsupported by the inspected evidence; the surrounding blog already acknowledges unresolved slop and complexity problems.
- **“I deploy a panel of independent experts for every change.”** Overstates coverage and expertise, and imports statistical independence that separate prompts alone do not establish.

“Configurable” is doing concrete work in the chosen version: it refers to both matching criteria and review focus. “I can” describes a supported user action without inventing usage history. “Accept individually” preserves the meaningful human choice. “Another agent” explains how feedback becomes work.

A short supporting example could describe an authentication-related change matching a security profile, producing a line-specific finding, and the user accepting that finding for an apply agent. Label such an example illustrative unless a real run is available. Leave profile syntax, matching OR logic, status names, and keybindings in the documentation.

## Recommended claim and section

**Record title:** Mentors

**Claim:** SASE’s mentors make code review configurable: I define which changes should trigger a background review and what each reviewer should look for. Their findings become structured, line-level comments that I can accept individually and hand to another agent to implement.

**Section:** **VCS** — `section: project`.
