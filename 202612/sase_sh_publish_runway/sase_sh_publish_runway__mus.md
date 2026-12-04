# Prepping sase.sh for mechanical blog posting (and retiring the July post)

> **Research query:** I have no intention of keeping the July blog post (unannounced,
> likely zero human readers, not even fully read by the author). I want to prep
> `sase.sh` as best as possible so that once `~/bob/sase_blog_contents.md` is filled
> out, posting the blog post to all mediums is as mechanical as possible. Is this a
> good plan? What is the best implementation? See `sase_blog_from_album_to_v1.md`
> (in this repo's `202612/sase_blog_from_album_to_v1/` directory) for context.

**Bottom line:** Yes, do the prep, but keep it to a single bounded sitting and define
"all mediums" in tiers. The right shape is: **delete the July post (with a redirect),
add a one-post Obsidian-spine → `docs/blog/posts/` stager plus a `just` recipe, fix
two known `sase.sh` gaps (missing `footnotes` extension, stale deploy-artifact gate),
and make Tier 0 (`sase.sh` + RSS) fully mechanical while leaving mirrors semi-manual.**
Do not build a generic exporter, a newsletter stack, or a multi-platform auto-poster
before v1. The failure mode of this project is planning/tooling instead of writing
(fifteen-plus blog reports prove it); the prep earns its keep only if filling the spine
is the last human step before one command.

## 1. Verified state (re-checked 2026-12-04 in this checkout)

### 1.1 The canonical site is MkDocs Material on Cloudflare, not a greenfield choice

- `site_url: https://sase.sh/` in [mkdocs.yml](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/mkdocs.yml:3),
  deployed by [.github/workflows/docs-deploy.yml](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/.github/workflows/docs-deploy.yml)
  (`just docs-check` → `just docs-pdf-check` → `just docs-deploy-artifact-check` →
  `wrangler deploy` with [wrangler.jsonc](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/wrangler.jsonc) serving `site/`).
- Blog is the Material `blog` plugin (`post_url_format: "posts/{slug}"`,
  `archive: false`, `categories: false`) plus the `rss` plugin
  (`match_path: blog/posts/.*`, `use_git: false`, `date_from_meta: as_creation: date`)
  in [mkdocs.yml](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/mkdocs.yml:486-497).
  RSS dates therefore come from frontmatter `date:`, not git.
- `strict: true` (`use_directory_urls: true`) is on, so any bad link, missing image, or
  bad frontmatter fails the build — the mechanical pipeline gets strictness for free.
- Social cards are wired: [docs/overrides/main.html](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/docs/overrides/main.html)
  emits `og:*`/`twitter:*` from page meta with fallback
  `images/sase_social_card.png`; [Justfile](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/Justfile)
  `docs-social-card` renders the 1200×627 card and warns that visual changes need a new
  filename (crawler caching).
- Docs contract is enforced by [tools/check_docs](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/tools/check_docs)
  per [docs/contribute/writing-docs.md](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/docs/contribute/writing-docs.md):
  `blog/` needs `title` + `description` presence only (no 160-char cap, no word budget),
  unknown frontmatter keys fail, only `search/redirects/blog/rss` plugins allowed
  (plus `exporter` in the PDF config). Markdown extensions are not plugin-gated.
- PDF handbook (`just docs-pdf-check`, `tools/curate_docs_pdf_nav`,
  `tools/postprocess_docs_pdf`, `tools/validate_docs_pdf`) exists but the blog post is
  not necessarily handbook material — leave it out of the PDF nav unless Bryan says so.

### 1.2 The July post is the only live post; the gate pins that fact

- [docs/blog/posts/structured-agentic-software-engineering.md](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/docs/blog/posts/structured-agentic-software-engineering.md)
  (`date: 2026-07-08`, no `draft:`) is the only non-draft post. Nine May posts
  (`why-coding-agents-need-orchestration`, `macros-in-depth`, `axe-background-daemon`,
  `beads-and-sdd`, `commit-workflows-plugins`, `changespecs-in-practice`,
  `telegram-mobile-agents`, `prompt-widget-and-nvim`, `whats-next-memory-mobile-web`)
  are `draft: true` and excluded from the site.
- [Justfile](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/Justfile)
  `docs-deploy-artifact-check` hard-codes this: exactly 1 directory under
  `site/blog/posts`, it must be `structured-agentic-software-engineering`, the May
  slugs must be absent, and `site/index.html` must link the July slug. **Any
  retire-the-July-post change must update this gate in the same commit or CI goes red.**
- [docs/blog/index.md](/home/bryan/.local/state/sase/workspaces/sase-org/sase/sase_15/docs/blog/index.md)
  "Start Here" points at the July post. No `src/`, `README.md`, or TUI widget grep hit
  references the July slug (only research notes do), so deletion has no code fallout —
  only docs/index/gate fallout.
- Two known content gaps carry over: (a) `mkdocs.yml` enables no `footnotes` extension
  (the spine uses `[1]`, `[a]`, `[b]` footnote markers — `cld`'s catch in the parent
  report is confirmed: `markdown_extensions` lists `abbr/admonition/attr_list/md_in_html/tables/toc/pymdownx.details/pymdownx.superfences/pymdownx.snippets`,
  no `footnotes`); (b) the spine is Obsidian-flavored (`[[wikilink]]`, `![[embed]]`,
  `→ [[card]]` stubs, 20 `TODO`s, `[VERIFY: …]`-style placeholders by convention)
  which `mkdocs build --strict` will either render literally or fail on.

### 1.3 The spine is the manuscript; the album is frozen context

- [~/bob/sase_blog_contents.md](/home/bryan/bob/sase_blog_contents.md): prose note
  (`type: [[prose]]`), ~620 words, 20 `TODO`s, links 61 of 65 album cards. Missing links:
  `agent_hijack`, `alternations`, `mentors`, `the_wait_directive` (all Dec-4 additions).
  Footnote `[b]` pins commit/line counts to re-derive on publish day
  (last measured 2026-12-04: 17345 sase + 1798 sase-core commits; 3438821 Python +
  716778 Rust lines).
- `~/bob/sase_blog_zettel/` (65 records, all `status: seed`) and
  `~/bob/sase_blog.md` / `~/bob/sase_pre_blog.md` (20 blocked tasks, mostly product
  work) are context, not mechanism. The parent consolidation
  (`202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`) already resolved
  the writing plan: freeze the album, triage, dictate sections into the spine, slim the
  launch gate. **This report takes that as settled and answers only the publishing
  mechanism.**
- `bob prose` (`bob prose --help`: `list/outline/format/extract/inline`, Bryan owns
  section numbers) and `bob ref create` (Highlights/Album Reading Edition PDF) are the
  highest-velocity loops in this vault. The stager should assume the spine stays in
  Obsidian until publish day — no "author in `docs/` directly" requirement.

### 1.4 "All mediums" already has a researched answer — canonical-first

- Prior (unrelated, May) research in this repo —
  `202605/sase_blog_series_publishing_sites.md` and
  `202605/sase_blog_series_platform_decision_matrix.md` — converges on
  **canonical-first**: publish canonical on the owned site first, then mirror with
  `canonical_url` / original-URL back to it (Medium import tool, DEV `canonical_url`,
  Hashnode original URL). Recommended stack then: canonical + Hashnode + DEV + LinkedIn
  excerpt; Buttondown only if email becomes a goal; Medium/HN/Reddit/Lobsters/X/Bluesky
  as distribution, not archive.
- That advice still holds and bounds this task: each mirror needs a different edit
  (LinkedIn has no Markdown; Medium import rewrites code blocks; DEV needs its own
  frontmatter; Hashnode needs the original-URL field). **Fully automatic cross-posting
  to "all mediums" is not mechanical — it is a second project that silently re-edits the
  prose per platform.**

## 2. Critique: is this a good idea?

**Yes — prep the mechanism now, with three deletions from the implied scope.**

1. **Prepping `sase.sh` before the spine is done is the right split.** Mechanism work
   (converter, gate updates, redirect, checklist) and content work (filling the spine)
   touch different files, need different mindsets, and the former unblocks a one-command
   publish day. Doing it now also catches the two known build breaks (`footnotes`,
   wikilinks) while there is no deadline pressure.
2. **Retiring the July post is correct, and Bryan's read on readership is the deciding
   fact.** Unannounced, likely zero readers, unread even by the author: there is no SEO
   equity, no inbound-link equity (no `src/`/README/TUI links), and no reader promise to
   keep. Keeping it creates the worse problem the parent report names — two
   installation-heavy overviews that duplicate each other, with the new essay's own
   thesis ("SASE isn't ready; steal the ideas") undercut by a launch-style front door.
   One dissent exists in prior research (`first_post_authorship_gap__b` said the July
   post "shouldn't be deleted" as reference material); it is stale because the new
   essay supersedes that material and the author himself assigns it no value.
3. **But "to all mediums" as one mechanical step is over-scoped.** The mechanical part
   is Tier 0 (owned site + RSS + deploy). Mirrors are Tier 1 (same Markdown, per-site
   frontmatter/canonical field, still manual paste or two API calls). Social/distribution
   is Tier 2 (native excerpt rewritten for the feed, link-share only). Collapsing all
   three into "one command posts everywhere" either ships verbatim cross-posts that read
   poorly (LinkedIn) or hides per-platform edits inside automation that Bryan cannot
   review. Ship Tier 0 mechanical on day one; time-box Tier 1 to the same day; treat
   Tier 2 as a checklist, not code.

What I would not do: migrate off MkDocs (Astro/Hugo suggestions in the May research)
  for this post. The docs contract, `check_docs`, PDF handbook, Cloudflare Worker,
  redirects/stubs system, and URL-contract test all assume the current stack. A
  generator migration dwarfs a one-essay launch and re-opens every gate above.

## 3. Adjustments to the requirements (explicit)

- **A1 — Delete, don't keep, the July post — with a redirect, not a stub.** Add a
  `redirects.redirect_maps` entry from
  `blog/posts/structured-agentic-software-engineering/` to the new slug. Rationale: no
  equity to preserve, but a redirect is one line and covers stray bookmarks/caches.
  Do not keep the file, do not stub it, do not "accompany" it — Bryan already decided,
  and the essay-duplication cost is real.
- **A2 — Redefine "all mediums" as Tier 0/1/2 (above).** The acceptance bar for this
  prep is: Tier 0 is one command; Tier 1 is a pasted file plus two field settings; Tier
  2 is a short checklist with pre-written excerpt prompts. No auto-poster, no newsletter
  infrastructure, no podcast pipeline in v1 (the podcast idea was already cancelled in
  `sase_blog.md`).
- **A3 — Build a single-post stager, not a generic Obsidian→MkDocs exporter.** Input:
  `~/bob/sase_blog_contents.md` on publish day. Output: one
  `docs/blog/posts/<new-slug>.md` plus updated `docs/blog/index.md` link. A generic
  exporter invites schema/tooling work (the exact trap `decisions:corpus-before-mechanism`
  warns against); a stager has a fixed, testable contract (section 4).
- **A4 — Add the `footnotes` extension to `mkdocs.yml` instead of converting footnotes
  away.** One line under `markdown_extensions`; not plugin-gated by `check_docs`.
  The spine's `[1]`/`[a]`/`[b]` markers then build as-is, and publish-day stats
  re-derivation keeps its footnote home.
- **A5 — Leave the nine May `draft: true` posts alone.** They are excluded from the
  build, cost nothing, and are candidate homes for `later` cards. Deleting or
  publishing them is a separate Bryan decision and not a v1 gate.
- **A6 — Keep the new post out of the PDF handbook by default.** The handbook is a
  reference manual; a 4,000–6,000-word personal essay does not belong in
  `curate_docs_pdf_nav` unless Bryan explicitly wants it there.

## 4. Recommended solution

### 4.1 One bounded prep change (single sitting, no content work)

1. **Stager tool + recipe.** New `tools/blog_stage` (implementer must first read
   `tools.md` and `cli_rules.md` memory; check `lint_and_test.md` before finishing):
   - `--check ~/bob/sase_blog_contents.md --slug <new-slug> --write docs/blog/posts/<new-slug>.md`
     that **fails** on any remaining `TODO`, `→ [[unplaced]]` stub, `[[wikilink]]`,
     `![[embed]]`, `[VERIFY`, or unresolved `[b]`-style stat marker; converts surviving
     `[[label|text]]`/`[[label]]` to Markdown links (drop or map to `sase.sh` URLs —
     fail closed on unknown targets, never silently strip); carries fenced code and
     `pymdownx.details` blocks through untouched; emits blog frontmatter (`title`,
     `description`, `date` = publish day, `slug`, `categories`, `image` only if a
     post-specific image exists else the default social card, `links:` curated like the
     July post).
   - `just blog-stage slug=<new-slug>` wraps it; `just blog-publish slug=<new-slug>`
     runs `blog-stage --write` then `just docs-check docs-pdf-check
     docs-deploy-artifact-check` (the standard gate; PDF check stays green because the
     post is not in the PDF nav).
2. **`mkdocs.yml`: add `footnotes`.** Single-line extension addition; re-run
   `just docs-check` to prove the July-post corpus still builds.
3. **Retire the July post in the same prep branch:** delete
   `docs/blog/posts/structured-agentic-software-engineering.md`, add the redirect map
   old-slug → new-slug, repoint `docs/blog/index.md` "Start Here" at the new slug
   (placeholder slug until publish day is fine — the stager rewrites it), and update
   `docs-deploy-artifact-check` to assert the new slug exists with count `1` and the
   old slug + May drafts absent. This keeps `strict` + artifact gate green throughout.
4. **Publish-day stats + freshness checklist** (runs after the stager, all machine-checkable):
   re-derive commit/line counts into footnote `[b]`; verify terminology vs HEAD
   (Macros not xprompts, Patches not ChangeSpec, staged handoff + host adoption for
   gate/turn prose); confirm provider list and install path; confirm screenshots are
   existing `demos/` tapes or TUI-tooling captures, never hand-made.

### 4.2 Publish day (mechanical, in order)

1. Fill the spine; run `just blog-stage slug=<slug>` until `--check` passes.
2. `just blog-publish slug=<slug>` (strict build + URL contract + artifact gate).
3. Push to `master` → `docs-deploy` builds, verifies `site/blog/posts/<slug>/`,
   deploys to `sase.sh`. Confirm the live URL + RSS entry (`/feed_rss_created.xml`
   path per `rss` plugin defaults — verify once during prep) + social card unfurl.
4. Tier 1 mirrors (same afternoon, manual): DEV (`canonical_url` = new `sase.sh` URL),
   Hashnode (original URL = canonical). Tier 2 checklist: one LinkedIn-native excerpt
   (rewrite, not paste), link-shares to HN/Reddit/Lobsters/X only where the post has a
   concrete technical hook, per the May decision matrix. No automation beyond the
   stager.

### 4.3 What "done" looks like

- `just blog-publish` is green on a filled spine with zero hand-edits to `docs/`.
- `just docs-check` passes with `footnotes` on; old-slug URL 301s to the new post;
  `site/blog/posts/` contains exactly the new post; RSS shows it with the publish-day
  date; the nine May drafts remain excluded and untouched.
- Total new mechanism: one tool, one recipe, one `mkdocs.yml` line, one redirect line,
  gate/index updates. Anything larger (exporter, newsletter, auto-poster, generator
  migration) is explicitly deferred — and that deferral is the point.

## 5. Open decisions for Bryan (unchanged from parent, plus one)

1. New post slug (URL is forever; pick before prep so the redirect target is real).
2. Post-specific social image vs default `sase_social_card.png` (default is fine for v1).
3. Confirm the essay stays out of the PDF handbook (recommended: yes).
4. Confirm Tier 1 mirror list for day one (recommended: DEV + Hashnode only).

## 6. Sources

- **Live tree (this checkout):** `mkdocs.yml` (site/blog/rss/strict/redirects config),
  `Justfile` (`docs-check`, `docs-pdf-check`, `docs-deploy-artifact-check`,
  `docs-social-card`), `.github/workflows/docs-deploy.yml`, `wrangler.jsonc`,
  `tools/check_docs`, `docs/contribute/writing-docs.md`, `docs/overrides/main.html`,
  `docs/blog/index.md`, `docs/blog/posts/structured-agentic-software-engineering.md`
  + eight other `posts/*.md` (frontmatter/draft audit), `docs/_meta/budgets.yml`.
- **Vault (read-only):** `~/bob/sase_blog_contents.md`, `~/bob/sase_blog.md`,
  `~/bob/sase_pre_blog.md`, `~/bob/sase_blog_zettel/` listing.
- **Research sidecar (context + prior art, base files only — no peer `__cdx/__cld/__grk/__gem`
  reports opened):** `202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`
  (parent consolidation); `202605/sase_blog_series_publishing_sites.md` and
  `202605/sase_blog_series_platform_decision_matrix.md` (canonical-first model);
  `202608/directed_zettelkasten_first_post/*.md` and
  `202607/first_post_authorship_gap/*` (July-post history, treated as superseded).
- **Memory (audited):** `sase memory read docs_writing.md sase_artifacts.md`.

