Use this **4-minute version**. Speak fast but clear.

## 0:00–0:25 — Opening

Hi, I’m Fero, and this is **GridGuardian**.

GridGuardian is an AI-native decision-support platform for grid operators. It helps operators **detect, simulate, validate, recommend, and explain** grid decisions.

It is not a black-box autonomous controller. The human operator stays in control.

Our demo case is the **Munich AI Factory Grid Stress Case**: a fictional but realistic scenario where a grid operator evaluates **42 MW of AI Factory baseload** plus **71.5 MW of EV charging peak**, creating **113.5 MW of new grid stress**.

---

## 0:25–0:55 — Problem + E.ON Challenge Fit

This solves both E.ON challenges.

For **Challenge A — Grid Operation Agents**, GridGuardian monitors the grid, runs N-1 contingency checks, recommends corrective actions, and simulates autonomous Night Shift supervision.

For **Challenge B — Grid Foundation Models**, GridGuardian uses a fast GridFM-style screening layer to predict risky scenarios before sending them to deeper validation.

The principle is:

**Fast AI screening for scale, physics-style validation for safety, and human approval for trust.**

---

## 0:55–1:25 — Command Center

Here is the **Command Center**.

This is the operator’s main dashboard. It shows grid health, frequency, risk level, active agents, safety corrections, and the risky assets.

In this case, the grid is under pressure from the AI Factory and EV charging. The important assets are **line_17, line_10, transformer_T3, and feeder_S4**.

So before any deep analysis, the operator already sees: this is a high-risk connection case.

---

## 1:25–1:55 — GridFM Guardian

Next is **GridFM Guardian**, which addresses the foundation model challenge.

It quickly screens the AI Factory plus EV peak scenario and predicts overloaded assets. Here it identifies high risk on **line_17, line_10, and transformer_T3**.

The point is not to blindly trust the AI. The foundation layer is used for **fast screening**. If it predicts high risk, the case is routed to N-1 Guardian for validation.

---

## 1:55–2:30 — N-1 Guardian

Now we validate the dangerous case in **N-1 Guardian**.

N-1 means the grid should survive the loss of one major asset.

In our case, the most dangerous contingency is **line_17 outage** during AI Factory plus EV peak load.

The initial loading reaches **1.86x**, which is unsafe.

GridGuardian creates a staged mitigation plan:

Stage 1 switches and rebalances the corridor, reducing loading to **1.41x**.

Stage 2 applies smart EV charging, AI workload deferral, and local storage support, bringing loading down to **0.94x**, below the safety limit.

So the system does not just detect risk — it recommends and validates a safe staged plan.

---

## 2:30–3:00 — EV Simulator + Night Shift

The **EV Scenario Simulator** lets the operator test assumptions: charger count, charger power, utilization, charging window, smart charging, and V2G.

For 10,000 chargers at 11 kW and 65% utilization, GridGuardian calculates **71.5 MW** of added evening load.

Then **Night Shift** simulates autonomous overnight supervision from 22:00 to 06:00. Agents monitor EV tail-load, AI workload, frequency, and line risk. They trigger checks, shift flexible load, coordinate storage, and generate a morning operator report.

I think this is the new value creation from Agents for industrial Sites stage one is software agents completing tasks second stage is Autonomous Huminoid robots. 
---

## 3:00–3:30 — Copilot + Benchmark

The **Operator Copilot** explains the technical results in human language.

For example, if I ask: “Can IsarGrid approve the AI Factory connection?” the answer is conditional approval: only with smart charging, AI workload flexibility, storage support, and continued Night Shift monitoring.

The **Agent Benchmark Lab** compares GridGuardian against simpler agents, so operators can see why the GridGuardian strategy performs better under the same stress case.

---

## 3:30–4:00 — Closing

So GridGuardian turns many separate energy-AI ideas into one operator workflow:

**import data → simulate new load → screen risk → validate N-1 → recommend staged actions → supervise overnight → explain to the operator.**

For E.ON, the value is clear: GridGuardian can help grid operators evaluate new high-load connections like AI data centers and EV charging infrastructure before they create operational risk.

Again, this is a working hackathon prototype, not production grid-control software. But it demonstrates the full workflow: fast AI screening, safety validation, and human-in-the-loop decision support.

