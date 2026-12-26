---
name: find-my-best-posts
description: Rank published posts by engagement, views, likes, comments, shares, saves or clicks with attn. Use when the user asks which posts did best or worst, or wants post numbers in a table or another tool.
---

# Find my best posts

1. Call `list_post_metrics` with the period and a `sort`. Narrow it with `account_id`, `profile_id` or `network` when asked.
2. `null` means the network did not report the number. Say "not available", never zero.
3. Compare views only within one network, because networks count them differently. Use `engagement_rate` to compare a small account with a large one.
4. Show the top posts with their numbers, and say what they share: topic, format, day or opening line.
5. Follow `next_offset` for more. To keep a copy elsewhere up to date, pass `changed_since` with the time of the last read.
6. Offer to reuse a winner with `save_draft`. Save it only when the user agrees.
