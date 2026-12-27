---
name: send-an-agentic-order
description: Record a purchase an AI agent placed, or a sale after an assistant referral. Use when the founder mentions ChatGPT, Claude, Perplexity, Gemini, Copilot, UCP, or ACP checkout.
---

# Send an agentic order

Keep referred and executed conversions apart. A person who bought after an assistant sent them is referred. An order the agent placed itself is executed.

1. Call `list_profiles` and `list_forwarding_rules`.
2. For an order the agent placed, call `send_agentic_order` with `format: order` and the order fields, or `format: ucp` / `format: acp` with the checkout payload. The order id is the event id.
3. For a server sale that is not an agent checkout, call `send_conversion_events` and include `user.visitor_id` or the click ids when you have them.
4. The website tag records an assistant referral from the referrer or `utm_source`. A paid click stays a paid touch.
5. Do not send a live order unless the founder asks. Use `test_code` when they want a test.
