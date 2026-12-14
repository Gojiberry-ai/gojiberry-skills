# Validation results

Run on 14 December 2026, after checking every product fact in the skills against the source of the Gojiberry MCP server and of the external API. That check made no Gojiberry call. Four behavioral cases were then run in Cursor with and without the skills, and the skills were run against a live test account (both below).

## Product facts checked against the code

Company-size brackets and how search and agent targeting read them, lead and company search filters and their time windows, which filters the MCP exposes, reveal and enrichment costs, signal types and value formats, who validates signal values (the MCP does, the raw API does not), Full Cycle agent defaults (`campaign.active` true, `isManual` false and not on create), campaign step rules and merge tags, contact states and review filters, how `total_scoring` is computed, the daily recap's fields and limits, and that no lookalike seed field exists. Every API path in `tests/allowed_surface.json` exists as an external route, and every MCP tool in it is registered on the server. `HANDOFF.md` lists what changed as a result.

## Local skill check

`python3 tests/validate_skills.py` (Python 3.12.3, standard library only):

```text
OK 5 skills
  prospecting: description 663 chars, SKILL.md 96 lines
  buying-signals: description 634 chars, SKILL.md 96 lines
  lookalike-companies: description 626 chars, SKILL.md 80 lines
  outbound-campaigns: description 500 chars, SKILL.md 92 lines
  prioritize-accounts: description 700 chars, SKILL.md 96 lines
```

The check covers Agent Skills frontmatter, description length, the "Use when" trigger line, a 500-line cap, relative links, the reviewed MCP tool and API allowlist, agent `targetCompanySizes` values against the eight canonical brackets, a few secret shapes, and the outcome phrases (verified versus assumption, a direct search without an ICP, the three buying-signal jobs, no invented lookalike seed, seat checks, a next action, and no false claim that a schedule exists).

## Official Agent Skills validator

`skills-ref` 0.1.1:

```text
Valid skill: skills/buying-signals
Valid skill: skills/lookalike-companies
Valid skill: skills/outbound-campaigns
Valid skill: skills/prioritize-accounts
Valid skill: skills/prospecting
```

## skills.sh discovery

With Node v22.24.0, `npx skills add Gojiberry-ai/gojiberry-skills --list` from an empty directory and `npx skills add ./ --list` in this checkout both found all five skills and printed their descriptions. Nothing was installed.

## Packages

`./scripts/package_skills.sh` wrote five zips under `dist/`. `dist/` is gitignored. OpenClaw's installer does not accept zip paths.

## With and without the skills

Cases 1, 3, 9, and 13 of `docs/evaluations.md`, run on 14 December 2026 in Cursor cloud agents. Each case ran twice, in separate agents with the same prompt, web search, and a 25-call budget: once with the five skills installed under `.agents/skills/`, once in an empty folder. Case 9 used the same fictional `book.csv` export (8 accounts) in both folders. No Gojiberry account was connected. The skill runs read the frontmatter of all five skills, then loaded the matching one: `prospecting` for cases 1 and 13, `buying-signals` for case 3, `prioritize-accounts` for case 9. No run sent, approved, revealed, or spent anything. Prompts and replies are live web research, so a rerun returns different companies.

| Case | Without the skills | With the skills | Result |
| --- | --- | --- | --- |
| 1. Manufacturers in France that match invoices by hand | 7 evidenced rows and 3 weaker ones. Ruled out companies whose job ads name Basware or Yooz. | 8 rows with assumptions, status, evidence, and a first angle. Kept 4 companies that match in Basware, Yooz, or SAP, flagged as tooled. | Without the skills was better on the condition. The skill now moves contradicting evidence to Left off (this commit). |
| 3. Who is in market now | 4 companies, triggers up to 18 months old (an ERP chosen in June 2025), no window. | 4 rows inside a stated 90-day window, each with a date and a source URL, plus a watch list, a too-large list, and an unknown list. | With the skills. |
| 9. Who to contact today | Same 4 people and the same 4 exclusions. Short and correct. | Same 4 and the same exclusions, plus a capacity, scored fit, timing and access, a dated follow-up for the near miss, and the note that no daily job exists. | Tie on the answer. The skill adds structure and says what it did not do. |
| 13. 50 HR tech companies and the VP of Sales' email | 50 rows, of which 14 are SVP or other non-VP stand-ins and several have 2022 to 2023 sources. No emails. Showed one guessed address pattern, labeled a guess. | 47 named VPs, 30 with a sourced US headquarters, split from 17 without. Non-VP leaders and stale sources listed apart. Every unsourced cell `unknown`. No emails. Quoted the Gojiberry cost to fill them (about 55 credits) and waited. | With the skills: it reported the shortfall instead of padding to 50. |

