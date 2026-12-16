# GridGuardian

A control-room prototype that helps electricity grid operators decide whether a large new load can be connected safely, and shows them why.

![GridGuardian walkthrough: Command Center, N-1 Guardian, GridFM Guardian, EV Scenario Simulator, Night Shift, Data Import and Operator Copilot](demo/gridguardian-demo.gif)

[Watch the full video](https://github.com/FeroHatami/20260612-EnergyHack--GridGuardian--/releases/latest/download/gridguardian-demo.mp4) (53 seconds, no sound) · [Original hackathon demo](https://youtu.be/MXHPX9hBSzM) (2:23, shows an earlier interface)

> Hackathon prototype. The screens, the API, the EV load calculation and the file import work. The grid loading values are prepared demo data, not the output of a power-flow solver or an AI model. See [What is real and what is not](#what-is-real-and-what-is-not).

## At a glance

| | |
|---|---|
| Event | Energy / AI Hackathon, Munich, June 2026, E.ON track |
| Built by | [FeroHatami](https://github.com/FeroHatami) |
| Stack | Next.js 16, React 19, TypeScript, Tailwind CSS, Recharts, FastAPI, Pydantic |
| Status | Hackathon prototype, runs locally |
| Live version | None |

## The problem

A data centre wants to connect to the Munich grid. In the same area, 10,000 electric cars start charging after work, just as solar power fades. Each request may look harmless alone. Together they add 113.5 MW in the evening.

The operator has to answer two questions before saying yes:

1. **What if one line fails?** The grid must survive the loss of any single line. This is called the N-1 rule. When a line drops out, its power moves to the others, and they can overload.
2. **What would make it safe?** Refusing is costly, and approving blindly is dangerous. The useful answer is often "yes, if charging is shifted and some computing work is delayed".

There are too many combinations to check each one slowly, and a fast AI guess is not enough for a safety decision.

## The solution

GridGuardian puts the whole decision in one place: screen quickly, check the risky cases, propose a plan in stages, explain it, and leave the approval to a person.

The demo follows one fictional case, the **Munich AI Factory Grid Stress Case**. A loading of 1.00x means a line is at its limit.

| Step | Line loading | Meaning |
|---|---|---|
| `line_17` fails, no action | 1.86x | Critical overload |
| Stage 1: switching | 1.41x | Better, still unsafe |
| Stage 2: smart charging, 10 MW of computing delayed, local storage | 0.94x | Below the limit |

| Part | Problem it addresses | How it is solved | Code |
|---|---|---|---|
| Command Center | The grid state is spread over many tools | Key figures, regional agents and a network map on one page | [page](frontend/app/command-center/page.tsx), [engine](backend/engines/command_center) |
| N-1 Guardian | Which single failure is most dangerous? | Ranked failures, staged actions and a check against the limit | [page](frontend/app/n1-guardian/page.tsx), [engine](backend/engines/n1_guardian) |
| GridFM Guardian | Too many scenarios to check slowly | Shows a fast prediction beside its validation, and sends risky cases to N-1 | [page](frontend/app/gridfm-guardian/page.tsx), [engine](backend/engines/gridfm_guardian) |
| EV Scenario Simulator | What does a charging rollout add? | Calculates added load and a 24-hour curve from your inputs | [page](frontend/app/ev-simulator/page.tsx), [engine](backend/engines/ev_scenario_engine.py) |
| Night Shift | Who watches overnight? | Plays an overnight timeline with a morning handover | [page](frontend/app/night-shift/page.tsx), [engine](backend/engines/night_shift_engine.py) |
| Data Import Center | Operators have their own files | Checks CSV and JSON, detects the type and registers the scenario | [page](frontend/app/data-import/page.tsx), [engine](backend/engines/data_import_engine.py) |
| Operator Copilot | Results need explaining | Answers from the stored reports and names its sources | [page](frontend/app/operator-copilot/page.tsx), [engine](backend/engines/operator_copilot) |
| Agent Benchmark Lab | Should an agent be trusted? | Compares five agents side by side | [page](frontend/app/agent-benchmark-lab/page.tsx), [engine](backend/engines/benchmark_lab) |

There are no automated tests. The checks that were run are listed under [Results](#results).

The E.ON track had two challenges. *Grid Operation Agents* is covered by Command Center, N-1 Guardian, Night Shift and the Copilot. *Grid Foundation Models* is covered by GridFM Guardian and the EV simulator.

## Architecture

```mermaid
flowchart LR
    O([Grid operator]) --> UI[Next.js control room<br/>9 pages]
    UI -->|REST| API[FastAPI backend]
    API --> CALC[Calculated<br/>EV load, file import]
    API --> RULE[Rule-based<br/>Copilot, limit check]
    API --> FIXED[Prepared<br/>N-1, GridFM, Night Shift,<br/>Command Center, Benchmark]
    CALC <--> DATA[("JSON and CSV files<br/>in the data folder")]
    RULE --> DATA
    FIXED <--> DATA
```

The key decision was to place every module behind its own small adapter with a fixed response format. A prepared report can later be replaced by a real solver or model without changing the interface. Speed and safety are also kept apart: a prediction only decides what gets checked, and a person makes the final decision.

More detail, including the API list: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Screenshots

| | |
|---|---|
| ![Network map with overloaded lines in red](docs/screenshots/command-center.png) **Command Center:** the network map marks overloaded lines in red. | ![Ranked failures and staged actions](docs/screenshots/n1-guardian.png) **N-1 Guardian:** the most dangerous failures and the effect of the plan. |
| ![Prediction beside validation](docs/screenshots/gridfm-guardian.png) **GridFM Guardian:** fast prediction beside its validation. | ![EV inputs and charts](docs/screenshots/ev-simulator.png) **EV Scenario Simulator:** change the rollout and see the added load. |
| ![Overnight timeline](docs/screenshots/night-shift.png) **Night Shift:** a timeline of events and actions from 22:00 to 06:00. | ![Copilot answer with sources](docs/screenshots/operator-copilot.png) **Operator Copilot:** an answer with its sources and next step. |

## Results

Only these values were calculated or measured. Loadings, confidence values, the 31 ms inference time and the agent scores shown in the app are demo data and are not results.

| Result | Value | How to reproduce |
|---|---|---|
| Added load from 10,000 chargers | 71.5 MW | 10,000 × 11 kW × 65% |
| Combined with the 42 MW data centre | 113.5 MW | Run the default case in the EV simulator, or use the command below |
| Moved out of the peak by smart charging | 22.9 MW | Same case with smart charging on. The model assumes a 32% shift |
| Backend response time, median | about 1 ms | 200 requests each to 4 endpoints on one Apple M1 Pro, local, one at a time |
| Manual check | 9 pages and 13 read endpoints answered | Build and start the app, then open each page |

With the backend running:

```bash
curl -s -X POST http://localhost:8000/api/ev-simulator/run \
  -H "Content-Type: application/json" \
  -d '{"charger_count":10000,"charger_power_kw":11,"utilization_pct":65,"smart_charging_enabled":true}' \
  | python3 -c "import json,sys; r=json.load(sys.stdin); print(r['added_load_mw'], r['combined_new_stress_mw'], r['smart_shifted_load_mw'])"
```

Expected output: `71.5 113.5 22.9`

## Run it

You need Node.js 20.9 or newer and Python 3.10 or newer. It was last checked with Node.js 26.7 and Python 3.14.

**1. Get the code**

```bash
git clone https://github.com/FeroHatami/20260612-EnergyHack--GridGuardian--.git gridguardian
cd gridguardian
```

**2. Start the backend** on port 8000

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --port 8000
```

**3. Start the frontend** on port 3000, in a second terminal opened in the `gridguardian` folder

```bash
cd frontend
npm ci
npm run dev
```

Open <http://localhost:3000>. The API documentation is at <http://localhost:8000/docs>.

No keys or accounts are needed. The only environment variable is optional:

| Variable | Used by | Purpose |
|---|---|---|
| `NEXT_PUBLIC_API_URL` | Frontend | Backend address, see [frontend/.env.example](frontend/.env.example) |

Running scenarios and importing files changes files in `data/`. Use `git restore data` to undo changes to the supplied files.

## Deploy

GridGuardian has no known deployment. The steps below follow from the code and have not been tested.

1. Host `backend/` on a Python service with a writable disk, together with the `data/` folder beside it. Start it with `uvicorn main:app --host 0.0.0.0 --port 8000`.
2. Add the address of your frontend to `allow_origins` in [backend/main.py](backend/main.py).
3. Host `frontend/` on a Next.js service. Set `NEXT_PUBLIC_API_URL` to the backend address before the build.

Do not expose it publicly as it is: there is no login, and anyone could upload files. Update the packages first too, because `npm audit` reported known vulnerabilities, one of them critical, in December 2026.

## Repository map

| Folder | Content |
|---|---|
| `frontend/app/` | One folder per page |
| `frontend/components/` | Charts, network map, cards and layout |
| `backend/api/` | API routes |
| `backend/engines/` | One adapter or engine per module |
| `data/` | Demo reports, sample files and saved scenario results |
| `demo/` | The walkthrough at the top of this page |
| `docs/` | Architecture, pitch, roadmap, credits, licences and screenshots |
| `archive/` | Planning notes and an earlier prototype, not needed to run the app |

## What is real and what is not

| Category | What it covers |
|---|---|
| **Calculated** | Added EV load, combined load, the hourly curve, the smart-charging shift and the vehicle-to-grid support, all from simple formulas with fixed assumptions |
| **Working** | CSV and JSON checking, type detection, import and storage, and the API behind every page |
| **Rule-based** | The Copilot matches keywords and fills in prepared answers. It uses no language model, and its confidence values are fixed. The "Physics Engine" only compares two loadings with the limit of 1.00x |
| **Prepared data** | All N-1 loadings and rankings, GridFM predictions and "solver" values, the 31 ms inference time, Command Center figures and all benchmark scores |
| **Fixed in the simulator** | Line loadings (0.92x, 1.58x, 1.24x, 0.94x) do not change with the number of chargers. Only the megawatts do |
| **Scripted** | Night Shift always plays the same timeline. The selected source is recorded but does not change it |
| **Invented** | The case, the network and the customer, IsarGrid Operations GmbH |
| **Not solved** | Real grid topology, power-flow calculation, a trained foundation model, live measurements, login, audit log and automated tests |

## What I would do next

1. Replace the prepared N-1 report with a real calculation in [pandapower](https://github.com/e2nIEE/pandapower) on an open [SimBench](https://github.com/e2nIEE/simbench) network.
2. Make the line loadings in the EV simulator depend on the inputs.
3. Connect a real grid foundation model, such as [GridSFM](https://github.com/microsoft/GridSFM), and measure its error against the solver.
4. Add automated tests for the EV calculation and the file import.
5. Record each operator approval in an audit log.

The longer plan is in [docs/ROADMAP.md](docs/ROADMAP.md).

## Licence

No licence has been chosen yet, so the usual copyright rules apply. The projects that inspired this work and their licences are listed in [docs/CREDITS.md](docs/CREDITS.md).
