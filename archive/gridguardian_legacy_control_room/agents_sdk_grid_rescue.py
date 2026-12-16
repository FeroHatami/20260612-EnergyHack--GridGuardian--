"""
OpenAI Agents SDK starter for the GridGuardian E.ON demo.

This is an optional adapter around the existing GridGuardian HTTP API. It does
not replace inference.py. Use it when you want to demo a manager agent with
bounded specialist agents and human approval around simulated action submission.

Install:
    pip install -r requirements-agents.txt

Run the GridGuardian server first:
    uvicorn app:app --host 0.0.0.0 --port 7860

Then run:
    export OPENAI_API_KEY=...
    python agents_sdk_grid_rescue.py --task karnataka_hard --auto-approve-actions

The OpenAI Agents SDK docs this follows:
    https://developers.openai.com/api/docs/guides/agents
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
from typing import Any, Literal

from pydantic import BaseModel, Field

try:
    from agents import Agent, Runner, function_tool
    SDK_IMPORT_ERROR: ImportError | None = None
except ImportError as exc:  # pragma: no cover - helpful runtime message
    Agent = Runner = function_tool = None  # type: ignore[assignment]
    SDK_IMPORT_ERROR = exc


DEFAULT_ENV_URL = os.environ.get("ENV_URL", "http://localhost:7860")
DEFAULT_MODEL = os.environ.get("MODEL_NAME", "gpt-5.5")


def require_agents_sdk() -> None:
    if SDK_IMPORT_ERROR is not None:
        raise SystemExit(
            "Missing OpenAI Agents SDK. Install it with: "
            "pip install -r requirements-agents.txt"
        ) from SDK_IMPORT_ERROR


class BusAdjustmentPayload(BaseModel):
    bus_id: int
    delta: float


class TopologyActionPayload(BaseModel):
    line_id: str
    action: Literal["open", "close"]


class GridActionPayload(BaseModel):
    bus_adjustments: list[BusAdjustmentPayload] = Field(default_factory=list)
    topology_actions: list[TopologyActionPayload] = Field(default_factory=list)


class RiskItem(BaseModel):
    kind: str
    element_id: str
    metric: str
    value: float | None = None
    why_it_matters: str


class RiskAssessment(BaseModel):
    status: Literal["safe", "watch", "stressed", "failed"]
    top_risks: list[RiskItem] = Field(default_factory=list)
    recommended_focus: str
    missing_data: list[str] = Field(default_factory=list)


class CandidateAction(BaseModel):
    name: str
    action: GridActionPayload
    expected_effect: str
    risk: Literal["low", "medium", "high"]
    requires_validation: bool = True


class CandidateActionSet(BaseModel):
    candidates: list[CandidateAction] = Field(default_factory=list)


class SafetyDecision(BaseModel):
    decision: Literal["allow", "revise", "reject"]
    reason: str
    required_follow_up: list[str] = Field(default_factory=list)


class OperatorBrief(BaseModel):
    incident_summary: str
    main_risk: str
    tested_action: str
    verified_result: str
    caveats: list[str] = Field(default_factory=list)
    next_step: str


class EnvClient:
    """Small HTTP client for the existing GridGuardian server."""

    def __init__(self, base_url: str):
        try:
            import httpx
        except ImportError as exc:
            raise SystemExit(
                "Missing httpx. Install dependencies with: "
                "pip install -r requirements-agents.txt"
            ) from exc

        self.base_url = base_url.rstrip("/")
        self.session_id: str | None = None
        self.client = httpx.Client(
            timeout=httpx.Timeout(connect=10.0, read=90.0, write=30.0, pool=10.0)
        )

    def reset_multi(self, task_id: str) -> dict[str, Any]:
        response = self.client.post(
            f"{self.base_url}/reset_multi", params={"task_id": task_id}
        )
        response.raise_for_status()
        data = response.json()
        self.session_id = data["session_id"]
        return data

    def state(self) -> dict[str, Any]:
        self._require_session()
        response = self.client.get(
            f"{self.base_url}/state", params={"session_id": self.session_id}
        )
        response.raise_for_status()
        return response.json()

    def step_multi(self, agent_actions: dict[str, Any]) -> dict[str, Any]:
        self._require_session()
        response = self.client.post(
            f"{self.base_url}/step_multi",
            params={"session_id": self.session_id},
            json={"agent_actions": agent_actions},
        )
        response.raise_for_status()
        return response.json()

    def grade(self) -> dict[str, Any]:
        self._require_session()
        response = self.client.get(
            f"{self.base_url}/grader",
            params={"session_id": self.session_id},
            timeout=180.0,
        )
        response.raise_for_status()
        return response.json()

    def close(self) -> None:
        self.client.close()

    def _require_session(self) -> None:
        if not self.session_id:
            raise RuntimeError("No active GridGuardian session. Call reset_grid first.")


def normalize_agent_actions(payload: str) -> dict[str, Any]:
    """Parse and validate a JSON action object keyed by agent id."""
    try:
        decoded = json.loads(payload)
    except json.JSONDecodeError as exc:
        raise ValueError("agent_actions_json must be valid JSON") from exc

    if isinstance(decoded, dict) and "agent_actions" in decoded:
        decoded = decoded["agent_actions"]

    if not isinstance(decoded, dict):
        raise ValueError("agent action payload must be an object keyed by agent id")

    normalized: dict[str, Any] = {}
    for raw_agent_id, raw_action in decoded.items():
        if not isinstance(raw_action, dict):
            raise ValueError(f"agent {raw_agent_id} action must be an object")

        action = GridActionPayload.model_validate(
            {
                "bus_adjustments": raw_action.get("bus_adjustments", []),
                "topology_actions": raw_action.get("topology_actions", []),
            }
        )
        normalized[str(raw_agent_id)] = action.model_dump()

    return normalized


def build_grid_tools(env: EnvClient):
    """Bind GridGuardian HTTP calls as Agents SDK function tools."""

    @function_tool
    def reset_grid(task_id: str = "karnataka_hard") -> dict[str, Any]:
        """Reset the GridGuardian multi-agent environment for a task."""
        return env.reset_multi(task_id)

    @function_tool
    def read_grid_state() -> dict[str, Any]:
        """Read the current GridGuardian episode state."""
        return env.state()

    @function_tool(needs_approval=True)
    def submit_multi_agent_actions(agent_actions_json: str) -> dict[str, Any]:
        """Submit a validated multi-agent action JSON object to the simulator."""
        return env.step_multi(normalize_agent_actions(agent_actions_json))

    @function_tool
    def grade_current_episode() -> dict[str, Any]:
        """Grade the current GridGuardian episode."""
        return env.grade()

    return reset_grid, read_grid_state, submit_multi_agent_actions, grade_current_episode


GLOBAL_RULES = """
You are working in a simulated grid environment for a hackathon demo.
Do not claim real-world operational safety.
Do not imply autonomous production grid control.
Every recommendation must be validated by the simulator or marked unverified.
Prefer minimal, reversible actions.
Prefer bus adjustments over topology switching.
Never invent bus ids, line ids, metrics, or validation results.
If data is missing, say what is missing.
"""


def build_grid_rescue_manager(env: EnvClient, model: str) -> Any:
    require_agents_sdk()
    reset_grid, read_grid_state, submit_actions, grade_episode = build_grid_tools(env)

    risk_radar = Agent(
        name="N-1 Risk Radar Agent",
        handoff_description="Identifies frequency, line-loading, topology, and cooldown risks.",
        instructions=GLOBAL_RULES
        + """
