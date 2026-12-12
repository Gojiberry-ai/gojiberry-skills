# Website copy

Short, public descriptions and example prompts. These are for a marketing page. The agent-facing instructions live in each `SKILL.md`.

Install line while the repository is the private repo `pe-domino/gojiberry-skills`:

```text
npx skills add pe-domino/gojiberry-skills --skill <slug>
```

Install line for the marketing site, only after transfer to `Gojiberry-ai/skills` and a decision to make it public:

```text
npx skills add Gojiberry-ai/skills --skill <slug>
```

## Prospecting

**Slug:** `prospecting`

**Summary:** Find the B2B companies and people who could buy.

**Description:** Turn an offer into a clear ideal customer, a search plan, and a short list of accounts and buyers. Each row says why they fit, what evidence supports that, and what the first conversation should be about. The skill does the thinking even if you never connect Gojiberry. Connect Gojiberry when you want the list kept current from the directory.

**Example prompts:**

- Find 15 manufacturers in France and Germany who still match supplier invoices by hand, and name the finance person to contact.
- Here is our website. Draft the ICP, then tell me who we should not sell to.
- Build a prospect list for heads of sales at B2B SaaS companies with 50 to 200 employees. Show your evidence. Do not invent emails.
- Search my Gojiberry directory for this ICP and show the free preview before revealing anyone.

## Buying signals

**Slug:** `buying-signals`

**Summary:** See which buyers are actually in market.

**Description:** Choose the few signals that mean someone has a reason to talk this month, and drop the ones that only match a job title. The plan covers keywords, competitor engagement, job changes, hiring, funding, and technology. Gojiberry can watch the same signals every day once you approve a paused agent.

**Example prompts:**

- Which buying signals should we track for finance directors at mid-size manufacturers?
- A company just hired three SDRs. Is that a reason for us to reach out, or noise?
- Turn these six signal ideas into a set Gojiberry can run. Keep the campaign paused.
- Show me who in our account engaged with a competitor this month, and separate real intent from a casual like.

## Lookalike companies

**Slug:** `lookalike-companies`

**Summary:** Find companies that resemble the customers you already won.

**Description:** Start from real customers, keep the traits that made them buy, and ignore the coincidences. You get near, adjacent, and stretch accounts, plus who to contact next. Connect Gojiberry to search the company directory with those traits. The skill will not guess a seed-company API field the docs do not list.

**Example prompts:**

- Here are our last ten customers. Find companies like the ones who expanded, not like every logo we have.
- Split our customers into clusters if they do not share one pattern.
- Search Gojiberry for French companies that match this pattern. Do not spend credits yet.
- We only have three customers. Tell me how weak the lookalike pattern is before you build a long list.

## Outbound campaigns

**Slug:** `outbound-campaigns`

**Summary:** Build the outbound campaign. Send it only when you say so.

**Description:** Design one sequence for one buyer: the audience, the LinkedIn and email steps, and the copy. The first line has to be specific enough that it would be wrong for a random company. If Gojiberry is connected, the campaign is created paused and in review. Nothing goes out without an explicit yes.

**Example prompts:**

- Write a three-step LinkedIn and email sequence for finance directors. Do not send it.
- Review this cold email and tell me if the first line could be sent to anyone.
- Create this campaign in Gojiberry as paused, with review mode on. Do not activate it.
- Draft a reply to this interested LinkedIn message and wait for me to approve the send.

## Prioritize accounts

**Slug:** `prioritize-accounts`

**Summary:** Decide who is worth a conversation this week.

**Description:** Rank accounts by whether they fit, whether something just happened, and whether you can reach a buyer. Do-not-contact records stay off the list. You get a short Now list, the near misses, and the one fact that would change the order. Connected Gojiberry contact scores can feed the ranking. Reading them does not spend credits.

**Example prompts:**

- Who should I contact today, and why?
- We can take ten meetings. Rank this export and cut a hard line.
- Which leads waiting for review are worth approving, and which should we reject?
- Use our Gojiberry scores, but show me when you disagree with them.
