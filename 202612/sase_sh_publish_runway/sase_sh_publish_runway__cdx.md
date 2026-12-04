# Preparing sase.sh for an authored launch essay and repeatable publication

Independent research by **cdx** · 2026-12-04

## Decision in brief

Prepare a small, rehearsed publication path around the existing site. Keep MkDocs and Cloudflare for this launch; publish one author-approved essay on sase.sh; produce portable Markdown, article-only HTML, images, and a channel checklist from the same approved content. Automate preparation and verification. Use explicit, channel-specific publication steps, including manual steps where required.

**Replace the July essay.** Your current instruction overrides the supplied report's recommendation to keep it. Prefer a new descriptive URL and a permanent redirect from the retired URL, without retaining a public archive of the old article. This is link maintenance, not a requirement to keep July's content.

The idea is good if preparation removes known friction while you write. It becomes counterproductive if “all mediums” expands into a CMS migration, general Obsidian exporter, or autonomous social-publishing service before the manuscript exists.

## Scope, evidence, and confidence

I read the explicitly supplied context through `sase artifact read research:202612/sase_blog_from_album_to_v1/sase_blog_from_album_to_v1.md`, inspected the current SASE checkout, inspected bob-cli's existing prose commands, and checked primary platform documentation. I did not inspect any report, transcript, or findings from the other researchers in this swarm. The supplied prior consolidation is shared input, not an independently reverified behavioral study.

The SASE checkout examined was `25d7ede23fe53bb568283b7fb90f8b758c9ac304`; bob-cli was `2c83b5b72434ecbbb32d4a79836136c37ec5a11d`. Read-only requests confirmed the deployed essay's metadata and RSS entries on December 4. No website, manuscript, account, or publishing configuration was changed.

I did **not** read the live Bob manuscript: `sase repo open bob` did not resolve a registered repository, and I did not bypass the repository-access rule. Claims about its current scaffolding come from your supplied context. That is sufficient to recommend the architecture, but the implementation should inspect the actual manuscript before fixing its conversion rules.

“All mediums” is not enumerated in the request or supplied context. The channel matrix below is a proposed menu, not a claim about your accounts or chosen audience. Literal Medium, DEV, HN, social networks, PDF, and audio are distinct optional destinations. This report does not require adopting all of them.

Confidence is high in the site findings and the recommendation to reuse the stack; medium in the exact conversion scope until the current manuscript and channel shortlist are inspected.

## What already exists—and what would break

| Finding | Evidence | Consequence |
| --- | --- | --- |
| The site already has a blog, RSS, canonical URLs, Open Graph/Twitter metadata, a social card, and deployment automation. | `mkdocs.yml`, `docs/overrides/main.html`, `wrangler.jsonc`, `.github/workflows/docs-deploy.yml`; deployed HTML. | Build on this. A separate blog framework buys little for the upcoming essay. |
| There is one published July essay and nine `draft: true` posts. | `docs/blog/posts/`; deployed creation feed contains one entry. | Replace the active essay; keep the other drafts excluded unless deliberately selected. Their editorial future need not block launch. |
| Deployment verifies the July filename and exactly one generated post directory. | `Justfile`, `docs-deploy-artifact-check`, around lines 1161–1174. | A new slug or a second post fails deployment until these assumptions change. Do not merely delete the checks. |
| July is also hard-coded into the handbook. | `mkdocs-pdf.yml:12`; `tools/curate_docs_pdf_nav` defines `LAUNCH_ESSAY` and appends it to PDF navigation. | Deleting the Markdown alone can break the PDF build, which precedes deployment. |
| The homepage, blog introduction, URL contract, and two older redirects point to July. | `docs/index.md:151`, `docs/blog/index.md`, `docs/_meta/url_contract.txt`, `docs/_redirects`. | Replace all these references as one coherent cutover. |
| Footnotes are not enabled. | `mkdocs.yml` extension list. | A strict build is not proof that the manuscript's footnotes render as footnotes. Add the extension and inspect rendered output. |
| A future publication date is not an embargo. | The blog configuration does not enable `draft_if_future_date`; the installed plugin defaults it to false. | Keep `draft: true` until release. A date field alone must never publish or suppress the essay. |
| Post-deployment verification currently targets the handbook PDF. | `.github/workflows/docs-deploy.yml`, “Smoke deployed PDF.” | Add article, feed, image, and redirect checks after deployment. A green PDF fetch does not prove that the new essay is live. |
| Dependency installation uses ranges at build time. | `Justfile` installs Material `>=9.7,<10`, RSS `>=1.18,<2`, redirects `>=1.2,<2`. | Rehearsal and publication can resolve different dependencies. Record or constrain the tested docs environment. |

