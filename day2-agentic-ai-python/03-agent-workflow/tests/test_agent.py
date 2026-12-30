"""Automated tests for Module 2.3: Multi-Step Agent Workflow Loop."""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path
import sys
import pytest


def _load_module():
    mode = os.environ.get("WORKSHOP_MODE", "solution").strip().lower()
    folder = "starter" if mode == "starter" else "solution"
    module_path = Path(__file__).resolve().parents[1] / folder / "agent.py"
    spec = importlib.util.spec_from_file_location("agent_mod", module_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


agent_mod = _load_module()


def test_parse_agent_decision_handles_plain_and_fenced_json():
    assert agent_mod.parse_agent_decision('{"action": "final", "answer": "Done"}') == {
        "action": "final",
        "answer": "Done",
    }
    fenced = '```json\n{"action": "tool", "tool": "add", "args": {"a": 2, "b": 3}}\n```'
    assert agent_mod.parse_agent_decision(fenced)["tool"] == "add"

    with pytest.raises(ValueError):
        agent_mod.parse_agent_decision("invalid json")


def test_simple_agent_executes_tool_and_returns_final_answer():
    registry = agent_mod.SimpleToolRegistry()
    registry.register("multiply", "Multiply a and b", lambda a, b: a * b)
    llm = agent_mod.ScriptedMockLLM(
        [
            {"action": "tool", "tool": "multiply", "args": {"a": 12, "b": 5}},
            {"action": "final", "answer": "The product is 60."},
        ]
    )
    agent = agent_mod.SimpleAgent(llm, registry)
    result = agent.run("Multiply 12 by 5")

    assert result.status == "completed"
    assert result.answer == "The product is 60."
    assert len(result.steps) == 1
    assert result.steps[0].observation == {"ok": True, "result": 60}


def test_simple_agent_stops_cleanly_at_max_steps():
    registry = agent_mod.SimpleToolRegistry()
    registry.register("ping", "Return pong", lambda: "pong")
    infinite_llm = agent_mod.ScriptedMockLLM(
        [{"action": "tool", "tool": "ping", "args": {}}] * 10
    )
    agent = agent_mod.SimpleAgent(infinite_llm, registry)
    result = agent.run("Keep pinging", max_steps=3)

    assert result.status == "max_steps_reached"
    assert len(result.steps) == 3


def test_simple_agent_recovers_from_unknown_tool_and_reports_bad_json():
    registry = agent_mod.SimpleToolRegistry()
    llm = agent_mod.ScriptedMockLLM(
        [
            {"action": "tool", "tool": "missing_tool", "args": {}},
            {"action": "final", "answer": "Recovered after tool error."},
        ]
    )
    result = agent_mod.SimpleAgent(llm, registry).run("Try missing tool")
    assert result.status == "completed"
    assert result.steps[0].observation["ok"] is False

    class BadLLM:
        def complete(self, messages):
            return "not-json"

    bad_result = agent_mod.SimpleAgent(BadLLM(), registry).run("Trigger parse error")
    assert bad_result.status == "error"


def test_simple_agent_enforces_max_steps_bounds_and_handles_non_json_tool_results():
    registry = agent_mod.SimpleToolRegistry()
    registry.register("tags", "Return a Python set", lambda: {"python", "pytest"})
    llm = agent_mod.ScriptedMockLLM(
        [
            {"action": "tool", "tool": "tags", "args": {}},
            {"action": "final", "answer": "Collected tags safely."},
        ]
    )
    agent = agent_mod.SimpleAgent(llm, registry)
    with pytest.raises(ValueError):
        agent.run("Invalid low bound", max_steps=0)
    with pytest.raises(ValueError):
        agent.run("Invalid high bound", max_steps=100)

    result = agent.run("Fetch tags")
    assert result.status == "completed"
    assert result.steps[0].observation["ok"] is True
