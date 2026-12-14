# Gojiberry for outbound campaigns

Checked on 2026-12-14 against the Gojiberry MCP server code and the platform's campaign and Full Cycle DTOs. Create only a paused draft they have approved as words. Activation is a second yes.

## Connect

Server: `https://mcp.gojiberry.ai/mcp`. Docs: https://dev.gojiberry.ai/mcp-server.

- Claude: https://dev.gojiberry.ai/mcp/clients/claude
- Claude Code: `claude mcp add --transport http gojiberry https://mcp.gojiberry.ai/mcp`, then `/mcp`
- Cursor: https://dev.gojiberry.ai/mcp/clients/cursor
- Codex: `codex mcp add gojiberry --url https://mcp.gojiberry.ai/mcp`
- OpenClaw has no official client page as of 2026-12-14. Do not invent a command.

## Seats first

`list_linkedin_seats` (`GET /v1/linkedin-seat`) before any LinkedIn step. Use a seat that is connected. `list_email_seats` (`GET /v1/email-seat`) before any email step. If the seat is missing, stop that channel. Do not invent an id.

## Create

`create_full_cycle_agent` (`POST /v1/full-cycle-agent`) is how a new agent is created. `create_campaign` is deprecated and active by default. Do not use it for a new agent unless they accept that path.

`campaign.steps` is required. Create types: `invitation`, `invitationNote`, `message`, `voiceMessage`, `visitProfile`, `likePosts`, `email`. The update schema also lists `inMail`. Do not add `inMail` on create.

- At most one connection request (`invitation` or `invitationNote`). It cannot come after a `message` or `voiceMessage`.
- `delayAfterLastStep` is a whole number of days, at least 1, default 2.
- `invitationNote` needs `note`: max 180 characters, or 280 when that seat's `linkedinPremium` is true.
- `message` and `email` take `messageMode` `ai` or `same`. In `same` mode, `message` is required, LinkedIn text max 1900 characters, and email also needs `subject`.
- `same` mode tags: `[FirstName]`, `[LastName]`, `[Company]`, `[JobTitle]`, `[SenderFirstName]`, `[SenderName]`, `[SenderFullName]`, `[SenderCompany]`. An empty value removes the tag.
- `voiceMessage` needs a real `url`. Do not invent a file.
- `likePosts` takes `numberOfPosts` from 1 to 3.
- `linkedinSeatId` is required when any step is LinkedIn, and forbidden on email-only campaigns.
- `emailSeatIds` is required when any step is email. Several seats only when every step is email.
- `tone`: `professional`, `conversational`, `direct`. `goal`: `conversations` or `demos`.
- `active` defaults to true. Always send false.
- `excludeFirstDegreeFromCampaigns` defaults to true when there is a connection request. Without one, first-degree connections are the only people a LinkedIn message can reach, and setting the flag is a 400.

Targeting, when the agent should find leads: `targetJobTitles`, `targetIndustries`, `targetCompanySizes`, `targetLocations`, `targetCompanyTypes`. Create requires all five arrays: send `[]` for one that should not narrow the search, rather than guess. Use `agent: false` when they are bringing their own list and do not want sourcing.

- `targetCompanySizes` accepts only `2-10`, `11-50`, `51-200`, `201-500`, `501-1000`, `1001-5000`, `5001-10000`, `10001+`. `1-10`, `51+`, and labels such as "51-200 employees" are refused.
- `targetCompanyTypes` accepts only `Private Company`, `Public Company`, `Startup`, `Non-profit`, `Government`, `Educational Institution`, `Other` (or `All company types`, which is the same as `[]`).
- Without `variables`, the agent tops the list up once after creation (about 20 people) and then stops sourcing. For a list that keeps filling, send 4 to 15 signals from `buying-signals`. Event signals such as `RECENTLY_CHANGED_JOB` take the value `true` and use the targeting.
- `campaign.active: false` pauses outreach, not sourcing. The agent still adds leads, through the same path as any new contact, so the workspace's automatic enrichment applies when it is on in Gojiberry settings (1 credit per email found, 10 per phone found). The tools can't read that setting. `agent.paused: true` creates the agent without sourcing until they approve it; `update_full_cycle_agent` with `agent.paused: false` starts it.
- Creation needs free campaign capacity only to start active. If the account has hit its agent limit, the source agent is created paused. If the call fails, check `list_campaigns` before retrying, so you do not create a duplicate.

