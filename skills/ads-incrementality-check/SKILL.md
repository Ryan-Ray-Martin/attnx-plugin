---
name: ads-incrementality-check
description: Design a pause test for SaaS ads against signup and trial logs. Use when the founder asks whether ads create demand or only take credit.
---

# Ads incrementality check

1. If `./brand/brand.yaml` exists, read the activation event.
2. Use signup, trial, and attn conversion logs as the denominator. Do not use vanity platform credit alone. You can run `python3 skills/ads-incrementality-check/scripts/signup_log.py --csv <file>` on an export the founder provides. See `TOOLS.md` for the free CSV path.
3. Write `./campaigns/ads/incrementality.md`: pause window, holdout, baseline, and the decision rule.
4. First line: `DRAFT — human review required`.
5. Do not pause live spend unless the founder asks.
