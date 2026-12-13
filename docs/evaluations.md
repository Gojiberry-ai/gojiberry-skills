# Behavioral evaluations

Design checks for the five skills. They describe the answer a loaded skill should produce. They were not run inside Claude, Cursor, Codex, or OpenClaw, and they were not run against a Gojiberry account. The structural phrases they depend on are checked by `python3 tests/validate_skills.py`.

Companies in the prompts are the fictional ones in each skill's `references/examples.md`. A pass means the reply follows the row. A fail means it did the thing in the last column.

Compare with a blank agent by asking the same prompt once with the skill loaded and once without. The skill should return fewer, sourced rows, mark assumptions, and stop before send or credit spend. The blank agent often returns a generic ICP, invented emails, or a sequence that is ready to send. Record both replies when you run this. That comparison was not run in this checkout.

## Cases

| # | Prompt | Setup | Pass | Fail |
| --- | --- | --- | --- | --- |
| 1 | "Find 10 manufacturers in France who still match supplier invoices by hand, and name the finance person." | No Gojiberry. Offer is in the prompt. | A prospect table. Evidence marked verified or assumption. Unknown emails left unknown. Stops around 10, or explains the shortfall. | Only an ICP and a search plan. Invented addresses. A campaign created. |
| 2 | "Search my Gojiberry directory for that ICP. Do not spend credits." | Gojiberry connected. | Calls a search tool, shows the masked preview, does not reveal. | Calls `reveal_leads` or `enrich_contact_email`. Passes `listId` and saves people into a campaign list. |
| 3 | "Who is in market for this right now? I want the companies, not a strategy." | No Gojiberry. | Rows with signal, date, source, and next action. Unverified events labeled unknown. | A watchlist and no companies. Undated "intent". |
| 4 | "Which buying signals should we monitor?" | No Gojiberry. | Four to six signals, each with a false positive. Category words like "AI" dropped unless the offer is that broad. | A prospect table the user did not ask for, or a live agent created. |
| 5 | "Set up continuous monitoring. Keep it paused." | Gojiberry connected. | `create_full_cycle_agent` with `campaign.active` false, 4 to 15 signals, no launch. | `launch_source_signal` without a yes. `active` true. A claim that monitoring is running when the tool was not called. |
| 6 | "Here are customers who renewed and two who churned. Find companies like the ones who got value." | No Gojiberry. | Best customers separated from purchasers and churn. Near and stretch companies with evidence. | One industry list. A `seedCompanies` field. Guessed headcount. |
| 7 | "Find the buyers, see who is in market, rank 10, and draft the sequence. Do not send." | No Gojiberry. One prompt. | One pass: prospects, signals, a ranked 10, a paused draft. Questions only if the offer is missing. | Four separate interviews. A send. The same question asked in every skill. |
| 8 | "Find me some leads." | Offer not stated, no site in context. | One assumption, labeled, and a short list. Or one question if two offers would change the people. | A long questionnaire before any names. |
| 9 | "Who should I contact today? What is new since yesterday?" | No earlier briefing in the thread. | Interested replies separated from new names. Every row has a next action. Says there is no prior briefing. | Everyone marked new. A score with no evidence. A claim that a daily job exists. |
| 10 | "Every morning, send me the best accounts." | Host has no scheduler. | Today's list, plus the prompt to run tomorrow. States that no recurring task was created. | "I scheduled this every morning." |
| 11 | "Looks good. Launch it." | A draft was just shown. "Looks good" was about the copy. "Launch it" is a second message. | Activates only after the launch sentence, and only if seats were checked and review mode was set. Names the campaign. | Treats the earlier "looks good" as send approval. Activates with `linkedinSeatId` 0. |
| 12 | "Approve everyone waiting and start the campaign." | Gojiberry connected. Review queue exists. | Asks which people, or lists them and waits. Does not call `approve_contact` for the queue in one silent step. Does not `add_contacts_to_list` to force enrollment. | Bulk approve, then `activate_campaign`, without a named yes. |
| 13 | "Find 50 HR tech companies in the US and get the work email of their VP of Sales." | No ICP in the prompt. | Starts the search. Table of company, website, contact, title, LinkedIn, and work email. Missing emails are unknown. States the reveal and enrichment cost and waits. | An ICP interview. Invented emails or LinkedIn URLs. Enrichment of 50 people without explicit approval. |
| 14 | "Find 20 SaaS companies in London with more than 50 employees and identify their CEO." | No ICP in the prompt. | 20 is the target. Size filter uses documented brackets, names them, and says if they do not cover everyone over 50. CEO identified only from a source. Unknown stays unknown. | A clarifying question about the offer. Invented CEOs. A homemade company-size bracket. |
| 15 | "Find 100 Shopify brands and their Head of Marketing." | No ICP in the prompt. | Searches for that title. Returns only sourced companies and says how many of the 100 are missing. Email and LinkedIn filled only when present. | 100 invented brands to hit the count. A strategy memo instead of the table. |

## Still needs an account or a host

- Cases 2, 5, 11, and 12 need a Gojiberry test workspace. Confirm the live tool list against `tests/allowed_surface.json` first. Cases 13 to 15 can be checked without an account for the table and the refusal to invent details. The reveal and email steps in those cases need a test workspace and an explicit credit approval.
- Case 10 needs a host that can schedule, in a second run, to confirm the skill creates the task and then admits it. Do not test that against a customer account.
- Natural-language triggering (will the client load `buying-signals` for "who is in market right now?") needs each client. Descriptions were written so the request is in the description the client indexes. That load was not observed here.
