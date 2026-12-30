# Module 2.2: Designing Safe Python Tools & Function Calling

- **Duration:** 90 minutes (20 min instructor walkthrough + 70 min hands-on coding)
- **Prerequisite:** Module 2.1

## Learning Objectives

By the end of this module, you will be able to:

1. Understand why AI agents need narrow, validated Python tools instead of unconstrained code execution.
2. Build a safe AST-based math evaluator in Python (never using `eval()` on model output).
3. Implement a reusable `ToolRegistry` that describes available tools and wraps tool execution in clean success/error envelopes.

## Scenario: Safe Toolbelt for an AI Agent

An AI language model can plan steps, but it cannot reliably calculate exact numbers or persist study notes on its own. In this lab you will build two pure Python tools (`safe_calculate` and a `NoteStore`) and wire them into a `ToolRegistry` that an agent loop can call safely.

## Your Tasks

Open [`starter/tools.py`](starter/tools.py) and complete the items marked with `TODO`:

1. `safe_calculate(expression: str) -> float`: Parse `expression` with `ast.parse(expression, mode="eval")` and recursively evaluate **only** numeric constants, unary `+/-`, and binary `+`, `-`, `*`, `/` operators. Reject function calls, attribute access, division by zero, or arbitrary code with `ValueError`.
2. `NoteStore`:
   - `save(title: str, content: str) -> dict`: Validate non-empty title and content, save the note, and return `{"title": ..., "content": ...}`.
   - `search(query: str) -> list[dict]`: Return all notes where `query` matches either title or content (case-insensitive).
3. `ToolRegistry`:
   - `register(name: str, description: str, handler: Callable[..., Any]) -> None`: Store a named tool.
   - `describe_tools() -> list[dict[str, str]]`: Return sorted `[{"name": ..., "description": ...}]` metadata for prompt injection.
   - `execute(name: str, args: dict[str, Any] | None = None) -> dict[str, Any]`: Look up the tool and invoke `handler(**(args or {}))`. Always return `{"ok": True, "result": ...}` on success, or `{"ok": False, "error": ...}` if the tool is unknown or raises an exception (so one bad tool call never crashes the entire agent!).

## Check Your Work

```bash
WORKSHOP_MODE=starter pytest day2-agentic-ai-python/02-tools-and-function-calling
```
