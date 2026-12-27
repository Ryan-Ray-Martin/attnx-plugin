# Routine: weekly competitor watch

**Invokes:** `competitive-intel` in watch mode.
**Cadence:** Every Tuesday at 06:00.

## What it does

Reports only what changed for named SaaS rivals: pricing, packaging, a launch, or a new complaint theme. First line of the report: `DRAFT — human review required`.

## The schedule prompt

```
Schedule: every Tuesday at 06:00 (my timezone).

Task: Non-interactive. Ask zero questions. Read ./brand/competitors.md and
brand.yaml. Run competitive-intel in watch mode. Write
./campaigns/competitors/<date>.md with only the changes since the last file.
First line: DRAFT — human review required. Do not publish, send, or spend.
```
