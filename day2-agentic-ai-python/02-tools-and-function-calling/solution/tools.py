"""Module 2.2 Reference Solution: Safe Python Tools & Tool Registry."""

from __future__ import annotations

import ast
from collections.abc import Callable
from typing import Any


def _eval_node(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return float(node.value)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        operand = _eval_node(node.operand)
        return operand if isinstance(node.op, ast.UAdd) else -operand
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if right == 0:
            raise ValueError("Division by zero is not allowed")
        return left / right
    raise ValueError("Unsupported syntax in arithmetic expression")


MAX_EXPRESSION_LENGTH = 200


def safe_calculate(expression: str) -> float:
    """Safely evaluate basic arithmetic (+, -, *, /) using Python's ast module."""
    cleaned = expression.strip()
    if not cleaned:
        raise ValueError("Expression cannot be empty")
    if len(cleaned) > MAX_EXPRESSION_LENGTH:
        raise ValueError(f"Expression exceeds maximum length of {MAX_EXPRESSION_LENGTH} characters")
    try:
        tree = ast.parse(cleaned, mode="eval")
        value = _eval_node(tree)
    except (SyntaxError, OverflowError, RecursionError, MemoryError) as exc:
        raise ValueError("Invalid or unsupported arithmetic expression") from exc
    return round(value, 6)


class NoteStore:
    """In-memory study note store used as an agent tool."""

    def __init__(self) -> None:
        self._notes: list[dict[str, str]] = []

    def save(self, title: str, content: str) -> dict[str, str]:
        """Save a non-empty study note and return it."""
        clean_title = title.strip()
        clean_content = content.strip()
        if not clean_title or not clean_content:
            raise ValueError("Both title and content are required")
        record = {"title": clean_title, "content": clean_content}
        self._notes.append(record)
        return record

    def search(self, query: str) -> list[dict[str, str]]:
        """Search saved notes case-insensitively by title or content."""
        needle = query.strip().lower()
        if not needle:
            return list(self._notes)
        return [
            note
            for note in self._notes
            if needle in note["title"].lower() or needle in note["content"].lower()
        ]


class ToolRegistry:
    """Registry that exposes safe Python functions to an AI agent."""

    def __init__(self) -> None:
        self._tools: dict[str, tuple[str, Callable[..., Any]]] = {}

    def register(self, name: str, description: str, handler: Callable[..., Any]) -> None:
        """Register a named tool with a plain-English description."""
        clean_name = name.strip()
        if not clean_name:
            raise ValueError("Tool name cannot be empty")
        self._tools[clean_name] = (description.strip(), handler)

    def describe_tools(self) -> list[dict[str, str]]:
        """Return sorted tool metadata dictionaries for inclusion in agent prompts."""
        return [
            {"name": name, "description": self._tools[name][0]}
            for name in sorted(self._tools)
        ]

    def execute(self, name: str, args: dict[str, Any] | None = None) -> dict[str, Any]:
        """Execute a registered tool safely and return a structured result envelope."""
        entry = self._tools.get(name)
        if entry is None:
            return {"ok": False, "error": f"Unknown tool: {name}"}
        _, handler = entry
        try:
            result = handler(**(args or {}))
            return {"ok": True, "result": result}
        except Exception as exc:
            return {"ok": False, "error": str(exc)}
