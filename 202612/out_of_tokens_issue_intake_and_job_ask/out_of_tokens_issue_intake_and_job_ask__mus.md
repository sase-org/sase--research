# GitHub Issue Type Labels + Automatic Prompt: Research and Recommendation

Researcher: mus · Date: 2026-12-11
Context: improve the `~/bob/sase_blog_zettel/out_of_tokens.md` record-note claim that feeds
the last beat of the Conclusion (`^reader-act-something` in `~/bob/sase_blog_v1_draft.md`).

Goal from the request: a list of GitHub labels for issue types that automatically prompts
the reporter to pick a type on `sase-org/sase`, set up by a planner agent so it "just works";
support at least `bug`, `feature`, `question`; drop `type:poll`; link to
`https://github.com/sase-org/sase/issues/new`; clarify the project is not abandoned but
maintainer time gets scarce ~1 week after the post (job hunt); end the Conclusion as a
gentle job-referral ask tied to the "software factory worker" framing.

## Verified repo state (observed this session, not inferred)

- `sase-org/sase` is PUBLIC, `hasIssuesEnabled: true`, `hasDiscussionsEnabled: false`
  (via `gh repo view sase-org/sase --json`). So Issues are a live venue; Discussions
  polls are not available. This corroborates the 2026-12-09 note in `out_of_tokens.md`:
  "Issues can't hold polls (those need Discussions, off on sase-org/sase)."
- Existing labels (via `gh label list --repo sase-org/sase`): `bug`, `documentation`,
  `duplicate`, `enhancement`, `good first issue`, `help wanted`, `invalid`, `question`,
  `wontfix`, plus `autorelease: pending/tagged`, `pypi-headroom`, `install-canary`,
  `release-steward`. So `bug` and `question` already exist; there is **no `feature` label**
  — the closest is the default `enhancement` ("New feature or request").
- Org issue types (via `gh api orgs/sase-org/issue-types`): exactly three enabled types —
  `Task` ("A specific piece of work"), `Bug` ("An unexpected problem or behavior"),
  `Feature` ("A request, idea, or new functionality"). Up to 25 types per org are allowed;
  owners can add/edit/disable them under org Settings or via
  `POST/PUT /orgs/{org}/issue-types` (requires org admin).
- `.github/` in the checkout contains only `actions/` and `workflows/`; there is **no**
  `.github/ISSUE_TEMPLATE/` yet. This is greenfield template work.

## How GitHub "prompt for a type label" actually works

There is no built-in "pick a label from a dropdown that becomes the issue's label."
What the request is "pretty sure exists" is the **issue template chooser**, which is the
right mental model with one correction: the reporter picks a *template*, and the
template auto-applies classification. Concretely:

1. **Multiple templates = the prompt.** Each file in `.github/ISSUE_TEMPLATE/` (modern
   YAML issue forms `bug.yml`, `feature.yml`, `question.yml`, or legacy Markdown
   `bug_report.md` with front matter) becomes a card on `.../issues/new/choose`.
   Visiting `.../issues/new` redirects to that chooser once templates exist, so the
   requested `https://github.com/sase-org/sase/issues/new` link automatically becomes
   the type picker. No extra "prompt" setting is needed beyond shipping the templates.
2. **Per-template auto-classification.** A YAML form sets it declaratively at the top
   level, e.g. `labels: ["bug"]` and `type: bug` (both shown in the official syntax doc
   example). Legacy Markdown templates use front matter (`---`, `name:`, `about:`,
   `title:`, `labels:`, `assignees:`). Either way the reporter never touches the Labels
   sidebar.
3. **Labels must pre-exist.** If a template names a label that does not exist in the
   repo, GitHub silently skips it — it does not create it. So the planner must create
   (or confirm) each label *before/with* landing the templates. `gh label create --force`
   is idempotent and the standard automation path.
4. **Why auto-labels matter here:** only users with triage permission or above can apply
   labels by hand; a first-time external reporter generally cannot. A template's
   `labels:` key labels the issue *on the reporter's behalf* regardless of permission.
   That is precisely the mechanism that lets drive-by blog readers self-classify.
5. **`config.yml` controls the chooser, not the labels.** `.github/ISSUE_TEMPLATE/config.yml`
   sets `blank_issues_enabled` (whether a free-form "blank issue" card also appears) and
   optional `contact_links` (point elsewhere, e.g. docs, Discussions, security policy).
   With `blank_issues_enabled: false`, read/triage users see only the templates, while
   write/maintain/admin users still get a maintainer-only blank-issue option. There is no
   `config.yml` switch that *creates* labels.

