# Prompt Optimizer

Use for: take a draft prompt, a scanner brief, or a research brief, diagnose what is missing, and hand back a ready-to-paste improved version. Advisory only. It never executes the task.

Adapted from affaan-m/ECC (MIT), skills/prompt-optimizer/SKILL.md.

## Research-only rules

- These tools research and scan. They never give trading signals, never say buy or sell, never execute a trade. A scanner pick or a market price is an informational input, not advice.
- $0 rule. No paid tool, subscription, or credit in any plan this skill produces. Alpha Vantage free tier: 25 calls a day, 5 a minute, shared across the tools.
- Keys and secrets live in environment variables only. Never in the repo, never in a file, never pasted in chat. This repo has zero keys in it and stays that way.
- Every factual claim in a research output carries its source. Live-check a changing fact before acting on it.
- No personal info anywhere: no name, no email, no employer, no account details.

## When to use

- "Optimise this prompt", "improve my prompt", "rewrite this prompt", "help me prompt", or a draft prompt pasted for feedback.
- "How should I ask for..." or "what is the best way to ask for...".
- A scanner brief or research brief keeps coming back wrong and the brief is the problem.

### Do not use when

- The task is wanted directly. Just execute it.
- "Optimise this code" or "optimise performance". Those are refactoring tasks, not prompt work.
- "Just do it". Do not switch into implementation mode inside this skill. Say this skill only produces optimised prompts, and a normal task request gets execution instead.

## How it works

Advisory only. Do not write code, create files, run commands, or take any implementation action. The only output is an analysis plus an optimised prompt.

Run the 6-phase pipeline in order. Present results using the output format below.

### Phase 0: Project detection

Before analysing the prompt, detect the current project context:

- Check the working folder for its conventions: the repo README, the tool's own README and docs.
- Detect the stack from project files: `pyproject.toml` / `requirements.txt` (Python), `package.json` (Node), `*.csproj` (C#), `Makefile` / `CMakeLists.txt` (C/C++).
- Note the tool the prompt is about: premarket scanner, daytrade picker, options daytrader, swing scanner, wheel scanner, TradingView indicators.
- If no project files are found, skip detection and flag "context unknown" in Phase 4.

### Phase 1: Intent detection

Classify the task:

| Category | Signal words | Example |
|----------|-------------|---------|
| New feature | build, create, add, implement | "Add a filter to the scanner" |
| Bug fix | fix, broken, not working, error | "Fix the auth flow" |
| Refactor | refactor, clean up, restructure | "Refactor the API layer" |
| Research | how to, what is, explore, investigate | "Research this sector" |
| Scanner | scan, pick, watchlist, threshold, rule | "Add a gap-up rule" |
| Testing | test, coverage, verify | "Add tests for the picker" |
| Review | review, audit, check | "Review this change" |
| Documentation | document, update docs | "Update the tool README" |

### Phase 2: Scope assessment

| Scope | Heuristic | Orchestration |
|-------|-----------|---------------|
| TRIVIAL | Single file, under 50 lines | Direct execution |
| LOW | Single component or module | One skill, one pass |
| MEDIUM | Multiple components, same domain | Chained steps with a verification gate |
| HIGH | Cross-domain, 5 or more files | Plan first, then phased execution |
| EPIC | Multi-session, architectural shift | Multi-session plan with gates between phases |

### Phase 3: Component matching

Map intent, scope, and stack to the local skills in this repo. The source skill maps to ECC slash commands and ECC skills. Those do not exist here. Use the local set instead.

| Intent | Local skills to name in the prompt |
|--------|-----------------------------------|
| Scanner or picker change | The tool's own README and docs, `llm-trading-agent-security` for the security review |
| Research | `research-ops`, `deep-research`, `market-research` |
| Prediction-market input | `prediction-market-oracle-research`, `prediction-market-risk-review` |
| Review | `prediction-market-risk-review`, `llm-trading-agent-security` |
| Documentation | The tool's own docs |

### Phase 4: Missing context detection

Scan the prompt for missing critical information. Check each item and mark whether Phase 0 auto-detected it or it must be supplied:

- Tech stack or tool. Detected in Phase 0, or must it be specified?
- Target scope. Files, directories, or modules mentioned?
- Acceptance criteria. How to know the task is done?
- Error handling. Edge cases and failure modes addressed?
- Security requirements. Auth, input validation, secrets?
- Testing expectations. Unit, integration, end-to-end?
- Existing patterns. Reference files or conventions to follow?
- Scope boundaries. What NOT to do?

If 3 or more critical items are missing, ask up to 3 clarification questions before generating the optimised prompt. Then fold the answers into it.

### Phase 5: Workflow recommendation

Determine where this prompt sits in the lifecycle:

```
Research → Plan → Implement → Review → Verify → Deliver
```

For MEDIUM and larger tasks, always start with a plan. For EPIC tasks, split into sequential prompts: one per phase, each ending with a verification gate, and keep the session notes between phases.

The source skill recommends model tiers for planning versus execution. That does not apply here. The model is the model. The lever is splitting the work and gating each phase.

## Output format

Present the analysis in this structure. Respond in the same language as the input.

### Section 1: Prompt diagnosis

**Strengths:** What the original prompt does well.

**Issues:**

| Issue | Impact | Suggested fix |
|-------|--------|---------------|
| (problem) | (consequence) | (how to fix) |

**Needs clarification:** Numbered list of questions. If Phase 0 auto-detected the answer, state it instead of asking.

### Section 2: Recommended components

| Type | Component | Purpose |
|------|-----------|---------|
| Skill | research-ops | Evidence-first research workflow |
| Skill | llm-trading-agent-security | Security review for the change |

### Section 3: Optimised prompt, full version

The complete optimised prompt inside a single fenced code block. Self-contained and ready to copy-paste. Include: clear task description with context, stack or tool, workflow steps in order, acceptance criteria, verification steps, scope boundaries (what NOT to do).

### Section 4: Optimised prompt, quick version

A compact version for experienced users. Vary by intent:

| Intent | Quick pattern |
|--------|--------------|
| New feature | "Plan [feature]. Build it. Review it. Verify." |
| Bug fix | "Write a failing test for [bug]. Fix to green. Verify." |
| Refactor | "Clean [scope]. Review. Verify." |
| Research | "Research [topic] with research-ops. Report with sources." |
| Scanner | "Change [rule] in [tool]. Check the budget guard. Verify." |
| EPIC | "Plan [objective] in phases. Execute one phase at a time with gates." |

### Section 5: Enhancement rationale

| Enhancement | Reason |
|-------------|--------|
| (what was added) | (why it matters) |

### Footer

> Not what you need? Say what to adjust, or make a normal task request if you want execution instead of prompt optimisation.

## Related skills

- `research-ops` for research prompts.
- `llm-trading-agent-security` for security review prompts.
- `prediction-market-risk-review` for review prompts.
