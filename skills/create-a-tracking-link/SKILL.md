---
name: create-a-tracking-link
description: Create an attn tracking link and postback for an affiliate offer. Use when the founder sends traffic off their site and the network reports the sale by postback.
---

# Create a tracking link

1. Call `list_profiles` and `list_tracking_links`.
2. Create the link with `create_tracking_link` only after the founder gives the destination URL and campaign. Show `url` and `postback_url`.
3. Tell them to send traffic through `url`, and to put `postback_url` at the network. The network fills `event_id`, `value`, and `currency`.
4. A postback conversion counts for the link's campaign. attn forwards it when the click carried an ad click id.
5. Do not delete a link unless the founder asks.
