---
name: send-a-conversion
description: Send a sale, lead, trial, or sign-up through the attn conversions API. Use when the founder wants to record a conversion, restate a refund, or retract a lost deal.
---

# Send a conversion

1. Call `list_profiles` and pick the profile. Call `list_forwarding_rules` so you know where the event will go.
2. Build one event: `event_name`, `event_time` in unix seconds, `event_id` from the record such as `trial_1042`, and `user`. Use a standard name when one fits: `Purchase`, `Lead`, `CompleteRegistration`, `Subscribe`, `StartTrial`.
3. Put email and phone in plain text. Send `value` in currency units, not cents. Include `source_url` with UTM tags and click ids, and `user.visitor_id` when you have the tag's `_aid` cookie.
4. Call `send_conversion_events` with that event. Use the same `event_id` if the website tag also reports the sale. Forward each conversion from one side.
5. For a partial refund, call `update_conversion_event` with the new total `value`. For a full refund or lost deal, call `delete_conversion_event`.
6. Read the stored event with `get_conversion_event`. Do not send a live event unless the founder asks. Use `test_code` when they want a test.
