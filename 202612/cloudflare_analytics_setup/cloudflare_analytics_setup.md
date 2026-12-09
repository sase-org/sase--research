# Cloudflare analytics for sase.sh: it's already on, so finish it in the dashboard

> **Research query:** Using `sase_blog_next_steps.md` as context, write a concise,
> step-by-step guide to what needs to happen to enable Cloudflare analytics for the
> SASE blog launch.

![Flowchart: a reader opens a sase.sh page. If they are an EU reader and the EU-excluding default is on, they are invisible (Step 2 fixes this). Otherwise Cloudflare's edge adds the beacon to the HTML. If the reader runs an ad blocker, they are invisible and there is no fix. Otherwise the beacon posts to /cdn-cgi/rum and the visit is counted.](fig_who_counts.png)

*Cloudflare already adds the analytics beacon to sase.sh pages. Two groups of readers
are still missing: EU readers, under Cloudflare's default setting, and readers with ad
blockers. One dashboard setting brings back the first group. Nothing brings back the
second.*

## Bottom line

- **Analytics is already running.** On Oct 15, 2025, Cloudflare started turning on Web
  Analytics by default for free-plan domains, and it adds the beacon at its edge. On
  Dec 9, a browser-style request to sase.sh came back with Cloudflare's beacon in the
  page. The "paste the token" task (`^enable-cloudflare-analytics`) was based on the
  belief that nothing was collecting data. That belief was wrong.
- **Don't paste the token.** Cloudflare allows only one beacon snippet per page.
  Turning on the repo's own snippet on top of the automatic one would load two.
- **What's left takes about 10 minutes in the dashboard, with no code change.** Find the
  sase.sh site, switch the default from "excluding EU" to **Enable**, and confirm that
  your own visit shows up. Then close the task.
- **Treat the numbers as a minimum.** Ad blockers stop the beacon, and Hacker News
  readers likely use them more than most.

## What I checked (Dec 9)

| Check | Result | What it means |
| --- | --- | --- |
| sase.sh nameservers | `*.ns.cloudflare.com` | The zone is on Cloudflare, so automatic setup applies |
| How the site is served | `sase` Worker with static assets (`wrangler.jsonc`, `docs-deploy.yml`) | Not Pages, so Pages' one-click "Metrics → Enable" doesn't apply |
| `mkdocs.yml:468-470` | `provider: cloudflare`, `token: ""` | The repo's snippet (`docs/overrides/partials/integrations/analytics/cloudflare.html`) stays off while the token is empty |
| Live HTML, browser-style request | Cloudflare beacon present, with an `integrity` hash | Automatic injection is working |
| Live HTML, plain `curl` (`Accept: */*`) | No beacon | That's why a quick terminal check makes analytics look off |
| `Cache-Control` | `public, max-age=0, must-revalidate` | No `no-transform`, which would block injection |
| Content-Security-Policy | None set | Nothing needs allow-listing |
| `just blog-verify-live`'s request | Gets the beacon | Its `analytics-beacon` check will pass on launch day |

## The steps

### Step 1: Find sase.sh in Web Analytics (2 min)

1. Open the Cloudflare dashboard's **Web Analytics** page:
   <https://dash.cloudflare.com/?to=/:account/web-analytics>.
2. Look for a **sase.sh** site card. If it's there, automatic setup is on, so go to
   Step 2.
3. If it's missing, select **Add a site**, choose `sase.sh` from the **hostname
   drop-down**, and select **Done**.
   - Don't type the hostname into the **Set up hostname** box. That is the flow for
     sites not on Cloudflare, and it hands you a snippet to install yourself.

### Step 2: Count EU readers too (1 min)

On the sase.sh card, select **Manage site**. You'll see one of these settings:

| Setting | What it does |
| --- | --- |
| **Enable** | Adds the beacon for every reader. **Pick this one.** |
| Enable, excluding visitor data in the EU (EEA, GB, CH) | The default since Oct 2025. No beacon for EU, UK, or Swiss readers |
| Enable with JS Snippet installation | No automatic beacon; you install the snippet yourself |
| Disable | Off |

Select **Enable**, then **Update**.

- **Why:** a launch on Hacker News reaches many European readers. Under the default,
  none of them would show up.
- **Privacy:** Cloudflare says the beacon uses no cookies or localStorage and does not
  fingerprint visitors. Cloudflare doesn't explain why it excludes the EU by default.
  If you'd rather stay conservative, keep the default and read every number as
  "non-EU readers".

### Step 3: Prove it works (3 min)

1. **Browser:** open <https://sase.sh/> in a window with no ad blocker. In DevTools,
   open **Network** and filter on `rum`. You should see a `POST` to `/cdn-cgi/rum` that
   succeeds.
2. **Terminal (optional):** this should print `1`.

   ```bash
   curl -s -H 'Accept: text/html' https://sase.sh/ | grep -c cloudflareinsights
   ```

   Without the `Accept` header, Cloudflare skips injection and the command prints `0`.
   That doesn't mean anything is broken.
3. **Dashboard:** after a few minutes, your page view shows up under sase.sh.

**Done when** the dashboard shows your visit. Then close `^enable-cloudflare-analytics`.

### Step 4: Leave the repo alone

Keep `token: ""` in `mkdocs.yml`. With an empty token the repo adds nothing, so each
page carries exactly one beacon. The figure below covers the only case where pasting
the token makes sense.

![Decision flowchart titled "Automatic setup is live. Should you also paste the token?" If you don't need the tag in source code (recommended), keep the token empty with no repo change. If you do, switch the site's mode to manual snippet first, then paste the token and push to master. Pasting the token without switching the mode gives two beacons per page.](fig_token.png)

*The token is only useful once the site is switched to "Enable with JS Snippet
installation". Paste it before switching, and every page loads two beacons.*

| | Automatic (recommended) | Manual snippet |
| --- | --- | --- |
| What you do | One dashboard setting | Switch the mode, copy the token from **Manage site**, paste it into `mkdocs.yml`, push to `master` (the deploy takes about 2–3 min) |
| Who adds the tag | Cloudflare's edge, with an integrity hash | `docs/overrides/.../cloudflare.html` |
| Where data is sent | `sase.sh/cdn-cgi/rum`, the same site | `cloudflareinsights.com/cdn-cgi/rum` |
| Ad blockers | Blocked | Blocked |

The token isn't secret either way, since it appears in the page's HTML.

*Optional follow-up, a one-line agent task:* add a comment above `token: ""` explaining
that Cloudflare injects the beacon automatically. Otherwise a future agent may "fix"
the empty token.

### Step 5: Read it on launch day (Jan 12)

- **Look now for a baseline.** The automatic beacon may have been counting non-EU docs
  traffic for months. Note what a normal week looks like before Jan 12.
- **Filter by path** to isolate the essay, and use **Referer** to see where readers came
  from, such as `news.ycombinator.com`, LinkedIn, or Reddit.
  - Cloudflare doesn't record query strings, so UTM tags won't show up. The referer is
    your only signal for which channel a reader came from.
- **Know the two counts.**
  - A **visit** is an arrival from another site or a direct link.
  - **Page views** also include clicks within sase.sh.
- **Record exact numbers within 7 days.** Cloudflare keeps full-detail data for only 7
  days and keeps about 10% of it after that. Data older than six months can't be viewed
  at all. Screenshot the launch week by **Jan 19**.
- **Remember it's a minimum.** Ad blockers such as Brave, DuckDuckGo, and Adblock Plus
  stop the beacon. For an upper bound, the zone's HTTP traffic analytics count every
  request on the server side, bots included.

## Sources

- Cloudflare, [Web Analytics: Get started](https://developers.cloudflare.com/web-analytics/get-started/):
  the proxied-site flow, the four **Manage site** settings, the `no-transform`
  caveat, and the Pages-only Metrics toggle.
- Cloudflare, [Web Analytics FAQ](https://developers.cloudflare.com/web-analytics/faq/):
  one snippet per page, automatic vs. manual reporting endpoints, ad-blocker blocking,
  CSP entries, and retention (7 days unsampled, about 10% after, six months total).
- Cloudflare, [High-level metrics](https://developers.cloudflare.com/web-analytics/data-metrics/high-level-metrics/)
  and [Dimensions](https://developers.cloudflare.com/web-analytics/data-metrics/dimensions/):
  how visits and page views are defined, and that query strings aren't logged.
- Cloudflare blog, [The RUM Diaries: enabling Web Analytics by default](https://blog.cloudflare.com/the-rum-diaries-enabling-web-analytics-by-default):
  on-by-default for free domains from Oct 15, 2025, with EU visitors excluded.
- Cloudflare blog, [Free, privacy-first analytics for a better web](https://blog.cloudflare.com/privacy-first-web-analytics):
  no cookies, no localStorage, no fingerprinting.
- Repo state at `sase` HEAD `9a56a1fe21`: `mkdocs.yml`, `wrangler.jsonc`,
  `.github/workflows/docs-deploy.yml`, `docs/_headers`, the analytics partial, and
  `tools/blog_verify_live`.
- Live probes of `https://sase.sh/` on 2026-12-09: `dig NS`, response headers, and HTML
  fetched with `Accept: */*`, `Accept: text/html`, and the urllib request that
  `blog_verify_live` sends.
- Context: `research:202612/sase_blog_next_steps/sase_blog_next_steps.md` (Step 1 and the
  "Analytics ⚠️" row) and `research:202612/sase_sh_publish_runway/sase_sh_publish_runway.md`
  (item A6).

Figures were rendered with Mermaid CLI 12.0.0 using the research-PDF configuration. Both
fit at 98% or better.
