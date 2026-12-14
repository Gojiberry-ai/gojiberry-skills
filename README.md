# Open-source sales skills for AI agents

Gojiberry Sales Skills is a five-skill library. Install it and your agent finds buyers, reads buying signals, expands from your best customers, ranks who to contact today, and drafts the outreach. The skills are useful with public information and your own notes. Connect [Gojiberry](https://gojiberry.ai/) when you want the directory, continuous signal monitoring, or sending from your own LinkedIn and email accounts.

They follow the [Agent Skills](https://agentskills.io/specification) format. Nothing is sent, and no credits are spent, unless you approve that action.

## Skills

| Skill | You get |
| --- | --- |
| [prospecting](skills/prospecting/SKILL.md) | Qualified companies and the people to contact, with evidence. |
| [buying-signals](skills/buying-signals/SKILL.md) | Buyers in market now, the signals worth watching, or a paused monitor. |
| [lookalike-companies](skills/lookalike-companies/SKILL.md) | Companies that resemble the customers who got value, not every logo. |
| [outbound-campaigns](skills/outbound-campaigns/SKILL.md) | A LinkedIn and email sequence, or a review of one, kept paused until you approve the send. |
| [prioritize-accounts](skills/prioritize-accounts/SKILL.md) | Who to contact today, what is new, and the next action on each account. |

They also run as one motion: understand the offer, find buyers, check timing, rank the book, draft the campaign, and stop before anything goes out.

## Install

The [skills CLI](https://github.com/vercel-labs/skills) needs Node.js 22.20 or later.

```bash
npx skills add Gojiberry-ai/gojiberry-skills
```

One skill:

```bash
npx skills add Gojiberry-ai/gojiberry-skills --skill buying-signals
```

Paths for Claude, Claude Code, Cursor, Codex, and OpenClaw, plus a copy-paste option when the client has no installer, are in [docs/install.md](docs/install.md). Page copy is in [docs/website.md](docs/website.md).

## Try these

- Find 10 manufacturers in France who still match supplier invoices by hand, and name the finance person. Show evidence. Do not invent emails.
- Find 50 HR tech companies in the US and get the work email of their VP of Sales.
- Find 20 SaaS companies in London with more than 50 employees and identify their CEO.
- Find 100 Shopify brands and their Head of Marketing.
- Who is in market for this offer right now? I want the companies, not a strategy.
- Here are our best customers and two who churned. Find companies like the ones who got value.
- Write a three-step LinkedIn sequence for those buyers. Do not send it.
- Who should I contact today, and what changed since yesterday?

## Agents

The folders match the Agent Skills layout those clients document. Discovery with `npx skills add ./ --list` was run in this repo. Triggering inside each product was not.

| Client | How to install | Limit |
| --- | --- | --- |
| Claude Code | `npx skills add <repo> -a claude-code` | Project skills live in `.claude/skills/`. |
| Cursor | `npx skills add <repo> -a cursor` | Project skills land in `.agents/skills/`. Cursor also reads `.cursor/skills/`. |
| Codex | `npx skills add <repo> -a codex` | Repository skills live in `.agents/skills/`. |
| OpenClaw | `npx skills add <repo> -a openclaw`, or install each `skills/<name>` directory | `openclaw skills install git:owner/repo` expects `SKILL.md` at the repo root, so it does not install this catalog. OpenClaw does not install the zip files. |
| Claude, and any chat without a skill installer | Copy `skills/<name>/` into that client's skills folder, or paste `SKILL.md` into the conversation | Pasting works for that chat. It does not install the skill for later ones. |

## Connect Gojiberry

Optional. Server: `https://mcp.gojiberry.ai/mcp`. Guides: [MCP server](https://dev.gojiberry.ai/mcp-server), [API](https://dev.gojiberry.ai/).

```bash
claude mcp add --transport http gojiberry https://mcp.gojiberry.ai/mcp
codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp
```

Claude (claude.ai, Desktop, and mobile) uses a custom connector named `Gojiberry` with that URL: [Connect Claude](https://dev.gojiberry.ai/mcp/clients/claude). Cursor uses [mcp.json or Settings → MCP](https://dev.gojiberry.ai/mcp/clients/cursor). Sign in when asked. Do not paste an API key into a skill file.

OpenClaw has no Gojiberry client page as of 14 December 2026. Do not assume a vendor command exists.

## Safety

Directory search is free and masked. Revealing a lead costs 0.5 credit and includes the lead's company. Revealing a company on its own also costs 0.5. A found email costs 1. A found phone costs 10. A miss is free. Launching one signal now costs 10 credits even when it finds nobody. A website-visitor agent uses about 4 credits per company it identifies, up to the cap you set.

Gojiberry campaigns start active by default. The skills always create them paused and ask before activating one. Adding a contact to a list enrolls them in that list's campaign, and a new contact can trigger your workspace's automatic email and phone enrichment, so the skills do not save people unless you approve it.

The product facts in the skills (company-size brackets, signal formats, credit costs, defaults) were checked against Gojiberry's MCP server and API code on 14 December 2026. `python3 tests/validate_skills.py` keeps the tool names, API paths, and agent company-size values to that reviewed surface.

## Develop

```bash
python3 tests/validate_skills.py
./scripts/package_skills.sh
```

`./scripts/package_skills.sh` writes `dist/<skill>.zip` for manual install. `dist/` is gitignored.

## License

MIT. Copyright (c) 2026 SUPERFRUITS SAS. See [LICENSE](LICENSE).

Release review for maintainers is in [HANDOFF.md](HANDOFF.md).
