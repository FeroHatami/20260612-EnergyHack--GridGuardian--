# E.ON 24-Hour Build Plan

This plan assumes you build `Grid Rescue Copilot`, with `N-1 Risk Radar` as the reliable core.

## Goal

By demo time, show one complete loop:

1. Load a grid.
2. Simulate a failure.
3. Detect a violation.
4. Propose corrective actions.
5. Verify the selected action.
6. Explain the before/after result.

## Team Roles

- Grid/simulation: owns `pandapower`, test grids, outages, power-flow results.
- Agent/reasoning: owns candidate scoring, LLM or rule logic, explanation format.
- UI/demo: owns Streamlit/web app, charts, demo story.
- Pitch/results: owns slides, metrics, judge Q&A.

Small team version:

- Person 1: simulation and scoring.
- Person 2: UI and pitch.
- Add LLM only after the deterministic loop works.

## First 2 Hours

- Confirm `pandapower` installs.
- Load a built-in IEEE grid.
- Run base power flow.
- Print line loading percentages and bus voltages.
- Find or create one line outage that causes a visible violation.
- Save the scenario so the demo is deterministic.

Deliverable: a script that prints "safe before, unsafe after outage."

## Hours 2-5

- Build N-1 scan.
- Rank outages by severity.
- Compute:
  - max line loading
  - number of overloaded lines
  - voltage violations
  - convergence status
- Choose one reliable scenario for the demo.

Deliverable: `N-1 Risk Radar` table.

## Hours 5-9

- Add candidate corrective actions.
- Start with simple actions:
  - scale down one load
  - scale down one generator
  - increase another generator
  - optionally open/close one switch if the grid supports it
- Re-run power flow after each candidate.
- Score candidates.

Simple score:

```text
score = 1000 * remaining_violations
      + max_loading_percent
      + action_cost_proxy
```

Deliverable: top 3 candidate actions with before/after metrics.

## Hours 9-12

- Add explanation text.
- If using an LLM, give it only structured verified facts:
  - outage
  - violations
  - candidate scores
  - selected action
  - verified after-state
- Do not let the LLM invent physics.

Deliverable: operator-style explanation paragraph.

## Hours 12-16

- Build the interface.
- Recommended sections:
  - scenario selector
  - outage button
  - risk table
  - candidate action table
  - before/after metrics
  - explanation panel
- Keep visuals simple and legible.

Deliverable: demoable app.

## Hours 16-20

- Harden the demo path.
- Cache or fix the scenario.
- Add error handling for non-converged power flows.
- Add a "reset grid" button.
- Prepare backup screenshots.
- Write slide bullets.

Deliverable: demo script and stable app.

## Hours 20-24

- Practice the pitch.
- Make the before/after result obvious.
- Add one extension slide:
  - SMARD data for realistic scenarios.
  - PyPSA-Eur for bigger European grids.
  - GridSFM for fast pre-screening.
- Freeze the demo. No risky new features near the end.

Deliverable: polished final demo.

## Architecture

```text
Grid scenario
  -> outage simulator
  -> power-flow solver
  -> violation detector
  -> candidate action generator
  -> candidate scorer
  -> selected action
  -> verification solver run
  -> operator explanation
  -> dashboard
```

## Data Model

### Scenario

- grid name
- base loads
- base generators
- outage type
- outage element id

### Violation

- element type
- element id
- metric
- limit
- observed value
- severity

### Action

- action type
- target element
- magnitude
- cost proxy
- expected effect
- verified metrics

## Demo Checklist

- The app starts cleanly.
- Base grid has no major violation.
- Outage creates a visible issue.
- Candidate table has at least 3 options.
- Selected action improves the grid.
- Before/after metrics are clear.
- Explanation mentions verified facts.
- No claim of autonomous production control.

## Minimum Metrics

- Max line loading before outage.
- Max line loading after outage.
- Max line loading after fix.
- Number of overloaded lines after outage.
- Number of overloaded lines after fix.
- Candidate action cost proxy.
- Runtime for contingency scan.

## Stretch Metrics

- Voltage violations before/after.
- Total curtailed MW.
- Redispatch MW.
- Number of contingencies screened.
- Percentage of risky contingencies found by fast screen.

## Failure Modes And Fixes

| Failure | Fix |
| --- | --- |
| No outage causes overload | Scale loads up until one does |
| Power flow does not converge | Use a smaller grid or DC power flow fallback |
| Candidate actions do not help | Add load curtailment as guaranteed fallback |
| LLM gives unsafe advice | Restrict it to explaining verified candidate results |
| UI takes too long | Precompute scenario and cache results |
| Demo is too technical | Lead with before/after metrics and operator story |

## Recommended Final Demo Script

1. "This is a healthy grid."
2. "Now a line trips."
3. "The grid is no longer N-1 secure; these assets overload."
4. "The copilot tests corrective actions."
5. "It chooses this action because it removes the violation with the smallest cost proxy."
6. "We verify the action with a fresh solver run."
7. "The grid is back within limits, and the operator gets this explanation."

## Stretch Roadmap

- Replace toy loads with SMARD-derived time series.
- Test on PyPSA-Eur high-voltage network data.
- Add GridSFM_Open as a fast pre-screening model.
- Add confidence bands and uncertainty.
- Add audit logs for every recommendation.
- Add a mentor-validated action catalog.

