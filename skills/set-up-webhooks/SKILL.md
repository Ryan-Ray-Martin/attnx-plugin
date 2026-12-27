---
name: set-up-webhooks
description: Send attn events to the founder's server. Use when the founder wants to receive, test or fix attn webhooks.
---

# Set up webhooks

1. Ask which events matter: `draft.published`, `post.partial`, `comment.received`, `account.disconnected`, `conversion.received` and others in [the guide](https://docs.attnx.io/guides/webhooks).
2. Write the handler first. Verify `X-Attn-Signature`, which is `sha256=` plus an HMAC of `{timestamp}.{rawBody}`, reject a timestamp older than five minutes, answer 2xx quickly, and ignore an event you already handled.
3. Ask before you call `create_webhook_endpoint` with the HTTPS `url` and `events`. The signing secret is shown once. Store it in the server's environment, never in the code.
4. Call `send_webhook_again` with the `endpoint_id` to send a `webhook.test` event, then `list_webhook_deliveries` to read the result.
5. After a fix, call `send_webhook_again` with the `delivery_id` of each failed delivery.
6. Do not create or replay a live endpoint unless the founder asks.
