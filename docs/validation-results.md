# Validation results

Run on 12 December 2026 in this checkout. No Gojiberry API or MCP call was made. No skill was installed into Claude, Cursor, Codex, or OpenClaw.

## Local skill check

`python3 tests/validate_skills.py` (Python 3.9.6, standard library only):

```text
OK 5 skills
  prospecting: description 369 chars, SKILL.md 139 lines
  buying-signals: description 331 chars, SKILL.md 140 lines
  lookalike-companies: description 332 chars, SKILL.md 125 lines
  outbound-campaigns: description 335 chars, SKILL.md 146 lines
  prioritize-accounts: description 332 chars, SKILL.md 134 lines
```

PyYAML 6.0.3 parsed every frontmatter block. `name` matches the directory. Descriptions are 331–369 characters.

## Official Agent Skills validator

`skills-ref` 0.1.0 from [agentskills/agentskills](https://github.com/agentskills/agentskills) `skills-ref`, on a temporary CPython 3.12.16. The system Python is 3.9.6, and `skills-ref` requires Python 3.11 or newer. It is not on PyPI under that name.

```text
Valid skill: skills/prospecting
Valid skill: skills/buying-signals
Valid skill: skills/lookalike-companies
Valid skill: skills/outbound-campaigns
Valid skill: skills/prioritize-accounts
```

## skills.sh discovery

The `skills` CLI 1.10.1 requires Node.js 22.20 or newer. The default `node` on this machine is v16.13.0, and the CLI crashes there. The same command was run with a temporary Node v22.21.1:

```bash
npx skills add ./ --list
```

It found all five skills and printed their descriptions. The closing line was `Use --skill <name> to install specific skills`. No skill folder was copied into the repo or into the user skill directories.

`npx skills add Gojiberry-ai/skills` was not run. That repository does not exist yet.

## Packages

`./scripts/package_skills.sh` wrote five zips under `dist/`. `dist/` is gitignored. Each archive contains the skill folder and its `SKILL.md`.

OpenClaw's installer does not accept zip paths. The zips are for manual copy and for a GitHub Release.

## Not validated

- A signed-in Gojiberry MCP session, and whether its live tools match `tests/allowed_surface.json`.
- Creating a paused Full Cycle agent, including `isManual` after creation.
- The lookalike seed input, which is absent from the published schema.
- Cursor's "From GitHub Repository" import of `.cursor-plugin/marketplace.json`.
- Triggering the skills inside Claude Code, Cursor, Codex, or OpenClaw.
- ClawHub publish, and `openclaw skills install skills-sh:Gojiberry-ai/skills/<skill>` after skills.sh has indexed the repo.
