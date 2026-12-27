# Routine: AI citation monitor

**Invokes:** `ai-search` in monitor mode.
**Cadence:** Every other Wednesday at 06:00.

## What it does

Checks whether public AI answers name the product, which URL they cite, and which rival they cite instead. Reports citation changes only.

## The schedule prompt

```
Schedule: every other Wednesday at 06:00 (my timezone).

Task: Non-interactive. Ask zero questions. Read ./brand/brand.yaml and
positioning.md. Run ai-search in monitor mode. Write
./campaigns/ai-search/<date>.md with citation changes only. First line:
DRAFT — human review required. Do not publish the fixes.
```
