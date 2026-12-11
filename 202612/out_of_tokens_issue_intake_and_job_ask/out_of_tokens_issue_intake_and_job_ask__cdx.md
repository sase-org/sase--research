# A continuing project, a smaller time budget, and a useful closing ask

Independent research by **cdx**, 2026-12-11. This report uses the requested Bob notes, the SASE checkout, live GitHub repository metadata, and current GitHub documentation. No other report, transcript, or findings from this research swarm were consulted. This turn produces research; it does not change the blog notes, repository labels, issue templates, or GitHub settings.

The proposal is sound with a small implementation adjustment: use GitHub's **issue-template chooser with three short forms**, each applying one label. Let the reader choose a human-readable purpose rather than asking them to manipulate labels. Keep the conclusion honest about reduced availability, then close with a modest invitation to introduce you to a hiring team. This requires no labeling bot, new discussion forum, or SASE backend feature.

**What the requested notes establish.** The task in `sase_blog_v1_draft.md`, identified by `^reader-act-something`, asks for an action the reader can take and a callback to the introduction. I retrieved its text through Bob's read-only query interface and read its linked annotation in `ref/notes/sase_blog_zettel_section_close_261209__v3` through `bob ref show`. That annotation identifies “Out of Tokens” as conclusion beat three of three, after the software-factory thesis and the tree-shaker/jelly-maker beat.

The `out_of_tokens` record's actual `claim` still promises `type:poll` GitHub issues. Its dated notes already reject that direction, but their suggested replacement asks readers to identify the worst design decision. The latest user request supersedes both versions: invite concrete bugs and questions, explain continued work with less time, and invite job introductions. Merely changing the frontmatter would leave the visible December 9 writing cue pointing toward the older ask; the eventual edit should update that cue too, while retaining historical notes as history.

The record schema describes the claim as a single assertion and an anchor as material for a 100–300-word beat. Therefore the claim should guide the ending rather than contain every sentence the ending will need. The current task note also mentions a possible January 12 publication date. That is planning context, not a confirmed date: keep “about a week after this post” relative to publication, never relative to this research date.

The introductory record `swes_build_the_software_factory.md` argues that engineers' task is building and understanding software factories. The concluding `swes_only_build_factories_now.md` returns to that argument. This is a stronger callback for the job invitation than introducing another metaphor at the end. I inspected those record claims and the conclusion annotations; I did not establish the exact wording of the finished introduction.

**Observed repository state.** The following were read directly during this research and should be rechecked when implementation starts:

| Observation | Consequence |
| --- | --- |
| `sase-org/sase` is public, unarchived, with Issues enabled and Discussions disabled. Its default branch is `master`. | The requested issue venue exists. Deploy templates to the actual default branch. |
| Existing labels include `bug`, `question`, and `enhancement`; `feature` is absent. No `type:poll` label appeared in the returned inventory. | Reuse the first two labels and add `feature`; avoid a wholesale taxonomy migration. |
| `bug` currently means “Something isn't working”; `question` means “Further information is requested.” | Clarify the latter so visitors understand that asking a question is welcome. |
| No repository-local issue templates appeared under `.github` in checkout commit `5e0aa8119795e98755febea64e56150ba6f707eb`. | Add the forms, while checking for any live or inherited organization defaults before deployment. |
| `CONTRIBUTING.md` already routes external bugs and questions to GitHub Issues; README has the same support venue. | This extends the current support model. It does not require a new public intake system. |

