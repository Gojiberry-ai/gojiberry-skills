# Gojiberry for lookalike companies

Checked on 2026-12-14 against the Gojiberry MCP server code and the platform's external API and lookalike agent code. If a live tool schema disagrees, follow the live schema and say so.

## Connect

Server: `https://mcp.gojiberry.ai/mcp`. Docs: https://dev.gojiberry.ai/mcp-server.

- Claude: https://dev.gojiberry.ai/mcp/clients/claude
- Claude Code: `claude mcp add --transport http gojiberry https://mcp.gojiberry.ai/mcp`
- Cursor: https://dev.gojiberry.ai/mcp/clients/cursor
- Codex: `codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp`
- OpenClaw has no official client page as of 2026-12-14. Do not invent a command.

Mention connecting only after the pattern is agreed and a directory search would beat hand-browsing.

## Company search

- `search_companies` and `POST /v1/directory/companies/search`. Free. Masked to id, size, industry, and headquarters: no name, website, or LinkedIn URL.
- `reveal_companies` and `POST /v1/directory/companies/reveal`. 0.5 credit per company returned, after explicit approval. Revealing the same id twice charges twice. If credits run out, only the affordable prefix is revealed and charged. Revealed companies are not saved to the account.
- Buyers inside a chosen company: `search_leads` with `companyUrl` (from the reveal) or `companyIdentifier` (the LinkedIn vanity slug) plus the buyer title. Preview is free. `reveal_leads` is 0.5 credit each and already includes the company. `alreadyInContacts` is not charged.

## Lookalike agents

`create_full_cycle_agent` with `agent.agentType: "lookalike"` creates an agent that finds people like an ideal lead. It reads only the targeting fields: `targetJobTitles`, `targetIndustries`, `targetLocations`, `targetCompanySizes`, plus the optional `mandatoryKeywords` and `ignoredCompanies`. In the app, those fields are filled from a sample LinkedIn profile; nothing else is stored.

- There is no seed-company, seed-domain, or similar-to field anywhere. Do not send `seedCompanies`, `lookalikeOf`, `similarTo`, or any other guessed property.
- `variables` are refused for that type. `LOOKALIKE` is not a signal type you can send.
- Pass `campaign.active: false`. Do not use `create_source` alone.

So the bridge from this skill is the targeting: the shared traits of the best customers become industries, locations, and company sizes, and the buyer you agreed becomes the titles. Say that the agent matches people on those traits, not on resemblance to named customers.

## Company size

Company size is one of eight brackets: `2-10` (shown as 1-10 in the app), `11-50`, `51-200`, `201-500`, `501-1000`, `1001-5000`, `5001-10000`, `10001+`.

- In `search_companies`, `companySize` takes those brackets, a numeric range such as `100-500`, or an open range such as `501+`.
- In an agent's `targetCompanySizes`, only the eight bracket values are accepted.
- Map the customers' real headcounts onto brackets: best customers at 120, 180, and 340 employees are `51-200` and `201-500`. Do not widen past the brackets the evidence supports.

## Filters

Use these company filters, after `get_directory_industries` when the industry string is not already known:

- `industry` ranks matching companies first but does not exclude the rest. Check each row's industry before you tier it.
- `headquarters`.
- `employeeCountries` and `minEmployeesInCountry` when the team is in the target country but the headquarters is not. These are on the API only, not on the MCP tool.
- `companySize`, as above.
- `isB2b` or `isSaas` only when the pattern requires it.
- `technologiesUsed` as one exact lowercase slug when the stack is causal. A hit means the technology appeared in a job post or on the website, not a verified install. Zero results usually means a wrong slug.
- `isHiring` only as a timing hint. Interpretation belongs to `buying-signals`.

At least one filter is required.

## Do not

- Pass `listId` on reveal, or call `add_contacts_to_list`, unless they explicitly approve enrollment. That enrolls people in the list's campaign, and new contacts can trigger the workspace's automatic email and phone enrichment.
- Call `reveal_companies` again for companies whose leads you already revealed.
- Activate a campaign or call `send_unibox_message`.
- Enrich without a count and a yes. A found email is 1 credit (`enrich_contact_email` or `find_email_by_linkedin_url`, `POST /v1/contact/{id}/enrich/email/async` or `POST /v1/enrichment/email`). A found phone is 10 (`enrich_contact_phone` or `find_phone_by_linkedin_url`). A miss is free.
- Call `impersonate_user` unless they asked to act as that member, and only as an organization owner.