Inspect the supplied GridGuardian state and identify the main risks.
Focus on frequency deviation from 50 Hz, line loading near or above rho=1.0,
grid failure flags, and cooldowns that constrain switching.
Do not propose actions. Return a structured risk assessment.
""",
        model=model,
        tools=[read_grid_state],
        output_type=RiskAssessment,
    )

    corrective_planner = Agent(
        name="Corrective Action Planner Agent",
        handoff_description="Proposes minimal simulated bus-adjustment actions.",
        instructions=GLOBAL_RULES
        + """
Propose candidate simulated actions for the GridGuardian environment.
Prefer small controllable bus adjustments. Avoid topology actions unless clearly
justified. Return alternatives and mark that each requires simulator validation.
""",
        model=model,
        tools=[read_grid_state],
        output_type=CandidateActionSet,
    )

    safety_validator = Agent(
        name="Safety Validator Agent",
        handoff_description="Reviews proposed simulated actions before submission.",
        instructions=GLOBAL_RULES
        + """
Review a proposed simulated action. Check JSON shape, small reversible actions,
valid topology action names, and whether the recommendation says simulation
validation is required. Do not approve real-world operation.
""",
        model=model,
        output_type=SafetyDecision,
    )

    operator_explainer = Agent(
        name="Operator Explainer Agent",
        handoff_description="Writes a concise operator brief from verified facts.",
        instructions=GLOBAL_RULES
        + """
