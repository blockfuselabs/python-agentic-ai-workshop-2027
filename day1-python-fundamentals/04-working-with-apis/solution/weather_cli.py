"""Module 1.4 Reference Solution: Weather Briefing CLI (JSON & HTTP APIs)."""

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
    return json.loads(path.read_text(encoding="utf-8"))


def fetch_json(url: str, timeout: float = 5.0) -> dict:
    """Fetch a JSON object from an HTTP or HTTPS endpoint."""
    parsed_url = urlparse(url)
    if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
        raise ValueError("URL must use http:// or https://")
    request = Request(url, headers={"User-Agent": "BlockfuseLabs-PythonWorkshop/2027"})
    with urlopen(request, timeout=timeout) as response:
        raw = response.read().decode("utf-8")
    parsed = json.loads(raw)
    if not isinstance(parsed, dict):
        raise ValueError("Expected JSON object response")
    return parsed


def get_weather_data(
    url: str | None = None,
    fallback_path: Path = SAMPLE_PATH,
) -> tuple[dict, str]:
    """Fetch live weather JSON or gracefully fall back to local sample data."""
    if url:
        try:
            return fetch_json(url), "live"
        except (URLError, HTTPException, TimeoutError, ValueError, OSError):
            pass
    return load_local_weather(fallback_path), "offline_fallback"


def extract_forecast_days(payload: dict) -> list[dict]:
    """Convert parallel daily arrays into a list of daily forecast dicts."""
    daily = payload.get("daily", {})
    dates = daily.get("time", [])
    highs = daily.get("temperature_2m_max", [])
    lows = daily.get("temperature_2m_min", [])
    rain = daily.get("precipitation_probability_max", [])

    days: list[dict] = []
    for day, max_c, min_c, rain_chance in zip(dates, highs, lows, rain):
        if None in (day, max_c, min_c, rain_chance):
            continue
        days.append(
            {
                "date": str(day),
                "max_c": float(max_c),
                "min_c": float(min_c),
                "rain_chance": int(rain_chance),
            }
        )
    return days


def format_weather_brief(payload: dict, source: str = "live") -> str:
    """Format a multi-line weather briefing for workshop participants."""
    city = payload.get("city", "Unknown City")
    current = payload.get("current", {})
    temp = current.get("temperature_2m", "N/A")
    humidity = current.get("relative_humidity_2m", "N/A")
    wind = current.get("wind_speed_10m", "N/A")

    lines = [
        f"Weather Briefing: {city} ({source})",
        f"Now: {temp} C | Humidity: {humidity}% | Wind: {wind} km/h",
        "Forecast:",
    ]
    for day in extract_forecast_days(payload):
        lines.append(
            f"  - {day['date']}: {day['min_c']:.1f} C to {day['max_c']:.1f} C "
            f"(rain chance {day['rain_chance']}%)"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    data, mode = get_weather_data(url=None)
    print(format_weather_brief(data, source=mode))
