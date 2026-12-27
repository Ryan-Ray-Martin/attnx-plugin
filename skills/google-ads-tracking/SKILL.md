---
name: google-ads-tracking
description: Make Google Ads count SaaS trials, signups, and paid conversions. Use when the founder wants bidding to follow real product events.
---

# Google Ads tracking

1. If `./brand/brand.yaml` exists, read the activation event and offer.
2. List the conversion actions that matter: trial start, activation, paid subscribe. Drop vanity actions such as page views.
3. Check the site tag, server events, and attn forwarding when Pro is on. Point the founder at `set-up-conversions` if the tag or rules are missing. Google Ads API reads are optional. See `TOOLS.md`.
4. Write `./campaigns/ads/google-tracking.md` with the primary action, the secondary actions, and the test plan.
5. First line: `DRAFT — human review required`.
6. Do not change live ads unless the founder asks. Use `test_code` for a test conversion.
