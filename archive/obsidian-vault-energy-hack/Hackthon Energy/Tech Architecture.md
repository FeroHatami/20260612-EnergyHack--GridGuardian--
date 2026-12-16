````md
# GridGuardian Architecture

## 1. Product Summary

**GridGuardian** is an AI-native grid operation control room for power-grid operators.

It combines:

- multi-agent grid monitoring
- N-1 contingency screening
- corrective action recommendation
- grid foundation model fast screening
- physics-based validation
- benchmark evaluation
- explainable operator copilot

GridGuardian is designed to solve both E.ON hackathon directions:

1. **Challenge A — Grid Operation Agents**
2. **Challenge B — Grid Foundation Models**

The architecture is operator-first: the AI does not blindly control the grid. It detects, simulates, validates, recommends, and explains. The human operator remains in control.

The E.ON resource pack frames Challenge A around keeping a stressed grid secure through N-1 security and corrective actions, and Challenge B around building useful workflows on top of pretrained grid models for fast what-if exploration and rapid screening. :contentReference[oaicite:0]{index=0}

---

# 2. Core Architecture Concept

GridGuardian is built as one unified product with multiple internal engines.

```text
GridGuardian
│
├── Command Center
│   Live grid operation dashboard
│
├── N-1 Guardian
│   Contingency screening and corrective action engine
│
├── GridFM Guardian
│   Foundation-model-assisted fast screening
│
├── Operator Copilot
│   Explainable natural-language operator assistant
│
├── Agent Benchmark Lab
│   Comparison and evaluation of grid-operation agents
│
└── Architecture / Sources
    System overview, module map, credits, and roadmap
````

---

# 3. High-Level System Diagram

```text
┌──────────────────────────────────────────────────────────────────┐
│                          GridGuardian UI                         │
│                                                                  │
│  Modern operator dashboard                                       │
│  - Command Center                                                │
│  - N-1 Guardian                                                  │
│  - GridFM Guardian                                               │
│  - Operator Copilot                                              │
│  - Agent Benchmark Lab                                           │
│  - Architecture                                                  │
└───────────────────────────────┬──────────────────────────────────┘
                                │
                                ▼
┌──────────────────────────────────────────────────────────────────┐
│                    GridGuardian Backend API                      │
│                                                                  │
│  FastAPI service layer                                           │
│  - normalizes engine outputs                                     │
│  - serves dashboard data                                         │
│  - routes operator questions                                     │
│  - exposes simulation / prediction / benchmark results           │
└───────────────────────────────┬──────────────────────────────────┘
                                │
          ┌─────────────────────┼─────────────────────┐
          ▼                     ▼                     ▼
┌───────────────────┐  ┌───────────────────┐  ┌───────────────────┐
│ Command Center    │  │ N-1 Guardian       │  │ GridFM Guardian    │
│ Engine            │  │ Engine             │  │ Engine             │
│                   │  │                   │  │                   │
│ Multi-agent grid  │  │ Contingency scan  │  │ Fast what-if      │
│ monitoring        │  │ Failure ranking   │  │ screening         │
│ Safety layer      │  │ Corrective action │  │ Risk prediction   │
│ Oversight agent   │  │ Solver validation │  │ Solver validation │
└─────────┬─────────┘  └─────────┬─────────┘  └─────────┬─────────┘
          │                      │                      │
          └──────────────────────┼──────────────────────┘
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│                       Operator Copilot                           │
│                                                                  │
│  Explains:                                                       │
│  - what happened                                                 │
│  - what is risky                                                 │
│  - what action is recommended                                    │
│  - whether the result is safe                                    │
│  - what the operator should do next                              │
└──────────────────────────────────────────────────────────────────┘
```

---

# 4. Challenge A Architecture — Grid Operation Agents

## 4.1 Challenge A Goal

A power grid must remain secure even when stressed.

A key concept is **N-1 security**:

```text
The grid should survive the loss of any single line, generator, or transformer
without causing dangerous overloads or cascading failures.
```

When a line fails, power is redistributed through the network. Other lines can become overloaded. If operators do not respond quickly, this can lead to cascading failures.

## 4.2 GridGuardian Challenge A Modules

```text
Challenge A: Grid Operation Agents
│
├── Command Center
│   Live view of grid state and regional agents
│
├── Regional Agents
│   Local grid-operation agents assigned to zones
│
├── Oversight Agent
│   System-level supervisor that monitors unsafe behavior
│
├── Safety Layer
│   Prevents or flags unsafe actions
│
├── N-1 Guardian
│   Simulates single-asset failures and ranks dangerous contingencies
│
├── Corrective Engine
│   Tests switching, redispatch, or mitigation actions
│
├── Physics Engine
│   Validates recommended actions with solver-backed checks
│
└── Operator Copilot
    Explains risk, action, confidence, and next step
