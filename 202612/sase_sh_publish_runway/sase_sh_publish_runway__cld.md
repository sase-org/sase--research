# Prepping sase.sh so publishing the SASE essay is mechanical

> **Research query:** Retire the July launch post and prepare sase.sh, plus every other
> place the essay will go, so that once `~/bob/sase_blog_contents.md` is filled out,
> publishing is as mechanical as possible. Critique the plan, adjust the requirements
> where that's justified, and end with a recommended solution.
>
> **Researcher:** cld · **Date:** 2026-12-04 · **Context read:**
> `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`

## Bottom line

1. **The plan is a good one, as long as the prep is bounded and handed to agents.** I
   found **twelve publish-day landmines** in the current site. Five of them would fail
   CI, or the deploy itself, on the day you publish. The rest fail silently: the post
   ships broken and nothing stops it. Every one is cheap to fix now and expensive to
   find at launch ([details](#publish-day-landmines)). None of the prep needs your
   prose time, so it can run alongside your writing sittings without breaking the
   album freeze.
2. **Retire the July post now, and the nine May drafts with it** (adjustment ADJ-2).
   The July post was agent-drafted (`sase-5k.1`), and 41 later commits (renames,
   model catalogs) changed it. Removing it today breaks the strict docs build, the PDF handbook build, and the
   deploy-artifact check: all three hardcode its slug. I confirmed by experiment that
   the site builds cleanly with zero posts once those references are fixed.
3. **Mechanical doesn't mean automated** (ADJ-1). sase.sh publishing can be fully
   scripted. Hacker News, Reddit, LinkedIn and X should stay manual (no submission API,
   or norms against automating). For those, "mechanical" means copy you wrote ahead of
   time, an ordered checklist, and verification commands. Publish once on sase.sh,
   then share the link in a set order. Don't post to every channel at once.
4. **Have the vault note be the only prose source. A deterministic importer, with no
   LLM in the path, copies it into the repo.** The importer handles the Obsidian
   syntax, fails if any TODO, wikilink or pseudo-footnote is left, and runs the repo's
   own formatter and strict build. This is how you guarantee the published words are
   your words: nothing in the path is allowed to "helpfully" edit them.
5. **Preview from a temp build, never from the repo tree.** sase-org/sase is public,
   every push to master deploys, and agent finalizers commit whatever is in the
   workspace (`decisions:host-owned-completion`). A draft written into `docs/blog/` by
   an agent would land in public.
6. **Make published essays frozen, dated records** (ADJ-4). Three
   current-terminology contract tests scan all of `docs/`. A personal essay that says
   "xprompts" would fail `just check` on publish day, and once it ships, sweeping
   rename commits would rewrite it the way they rewrote the July post.
7. **Add measurement** (ADJ-3). sase.sh has a Cloudflare Web Analytics hook, but its
   token is `""`, so no beacon is rendered. That's why you can't tell whether July had
   a single reader. Supplying the token is one line.

## What I verified

Everything below was checked against the live repo, the vault, GitHub, or a real
`mkdocs build --strict` run on 2026-12-04.

| Fact | Value | Evidence |
| --- | --- | --- |
| Site stack | MkDocs 1.6.1 + Material 9.7.7 blog + `mkdocs-rss-plugin` 1.19, `strict: true`, deployed to a Cloudflare Worker on every push to `master` | `mkdocs.yml`, `.github/workflows/docs-deploy.yml`, `wrangler.jsonc` |
| Deploy latency | Recent Deploy Docs runs took **1.5–3.3 min** | `gh run list --workflow=docs-deploy.yml` |
| Published posts | **1**: the July post (2,882 words, live, HTTP 200) | `docs/blog/posts/`, `curl -I` |
| Drafts in the public repo | **9** `draft: true` posts (~16.7K words, May, stale names) | frontmatter scan |
| July post provenance | Drafted by agent `sase-5k.1` on 2026-07-08; **41 commits** touched it after publication (renames, model catalogs, terminology) | `git log` |
| Hardcoded July slug | **9 places**: `Justfile:1169-1171`, `mkdocs-pdf.yml:12`, `tools/curate_docs_pdf_nav:15`, `tools/postprocess_docs_pdf:149`, `docs/javascripts/pdf-numbering.js:8`, `docs/index.md:151`, `docs/blog/index.md:15`, `docs/_meta/url_contract.txt:20`, `tests/_macro_terminology_docs.py:71,192`, plus 2 redirects pointing *to* it (`docs/_redirects:5-6`) and the generated `docs/README.md`/`docs/llms.txt` | `grep` |
| Footnotes | `footnotes` extension **not enabled**: `[^1]` would render as literal text | `mkdocs.yml` |
| Excerpts | `post_excerpt` defaults to `optional`: with no `<!-- more -->`, the **entire post** appears on `/blog/` | Material docs; config |
| Byline | No `.authors.yml`, so posts have no author | `docs/blog/` |
| Analytics | `extra.analytics.token: ""` → beacon not rendered | `mkdocs.yml`, `docs/overrides/partials/integrations/analytics/cloudflare.html` |
| Social cards | Per-post `image:` drives `og:image`. The site card is 1200×627; the July post used a 1920×1080 still | `docs/overrides/main.html`, PIL |
| Markdown formatting | prettier `proseWrap: always`, `printWidth: 88` across `**/*.md` | `package.json`, `Justfile:615` |
| Docs contract | Blog frontmatter may use `title, description, date, draft, categories, slug, links, image, authors, readtime, comments` (+ generic keys). Plugins are allowlisted to `search, redirects, blog, rss` | `tools/check_docs` |
| URL checking | `tools/check_docs_urls` checks the URL contract, built pages, README and `src/`, but **not** `sase.sh` URLs written inside `docs/**/*.md` | source |
| GitHub surface | 6 stars, **no topics**, **no custom social preview**, **Discussions disabled**, homepage = sase.sh | `gh api graphql` |
| Vault spine | 591 words, 16 sections, bob-owned numbering (`1.`, `1.1`). `bob prose list` reports **4 `pseudo-footnote` findings** (`[1]`, `[2]`, `[a]`, `[b]`) | `bob prose outline/list` |
| Upstream status | Material for MkDocs security/bug fixes ran through **2026-11-05**. Every build now prints a "MkDocs 2.0 will break plugins" warning | squidfunk blog; build log |

**Build experiments**, run on a temporary copy of `docs/` + `mkdocs.yml` with the July
post deleted:

- With only the July post removed, the strict build fails on one warning (the
  `docs/blog/index.md` link). Once that link is removed, the build **passes with zero
  posts**, and RSS writes an empty feed without errors.
- After adding `footnotes`, `post_excerpt: required`, and a `.authors.yml`, a test post
  rendered footnotes and a byline, showed "Continue reading" on `/blog/`, and appeared
  in RSS.
- With `post_excerpt: required` and no `<!-- more -->` marker, the build **fails**
  (`Couldn't find '<!-- more -->'`). That turns the silent excerpt bug into a hard
  error.

## Publish-day landmines

Each row is something that will go wrong between "spine filled" and "post live" unless
it's fixed beforehand. Rows 1–5 are hard failures; rows 6–12 fail silently.

| # | Landmine | What happens | Fix (prep) |
| --- | --- | --- | --- |
| 1 | `docs-deploy-artifact-check` requires the July post dir and **exactly one** post dir | Deploy fails if July is deleted, or if a second post is added next to it | Derive the expected post set from non-draft frontmatter, and assert that no draft leaks |
| 2 | PDF handbook nav hardcodes the July post as chapter 6 ("The SASE Launch Essay") in 4 files | `mkdocs build --strict` of the PDF config fails on the missing nav target → Deploy Docs fails | Remove the launch-essay chapter logic entirely ([D4](#d4-the-pdf-handbook)) |
| 3 | `docs/blog/index.md` links the July post | Strict build fails (verified) | Rewrite the index to be evergreen, with no post links |
| 4 | Three terminology contract tests scan all of `docs/` (`_macro_terminology_docs.py`, `test_agent_session_terminology.py`, `test_sase_turn_terminology.py`) | An essay that says "xprompts", "agent family", or similar fails `just check` / CI on the publish commit. The spine's own notes plan an xprompt-naming joke | Exempt `docs/blog/posts/**` as dated historical records ([D5](#d5-frozen-essays-vs-current-terminology-guards)) |
| 5 | URL contract freezes the July URL | `check_docs_urls` fails once the page is gone | Keep the contract line and add a 301 in `_redirects` (the checker follows redirects) |
| 6 | No `footnotes` extension | `[^1]` renders literally. The spine already uses footnote-style asides | Enable `footnotes` |
| 7 | `post_excerpt: optional` | A 5,000-word essay is dumped onto `/blog/` | `post_excerpt: required`, with the importer inserting `<!-- more -->` after the preamble |
| 8 | prettier `proseWrap: always` | Pasted vault text (one line per paragraph) fails `fmt-md-check` | Importer runs prettier on its output |
| 9 | `strict: true` + `validation.absolute_links: warn` | Root-relative links (`/start/`) fail the build | Write full `https://sase.sh/...` URLs, which are also portable to cross-posts, and extend `check_docs_urls` to scan `docs/blog/posts/` |
| 10 | No analytics token | Launch is unobservable | Supply the Cloudflare Web Analytics token (a public value, safe to commit) |
| 11 | No author byline | A personal essay shows no author | `docs/blog/.authors.yml` + `authors: [bryan]` |
| 12 | Agents mutate published posts | The July post got 41 post-publication edits; the essay would drift from what HN read | Frozen-essay rule in `writing-docs.md` + the `docs_writing.md` memory, plus a "generated from the author's notes" marker in the imported file |

Smaller items to sweep up in the same pass: the homepage footer "Launch essay" link (and
the deploy check's `grep` for it), the announce bar linking `/getting_started/` (a
redirect), and the two existing redirects that chain through the July URL.

## Critique: is this a good idea?

**Yes, with three conditions.**

**Why it's right.** Getting an essay published is mostly a matter of getting through
the publish week. Everything in the landmine table is boring, deterministic, and fully
specified, which is exactly what agents do well and what drains a writer's momentum on
launch day. The prep also gives you a guarantee you don't have today: the text on
sase.sh matches what you wrote in the vault, with nothing in between that can edit it.
The July post shows what happens without that guarantee: it was agent-drafted, then
agent-edited 41 times.

**Condition 1: bound it.** The previous research warned that productive
procrastination is this project's biggest risk. Infrastructure is the most seductive
kind, because it's fun and you can see progress. So the prep should be **one epic,
four phases, run by agents**. Your involvement is capped at about 30–45 minutes:
approving the plan, supplying a token and an avatar, and making a 15-minute convention
pass in the vault. Nothing in the prep should become a reason to skip a writing
sitting. It should also absorb the matching `sase_pre_blog` riders ("mkdocs build
--strict", "link/screenshot freshness") rather than add new ones.

**Condition 2: convention over conversion.** Don't build a general Obsidian→MkDocs
converter. Write the spine in "publishable Markdown" (standard footnotes, absolute
links, images with alt text), and make the importer strip scaffolding and **fail
closed** on anything it doesn't recognize. A converter that tries to handle every
Obsidian feature is the version of this project that never ends.
`decisions:corpus-before-mechanism` applies in spirit: build for the one post that
exists, in a reusable shape, and no more.

**Condition 3: rehearse on the real note now.** The only way to know the pipeline is
mechanical is to run it on the actual `sase_blog_contents.md` today, as a TODO-allowed
preview. That shows which syntax you use that the importer doesn't handle, while the
note is still a skeleton.

**What I'd do differently from the request as framed:** see the adjustments below.
The biggest change is replacing "post to all mediums" with "publish once, then share
the link in a set order, a few channels at a time".

## Requirement adjustments

These are deliberate changes to what you asked for. Each one is labelled so the lead,
and you, can accept or reject it on its own.

- **ADJ-1: "All mediums" becomes one canonical home, then sharing the link in order.**
  sase.sh is the only full-text home. HN, LinkedIn, X/Bluesky and Reddit get a link
  plus channel-native framing, spread over days 0–3. Full-text mirrors (Medium) are
  optional and come a week later. The June HN research you already have says the same
  thing ("Cross-post later, not simultaneously … point back to the canonical sase.sh
  URL"). On these channels, mechanical means copy you wrote ahead of time plus a
  checklist, not bots.
- **ADJ-2: Delete the nine May drafts too, not just the July post.** They're public in
  the repo, ghost-written, stale (ChangeSpec, xprompt era), pinned by name in
  `Justfile`, and they keep collecting rename edits. Your Later Posts list in
  `sase_blog.md` is the real backlog, and git history keeps the text.
- **ADJ-3: Add measurement.** Set the Cloudflare Web Analytics token before launch.
  Without it, you can't tell whether the launch worked.
- **ADJ-4: Published essays are frozen, dated records.** Exempt `docs/blog/posts/**`
  from current-terminology guards, and add a docs rule: never rewrite a published
  essay for renames; add a dated "Update:" note instead.
- **ADJ-5: Use GitHub Discussions polls instead of `type:poll` issues.** Your notes plan
  `type:poll` issues for the conclusion. Discussions has a native poll format and
  keeps poll traffic out of the issue tracker. It's disabled today, so enabling it is
  one settings toggle.
- **ADJ-6: Drop the essay from the PDF handbook.** The handbook is
  start/concepts/guides. An opinionated "why it isn't ready" essay doesn't belong in
  it, and removing the chapter removes four hardcoded couplings for good.
- **ADJ-7: Add GitHub to the channel list.** HN readers click through to the repo.
  It needs topics, a custom social preview image, and a README Blog link (the link
  already exists).

## Design decisions

### D1: Where the conversion lives

| Option | Verdict |
| --- | --- |
| **A. `tools/blog_import` in the sase repo + `just` recipes** | **Recommended.** It sits next to every constraint it has to satisfy (prettier, strict build, `check_docs`, terminology tests, deploy check), it's tested in sase CI with a fixture note, and you pass the vault path as an argument, so nothing in the repo is specific to the vault. |
| B. `bob prose export` in bob-cli | A good long-term home for the Obsidian-syntax half: bob already parses prose notes and emits `pseudo-footnote` findings. But it splits one pipeline across two repos. Treat `bob prose list` = 0 findings as a pre-gate, and leave the export to sase. |
| C. `obsidian-export` (Rust CLI) | Converts wikilinks and embeds to CommonMark, but knows nothing about MkDocs frontmatter, excerpts, asset paths or your scaffolding lines. You'd still need option A on top. |
| D. Manual copy-paste per publish | Fine for one paste, but it breaks on launch-week typo fixes and invites agents to "help" with the text in transit. |

**Importer contract** (deterministic; no model anywhere in the path):

| Input in the vault | Output in `docs/blog/posts/<slug>.md` |
| --- | --- |
| Obsidian frontmatter (`parent`, `type`, `summary`, `created`) | MkDocs frontmatter: `title`, `description` (← `summary`), `slug`, `date` (set on publish), `authors: [bryan]`, `image`, `links` |
| `## 1.1 Heading` (bob numbering) | `## Heading` (numbers stripped) |
| `→ [[sase_blog_zettel/...]]` lines | dropped (album scaffolding) |
| `[^1]` footnotes | passed through (`footnotes` extension) |
| `[1]: TODO…` pseudo-footnotes, `TODO`, `[VERIFY:`, `NEXT:` | **hard failure** in publish mode; allowed in preview with `--allow-todo` |
| any other `[[wikilink]]` | **hard failure** (private vault links can't ship) |
| `![alt](img/x.png)` / `![[img/x.png\|400]]` | copied to `docs/images/blog/<slug>/x.png`, emitted as `![alt](...){ width="400" }`. **Missing alt text fails**; warn above ~500 KB |
| `> [!note] Title` / `> [!note]- Title` callouts | `!!! note "Title"` / `??? note "Title"` (collapsible, via `pymdownx.details`, which answers the "collapsible deep-dives" open decision) |
| `%%comments%%`, `^block-ids`, `[field:: value]` | stripped |
| `==highlight==`, Mermaid, unknown HTML | fail (or explicitly allowlist later) |
| `https://sase.sh/...` links | kept absolute (portable to mirrors) and validated by an extended `check_docs_urls` |
| — | `<!-- more -->` inserted after the preamble unless one is already present; a `generated from the author's notes; edit the source` marker; prettier applied |

### D2: Source of truth and previews

- The **vault note stays canonical through launch week.** The importer is idempotent,
  so a typo fix is: edit in Obsidian, re-run publish, land the one-line diff. Never
  hand-edit the repo copy (the marker comment says so).
- **Preview never writes into the repo tree.** `just blog-preview NOTE` copies
  `docs/` + `mkdocs.yml` to a temp dir, imports there, and serves on `0.0.0.0:8000`,
  so you can read it on your phone over the tailnet. This matters because the repo is
  public and agent workspaces get committed by host finalizers.
- After launch week, add `published: <url>` to the vault note's frontmatter and stop
  re-importing. From then on, the essay changes only through dated "Update:" notes.

### D3: Slug and the July URL

- **Use a new short slug.** It needs to be chosen only before the first publish, not
  now. I suggest `why-i-built-sase`, which matches the note's `summary:`. I rejected
  reusing `structured-agentic-software-engineering`. It would avoid redirects, but
  it's long, generic, and is the same phrase as the vision term in the research paper
  your intro cites.
- **Redirect the July URL to `/blog/` with a 301, now, permanently.** Re-point the two
  chained redirects (`/blog/posts/why-coding-agents-need-orchestration/` and
  `/series/agentic-software-engineering/`) there too. Since nobody has the old link,
  the cheapest target is one that never changes. That keeps the publish-day diff to
  the post file and its assets.

### D4: The PDF handbook

Remove the launch-essay logic from `tools/curate_docs_pdf_nav`,
`tools/postprocess_docs_pdf`, `mkdocs-pdf.yml`, and `docs/javascripts/pdf-numbering.js`
(ADJ-6). Re-pointing it at the new essay would keep the coupling and put opinion
writing into a handbook.

### D5: Frozen essays vs current-terminology guards

The contract tests exist so that **reference** docs describe the current product. A
dated essay is a historical record by definition: "I named them xprompts because…" is
accurate about the past. Add `docs/blog/posts/` to each guard's exempt set, with a
reason string, as these files already do for generated pages. Back it with two rules:
`docs/contribute/writing-docs.md` ("published posts are dated records: never edit for
renames; append a dated Update note") and the `docs_writing.md` memory note, changed
through `/sase_memory_write`, so agents don't do what they did to the July post.

### D6: Full-text cross-posts, yes or no

Default **no**, apart from one optional Medium import a week later. Medium's import tool
backdates the story and sets the canonical link automatically, so it costs one URL
paste. dev.to and Hashnode have APIs with `canonical_url`, but they'd need a second
Markdown dialect (admonitions, footnotes, excerpt marker). That's more code for little
reach. LinkedIn articles have no canonical control; use a feed post plus the profile
Featured section instead.

## Channels

| Channel | Role | How | Can it be automated? | Recommendation |
| --- | --- | --- | --- | --- |
| **sase.sh/blog** | Canonical home; RSS; OG card | importer → commit → CI → verify | **Fully** | Required |
| **Hacker News** | Main launch venue | Regular link submission: a blog post is **not** eligible for Show HN (showhn.html lists blog posts as off-topic). Use the post's own title (≤ 80 chars), no tracking params, a short author first comment, no vote solicitation, and stay present 2–4 h | No (and shouldn't be) | Day 0. If it flops, the FAQ allows a small number of reposts later. Save a **Show HN** for the tool itself, once a stranger can install it in minutes |
| **LinkedIn** | Professional network (and job-search signal) | Feed post + profile **Featured** link. Run Post Inspector first so the preview isn't stale. The reach cost of links is disputed (≈19% median per van der Blom's 1.3M-post study; "60%" figures look like folklore) | No | Day 0 |
| **X** | Developer reach | Post with the TUI GIF + link. X says link posts haven't been penalized for over a year (Bier/Musk, Jul 2026), but Buffer's 18.8M-post data shows non-Premium link posts near zero engagement | No | Day 0, low expectations |
| **Bluesky** | Developer reach | Link card built from the OG tags; no known link penalty | API exists, not worth it | Day 0, optional |
| **Reddit** | Targeted communities | Text post with native framing in 1–2 subs (e.g. r/ClaudeAI, r/ClaudeCode); read each sidebar's self-promo rule. **Avoid r/programming** (LLM content restricted since Apr 2026) and **r/opensource** (bans AI-focused projects since Oct 2026) | No | Days 1–3 |
| **Lobsters** | — | Invite-only; strict self-promotion norms | No | Skip unless someone else submits it |
| **GitHub** | Where HN readers land | Topics (`gh repo edit --add-topic`), custom social preview (settings UI upload), README Blog link (exists), Discussions + Polls (ADJ-5) | Mostly `gh` | Prep |
| **Email** | High-signal outreach | A short personal list: your notes already name the `agent_swe` authors, and the SASE-vision paper authors are a natural fit | No | Day 1 |
| **Medium** | Optional mirror | Import tool: backdated, canonical set automatically | Semi (paste URL) | Day 7+, optional |
| **dev.to / Hashnode** | — | API + `canonical_url`, but needs a second dialect | Yes, but not worth building | Skip |
| **Audio (sase-listen)** | — | You cancelled the podcast-edition task as "not that important" | — | Skip |

## Recommended solution

### Part A: one prep epic, agent-run, ~4 phases

**Phase 1: retire old posts and remove the slug couplings** (one landing):

- Delete the July post and the 9 May drafts (ADJ-2). Keep the `docs/images/blog/*`
  assets, because README and the homepage still use them.
- `_redirects`: the July URL and both chained redirects → `/blog/` 301. Keep the
  url_contract line.
- Make `docs/blog/index.md` evergreen. Point the homepage footer at "Blog". Fix the
  announce bar link.
- PDF tooling: remove the launch-essay chapter (D4).
- `docs-deploy-artifact-check`: expected post dirs = non-draft posts parsed from
  frontmatter; assert no draft leaks (generic, not slug lists).
- Drop the July allowlist entries from `tests/_macro_terminology_docs.py`; run
  `just fix` to regenerate `docs/README.md` and `docs/llms.txt`.
- *Accept when:* `just docs-check`, `just docs-pdf-check`,
  `just docs-deploy-artifact-check` and `just check` all pass, and the live July URL
  returns 301 → `/blog/`.

**Phase 2: make the blog ready for the essay:**

- `footnotes` extension; `post_excerpt: required`; `docs/blog/.authors.yml`
  (name, avatar, link).
- Analytics token in `extra.analytics.token` (*human supplies it*).
- Extend `check_docs_urls` to scan `docs/blog/posts/*.md` for `sase.sh` URLs.
- Frozen-essay rule (D5): exempt the blog in the three terminology guards, add the rule
  to `writing-docs.md`, and change the `docs_writing.md` memory through
  `/sase_memory_write`.
- Optional: emit `og:image:width/height` for per-post images too; render a 1200×630
  post card (a title mode for `tools/render_social_card`, or a cropped TUI still).
- *Accept when:* a fixture post with footnotes, a byline, an excerpt, a callout and an
  absolute sase.sh link builds strictly; the same post without `<!-- more -->` fails.

**Phase 3: importer and recipes:**

- `tools/blog_import` implementing the [D1 contract](#d1-where-the-conversion-lives),
  with unit tests: one fixture prose note exercising every transform and every gate.
- `just blog-preview NOTE [--allow-todo]` (temp dir + `mkdocs serve -a 0.0.0.0:8000`),
  `just blog-publish NOTE` (writes post + assets, sets `date`, runs prettier,
  `check_docs`, the strict build and the deploy-artifact check), and
  `just blog-verify-live SLUG` (200, canonical, `og:*` tags, image reachable, RSS item
  present, July URL 301).
- *Accept when:* importing twice produces no diff; every gate has a failing test.

**Phase 4: fire drill on the real note:**

- Run `just blog-preview ~/bob/sase_blog_contents.md --allow-todo` against the current
  skeleton and fix any unsupported syntax it hits (the 4 pseudo-footnotes will).
  Commit no prose.
- *Accept when:* the skeleton renders on your phone over the tailnet.

### Part B: your vault conventions (about 15 minutes, now)

1. Convert `[1]`, `[2]`, `[a]`, `[b]` to `[^1]`-style footnotes; `bob prose list` should
   then show 0 findings.
2. Add `title:` and `slug:` frontmatter when you choose them; `summary:` already becomes
   the description.
3. Write links to sase.sh docs as full `https://sase.sh/...` URLs. Give every image alt
   text.
4. Create a `sase_blog_launch` bob project note under `sase_blog`. Add one task per
   channel, in day order, each with an empty copy block that you fill in your own voice
   during the rewrite phase: HN title (≤ 80 chars) and first comment, LinkedIn post,
   X/Bluesky post, the Reddit text, and the email list.

### Part C: publish-day runbook

1. Re-derive the stats behind footnote `[b]` (sase + sase-core commits, tracked
   Python/Rust lines). Confirm `bob prose list` shows 0 findings.
2. `just blog-preview ~/bob/sase_blog_contents.md`. Read the whole post on your phone;
   fix things in the vault; repeat.
3. `just blog-publish ~/bob/sase_blog_contents.md`. Every gate and the strict build pass
   locally.
4. Review the diff (its prose should match the vault exactly), then land the commit
   through your normal flow or an agent's finalizer.
5. Wait for Deploy Docs (~2–3 min), then run `just blog-verify-live <slug>` and the
   LinkedIn Post Inspector.
6. Work through the launch-note tasks: HN, then the first comment, then 2–4 h present;
   LinkedIn and Featured; X/Bluesky with the GIF.
7. Add the HN discussion URL to the note's `links:`, re-run step 3, and land it.
8. Days 1–3: Reddit and emails. Day 7+: the optional Medium import. Later, once
   install-in-minutes is true: Show HN.

**Your time, by part:**

| Part | Your time |
| --- | --- |
| Prep epic | Review + token/avatar, ~30–45 min |
| Vault conventions | ~15 min |
| Publish day | ~45 min of mechanical steps, then 2–4 h of HN presence |

## Open decisions for Bryan

1. **Slug:** `why-i-built-sase` (proposed), or another. Needed only before the first
   publish.
2. **May drafts:** delete with the July post (recommended, ADJ-2), or keep as drafts.
3. **Polls:** Discussions polls (recommended, ADJ-5), or `type:poll` issues.
4. **Medium mirror** a week later: yes or no.
5. **On-site comments** (giscus over Discussions, a template override that fits the
   plugin allowlist): I recommend **no** for v1, since HN and Reddit are where the
   conversation will happen.
6. **Post card:** a rendered title card, or a cropped TUI still.

## Risks and limits of this research

- **Upstream:** Material for MkDocs's maintenance window ended 2026-11-05, and builds
  warn about MkDocs 2.0. Don't migrate (Zensical, ProperDocs) before launch. The
  existing version pins (`<10`) work, and migrating is the kind of side project the
  freeze exists to prevent. Leave the "docs as nice as zensical.org" task post-launch.
- **Platform rules** (HN, Reddit, X, LinkedIn) come from official pages where I could
  find them and from secondary reporting otherwise. The reach figures in particular
  conflict between sources. Read each subreddit's sidebar the day before posting.
- **What I didn't do:** I didn't open bob-cli's source, didn't run the full test suite
  or `just check`, and didn't touch any repo or vault file. The build experiments ran
  on a temporary copy and were deleted.
- **Diagram:** I drafted a figure of the publish pipeline. After two revisions it still
  fit only 66% of the research-PDF page (the floor is 75%), so I left it out and
  described the pipeline in the Part C runbook instead.

## Sources

**Local evidence (2026-12-04):** `mkdocs.yml`, `mkdocs-pdf.yml`, `Justfile`
(`docs-check`, `docs-pdf-check`, `docs-deploy-artifact-check`, `fmt-md`),
`.github/workflows/docs-deploy.yml`, `wrangler.jsonc`, `docs/_redirects`,
`docs/_meta/url_contract.txt`, `docs/overrides/main.html`,
`docs/overrides/partials/integrations/analytics/cloudflare.html`, `docs/blog/**`,
`docs/index.md`, `docs/contribute/writing-docs.md`, `tools/check_docs`,
`tools/check_docs_urls`, `tools/curate_docs_pdf_nav`, `tools/postprocess_docs_pdf`,
`tools/render_social_card`, `tests/_macro_terminology_docs.py`,
`tests/test_agent_session_terminology.py`, `tests/test_sase_turn_terminology.py`,
`package.json`. `git log` of the July post. `gh run list` / `gh api graphql` for
sase-org/sase. Vault: `sase_blog.md`, `sase_blog_contents.md`, `sase_pre_blog.md`,
`sase_post_blog.md`, `sase_blog_zettel.md` + cards, `done/sase_blog_done.md`,
`lib/chat/sase_hacker_news_popularity_strategy_consolidated.md`. `bob prose
outline/list`. Strict-build experiments on a temp copy (zero posts; footnotes +
authors + required excerpt; missing excerpt).

**SASE memory (audited reads):** `docs_writing.md`, `obsidian.md`, `roster:decisions`
(`decisions:host-owned-completion`, `decisions:corpus-before-mechanism`). Prior
research: `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`.

**Web:**

- [Hacker News — Show HN guidelines](https://news.ycombinator.com/showhn.html) ·
  [HN FAQ](https://news.ycombinator.com/newsfaq.html) ·
  [HN Guidelines](https://news.ycombinator.com/newsguidelines.html)
- [Material for MkDocs — blog plugin](https://squidfunk.github.io/mkdocs-material/plugins/blog/)
  · [Setting up a blog](https://squidfunk.github.io/mkdocs-material/setup/setting-up-a-blog)
  · [MkDocs 2.0 analysis](https://squidfunk.github.io/mkdocs-material/blog/2026/02/18/mkdocs-2.0)
  · [Zensical parity issue (Codeberg)](https://codeberg.org/Freeyourgadget/website/issues/205)
- [Forem/DEV API v1](https://developers.forem.com/api/v1) ·
  [Medium — Import a post](https://help.medium.com/hc/en-us/articles/214550207-Import-post)
- [obsidian-export](https://www.github.com/jforberg/obsidian-export)
- [Forbes — LinkedIn link penalty](https://www.forbes.com/sites/jodiecook/2026/07/30/the-linkedin-link-penalty-cutting-your-reach-by-60/)
  · [meikuio — LinkedIn 2026 myths vs changes](https://meikuio.com/linkedin-algorithm-2026/)
  · [wechangeminds — LinkedIn link tax](https://www.wechangeminds.com/the-linkedin-link-tax/)
- [ppc.land — X drops link penalty](https://ppc.land/x-drops-year-old-link-penalty-musk-tells-zuckerberg-on-platform/)
  · [Buffer — links on X](https://buffer.com/resources/links-on-x/) ·
  [Nieman Lab — links on X](https://www.niemanlab.org/2026/04/do-links-hurt-news-publishers-on-twitter-our-analysis-suggests-yes/)
- [Tom's Hardware — r/programming LLM ban](https://www.tomshardware.com/tech-industry/artificial-intelligence/the-largest-programming-community-on-reddit-just-banned-all-content-related-to-ai-llms-r-programming-is-prioritizing-only-high-quality-discussions-about-ai)
  · [aiweekly — r/programming replaces ban with quality rules](https://aiweekly.co/alerts/rprogramming-replaces-ai-ban-with-quality-rules)
  · [Help Net Security — r/opensource AI-project ban](https://helpnetsecurity.com/2026/10/26/reddit-r-opensource-ai-ban)
  · [redship — subreddit roundup (r/ClaudeAI self-promo)](https://redship.io/best-subreddits/ai)
- [mentionme — Lobsters overview](https://mentionme.appspot.com/blog/lobsters-hacker-news-alternative/)
  · [antonz — banned for self-promo](https://antonz.org/self-promo/)
