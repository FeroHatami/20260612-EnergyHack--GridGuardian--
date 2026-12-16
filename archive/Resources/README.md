# E.ON Challenge Pack

This folder turns the E.ON parts of the hackathon PDFs into working notes you can actually build from.

## Source PDFs

- `Energy_Hack_Challenges_final.pdf` (organiser PDF, not published here) - main hackathon guide. E.ON content is on page 8.
- `eon_challenges.pdf` (organiser PDF, not published here) - shorter resource pack with E.ON-relevant directions.

## Markdown Pack

- [eon-challenge-brief.md](./eon-challenge-brief.md) - what the E.ON challenges are asking for.
- [eon-resources.md](./eon-resources.md) - tools, datasets, repos, papers, and links.
- [eon-build-ideas.md](./eon-build-ideas.md) - concrete things your team can build.
- [eon-pitch.md](./eon-pitch.md) - pitch scripts, slide outline, and judge-facing language.
- [eon-24h-build-plan.md](./eon-24h-build-plan.md) - practical hackathon plan and demo checklist.
- [eon-openai-agents.md](./eon-openai-agents.md) - OpenAI Agents SDK architecture for Grid Rescue Copilot.
- [eon-agent-prompts.md](./eon-agent-prompts.md) - ready-to-use agent instructions, tool contracts, and output schemas.

## Best Starting Point

If you want the highest chance of a strong 24-hour demo, build `Grid Rescue Copilot` from [eon-build-ideas.md](./eon-build-ideas.md):

- Use `pandapower` with an IEEE test grid.
- Simulate one line outage that causes overloads.
- Let an agent propose redispatch, switching, or curtailment actions.
- Verify the proposed fix with a real power-flow or contingency calculation.
- Show an explanation: what failed, what was unsafe, what action was taken, and how the grid improved.

That path is focused, demoable, and very aligned with E.ON's dedicated challenge.

## Agents SDK Starter

There is also an optional starter scaffold for the existing GridGuardian app:

- [agents_sdk_grid_rescue.py](../gridguardian_legacy_control_room/agents_sdk_grid_rescue.py)
- [requirements-agents.txt](../gridguardian_legacy_control_room/requirements-agents.txt)

Use it after the control-room server is running and the OpenAI Agents SDK is installed.
