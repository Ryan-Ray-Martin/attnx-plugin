---
name: add-conversions-to-my-app
description: Add attn conversion tracking to a codebase. Use when the founder wants the website tag, a server event, a shared event id, and a test in their app.
---

# Add conversions to my app

1. Call `list_tracking_sites` and `get_tracking_site`. If no site exists, create one with `create_tracking_site` only after the founder asks. Copy `install.snippet` exactly into every page `<head>`. Never write the tag, site key, or domain yourself.
2. Put this queue stub above the tag so a call made before it loads is kept: `<script>if (typeof window.attn !== 'function') window.attn = function () { (window.attn.q = window.attn.q || []).push(arguments); };</script>`
3. Right after a browser conversion, call `attn('track', 'StartTrial', { eventId, value, currency })` or the matching event with an `eventId` built from the record, such as `'trial_' + trial.id`.
4. Once the server confirms the same conversion, send `POST https://attnx.io/api/v1/tracking/events` with the same `event_id`. `event_time` is unix seconds. The API key stays on the server. Never commit it or send it to the browser.
5. Forward each conversion from one side: skip the browser call, or send the server copy only. Both copies can otherwise count twice.
6. Paste the block from [Set up conversions with AI assistants](https://docs.attnx.io/guides/conversions-assistants) into the project's `AGENTS.md` when the founder wants later assistants to follow the same rules.
7. Finish with one event that has `test_code`. The change is verified when every destination shows `events_sent: 1`, or `TEST_MODE_UNSUPPORTED` for LinkedIn and X.
8. Do not create a tracking site or send a live event unless the founder asks.
