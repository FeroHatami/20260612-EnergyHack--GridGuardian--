# GridGuardian — Complete Project Architecture, Workflow, Features, and Value

## 1. What GridGuardian Is

**GridGuardian** is an AI-native grid operation control room for electricity grid operators.

It is built for the E.ON Energy / AI Hackathon and solves two challenge directions:

1. **Grid Operation Agents**  
    AI agents help monitor stressed grid states, detect overloads, simulate failures, recommend corrective actions, and explain decisions.
    
2. **Grid Foundation Models**  
    A fast AI screening layer predicts risky grid scenarios before deeper validation, enabling quick what-if exploration.
    

The project is not just a dashboard anymore. It is a connected operator workflow:

```text
Customer case
→ data import
→ active scenario
→ EV/data-center load simulation
→ fast GridFM risk screening
→ N-1 contingency validation
→ staged corrective action plan
→ autonomous Night Shift supervision
→ Operator Copilot explanation
→ decision report
```

---

# 2. Final Demo Case

The whole platform is now built around one realistic case.

## Case Name

```text
Munich AI Factory Grid Stress Case
```

## Fictional Customer

```text
IsarGrid Operations GmbH
```

## Scenario

A fictional municipal grid operator is evaluating a new high-density AI data center / AI Factory load in Munich, combined with a major EV charging rollout.

## Main Assumptions

```text
AI Factory baseload: 42 MW
AI Factory expansion case: 65 MW
Flexible AI training workload: 8–12 MW
EV chargers: 10,000
Charger power: 11 kW each
EV utilization: 65%
EV charging window: 18:00–23:00
EV peak load: 71.5 MW
Combined new grid stress: 113.5 MW
Target grid frequency: 50 Hz
Risk corridor: line_17, line_10, transformer_T3
```

## Why This Case Is Strong

It combines two major real-world grid pressures:

```text
AI data centers = large 24/7 baseload
EV charging = sharp evening peak
```

Together they create a realistic grid-operator problem:

> Can the local grid safely approve a large AI Factory connection and 10,000 EV chargers without overloads or cascading failures?

---

# 3. High-Level Architecture

```text
GridGuardian
│
├── Frontend
│   └── Modern operator control-room UI
│
├── Backend
│   └── FastAPI service layer
│
├── Data Layer
│   └── JSON data, imported files, simulation results
│
├── Simulation Engines
│   ├── EV Scenario Engine
│   ├── GridFM Screening Engine
│   ├── N-1 Guardian Engine
│   ├── Night Shift Engine
│   └── Operator Copilot Engine
│
├── Vendor Modules
│   └── GridGuardian-branded open-source engine references
│
└── Docs
    ├── Architecture
    ├── Pitch
    ├── Roadmap
    ├── Credits
    └── Licenses
```

---

# 4. Folder Structure

Your final working project is here:

```text
20260612-DE-EnergyHack/gridguardian
```

## Main Structure

```text
gridguardian/
│
├── frontend/
│   └── Next.js frontend
│
├── backend/
│   └── FastAPI backend
│
├── data/
│   └── scenario data, EV results, imports, reports
│
├── docs/
│   └── architecture, pitch, roadmap, credits, licenses
│
├── README.md
└── run_dev.sh
```

## Supporting Project Structure

```text
20260612-DE-EnergyHack/
│
├── gridguardian/
│   └── final product
│
├── vendor/
│   ├── gridguardian_control_room
│   ├── gridguardian_contingency_engine
│   ├── gridguardian_corrective_engine
│   ├── gridguardian_agent_benchmark_lab
│   ├── gridguardian_foundation_engine
│   ├── gridguardian_copilot_engine
│   ├── gridguardian_voltage_copilot
│   ├── gridguardian_physics_engine
│   ├── gridguardian_ev_scenario_engine
│   ├── gridguardian_grid_dataset_engine
│   └── gridguardian_planning_engine
│
├── gridguardian_source_archive/
│   └── original archived source copies
│
├── gridguardian_legacy_control_room/
│   └── earlier working reference
│
└── Resources/
    └── hackathon documents and notes
```

---

# 5. Frontend Architecture

The frontend is built with:

```text
Next.js
TypeScript
Tailwind CSS
modern dark control-room UI
charts
cards
sidebar navigation
operator dashboard layout
```

## Frontend Pages

```text
1. Command Center
2. N-1 Guardian
3. GridFM Guardian
4. EV Scenario Simulator
5. Night Shift
6. Data Import Center
7. Operator Copilot
8. Agent Benchmark Lab
9. Architecture
```

