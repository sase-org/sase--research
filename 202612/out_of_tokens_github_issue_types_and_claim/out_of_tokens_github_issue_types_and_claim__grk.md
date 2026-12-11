---
title: "Out of tokens — GitHub issue types and the closing claim"
researcher: grk
date: 2026-12-11
---

# Out of tokens — GitHub issue types and the closing claim

**Researcher:** grk
**Date:** 2026-12-11
**Question:** How should `sase-org/sase` prompt for issue kind on create, and how should that change the `out_of_tokens` claim and the last beat of the Conclusion?
**Task:** `^reader-act-something` in `~/bob/sase_blog_v1_draft.md`, feeding `~/bob/sase_blog_zettel/out_of_tokens.md`.

## Bottom line

**Verdict: BUILD the GitHub intake, and rewrite the claim — with four load-bearing adjustments.**

GitHub already has the “pick a type when you open an issue” behavior. It is **not** a label prompt. It is the **issue template chooser**, backed by org-level **issue types** (`Bug`, `Feature`, and a custom `Question`) and by the default labels that already exist on `sase-org/sase` (`bug`, `enhancement`, `question`). A planner that only creates `type:bug` style labels will not produce a prompt. A planner that lands three YAML issue forms plus `config.yml` with `blank_issues_enabled: false` will: `https://github.com/sase-org/sase/issues/new` becomes the chooser.

The claim should stay silent about that machinery. It should say the project is not ending, that a factory-job search starts about a week after the post, that bugs and questions go to that URL, and that a hiring intro is welcome. The last spoken line should callback to the intro’s pride/control paragraph. Hiring must not become a GitHub issue.

Governing decision for the planner: `decisions:corpus-before-mechanism`. Three forms and one custom type are enough. Do not add issue fields, Discussions, a `feature` label beside `enhancement`, or a fourth public type.

## Adjusted requirements

Each change to the request is called out.

| # | Requested | Adjusted to | Why |
| --- | --- | --- | --- |
| A1 | “GitHub labels that represent types” and “automatically prompt for a type label” | **Issue forms as the prompt**, **issue types as the kind**, **existing labels as a search stamp** | GitHub never prompts a public visitor to pick a label. Read users cannot apply labels (`Apply/dismiss labels` starts at Triage). The Type sidebar is optional and, on the create form, documented as a maintainer control. The chooser at `/issues/new` is the prompt that actually fires for HN traffic. |
| A2 | Create a `feature` label | **Keep GitHub’s default `enhancement` label**; stamp `type: Feature` on that form | `enhancement` already exists (“New feature or request”). A second `feature` label duplicates it. Zero open issues use `enhancement` today, so this is not a migration. |
| A3 | Claim asks people to open issues for bugs or questions | **Same link**, but the **job intro is the unique last-beat ask**; bugs/questions are the standing invitation | Cue cards for this beat (`^reader-act-something`) want one ask a reader can finish in a minute, then a callback to the intro. Most HN readers will not have installed SASE, so “file a bug” is a weak climax. “If you share this thinking and your company is hiring another factory worker” callbacks to the intro’s identity paragraph. |
| A4 | Planner makes it “just work” (create labels, set up the prompt) | **In-repo templates on `master`**, plus **one org-admin API call** to add issue type `Question` | `Bug` and `Feature` already exist on `sase-org` (created 2026-02-24). Labels `bug` / `question` / `enhancement` already exist. The missing pieces are templates (none: `.github/ISSUE_TEMPLATE` 404s) and a custom `Question` type. Creating an issue type needs org admin (`POST /orgs/{org}/issue-types`). Templates need a merge to the default branch before the URL in the claim works as a chooser. |
| A5 | (implicit) Put the job ask in the same venue as bugs | **`contact_links` plus a plaintext email in the beat**; no `job` issue type | Mixing hiring into the issue tracker pollutes triage after a launch. GitHub’s chooser already supports off-tracker `contact_links`. Bryan’s GitHub bio already says “Open to SWE roles”; the org and user email is `bryanbugyi34@gmail.com`. |
| A6 | Support at least bug / feature / question | **Those three on the chooser**; keep org default `Task` enabled and **off the chooser** | `Task` is useful for maintainer-filed work. `blank_issues_enabled: false` still shows **Blank issue (Maintainers only)** to Write+. Do not add docs, security, or epic types. |
| A7 | Drop `type:poll`; link `issues/new` | **Keep**. Also **rewrite `sase_blog_launch#^polls-preview`** so the launch list matches the post | The live cue card already forbids polls. Discussions is off. The launch task still says “Create the conclusion's polls as type:poll GitHub issues.” |

