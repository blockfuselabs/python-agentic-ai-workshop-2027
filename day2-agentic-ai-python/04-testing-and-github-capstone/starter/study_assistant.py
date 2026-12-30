"""Module 2.4 Capstone Starter: Python Study Assistant Agent.

Complete each TODO below, then run:
    pytest --starter day2-agentic-ai-python/04-testing-and-github-capstone
"""

from __future__ import annotations

from collections.abc import Callable
import json
import os
from pathlib import Path
import re
import tempfile
from typing import Any


class TaskStore:
    """JSON-backed persistence for a learner's Python study tasks."""

    def __init__(self, storage_path: Path) -> None:
        self.storage_path = storage_path

    def list_tasks(self) -> list[dict[str, Any]]:
        """Load tasks from JSON file, returning [] if missing or corrupted."""
        # TODO: Return [] if self.storage_path does not exist or contains invalid JSON.
        raise NotImplementedError("Complete TaskStore.list_tasks")

    def _save_tasks(self, tasks: list[dict[str, Any]]) -> None:
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = self.storage_path.with_suffix(".tmp")
        tmp_path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")
        os.replace(tmp_path, self.storage_path)

    def add_task(self, topic: str, hours: float) -> dict[str, Any]:
        """Add a validated study task and persist it atomically to disk."""
        # TODO: Validate topic non-empty and hours > 0, assign next integer id, save & return.
        raise NotImplementedError("Complete TaskStore.add_task")

    def complete_task(self, task_id: int) -> dict[str, Any]:
        """Mark a task as completed by id and persist the update."""
        # TODO: Find task by id, set done=True, save, and return updated task; raise ValueError if missing.
        raise NotImplementedError("Complete TaskStore.complete_task")


def build_study_plan(total_hours: float, days: int) -> dict[str, Any]:
    """Compute a daily study target across the requested number of days."""
    # TODO: Validate total_hours > 0 and days >= 1, return {"total_hours", "days", "hours_per_day"}.
    raise NotImplementedError("Complete build_study_plan")


class StudyToolRegistry:
    """Safe tool registry exposing StudyAssistant actions to the planner."""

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


class StudyAssistant:
    """Offline-first study agent combining a planner, safe ToolRegistry, and bounded execution."""

    def __init__(
        self,
        store: TaskStore,
        planner: Callable[[str, list[dict[str, str]]], dict[str, Any]] | None = None,
    ) -> None:
        self.store = store
        self.tools = StudyToolRegistry()
        self.planner = planner
        # TODO: Register add_task, complete_task, list_tasks, and build_study_plan in self.tools.

    def handle(self, prompt: str, max_steps: int = 3) -> dict[str, Any]:
        """Plan and execute a safe tool call for the user's prompt without crashing on invalid input."""
        # TODO: Support:
        #   - "add <topic> for <hours> hours"  -> tool="add_task"
        #   - "complete <id>"                  -> tool="complete_task"
        #   - "list" / "list tasks"            -> tool="list_tasks" (do NOT match unrelated words like "listen")
        #   - "plan <days> days"               -> tool="build_study_plan"
        #   - fallback help response           -> action="help"
        # Return {"action", "ok", "data", "message", "steps"} and never crash on ValueError (e.g. 0 hours/0 days).
        raise NotImplementedError("Complete StudyAssistant.handle")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        assistant = StudyAssistant(TaskStore(Path(tmp) / "study_tasks.json"))
        print(assistant.handle("add Python testing with pytest for 3 hours")["message"])
        print(assistant.handle("add Build an AI agent loop for 4 hours")["message"])
        print(assistant.handle("plan 7 days")["message"])
