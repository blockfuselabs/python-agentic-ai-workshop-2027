"""Automated tests for Module 2.4 Capstone: Python Study Assistant Agent.

Works both inside the workshop repository (starter/ or solution/) and when
copied into a standalone flat GitHub capstone folder beside study_assistant.py.
"""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path
import sys
import pytest


def _load_module():
    here = Path(__file__).resolve().parent
    standalone = here / "study_assistant.py"
    if standalone.exists():
        module_path = standalone
    else:
        mode = os.environ.get("WORKSHOP_MODE", "solution").strip().lower()
        folder = "starter" if mode == "starter" else "solution"
        module_path = here.parent / folder / "study_assistant.py"
    spec = importlib.util.spec_from_file_location("study_assistant_mod", module_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


capstone = _load_module()


def test_task_store_persists_completes_and_recovers_from_corrupt_json(tmp_path):
    store_path = tmp_path / "tasks.json"
    store = capstone.TaskStore(store_path)
    assert store.list_tasks() == []

    store_path.write_text("{broken json", encoding="utf-8")
    assert store.list_tasks() == []

    first = store.add_task("Python APIs", 2.5)
    second = store.add_task("Pytest fixtures", 1.5)
    assert first == {"id": 1, "topic": "Python APIs", "hours": 2.5, "done": False}
    assert second["id"] == 2

    done = store.complete_task(1)
    assert done["done"] is True
    assert store.list_tasks()[0]["done"] is True

    with pytest.raises(ValueError):
        store.add_task("", 2)
    with pytest.raises(ValueError):
        store.add_task("Valid", 0)
    with pytest.raises(ValueError):
        store.complete_task(999)


def test_build_study_plan_computes_daily_hours():
    assert capstone.build_study_plan(7.0, 5) == {
        "total_hours": 7.0,
        "days": 5,
        "hours_per_day": 1.4,
    }
    with pytest.raises(ValueError):
        capstone.build_study_plan(0, 5)
    with pytest.raises(ValueError):
        capstone.build_study_plan(5, 0)


def test_study_assistant_end_to_end_workflow_and_edge_cases(tmp_path):
    assistant = capstone.StudyAssistant(capstone.TaskStore(tmp_path / "agent_tasks.json"))

    zero_add = assistant.handle("add Python debugging for 0 hours")
    assert zero_add["action"] == "add_task" and zero_add["ok"] is False

    added1 = assistant.handle("add Python debugging for 3 hours")
    added2 = assistant.handle("add Agent workflows for 5 hours")
    assert added1["action"] == "add_task" and added1["ok"] is True
    assert added1["steps"][0]["tool"] == "add_task"
    assert added2["data"]["id"] == 2

    completed = assistant.handle("complete 1")
    assert completed["action"] == "complete_task" and completed["ok"] is True

    listed = assistant.handle("list")
    assert listed["data"]["remaining_hours"] == 5.0

    zero_plan = assistant.handle("plan 0 days")
    assert zero_plan["action"] == "build_study_plan" and zero_plan["ok"] is False

    planned = assistant.handle("plan 5 days")
    assert planned["action"] == "build_study_plan"
    assert planned["ok"] is True
    assert planned["data"]["hours_per_day"] == 1.0

    not_list = assistant.handle("listen to podcasts")
    assert not_list["action"] == "help"

    help_reply = assistant.handle("hello there")
    assert help_reply["action"] == "help"