That is GridGuardian.
# GridGuardian — Complete Pitch Script

## 0. Opening

Hi, my name is Fero, and this is **GridGuardian**.

GridGuardian is an AI-native decision-support platform for grid operators.

The idea is simple:

Modern electricity grids are becoming much harder to operate because of new large loads like AI data centers, EV charging, renewable volatility, and local congestion.

Grid operators need tools that can help them answer questions like:

- What is happening in the grid right now?
    
- What happens if a critical line fails?
    
- What if we add thousands of EV chargers?
    
- What if a new AI data center connects to the grid?
    
- Which assets become overloaded?
    
- What action should the operator take?
    
- Can AI agents supervise the grid overnight?
    
- Can the system explain its recommendation clearly?
    

GridGuardian answers these questions in one connected workflow.

It is not a chatbot, and it is not a black-box autonomous grid controller.

It is an operator-first platform that helps the human operator:

**detect, simulate, validate, recommend, and explain.**

---

# 1. The Case Study

For the demo, GridGuardian is built around a fictional but realistic case:

## Munich AI Factory Grid Stress Case

The fictional customer is:

**IsarGrid Operations GmbH**

They are a municipal grid operator evaluating a high-risk connection case in Munich.

The scenario combines two major future grid pressures:

1. A new AI Factory / data center load
    
2. A major EV charging rollout
    

The case assumptions are:

- AI Factory baseload: **42 MW**
    
- AI Factory expansion case: **65 MW**
    
- Flexible AI training workload: **8–12 MW**
    
- EV chargers: **10,000**
    
- Charger power: **11 kW each**
    
- EV utilization: **65%**
    
- Charging window: **18:00–23:00**
    
- EV added peak load: **71.5 MW**
    
- Combined new grid stress: **113.5 MW**
    
- Target grid frequency: **50 Hz**
    

So the main question is:

**Can the local grid safely support a new AI Factory plus 10,000 EV chargers during evening peak demand?**

This is the central decision GridGuardian helps the operator evaluate.

---

# 2. How GridGuardian Solves the Two E.ON Challenges

GridGuardian addresses both E.ON challenge directions.

## Challenge A — Grid Operation Agents

For Challenge A, GridGuardian provides:

- real-time grid monitoring
    
- regional grid agents
    
- N-1 contingency screening
    
- corrective action recommendations
    
- safety validation
    
- Night Shift autonomous supervision
    
- operator explanations
    

This helps operators manage stressed grid states and respond to dangerous failures.

## Challenge B — Grid Foundation Models

For Challenge B, GridGuardian provides:

- GridFM-style fast screening
    
- what-if scenario prediction
    
- overloaded asset prediction
    
- confidence and validation comparison
    
- route-to-N-1 workflow
    

The key idea is:

**Use fast AI screening to identify dangerous cases quickly, then validate them with physics-style analysis before recommending actions.**

So GridGuardian combines both:

```text
Fast prediction for scale
Physics-style validation for safety
Human explanation for trust
Operator approval for responsibility
```

---

# 3. Platform Overview

GridGuardian has nine main sections:

1. Command Center
    
2. GridFM Guardian
    
3. N-1 Guardian
    
4. EV Scenario Simulator
    
5. Night Shift
    
6. Data Import Center
    
7. Operator Copilot
    
8. Agent Benchmark Lab
    
9. Architecture
    

Each section is part of one connected operator workflow.

The workflow is:

```text
Import data
→ simulate new load
→ screen risk with GridFM Guardian
→ validate with N-1 Guardian
→ create staged corrective plan
→ supervise overnight with Night Shift
→ explain through Operator Copilot
→ support final operator decision
```

---

# 4. Command Center

The first page is the **Command Center**.

This is the main operator dashboard.

It answers:

**What is happening in the grid right now?**

Here the operator sees the active case:

**Munich AI Factory Grid Stress Case**

The Command Center shows:

- grid health score
    
- frequency
    
- grid risk
    
- total load
    
- AI Factory load
    
- EV charging load
    
- combined new stress
    
- active agents
    
- safety corrections
    
- network topology
    
- overloaded assets
    

In this case, the grid is under high stress because:

- the AI Factory adds **42 MW** of continuous baseload
    
