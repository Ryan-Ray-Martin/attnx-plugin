# Routine: monthly brand health and performance review

**Invokes:** `brand-voice` drift check, then `performance-review`.
**Cadence:** First Monday of each month at 06:00.

## What it does

Checks whether recent drafts still match the voice profile, then writes the monthly keep / cut / test review from attn growth, conversions, and any search or email numbers on file.

## The schedule prompt

```
Schedule: first Monday of each month at 06:00 (my timezone).

Task: Non-interactive. Ask zero questions. Read ./brand/. Check recent
./campaigns/ drafts against voice-profile.md and write
./campaigns/reviews/brand-health-<month>.md. Then run performance-review and
write ./campaigns/reviews/<month>.md. First line of every file:
DRAFT — human review required. Propose learnings.md lines. Do not append them.
Never publish, send, or spend.
```
