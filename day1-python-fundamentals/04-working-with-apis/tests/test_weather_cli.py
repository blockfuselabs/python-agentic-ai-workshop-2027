"""Automated tests for Module 1.4: Working with JSON & HTTP APIs."""

from __future__ import annotations

import importlib.util
import io
import os
from pathlib import Path
import pytest


def _load_module():
    mode = os.environ.get("WORKSHOP_MODE", "solution").strip().lower()
    folder = "starter" if mode == "starter" else "solution"
    module_path = Path(__file__).resolve().parents[1] / folder / "weather_cli.py"
    spec = importlib.util.spec_from_file_location("weather_cli_mod", module_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


weather_cli = _load_module()


def test_load_local_weather_reads_sample_payload():
    payload = weather_cli.load_local_weather()
    assert payload["city"] == "Jos, Nigeria"
    assert payload["current"]["temperature_2m"] == 24.5


def test_fetch_json_parses_http_response_and_rejects_non_http_schemes(monkeypatch):
    class FakeResponse(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *_args):
            self.close()

    monkeypatch.setattr(weather_cli, "urlopen", lambda req, timeout=5.0: FakeResponse(b'{"city":"Test","ok":true}'))
    assert weather_cli.fetch_json("https://api.example.org/weather") == {"city": "Test", "ok": True}

    with pytest.raises(ValueError):
        weather_cli.fetch_json("file:///etc/passwd")


def test_get_weather_data_falls_back_when_offline_or_unreachable(monkeypatch):
    def fake_fetch(_url: str, timeout: float = 5.0):
        raise TimeoutError("Simulated offline venue")

    monkeypatch.setattr(weather_cli, "fetch_json", fake_fetch)
    payload, source = weather_cli.get_weather_data("https://example.invalid/weather")
    assert source == "offline_fallback"
    assert "current" in payload


def test_get_weather_data_returns_live_when_fetch_succeeds(monkeypatch):
    live_sample = {"city": "Sample City", "current": {"temperature_2m": 22.0}, "daily": {}}
    monkeypatch.setattr(weather_cli, "fetch_json", lambda _url, timeout=5.0: live_sample)
    payload, source = weather_cli.get_weather_data("https://api.open-meteo.com/v1/forecast")
    assert source == "live"
    assert payload["current"]["temperature_2m"] == 22.0


def test_extract_forecast_days_structures_daily_arrays_and_skips_nulls():
    payload = weather_cli.load_local_weather()
    days = weather_cli.extract_forecast_days(payload)
    assert len(days) == 3
    assert days[0] == {"date": "2027-06-11", "max_c": 27.4, "min_c": 17.8, "rain_chance": 60}

    with_null = {
        "daily": {
            "time": ["2027-06-11", "2027-06-12"],
            "temperature_2m_max": [27.0, None],
            "temperature_2m_min": [17.0, 18.0],
            "precipitation_probability_max": [40, 20],
        }
    }
    assert len(weather_cli.extract_forecast_days(with_null)) == 1


def test_format_weather_brief_renders_readable_output():
    payload = weather_cli.load_local_weather()
    text = weather_cli.format_weather_brief(payload, source="offline_fallback")
    assert "Jos, Nigeria (offline_fallback)" in text
    assert "24.5 C" in text
    assert "2027-06-11: 17.8 C to 27.4 C (rain chance 60%)" in text