- the EV rollout adds **71.5 MW** during the evening peak
    
- together they create **113.5 MW** of new stress
    

The grid frequency is around **49.92 Hz**, which is below the ideal 50 Hz target, so the system marks the grid as needing attention.

The Command Center also shows important risky assets:

- **line_17**
    
- **line_10**
    
- **transformer_T3**
    
- **feeder_S4**
    

These are the parts of the grid that become important later in the N-1 and GridFM analysis.

The value of Command Center is that the operator gets an immediate view of the situation before running deeper analysis.

---

# 5. GridFM Guardian

Next is **GridFM Guardian**.

This section addresses **Challenge B: Grid Foundation Models**.

The purpose of GridFM Guardian is to quickly screen high-risk grid scenarios.

Instead of running slow full simulations for every possible what-if case, the foundation-model-style layer gives a fast risk prediction.

For the Munich AI Factory case, the scenario is:

**AI Factory baseload + EV evening peak + low solar output**

GridFM Guardian predicts:

- risk level: **High**
    
- predicted overloaded assets:
    
    - line_17
        
    - line_10
        
    - transformer_T3
        
- predicted max loading: around **1.58x**
    
- confidence: around **0.88**
    
- inference time: around **31 ms**
    
- solver validation: around **1.62x**
    
- validation status: **close match**
    

The important point is:

GridFM Guardian is not used as the final decision-maker.

It is used as a **fast screening layer**.

If the prediction shows high risk, the case is routed to N-1 Guardian for deeper validation.

So the foundation model helps the operator prioritize which scenarios need serious attention.

This is exactly the value of grid foundation models:

**screen many scenarios quickly, then validate the dangerous ones.**

---

# 6. N-1 Guardian

Next is **N-1 Guardian**.

This section addresses **Challenge A: Grid Operation Agents**.

N-1 means:

**The grid should survive the loss of one major asset, such as one power line, generator, or transformer.**

In this demo, N-1 Guardian tests what happens if **line_17** fails during the AI Factory plus EV peak scenario.

The result is dangerous:

- before action, loading reaches **1.86x**
    
- that means the asset is at 186% of its safe limit
    
- this is not acceptable
    

Then GridGuardian proposes a staged mitigation plan.

## Stage 1

The first action is:

**switch line_9 and rebalance corridor loading**

This reduces loading from:

```text
1.86x → 1.41x
```

This is better, but still above the safe limit.

## Stage 2

The second stage combines:

- smart EV charging
    
- AI workload deferral
    
- local storage support
    
- operator-approved mitigation
    

This brings loading down to:

```text
0.94x
```

That is below the safe limit.

So the final status is:

**safe after staged mitigation.**

This is a very important part of the project because it shows GridGuardian does not simply say “there is a problem.”

It creates an operator decision path:

```text
detect risk
→ simulate failure
→ rank contingency
→ recommend staged action
→ validate safe result
→ explain to operator
```

---

# 7. EV Scenario Simulator

The next section is the **EV Scenario Simulator**.

This answers a very practical question:

**What happens if we add 10,000 EV chargers here?**

The user can enter:

- zone
    
- charger count
    
- charger power
    
- utilization percentage
    
- charging start hour
    
- charging end hour
    
- smart charging on or off
    
- vehicle-to-grid on or off
    

For the demo case:

- 10,000 chargers
    
- 11 kW each
    
- 65% utilization
    
- 18:00–23:00 charging window
    

The added load calculation is:

```text
10,000 × 11 kW × 65% / 1000 = 71.5 MW
```

So the EV rollout creates **71.5 MW** of new evening load.

Combined with the AI Factory baseload, this becomes:

```text
42 MW + 71.5 MW = 113.5 MW
```

The simulator shows:

- added peak load
    
- before and after loading
    
- overloaded lines
    
- transformer risk
    
- risk level
    
- forecast chart
    
- mitigation recommendations
    

It also shows how smart charging helps.

For example:

- unmanaged loading: around **1.58x**
    
- smart charging reduces it to around **1.24x**
    
- staged safe plan reduces it to **0.94x**
    

Recommended actions include:

- shift 30% of charging after 23:00
    
- defer flexible AI training workload
    
- activate local storage
    
