---
name: site-audit
description: Crawl the SaaS site for indexing, docs, and AI-crawler issues. Use when the founder asks what technical fixes matter first.
---

# Site audit

1. If `./brand/brand.yaml` exists, read the product URL from it.
2. Fetch robots.txt, sitemap, homepage, pricing, docs, and signup. You can run `python3 skills/site-audit/scripts/crawl_audit.py --url <url>` for a local summary of titles, canonicals, and blocked crawlers. Use the agent's fetch first. Firecrawl, Search Console, and PageSpeed are optional. See `TOOLS.md`. If PageSpeed is not checked, say so.
3. Note blocked crawlers, broken canonicals, missing titles, docs that 404, and a signup path that search cannot reach.
4. Rank at most seven fixes by signup impact.
5. Write `./campaigns/site-audit/report.md` with the first line `DRAFT — human review required`.
6. Do not change production unless the founder asks.
