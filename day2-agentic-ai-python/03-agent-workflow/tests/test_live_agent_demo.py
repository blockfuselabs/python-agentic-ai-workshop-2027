"""Automated tests for the runnable live_agent_demo.py example."""

from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import pytest


def _load_demo():
    demo_path = Path(__file__).resolve().parents[1] / "solution" / "live_agent_demo.py"
    spec = importlib.util.spec_from_file_location("live_agent_demo_mod", demo_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


demo = _load_demo()


def test_workshop_tools_validate_inputs_and_return_expected_data():
    weather = demo.get_city_weather("Jos")
    assert weather["city"] == "Jos"
    assert isinstance(weather["temp_c"], int)

    budget = demo.estimate_workshop_budget(40, 25)
    assert budget["total_usd"] == 1000.0

    assert "pytest" in demo.lookup_python_topic("pytest").lower()

    with pytest.raises(ValueError):
        demo.estimate_workshop_budget(0, 25)

    with pytest.raises(ValueError):
        demo.get_city_weather("Atlantis")


def test_run_demo_completes_multi_step_tool_calling_offline():
    result = demo.run_demo()
    assert result.status == "completed"
    assert len(result.steps) == 2
    assert result.steps[0].tool == "get_city_weather"
    assert result.steps[0].observation["ok"] is True
    assert result.steps[1].tool == "estimate_workshop_budget"
    assert result.steps[1].observation["result"]["total_usd"] == 1000.0
    assert "$1000.0" in result.answer


def test_build_demo_llm_selects_live_client_when_key_or_ollama_provided():
    live = demo.build_demo_llm(api_key="test-key-123")
    assert type(live).__name__ == "OpenAICompatibleClient"

    ollama = demo.build_demo_llm(base_url="http://localhost:11434/v1/chat/completions", model="llama3.2")
    assert type(ollama).__name__ == "OpenAICompatibleClient"

    offline = demo.build_demo_llm()
    assert type(offline).__name__ == "ScriptedMockLLM"
