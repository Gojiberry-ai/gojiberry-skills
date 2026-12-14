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

## Direct search

These prompts are complete. Do not ask for an ICP, an offer, or a causal condition.

- Find 50 HR tech companies in the US and get the work email of their VP of Sales.
- Find 20 SaaS companies in London with more than 50 employees and identify their CEO.
- Find 100 Shopify brands and their Head of Marketing.

Illustrative shape for the first prompt. The row is fictional. Do not present it as research, and do not copy the unknown cells into a real answer as if they were looked up.

```markdown
| Company | Website | Contact | Title | LinkedIn | Work email |
| --- | --- | --- | --- | --- | --- |
| Example HR | example-hr.invalid | Unknown | VP of Sales | unknown | unknown |

49 more rows only if a source named them. Work email stays unknown until a source contains it.
Reveal 50 leads: 0.5 credit each. Email enrichment: 1 credit when found, free on a miss.
Waiting for explicit approval before reveal or enrichment.
```

Use their count. Say how many sourced rows you actually have. Never invent a LinkedIn URL or a work email to fill the quota.

How each prompt maps onto a connected Gojiberry directory:

- HR tech VPs of Sales: `search_leads` with `jobTitle: "VP of Sales"`, `location: "United States"`, and the closest industry from `get_directory_industries`. There is no HR tech value: `Human Resources` is nearest and also covers HR services, PEOs, and staffing. Industry only ranks rows, so drop the ones that are not HR software. Quote 50 × 0.5 = 25 credits to reveal, plus up to 50 credits for emails found.
- London SaaS CEOs, more than 50 employees: either `search_leads` with `jobTitle: "CEO"`, `location: "London"`, `companySize: "51+"`, then check each company is SaaS, or start from `search_companies` with `isSaas: true`, `headquarters: "London"`, and `companySize` set to `51-200`, `201-500`, `501-1000`, `1001-5000`, `5001-10000`, `10001+`. Say which one you ran.
- Shopify brands' Heads of Marketing: `search_companies` with `technologiesUsed: "shopify"`, reveal the companies, then `search_leads` with their `companyUrl` and `jobTitle: "Head of Marketing"`. Quote about 1 credit per finished row: 0.5 for the company and 0.5 for the person. A Shopify match means Shopify appeared in a job post or on the site.
