# Outbound examples

Illustrative. Do not send this campaign. Do not treat it as a created Gojiberry agent.

## New draft

Prompt: "Write a three-step sequence for the finance director at Atelier Mohr. They are hiring an accounts-payable clerk. Do not send it."

```markdown
# Campaign: invoice matching → finance directors at multi-site manufacturers

## Audience
Included: Atelier Mohr, finance director, hiring an AP clerk (careers page, 2026-03-02).
Excluded: customers, competitors, redListed, blocked, companyBlocked, unsubscribed.

## Design
- Goal: conversations
- Tone: direct
- Review: on
- Channel: LinkedIn connection, then a short message. Email only if a verified address already exists.

## Steps
| # | Channel | Wait after previous | Job of this step |
| --- | --- | --- | --- |
| 1 | LinkedIn invitation note | 1 day | Name the open AP role. Ask to connect. |
| 2 | LinkedIn message | 2 days | One question: is matching invoices still a weekly job? |
| 3 | Breakup | 4 days | Close the loop. No new claim. |

## Copy
1. Atelier Mohr is hiring someone to match supplier invoices. I work on that job for manufacturers with more than one site. Open to compare notes?
2. Is that matching still landing on your team each week, or did the new hire take it?
3. I'll assume the timing is off and stop here.

## Review
New draft. The first line is false for a company that is not hiring that role.

## Status
draft
```

## Review an existing campaign

Prompt: "Review this before it sends."

Say whether the first line survives a swap of company, whether a seat exists, whether `active` would start sending, and whether review mode is on. "Looks good" from the user approves the words only. Ask a second question before `activate_campaign` or `send_unibox_message`.

## Connected create

Call `list_linkedin_seats` and `list_email_seats` first. `create_full_cycle_agent` with `campaign.active: false`. Then `update_full_cycle_agent` with `campaign.isManual: true`. Do not put `linkedinSeatId: 0` in the payload. If no seat is connected, deliver the draft and say which channel cannot send.
