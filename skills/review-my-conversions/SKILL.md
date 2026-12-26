---
name: review-my-conversions
description: Review attn conversion counts, campaign ties, and send accuracy. Use when the user asks why backend, attn, and ad platform numbers differ.
---

# Review my conversions

1. Call `get_conversion_overview`, `get_conversion_accuracy`, and `list_conversion_events`.
2. Compare stored events with destination sends. Open one event with `get_conversion_event` when a send failed or dropped.
3. Name gaps the user can fix: a missing tag, a failed server call, two event ids for one sale, a sale with no campaign clue, or accuracy under 0.95.
4. Name gaps that are expected: view-through credit, click-date versus event-date, and a few percent of match-rate loss.
5. Do not create rules, retract events, or send a live conversion unless the user asks.
