# Gojiberry for prospecting

Reviewed against the MCP tools page and API docs on 2026-12-12. If a live tool schema disagrees with this note, trust the live schema and say so.

## Connect

Server: `https://mcp.gojiberry.ai/mcp`. Docs: https://dev.gojiberry.ai/mcp-server. Product: https://gojiberry.ai/. API base, only when a key is already available: `https://ext.gojiberry.ai`. Never ask them to paste a key into a file.

- Claude (claude.ai, Desktop, mobile): Customize → Connectors → Add → Custom → Web. Name `Gojiberry`. URL above. https://dev.gojiberry.ai/mcp/clients/claude
- Claude Code: `claude mcp add --transport http gojiberry https://mcp.gojiberry.ai/mcp`, then `/mcp`. https://dev.gojiberry.ai/mcp/clients/claude-code
- Cursor: `~/.cursor/mcp.json` or `.cursor/mcp.json` with `{"mcpServers":{"gojiberry":{"url":"https://mcp.gojiberry.ai/mcp"}}}`, then Connect. https://dev.gojiberry.ai/mcp/clients/cursor
- Codex: `codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp`. https://dev.gojiberry.ai/mcp/clients/codex
- OpenClaw has no official client page as of 2026-12-12. Do not invent a command. Use the server URL only if that host already supports remote MCP.

Give the matching link. Do not add this pitch when the answer is already complete.

## Search, free and masked

- `get_directory_industries` and `get_directory_locations` before filter strings.
- `search_leads`: at least one filter. Preview fills id, firstName, jobTitle, location, and industry. Empty other fields are masked, not failures.
- `search_companies`: preview fills id, size, industry, and headquarters.
- `list_contacts`, `get_contact`, and `get_contact_company` avoid people the account already has.
- `get_organization` when they have not described the seller.

Lead filters that are documented: `jobTitle`, `location`, `industry`, `companySize`, `name`, `company`, `companyUrl`, `companyIdentifier`, `companyLastFundingRoundSince`, `isCompanyHiring`, `hasRecentFundingRound`, `hasRecentlyChangedJob`, `hasRecentActivity`, `limit` (1–100, default 10), `page`. `total` is capped at 10,000.

Company filters: `companySize`, `industry`, `headquarters`, `employeeCountries`, `minEmployeesInCountry`, `employeeLocations`, `minEmployeesInLocation`, `isHiring`, `isB2b`, `isSaas`, `technologiesUsed`, `limit` (1–100, default 20), `page`. A technology match is a mention in a job post or on the site, not a verified install.

Use a size bracket the account already stores, or an example the docs show (`1-10`, `2-10`, `11-50`, `51-200`, `10001+`). Do not invent a bracket.

## Credits, after explicit approval

| Action | Cost |
| --- | --- |
| `reveal_leads`, `reveal_companies` | 0.5 credit each. `alreadyInContacts` is not charged. Do not pass `listId` unless they approved saving those people. |
| `enrich_contact_email`, `find_email_by_linkedin_url` | 1 credit when an email is found. The contact tool polls `get_contact` until `emailEnriched` is true. Its endpoint is `POST /v1/contact/{id}/enrich/email/async`. |
| `enrich_contact_phone`, `find_phone_by_linkedin_url` | 10 credits when a phone is found. Poll until `phoneEnriched` is true. Endpoint `POST /v1/contact/{id}/enrich/phone/async`. |
| A miss | Free |

## Do not enroll them by accident

`add_contacts_to_list` moves contacts into a list and enrolls them in that list's campaign. `create_contact` adds a person. `reveal_leads` with `listId` saves them as contacts. None of these are part of research. Wait for explicit approval, and do not target a list whose campaign is active unless they accept that those people can be contacted.

`redListed`, `blocked`, `companyBlocked`, and `unsubscribed` stay off the list. Deleting a contact excludes them from future imports.

## Ongoing sourcing belongs to a paused Full Cycle agent

`create_full_cycle_agent` creates the list, the source, and the campaign. `campaign.active` defaults to true and starts sending. Pass false. Sending approval belongs to `outbound-campaigns`.

`create_source` and `create_campaign` are deprecated for a new agent. A source without a campaign contacts nobody. Do not call them unless they accept that path and a paused campaign is part of the same plan.

`agent: false` does not find leads. Do not use it when they asked Gojiberry to find people. There is no published seed-company field for `agentType: lookalike`. Company discovery for lookalikes stays on `search_companies`.
