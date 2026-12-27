---
name: signup-screen-check
description: Check the mobile first screen of a SaaS site for promise, proof, and signup CTA. Use when ads or posts send people to a page that does not convert.
---

# Signup screen check

The first screen is promise, proof, and a trial or demo CTA.

1. If `./brand/brand.yaml` exists, read the offer and the chosen angle from `positioning.md` when that file exists.
2. Read the landing URL as a phone-width first screen. You can run `python3 skills/signup-screen-check/scripts/page_facts.py --url <url>` to extract title, headings, and CTA text. Use the agent's fetch first. Firecrawl is optional. See `TOOLS.md`.
3. Record the promise, the CTA, the proof, and the friction. Fail the screen if the promise from the ad or post is missing, or if signup is below the fold with no reason to scroll.
4. Write `./campaigns/signup-screen/report.md` with the rewrite of the first screen. First line: `DRAFT — human review required`.
5. Do not ship the page unless the founder asks.