```

## 4.3 Challenge A Data Flow

```text
Current Grid State
      ↓
Command Center
      ↓
Regional Agents monitor local zones
      ↓
Oversight Agent checks grid-wide risk
      ↓
N-1 Guardian simulates possible failures
      ↓
Dangerous contingencies are ranked
      ↓
Corrective Engine tests candidate actions
      ↓
Physics Engine validates results
      ↓
Operator Copilot explains recommendation
      ↓
Human operator decides
```

## 4.4 Challenge A Example Scenario

```text
Event:
Line 17 fails.

Detection:
N-1 Guardian identifies line 17 as the highest-risk contingency.

Impact:
Line 10 becomes overloaded.
Worst loading reaches 1.73x safe limit.

Recommendation:
Switch line 9 to reduce overload severity.

Validation:
After simulated action, worst loading drops to 1.63x.

Explanation:
The action reduces risk, but the grid is not fully safe yet.
Further redispatch, curtailment, or multi-step optimization is needed.
```

## 4.5 Challenge A Product Value

GridGuardian helps operators:

- detect stressed grid states faster
    
- understand which contingency is most dangerous
    
- see recommended corrective actions
    
- validate before acting
    
- avoid black-box decisions
    
- keep humans in control
    

---

# 5. Challenge B Architecture — Grid Foundation Models

## 5.1 Challenge B Goal

Traditional power-flow and optimal-power-flow solvers can be slow when operators need to evaluate many possible scenarios.

Operators may need to ask:

```text
What if this line fails?
What if EV charging spikes?
What if solar output drops?
What if a transformer is unavailable?
What if demand increases in one region?
```

The goal of Challenge B is to build useful workflows on top of fast pretrained grid models.

## 5.2 GridGuardian Challenge B Modules

```text
Challenge B: Grid Foundation Models
│
├── GridFM Guardian
│   Foundation-model-assisted what-if explorer
│
├── Scenario Generator
│   Creates possible stress scenarios
│
├── Fast Screening Engine
│   Predicts risk quickly
│
├── Risk Ranking Layer
│   Ranks dangerous cases
│
├── Solver Validation Layer
│   Validates high-risk predictions
│
└── Operator Copilot
    Explains prediction vs validation
```

## 5.3 Challenge B Data Flow

```text
Operator selects scenario
      ↓
GridFM Guardian generates what-if cases
      ↓
Foundation Engine predicts risk quickly
      ↓
High-risk cases are ranked
      ↓
Critical cases go to solver validation
      ↓
Prediction and validation are compared
      ↓
Operator Copilot explains result
      ↓
High-risk cases are sent to N-1 Guardian
```

## 5.4 Challenge B Example Scenario

```text
Scenario:
High EV charging + low solar output during evening ramp.

Foundation Engine Prediction:
- risk level: high
- predicted overloaded lines: 17, 10, 9
- predicted max loading: 1.42x
- inference time: 28 ms
- confidence: 0.87

Solver Validation:
- validated max loading: 1.47x
- validation status: close match

Recommendation:
Send the case to N-1 Guardian for corrective action planning.
```

## 5.5 Challenge B Product Value

GridGuardian uses the foundation model as an acceleration layer.

It does not replace physics validation.

```text
Foundation model = fast screening
Physics solver = trusted validation
Operator copilot = human-readable explanation
```

---

# 6. Combined A + B Architecture

The strongest GridGuardian architecture combines both challenges.

```text
GridFM Guardian
Foundation-model fast screening
      ↓
N-1 Guardian
Contingency ranking
      ↓
Corrective Engine
Action recommendation
      ↓
