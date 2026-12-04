# Prepping `sase.sh` and Multi-Medium Publishing for the Upcoming SASE Essay

> **Research query:** Retiring the unread July 2026 blog post, prepping `sase.sh` so that
> publishing from a completed `~/bob/sase_blog_contents.md` to all mediums is as
> mechanical as possible, and critiquing the plan as a whole.

## Bottom line

1. **Retiring the July post is the right call.** Overriding
   `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`'s
   "accompany" recommendation is completely justified. The July post
   (`docs/blog/posts/structured-agentic-software-engineering.md`) is an unread AI
   ghost-draft (`^fable-draft`, 2026-07-08) carrying a stale `xprompts` rename banner, an
   outdated provider list (omits Grok Build), bare `uv tool install sase` instead of the
   `>=0.18` floor (bead `sase-1m4`), and three unrendered `<!-- DIAGRAM: ... -->`
   placeholders. Keeping it next to a personal essay about AI slop hurts credibility.
   **Delete the 9 stale May `draft: true` posts too** (~16.6K words of `ChangeSpecs`/`AXE`
   drafts); git history is the archive.
2. **Prepping `sase.sh` now is a good idea *only* if SASE agents own it while you write.**
   `~/bob/sase_blog_contents.md` currently holds 620 words and 20 `TODO` stubs. The prior
   research just proved that 47 `sase_blog` Pomodoros produced zero drafts while tooling
   and planning flew. Delegating one bounded agent prep PR in parallel costs you zero
   writing Pomodoros; turning site prep into a human prerequisite repeats the stall.
3. **Do *not* build multi-medium API publishing automation.** Under
   `decisions:corpus-before-mechanism`, building cross-posting machinery for a corpus of
   one post is speculative tooling—and 2026 platform reality kills full automation anyway.
   Medium deprecated its API and stopped issuing tokens; Substack has no publishing API,
   no Markdown input, and no per-post canonical URL; LinkedIn has no personal Articles
   API; and Hacker News, Lobsters, and Reddit ban automated posting and require 2–4 hours
   of live human replies.
4. **"Mechanical" for N = 1 post means a deterministic local staging + export bundle.**
   One small Python tool (`tools/stage_blog_post`, ~180 lines) converts
   `~/bob/sase_blog_contents.md` into a validated `docs/blog/posts/<slug>.md`, generates
   a 1200×627 social card via `tools/render_social_card`, verifies `mkdocs build --strict`,
   and emits a gitignored `dist/blog-launch/<slug>/` folder containing channel-ready
   `devto.md`, `hashnode.md`, clean `clipboard.html`, and a pre-filled human launch kit.
5. **Do not blindly delete the July post before decoupling 11 hardcoded repo references.**
   Deleting `docs/blog/posts/structured-agentic-software-engineering.md` today breaks
   `docs-pdf-check`, `docs-deploy-artifact-check`, `check_docs_urls`, and the macro
   terminology contract test—and `mkdocs-material`'s `blog` plugin under `--strict` fails
   when zero non-draft posts exist. **Recommended split:** decouple all 11 references and
   fix all site/OG/footnote/author gaps in **one agent prep PR now** (removing the July
   post from the homepage, PDF handbook, and search indexing immediately, while keeping
   the file only until publish day so `blog` + `rss` stay continuously CI-tested), then
   delete it atomically when the new essay lands.

---

## Critique of the plan

### Where your instincts are right

- **Killing the July post completely.** Readers arriving from Hacker News or Reddit to an
  essay about authentic engineering and AI slop will click the **Blog** tab. Finding an
  un-read AI draft with dead `<!-- DIAGRAM -->` placeholders and a `Note: SASE xprompts
  have been renamed` banner directly undercuts your voice. Meanwhile, `docs/start/` now
  owns the practical quickstart much better than the July post did, and `git show
  v0.19.0:README.md` confirms the latest PyPI release README links only to
  `https://sase.sh/blog/` and `/downloads/sase-handbook.pdf`, never directly to the July
  post URL.
- **De-risking publish day in advance.** Writing a 4,000–6,000-word essay is exhausting;
  the moment you finish `sase_blog_contents.md` is the worst moment to discover that
  `mkdocs.yml` lacks `footnotes`, `docs/overrides/main.html` drops `og:image` dimensions
  on custom images, `validate_docs_pdf` asserts a heading from the July post, and
  `tests/_macro_terminology_docs.py` crashes when the July file is removed.

### Three real traps in the plan as stated

#### Trap 1: Procrastination disguise if *you* touch it

`sase_blog_from_album_to_v1.md` (verified 2026-12-04) established that across 47
`sase_blog` Pomodoros (Oct 1–Dec 4), zero drafting tasks completed while capture and
infrastructure work accelerated (31 zettels in 48 hours). Today `~/bob/sase_blog_contents.md`
still has only two introductory paragraphs, 20 `TODO` markers, and 61 zettel links.

Prepping `sase.sh` is **useful engineering** if an agent executes one scoped PR while your
own Pomodoros stay locked on Phase 1 triage and Phase 3 dictation. It becomes **productive
procrastination** the moment you spend writing sessions tweaking CSS, building cross-post
OAuth integrations, or reviving `^docs-like-zen` (Zensical migration is already scheduled
for 2027-01-02 and is explicitly post-launch).

#### Trap 2: "Mechanical posting to all mediums" collides with platform reality and `decisions:corpus-before-mechanism`

