# Buying-signal examples

Fictional. Do not present the rows as live research.

## Prompt

"Northwind Ledger matches supplier invoices for mid-size manufacturers. Which signals should we track for finance directors in France and Germany?"

## Expected keep / drop

Keep:

| Signal | Event you can point at | Why it predicts a conversation | False positive | Where to see it |
| --- | --- | --- | --- | --- |
| New finance leader | A finance director started in the last 90 days | New owners reopen how the close is done | A director who moved between two plants of the same process | Company posts, role start dates |
| Hiring AP clerks | An open accounts-payable role that mentions invoice volume | They are staffing the manual job the product replaces | A generic "accountant" post with no volume | Careers page |
| Competitor invoice post | Someone in finance liked a post about invoice automation | They engaged with the problem | A like on the competitor's New Year post | The competitor's recent posts |
| ERP keyword | Engagement with posts about SAP or Dynamics invoice matching | Names the system the product has to sit beside | Any mention of SAP with no finance context | Posts containing a tight phrase |

Drop:

| Signal | Why it failed the test |
| --- | --- |
| Keyword "manufacturing" | Half the market matches. It is a fit filter, not timing. |
| Any new hire | A new plant manager does not own the invoice match. |
| Series A, any sector | Funding without a tie to payables is not this offer's trigger. |

This week's action: open the careers pages of ten manufacturers that already fit, and only then look for a finance director. A job post with no buyer stays in Watch.

## Gojiberry payload shape

Show this for approval. Do not send it until the user accepts a paused agent.

```json
{
  "name": "Northwind — manufacturer finance, FR/DE",
  "agent": {
    "agentType": "autopilot",
    "targetJobTitles": ["Finance Director", "Head of Accounting"],
    "targetIndustries": ["<value from directory industries>"],
    "targetCompanySizes": ["<bracket the account already uses>"],
    "targetLocations": ["France", "Germany"],
    "targetCompanyTypes": ["Private Company"],
    "minLeadScore": 0.6,
    "variables": [
      { "type": "RECENTLY_CHANGED_JOB", "value": "true" },
      { "type": "HIRING", "value": "true" },
      { "type": "SEARCH_KEYWORD", "value": "\"invoice matching\"" },
      { "type": "COMPETITOR_PAGE_URL", "value": "https://www.linkedin.com/company/<real-slug>" }
    ]
  },
  "campaign": { "active": false, "steps": [] }
}
```

The empty `steps` array is not a valid campaign. Replace it using `outbound-campaigns` before creation. Four variables is the minimum when any are sent. Industry and size must come from the directory suggestions or an existing agent, not from a guessed label. The competitor URL must be a real LinkedIn company page the user named.

## Prompt that should not spend credits

"Just tell me which signals matter."

Answer with the Keep / Drop tables. Do not reveal leads and do not launch a signal.
