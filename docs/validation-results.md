# Validation results

Run on 14 December 2026, after checking every product fact in the skills against the source of the Gojiberry MCP server and of the external API. No Gojiberry API or MCP call was made. Four behavioral cases were then run in Cursor with and without the skills (below).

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

## Not run

- A signed-in Gojiberry session, and a diff of its live tools against `tests/allowed_surface.json`.
- The other eleven behavioral cases in `docs/evaluations.md`.
- Cursor's "From GitHub Repository" import.
- ClawHub, and any public skills.sh listing.