`decisions:corpus-before-mechanism` exists because SASE repeatedly built speculative
machinery ahead of a corpus and paid heavy cleanup costs deleting it. You currently have
**zero** human-authored essays published. Building API clients, secrets management, or
GitHub Actions sync workflows for multiple external platforms before post #1 ships is a
textbook violation of that decision.

More importantly, **most target mediums in 2026 cannot—or must not—be posted to
mechanically via API**, as verified against current platform rules and APIs:

| Medium | Role (per prior launch research) | Public API in 2026? | Canonical URL support? | Recommended publish path for N = 1 |
| --- | --- | --- | --- | --- |
| **`sase.sh` (MkDocs + Cloudflare Worker)** | Canonical home & SEO owner | Yes (`git push master` → `docs-deploy.yml`) | Self-canonical | **Fully automated** via existing Cloudflare deploy workflow |
| **Hacker News** | Highest-signal technical feedback | **No** (automation banned) | Links directly to `sase.sh` | **Human-only:** regular link submission (never `Show HN` for an essay) + human first comment + 2–4h live replies |
| **DEV.to (Forem)** | Developer mirror | Yes (`POST /api/articles`) + RSS auto-import to Drafts | Yes (`canonical_url`) | **Paste generated `devto.md`** into DEV editor as Draft, preview, publish (~2 min). *Note:* see RSS caveat in §4.2 |
| **Hashnode** | Developer mirror | Yes (GraphQL `publishPost` / `createDraft`) | Yes (`originalArticleURL`) | **Paste generated `hashnode.md`** + set Original URL, preview, publish (~2 min) |
| **Medium** | Optional broader mirror | **Deprecated** (no new integration tokens issued) | Yes (automatic via web Import Story) | **30-second web Import Story** (`medium.com/p/import`) pointing at live `sase.sh` URL |
| **Substack** | Only if building an email list | **No** (no publishing API, no native Markdown) | **No** (treats Substack as canonical) | **Skip for v1** (or paste short teaser + link to `sase.sh` via `clipboard.html`); full mirror competes with `sase.sh` SEO |
| **Reddit (`r/LocalLLaMA`, `r/ClaudeAI`, etc.)** | Practical discussion | **No** (self-promo/bot rules ban automated link-blasts) | Links to `sase.sh` | **Human-only:** discussion-first text post tailored to subreddit norms |
| **Lobsters** | Deep architecture proof | **No** (invite-only, strict self-promo tags) | Links to `sase.sh` | **Human-only** (only if you have an invite/account; otherwise skip) |
| **LinkedIn** | Professional/founder network | No personal long-form Articles API | Link in native post | **Human-only:** native 5–8 sentence summary + verified 1200×627 OG preview card |
| **X / Bluesky** | Visual thread | X API paid/restricted; Bluesky ATProto open | Links to `sase.sh` | **Human-only:** 3–5 post native thread with TUI GIF/screenshot + link to `sase.sh` |

**Key takeaway:** Out of ten mediums, **only `sase.sh`, DEV.to, and Hashnode** even have
working Markdown publishing APIs with canonical URLs, and pasting two pre-formatted files
for a single post takes ~4 minutes total—versus hours of token setup, GraphQL tag-ID
lookup, footnote debugging, and CI secret maintenance. Even better, staging launches over
2–3 days (Day 0 canonical + HN; Day 1 patch confusion from HN feedback, then mirror to
DEV/Hashnode/Medium; Day 2–3 LinkedIn/X/Reddit) produces *better* outcomes than a
same-day automated blast, because your HN feedback fixes land on `sase.sh` before the
mirrors copy it.

#### Trap 3: Deleting the July post *before* the new post exists breaks CI and leaves `blog` untested

Right now `docs/blog/posts/structured-agentic-software-engineering.md` is wired into 11
surfaces across `Justfile`, `mkdocs-pdf.yml`, `tools/`, `docs/`, and `tests/`. Even after
decoupling all 11 surfaces, `mkdocs-material`'s built-in `blog` plugin emits warnings
under `mkdocs build --strict` when `docs/blog/posts/` contains zero non-draft posts (every
file has `draft: true` or the directory is empty).

That creates a concrete timing choice:

- **Approach A1 (Delete July post *now*):** To keep `mkdocs build --strict` green with 0
  posts, you must temporarily disable the `blog` and `rss` plugins in `mkdocs.yml` (or
  ship a placeholder post). Disabling `blog` + `rss` means your blog plugin, `.authors.yml`,
  RSS feed, and article OG tags sit **untested by CI** until publish day—increasing
  publish-day risk.
- **Approach A2 (Decouple now + hide July post from homepage/PDF/search engines, then
  atomic swap on publish day — *recommended*):** Delete the 9 stale May `draft: true`
  posts now; strip the July post out of `sase-handbook.pdf`, `docs/index.md`,
  `docs/blog/index.md`, `Justfile`, and `url_contract` coupling now; optionally add
  `search: { exclude: true }` + `<meta name="robots" content="noindex">` on the July post
  and remove `Blog` from the top nav until launch if you want zero accidental discovery.
  Keeping that single file strictly as a build fixture until the publish-day PR lets CI
  continuously exercise `blog`, `rss`, `.authors.yml`, `footnotes`, and `main.html` on
  every commit, and `tools/stage_blog_post --publish` deletes it + installs its 301
  redirect in one atomic commit.

*(If you strongly prefer the July file gone from `master` immediately, A1 works cleanly by
temporarily commenting out the `blog` and `rss` plugins and keeping a static 4-line
`docs/blog/index.md` until publish day—just expect to run `just docs-check` when
re-enabling them on publish day.)*

