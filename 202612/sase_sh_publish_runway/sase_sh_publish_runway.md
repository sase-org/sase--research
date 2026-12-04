# Prepping sase.sh so publishing the SASE essay is mechanical

> **Research query:** I have no intention of keeping the July blog post (nobody was told
> about it, and it likely had no human readers). How should I prep sase.sh so that, once
> `~/bob/sase_blog_contents.md` is filled out, posting the upcoming blog post to all
> mediums is as mechanical as possible? Critique the plan — is it a good idea, would you
> take a different approach, which requirement adjustments are justified — and end with
> a recommended solution.

![Infographic summarizing the plan to prep sase.sh so that publishing the SASE essay is mechanical](sase_sh_publish_runway_infographic.png)

## Bottom line

1. **The plan is good, and all five researchers independently endorse it — with the
   same two conditions.** (a) The prep is one bounded, agent-run epic that costs you
   zero writing sittings; the moment *you* start tweaking site infrastructure, it
   becomes the productive procrastination the album-to-v1 research diagnosed. (b)
   "All mediums" is [redefined](#critique-of-the-plan): sase.sh is the only full-text
   home publishing can fully automate; everything else is a human with a pre-written
   pack, in a set order, over 2–3 days. HN, Reddit, and Lobsters ban automated posting
   outright; Medium issues no new API tokens; Hashnode's write API is Pro-gated;
   LinkedIn has no personal articles API. "Mechanical" means **no improvising copy,
   URLs, images, or steps on launch day** — not zero clicks.
2. **Retire the July post now, at a 301, and give the v1 essay a new slug.** The
   lead re-ran cld's build experiment and confirmed: with the hard-coded references
   fixed, `mkdocs build --strict` **passes with zero live posts** and the RSS plugin
   writes a valid empty feed, so nothing forces the July ghost-draft to stay up as a
   CI fixture (gem's contrary claim is wrong; see
   [Resolved disagreements](#resolved-disagreements)). The new essay takes a fresh
   slug because the RSS `guid` is the permalink: reusing the July URL would make
   feed readers treat the launch as an edit of a July item.
3. **The publish path is a deterministic, fail-closed converter — no LLM anywhere in
   it.** [One `tools/` script plus `just` recipes](#part-a-agent-run-prep-epic) turns
   the vault note into `docs/blog/posts/<slug>.md` plus a launch pack, and
   **hard-fails** on any leftover `TODO`, `[VERIFY:`, wikilink, zettel arrow, or
   unconverted footnote marker. That is the structural guarantee the July post never
   had: it was agent-drafted and then edited 41 more times by agents; the new pipeline
   makes it impossible for anything to "helpfully" touch your words in transit.
4. **The site has roughly a dozen [publish-day landmines](#verified-state); fix them
   now, while you write.** Five are hard failures (deploy-artifact check pins the July
   slug and a post count of exactly 1; the PDF handbook build imports the July post in
   four tools; the blog index links it; three terminology guards scan `docs/` and would
   reject the essay's planned "xprompts" joke; the URL contract freezes the old
   URL). The rest fail silently: no `footnotes` extension, full-post dump on
   `/blog/` without an excerpt marker, no author byline, an OG-image template bug
   that drops dimensions and alt text for per-post images, an empty Cloudflare
   analytics token (the reason you can't tell whether July had a single reader), and
   a bare GitHub repo (no topics, no social preview, Discussions off).
5. **Build nothing beyond that.** No `sase blog` command, no sase-core involvement,
   no MkDocs plugins or hooks, no generic Obsidian exporter, no auto-posters, no CMS
   or site-generator migration, no newsletter, no podcast (cancelled 2026-12-02).
   `decisions:corpus-before-mechanism` applies in spirit: one post exists; build the
   smallest reusable shape for it.

## Critique of the plan

**Is this a good idea? Yes.** The prep is boring, deterministic, fully specified work —
exactly what agents do well and what drains a writer at launch. It also buys a
guarantee you do not have today: the words on sase.sh are provably the words in your
vault.

**Would we take a different approach?** Only in sequencing and scope, and every
researcher landed on the same two changes:

- **Sequence the prep now, in parallel with dictation** — not "once the note is
  filled". Waiting recreates the six-month pattern where the last mile becomes
  another research swarm. None of the prep touches your prose or your writing time.
- **Shrink "all mediums" to tiers.** Tier 0 (sase.sh + RSS + OG card) is fully
  scripted. Tier 1 (optional full-text mirrors: DEV paste or 20-line API call,
  Hashnode paste, Medium web-import a week later) is a pasted file plus one or two
  form fields. Tier 2 (HN, LinkedIn, X/Bluesky, Reddit, email) is a human with
  pre-written copy and a checklist, staggered over days 0–3 so HN feedback lands on
  sase.sh before mirrors copy it. A same-day automated blast to every platform is
  both against the rules of the highest-value channels and worse for outcomes.

One reframe from cdx worth keeping: this is an **editorial release, not a product
v1.0**. The essay's own thesis is "SASE isn't ready; steal the ideas" — so
`sase_pre_blog`'s ~20 product tasks are not publish gates. Keep the album-to-v1
rider set (working install path, strict build, stats/link/screenshot freshness, an
honest "unaudited prototype" sentence, the poll links) and move the rest post-launch.

## Verified state

All five reports agree on the factual picture; the lead re-verified the load-bearing
items in this checkout on 2026-12-04.

| Fact | Value |
| --- | --- |
| Stack | MkDocs 1.6 + Material 9.7.7 (`blog`, `rss`, `redirects`, `search` — the full plugin allowlist), `strict: true`, deployed to a Cloudflare Worker on every push to `master` (~1.5–3.3 min) |
| Live posts | **1** — the July post (agent-drafted by `sase-5k.1`, 2026-07-08, ~2,880 words, **41 post-publication commits** touched it) |
| Drafts in the public repo | **9** May posts, all `draft: true`, ~16.6K words, stale terminology (ChangeSpec/xprompt era) |
| July slug hard-coded | ~11 surfaces (lead-verified by grep): `Justfile:1169,1171` (deploy-artifact check: exact slug + post count `= 1`), `mkdocs-pdf.yml:12`, `tools/curate_docs_pdf_nav` (`LAUNCH_ESSAY` + nav append), `tools/postprocess_docs_pdf:149-151`, `tools/validate_docs_pdf:23` (sentinel heading "SASE Wraps Agent CLIs, Not Models"), `docs/javascripts/pdf-numbering.js:8`, `docs/templates/pdf/front.html.j2:28`, `README.md:152`, `tests/_macro_terminology_docs.py:71,192`, `docs/index.md:151`, `docs/blog/index.md:15`, `docs/_meta/url_contract.txt:20`, plus generated `docs/README.md`/`docs/llms.txt` and two redirects chaining *to* it |
| Footnotes | `footnotes` extension **not enabled**; the spine's `[1]`/`[a]`/`[b]` markers do **not** render as footnotes even after enabling it (lead-tested; they must become `[^1]`) |
| Excerpt | `post_excerpt` defaults to `optional` → a 5,000-word essay would be dumped whole onto `/blog/`; `required` + missing `<!-- more -->` is a hard build error (good) |
| Byline / analytics | No `.authors.yml` (no author card); `extra.analytics.token: ""` → no beacon, zero readership data |
| OG images | Per-post `image:` frontmatter ships with **no** `og:image` dimensions or alt text — `docs/overrides/main.html` gates those tags behind the default-image check (gem; cdx concurs) |
| RSS identity | `guid isPermaLink="true"` = the post URL; the updated-feed timestamp moves on unrelated rebuilds (`use_git: false`, only `as_creation` mapped) — new slug ⇒ new feed item |
| Spine | ~620 words, 20 `TODO`s, Bob-only frontmatter keys (illegal on blog pages per `tools/check_docs`), 61 `→ [[zettel]]` arrows, 4 pseudo-footnotes |
| GitHub | `sase-org/sase`: 6 stars, **0 topics**, no custom social preview, Discussions disabled |
| Upstream | Material for MkDocs maintenance window has ended; builds print the MkDocs-2.0 warning. Do **not** migrate (Zensical/ProperDocs) before launch — that is the side project the freeze exists to prevent |
| Prior doctrine | The 202605/202606 publishing research already settled canonical-first distribution: owned canonical URL, then mirrors with canonical links, then human-gated discussion channels |

## Resolved disagreements

The swarm split on five points. The lead settled each with experiments or primary
sources rather than majority vote.

1. **Delete July now vs keep it as a CI fixture until publish day.** cld verified a
   zero-post strict build passes; gem claimed the blog plugin fails/warns with zero
   non-draft posts and recommended keeping the July file (unlisted and noindexed) as
   a fixture. **Lead experiment:** copied `docs/` + `mkdocs.yml` to a temp dir,
   deleted the July post, fixed its two inbound doc links, and ran
   `mkdocs build --strict` with the repo's own venv (Material 9.7.7): **exit 0**,
   and `feed_rss_created.xml` is valid XML with zero items. gem's blocker is wrong;
   **delete now**. gem's underlying concern — that footnotes/byline/excerpt config
   sits untested until publish day — is real but answered more cheaply by the
   converter's CI fixture post and the fire-drill preview
   ([below](#part-a-agent-run-prep-epic)), not by keeping a ghost-draft live that the
   author explicitly wants gone.
2. **Do `[1]`-style markers work once `footnotes` is enabled?** mus said yes ("the
   markers then build as-is"); grk said no. **Lead experiment:** python-markdown with
   `footnotes` enabled renders `SASE[1]` + `[1]:` as literal text, and `SASE[^1]` +
   `[^1]:` as a real footnote. **grk is right**: the four pseudo-footnotes must be
   converted to `[^1]` form — in the vault by you (a 2-minute convention fix;
   `bob prose list` already flags them) and enforced fail-closed by the converter.
3. **Hashnode automation.** gem described a working free GraphQL publish API; grk
   said it is Pro-gated. **Lead web check:** Hashnode's own changelog retired free
   API access on 2026-05-13; write operations now require Hashnode Pro ($5/seat/mo).
   **grk is right**; Hashnode is paste-only (or skip), never worth $5/post.
4. **Where should the July 301 point?** cld says `/blog/` (a target that never
   changes, landable today, decoupled from the slug decision); grk/mus/gem say the
   new slug. **Lead call: point all three legacy paths at `/blog/` now** — it lets
   the July deletion land this week with no slug decision, keeps `check_docs_urls`
   green (it follows redirects), and nobody has the old links anyway. Optionally
   repoint at the new slug in the publish commit; both avoid chains.
5. **The nine May drafts.** cld and gem say delete; mus and grk say keep as
   `draft: true` homes for Later Posts. **Lead call: delete them with the July post**
   ([adjustment A3](#requirement-adjustments) below). They are public in the repo,
   ghost-written, stale, pinned by name in the `Justfile`, and keep collecting rename
   edits; the Later Posts list in `sase_blog.md` is the real backlog and git history
   keeps the text. This is reversible and does not block anything if you disagree.

## Requirement adjustments

Deliberate, explicit changes to the request as stated; accept or reject each on its
own.

- **A1 — "All mediums" → one canonical home + ordered human checklist** (all five).
  Mechanical = zero improvisation, not zero clicks. No auto-posters.
- **A2 — July post: delete now** (not keep, not stub, not "accompany"), 301 its URL
  and the two chained redirects to `/blog/`, keep the `url_contract.txt` line. New
  essay gets a fresh slug (proposed: `why-i-built-sase`).
- **A3 — Delete the nine May drafts too** (cld, gem; lead concurs; Bryan's call).
- **A4 — Remove the essay slot from the PDF handbook permanently** (all five). The
  handbook is a reference manual; killing the "launch essay chapter" logic removes
  six of the hard-coded couplings for good.
- **A5 — Published essays become frozen, dated records** (cld). Exempt
  `docs/blog/posts/**` from the three current-terminology guards, and add the rule
  to `writing-docs.md` + the `docs_writing.md` memory (via `/sase_memory_write`):
  never rewrite a published essay for renames; append a dated "Update:" note. This
  is what prevents a repeat of the July post's 41 silent edits — and without the
  exemption, the essay's planned xprompt-naming joke fails `just check` on publish
  day.
- **A6 — Add measurement and GitHub polish** (cld, grk, gem): Cloudflare Web
  Analytics token (one line, human-supplied), GitHub topics, custom social preview
  image, README blog link. HN readers click through to the repo.
- **A7 — Prep is agent-run, now.** Your involvement: approve the plan, supply the
  token/avatar, ~15 minutes of vault convention fixes (convert the four
  pseudo-footnotes to `[^1]`, absolute `https://sase.sh/...` links, alt text on
  images, pick `title:`/`slug:` when ready).
- **A8 — No new product surface.** No `sase` CLI command, no sase-core work
  (`decisions:rust-core-required` litmus: this is site build glue), no MkDocs
  plugins/hooks (the allowlist and portability contract freeze them), no generator
  migration before launch. A `tools/` script + `just` recipes is the allowed shape;
  `decisions:plugin-commands` is the fallback only if a second post ever proves a
  command surface is load-bearing.

## Recommended solution

### Part A agent-run prep epic

**Scope:** one agent-run prep epic (~4 phases, lands this week, parallel with writing).

**Phase 1 — retire old posts and remove slug couplings (one landing).** Delete the
July post and the nine May drafts; 301 the three legacy paths to `/blog/`; make
`docs/blog/index.md` evergreen (no post links — the archive lists posts itself);
point the homepage footer at "Blog"; fix the announce-bar `/getting_started/` link
to `/start/`; strip the launch-essay logic from all four PDF tools **including** the
`validate_docs_pdf` sentinel and the `front.html.j2` TOC line; rewrite
`docs-deploy-artifact-check` to derive expected posts from non-draft frontmatter
(and assert no draft leaks) instead of a magic slug and count; drop the July
allowlist entries from the terminology tests; regenerate `docs/README.md` and
`docs/llms.txt`. **Asset hazard (gem):** do not delete `docs/images/blog/`
wholesale — four files there are referenced by README/homepage/PyPI, and three GIFs
are demo targets; only the three July `.prompt.md` briefs are pure residue.
*Accept when* `just docs-check`, `just docs-pdf-check`,
`just docs-deploy-artifact-check`, and `just check` pass and the live July URL
returns a 301.

**Phase 2 — make the blog ready for the essay.** Enable `footnotes`;
`post_excerpt: required`; `docs/blog/.authors.yml` (name, avatar, link); analytics
token; fix `main.html` so per-post images emit `og:image:width/height/alt` +
`twitter:image:alt` (and optionally `article:author` + BlogPosting JSON-LD); extend
`check_docs_urls` to scan `docs/blog/posts/` for sase.sh URLs; land the
frozen-essay exemption (A5); GitHub topics + social preview. Keep `mkdocs.yml` free
of `!!python/name:` tags — three repo tools parse it with `yaml.safe_load` and
would crash (gem); use static PNG/SVG images in the post, never fenced Mermaid.
*Accept when* a CI fixture post with footnotes, byline, excerpt, callout, and an
absolute sase.sh link builds strictly, and the same post without `<!-- more -->`
fails.

**Phase 3 — the converter and recipes.** `tools/blog_import` (name flexible),
deterministic, stdlib-ish, with unit tests on a fixture note exercising every
transform and every gate:

| Input in the vault | Behavior |
| --- | --- |
| Bob frontmatter (`parent`, `type`, `summary`, `created`, …) | Replaced with legal blog keys: `title`, `description` (← `summary`), `slug`, `date` (set on publish), `authors`, `image`/`image_alt`, `links` |
| Bob heading numbers (`## 1.1 …`) | Stripped |
| `→ [[sase_blog_zettel/...]]` arrows | Stripped (album scaffolding) |
| `[^1]` footnotes | Passed through |
| `TODO`, `[VERIFY:`, `NEXT:`, pseudo-footnotes (`[1]:`), any other `[[wikilink]]`/`![[embed]]` | **Hard fail** in publish mode; `--allow-todo` for preview |
| Images | Copied to `docs/images/blog/<slug>/`, missing alt text fails |
| Obsidian callouts | → Material admonitions (`???` collapsible answers the deep-dives question) on sase.sh; the pack's portable variant uses `<details>` |
| Output | `<!-- more -->` after the preamble, "generated from the author's notes — edit the source" marker, prettier applied (the repo's `proseWrap: always` would otherwise fail `fmt-md-check` on pasted vault text) |

Recipes: `just blog-preview NOTE [--allow-todo]` — **always in a temp dir**, served
on the tailnet so you can read it on your phone. Never write a draft into the repo
tree: the repo is public, every push to `master` deploys, and host finalizers
commit whatever is in an agent workspace (`decisions:host-owned-completion`).
[The preview-storage diagram](#figure-temporary-preview-storage) sets the proposed
temp-dir preview beside the forbidden in-repo draft, which host finalizers would
commit and a push to `master` would deploy.

<div id="figure-temporary-preview-storage">

```mermaid
---
title: "Why must a preview stay outside the repository?"
accTitle: "Proposed preview storage versus repository exposure"
accDescr: "A temporary preview is served on the tailnet for phone reading. A draft in the repository can be committed by host finalizers; any push to master deploys it."
config:
  flowchart:
    rankSpacing: 24
    nodeSpacing: 22
    wrappingWidth: 180
---
flowchart TB
  subgraph PREVIEW["Proposed preview: temporary storage"]
    direction TB
    TEMP["`**Preview output**<br/>Temporary directory`"]
    PHONE["`**Tailnet preview**<br/>Read on your phone`"]
    TEMP -.->|"serve on tailnet"| PHONE
  end
  subgraph RISK["Forbidden preview: repository storage"]
    direction TB
    DRAFT["`**Draft output**<br/>Agent workspace repository`"]
    COMMIT["`**Host finalizers**<br/>Commit workspace contents`"]
    LIVE["`**Live site**<br/>Draft deploys`"]
    DRAFT -->|"finalizers include it"| COMMIT
    COMMIT -->|"if pushed to master"| LIVE
  end
  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef risk fill:#FDECEC,stroke:#C0392B,stroke-width:1.5px,color:#5F1414
  classDef proposed stroke-dasharray:5 3
  class TEMP,PHONE focus
  class TEMP,PHONE proposed
  class DRAFT,COMMIT,LIVE risk
  style PREVIEW fill:none,stroke:#3B78C2
  style RISK fill:none,stroke:#C0392B
```

_Temporary previews avoid the repository path where host finalizers commit drafts and a push to master deploys them._

</div>

`just blog-publish NOTE` — writes the post + assets, sets the date, runs prettier,
`check_docs`, the strict build, and the deploy-artifact check.
`just blog-verify-live SLUG` — 200, canonical tag, `og:*`, image reachable, RSS
item present, old URL 301s. The pack lands in a gitignored `dist/` folder: one
portable absolute-URL Markdown variant (per cld, no per-platform dialect builds),
plus `launch-kit.md` with empty copy slots. *Accept when* importing twice produces
no diff and every gate has a failing test.

**Phase 4 — fire drill on the real note, now.** Run the preview against the current
620-word skeleton with `--allow-todo`; fix whatever syntax it refuses while the
note is still small. This is the only way to know the pipeline is mechanical before
it matters, and it doubles as the CI-coverage answer to gem's fixture concern.

![Once the manuscript is filled, which publish steps can a script own?](figure_pipeline.png)

**Caption.** A fail-closed converter owns everything from the filled manuscript to
the live canonical URL and RSS item; channels that need a person (HN, X, LinkedIn,
Hashnode) get pre-written pack copy, with DEV as the one optional scripted mirror.
Carried over from the grk report (same directory). Rendered size: 626.5 × 818 px;
fit 100%. Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`.

### Part B launch copy

**Scope:** your copy, written during the rewrite pass (~15 min + copy slots).

Vault conventions ([A7](#requirement-adjustments)), plus a `sase_blog_launch` project
note with one task per channel in day order, each holding a copy slot you fill in your
own voice: HN title (≤ 80 chars) + first comment, LinkedIn post, X/Bluesky thread,
Reddit text, short email list (the `agent_swe` and SASE-vision paper authors your notes
already name).

### Part C publish-day runbook

**Scope:** ~45 min mechanical + 2–4 h HN presence.

1. Re-derive the footnote `[b]` stats (the converter can print current commit/line
   counts); `bob prose list` shows 0 findings; terminology/fact checks vs HEAD per
   the album-to-v1 machine-check lane.
2. `just blog-preview` → read the whole post on your phone; fix in the vault; repeat.
3. `just blog-publish` → review the diff (prose must match the vault exactly) → land.
4. Wait for Deploy Docs (~2–3 min); `just blog-verify-live <slug>`; LinkedIn Post
   Inspector for the OG card.
5. **Day 0:** HN regular link (a blog essay is off-topic for Show HN — save Show HN
   for the tool once a stranger can install it in minutes), your first comment,
   2–4 h present. LinkedIn + Featured; X/Bluesky with the TUI GIF, low expectations.
6. **Days 1–3:** fix any confusion HN surfaced on sase.sh first; then Reddit (1–2
   subs, read each sidebar — r/programming restricts LLM content, r/opensource bans
   AI-focused projects) and the emails. Add the HN URL to the post's `links:` and
   re-publish (one-line diff).
7. **Day 7+ (optional):** Medium web-import (sets canonical + backdates
   automatically); DEV paste/API with `canonical_url`; Hashnode paste. Skip
   Substack, Lobsters (invite norms), and any paid API.
8. After launch week: mark the vault note `published:`, stop re-importing; the essay
   changes only through dated "Update:" notes (A5).

## Open decisions for Bryan

1. **Slug** — `why-i-built-sase` proposed; needed only before first publish (the
   `/blog/` redirect decouples it from the prep).
2. **May drafts** — delete (recommended, A3) or keep as `draft: true`.
3. **Polls** — GitHub Discussions polls (recommended; native format, keeps the issue
   tracker clean, one settings toggle) vs the planned `type:poll` issues. Create
   whichever before publish so the conclusion's links validate.
4. **Medium mirror on day 7** — yes/no.
5. **On-site comments** — recommended **no** for v1; HN and Reddit are where the
   conversation will happen.
6. **Post social card** — rendered 1200×627 title card vs cropped TUI still (the
   July post's 1920×1080 screenshot was unreadable in link-preview crops).

## Sources

**Report scope.** Lead consolidation of five independent swarm reports (cdx, cld, grk,
mus, gem — all in this directory) plus the lead's own verification experiments,
2026-12-04. The lead framed the request as: retire the July launch post (no intention
of keeping it; no audience to protect); prep sase.sh so that once
`~/bob/sase_blog_contents.md` is filled out, posting the essay to all mediums is as
mechanical as possible; critique the plan, adjust requirements where justified, and
end with a recommended solution.

**Swarm reports (this directory):** `sase_sh_publish_runway__cdx.md` (channel
matrix, release manifest + acceptance criteria, RSS date-identity finding, Medium
token freeze, editorial-release framing); `__cld.md` (12-landmine table, zero-post
build experiment, frozen-essay rule, temp-dir preview rationale, importer contract,
channel research incl. Reddit bans, milestones); `__grk.md` (RSS guid/new-slug
argument, converter hard-fail contract, pseudo-footnote analysis, prep-this-week
table, what-not-to-build list, figures); `__mus.md` (tier 0/1/2 definition,
stager-not-exporter scoping, canonical-first lineage from 202605/202606, bounded
single-sitting cap); `__gem.md` (11-coupling audit incl. `validate_docs_pdf` +
PDF front template, OG-dimensions bug, asset-retention hazard, `yaml.safe_load`
Mermaid footgun, two-lane framing, staggered launch).

**Lead verification (2026-12-04):** grep audit of July-slug couplings (gem's list
confirmed most complete); `mkdocs build --strict` experiment on a temp copy with
zero live posts (exit 0; valid empty RSS) with the repo venv (Material 9.7.7);
python-markdown `footnotes` experiment (`[1]` literal vs `[^1]` rendered);
`Justfile` `docs-deploy-artifact-check` read; `roster:decisions` (audited) —
governing records `corpus-before-mechanism`, `rust-core-required`,
`plugin-commands`, `host-owned-completion`.

**Web (lead):** [Hashnode changelog — GraphQL API paid access, 2026-05-13](https://hashnode.com/changelog/2026-05-13-graphql-api-paid-access),
[Hashnode Pro launch, 2026-06-11](https://hashnode.com/changelog/2026-06-11-introducing-hashnode-pro.md),
[Hashnode Pro](https://hashnode.com/pro.md). Platform rules (HN guidelines/Show HN,
Forem API, Medium import, Reddit subreddit policies, LinkedIn/X link-reach
studies) are cited inside the individual reports.

**Shared input:** `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`
(the writing plan this report assumes: freeze the album, triage, dictate sections,
slim the launch gate — unchanged here except "accompany July", which Bryan has
overridden and all five reports plus the lead now reject).
