# Prep sase.sh so a filled manuscript publishes mechanically

> **Research query:** How should sase.sh be prepped so that once `~/bob/sase_blog_contents.md` is filled, posting the v1 essay to every intended medium is as mechanical as possible? Critique the plan, including dropping the July post.

**Date:** 2026-12-04 · **Researcher:** grk · Independent pass against the live sase.sh blog, `docs-deploy.yml`, `Justfile`, `tools/check_docs`, the Bob vault notes, the 202605/202606 publishing research, the 202612 album-to-v1 consolidation, current HN/DEV/Hashnode syndication rules, and the audited `decisions` roster.

## Bottom line

The goal is right and the July post should go. The plan as stated is too broad in one place and too late in another.

"Mechanical" is achievable for the **canonical site path**: vault manuscript → committed MkDocs post → strict build → Cloudflare deploy → RSS item → Open Graph preview. That path already exists. What is missing is a **fail-closed converter** and a **publish pack**, not a `sase blog` command and not a same-day blast to every platform.

"All mediums" is the trap the May 2026 publishing research already named. Hacker News, X, LinkedIn, Hashnode, Reddit, and Lobsters need a person in the thread. Automating those from sase.sh would fight their rules and add a product surface this corpus does not justify (`decisions:corpus-before-mechanism`).

Dropping the July post is the correct call, with one extra constraint the album-to-v1 consolidation did not have: **give the v1 essay a new slug**. Overwriting `structured-agentic-software-engineering` leaves the RSS `guid` as the old permalink, so feed readers treat the launch as an edit. The site is also hard-coded as a **one-post blog** in `docs-deploy-artifact-check`; accompanying July would fail that check until it is rewritten.

Do the site prep **now**, in parallel with dictation. Waiting until the manuscript is filled recreates the six-month pattern of planning instead of the last mile.

## What is already true

*Verified 2026-12-04 against this checkout, `https://sase.sh/blog/`, and `https://sase.sh/feed_rss_created.xml`.*

### The public blog is one live page

| Fact | Value |
| --- | --- |
| Live posts | **1**: `https://sase.sh/blog/posts/structured-agentic-software-engineering/` (date 2026-07-08, ~2,815 body words) |
| Draft posts in `docs/blog/posts/` | **9** May-series files, all `draft: true`, ~12.0k body words; CI forbids them from appearing under `site/` |
| RSS created feed | One item; `guid isPermaLink="true"` equals that July URL; `pubDate` is 2026-07-08 |
| Homepage "Launch essay" | Hard-links the July slug (`docs/index.md`) |
| URL contract | Frozen at `https://sase.sh/blog/posts/structured-agentic-software-engineering/` |
| Existing 301s already pointing at July | `/blog/posts/why-coding-agents-need-orchestration/`, `/blog/posts/hello-sase-your-first-15-minutes/` → `/start/`, `/series/agentic-software-engineering/` |
| Handbook PDF | **Includes** the July post (`mkdocs-pdf.yml` exception); excludes `blog/index.md` |
| Deploy gate | `Justfile` `docs-deploy-artifact-check` asserts **exactly one** `site/blog/posts/*` directory, and that it is the July slug |
| Docs plugin allowlist | `search`, `redirects`, `blog`, `rss` only (`tools/check_docs`); `writing-docs.md` forbids new MkDocs hooks and extra plugins |
| Footnotes extension | **Off** in `mkdocs.yml`; Zensical documents `footnotes` as a first-class Python-Markdown extension |
| Analytics | Material Cloudflare snippet is wired; `extra.analytics.token` is empty, so the beacon does not load |
| Social cards | Custom `og:*` / Twitter tags in `docs/overrides/main.html`; default image `docs/images/sase_social_card.png` |
| GitHub | `sase-org/sase`: **6** stars, **1** fork, **0** topics, latest release **v0.18.1**, `v0.19.0` still a draft |
| Public mention check | X keyword search for `sase.sh` / `sase-org/sase` / the July title returned **no posts**; no HN thread for that URL showed up in search |

The user's "I doubt it had a single human reader" is consistent with the public evidence. It is still an inference: the analytics token is empty, so there is no first-party traffic log to cite.

### The manuscript is not publishable as-is

