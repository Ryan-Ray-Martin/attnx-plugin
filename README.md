# attn

Connect an agent to the attn social calendar. The agent writes the copy. attn stores, schedules, publishes, and measures posts through each network's official API.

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

## What you need

An attn account at [attnx.io](https://attnx.io). Connect the networks you want in Settings. The agent can then list the calendar, save drafts, and publish when you ask.

## Privacy

[attnx.io/privacy](https://attnx.io/privacy). Questions: [support@attnx.io](mailto:support@attnx.io).
