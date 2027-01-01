# Module 2.4 Capstone: Testing & Publishing a Python Study Assistant Agent

- **Duration:** 90 minutes (25 min walkthrough & review + 65 min build, test, and publish on GitHub)
- **Prerequisite:** Modules 1.1 to 2.3

## Learning Objectives

By the end of this capstone, you will have:

1. Combined Day 1 fundamentals (data structures, functions, error handling, JSON persistence) with Day 2 agent engineering (tools, planner, bounded execution loop).
2. Verified your finished application with a clean `pytest` test suite.
3. Published your own working Python AI agent repository on GitHub following [docs/github-publishing-guide.md](../../docs/github-publishing-guide.md).

## Capstone Project: Python Study Assistant Agent

Your assistant helps learners plan their post-workshop Python practice. It persists tasks to a JSON file, calculates realistic daily study hours, and routes natural-language requests through a safe tool-calling planner.

## Your Tasks

Open [`starter/study_assistant.py`](starter/study_assistant.py) and complete the items marked with `TODO`:

1. `TaskStore`:
   - `add_task(topic: str, hours: float) -> dict`: Validate non-empty `topic` and `hours > 0`, save to JSON on disk, and return `{"id": ..., "topic": ..., "hours": ..., "done": False}`.
   - `list_tasks() -> list[dict]`: Load and return all saved tasks from disk (return `[]` if the file does not exist yet).
   - `complete_task(task_id: int) -> dict`: Mark the matching task `"done": True`, save to disk, and return the updated task (raise `ValueError` if not found).
2. `build_study_plan(total_hours: float, days: int) -> dict`: Validate `total_hours > 0` and `days >= 1`, compute `hours_per_day = round(total_hours / days, 2)`, and return `{"total_hours": ..., "days": ..., "hours_per_day": ...}`.
3. `StudyAssistant.handle(prompt: str) -> dict`: Parse plain-English commands into tool actions:
   - `"add <topic> for <hours> hours"` -> adds a study task.
   - `"complete <id>"` -> marks a task done.
   - `"list"` -> lists all saved tasks and remaining hours.
   - `"plan <days> days"` -> calculates a daily study schedule for all incomplete tasks.
   - Unrecognized prompts -> returns a helpful usage guide instead of crashing.

## Check Your Work

```bash
pytest --starter day2-agentic-ai-python/04-testing-and-github-capstone
```

Run the interactive demo:

```bash
python day2-agentic-ai-python/04-testing-and-github-capstone/starter/study_assistant.py
```

## Assessment Criteria

Mentors review each participant's capstone repository and 2-minute live demo using the 100-point rubric below. A score of **75 points or higher** with a passing `pytest` suite and public GitHub repository earns the Workshop Completion Certificate.

| Criterion | Weight | What Mentors Check |
| --- | --- | --- |
| **Core Functionality & Automated Tests** | 30 pts | `TaskStore` persists tasks to JSON reliably, `build_study_plan()` calculates accurate schedules, and all `pytest` unit tests pass without skipping assertions. |
| **Agent Tool Routing & Prompt Handling** | 25 pts | Natural-language prompts route cleanly to the right Python tool (`add`, `complete`, `list`, `plan`) and return structured, readable responses instead of hardcoded stubs. |
| **Input Validation & Error Handling** | 20 pts | Empty topics, non-positive hours/days, missing task IDs, and unrecognized prompts are handled gracefully with clear `ValueError` checks or guidance rather than unhandled tracebacks. |
| **Code Clarity & Documentation** | 15 pts | Clean modular functions, type hints, docstrings, a clear repository `README.md` with setup steps, and no hardcoded secrets or API keys committed. |
| **GitHub Publishing & Live Demo** | 10 pts | Public GitHub repository pushed with meaningful commit history, MIT or open-source license, and a clear 2-minute demonstration explaining how the agent works. |

### Optional Stretch Challenge (Live LLM Integration)

Participants who finish early can swap in `OpenAICompatibleClient` from [Module 2.1](../01-llm-apis-in-python/solution/llm_client.py) and `SimpleAgent` from [Module 2.3](../03-agent-workflow/solution/live_agent_demo.py) so natural-language study planning runs against a live OpenAI-compatible or local Ollama model while keeping the same validated `TaskStore` tools.

## Ship to GitHub

Once all tests pass, follow the [GitHub Publishing Guide](../../docs/github-publishing-guide.md) to push your project live and present a 2-minute demo during the workshop showcase!
