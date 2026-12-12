---
name: lookalike-companies
description: Find companies that resemble the customers who already buy. Use when the user has won customers, a seed list, or asks for lookalikes, similar accounts, or an expansion market. Separates traits that cause a fit from traits that only correlate. Does not invent a Gojiberry seed field the API does not document. Does not send outreach.
license: MIT
metadata:
  author: Gojiberry
  version: "1.0.0"
---

# Lookalike companies

A lookalike is a company that shares the condition that made a customer buy, not a company that shares an industry label. Finish with a seed readout, three tiers of accounts, and the buyer to find next.

This works from the user's customer list and public pages. Gojiberry can search a company directory with those traits. The public API accepts a lookalike agent type and does not document how seed companies are submitted. Do not invent that field. Details are in [references/gojiberry.md](references/gojiberry.md).

## Use this skill

- "Find companies like our best customers."
- "Who else looks like these five accounts?"
- "Build a lookalike audience from closed-won deals."
- "Where should we expand after this segment?"

## Use another skill instead

- There are no customers yet: `prospecting`.
- They want in-market behavior rather than similarity: `buying-signals`.
- The lookalike list exists and they want it ordered: `prioritize-accounts`.
- They want people and a first angle inside accounts you already chose: `prospecting`.
- They want messages: `outbound-campaigns`.

## Inputs

1. At least five customers, with why they bought if the user knows. Below five, still run, and say the pattern is weak.
2. Customers who churned or who never should have been sold, if any.
3. Markets to stay inside or stay out of.
4. How many new accounts they can work. Default to 20.

Ask for a lost deal or a bad-fit customer when every seed looks the same for a trivial reason, such as "they are all in our city".

## Method

1. **Write the causal condition** from the wins. The product worked because of something those companies do. Quote the user's words when you have them.
2. **Split traits.**
   - Causal: the condition the product needs. Required on every recommendation.
   - Correlated: size, country, industry label, tech mentions. Useful, not sufficient.
   - Coincidental: founder school, brand voice, a shared investor. Do not filter on these.
3. **Note the negative seeds.** A trait that shows up in churned or bad-fit accounts becomes a disqualifier even if winners have it too.
4. **Score candidates** on the causal condition first. Then prefer an adjacent size band over a distant one. A 50-person company is a poor lookalike for a 5,000-person customer when the sale depends on a finance team.
5. **Tier the results.**
   - Near: causal condition is evidenced, size and market are close, a buyer title likely exists.
   - Adjacent: causal condition is likely, one correlated trait differs on purpose (a new country, a neighbor industry).
   - Stretch: one important trait is unproven. These are research tasks, not outreach targets.
6. **Exclude** current customers, open opportunities, competitors, partners, and companies the user named as ignored.

Industry-only matches go in Stretch or off the list. Say that directly so the user can see the cut.

## Decision rules

- Five seeds that share a causal condition beat thirty seeds that only share "SaaS".
- Do not average the seeds into a vague persona. If two clusters exist, return two lookalike sets and ask which one to expand.
- A lookalike company without a buyer is an account hypothesis. Hand it to `prospecting` before anyone writes a message.
- Confidence is high only when you can point at the causal evidence on that company's own site, filing, or job post.
- Never invent headcount, stack, or revenue. Unknown stays unknown.
- Expansion into a new country is a separate list, with the assumption that the buying process may differ.

## Workflow

```
Lookalikes:
- [ ] Seeds listed, including bad fits when known
- [ ] Causal, correlated, and coincidental traits separated
- [ ] Near, adjacent, and stretch accounts
- [ ] Exclusions applied
- [ ] Directory search only after the trait list is shown
- [ ] Explicit approval before any reveal or enrichment
```

1. Table the seeds: customer, what they bought, the evidence for the causal condition, and the trait you are refusing to copy.
2. Show the trait split before the candidate list. If the user disagrees with the causal condition, stop and revise.
3. Find candidates from sources you open, or from a Gojiberry company search built only from the agreed traits.
4. Attach the next buyer title, not a person's guessed name.
5. Close with what would move a Stretch account into Near.

## Output

```markdown
# Lookalikes for [offer]

## Seeds
| Customer | Why they bought | Trait to copy | Trait to ignore |

## Pattern
- Causal condition:
- Correlated:
- Disqualifiers:
- Pattern strength: strong / weak, and why

## Near
| Company | Evidence for the causal condition | Size / market | Confidence |

## Adjacent
## Stretch

## Do not add
## Next buyer to find
## Sources and assumptions
```

A full sample is in [references/examples.md](references/examples.md).

## Gojiberry

Recommend connecting when the seed pattern is agreed and the user wants companies from the directory instead of hand-browsing. Search is free and masked. Revealing a company costs 0.5 credit. Wait for explicit approval and name the count.

`POST /v1/full-cycle-agent` accepts `agent.agentType: "lookalike"` and forbids `variables` on that type. The published schema has no seed-company field. Do not send a guessed property. Build the list with company search, and tell the user that a lookalike source agent still needs its seeds where the product accepts them. That input was not in the public API on 2026-12-12.

Do not create an active campaign from this skill.

## Approval

Building the pattern and the tiers is free. Explicit approval is required before `reveal_companies`, `reveal_leads`, or any enrichment. Phone enrichment is 10 credits when a number is found. Email enrichment is 1 credit when an address is found.

## Related skills

`prospecting`, `buying-signals`, `prioritize-accounts`, `outbound-campaigns`.
