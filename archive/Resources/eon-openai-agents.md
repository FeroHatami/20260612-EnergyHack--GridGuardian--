# E.ON OpenAI Agents Architecture

This file adapts the OpenAI Agents SDK guide to the E.ON/GridGuardian hackathon idea.

Primary OpenAI docs used:

- Agents SDK overview: https://developers.openai.com/api/docs/guides/agents
- Quickstart: https://developers.openai.com/api/docs/guides/agents/quickstart
- Agent definitions: https://developers.openai.com/api/docs/guides/agents/define-agents
- Orchestration and handoffs: https://developers.openai.com/api/docs/guides/agents/orchestration
- Guardrails and human review: https://developers.openai.com/api/docs/guides/agents/guardrails-approvals

## Translation To GridGuardian

OpenAI's docs frame an agent as a unit that packages:

- a model
- instructions
- tools
- optional handoffs
- guardrails
- structured outputs

For GridGuardian, that maps cleanly to:

- model: reasoning and explanation layer
- instructions: grid-operator role and safety constraints
- tools: reset grid, read state, submit simulated actions, grade episode
- specialist agents: risk, corrective action, safety, explanation
- guardrails: reject impossible or unsafe recommendations
- human review: pause before accepting a side-effecting action

## Recommended Orchestration Pattern

Use a manager-style workflow.

The OpenAI orchestration docs distinguish:

- Handoffs: a specialist owns the next response.
- Agents as tools: the manager stays in charge and calls specialists as bounded helpers.

For the E.ON demo, prefer `agents as tools`.

Reason:

- The final answer should stay operator-facing and coherent.
- The specialist jobs are bounded.
- Tool access can be isolated.
- The workflow is easier to explain to judges.

## Agent Roster

### 1. Grid Rescue Manager

Owns the run.

Responsibilities:

- reset or load a scenario
- call specialist agents
- decide when to submit simulated actions
- summarize final recommendation
- keep the human operator in control

Tools:

- `reset_grid`
- `read_grid_state`
- `submit_multi_agent_actions`
- `grade_current_episode`
- specialist agents as tools

### 2. N-1 Risk Radar Agent

Finds risky operating conditions.

Responsibilities:

- inspect current state
- identify overloaded or near-overloaded lines
- flag risky frequency deviation
- tell the manager which contingency or zone matters most

Tools:

- `read_grid_state`

Output:

- risk status
- top risks
- recommended focus
- missing data

### 3. Corrective Action Planner Agent

Produces candidate actions.

Responsibilities:

- propose minimal bus adjustments
- avoid topology switching unless clearly justified
- prefer small reversible actions
- return multiple options, not one magic answer

Tools:

- `read_grid_state`

Output:

- candidate actions
- expected effect
- risk notes
- approval requirement

### 4. Safety Validator Agent

Acts as a policy and sanity checker before action submission.

Responsibilities:

- check zone boundaries
- reject load, solar, and wind adjustments when the simulator cannot control them directly
- warn on topology switching
- require solver validation after any action
- avoid claims of guaranteed real-world safety

Tools:

- none, or `read_grid_state`

Output:

- allow, revise, or reject
- reason
- required follow-up

### 5. Operator Explainer Agent

Turns verified facts into operator language.

Responsibilities:

- explain what changed
- explain why the action was chosen
- cite verified before/after metrics
- include caveats and next steps

Tools:

- none

Output:

- concise operator brief

### 6. Benchmark Analyst Agent

Optional for the pitch.

Responsibilities:

- compare LLM agent against no-op and rule baseline
- summarize score, steps, reward, safety interventions
- produce judge-facing metrics

Tools:

- `grade_current_episode`

## Tool Contracts

### reset_grid

Purpose:

- starts a deterministic GridGuardian task

Input:

- `task_id`: for example `karnataka_hard`

Output:

- session id
- number of agents
- zone metadata
- initial observations

### read_grid_state

Purpose:

- returns the current server-side episode state

Input:

- none

Output:

- current buses, lines, frequency, cooldowns, failure flag

### submit_multi_agent_actions

Purpose:

- applies a proposed multi-agent action to the simulator

Input:

- JSON object keyed by agent id

Example:

```json
{
  "0": {"bus_adjustments": [{"bus_id": 1, "delta": 3.0}], "topology_actions": []},
  "1": {"bus_adjustments": [], "topology_actions": []}
}
```

Output:

- new observations
- rewards
- team reward
- safety reports
- oversight report
- done flag

Safety note:

- in the starter scaffold, this is marked as a human-approval tool because it mutates the simulation state.

### grade_current_episode

Purpose:

- gets the final score from the environment grader

Input:

- none

Output:

- score and grading metadata

## Guardrail Strategy

Use guardrails in three places:

### Input Guardrail

Block requests outside the hackathon scope:

- real-grid dispatch
- physical switching instructions
- operational claims without simulation evidence
- requests to bypass safety checks

### Tool Guardrail

Before submitting an action:

- validate JSON shape
- require per-agent action keys
- require `bus_adjustments` and `topology_actions` arrays
- forbid unknown topology action values
- prefer empty topology actions unless justified

### Output Guardrail

Before showing the operator answer:

- require before/after evidence
- require caveats
- forbid "guaranteed safe"
- distinguish simulation recommendation from real operation

## Human Review Policy

The E.ON pitch should say:

"The AI can propose and verify actions in simulation. A human operator must approve before any action is accepted."

In the Agents SDK scaffold:

- reading state is automatic
- grading is automatic
- submitting simulated actions can require approval
- real control actions are never executed

## MVP Run Flow

```text
operator prompt
  -> Grid Rescue Manager
  -> reset_grid
  -> N-1 Risk Radar Agent
  -> Corrective Action Planner Agent
  -> Safety Validator Agent
  -> submit_multi_agent_actions with approval
  -> read_grid_state
  -> grade_current_episode
  -> Operator Explainer Agent
  -> final operator brief
```

## Implementation Location

Starter code:

- [../gridguardian_legacy_control_room/agents_sdk_grid_rescue.py](../gridguardian_legacy_control_room/agents_sdk_grid_rescue.py)

Install file:

- [../gridguardian_legacy_control_room/requirements-agents.txt](../gridguardian_legacy_control_room/requirements-agents.txt)

## Why This Is A Good Hackathon Story

It connects the E.ON challenge to the OpenAI Agents SDK directly:

- specialist agents map to grid-operation roles
- tools map to the simulator API
- human review maps to operator approval
- guardrails map to safety constraints
- structured outputs make the demo auditable

