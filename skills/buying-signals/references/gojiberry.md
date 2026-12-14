# Gojiberry for buying signals

Checked on 2026-12-14 against the Gojiberry MCP server code and the platform's external API code. Signal formats are in [signals.md](signals.md). If a live tool schema disagrees, follow the live schema and say so.

## Connect

Server: `https://mcp.gojiberry.ai/mcp`. Docs: https://dev.gojiberry.ai/mcp-server.

- Claude: Customize → Connectors → custom web connector. https://dev.gojiberry.ai/mcp/clients/claude
- Claude Code: `claude mcp add --transport http gojiberry https://mcp.gojiberry.ai/mcp`, then `/mcp`. https://dev.gojiberry.ai/mcp/clients/claude-code
- Cursor: mcp.json url `https://mcp.gojiberry.ai/mcp`, then Connect. https://dev.gojiberry.ai/mcp/clients/cursor
- Codex: `codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp`. https://dev.gojiberry.ai/mcp/clients/codex
- OpenClaw has no official client page as of 2026-12-14. Do not invent a command.

Mention connecting only when continuous monitoring, or the directory's hiring, funding, and job-change flags, would change the answer.

## Free reads

`get_directory_industries`, `get_directory_locations`, `search_leads`, `search_companies`, `list_contacts`, `get_contact`, `get_intent_type_counts`, `list_sources`, `get_agent`, `get_agent_logs`, `list_linkedin_seats`, `get_organization`.

`GET /v1/contact` can filter with `intentType`. Repeat the account's strings. Do not rename them.

`get_agent_logs` shows, per signal run, how many leads were sourced and how many were imported. Use it to drop a signal that runs and imports nobody. Do not launch an extra run to find out.

Directory flags that approximate a one-time search, and are not a configured watcher. Their windows are fixed:

| Flag | Search | Window |
| --- | --- | --- |
| `isCompanyHiring` | leads | at least one open job post now |
| `hasRecentFundingRound` | leads | a round in the last 6 months |
| `companyLastFundingRoundSince` | leads | a round since the date you pass (YYYY-MM-DD) |
| `hasRecentlyChangedJob` | leads | started the role in the last 3 months |
| `hasRecentActivity` | leads | LinkedIn activity in the last 90 days |
| `isHiring` | companies | at least one open job post now |
| `technologiesUsed` | companies | named in a recent job post or on the website |

The flags say an event happened in the window, not its exact date. Write the window as the date ("funding in the last 6 months") unless a page you opened gives the day. Say that a flag is a snapshot, not a watcher.

## Create the watcher paused

`create_full_cycle_agent` is the tool. Map it to `POST /v1/full-cycle-agent`. Pass `campaign.active: false`. That pauses outreach, not monitoring: leads the agent adds get the workspace's automatic email and phone enrichment when it is on in Gojiberry settings, so say it may apply. Send all five targeting arrays, `[]` for one that should not narrow the search. The MCP checks each signal value and rejects the whole call with one line per bad value; fix the format in [signals.md](signals.md) and send again. The raw API saves bad values without a word, so use the formats exactly there. Do not invent a type.

`update_full_cycle_agent` changes only the fields you send, but `variables` replaces the whole list: send every signal to keep. `create_source` is deprecated for a new agent. Autopilot sources still need 4 to 15 variables when you use that deprecated path.

A new agent needs a free campaign slot to start active later: 2 campaigns per account, plus one per Full-cycle Agent add-on. If the account has hit its agent limit, the source agent is created paused. If the create call fails, check `list_campaigns` before you retry, so you do not create a duplicate.

`launch_source_signal` maps to `POST /v1/agent/{id}/launch`. It costs 10 credits even when nobody is found. Leads can take up to 30 minutes. Name the cost and wait for explicit approval. Do not call it to test a keyword.

Profile-visit and company-follower signals need `linkedinSeatId` from `list_linkedin_seats` (and `needsUserToken: true` on the raw API; the MCP sets it).

## Credits, after explicit approval

| Action | Cost |
| --- | --- |
| `reveal_leads` | 0.5 per lead, its company included. Never follow it with `reveal_companies` for the same companies. Do not pass `listId` unless they approved saving those people into that list. |
| `reveal_companies` | 0.5 per company, for company detail only. |
| Website-visitor agent | About 4 per company identified, capped by `maxCreditUsage`. |
| `enrich_contact_email`, `find_email_by_linkedin_url` | 1 when an email is found. Contact enrichment polls `get_contact` for `emailEnriched`. Endpoint `POST /v1/contact/{id}/enrich/email/async`. |
| `enrich_contact_phone`, `find_phone_by_linkedin_url` | 10 when a phone is found. Endpoint `POST /v1/contact/{id}/enrich/phone/async`. |
| `launch_source_signal` | 10 per launch, even if nobody is found. |

`add_contact_signal` records something that happened in their own product, on an existing contact. Use it only when they describe that event. Do not invent the payload.

`add_contacts_to_list` enrolls people in the list's campaign. Do not use it from a research pass.

`activate_campaign` and `send_unibox_message` are out of scope. `redListed`, `blocked`, `companyBlocked`, and `unsubscribed` are not prospects. Website visitors are `agentType: "website-visitor"`, not a variable. Do not claim the tracking script is installed.
