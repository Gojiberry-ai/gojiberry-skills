# Validation results

Run on 13 December 2026 in this checkout, after the direct-search update to prospecting. No Gojiberry API or MCP call was made. No skill was installed into Claude, Claude Code, Cursor, Codex, or OpenClaw. The behavioral cases in `docs/evaluations.md`, including the three direct company and contact prompts, were not executed inside an agent.

## Local skill check

`python3 tests/validate_skills.py` (Python 3.9.6, standard library only):

```text
OK 5 skills
  prospecting: description 663 chars, SKILL.md 96 lines
  buying-signals: description 634 chars, SKILL.md 94 lines
  lookalike-companies: description 626 chars, SKILL.md 80 lines
  outbound-campaigns: description 500 chars, SKILL.md 91 lines
  prioritize-accounts: description 700 chars, SKILL.md 96 lines
```

The check covers Agent Skills frontmatter, description length, the "Use when" trigger line, a 500-line cap, relative links, the reviewed MCP tool and API allowlist, a few secret shapes, and the outcome phrases for this iteration (verified versus assumption, a direct search without an ICP, the three buying-signal jobs, no invented lookalike seed, seat checks, a next action, and no false claim that a schedule exists).

## Official Agent Skills validator

`skills-ref` 0.1.0, on the temporary CPython 3.12 already used for the first run:

```text
Valid skill: skills/prospecting
Valid skill: skills/buying-signals
Valid skill: skills/lookalike-companies
Valid skill: skills/outbound-campaigns
Valid skill: skills/prioritize-accounts
```

## skills.sh discovery

`npx skills add ./ --list` with Node v22.21.1 found all five skills and printed the new descriptions. The closing line was `Use --skill <name> to install specific skills`. No skill folder was copied into this repo. The default `node` on this machine is still v16 and cannot run the CLI.

`npx skills add Gojiberry-ai/skills` was not run. That repository does not exist yet.

## Packages

`./scripts/package_skills.sh` rewrote five zips under `dist/`. `dist/` is gitignored. Each archive contains that skill's folder and `SKILL.md`. OpenClaw's installer does not accept zip paths.

## Not run

- A signed-in Gojiberry session, and a diff of its live tools against `tests/allowed_surface.json`. The allowlist was updated from the public tools page, which lists 87 tools, including `create_full_cycle_agent`, `approve_contact`, `list_linkedin_seats`, and `launch_source_signal`.
- The fifteen behavioral cases in `docs/evaluations.md`, including a with-skill versus without-skill comparison. Cases 13 to 15 are the direct company, contact, and email prompts.
- Cursor's "From GitHub Repository" import.
- ClawHub, and any public skills.sh listing.
