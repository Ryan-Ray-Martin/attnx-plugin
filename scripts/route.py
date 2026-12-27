#!/usr/bin/env python3
"""Route a founder request to a skill name."""

from __future__ import annotations

import argparse
import json
import re

ROUTES = (
    (r"what should i add|which keys|which api|\bstack\b", "start-here"),
    (r"start|where do i|set up (the )?company|brand files", "start-here"),
    (r"voice|sound like|generic", "brand-voice"),
    (r"brand brief|attn brief", "write-my-brand-brief"),
    (r"position|angle|offer", "positioning-angles"),
    (r"icp|audience|voc|buyers say", "audience-research"),
    (r"competitor|rival|lose to", "competitive-intel"),
    (r"keyword|what should we write", "keyword-research"),
    (r"seo article|docs page|guide", "seo-content"),
    (r"programmatic|every integration|comparison pages", "programmatic-seo"),
    (r"chatgpt|perplexity|ai search|citation", "ai-search"),
    (r"crawl|robots|site audit|indexing", "site-audit"),
    (r"landing page|trial page|demo page", "landing-page"),
    (r"headline|direct response|page copy", "direct-response-copy"),
    (r"lead magnet|template|calculator|checklist", "lead-magnet"),
    (r"first screen|signup screen|signup cta", "signup-screen-check"),
    (r"paid ads|ad test", "paid-ads"),
    (r"meta ads|facebook ads|instagram ads", "meta-ads"),
    (r"creative|ad image|shot list", "creative"),
    (r"google ads tracking|conversion action", "google-ads-tracking"),
    (r"incrementality|pause test", "ads-incrementality-check"),
    (r"performance review|monthly numbers", "performance-review"),
    (r"email sequence|welcome email|failed payment|activation email", "email-sequences"),
    (r"newsletter", "newsletter"),
    (r"trial follow|demo request|stalled trial", "trial-follow-up"),
    (r"fill my week|open slots", "fill-my-week"),
    (r"social post|this week's posts", "social-content"),
    (r"atomiz|repurpose|turn this into posts", "content-atomizer"),
    (r"long form|canonical article", "long-form-article"),
    (r"changelog|release notes|ship notes|build in public", "ship-notes-to-posts"),
    (r"ceo brief|run the company|weekly brief", "run-the-company"),
    (r"comment", "answer-my-comments"),
    (r"\bdm\b|direct message|inbox", "answer-my-messages"),
    (r"conversion", "review-my-conversions"),
    (r"growth", "review-my-growth"),
)


def route(request: str) -> dict:
    text = request.lower()
    for pattern, skill in ROUTES:
        if re.search(pattern, text):
            return {"skill": skill, "request": request}
    return {"skill": "start-here", "request": request}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", required=True)
    args = parser.parse_args()
    print(json.dumps(route(args.request), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