Physics Engine
Solver validation
      ↓
Operator Copilot
Explanation and next step
      ↓
Human Operator
Final decision
```

## Key Principle

```text
Challenge B makes Challenge A faster.
Challenge A gives Challenge B a real operational workflow.
```

The foundation model screens many possible grid states quickly.  
The N-1 engine focuses on the dangerous ones.  
The corrective engine proposes mitigation.  
The physics engine validates.  
The copilot explains.  
The operator decides.

---

# 7. Final Folder Architecture

```text
20260612-DE-EnergyHack/
│
├── gridguardian/
│   └── final application
│
├── vendor/
│   ├── gridguardian_control_room
│   ├── gridguardian_contingency_engine
│   ├── gridguardian_corrective_engine
│   ├── gridguardian_agent_benchmark_lab
│   ├── gridguardian_foundation_engine
│   ├── gridguardian_copilot_engine
│   ├── gridguardian_voltage_copilot
│   └── gridguardian_physics_engine
│
├── gridguardian_source_archive/
│   ├── gridguardian_control_room_original
│   ├── gridguardian_contingency_engine_original
│   ├── gridguardian_corrective_engine_original
│   ├── gridguardian_agent_benchmark_lab_original
│   ├── gridguardian_foundation_engine_original
│   ├── gridguardian_copilot_engine_original
│   ├── gridguardian_voltage_copilot_original
│   └── gridguardian_physics_engine_original
│
├── gridguardian_legacy_control_room/
│   └── earlier working reference prototype
│
├── Resources/
│   └── hackathon PDFs, briefs, pitch notes, and planning files
│
└── obsidian-vault-energy-hack/
    └── personal notes and research vault
```

---

# 8. Application Architecture

```text
gridguardian/
│
├── frontend/
│   ├── app/
│   │   ├── command-center/
│   │   ├── n1-guardian/
│   │   ├── gridfm-guardian/
│   │   ├── operator-copilot/
│   │   ├── agent-benchmark-lab/
│   │   └── architecture/
│   │
│   ├── components/
│   │   ├── layout/
│   │   ├── cards/
│   │   ├── charts/
│   │   ├── grid/
│   │   └── copilot/
│   │
│   ├── lib/
│   └── styles/
│
├── backend/
│   ├── main.py
│   ├── api/
│   │   ├── health.py
│   │   ├── command_center.py
│   │   ├── n1_guardian.py
│   │   ├── gridfm_guardian.py
│   │   ├── operator_copilot.py
│   │   ├── benchmarks.py
│   │   └── architecture.py
│   │
│   ├── engines/
│   │   ├── command_center/
│   │   ├── n1_guardian/
│   │   ├── gridfm_guardian/
│   │   ├── operator_copilot/
│   │   ├── benchmark_lab/
│   │   └── physics/
│   │
│   ├── models/
│   └── utils/
│
├── data/
│   ├── command_center_mock.json
│   ├── n1_guardian_report.json
│   ├── gridfm_guardian_report.json
│   ├── copilot_examples.json
│   ├── benchmark_report.json
│   └── architecture_sources.json
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── CREDITS.md
│   ├── LICENSES.md
│   ├── ROADMAP.md
│   └── PITCH.md
│
└── README.md
```

---

# 9. Frontend Architecture

## 9.1 Frontend Role

The frontend is the operator-facing control room.

It should feel like a modern utility operations dashboard.

## 9.2 Frontend Pages

```text
GridGuardian UI
│
├── Command Center
│   Real-time grid overview
│
├── N-1 Guardian
│   Contingency screening and corrective action
│
├── GridFM Guardian
│   Foundation-model what-if explorer
│
├── Operator Copilot
│   Natural-language explanation assistant
│
├── Agent Benchmark Lab
│   Agent comparison and evaluation
│
└── Architecture
    System map and module explanation
```

## 9.3 UI Design Principles

```text
Dark
Modern
Futuristic
Operator-grade
Clear
Trustworthy
Explainable
Not cluttered
```

## 9.4 Visual Style

```text
Background:
Dark navy / black

Accent colors:
Electric green
Cyan
Soft blue
Warning amber
Critical red

