"""Automated tests for Module 2.2: Safe Python Tools & Tool Registry."""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path
import pytest


def _load_module():
    mode = os.environ.get("WORKSHOP_MODE", "solution").strip().lower()
    folder = "starter" if mode == "starter" else "solution"
    module_path = Path(__file__).resolve().parents[1] / folder / "tools.py"
    spec = importlib.util.spec_from_file_location("tools_mod", module_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tools = _load_module()


def test_safe_calculate_evaluates_valid_math_and_blocks_code_injection():
    assert tools.safe_calculate("1500 / 40") == 37.5
    assert tools.safe_calculate("(12 + 8) * 3 - 4") == 56.0
    assert tools.safe_calculate("-5 + 10") == 5.0

    with pytest.raises(ValueError):
        tools.safe_calculate("10 / 0")
    with pytest.raises(ValueError):
        tools.safe_calculate("__import__('os').system('echo unsafe')")
    with pytest.raises(ValueError):
        tools.safe_calculate("len([1, 2, 3])")
    with pytest.raises(ValueError):
        tools.safe_calculate("9" * 400)


def test_note_store_saves_and_searches_case_insensitively():
    store = tools.NoteStore()
    saved = store.save("Python Lists", "Lists preserve order and support slicing.")
    store.save("Agent Loops", "Always set max_steps to prevent infinite loops.")

    assert saved == {"title": "Python Lists", "content": "Lists preserve order and support slicing."}
    assert len(store.search("SLICING")) == 1
    assert len(store.search("loops")) == 1
    assert len(store.search("")) == 2

    with pytest.raises(ValueError):
        store.save("", "Missing title")


def test_tool_registry_describes_and_executes_safely():
    registry = tools.ToolRegistry()
    registry.register("calculate", "Evaluate basic arithmetic", tools.safe_calculate)
    registry.register("echo", "Repeat text", lambda text: text.upper())

    assert [t["name"] for t in registry.describe_tools()] == ["calculate", "echo"]
    assert registry.execute("calculate", {"expression": "6 * 2"}) == {"ok": True, "result": 12.0}
    assert registry.execute("echo", {"text": "python"}) == {"ok": True, "result": "PYTHON"}

    unknown = registry.execute("delete_database", {})
    assert unknown["ok"] is False
    assert "Unknown tool" in unknown["error"]

    failed = registry.execute("calculate", {"expression": "5 / 0"})
    assert failed["ok"] is False
    assert "zero" in failed["error"].lower()
