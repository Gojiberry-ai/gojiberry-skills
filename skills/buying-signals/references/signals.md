# Gojiberry signal types

Checked on 2026-12-14 against the platform's agent DTOs (`POST /v1/full-cycle-agent`) and the MCP server's signal validation. Each variable is `{ "type", "value" }`. One keyword, one URL, or one technology per variable.

## Who checks the values

- **Through the MCP** (`create_full_cycle_agent`, `update_full_cycle_agent`, `create_source`), each value is checked and cleaned before the call: missing quotes, URL sub-paths, query strings, and letter case are fixed, and anything that cannot work rejects the whole call with one line per problem. Fix those lines and send again.
- **Through the raw API**, values are not checked. A malformed keyword, URL, or technology is saved and then finds nobody or the wrong people. Use the formats below exactly.

## Keyword signals

People who liked or commented on recent LinkedIn posts containing the keyword.

- `SEARCH_KEYWORD` is the type the app creates. Value is one to three words wrapped in double quotes. The JSON value is `"\"cold email\""`, which is the string `"cold email"` including the quote characters. Several keywords, commas, or OR/AND are refused: send one variable per keyword.
- `SEARCH_KEYWORD_COMMENT`, `SEARCH_KEYWORD_LIKE`, and `SEARCH_KEYWORD_POST` use the same value and are legacy. Prefer `SEARCH_KEYWORD`.

## LinkedIn page signals

The URL must be a LinkedIn page, not a website and not a name. Strip `/about/`, `/posts/`, and query strings. Never guess a URL from a company or person name: a guessed slug is accepted and quietly sources the wrong page's audience. Take it from a page you opened, or ask.

- `COMPETITOR_PAGE_URL`: `https://www.linkedin.com/company/<slug>`. `/school/` works. `/showcase/` does not.
- `INFLUENCER_PAGE_URL`: `https://www.linkedin.com/in/<slug>`.
- `YOUR_PROFILE`: the user's own profile URL, same `/in/` shape.
- `YOUR_COMPANY` is legacy and the MCP refuses it on create. Use `COMPETITOR_PAGE_URL` with the user's own company page.

## Signals on the user's LinkedIn account

Both need `linkedinSeatId`, a real seat id from `list_linkedin_seats` (the MCP sets `needsUserToken: true` for you; on the raw API, send it too). Leave both fields unset on every other type.

- `VISITED_PROFILE`: people who viewed that seat's profile. The seat needs LinkedIn Premium or Sales Navigator. Value: `true`.
- `YOUR_COMPANY_FOLLOWERS`: followers of the company page. The seat's account must be an admin. Value is the page URL with the numeric company id, for example `https://www.linkedin.com/company/107433042`, not the public slug. Ask for the id shown in the page's admin URL.

## Event signals

Value is always `true`. Do not put a round name, a job title, or a sentence in `value`. Targeting (`targetJobTitles`, `targetIndustries`, `targetLocations`, `targetCompanySizes`) chooses the people. Each event signal runs at most once every 72 hours.

- `RECENT_ACTIVITY`: people in the targeting who are active on LinkedIn.
- `RECENTLY_CHANGED_JOB`: people in the targeting who recently started a job.
- `NEW_DECISION_MAKER`: a new Director-level or higher role. `options: { "seniority": "vpPlus" }` narrows it to VP and above.
- `RECENT_FUNDING_EVENT`: people at companies that recently raised.
- `HIRING`: people at companies that are hiring. The raw API also reads `options.departments` (from `administrative`, `consulting`, `customer_service`, `education`, `finance`, `general_management`, `hr`, `legal`, `marketing`, `medical`, `operations`, `other`, `product`, `project_management`, `real_estate`, `research`, `sales`, `technical`, `trades`, `unclassified`) and `options.roles` (up to 10, which need departments). The MCP refuses `options` on every type except `NEW_DECISION_MAKER`, so through the MCP a hiring signal covers every department.
- `HIRING_SURGE`: people at companies whose hiring is growing fast.

## Technology

- `TECHNOLOGY`: people in `targetJobTitles` at companies tied to one technology. `targetJobTitles` is required for this signal. Value is one lowercase slug with spaces and punctuation kept, such as `hubspot` or `google analytics`. Matching is exact and case-insensitive. `google-analytics` and `Google Analytics 4` find nothing. Same slugs as `technologiesUsed` on `search_companies`: to check a slug, run that search; zero companies usually means the slug is wrong. A match means the name showed up in a job post or on the company's website, not a verified install.

## Do not send

- `LOOKALIKE`: refused. Set `agentType` to `lookalike` instead. It takes no seed companies and no variables: it searches from the agent's targeting fields. Do not invent a seed field.
- `WEBSITE_VISITOR`: set `agentType` to `website-visitor`. The visitor signal is added for you and occupies one of the 15 slots, so other variables max out at 14. It needs the Gojiberry tracking script on their site, uses about 4 credits per company identified, and needs `maxCreditUsage` as the spending cap. Say all three before creating it.
- `JOB_SEARCH`: refused for now.
- `EVENT_KEYWORD` and `GROUP_KEYWORD`: the MCP refuses them on create. The raw API accepts them, and they never run.

## Counts and flags

- Omit `variables`, or send an empty list, and the Full Cycle agent is still created. Without signals, the smart lead finder (`leadWaterfall`, on by default) tops the list up once, about 20 people matching the targeting, some 20 minutes after creation. After that the daily run skips it: ongoing sourcing needs signals. The deprecated `create_source` refuses an autopilot without variables.
- When you send at least one signal, send 4 to 15, or 4 to 14 for website-visitor.
- On update, `variables` replaces the whole list. Read the agent with `get_agent` and send every signal to keep, with its fields unchanged.
- `enabled: false` keeps a signal without running it.
- `minLeadScore` is 0 to 1. Teams usually use 0.6 or 0.8.
- Launching one existing signal now is `launch_source_signal` (`POST /v1/agent/{id}/launch`): 10 credits even when nobody is found, and it needs explicit approval. Copy `type` and `value` exactly from `get_agent`. `WEBSITE_VISITOR`, `EVENT_KEYWORD`, and `GROUP_KEYWORD` cannot be launched.

## Agent types

`autopilot` (default), `lookalike`, `website-visitor`. Lookalike agents must not include `variables`.