## Frontend Purpose

The frontend is what the grid operator sees.

It shows:

```text
grid status
risk level
active case
simulation results
agent decisions
forecast charts
N-1 contingency results
foundation screening results
copilot explanations
benchmark comparisons
architecture overview
```

---

# 6. Backend Architecture

The backend is built with:

```text
FastAPI
Python
JSON persistence
simulation engines
API endpoints
scenario/result storage
```

Backend runs at:

```text
http://127.0.0.1:8000
```

Frontend runs at:

```text
http://localhost:3000
```

## Backend API Endpoints

```text
GET  /api/health
GET  /api/command-center
GET  /api/n1-guardian
POST /api/n1-guardian/run
GET  /api/gridfm-guardian
POST /api/gridfm-guardian/run
POST /api/ev-simulator/run
GET  /api/ev-simulator/scenarios
GET  /api/ev-simulator/result/{result_id}
POST /api/night-shift/start
GET  /api/night-shift/status
GET  /api/night-shift/events
GET  /api/night-shift/report
POST /api/data/import
GET  /api/data/imports
GET  /api/data/imports/{import_id}
POST /api/data/validate
GET  /api/copilot/examples
POST /api/copilot/ask
GET  /api/benchmarks
GET  /api/architecture
GET  /api/sources
```

---

# 7. Main Pages and What Each Does

## 7.1 Command Center

### Purpose

The **Command Center** is the main operator dashboard.

It answers:

> What is happening in the grid right now?

### Shows

```text
Grid health score
Frequency
AI Factory baseload
EV peak load
Combined new stress
Generation vs load
Renewable share
Grid failure risk
Active agents
Safety corrections
System reward
Line loading
Network view
Regional agents
```

### Current Case Values

```text
Grid Health Score: around 76–80
Frequency: 49.92 Hz
AI Factory baseload: 42 MW
EV peak load: 71.5 MW
Combined new stress: 113.5 MW
Risk: high / elevated
```

### Value

This gives operators immediate situational awareness.

It is the “control room surface” of GridGuardian.

---

## 7.2 EV Scenario Simulator

### Purpose

The **EV Scenario Simulator** answers:

> What happens if we add 10,000 EV chargers here?

### Inputs

```text
zone
charger count
charger power
utilization percentage
charging start hour
charging end hour
smart charging on/off
vehicle-to-grid on/off
```

### Default Case

```text
Zone: Munich South
Chargers: 10,000
Power: 11 kW
Utilization: 65%
Window: 18:00–23:00
```

### Calculation

```text
added_load_mw = charger_count × charger_power_kw × utilization_pct / 1000
```

For the demo:

```text
10,000 × 11 kW × 65% = 71.5 MW
```

### Outputs

```text
added EV load
combined stress with AI Factory
before/after loading
risk level
overloaded lines
transformer risk
forecast chart
mitigation recommendations
```

### Demo Results

```text
AI Factory baseload: 42 MW
EV added load: 71.5 MW
Combined stress: 113.5 MW

Unmanaged loading: 1.58x
Smart charging loading: 1.24x
Staged safe plan: 0.94x
```

### Value

This makes the platform practical for infrastructure planning.

A grid operator can test a new EV rollout before approving it.

---

## 7.3 GridFM Guardian

### Purpose

The **GridFM Guardian** is the fast AI screening layer.

It answers:

> Can we quickly predict which scenarios are risky before running deeper validation?

### What It Does

```text
takes the active scenario
screens risk quickly
predicts overloaded assets
estimates max loading
returns confidence
compares with solver-style validation
routes dangerous cases to N-1 Guardian
```

### Current Demo Scenario

```text
AI Factory baseload + EV evening peak + low solar output
```

### Outputs

```text
predicted risk: High
predicted overloaded assets: line_17, line_10, transformer_T3
predicted max loading: 1.58x
confidence: 0.88
inference time: 31 ms
solver validation: 1.62x
validation status: close match
```

### Value

This solves **Challenge B: Grid Foundation Models**.

It demonstrates the core idea:

```text
fast AI screening first
solver validation second
operator decision third
```

The foundation model is not the final authority. It is used to quickly find dangerous cases.

---

## 7.4 N-1 Guardian

### Purpose

The **N-1 Guardian** validates grid security.

It answers:

> What happens if one important asset fails?

N-1 means:

```text
The grid should survive the loss of one line, generator, or transformer.
```

### What It Does

```text
simulates contingencies
ranks dangerous failures
finds overloaded lines
recommends corrective actions
shows before/after loading
validates whether the plan is safe
```

### Current Demo Case

