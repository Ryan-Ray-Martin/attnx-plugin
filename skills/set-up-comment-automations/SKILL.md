---
name: set-up-comment-automations
description: Set up keyword replies in attn. Use when the founder wants comments answered automatically, in public or in private.
---

# Set up comment automations

1. If `./brand/brand.yaml` exists, read it and `voice-profile.md` when that file exists so the reply matches the product voice.
2. Call `list_accounts`. Public replies work on Bluesky, Mastodon and YouTube. Private messages work on Bluesky and Mastodon.
3. Agree on the keyword, the words that should stop a reply, the public reply and the private message. `{{name}}` becomes the person's name. Prefer a lead magnet, docs link, or trial CTA the product actually has.
4. Ask whether to watch one post or every post. For one post, call `get_item` and use its target `id` as `target_id`.
5. Show the exact wording and get a yes. The automation posts by itself after this.
6. Call `save_comment_automation` with `account_id`, `keywords`, and `reply_text`, `dm_text`, or both. It answers comments written from now on, and each person once.
7. Tell the founder it checks about every 15 minutes on a post's first day, then every 3 hours for a week.
8. To see who was answered, call `list_comment_automation_runs`. To pause, call `save_comment_automation` with `id` and `active: false`.
9. Do not save the automation unless the founder asks.
