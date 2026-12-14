# Validation results

Run on 14 December 2026, after checking every product fact in the skills against the source of the Gojiberry MCP server and of the external API. No Gojiberry API or MCP call was made. No skill was loaded inside Claude, Claude Code, Cursor, Codex, or OpenClaw. The behavioral cases in `docs/evaluations.md` were not executed inside an agent.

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

## Not run

- A signed-in Gojiberry session, and a diff of its live tools against `tests/allowed_surface.json`.
- The fifteen behavioral cases in `docs/evaluations.md`, including a with-skill versus without-skill comparison. Cases 13 to 15 are the direct company, contact, and email prompts.
- Cursor's "From GitHub Repository" import.
- ClawHub, and any public skills.sh listing.
