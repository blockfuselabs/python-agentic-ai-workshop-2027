# Module 1.4: Working with JSON & HTTP APIs

- **Duration:** 90 minutes (25 min instructor walkthrough + 65 min hands-on coding)
- **Prerequisite:** Modules 1.1 to 1.3

## Learning Objectives

By the end of this module, you will be able to:

1. Parse nested JSON payloads safely in Python using the `json` module.
2. Call HTTP JSON endpoints using Python's built-in `urllib.request` with timeouts and error handling.
3. Build resilient software that gracefully falls back to local sample data when internet access is unavailable.

## Scenario: Weather Briefing CLI

You are building a reusable Python weather briefing CLI that reads Open-Meteo style JSON payloads, extracts current conditions and multi-day forecasts, and automatically falls back to [`sample_data/weather_sample.json`](sample_data/weather_sample.json) when offline. Any community hosting this workshop can swap the latitude, longitude, or local sample file for its own city.

## Your Tasks

Open [`starter/weather_cli.py`](starter/weather_cli.py) and complete the five functions marked with `TODO`:

1. `load_local_weather(path: Path = SAMPLE_PATH) -> dict`: Read and parse a UTF-8 JSON file into a Python dictionary.
2. `fetch_json(url: str, timeout: float = 5.0) -> dict`: Fetch JSON from an HTTP URL using `urllib.request.urlopen` with the given timeout and decode it with `json.loads`.
3. `get_weather_data(url: str | None = None, fallback_path: Path = SAMPLE_PATH) -> tuple[dict, str]`: Try `fetch_json(url)` when `url` is provided; if `url` is `None` or any network/JSON error occurs, load from `fallback_path`. Return `(payload, "live")` or `(payload, "offline_fallback")`.
4. `extract_forecast_days(payload: dict) -> list[dict]`: Zip the `daily` arrays (`time`, `temperature_2m_max`, `temperature_2m_min`, `precipitation_probability_max`) into a list of clean dictionaries: `{"date": ..., "max_c": ..., "min_c": ..., "rain_chance": ...}`.
5. `format_weather_brief(payload: dict, source: str = "live") -> str`: Return a readable multi-line briefing showing the city (default `"Unknown City"`), data source, current temperature, humidity, wind speed, and each forecast day.

## Check Your Work

```bash
WORKSHOP_MODE=starter pytest day1-python-fundamentals/04-working-with-apis
```

Run the CLI locally (offline mode by default):

```bash
python3 day1-python-fundamentals/04-working-with-apis/starter/weather_cli.py
```

## Stretch Goal

Add a `recommend_outfit(current_temp_c: float, rain_chance: int) -> str` function that suggests an umbrella when `rain_chance >= 50` and a light jacket when `current_temp_c < 20`.