Live metadata came from the connected GitHub tools: [repository metadata](https://api.github.com/repos/sase-org/sase) and [label inventory](https://api.github.com/repos/sase-org/sase/labels?per_page=100). Local file inspection is a snapshot of the cited checkout, not proof of the current deployed chooser. I did not create test issues or verify an authenticated outsider's browser journey.

**What GitHub actually supports.** Three different mechanisms are easy to confuse:

| Mechanism | What it does | Fit here |
| --- | --- | --- |
| Repository labels | Attach categories such as `bug`, `feature`, and `question` to issues. | Use these as the requested categories. |
| Native issue types | A separate issue field with a managed catalog. GitHub supplies task, bug, and feature defaults; organization owners manage the catalog for organization repos. | Optional later; unnecessary for this request. |
| Issue templates/forms | Offer a chooser, collect useful information, and apply configured labels. | Use these to present the choice to readers. |

GitHub documents native issue types independently from labels. Adopting them would introduce a second classification system and potentially organization-wide administration; it does not by itself satisfy the requested label workflow. Native types are real, so a planner should not claim GitHub lacks them. My recommendation is simply to omit that extra configuration from this change. [Managing issue types](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-types).

Issue forms live in `.github/ISSUE_TEMPLATE/`. Their top-level `labels` setting applies labels automatically, but the labels must already exist. A form can also set a separate native `type`; that is distinct from both labels and a body element's `type: textarea`. A dropdown answer becomes issue-body content: the documented schema does not provide a dropdown-option-to-label mapping. This makes three fixed-label forms simpler than one category dropdown plus an Action that parses its answer. [Issue-form syntax](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms), [form-element schema](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema).

Set `blank_issues_enabled: false` to guide ordinary web visitors through those choices. Current documentation explicitly preserves a “Maintainers only” blank option for Write, Maintain, and Admin users. The configuration takes effect on the default branch. This is a web intake convention, not an invariant guaranteeing every future issue has exactly one category. [Template-chooser configuration](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository#configuring-the-template-chooser).

Keep the blog link exactly [open an issue](https://github.com/sase-org/sase/issues/new), as requested. Verify that URL's deployed behavior with an ordinary signed-in account. Do not add a `labels=...` query parameter to solve public labeling: GitHub says that parameter requires permission to apply labels. The documented New issue flow already offers configured templates. [Creating an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue).

CLI and API callers have separate issue-creation paths. In particular, the REST create endpoint accepts a title and body without demanding a web form, and restricts setting labels/types based on permissions. An API-created issue is not evidence that the browser chooser was exercised. [REST issue creation](https://docs.github.com/en/rest/issues/issues#create-an-issue).

**The smallest useful taxonomy.** Use precisely the three requested intake categories:

| Label | Chooser name | Description | Suggested color |
| --- | --- | --- | --- |
| `bug` | Bug report | A product defect or behavior that did not match expectations. | `d73a4a` |
| `question` | Question about SASE | A question about using or understanding SASE. | `d876e3` |
| `feature` | Feature request | A request for new or improved SASE functionality. | `a2eeef` |

“Bug” is the reporter's initial assessment, not proof of a confirmed defect. A maintainer can correct it after learning more. A documentation mistake can begin as a bug; a how-to question can begin as a question. Extra labels such as `documentation` can still describe the area involved. Do not make newcomers choose CI failure, flaky test, internal task, priority, or implementation component.

Leave the existing `enhancement` label and its assignments intact for this launch. Use `feature` for new feature-form submissions. This temporarily leaves a legacy synonym, but avoids guessing whether existing automations, saved searches, or issues depend on it. A future cleanup can audit and consolidate it; renaming it is not a prerequisite for the blog. Do not introduce `type:bug`/`type:feature`/`type:question` prefixes without a concrete need.

**Concrete implementation for the planner.** The user's requested setup is actionable. The planner should prepare and perform the permitted repository setup, report deployment evidence, and name an actual access failure if blocked. A prose plan or local YAML alone does not mean the live intake works. The following is proposed implementation material, not commands executed in this research turn.

First re-read the live inventory, then create/update only these three labels. GitHub CLI's `--force` updates an existing label's color and description, which makes these calls repeatable. Explicit `--repo` avoids accidental changes to a sidecar or a different checkout. [GitHub CLI label creation](https://cli.github.com/manual/gh_label_create).

```sh
gh label create bug --repo sase-org/sase --force \
  --color d73a4a \
  --description 'A product defect or behavior that did not match expectations.'

gh label create question --repo sase-org/sase --force \
  --color d876e3 \
  --description 'A question about using or understanding SASE.'

gh label create feature --repo sase-org/sase --force \
  --color a2eeef \
  --description 'A request for new or improved SASE functionality.'
```

Add four files. The original examples below deliberately use only basic supported form elements. The general form structure is documented in [issue-form syntax](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms); validation and text fields are described in the [form schema](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema).

`.github/ISSUE_TEMPLATE/config.yml`:

```yaml
blank_issues_enabled: false
```

`.github/ISSUE_TEMPLATE/01-bug.yml`:

```yaml
name: Bug report
description: Something in SASE did not work as expected.
labels: [bug]
body:
  - type: markdown
    attributes:
      value: |
        Thanks for trying SASE. Development and replies happen as time allows.
        Share what you know; a complete diagnosis is not needed.
  - type: textarea
    id: behavior
    attributes:
      label: What happened, and what did you expect?
    validations:
      required: true
  - type: textarea
    id: reproduce
    attributes:
      label: Steps or context
      description: What were you doing when this happened? Include repeatable steps if known.
  - type: input
    id: environment
    attributes:
      label: Version and environment
      description: SASE version, operating system, and provider if relevant and known.
  - type: textarea
    id: evidence
    attributes:
      label: Logs or screenshots
      description: Include relevant excerpts if helpful; remove credentials and private content.
```

`.github/ISSUE_TEMPLATE/02-question.yml`:

```yaml
name: Question about SASE
description: Ask about using or understanding SASE; choose this if unsure.
labels: [question]
body:
  - type: markdown
    attributes:
      value: |
        Questions are welcome. Replies happen as time allows.
  - type: textarea
    id: question
    attributes:
      label: What would you like to know?
    validations:
      required: true
  - type: textarea
    id: context
    attributes:
      label: Context, if useful
      description: Tell us your goal or point to something you found confusing.
```

`.github/ISSUE_TEMPLATE/03-feature.yml`:

```yaml
name: Feature request
description: Suggest a new capability or an improvement to SASE.
labels: [feature]
body:
  - type: markdown
    attributes:
      value: |
        Ideas are welcome. Requests help identify useful work; scheduling depends on available time.
  - type: textarea
    id: need
    attributes:
      label: What would you like to accomplish?
      description: Describe the problem or use case this would help with.
    validations:
      required: true
  - type: textarea
    id: proposal
    attributes:
      label: Suggested approach, if you have one
```

This intentionally requires only one substantive answer per form, besides GitHub's issue title. Reproduction details are valuable, but a perfectly diagnosed, reproducible failure should not be the admission price for reporting a problem. Asking for unknown version information can also block exactly the new users the post is inviting. Keep detailed follow-up proportional to each issue.

Do not add automatic assignees, milestone promises, Projects plumbing, or a labeling workflow. A selected form already supplies its category. A maintainer may later add other labels or correct a mistaken category. Existing bot-created operational issues should continue working without being forced into the public reader taxonomy.

If contact links or existing templates are discovered during implementation, preserve relevant routes rather than replacing their configuration wholesale. In particular, do not redirect questions to a Discussions area that is currently disabled. GitHub documentation still describes issue forms as public preview, so use simple documented fields and include a live rendering check. Markdown templates with fixed labels are a reasonable fallback if a concrete form problem appears.

For SASE execution, route repository commits and any publication handoff through the project's configured host workflow. The governing decisions are `decisions:host-owned-completion` and `decisions:handoffs-end-through-host-completion`, both read for this report. A researcher or planner should not improvise direct branch/commit/PR creation in conflict with that workflow. Label API changes and default-branch deployment are separate work items, and their completion should be reported separately.

**Acceptance evidence worth collecting.** A small amount of focused verification is more useful here than application tests:

1. The live label inventory contains the exact three names and intended descriptions; unrelated labels remain intact.
2. The four files parse as YAML and satisfy GitHub's form schema. The forms each specify exactly their intended category label. Check rendered forms, because a generic YAML parser cannot validate GitHub's complete behavior.
3. The files have reached the live default branch, currently `master`. A local commit or unmerged proposal is not deployment.
4. Starting at the exact blog URL, an ordinary signed-in non-maintainer sees the three choices, can reach each form, and can submit minimal valid information. The question route works without a checkout, version number, or diagnostic log.
5. A controlled submission through each browser form receives the matching label. Use an appropriate test context or clearly identified test issues under the implementation authorization; avoid presenting a maintainer's API-label operation as proof of outsider behavior.
6. Required answers block empty web submissions; optional information stays optional. Maintainers' blank option remains expected behavior, and existing automated issue creation is unaffected.
7. The publication copy has the intended GitHub URL, a verified referral-contact link, and no poll promise or guaranteed response cadence. Record any missing live verification honestly.

**Critique of the plan.** The strongest part is replacing abstract participation with a concrete venue. A reader with a bug or question should not need to understand SASE's internal organization or choose among architectural debates before contributing. Keeping questions in the existing issue tracker is reasonable for the current project and available time. A separate community support venue would add another place to monitor.

The main tension is inviting interaction while announcing less capacity. That tension is manageable if the invitation is bounded: reports and questions are welcome, replies and implementation happen as time permits. Neither “I will address every report” nor “maintenance only” follows from your stated intentions. Keep the early-project limitations already established in the preceding beat; do not make this closing paragraph a new product-support promise.

The second tension is editorial: the older cue says “one ask,” while the new request contains both product feedback and employment referrals. I would deliberately relax the literal one-ask rule. These are different audiences, so use one short invitation for readers trying SASE, followed by one short invitation for readers at hiring teams. Do not add stars, donations, Discord, a design survey, recruitment through issues, or a contribution checklist. End on the job introduction, which also returns to the essay's thesis.

The job ask is appropriate because the project demonstrates the work you want to do. Frame it around fit and useful work, not dwindling money or sympathy. “If this way of thinking resonates with you” welcomes alignment without requiring agreement with every claim in the article. “An introduction” gives readers a lighter, more actionable step than demanding a formal employee referral for someone they may not know.

“Software factory worker” is an effective callback for readers who reached this point, but it can sound like repetitive production labor in an isolated quote. Pair it with “software engineers” or “building these factories” so the intended work is clear. I would avoid a final pun about tokens: the job transition is real, and the factory image already provides the callback.

A referral ask needs a usable contact route. No intended recruiting email or profile link was established from the inspected source material. The implementation should reuse a contact method you already publish, or obtain your preferred one before publication. Do not infer a private address or send hiring contacts into the product issue tracker. This missing editorial detail does not block preparing the labels and forms.

**Proposed replacement claim.** This is one sentence suitable for the record's `claim` field, with the requested issue URL and no poll language:

> I’ll keep working on SASE as time allows after shifting most of my time to a job search about a week after this post, with [bug reports and questions](https://github.com/sase-org/sase/issues/new) still welcome and an open invitation to introduce me to a team hiring software engineers to build the kinds of factories I’ve described.

Its central assertion is continued work under a changed time budget. The linked phrase supplies the reader action; the last clause carries the employment invitation. This is a writing cue rather than the final paragraph. If the record's title feels misleading once the claim changes, “A Smaller Time Budget” would be clearer, but retaining “Out of Tokens” is reasonable if the prose immediately explains it. Renaming the note is not required.

**Possible final beat.** The following is proposed copy, not a claim that these paragraphs already exist in the draft:

> I’m going to keep working on SASE, but about a week after this post goes up I’ll be putting most of my time into finding a job. That means less time for development and slower replies here.
>
> If you try SASE and something doesn’t work as you expect, or you have a question about it, please [open an issue](https://github.com/sase-org/sase/issues/new). A short description of what happened or what you’re trying to understand is a useful place to start.
>
> And if this way of thinking about software resonates with you and your company is hiring software engineers, I’d appreciate an introduction. I’d like to help build these factories with a team. If yours could use another software factory worker, I’d love to hear from you.

Before publishing, make “hear from you” a link to the chosen contact route. The last paragraph can be tightened to two sentences if the repeated hiring invitation feels heavy in your voice. The important order is continued work, reduced availability, product invitation, then the employment invitation and factory callback. Supporting feature requests in the chooser does not oblige you to add a third product ask to the ending.

**Explicit requirement adjustments.** These are recommendations, not assumptions hidden in the implementation:

- Interpret “prompt for a type label” as selecting a purpose in GitHub's chooser; the selected form applies the label. This meets the intent without a custom dropdown-label bridge.
- Scope that prompt to normal public web issue creation. Do not promise global enforcement across maintainers, integrations, and APIs.
- Keep exactly three public intake categories. Preserve legacy `enhancement` while making `feature` canonical for new requests through these forms.
- Treat “one ask” as one short action for each of two audiences. Add a direct hiring-contact route, separate from product issues.
- Update the active writing cue as well as the claim; replace the obsolete launch task's poll-preview scope with verifying the issue-intake journey when that task is next edited.
- Describe reduced availability without claiming abandonment, a freeze, a release schedule, or a response-time guarantee. Set the approximate job-search transition relative to publication.

**Recommended solution.** Ship three short issue forms with fixed `bug`, `question`, and `feature` labels, hide blank issues for ordinary web visitors, and verify the exact issue URL after deployment to `master`. Keep native issue types and custom labeling automation out of this change. Replace the stale record claim and its active writing cue with the continued-project framing above. End the conclusion with the bugs-and-questions link, then a gentle, directly contactable request for an introduction to a hiring software-engineering team, using the software-factory image as the final callback.
