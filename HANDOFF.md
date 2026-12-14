# Handoff

Public repository: [Gojiberry-ai/gojiberry-skills](https://github.com/Gojiberry-ai/gojiberry-skills). Install with `npx skills add Gojiberry-ai/gojiberry-skills`. Do not publish to skills.sh or ClawHub from this checkout without a separate decision.

Validation detail is in `docs/validation-results.md`. Behavioral cases are in `docs/evaluations.md`.

## Checked against the product code (14 December 2026)

Every product fact the skills state was checked against the source of the Gojiberry MCP server and of the external API (its routes, request validation, search, and scoring code). What that settled:

1. **Company sizes.** Eight brackets: `2-10` (labelled 1-10 in the app), `11-50`, `51-200`, `201-500`, `501-1000`, `1001-5000`, `5001-10000`, `10001+`. An agent's `targetCompanySizes` accepts only those. Directory search also reads numeric and open ranges such as `100-500` or `51+`. The skills used to list five examples and say no full list existed.
2. **Lookalike seeds.** No seed-company field exists in the app or the API. A lookalike agent searches from its targeting fields; the app fills them from a sample LinkedIn profile.
3. **Scores.** `total_scoring` is `scoring × 1.5 + intent_scoring × 0.5`, or `scoring × 3` without an intent score, rounded, so always 0–3. It is not a sum, and the `scoreFrom` / `scoreTo` filter works on it.
4. **Signal values.** The MCP validates and cleans values and rejects the whole call on a bad one. The raw API stores anything. The MCP also refuses `EVENT_KEYWORD`, `GROUP_KEYWORD`, and `YOUR_COMPANY` on create, and reads `options` only on `NEW_DECISION_MAKER`. The API also reads `HIRING` departments.
5. **Enrichment paths.** The async routes are what the MCP uses. The older sync routes still exist; the skills keep the async ones.
6. **`isManual`.** Not on create, default false, set by update. Confirmed.
7. **`inMail`.** Update only. Confirmed.
8. **Reveal.** A lead reveal (0.5) includes the company. Calling `reveal_companies` afterwards charges twice. A masked company preview has no name, so searches that start from companies cost about 1 credit per finished row.
9. **Search filters.** `industry` is a soft boost on both searches. `employeeCountries` and `minEmployeesInCountry` are on the API, not on the MCP tool. `employeeLocations` matched no company as of 27 November 2026. A technology match comes from job posts or the company's website.
10. **Outbound skeleton.** It now carries four signals and real size brackets. An agent with no signals tops its list up once and then stops sourcing.

## Still open

1. **IP.** `LICENSE` says `Copyright (c) 2026 SUPERFRUITS SAS`. Confirm SUPERFRUITS SAS owns this copyright. MIT stays unless legal says otherwise.
2. **Live tool list.** Settled on 14 December 2026 with a test account: all 61 allowlisted tools are live (90 in total). Creating a paused campaign was not exercised, because the test account had no connected seat. Rerun that once a seat is connected (`docs/validation-results.md`).
3. **Triggering.** Skill folders are discovered by the skills CLI. They were not loaded inside Claude, Claude Code, Cursor, Codex, or OpenClaw. Run `docs/evaluations.md` cases 1, 3, 7, and 9 in one client.
4. **Cursor import.** `.cursor-plugin/marketplace.json` uses `source: "."`. Not click-tested.
5. **OpenClaw MCP.** Gojiberry's client pages cover Claude, Claude Code, Cursor, and Codex, not OpenClaw. Do not document a command until one exists.

## Optional later

- GitHub Release with `dist/*.zip`. `./scripts/package_skills.sh` rebuilds them.
- ClawHub publish, one skill folder at a time.
- Cursor marketplace submission. The manifest is a starting point, not a submission.
- Advanced qualification, LinkedIn import, AI template writes, and webhook tools exist on the MCP server and are intentionally unused by these skills.

## When the product changes

1. Re-check the facts above against the MCP server and API source.
2. Update `tests/allowed_surface.json` (tools, API paths, `company_sizes`) and the `references/gojiberry.md` of each affected skill.
3. Run `python3 tests/validate_skills.py`.

## Do not

- Do not commit `.env` files, API keys, or seat cookies.
- Do not widen a skill with an endpoint that is only in an internal doc.
- Do not turn `campaign.active` on in examples.
- Do not approve a queue of contacts, or add them to a list, as a way to start outreach. `approve_contact` and `add_contacts_to_list` can both put people into a campaign.
