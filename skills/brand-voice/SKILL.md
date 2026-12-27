---
name: brand-voice
description: Build a falsifiable SaaS voice profile from the site, docs, and recent posts. Use when drafts sound generic or off-brand.
---

# Brand voice

1. If `./brand/brand.yaml` exists, read it. If it is missing, offer `start-here` first.
2. Read the homepage, docs, changelog, pricing, and recent attn posts (`list_calendar`, `get_item`) when attn is connected. Use the agent's fetch first. If `FIRECRAWL_API_KEY` is set, Firecrawl can read full pages. See `TOOLS.md`.
3. Extract only what the sources show:
   - words they use
   - words they never use
   - sentence length and point of view
   - how they show proof
   - three real sample lines, quoted
4. Flag drift: hype, fake urgency, category slogans, or claims the product cannot keep.
5. Draft `./brand/voice-profile.md` with those sections plus a short "do / don't" list.
6. Show the profile. Write the file only after the founder agrees.
7. If they also want the attn profile updated, run `write-my-brand-brief` and save with `update_profile` only after they approve.
8. Do not publish posts unless the founder asks.
