"""Module 2.1 Reference Solution: Python LLM Clients & Structured Prompting."""

from __future__ import annotations

import json
import os
from typing import Protocol
from urllib.parse import urlparse
from urllib.request import Request, urlopen


def _is_local_http(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme == "http" and parsed.hostname in {"localhost", "127.0.0.1"}


def _validate_endpoint_url(url: str) -> str:
    """Allow https:// endpoints, or http:// strictly for localhost/127.0.0.1 (Ollama)."""
    cleaned = url.strip()
    parsed = urlparse(cleaned)
    if parsed.scheme == "https" and parsed.netloc:
        return cleaned
    if _is_local_http(cleaned):
        return cleaned
    raise ValueError("base_url must use https:// (or http://localhost for local Ollama)")


class LLMClient(Protocol):
    """Minimal interface shared by mock and live LLM clients."""

    def complete(self, messages: list[dict[str, str]]) -> str: ...


def build_messages(
    system_prompt: str,
    user_prompt: str,
    history: list[dict[str, str]] | None = None,
) -> list[dict[str, str]]:
    """Build a chat-completion message list with system, history, and user turns."""
    clean_user = user_prompt.strip()
    if not clean_user:
        raise ValueError("user_prompt cannot be empty")

    messages: list[dict[str, str]] = [{"role": "system", "content": system_prompt.strip()}]
    for turn in history or []:
        if "role" in turn and "content" in turn:
            messages.append({"role": str(turn["role"]), "content": str(turn["content"])})
    messages.append({"role": "user", "content": clean_user})
    return messages


def parse_json_response(raw_text: str) -> dict:
    """Parse a JSON object from model output, stripping optional Markdown fences."""
    cleaned = raw_text.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        cleaned = "\n".join(lines).strip()

    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Model response was not valid JSON: {exc.msg}") from exc

    if not isinstance(parsed, dict):
        raise ValueError("Expected a JSON object from model output")
    return parsed


class MockLLMClient:
    """Zero-cost deterministic offline client for learning and automated testing."""

    def complete(self, messages: list[dict[str, str]]) -> str:
        """Return a structured JSON string based on the latest user prompt."""
        last_user = ""
        for message in reversed(messages):
            if message.get("role") == "user":
                last_user = message.get("content", "").lower()
                break

        if "agent" in last_user:
            body = {
                "topic": "agent",
                "reply": "An AI agent combines a language model with validated Python tools and a bounded loop.",
            }
        elif "python" in last_user:
            body = {
                "topic": "python",
                "reply": "Write small pure functions and verify each one with pytest before connecting external APIs.",
            }
        else:
            body = {
                "topic": "general",
                "reply": "Welcome to the Python and Agentic AI Workshop. Ask about Python fundamentals or AI agent design.",
            }
        return json.dumps(body)


class OpenAICompatibleClient:
    """Standard-library HTTP client for OpenAI-compatible or local Ollama endpoints."""

    def __init__(
        self,
        api_key: str = "",
        base_url: str = "https://api.openai.com/v1/chat/completions",
        model: str = "gpt-4o-mini",
        timeout: float = 20.0,
    ) -> None:
        self.base_url = _validate_endpoint_url(base_url)
        self.api_key = api_key.strip()
        if not self.api_key and not _is_local_http(self.base_url):
            raise ValueError("api_key is required for remote HTTPS endpoints")
        self.model = model
        self.timeout = timeout

    def complete(self, messages: list[dict[str, str]]) -> str:
        payload = json.dumps({"model": self.model, "messages": messages, "temperature": 0.2}).encode("utf-8")
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        request = Request(self.base_url, data=payload, headers=headers, method="POST")
        with urlopen(request, timeout=self.timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
        try:
            content = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise ValueError("Unexpected LLM API response structure") from exc
        return str(content)


def select_client(
    api_key: str | None = None,
    base_url: str | None = None,
    model: str = "gpt-4o-mini",
) -> LLMClient:
    """Return a live client when api_key is set or base_url targets local Ollama; else mock."""
    cleaned_key = (api_key or "").strip()
    cleaned_url = (base_url or "").strip()
    if cleaned_key or (cleaned_url and _is_local_http(cleaned_url)):
        endpoint = cleaned_url or "https://api.openai.com/v1/chat/completions"
        return OpenAICompatibleClient(api_key=cleaned_key, base_url=endpoint, model=model)
    return MockLLMClient()


if __name__ == "__main__":
    client = select_client(
        api_key=os.environ.get("LLM_API_KEY"),
        base_url=os.environ.get("LLM_BASE_URL"),
        model=os.environ.get("LLM_MODEL", "gpt-4o-mini"),
    )
    msgs = build_messages(
        "You are a concise Python workshop tutor. Reply in JSON.",
        "Give me one practical Python tip for beginners.",
    )
    print(parse_json_response(client.complete(msgs)))