- route the scenario to GridFM Guardian
    
- route high-risk cases to N-1 Guardian
    

This feature makes the platform practical for infrastructure planning.

A grid operator can test a proposed EV rollout before approving the connection.

---

# 8. Night Shift

The next section is **Night Shift**.

Night Shift simulates autonomous overnight grid supervision.

The time window is:

```text
22:00–06:00
```

This is important because many grid events happen when fewer human operators are actively monitoring every detail.

Night Shift agents monitor:

- EV charging tail-load
    
- AI Factory workload
    
- frequency stability
    
- line loading
    
- transformer risk
    
- N-1 contingency triggers
    
- safety interventions
    

Example Night Shift events:

- 22:00 — Night Shift starts with the AI Factory + EV case loaded
    
- 22:15 — EV Charging Agent detects tail-load above forecast
    
- 22:30 — AI Factory Load Agent identifies flexible workload
    
- 23:00 — Safety layer triggers N-1 check for line_17
    
- 23:15 — 30% EV charging is shifted after 23:00
    
- 00:30 — Storage Coordination Agent stabilizes frequency
    
- 02:00 — AI workload deferral reduces corridor stress
    
- 05:30 — Morning report is generated
    

At the end, the system creates a morning operator report.

The report tells the operator:

- what happened overnight
    
- which period had the highest risk
    
- what actions agents took
    
- which safety interventions were triggered
    
- what tasks remain for the operator
    

This feature shows how GridGuardian can support autonomous supervision, while still keeping final decisions in human hands.

The correct positioning is:

**Night Shift is autonomous simulation mode for overnight grid supervision, not real-grid control.**

---

# 9. Data Import Center

The **Data Import Center** makes the platform feel more realistic.

It answers:

**How does the operator bring their own data into GridGuardian?**

It supports:

- CSV files
    
- JSON files
    
- load profiles
    
- generation profiles
    
- EV rollout profiles
    
- grid asset data
    

For the Munich case, example files include:

- munich_ai_factory_load_profile.csv
    
- munich_ev_rollout_profile.csv
    
- munich_generation_profile.csv
    
- munich_grid_assets.csv
    

The Data Import Center can:

- upload a file
    
- validate the schema
    
- register the import
    
- normalize the data
    
- confirm it can be used in simulation
    

Example data types:

## AI Factory load profile

```text
timestamp,site,load_mw,flexible_mw
2026-06-13 18:00,Tucherpark AI Factory,42,10
2026-06-13 19:00,Tucherpark AI Factory,44,11
2026-06-13 20:00,Tucherpark AI Factory,46,12
```

## EV rollout profile

```text
zone,charger_count,charger_power_kw,utilization_pct,start_hour,end_hour
Munich South,10000,11,65,18,23
```

## Grid asset profile

```text
asset_id,type,zone,capacity_mw,status
line_17,line,Munich South,120,active
line_10,line,Munich South,95,active
transformer_T3,transformer,Munich South,80,active
```

This section shows how GridGuardian could be extended from a demo case into a real operator platform.

---

# 10. Operator Copilot

The **Operator Copilot** is the explanation layer.

It answers operator questions in plain language.

Example questions:

- Can IsarGrid approve the AI Factory connection?
    
- What is the combined AI Factory + EV load?
    
- What happens if line_17 fails?
    
- Which flexible actions make the case safe?
    
- What did Night Shift do overnight?
    
- Is the grid safe after the staged plan?
    

Example answer:

GridGuardian recommends conditional approval.

The AI Factory baseload plus EV evening peak creates **113.5 MW** of new stress and overloads the corridor under N-1 conditions.

The case becomes safe only after staged mitigation:

- corridor switching
    
- smart EV charging
    
- 10 MW AI workload deferral
    
- local storage support
    

The final staged plan brings loading below the safe limit to **0.94x**.

Approval should require these constraints and continued Night Shift monitoring.

The value of Operator Copilot is that it converts technical results into a decision the operator can understand.

It also shows:

- confidence
    
- tools used
    
- sources
    
- recommended next step
    

This makes the system explainable.

---

# 11. Agent Benchmark Lab

The **Agent Benchmark Lab** evaluates different agent strategies.

It answers:

**How do we know GridGuardian performs better than simple baselines?**