Components:
Glassmorphism cards
Metric tiles
Risk panels
Network map
Charts
Agent cards
Chat interface
```

---

# 10. Backend Architecture

## 10.1 Backend Role

The backend connects the frontend to the internal GridGuardian engines.

It provides one clean API regardless of which underlying module produces the data.

## 10.2 Backend API

```text
GET  /api/health
GET  /api/command-center
GET  /api/n1-guardian
GET  /api/gridfm-guardian
GET  /api/copilot/examples
POST /api/copilot/ask
GET  /api/benchmarks
GET  /api/architecture
GET  /api/sources
```

## 10.3 Backend Engine Structure

```text
backend/engines/
│
├── command_center/
│   └── gridguardian_control_room_adapter.py
│
├── n1_guardian/
│   ├── gridguardian_contingency_adapter.py
│   └── gridguardian_corrective_adapter.py
│
├── gridfm_guardian/
│   └── gridguardian_foundation_adapter.py
│
├── operator_copilot/
│   ├── gridguardian_copilot_engine.py
│   └── explanation_engine.py
│
├── benchmark_lab/
│   └── gridguardian_benchmark_adapter.py
│
└── physics/
    └── gridguardian_physics_adapter.py
```

---

# 11. Internal Module Architecture

## 11.1 GridGuardian Command Center

### Purpose

Live grid operation dashboard.

### Responsibilities

- display grid health
    
- show frequency stability
    
- show generation vs load
    
- show active regional agents
    
- show safety corrections
    
- show grid-failure risk
    
- show regional agent performance
    

### Outputs

```text
grid_health_score
frequency_hz
frequency_status
total_generation_mw
total_load_mw
renewable_share_pct
grid_failure_risk
active_agents
safety_corrections
regional_agents
line_status
risk_history
frequency_history
```

---

## 11.2 GridGuardian N-1 Guardian

### Purpose

Challenge A core module.

### Responsibilities

- simulate asset failures
    
- rank contingencies
    
- detect overloads
    
- identify dangerous lines
    
- pass high-risk cases to corrective engine
    

### Outputs

```text
selected_outage
top_contingencies
worst_overloaded_line
before_loading
risk_level
explanation
```

---

## 11.3 GridGuardian Corrective Engine

### Purpose

Recommend operator actions.

### Responsibilities

- test corrective switching actions
    
- test redispatch or curtailment options
    
- compare before/after loading
    
- determine whether risk is reduced
    
- provide next action if not fully safe
    

### Outputs

```text
recommended_action
after_loading
solver_status
risk_reduction
next_operator_action
```

---

## 11.4 GridGuardian GridFM Guardian

### Purpose

Challenge B core module.

### Responsibilities

- run fast foundation-model-style predictions
    
- screen many what-if scenarios
    
- estimate overloaded assets
    
- estimate max loading
    
- compare prediction with validation
    
- route dangerous cases to N-1 Guardian
    

### Outputs

```text
scenario_name
predicted_risk_level
predicted_overloaded_lines
predicted_max_loading
confidence
inference_time_ms
validated_max_loading
prediction_error_pct
recommendation
```

---

## 11.5 GridGuardian Physics Engine

### Purpose

Solver-backed validation.

### Responsibilities

- validate power-flow results
    
- validate corrective actions
    
- check line loading
    
- check frequency stability
    
- prevent black-box decisions
    

### Outputs

```text
validated_max_loading
solver_status
constraint_violations
safe_or_unsafe
validation_explanation
```

---

## 11.6 GridGuardian Operator Copilot

### Purpose

Explain results to the operator.

### Responsibilities

- answer operator questions
    
- explain why the grid is stressed
    
- explain recommended actions
    
- compare model prediction vs solver validation
    
- recommend next step
    
- communicate uncertainty
    

### Output Format

```text
answer
confidence
tools_used
sources
recommended_next_step
```

---

## 11.7 GridGuardian Agent Benchmark Lab

### Purpose

Evaluate agent performance.

### Responsibilities

- compare agent strategies
    
- show baseline performance
    
- show GridGuardian performance
    
- track safety metrics
    
- track operator intervention metrics
    

### Metrics

```text
survival_time
overload_count
safety_corrections
frequency_deviation
reward
operator_interventions
```

---

# 12. Data Flow Architecture

```text
Scenario Input
      ↓
