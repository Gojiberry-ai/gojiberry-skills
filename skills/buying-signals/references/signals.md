# Gojiberry signal types

Source: `POST /v1/full-cycle-agent` variable schema, reviewed 2026-12-12. Each variable is `{ "type", "value" }`. One keyword, one URL, or one technology per variable.

## Keyword signals

People who liked or commented on recent LinkedIn posts containing the keyword.

- `SEARCH_KEYWORD` is the type the app creates. Value is one to three words wrapped in double quotes. The JSON value is `"\"cold email\""`, which is the string `"cold email"` including the quote characters.
- `SEARCH_KEYWORD_COMMENT`, `SEARCH_KEYWORD_LIKE`, and `SEARCH_KEYWORD_POST` use the same value and are legacy. Prefer `SEARCH_KEYWORD`.

The URL must be a LinkedIn page, not a website and not a name. Strip `/about/`, `/posts/`, and query strings.

- `COMPETITOR_PAGE_URL`: `https://www.linkedin.com/company/<slug>`. `/school/` works. `/showcase/` does not.
- `INFLUENCER_PAGE_URL`: `https://www.linkedin.com/in/<slug>`.
- `YOUR_PROFILE`: the user's own profile URL, same `/in/` shape.
- `YOUR_COMPANY` is legacy. Use `COMPETITOR_PAGE_URL` with the user's own company page.

## Signals on the user's LinkedIn account

Set `needsUserToken: true` and `linkedinSeatId`. Leave both unset on every other type.

- `VISITED_PROFILE`: people who viewed that seat's profile. The seat needs LinkedIn Premium or Sales Navigator. Value: `true`.
- `YOUR_COMPANY_FOLLOWERS`: followers of the company page. The seat's account must be an admin. Value is the page URL with the numeric company id, for example `https://www.linkedin.com/company/107433042`.

## Event signals

Value is always `true`. Do not put a round name, a job title, or a sentence in `value`. Targeting (`targetJobTitles`, `targetIndustries`, `targetLocations`, `targetCompanySizes`) chooses the people. Each event signal runs at most once every 72 hours.

- `RECENT_ACTIVITY`: people in the targeting who are active on LinkedIn.
- `RECENTLY_CHANGED_JOB`: people in the targeting who recently started a job.
- `NEW_DECISION_MAKER`: a new Director-level or higher role. `options: { "seniority": "vpPlus" }` narrows it to VP and above. This is the only type whose `options` the API reads.
- `RECENT_FUNDING_EVENT`: people at companies that recently raised.
- `HIRING`: people at companies that are hiring.
- `HIRING_SURGE`: people at companies whose hiring is growing fast.

## Technology

- `TECHNOLOGY`: people in `targetJobTitles` at companies tied to one technology. `targetJobTitles` is required for this signal. Value is one lowercase slug with spaces and punctuation kept, such as `hubspot` or `google analytics`. Matching is exact and case-insensitive. `google-analytics` and `Google Analytics 4` find nothing. Same slugs as `technologiesUsed` on `POST /v1/directory/companies/search`. A match means the name showed up in a job post or on the site, not a verified install.

## Do not send

- `LOOKALIKE`: refused. Set `agentType` to `lookalike` instead. The public schema does not document a seed-company field. Do not invent one.
- `WEBSITE_VISITOR`: set `agentType` to `website-visitor`. The visitor signal is added for you and occupies one of the 15 slots, so other variables max out at 14. `maxCreditUsage` applies to website-visitor agents only.
- `JOB_SEARCH`: refused for now.
- `EVENT_KEYWORD` and `GROUP_KEYWORD`: accepted, never run, find nobody.

## Counts and flags

- Omit `variables`, or send an empty list, and the Full Cycle agent is still created. An autopilot with no variables has nothing to run.
- When you send at least one signal, send 4 to 15, or 4 to 14 for website-visitor.
- `enabled: false` keeps a signal without running it.
- `minLeadScore` is 0 to 1. The docs say teams usually use 0.6 or 0.8.
- The MCP tools page (2026-12-12) says `create_full_cycle_agent` and `create_source` check each value against that type's format before the call. An earlier schema page said the API stored bad values anyway. If the live tool rejects a value, fix the format. Do not invent a type. Launching one existing signal now is `launch_source_signal` (`POST /v1/agent/{id}/launch`), 10 credits even when nobody is found, and needs explicit approval.

## Agent types

`autopilot` (default), `lookalike`, `website-visitor`. Lookalike agents must not include `variables`.
