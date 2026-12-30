# Module 2.1: LLM APIs & Structured Prompts in Python

- **Duration:** 90 minutes (25 min instructor walkthrough + 65 min hands-on coding)
- **Prerequisite:** Day 1 complete

## Learning Objectives

By the end of this module, you will be able to:

1. Construct clear system and user message lists for chat-based LLM APIs.
2. Parse structured JSON responses defensively (including stripping Markdown code fences).
3. Program against a clean Python client interface that runs offline with a `MockLLMClient` during development and switches to a live OpenAI-compatible or Ollama endpoint with one environment variable.

## Why We Use an Offline Mock Client First

Good Python engineers never tie their tests or workshops to flaky Wi-Fi or paid API billing. You will build against a deterministic `MockLLMClient` first so every student can experiment freely at zero cost, and then inspect `OpenAICompatibleClient` to see how the exact same Python code talks to live models over HTTP.

## Your Tasks

Open [`starter/llm_client.py`](starter/llm_client.py) and complete the four items marked with `TODO`:

1. `build_messages(system_prompt: str, user_prompt: str, history: list[dict[str, str]] | None = None) -> list[dict[str, str]]`: Return a list starting with `{"role": "system", "content": system_prompt.strip()}`, followed by any valid history messages, and ending with `{"role": "user", "content": user_prompt.strip()}`. Raise `ValueError` if `user_prompt` is blank.
2. `parse_json_response(raw_text: str) -> dict`: Strip whitespace and optional triple-backtick code fences (` ```json ... ``` `), parse the JSON object, and raise `ValueError` if the result is not a JSON dictionary.
3. `MockLLMClient.complete(messages: list[dict[str, str]]) -> str`: Inspect the last user message and return deterministic JSON responses for simple prompts (a study tip, a summary, or a default greeting), keeping tests fast and reproducible.
4. `select_client(api_key: str | None = None, base_url: str | None = None, model: str = "gpt-4o-mini")`: Return `OpenAICompatibleClient(...)` when `api_key` is a non-empty string OR when `base_url` points to a local Ollama endpoint (`http://localhost...` or `http://127.0.0.1...`); otherwise return `MockLLMClient()`.

## Check Your Work

```bash
pytest --starter day2-agentic-ai-python/01-llm-apis-in-python
```

Try running the script directly (offline mock by default, or configure `LLM_API_KEY`, `LLM_BASE_URL`, and `LLM_MODEL` for live endpoints):

```bash
python day2-agentic-ai-python/01-llm-apis-in-python/starter/llm_client.py
```
