"""Module 1.4 Starter: Weather Briefing CLI (JSON & HTTP APIs).

Complete each TODO below, then run:
    WORKSHOP_MODE=starter pytest day1-python-fundamentals/04-working-with-apis
"""

from __future__ import annotations

from http.client import HTTPException
import json
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

SAMPLE_PATH = Path(__file__).resolve().parents[1] / "sample_data" / "weather_sample.json"
DEFAULT_API_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=9.8965&longitude=8.8583"
    "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    "&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max"
    "&timezone=Africa%2FLagos"
)


def load_local_weather(path: Path = SAMPLE_PATH) -> dict:
    """Read and parse JSON weather data from disk."""
    # TODO: Open path with UTF-8 encoding and return json.loads(content).
    raise NotImplementedError("Complete load_local_weather")


def fetch_json(url: str, timeout: float = 5.0) -> dict:
    """Fetch a JSON object from an HTTP or HTTPS endpoint."""
    # TODO: Validate urlparse(url).scheme is "http" or "https" (raise ValueError otherwise),
    # create a Request with a User-Agent header, open with timeout, and parse JSON dict.
    raise NotImplementedError("Complete fetch_json")


def get_weather_data(
    url: str | None = None,
    fallback_path: Path = SAMPLE_PATH,
) -> tuple[dict, str]:
    """Fetch live weather JSON or gracefully fall back to local sample data.

    Returns:
        (payload_dict, "live") or (payload_dict, "offline_fallback")
    """
    # TODO: Call fetch_json(url) when url is provided; catch network/decode errors and fall back.
    raise NotImplementedError("Complete get_weather_data")


def extract_forecast_days(payload: dict) -> list[dict]:
    """Convert parallel daily arrays into a list of daily forecast dicts."""
    # TODO: Read payload.get("daily", {}) and zip dates, max_c, min_c, rain_chance.
    raise NotImplementedError("Complete extract_forecast_days")


def format_weather_brief(payload: dict, source: str = "live") -> str:
    """Format a multi-line weather briefing for workshop participants."""
    # TODO: Format city, source, current metrics, and daily forecast lines.
    raise NotImplementedError("Complete format_weather_brief")


if __name__ == "__main__":
    data, mode = get_weather_data(url=None)
    print(format_weather_brief(data, source=mode))
