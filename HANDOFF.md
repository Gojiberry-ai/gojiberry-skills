# Handoff

Private repository: [pe-domino/gojiberry-skills](https://github.com/pe-domino/gojiberry-skills). Keep it private. The public repository, after your approval, is `Gojiberry-ai/skills`. Do not create that repository, do not make this one public, and do not publish to skills.sh or ClawHub from this checkout.

What changed in this iteration is the public README. Release notes for you are this file. Validation detail is in `docs/validation-results.md`. Behavioral cases are in `docs/evaluations.md`.

## Launch blockers

Dylan confirms these before anything is public.

1. **IP.** `LICENSE` now says `Copyright (c) 2026 SUPERFRUITS SAS`. Confirm SUPERFRUITS SAS owns this copyright before publication. MIT stays unless legal says otherwise.
2. **Live MCP tools.** `tests/allowed_surface.json` was updated from the public tools page on 12 December 2026 (87 tools listed there). This checkout did not sign in. Diff a test account's live tool list against that file. The skills tell the agent to prefer the live schema when it disagrees.
3. **Lookalike seeds.** `create_full_cycle_agent` accepts `agentType: lookalike` and rejects `variables`. The published schema still has no seed-company field. The skill refuses to invent one. Confirm where the app stores seeds. If a field exists, add it to the allowlist and to `skills/lookalike-companies/references/gojiberry.md`.
4. **Scores.** `scoring` is 0–1. `intent_scoring` is 0–3. `total_scoring` is documented as their sum. `scoreFrom` / `scoreTo` are documented as a 0–3 filter. A sum can exceed 3. Confirm filter behavior.
5. **Signal values.** The tools page says values are checked before `create_full_cycle_agent`. An earlier schema page said bad values were stored. Confirm which one a live call does.
6. **Enrichment path.** The tools page maps contact enrichment to `POST /v1/contact/{id}/enrich/email/async` and `POST /v1/contact/{id}/enrich/phone/async`. The skills follow that. Confirm the older sync paths are gone.
7. **`isManual` on create.** Review mode is set with `update_full_cycle_agent` after create, because it was not in the create schema. Confirm it still is not, and that setting it true before activation holds leads.
8. **`inMail`.** Update lists an `inMail` step. Create types do not. The outbound skill does not add `inMail` on create. Confirm.
9. **Company-size enum.** The docs show examples (`1-10`, `2-10`, `11-50`, `51-200`, `10001+`) and no complete list. Paste the canonical brackets into the prospecting and lookalike notes if product has them.
10. **Cursor import.** `.cursor-plugin/marketplace.json` uses `source: "."`. Not click-tested.
11. **Triggering.** Skill folders were discovered by the skills CLI. They were not loaded inside Claude, Claude Code, Cursor, Codex, or OpenClaw. Run `docs/evaluations.md` cases 1, 3, 7, and 9 in one client before launch.
12. **OpenClaw MCP.** Gojiberry's client pages cover Claude, Claude Code, Cursor, and Codex. They do not cover OpenClaw. Do not document a command until one exists.

## Optional later

- Public GitHub Release with `dist/*.zip`. A release on a public repo makes the files public. Skip it while this repo is private. `./scripts/package_skills.sh` rebuilds them.
- ClawHub publish, one skill folder at a time, after the public transfer.
- Cursor marketplace submission. The manifest is a starting point, not a submission.
- Advanced qualification, LinkedIn import, and webhook tools exist on the MCP server and are intentionally unused by these skills.

## Publish, after the blockers

1. Re-run `python3 tests/validate_skills.py`.
2. Transfer `pe-domino/gojiberry-skills` to the Gojiberry organization and rename it to `skills` only when you decide to. Keep it private until a separate decision to make it public.
3. After it is public at `Gojiberry-ai/skills`, run `npx skills add Gojiberry-ai/skills --list` from a clean directory and confirm five names.
4. Replace `pe-domino/gojiberry-skills` in `README.md`, `docs/install.md`, and `docs/website.md` if the final name differs.

## Do not

- Do not commit `.env` files, API keys, or seat cookies.
- Do not widen a skill with an endpoint that is only in an internal doc.
- Do not turn `campaign.active` on in examples.
- Do not approve a queue of contacts, or add them to a list, as a way to start outreach. `approve_contact` and `add_contacts_to_list` can both put people into a campaign.
