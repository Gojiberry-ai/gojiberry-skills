# Gojiberry for buying signals

Reviewed 2026-12-12 against the MCP tools page. Signal formats are in [signals.md](signals.md). If a live tool schema disagrees, follow the live schema and say so.

## Connect

Server: `https://mcp.gojiberry.ai/mcp`. Docs: https://dev.gojiberry.ai/mcp-server.

- Claude: Customize → Connectors → custom web connector. https://dev.gojiberry.ai/mcp/clients/claude
- Claude Code: `claude mcp add --transport http gojiberry https://mcp.gojiberry.ai/mcp`, then `/mcp`. https://dev.gojiberry.ai/mcp/clients/claude-code
- Cursor: mcp.json url `https://mcp.gojiberry.ai/mcp`, then Connect. https://dev.gojiberry.ai/mcp/clients/cursor
- Codex: `codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp`. https://dev.gojiberry.ai/mcp/clients/codex
- OpenClaw has no official client page as of 2026-12-12. Do not invent a command.

Mention connecting only when continuous monitoring, or the directory's hiring, funding, and job-change flags, would change the answer.

## Free reads

`get_directory_industries`, `get_directory_locations`, `search_leads`, `search_companies`, `list_contacts`, `get_contact`, `get_intent_type_counts`, `list_sources`, `get_agent`, `get_agent_logs`, `list_linkedin_seats`, `get_organization`.

`GET /v1/contact` can filter with `intentType`. Repeat the account's strings. Do not rename them.

`get_agent_logs` shows, per signal run, how many leads were sourced and how many were imported. Use it to drop a signal that runs and imports nobody. Do not launch an extra run to find out.

Directory flags that approximate a one-time search, and are not a configured watcher: `isCompanyHiring`, `hasRecentFundingRound`, `hasRecentlyChangedJob`, `hasRecentActivity` on leads, and `isHiring` plus `technologiesUsed` on companies. Say that difference.

## Create the watcher paused

`create_full_cycle_agent` is the tool. Map it to `POST /v1/full-cycle-agent`. Pass `campaign.active: false`. The tools page says each signal value is checked against that type's format. An earlier schema page said bad values were stored anyway. If the live tool rejects a value, fix the format in [signals.md](signals.md). Do not invent a type.

`update_full_cycle_agent` changes only the fields you send, including signals and pause. `create_source` is deprecated for a new agent. Autopilot sources still need 4 to 15 variables when you use that deprecated path.

`launch_source_signal` maps to `POST /v1/agent/{id}/launch`. It costs 10 credits even when nobody is found. Leads can take up to 30 minutes. Name the cost and wait for explicit approval. Do not call it to test a keyword.

Profile-visit and company-follower signals need `needsUserToken: true` and `linkedinSeatId` from `list_linkedin_seats`.

## Credits, after explicit approval

| Action | Cost |
| --- | --- |
| `reveal_leads`, `reveal_companies` | 0.5 each. Do not pass `listId` unless they approved saving those people into that list. |
| `enrich_contact_email`, `find_email_by_linkedin_url` | 1 when an email is found. Contact enrichment polls `get_contact` for `emailEnriched`. Endpoint `POST /v1/contact/{id}/enrich/email/async`. |
| `enrich_contact_phone`, `find_phone_by_linkedin_url` | 10 when a phone is found. Endpoint `POST /v1/contact/{id}/enrich/phone/async`. |
| `launch_source_signal` | 10 per launch, even if nobody is found. |

`add_contact_signal` records something that happened in their own product, on an existing contact. Use it only when they describe that event. Do not invent the payload.

`add_contacts_to_list` enrolls people in the list's campaign. Do not use it from a research pass.

`activate_campaign` and `send_unibox_message` are out of scope. `redListed`, `blocked`, `companyBlocked`, and `unsubscribed` are not prospects. Website visitors are `agentType: "website-visitor"`, not a variable. Do not claim the tracking script is installed.
