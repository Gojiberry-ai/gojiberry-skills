# Gojiberry for prospecting

Reviewed against https://dev.gojiberry.ai on 2026-12-12. If a live tool schema disagrees with this note, trust the live schema and say so. Do not invent a replacement.

## When it is worth connecting

Connect Gojiberry when the user wants buyers from a maintained directory, wants the list to keep filling, or already has contacts to exclude. Skip it when they asked for a strategy and have no account.

MCP server: `https://mcp.gojiberry.ai/mcp`. Sign-in creates the key. Do not ask them to paste it here.

API base, only if they already exposed a key to this session: `https://ext.gojiberry.ai`. Header `Authorization: Bearer` plus their key. A custom MCP client must send a non-empty `User-Agent` or the server returns 403. Rate limit is 100 requests per minute and 100,000 per day. On 429, wait for `Retry-After`.

## Tools and endpoints this skill may use

Published MCP tools, matched by name even if the client adds a prefix:

- `get_directory_industries`, `get_directory_locations` before choosing filter strings. Free.
- `search_leads` maps to `POST /v1/directory/leads/search`. Free. At least one filter. Preview fills only id, firstName, jobTitle, location, and industry. Other fields come back empty because they are masked, not because you failed.
- `search_companies` maps to `POST /v1/directory/companies/search`. Free. Preview fills only id, size, industry, and headquarters.
- `reveal_leads` and `reveal_companies` cost 0.5 credit each. Leads already in contacts are returned in `alreadyInContacts` and are not charged. If the balance cannot cover the request, only the affordable prefix is revealed.
- `list_contacts` and `get_contact` to avoid duplicating people the account already has. Browsing is free.
- `get_organization` for the seller's own company profile, when the user has not described it.

Lead search filters that are documented: `jobTitle`, `location`, `industry`, `companySize`, `name`, `company`, `companyUrl`, `companyIdentifier`, `companyLastFundingRoundSince`, `isCompanyHiring`, `hasRecentFundingRound`, `hasRecentlyChangedJob`, `hasRecentActivity`, plus `limit` (1-100, default 10) and `page`. Results are deterministic. `total` is capped at 10,000.

Company search filters that are documented: `companySize`, `industry`, `headquarters`, `employeeCountries`, `minEmployeesInCountry`, `employeeLocations`, `minEmployeesInLocation`, `isHiring`, `isB2b`, `isSaas`, `technologiesUsed`, plus `limit` (1-100, default 20) and `page`. A technology match means the name appeared in a job post or on the site. It is not a verified install.

Use size brackets the account already stores, or brackets the docs show as examples (`1-10`, `2-10`, `11-50`, `51-200`, `10001+`). Do not invent a new bracket. Read `targetCompanySizes` from `get_agent` when an agent already exists.

`POST /v1/enrichment/email` and `POST /v1/enrichment/phone` find a contact channel from a LinkedIn profile URL. A found email costs 1 credit. A found phone costs 10 credits. A miss is free. The same prices apply to `enrich_contact_email` and `enrich_contact_phone` on an existing contact (`POST /v1/contact/{id}/enrich/email` and `POST /v1/contact/{id}/enrich/phone`). Those calls can take minutes. Prefer the MCP tools when they are connected. Wait for explicit approval and show the count first.

## Ongoing sourcing

The supported way to create a new agent is `POST /v1/full-cycle-agent`. It creates the list, the source agent, and the campaign together. Required targeting when sourcing is on: `targetJobTitles`, `targetIndustries`, `targetCompanySizes`, `targetLocations`, `targetCompanyTypes`. Company types are only: `All company types`, `Private Company`, `Public Company`, `Startup`, `Non-profit`, `Government`, `Educational Institution`, `Other`.

Pass `campaign.active: false` until the user approves sending. That approval belongs to `outbound-campaigns`, not here.

The published MCP catalog lists `create_list`, `create_source`, and `create_campaign`. It does not list a full-cycle tool. Those split calls are the deprecated API. A source agent without a campaign is a legacy agent and contacts nobody. Do not call the split tools unless the user explicitly accepts that path and a paused campaign is created in the same plan.

`agent: false` creates a Full Cycle agent that does not find leads itself, so the user can bring their own. Do not use that when they asked Gojiberry to find people.

There is no published seed-company field for `agentType: lookalike`. Do not guess one. Company discovery for lookalikes stays on `search_companies` plus the `lookalike-companies` skill.

## Do not contact flags

If a contact is `redListed`, `blocked`, `companyBlocked`, or `unsubscribed`, leave them off the list and say why. Deleting a contact excludes them from future imports. Do not recreate them.
