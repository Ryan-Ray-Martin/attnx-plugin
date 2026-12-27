# Tools guide: what attn needs, and what each optional tool unlocks

Every skill works with zero extra keys. The agent uses its own web search and fetch, plus files the founder provides: exports, CSVs, screenshots, and brand notes. attn is the one required product connection. Optional tools make research deeper. They never replace the free path, and no skill needs them.

Put optional keys in `.env` at the workspace root. Skills never print key values.

## Required: attn

| Job | What we use | Cost | How to connect |
| --- | --- | --- | --- |
| Social calendar, drafts, comments, growth | attn MCP | Free plan, then Pro or Business | `https://attnx.io/api/mcp` with OAuth |
| Trials, signups, paid conversions | attn Pro | Pro or Business | Same MCP, plus the website tag or conversions API |

- Unlocks: calendar, open slots, drafts, publish after the founder asks, comments, messages, growth, post metrics, and on Pro the conversion tag, forwarding rules, and conversion review.
- Without it: skills still write drafts under `./campaigns/`. The founder pastes or schedules by hand. Conversion skills stop and say Pro is required.
- Used by: every calendar, comment, message, webhook, and conversion skill, plus `fill-my-week`, `social-content`, `content-atomizer`, `ship-notes-to-posts`, `run-the-company`, and `performance-review`.
- Cost: see [attnx.io/pricing](https://attnx.io/pricing). Checked 2026-12-27: Free is $0, Pro is $29 a month, Business is $99 a month. Conversions need Pro. X posts use X's own price from prepaid credit.
- Get it: [attnx.io](https://attnx.io). Setup: [docs.attnx.io/mcp-server](https://docs.attnx.io/mcp-server).

Scheduling and publishing go through attn MCP only. Show the drafts. Save, schedule, or publish only after the founder asks.

## What we use when you want more

| Job | What we use | Cost | Key | Used by |
| --- | --- | --- | --- | --- |
| Web search for agents | The agent's own search, or Exa | Agent search is included. Exa has a free starter balance, then pay as you go | `EXA_API_KEY` | research skills, `ai-search`, `competitive-intel` |
| Read, crawl, and extract pages | Agent fetch, or Firecrawl | Firecrawl free tier, then plans | `FIRECRAWL_API_KEY` | research skills, `site-audit`, `signup-screen-check` |
| Search volumes and SERPs | Autocomplete and Search Console first. DataForSEO if you need volumes | DataForSEO pay as you go | `DATAFORSEO_LOGIN`, `DATAFORSEO_PASSWORD` | `keyword-research`, `programmatic-seo` |
| Social calendar and publishing | attn | See attn pricing | OAuth or `ATTN_TOKEN` | social and calendar skills |
| Trials, signups, paid conversions | attn Pro | Pro | OAuth or `ATTN_TOKEN` | conversion skills, `paid-ads`, `google-ads-tracking` |
| Site analytics | attn growth first. GA4 or PostHog for site numbers | GA4 API is free. PostHog has a free monthly allowance | `GOOGLE_APPLICATION_CREDENTIALS`, `GA4_PROPERTY_ID`, or `POSTHOG_API_KEY` | `performance-review`, `keyword-research` |
| Search Console | Google | Free | same Google service account, `GSC_SITE_URL` | `keyword-research`, `seo-content`, `site-audit`, `performance-review` |
| Page speed | PageSpeed Insights | Free | `PAGESPEED_API_KEY` optional | `site-audit` |
| Meta ads | Meta Ads MCP or Marketing API | Free with an ad account. You pay for the ads | `META_ACCESS_TOKEN` | `meta-ads`, `paid-ads` |
| Google Ads | Google Ads API | Free API. You pay for the ads | `GOOGLE_ADS_*` | `google-ads-tracking`, `paid-ads` |
| Images and short video | Prompts by default. Replicate or a tool the founder already has | Pay per asset | `REPLICATE_API_TOKEN` or the founder's existing key | `creative` |
| Email drafts | Files first. Kit, beehiiv, Resend, and similar if connected | Vendor pricing | vendor key | `email-sequences`, `newsletter`, `lead-magnet` |
| One login for apps that are not attn | Composio | Free tier, then plans | `COMPOSIO_API_KEY` or Composio MCP | any optional toolset with no native key |

Free first: when a skill names a paid tool, it uses the free path before it, and says what the tool adds.

Prices change. If a number here looks off, the vendor page wins. Pages checked 2026-12-27 are listed at the end.

## attn MCP (`scheduling` and `analytics`)

- Unlocks: list the calendar, save drafts, answer comments and messages, read growth and post metrics, and publish only when the founder asks.
- Without it: write network-native drafts to `./campaigns/social/`. The founder pastes them.
- Used by: `fill-my-week`, `write-my-brand-brief`, `review-my-growth`, `reuse-my-best-post`, `find-my-best-posts`, `answer-my-comments`, `answer-my-messages`, `set-up-comment-automations`, `social-content`, `content-atomizer`, `ship-notes-to-posts`, `run-the-company`.
- Cost: MCP is on every attn plan. See [attnx.io/pricing](https://attnx.io/pricing).
- Get it: add `https://attnx.io/api/mcp` in the agent, then sign in. A client that cannot sign in can send `Authorization: Bearer $ATTN_TOKEN`.

## attn conversions (`conversions`)

- Unlocks: website tag, forwarding rules, tracking links, trial and signup events, and a review of attn versus ad-platform numbers.
- Without it: ads and performance skills ask for a CSV or dashboard export and label the sample.
- Used by: `set-up-conversions`, `send-a-conversion`, `add-conversions-to-my-app`, `review-my-conversions`, `create-a-tracking-link`, `send-an-agentic-order`, `forward-segment-events`, `paid-ads`, `meta-ads`, `google-ads-tracking`, `ads-incrementality-check`, `performance-review`.
- Cost: Pro or Business.
- Get it: turn on Conversions in attn, then run `set-up-conversions`. Never write the tag yourself. Copy `install.snippet` from `get_tracking_site`.

## Web search (`web-search`): built in, or Exa (`EXA_API_KEY`)

- Unlocks: live result checks, People Also Ask, autocomplete, and recent competitor pages.
- Without Exa: Claude, Codex, and Cursor already search the web. An agent without search falls back to model knowledge and says so.
- Used by: `keyword-research`, `seo-content`, `competitive-intel`, `ai-search`, `positioning-angles`, `lead-magnet`, `long-form-article`, `start-here`.
- Cost: agent search is included. Exa starter credits reset monthly; Search starts at the rate on [exa.ai/pricing](https://exa.ai/pricing). Checked 2026-12-27.
- Get it: nothing for built-in search. Exa: [dashboard.exa.ai](https://dashboard.exa.ai/api-keys).

## Web scraping (`web-scrape`): Firecrawl (`FIRECRAWL_API_KEY`)

- Unlocks: full-page, JS-rendered reads for onboarding, audits, competitor teardowns, and signup-screen checks.
- Without it: the agent's fetch reads pages as summaries or HTML. Label the result.
- Used by: `start-here`, `brand-voice`, `positioning-angles`, `audience-research`, `competitive-intel`, `keyword-research`, `seo-content`, `ai-search`, `landing-page`, `programmatic-seo`, `signup-screen-check`, `long-form-article`, `site-audit`.
- Cost: free tier of 1,000 credits a month with no card. Hobby is $16 a month billed yearly for 15,000 credits. See [firecrawl.dev/pricing](https://www.firecrawl.dev/pricing). Checked 2026-12-27.
- Get it: [firecrawl.dev](https://www.firecrawl.dev/app/api-keys).

## Search Console (`search-console`): Google service account

- Unlocks: real queries, impressions, and click-through rates for keyword research, content refreshes, and the monthly review.
- Without it: keyword work uses autocomplete, live search, and the product's own language. Label any volume as an estimate.
- Used by: `keyword-research`, `seo-content`, `site-audit`, `performance-review`.
- Cost: free with the founder's Google account.
- Get it: create a service account, set `GOOGLE_APPLICATION_CREDENTIALS`, add the service-account email on the Search Console property, and set `GSC_SITE_URL`.

## Site analytics (`analytics`): GA4 or PostHog, read-only

- Unlocks: `performance-review` can read site traffic and signup funnels next to attn growth and conversions.
- Without it: paste a CSV or screenshot. attn growth and conversions still run when connected.
- Used by: `performance-review`, `keyword-research`, `ads-incrementality-check`.
- Cost: GA4's API is free. PostHog analytics is free up to 1 million events a month; usage stops at the free limit unless a card is added. See [posthog.com/pricing](https://posthog.com/pricing). Checked 2026-12-27.
- Get it: GA4 service account plus `GA4_PROPERTY_ID`. PostHog: `POSTHOG_API_KEY` and `POSTHOG_PROJECT_ID`.

## Core Web Vitals: PageSpeed Insights (`PAGESPEED_API_KEY`, optional)

- Unlocks: `site-audit` measures phone speed on the homepage, pricing, docs, and signup.
- Without it: the keyless quota is shared and often used up, so the audit reports Core Web Vitals as not checked.
- Used by: `site-audit`.
- Cost: free.
- Get it: Google Cloud console, enable the PageSpeed Insights API, create an API key.

## Ads (`ads`): Meta (`META_ACCESS_TOKEN`) and Google Ads (`GOOGLE_ADS_DEVELOPER_TOKEN`)

- Unlocks: read campaign performance, check conversion setup, and draft paused campaigns. attn Pro remains the conversion measurement layer.
- Without it: the founder pastes an Ads Manager or Google Ads export. The plan, tracking audit, and pause test still run.
- Used by: `paid-ads`, `meta-ads`, `google-ads-tracking`, `ads-incrementality-check`, `performance-review`.
- Cost: both APIs are free. You pay only for the ads.
- Get it: Meta Marketing API token from the ad account. Google Ads developer token from a Manager account, plus OAuth client, refresh token, and customer ids.

Nothing here spends money. Skills read and draft. The founder approves changes in the ad platform.

## Creative (`creative`): prompts first, then Replicate (`REPLICATE_API_TOKEN`)

- Unlocks: generate images or short video from an approved brief.
- Without it: `creative` writes prompts and shot lists the founder can paste into any tool they already have.
- Used by: `creative`, `paid-ads`, `landing-page`, `meta-ads`.
- Cost: pay per asset. See [replicate.com/pricing](https://replicate.com/pricing).
- Get it: [replicate.com/account/api-tokens](https://replicate.com/account/api-tokens). Generate only after the founder asks.

## Email platform (`esp`): Kit, beehiiv, Resend, and detection for others

- Unlocks: sequences and newsletter editions can be uploaded as drafts. The skill still asks first.
- Without it: every email is written under `./campaigns/email/` or `./campaigns/newsletters/`. The founder pastes them in.
- Used by: `email-sequences`, `newsletter`, `lead-magnet`, `trial-follow-up`.
- Cost: see each vendor's pricing page. Kit, beehiiv, and Resend all publish current plans.
- Get it: Kit developer keys, beehiiv API settings, or `RESEND_API_KEY`. Detect `LOOPS_API_KEY`, `MAILCHIMP_API_KEY`, and `HUBSPOT_ACCESS_TOKEN` when those are the founder's ESP.

Nothing is sent unless the founder asks. A push creates drafts.

## Signup, trial, and activation exports: files you already have

- Unlocks: `trial-follow-up` finds stalled trials and demo requests. `ads-incrementality-check` uses signup and trial logs as the pause-test denominator.
- Without it: the skills ask for a week of numbers by hand and label the result as a small sample.
- Used by: `trial-follow-up`, `ads-incrementality-check`, `performance-review`.
- Cost: free. Any product, CRM, or warehouse export with date and event is enough. `signup_log.py` counts a CSV with `date` and `event` columns.

## Search volumes: DataForSEO (optional, paid)

- Unlocks: monthly search volumes for `keyword-research` and `programmatic-seo`.
- Without it: autocomplete, live results, and Search Console if connected. Any volume is labelled as an estimate.
- Used by: `keyword-research`, `programmatic-seo`.
- Cost: pay as you go, $50 minimum top-up, $1 trial credit. See [dataforseo.com/pricing](https://dataforseo.com/pricing). Checked 2026-12-27.
- Get it: [app.dataforseo.com](https://app.dataforseo.com).

## One connection for apps that are not attn: Composio (`COMPOSIO_API_KEY`)

- Unlocks: one sign-in for email, analytics, Search Console, and ads tools when the founder would rather not collect a key per app.
- Without it: nothing changes. Each optional toolset still works with its own key or at baseline.
- Used by: `email-sequences`, `newsletter`, `performance-review`, `keyword-research`, `seo-content`, `paid-ads`.
- Cost: see [composio.dev/pricing](https://composio.dev/pricing). The apps behind it keep their own pricing.
- Get it: Composio MCP, or `COMPOSIO_API_KEY` from [dashboard.composio.dev](https://dashboard.composio.dev). Native keys win when both exist. attn stays on its own MCP.

## Not included on purpose

Local listing tools, phone-log workflows, and third-party social schedulers are out of this pack. Social scheduling is attn. Hosted AI-visibility subscriptions are also out: `ai-search` checks public answers live and labels any share-of-voice figure as an estimate.

## Where the prices came from (checked 2026-12-27)

1. attn: https://attnx.io/pricing and https://docs.attnx.io/mcp-server
2. Firecrawl: https://www.firecrawl.dev/pricing
3. Exa: https://exa.ai/pricing
4. PostHog: https://posthog.com/pricing
5. DataForSEO: https://dataforseo.com/pricing
6. Replicate: https://replicate.com/pricing
7. Composio: https://composio.dev/pricing

If a number here looks off, the vendor page wins.
