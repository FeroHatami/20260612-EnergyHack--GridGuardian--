# E.ON Challenge Brief

## Track

E.ON Track: AI for Grid Operations and Infrastructure.

The track has two usable directions:

- Dedicated challenge: `Grid Operation Agents`
- Open track: `Grid Foundation Models`

## Dedicated Challenge: Grid Operation Agents

### Core Problem

A power grid should remain `N-1 secure`: if any single line or generator fails, the rest of the system should not overload. When a line trips, operators may only have minutes to react. They can switch lines, redispatch generators, adjust transformers, or curtail output.

The challenge is to build an AI system that can:

- Detect when the grid becomes unsafe.
- Reason about possible corrective actions.
- Propose a low-cost safe action.
- Explain the action in operator-friendly terms.
- Verify the result with a real grid calculation.

### What Judges Will Understand Fast

Show a before/after story:

- Before: line outage creates an overloaded line or voltage problem.
- Agent reasoning: the system identifies the violation and compares possible levers.
- Action: redispatch, switch, tap adjustment, or curtailment.
- After: grid returns within limits.
- Proof: power-flow metrics show the violation disappeared or was reduced.

### Good MVP

Build a small web or notebook demo:

1. Load an IEEE grid in `pandapower`.
2. Run base-case power flow.
3. Trip one line or generator.
4. Detect overloads.
5. Generate candidate actions.
6. Score candidates by security improvement and cost proxy.
7. Ask an LLM or rule-based agent to choose and explain.
8. Re-run power flow to verify.

### Concepts To Ask Mentors About

- What `N-1 security` means in daily grid operation.
- Why overloads cascade.
- What actions operators actually use.
- Difference between transmission and distribution control actions.
- Which action is realistic in minutes versus hours.
- What a "good enough" operator explanation sounds like.

## Open Track: Grid Foundation Models

### Core Problem

Power-flow and optimal-power-flow solvers can be slow on large systems. Foundation-style grid models try to predict grid state or dispatch much faster than a conventional solver. The open-track question is: what useful workflow becomes possible when a grid prediction is near-instant?

Possible useful workflows:

- Interactive what-if exploration.
- Fast N-1 screening before exact validation.
- Solver warm-starts.
- Accuracy and failure-mode evaluation.
- Risk ranking across many contingencies.

### Good MVP

Build a `Fast-Slow Grid Screener`:

1. Generate many contingency scenarios.
2. Use a fast surrogate or simple proxy to rank likely dangerous cases.
3. Run `pandapower` only on the top-ranked cases.
4. Compare time saved and dangerous cases found.
5. Show where the fast method works and where it fails.

This is a strong open-track story because it is honest, useful, and explainable.

## Choosing Between The Two

Pick `Grid Operation Agents` if your team is strongest in:

- Agents
- LLM tool use
- Simulation
- Decision logic
- Demo storytelling

Pick `Grid Foundation Models` if your team is strongest in:

- ML evaluation
- Graph neural networks
- Model benchmarking
- Optimization
- Scientific dashboards

## Definition Of Success

A winning E.ON demo should make the judge feel:

- The team understands the operational risk.
- The AI result is verified, not blindly trusted.
- The interface is explainable enough for a grid operator.
- The scope is small but complete.
- The demo would save real operator or planning time if expanded.

