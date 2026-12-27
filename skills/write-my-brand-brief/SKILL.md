---
name: write-my-brand-brief
description: Draft an attn brand brief from recent posts and brand files. Use when the founder wants the agent to learn who they write for and how they sound.
---

# Write my brand brief

This is the attn save step. `brand-voice`, `positioning-angles`, and `audience-research` can fill `./brand/` first. This skill writes the brief attn stores on the profile.

1. If `./brand/brand.yaml` exists, read it, then `voice-profile.md`, `positioning.md`, `audience.md`, and `learnings.md` when those files exist.
2. Read recent posts with `list_calendar` and `get_item`. Call `list_profiles` for the current brief.
3. Draft a short brief: ICP, how they sound, topics, proof they can use, and what to avoid. Keep claims the product can keep.
4. If `./brand/` exists, also draft updates to `voice-profile.md` and `audience.md`. Show those file drafts. Write the files only after the founder agrees.
5. Show the brief. Save it with `update_profile` only after the founder approves it.
6. Do not publish posts or change the calendar unless the founder asks.