```text
Worst contingency: line_17 outage during AI Factory + EV peak
```

### Results

```text
Before action: 1.86x loading
Stage 1: switch line_9 and rebalance corridor
Stage 1 result: 1.41x
Stage 2: smart charging + AI workload deferral + storage support
Stage 2 result: 0.94x
Final status: safe after staged plan
```

### Value

This solves **Challenge A: Grid Operation Agents**.

It shows that GridGuardian does not just detect risk — it recommends staged corrective actions and validates them.

---

## 7.5 Night Shift

### Purpose

The **Night Shift** simulates autonomous overnight grid supervision.

It answers:

> Can agents monitor and manage the grid overnight?

### Time Window

```text
22:00–06:00
```

### What Agents Do

```text
monitor load
monitor frequency
detect EV charging tail-load
watch AI Factory workload
trigger N-1 checks
shift flexible charging
defer flexible AI workloads
coordinate storage
generate morning report
```

### Example Events

```text
22:00 — Night Shift starts
22:15 — EV Charging Agent detects tail-load above forecast
22:30 — AI Factory Load Agent identifies flexible workload
23:00 — Safety layer triggers N-1 check for line_17
23:15 — 30% EV charging shifted after 23:00
00:30 — Storage Coordination Agent stabilizes frequency
02:00 — AI workload deferral reduces corridor stress
05:30 — Morning report generated
```

### Morning Report

It summarizes:

```text
highest-risk period
actions taken
safety interventions
remaining operator tasks
recommendation for next day
```

### Value

This strengthens Challenge A because it shows agents acting autonomously in a simulated operating period.

---

## 7.6 Data Import Center

### Purpose

The **Data Import Center** makes the platform feel real.

It answers:

> How do I bring my own grid or scenario data into GridGuardian?

### Supports

```text
CSV
JSON
load profiles
generation profiles
EV rollout profiles
grid asset data
```

### Example Files

```text
munich_ai_factory_load_profile.csv
munich_ev_rollout_profile.csv
munich_generation_profile.csv
munich_grid_assets.csv
```

### What It Does

```text
upload file
validate schema
normalize data
store import
show confirmation
make it usable in simulation
```

### Value

This gives the platform a path from static demo to real operator workflow.

---

## 7.7 Operator Copilot

### Purpose

The **Operator Copilot** explains technical results in human language.

It answers:

```text
Can IsarGrid approve the AI Factory connection?
What is the combined AI Factory + EV load?
What happens if line_17 fails?
Which flexible actions make the case safe?
What did Night Shift do overnight?
Is the grid safe after the staged plan?
```

### Example Answer

For approval:

```text
GridGuardian recommends conditional approval.

The AI Factory baseload plus EV evening peak creates 113.5 MW of new stress and overloads the corridor under N-1 conditions.

The case becomes safe only after staged mitigation: corridor switching, smart EV charging, 10 MW AI workload deferral, and local storage support.

Approval should require these constraints and continued Night Shift monitoring.
```

### Value

This is the explainability layer.

It turns dashboards into operator decisions.

---

## 7.8 Agent Benchmark Lab

### Purpose

The **Agent Benchmark Lab** evaluates different agent strategies.

It answers:

> How do we know GridGuardian agents perform better than simple baselines?

### Compared Agents

```text
Do-Nothing Agent
Rule-Based Agent
Safety-Corrected Agent
GridGuardian Agent
Benchmark Baseline
```

### Metrics

```text
survival time
overload count
safety corrections
frequency deviation
reward
operator interventions
```

### Value

This gives credibility.

It shows GridGuardian is not just visually impressive — it measures agent performance.

---

## 7.9 Architecture Page

### Purpose

The **Architecture** page explains how the system works.

It shows:

```text
module map
Challenge A workflow
Challenge B workflow
data flow
simulation flow
engine structure
roadmap
credits/licenses
```

### Value

This helps judges understand that the platform is modular and extensible.

---

# 8. Full Workflow

The complete GridGuardian workflow is:

```text
1. Operator opens Command Center
2. Active case is loaded:
   Munich AI Factory Grid Stress Case

3. Operator imports or reviews case data:
   AI Factory load
   EV charger rollout
   generation profile
   grid assets

4. EV Scenario Simulator calculates:
   71.5 MW EV load
   113.5 MW combined new stress
   overloaded assets
   mitigation options

5. GridFM Guardian rapidly screens:
   predicted risk
   predicted overloaded assets
   max loading
   confidence
   solver comparison

6. N-1 Guardian validates:
   line_17 contingency
   before/after loading
   staged safety plan
   safe result at 0.94x

7. Night Shift simulates:
   overnight autonomous monitoring
   safety interventions
   agent actions
   morning report

8. Operator Copilot explains:
   risk
   actions
   validation
   approval recommendation

9. Agent Benchmark Lab proves:
   GridGuardian strategy performs better than baseline agents

10. Architecture page explains:
   how all modules connect
```