It compares:

- Do-Nothing Agent
    
- Rule-Based Agent
    
- Safety-Corrected Agent
    
- GridGuardian Agent
    
- Benchmark Baseline
    

Metrics include:

- survival time
    
- overload count
    
- safety corrections
    
- frequency deviation
    
- reward
    
- operator interventions
    

For the Munich AI Factory case, the benchmark shows that:

- Do-Nothing Agent performs poorly under combined AI + EV stress
    
- Rule-Based Agent reduces some overloads
    
- Safety-Corrected Agent improves stability
    
- GridGuardian Agent reaches the staged safe plan
    
- Benchmark Baseline is acceptable but slower
    

This is important because grid operators need evidence before trusting agents.

The benchmark page shows that GridGuardian is not just a pretty interface — it has an evaluation mindset.

---

# 12. Architecture Page

The **Architecture** page explains how everything connects.

It shows the full workflow:

```text
Data Import Center
→ EV Scenario Simulator
→ GridFM Guardian
→ N-1 Guardian
→ Night Shift
→ Operator Copilot
→ Operator Decision
```

It also explains how the two E.ON challenges connect:

## Challenge B

GridFM Guardian performs fast what-if screening.

## Challenge A

N-1 Guardian and Night Shift validate and operate the high-risk case.

Together:

```text
Challenge B makes Challenge A faster.
Challenge A makes Challenge B operationally useful.
```

The architecture page also explains that GridGuardian is modular, so future production versions could connect to:

- real utility grid topology
    
- SCADA systems
    
- certified solvers
    
- real forecasting models
    
- real grid foundation models
    
- cybersecurity and operator approval workflows
    

---

# 13. What Makes GridGuardian Valuable

GridGuardian creates value for different users.

## For Grid Operators

It helps them:

- detect grid stress earlier
    
- test new load connections
    
- understand N-1 risks
    
- validate corrective actions
    
- supervise overnight conditions
    
- get human-readable explanations
    

## For Energy Companies

It helps them:

- evaluate AI data center connections
    
- evaluate EV charging rollouts
    
- understand grid reinforcement needs
    
- plan smart charging constraints
    
- reduce operational risk
    

## For Customers Requesting Grid Connections

It gives them:

- clear approval conditions
    
- transparent grid constraints
    
- mitigation requirements
    
- faster planning feedback
    

## For E.ON-Type Utilities

It demonstrates:

- AI-assisted grid operation
    
- foundation-model fast screening
    
- human-in-the-loop decision support
    
- agent-based monitoring
    
- explainable validation workflows
    

---

# 14. What Is Working Today

Today, GridGuardian has:

- full frontend
    
- backend APIs
    
- connected pages
    
- active case data
    
- EV scenario simulation
    
- GridFM screening flow
    
- N-1 staged mitigation flow
    
- Night Shift simulation
    
- Data Import Center
    
- Operator Copilot
    
- Agent Benchmark Lab
    
- docs and README
    
- GitHub repository
    
- demo video
    

It is a working hackathon prototype.

---

# 15. What Is Not Production Yet

GridGuardian is not yet:

- connected to a live utility grid
    
- connected to real SCADA systems
    
- using certified operational solvers
    
- production autonomous control software
    
- a real customer deployment
    

The correct positioning is:

**This is a working prototype that demonstrates the full operator workflow.**

A production version would require:

- real grid topology
    
- real utility data
    
- certified solvers
    
- cybersecurity review
    
- operations team approval
    
- integration with grid management systems
    

---

# 16. Final Closing

To summarize:

GridGuardian helps grid operators evaluate and manage high-risk new load connections.

In the Munich AI Factory Grid Stress Case, the operator needs to understand whether the grid can safely support:

- 42 MW of AI Factory baseload
    
- 71.5 MW of EV charging peak
    
- 113.5 MW of combined new stress
    

GridGuardian screens the scenario quickly with GridFM Guardian, validates it with N-1 Guardian, proposes a staged safe plan, supervises overnight conditions through Night Shift, and explains the final recommendation through Operator Copilot.

The key principle is:

```text
Fast AI screening for scale.
Physics-style validation for safety.
Human explanation for trust.
Operator approval for responsibility.
```

That is GridGuardian.