---
name: fill-my-week
description: Draft one attn post for each open slot this week. Use when the user wants a week of drafts from their brand brief and calendar.
---

# Fill my week

1. Call `get_account_context`, then `list_profiles` and read the brand brief.
2. Call `list_open_slots` for this week.
3. Draft one post for each open slot. Match the brief.
4. Show the drafts. Save them with `save_draft` only after the user wants them saved. Do not publish unless the user asks.