---

## Explicit adjustments to requirements

| Original requirement | Adjusted requirement | Why justified |
| --- | --- | --- |
| Prep `sase.sh` thoroughly ahead of drafting | **Strictly agent-executed, one bounded prep PR; zero Bryan writing Pomodoros** | `sase_blog_from_album_to_v1.md` proved human meta-work stalls drafting; SASE agents can land site prep in parallel without delaying Phase 1 triage or Phase 3 dictation. |
| Delete the July post immediately | **Delete 9 May drafts now; decouple all 11 July-post couplings now; delete July post atomically on publish day (or hide/noindex in interim)** | Keeps `mkdocs build --strict`, `blog` plugin, and `rss` continuously CI-tested; avoids 0-post strict-build hacks while ensuring no visitor sees the July post from the homepage or handbook. |
| Keep the launch essay inside `sase-handbook.pdf` | **Remove blog posts from `sase-handbook.pdf` permanently** | `writing-docs.md` separates dated essays (`blog/`) from timeless Guide-tier docs (`start/`, `concepts/`, `guides/`). A personal "prototype gone wild / not ready" essay does not belong as Chapter 6 of the technical handbook, and removing it eliminates 6 hardcoded coupling points. |
| Make posting "to all mediums" mechanical | **Deterministic local stage + channel-export bundle (zero external API auto-posters for N = 1); stagger human channels over 3 days** | Honors `decisions:corpus-before-mechanism`; Medium/Substack/LinkedIn lack publishing APIs; HN/Reddit/Lobsters ban automation; staging HN before mirrors lets you patch confusion before cross-posting. |
| Support Markdown features freely across mediums | **Author in portable Markdown + standard `[^1]` footnotes + static PNG/SVG images (avoid MkDocs-only `???` admonitions and fenced `mermaid`)** | `??? note` admonitions fail on DEV/Hashnode/Medium; fenced `mermaid` (`!!python/name:`) crashes `yaml.safe_load` in 3 repo tools and breaks on Medium/Substack/RSS; HTML `<details>` and PNG/SVG work everywhere. |
| Use `sase.sh` RSS for auto-syndication (e.g., DEV) | **Use `devto.md` / `hashnode.md` export files instead of RSS auto-import; keep RSS for human subscribers** | `tools/check_docs` mandates frontmatter `description:` on blog posts, and `mkdocs-rss-plugin` prioritizes `description:` over `abstract_chars_count: -1`, so `feed_rss_created.xml` emits 1-sentence summaries, not full posts. |

---

## Verified audit of `sase.sh` today (2026-12-04)

### 4.1 The 11 hardcoded dependencies blocking July-post removal

Every line below was verified against the current workspace checkout:

