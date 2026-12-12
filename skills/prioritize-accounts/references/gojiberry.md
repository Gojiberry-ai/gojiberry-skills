# Gojiberry for account priority

Reviewed 2026-12-12 against https://dev.gojiberry.ai. Reading is free. Say that, then do not spend credits to re-rank people you can already see.

## Reads

MCP tools: `list_contacts`, `get_contact`, `get_intent_type_counts`, `list_campaigns`, `get_campaign`, `get_campaign_logs`, `list_lists`, `get_list`, `get_organization`, `get_current_user`.

`GET /v1/contact` filters that matter here:

- `scoreFrom`, `scoreTo`: total scoring, documented range 0–3
- `intentType`: exact string from `get_intent_type_counts` or `GET /v1/contact/intent-type-counts`
- `listId`, `agent`, `search`, `dateFrom`, `dateTo`
- `review`: `to_review`, `approved`, `rejected`. On a manual campaign, `to_review` is the queue a person must accept. On an automatic campaign it is only what the agent has not picked up yet
- `state`: `answered`, `finished`, `paused`, `excluded`, `1stnetwork`, `onhold`

Contact fields:

- `scoring`: ICP match, 0 to 1. `score_reasoning` explains it
- `intent_scoring`: 0 to 3
- `total_scoring`: documented as the sum of those two
- `intent`, `intent_type`, `intent_keyword`
- `redListed`: global GDPR do-not-contact
- `blocked`: organization people blocklist
- `companyBlocked`: company blocklist
- `unsubscribed`, `bounced`
- `readyForCampaign` is set true by `POST /v1/contact/{id}/approve`

`minLeadScore` on a source agent is the 0–1 ICP threshold, usually 0.6 or 0.8. It is not `total_scoring`.

`GET /v1/daily-recap` returns, for a window of up to 14 days (`since`) or 1–168 hours (default 24): new leads, counts waiting for approval or a check, replies with an `interested` flag, and worth-a-look leads with a `reason`. Rate limit on that route: 10 per minute and 100 per day. There is no daily-recap tool in the published MCP catalog. Do not invent a tool name for it. Call `GET /v1/daily-recap` only when a key is already available.

`GET /v1/agent/{id}/logs` shows which signals produced imported leads. Use it to down-rank a signal that adds volume without imports. Do not launch a signal (10 credits) from this skill.

## Actions that need explicit approval

- `POST /v1/contact/{id}/approve` for named contacts. No MCP approve tool is published. `reject_contact` and `unreject_contact` exist. Rejecting removes a lead from scheduling. Unrejecting does not approve it.
- `reveal_leads` or `reveal_companies`: 0.5 credit each, and only for Now accounts that are still masked
- `enrich_contact_email` or `POST /v1/enrichment/email`: 1 credit when found
- `enrich_contact_phone` or `POST /v1/enrichment/phone`: 10 credits when found
- `activate_campaign`, `send_unibox_message`: out of scope. Hand sending to `outbound-campaigns`

`impersonate_user` only when the user asks to rank a specific teammate's book, and only as an organization owner.

## Order of work on a connected account

1. `get_intent_type_counts` so labels stay faithful.
2. Contacts in `review=to_review` for the list the user cares about.
3. Replies in `state=answered`, especially interested ones, before cold names.
4. Remaining contacts with a timing signal, cut by capacity.
5. State the credit cost of any missing channel. Stop.