Related 2026 context: GitHub finished rolling out org-level **Issue Types** (GA April 2025
for orgs; REST support March 2025; personal-account repos November 2026) alongside typed
Issue Fields, sub-issues, and Projects integration. Current guidance is: **type = what
kind of work (exactly one per issue, org vocabulary); labels = everything else
(component, status, priority, area)**. Templates can set both at once, which is what I
recommend below.

## Options considered

**A. Three YAML issue forms + `config.yml` (recommended).** `bug.yml`, `feature.yml`
(or `enhancement.yml` — see naming below), `question.yml`, each with `labels:` and
`type:` defaults, short bodies, almost no required fields; `config.yml` with
`blank_issues_enabled: false` plus one `contact_links` entry if a better venue exists
for a category. Best structured data, best mobile rendering, per-type placeholders and
validations. Slightly more YAML than legacy Markdown, but the documented path.

**B. Three legacy Markdown templates.** Same chooser, less expressive (one free-form
body each, front-matter `labels:` only — no `type:`). Viable fallback if the planner
wants the smallest diff, but strictly worse than A now that org types exist and forms
support `type:`.

**C. One generic form with a "what kind is this?" dropdown.** Tempting because it looks
like "prompt for a label," but a dropdown value is just body text — it does **not** set
`labels:` or `type:`. Making it classify requires an Actions workflow or bot to parse
the body and relabel, which is more moving parts, more failure modes, and slower
feedback than A. Only worth it if Bryan insists on a single template.

**D. Enable Discussions and route questions/polls there.** Architecturally the cleanest
home for open-ended questions and any future poll-like threads, but it contradicts two
constraints: Discussions are currently off, and the Conclusion beat explicitly funnels
everyone to one venue (`/issues/new`). Do not split the ask across two venues in the
post that is begging for its first issues. Revisit only if question volume becomes a
triage problem.

## Critique: is this a good idea?

Yes, with the scope kept deliberately small. For a solo-maintainer repo about to enter
job-hunt maintenance mode, three tiny templates are one of the cheapest triage
investments available: they convert "please file issues" from a blank page into three
guided cards, self-label the intake, and cost ~4 small files plus at most one new label.
The failure mode it fixes is real — unlabeled, under-specified drive-by issues that a
time-constrained maintainer must then triage by hand.

Three cautions, each with an adjustment (flagged with **[ADJUSTMENT]**):

1. **Do not add friction to the very action the post begs for. [ADJUSTMENT: keep forms
   near-blank.]** A Conclusion that says "break it, tell me what I got most wrong" must
   land on a form that takes under a minute. Keep each form to 2–4 fields, make almost
   nothing `required: true` (a required dropdown/checkbox is the classic abandonment
   point), and keep `blank_issues_enabled: false` *only* because maintainers retain a
   blank-issue escape hatch and the chooser itself stays the prompt. If Bryan prefers
   maximal conversion over maximal structure, `blank_issues_enabled: true` is defensible;
   I still recommend `false` because the chooser *is* the requested prompt and unlabeled
   blanks defeat it.
2. **`feature` vs `enhancement` naming collision. [ADJUSTMENT: reuse `enhancement`,
   do not mint `feature` as a label.]** The repo already has `enhancement` with the
   standard GitHub meaning and color; the org already has the `Feature` *type*. Adding a
   second `feature` label creates two spellings for one concept across search, automation,
   and the post's prose. Map the "feature request" template to `type: Feature` +
   `labels: ["enhancement"]`. If Bryan feels strongly that the post's word "feature" must
   match a label literally, then create `feature` and deprecate `enhancement` — but do
   not carry both.
3. **`question` has no matching issue type. [ADJUSTMENT: ship `question` as label-only,
   do not mint a `Question` org type unless volume justifies it.]** The org's types are
   Task/Bug/Feature. A fourth org-level `Question` type is possible (limit is 25) but it
   spends shared org vocabulary on what is currently a low-volume, repo-local need, and
   every new type shows up across all org repos. Keep `question.yml` with
   `labels: ["question"]` and no `type:` (or `type: Task` if Bryan wants every issue
   typed — I would leave it untyped rather than mis-type questions as tasks). If
   questions later drown bugs/features, revisit with a `Question` type or Discussions.

Two smaller points: (a) the planner cannot create org issue types unless it runs with an
org-admin credential — labels (repo scope) and template files (repo commit) are safe to
delegate; a `Question` type, if ever wanted, is a manual Settings click, not planner
work. (b) Verify on publish that issues stay open and the chooser renders — the 2026-12-08
proposed claim already carries that `[VERIFY on publish]` caveat and it should survive
into the final copy.

