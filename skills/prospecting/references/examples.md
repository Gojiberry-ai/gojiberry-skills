# Prospecting examples

Illustrative. Northwind Ledger, Atelier Mohr, and the people below are fictional. Do not present them as research or as a Gojiberry result.

## Prompt

"We sell Northwind Ledger, software that matches supplier invoices to purchase orders for manufacturers with 100 to 500 employees in France and Germany. Find 5 accounts and the person to contact."

The user asked for people, so the answer is a prospect table. Assume the economic buyer is the finance director, and label that assumption, unless their site or notes say otherwise. Do not stop after the ICP.

## Expected shape

```markdown
# Prospects: invoice matching → French and German manufacturers

## Who we looked for
- Causal condition (assumption, from the prompt): a person still matches supplier invoices to purchase orders.
- Buyer (assumption): finance director or head of accounting.
- Blocker: IT, if a new tool has to pass the ERP. Unknown until a source says so.
- Disqualifiers: accounting firms, software vendors, existing Northwind customers, under 100 employees.

## Prospects
| Account | Person | Role | Why they fit | Evidence | Status | First angle |
| --- | --- | --- | --- | --- | --- | --- |
| Atelier Mohr | Camille Bernard | Finance director | Multi-site manufacturer; careers page is hiring an accounts-payable clerk | Careers page, opened 2026-03-02 | verified | You are hiring someone to match invoices. Is that still a weekly job? |
| Helio Presses | Unknown | Head of accounting | Makes industrial presses in Lyon. No finance leader named on the site | Company site, "about" page | assumption on the person | Who owns the supplier-invoice close? |

## Left off
A distributor with 80 employees. The size disqualifier removed them.

## Sources
Pages actually opened, listed with dates. Fields not on those pages stay unknown. No emails invented.
```

A connected Gojiberry run adds a masked `search_leads` preview and stops before `reveal_leads` unless they approve the count. It does not create a campaign.
