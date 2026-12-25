---
name: reuse-my-best-post
description: Adapt the best recent attn post for other connected networks. Use when the user wants to reuse a post that already worked.
---

# Reuse my best post

1. Find the best post from the last 90 days with `get_analytics` and `get_item`.
2. Adapt it for the other connected networks. Match each network's limits from `get_posting_options`.
3. Show the versions. Save them as drafts with `save_draft` only after the user wants them saved. Do not publish unless the user asks.