---

# 9. How It Solves E.ON Challenge A

## Challenge A: Grid Operation Agents

GridGuardian solves this with:

```text
Command Center
N-1 Guardian
Night Shift
Operator Copilot
Safety Layer
Corrective Engine
Agent Benchmark Lab
```

### What It Demonstrates

```text
regional agents monitor the grid
risk is detected
N-1 contingencies are ranked
corrective actions are recommended
safe plan is validated
Night Shift agents supervise overnight
operator gets explanation
```

### Why It Is Strong

It shows a real operational workflow:

```text
detect
simulate
recommend
validate
explain
```

---

# 10. How It Solves E.ON Challenge B

## Challenge B: Grid Foundation Models

GridGuardian solves this with:

```text
GridFM Guardian
EV Scenario Simulator
fast what-if screening
risk prediction
solver validation comparison
N-1 routing
```

### What It Demonstrates

```text
operator creates a what-if scenario
foundation-style engine screens it quickly
system predicts overloaded assets
dangerous case is validated
operator receives explanation
```

### Why It Is Strong

It shows how foundation models become useful in grid operations:

```text
not as a black-box controller
but as a fast screening layer
```

---

# 11. Key Values of the Platform

## 11.1 For Grid Operators

```text
faster risk detection
better contingency planning
operator-friendly explanations
scenario testing before approval
autonomous overnight supervision
decision reports
```

## 11.2 For Energy Companies

```text
evaluate new loads before connection approval
test EV rollout impact
test data center / AI Factory grid impact
reduce overload risk
plan mitigations
support grid modernization
```

## 11.3 For E.ON-Type Utilities

```text
AI support for distribution-grid operations
foundation-model screening for many scenarios
human-in-the-loop decision support
agent-based operation workflows
explainable corrective action planning
```

## 11.4 For Customers Requesting Grid Connections

```text
clear approval conditions
transparent grid constraints
what-if planning
smart charging requirements
storage requirements
load flexibility requirements
```

---

# 12. What Makes It Enterprise-Like

GridGuardian now feels enterprise-grade because it has:

```text
one active customer case
consistent data across pages
scenario-based workflow
backend APIs
import center
simulation runs
validation logic
operator report
copilot explanation
benchmarking
documentation
credits/licenses
```

The important enterprise concept is:

```text
Every page belongs to one shared decision workflow.
```

Not random dashboards.

---

# 13. What Is Real vs Prototype

## Real in the Prototype

```text
frontend application
backend APIs
scenario data
EV load calculation
forecast generation
N-1 staged result logic
Night Shift event simulation
data import workflow
copilot Q&A
benchmark display
architecture documentation
```

## Prototype / Not Production Yet

```text
not connected to live utility grid
not real SCADA integration
not certified solver
not production grid-control software
not real customer deployment
```

## Correct Positioning

Say:

```text
This is a working hackathon prototype demonstrating the full operator workflow.
Production deployment would require real grid topology, utility data, certified solvers, cybersecurity review, and operational integration.
```

---

# 14. Final Pitch

Use this:

```text
GridGuardian is an AI-native decision-support platform for grid operators.

We demonstrate it through the Munich AI Factory Grid Stress Case, a fictional but realistic planning scenario where a municipal grid operator evaluates 42 MW of AI Factory baseload plus 71.5 MW of EV charging peak, creating 113.5 MW of new stress.

For E.ON Challenge B, GridGuardian uses a foundation-model-style screening layer to quickly predict overloaded assets and risk before deeper validation.

For E.ON Challenge A, GridGuardian routes high-risk cases into N-1 Guardian, where it tests contingencies, recommends staged corrective actions, and validates whether the grid returns below safe limits.

Night Shift simulates autonomous overnight supervision, while the Operator Copilot explains every recommendation in human language.

The key principle is: fast AI screening for scale, physics-style validation for safety, and human approval for trust.
```

---

# 15. One-Sentence Summary

GridGuardian is a working full-stack platform that helps grid operators evaluate high-risk new load connections, simulate EV and AI data-center stress, screen risks with a foundation-model-style layer, validate N-1 contingencies, run autonomous Night Shift supervision, benchmark agents, and explain decisions through an operator copilot.