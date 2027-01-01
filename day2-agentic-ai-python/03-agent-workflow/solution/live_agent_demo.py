"""Runnable End-to-End Python AI Agent Demo (Live LLM + Tool Calling + Offline Fallback).

Connects the OpenAI-compatible HTTP LLM client from Module 2.1 with the bounded
Plan-Act-Observe agent loop from Module 2.3 and real Python tools.

Run offline immediately (zero API key required):
    python day2-agentic-ai-python/03-agent-workflow/solution/live_agent_demo.py

Run with a live LLM API (OpenAI, OpenRouter, or any OpenAI-compatible endpoint):
    LLM_API_KEY="sk-..." python day2-agentic-ai-python/03-agent-workflow/solution/live_agent_demo.py

Run with a free local Ollama model:
    LLM_BASE_URL="http://localhost:11434/v1/chat/completions" LLM_MODEL="llama3.2" \\
        python day2-agentic-ai-python/03-agent-workflow/solution/live_agent_demo.py
"""

from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
import sys
from typing import Any


def _load_local_module(module_name: str, file_path: Path):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load {file_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


_DAY2_ROOT = Path(__file__).resolve().parents[2]
_LLM_MOD = _load_local_module(
    "workshop_llm_client",
    _DAY2_ROOT / "01-llm-apis-in-python" / "solution" / "llm_client.py",
)
_AGENT_MOD = _load_local_module(
    "workshop_agent_core",
    _DAY2_ROOT / "03-agent-workflow" / "solution" / "agent.py",
)

WEATHER_DATA: dict[str, dict[str, Any]] = {
    "jos": {"city": "Jos", "temp_c": 22, "condition": "Cool plateau breeze"},
    "abuja": {"city": "Abuja", "temp_c": 31, "condition": "Partly cloudy"},
    "lagos": {"city": "Lagos", "temp_c": 29, "condition": "Humid coastal sun"},
}

PYTHON_TOPICS: dict[str, str] = {
    "pytest": "Write functions named test_* and run `pytest` to verify edge cases automatically.",
    "venv": "Create an isolated environment with `python3 -m venv .venv` before installing packages.",
    "json": "Use `json.loads()` and `json.dumps()` to parse and serialize structured API responses safely.",
}


def get_city_weather(city: str) -> dict[str, Any]:
    """Return sample weather data for a Nigerian city."""
    key = city.strip().lower()
    if key not in WEATHER_DATA:
        raise ValueError(f"No sample weather record for '{city}'. Try Jos, Abuja, or Lagos.")
    return dict(WEATHER_DATA[key])


def estimate_workshop_budget(participants: int, cost_per_learner_usd: float) -> dict[str, Any]:
    """Calculate total workshop budget with input validation."""
    if participants <= 0:
        raise ValueError("participants must be greater than zero")
    if cost_per_learner_usd <= 0:
        raise ValueError("cost_per_learner_usd must be greater than zero")
    total = round(participants * cost_per_learner_usd, 2)
    return {
        "participants": participants,
        "cost_per_learner_usd": cost_per_learner_usd,
        "total_usd": total,
    }


def lookup_python_topic(topic: str) -> str:
    """Return a concise study tip for a core Python workshop topic."""
    key = topic.strip().lower()
    if key not in PYTHON_TOPICS:
        available = ", ".join(sorted(PYTHON_TOPICS))
        raise ValueError(f"Unknown topic '{topic}'. Available topics: {available}")
    return PYTHON_TOPICS[key]


def build_workshop_registry():
    """Register the three safe, validated Python tools available to the agent."""
    registry = _AGENT_MOD.SimpleToolRegistry()
    registry.register(
        "get_city_weather",
        "Get current workshop-city weather. Args: {\"city\": \"Jos\"}",
        get_city_weather,
    )
    registry.register(
        "estimate_workshop_budget",
        "Calculate total workshop cost. Args: {\"participants\": 40, \"cost_per_learner_usd\": 25}",
        estimate_workshop_budget,
    )
    registry.register(
        "lookup_python_topic",
        "Get a quick Python tip. Args: {\"topic\": \"pytest\"}",
        lookup_python_topic,
    )
    return registry


def build_demo_llm(
    api_key: str | None = None,
    base_url: str | None = None,
    model: str = "gpt-4o-mini",
):
    """Use a live OpenAI-compatible or local Ollama LLM when configured, else offline demo mock."""
    cleaned_key = (api_key or "").strip()
    cleaned_url = (base_url or "").strip()
    if cleaned_key or (cleaned_url and _LLM_MOD._is_local_http(cleaned_url)):
        endpoint = cleaned_url or "https://api.openai.com/v1/chat/completions"
        return _LLM_MOD.OpenAICompatibleClient(
            api_key=cleaned_key,
            base_url=endpoint,
            model=model,
        )

    return _AGENT_MOD.ScriptedMockLLM(
        [
            {"action": "tool", "tool": "get_city_weather", "args": {"city": "Jos"}},
            {
                "action": "tool",
                "tool": "estimate_workshop_budget",
                "args": {"participants": 40, "cost_per_learner_usd": 25},
            },
            {
                "action": "final",
                "answer": (
                    "Jos is 22C with a cool plateau breeze, and 40 participants at $25 "
                    "per learner comes to a total budget of $1000.0."
                ),
            },
        ]
    )


def run_demo(
    goal: str = "Check the weather in Jos and calculate the budget for 40 participants at $25 each.",
    api_key: str | None = None,
    base_url: str | None = None,
    model: str = "gpt-4o-mini",
    max_steps: int = 5,
):
    """Run the full Plan-Act-Observe AI agent loop and return the structured AgentResult."""
    registry = build_workshop_registry()
    llm = build_demo_llm(api_key=api_key, base_url=base_url, model=model)
    agent = _AGENT_MOD.SimpleAgent(llm, registry)
    return agent.run(goal, max_steps=max_steps)


if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:]).strip() or (
        "Check the weather in Jos and calculate the budget for 40 participants at $25 each."
    )
    outcome = run_demo(
        goal=prompt,
        api_key=os.environ.get("LLM_API_KEY"),
        base_url=os.environ.get("LLM_BASE_URL"),
        model=os.environ.get("LLM_MODEL", "gpt-4o-mini"),
    )
    print(f"Status: {outcome.status}")
    print(f"Answer: {outcome.answer}")
    print(f"Tool steps executed: {len(outcome.steps)}")
    for step in outcome.steps:
        print(f"  Step {step.step}: {step.tool}({json.dumps(step.args)}) -> {step.observation}")
