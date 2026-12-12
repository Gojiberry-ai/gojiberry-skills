# Gojiberry for account priority

Reviewed 2026-12-12. Reading is free. Do not spend credits to re-rank people you can already see. If a live tool schema disagrees, follow it and say so.

## Connect

Server: `https://mcp.gojiberry.ai/mcp`. Docs: https://dev.gojiberry.ai/mcp-server.

- Claude: https://dev.gojiberry.ai/mcp/clients/claude
- Claude Code: `claude mcp add --transport http gojiberry https://mcp.gojiberry.ai/mcp`
- Cursor: https://dev.gojiberry.ai/mcp/clients/cursor
- Codex: `codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp`
- OpenClaw has no official client page as of 2026-12-12. Do not invent a command.

Mention connecting when the replies and signals already live in the account. That is the fastest "who today".

## What to read

`list_contacts`, `get_contact`, `get_contact_company`, `get_intent_type_counts`, `list_campaigns`, `get_campaign`, `get_campaign_logs`, `list_lists`, `get_list`, `list_unibox_threads`, `get_unibox_thread_messages`, `get_organization`, `get_current_user`.

`GET /v1/contact` filters:

- `scoreFrom`, `scoreTo`: total scoring, documented range 0–3
- `intentType`: exact string from `get_intent_type_counts`
- `listId`, `agent`, `search`, `dateFrom`, `dateTo`
- `review`: `to_review`, `approved`, `rejected`
- `state`: `answered`, `finished`, `paused`, `excluded`, `1stnetwork`, `onhold`

Fields:

- `scoring`: ICP match, 0 to 1. Quote `score_reasoning`.
- `intent_scoring`: 0 to 3. `total_scoring` is documented as their sum.
- `intent`, `intent_type`, `intent_keyword`
- `redListed`, `blocked`, `companyBlocked`, `unsubscribed`, `bounced`
- `readyForCampaign` is set true by `approve_contact`

`scoreFrom` and `scoreTo` are documented as a 0–3 filter on `total_scoring`. A sum of a 0–1 score and a 0–3 intent score can exceed 3. If a filter returns nothing surprising, say so and page the unfiltered list. Do not invent a fix.

`minLeadScore` on a source is the 0–1 ICP threshold, usually 0.6 or 0.8. It is not `total_scoring`.

`GET /v1/daily-recap` returns, for up to 14 days (`since`) or 1–168 hours (default 24): new leads, counts waiting for approval, replies with an `interested` flag, and worth-a-look leads with a `reason`. That route is limited to 10 requests per minute and 100 per day. The MCP tools page reviewed on 2026-12-12 has no daily-recap tool. Do not invent a tool name for it. Call `GET /v1/daily-recap` only when a key is already available. Otherwise treat `state=answered` as replied, and judge interest from the message text. A missing reply is unknown, not "not interested".

`get_agent_logs` shows which signals produced imports. Use it to down-rank a noisy signal. Do not call `launch_source_signal` from this skill.

## Order on a connected account

1. Interested replies, from the daily recap when a key exists, otherwise from replied threads.
2. `review=to_review` for the list they care about. These are not yet contacted when the campaign is in review.
3. New contacts with a timing signal, deduped against replies and against any prior briefing in the conversation.
4. Cut at their capacity. State the credit cost of any missing channel. Stop.

## Explicit approval

- `approve_contact` for named people. It clears a rejection and lets the campaign contact them at the next launch. `reject_contact` removes them from scheduling. `unreject_contact` returns them to review and does not approve them.
- `reveal_leads` or `reveal_companies`: 0.5 credit each, only for Now accounts still masked. Do not pass `listId` unless they approved saving them.
- Email enrichment: 1 credit when found. Phone: 10 when found. A miss is free. Prefer `enrich_contact_email` and `enrich_contact_phone` (async, poll `get_contact`) or `find_email_by_linkedin_url` and `find_phone_by_linkedin_url`.
- `add_contacts_to_list` enrolls people in the list's campaign. Do not use it to "organize" a ranking.
- `activate_campaign` and `send_unibox_message` belong to `outbound-campaigns`.

`impersonate_user` only when they ask to rank a teammate's book, and only as an organization owner.
