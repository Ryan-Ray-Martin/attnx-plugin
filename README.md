# attn social marketing skills

Skills for a SaaS founder who is CEO. Agents draft, measure, and wait. The founder approves. Social scheduling and publishing go through attn MCP at `https://attnx.io/api/mcp`. Conversions stay on attn Pro.

These skills read `./brand/`, write drafts under `./campaigns/`, and do not publish, send, or spend unless the founder asks.

## Install

Any agent (Claude Code, Codex, Cursor, and others):

```
npx skills add Ryan-Ray-Martin/attnx-plugin
```

Cursor, Claude, and Codex can also add this repo as a plugin. The MCP server is Streamable HTTP:

```json
{
  "mcpServers": {
    "attn": {
      "url": "https://attnx.io/api/mcp"
    }
  }
}
```

Sign in with OAuth when the app asks. Setup notes: [docs.attnx.io/mcp-server](https://docs.attnx.io/mcp-server).

Then run `start-here` with the product URL. It writes `./brand/` and names the next skill.

Optional research, ads, and email tools are listed in [TOOLS.md](TOOLS.md). Every skill works with zero extra keys. attn is the required connection.

## Skills

### Start here

| Skill | What it does |
| --- | --- |
| `start-here` | Reads the product site, writes `./brand/`, and routes the next job |
| `brand-voice` | Builds a voice profile from the site, docs, and recent posts |
| `positioning-angles` | Names the ICP, alternatives, promise, and trial or demo offer |
| `audience-research` | Mines G2, Reddit, docs, and notes for buyer language |
| `competitive-intel` | Tears down named SaaS rivals and watches what changed |
| `run-the-company` | Writes the weekly CEO brief: shipped, grew, needs approval |

### Calendar and attn

| Skill | What it does |
| --- | --- |
| `fill-my-week` | Drafts one attn post for each open slot this week |
| `write-my-brand-brief` | Saves the attn brand brief after the founder approves it |
| `review-my-growth` | Reviews attn growth for the last 30 days |
| `reuse-my-best-post` | Adapts the best recent post for other networks |
| `find-my-best-posts` | Ranks published posts by the numbers attn has |

### Comments and messages

| Skill | What it does |
| --- | --- |
| `answer-my-comments` | Drafts comment replies and sends them after approval |
| `answer-my-messages` | Drafts DM answers and sends them after approval |
| `set-up-comment-automations` | Sets keyword replies after the founder confirms the wording |

### Get found

| Skill | What it does |
| --- | --- |
| `keyword-research` | Maps SaaS search topics into a short plan |
| `seo-content` | Drafts one docs page, comparison, or guide |
| `programmatic-seo` | Plans integration or comparison pages from real data |
| `ai-search` | Checks whether AI answers name the product |
| `site-audit` | Ranks indexing and crawler fixes by signup impact |

### Get chosen

| Skill | What it does |
| --- | --- |
| `landing-page` | Drafts a trial or demo page for one ICP |
| `direct-response-copy` | Writes headlines and page copy with a claim gate |
| `lead-magnet` | Designs a template, calculator, checklist, or teardown |
| `signup-screen-check` | Checks the mobile first screen for promise, proof, and CTA |

### Acquire and measure

| Skill | What it does |
| --- | --- |
| `paid-ads` | Drafts a paid test with UTMs and a kill rule |
| `meta-ads` | Drafts a paused Meta campaign and checks attn tracking |
| `creative` | Writes ad and social creative briefs |
| `google-ads-tracking` | Makes Google Ads count trials, signups, and paid conversions |
| `ads-incrementality-check` | Designs a pause test against signup and trial logs |
| `performance-review` | Writes the monthly keep, cut, and test review |

### Bring them back

| Skill | What it does |
| --- | --- |
| `email-sequences` | Drafts welcome, trial activation, launch, and failed-payment email |
| `newsletter` | Drafts an edition from real shipped work |
| `trial-follow-up` | Drafts follow-up for demo requests and stalled trials |

### Content the founder ships

| Skill | What it does |
| --- | --- |
| `social-content` | Drafts native posts, then offers attn scheduling |
| `content-atomizer` | Turns one asset into network-native drafts |
| `long-form-article` | Drafts a long guide with named sources |
| `ship-notes-to-posts` | Turns releases and commits into build-in-public drafts |

### Developers and conversions

| Skill | What it does |
| --- | --- |
| `set-up-webhooks` | Sends attn events to the founder's server |
| `set-up-conversions` | Sets up the attn Pro tag, rules, and a test conversion |
| `send-a-conversion` | Records a trial, signup, lead, or sale |
| `add-conversions-to-my-app` | Adds the tag and a shared event id to a codebase |
| `review-my-conversions` | Explains gaps between backend, attn, and ad numbers |
| `create-a-tracking-link` | Creates an attn tracking link and postback |
| `send-an-agentic-order` | Records an agent checkout or assistant referral |
| `forward-segment-events` | Forwards Segment or RudderStack events to attn |

## Automations

Routines and workflows write drafts only. The first line of every scheduled output is `DRAFT — human review required`.

- Weekly: `automations/routines/weekly-content-ritual.md`
- Weekly: `automations/routines/weekly-competitor-watch.md`
- Biweekly: `automations/routines/ai-citation-monitor.md`
- Monthly: `automations/routines/monthly-brand-health.md`
- `automations/workflows/full-funnel-build.md`
- `automations/workflows/campaign-fanout.md`

Hooks in `automations/hooks/` keep writes inside `./brand/` and `./campaigns/`, and append campaign files to `./brand/assets.md`.

## Example

`examples/sample-saas/` holds a sample company, Northline, with brand files and draft output.

## What you need

An attn account at [attnx.io](https://attnx.io). Connect the networks you want in Settings. The agent can list the calendar, save drafts, and publish when the founder asks. Conversions need Pro. Optional keys and the free path for each job are in [TOOLS.md](TOOLS.md).

## License

MIT. See `LICENSE` and `NOTICE`.

## Privacy

[attnx.io/privacy](https://attnx.io/privacy). Questions: [support@attnx.io](mailto:support@attnx.io).
