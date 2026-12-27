# Workflow: full-funnel build

Use this when one SaaS offer needs positioning, a page, a magnet, email, and attn drafts. Everything lands as a draft under `./campaigns/<slug>/`. Nothing is deployed, sent, or published.

## Stages

| Stage | Work | Done when |
| --- | --- | --- |
| 0 | `positioning-angles`, then one `lead-magnet` concept | The founder approves an angle and one magnet. |
| 1 | `direct-response-copy`, `lead-magnet`, `email-sequences` | Each branch writes a draft or records a gap. |
| 2 | `landing-page`, `signup-screen-check`, `content-atomizer`, attn drafts | Drafts use the Stage 1 assets. |
| 3 | QA report | One campaign report and a founder go-live checklist. |

## Prompt

```
Build a full funnel for: <offer>. Campaign slug: <slug>.

Read ./brand/ before every branch. All output belongs under ./campaigns/<slug>/
and starts with DRAFT — human review required. Never deploy, send, publish,
schedule live, or spend.

STAGE 0. Run positioning-angles and show the recommended angle. After I approve
one angle, run lead-magnet concept selection and let me choose one concept.

STAGE 1. Draft landing copy, the chosen magnet, and a welcome or trial
activation sequence. Do not upload email to an ESP.

STAGE 2. Draft the landing page, run signup-screen-check, atomize the page into
network-native posts, and save attn drafts only if I ask. Schedule through
https://attnx.io/api/mcp only after I ask.

STAGE 3. Write ./campaigns/<slug>/campaign-report.md with the file list, gaps,
and the decisions I still need to make.
```
