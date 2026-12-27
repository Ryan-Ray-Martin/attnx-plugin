---
name: reuse-my-best-post
description: Adapt the best recent attn post for other connected networks. Use when the founder wants to reuse a post that already worked.
---

# Reuse my best post

1. If `./brand/brand.yaml` exists, read it, then `voice-profile.md` and `positioning.md` when those files exist.
2. Find the best post from the last 90 days with `get_analytics` and `get_item`. If the founder names a post, use that one.
3. Adapt it for the other connected networks. Match each network's limits from `get_posting_options`. Keep the claim and the proof. Change the format, not the facts.
4. Write the versions to `./campaigns/social/reuse-<id>.md` with the first line `DRAFT — human review required`.
5. Show the versions. Save them as drafts with `save_draft` only after the founder wants them saved. Do not publish unless the founder asks.
6. Schedule only through attn MCP at `https://attnx.io/api/mcp`.
