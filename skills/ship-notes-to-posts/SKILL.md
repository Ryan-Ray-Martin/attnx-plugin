---
name: ship-notes-to-posts
description: Turn git commits, releases, and changelog notes into build-in-public drafts. Use when the founder wants shipping work to become attn posts.
---

# Ship notes to posts

1. If `./brand/brand.yaml` exists, read it, then `voice-profile.md` when that file exists.
2. Read the latest release notes, changelog, or `git log` the founder points at.
3. Draft one post per shipped change that a buyer would care about. Skip internal refactors. Name the user-facing change and the proof.
4. Write `./campaigns/social/ship-<date>.md` with the first line `DRAFT — human review required`.
5. Save drafts in attn with `save_draft` only after the founder asks. Schedule through `https://attnx.io/api/mcp`. Do not publish unless they ask.
