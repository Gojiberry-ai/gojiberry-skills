# Buying-signal examples

Illustrative. The companies and events are fictional. Do not present them as live intent.

## Find people now

Prompt: "Who is in market for Northwind Ledger this month? We match supplier invoices for mid-size manufacturers in France."

They asked for people. Return rows, not a strategy memo.

```markdown
# In market: invoice matching

| Account | Person | Signal | Date | Evidence | Fit | Next action |
| --- | --- | --- | --- | --- | --- | --- |
| Atelier Mohr | Camille Bernard | Job post for an accounts-payable clerk who "matches invoices to POs" | 2026-03-02 | Careers URL | Manufacturer, ~200 people, France | Confirm the post is still open, then a one-line question |
| Helio Presses | Unknown | Series B announced | 2024-11-01 | Press release | Manufacturer, but the round is outside 90 days | Not this week. Watch for a finance hire |

## Unknown
No dated event found for three other manufacturers. That is unknown, not proof they are out of market.
```

## Choose what to monitor

Prompt: "Which buying signals should we track?"

Keep four to six. A hiring post for the job the product replaces, a new finance director, a recent round that funds operations, and a keyword a buyer would write, such as `"\"invoice matching\""`. Drop "AI", "software", and hiring a designer. Name where to see each one this week without Gojiberry.

## Start monitoring

Prompt: "Set this up in Gojiberry."

Show a paused `create_full_cycle_agent` payload: `campaign.active: false`, 4 to 15 variables, no `EVENT_KEYWORD`. Create it only after they approve the paused draft. `launch_source_signal` is a separate yes and costs 10 credits even if nobody is found. If Gojiberry is not connected, give the manual check and the Claude, Claude Code, Cursor, or Codex link from [gojiberry.md](gojiberry.md). Do not claim the agent exists.
