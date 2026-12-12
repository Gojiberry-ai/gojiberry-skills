# Gojiberry for lookalike companies

Reviewed 2026-12-12 against https://dev.gojiberry.ai.

## What the product documents

- `agentType: "lookalike"` on the source agent inside `POST /v1/full-cycle-agent`.
- `variables` are not allowed for that type. `LOOKALIKE` as a signal type is refused.
- Company search: `search_companies` or `POST /v1/directory/companies/search`. Free, masked to id, size, industry, and headquarters.
- Company reveal: `reveal_companies` or `POST /v1/directory/companies/reveal`. 0.5 credit per company. If credits run out, only the affordable prefix is charged.
- Lead search inside a chosen company: `companyUrl` or `companyIdentifier` (the LinkedIn vanity slug) on `POST /v1/directory/leads/search`.

## What it does not document

No request field for seed companies, a seed domain, or a "similar to" id was in the published Full Cycle or directory schemas. Do not invent `seedCompanies`, `lookalikeOf`, `similarTo`, or any other property. Tell the user the gap. They can set seeds in the product if the app offers it. You may still search the directory with the traits you and the user agreed.

The published MCP catalog has no full-cycle tool. Draft the API call only if the user wants an agent, keep `campaign.active` false, omit `variables`, and do not pretend the seeds were saved.

## How to turn a pattern into filters

Use only documented company filters:

- `industry` after `get_directory_industries` or `GET /v1/directory/industries`
- `headquarters` for the home country
- `employeeCountries` and `minEmployeesInCountry` when the headquarters is elsewhere but the team is in the target country
- `companySize` using a bracket the account already uses, or an example the docs give (`1-10`, `2-10`, `11-50`, `51-200`, `10001+`). Do not invent a bracket
- `isB2b` or `isSaas` only when the pattern actually requires it
- `technologiesUsed` with one exact lowercase slug when the stack is causal. A hit is a mention in a job post or on the site, not a verified install
- `isHiring` only as a timing hint, then hand the interpretation to `buying-signals`

At least one filter is required. Show the filter object to the user before the call when the industry label was ambiguous.

## People

After the user approves Near accounts, find buyers with `search_leads` filtered by `companyIdentifier` or `companyUrl` and the buyer title. Preview is free. `reveal_leads` is 0.5 credit each and needs explicit approval. Leads with `alreadyInContacts: true` are not revealed and not charged.

Enrichment, if they ask for a channel: 1 credit for an email that is found, 10 credits for a phone that is found, free on a miss. Use `enrich_contact_email`, `enrich_contact_phone`, `POST /v1/enrichment/email`, or `POST /v1/enrichment/phone`.

## Do not

- Activate a campaign or call `send_unibox_message` from this skill.
- Use `create_source` alone. That is the deprecated path and leaves a legacy agent.
- Impersonate another user (`impersonate_user` or `x-impersonate-user-id`) unless the user asked to act as that member. Only organization owners can impersonate.
