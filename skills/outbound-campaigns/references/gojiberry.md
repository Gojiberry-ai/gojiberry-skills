# Gojiberry for outbound campaigns

Reviewed 2026-12-12 against https://dev.gojiberry.ai. Create with the API shape below only when the user has approved a paused draft.

## Connection

MCP `https://mcp.gojiberry.ai/mcp`. API `https://ext.gojiberry.ai`. Do not store keys. Custom MCP clients need a `User-Agent`. Limits: 100 per minute, 100,000 per day.

Published MCP campaign tools: `list_campaigns`, `get_campaign`, `create_campaign`, `update_campaign`, `activate_campaign`, `pause_campaign`, `delete_campaign`, `get_campaign_logs`, `get_campaign_queue`, `get_campaign_email_queue`, `list_email_seats`.

`create_campaign` maps to the deprecated `POST /v1/campaign`. Prefer `POST /v1/full-cycle-agent`, then `PATCH /v1/full-cycle-agent/{id}`. The campaign id is the Full Cycle id. There is no published MCP tool for that route. If a connected tool's description says it creates the list, source, and campaign together, use it and keep the campaign inactive.

`delete_campaign` and `delete_source` are permanent. To stop sending, `pause_campaign`. To stop sourcing for a while, pause the source rather than deleting it.

## Create body that matters

`agent` targeting is required when the agent should find leads: `targetJobTitles`, `targetIndustries`, `targetCompanySizes`, `targetLocations`, `targetCompanyTypes`. Use `agent: false` when the list is imported by the user.

`campaign.steps` is required. Documented create types: `invitation`, `invitationNote`, `message`, `voiceMessage`, `visitProfile`, `likePosts`, `email`. The update schema also lists `inMail`. Do not add an `inMail` step on create; it was not in the create type list.

- At most one connection request (`invitation` or `invitationNote`).
- A connection request cannot come after a `message` or `voiceMessage`.
- `delayAfterLastStep` is a whole number of days, at least 1, default 2.
- `invitation` needs no extra text. `invitationNote` needs `note`: max 180 characters, or 280 when `linkedinPremium` is true on `GET /v1/linkedin-seat`.
- `message` and `email` take `messageMode` `ai` (default when no content) or `same`. In `same` mode, `message` is required, LinkedIn text max 1900 characters, and email also needs `subject`.
- `same` mode supports only these tags: `[FirstName]`, `[LastName]`, `[Company]`, `[JobTitle]`, `[SenderFirstName]`, `[SenderName]`, `[SenderFullName]`, `[SenderCompany]`. An empty value removes the tag.
- `voiceMessage` needs `url` of an audio file. Do not invent a file.
- `likePosts` takes `numberOfPosts` from 1 to 3, default 1.
- `invitation` and `invitationNote` accept `likePostsBeforeInvitation` and `visitProfileBeforeInvitation`. A visit counts toward the seat's weekly profile visits.
- `linkedinSeatId` is required when any step is LinkedIn, and forbidden on email-only campaigns. Seats come from `GET /v1/linkedin-seat`.
- `emailSeatIds` is required when any step is email. Up to 100 seats only when every step is email. Seats come from `list_email_seats` or `GET /v1/email-seat`.
- `tone`: `professional`, `conversational`, `direct`.
- `goal`: `conversations` or `demos`.
- `language` example `en-US`.
- Email-only campaigns may set `launchHour` (0-23 UTC, default 9) and `activeDays` for all seven days. A campaign with a LinkedIn seat refuses both and uses the seat's schedule.
- `excludeFirstDegreeFromCampaigns` defaults to true when there is a connection request. Without a connection request, first-degree connections are the only people a LinkedIn message can reach, and setting the flag is a 400.
- `active` defaults to true. Always send false until explicit approval.

## After creation

`PATCH /v1/full-cycle-agent/{id}` changes only fields you send. `campaign.isManual: true` holds new leads for review. List them with `GET /v1/contact?listId={listId}&review=to_review`. Approve with `POST /v1/contact/{id}/approve`. Reject with `POST /v1/contact/{id}/reject` or `reject_contact`.

Setting `isManual` to false releases waiting leads into sending without review. Do not do that without explicit approval.

On update, steps must keep the same length and type order. A delay in hours is only `delayAfterLastStep: 1` and `delayUnit: "hours"` on the first LinkedIn message step. Do not use hours on create.

`GET /v1/campaign/{id}/logs` is the outreach log. `GET /v1/campaign/{id}/queue` is the LinkedIn or multichannel schedule. `GET /v1/campaign/{id}/email-queue` is email-only. Use the one that matches the campaign.

`GET /v1/ai-template` supplies a `templateId` for an AI step on update. Skip templates unless the user already has one.

## Inbox

`list_unibox_threads`, `get_unibox_thread_messages`, and `get_unibox_for_contact` are reads. `send_unibox_message` sends. Quote the message. Wait for explicit approval. `download_unibox_attachment` hits the user's LinkedIn account; do it once if they ask, not in a loop.

Contact states from `GET /v1/contact`: `answered` stops the sequence, `finished` completed every step, `paused` means a LinkedIn step could not run, `excluded` was removed, `onhold` means a template field is empty, `1stnetwork` is already connected. Do not keep drafting steps for `answered` contacts. Write a reply instead, and do not send it unapproved.

## Skeleton

Do not post this unchanged. Fill seats and steps from the draft the user approved. Keep it inactive.

```json
{
  "name": "Northwind — finance directors",
  "agent": {
    "agentType": "autopilot",
    "targetJobTitles": ["Finance Director"],
    "targetIndustries": ["<from directory industries>"],
    "targetCompanySizes": ["<known bracket>"],
    "targetLocations": ["France"],
    "targetCompanyTypes": ["Private Company"]
  },
  "campaign": {
    "active": false,
    "goal": "conversations",
    "tone": "direct",
    "language": "en-US",
    "linkedinSeatId": 0,
    "steps": [
      { "type": "invitationNote", "note": "Short reason to connect.", "delayAfterLastStep": 1 },
      { "type": "message", "messageMode": "ai", "delayAfterLastStep": 2 },
      { "type": "email", "messageMode": "same", "subject": "Invoice matching", "message": "Hi [FirstName], ...", "delayAfterLastStep": 3 }
    ]
  }
}
```

Replace `linkedinSeatId` 0 with a real seat or remove LinkedIn steps. After creation, set `isManual` true before any activation.