## Critique: is this a good idea?

**Yes, as launch hygiene.** The public repo has issues on, no templates, no security policy, no code of conduct, and a CONTRIBUTING.md that already tells outsiders to file bugs and questions on GitHub. A January 12 post that invites mail to a blank issue box will collect untyped noise. Three short forms are cheap, standard, and match what GitHub itself ships as “Bug report” / “Feature request” plus a custom Question.

**No, as a substitute for the last sentence of the essay.** The Dec 9 cue-card research (`research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md`) already settled this beat’s job: one answerable request, ~80–120 words, then a callback to the intro. It recommended “tell me which design decision you got most wrong.” That ask is stronger for first-time readers than “file a bug.” This request correctly kills polls and correctly refuses to sound like abandonment. It should not promote “open an issue if something is wrong” into the emotional climax. Use the job sentence for that. Keep the GitHub link as proof the project stays open.

**Would I take a different approach?** I would still land the three forms. I would not invent a parallel label taxonomy. I would not enable Discussions. I would not add GitHub issue fields (Priority, Effort, dates) before any human issues exist (`decisions:corpus-before-mechanism`). I would not ask people to vote on the 32 decision records. I would put the hiring path on the chooser as a contact link so a reader who clicks the claim URL still sees it.

**Risk of the dual CTA.** Two URLs in one beat splits attention. Cue cards allow at most one outward link per beat. Adjustment: the beat’s only hyperlink is `https://github.com/sase-org/sase/issues/new`. The job ask uses the email as text. The chooser carries the same email as a contact link for people who click through.

## How GitHub actually classifies issues in 2026

Three primitives, one job each.

| Primitive | Where it lives | Cardinality | Who can set it on create | What it is for |
| --- | --- | --- | --- | --- |
| **Issue type** | Organization Planning settings (also personal accounts as of 2026-11-11) | Exactly one per issue | Maintainers on the sidebar; **anyone** via an issue form’s top-level `type:` | Kind: Bug, Feature, Task, plus custom (max 25) |
| **Issue form / template** | `.github/ISSUE_TEMPLATE/` on the default branch | Chooser is one screen | Public visitors with permission to open issues | The prompt. `config.yml` can hide blank issues from non-maintainers |
| **Label** | Repository | Many | Triage+ in the UI; forms can stamp labels that already exist | Orthogonal tags: area, `help wanted`, bot families. Not kind |

Defaults on every org, including `sase-org` today: **Task**, **Bug**, **Feature**. There is no default Question type. Backdrop CMS’s 2026 conversion of `type - question` labels into a custom Question issue type is the same move.