| # | File & lines | Current coupling to July post | Required decoupling change |
| --- | --- | --- | --- |
| 1 | `docs/blog/posts/structured-agentic-software-engineering.md` + 9 May drafts | Live July post (413 lines) + 9 stale `draft: true` May posts (~16.6K words) | Delete all 9 May drafts now; delete July post in publish PR (or immediately under A1) |
| 2 | `Justfile:1168-1181` (`docs-deploy-artifact-check`) | Hardcodes `site/blog/posts/structured-agentic-software-engineering/index.html`, asserts post count `= "1"`, greps July slug in `site/index.html`, lists 8 May `draft_slugs` | Replace with dynamic Python check (or loop over `docs/blog/posts/*.md`) verifying every non-draft post exists in `site/blog/posts/<slug>/index.html`, zero `draft: true` slugs leak into `site/`, and `site/feed_rss_created.xml` is valid XML |
| 3 | `mkdocs-pdf.yml:12` | `!blog/posts/structured-agentic-software-engineering.md` | Delete line (handbook covers `index.md`, `start/**`, `concepts/**`, `guides/**` only) |
| 4 | `tools/curate_docs_pdf_nav:15,54-58` | `LAUNCH_ESSAY = "blog/posts/structured-agentic-software-engineering.md"` forcefully appended to PDF `nav` | Remove `LAUNCH_ESSAY` constant and nav append |
| 5 | `tools/postprocess_docs_pdf:121,149-151` | Hardcodes July post in `_is_handbook_source` and `_load_chapters` (raises `FileNotFoundError` if absent) | Remove July post from both functions |
| 6 | `tools/validate_docs_pdf:23,40` | Requires sentinel `"SASE Wraps Agent CLIs, Not Models"` and outline `"SASE: Structured Agentic Software Engineering"` | Replace with a timeless Guide/Concepts sentinel & outline title (e.g., from `concepts/` or `guides/`) |
| 7 | `docs/javascripts/pdf-numbering.js:8` | Hardcodes `"/blog/posts/structured-agentic-software-engineering/": 6` | Remove line |
| 8 | `docs/templates/pdf/front.html.j2:28` + `README.md:151-152` | Front-matter TOC lists `<li>The SASE launch essay</li>`; README calls PDF "handbook and launch essay in one document" | Remove TOC item #5 and update README description to "the Guide-tier handbook in one document" |
| 9 | `tests/_macro_terminology_docs.py:71-73,192,263-264` | Allowlists the July post's `xprompts` rename note **and** asserts `(ROOT / relative).exists()` on every `_MACRO_DOCS_REASONS` key | Remove the July post entry from `_MACRO_DOCS_ALLOWLIST` and `_MACRO_DOCS_REASONS` when deleting the post |
| 10 | `docs/_meta/url_contract.txt:20` + `docs/_redirects:5-6` | Freezes `https://sase.sh/blog/posts/structured-agentic-software-engineering/` and redirects `/blog/posts/why-coding-agents-need-orchestration/` and `/series/agentic-software-engineering/` to it; validated by `tools/check_docs_urls` | Point `/blog/posts/structured-agentic-software-engineering/`, `/blog/posts/why-coding-agents-need-orchestration/`, and `/series/agentic-software-engineering/` to `/blog/` (or directly to `/blog/posts/<new-slug>/` on publish day); all 3 remain resolvable 301s so `url_contract.txt` stays green |
| 11 | `docs/index.md:151` + `docs/blog/index.md:15` (+ generated `docs/README.md:349`, `docs/llms.txt:351`) | Homepage footer links `Launch essay` to July slug; `blog/index.md` features July post | Point `docs/index.md` footer to `blog/` (or new post on launch), make `docs/blog/index.md` generic (Material's blog archive lists posts automatically), and regenerate `docs/README.md` + `docs/llms.txt` via `just fmt-docs` |

**Asset retention hazard (`docs/images/blog/`):** Do **not** delete `docs/images/blog/`
wholesale. Four files inside it are actively referenced outside the July post:

- `docs/images/blog/sase_ace_multi_model_fanout.gif` (`README.md:56`, `pyproject.toml:268`)
- `docs/images/blog/sase_ace_multi_model_fanout_still.png` (`docs/index.md:44`, `pyproject.toml:269`)
- `docs/images/blog/agents_observability_still.png` (`README.md:61`)
- `docs/images/blog/sase_ace_prs_pipeline_still.png` (`README.md:68`)

Three additional GIFs (`sase_ace_prompt_input.gif`, `sase_ace_agents_observability.gif`,
`sase_ace_prompt_history_stash.gif`) are generated targets of `demos/Justfile:12-21`. Only
the three unrendered `.prompt.md` briefs (`one_prompt_provider_clis.prompt.md`,
`prompt_burrito.prompt.md`, `window_farm_vs_control_tower.prompt.md`) are pure July-post
residue. Put the new essay's media in its own subdirectory `docs/images/blog/<slug>/` so
post assets stay cleanly isolated from shared README/demo media.

### 4.2 Nine live `sase.sh` & GitHub readiness gaps

Verified directly against `mkdocs.yml`, `docs/overrides/`, `tools/`, `gh api`, and live
`https://sase.sh/` responses on 2026-12-04:

1. **Missing `footnotes` + `content.footnote.tooltips` (`mkdocs.yml:453-511`).**
   `~/bob/sase_blog_contents.md` already contains footnote placeholders (`[1]`, `[2]`) in
   paragraph 2, yet `mkdocs.yml` does not enable Python-Markdown `footnotes` or Material's
   hover-preview `content.footnote.tooltips`. A full scan of `docs/**/*.md` outside code
   spans confirmed **zero** bare `[^...]` collisions across existing docs, and Zensical
   supports both `footnotes` and footnote tooltips natively.
2. **No author profile (`docs/blog/.authors.yml`).**
   Posts currently emit no personal author card and fall back to `site_author: SASE
   contributors`. For a first-person essay ("Why I built SASE"), add
   `docs/blog/.authors.yml` defining `bbugyi` (name, short bio, GitHub avatar/URL).
   `tools/check_docs:76` already allows `authors` in `BLOG_ONLY_KEYS`, and `check_docs`
   globs `*.md` only—so `.authors.yml` passes lint untouched and is Zensical-native.
3. **Custom `og:image` metadata bug in `docs/overrides/main.html:45-51`.**
   Verified on live `https://sase.sh/blog/posts/structured-agentic-software-engineering/`:
   because `main.html` gates `og:image:width`, `og:image:height`, `og:image:alt`, and
   `twitter:image:alt` behind `{% if meta_image == default_image %}`, **any blog post that
   sets `image:` in frontmatter ships with zero image dimensions and zero alt text**—and
   the July post used a 1920×1080 (1.78:1) TUI screenshot whose tiny text is unreadable in
   LinkedIn's 474×248 preview crop. Also missing: `article:author`, `meta name="author"`,
   and `BlogPosting` JSON-LD.
   - **Fix:** Add `image_alt` (plus optional `image_width` / `image_height`, defaulting to
     `1200` / `627` for rendered cards) to `BLOG_ONLY_KEYS` in `tools/check_docs:68-80`,
     emit those tags unconditionally in `main.html`, and add a `--post` mode to
     `tools/render_social_card` (reusing bundled `FiraCode` + `pillow`—zero new deps,
     100% Zensical-portable, obeying `tools/check_docs` Rule 7 without needing
     `material/social`).
4. **RSS feed (`feed_rss_created.xml`) is summary-only and hidden.**
   Verified on live `https://sase.sh/feed_rss_created.xml`: `<description>` holds only the
   1-sentence frontmatter `description`. Because `tools/check_docs:347` requires
   frontmatter `description:` on typed pages and `mkdocs-rss-plugin` prioritizes
   frontmatter `description:` over `abstract_chars_count: -1`, RSS auto-importers like DEV
   will receive a 1-sentence stub unless you export Markdown directly. Still, RSS is
   essential for HN/engineering readers: add an RSS link to `mkdocs.yml` `extra.social`
   (`fontawesome/solid/rss` → `https://sase.sh/feed_rss_created.xml`) and a visible
   "Subscribe via RSS" link on `docs/blog/index.md`.
5. **Cloudflare Web Analytics is disabled (`mkdocs.yml:470`).**
   `extra.analytics.token` is `""`, and live `https://sase.sh/blog/` emits no
   `beacon.min.js` script. Without a token (or zone-level Cloudflare RUM), you will have
   zero referrer/readership visibility on launch day (HN vs Reddit vs X vs LinkedIn).
   Populating the token is a 2-minute one-time Cloudflare dashboard step.
6. **Announcement banner mismatch (`tools/render_applicability:92-104`).**
   `docs/overrides/generated/release_announce.html` renders `"These docs track the
   development branch · Latest release: v0.19.0 · Install SASE"` on every page—including
   blog posts—and links to `/getting_started/` (which 301-redirects to `/start/`). Fix the
   link to `/start/`, and in `docs/overrides/main.html` either suppress the dev-branch
   notice on `blog/posts/` pages or swap in a dismissible launch-week essay banner across
   the docs once live.
7. **GitHub repo (`sase-org/sase`) has empty topics and Discussions disabled.**
   Verified via `gh api repos/sase-org/sase`: `topics: []`, `has_discussions: false`,
   `stargazers_count: 6`. Adding topics (`coding-agents`, `ai-agents`, `tui`, `cli`,
   `agentic-workflows`, `developer-tools`, `python`, `rust`) takes 10 seconds. Decide
   before launch whether reader feedback goes to GitHub `type:poll` issues (as noted in
   `~/bob/sase_blog.md:159`) or Giscus/GitHub Discussions (`tools/check_docs` already
   allows `comments:` in `BLOG_ONLY_KEYS`, though empty day-0 comment boxes look worse
   than linking to HN + GitHub Issues).
8. **Auto-appended glossary abbreviations (`mkdocs.yml:509-511`).**
   `pymdownx.snippets` appends `docs/_includes/abbreviations.md` to every page, wrapping
   every occurrence of `project`, `workspace`, `agent`, `prompt`, `macro`, `Patch`,
   `bead`, `plan`, `TUI`, `epic`, `gate`, `monitor`, and `stitch` in `<abbr>` tooltips.
   Helpful for newcomers, but on a 5,000-word essay default dotted underlines can look
   visually noisy; inspect the preview and optionally soften `article abbr` styling in
   `docs/stylesheets/extra.css`.
9. **Hidden footgun to avoid: `yaml.safe_load` vs Mermaid `!!python/name:` tags.**
   `tools/curate_docs_pdf_nav:52`, `tools/render_docs_map:97`, and
   `tools/postprocess_docs_pdf:143` all parse `mkdocs.yml` with bare `yaml.safe_load`.
   Adding MkDocs Material's standard `pymdownx.superfences` Mermaid `format:
   !!python/name:...` block to `mkdocs.yml` will crash all three scripts. Moreover, static
   PNG/SVG diagrams (including the stick-figure art in `sase_blog.md`) render reliably on
   DEV, Hashnode, Medium, Substack, and RSS where fenced Mermaid breaks. Stick to static
   PNG/SVG images in blog posts.

---

## Comparing implementation approaches

| Dimension | Option 1: Multi-Platform Auto-Publish CI | Option 2: Zero Prep Until Draft Is Done | Option 3 (Recommended): Two-Lane Prep + Local Stage & Export Bundle |
| --- | --- | --- | --- |
| **Upfront human time** | High (API keys, OAuth, platform quirks) | Zero | **~5 min** (Cloudflare token, GitHub topics, 4 quick decisions) |
| **Agent prep cost** | High + ongoing API drift maintenance | Zero now; chaotic scramble on publish day | **One bounded PR now** (~150–200 lines tool + decoupling fixes) |
| **Publish-day friction** | Fragile (fails on Medium/Substack/HN/LinkedIn anyway) | High (11 broken checks + manual Obsidian cleanup + broken OG cards) | **~15 min mechanical `sase.sh` deploy** + 4 min mirror pastes + staggered human waves |
| **Respects `decisions:corpus-before-mechanism`?** | **No** (machinery ahead of 1-post corpus) | Yes | **Yes** (minimal local transform + zero remote API coupling) |
| **Zensical portable (`check_docs` Rule 7)?** | Risky (tempts custom MkDocs hooks/plugins) | Yes | **Yes** (all logic in `tools/`, zero new MkDocs plugins/hooks) |
| **Stays out of Bryan's writing lane?** | **No** (invites endless tweaking) | Yes | **Yes** (agents run prep in parallel while Bryan triages & dictates) |

The diagram below shows how Option 3 separates the parallel pre-draft lanes from the
publish-day staging gate and staggered multi-medium distribution:

```mermaid
---
title: "How should sase.sh prep and multi-medium publishing split?"
accTitle: "Two-lane sase.sh blog prep and deterministic publish pipeline"
accDescr: "In parallel before the draft finishes, an agent prep PR decouples the July post and fixes site gaps while Bryan dictates the essay in sase_blog_contents.md. Both converge into a local stage script that strips vault links, copies images, and fails on TODOs. Once the strict build and preview pass, master deploys to sase.sh via Cloudflare, feeding deterministic mirror export files and a staggered human launch kit."
config:
  flowchart:
    rankSpacing: 16
    nodeSpacing: 22
    wrappingWidth: 260
---
flowchart TD
  AGENT["`**Agent prep PR (now)**<br/>Decouple July post; fix OG, footnotes`"]
  BRYAN["`**Bryan writing lane (now)**<br/>Triage + dictate sase_blog_contents.md`"]
  STAGE["`**Local stage script**<br/>Strip vault links, copy images, fail TODOs`"]
  GATE{{"`**Strict build + preview ok?**`"}}
  DEPLOY["`**Canonical deploy**<br/>Push master to Cloudflare on sase.sh`"]
  MIRRORS["`**Mirror exports**<br/>devto.md, hashnode.md, Medium import`"]
  SOCIAL["`**Human launch kit**<br/>Hacker News, Reddit, X, LinkedIn`"]

  AGENT -.->|"site + script ready"| STAGE
  BRYAN ==>|"completed draft"| STAGE
  STAGE -->|"post + 1200x627 card"| GATE
  GATE -.->|"No: fix source"| STAGE
  GATE -->|"Yes"| DEPLOY
  DEPLOY -->|"canonical live"| MIRRORS
  DEPLOY -->|"staggered waves"| SOCIAL

  classDef focus fill:#E8F1FB,stroke:#3B78C2,stroke-width:1.5px,color:#0F2E52
  classDef decision fill:#FFF7E6,stroke:#C77C02,stroke-width:1.5px,color:#4A3000
  classDef outcome fill:#E7F5EC,stroke:#2E7D4F,stroke-width:1.5px,color:#123D24
  classDef proposed stroke-dasharray:5 3

  class BRYAN,SOCIAL focus
  class GATE decision
  class AGENT,STAGE,DEPLOY,MIRRORS outcome
  class AGENT,STAGE,MIRRORS,SOCIAL proposed
```

**Caption.** An agent-owned prep PR decouples the July post and fixes Open Graph (OG) and
footnote support in parallel with Bryan dictating `sase_blog_contents.md`; both inputs
converge into a local staging script whose strict-build gate deploys to `sase.sh` before
generating mirror exports and a staggered human launch kit. *(Verified render:
`@mermaid-js/mermaid-cli@12.0.0`, 640 × 964 px, fit 92.6%.)*

---

## Recommended solution

Split the work into **Phase A (one bounded agent prep PR, run now while you write)** and
**Phase B (mechanical publish day once `~/bob/sase_blog_contents.md` is done)**.

### Phase A: One bounded agent prep PR (run in parallel with drafting)

#### 1. Decouple the repo from the July post and clean up stale drafts

- **Remove the launch essay from `sase-handbook.pdf` permanently:** update
  `mkdocs-pdf.yml`, `tools/curate_docs_pdf_nav`, `tools/postprocess_docs_pdf`,
  `tools/validate_docs_pdf` (swap sentinel/outline to a Guide/Concepts heading),
  `docs/javascripts/pdf-numbering.js`, `docs/templates/pdf/front.html.j2`, and
  `README.md:151-152`.
- **Generalize `Justfile:1161-1181` (`docs-deploy-artifact-check`):** replace hardcoded
  July slug, `= "1"` post count, and hardcoded `draft_slugs` with a small Python check
  that parses `docs/blog/posts/*.md` frontmatter and asserts: (a) every non-draft post's
  `site/blog/posts/<slug>/index.html` exists, (b) zero `draft: true` slugs exist in
  `site/` or appear in any generated HTML link, and (c) `site/feed_rss_created.xml` parses
  as valid XML. Publishing future posts will never touch `Justfile` again.
- **Delete the 9 stale May `draft: true` posts** and the **3 unused July `.prompt.md`
  briefs** in `docs/images/blog/` (preserving the 4 active README/homepage/PyPI images and
  3 `demos/Justfile` GIFs).
- **Hide the July post in the interim (Approach A2):** remove its link from
  `docs/index.md:151` (point footer to `blog/`) and `docs/blog/index.md`, add
  `search: { exclude: true }` to its frontmatter, and leave it in place solely as the
  single non-draft fixture keeping `blog` + `rss` CI-tested until Phase B deletes it
  atomically. *(Or, if you want the file deleted right now under A1, remove it plus its
  `tests/_macro_terminology_docs.py` allowlist, redirect `/blog/posts/structured-agentic-software-engineering/`
  → `/blog/`, and temporarily comment out `blog` and `rss` in `mkdocs.yml` until publish
  day.)*

#### 2. Upgrade `sase.sh` blog infrastructure (all Zensical-portable)

- **`mkdocs.yml`:**
  - Add `footnotes` to `markdown_extensions` and `content.footnote.tooltips` to
    `theme.features`.
  - Add `authors_file: "{blog}/.authors.yml"` (or rely on Material's default
    `docs/blog/.authors.yml`) under `- blog:`.
  - Add an RSS icon to `extra.social` pointing to `https://sase.sh/feed_rss_created.xml`.
  - Keep `plugins` strictly inside the `check_docs` allowlist (`search`, `redirects`,
    `blog`, `rss`) and add zero `!!python/name:` YAML tags so `yaml.safe_load` tools stay
    green.
- **`docs/blog/.authors.yml`:** add `bbugyi` (Bryan Bugyi, short bio, GitHub avatar,
  GitHub/site URL).
- **`docs/blog/index.md`:** make the intro timeless (no hardcoded July essay link) and add
  a visible `Subscribe via RSS` link to `/feed_rss_created.xml`.
- **`docs/overrides/main.html` + `tools/check_docs`:**
  - Add `image_alt`, `image_width`, and `image_height` to `BLOG_ONLY_KEYS` in
    `tools/check_docs`.
  - Update `main.html` so custom per-post `image:` emits `og:image:width`,
    `og:image:height`, `og:image:alt`, and `twitter:image:alt` (defaulting to `1200×627`
    when rendered by `render_social_card`), plus `article:author`, `meta name="author"`,
    and a compact `BlogPosting` JSON-LD `<script type="application/ld+json">` on
    `blog/posts/*`.
  - Suppress the `"These docs track the development branch"` `release_announce.html` bar
    on `blog/posts/*` (and fix `/getting_started/` → `/start/` in
    `tools/render_applicability`).
- **`tools/render_social_card`:** add a `--title` / `--subtitle` / `--author` CLI mode
  (plus unit test in `tests/test_docs_social_card.py`) that renders a crisp 1200×627
  (1.91:1) post social card using the bundled FiraCode fonts and SASE dark/teal palette.

#### 3. Add one small local staging + export tool (`tools/stage_blog_post`)

Keep it strictly local, deterministic, stdlib + `pyyaml` + `pillow` (~180 lines), wired to
two `Justfile` recipes (`just blog-stage` and `just blog-export`):

- **`just blog-stage ~/bob/sase_blog_contents.md --slug <slug> --title "<title>" --description "<desc>" [--publish]`**
  1. **Obsidian → MkDocs transform:** strips Obsidian frontmatter (`parent`, `type`,
     `summary`, `created`) and `→ [[sase_blog_zettel/...]]` pointer lines; rewrites
     `![[img/foo.png|400]]` and local screenshot paths by copying assets into
     `docs/images/blog/<slug>/`, optimizing oversized PNGs, and emitting relative
     `../../images/blog/<slug>/<file>` Markdown links; converts Obsidian/draft `[1]`
     markers or validates standard `[^1]` footnotes; ensures a `<!-- more -->` excerpt
     break after the opening hook.
  2. **Fail-closed preflight lint:** aborts with exact line numbers if any `TODO`,
     `[VERIFY:`, unresolved `[[...]]`, `![[...]]`, local `~/...` path, or MkDocs-only
     `???`/`!!!` syntax remains (recommend standard `<details><summary>` if collapsible
     sections are used).
  3. **Live stats report:** prints current `git rev-list --count HEAD` for `sase` +
     `sase-core` and tracked Python/Rust line counts so you can confirm paragraph 2's
     footnote `[b]` numbers in 5 seconds.
  4. **Card + post generation:** writes `docs/blog/posts/<slug>.md` (with `draft: true`
     unless `--publish` is passed, `authors: [bbugyi]`, `date: YYYY-MM-DD`, `slug`,
     `image`, `image_alt`) and renders `docs/images/blog/<slug>/social_card.png`
     (1200×627).
  5. **Atomic July-post retirement (on `--publish`, idempotent):** removes
     `docs/blog/posts/structured-agentic-software-engineering.md` if present, prunes its
     allowlist lines in `tests/_macro_terminology_docs.py`, updates `docs/_redirects` so
     `/blog/posts/structured-agentic-software-engineering/`,
     `/blog/posts/why-coding-agents-need-orchestration/`, and
     `/series/agentic-software-engineering/` all 301-redirect to `/blog/posts/<slug>/`,
     and updates `docs/index.md` footer (`Launch essay` → `/blog/posts/<slug>/`).
- **`just blog-export <slug>`** (writes to gitignored `dist/blog-launch/<slug>/`):
  - `devto.md`: DEV frontmatter (`title`, `published: false`, `description`, `tags` ≤ 4,
    `canonical_url: https://sase.sh/blog/posts/<slug>/`, `cover_image:
    https://sase.sh/images/blog/<slug>/social_card.png`), all relative doc and image URLs
    rewritten to absolute `https://sase.sh/...`, `<!-- more -->` removed, and `[^n]`
    footnotes converted into portable HTML superscript anchors (since DEV's parser renders
    raw `[^1]` inconsistently).
  - `hashnode.md`: clean Markdown with absolute `https://sase.sh/...` URLs, HTML
    superscript footnotes (same parser caveat on Hashnode), and a top banner reminding you
    to paste the canonical URL into Hashnode's **Original Article URL** field.
  - `clipboard.html`: extracted clean `<article>` HTML from `site/blog/posts/<slug>/index.html`
    with MkDocs chrome/permalinks stripped and URLs absolutized (for Substack teaser paste
    if ever desired).
  - `launch-kit.md`: pre-filled checklist containing the live canonical URL, OG card URL,
    LinkedIn Post Inspector & X Card Validator links, HN regular-submission title + first
    comment skeleton, Reddit discussion prompt, LinkedIn native summary slot, and X/Bluesky
    thread slot.

#### 4. One 5-minute human setup pass (does not block drafting)

- Grab your Cloudflare Web Analytics beacon token and drop it into `mkdocs.yml:470` (or
  enable zone-level Automatic Setup in Cloudflare).
- Add 6–8 GitHub topics to `sase-org/sase` (`gh repo edit sase-org/sase --add-topic ...`).
- If the conclusion links to GitHub `type:poll` issues (`sase_blog.md:159`), create them
  before running `just blog-stage --publish` so the links validate live.

### Phase B: Mechanical publish day (~15 minutes to live + staggered 3-day wave)

Once `~/bob/sase_blog_contents.md` is complete and read aloud:

1. **Stage & preview (5 min):**
   ```bash
   just blog-stage ~/bob/sase_blog_contents.md --slug <slug> --title "<title>" --description "<desc>" --publish
   just fmt-docs
   just docs-check && just docs-pdf-check && just docs-deploy-artifact-check
   ```
   Spot-check the rendered post locally via `mkdocs serve` (footnotes, `<abbr>` density,
   images, social card).
2. **Deploy canonical post (5 min):** commit and push to `master`; wait for
   `.github/workflows/docs-deploy.yml` to go green and smoke-check
   `https://sase.sh/blog/posts/<slug>/`, `https://sase.sh/feed_rss_created.xml`, and the
   OG preview in LinkedIn Post Inspector.
3. **Generate launch bundle (1 min):**
   ```bash
   just blog-export <slug>
   ```
4. **Staggered multi-medium launch (do *not* blast all channels at once):**
   - **Day 0 (morning, when you have 2–4h free):** Submit `https://sase.sh/blog/posts/<slug>/`
     to **Hacker News** as a regular link (plain, factual title; never `Show HN`) and post
     your human first comment.
   - **Day 1:** Fix any docs/README/essay confusion surfaced by HN on `sase.sh` first.
     Then mirror to **Medium** (30-second `medium.com/p/import` URL import), **DEV.to**
     (paste `dist/blog-launch/<slug>/devto.md`, verify `canonical_url`), and **Hashnode**
     (paste `hashnode.md`, set `Original Article URL`).
   - **Day 2–3:** Publish native summaries on **LinkedIn**, a visual thread with a TUI
     GIF/screenshot on **X / Bluesky**, and one discussion-first post in a relevant
     subreddit (e.g., `r/ClaudeAI` or `r/LocalLLaMA`) respecting self-promotion rules.

---

## Open decisions for Bryan

All four have defaults so an agent can execute Phase A immediately unless you override:

1. **Interim handling of the July post (default: Approach A2 — unlink/noindex now, atomic
   delete on publish day).** Say "delete now (A1)" if you want the file gone from `master`
   today even though `blog` + `rss` plugins will pause CI coverage until publish day.
2. **New essay slug (default: fresh descriptive slug such as `why-i-built-sase`, with
   `/blog/posts/structured-agentic-software-engineering/` 301-redirected to it).** Or
   reuse `/blog/posts/structured-agentic-software-engineering/` directly?
3. **Target mirror list (default: `sase.sh` canonical + HN + DEV + Hashnode + Medium URL
   import + LinkedIn/X/Reddit human posts; skip Substack).** Confirm if you actually want
   Substack or a newsletter form (e.g., Buttondown) on day 0.
4. **On-page comments (default: none on `sase.sh` for v1—direct discussion to HN + GitHub
   `type:poll` issues).** Say "enable Giscus" if you want GitHub Discussions enabled and
   embedded under posts.

---

## Sources

**Date:** 2026-12-04 · **Independent researcher `gem` report.**

- **Audited SASE memory & sidecar research artifacts:**
  - `roster:decisions`, `decisions:corpus-before-mechanism`, `docs_writing.md`,
    `sase_artifacts.md`
  - `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`
  - `research:202606/sase_blog_launch_strategy_consolidated.md`
  - `research:202605/sase_blog_series_publishing_sites.md`
  - `research:202607/blog_launch_readiness_audit.md`
- **Live repo, vault, and production site inspection (2026-12-04):**
  - `mkdocs.yml`, `mkdocs-pdf.yml`, `wrangler.jsonc`, `.github/workflows/docs-deploy.yml`,
    `.github/workflows/ci.yml`, `Justfile`, `pyproject.toml`, `README.md`, `.gitignore`
  - `docs/index.md`, `docs/blog/index.md`, `docs/blog/posts/*.md`, `docs/_redirects`,
    `docs/_headers`, `docs/_meta/url_contract.txt`, `docs/_includes/abbreviations.md`,
    `docs/overrides/main.html`, `docs/overrides/generated/release_announce.html`,
    `docs/overrides/partials/integrations/analytics/cloudflare.html`,
    `docs/javascripts/pdf-numbering.js`, `docs/templates/pdf/front.html.j2`,
    `docs/contribute/writing-docs.md`, `docs/contribute/development.md`
  - `tools/check_docs`, `tools/check_docs_urls`, `tools/curate_docs_pdf_nav`,
    `tools/postprocess_docs_pdf`, `tools/validate_docs_pdf`, `tools/render_docs_map`,
    `tools/render_social_card`, `tools/render_applicability`, `tools/render_docs`
  - `tests/_macro_terminology_docs.py`, `tests/test_docs_pdf_tools.py`,
    `tests/test_docs_social_card.py`, `tests/test_docs_urls.py`
  - Live checks: `https://sase.sh/blog/`,
    `https://sase.sh/blog/posts/structured-agentic-software-engineering/`,
    `https://sase.sh/feed_rss_created.xml`, `gh api repos/sase-org/sase`,
    `git show v0.19.0:README.md`
  - Vault context: `~/bob/sase_blog_contents.md`, `~/bob/sase_blog.md`,
    `~/bob/sase_pre_blog.md`, `~/bob/sase_post_blog.md`, `~/bob/done/sase_blog_done.md`,
    `~/bob/sase.md`
- **External platform & toolchain verification (2026):**
  - Material for MkDocs blog plugin (`.authors.yml`, `draft`, `--strict` zero-post
    behavior, `content.footnote.tooltips`, Giscus comments)
  - `mkdocs-rss-plugin` v1.20 (`abstract_chars_count: -1` vs frontmatter `description:`
    precedence)
  - Zensical documentation (`blog`, `rss`, `footnotes`, `pymdownx.superfences`)
  - DEV/Forem API & RSS import; Hashnode GraphQL API & Markdown quirks; Medium API
    deprecation & web Story Importer; Substack publishing/canonical limits; Hacker News &
    Show HN guidelines
