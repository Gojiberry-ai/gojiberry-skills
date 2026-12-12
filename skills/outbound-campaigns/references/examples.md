# Outbound examples

Fictional. These are drafts, not messages that were sent.

## Prompt

"Write a LinkedIn plus email sequence for finance directors at mid-size French manufacturers. We match supplier invoices to purchase orders. Do not send it."

## Expected shape

```markdown
# Campaign: Northwind Ledger → finance directors at French manufacturers

## Audience
Included: finance director or head of accounting at a manufacturer in France, about 100–500 employees, with a sign that invoices are still handled by people.
Excluded: current customers, accounting firms, anyone marked do-not-contact.

## Design
- Goal: conversations
- Tone: direct
- Review: on
- Why this channel mix: LinkedIn to reach the director, email only after a connection, and only if a verified address exists.

## Steps
| # | Channel | Wait after previous | What it does | Mode |
| --- | --- | --- | --- | --- |
| 1 | LinkedIn invitation note | 1 day | Name the close, ask to connect | same |
| 2 | LinkedIn message | 2 days | One question about invoice matching | ai, using only the observation on the account |
| 3 | Email | 3 days | Offer a 15-minute look at their match step, then permission to stop | same |

## Copy
Invitation note: "Hi [FirstName] — we help finance teams match supplier invoices to POs before the close. Worth a connection?"

Email subject: "Matching invoices before the close"
Email body: "Hi [FirstName], I wrote on LinkedIn because manufacturer finance teams still lose days matching invoices to purchase orders. If that is true at [Company], I can show the check we run. If not, I will not follow up."

AI message instructions: use one sourced fact about the company. Do not mention a customer logo. Do not claim a time saved. Ask one question.

## Risks
No LinkedIn seat id yet. Email step must be skipped for contacts with no verified address. [Company] and [FirstName] must be present or the contact waits.

## Status
draft

## Sources and assumptions
The pain ("lose days") is the offer's claim, not a measured fact about each account. The first line says "if that is true" for that reason.
```

## Weak copy to reject

"Hi, I hope this email finds you well. We are a leading AI platform helping companies transform finance. Do you have 15 minutes next Tuesday?"

It has no observation, a status claim ("leading"), and a calendar ask before a reason.

## Approval dialogue

After the user says "I like the email", ask: "Do you want this saved as a paused campaign, or do you also want it activated so it can send?"

Only the second answer, naming the campaign, is permission to set `active` true.

## Reply prompt

"Draft a reply to this interested LinkedIn message. Do not send it."

Write the reply, quote it, and stop. `send_unibox_message` waits for a separate yes.
