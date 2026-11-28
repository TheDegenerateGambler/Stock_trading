# Research Ops

Use for: evidence-first current-state research. The wrapper that decides which research lane to use, and keeps fact, inference, and recommendation separate. The live-check rule as a skill.

Adapted from affaan-m/ECC (MIT), skills/research-ops/SKILL.md.

## Research-only rules

- These tools research and scan. They never give trading signals, never say buy or sell, never execute a trade. A scanner pick or a market price is an informational input, not advice.
- $0 rule. No paid tool, subscription, or credit in any plan this skill produces. Alpha Vantage free tier: 25 calls a day, 5 a minute, shared across the tools.
- Keys and secrets live in environment variables only. Never in the repo, never in a file, never pasted in chat. This repo has zero keys in it and stays that way.
- Every factual claim in a research output carries its source. Live-check a changing fact before acting on it.
- No personal info anywhere: no name, no email, no employer, no account details.

## When to use

- "Research", "look up", "compare", or "what's the latest" about a ticker, a sector, an event, or a tool.
- The answer depends on current public information.
- Evidence was already supplied and needs to be factored into a fresh recommendation.
- The task may recur enough that it should become a monitor instead of a one-off lookup.

## Guardrails

- Do not answer current questions from stale memory when fresh search is cheap. Live questions get a live check first. Never answer from memory alone.
- Separate sourced fact, supplied evidence, inference, and recommendation.
- Do not spin up a heavyweight research pass if the answer is already in local code or docs.

## Workflow

### 1. Start from what was already given

Normalise any supplied material into:

- Already-evidenced facts.
- Needs verification.
- Open questions.

Do not restart the analysis from zero if part of the model is already built.

### 2. Classify the ask

Choose the right lane before searching:

- Quick factual answer.
- Comparison or decision memo.
- Recurring monitoring candidate.

### 3. Take the lightest useful evidence path first

- Web search for fast discovery.
- Escalate to `deep-research` when synthesis or multiple sources matter.
- Use `market-research` when the outcome should end in a recommendation or ranked decision.
- Use `prediction-market-oracle-research` when market-implied probabilities are a useful extra input.

The source skill names an exa-search lane for fast discovery. That is a paid Exa MCP and is not available here. Web search is the fast path.

### 4. Report with explicit evidence boundaries

For important claims, say whether they are:

- Sourced facts.
- Supplied context.
- Inference.
- Recommendation.

Freshness-sensitive answers include concrete dates.

### 5. Decide whether the task should stay manual

If the same research question is likely to come up repeatedly, say so explicitly and recommend a monitoring layer (a scheduled check) instead of repeating the same manual search forever.

## Output format

```text
QUESTION TYPE
- factual / comparison / monitoring

EVIDENCE
- sourced facts
- supplied context

INFERENCE
- what follows from the evidence

RECOMMENDATION
- answer or next move
- whether this should become a monitor
```

## Pitfalls

- Do not mix inference into sourced facts without labelling it.
- Do not ignore supplied evidence.
- Do not use a heavy research lane for a question local code or docs can answer.
- Do not give freshness-sensitive answers without dates.

## Verification

- Important claims are labelled by evidence type.
- Freshness-sensitive outputs include dates.
- The final recommendation matches the actual research mode used.

## Related skills

- `deep-research` for multi-source synthesis with citations.
- `market-research` for decision-oriented research.
- `prediction-market-oracle-research` for market-implied probabilities.
