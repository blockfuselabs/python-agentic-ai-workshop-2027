"""Module 2.2 Starter: Safe Python Tools & Tool Registry.

Complete each TODO below, then run:
    WORKSHOP_MODE=starter pytest day2-agentic-ai-python/02-tools-and-function-calling
"""

from __future__ import annotations

import ast
from collections.abc import Callable
from typing import Any


def safe_calculate(expression: str) -> float:
    """Safely evaluate basic arithmetic (+, -, *, /) using Python's ast module.

    Never call Python's built-in eval() on untrusted AI model output.
    """
    # TODO: Parse expression with ast.parse(..., mode="eval") and walk allowed AST nodes only.
    # Reject unknown syntax, function calls, names, or division by zero with ValueError.
    raise NotImplementedError("Complete safe_calculate")


class NoteStore:
    """In-memory study note store used as an agent tool."""

    def __init__(self) -> None:
        self._notes: list[dict[str, str]] = []

    def save(self, title: str, content: str) -> dict[str, str]:
        """Save a non-empty study note and return it."""
        # TODO: Strip inputs, reject empty title or content with ValueError, store and return dict.
        raise NotImplementedError("Complete NoteStore.save")

    def search(self, query: str) -> list[dict[str, str]]:
        """Search saved notes case-insensitively by title or content."""
        # TODO: Filter self._notes where normalized query appears in title or content.
        raise NotImplementedError("Complete NoteStore.search")


class ToolRegistry:
    """Registry that exposes safe Python functions to an AI agent."""

    def __init__(self) -> None:
        self._tools: dict[str, tuple[str, Callable[..., Any]]] = {}

    def register(self, name: str, description: str, handler: Callable[..., Any]) -> None:
        """Register a named tool with a plain-English description."""
        # TODO: Validate non-empty name and store (description, handler).
        raise NotImplementedError("Complete ToolRegistry.register")

    def describe_tools(self) -> list[dict[str, str]]:
        """Return sorted tool metadata dictionaries for inclusion in agent prompts."""
        # TODO: Return [{"name": name, "description": desc}, ...] sorted by name.
        raise NotImplementedError("Complete ToolRegistry.describe_tools")

    def execute(self, name: str, args: dict[str, Any] | None = None) -> dict[str, Any]:
        """Execute a registered tool safely and return a structured result envelope."""
        # TODO: Handle unknown tool names and runtime exceptions cleanly without crashing.
        raise NotImplementedError("Complete ToolRegistry.execute")
