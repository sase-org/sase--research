# Out of Tokens: GitHub issue intake and the closing job ask (consolidated)

> **Research query:** How should the claim in the `out_of_tokens.md` blog zettel note (the
> last beat of the SASE post's Conclusion) be rewritten so it drops `type:poll` issues,
> sends readers with bugs or questions to `https://github.com/sase-org/sase/issues/new`,
> makes clear SASE is not being abandoned even though the author's job search starts about
> a week after the post, and gently asks like-minded readers for a job recommendation at a
> company hiring a new software factory worker — and how should `sase-org/sase` be set up
> so new issues automatically prompt for a type label (at least bug, feature, and
> question) and it just works? Critique the plan, call out any justified requirement
> adjustments, and end with a recommended solution.

![Infographic summarizing the BUILD recommendation: a three-card Bug, Feature, and Question issue chooser at sase-org/sase/issues/new that stamps matching labels; a small setup of labels first, three YAML forms plus config.yml on master, and one required field per form; a note that SASE continues while the job search starts about a week after publishing; and a closing job-introduction ask routed to a published email rather than GitHub Issues](out_of_tokens_issue_intake_and_job_ask_infographic.png)

## Bottom line

**Verdict: BUILD.**

All four researchers independently reached the same core conclusion, and my own
verification confirms it: **GitHub already has the "pick a type when you open an issue"
behavior, and it is the issue template chooser, not a label prompt.**
[Land three YAML issue forms plus a `config.yml`](#issue-template-files-on-master) with
`blank_issues_enabled: false` in `.github/ISSUE_TEMPLATE/` on `master`, and the requested
`https://github.com/sase-org/sase/issues/new` link becomes a three-card type picker.
Each form stamps one label and one native org issue type on the reader's behalf — which
matters because public readers *cannot* apply labels themselves (that needs Triage+
permission). No GitHub Action, bot, or Discussions enablement is needed.

[The claim rewrite](#recommended-replacement-claim) is also right: drop the dead
`type:poll` promise, say plainly that the project continues under a smaller time budget,
keep the issue link as the standing invitation, and
[make the job-introduction ask the beat's closer](#recommended-beat-shape) and the
callback to the intro. Governing decision for the planner:
`decisions:corpus-before-mechanism` — three forms and one new org type are the whole
mechanism; no issue fields, auto-triage Actions, or extra taxonomy before human issues
exist. No decision record governs issue intake or support venues directly.

## The claim and the final beat

### Recommended replacement claim

The recommended replacement `claim:` for `out_of_tokens.md`:

> I'm not winding SASE down — it's still how I write software every day — but about a
> week after this post goes up, most of my time shifts to finding a job. If you hit a
> bug or have a question, [open an issue](https://github.com/sase-org/sase/issues/new);
> and if this post rang true and your company is hiring another software factory
> worker, I'd be grateful for an introduction.

This satisfies every stated requirement: no polls, the exact requested URL,
not-abandoned + the ~1-week job-search clock, and the gentle referral ask with the
factory-worker callback. It is a writing cue, not final prose; the beat budget is
80–120 words with one hyperlink (cue card), so the issue link is the beat's only
hyperlink and the contact route rides as plaintext/mailto.

### Recommended beat shape

Status → proof of life → job ask as closer.

All four reports converged on the same structural insight: **the issue link is
evidence that SASE isn't abandoned, not the climax; the job introduction is the one
ask most readers can actually act on, so it closes the post and carries the intro
callback.** Draft (~110 words, Bryan's voice to finish):

> I'm not abandoning SASE — it's still how I write software every day. But about a
> week after this post goes up, most of my hours shift to finding my next job, so the
> time I can spend here gets scarce and replies will be slower than I'd like. If you
> try SASE and something breaks, or you just have a question,
> [open an issue](https://github.com/sase-org/sase/issues/new) — I'll read every one.
> And if this post rang true — if building the software factory looks to you like the
> only job left too — and your company could use another software factory worker, I'd
> be grateful for an introduction: *(contact route)*.
>
> *(optional landing line)* I've always been proud to call myself a Software Engineer.
> This is the version of that job I want to keep doing — with a team.

Editorial guardrails from the swarm: keep the ask conditional ("if this rang true"),
ask for an *introduction*, not a hire; don't promise fixes or a response cadence; use
at most one intro callback hook seriously (pride / 🤑 / "~1 user" — two reads as
engineered); drop "steal the ideas / shape v2" from this beat (beat 2 owns borrowing,
and "shape v2" implies a roadmap the time budget contradicts — "break it" survives
implicitly as the bug link). Alternative full drafts live in the cld (§6, options A/B),
grk, and mus reports. grk's reader-routing figure remains alongside its report
(`figure.png` in this directory).

### Vault follow-through

For Bryan or a vault-editing agent, not the repo planner:

1. Replace the `out_of_tokens.md` claim and add a dated note: polls dropped, venue is
   the issue chooser, job ask added, "steal/shape v2" moved out. Keep the old notes as
   history; also update the visible 2026-12-09 cue so it stops pointing at the
   "design decision you got most wrong" ask.
2. Extend the VERIFY tag to: "repo public, issues on, chooser verified at
   /issues/new from a non-collaborator account, contact route live."
3. Rewrite `sase_blog_launch.md#^polls-preview` — it still says "Create the
   conclusion's polls as type:poll GitHub issues." New text: verify the issue chooser
   from a non-collaborator account; upload the social preview (that half is still
   real).
4. Mirror the job ask in the Day-0 LinkedIn copy, and file a follow-up task: when
   hired, add an `**Update (date):**` line to the post retiring the ask.

## Adjusted requirements

Explicit deltas from the request:

1. **"Prompt for a type label" → template chooser.** GitHub never prompts a visitor to
   pick a label; the chooser is the prompt, and the selected form stamps the label
   (and native type). This meets the intent exactly, scoped to the web path — API/CLI
   issue creation (rare; mostly Bryan's own bots) bypasses it, and no global
   enforcement is promised.
2. **`feature` arrives by renaming `enhancement`**, not by adding a second label
   (verified free). `bug`/`question` descriptions rewritten to be reader-friendly.
3. **Native issue types added alongside labels** (one line per form; new `Question`
   org type, with a no-type fallback). Labels alone would satisfy the letter of the
   request; types are nearly free and give single-valued "kind" semantics.
4. **The beat's one real ask is the job introduction**; bugs/questions become the
   standing invitation inside the "not abandoned" sentence rather than a competing
   call to action. The ask needs its own contact route (published email or LinkedIn),
   never a GitHub issue.
5. **Blank issues off for the public** (`blank_issues_enabled: false`); maintainers
   keep their escape hatch.
6. **Forms are near-blank** (one required field each) so the chooser never costs the
   post its first issues.
7. **Launch-task cleanup added**: `^polls-preview` still instructs creating
   `type:poll` issues and must be rewritten, or launch day executes the abandoned
   plan (see [vault follow-through](#vault-follow-through)).

## How the mechanism works

All reports agree. Three GitHub primitives, one job each:

| Primitive | Lives in | Cardinality | Who sets it on create | Role here |
| --- | --- | --- | --- | --- |
| **Issue form** (YAML template) | `.github/ISSUE_TEMPLATE/` on the default branch | chooser = one screen | Any public visitor who can open issues | **The prompt.** Each form is a card on the chooser. |
| **Label** | Repository | many per issue | Triage+ by hand; a form's top-level `labels:` stamps them regardless of reporter permission | **The requested categories** (`bug`, `feature`, `question`). |
| **Native issue type** | Org settings (Task/Bug/Feature default) | exactly one per issue | Maintainers in the sidebar; a form's top-level `type:` | Purpose-built single-select "kind"; one extra line per form. |

Load-bearing facts:

- A form's `labels:` only applies labels that **already exist** — a missing label is
  silently skipped. Create/rename labels **before** the forms land.
- `config.yml` with `blank_issues_enabled: false` hides the blank option from
  Read/Triage users; Write+ users (i.e., Bryan) keep a "Blank issue (Maintainers only)"
  escape hatch. `contact_links` can route categories off the tracker.
- Templates and `config.yml` only take effect on the **default branch** (`master`).
- Do **not** use `?labels=bug` query parameters in the blog link — they require
  permission to apply labels and fail for public readers.
- A dropdown inside a single form is just body text; mapping it to a label would need
  an Actions workflow. All four reports rejected that option (more moving parts, no
  benefit over three forms). Likewise rejected: legacy Markdown templates (no `type:`
  support) and enabling Discussions (second inbox, contradicts the one-venue beat).

[The chooser-scope diagram](#figure-chooser-scope) traces each issue-creation path under
the proposed setup: Read/Triage users get the chooser, Write+ users keep a blank-issue
escape hatch, and API/CLI creation bypasses forms.

<div id="figure-chooser-scope">

```mermaid
---
title: "Proposed intake: who can bypass forms?"
accTitle: "Web permission and API bypass paths"
accDescr: "With the proposed forms on master, Read and Triage users use the chooser, Write users can choose a blank issue, and API or CLI creation bypasses forms."
config:
  flowchart:
    rankSpacing: 18
    nodeSpacing: 18
    wrappingWidth: 200
---
flowchart TD
  ROUTE{{"`**Issue creation path?**`"}}
  MAINT{{"`**Use a template?**`"}}
  PICK["`**Template chooser**<br/>Bug, Feature, Question`"]
  FORM["`**Form submission**<br/>Preset label; configured type`"]
  BLANK["`**Maintainer blank issue**<br/>Forms bypassed`"]
  API["`**API / CLI issue**<br/>Forms bypassed; bots unchanged`"]
  ROUTE -.->|"Web: Read / Triage"| PICK
  ROUTE -.->|"Web: Write+"| MAINT
  ROUTE -.->|"API / CLI"| API
  MAINT -.->|"Yes"| PICK
  MAINT -.->|"No"| BLANK
  PICK -.->|"Choose and submit a form"| FORM
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3
  class ROUTE,MAINT decision
  class PICK,FORM focus
  class BLANK,API outcome
  class PICK,FORM proposed
```

_With forms live on master, web permissions determine the blank option; API (programmatic) and CLI (command-line) creation bypass forms._

</div>

## Verified live state

Verified 2026-12-11, multiply corroborated. Every item below was observed by at least
two researchers and re-verified by the lead (`gh label list`,
`gh api orgs/sase-org/issue-types`, checkout inspection, issue queries) on 2026-12-11:

- `sase-org/sase` is **public**, issues **on**, Discussions **off**, default branch
  **`master`**, homepage `https://sase.sh`. The venue the claim needs already exists.
- Labels include `bug` ("Something isn't working"), `enhancement` ("New feature or
  request"), `question` ("Further information is requested"), `documentation`, plus bot
  labels (`install-canary`, `release-steward`, `autorelease:*`, `pypi-headroom`). There
  is **no `feature` label**.
- **Zero issues, open or closed, carry `enhancement` or `question`**, and nothing in
  `.github/workflows/`, `CONTRIBUTING.md`, or `README.md` references the `enhancement`
  label (lead re-verified). Renaming it is free.
- Org issue types **Task, Bug, Feature** exist and are enabled (created 2026-02-24).
  There is **no Question type**. Types are org-wide (max 25); creating one needs org
  admin (`admin:org` scope or the UI). Bryan is an org admin; the current `gh` token
  **lacks `admin:org`** (cld verified), so the planner likely cannot create the type
  itself.
- **No `.github/ISSUE_TEMPLATE/` exists** in the repo and there is no org-level
  `sase-org/.github` repo. This is greenfield; nothing to migrate.
- Repo automation (`install-smoke.yml`, release-steward) creates issues via
  `gh issue create` — the API path **bypasses** forms and `blank_issues_enabled`, so
  this change cannot break the bots.
- `CONTRIBUTING.md` already routes external bugs and questions to GitHub Issues;
  `sase version` and `sase doctor -j` exist as support commands (`sase --version` does
  not); `sase version` output can include home-directory paths (redaction note belongs
  on the bug form).
- Launch is planned around **2027-01-12** (`^put-date-calendar`), so "~1 week after"
  means job search from roughly 2027-01-19. Everything below must be live on `master`
  before launch day.
- Bryan's GitHub profile (`bbugyi200`) bio already says "Open to SWE roles" and
  publishes his email (grk verified), so an email contact route is already public.
- The 2026-12-09 cue card for this beat: one ask a reader can act on in a minute,
  ~80–120 words, then a callback to the intro; say what "out of time, money, and
  tokens" means now so the post doesn't read as abandoned; keep break/steal/shape as
  color; skip dollar figures. The intro's ready-made callback hooks: "proud to call
  myself a Software Engineer", 🤑, "~1 user".

## Resolved disagreements

The four reports conflicted on five points. Resolutions, with rationale:

1. **`feature` label: create, rename, or reuse `enhancement`?** (cdx: create alongside;
   cld: rename; grk/mus: reuse `enhancement`.) → **Rename `enhancement` → `feature`**
   (`gh label edit enhancement -R sase-org/sase --name feature`). The lead re-verified
   that zero issues use it and nothing in workflows or docs references it, so the
   rename is free, honors the user's explicitly requested label name, and avoids both a
   duplicate pair (cdx's risk) and a label that doesn't match the post's word
   (grk/mus's cost). Also rewrite the `bug` and `question` descriptions — GitHub's
   default `question` description ("Further information is requested") means
   "maintainer needs more info," not "you may ask questions here."
2. **Create a `Question` org issue type?** (cld/grk: yes; mus: label-only; cdx: skip
   types entirely.) → **Set `type:` on all three forms; create the Question type.**
   Bug and Feature types already exist, so those two lines are free. Question is a
   30-second org-settings click for Bryan (or
   `gh api -X POST orgs/sase-org/issue-types -f name=Question ...` with an `admin:org`
   token the planner probably won't have). **Fallback (everyone's position if
   blocked):** land `question.yml` without `type:` — the label still works — and add
   the line in a follow-up. Never let the type block the launch.
3. **Blog URL: `/issues/new` (user's request; grk/mus) or `/issues/new/choose`
   (cld's adjustment)?** → **Use `/issues/new` as requested, with mandatory pre-publish
   verification; fall back to `/choose` only if verification fails.** The lead tested
   both URLs anonymously: each returns a 302 to login with a `return_to` of the
   original URL, so there is **no logged-out difference** — a reader must sign in to
   file an issue either way. The real question is where a signed-in reader lands.
   GitHub has never documented the bare-URL behavior, and pre-2019 it showed an empty
   form (the Go website and NVDA projects added their own `/choose` redirects for this
   reason), but the 2025 issue-UI rework presents templates on the creation page.
   Since both plausibly work and the user explicitly asked for `/issues/new`, honor it
   and [verify from a non-collaborator account before launch](#acceptance-checklist)
   (admins see different options, so Bryan cannot test this from his own account).
4. **Hiring ask venue.** (cld: LinkedIn; grk: plaintext email + a chooser
   `contact_link`; cdx: don't invent a route — verify one Bryan already publishes.) →
   **Default: the email already public on Bryan's GitHub profile**, since it is
   verified-published; LinkedIn is a fine substitute if Bryan supplies the URL (the
   hiring-adjacent audience lives there, and the Day-0 LinkedIn post can repeat the
   ask). All agree on the invariant: **a job referral must never be a GitHub issue.**
   Optionally add a "Hiring?" `contact_link` (mailto) to the chooser so readers who
   click through still see the path — include it only with Bryan's explicit OK, since
   it repeats his email in a new public place.
5. **"Software factory worker" wording.** (User requested it; cld objects that
   "worker" names the assembly-line role the factory replaces; cdx: keep but set it
   up; grk/mus: keep.) → **Keep the user's phrase — it is his requested framing and
   intentional irony — but give it one sentence of setup so the callback lands**
   (e.g., pair it with the intro's "proud to call myself a Software Engineer" or the
   thesis's "building the factory is the only job left"). Flag cld's alternative
   ("help build its software factory") as the editorial fallback if the irony reads
   wrong out of context. Final wording is Bryan's call; the planner should not dictate
   the prose.

A sixth, smaller split — how many required fields on the bug form — resolves toward
**minimum friction** (cdx/mus): the post is begging for its first issues from "~1 user"
territory, so one required field per form ("what happened and what did you expect?" on
the bug form). Reproduction steps, `sase version`/`sase doctor` output, and context stay
optional, with a redaction note on the version field.

## Implementation spec for the planner

One small phase, in this order (order matters: labels and the type must exist before
forms referencing them reach `master`). Cite `decisions:corpus-before-mechanism`. Route
all commits through the host-owned completion workflow; do not improvise branches/PRs.

### Labels

**Step 1** — labels (repo scope; planner-safe; idempotent).

```bash
gh label edit bug -R sase-org/sase \
  --description "A product defect: SASE doesn't work the way you expected"
gh label edit enhancement -R sase-org/sase --name feature \
  --description "A new feature request or idea"
gh label edit question -R sase-org/sase \
  --description "A question about using SASE or why it works the way it does"
```

Re-check `gh label list` first; create any of the three with `gh label create --force`
only if missing. Leave all bot labels untouched.

### Question org issue type

**Step 2** — `Question` org issue type (needs org admin; may need a human gate).

```bash
gh api --method POST /orgs/sase-org/issue-types \
  -f name='Question' \
  -f description='A question about SASE, including a take on a design decision' \
  -f color='purple' -F is_enabled=true
gh api orgs/sase-org/issue-types --jq '.[].name'   # expect: Task Bug Feature Question
```

If this 403s (current token lacks `admin:org`), gate it to Bryan — it is one click at
`https://github.com/organizations/sase-org/settings/issue-types` — and land the
question form without its `type:` line in the meantime. Do not disable Task, Bug, or
Feature; Task stays enabled but off the chooser (no form sets it).

### Issue template files on master

**Step 3** — four files on `master` (numeric prefixes control chooser order).

cld validated this file shape locally with
`uvx check-jsonschema --builtin-schema vendor.github-issue-forms` (forms) and
`vendor.github-issue-config` (config); the planner should rerun both before landing.
Use the org type's exact display name (`Bug`, `Feature`, `Question`) in `type:` and
verify with a throwaway issue after merge.

`.github/ISSUE_TEMPLATE/1-bug.yml`:

```yaml
name: Bug report
description: Something in SASE isn't working the way you expected.
type: Bug
labels: [bug]
body:
  - type: markdown
    attributes:
      value: |
        Thanks for trying SASE! Only the first field is required — share what you
        know; a complete diagnosis is not needed. Replies may be slow (the author is
        job-searching), but he reads every issue.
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
      description: Commands you ran, the prompt or macro you used, the agent provider (Claude, Codex, ...).
  - type: textarea
    id: version
    attributes:
      label: Output of `sase version` and/or `sase doctor`
      description: Feel free to redact home-directory paths.
      render: text
```

`.github/ISSUE_TEMPLATE/2-feature.yml`:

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

`.github/ISSUE_TEMPLATE/3-question.yml`:

```yaml
name: Question
description: Ask how SASE works, or why it was designed the way it was.
type: Question   # drop this line if the org type doesn't exist yet
labels: [question]
body:
  - type: textarea
    id: question
    attributes:
      label: Your question
      description: This is also the right card for "I think you got a design decision wrong."
    validations:
      required: true
  - type: textarea
    id: context
    attributes:
      label: What have you already tried or read?
```

`.github/ISSUE_TEMPLATE/config.yml`:

```yaml
blank_issues_enabled: false
contact_links:
  - name: SASE documentation
    url: https://sase.sh
    about: Guides and reference docs; a good first stop before filing a question.
  # Optional, only with Bryan's explicit OK (repeats his public email):
  # - name: Hiring a software factory worker?
  #   url: mailto:<bryan's published email>
  #   about: If the post rang true and your company is hiring, email Bryan directly.
  # Optional, only if private vulnerability reporting is enabled first:
  # - name: Report a security vulnerability
  #   url: https://github.com/sase-org/sase/security/advisories/new
  #   about: Please report security issues privately, not as public issues.
```

### Doc touch-ups

**Step 4** — one-line doc touch-ups (cheap, recommended).

- `CONTRIBUTING.md` "Submitting Issues": new issues go through the template chooser —
  pick Bug, Feature, or Question. Leave the internal bead workflow unchanged.
- Optionally point README "Support" at the chooser and add a one-line maintenance-mode
  note ("maintained by one person; from mid-January 2027, expect slower replies") —
  HN readers see the README, not the post's last paragraph.
- Optional hygiene (cld): enable private vulnerability reporting
  (`gh api -X PUT repos/sase-org/sase/private-vulnerability-reporting`) before adding
  its contact link.

### Acceptance checklist

**Step 5** — acceptance checklist (before 2027-01-12).

1. The three labels exist with the new names/descriptions; bot labels intact.
2. The four files are live on `master` and render without errors in GitHub's file view.
3. From a **non-collaborator account** (Bryan's own admin view is misleading):
   `https://github.com/sase-org/sase/issues/new` lands on the three-card chooser with
   the contact link(s) and no public blank-issue option. If it doesn't, switch the
   blog link to `/issues/new/choose` and re-verify.
4. One throwaway submission per form arrives with the right label **and** type badge
   (`label:bug`, `type:Bug` searches work); delete the test issues afterwards.
5. The `install-smoke` / release-steward bot issue path still works (API bypasses
   forms, so it should).

### Explicitly out of scope

No `type:poll` anywhere; no Discussions; no Actions/bot relabeling or auto-triage; no
issue fields (Priority/Effort/dates); no fourth public type (docs → bug or question;
security → contact link; design critique → question; Task stays maintainer-only); no
templates on `sase-core` or sidecars (the blog links only to `sase-org/sase`); do not
enable "issue creation: collaborators only" (it would kill the CTA); no new
`CODE_OF_CONDUCT.md` invented for a form checkbox.

## Open questions

Each with a recommended default:

| Question | Recommended default |
| --- | --- |
| Contact route for the introduction ask | The email already public on Bryan's GitHub profile (plaintext/mailto in the beat); switch to LinkedIn if Bryan supplies the URL. Bryan confirms before publish. |
| "Hiring?" contact link on the chooser | Include it (gated on Bryan's OK to repeat his email there); otherwise ship without it. |
| `Question` org type | Create it (Bryan's one UI click if the planner's token 403s); ship the form label-only in the meantime. |
| Blog URL | `/issues/new` as requested; verify from a non-collaborator account pre-publish; fall back to `/issues/new/choose` on failure. |
| "software factory worker" phrasing | Keep it, with one setup sentence so the irony lands; cld's "help build its software factory" is the fallback. |
| Private vulnerability reporting | Enable it and add the security contact link (cheap hygiene for HN traffic); skip both if Bryan declines. |
| README/CONTRIBUTING pointers | Add the one-line chooser pointers. |
| Record note title | Keep "Out of Tokens"; the prose explains it immediately. |

## Provenance and sources

**Lead researcher** · 2026-12-11 · Consolidates independent reports by cdx, cld, grk,
and mus (siblings in this directory) plus the lead's own verification on 2026-12-11.
Feeds the `out_of_tokens.md` claim rewrite, the last beat of the Conclusion
(`^reader-act-something` in `~/bob/sase_blog_v1_draft.md`), and a planner
(`research.90.plan`) that will set up `sase-org/sase` issue intake.

- The four sibling reports (`__cdx`, `__cld`, `__grk`, `__mus`) in this directory, each
  with full per-source citations; their live-repo observations were independently
  consistent and re-verified by the lead on 2026-12-11.
- Lead verification, 2026-12-11: `gh label list --repo sase-org/sase`,
  `gh api orgs/sase-org/issue-types`, `gh issue list --label enhancement/question
  --state all` (both empty), greps of `.github/workflows/`, `CONTRIBUTING.md`,
  `README.md` (no `enhancement` references), checkout `.github/` listing (no
  `ISSUE_TEMPLATE/`), anonymous curl of `/issues/new` and `/issues/new/choose` on
  template-bearing repos (both 302 → login with `return_to`), and web search on the
  bare-URL chooser question ([GitHub blog: multiple issue templates](https://github.blog/news-insights/product-news/multiple-issue-and-pull-request-templates/),
  [Go website redirect commit mirror](https://source-hub.etos-pro.ru/go/website/commit/0dd6a27c6afee039c4b4a23d2d27d09064062875),
  [GitHub docs: configuring issue templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)).
- GitHub Docs: [syntax for issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms)
  (`labels:`, `type:`, labels-must-exist), [configuring issue templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)
  (`blank_issues_enabled`, `contact_links`, maintainers-only blank option,
  default-branch requirement), [managing issue types](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-types-in-an-organization)
  (org scope, 25-type limit, Task/Bug/Feature defaults), [REST issue types](https://docs.github.com/en/rest/orgs/issue-types)
  (admin-only mutation), [creating an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue)
  (query-parameter permission caveat).
- Vault: `~/bob/sase_blog_zettel/out_of_tokens.md` (claim + 2026-12-07/08/09 notes),
  `~/bob/sase_blog_v1_draft.md` (`^reader-act-something`, `^put-date-calendar`),
  cue-card and intro context via the cld/grk reports
  (`sase_blog_contents.md`, `sase_blog_launch.md#^polls-preview`,
  `ref/notes/sase_blog_zettel_section_close_261209__v3`).
- SASE memory: `roster:decisions` (read 2026-12-11; `corpus-before-mechanism` is the
  one governing decision; no record governs issue intake or support venues).
