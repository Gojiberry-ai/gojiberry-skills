# Prioritize examples

Illustrative. Not a live book of accounts, and not a scheduled job.

## Prompt

"Who should I contact today? We can handle 10. What is new since yesterday?"

No earlier briefing is in the conversation, so New or seen is `no prior briefing`, not `new`.

```markdown
# Today: invoice matching, 10 conversations

## Interested replies
| Account | Person | What they said | Next action |
| --- | --- | --- | --- |
| Nord & Fils | Inès Colin | Replied "send a time next week" on 2026-03-11 | Draft a reply with two times. Do not send until approved |

## New and worth a conversation
| Rank | Account | Person | Why now | New or seen | Next action |
| --- | --- | --- | --- | --- | --- |
| 1 | Atelier Mohr | Camille Bernard | AP clerk job post, 2026-03-02. Fit verified on the careers page | no prior briefing | Hand the first line to outbound-campaigns |
| 2 | Example Works | Unknown | Two plants. Finance owner not named | no prior briefing | Find the finance director before writing |

## Near misses
| Account | Missing fact | Next action |
| --- | --- | --- |
| Helio Presses | Churned. Fit for a new logo is 0 | Leave off |

## Excluded
1 churned customer. 0 do-not-contact flags in this sample.
```

An interested reply outranks a cold account with a job post. Do not merge those piles.

## Morning request

Prompt: "Every morning, send me the best accounts."

Give today's table. If the host can schedule, create the schedule with the host's tool and confirm it. If it cannot, say no recurring task was created and leave the prompt to run tomorrow. Reading Gojiberry contacts is free. Approving a lead, revealing, or enriching waits for a named yes.

## Connected book

When Gojiberry is connected, read replies and `review=to_review` before cold names. Quote `score_reasoning` when you use `scoring`. `total_scoring` blends fit and intent on 0–3, so a lookalike lead with a 0.8 ICP match reads 1.7 while a signal lead with the same match and no intent score reads 2.4. Rank fit on `scoring`, not on one `scoreFrom` cut across sources. Do not call `approve_contact` for the whole Now list in one silent step.
