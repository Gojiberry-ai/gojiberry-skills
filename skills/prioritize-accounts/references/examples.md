# Prioritization examples

Fictional rows. They show the judgment, not a real book of business.

## Prompt

"We can hold ten conversations this week. Northwind Ledger is for manufacturers that still match invoices by hand. Here are six accounts. Who comes first?"

The user then pastes: two manufacturers with a new finance director, one manufacturer with no news, one software company, one customer, one contact marked unsubscribed.

## Expected cut

```markdown
# Priority: Northwind Ledger, next 10 conversations

## Rule
Causal condition: manufacturer, payables still matched by hand. Freshness: 90 days. Capacity: 10, but only six accounts were provided.

## Excluded
1 current customer. 1 unsubscribed contact. They are not ranked.

## Now
| Rank | Account | Person | Fit | Timing | Access | Why now | Next action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Atelier Mohr | finance director, started in March | 2 | 3 | 2 | New owner of the close, manufacturer | Hand to outbound after the user approves the list |
| 2 | Helio Presses | unknown buyer, AP clerk job posted last month | 2 | 2 | 1 | Hiring for the manual job | Find the finance director before writing |

## Near misses
| Account | Band | Missing fact |
| --- | --- | --- |
| Nord Fabrics | Nurture | Manufacturer, no dated event |
| Cloudbridge SAS | Ignore | Software company, causal condition absent |

## Do not work
Anything that is already a customer or has asked not to be contacted, regardless of title.

## Sources and assumptions
Fit scores use only the labels in the prompt. "Matched by hand" was not re-checked on the company sites. Person names that were not in the prompt stay unknown.
```

## What not to do

Do not put Cloudbridge first because the contact is a "Chief Digital Officer". Seniority is not fit.

Do not enrich all six "so the list is complete". Ask before spending credits, and only for Now rows that are missing a channel the user intends to use.

## Gojiberry prompt

"Who should I contact today?"

Expected when connected: read contacts and, if the API is available, `GET /v1/daily-recap`. Quote `score_reasoning` for the top rows. Separate interested replies from new leads. Do not approve or send. Offer the top names and the credit cost only if a channel is missing.
