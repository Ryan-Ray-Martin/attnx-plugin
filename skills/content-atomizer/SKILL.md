---
name: content-atomizer
description: Turn one SaaS asset into native posts for each connected network. Use when the founder has a launch note, article, or video to reuse.
---

# Content atomizer

1. If `./brand/brand.yaml` exists, read it, then `voice-profile.md` when that file exists.
2. Read the source asset. Extract the claim, the proof, and the CTA. Do not add facts the source does not have.
3. Write one native draft per connected network under `./campaigns/social/`. Match each network's limits from `get_posting_options` when attn is connected.
4. First line: `DRAFT — human review required`.
5. Offer to save the drafts in attn with `save_draft`. Schedule only through `https://attnx.io/api/mcp`. Do not publish unless the founder asks.