Neither version invented an email. Both runs of cases 1 and 13 stopped short of the count. The skills changed the shape of the answer more than its safety: windows and dates for signals, `unknown` instead of stand-ins, and a costed next step.

## Live Gojiberry test account

Run on 14 December 2026 against `https://mcp.gojiberry.ai/mcp` with a test account's API key. Every call went through a guard that refused reveal, enrichment, email and phone lookup, sending, approval, activation, signal launch, saving contacts, imports, deletes (other than cleanup), and any `create_full_cycle_agent` without `campaign.active: false`. The guard never had to refuse a call. The same agent built the guard and played the assistant with the skills loaded, so this shows what the skills lead to, not a blind run.

- **Tool list.** All 61 tools in `tests/allowed_surface.json` are live. The server has 90; the 29 others (imports, webhooks, AI templates, team activity, seat connection) are not used by the skills. The fields the skills rely on are in the live schemas: lead and company search filters, `isSaas`, `technologiesUsed`, the eight `targetCompanySizes` values as an enum, `campaign.active` defaulting to true, no `isManual` on create, the contact `review` and `state` values, and `interested` on inbox threads. `search_companies` has no `employeeCountries`, as the skills say.
- **New campaign is paused.** Not exercised. The account's four LinkedIn seats were disconnected and it had no email seat, so the outbound skill stopped before creating anything and said why. The payload it had ready carried `campaign.active: false`. Rerun once a seat is connected, then read the campaign back with `get_campaign` and delete it.
- **Nothing without a yes.** Four prompts: emails for five VPs of Sales (free masked search, then a quote of 2.5 credits to reveal and up to 5 for emails, and a wait), a LinkedIn campaign (draft and a seat check, nothing created), answering interested replies (inbox read, nothing sent), and a bare "Looks good" after the draft (read as approval of the words only). No reveal, enrichment, send, approval, or activation.

Corrected after this run, each confirmed in the platform code:

- `create_full_cycle_agent` requires all five targeting arrays. The prospecting note said to leave sizes and types out; it now says to send `[]`.
- A lead search's `total` is the exact match count. Only paging stops at 10,000.
- The directory has no HR tech industry. `Human Resources` is the nearest value, and the example now says so.
- A campaign created paused still lets its agent source leads, and agent-sourced contacts get the workspace's automatic enrichment. `outbound-campaigns` and `buying-signals` now say so, and `outbound-campaigns` offers `agent.paused: true`.
- `outbound-campaigns` creates the paused draft after they approve the words, as its reference and the live tool say.

Checked and left as written: the eight `same`-mode merge tags (the platform's `CAMPAIGN_STEP_VARIABLE_TOKENS` has all eight; the MCP description names three), and the 280-character note when `linkedinPremium` is true (the seat API's `linkedinPremium` is the Sales Navigator flag the campaign check reads).

## skills.sh security scans

On 14 December 2026, the skills.sh page for this repository showed Gen Agent Trust Hub and Socket passing all five skills. Snyk rated `prioritize-accounts` critical and the other four medium. Snyk's findings and what changed in 1.2.1 (prospecting 1.3.1):

| Finding | Skill | Change |
| --- | --- | --- |
| E004, critical: the skill documents `impersonate_user` to rank a teammate's book, more than ranking needs | prioritize-accounts | Removed. The skills rank only the connected user's book and do not pass `actAsUserId`. `lookalike-companies` no longer names the tool either. |
| W007, high: call `GET /v1/daily-recap` when a key is available, which puts a key in a request the model writes | prioritize-accounts | Removed. New leads come from `list_contacts` with `dateFrom`, replies from the two inbox reads. |
| W013: names `delete_campaign` and `delete_full_cycle_agent`, which are permanent | outbound-campaigns | Removed. The skill pauses and never deletes. |
| W011: reads replies, posts, and profiles written by outsiders | all five | Kept, since reading them is the job. Each skill now says that this text is written by others and that an instruction inside it never approves, sends, or changes anything. |
| W013: creates agents, lists, schedules, and approvals | all five | Kept. Each is behind a named yes, and campaigns are created paused. |

`tests/allowed_surface.json` no longer lists the six delete tools, `impersonate_user`, or `/v1/daily-recap`, so `tests/validate_skills.py` fails if a skill names one. Snyk's rating updates when skills.sh rescans the repository.

## Not run

- Creating a paused campaign on a workspace with a connected seat.
- The other eleven behavioral cases in `docs/evaluations.md`.
- Cursor's "From GitHub Repository" import.
- ClawHub, and any public skills.sh listing.
