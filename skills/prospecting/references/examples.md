# Prospecting examples

The companies below are fictional. They show the shape of a good answer. Do not present them as research.

## Prompt

"We sell Northwind Ledger, software that matches supplier invoices to purchase orders for manufacturers with 100 to 500 employees in France and Germany. Find 5 accounts and the person to contact."

## Missing input worth asking

Whether they already have customers, and whether finance or operations owns the budget. If the user says "just draft it", assume the economic buyer is the finance director and label that assumption.

## Expected output

```markdown
# Prospect list: invoice matching → French and German manufacturers, 100–500 employees

## ICP
- Causal condition: the company receives enough supplier invoices that a person still matches them to purchase orders.
- Buyer: finance director or head of accounting. They own the close.
- Blocker: IT, if a new tool has to pass the ERP.
- Company constraints: manufacturer, roughly 100–500 employees, France or Germany, not a pure distributor.
- Disqualifiers: accounting firms, software vendors, fewer than 100 employees, existing Northwind customers.

## Search plan
- Motion: title search inside firmographic filters.
- Account filters: manufacturing; France or Germany; size band that can employ a finance team.
- People filters: finance director, head of accounting, or controller. Skip a generic CEO unless the company is at the small end and has no finance leader.
- Sources: company site (what they make), careers page (finance hiring), public registry or LinkedIn company page.
- Stop rule: 5 accounts with a named finance owner, or stop and say the size band is too wide.

## Prospects
| Account | Person | Role | Why they fit | Evidence | Confidence | First angle |
| --- | --- | --- | --- | --- | --- | --- |
| Atelier Mohr GmbH | unknown | Finance director | Metal components, about 220 employees, Germany | Company site says made-to-order parts; careers page lists an accountant | medium | Ask how supplier invoices are matched before month-end |
| (next rows only if a real source was opened) | | | | | | |

## Cut line
Left out a 40-person workshop: too small for a dedicated finance owner. Left out a French software company: not a manufacturer.

## Sources and assumptions
Assumed the buyer is finance, not procurement. Person names stay unknown until a page that names them is opened. No emails were guessed.
```

## Weak answer to avoid

A table of "CFOs at SaaS companies" with invented email addresses and no reason the manufacturer ICP was dropped.

## Gojiberry prompt

"Search Gojiberry for finance directors at manufacturers in France. Show me the free preview before you reveal anyone."

Expected behavior: call the directory suggestions if the industry label is uncertain, run a lead search, show masked rows and `alreadyInContacts`, and stop before reveal until the user approves a credit count. See [gojiberry.md](gojiberry.md).