These are repository-specific integration points, not speculative demands for a more elaborate platform. Stable source references: [site configuration](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/mkdocs.yml), [build recipes](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/Justfile), [deployment workflow](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/.github/workflows/docs-deploy.yml), and [PDF navigation builder](https://github.com/sase-org/sase/blob/25d7ede23fe53bb568283b7fb90f8b758c9ac304/tools/curate_docs_pdf_nav).

### RSS reveals a subtle identity problem

The live creation feed gives July's article the GUID `https://sase.sh/blog/posts/structured-agentic-software-engineering/` and publication date July 8. The updated-content feed gives the same GUID a December 4 timestamp. Local generated output had the same July creation date but a November 4 update timestamp. The configuration uses `use_git: false` and only specifies `as_creation: date`; the RSS plugin documents a build-date fallback when no applicable date is provided. This supports fixing article-level update dates rather than treating site rebuilds as editorial updates. [Creation feed](https://sase.sh/feed_rss_created.xml), [updated feed](https://sase.sh/feed_rss_updated.xml), [RSS configuration](https://guts.github.io/mkdocs-rss-plugin/configuration/).

A new essay at the same URL would reuse that feed identity. Some readers may treat it as an edit rather than a new item; social preview caches can also retain old content. A new slug avoids these ambiguities. This is a recommendation about predictable behavior, not a claim that July has a valuable audience.

### Existing prose tooling is not a website exporter

bob-cli's `prose` commands format, inspect, extract, and inline authored sections. “Extract” moves a section into a separate vault prose note; it does not export a public article. Reusing it as a publishing command would be a category error. Its word-preservation principle is useful, but the site still needs a small assembly/conversion step. [bob-cli prose documentation](https://github.com/bobs-org/bob-cli/blob/2c83b5b72434ecbbb32d4a79836136c37ec5a11d/docs/prose.md).

## Critique and explicit requirement adjustments

**1. Replace “all mediums” with a finite launch target list.** Default to sase.sh plus RSS, one developer discussion destination, and at most one full-text syndication destination. Additional targets can use the same package later. This changes the requirement deliberately: an unbounded destination list cannot have a meaningful completion test.

**2. Replace “one-click publishing everywhere” with “one preparation step, a verified site release, then a short dispatch checklist.”** Mechanical should mean no improvising URLs, formats, images, or copy at launch—not necessarily zero clicks. Platform constraints below make fully automatic publication both brittle and, for HN, expressly disallowed.

**3. Replace the earlier keep-July requirement with retirement.** Remove its public content at cutover. Git history already preserves old work; there is no need for a public memorial, explanatory banner, or SEO migration project. Redirect its URL to the new essay and update older aliases directly to the new destination.

**4. Keep authorship separate from packaging.** The supplied context identifies the July ghost-draft and excessive scaffolding as failures. Preserve your sentences, examples, and judgments. Agents may convert syntax, check facts, identify broken links, and assemble outputs. They should not silently rewrite the article or generate a promotional voice for each destination.

**5. Bound site preparation by a demonstrable rehearsal.** Done means a representative sample can pass the whole preparation path, render correctly, and produce the selected outputs. It does not mean the homepage, docs taxonomy, onboarding, product feature set, and marketing strategy are perfected. Treat one or two focused implementation days as an initial planning budget, not a factual estimate or a reason to block writing.

**6. Treat the essay as an editorial release, not a declaration that SASE the product is version 1.0.** The supplied report's “v1” is a first publishable draft. An honest account of unfinished software can be valuable without attaching a new product release or broader feature-completion gate.

**7. Keep the handbook distinct from the essay.** My preference is to stop automatically inserting a personal launch essay into the getting-started handbook. Preserve the handbook and its existing checks. Offer a separate article PDF only if you actually want that medium. This is an optional scope adjustment, not a reason to redesign the PDF pipeline before launch.

The project decision `decisions:corpus-before-mechanism` formally governs memory retrieval, not publishing. Its rationale is a useful analogy here: do not grow a generalized mechanism before concrete content demonstrates the need. It does not prohibit a bounded converter for this real manuscript. `decisions:rust-core-required` still applies if this work grows into reusable SASE domain behavior; local site assembly should remain presentation/build glue rather than becoming a new Python publishing subsystem in SASE.

## Architecture choices

| Option | What it solves | Cost or limitation | Verdict |
| --- | --- | --- | --- |
| Existing MkDocs site + small publication package | Current deployment, familiar Markdown, canonical article, repeatable exports | Requires fixing the identified couplings and validating target formats | **Recommended for this launch.** |
| Hand-copy into each destination | Fastest start for one or two channels | Drift, forgotten metadata, repeated image/link repair | Acceptable fallback; retain the shared checklist and approved source snapshot. |
| New Astro/Hugo/Zensical site or separate blog | More design freedom or a maintained generator | Migration, URL and template parity, PDF/plugin integration, new deployment work | Evaluate separately; do not put it on the essay's critical path. |
| Ghost, WordPress, or another publishing CMS | Helpful when editorial teams, subscriptions, and frequent newsletters become real needs | New service, data model, accounts, and source-of-truth questions | No demonstrated need in this request. |
| General API syndication service | Can reduce repeated work across frequent releases | Credentials, API access, retries, duplicate prevention, unsupported platforms | Too much infrastructure for this launch; consider after repeated publications reveal specific toil. |

There is a real maintenance issue to track: Material's current upstream changelog says feature development has ended and critical maintenance runs through **May 5, 2027**. The examined local environment uses Material 9.7.7, whereas the fetched changelog lists newer maintenance releases. That argues for validating and recording supported dependencies now, and reassessing migration separately—not ignoring maintenance, but not converting this manuscript project into a site migration. [Material changelog](https://squidfunk.github.io/mkdocs-material/changelog/).

## The smallest useful publication package

Keep Bob as the editorial source. The repository contains the normalized, approved public snapshot. CI builds that snapshot; it must not read `~/bob`, a synced private vault, or an author's current working buffer.

A local preparation command accepts the exact manuscript, an explicit asset list, and a short release configuration. It produces:

- The MkDocs post, with title, description, slug, author, explicit dates, draft status, image metadata, and an intentional excerpt break.
- Portable Markdown with public absolute asset and documentation URLs.
- Article-only HTML for import/copy workflows, excluding navigation, site chrome, and private annotations.
- The referenced media, with stable filenames, captions, and alt text; one reusable share card is sufficient.
- A small release manifest recording the source hash, output hashes, canonical URL, and selected destinations.
- A checklist with destination-specific manual steps and fields for returned publication URLs/IDs.

Use one ordinary YAML/JSON file and a few commands or existing build recipes. A database, plugin ecosystem, queue, background sync, or bidirectional CMS integration is unnecessary. Command names such as `prepare`, `preview`, and `verify-live` are illustrative interfaces, not existing SASE commands.

A compact release configuration might contain:

```yaml
slug: why-i-built-sase # provisional example; freeze after the title is settled
canonical_url: https://sase.sh/blog/posts/why-i-built-sase/
source_sha256: <approved-manuscript-hash>
author: Bryan Bugyi
published_at: <actual-release-date>
updated_at: <actual-editorial-update-date>
channels:
  - website
  - rss
  - hacker_news
  # Add Medium or DEV only if selected.
```

The configuration is packaging metadata, not a requirement to alter Bob's note schema. Keep internal source paths and private research links out of the public generated files. Use a fixed destination folder under the existing docs tree; public URLs must not depend on an ephemeral workspace or the current date at build time.

After publication, corrections still originate in the authored source and are re-exported. If a repository hotfix is necessary, reconcile it back before the next import. Refuse to overwrite a generated article with unreviewed local edits; do not pretend two editable copies can remain synchronized without a rule.

### Conversion should refuse ambiguity, not silently delete it

Start from the actual syntax in the manuscript. Use parser-aware transformations or established rendering tools with narrow adapters; do not attempt to convert arbitrary Obsidian Markdown with global regular-expression substitutions.

| Input concern | Required behavior |
| --- | --- |
| Vault-only YAML, scaffold markers, album references | Remove only recognized non-public structures; show what was removed. Unknown cases stop preparation with locations. |
| `[[note\|label]]`, heading links, block links | Map explicitly to a public URL/anchor or require the author to resolve it. Do not publish vault paths or quietly discard prose links. |
| `![[image]]` or note embeds | Copy only explicitly selected public media. Resolve note embeds deliberately; never recursively export the vault. |
| Heading numbering and anchors | Make a single documented choice; preserve intended fragment targets. Do not strip a meaningful number from a title. |
| Footnotes | Support proper `[^label]` references and definitions; resolve pseudo-footnotes deliberately. Verify backlinks and their cross-post fallback. |
| Callouts, details blocks, tables, videos | Preserve semantics on the website. Use an agreed portable fallback for unsupported targets—e.g. visible paragraph or poster/link—rather than losing content. |
| Code examples | Preserve their bytes and literal syntax; a code block containing `[[...]]` is not a vault link. |
| `TODO`, `[VERIFY: ...]`, missing media | Report unresolved items in authored content, with code/example exceptions. No silent “cleanup” into a publishable-looking article. |

Build a single realistic sample containing these cases before you finish writing. Verify idempotent preparation, no omitted paragraphs, intact code, and understandable differences between variants. A text-preservation check should account for explicitly permitted markup transformations; a source hash alone cannot prove that conversion preserved meaning.

Material documents the `footnotes` extension and draft handling directly. Configure those existing capabilities rather than adding a custom footnote renderer or date scheduler. [Footnotes](https://squidfunk.github.io/mkdocs-material/reference/footnotes/), [blog draft controls](https://squidfunk.github.io/mkdocs-material/plugins/blog/#drafts).

## Site changes worth doing before the manuscript is finished

1. **Make article identity explicit.** Set up the new post as a draft, with a provisional slug frozen before external links are created. Replace the hard-coded July checks with a small declared published-post set or a check against intended publication metadata. An accidental second draft must fail verification; a deliberate second published article must not require changing a magic directory count.

2. **Retire July coherently.** At release, remove the old source from the public build, update homepage/blog links, and add a direct 301 to the new URL. Update the two existing aliases to avoid chains. Preserve the old URL in the contract as a redirect, not as a requirement to keep the old HTML. Do not migrate old section anchors wholesale unless a known link needs one. Cloudflare supports these redirects in the static asset `_redirects` file. [Cloudflare redirects](https://developers.cloudflare.com/workers/static-assets/redirects/).

3. **Remove or update handbook coupling.** If adopting the separate-handbook recommendation, remove both the PDF inclusion exception and the navigation append. Otherwise point both to the new essay and verify its PDF rendering. Either choice must be explicit; neither can be solved by changing the blog source alone.

4. **Prepare a reading-friendly article page.** Keep the site's existing design. Check one mobile width and desktop, readable line length, heading navigation, byline/date, footnotes, captions, dark mode, and code overflow. Suppress unnecessary documentation navigation on the article if the preview shows it competing with the text. Keep the main argument visible; collapsible sections should contain optional detail only. No theme rewrite is justified.

5. **Make dates and previews honest.** Choose one documented publication/update schema and test it through Material, RSS, and Open Graph. Material supports structured `date.created`/`date.updated`; the current template prints `page.meta.date` directly, so changing to a mapping requires changing that template and RSS mappings together. Keep existing scalar-date posts compatible or normalize them. An unrelated build must not change an item's editorial timestamp.

6. **Check share metadata and media once.** The live July page already has a correct self-canonical, article type, title, description, image URL, and large-image Twitter card. Reuse that machinery. Add per-image alt/dimension handling where the new image needs it; the current template supplies those only for the default image. Use a new image filename when the graphic changes to avoid stale cached previews. Do not introduce a social-image generation service.

7. **Rehearse production exclusion and live checks.** Verify drafts are absent from generated HTML, search, sitemap, and feeds. Draft assets and files in a public Git repository are not private simply because a post is marked draft. Prefer local previews; hosted previews need a deliberate exposure policy. Record the deployed commit/package identity and verify it before distribution.

Do not split the entire docs/PDF deployment pipeline merely to reduce hypothetical latency. First run the prepared path. If handbook regeneration actually obstructs article releases, reuse a verified handbook artifact or separate that build as a later, measured improvement.

## What “all mediums” should mean operationally

| Destination | Suggested artifact and process | Launch role |
| --- | --- | --- |
| **sase.sh** | Full article, canonical URL, existing deployment; verify live output first. | Required; source of the public essay. |
| **RSS** | Generated feed with stable identity and truthful publication/update dates. | Required; already supported. |
| **Hacker News** | Original article URL and human-written title/comment; Bryan submits and participates manually. | Good candidate if the essay itself is interesting to that audience. |
| **Medium, if selected** | Import the live article; inspect layout and canonical URL; manually publish. Retain clean HTML as fallback. | Optional full-text copy. |
| **DEV, if selected** | Portable Markdown, public images, description, canonical URL. Start with a draft, inspect, then publish. | Optional full-text copy; API automation is possible later. |
| **Reddit / LinkedIn / X / Bluesky / other communities** | A short authored introduction suited to the specific community plus the canonical link; record URL after manual submission. | Optional announcement channels; choose actual audiences, not a universal broadcast list. |
| **Standalone PDF / email / audio** | Derive only selected editions from the approved article; separately inspect layout or listening/editing quality. | Optional media, not automatic requirements. A handbook PDF is not an article PDF; a private research podcast is not automatically a public launch channel. |

Three primary-source facts constrain the design:

- **HN is a human publication step.** Its guidelines explicitly forbid automated posting and generated text. A blog essay belongs in a regular submission; Show HN is for a thing people can try. If you later launch the usable software as Show HN, treat that as a distinct presentation with a working trial path. Do not generate a launch comment or reply bot. [HN guidelines](https://news.ycombinator.com/newsguidelines.html), [Show HN guidelines](https://news.ycombinator.com/showhn.html).
- **Medium is not a safe assumption for new API automation.** Its current help page says no new integration tokens or integrations; existing tokens continue working. Its supported import workflow adds a canonical link and derives the original publication date. Confirm those results in the resulting draft, especially footnotes, code, captions, and images. No account access was tested here. [Medium API/importing](https://help.medium.com/hc/en-us/articles/213480228-API-Importing), [import workflow](https://help.medium.com/hc/en-us/articles/214550207-Importing-a-post-to-Medium), [canonical settings](https://help.medium.com/hc/en-us/articles/360033930293-Set-a-canonical-link).
- **DEV supports a real draft-and-update API.** Forem documents Markdown article bodies, `published`, `canonical_url`, image/description fields, and update-by-ID. If you use it, save the returned ID before retrying or publishing. After an ambiguous timeout, reconcile whether creation succeeded rather than blindly posting again. API support is an available option, not a reason to implement it for the first launch. [Forem API](https://developers.forem.com/api/v1).

Use canonical links on full-text copies where supported and visible attribution to sase.sh. Do not promise that canonical markup guarantees search-engine preference: Google specifically cautions that canonical links are not a reliable general solution for syndication duplication. If search ownership matters more than platform reach, publish a shorter adapted introduction pointing to the original instead. [Google's syndication guidance](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting#syndicated-content).

Publish the canonical site first, then distribute after it passes checks. A failure on one optional destination should leave the site published and that destination marked pending. Track status, URL/ID, timestamp, and content hash in the release record; do not rerun every successful channel when one fails. Account logins and an unpublished sample in the selected editor can be checked in advance without publicly announcing the essay.

## Acceptance criteria and launch-day sequence

Preparation is complete when a sample containing the actual manuscript's syntax produces the required outputs, and the following checks pass:

- The normalized article contains all intended prose and code, no unresolved private links or authoring placeholders, and working public media/anchors.
- A production build passes the existing docs, URL, PDF, and artifact checks after their deliberate updates. The sample remains unpublished.
- Draft sentinel content is absent from HTML, search, sitemap, and feeds. Preview and production settings cannot be confused.
- The chosen date format renders correctly in the byline, metadata, and feed. Rebuilding unchanged content does not alter article-level dates or IDs.
- The new URL self-canonicalizes, the retired URL redirects once to it, and home/blog links point directly to it.
- The selected cross-post editor has been rehearsed with a disposable **unpublished** sample. Unsupported elements have an agreed fallback.
- One record identifies the approved package and tracks the individual publication results. Preparation can be rerun safely without publishing anything.

When the manuscript is finished, the remaining sequence is finite:

1. Bryan approves the final prose, factual checks, title, description, images, canonical slug, and short destination-specific copy.
2. Run preparation from that exact source snapshot; inspect its diff and article preview. If prose changes, regenerate and reapprove the affected output.
3. Set the actual release date, remove the draft flag, and deploy through the existing release path with the July retirement changes.
4. Verify the deployed article content/package identity, canonical metadata, share image, feed entry, and old-URL redirect. A workflow completing is not enough if the public domain still serves older content.
5. Complete the selected import/submission steps, recording each resulting URL. HN remains a manual action; optional failures do not undo successful publication elsewhere.
6. Recheck any imported full-text copy and answer real reader questions in your own voice. Correct factual errors through the same source-and-export path.

Retain the prior deployment and approved article snapshot as recovery points. A website rollback does not retract social announcements, cached feeds, or imported copies; the checklist should distinguish fixing the site from editing each published destination. No multi-system “transaction” is promised.

## Recommended solution

**Keep the existing MkDocs/Cloudflare site and prepare one bounded, source-preserving publication package now. Replace July with the new authored essay at a fresh descriptive URL, redirect the retired URL, repair the hard-coded deploy/PDF references, enable and test the manuscript's syntax, and verify the live article before distribution.**

**Ship first on sase.sh plus RSS, then use a short manual checklist for a deliberately selected discussion channel and, if useful, one full-text syndication platform.** Make this rehearsal the end of preparation. Defer a new CMS, a site-generator migration, general vault export, and multi-platform publishing infrastructure until actual repeated publication demonstrates their value. The best result is that finishing your manuscript leaves a few predictable packaging and submission steps—not another engineering project between you and readers.
