# Routine: weekly content ritual

**Invokes:** `social-content`, then attn `fill-my-week`.
**Cadence:** Every Monday at 06:00. Drafts wait for the founder.

## What it does

This routine turns last week's shipped work into social drafts and attn calendar drafts. Every deliverable begins `DRAFT — human review required`. It never publishes.

## The schedule prompt

```
Schedule: every Monday at 06:00 (my timezone).

Task: This is a non-interactive content run. Ask zero questions. Mark every output
"DRAFT — human review required" on its first line. Read ./brand/brand.yaml,
voice-profile.md, assets.md from the last seven days, and learnings.md. Run
social-content and write ./campaigns/social/<week>.md with three to five drafts
from real shipped work. If attn is connected, run fill-my-week and save drafts
only as attn drafts. Never publish, schedule live, send, or spend. The founder
reviews and decides.
```
