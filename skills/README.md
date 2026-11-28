# Skills

Research playbooks for the trading tools. Each folder is one skill.

A skill is a playbook. It tells the assistant how to do one job, step by step. It is not a program you run. The assistant reads it and follows it.

These skills are research only. They do not place trades, they do not give trading signals, and they never say buy or sell. A scanner pick or a market price is an informational input, not advice.

## What is inside

- `prediction-market-oracle-research/` - reads prediction markets as a research input. Market-implied probabilities, with the caveats attached, weighed next to news, filings, and the tools' own data.
- `prediction-market-risk-review/` - reviews a prediction-market or trading-agent workflow for compliance, safety, data quality, privacy, and execution risk before it touches financial context.
- `llm-trading-agent-security/` - prompt-injection defense, key handling, API budget guards, and halt-on-bad-data patterns for anything that lets an LLM touch market data or tool inputs. Wallet and transaction patterns are marked not applicable: these tools never execute a trade.
- `market-research/` - research behind a trade idea or a tool decision. Market sizing, competitor comparisons, sector and company research, vendor checks.
- `deep-research/` - cited multi-source research reports. Uses web search and the tools' own news inputs, not paid services.
- `research-ops/` - evidence-first current-state research. Picks the right research lane and keeps fact, inference, and recommendation separate.
- `prompt-optimizer/` - takes a draft prompt, a scanner brief, or a research brief, diagnoses what is missing, and hands back a ready-to-paste improved version. Advisory only, it never executes the task.

## What works

- Each skill is written and staged. Each one was read from the source repo, condensed to the useful core, and reframed for these tools.
- Every skill carries the same rules: research only, no trading signals, no execution; $0, no paid tool or subscription; keys in environment variables only, never in the repo; every factual claim carries its source.
- The paid paths are documented as not available, not tried: firecrawl and exa for deep research, and the exa-search lane for fast discovery. The $0 path is web search plus the tools' own news inputs.

## Needs to be done

Things that do not work right now, or are missing.

- None of the 7 skills has been used on a live research run yet. First use should be reviewed closely.
- The skills point to the tools by folder name. They do not include the tools. The tools live in the folders next to `skills/`.
- The API budget guard in `llm-trading-agent-security` is a pattern, not wired code. The tools do not enforce it yet.
- The wallet and transaction sections of the source security skill are marked not applicable here. If execution is ever added, that would need a separate plan and explicit approval. There is no such plan.
