# E.ON Resources

This file collects the resources from the E.ON challenge materials, plus verified links that are useful for a hackathon build.

## Source Materials

- Local main guide: `Energy_Hack_Challenges_final.pdf` (organiser PDF, not published here)
- Local E.ON resource pack: `eon_challenges.pdf` (organiser PDF, not published here)

## Core Tools And Data

| Resource | Link | Use It For | Best For |
| --- | --- | --- | --- |
| pandapower | https://pandapower.readthedocs.io/en/latest/ | Python power-flow, optimal-power-flow, contingency analysis, IEEE test grids | Main simulation engine |
| pandapower contingency docs | https://pandapower.readthedocs.io/en/latest/contingency.html | Running N-1 cases and checking violations | Grid Operation Agents |
| pandapower networks | https://pandapower.readthedocs.io/en/latest/networks.html | Built-in benchmark grids such as IEEE cases | Fast MVP setup |
| PyPSA-Eur OSM network | https://zenodo.org/records/18619025 | European high-voltage grid data from OpenStreetMap | Bigger map/grid demo |
| PyPSA-Eur repo | https://github.com/PyPSA/pypsa-eur | Building European energy-system networks | Advanced track |
| Microsoft GridSFM repo | https://github.com/microsoft/GridSFM | Small foundation model framework and data pipeline for AC-OPF | Grid Foundation Models |
| GridSFM_Open model | https://huggingface.co/microsoft/GridSFM_Open | Downloadable pretrained grid surrogate | Fast inference / evaluation |
| Grid2Op | https://grid2op.readthedocs.io/en/latest/ | Sequential grid operation environments and agents | RL-style grid agents |
| SMARD market data | https://www.smard.de/en/downloadcenter/download-market-data | German electricity market time series under CC BY 4.0 | Realistic load/generation scenarios |
| X-GridAgent paper | https://arxiv.org/abs/2512.20789 | Architecture inspiration for LLM agents using grid-analysis tools | Agent architecture |
| gridfm-graphkit | https://github.com/gridfm/gridfm-graphkit | Train, finetune, evaluate, and predict with GridFM-style models | ML workflows |
| gridfm-datakit | https://github.com/gridfm/gridfm-datakit | Generate power-flow data for grid ML and foundation models | Synthetic data |
| OPFData | https://arxiv.org/abs/2406.07234 | Large AC-OPF dataset with topology perturbations | Model evaluation |
| GNN_OPF | https://github.com/AlexDeLos/GNN_OPF | Compact example of graph neural networks for OPF | Learning reference |

## Suggested Read Order

### If Building Grid Operation Agents

1. Read [eon-challenge-brief.md](./eon-challenge-brief.md).
2. Skim `pandapower` power flow and contingency docs.
3. Load one built-in `pandapower.networks` test case.
4. Build a deterministic baseline before adding an LLM.
5. Add an explanation layer after the physics loop works.

### If Building Grid Foundation Models

1. Read the GridSFM repo README.
2. Open the `GridSFM_Open` Hugging Face model card.
3. Decide whether to use the model or benchmark a simpler fast proxy.
4. Use `pandapower` as the ground-truth checker.
5. Build a dashboard that shows accuracy, speed, and failure cases.

## Useful Implementation Building Blocks

### Power-Flow Loop

- Input: grid network, load/generation scenario, outage/action.
- Run: AC or DC power flow.
- Output: bus voltages, line loading percentages, convergence status.
- Judge-friendly metric: number of overloads and maximum loading percentage.

### N-1 Screening Loop

- Input: list of candidate outages.
- Run: one power flow per outage.
- Output: ranked list of dangerous contingencies.
- Judge-friendly metric: time to screen, number of severe violations found.

### Corrective-Action Loop

- Input: unsafe grid state.
- Candidate actions:
  - Redispatch generators.
  - Curtail load or generation.
  - Switch a line or transformer.
  - Adjust transformer tap positions.
- Score:
  - Removes violations.
  - Lower cost proxy.
  - Smaller intervention.
  - Fewer side effects.

### Explanation Layer

The explanation should include:

- The failed component.
- The violated limit.
- The proposed action.
- Why that action helps.
- What changed after verification.
- Remaining risk or uncertainty.

## Licensing And Access Notes

- Verify licenses before shipping or publishing.
- SMARD data is downloadable and usable under CC BY 4.0 according to the SMARD download page.
- PyPSA-Eur OSM-derived data has ODbL considerations.
- GridSFM and related model artifacts have their own licenses and usage notes.
- Do not present surrogate-model predictions as safe operational advice without solver validation.

