---
name: review-my-growth
description: Review attn growth for the last 30 days. Use when the founder wants to know what grew, which posts worked, and what to try next.
---

# Review my growth

1. If `./brand/brand.yaml` exists, read it and `learnings.md` when that file exists.
2. Call `get_growth` for the last 30 days. It has growth by account and network, engagement by day, and the best hours to post. Call `list_post_metrics` when you need every post.
3. `null` means the network did not report the number. Say "not available", never zero.
4. Name how the accounts grew, which posts worked best, and three things to try next. Tie each suggestion to a signup, trial, or activation goal when conversions data exists. Call `get_conversion_overview` when Pro is on.
5. Write `./campaigns/reviews/growth-<period>.md` with the first line `DRAFT — human review required`. Propose `learnings.md` lines. Append them only after the founder agrees.
6. Do not publish or change the calendar unless the founder asks.
