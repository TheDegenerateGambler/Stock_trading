# Prediction Market Risk Review

Use for: reviewing a prediction-market or trading-agent workflow for compliance, safety, data quality, privacy, and execution risk before it touches financial context, venue authentication, portfolio data, or automation. A review lens, not a build step.

Adapted from affaan-m/ECC (MIT), skills/prediction-market-risk-review/SKILL.md.

## Research-only rules

- These tools research and scan. They never give trading signals, never say buy or sell, never execute a trade. A scanner pick or a market price is an informational input, not advice.
- $0 rule. No paid tool, subscription, or credit in any plan this skill produces. Alpha Vantage free tier: 25 calls a day, 5 a minute, shared across the tools.
- Keys and secrets live in environment variables only. Never in the repo, never in a file, never pasted in chat. This repo has zero keys in it and stays that way.
- Every factual claim in a research output carries its source. Live-check a changing fact before acting on it.
- No personal info anywhere: no name, no email, no employer, no account details.

## Review gates

### Advice boundary

- Confirm the output is informational.
- Remove buy, sell, hold, and size recommendations.
- Keep manual decision points explicit. Nothing in these tools decides for the user.

### Venue and regulatory boundary

- Identify venue terms, geography restrictions, account limits, and API rules.
- Flag betting, derivatives, securities, or commodities ambiguity for legal review when relevant.
- Do not bypass venue restrictions or rate limits.

### Data quality

- Check market liquidity, spread, resolution rules, stale prices, and source timestamps.
- Separate public venue data from gated or private data. Do not mix public and private sources without labels.

### Security

- Do not request or store private keys, seed phrases, or passwords.
- Keep venue API keys out of logs and docs. Keys come from environment variables only.
- Use read-only scopes by default.
- This repo has no execution path. Circuit breakers, spend limits, dry runs, and human approval are review patterns for any private implementation that adds execution. Any execution-capable step is blocked here until a separate plan and explicit approval exist. There is no such plan.

### Privacy

- Minimise portfolio, financial, and knowledge-base data.
- Redact private sources in public artifacts.
- Preserve only the fields needed for the review.

## Output contract

Return:

1. scope reviewed
2. pass, warn, and fail findings
3. blocked actions
4. required mitigations
5. safe next step

If any execution-capable step is requested, require a separate implementation plan and explicit user approval. In this repo that approval does not exist, so the answer is no until it does.

## Related skills

- `prediction-market-oracle-research` for the research workflow this skill reviews.
- `llm-trading-agent-security` for the security patterns behind the gates.
