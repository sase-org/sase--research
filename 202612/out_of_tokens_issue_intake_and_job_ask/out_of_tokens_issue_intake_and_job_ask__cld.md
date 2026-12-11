# Out of Tokens: the closing ask, issue-type intake on sase-org/sase, and a job ask

_Researcher: cld · 2026-12-11 · For the `^reader-act-something` task (Conclusion beat 3 of
3, the post's last words) and the `out_of_tokens` zettel claim._

## TL;DR

- **GitHub already does what you described.** Use **issue forms + a template chooser
  with blank issues turned off**. A reader who clicks "New issue" picks _Bug report_,
  _Feature request_, or _Question_. Each form applies its label (and the native org
  issue type) automatically, so every outside issue arrives with exactly one type. No
  GitHub Action is needed.
- **Most of the setup already exists.** sase-org already has native issue types
  **Bug / Feature / Task**. sase-org/sase already has the GitHub default labels **`bug`,
  `enhancement`, `question`**. What's missing is the four files in
  `.github/ISSUE_TEMPLATE/`, three label edits, and one new org issue type
  (**Question**). Your current `gh` token lacks `admin:org`, so the planner probably
  can't create that type itself. It's a 30-second UI click for you.
- **Three types are the right number.** Bug, feature, and question are enough. I
  considered docs, design feedback, security, and task, and rejected each as a
  _type_ (see §4). Security belongs in a chooser **contact link**, not an issue type.
- **Link to `/issues/new/choose`, not `/issues/new`** (adjustment). `/choose` is the
  chooser's own URL, so it always shows the type prompt. GitHub doesn't document what
  bare `/issues/new` does when templates exist. As a maintainer you'd see a _Blank
  issue_ option your readers won't, so you can't test that path yourself.
- **The beat is good, but it's doing four jobs in ~100 words**: status, support link,
  job ask, and the intro callback. Make the **job ask the real closer** and the
  **intro callback**. Turn the issue link into _evidence_ that SASE isn't abandoned,
  rather than a second call to action.
- **Word choice (adjustment):** say you want to help **build** a company's software
  factory, not be a "factory worker". Your thesis says the job left is _building_ the
  factory. "Worker" reads as the assembly-line role the factory replaces.
- **The job ask needs its own venue (adjustment).** A public GitHub issue is the wrong
  channel for a job referral. Link "introduction" to your LinkedIn profile (or an email
  address you're willing to publish).

---

## 1. What I verified (2026-12-11)

| Fact | How checked | Why it matters |
| --- | --- | --- |
| sase-org/sase is **public**, issues **on**, Discussions **off** | `gh repo view` | Clears the out_of_tokens `[VERIFY on publish: repo public, issues on]` tag. Issues are the only venue, so polls (which need Discussions) are already off the table. |
| Repo labels already include `bug` ("Something isn't working"), `enhancement` ("New feature or request"), `question` ("Further information is requested"), plus `documentation`, `duplicate`, `wontfix`, etc. | `gh label list` | You don't need new labels, just a rename and better descriptions. No issue currently uses `enhancement` or `question`, so a rename is free. |
| Org issue types exist: **Task, Bug, Feature** (created 2026-02-24, all enabled). Bryan is an org **admin**. | `gh api orgs/sase-org/issue-types` | Forms can set a native type today for Bug and Feature. **Question** has to be created. |
| No `.github/ISSUE_TEMPLATE/` exists, and there is no org-level `sase-org/.github` repo | `ls`, `gh api` | Everything below is new. Nothing to migrate. |
| Repo automation creates issues via `gh issue create --label install-canary` (install-smoke.yml) and release-steward | grep of `.github/workflows` | API/CLI issue creation **bypasses** issue forms, so `blank_issues_enabled: false` can't break these bots. |
| Private vulnerability reporting is **disabled** | `gh api repos/sase-org/sase/private-vulnerability-reporting` | Optional hygiene item for a public repo about to get HN traffic (§7). |
| `gh` 2.96 supports `gh issue create --type Bug`. Token scopes are `repo, read:org, gist, admin:public_key` (no `admin:org`). | `gh --version`, `gh auth status` | The planner can edit labels and land files. Creating an org issue type probably needs `admin:org` (or a fine-grained "Issue Types: write" token), so expect to click it in the UI. |
| `sase version` exists. `sase --version` does not. `sase doctor` has a support-oriented JSON mode (`-j`). | ran them; `docs/guides/diagnose-with-doctor.md` | The bug form should ask for `sase version` and `sase doctor`. The `sase version` output includes home-directory paths, so the form tells reporters they may redact them. |
| All four draft files in §8 pass `check-jsonschema --builtin-schema vendor.github-issue-forms` / `vendor.github-issue-config`. The schema is strict (an unknown top-level key fails) and accepts `type:`. | ran locally | The planner can lint before landing instead of discovering errors on github.com. |
| Launch is planned for **2027-01-12** (`^put-date-calendar`), so "~1 week after" means job search from about **2027-01-19** | vault | The issue setup has to land on `master` before launch day. |
| The intro opens: _"I've always been proud to call myself a Software Engineer. It's always been an easy thing to take pride in (🤑)… ~1 user"_ | `sase_blog_contents.md` | These are three ready-made callback hooks for the last beat: **pride / "Software Engineer"**, **🤑**, **~1 user**. |

No decision record in `roster:decisions` governs GitHub issue intake or support venues.

## 2. How GitHub supports "pick a type when you open an issue"

There are three mechanisms. They differ in where they live and what they enforce.

**A. Issue forms + template chooser (the prompt).** These are YAML files in
`.github/ISSUE_TEMPLATE/`. Each form's top-level `labels:` key is _"Labels that will
automatically be added to issues created with this template. If a label does not
already exist in the repository, it will not be automatically added"_. The `type:` key
is _"The issue type that will be automatically added to issues created with this
template"_. A `config.yml` with `blank_issues_enabled: false` removes the blank option,
so _"Contributors with Read or Triage roles will only see the configured templates"_.
Write/Maintain/Admin users still get a "Blank issue (Maintainers only)" choice.
Templates and `config.yml` only take effect once they're on the **default branch**
(`master`).

**B. Native issue types (the field).** These are defined at the organization level, up
to 25 per org. The defaults are task, bug, and feature, and they're shared across every
repo in the org. A type is single-valued: an issue has at most one, which is the right
model for "type". A label isn't. Types show as a badge on the issue, can be searched
with `type:Bug`, and can be set with `gh issue create --type`. They can be created in
Settings → Planning → Issue types, or with `POST /orgs/{org}/issue-types`.

**C. One form with a "Type" dropdown, plus a GitHub Action that maps the answer to a
label.** I reject this. It adds a workflow to maintain, a few seconds of label-less
limbo per issue, and another CI surface, and gets you nothing that A doesn't already
give natively.

**Recommendation: A, with each form setting both `labels:` and `type:`.** The label is
what you asked for. It shows in every issue list, email, and `gh issue list --label`
filter. The type is GitHub's purpose-built single-select field, and Bug/Feature already
exist at org level. It costs one extra line per form. The two can drift only if someone
with triage rights edits one and not the other, and that's only you. If you'd rather
keep one moving part, drop the `type:` lines. Labels alone fully meet the requirement.

**Caveats to know before launch day**

1. **Your own testing is misleading.** As an admin you'll see the blank-issue option and
   possibly different `/issues/new` behavior. Test the reader path from a non-
   collaborator account (or ask a friend) before 2027-01-12.
2. **`/issues/new` vs `/issues/new/choose`.** GitHub's docs don't say what a direct
   `/issues/new` visit does when templates exist. I couldn't confirm a redirect, and
   only Forgejo documents one. `/issues/new/choose` is the chooser itself, so it
   behaves the same for everyone. Use it in the post.
3. **API/CLI issues skip the forms.** Someone running `gh issue create` from a terminal
   won't get a type. That's rare, and you're the only triager, so don't add automation
   for it.
4. **Create labels and the Question type before the forms land.** A form whose label
   doesn't exist silently skips it. GitHub doesn't document what a form with an unknown
   `type:` does, so don't find out on launch day.

## 3. The type list

| Type (label · issue type) | Description you give it | Status |
| --- | --- | --- |
| `bug` · Bug | "A product defect: SASE doesn't work the way you expected." | Label and type exist. Update the label description. |
| `feature` · Feature | "A new feature request or idea." | **Rename** `enhancement` → `feature` (keeps color/associations). The type exists. |
| `question` · **Question** (new) | "A question about using SASE or why it works the way it does." | Label exists, but GitHub's default description ("Further information is requested") means _the maintainer needs more info_, which is a different meaning. **Rewrite it.** Create the org type. |

The question form's description deliberately invites _"why was it designed this way?"_
questions. That keeps the 2026-12-09 recommended ask ("which design decision did I get
most wrong?") reachable without a separate type.

**Considered and not added:**

- **Documentation.** A docs typo or broken sase.sh link is "something not working the
  way I expected", so it's a bug. The `documentation` label stays as a triage label you
  can add yourself.
- **Design feedback / critique.** This is what "shape v2" would have needed. With
  limited time you don't want to invite open-ended design threads as a category.
  Critique fits under Question ("why…?") or Feature ("idea").
- **Security vulnerability.** This must _not_ be a public issue type. Use a `config.yml`
  contact link to private vulnerability reporting (§7, optional).
- **Poll.** Dropped per your requirement. Polls need Discussions anyway.
- **Task.** Already an org type. It's for your own work, so outside reporters never see
  it, because no form sets it.

## 4. Is this a good idea?

**The issue setup: yes, and cheap.** It's four small files and four `gh` commands. The
direct payoff is modest. With "~1 user", few readers will install SASE, so bug reports
will be rare. The real value is twofold:

1. The post's one link lands on a tidy three-choice chooser. That signals a maintained
   project, so the repo itself backs up the "not abandoned" sentence.
2. Typed, structured reports cost less to triage, which is exactly what you need once
   your hours shrink.

The main way issue forms fail is **friction**. Keep it to **two required fields on the
bug form and one each on the others** (the drafts in §8 do).

**Questions in Issues rather than Discussions: agreed.** GitHub's conventional advice is
to route questions to Discussions Q&A. For a solo maintainer with shrinking time, one
inbox beats two. Keep Discussions off.

**The closing beat: good instinct, overloaded execution.** The cue card budget is ~80–120
words, and your requirements now ask the beat to do four things:

| Job | Keep? | Notes |
| --- | --- | --- |
| Status ("out of time, money, tokens", not abandoned, job search soon) | Yes, 2 sentences max | Be concrete about what continues ("still my daily driver", "I'll read every issue"). Don't over-promise ("I'll fix everything"). |
| Support link (bugs/questions) | Yes, as a clause | Put it inside the "not abandoned" sentence. It's _proof_ of maintenance, not a second call to action. |
| Job ask | **Yes, as the closer** | This is the ask with real stakes in January 2027, and the one most readers (non-users) can act on: forward the post, make an intro. |
| Callback to intro | Yes, fused with the job ask | "Proud to call myself a Software Engineer" + "building the factory is the only job left" → "that's the job I'm looking for". |

**Risks of the job ask, and how to blunt them:**

- _"The whole post was a résumé."_ Keep the ask to the last two sentences, conditional
  ("if this post rang true…"), and asking for an _introduction_, not a hire. A one-line
  "I'm looking" at the end of a substantive post is normal on HN and LinkedIn.
- _Staleness._ "Starting next week" is fine because the post is dated. Plan an
  `**Update (date):**` line for when you're hired, so the ask doesn't outlive its truth.
- _No venue._ The ask has to link somewhere private-ish. **LinkedIn** is where the
  hiring-adjacent readers already are, and the Day-0 LinkedIn post can repeat the same
  ask.

**Drop "steal the ideas" and "shape v2" from this beat (adjustment).** Beat 2 (tree
shaker / jelly) already owns "take the ideas without adopting the tool". "Shape v2"
implies a roadmap you won't have hours to staff, which is the opposite of the honest
"time will be limited" message. "Break it" survives implicitly as the bug link.

## 5. Adjustments to your requirements (called out)

1. **Link `/issues/new/choose` instead of `/issues/new`.** It's deterministic for every
   reader and has the same effect. If you strongly prefer the shorter URL, keep it, but
   test it from a non-collaborator account before launch.
2. **Set native issue types alongside labels** (Bug, Feature, plus a new Question type).
   You asked for labels, and labels remain. Types are a one-line addition per form.
3. **Rename `enhancement` → `feature` instead of adding a second feature-ish label.**
   Rewrite the `question` label description so it means "a question about SASE", not
   GitHub's default "maintainer needs info".
4. **No `type:` prefix on label names** (`bug`, not `type:bug`). Native issue types now
   own the word "type". Prefixed labels would duplicate that concept and diverge from
   GitHub's defaults.
5. **"Help build its software factory", not "factory worker".** If you want the irony of
   "worker", set it up explicitly. Otherwise it undercuts the thesis.
6. **Give the job ask its own link** (LinkedIn or a public email), separate from the
   GitHub issue link.
7. **Drop "steal the ideas / shape v2"** from beat 3 (beat 2 owns borrowing, and "shape
   v2" contradicts limited time).
8. **Vault follow-through.** Rewrite `[[sase_blog_launch#^polls-preview]]`. It still
   says "Create the conclusion's polls as type:poll GitHub issues". Change it to "Verify
   the issue chooser from a non-collaborator account; upload the social preview." Also
   retire the `sase_blog.md:143` type:poll idea, and add a dated out_of_tokens note
   recording that the 2026-12-09 "which design decision did I get most wrong" ask was
   replaced by the support-link + job-ask version.

## 6. The claim

**Recommended claim** (for `out_of_tokens.md` frontmatter):

> I'm just about out of time, money, and tokens to spend on SASE. It isn't abandoned
> (it's still my daily driver, and if you hit a bug or have a question, please
> [open an issue](https://github.com/sase-org/sase/issues/new/choose)), but starting next
> week most of my hours go to finding my next job. So if this post rang true and your
> company needs someone to help build its software factory, I'd be grateful for an
> introduction.

**Prose drafts for the final beat** (~110–130 words each; pick one voice):

_Option A, earnest close (my pick):_

> I'm just about out of time, money, and tokens to spend on SASE. I'm not walking away
> from it. It's still how I write software every day. But starting next week, most of my
> hours go to finding my next job, so replies will be slower than I'd like. If you try
> SASE and hit a bug, or just have a question,
> [open an issue](https://github.com/sase-org/sase/issues/new/choose); I'll read every
> one.
>
> And if this post rang true, and your company is looking for someone to help build its
> software factory, I'd be grateful for an [introduction](LINKEDIN_URL). I've always
> been proud to call myself a Software Engineer. If building the factory is the only job
> left for us, it's the one I want.

_Option B, lighter, using the 🤑 and "~1 user" hooks:_

> I'm just about out of time, money, and tokens to spend on SASE. Pride, it turns out,
> doesn't pay for tokens (🤑). SASE isn't abandoned. It's still my daily driver. But
> starting next week, most of my hours go to finding a job. If you become SASE's second
> user and something breaks, or you have a question,
> [open an issue](https://github.com/sase-org/sase/issues/new/choose) and I'll read it.
> And if you've reached the same conclusion I have, and your company needs someone to
> help build its software factory, I'd be grateful for an [introduction](LINKEDIN_URL).

Option A ends on the strongest line in the post's arc: the intro's pride, the thesis's
"only job left", and the job ask in one sentence. Option B is warmer but spends its
callbacks on jokes, and ends on the ask rather than a landing line. Don't use more than
one of the three intro hooks seriously. Two callbacks in 120 words start to feel
engineered.

## 7. Optional extras (each is cheap, none required)

- **Private vulnerability reporting.** Turn it on (Settings → Code security → Private
  vulnerability reporting, or `gh api -X PUT
  repos/sase-org/sase/private-vulnerability-reporting`). Add a contact link to
  `https://github.com/sase-org/sase/security/advisories/new`. A public repo getting HN
  traffic should have a non-public channel for security reports. Skip the link if you
  don't enable the feature.
- **README status line.** For example: _"SASE is maintained by one person; from
  mid-January 2027, expect slower replies."_ People arriving from HN read the README,
  not the blog's last paragraph.
- **Point `README.md` "Support" and `CONTRIBUTING.md` "Submitting Issues" at
  `/issues/new/choose`.** Both currently link to `/issues`, which works but adds a
  click.

## 8. Recommended solution

**Decision:** issue forms with blank issues disabled. Each form sets a label and a native
issue type. There are three types (bug, feature, question). The blog links to
`/issues/new/choose`. The final beat is status → support link as proof of life → job
ask fused with the intro callback (Option A).

### 8.1 Repo setup (planner, before 2027-01-12)

**Org/repo settings** (outward-facing, so confirm with Bryan first; Question type likely
needs the UI or an `admin:org` token):

```bash
# Labels: two description fixes and one rename (no new labels needed)
gh label edit bug -R sase-org/sase \
  --description "A product defect: SASE doesn't work the way you expected"
gh label edit enhancement -R sase-org/sase --name feature \
  --description "A new feature request or idea"
gh label edit question -R sase-org/sase \
  --description "A question about using SASE or why it works the way it does"

# Org issue type "Question" (org-wide). If this 403s/404s for lack of admin:org, do it in
# https://github.com/organizations/sase-org/settings/issue-types → Create new type.
gh api -X POST orgs/sase-org/issue-types \
  -f name=Question -f description="A question about SASE" -f color=purple -F is_enabled=true
gh api orgs/sase-org/issue-types --jq '.[].name'   # expect: Task Bug Feature Question
```

(I didn't run the POST. Check the color enum in the REST docs if it's rejected.)

**Files** (landed on `master`; numeric prefixes are a common convention for chooser
order):

`.github/ISSUE_TEMPLATE/1-bug.yml`

```yaml
name: Bug report
description: Something in SASE isn't working the way you expected.
type: Bug
labels: [bug]
body:
  - type: markdown
    attributes:
      value: |
        Thanks for trying SASE! Only the first two fields are required.
  - type: textarea
    id: what-happened
    attributes:
      label: What happened, and what did you expect?
    validations:
      required: true
  - type: textarea
    id: repro
    attributes:
      label: How can I reproduce it?
      description: The commands you ran, the prompt or macro you used, and the agent provider (Claude, Codex, ...).
    validations:
      required: true
  - type: textarea
    id: version
    attributes:
      label: Output of `sase version`
      description: Feel free to redact home-directory paths.
      render: text
  - type: textarea
    id: doctor
    attributes:
      label: Output of `sase doctor`
      render: text
```

`.github/ISSUE_TEMPLATE/2-feature.yml`

```yaml
name: Feature request
description: Suggest a new feature or idea for SASE.
type: Feature
labels: [feature]
body:
  - type: textarea
    id: problem
    attributes:
      label: What are you trying to do?
      description: The problem or workflow, not just the solution.
    validations:
      required: true
  - type: textarea
    id: proposal
    attributes:
      label: What would you like SASE to do?
```

`.github/ISSUE_TEMPLATE/3-question.yml`

```yaml
name: Question
description: Ask how SASE works, or why it was designed the way it was.
type: Question
labels: [question]
body:
  - type: textarea
    id: question
    attributes:
      label: Your question
    validations:
      required: true
  - type: textarea
    id: context
    attributes:
      label: What have you already tried or read?
```

`.github/ISSUE_TEMPLATE/config.yml`

```yaml
blank_issues_enabled: false
contact_links:
  - name: SASE documentation
    url: https://sase.sh
    about: Guides and reference docs; the Diagnose problems guide is a good first stop.
  # Add only if private vulnerability reporting is enabled (§7):
  # - name: Report a security vulnerability
  #   url: https://github.com/sase-org/sase/security/advisories/new
  #   about: Please report security issues privately, not as public issues.
```

All four validated locally (`uvx check-jsonschema --builtin-schema
vendor.github-issue-forms .github/ISSUE_TEMPLATE/[0-9]-*.yml` and `--builtin-schema
vendor.github-issue-config .github/ISSUE_TEMPLATE/config.yml`). The planner should rerun
both, then follow the repo's `lint_and_test` memory before finishing.

**Order matters:** create the labels and the Question type _before_ the files reach
`master`. If the Question type can't be created, land `3-question.yml` without its
`type:` line (the label still works) and add the line later.

### 8.2 Verify (add to the publish checklist)

1. On github.com, open each template file on `master`. GitHub shows form errors in the
   file view.
2. From a **non-collaborator** account: open `https://github.com/sase-org/sase/issues/new/choose`.
   Expect exactly three choices plus "SASE documentation", and no blank issue. Optionally
   also open bare `/issues/new` to see where it lands.
3. File one throwaway issue through a form. Confirm the label and type badge appear,
   then delete it (admins can delete issues).
4. Confirm `install-smoke`'s `gh issue create --label install-canary` path still works on
   its next red run. It should, because the API bypasses forms.

### 8.3 Blog and vault (Bryan)

1. Replace the `out_of_tokens.md` claim with the §6 claim, and draft the beat from
   Option A. Fill in `LINKEDIN_URL`.
2. Add a dated note to `out_of_tokens.md`: polls dropped, venue is
   `/issues/new/choose`, job ask added, and "steal / shape v2" moved out (beat 2 owns
   borrowing). Extend the VERIFY tag to _"repo public, issues on, chooser verified from a
   non-collaborator account"_.
3. Rewrite `[[sase_blog_launch#^polls-preview]]` as described in §5.8. Mirror the job
   ask in the Day-0 LinkedIn copy.
4. Add a follow-up task: when hired, add an `**Update (date):**` line to the post that
   retires the job ask.

---

## Sources

- GitHub Docs: [Syntax for issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms) (`labels`, `type` top-level keys)
- GitHub Docs: [Configuring issue templates for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository) (`config.yml`, `blank_issues_enabled`, maintainers-only blank option, default-branch requirement)
- GitHub Docs: [About issue and pull request templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates)
- GitHub Docs: [Managing issue types in an organization](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-types-in-an-organization) (25-type limit, default Task/Bug/Feature)
- GitHub Docs: [REST API endpoints for issue types](https://docs.github.com/en/rest/orgs/issue-types) and [changelog, 2025-03-18](https://github.blog/changelog/2025-03-18-github-issues-projects-rest-api-support-for-issue-types)
- Fedora Forge docs, [Issue and Pull Request Templates](https://docs.fedoraproject.org/ga/forge-documentation/issue_pull_request_templates/) (Forgejo's `/issues/new` → `/choose` redirect; shown as a contrast, since GitHub doesn't document this)
- Live checks on 2026-12-11: `gh repo view`, `gh label list`, `gh api orgs/sase-org/issue-types`, `gh api repos/sase-org/sase/private-vulnerability-reporting`, `gh auth status`, `check-jsonschema` 
- Vault: `sase_blog_zettel/out_of_tokens.md`, `sase_blog_zettel/tracks/section/close.md`, `sase_blog_contents.md` (intro), `sase_blog_launch.md` (`^polls-preview`), `sase_blog_v1_draft.md` (`^reader-act-something`, `^put-date-calendar`), `ref/notes/sase_blog_zettel_section_close_261209__v3.md`
