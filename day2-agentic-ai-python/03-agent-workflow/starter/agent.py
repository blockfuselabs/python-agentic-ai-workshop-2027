"""Module 2.3 Starter: Bounded Plan-Act-Observe Python Agent Loop.

Complete each TODO below, then run:
    WORKSHOP_MODE=starter pytest day2-agentic-ai-python/03-agent-workflow
"""

from __future__ import annotations

from dataclasses import dataclass, field
import json
from typing import Any, Callable, Protocol


class LLMClient(Protocol):
    """Minimal chat completion interface."""

    def complete(self, messages: list[dict[str, str]]) -> str: ...


@dataclass
class AgentStep:
    """One recorded tool call and its observation."""

    step: int
    tool: str
    args: dict[str, Any]
    observation: dict[str, Any]


@dataclass
class AgentResult:
    """Final structured result returned by SimpleAgent.run()."""

    status: str  # "completed" | "max_steps_reached" | "error"
    answer: str
    steps: list[AgentStep] = field(default_factory=list)


class SimpleToolRegistry:
    """Lightweight tool registry for Module 2.3."""

    def __init__(self) -> None:
        self._tools: dict[str, tuple[str, Callable[..., Any]]] = {}

    def register(self, name: str, description: str, handler: Callable[..., Any]) -> None:
        self._tools[name] = (description, handler)

    def describe(self) -> list[dict[str, str]]:
        return [{"name": k, "description": v[0]} for k, v in sorted(self._tools.items())]

    def execute(self, name: str, args: dict[str, Any] | None = None) -> dict[str, Any]:
        entry = self._tools.get(name)
        if not entry:
            return {"ok": False, "error": f"Unknown tool: {name}"}
        try:
            return {"ok": True, "result": entry[1](**(args or {}))}
        except Exception as exc:
            return {"ok": False, "error": str(exc)}


def parse_agent_decision(raw_text: str) -> dict[str, Any]:
    """Parse a JSON action directive returned by the model."""
    # TODO: Strip optional ```json ... ``` fences, parse JSON, verify it is a dict.
    raise NotImplementedError("Complete parse_agent_decision")


class SimpleAgent:
    """A bounded Plan-Act-Observe Python agent."""

    def __init__(self, llm: LLMClient, tools: SimpleToolRegistry) -> None:
        self.llm = llm
        self.tools = tools

    def run(self, goal: str, max_steps: int = 5) -> AgentResult:
        """Execute up to max_steps turns until the model emits a final answer."""
        # TODO:
        # 1. Validate goal is non-empty and max_steps >= 1.
        # 2. Build system + user messages listing self.tools.describe().
        # 3. Loop step_num from 1 to max_steps:
        #    - Call self.llm.complete(messages) and parse_agent_decision(...)
        #    - If action == "final": return AgentResult(status="completed", answer=..., steps=steps)
        #    - If action == "tool": run self.tools.execute(tool_name, args), record AgentStep,
        #      append assistant decision and user observation message, continue loop.
        #    - Otherwise return AgentResult(status="error", ...)
        # 4. If loop ends without "final", return AgentResult(status="max_steps_reached", ...).
        raise NotImplementedError("Complete SimpleAgent.run")


class ScriptedMockLLM:
    """Deterministic offline LLM that returns scripted JSON actions turn by turn."""

    def __init__(self, scripted_replies: list[dict[str, Any]]) -> None:
        self._replies = list(scripted_replies)
        self._index = 0

    def complete(self, messages: list[dict[str, str]]) -> str:
        if self._index >= len(self._replies):
            return json.dumps({"action": "final", "answer": "No scripted reply left."})
        reply = self._replies[self._index]
        self._index += 1
        return json.dumps(reply)


if __name__ == "__main__":
    registry = SimpleToolRegistry()
    registry.register("multiply", "Multiply two numbers a and b", lambda a, b: a * b)
    mock = ScriptedMockLLM(
        [
            {"action": "tool", "tool": "multiply", "args": {"a": 40, "b": 2}},
            {"action": "final", "answer": "40 participants across 2 days equals 80 participant-days."},
        ]
    )
    agent = SimpleAgent(mock, registry)
    outcome = agent.run("Calculate total participant-days for 40 learners over 2 days.")
    print(outcome)