Explain the incident, main risk, tested action, verified result, caveats, and
next step. Use only facts supplied by the manager. Be concise and operational.
""",
        model=model,
        output_type=OperatorBrief,
    )

    return Agent(
        name="Grid Rescue Manager",
        instructions=GLOBAL_RULES
        + """
You are the manager agent for the E.ON Grid Rescue Copilot demo.

Workflow:
1. Reset the requested GridGuardian task if no state is active.
2. Read the grid state.
3. Call N-1 Risk Radar Agent to identify risks.
4. Call Corrective Action Planner Agent for candidate actions.
5. Call Safety Validator Agent before submitting any action.
6. Submit a simulated action only after approval is available.
7. Read the resulting state and grade the episode.
8. Call Operator Explainer Agent and produce a final operator-facing brief.

Keep the manager in control of the final answer. Specialists are bounded tools.
""",
        model=model,
        tools=[
            reset_grid,
            read_grid_state,
            submit_actions,
            grade_episode,
            risk_radar.as_tool(
                tool_name="assess_grid_risk",
                tool_description="Assess current GridGuardian risk state.",
            ),
            corrective_planner.as_tool(
                tool_name="plan_corrective_actions",
                tool_description="Propose candidate simulated grid actions.",
            ),
            safety_validator.as_tool(
                tool_name="review_action_safety",
                tool_description="Review a proposed action before simulation submission.",
            ),
            operator_explainer.as_tool(
                tool_name="write_operator_brief",
                tool_description="Write a concise operator brief from verified facts.",
            ),
        ],
    )


async def run_demo(args: argparse.Namespace) -> None:
    require_agents_sdk()
    env = EnvClient(args.env_url)
    try:
        manager = build_grid_rescue_manager(env, args.model)
        prompt = args.prompt or (
            f"Run the E.ON Grid Rescue Copilot demo on {args.task}. "
            "Find the main risk, propose a minimal corrective action, request "
            "approval before applying it, then explain the verified before/after "
            "result for a grid operator."
        )

        result = await Runner.run(manager, prompt)

        interruptions = getattr(result, "interruptions", None)
        if interruptions:
            if not args.auto_approve_actions:
                print(
                    "The run paused for tool approval. Re-run with "
                    "--auto-approve-actions for the local simulator demo, or "
                    "adapt this script to collect operator approval.",
                    file=sys.stderr,
                )
                print(result.final_output)
                return

            state = result.to_state()
            for interruption in interruptions:
                state.approve(interruption)
            result = await Runner.run(manager, state)

        print(result.final_output)
    finally:
        env.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="GridGuardian OpenAI Agents SDK demo")
    parser.add_argument("--task", default="karnataka_hard", help="GridGuardian task id")
    parser.add_argument("--env-url", default=DEFAULT_ENV_URL, help="GridGuardian server URL")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="OpenAI model for agents")
    parser.add_argument("--prompt", default="", help="Custom manager prompt")
    parser.add_argument(
        "--auto-approve-actions",
        action="store_true",
        help="Auto-approve simulated action tool calls for local demo use.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    asyncio.run(run_demo(parse_args()))