GitHub does **not** offer “require an issue type.” The closest force-function is `blank_issues_enabled: false` plus one form per public kind, each with `type:` set. Community confirmation (discussion #159007, Sep 2025): the form key is `type: Bug` (singular), matching the org type name.

Issue forms also take `labels:`. Docs: if the label does not already exist, it is **not** applied. So create-or-confirm labels **before** merge.

URL query `?labels=bug` is the wrong blog CTA. Docs: you must have permission to add a label for that parameter to work; otherwise 404. Public HN readers will not.

`https://github.com/sase-org/sase/issues/new` is the right URL. Once templates exist on the default branch, GitHub shows the chooser there (same destination as `/issues/new/choose`).

## Live state of `sase-org/sase` (2026-12-11)

Verified with `gh repo view`, `gh label list`, `gh api orgs/sase-org/issue-types`, `gh issue list`, and `gh api repos/sase-org/sase/contents/.github/ISSUE_TEMPLATE`.

- Public, homepage `https://sase.sh`, issues **on**, Discussions **off**, no security policy, no `CODE_OF_CONDUCT.md`, no `.github/ISSUE_TEMPLATE/`.
- `isBlankIssuesEnabled: true` (the default when there are no templates). Same on `sase-core` and the other `sase-org` repos.
- Org issue types: Task (yellow), Bug (red), Feature (blue), all enabled, created 2026-02-24. **No Question.**
- Default GitHub labels present, including `bug`, `enhancement`, `question`, `documentation`, `good first issue`, `help wanted`. Extra bot labels (`install-canary`, `release-steward`, `pypi-headroom`, `autorelease:*`) should stay.
- Human issue history is essentially empty. Recent issues are install-canary / release-steward bots. One closed `bug` test issue (#241).
- `CONTRIBUTING.md` already: “External bug reports and questions belong in GitHub Issues.” Internal follow-up is a typed task bead. Keep that split.
- Bryan’s GitHub user `bbugyi200`: bio “Building sase (sase.sh)… Open to SWE roles.” Email `bryanbugyi34@gmail.com`. Org email is the same.
- Issue types are **org-wide**. Adding `Question` appears on every `sase-org` repo (sase, sase-core, plugins, sidecars). That is desirable. Do **not** copy the templates into every sidecar; the blog links only at `sase-org/sase`.
- Do **not** turn on “Creation allowed by: Collaborators only” (GitHub changelog 2026-06-29). That would block the CTA.

## The claim and the last beat

Current `claim:` on `out_of_tokens.md`:

> I’m just about out of time, money, and tokens to spend on SASE, so I’m opening its biggest design questions as type:poll GitHub issues — break it, steal the ideas, or help shape v2.

Accepted Rec (2026-12-07, no comment from Bryan) already killed polls. The 2026-12-09 cue card told the sitting to **say what “out of time, money, and tokens” means now** so the post does not read as abandoned, keep break/steal/shape as color, skip dollar figures and Future Work, and VERIFY the repo is public with issues on (both true today).

### Recommended `claim:`

```
I'm not winding SASE down. About a week after this post, looking for a software-factory job becomes my main work, so time here gets scarce. If you hit a bug or have a question, open an issue at https://github.com/sase-org/sase/issues/new. If you share this thinking and your company is hiring another factory worker, I'd like an introduction.
```

About 55 words. Longer than the album median, in band with other closing claims. No `type:poll`. No label names. Status is “daily driver, time-scarce,” not abandoned.

### Recommended last-beat spoken shape (~110 words)

Cue-card budget is 80–120 words. One hyperlink. Last line answers the intro.

> I'm not abandoning this. SASE is still how I work every day. About a week after this post, looking for a job building a software factory becomes my main work, so the time I can spend here gets scarce. If you try it and something breaks, or you have a question, [open a GitHub issue](https://github.com/sase-org/sase/issues/new). Break it, steal the ideas, help shape what comes next. And if you share this thinking — if you work at a company that wants another factory worker — I'd like an introduction: bryanbugyi34@gmail.com. I built this to take some control back. I'd like to keep doing that work, with other people.

The last two sentences are the intro callback (`sase_blog_contents.md`: proud to be a Software Engineer; take back control from the thing coming for that identity). The factory-worker hire ask is that identity, one level up, which is also the thesis of beat 1.

Leave `[VERIFY on publish: templates live on master; /issues/new shows the chooser]` in the manuscript.

## How a reader should actually be routed

**Reader question:** How does a blog reader file a typed issue?

**Caption:** Public readers never pick a label. The last beat’s `issues/new` link opens a template chooser; the three forms stamp a GitHub issue type and a matching existing label; hiring stays on a contact link.

![How a blog reader files a typed issue](figure.png)

Rendered size: 398.7 × 348 px; fit scale: 100%. Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`.

```mermaid
---
title: "How does a blog reader file a typed issue?"
accTitle: "Blog reader issue routing"
accDescr: "The last beat links to issues/new. GitHub opens a template chooser. Three forms stamp an issue type and a matching label. A contact link sends hiring mail off the issue tracker."
config:
  layout: dagre
  flowchart:
    rankSpacing: 10
    nodeSpacing: 16
    wrappingWidth: 200
---
flowchart TD
  POST["`**Blog last beat**<br/>Link to issues/new`"]
  CHOOSER{{"`**What kind of issue?**`"}}
  FORMS["`**Three issue forms**<br/>Stamp type and label`"]
  HIRE["`**Contact link**<br/>Email Bryan`"]
  POST ==> CHOOSER
  CHOOSER -->|Bug, feature, or question| FORMS
  CHOOSER -.->|Hiring| HIRE
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  class POST focus
  class CHOOSER decision
  class FORMS,HIRE outcome
```

Exact stamps (table, not figure):

| Chooser card | Form file | `type:` (org issue type) | `labels:` (must already exist) |
| --- | --- | --- | --- |
| Bug | `.github/ISSUE_TEMPLATE/01-bug.yml` | `Bug` | `bug` |
| Feature | `.github/ISSUE_TEMPLATE/02-feature.yml` | `Feature` | `enhancement` |
| Question | `.github/ISSUE_TEMPLATE/03-question.yml` | `Question` | `question` |

Numeric prefixes control chooser order (GitHub sorts YAML templates alphanumerically).

## Planner implementation spec

Do this in order. Templates that name `type: Question` before the type exists will silently fail to stamp type.

### 1. Org admin (may need a human gate)

```bash
gh api --method POST /orgs/sase-org/issue-types \
  -f name='Question' \
  -f description='A question about SASE, including a take on a design decision' \
  -f color='purple' \
  -F is_enabled=true
```

Requires an org owner token (`admin:org`, or fine-grained “Issue Types: write”). If this 403s, land the forms **without** `type:` on the Question form, file a one-line note for Bryan, and add `type: Question` in a follow-up once the type exists. Do **not** disable Task, Bug, or Feature.

### 2. Confirm labels (no creates unless missing)

```bash
gh label list --repo sase-org/sase
```

Expect `bug`, `enhancement`, `question`. Create only if one is gone. Do not create `feature`. Do not create `triage`. Do not rename `enhancement`.

### 3. In-repo files (PR, merge to default branch before publish)

`.github/ISSUE_TEMPLATE/config.yml`:

```yaml
blank_issues_enabled: false
contact_links:
  - name: SASE documentation
    url: https://sase.sh
    about: How SASE works. Read this before filing a question if you can.
  - name: Hiring a factory worker?
    url: mailto:bryanbugyi34@gmail.com
    about: If you share the post's thinking and your company is hiring, email Bryan. Do not file a GitHub issue for this.
```

Keep each form short. Time will be scarce; a ten-field bug form will bounce HN readers. Suggested required fields only:

- **Bug:** what happened, what you expected, `sase --version`, OS. Optional logs.
- **Feature:** what you want, why. Not a spec.
- **Question:** the question. Markdown on the form may say it is also the right card for “I think a design decision is wrong.” Optional checkbox: “I looked at https://sase.sh.”

On every form, one line of markdown: replies may be slow because the author is job-searching; he does read these. No Code of Conduct checkbox (`CODE_OF_CONDUCT.md` does not exist; do not invent one for a form). No auto-assignee. No `projects:`.

Top-level keys on each form: `name`, `description`, `type`, `labels`, `body`. Use the org type’s exact display name (`Bug`, `Feature`, `Question`). Docs examples use lowercase `bug`; community reports that `type: Bug` matches the org type. Prefer the display name and verify on a throwaway issue after merge.

### 4. CONTRIBUTING.md

Add one sentence under “Submitting Issues”: new issues go through the template chooser; pick Bug, Feature, or Question. Leave the bead workflow for in-repo agents unchanged.

### 5. Launch list

Rewrite `sase_blog_launch.md` `^polls-preview` from “create type:poll issues” to: confirm the chooser is live on `master`, upload the GitHub social preview (that half of the task is still real).

### 6. Acceptance

While logged out, or as a user without write access:

1. `https://github.com/sase-org/sase/issues/new` shows three cards plus the two contact links, and no public Blank issue.
2. Submitting Bug yields issue type Bug and label `bug`.
3. Feature → type Feature, label `enhancement`.
4. Question → type Question, label `question`.
5. The hiring contact link does not open an issue.

Search checks after that: `type:Bug repo:sase-org/sase` and `label:bug`.

### Out of scope (state in the plan)

- GitHub Discussions, polls, reactions-as-votes
- Issue fields (Priority, Effort, dates)
- A `docs` or `security` issue type
- Templates on `sase-core` or sidecar repos
- Auto-triage Actions / Copilot issue labeling
- Restricting issue creation to collaborators
- Changing the 32 public decision records
- Dictating the Conclusion prose (Bryan still speaks it)

## Recommended solution

1. **Planner epic, small.** One phase is enough: org `Question` type, three YAML forms, `config.yml`, one CONTRIBUTING sentence, rewrite `^polls-preview`. No nested plan. Cite `decisions:corpus-before-mechanism`.
2. **Merge to `master` before the post is public.** The claim URL does nothing special until the default branch has the files.
3. **Rewrite the `out_of_tokens` claim** to the wording in [Recommended `claim:`](#recommended-claim). Hide the old poll sentence in the record notes; do not mention labels or issue types in the claim.
4. **Write beat 3** to the spoken shape above: not-abandoning, job-search clock, one GitHub link, break/steal/shape as color, plaintext email, last line on control.
5. **VERIFY on publish:** chooser live, issues still enabled, repo still public, email still the one on the GitHub profile.

That is the whole product change. The taxonomy is three cards. The essay’s last move is a hire ask that sounds like the intro, with a live issue box so the project does not read as a tombstone.

## Sources

- Live GitHub, 2026-12-11: `gh` against `sase-org/sase` and `orgs/sase-org/issue-types` (types, labels, templates 404, Discussions off, public, issues on).
- Vault: `~/bob/sase_blog_zettel/out_of_tokens.md`; `~/bob/sase_blog_v1_draft.md` `^reader-act-something`; `~/bob/sase_blog_contents.md` intro; `~/bob/sase_blog_launch.md` `^polls-preview`; `~/bob/lib/notes/sase_blog_zettel_section_close_261209__v3.md`.
- Prior research (audited): `research:202612/sase_blog_conclusion_cue_cards/sase_blog_conclusion_cue_cards.md`.
- Repo: `CONTRIBUTING.md` “Submitting Issues”; no `.github/ISSUE_TEMPLATE/` in this checkout.
- GitHub Docs: [Managing issue types](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-types-in-an-organization); [Configuring issue templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository); [Syntax for issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms) (`type`, `labels`, `blank_issues_enabled`, `contact_links`); [Creating an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue) (chooser, query parameters, `gh issue create --type`); [REST issue types](https://docs.github.com/rest/orgs/issue-types); [Managing labels](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels) (Triage to apply); [Repository roles](https://docs.github.com/en/organizations/managing-user-access-to-your-organizations-repositories/managing-repository-roles/repository-roles-for-an-organization).
- GitHub Changelog: [REST API support for issue types](https://github.blog/changelog/2025-03-18-github-issues-projects-rest-api-support-for-issue-types/) (2025-03-18); [Issue types and fields for personal accounts](https://github.blog/changelog/2026-11-11-issue-types-and-fields-are-available-for-personal-accounts/) (2026-11-11); restrict issue creation to collaborators (2026-06-29) — do not enable.
- GitHub Community: [Issue Types public preview](https://github.com/orgs/community/discussions/148715); [type field on forms](https://github.com/orgs/community/discussions/159007) (`type: Bug`).
- Practice: Backdrop CMS converting type-labels to issue types, including a custom Question type (backdrop-issues#7032, 2026).

Library check: 0 of 9 GitHub-docs/changelog/community candidates already in your library (0 finished). Propose `bob ref create` for the three docs pages on issue types, issue templates, and issue-form syntax if you want them in `ref/` before the planner runs.
