# attn

Connect an agent to the attn social calendar and conversions. The agent writes the copy. attn stores, schedules, publishes, and measures posts, and answers comments, through each network's official API. On Pro, it also records sales and leads and forwards them to ad platforms.

MCP server: `https://attnx.io/api/mcp` (Streamable HTTP). Sign in with OAuth when the app asks. No local install.

## Install

Paste this into any MCP client that supports Streamable HTTP:

```json
{
  "mcpServers": {
    "attn": {
      "url": "https://attnx.io/api/mcp"
    }
  }
}
```

Then sign in and approve the workspace. Setup for Claude, ChatGPT, Cursor, and other apps is at [docs.attnx.io/mcp-server](https://docs.attnx.io/mcp-server).

## Skills

Calendar:

- `fill-my-week`
- `write-my-brand-brief`
- `review-my-growth`
- `reuse-my-best-post`
- `find-my-best-posts`

Comments and messages (Bluesky, Mastodon, YouTube):

- `answer-my-comments`
- `answer-my-messages`
- `set-up-comment-automations`

Developers:

- `set-up-webhooks`

Conversions API:

- `set-up-conversions`
- `send-a-conversion`
- `add-conversions-to-my-app`
- `review-my-conversions`
- `create-a-tracking-link`
- `send-an-agentic-order`
- `forward-segment-events`

## What you need

An attn account at [attnx.io](https://attnx.io). Connect the networks you want in Settings. The agent can then list the calendar, save drafts, and publish when you ask. Conversions need Pro.

## Privacy

[attnx.io/privacy](https://attnx.io/privacy). Questions: [support@attnx.io](mailto:support@attnx.io).
