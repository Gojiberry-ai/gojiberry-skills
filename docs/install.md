# Install

Reviewed on 12 December 2026 against the Agent Skills spec, the skills CLI, and the client docs linked below. The skills CLI needs Node.js 22.20 or later.

This repository is private: `pe-domino/gojiberry-skills`. Installing from GitHub requires access. After CTO approval and transfer, the public name is `Gojiberry-ai/skills`. Replace the owner and name in the commands below at that point. Do not publish before then.

```bash
# See the five skills without installing
npx skills add ./ --list

# Install every skill into the current project
npx skills add ./

# Install one skill
npx skills add ./ --skill buying-signals
```

`-g` installs for the user. `-a` picks a client. Repeat `-a` for several. `--yes` skips prompts.

```bash
npx skills add pe-domino/gojiberry-skills \
  -a claude-code -a cursor -a codex -a openclaw --yes
```

`npx skills add ./ --list` was run here and found all five skills. It did not install them. Triggering inside Claude, Claude Code, Cursor, Codex, or OpenClaw was not run.

## Where each client reads skills

| Client | skills CLI project path | Also read, from that client's docs | Global |
| --- | --- | --- | --- |
| Claude Code | `.claude/skills/` | Project `.claude/skills/`, personal `~/.claude/skills/`. [Claude Code skills](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` |
| Cursor | `.agents/skills/` | Project `.agents/skills/` and `.cursor/skills/`. User `~/.agents/skills/` and `~/.cursor/skills/`. Also `.claude/skills/` and `.codex/skills/`. [Cursor skills](https://cursor.com/docs/context/skills) | `~/.cursor/skills/` |
| Codex | `.agents/skills/` | Repository `.agents/skills/` from the working directory up to the repo root. User `~/.agents/skills/`. Admin `/etc/codex/skills/`. [Codex skills](https://developers.openai.com/codex/skills) | `~/.agents/skills/` |
| OpenClaw | `skills/` in the project | Workspace `<workspace>/skills` wins, then `<workspace>/.agents/skills`, then `~/.agents/skills`, then `~/.openclaw/skills`. [OpenClaw skills](https://docs.openclaw.ai/skills) | `~/.openclaw/skills/` |

Manual install is the same idea: copy `skills/<name>/` so that `SKILL.md` sits inside the folder you copy.

Cursor can import a GitHub repository that contains `.cursor-plugin/marketplace.json`. This repo includes that file, with the plugin source set to `.`. That import was not click-tested. Use the skills CLI until someone confirms it.

Claude's chat apps do not use the skills CLI paths above. For Claude, use the copy below or the connector in the next section. This repo has no Claude marketplace manifest and no bundled `mcp.json`.

## No skill installer

Copy the skill folder and drop it into a path from the table. Or paste `skills/<name>/SKILL.md` into the conversation. Pasting applies to that chat. It does not install the skill for the next one. The reference files next to `SKILL.md` are part of the skill. Copy the whole folder when you can.

`./scripts/package_skills.sh` writes `dist/<skill>.zip`. Unzip and copy the folder. The zips are gitignored. OpenClaw's installer does not accept a zip path. GitHub's "Download ZIP" on the repository downloads the whole catalog.

## OpenClaw

`openclaw skills install git:owner/repo` expects `SKILL.md` at the repository root. This catalog has five, so that command does not install them. Use:

```bash
openclaw skills install ./skills/prospecting
openclaw skills install ./skills/buying-signals
openclaw skills install ./skills/lookalike-companies
openclaw skills install ./skills/outbound-campaigns
openclaw skills install ./skills/prioritize-accounts
```

or `npx skills add pe-domino/gojiberry-skills -a openclaw`.

skills.sh and ClawHub are public. Do not publish there while this repository is private. After an approved public transfer, `openclaw skills install skills-sh:Gojiberry-ai/skills/<skill>` stays marked not scanned by ClawHub until each folder is published with `clawhub skill publish`. That needs credentials and is not part of this repository.

## Connect Gojiberry

Optional, and separate from installing the skills. Official server: `https://mcp.gojiberry.ai/mcp`. Index: https://dev.gojiberry.ai/mcp-server.

| Client | Official method | Doc |
| --- | --- | --- |
| Claude | Customize → Connectors → Add → Custom → Web. Name `Gojiberry`. URL above. Then Connect and allow access. | https://dev.gojiberry.ai/mcp/clients/claude |
| Claude Code | `claude mcp add --transport http gojiberry https://mcp.gojiberry.ai/mcp`, then `/mcp` | https://dev.gojiberry.ai/mcp/clients/claude-code |
| Cursor | Settings → MCP, or `mcp.json` with the URL, then Connect | https://dev.gojiberry.ai/mcp/clients/cursor |
| Codex | `codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp` | https://dev.gojiberry.ai/mcp/clients/codex |
| OpenClaw | No official Gojiberry client page as of 12 December 2026 | Do not invent a command |

Cursor `mcp.json`, user-wide or in one project:

```json
{
  "mcpServers": {
    "gojiberry": {
      "url": "https://mcp.gojiberry.ai/mcp"
    }
  }
}
```

Sign in when the client asks. A headless API key belongs in an environment variable, as those client pages describe. Do not commit a key.
