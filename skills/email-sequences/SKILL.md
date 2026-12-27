---
name: email-sequences
description: Draft SaaS lifecycle email for welcome, trial activation, launch, and failed payment. Use when the founder wants sequences an ESP can send after approval.
---

# Email sequences

1. If `./brand/brand.yaml` exists, read it, then `voice-profile.md` and `positioning.md` when those files exist.
2. Pick one sequence: welcome, trial activation, launch, or failed payment. Do not write a quote follow-up, SMS, or review-ask-after-job sequence.
3. Write 4 to 7 emails in `./campaigns/email/<sequence>.md` with subject, body, and the product event that should trigger the next mail. Files are the free path. An ESP upload is optional and still needs approval. See `TOOLS.md`.
4. First line: `DRAFT — human review required`.
5. Do not send or upload to an ESP unless the founder asks.
