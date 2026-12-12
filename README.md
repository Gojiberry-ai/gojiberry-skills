# Gojiberry skills

Sales skills for AI agents. They find B2B customers, judge buying signals, build lookalike companies, design outbound campaigns, and rank the accounts worth a conversation.

The skills follow the [Agent Skills](https://agentskills.io/specification) format. They are useful with public information and the user's own notes. When a Gojiberry account is connected, they can use the documented [MCP server](https://dev.gojiberry.ai/mcp-server) and [API](https://dev.gojiberry.ai/). They do not send messages or spend credits unless the user approves that action.

Private repository: [pe-domino/gojiberry-skills](https://github.com/pe-domino/gojiberry-skills). Keep it private. Transfer to `Gojiberry-ai/skills` only after CTO validation. Do not publish it to skills.sh before that transfer.

## Skills

| Skill | What it does |
| --- | --- |
| `prospecting` | Turn an offer into an ICP, a search plan, and a list of companies and people with evidence. |
| `buying-signals` | Decide which intent signals are worth acting on, and how to watch them. |
| `lookalike-companies` | Find companies that share why current customers bought, not just an industry label. |
| `outbound-campaigns` | Design a LinkedIn and email sequence and keep it paused until send is approved. |
| `prioritize-accounts` | Rank a book of accounts by fit, timing, and access. |

They hand work to each other. Prospecting finds people. Buying signals decide timing. Lookalikes expand from wins. Prioritization picks this week's conversations. Outbound writes the campaign and does not send it on its own.

## Install

Requires Node.js 22.20 or later for the [skills CLI](https://github.com/vercel-labs/skills). From this private repository, GitHub access is required:

```bash
npx skills add pe-domino/gojiberry-skills
```

One skill, one agent:

```bash
npx skills add pe-domino/gojiberry-skills --skill prospecting -a cursor
```

From a local clone:

```bash
npx skills add ./ --skill prospecting --list
```

After the repository is transferred to `Gojiberry-ai/skills` and made public, replace `pe-domino/gojiberry-skills` with `Gojiberry-ai/skills`.

Client paths, OpenClaw limits, and zip downloads are in [docs/install.md](docs/install.md). Website copy and example prompts are in [docs/website.md](docs/website.md).

## Connect Gojiberry

The skills work without an account. Connect Gojiberry when you want the directory, continuous sourcing, or sending from your own seats.

- MCP: `https://mcp.gojiberry.ai/mcp`
- API base: `https://ext.gojiberry.ai`
- Product: [gojiberry.ai](https://gojiberry.ai/)
- Docs: [dev.gojiberry.ai](https://dev.gojiberry.ai/)

Codex, as documented by Gojiberry:

```bash
codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp
```

Sign in when asked. Do not paste API keys into the skills or commit them.

## Safety

- Research, drafts, and previews do not need credits.
- Directory search is free and masked. Revealing a lead or a company costs 0.5 credit.
- A found email costs 1 credit. A found phone costs 10. A miss is free.
- Launching one signal immediately costs 10 credits even when it finds nobody.
- A new campaign must be created paused. Activation and inbox replies wait for an explicit yes.

## Develop

```bash
python3 tests/validate_skills.py
./scripts/package_skills.sh
```

The validator checks the Agent Skills frontmatter rules and rejects API paths or MCP tool names that are not on the reviewed surface in `tests/allowed_surface.json`. Update that file only after a change on [dev.gojiberry.ai](https://dev.gojiberry.ai/).

## License

MIT, pending company approval of the copyright holder in [LICENSE](LICENSE). See [HANDOFF.md](HANDOFF.md) before publishing.
