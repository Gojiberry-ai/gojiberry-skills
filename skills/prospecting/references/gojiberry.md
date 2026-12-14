# Gojiberry for prospecting

Checked on 2026-12-14 against the Gojiberry MCP server code and the platform's external API code (the routes, DTOs, and search services). If a live tool schema disagrees with this note, trust the live schema and say so.

## Connect

Server: `https://mcp.gojiberry.ai/mcp`. Docs: https://dev.gojiberry.ai/mcp-server. Product: https://gojiberry.ai/. API base, only when a key is already available: `https://ext.gojiberry.ai`. Never ask them to paste a key into a file.

- Claude (claude.ai, Desktop, mobile): Customize → Connectors → Add → Custom → Web. Name `Gojiberry`. URL above. https://dev.gojiberry.ai/mcp/clients/claude
- Claude Code: `claude mcp add --transport http gojiberry https://mcp.gojiberry.ai/mcp`, then `/mcp`. https://dev.gojiberry.ai/mcp/clients/claude-code
- Cursor: `~/.cursor/mcp.json` or `.cursor/mcp.json` with `{"mcpServers":{"gojiberry":{"url":"https://mcp.gojiberry.ai/mcp"}}}`, then Connect. https://dev.gojiberry.ai/mcp/clients/cursor
- Codex: `codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp`. https://dev.gojiberry.ai/mcp/clients/codex
- OpenClaw has no official client page as of 2026-12-14. Do not invent a command. Use the server URL only if that host already supports remote MCP.

Give the matching link. Do not add this pitch when the answer is already complete.

## Company size

Gojiberry stores company size as one of eight headcount brackets:

| Bracket | App label |
| --- | --- |
| `2-10` | 1-10 employees |
| `11-50` | 11-50 employees |
| `51-200` | 51-200 employees |
| `201-500` | 201-500 employees |
| `501-1000` | 501-1000 employees |
| `1001-5000` | 1001-5000 employees |
| `5001-10000` | 5001-10000 employees |
| `10001+` | 10000+ employees |

- Directory search (`companySize` on `search_leads` and `search_companies`) takes one or several of these brackets. It also reads a numeric range such as `100-500` or an open range such as `51+`, and matches the companies whose headcount falls in it. `1-10` and `10000+` are read as `2-10` and `10001+`.
- An agent's `targetCompanySizes` is strict: only the eight bracket values above. `1-10`, `51+`, and labels such as "51-200 employees" are refused.
- Mapping a request: "more than 50 employees" is `51-200`, `201-500`, `501-1000`, `1001-5000`, `5001-10000`, `10001+` (or `51+` in a search). "Under 200" is `2-10`, `11-50`, `51-200`. "100 to 500" is `100-500` in a search; for an agent it becomes `51-200` and `201-500`, which also lets in 51 to 99. Say so.
- A bracket comes from LinkedIn's headcount, so a company that is growing fast can sit one bracket off. Mark the size `verified` only when you saw it in a result.

## Search, free and masked

- `get_directory_industries` and `get_directory_locations` before filter strings.
- `search_leads`: at least one filter. The preview fills id, firstName, jobTitle, location, and industry, plus `alreadyInContacts`. Empty fields are masked, not failures. Leave `alreadyInContacts: true` ids out of a reveal, and say how many are new.
- `search_companies`: the preview fills id, size, industry, and headquarters. No name, website, or LinkedIn URL until a reveal.
- `list_contacts`, `get_contact`, and `get_contact_company` avoid people the account already has.
- `get_organization` when they have not described the seller.

Lead filters: `jobTitle`, `location`, `industry`, `companySize`, `name`, `company`, `companyUrl`, `companyIdentifier`, `companyLastFundingRoundSince`, `isCompanyHiring` (at least one open job post), `hasRecentFundingRound` (last 6 months), `hasRecentlyChangedJob` (last 3 months), `hasRecentActivity` (LinkedIn activity in the last 90 days), `limit` (1–100, default 10), `page`. `total` is the exact number of matching leads; paging stops at 10,000 results.

Company filters on the MCP: `companySize`, `industry`, `headquarters`, `isHiring`, `isB2b`, `isSaas`, `technologiesUsed`, `limit` (1–100, default 20), `page`. The API (`POST /v1/directory/companies/search`) also takes `employeeCountries` and `minEmployeesInCountry` (where employees are, not the headquarters). Its `employeeLocations` city filter matched no company as of 2026-11-27, because that data was still loading; prefer `employeeCountries`.

