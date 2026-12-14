# Lookalike examples

Illustrative. These customers are fictional. Do not present the table as directory output.

## Prompt

"Here are our customers. Find companies like the ones who got value, not every logo we invoiced."

| Customer | What happened |
| --- | --- |
| Atelier Mohr | Expanded from one site to three. Still a customer. |
| Helio Presses | Bought, never finished onboarding, churned. |
| Nord & Fils | Renewed. The finance lead said the close dropped from nine days to four. |

Use Atelier Mohr and Nord & Fils. Use Helio Presses as a disqualifier: bought, no outcome.

## Expected shape

```markdown
# Lookalikes for invoice matching

## Best customers, not every logo
| Customer | Why they count as best | Trait to copy | Trait to ignore |
| --- | --- | --- | --- |
| Nord & Fils | Renewed, close went from 9 days to 4 | Multi-entity manufacturer, finance team owns the close | City, founder school |
| Helio Presses | Does not count. Churned before go-live | — | Do not copy "any manufacturer who signed" |

## Pattern
- Causal condition: more than one site, and a person still matches supplier invoices.
- Correlated: France, roughly 100–500 employees.
- Strength: weak-to-moderate. Two good seeds.

## Companies
| Company | Tier | Evidence | Why this tier | Next action |
| --- | --- | --- | --- | --- |
| Example Works | Near | Two plant addresses and an open AP clerk role on its careers page | Condition is on their site | Find the finance director |
| Example Trade | Stretch | Same industry label only | No evidence of multi-site invoice work | Check the careers page before anyone writes |

## Do not add
Helio Presses, current customers, software vendors.
```

If Gojiberry is connected, `search_companies` uses those traits: `headquarters: "France"`, `companySize` set to `51-200` and `201-500` (the brackets around 100–500 employees), and a manufacturing industry from `get_directory_industries`. Industry only ranks rows, so check each one. The preview has no company names: revealing 15 companies is 7.5 credits and waits for an explicit yes. Do not send a seed-company field.
