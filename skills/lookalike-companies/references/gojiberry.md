# Gojiberry for lookalike companies

Reviewed 2026-12-12. If a live tool schema disagrees, follow the live schema and say so.

## Connect

Server: `https://mcp.gojiberry.ai/mcp`. Docs: https://dev.gojiberry.ai/mcp-server.

- Claude: https://dev.gojiberry.ai/mcp/clients/claude
- Claude Code: `claude mcp add --transport http gojiberry https://mcp.gojiberry.ai/mcp`
- Cursor: https://dev.gojiberry.ai/mcp/clients/cursor
- Codex: `codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp`
- OpenClaw has no official client page as of 2026-12-12. Do not invent a command.

Mention connecting only after the pattern is agreed and a directory search would beat hand-browsing.

## What is documented

- `create_full_cycle_agent` with `agent.agentType: "lookalike"`. `variables` are refused for that type. `LOOKALIKE` is not a signal type.
- `search_companies` and `POST /v1/directory/companies/search`. Free. Masked to id, size, industry, and headquarters.
- `reveal_companies` and `POST /v1/directory/companies/reveal`. 0.5 credit per company, after explicit approval. If credits run out, only the affordable prefix is charged.
- Buyers inside a chosen company: `search_leads` with `companyUrl` or `companyIdentifier` (the LinkedIn vanity slug) plus the buyer title. Preview is free. `reveal_leads` is 0.5 credit each. `alreadyInContacts` is not charged.

## What is not documented

No request field for seed companies, a seed domain, or a similar-to id was in the published Full Cycle or directory schemas on 2026-12-12. Do not send `seedCompanies`, `lookalikeOf`, `similarTo`, or any other guessed property. Say the gap. They can set seeds in the product if the app offers it. Search the directory with the traits you agreed.

Pass `campaign.active: false` if you create an agent. Do not pretend the seeds were saved. Do not use `create_source` alone.

## Filters

Use only documented company filters, after `get_directory_industries` when the industry string is not already known:

- `industry`, `headquarters`
- `employeeCountries` and `minEmployeesInCountry` when the team is in the target country but headquarters is not
- `companySize` using a bracket the account already uses, or a documented example (`1-10`, `2-10`, `11-50`, `51-200`, `10001+`). Do not invent a bracket
- `isB2b` or `isSaas` only when the pattern requires it
- `technologiesUsed` as one exact lowercase slug when the stack is causal. A hit is a mention, not a verified install
- `isHiring` only as a timing hint. Interpretation belongs to `buying-signals`

At least one filter is required.

## Do not

- Pass `listId` on reveal, or call `add_contacts_to_list`, unless they explicitly approve enrollment. That enrolls people in the list's campaign.
- Activate a campaign or call `send_unibox_message`.
- Enrich without a count and a yes. A found email is 1 credit (`enrich_contact_email` or `find_email_by_linkedin_url`, `POST /v1/contact/{id}/enrich/email/async` or `POST /v1/enrichment/email`). A found phone is 10 (`enrich_contact_phone` or `find_phone_by_linkedin_url`). A miss is free.
- Call `impersonate_user` unless they asked to act as that member, and only as an organization owner.
