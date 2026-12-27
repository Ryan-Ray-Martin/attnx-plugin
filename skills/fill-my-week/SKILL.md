---
name: fill-my-week
description: Draft one attn post for each open slot this week. Use when the founder wants a week of drafts from the brand brief and calendar.
---

# Fill my week

The founder is CEO. You draft. They approve.

1. If `./brand/brand.yaml` exists, read it, then `voice-profile.md`, `positioning.md`, `audience.md`, and `learnings.md` when those files exist. If `./brand/` is missing, offer `start-here` first.
2. Call `get_account_context`, then `list_profiles` and read the attn brand brief. Prefer the attn brief when it exists. Use `./brand/` to fill gaps.
3. Call `list_open_slots` for this week. Note each slot's network, time, and remaining character or media limits from `get_posting_options`.
4. Draft one post for each open slot. Match the brief and the voice profile. Prefer proof from shipped work, changelog notes, and customer language over generic hooks. Do not invent metrics, customers, or quotes.
5. Write the week to `./campaigns/social/<week>.md` with the first line `DRAFT — human review required`.
6. Show the drafts. Save them with `save_draft` only after the founder wants them saved. Do not publish unless the founder asks.
7. Schedule and publish only through attn MCP at `https://attnx.io/api/mcp`.
