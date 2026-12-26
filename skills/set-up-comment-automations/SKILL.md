---
name: set-up-comment-automations
description: Set up keyword replies in attn, such as "comment GUIDE and I will send it to you". Use when the user wants comments answered automatically, in public or in private.
---

# Set up comment automations

1. Call `list_accounts`. Public replies work on Bluesky, Mastodon and YouTube. Private messages work on Bluesky and Mastodon.
2. Agree on the keyword, the words that should stop a reply, the public reply and the private message. `{{name}}` becomes the person's name.
3. Ask whether to watch one post or every post. For one post, call `get_item` and use its target `id` as `target_id`.
4. Show the exact wording and get a yes. The automation posts by itself after this.
5. Call `save_comment_automation` with `account_id`, `keywords`, and `reply_text`, `dm_text`, or both. It answers comments written from now on, and each person once.
6. Tell the user it checks about every 15 minutes on a post's first day, then every 3 hours for a week.
7. To see who was answered, call `list_comment_automation_runs`. To pause, call `save_comment_automation` with `id` and `active: false`.
