---
name: find-my-best-posts
description: Rank published posts by engagement, views, likes, comments, shares, saves or clicks with attn. Use when the founder asks which posts did best or worst.
---

# Find my best posts

1. If `./brand/brand.yaml` exists, read it so the ranking can name which posts match the ICP.
2. Call `list_post_metrics` with the period and a `sort`. Narrow it with `account_id`, `profile_id` or `network` when asked.
3. `null` means the network did not report the number. Say "not available", never zero.
4. Compare views only within one network, because networks count them differently. Use `engagement_rate` to compare a small account with a large one.
5. Show the top posts with their numbers, and say what they share: topic, format, day or opening line.
6. Follow `next_offset` for more. To keep a copy elsewhere up to date, pass `changed_since` with the time of the last read.
7. Offer to reuse a winner with `save_draft`. Save it only when the founder agrees. Do not publish unless the founder asks.
