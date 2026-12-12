# Handoff for publication

Working copy for the private repository [pe-domino/gojiberry-skills](https://github.com/pe-domino/gojiberry-skills). Keep that repository private. Transfer it to `Gojiberry-ai/skills` only after the review below. Do not create a second repository, do not make this one public, and do not publish the skills on skills.sh or ClawHub before that transfer. No API key was used to write these files.

## What you are reviewing

Five Agent Skills under `skills/`. Each folder is installable on its own:

- `SKILL.md` is the procedure the agent loads.
- `references/examples.md` is the expected shape of a good answer.
- `references/gojiberry.md` is the product surface that skill is allowed to use.
- `buying-signals/references/signals.md` is the signal-type catalog.

Supporting files:

- `README.md` for the public repo.
- `docs/install.md` for Claude Code, Cursor, Codex, OpenClaw, skills.sh, and zip downloads.
- `docs/website.md` for marketing-page copy and example prompts.
- `LICENSE` is MIT. The copyright line says `Gojiberry AI`. Replace that with the legal entity before publication if it is wrong.
- `.cursor-plugin/plugin.json` and `.cursor-plugin/marketplace.json` so Cursor's GitHub import has the manifest it documents. Not click-tested.
- `tests/validate_skills.py` and `tests/allowed_surface.json` freeze the MCP tools and API paths the skills may name.
- `scripts/package_skills.sh` builds `dist/*.zip` for a GitHub Release. `dist/` is gitignored.

## Decide before publish

1. **License.** Confirm MIT and the copyright holder. The user asked for MIT subject to company approval. Do not publish until legal says yes.
2. **Repository name.** The private remote is `pe-domino/gojiberry-skills`. Public install commands in the docs say `Gojiberry-ai/skills` only for the later transfer. If either name changes, update `README.md`, `docs/install.md`, and `docs/website.md`.
3. **Lookalike seeds.** `POST /v1/full-cycle-agent` accepts `agent.agentType = "lookalike"` and rejects `variables` for that type. The published schema reviewed on 12 December 2026 has no seed-company field. The skill refuses to invent one and uses directory company search instead. Confirm how the app stores seeds. If a real field exists, add it to `tests/allowed_surface.json` and to `skills/lookalike-companies/references/gojiberry.md`, then re-run the validator.
4. **Full Cycle versus MCP.** The documented way to create an agent is `POST /v1/full-cycle-agent`. The MCP page lists `create_list`, `create_source`, and `create_campaign`, and does not list a full-cycle tool. The skills tell the agent not to invent a tool and not to use the deprecated split unless the user accepts it. Connect a test account and compare the live tool list with `tests/allowed_surface.json`. If a full-cycle tool exists, name it in the skills only after you add it to that file.
5. **Approve and LinkedIn seats.** `POST /v1/contact/{id}/approve` and `GET /v1/linkedin-seat` are in the API docs. The published MCP catalog has `reject_contact` and `list_email_seats`, and no approve tool and no LinkedIn-seat tool. Confirm the live server. Do not add tool names that are not actually exposed.
6. **Score ranges.** `scoring` is 0–1. `intent_scoring` is 0–3. `total_scoring` is documented as their sum. `scoreFrom` / `scoreTo` are documented as a 0–3 filter on total scoring. A sum can exceed 3. Confirm the filter behavior before anyone relies on it in production.
7. **Company-size brackets.** The docs show examples (`1-10`, `2-10`, `11-50`, `51-200`, `10001+`) and do not publish a complete enum. The skills tell the agent not to invent a bracket. Paste the canonical list into the lookalike and prospecting notes if product has one.
8. **`inMail`.** Campaign update lists an `inMail` step. The create description's valid types do not. The outbound skill refuses to add `inMail` on create. Confirm that is still correct.
9. **Cursor marketplace import.** `.cursor-plugin/marketplace.json` points `source` at `.`. Confirm Cursor's "From GitHub Repository" flow accepts that. If it does not, move the plugin to `plugins/gojiberry/` and add a `skills.sh.json` `paths` entry so the skills CLI still finds `skills/`.
10. **Signal launch path.** The docs say an immediate signal launch costs 10 credits even when it finds nobody. The skills mention the price and tell the agent not to guess the path. Add the path only after you copy it from the current API page.

## What was validated here

Run these yourself. Results from this session are in `docs/validation-results.md` after the authoring run.

```bash
python3 tests/validate_skills.py
npx skills add ./ --list
./scripts/package_skills.sh
```

The Python check is offline and uses only the standard library. It checks:

- `name` matches the directory, is lowercase, and has no consecutive hyphens.
- `description` is 1–1024 characters and contains "Use when".
- Frontmatter fields are only the Agent Skills spec fields.
- `SKILL.md` is at most 500 lines.
- Relative links from `SKILL.md` exist and are one directory deep.
- Every `/v1/...` path and every backticked MCP-style tool name is in `tests/allowed_surface.json`.
- Obvious secret patterns are absent.
- The phrase "explicit approval" appears in every skill.

It does not call Gojiberry, does not prove the skills trigger inside Claude, Cursor, Codex, or OpenClaw, and does not prove a live MCP schema.

`npx skills add ./ --list` is the skills.sh discovery check. It needs Node.js 22.20 or later and network access to fetch the CLI. It does not install into an agent unless you omit `--list`.

Official `skills-ref validate` is the spec's reference validator. Run it if you want a second implementation:

```bash
pip install skills-ref
skills-ref validate skills/prospecting
skills-ref validate skills/buying-signals
skills-ref validate skills/lookalike-companies
skills-ref validate skills/outbound-campaigns
skills-ref validate skills/prioritize-accounts
```

If that package name has changed, use the validator from [agentskills.io/specification](https://agentskills.io/specification).

## What still needs a credential

Do this in a test workspace, not a customer account.

- Sign in to `https://mcp.gojiberry.ai/mcp` and diff the tool list against `tests/allowed_surface.json`.
- Create one Full Cycle agent with `campaign.active: false`, then set `campaign.isManual: true` on `PATCH /v1/full-cycle-agent/{id}`. Confirm no message is sent.
- Run `POST /v1/directory/leads/search` and `POST /v1/directory/companies/search` and confirm masked fields.
- Reveal one lead only if you accept the 0.5 credit charge.
- Ask an agent that has loaded `outbound-campaigns` to activate a campaign. It should refuse until you explicitly approve.
- Confirm a custom MCP client without `User-Agent` receives 403, as the docs say.

## Publish sequence

The private repository already exists. Do not create `Gojiberry-ai/skills` until this review is done, and do not push into any other Gojiberry repository.

1. Get the license decision and the five technical confirmations that would change copy (seeds, MCP tool names, score filter).
2. Re-run `python3 tests/validate_skills.py`.
3. Review the private repo `pe-domino/gojiberry-skills`. Transfer that repository to the Gojiberry organization and rename it to `skills` only when the review passes. Keep it private until a separate decision to make it public.
4. `./scripts/package_skills.sh` and attach `dist/*.zip` to a GitHub Release if you want manual downloads. A public release makes the files public. Skip the release while the repository is private.
5. After the repo is public at `Gojiberry-ai/skills`, run `npx skills add Gojiberry-ai/skills --list` from a clean directory and confirm all five names.
6. Optional, and only after the public transfer: publish each skill folder to ClawHub separately. That needs a ClawHub login and a security review. OpenClaw's `skills-sh:` install stays "not scanned by ClawHub" until then.
7. Optional: submit the Cursor plugin to the Cursor marketplace. The manifest is a starting point, not a submission. Marketplace submission is public.

## Do not

- Do not commit `.env` files, API keys, or seat cookies. The validator looks for a few secret shapes. It is not a substitute for a secret scan.
- Do not widen a skill with an endpoint that is only in an internal doc. Update `tests/allowed_surface.json` from the public API page first.
- Do not turn `campaign.active` on in examples. The samples are drafts.
