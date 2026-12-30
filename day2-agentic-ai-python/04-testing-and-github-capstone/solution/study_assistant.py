"""Module 2.4 Capstone Reference Solution: Python Study Assistant Agent."""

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
        if not self.storage_path.exists():
            return []
        raw = json.loads(self.storage_path.read_text(encoding="utf-8"))
        return raw if isinstance(raw, list) else []

    def _save_tasks(self, tasks: list[dict[str, Any]]) -> None:
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        self.storage_path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")

    def add_task(self, topic: str, hours: float) -> dict[str, Any]:
        """Add a validated study task and persist it to disk."""
        clean_topic = topic.strip()
        if not clean_topic:
            raise ValueError("Topic cannot be empty")
        if hours <= 0:
            raise ValueError("Hours must be greater than zero")

        tasks = self.list_tasks()
        next_id = max((int(task["id"]) for task in tasks), default=0) + 1
        record: dict[str, Any] = {
            "id": next_id,
            "topic": clean_topic,
            "hours": round(float(hours), 2),
            "done": False,
        }
        tasks.append(record)
        self._save_tasks(tasks)
        return record

    def complete_task(self, task_id: int) -> dict[str, Any]:
        """Mark a task as completed by id and persist the update."""
        tasks = self.list_tasks()
        for task in tasks:
            if int(task["id"]) == int(task_id):
                task["done"] = True
                self._save_tasks(tasks)
                return task
        raise ValueError(f"Task #{task_id} was not found")


def build_study_plan(total_hours: float, days: int) -> dict[str, Any]:
    """Compute a daily study target across the requested number of days."""
    if total_hours <= 0:
        raise ValueError("total_hours must be greater than zero")
    if days < 1:
        raise ValueError("days must be at least 1")
    return {
        "total_hours": round(float(total_hours), 2),
        "days": int(days),
        "hours_per_day": round(float(total_hours) / int(days), 2),
    }


class StudyAssistant:
    """Offline-first study agent combining natural-language routing with safe tools."""

    def __init__(self, store: TaskStore) -> None:
        self.store = store

    def handle(self, prompt: str) -> dict[str, Any]:
        """Route a user prompt to the appropriate tool and return a structured reply."""
        text = prompt.strip()
        lowered = text.lower()

        add_match = re.match(r"^add\s+(.+?)\s+for\s+(\d+(?:\.\d+)?)\s+hours?$", text, flags=re.IGNORECASE)
        if add_match:
            topic = add_match.group(1)
            hours = float(add_match.group(2))
            task = self.store.add_task(topic, hours)
            return {
                "action": "add_task",
                "ok": True,
                "data": task,
                "message": f"Added task #{task['id']}: {task['topic']} ({task['hours']}h).",
            }

        complete_match = re.match(r"^complete\s+#?(\d+)$", lowered)
        if complete_match:
            task_id = int(complete_match.group(1))
            try:
                task = self.store.complete_task(task_id)
                return {
                    "action": "complete_task",
                    "ok": True,
                    "data": task,
                    "message": f"Marked task #{task['id']} ({task['topic']}) as complete.",
                }
            except ValueError as exc:
                return {"action": "complete_task", "ok": False, "data": None, "message": str(exc)}

        if lowered.startswith("list"):
            tasks = self.store.list_tasks()
            remaining_hours = round(sum(float(t["hours"]) for t in tasks if not t["done"]), 2)
            return {
                "action": "list_tasks",
                "ok": True,
                "data": {"tasks": tasks, "remaining_hours": remaining_hours},
                "message": f"Found {len(tasks)} task(s) with {remaining_hours} remaining study hours.",
            }

        plan_match = re.match(r"^plan\s+(\d+)\s+days?$", lowered)
        if plan_match:
            days = int(plan_match.group(1))
            remaining = [t for t in self.store.list_tasks() if not t["done"]]
            remaining_hours = round(sum(float(t["hours"]) for t in remaining), 2)
            if remaining_hours <= 0:
                return {
                    "action": "build_study_plan",
                    "ok": False,
                    "data": None,
                    "message": "No incomplete tasks left to schedule. Add a study task first.",
                }
            plan = build_study_plan(remaining_hours, days)
            return {
                "action": "build_study_plan",
                "ok": True,
                "data": plan,
                "message": (
                    f"Study {plan['hours_per_day']} hours/day over {plan['days']} day(s) "
                    f"to complete {plan['total_hours']} remaining hours."
                ),
            }

        return {
            "action": "help",
            "ok": True,
            "data": None,
            "message": (
                "Try: 'add <topic> for <N> hours', 'list', 'complete <id>', or 'plan <N> days'."
            ),
        }


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        assistant = StudyAssistant(TaskStore(Path(tmp) / "study_tasks.json"))
        print(assistant.handle("add Python testing with pytest for 3 hours")["message"])
        print(assistant.handle("add Build an AI agent loop for 4 hours")["message"])
        print(assistant.handle("plan 7 days")["message"])
