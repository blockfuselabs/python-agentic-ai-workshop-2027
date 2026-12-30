"""Automated tests for Module 2.1: LLM APIs & Structured Prompts."""

from __future__ import annotations

import importlib.util
import io
import os
from pathlib import Path
import pytest


def _load_module():
    mode = os.environ.get("WORKSHOP_MODE", "solution").strip().lower()
    folder = "starter" if mode == "starter" else "solution"
    module_path = Path(__file__).resolve().parents[1] / folder / "llm_client.py"
    spec = importlib.util.spec_from_file_location("llm_client_mod", module_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


llm = _load_module()


def test_build_messages_orders_system_history_and_user():
    history = [{"role": "user", "content": "Hi"}, {"role": "assistant", "content": "Hello!"}]
    msgs = llm.build_messages(" Be concise. ", " Explain lists. ", history)
    assert msgs == [
        {"role": "system", "content": "Be concise."},
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": "Hello!"},
        {"role": "user", "content": "Explain lists."},
    ]

    with pytest.raises(ValueError):
        llm.build_messages("System", "   ")


def test_parse_json_response_strips_markdown_fences_and_rejects_non_dicts():
    fenced = '```json\n{"topic": "python", "reply": "Use pytest"}\n```'
    assert llm.parse_json_response(fenced) == {"topic": "python", "reply": "Use pytest"}
    assert llm.parse_json_response('{"ok": true}') == {"ok": True}

    with pytest.raises(ValueError):
        llm.parse_json_response("[1, 2, 3]")
    with pytest.raises(ValueError):
        llm.parse_json_response("not json at all")


def test_mock_llm_client_returns_deterministic_structured_json():
    client = llm.MockLLMClient()
    py_data = llm.parse_json_response(client.complete(llm.build_messages("Tutor", "Give a Python tip")))
    agent_data = llm.parse_json_response(client.complete(llm.build_messages("Tutor", "How does an agent work?")))
    general_data = llm.parse_json_response(client.complete(llm.build_messages("Tutor", "Hello workshop")))

    assert py_data["topic"] == "python"
    assert agent_data["topic"] == "agent"
    assert general_data["topic"] == "general"


def test_select_client_switches_cleanly_between_mock_live_and_local_ollama():
    assert isinstance(llm.select_client(None), llm.MockLLMClient)
    assert isinstance(llm.select_client("   "), llm.MockLLMClient)

    live = llm.select_client("test-placeholder-token", base_url="http://localhost:11434/v1/chat/completions")
    assert isinstance(live, llm.OpenAICompatibleClient)
    assert live.base_url == "http://localhost:11434/v1/chat/completions"

    ollama_keyless = llm.select_client(None, base_url="http://localhost:11434/v1/chat/completions", model="llama3.2")
    assert isinstance(ollama_keyless, llm.OpenAICompatibleClient)
    assert ollama_keyless.api_key == ""


def test_openai_compatible_client_validates_url_and_parses_response(monkeypatch):
    with pytest.raises(ValueError):
        llm.OpenAICompatibleClient(api_key="tok", base_url="file:///etc/passwd")
    with pytest.raises(ValueError):
        llm.OpenAICompatibleClient(api_key="tok", base_url="http://remote-host.example/v1/chat/completions")

    class FakeResponse(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *_args):
            self.close()

    monkeypatch.setattr(
        llm,
        "urlopen",
        lambda req, timeout=20.0: FakeResponse(b'{"choices":[{"message":{"content":"{\\"ok\\":true}"}}]}'),
    )
    client = llm.OpenAICompatibleClient(api_key="tok", base_url="https://api.example.org/v1/chat/completions")
    assert llm.parse_json_response(client.complete([{"role": "user", "content": "hi"}])) == {"ok": True}

    monkeypatch.setattr(llm, "urlopen", lambda req, timeout=20.0: FakeResponse(b'{"unexpected": 1}'))
    with pytest.raises(ValueError):
        client.complete([{"role": "user", "content": "hi"}])
