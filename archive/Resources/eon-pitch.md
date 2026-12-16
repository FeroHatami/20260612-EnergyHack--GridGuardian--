# E.ON Pitch Notes

## Recommended Project Name

Grid Rescue Copilot

## One-Sentence Pitch

Grid Rescue Copilot helps grid operators recover from line outages by testing corrective actions in a simulator, choosing the least disruptive safe fix, and explaining the result in plain operator language.

## 30-Second Pitch

When a transmission line trips, the grid can become overloaded within minutes. Operators need fast, explainable support, not a black-box answer. Grid Rescue Copilot simulates the failure, detects the unsafe elements, tests corrective actions like redispatch or curtailment, verifies the best option with `pandapower`, and explains why the grid is safer afterward.

## 60-Second Pitch

Power grids are operated under `N-1 security`: losing one line or generator should not trigger further overloads. But when the system is stressed, finding a safe response quickly is hard. We built Grid Rescue Copilot, an AI-assisted operator workflow for contingency response.

The demo starts with a healthy grid. We trip a line, causing overloads. The copilot screens the resulting violations, generates candidate corrective actions, scores each action by safety improvement and cost proxy, and then verifies the selected action using a real power-flow calculation. The important part is that the system does not ask the judge to trust an AI guess. Every recommendation is checked against the grid simulator and explained step by step.

## 3-Minute Pitch Structure

### 1. Problem

Grid operators must keep the system secure even after a single failure. In stressed conditions, a line outage can overload neighboring assets and trigger cascading risk.

### 2. Insight

AI is useful here only if it is grounded in physics. A grid copilot should propose actions, but every action must be verified by a solver.

### 3. Product

Grid Rescue Copilot combines:

- A contingency simulator.
- A candidate-action generator.
- A safety and cost scorer.
- A verification loop.
- An explanation layer.

### 4. Demo

Show:

- Base grid is safe.
- A line trips.
- One or more assets overload.
- The copilot proposes a fix.
- The fix is verified.
- The final grid is safer and the operator gets a clear explanation.

### 5. Why It Matters

This can reduce operator search time, improve consistency under stress, and create a trustworthy human-in-the-loop workflow for AI in grid operations.

## Slide Outline

### Slide 1: Title

Grid Rescue Copilot: AI-Assisted Recovery For Stressed Power Grids

### Slide 2: The Operational Pain

- One failure can create overloads elsewhere.
- Operators have limited time.
- Recommendations must be explainable and verified.

### Slide 3: Our Approach

- Simulate outage.
- Detect violations.
- Generate candidate actions.
- Score and select.
- Verify with `pandapower`.
- Explain the result.

### Slide 4: Live Demo

Use screenshots or live interface:

- Before outage.
- After outage.
- Candidate actions.
- Verified recovery.

### Slide 5: Results

Example metrics:

- Max line loading before/after.
- Number of overloaded elements before/after.
- Cost proxy of selected action.
- Runtime for screening.

### Slide 6: Why E.ON Should Care

- Human-in-the-loop by design.
- Uses physics verification.
- Can extend to larger grids and real load/generation scenarios.
- Creates a path from AI demo to operational decision support.

## Judge Q&A Prep

### Is this autonomous grid control?

No. It is decision support. The system proposes and verifies actions, but a human operator stays in control.

### Why use an LLM?

The solver handles physics. The LLM is useful for tool orchestration, comparing options, and generating clear operator explanations. The verified calculation is the source of truth.

### What is the baseline?

Start with:

- Do nothing.
- Simple rule-based redispatch or curtailment.
- Full contingency scan.

Then show whether the copilot improves action quality, explanation, or speed.

### What did you validate?

For the hackathon demo:

- Power-flow convergence.
- Number of overloads.
- Maximum line loading.
- Voltage violations if included.
- Cost proxy for action size.

### What would you do next?

- Add real German load/generation patterns from SMARD.
- Test on larger PyPSA-Eur networks.
- Add more realistic operator actions.
- Add uncertainty and confidence indicators.
- Integrate GridSFM-style fast screening before solver validation.

## Backup Pitch: Fast-Slow Grid Screener

### One-Sentence Pitch

Fast-Slow Grid Screener ranks thousands of possible grid failures cheaply, then spends exact solver time only on the most dangerous cases.

### Why It Works

It fits the Grid Foundation Models open track because it shows the operational value of fast predictions: speed first, exact validation second.

## Words To Use

- Verified recommendation
- Human-in-the-loop
- N-1 security
- Contingency response
- Physics-grounded AI
- Operator explanation
- Corrective action
- Solver validation
- Risk ranking

## Words To Avoid

- Fully autonomous control
- Black-box dispatch
- Guaranteed safety
- Production-ready
- Replacing operators