## Suggested claim direction (for the `out_of_tokens.md` rewrite, not the planner)

Constraints honored: no `type:poll`; link to `/issues/new`; explicit "not abandoned, but
time-limited starting ~1 week after posting"; gentle job-referral ask for readers who
share the thinking and can hire a "software factory worker."

Draft shape (adapt freely; keep it to the post's voice — this is scaffolding, not final copy):

> I'm not shutting SASE down, but I'm about to go find a job — starting about a week
> after this post, my SASE time drops to nights and weekends. So I'll end with two asks.
> First: if SASE breaks for you, or a design decision in here looks wrong, tell me in a
> [GitHub issue](https://github.com/sase-org/sase/issues/new) — pick bug, feature, or
> question and say it in a minute; drive-by reports are welcome and I'll triage what I
> can. Break it, steal the ideas, or help shape v2. Second, softer: if this essay's view
> of software work rings true and your company is hiring another factory worker, I'd be
> grateful for a referral.

Why this shape: it names the status honestly (maintenance, not abandonment), dates the
constraint without over-promising availability, keeps one venue and one link, lowers the
bar ("a minute," "drive-by"), preserves the break/steal/shape color, and separates the
project ask from the personal ask so the job line reads as gentle rather than the price
of admission.

## Recommended solution (what the planner should actually do)

1. **Labels (repo scope, planner-safe):** ensure `bug` and `question` descriptions are
   blog-friendly; **reuse `enhancement`** for feature requests rather than minting
   `feature` (see adjustment above). Idempotent setup, e.g.
   `gh label create bug --color d73a4a --description "Something isn't working" --force`
   (repeat for `question`, `enhancement`; only create what is missing — `gh label list`
   already shows all three exist, so this step is verify-and-fix-descriptions).
2. **Templates (repo commit):** land four files —
   `.github/ISSUE_TEMPLATE/bug.yml` (`labels: ["bug"]`, `type: Bug`),
   `.github/ISSUE_TEMPLATE/feature_request.yml` (`labels: ["enhancement"]`,
   `type: Feature`), `.github/ISSUE_TEMPLATE/question.yml` (`labels: ["question"]`,
   no `type:`), and `.github/ISSUE_TEMPLATE/config.yml` with
   `blank_issues_enabled: false` and no `contact_links` unless a better venue is named.
   Keep each body to an intro `markdown` block plus 2–3 inputs (what happened / what you
   expected / version for bugs; problem-to-solve / imagined fix for features; one
   free-text box for questions). Title prefixes (`[Bug]: `, `[Feature]: `,
   `[Question]: `) optional but helpful.
3. **Verify (planner's done-criteria):** `gh label list` shows the three labels; the
   four files are on the default branch; `https://github.com/sase-org/sase/issues/new`
   renders the three-card chooser (this is the "automatic prompt" — no further setting
   exists); one dry-run issue per template confirms label+type auto-apply; record that
   org types required no change (Bug/Feature already enabled).
4. **Explicitly out of scope:** no `type:poll` anywhere; no new `feature` label; no new
   org `Question` type; no Discussions enablement; no required-field-heavy forms; no
   bot/Actions relabeling workflow.

## Sources consulted

- GitHub Docs: *Configuring issue templates for your repository* (chooser, `config.yml`,
  `blank_issues_enabled`, `contact_links`); *Syntax for issue forms* (top-level `name`,
  `description`, `body` + `title`/`labels`/`assignees`/`projects`/`type`; `type: bug`
  example; "if a label does not already exist it will not be automatically added").
- GitHub Docs / REST: *Managing issue types in an organization* and
  `orgs/{org}/issue-types` endpoints (org scope, max 25, defaults Task/Bug/Feature,
  admin-only mutation).
- Live repo evidence: `gh repo view sase-org/sase`, `gh label list --repo sase-org/sase`,
  `gh api orgs/sase-org/issue-types` (outputs summarized in "Verified repo state" above).
- Prior art consulted for corroboration only: GitHub Learn planning guides and community
  issue-form recipes (types-vs-labels axis, `blank_issues_enabled: false` maintainer
  escape hatch, reporter-permission rationale for template auto-labels).
- Input material: `~/bob/sase_blog_zettel/out_of_tokens.md` (claim + 2026-12-07–09 anchor
  notes) and `~/bob/sase_blog_v1_draft.md` `^reader-act-something` task.