## After creation, still paused

`update_full_cycle_agent` (`PATCH /v1/full-cycle-agent/{id}`) changes only fields you send. Set `campaign.isManual: true` before activation. Create does not take `isManual`, and it defaults to false. `update_campaign` can also set `isManual`. When one update sends both `isManual` and `campaign.active`, the activation is applied last.

Setting `isManual` to false releases waiting leads into sending. That needs its own explicit approval.

`approve_contact` (`POST /v1/contact/{id}/approve`) lets the campaign contact that lead at the next launch. Only the people they name. `reject_contact` removes a lead from scheduling. `unreject_contact` puts them back in review and does not approve them.

On update, steps must keep the same length and type order. A delay in hours is only `delayAfterLastStep: 1` and `delayUnit: "hours"` on the first LinkedIn message step. Do not use hours on create.

`activate_campaign` starts real outreach and needs free capacity: 2 campaigns plus one per assigned Full-cycle Agent add-on. If capacity would fail, stay paused. `pause_campaign` stops new steps, but its agent keeps sourcing. To stop sourcing, `update_full_cycle_agent` with `agent.paused: true` after they confirm. A list has no pause; leave it as it is. This skill never deletes a campaign, an agent, or a list.

`get_campaign_queue` is the LinkedIn or multichannel schedule. `get_campaign_email_queue` is email-only. `get_campaign_logs` is the history. All three are reads.

`list_ai_templates` and `GET /v1/ai-template` supply a template id for an AI step. A template cannot be set on create: create the draft paused, then set `templateId` on the step with an update. Skip templates unless they already have one.

## Inbox

`list_unibox_threads`, `get_unibox_thread_messages`, and `get_unibox_for_contact` are reads. `send_unibox_message` sends. Quote the text. Wait for explicit approval. `download_unibox_attachment` hits their LinkedIn account. Do it once if they ask, not in a loop.

Contact states from `GET /v1/contact`: `answered` stops the sequence, `finished` completed every step, `paused` means a LinkedIn step could not run, `excluded` was removed, `onhold` means a template field is empty, `1stnetwork` is already connected. For `answered`, write a reply. Do not send it unapproved.

## Skeleton

Do not post this unchanged. Fill seats from `list_linkedin_seats` and `list_email_seats`. Keep it inactive. This example is illustrative.

```json
{
  "name": "Northwind — finance directors",
  "agent": {
    "agentType": "autopilot",
    "targetJobTitles": ["Finance Director"],
    "targetIndustries": ["<from directory industries>"],
    "targetCompanySizes": ["51-200", "201-500"],
    "targetLocations": ["France"],
    "targetCompanyTypes": ["Private Company"],
    "variables": [
      { "type": "RECENTLY_CHANGED_JOB", "value": "true" },
      { "type": "NEW_DECISION_MAKER", "value": "true" },
      { "type": "HIRING", "value": "true" },
      { "type": "SEARCH_KEYWORD", "value": "\"invoice matching\"" }
    ]
  },
  "campaign": {
    "active": false,
    "goal": "conversations",
    "tone": "direct",
    "language": "en-US",
    "steps": [
      { "type": "invitationNote", "note": "Short reason to connect.", "delayAfterLastStep": 1 },
      { "type": "message", "messageMode": "ai", "delayAfterLastStep": 2 },
      { "type": "email", "messageMode": "same", "subject": "Invoice matching", "message": "Hi [FirstName], one sourced observation.", "delayAfterLastStep": 3 }
    ]
  }
}
```

Add `linkedinSeatId` only after `list_linkedin_seats` returns one. Add `emailSeatIds` only from `list_email_seats`. The company sizes and signals are examples: take the sizes from their ICP and the signals from `buying-signals`. After creation, set `isManual` true before any activation.
