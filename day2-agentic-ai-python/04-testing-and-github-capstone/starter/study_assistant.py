"""Module 2.4 Capstone Starter: Python Study Assistant Agent.

Complete each TODO below, then run:
    WORKSHOP_MODE=starter pytest day2-agentic-ai-python/04-testing-and-github-capstone
"""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any


class TaskStore:
    """JSON-backed persistence for a learner's Python study tasks."""

    def __init__(self, storage_path: Path) -> None:
        self.storage_path = storage_path

    def list_tasks(self) -> list[dict[str, Any]]:
        """Load tasks from JSON file, returning [] if not yet created."""
        # TODO: Return [] if self.storage_path does not exist; otherwise read and parse JSON.
        raise NotImplementedError("Complete TaskStore.list_tasks")

    def _save_tasks(self, tasks: list[dict[str, Any]]) -> None:
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        self.storage_path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")

    def add_task(self, topic: str, hours: float) -> dict[str, Any]:
        """Add a validated study task and persist it to disk."""
        # TODO: Validate topic non-empty and hours > 0, assign next sequential integer id, save & return.
        raise NotImplementedError("Complete TaskStore.add_task")

    def complete_task(self, task_id: int) -> dict[str, Any]:
        """Mark a task as completed by id and persist the update."""
        # TODO: Find task by id, set done=True, save, and return updated task; raise ValueError if missing.
        raise NotImplementedError("Complete TaskStore.complete_task")


def build_study_plan(total_hours: float, days: int) -> dict[str, Any]:
    """Compute a daily study target across the requested number of days."""
    # TODO: Validate total_hours > 0 and days >= 1, return {"total_hours", "days", "hours_per_day"}.
    raise NotImplementedError("Complete build_study_plan")


class StudyAssistant:
    """Offline-first study agent combining natural-language routing with safe tools."""

    def __init__(self, store: TaskStore) -> None:
        self.store = store

    def handle(self, prompt: str) -> dict[str, Any]:
        """Route a user prompt to the appropriate tool and return a structured reply."""
        # TODO: Support:
        #   - "add <topic> for <hours> hours"  -> action="add_task"
        #   - "complete <id>"                  -> action="complete_task"
        #   - "list"                           -> action="list_tasks"
        #   - "plan <days> days"               -> action="build_study_plan"
        #   - fallback help response           -> action="help"
        raise NotImplementedError("Complete StudyAssistant.handle")


if __name__ == "__main__":
    assistant = StudyAssistant(TaskStore(Path("study_tasks.json")))
    print(assistant.handle("add Python testing with pytest for 3 hours"))
    print(assistant.handle("add Build an AI agent loop for 4 hours"))
    print(assistant.handle("plan 7 days"))
