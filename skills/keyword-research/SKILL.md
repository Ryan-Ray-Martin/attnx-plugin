---
name: keyword-research
description: Map SaaS search topics into a short plan. Use when the founder wants docs, comparison pages, or articles that match real queries.
---

# Keyword research

1. If `./brand/brand.yaml` exists, read it, then `positioning.md` and `audience.md` when those files exist.
2. Collect queries from the product's own language, Search Console if the founder has it, and public autocomplete. You can run `python3 skills/keyword-research/scripts/suggest.py --seed "<topic>"` when the network is available. If the script cannot fetch, ask the founder for Search Console export or use the site language. DataForSEO volumes are optional. See `TOOLS.md`. Label any volume without a source as an estimate.
3. Group queries into jobs: problem, alternative, integration, pricing, and how-to.
4. For each topic, write one brief: intent, page type (docs, comparison, guide, changelog), and the proof the page needs.
5. Skip thin town or service-area pages. This is a software product.
6. Write `./brand/keyword-plan.md`.
7. Show the plan. Save only after the founder agrees.
8. Do not publish pages unless the founder asks.
