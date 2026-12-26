---
name: forward-segment-events
description: Forward Segment or RudderStack track calls to the attn conversions API. Use when the user already sends Order Completed or similar events and wants them on ad platforms.
---

# Forward Segment events

attn has no native Segment or RudderStack destination. A Destination Function, or a RudderStack transformation, calls `POST https://attnx.io/api/v1/tracking/events`.

1. Call `list_profiles` and `list_forwarding_rules`. Confirm at least one ad destination is switched on.
2. Map only the events the website tag does not already send. Use `messageId` as `event_id` and as the `Idempotency-Key`.
3. Map common names: `Order Completed` to `Purchase`, `Checkout Started` to `InitiateCheckout`, `Signed Up` to `CompleteRegistration`, `Trial Started` to `StartTrial`, `Subscription Started` to `Subscribe`, `Lead Created` to `Lead`.
4. Send email and phone as plain text. Put them on the conversion event properties when the CDP does not copy identify traits onto track calls.
5. Follow [Send Segment and RudderStack events](https://docs.attnx.io/guides/conversions-segment) for the function and transformation. Do not paste an API key into chat or commit it.
6. Test with `test_code`, then send one live event only after the user asks.