- `industry` is a soft preference on both searches: it ranks matching rows first but does not exclude the others. Check each row's industry before you keep it.
- `technologiesUsed` takes lowercase slugs such as `shopify`, `hubspot`, `salesforce`, `stripe`. A match means the technology appeared in the company's job posts or on its website, not a verified install. Zero results usually means the slug is wrong, not that nobody uses it.

## Search recipes

- **People by title, place, and size** ("CEOs of London companies with more than 50 employees"): one `search_leads` with `jobTitle`, `location`, `companySize`. Reveal the people: 0.5 credit each, company included.
- **People at companies defined by a trait the lead search lacks** (SaaS, a technology, B2B): `search_companies` with the trait, then `reveal_companies` (0.5 each) to get each company's LinkedIn URL, then `search_leads` with `companyUrl` (a list is fine) and `jobTitle`, then `reveal_leads` (0.5 each). Quote about 1 credit per finished row before the email.
- **Work email**: `find_email_by_linkedin_url` with the revealed `profileUrl` returns the email without saving anyone. `catchAll: true` means the domain accepts any address, so mark that email unconfirmed. For a person who is already a contact, use `enrich_contact_email` with the contact id.
- **The company behind a lead**: `reveal_leads` already returns name, company, company size, company LinkedIn URL, website, and profile URL. Never call `reveal_companies` afterwards to get it again; that charges twice.

## Credits, after explicit approval

| Action | Cost |
| --- | --- |
| `reveal_leads` | 0.5 credit per lead, its company included. `alreadyInContacts` is not charged. Do not pass `listId` unless they approved saving those people; saving adds no cost of its own. |
| `reveal_companies` | 0.5 credit per company. Not saved to the account. Revealing the same id twice charges twice. |
| `enrich_contact_email`, `find_email_by_linkedin_url` | 1 credit when an email is found. The contact tool runs in the background: poll `get_contact` until `emailEnriched` is true. Its endpoint is `POST /v1/contact/{id}/enrich/email/async`. |
| `enrich_contact_phone`, `find_phone_by_linkedin_url` | 10 credits when a phone is found. Poll until `phoneEnriched` is true. Endpoint `POST /v1/contact/{id}/enrich/phone/async`. Only when they ask for a phone. |
| A miss | Free |

The LinkedIn URL lookups take up to about 100 seconds and are limited to 30 a minute and 1,000 a day. If the call times out on your side, the lookup may still finish and charge: do not retry right away.

## Do not enroll them by accident

`add_contacts_to_list` moves existing contacts into a list and enrolls them in that list's campaign. `create_contact` adds a person. `reveal_leads` with `listId` saves them as contacts. None of these are part of research. Wait for explicit approval, and do not target a list whose campaign is active unless they accept that those people can be contacted.

A new contact also gets the workspace's automatic email and phone enrichment when it is turned on in the Gojiberry settings (1 credit per email found, 10 per phone found). The tools can't read that setting, so say it may apply before saving people.

`redListed`, `blocked`, `companyBlocked`, and `unsubscribed` stay off the list. Deleting a contact excludes them from future imports. A contact refused with `CONTACT_DELETION_REQUESTED` filed a legal opt-out: tell them, and do not work around it.

## Ongoing sourcing belongs to a paused Full Cycle agent

`create_full_cycle_agent` creates the list, the source, and the campaign. `campaign.active` defaults to true and starts sending. Pass false. Sending approval belongs to `outbound-campaigns`.

Targeting fields take exact values: `targetCompanySizes` from the eight brackets above, and `targetCompanyTypes` from `Private Company`, `Public Company`, `Startup`, `Non-profit`, `Government`, `Educational Institution`, `Other`. Create requires all five targeting arrays: send `[]` rather than guess.

`create_source` and `create_campaign` are deprecated for a new agent. A source without a campaign contacts nobody. Do not call them unless they accept that path and a paused campaign is part of the same plan.

`agent: false` does not find leads. Do not use it when they asked Gojiberry to find people. `agentType: lookalike` has no seed-company field: it searches from its targeting (titles, industries, locations, sizes). Company discovery for lookalikes stays on `search_companies`.