`~/bob/sase_blog_contents.md` is 620 words, 20 `TODO`s, Bob frontmatter (`parent`, `type`, `summary`, `created`), Wikipedia-style markers (`SASE[1]`, `[1]:`, `[a]:`, `[b]:`), and 61 zettel arrows (`→ [[sase_blog_zettel/...]]`). Those Bob keys are illegal on a `blog/` page (`tools/check_docs` allowed blog keys are `title`, `description`, `date`, `draft`, `categories`, `slug`, `links`, `image`, `authors`, `readtime`, `comments`, plus the shared typed-page keys). The `→` lines are talking-point index cards, not citations.

`SASE[1]` is **not** a Markdown footnote. Python-Markdown reads `[1]` as a shortcut reference link whose destination is the `[1]:` definition. Without conversion to `[^1]` / `[^1]:` **and** the `footnotes` extension, those markers will not render as notes.

A podcast/audio edition of the post was a `sase_blog` task and was **cancelled on 2026-12-02** ("Not that important."). `sase listen` is out of scope for this launch.

### Prior research that still applies

The 202605 canonical-first / syndication model and the 202606 launch-strategy consolidation are still the right distribution doctrine:

- Canonical URL on a domain you control, then mirrors with a canonical link back.
- Hacker News: regular link for an essay; **Show HN is off-topic for blog posts** ([Show HN guidelines](https://news.ycombinator.com/showhn.html), still current).
- DEV: Forem API, `canonical_url`, max four tags.
- Hashnode: `originalArticleURL`; **the GraphQL API has been Pro-gated since 2026-05-13**.
- LinkedIn: native short piece, not a verbatim dump.
- Product Hunt: later, after a tryable product moment.

The 202612 album-to-v1 consolidation is the writing plan this report assumes: freeze the album, dictate into `sase_blog_contents.md`, agents fact-check and convert markup, slim `sase_pre_blog`. This report **parts with that consolidation on one point**: it recommended publishing the new essay *alongside* July. Bryan has now rejected that, and the site's one-post deploy check plus the RSS guid make "alongside" the worse of the two remaining options.

## Critique of the plan

The plan under review: fill `~/bob/sase_blog_contents.md`, then make posting to all mediums as mechanical as possible, and drop the July post.

**What is good**

- Authoring stays in the vault. The published file is a derived artifact. That matches how sase.sh already treats generated docs (`tools/` before the build, `--check` drift detection).
- Agents converting markup, never sentences, is already the album-to-v1 consensus and is the only authorship rule this project's six-month ledger supports.
- Dropping a ghost-draft you do not stand behind is healthier than a polite "accompany" that would leave a second, stale front door on a one-post blog.
- Wanting the last mile to be mechanical is the right instinct. The missing piece has been a compile step, not more capture.

**What is weak**

1. **"All mediums" is not a requirement worth implementing.** A first real launch needs a live canonical URL, an RSS item, a regular HN submission with you in the thread, one X thread, and optionally a DEV mirror with `canonical_url`. LinkedIn, Hashnode paste, and GitHub poll issues are same-sitting extras if energy remains. Reddit and Lobsters are follow-up waves with channel-native framing. Product Hunt, Medium, a newsletter, and Show HN for the essay are the wrong shape for this post.
2. **Mechanical posting of *social* channels is a bad product idea.** HN forbids asking for upvotes and treats promotional automation as spam. Show HN forbids blog posts. Reddit's spam policy is the same class of risk. A script that fires those posts cannot sit in the thread for two to four hours. The pack should **draft** the text; a person should **submit** it.
3. **Site prep is being sequenced after writing.** Footnotes, the converter, the one-post deploy check, blog-index copy, PDF exclusion, and analytics do not need a finished essay. Doing them later turns launch day into another research swarm.
4. **`sase_pre_blog` still blocks the project outcome.** Twenty-plus product tasks (pi, hermes, docs-as-nice-as-zensical, eval framework, dynamic AGENTS.md, security audit, …) contradict the essay's own thesis that SASE is a prototype. Mechanical publishing does not wait on those.
5. **A `sase blog` / `sase publish` command is premature.** One manuscript, one post, one operator. Shared backend behavior belongs in sase-core only when another frontend would need it to match the TUI (`decisions:rust-core-required`). This is a docs tool. If a second post ever needs the same compile step, the `tools/` recipe is already the mechanism. A plugin-mounted command (`decisions:plugin-commands`) is the fallback *after* a second post proves the tool is load-bearing.

**Would I take a different approach?**

Yes, in sequencing and in scope. Keep the vault as the manuscript. Add a local compile tool and a human-gated pack. Land the sase.sh plumbing in a small PR **this week**, while dictation continues. On publish day the human work is: read the converted Markdown once, land it, wait for `https://sase.sh/blog/posts/<new-slug>/` and the RSS item, then submit HN and paste the pack. That is mechanical enough. Building a syndication engine is a different project, and this corpus has not earned it.

## Requirement adjustments

Each item below is a change I am making to the stated requirements. The original ask is in parentheses.

1. **Drop the July prose, and give v1 a new slug.** (Original: drop July; implied reuse of the current URL.) The created-feed `guid` is the permalink. A launch that does not appear in RSS is not a launch for anyone who would have followed the feed, and it is a worse HN URL if crawlers still associate the path with a July `pubDate`. 301 the three old paths onto the new slug. Keep the old URL in `docs/_meta/url_contract.txt` so it stays resolvable.
2. **Keep the blog a one-post public surface for this launch.** (Original: unspecified; album-to-v1 said "accompany".) `docs-deploy-artifact-check` already asserts `find site/blog/posts … | wc -l = 1`. Update that assertion to the new slug. Do not publish the nine May drafts with v1. They remain `draft: true` as homes for Later Posts.
3. **Do not put the v1 essay in the handbook PDF.** (Original: unspecified; today the July post is the one blog file the PDF includes.) The handbook is a curated Guide edition. A 4–6k personal essay with a "not ready" thesis does not belong there. Remove the `!blog/posts/structured-agentic-software-engineering.md` exception when the file dies.
4. **The essay links to Get started; it does not ship install fences.** (Original: unspecified.) `tools/render_applicability` already excludes dated blog posts from the pinned `uv tool install` contract. The July post's bare `uv tool install sase` is bead `sase-1m4`. Replacing that post with a link to `start/` closes the bead. Duplicating install commands in the essay recreates it.
5. **"Mechanical" covers canonical publish plus a pack. It does not cover firing HN/Reddit/X.** (Original: "all mediums".) Pack text is generated. Submission is a person.
6. **Hashnode is paste-from-pack, not API.** (Original: implied full automation.) Hashnode's publish API has been Pro-only since 2026-05-13. Paying for one post is the wrong spend.
7. **DEV may be scripted after the canonical URL is live.** (Original: implied.) The Forem API is still free, accepts `canonical_url`, and is the one mirror worth a 20-line `curl` in the pack recipe. First publish as `published: false`, then flip after a glance.
8. **Podcast / `sase listen` is out.** (Original: "all mediums".) The transcription task was cancelled 2026-12-02.
9. **Site prep lands before the manuscript is done.** (Original: implied "once filled".) Converter, footnotes, analytics token, GitHub topics, slug constant, redirect stubs, and the deploy-check rewrite can merge while `TODO`s still sit in the vault.
10. **Converter refuses leftover vault syntax.** (Original: unspecified.) A `TODO`, a `→ [[…]]` arrow, a Bob-only frontmatter key, or a `SASE[1]` marker that was not rewritten to `[^1]` is a hard fail. Silent stripping is how a ghost-draft ships again.
11. **`sase_pre_blog` is not a publish gate.** (Original: the project still blocks on it.) Keep the album-to-v1 rider set: working install path (`start/` tutorials), `mkdocs build --strict`, stats/link/screenshot freshness, an honest "unaudited prototype" sentence, `type:poll` issues wired into the conclusion. Move pi/hermes, evals, docs-redesign, dynamic AGENTS.md, and the rest to `sase_post_blog`.
12. **No new MkDocs plugin, hook, or `sase` CLI command.** (Original: "prep sase.sh" could be read as product work.) `writing-docs.md` plus `PLUGIN_ALLOWLIST` already freeze the plugin set. A `tools/blog_from_contents` script plus a `just` recipe is the allowed shape.

## July post: delete, 301, new slug

![Should the v1 essay reuse the July URL?](figure_july_url.png)

**Caption.** Dropping the July prose is already decided. Reusing its slug leaves the created-feed guid unchanged, so feed readers miss the launch. A new slug, 301s from the three old paths, and an update to the one-post deploy check is the path that emits a new RSS item.
Rendered size: 553.5 × 544 px; fit 100%. Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`.

The July file's remaining jobs are already done elsewhere:

- Install path → `docs/start/` (the hello-sase URL already 301s there).
- tmux / window-farm story → a paragraph in the new intro, which the spine already intends.
- "Launch essay" homepage slot → the new slug.
- RSS → a **new** guid.

Suggested slug: `why-i-built-sase`, matching the vault `summary` ("Why I built SASE…"). Keep `structured-agentic-software-engineering` as a 301, not as a second public essay.

Redirect map to land with the post (no chains; every old path points at the new slug):

```text
/blog/posts/structured-agentic-software-engineering/  /blog/posts/why-i-built-sase/  301
/blog/posts/why-coding-agents-need-orchestration/     /blog/posts/why-i-built-sase/  301
/series/agentic-software-engineering/                 /blog/posts/why-i-built-sase/  301
```

`/blog/posts/hello-sase-your-first-15-minutes/` stays pointed at `/start/`.

The nine May drafts stay in the tree as `draft: true`. Deleting them is a Bryan call for Later Posts and does not block v1. Shipping them with v1 would violate the one-post check and the "one sharp essay" launch doctrine from 202606.

## What "mechanical" should mean

![Once the manuscript is filled, which publish steps can a script own?](figure_pipeline.png)

**Caption.** A converter can turn a clean manuscript into a committed MkDocs post, a strict build, and a publish pack; Hacker News, X, LinkedIn, and Hashnode still need a person the same sitting. RSS is automatic. DEV is the optional scripted mirror.
Rendered size: 626.5 × 818 px; fit 100%. Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`.

### Canonical path (script + existing CI)

1. Converter reads `~/bob/sase_blog_contents.md`.
2. It writes `docs/blog/posts/<slug>.md` with legal blog frontmatter.
3. It writes a pack directory (untracked or gitignored): HN title + first comment, X thread, LinkedIn native, DEV `body_markdown`, Hashnode paste copy, poll-issue bodies.
4. `just docs-check` (strict MkDocs + URL contract) and `just docs-gen` (blog entries in `docs/README.md` / `docs/llms.txt`; drafts are already skipped by `tools/render_docs_map`).
5. Land on `master`. `.github/workflows/docs-deploy.yml` builds, runs `docs-deploy-artifact-check`, deploys the prebuilt `site/` through Wrangler, smokes the handbook PDF.

That last step is already mechanical. The converter is the missing compile step.

### Human-gated path (same sitting, pack in hand)

| Channel | Why a person | Pack artifact |
| --- | --- | --- |
| Hacker News (regular link, live canonical URL) | Guidelines, first comment, 2–4 hours in thread | `hn_title.txt`, `hn_comment.md` |
| X | Thread voice, screenshot, you answering | `x_thread.md` |
| LinkedIn | Native short piece, not a dump | `linkedin.md` |
| Hashnode | Pro-gated API; paste + "originally published" field | `hashnode.md` (absolute links) |
| GitHub `type:poll` issues | You are the maker asking; needs a logged-in session | `poll_issues/*.md` |
| Reddit / Lobsters | Optional follow-up; rules and self-promo norms | `reddit.md` only if you choose to post |

DEV is the exception worth scripting: `POST https://dev.to/api/articles` with `canonical_url` set to the sase.sh URL, `published: false` first.

### Channel order on the day

Canonical live → confirm RSS created-feed item and OG preview → HN → X / LinkedIn → DEV draft → Hashnode paste if energy remains. Cross-posting before the canonical URL 200s is how you split the record.

## Converter contract

A new `tools/blog_from_contents` (name flexible) plus `just blog-pack`. This is a docs tool, not a sase CLI. Tests live next to other `tools/` checks. `--check` mode validates **fixtures** in the repo; it cannot see `~/bob` in CI, and should not pretend to.

**Input**

- `~/bob/sase_blog_contents.md`
- Optional: `~/bob/sase_blog.md` `## Syndication` block, or a `## Syndication` section **in the manuscript itself** (preferred: keep the pack copy next to the prose so the rewrite pass fills it)

**Hard fails**

- Any `TODO`
- Any line matching `^\s*→\s*\[\[`
- Bob-only frontmatter keys (`parent`, `type`, `summary`, `created`, `theme`, `root`, `status`, `done_tasks`)
- Wikipedia-style `Word[1]` / `[1]:` left unconverted
- Wikilinks remaining in the body (`[[…]]`, `![[…]]`)
- Description missing
- Slug not in the allowlist the Justfile check will assert

**Transforms**

- Replace Bob frontmatter with: `title`, `description` (from `summary` or an explicit field), `date` (publish day, passed in), `slug`, `categories`, `image`, `draft: false`. `links:` can point at `start/index.md`, `reference/tui/index.md`, and the GitHub repo, matching the July post's shape.
- Convert `SASE[1]` / `[1]:` to `[^1]` / `[^1]:`.
- Enable `footnotes` in `mkdocs.yml` in the same PR as the converter (Zensical-supported; no new plugin).
- Strip zettel arrows entirely.
- Rewrite vault image embeds to `docs/images/blog/…` paths; fail if a referenced image is missing.
- Rewrite internal doc links to repo-relative MkDocs links; fail on unknown targets.
- Emit `<!-- more -->` after the pride/stats lede so RSS stays an abstract.

**Pack outputs** (generated, not hand-edited in the repo)

- Absolute-link Markdown for DEV/Hashnode (site-relative `/start/` links would 404 on those hosts).
- HN title cropped of site name and superlatives.
- First comment that states what is novel, links Get started, and asks one concrete question.
- X thread: thesis, one screenshot/GIF from existing `docs/images/blog/` assets, canonical URL, repo URL.
- LinkedIn: 400–900 words, one worked example, link back.

**Justfile / CI edits that ship with the post, not before it blindly**

The converter can print the expected `docs-deploy-artifact-check` snippet. A human still lands:

- `test -f site/blog/posts/<new-slug>/index.html`
- directory count still `= 1`
- homepage href updated
- draft-slug loop unchanged
- `docs/_meta/url_contract.txt` keeps the old URL and adds the new one
- `docs/_redirects` (or `moves.yml` + `just fix`) for the three 301s
- `mkdocs-pdf.yml` drops the July include
- `docs/blog/index.md` rewritten as "the essay" rather than "the launch post plus more drafts coming"

Do **not** change that check to allow two live posts for this launch.

## Site prep that can land this week

These do not need a finished manuscript:

| Change | Why it is independent of dictation |
| --- | --- |
| `markdown_extensions: footnotes` | Spine already uses note markers; Zensical supports it |
| `tools/blog_from_contents` + fixture tests + `just blog-pack` | Compile step; fixtures can be a stripped sample, not the live vault |
| `## Syndication` stub in `sase_blog_contents.md` | Filled during the rewrite pass, not after |
| Cloudflare Web Analytics token in `mkdocs.yml` | Today we cannot measure readers; the beacon is already templated |
| GitHub repo topics (`ai-agents`, `coding-agents`, `devtools`, `cli`, `tui`, `python`, `open-source`) | 202606 launch checklist; currently `topics: []` |
| Post-specific 1200×627 card **or** reuse `sase_social_card.png` | Crawlers cache by URL; a new filename if the art changes (`just docs-social-card` comment) |
| Poll-issue Markdown templates | Conclusion already plans `type:poll`; bodies can be drafted as pack fixtures |
| Blog index / homepage copy as a prepared patch | Apply when the slug is known |

Human-only this week, not an agent: Cloudflare analytics token, GitHub topics, a DEV API key in the environment if you want the optional `curl`.

## What I would not build

- A `sase blog` / `sase publish` command, a command plugin, or anything in sase-core.
- MkDocs `hooks:`, `gen-files`, extra plugins, or a comments system. The portability contract is explicit.
- RSS-to-everywhere auto-posters. Use `feed_rss_created.xml` as the *signal* for humans and for DEV's optional importer, not as a firehose.
- A newsletter, Substack, Ghost, Medium, or Product Hunt surface for post #1.
- A second public essay (July or May drafts) on launch day.
- New demo tapes. Album-to-v1 already listed five reusable `docs/images/blog/` assets; record new ones only if a sentence in the manuscript needs a picture that does not exist.
- Putting the essay in the handbook PDF.

## Recommended solution

**Shape:** one new canonical essay, one local compile tool, one human-gated pack. Drop July. Do not accompany it.

**Slug:** `why-i-built-sase` (or another title-derived slug chosen at freeze). 301 the three historical paths onto it. Keep the blog at exactly one live post.

**This week (site prep PR, parallel with dictation)**

1. Enable `footnotes`.
2. Add `tools/blog_from_contents` with fail-closed fixture tests and `just blog-pack`.
3. Add a `## Syndication` section to the vault manuscript.
4. Fill the Cloudflare analytics token; add GitHub topics.
5. Draft the deploy-check / homepage / blog-index / PDF-exclusion / redirect patch against the chosen slug, and land it **with** the post, not as a second guessing game.

**When the manuscript is filled**

1. Run `just blog-pack`. If it refuses, fix the manuscript (leftover `TODO`, arrow, wikilink, or `[1]` marker). Do not hand-edit around the converter.
2. Read the generated `docs/blog/posts/<slug>.md` once, aloud. This is the last authorship gate. Agents may still re-derive `[b]` stats and terminology against HEAD.
3. Land. Wait for `docs-deploy` and for `https://sase.sh/blog/posts/<slug>/` plus a new item in `https://sase.sh/feed_rss_created.xml`.
4. Confirm OG with LinkedIn Post Inspector / an X card validator.
5. Submit the canonical URL to HN as a regular link. Paste the pack first comment. Stay in the thread.
6. Post the X thread and LinkedIn native from the pack.
7. Optional: DEV API as a draft with `canonical_url`; Hashnode paste; open the poll issues; link them from the conclusion if they were still placeholders.

**Definition of done for "mechanical"**

A filled, converter-clean `sase_blog_contents.md` plus `just blog-pack` plus one review plus one land produces a live canonical URL, a new RSS guid, legal frontmatter, footnotes that render, no vault syntax on sase.sh, and a folder of channel copy. The remaining minutes are you talking to people, which is the point of launching.

That is a smaller machine than "post to all mediums." It is the one this site, this CI gate, and this corpus can actually run.

## Sources

**Date:** 2026-12-04 · Independent research for swarm `research.7q.grk`. Shared input: `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`. Peer reports from this swarm were not read.

- **Live site and repo (this checkout, 2026-12-04):** `docs/blog/posts/*`, `docs/blog/index.md`, `docs/index.md`, `docs/_redirects`, `docs/_meta/url_contract.txt`, `docs/overrides/main.html`, `docs/overrides/partials/integrations/analytics/cloudflare.html`, `mkdocs.yml`, `mkdocs-pdf.yml`, `Justfile` `docs-check` / `docs-deploy-artifact-check`, `.github/workflows/docs-deploy.yml`, `tools/check_docs` (`BLOG_ONLY_KEYS`, `PLUGIN_ALLOWLIST`), `tools/render_docs_map`, `tools/render_applicability`, `docs/contribute/writing-docs.md`, `docs/contribute/development.md`, `docs/contribute/release-safety.md` (bead `sase-1m4`).
- **Live URLs:** `https://sase.sh/blog/`, `https://sase.sh/blog/posts/structured-agentic-software-engineering/`, `https://sase.sh/feed_rss_created.xml` (guid = July permalink, `pubDate` 2026-07-08).
- **Bob vault (read-only):** `sase_blog_contents.md`, `sase_blog.md`, `sase_pre_blog.md`, `sase_post_blog.md`, `sase_blog_blockers.md`.
- **GitHub:** `gh api repos/sase-org/sase` (6 stars, 0 topics, v0.18.1 latest, v0.19.0 draft).
- **X:** keyword search, no posts matching `sase.sh` / `sase-org/sase` / the July title.
- **Prior SASE research (audited reads):** `research:202605/sase_blog_series_publishing_sites.md`, `research:202606/sase_blog_launch_strategy_consolidated.md`, `research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`.
- **SASE memory (audited):** `sase_artifacts.md`, `docs_writing.md`, `obsidian.md`, `tools.md`, `cli_rules.md`; `roster:decisions`; `decisions:corpus-before-mechanism`, `decisions:plugin-commands`, `decisions:rust-core-required`, `decisions:global-install-is-human-only`, `decisions:readable-agents-md`.
- **External, current 2026:** [HN guidelines](https://news.ycombinator.com/newsguidelines.html), [Show HN guidelines](https://news.ycombinator.com/showhn.html) (blog posts off-topic), [mkdocs-rss-plugin](https://guts.github.io/mkdocs-rss-plugin/configuration/) (`page.canonical_url` as guid), [Zensical footnotes](https://zensical.org/docs/setup/extensions/python-markdown/), [DEV editor / Forem API](https://dev.to/p/editor_guide/), Hashnode API Pro gate (2026-05-13; `originalArticleURL`), Google canonical URL guidance.
- **Figures:** Mermaid CLI `@mermaid-js/mermaid-cli@12.0.0`; `figure_pipeline.svg` 626.5×818 px, fit 100%; `figure_july_url.svg` 553.5×544 px, fit 100%.
