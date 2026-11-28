# Prediction Market Oracle Research

Use for: reading prediction markets as a research input for the scanners and pickers. Market-implied probabilities, with the caveats attached, as one more signal to weigh next to news, filings, and the tools' own data.

Adapted from affaan-m/ECC (MIT), skills/prediction-market-oracle-research/SKILL.md.

## Research-only rules

- These tools research and scan. They never give trading signals, never say buy or sell, never execute a trade. A scanner pick or a market price is an informational input, not advice.
- $0 rule. No paid tool, subscription, or credit in any plan this skill produces. Alpha Vantage free tier: 25 calls a day, 5 a minute, shared across the tools.
- Keys and secrets live in environment variables only. Never in the repo, never in a file, never pasted in chat. This repo has zero keys in it and stays that way.
- Every factual claim in a research output carries its source. Live-check a changing fact before acting on it.
- No personal info anywhere: no name, no email, no employer, no account details.

## Guardrails

- Do not treat market prices as objective truth.
- Do not provide investment advice or trading recommendations.
- Separate venue mechanics, liquidity, incentives, and resolution rules from the implied signal.
- Call out manipulation, thin liquidity, stale markets, and ambiguous outcomes.
- For on-chain or execution-linked systems, run `llm-trading-agent-security` first. This repo has no execution path, so that review is about what must stay blocked, not about enabling it.

## Research workflow

1. Define the decision the signal is meant to inform.
2. Find relevant markets, events, tags, and venues.
3. Record market-implied probabilities with timestamps and source links.
4. Evaluate signal quality:
   - liquidity
   - spread
   - market age
   - trader and incentive concentration, if known
   - resolution authority
   - geography or account restrictions
5. Compare against non-market sources such as filings, news, polls, research, or the scanners' own data.
6. Recommend whether the signal is usable, weak, or unsuitable for the stated decision.

## Integration patterns

- Research assistant: source-grounded context for a human analyst.
- Scanner context: a market-implied probability next to a scanner pick, with its quality attached. It never changes a pick on its own.
- Alerting input: notify when probabilities, spreads, or liquidity cross a threshold.
- Scenario planning: compare multiple event outcomes without automating trades.

## Output contract

Use:

1. decision context
2. market sources
3. signal quality
4. comparison sources
5. integration recommendation
6. caveats

End with:

```text
Prediction-market signals are informational inputs, not investment advice.
```

## Related skills

- `prediction-market-risk-review` for the safety and compliance review of the same workflow.
- `market-research` for decision-oriented research.
- `research-ops` for the evidence-first workflow around this skill.
