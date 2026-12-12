# Lookalike examples

Fictional seeds. Do not treat the candidate companies as real results.

## Prompt

"Our best Northwind Ledger customers are Atelier Mohr, Helio Presses, and three other manufacturers around 200 employees who still match invoices by hand. Find ten companies like them in France."

## Expected pattern

```markdown
# Lookalikes for Northwind Ledger

## Seeds
| Customer | Why they bought | Trait to copy | Trait to ignore |
| --- | --- | --- | --- |
| Atelier Mohr | Two entities, invoices still matched in spreadsheets | Multi-entity manufacturer with a manual match step | They are in Baden-Württemberg specifically |
| Helio Presses | AP team of four, SAP, close takes nine days | A small AP team on an ERP | The founder's school |

## Pattern
- Causal condition: a manufacturer whose payables team still matches supplier invoices to purchase orders by hand.
- Correlated: about 100–500 employees, France or a neighbor country, an ERP mentioned in jobs or on the site.
- Disqualifiers: accounting firms, existing customers, companies that already advertise an invoice-automation tool as theirs.
- Pattern strength: weak until two more seeds are confirmed. Three names were promised and two were described.

## Near
| Company | Evidence for the causal condition | Size / market | Confidence |
| --- | --- | --- | --- |
| (only after a page is opened) | Careers post for an AP clerk that says "matching factures" | France, size unknown until a source says it | low |

## Adjacent
A German manufacturer in the same size band. Listed separately because the user asked for France.

## Stretch
Same industry label, no evidence of a manual match step. Not a recommendation to contact.

## Next buyer to find
Finance director or head of accounting, after a company is in Near.

## Sources and assumptions
The causal condition is inferred from the user's sentence "matched by hand". It was not verified on the seed websites in this example.
```

## Prompt that should produce two lists

"Half our customers are manufacturers and half are wholesale distributors."

Return two patterns. Do not blend them into "companies that move physical goods".

## Gojiberry prompt

"Using that pattern, search companies in France. Do not reveal them yet."

Expected: `search_companies` with industry, headquarters, size, and `isB2b` only after those values are resolved. Show masked rows (id, size, industry, headquarters). Stop before `reveal_companies`. Do not create a lookalike agent with an invented seed field.