Command Center
      ↓
Current Grid State
      ↓
Regional Agent State
      ↓
Safety Layer
      ↓
N-1 Guardian
      ↓
GridFM Guardian Fast Screening
      ↓
Corrective Engine
      ↓
Physics Engine Validation
      ↓
Operator Copilot Explanation
      ↓
Human Operator Decision
```

---

# 13. Operator Copilot Reasoning Architecture

```text
Operator Question
      ↓
Question Router
      ↓
Select Relevant Module
      ↓
Read Structured Reports
      ↓
Generate Explanation
      ↓
Attach Confidence + Tools Used
      ↓
Return Recommended Next Step
```

Example routing:

```text
"What is the most dangerous contingency?"
      ↓
N-1 Guardian

"What did the foundation engine predict?"
      ↓
GridFM Guardian

"Is the grid safe after the action?"
      ↓
Physics Engine + Corrective Engine

"What should I do next?"
      ↓
Operator Copilot Explanation Engine
```

---

# 14. Human-in-the-Loop Architecture

GridGuardian is not a black-box autopilot.

```text
AI detects
AI simulates
AI predicts
AI validates
AI recommends
AI explains
Human decides
```

The operator remains responsible for final action.

This is important because power-grid decisions are safety-critical.

---

# 15. Safety Architecture

```text
Action Candidate
      ↓
Safety Layer
      ↓
Simulation Check
      ↓
Physics Validation
      ↓
Risk Reduction Check
      ↓
Operator Explanation
      ↓
Human Approval
```

The system should clearly distinguish:

```text
Safe
Risk reduced but still unsafe
Unsafe
Needs further redispatch
Needs curtailment
Needs human review
```

---

# 16. Mock vs Real Architecture

## Real / Working Layer

```text
GridGuardian UI
Backend endpoints
Mock data services
Operator Copilot logic
Architecture page
N-1 result display
GridFM result display
Benchmark display
```

## Prototype Integration Layer

```text
Command Center engine adapter
Contingency engine adapter
Corrective engine adapter
Foundation engine adapter
Copilot engine adapter
Benchmark adapter
Physics adapter
```

## Future Full Integration Layer

```text
Live grid simulation
Full N-1 solver
Full corrective optimization
Real foundation-model inference
Live tool-calling copilot
Real benchmark execution
Real grid data connection
```

---

# 17. Rebranding Architecture

GridGuardian uses one unified product namespace.

## Product-Level Names

```text
GridGuardian Command Center
GridGuardian N-1 Guardian
GridGuardian Corrective Engine
GridGuardian GridFM Guardian
GridGuardian Operator Copilot
GridGuardian Agent Benchmark Lab
GridGuardian Physics Engine
GridGuardian Safety Layer
```

## Internal Code Names

```text
GridGuardianEnv
GridGuardianN1Engine
GridGuardianCorrectiveEngine
GridGuardianFoundationEngine
GridGuardianCopilotEngine
GridGuardianPhysicsEngine
GridGuardianBenchmarkEngine
```

## Attribution Names

Original open-source project names should only appear in:

```text
docs/CREDITS.md
docs/LICENSES.md
license attribution sections
```

They should not appear in:

```text
UI
navigation
API routes
page names
product feature names
operator-facing text
```

---

# 18. Final Product Architecture Summary

```text
GridGuardian is a unified operator control room.

Command Center gives live grid awareness.

N-1 Guardian solves grid-operation agent workflows by identifying dangerous failures and recommending corrective actions.

GridFM Guardian solves foundation-model workflows by rapidly screening many what-if cases and sending risky scenarios to solver validation.

Operator Copilot turns technical outputs into human-readable explanations.

Agent Benchmark Lab proves that the system performs better than simple baselines.

Physics Engine keeps the system grounded in validated grid calculations.

The human operator remains in control.
```

---

# 19. Final Architecture Principle

```text
Fast prediction where speed matters.
Physics validation where safety matters.
Human explanation where trust matters.
Operator approval where responsibility matters.
```

GridGuardian is not just a dashboard.

It is a modular, explainable, safety-constrained grid-operation system designed for the future of AI-assisted energy networks.