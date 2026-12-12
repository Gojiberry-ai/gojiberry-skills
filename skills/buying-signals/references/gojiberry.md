# Gojiberry for buying signals

Reviewed 2026-12-12 against https://dev.gojiberry.ai. Signal formats live in [signals.md](signals.md). Read that file before writing a `variables` array.

## Connection

MCP: `https://mcp.gojiberry.ai/mcp`. API base `https://ext.gojiberry.ai` only when the user has already made a key available. Never copy a key into the repo or the skill. Custom MCP clients need a `User-Agent` header. Shared limits: 100 requests per minute, 100,000 per day.

The published MCP tool list has no full-cycle tool and no "launch signal" tool name. If the connected server exposes a tool whose description says it creates a Full Cycle agent or launches one existing signal, use that tool and follow its schema. If it does not, do not invent the name. You may draft `POST /v1/full-cycle-agent` for the user to run.

Deprecated split tools that do exist in the catalog: `create_list`, `create_source`, `create_campaign`. A source without a campaign is a legacy agent and does no outreach. Do not call them unless the user accepts that path. Still pass the campaign as inactive.

## Reads that are free

- `get_directory_industries`, `get_directory_locations`
- `search_leads`, `search_companies` (masked previews)
- `list_contacts`, `get_contact`, `get_intent_type_counts`
- `list_sources`, `get_agent`, `get_agent_logs`
- `get_organization`

`GET /v1/contact` can filter with `intentType`. The intent strings are whatever the account stores. Do not rename them. `get_intent_type_counts` returns `{ intentType, count }` rows.

`GET /v1/agent/{id}/logs` reports, per signal run, how many leads were sourced and how many were imported after scoring. Use it to drop a signal that runs and imports nobody. Do not launch an extra run to find out.

## Writes that need explicit approval

| Action | Cost | Stop until the user says yes |
| --- | --- | --- |
| `reveal_leads`, `reveal_companies` | 0.5 credit each | Show the id count |
| `enrich_contact_email`, `POST /v1/enrichment/email` | 1 credit when an email is found, otherwise free | Show how many people |
| `enrich_contact_phone`, `POST /v1/enrichment/phone` | 10 credits when a number is found, otherwise free | Show how many people |
| Launch one existing signal now | 10 credits even if nobody is found | The docs state the price. Do not guess the path |
| Create or activate a campaign | Sends real messages once active | Keep `campaign.active` false |

Directory search filters that approximate signals without a watcher: `isCompanyHiring`, `hasRecentFundingRound`, `hasRecentlyChangedJob`, `hasRecentActivity` on lead search, and `isHiring` plus `technologiesUsed` on company search. Previews are free. Say that activity and hiring flags are not the same as a configured source-agent signal.

## First-party signals

`add_contact_signal` is for something that happened in the user's own product, such as a trial or a pricing-page event. Use it only when the user describes that event and points at an existing contact. Do not invent the payload. Read the live tool schema first.

Website visitors are an agent type, `website-visitor`, not a variable. The tracking script is a product setup. Do not claim it is installed.

## Safety

Create agents paused: `campaign.active: false` on `POST /v1/full-cycle-agent`, or `pause_campaign` if one is already running. `activate_campaign` and `send_unibox_message` are out of scope for this skill. `redListed`, `blocked`, `companyBlocked`, and `unsubscribed` contacts are not prospects.
