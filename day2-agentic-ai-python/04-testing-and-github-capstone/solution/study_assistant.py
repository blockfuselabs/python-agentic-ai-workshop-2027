"""Module 2.4 Capstone Reference Solution: Python Study Assistant Agent."""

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
        if not self.storage_path.exists():
            return []
        try:
            raw = json.loads(self.storage_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []
        if not isinstance(raw, list):
            return []
        return [item for item in raw if isinstance(item, dict) and "id" in item and "hours" in item]

    def _save_tasks(self, tasks: list[dict[str, Any]]) -> None:
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = self.storage_path.with_suffix(".tmp")
        tmp_path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")
        os.replace(tmp_path, self.storage_path)

    def add_task(self, topic: str, hours: float) -> dict[str, Any]:
        """Add a validated study task and persist it atomically to disk."""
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


def default_planner(prompt: str, _tools: list[dict[str, str]]) -> dict[str, Any]:
    """Deterministic offline planner that maps prompts to structured tool directives."""
    text = prompt.strip()
    lowered = text.lower()

    add_match = re.match(r"^add\s+(.+?)\s+for\s+(\d+(?:\.\d+)?)\s+hours?$", text, flags=re.IGNORECASE)
    if add_match:
        return {
            "action": "tool",
            "tool": "add_task",
            "args": {"topic": add_match.group(1), "hours": float(add_match.group(2))},
        }

    complete_match = re.match(r"^complete\s+#?(\d+)$", lowered)
    if complete_match:
        return {
            "action": "tool",
            "tool": "complete_task",
            "args": {"task_id": int(complete_match.group(1))},
        }

    if re.fullmatch(r"list(\s+tasks)?", lowered):
        return {"action": "tool", "tool": "list_tasks", "args": {}}

    plan_match = re.match(r"^plan\s+(\d+)\s+days?$", lowered)
    if plan_match:
        return {
            "action": "tool",
            "tool": "build_study_plan",
            "args": {"days": int(plan_match.group(1))},
        }

    return {
        "action": "final",
        "answer": "Try: 'add <topic> for <N> hours', 'list', 'complete <id>', or 'plan <N> days'.",
    }


class StudyAssistant:
    """Offline-first study agent combining a planner, safe ToolRegistry, and bounded execution."""

    def __init__(
        self,
        store: TaskStore,
        planner: Callable[[str, list[dict[str, str]]], dict[str, Any]] | None = None,
    ) -> None:
        self.store = store
        self.planner = planner or default_planner
        self.tools = StudyToolRegistry()
        self.tools.register("add_task", "Add a study topic and duration in hours", self.store.add_task)
        self.tools.register("complete_task", "Mark a study task id as complete", self.store.complete_task)
        self.tools.register("list_tasks", "List saved study tasks and remaining hours", self._list_summary)
        self.tools.register("build_study_plan", "Schedule remaining study hours across N days", self._plan_remaining)

    def _list_summary(self) -> dict[str, Any]:
        tasks = self.store.list_tasks()
        remaining_hours = round(sum(float(t["hours"]) for t in tasks if not t.get("done")), 2)
        return {"tasks": tasks, "remaining_hours": remaining_hours}

    def _plan_remaining(self, days: int) -> dict[str, Any]:
        remaining = [t for t in self.store.list_tasks() if not t.get("done")]
        remaining_hours = round(sum(float(t["hours"]) for t in remaining), 2)
        if remaining_hours <= 0:
            raise ValueError("No incomplete tasks left to schedule. Add a study task first.")
        return build_study_plan(remaining_hours, days)

    def handle(self, prompt: str, max_steps: int = 3) -> dict[str, Any]:
        """Plan and execute a safe tool call for the user's prompt within max_steps."""
        if max_steps < 1:
            raise ValueError("max_steps must be at least 1")

        decision = self.planner(prompt, self.tools.describe())
        if decision.get("action") != "tool":
            return {
                "action": "help",
                "ok": True,
                "data": None,
                "message": str(
                    decision.get(
                        "answer",
                        "Try: 'add <topic> for <N> hours', 'list', 'complete <id>', or 'plan <N> days'.",
                    )
                ),
                "steps": [],
            }

        tool_name = str(decision.get("tool", "")).strip()
        args = decision.get("args", {})
        observation = self.tools.execute(tool_name, args if isinstance(args, dict) else {})
        steps = [{"step": 1, "tool": tool_name, "args": args, "observation": observation}]

        if not observation["ok"]:
            return {
                "action": tool_name,
                "ok": False,
                "data": None,
                "message": str(observation["error"]),
                "steps": steps,
            }

        data = observation["result"]
        if tool_name == "add_task":
            msg = f"Added task #{data['id']}: {data['topic']} ({data['hours']}h)."
        elif tool_name == "complete_task":
            msg = f"Marked task #{data['id']} ({data['topic']}) as complete."
        elif tool_name == "list_tasks":
            msg = f"Found {len(data['tasks'])} task(s) with {data['remaining_hours']} remaining study hours."
        elif tool_name == "build_study_plan":
            msg = (
                f"Study {data['hours_per_day']} hours/day over {data['days']} day(s) "
                f"to complete {data['total_hours']} remaining hours."
            )
        else:
            msg = f"Executed {tool_name}."

        return {"action": tool_name, "ok": True, "data": data, "message": msg, "steps": steps}


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        assistant = StudyAssistant(TaskStore(Path(tmp) / "study_tasks.json"))
        print(assistant.handle("add Python testing with pytest for 3 hours")["message"])
        print(assistant.handle("add Build an AI agent loop for 4 hours")["message"])
        print(assistant.handle("plan 7 days")["message"])
