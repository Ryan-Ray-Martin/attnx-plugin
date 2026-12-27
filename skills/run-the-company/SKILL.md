---
name: run-the-company
description: Write the weekly CEO brief for the founder. Use when agents should report what shipped, what grew, and what needs approval.
---

# Run the company

The founder is CEO. Agents do the work. The human decides.

1. If `./brand/brand.yaml` exists, read it, then `learnings.md` and `assets.md` when those files exist. If brand files are missing, offer `start-here`.
2. Read attn growth with `get_growth` and `list_post_metrics`. Read open slots with `list_open_slots`. Read unanswered comments and messages when those networks are connected.
3. Call `get_conversion_overview` when Pro is on. Use signup, trial, and paid numbers the founder provides when they have them.
4. Read `./campaigns/` for drafts waiting for approval.
5. Write `./campaigns/ceo-brief.md`:
   - first line `DRAFT — human review required`
   - what shipped
   - what grew
   - what is stuck
   - three decisions for the founder
   - the drafts attached, with paths
6. Propose `learnings.md` lines. Append them only after the founder agrees.
7. Do not publish, send, or spend. The founder decides.
8. Social drafts stay in attn as drafts until the founder asks to schedule them through `https://attnx.io/api/mcp`.
