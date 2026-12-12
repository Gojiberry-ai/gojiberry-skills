# Install

Reviewed on 12 December 2026 against the Agent Skills spec, the skills CLI agent table, and the client docs linked below. The current repository is the private repo `pe-domino/gojiberry-skills`. Installing from GitHub requires access to that private repo. `Gojiberry-ai/skills` is the later official name, after CTO validation and an explicit transfer. Do not publish this repository.

The skills CLI needs Node.js 22.20 or later.

```bash
# Inspect this clone without installing
npx skills add ./ --list

# Install every skill into the current project
npx skills add ./

# Install one skill
npx skills add ./ --skill buying-signals
```

Add `-g` (or `--global`) for a user-wide install. Add `-a` (or `--agent`) to target a client. Repeat `-a` for several clients. `--yes` skips prompts. `DISABLE_TELEMETRY=1` opts out of skills CLI telemetry.

```bash
npx skills add ./ --skill prospecting --skill prioritize-accounts \
  -a claude-code -a cursor -a codex -a openclaw --yes
```

From the private GitHub repository, for someone who already has access:

```bash
npx skills add pe-domino/gojiberry-skills
```

After transfer to the official organization, replace `pe-domino/gojiberry-skills` with `Gojiberry-ai/skills`.

## Where each client reads skills

| Client | Project install from the skills CLI | Also read, from that client's docs | Global |
| --- | --- | --- | --- |
| Claude Code | `.claude/skills/` | Project `.claude/skills/`, personal `~/.claude/skills/`. [Claude Code skills](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` |
| Cursor | `.agents/skills/` | Project `.agents/skills/` and `.cursor/skills/`. User `~/.agents/skills/` and `~/.cursor/skills/`. Compatibility folders `.claude/skills/` and `.codex/skills/`. [Cursor skills](https://cursor.com/docs/context/skills) | `~/.cursor/skills/` |
| Codex | `.agents/skills/` | Repository `.agents/skills/` from the working directory up to the repo root. User `~/.agents/skills/`. Admin `/etc/codex/skills/`. [Codex skills](https://developers.openai.com/codex/skills) | `~/.agents/skills/` |
| OpenClaw | `skills/` in the project | Workspace `<workspace>/skills` wins, then `<workspace>/.agents/skills`, then `~/.agents/skills`, then `~/.openclaw/skills`. [OpenClaw skills](https://docs.openclaw.ai/skills) | `~/.openclaw/skills/` |

Manual install is the same idea: copy `skills/<name>/` into the folder for that client. The directory you copy must contain `SKILL.md`.

Cursor can also import a GitHub repository that contains `.cursor-plugin/marketplace.json`. This repo includes that file, with the plugin source set to the repository root. That import path was not click-tested here. The skills CLI path is the one to use until someone confirms the marketplace import against a published repo.

This repo does not include a Claude marketplace manifest or a bundled `mcp.json`. Connecting Gojiberry is a separate step: add `https://mcp.gojiberry.ai/mcp` in the client's MCP settings. Codex's documented command is `codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp`.

## OpenClaw specifics

`openclaw skills install git:owner/repo` expects `SKILL.md` at the repository root. This repository is a catalog, so that command does not install the five skills. Use one of these instead:

```bash
# After cloning
openclaw skills install ./skills/prospecting
openclaw skills install ./skills/buying-signals
openclaw skills install ./skills/lookalike-companies
openclaw skills install ./skills/outbound-campaigns
openclaw skills install ./skills/prioritize-accounts

# Or let the skills CLI place them in OpenClaw's project skills folder
npx skills add ./ -a openclaw
```

`openclaw skills install` does not accept a zip path. `openclaw skills install git:pe-domino/gojiberry-skills` also fails, because this catalog has no `SKILL.md` at the repository root. Install each `./skills/<name>` directory, or use `npx skills add pe-domino/gojiberry-skills -a openclaw`.

skills.sh and ClawHub listings are public distribution. Do not publish there while this repository is private. After an approved public transfer, OpenClaw can install a synchronized listing with `openclaw skills install skills-sh:Gojiberry-ai/skills/<skill>`. Those installs stay marked not scanned by ClawHub until each folder is published with `clawhub skill publish ./skills/<skill>`. That publish needs credentials and is not part of this repository.

## Downloadable packages

`./scripts/package_skills.sh` writes `dist/<skill>.zip`. Each zip contains that skill's folder, with `SKILL.md` inside it. Unzip and copy the folder into a client path above.

The zips are gitignored. Attach them to a GitHub Release when you publish. They are for manual install. OpenClaw will not install the zip itself.

GitHub's "Download ZIP" on the repository downloads the whole catalog, which is a fine way to grab every skill at once.
