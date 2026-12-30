# Module 2.3: Building a Multi-Step Agent Workflow Loop

- **Duration:** 90 minutes (20 min instructor walkthrough + 70 min hands-on coding)
- **Prerequisite:** Modules 2.1 and 2.2

## Learning Objectives

By the end of this module, you will be able to:

1. Implement the core **Plan -> Act -> Observe -> Respond** agent loop in pure Python.
2. Parse structured JSON action directives from a model safely without crashing on malformed output.
3. Enforce a strict `max_steps` ceiling so an agent can never run forever or waste API budget.
4. Inspect full step-by-step execution traces for debugging and transparency.

## How the Agent Loop Works

On each turn (up to `max_steps`):

1. Send the conversation messages (including available tool descriptions) to the LLM client.
2. Parse the JSON directive returned by the model:
   - `{"action": "final", "answer": "..."}` finishes the run with `status="completed"`.
   - `{"action": "tool", "tool": "<tool_name>", "args": {...}}` calls the tool via `ToolRegistry.execute(...)`, records an `AgentStep`, appends the observation to the conversation, and loops again.
3. If `max_steps` is reached without a final answer, stop cleanly and return `status="max_steps_reached"`.

## Your Tasks

Open [`starter/agent.py`](starter/agent.py) and complete the items marked with `TODO`:

1. `parse_agent_decision(raw_text: str) -> dict`: Strip optional Markdown fences, parse JSON, and return the decision dictionary (raise `ValueError` on invalid JSON or non-dict).
2. `SimpleAgent.run(goal: str, max_steps: int = 5) -> AgentResult`: Implement the bounded Plan-Act-Observe loop, recording each tool step in `steps: list[AgentStep]` and handling malformed model responses or tool failures gracefully.

## Check Your Work

```bash
WORKSHOP_MODE=starter pytest day2-agentic-ai-python/03-agent-workflow
```

Watch the multi-step agent run live offline:

```bash
python3 day2-agentic-ai-python/03-agent-workflow/starter/agent.py
```
