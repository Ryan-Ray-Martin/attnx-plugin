---
name: set-up-conversions
description: Set up attn conversions for a site or app. Use when the user wants a website tag, forwarding rules, a tracking link, or a first test conversion sent to ad platforms.
---

# Set up conversions

Conversions is a Pro feature. attn forwards to Meta, Google Ads, TikTok, LinkedIn, Pinterest, and X.

1. Call `list_profiles` and pick the profile. Call `list_conversion_destinations` and `list_forwarding_rules`.
2. If the user has a website, call `list_tracking_sites`. Create one with `create_tracking_site` only after they ask. Copy `install.snippet` from `get_tracking_site`. Never write the tag, site key, or domain yourself.
3. If no forwarding rule exists, show the destinations and create a rule with `create_forwarding_rule` only after the user picks an ad account and destination.
4. For an affiliate offer, create a tracking link with `create_tracking_link` only after the user asks. Give them `url` and `postback_url`.
5. Send one test purchase with `send_conversion_events` and `test_code`. Confirm each destination shows `events_sent: 1`, or `TEST_MODE_UNSUPPORTED` for LinkedIn and X. Test events are not stored.
6. Do not create sites, rules, or links unless the user asks.
