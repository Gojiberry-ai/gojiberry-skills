# Website copy

Public page text for the Framer site. Agent instructions stay in each `SKILL.md`.

Install, after the repository is public:

```text
npx skills add Gojiberry-ai/skills
```

One skill:

```text
npx skills add Gojiberry-ai/skills --skill <slug>
```

Until that transfer, reviewers with access use `pe-domino/gojiberry-skills` in place of `Gojiberry-ai/skills`. Node.js 22.20 or later. Connection is optional: https://mcp.gojiberry.ai/mcp and https://dev.gojiberry.ai/mcp-server.

Library: Gojiberry Sales Skills

Headline: Open-source sales skills for AI agents.

Subhead: Find buyers, catch buying signals, expand from your best customers, decide who to contact today, and draft the outreach. Your agent does the work. You approve anything that sends or spends credits.

## Prospecting

**Slug:** `prospecting`

**Summary:** Qualified companies and the people to contact.

**Description:** Turn an offer into a short list of accounts and buyers, or run a company, contact, or email search the user already specified. A request that names the companies and the title does not wait for an ICP. Each row can include company, website, contact name, job title, LinkedIn URL, and work email when those values are actually available. Missing details stay unknown. Connect Gojiberry when you want a free directory preview. Revealing a lead costs 0.5 credit, and a found email costs 1. Both wait for approval.

**Example prompts:**

- Find 10 manufacturers in France and Germany who still match supplier invoices by hand, and name the finance person.
- Here is our website. Who should we sell to, and who should we skip?
- Find 50 HR tech companies in the US and get the work email of their VP of Sales.
- Find 20 SaaS companies in London with more than 50 employees and identify their CEO.
- Find 100 Shopify brands and their Head of Marketing.

**Expected output:** For a direct search, a table of company, website, contact, title, LinkedIn, and work email. Unknown cells stay unknown, and enrichment waits for an explicit credit approval. For an open-ended request, a prospect table with why they fit, evidence, verified or assumption, and a one-sentence angle. Not a research plan by itself.

## Buying signals

**Slug:** `buying-signals`

**Summary:** Buyers who have a reason to talk this month.

**Description:** Three jobs. Find the companies and people showing a relevant signal right now. Decide which signals are worth watching. Or start a paused Gojiberry monitor. A job title is not a signal. If you ask for prospects, you get prospects, each with the event, the date, and the next action.

**Example prompts:**

- Who is in market for this offer right now? I want the companies, not a strategy.
- Which buying signals should we monitor for finance directors at mid-size manufacturers?
- Set up continuous monitoring for those signals. Keep the campaign paused and do not launch anything yet.

**Expected output:** For a people request, a table of account, person, signal, date, evidence, and next action. For a watchlist, four to six signals and the false positives. For setup, a paused agent payload, created only after approval.

## Lookalike companies

**Slug:** `lookalike-companies`

**Summary:** Companies like the customers who got value.

**Description:** Start from real customers. Keep the ones who expanded, renewed, or reached the outcome. Ignore logos that only purchased, and customers who churned. You get near, adjacent, and stretch companies, each with evidence. Connect Gojiberry to search the company directory with those traits. The skill will not guess a seed-company API field.

**Example prompts:**

- Here are our last ten customers and two who churned. Find companies like the ones who got value.
- We only have three customers. Tell me how weak the pattern is, then find the closest accounts anyway.
- Search Gojiberry for companies that match this pattern. Do not spend credits yet.

**Expected output:** Which customers count as best, the causal trait, and a company table with tier, evidence, and the buyer to find next.

## Outbound campaigns

**Slug:** `outbound-campaigns`

**Summary:** The sequence, reviewed and unsent until you say so.

**Description:** Turn the buyers and signals you already have into one LinkedIn and email campaign, or review a campaign you paste in. The first line has to be specific enough that it would be wrong for a random company. If Gojiberry is connected, the skill checks that a LinkedIn or email seat exists, then creates the campaign paused and in review. "Looks good" approves the words. Sending needs a separate yes.

**Example prompts:**

- Write a three-step sequence for these finance directors. Do not send it.
- Review this cold email. Tell me if the first line could be sent to anyone.
- Create this campaign in Gojiberry as paused, with review on. Do not activate it.

**Expected output:** Audience, steps, copy, and a status of draft or paused. No claim that a message was sent.

## Prioritize accounts

**Slug:** `prioritize-accounts`

**Summary:** Who to contact today, and why.

**Description:** Rank the book you already have. Interested replies come before new prospects. Every account has a next action. Ask for it every morning. The skill creates a recurring task only when your agent can actually schedule one, and it says so. Connected Gojiberry contacts and replies can feed the list. Reading them does not spend credits.

**Example prompts:**

- Who should I contact today, and why?
- Find my 10 hottest accounts.
- Every morning, send me the best accounts to reach out to.
- What new opportunities appeared since my last briefing?

**Expected output:** Interested replies, then a ranked list with why now, whether the account was seen before, and a next action. A note when no earlier briefing exists. No claim that a daily job was created unless it was.
