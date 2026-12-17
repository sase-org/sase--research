# Subscription Audit & Cancellation Walkthrough

> **Research query:** Working on `~/bob/sase.md#^drop-grok-upgrade-goog` — recommend which subscriptions to cancel or downgrade, and walk through each cancellation/downgrade one at a time with exact steps and links.

_Research report · 2026-12-17 · evidence: `~/bob/subscriptions.md` (and 29 per-subscription records), `~/bob/cash.md`, `~/bob/sase.md`, billing receipts & renewal notices, live `sase usage` / `agy usage` / `sase agent search` (30–60d), `202612/research_swarm_model_impact.md`, `202612/google_ai_ultra_upgrade_and_gemini_lineup`, and live `apollo` disk/RAM/load telemetry._

---

## Bottom line

1. **You already completed the Google upgrade today (Dec 17, 2026):** You upgraded from **Google AI Pro ($19.99/mo)** to **Google AI Ultra 20x / 30 TB ($199.99/mo)** via Google Play (prorated $18.06 refund approved on the Dec 14 Pro renewal; next Ultra charge **Jan 17, 2027**). Before any cuts, that lifts your active subscription run-rate from **$1,274/mo ($15,293/yr)** to **$1,454/mo ($17,453/yr)** — and immediately creates **two direct overlaps** you should eliminate today (**YouTube Premium Individual $15.99/mo** and **Gemini API prepaid auto-reloads ~$10/mo**).
2. **Wave 1 (7 clear cuts & Ultra overlaps) saves ~$388.82/mo (~$4,666/yr) right away** — more than 2× offsetting the +$180/mo Google AI Ultra upgrade.
   - **Most urgent deadline (3 days):** Cancel **Muse Code ($50/mo)** by **Dec 20, 2026** (Meta Pay bills Dec 21 and requires ≥24 hours' notice).
   - **Next urgent deadline (~8 days):** Verify/cancel standalone **YouTube Premium ($15.99/mo)** before **~Dec 25** so you are not double-billed alongside the YouTube Premium Family benefit now included in Google AI Ultra. (Also decide on **Medium $5/mo** before **~Dec 20**.)
3. **Wave 2 (2 high-impact downgrades) is where the biggest remaining money sits — $340 to $460/mo ($4,086 to $5,526/yr):**
   - **DigitalOcean ($342.50/mo — your #1 expense):** Your "temporary" Sep 3 resize of `apollo` from `s-4vcpu-8gb-amd` ($56/mo) to `c-16` ($336/mo) is still running — **and live telemetry today shows `apollo`'s 200 GB root disk is 100% full (192G / 193G, only 1.3 GB free)** with ~21 GiB RAM active. Clean disk space first, then downsize to `s-8vcpu-16gb` ($96/mo, saves **$240/mo**) or migrate to a fresh `s-4vcpu-8gb-amd` ($56/mo, saves **$280/mo**).
   - **ChatGPT Pro 200 ($200/mo):** Codex is your most factually accurate research seat, so don't drop it blindly — but you used only **24% of your weekly quota** (76% remaining with 4 days left). Downgrading before **Jan 2, 2027** to **ChatGPT Pro 100 ($100/mo)** saves **$100/mo**, or **ChatGPT Plus ($20/mo)** saves **$180/mo** while keeping Codex CLI access.
4. **Three Bob ledger mysteries are now solved:**
   - **Dynalist ($50.12/yr) *is* Obsidian Sync yearly** (CA$66.40 billed via PayPal to Dynalist Inc.) — and Obsidian's built-in Sync core plugin is disabled (`"sync": false`; `~/bob` syncs via Git). Canceling it closes both `subscriptions/dynalist` and `cash.md`'s `Cancel Obsidian!` task.
   - **The unidentified `Apple.com/bill` singleton ($31.98/yr)** is **Highlights Pro (Annual)** via Apple App Store (renews **Jun 10, 2027**) — actively used for your Mac PDF annotation pipeline (`bob_highlights_sync`), so **Keep** and add it to `subscriptions/`.
   - **Wispr Flow** actually renewed **Nov 27, 2026** for **$120.00** ($144 list minus $24 balance) covering through **Nov 27, 2027**; cancel auto-renew now (and optionally ask support for a goodwill refund) if you no longer use it.

### Savings Scenarios

| Scenario | Monthly Spend | Annualized | Monthly Savings vs Today | Annual Savings vs Today |
|---|---:|---:|---:|---:|
| **Baseline before Dec 17 Google upgrade** (Pro $19.99) | $1,274.40 | $15,292.76 | — | — |
| **Current run-rate today** (Ultra $199.99, before cuts) | **$1,454.40** | **$17,452.76** | $0.00 | $0.00 |
| **After Wave 1 only** (7 immediate cuts & Ultra overlaps) | $1,065.58 | $12,786.96 | **-$388.82** | **-$4,665.80** |
| **+ Wave 2 Moderate** (`apollo` → `s-8vcpu-16gb` $96 + ChatGPT **Pro 100**) | $725.08 | $8,700.96 | **-$729.32** | **-$8,751.80** |
| **+ Wave 2 Lean** (`apollo` → `s-8vcpu-16gb` $96 + ChatGPT **Plus** $20) | **$645.08** | **$7,740.96** | **-$809.32** | **-$9,711.80** |
| **+ Wave 2 Aggressive** (`apollo` fresh `s-4vcpu-8gb-amd` $56 + ChatGPT **Plus**) | $605.08 | $7,260.96 | **-$849.32** | **-$10,191.80** |
| **+ Wave 3 Optional Review Pool** (if all 9 cut/optimized) | down to $499.63 | $5,995.54 | up to **-$954.77** | up to **-$11,457.22** |

---

## Master Decision Matrix (All 24 Active & Undecided Subscriptions)

*Note on run-rate normalization: Annual plans are divided by 12; 28-day plans (NYTimes) are multiplied by 13/12. Variable-pricing items use observed burn rather than single-charge catalog placeholders: **Gemini API** is ~$10/mo (two $20 reloads spaced 2 months apart vs Bob's $20/mo placeholder); **Twilio** is ~$2.15/mo (one $10.76 recharge in Jul 2026 vs Bob's provisional $10.76/mo); **GoDaddy** combines both domains (`sase.sh` $89.99/yr + `.com` $46.38/2yr = $113.18/yr); **Wispr Flow** uses its $144/yr standard renewal ($120 paid Nov 2026 after a $24 credit). Six already-cancelled records in `subscriptions.md` (GitHub Copilot, PIA, Reuters, The Farmer's Dog, Trade Coffee, XMind) show no recent charges and are omitted.*

| Step | Subscription | Current Cost | Monthly Equiv | Next Charge / Deadline | Billing Channel | Verdict |
|---|---|---:|---:|---|---|---|
| **Wave 1** | **Cancel & Fix Today (7 items · -$388.82/mo)** | | | | | |
| [1](#step-1-muse-code-power-usage-50mo) | **Muse Code (Power Usage)** | $50.00 / mo | $50.00 | **Dec 20** (bills Dec 21) | Meta Pay / Accounts Center | **Cancel urgently** |
| [2](#step-2-youtube-premium-individual-1599mo) | **YouTube Premium (Individual)** | $15.99 / mo | $15.99 | **~Dec 25** | YouTube / Google Play | **Verify / Cancel** (Ultra overlap) |
| [3](#step-3-grok--supergrok-heavy-300mo) | **Grok (SuperGrok Heavy)** | $300.00 / mo | $300.00 | **Jan 14, 2027** | Web / Stripe (`grok.com`) | **Cancel** (core goal) |
| [4](#step-4-gemini-api-auto-reload-10mo-actual) | **Gemini API (Cloud auto-reload)** | ~$20 / 2 mo | ~$10.00 | On <$5 balance | Google Cloud Billing | **Disable reload & claim Ultra $100/mo** |
| [5](#step-5-nytimes-audio-600--4-weeks) | **NYTimes Audio** | $6.00 / 4 wk | $6.50 | **Jan 5, 2027** | NYTimes Web | **Cancel** (already on `cash.md`) |
| [6](#step-6-obsidian-sync--dynalist-inc-5012yr) | **Obsidian Sync ("Dynalist Inc.")** | $50.12 / yr | $4.18 | **May 28, 2027** | PayPal + Obsidian | **Cancel** (Sync plugin is off) |
| [7](#step-7-twilio-215mo-burn--1076-auto-recharges) | **Twilio** | ~$10.76 recharge | ~$2.15 | Auto-recharge | Twilio Console | **Release number & stop billing** |
| **Wave 2** | **High-Impact Downgrades (2 items · -$340 to -$460/mo)** | | | | | |
| [8](#step-8-digitalocean-apollo-c-16-34250mo-total) | **DigitalOcean (`apollo` + `artemis`)** | $342.50 / mo | $342.50 | **Jan 1, 2027** (hourly) | DigitalOcean | **Clean disk + downsize `apollo`** |
| [9](#step-9-chatgpt-pro-200-200mo) | **ChatGPT (Pro 200)** | $200.00 / mo | $200.00 | **~Jan 2, 2027** | Web / Stripe (`chatgpt.com`) | **Downgrade to Pro 100 or Plus** |
| **Wave 3** | **Review, Optimize, or Cancel (9 items · up to -$105.45/mo)** | | | | | |
| [10](#step-10-wispr-flow-144yr--120-paid-nov-2026) | **Wispr Flow (Flow Pro)** | $144.00 / yr | $12.00 | **Nov 27, 2027** | Stripe (desktop app) | **Review** (just renewed; refund ask?) |
| [11](#step-11-godaddy-11318yr-across-two-domains) | **GoDaddy (`sase.sh` + `.com`)** | $113.18 / yr | $9.43 | **May 6, 2027** (`sase.sh`) | GoDaddy | **Transfer `sase.sh` → Porkbun (-$43/yr)** |
| [12](#step-12-medium-500mo) | **Medium** | $5.00 / mo | $5.00 | **~Dec 20, 2026** | Medium Web | **Likely cancel** (few recent reads) |
| [13](#step-13-spotify-premium-1385mo) | **Spotify Premium** | $13.85 / mo | $13.85 | **~Dec 23, 2026** | Spotify Web | **Review** (YouTube Music now free) |
| [14](#step-14-disney-hulu-bundle-premium-2345mo) | **Disney+, Hulu Bundle Premium** | $23.45 / mo | $23.45 | **~Dec 23, 2026** | Disney+ Web | **Review / Downgrade** (recent price hike) |
| [15](#step-15-audible-via-google-play-1705mo) | **Audible (US Premium Plus)** | $17.05 / mo | $17.05 | **Jan 3, 2027** | Google Play | **Review / Pause / Cancel** |
| [16](#step-16-readwise-11988yr) | **Readwise** | $119.88 / yr | $9.99 | **Jun 27, 2027** | Readwise Web | **Review before Jun 2027** |
| [17](#step-17-surfline-premium-14999yr) | **Surfline Premium** | $149.99 / yr | $12.50 | **Aug 31, 2027** | Surfline Web | **Review before Aug 2027** |
| [18](#step-18-dashpass-96yr) | **DashPass** | $96.00 / yr | $8.00 | Annual | DoorDash | **Keep** (pays for itself at current use) |
| **Wave 4** | **Keep (Core Infrastructure & Active Low-Cost · $411.81/mo)** | | | | | |
| [19](#wave-4-keep-6-subscriptions--41181mo) | **Google AI Ultra (30 TB / 20x)** | $199.99 / mo | $199.99 | Jan 17, 2027 | Google Play | **Keep** (upgraded today) |
| [19](#wave-4-keep-6-subscriptions--41181mo) | **Claude Ultra (Max 20x)** | $200.00 / mo | $200.00 | Jan 12, 2027 | Stripe (`claude.ai`) | **Keep** (100% weekly used; SASE core) |
| [19](#wave-4-keep-6-subscriptions--41181mo) | **reMarkable Connect** | $3.99 / mo | $3.99 | ~Jan 9, 2027 | reMarkable Web | **Keep** |
| [19](#wave-4-keep-6-subscriptions--41181mo) | **Highlights Pro** *(formerly Apple.com/bill)* | $31.98 / yr | $2.67 | Jun 10, 2027 | Apple App Store | **Keep** (active PDF annotation tool) |
| [19](#wave-4-keep-6-subscriptions--41181mo) | **Plex Remote Watch Pass** | $31.98 / yr | $2.67 | Oct 24, 2027 | Plex Web | **Keep** |
| [19](#wave-4-keep-6-subscriptions--41181mo) | **No-IP Enhanced DDNS** | $29.99 / yr | $2.50 | Dec 9, 2027 | No-IP Web | **Keep** (revisit if Tailscale replaces) |

---

## Wave 1: Cancel & Fix Today (7 Items · Saves ~$388.82/mo)

Work through Steps 1–7 in order. Steps 1 and 2 have imminent billing cutoffs in the next 3–8 days.

### Step 1: Muse Code Power Usage ($50/mo)

- **Urgency:** **HIGH — Cancel by Sunday, Dec 20, 2026.** Your Dec 6 Meta automatic payment reminder states the next $50 charge hits **Dec 21, 2026** and you must cancel **at least 24 hours before renewal** to stop payment.
- **Why cancel:** In `202612/research_swarm_model_impact.md`, Muse Spark ranked last on every measure (0.68× credit share, 31% claims overruled, decisive in only 1 of 30 judged swarms). Live `sase usage` shows only **11% weekly quota used** (89% left) and only 1 recorded `apollo` run in the past 30 days.
- **Direct link:** [Meta Accounts Center](https://accountscenter.meta.com) *(fallback if signed in via Facebook: [accountscenter.facebook.com](https://accountscenter.facebook.com) or [meta.com](https://www.meta.com))*
- **Steps:**
  1. Open [accountscenter.meta.com](https://accountscenter.meta.com) and sign into the Meta account billed via Meta Pay.
  2. Go to **Payments** → **Subscriptions** (or look for **Subscriptions** directly in the left sidebar of Accounts Center).
  3. Select **Muse Code Power Usage** ($50.00/month).
  4. Click **Manage subscription** → **Cancel subscription** and confirm.
  5. Verify the status shows cancellation effective at the end of the current cycle (Dec 20–21) with no further recurring payment.

### Step 2: YouTube Premium Individual ($15.99/mo)

- **Urgency:** **HIGH — Check before ~Dec 25, 2026** (last billed Nov 25).
- **Why cancel/verify:** Today's Google AI Ultra upgrade activated **YouTube Premium Family** on your Google account. However, Google's billing systems frequently do **not** automatically cancel or pause a pre-existing standalone YouTube Premium subscription, which can result in double-charging.
- **Direct links:**
  - [YouTube Paid Memberships](https://www.youtube.com/paid_memberships)
  - [Google Play Subscriptions](https://play.google.com/store/account/subscriptions)
- **Steps:**
  1. Open [youtube.com/paid_memberships](https://www.youtube.com/paid_memberships).
  2. Check whether you see **two** YouTube memberships (the new **YouTube Premium Family — managed by Google One** AND your older **$15.99/mo Individual** plan) or if the Individual plan was automatically paused/replaced.
  3. If the standalone **$15.99/mo Individual** plan still shows an upcoming renewal date (~Dec 25), click **Manage membership** → **Deactivate** → **Continue to cancel** (or if it redirects to Google Play, cancel the standalone YouTube Premium line at [play.google.com/store/account/subscriptions](https://play.google.com/store/account/subscriptions) — do **not** cancel Google AI Ultra!).
  4. **Bonus household tip:** Your YouTube receipt notes that only the **Google family manager** can share YouTube Premium Family with household members (`families.google.com`). If you want to share ad-free YouTube + YouTube Music with family members, confirm you are the family manager.

### Step 3: Grok / SuperGrok Heavy ($300/mo)

- **Urgency:** High dollar impact ($3,600/yr); renewed Dec 14, so you are already paid through **Jan 14, 2027**. Cancel today so you can't forget before Jan 14 — you keep access until the period ends.
- **Why cancel:** Core goal of `^drop-grok-upgrade-goog`. In `202612/research_swarm_model_impact.md`, Grok 4.6 was **never MVP** in 30 swarms, had **23% of claims overruled**, logged only **2 runs** in the last 30 days on `apollo`, and carries an unstable first-party billing probe in `sase usage`. Google AI Ultra 20x ($199.99/mo) replaces it at $100/mo less with far higher swarm impact.
- **Direct link:** [Grok Billing Settings](https://grok.com/?_s=billing) *(or [grok.com](https://grok.com) → Settings → Billing)*
- **Steps:**
  1. Open [grok.com/?_s=billing](https://grok.com/?_s=billing) and sign in.
  2. Click **Manage Subscription** (this opens the Stripe customer portal).
     - *Troubleshooting:* If the **Manage Subscription** button does nothing, ad-blockers or privacy extensions often block Stripe's redirect — open the link in an **Incognito / Private window** or another browser.
  3. Select **SuperGrok Heavy ($300/mo)** → **Cancel plan** and confirm.
  4. Confirm the portal shows access ending **Jan 14, 2027** with no upcoming charge.
  5. *(Fallback if locked out of the portal: email `support@x.ai` referencing your SuperGrok Heavy Stripe receipt to request manual cancellation.)*
  6. **SASE follow-up:** Once you finish `^gem-over-grok`, remove Grok from your default model pools (`astra_or_grok`, `opus_or_grok`) and `rsa` snippet in `~/.config/sase/sase.yml`.

### Step 4: Gemini API Prepaid Auto-Reload (~$10/mo actual · $20 per reload)

- **Why fix:** Your Google AI Ultra 20x plan includes **$100/month in Google Cloud / Gemini API credits** (accruing up to 12 months / $1,200). Promotional subscription credits are consumed **before** your prepaid cash deposit, which is 10× your recent Gemini API burn (two $20 reloads spaced 2 months apart: Oct 5 & Dec 7).
- **Direct links:**
  - [Google AI Studio](https://aistudio.google.com) *(claim monthly Google AI subscription credits)*
  - [Google Cloud Billing Console](https://console.cloud.google.com/billing) *(manage/disable prepaid auto-reload)*
- **Steps:**
  1. Open [aistudio.google.com](https://aistudio.google.com) signed into your Google AI Ultra account.
  2. Select your API project / billing prompt and click **Claim monthly credits** → **Redeem and Continue** to link your Google AI Ultra monthly $100 credit grant to your Cloud billing account.
  3. Open [console.cloud.google.com/billing](https://console.cloud.google.com/billing), select the billing account linked to your Gemini API project, and go to **Payment settings** (or **Account management**).
  4. Locate **Auto-reload / Automatic payments** (currently set to reload $20 below a $5 balance, capped at $40/mo) and **turn off auto-reload** so your card isn't charged while you have $100/mo in subscription credits.
  5. **Important caution:** Do **not** click "Disable billing" on the project — leave billing linked with your existing >$0 prepaid cash balance intact, because Google requires an active paid billing account for the promotional $100/mo credits to apply.

### Step 5: NYTimes Audio ($6.00 every 4 weeks = $78/yr)

- **Why cancel:** Already flagged `- [ ] Cancel NYTimes` in `~/bob/cash.md#^subscriptions-cancel`. Last billed Dec 8; next 28-day charge lands **Jan 5, 2027**.
- **Direct link:** [NYTimes Account Settings](https://www.nytimes.com/account) *(also accessible at `https://myaccount.nytimes.com`)*
- **Steps:**
  1. Sign in at [nytimes.com/account](https://www.nytimes.com/account).
  2. Go to **Subscription overview** / **Subscriptions** and locate your **Audio** plan ($6.00 / 28 days).
  3. Click **Cancel your subscription** (click through any retention/discount screens until you reach the final confirmation page).
  4. Verify you receive a cancellation confirmation email; access continues through the end of the current 28-day cycle (Jan 5).
  5. *(Phone fallback from your order confirmation if the web flow stalls: call `1-866-273-3612`, Mon–Fri 7 a.m.–6 p.m. ET, weekends 7 a.m.–3 p.m. ET.)*

### Step 6: Obsidian Sync / "Dynalist Inc." ($50.12/yr = CA$66.40)

- **Why cancel:** Your PayPal receipt confirms the mysterious `PAYPAL *DYNALISTINC` ($50.12 USD / CA$66.40) charge on May 28, 2026 is **Obsidian Sync yearly** (Dynalist Inc. is Obsidian's corporate entity). Your vault (`~/bob/.obsidian/core-plugins.json`) has `"sync": false` and `"publish": false` — you sync via Git — and `cash.md` already has an open `Cancel Obsidian!` task. Canceling now prevents the **May 28, 2027** renewal (past Obsidian's 7-day refund window).
- **Direct links (do BOTH so PayPal autopay cannot re-bill):**
  - [Obsidian Account Billing](https://obsidian.md/account/billing)
  - [PayPal Automatic Payments](https://www.paypal.com/myaccount/autopay/)
- **Steps:**
  1. **Side 1 — Obsidian:** Log in at [obsidian.md/account/billing](https://obsidian.md/account/billing), open your **Obsidian Sync** subscription, and click **Cancel renewal** / **Manage** → cancel auto-renew. *(Your local vault files are completely unaffected.)*
  2. **Side 2 — PayPal:** Log in at [paypal.com/myaccount/autopay/](https://www.paypal.com/myaccount/autopay/) (or PayPal → Settings gear → **Payments** → **Manage Automatic Payments**).
  3. Select **Dynalist Inc.** (or **Obsidian**) in the merchant list and click **Cancel** → **Cancel Automatic Payments** to confirm.

### Step 7: Twilio (~$2.15/mo burn · $10.76 auto-recharges)

- **Why cancel:** Your March 2026 toll-free SMS verification was rejected, leaving an unused toll-free number sitting on the account and draining your prepaid balance until auto-recharge triggers ($10.76 charged Jul 28, 2026 to top back up to $20.00).
- **Direct links:**
  - [Twilio Active Phone Numbers](https://console.twilio.com/us1/develop/phone-numbers/manage/incoming)
  - [Twilio Billing Overview](https://console.twilio.com/us1/billing/manage-billing/billing-overview)
  - [Twilio Account Settings](https://console.twilio.com/us1/account/manage-account/general-settings)
- **Steps:**
  1. Open [Twilio Active Phone Numbers](https://console.twilio.com/us1/develop/phone-numbers/manage/incoming).
  2. Click the unused toll-free number (unlink any emergency address if attached), click **Release Number**, and confirm.
  3. Open [Twilio Billing Overview](https://console.twilio.com/us1/billing/manage-billing/billing-overview) → **Payment settings / Auto-recharge** and disable **Auto-recharge**.
  4. *(Recommended one-click safeguard — "soft close"):* Open [Twilio Account Settings](https://console.twilio.com/us1/account/manage-account/general-settings), scroll to the bottom, click **Close account**, and choose **"Keep account open and settings intact but stop recurring charges"**. This halts every background fee while preserving your login and logs.

---

## Wave 2: High-Impact Downgrades (2 Items · Saves $340 to $460/mo)

These two subscriptions alone total **$542.50/mo ($6,510/yr)**. Neither should be blindly deleted without checking operational tradeoffs — both have clean, high-savings downgrade paths.

### Step 8: DigitalOcean (`apollo` `c-16` — $342.50/mo total)

- **What you're paying today (Nov 2026 invoice breakdown):**
  - `apollo` (`c-16` Dedicated CPU-Optimized — 16 vCPU, 32 GB RAM, 200 GB SSD): **$336.00/mo**
  - `artemis` (`s-1vcpu-1gb`): **$6.00/mo**
  - `artemis-20260507_164410` snapshot (8.25 GB, 7 months old): **$0.50/mo**
- **How this happened:** Before Sep 3, 2026, `apollo` was an `s-4vcpu-8gb-amd` droplet costing **$56/mo** (total DigitalOcean bill: $62.50/mo). It was resized "temporarily" to `c-16` on Sep 3 (`sase_done.md#^resize-apollo`), and `cash.md`'s `Undo resize of apollo!` task has been sitting blocked ever since — adding **$280/mo** ($980+ over 3.5 months).
- **CRITICAL live telemetry on `apollo` (measured 2026-12-17):**
  - **Root disk (`/dev/vda1`):** **192G / 193G used — 100% FULL (only 1.3 GB free!)**
  - **RAM:** **21 GiB / 31 GiB used** (9.8 GiB available, **0 swap**)
  - **Load average:** `14.32, 9.09, 7.76` across 16 vCPUs (active SASE agent fleet)
- **Why you cannot simply resize straight back to `s-4vcpu-8gb-amd` ($56/mo):**
  1. **Disk floor:** DigitalOcean forbids shrinking a root disk. Because `apollo`'s root disk is now **200 GB**, the Control Panel will **block** an in-place resize to any plan with a smaller disk — including `s-4vcpu-8gb-amd` (160 GB) and `c-8` (100 GB).
  2. **RAM ceiling:** At ~21 GiB active RAM with 0 swap, dropping straight to 8 GB RAM without lowering `apollo`'s concurrent agent limit would OOM-kill active agents.

#### Viable Downgrade Options for `apollo`

| Option | Target Droplet | Specs (vCPU / RAM / Disk) | New DO Total* | Savings vs Today | In-Place Resize? | Tradeoff |
|---|---|---|---:|---:|---|---|
| **A. Fastest in-place downgrade (Recommended)** | **`s-8vcpu-16gb`** (Basic Regular) | 8 vCPU / 16 GB / 320 GB | **$102.00/mo** | **-$240.50/mo** (-$2,886/yr) | **Yes** (disk 320 ≥ 200 GB) | Clean disk first; lower `max_running_agents` on `apollo` + add 8 GB swapfile. (*Or `s-8vcpu-16gb-amd` at $112/mo for NVMe.*) |
| **B. Fresh smaller droplet (Pre-Sep baseline)** | **`s-4vcpu-8gb-amd`** (fresh box) | 4 vCPU / 8 GB / 160 GB | **$62.00/mo** | **-$280.50/mo** (-$3,366/yr) | **No** (create new & destroy `c-16`) | Re-provision via chezmoi; shift heavy agent runs to local `athena` (0 cloud cost). |
| **C. Retire `apollo` completely** | Move workload to local `athena` | Local machine | **$6.00/mo** (or $0) | **-$336.50/mo** (-$4,038/yr) | Destroy `apollo` | Aligns with open `sase.md#^replace-remote-machines` task; zero cloud compute cost. |

*\*Assumes keeping `artemis` ($6/mo) and deleting the stale May 2026 snapshot ($0.50/mo). DigitalOcean bills hourly/per-second, so savings start the minute you resize or destroy.*

- **Direct links:**
  - [DigitalOcean Droplets Dashboard](https://cloud.digitalocean.com/droplets)
  - [DigitalOcean Snapshots](https://cloud.digitalocean.com/images/snapshots)
  - [DigitalOcean Resize Documentation](https://docs.digitalocean.com/products/droplets/how-to/resize/)
- **Steps (Path A — In-Place Resize to `s-8vcpu-16gb`, ~$96/mo):**
  1. **Emergency disk cleanup first (do today even if you defer the resize):** SSH into `apollo` and free at least 40–60 GB (prune old `sase_<N>` workspaces, `cargo`/Rust `target/` build caches, `uv` caches, and old logs) so `/` drops well below 80%.
  2. **Prep for 16 GB RAM:** Lower `max_running_agents` in `~/.config/sase/sase_apollo.yml` (e.g., to 3–4 concurrent agents) and add an 8 GB swapfile (`fallocate -l 8G /swapfile`) as OOM insurance.
  3. Wait for active agents on `apollo` to finish (or drain them), then shut down cleanly (`sudo shutdown -h now`).
  4. Open [cloud.digitalocean.com/droplets](https://cloud.digitalocean.com/droplets) → click **`apollo`** → **Resize**.
  5. Select **Basic → Regular → `s-8vcpu-16gb` ($96/mo)** (or **Premium AMD** 8 vCPU / 16 GB at $112/mo). Choose **CPU and RAM only** if DigitalOcean offers it (so your disk stays at 200 GB rather than expanding to 320 GB); otherwise note that a plan-family switch expands the disk to 320 GB permanently.
  6. Click **Resize Droplet**, wait 2–5 minutes, and power `apollo` back on.
  7. **If choosing Path B or C instead:** Remember that **powered-off DigitalOcean droplets still bill at full rate** — once migrated, you must click **Destroy** on the old `c-16` droplet to stop the $336/mo charge.
  8. **Snapshot & `artemis` cleanup:** Open [cloud.digitalocean.com/images/snapshots](https://cloud.digitalocean.com/images/snapshots) and delete the stale May 7, 2026 `artemis` snapshot ($0.50/mo). Verify whether `artemis` ($6/mo) is still actively used; destroy it if not.

### Step 9: ChatGPT Pro 200 ($200/mo)

- **Timing:** Last billed Dec 2; next renewal is **~Jan 2, 2027**. Downgrade before Jan 1.
- **Why downgrade (rather than hard-cancel):**
  - **Value case for keeping Codex:** In `202612/research_swarm_model_impact.md`, Codex (`cdx`) had the **fewest factual errors of any model** (0.07/report vs 0.53 for Claude), ran fast (11.3 min median), and was decisive in **33% of swarms**.
  - **Value case against paying $200/mo:** Live `sase usage` shows you used only **24% of your Pro 200 weekly quota** (76% remaining with 4 days left to reset) — only 40 runs in the last 30 days on `apollo` vs 456 for Claude. With **Claude Ultra ($200/mo)** + **Google AI Ultra 20x ($199.99/mo)** now covering your heavy coding and research load, paying another $200/mo for an underutilized third frontier tier is redundant.
  - **Note on the $200/mo OpenAI API credits benefit:** ChatGPT Pro 200 added $200/mo in claimable OpenAI API credits (Nov 2026), but they expire monthly and **cannot** power Codex CLI API-key usage. Unless you're actively consuming OpenAI API calls in an app, don't stay on $200/mo just for unused credits.
- **Choose your target tier:**
  - **ChatGPT Pro 100 ($100/mo) — saves $100/mo ($1,200/yr):** Keeps weekly-only quota (no strict 5-hour window cap) with plenty of headroom for your current ~24% utilization of Pro 200. Safest zero-friction step down.
  - **ChatGPT Plus ($20/mo) — saves $180/mo ($2,160/yr):** Still includes **Codex CLI/IDE/web on GPT-6.3 Astra**, governed by a shared 5-hour + weekly allowance. Best choice if Codex is mostly used for research swarms (a few runs/week) and occasional tie-breaker coding runs — and you can always bump back up to Pro 100 if you hit the 5-hour cap.
- **Direct link:** [ChatGPT Subscription Settings](https://chatgpt.com/#settings/Subscription) *(or [chatgpt.com](https://chatgpt.com) → Profile → Settings → Subscription)*
- **Steps:**
  1. Open [chatgpt.com/#settings/Subscription](https://chatgpt.com/#settings/Subscription) and sign in.
  2. Click **Manage** / **Manage My Subscription** (redirects to the Stripe billing portal, or shows plan options in-app).
  3. Select **Downgrade to Pro 100 ($100/mo)** or **Downgrade to Plus ($20/mo)** (or **Cancel Plan** if you want to drop OpenAI completely).
  4. Confirm — the lower tier takes effect at your next billing date (~Jan 2, 2027), keeping Pro 200 active through the end of the current paid month.

---

## Wave 3: Review, Optimize, or Cancel Optional Subscriptions (9 Items · Up to -$105.45/mo)

Go through these one by one based on how much you actually use them. The first three have near-term billing or refund windows; the annual ones paid through mid/late 2027 can simply have auto-renew turned off now so they don't surprise you later.

### Step 10: Wispr Flow ($144/yr · $120 paid Nov 27, 2026)

- **Status:** Just renewed **20 days ago** (Nov 27, 2026, $120 charged after a $24 balance credit) covering **Nov 27, 2026 – Nov 27, 2027**. Note that you recently completed a Bob integration for Wispr Flow meeting notes (Nov 25, 2026).
- **Recommendation:** **Keep through Nov 2027** if you actively dictate or use its meeting notes. If you stopped using it, cancel auto-renew now so next year's $144 charge doesn't hit, and email support to ask for a goodwill refund since renewal was <30 days ago.
- **Direct link / contact:** Open the **Wispr Flow desktop app** on Mac/Windows (Stripe billing portal launches from inside the app) · Support: `support@wisprflow.ai` / [wisprflow.ai](https://wisprflow.ai)
- **Steps:**
  1. Open the **Wispr Flow app** → **Settings** → **Account** → **Plans and Billing**.
  2. Click **Manage Subscription** (opens Stripe billing portal in your browser).
  3. Click **Cancel Plan** and confirm (keeps Pro active through Nov 27, 2027).
  4. *(Optional refund request):* Email `support@wisprflow.ai` citing your Nov 27 annual renewal and ask if they can cancel immediately and issue a goodwill refund.

### Step 11: GoDaddy ($113.18/yr across two domains — Do NOT Cancel; Transfer Out)

- **What you're paying:**
  - `sase.sh`: **$89.99/yr** (registered May 6, 2026; auto-renews **May 6, 2027**).
  - Personal `.com` domain: **$46.38 / 2 years** ($23.19/yr; just auto-renewed Nov 10, 2026 through **Nov 2028**).
- **Recommendation:** **Do NOT cancel these domains** — instead, **transfer `sase.sh` to Porkbun** before May 6, 2027. Porkbun charges **$46.65/yr** for `.sh` (includes a 1-year extension + free WHOIS privacy), saving **$43.34/yr** immediately. *(Note: Cloudflare Registrar does **not** support `.sh`, though you can move your `.com` domain to Cloudflare Registrar at ~$10.44/yr or Porkbun before Nov 2028 to save another ~$25 every 2 years.)*
- **Direct links:**
  - [GoDaddy Domain Control Center](https://dcc.godaddy.com)
  - [Porkbun Domain Transfer](https://porkbun.com/transfer)
- **Steps (transferring `sase.sh` to Porkbun):**
  1. Log in at [dcc.godaddy.com](https://dcc.godaddy.com) and click **`sase.sh`**.
  2. Turn off **Domain Protection** (if enabled) and toggle **Domain Lock** to **Off**.
  3. Click **Transfer domain away from GoDaddy** → **Get authorization code** (copy the EPP code).
  4. Open [porkbun.com/transfer](https://porkbun.com/transfer), enter `sase.sh` and the EPP code, and pay the $46.65 transfer fee (adds 1 full year onto your May 2027 expiration — no time is lost).
  5. Return to [dcc.godaddy.com](https://dcc.godaddy.com) → **Domains** → **Transfers** → **Transfers Out** and click **Approve Transfer** to complete it within hours instead of waiting 5 days.
  6. Make sure your DNS records (e.g., GitHub Pages / Cloudflare nameservers) match before/after transfer.

### Step 12: Medium ($5.00/mo = $60/yr)

- **Urgency:** Last billed Nov 20; next charge hits **~Dec 20, 2026** (3 days away).
- **Recommendation:** **Likely cancel.** Your `~/bob/ref/` library contains mostly older 2025 Medium captures and almost no recent ones; free/archived copies cover occasional articles.
- **Direct link:** [Medium Settings](https://medium.com/me/settings)
- **Steps:**
  1. Open [medium.com/me/settings](https://medium.com/me/settings) → **Membership and payment**.
  2. Click **Cancel membership** and confirm through the exit screens.

### Step 13: Spotify Premium ($13.85/mo = $166.20/yr)

- **Timing:** Last billed Nov 23; next charge **~Dec 23, 2026**.
- **Recommendation:** **Optional cut — overlap with Google AI Ultra.** Your new YouTube Premium Family benefit includes **YouTube Music** ad-free. Keep Spotify if you rely on Spotify playlists, podcasts, or your `sase-spotify` project; otherwise cancel and switch to YouTube Music to save **$166/yr**.
- **Direct link:** [Spotify Account Page](https://www.spotify.com/account/)
- **Steps:**
  1. Open [spotify.com/account/](https://www.spotify.com/account/) in a web browser.
  2. Under **Your plan**, click **Manage your plan** → **Change plan**.
  3. Scroll to **Spotify Free** and click **Cancel Premium** → confirm.

### Step 14: Disney+, Hulu Bundle Premium ($23.45/mo = $281.40/yr)

- **Timing:** Last billed Nov 23; next charge **~Dec 23, 2026**. Price increased on Oct 21, 2026 ($21.99 + tax = $23.45/mo).
- **Recommendation:** **Review household usage.** If your household watches Disney+/Hulu regularly, keep it (or step down to the ad-supported bundle or single service to save ~$10–$12/mo). If rarely watched, cancel and re-subscribe only for specific releases.
- **Direct link:** [Disney+ Account Settings](https://www.disneyplus.com/account) *(must use web browser, not a TV app)*
- **Steps:**
  1. Open [disneyplus.com/account](https://www.disneyplus.com/account) in a desktop or mobile browser.
  2. Select your **Disney+, Hulu Bundle Premium** plan under **Subscription**.
  3. Click **Change** to downgrade to a cheaper tier, or **Cancel Subscription** → follow prompts to confirm.

### Step 15: Audible via Google Play ($17.05/mo = $204.60/yr)

- **Timing:** Billed on the 3rd of each month via **Google Play** (next charge **Jan 3, 2027**).
- **Recommendation:** **Review credit backlog.** If you have unused Audible credits piling up (or listen mainly via `sase-listen` / podcasts), cancel or pause.
- **Important Google Play rule:** Because this membership is billed through **Google Play** (not directly via Amazon), you **must** cancel in Google Play — and under Audible's Google Play policy, **credits earned via Google Play do not expire and remain in your account after canceling** (still check your balance first to be certain).
- **Direct link:** [Google Play Subscriptions](https://play.google.com/store/account/subscriptions)
- **Steps:**
  1. Open [play.google.com/store/account/subscriptions](https://play.google.com/store/account/subscriptions).
  2. Click **Audible: Audiobooks & Podcasts** → **Manage** → **Cancel subscription**.
  3. Select a reason and confirm.

### Step 16: Readwise ($119.88/yr)

- **Timing:** Already paid through **Jun 27, 2027** (no immediate refund).
- **Recommendation:** **Review before mid-June 2027.** Your recent reading/highlights workflow heavily uses Bob + the Mac **Highlights** app rather than Readwise sync (no recent Readwise-sourced captures in `~/bob/ref/`). If you aren't actively using Readwise Reader or daily highlight reviews, cancel auto-renew now (you keep full access through Jun 27, 2027) to save **$119.88** next June.
- **Direct link:** [Readwise](https://readwise.io/)
- **Steps:**
  1. Sign in at [readwise.io](https://readwise.io/).
  2. Click your profile / **Account** → **Billing** (or **Subscription**).
  3. Click **Cancel subscription** (or **Turn off auto-renew**) and confirm.

### Step 17: Surfline Premium ($149.99/yr)

- **Timing:** Already paid through **Aug 31, 2027**.
- **Recommendation:** **Review before late August 2027.** Keep if you actively use surf cams/forecasts; if not, cancel auto-renew now (access continues through Aug 31, 2027) to save **$149.99/yr**.
- **Direct link:** [Surfline Account Subscription](https://www.surfline.com/account/subscription)
- **Steps:**
  1. Open [surfline.com/account/subscription](https://www.surfline.com/account/subscription) and sign in.
  2. Click **Manage subscription** → **Cancel auto-renew** / **Cancel membership** and confirm.

### Step 18: DashPass ($96/yr = $8.00/mo)

- **Recommendation:** **Keep** if you maintain your current delivery frequency (~5 DoorDash orders in ~3.5 weeks ≈ 6/month). DashPass typically saves $3–$6 per order in delivery and reduced service fees, breaking even at ~2 orders/month. *(Tip: check whether any credit card you hold — e.g., Chase Sapphire/Freedom — includes complimentary DashPass before renewing!)*
- **If you want to cut DoorDash orders anyway:**
  - **Direct link:** [DoorDash](https://www.doordash.com/)
  - **Steps:** Log in at [doordash.com](https://www.doordash.com/) → **Account** (menu icon) → **Manage DashPass** → **End Subscription** → confirm.

---

## Wave 4: Keep (6 Subscriptions · $411.81/mo)

These earn their keep today. Links are included for reference in case you ever want to verify billing dates or make changes later:

| Subscription | Cost | Why Keep | Management Link |
|---|---:|---|---|
| **Google AI Ultra (30 TB / 20x)** | $199.99/mo | Upgraded Dec 17; replaces Grok ($300), Google AI Pro ($19.99), YouTube Premium ($15.99), and Gemini API reloads (~$10). Renews Jan 17, 2027. | [play.google.com/store/account/subscriptions](https://play.google.com/store/account/subscriptions) |
| **Claude Ultra (Max 20x)** | $200.00/mo | Backbone of SASE: 100% weekly quota consumed, 456 runs in 30d on `apollo`, MVP in 23/30 research swarms. Renews Jan 12, 2027. | [claude.ai/settings/billing](https://claude.ai/settings/billing) |
| **reMarkable Connect** | $3.99/mo | Low-cost cloud sync for reMarkable tablet. | [my.remarkable.com](https://my.remarkable.com) |
| **Highlights Pro** *(Apple App Store)* | $31.98/yr | Solves the unidentified `Apple.com/bill` charge; actively used for Mac PDF annotations (`bob_highlights_sync`). Renews Jun 10, 2027. | [apps.apple.com](https://apps.apple.com) *(or macOS System Settings → Apple Account → Media & Purchases → Subscriptions)* |
| **Plex Remote Watch Pass** | $31.98/yr | Low-cost active home media streaming. Renews Oct 24, 2027. | [plex.tv](https://www.plex.tv) *(Profile → Subscriptions & Payments)* |
| **No-IP Enhanced DDNS** | $29.99/yr | Active DDNS for `athena`; just renewed through Dec 9, 2027. *(Revisit in Nov 2027 if Tailscale makes DDNS unnecessary.)* | [my.noip.com](https://my.noip.com) *(Account → Subscription Management)* |

---

## Bob Vault Housekeeping After You Finish

Once you've clicked through the cancellations/downgrades above, update your Bob records so Bob's bank watcher flags any stray post-cancellation charges:

1. **`~/bob/subscriptions/google-one.md`** — Update `amount: 199.99` (Google AI Ultra 30 TB via Google Play; renews 17th).
2. **Mark cancelled (set `status: cancelled` and `ended: 2026-12-17` or actual cutoff date):**
   - `subscriptions/grok.md` (covered through `2027-01-14`)
   - `subscriptions/muse-code.md` (covered through `2026-12-20`)
   - `subscriptions/youtube-premium.md` (replaced by Google AI Ultra Family)
   - `subscriptions/nytimes.md` (covered through `2027-01-05`)
   - `subscriptions/dynalist.md` (note that `PAYPAL *DYNALISTINC` is Obsidian Sync yearly, CA$66.40; covered through `2027-05-28`)
   - `subscriptions/twilio.md` (after releasing number + soft-closing billing)
   - Plus any Wave 3 subscriptions you cancel (`medium.md`, `spotify.md`, `audible.md`, `disney-plus.md`, `readwise.md`, `surfline.md`).
3. **`subscriptions/wispr-flow.md`** — Add `match: ["WISPR"]`, note the Nov 27, 2026 renewal ($120 paid after $24 credit; $144 standard), and set `renews: 2027-11-27`.
4. **Create `subscriptions/highlights-pro.md`** — `status: active`, `amount: 31.98`, `cadence: yearly`, `renews: 2027-06-10`, `category: tech` (closes the unidentified `Apple.com/bill` review note in `subscriptions.md`).
5. **`subscriptions/gemini-api.md`** — Update note once auto-reload is off and Ultra $100/mo credits are claimed (or mark `cancelled` if you expect zero cash charges going forward).
6. **Update `subscriptions/digitalocean.md` & `subscriptions/chatgpt.md`** — Update amounts after downsizing `apollo` and downgrading ChatGPT.
7. **Check off Bob tasks:**
   - `~/bob/sase.md#^drop-grok-upgrade-goog` (and its `Audit and cancel other [[subscriptions]]!` subtask)
   - `~/bob/cash.md#^subscriptions-cancel` (and its `Cancel NYTimes` subtask)
   - `~/bob/cash.md` → `Cancel Obsidian!`
   - `~/bob/cash.md` → `Undo resize of apollo!` (once `apollo` is resized)
