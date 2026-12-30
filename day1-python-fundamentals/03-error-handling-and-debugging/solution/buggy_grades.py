"""Module 1.3 Reference Solution: Fixed Workshop Assessment Grader."""

from __future__ import annotations

import math


def parse_score(raw_value: object) -> float | None:
    """Parse a score into a float between 0 and 100 inclusive, or return None."""
    if isinstance(raw_value, bool) or raw_value is None:
        return None
    try:
        numeric = float(str(raw_value).strip())
    except (ValueError, TypeError):
        return None
    if not math.isfinite(numeric) or numeric < 0.0 or numeric > 100.0:
        return None
    return numeric


def average_score(scores: list[float]) -> float:
    """Return the mean of scores rounded to 2 decimals, or 0.0 if empty."""
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 2)


def letter_grade(score: float) -> str:
    """Convert numeric score (0-100) into a letter grade A-F."""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def summarize_student(record: dict) -> dict:
    """Summarize one student's scores safely."""
    raw_scores = record.get("scores", [])
    valid = [score for value in raw_scores if (score := parse_score(value)) is not None]
    avg = average_score(valid)
    name = str(record.get("name", "Unknown")).strip() or "Unknown"
    return {
        "name": name,
        "valid_count": len(valid),
        "average": avg,
        "grade": letter_grade(avg),
    }


def parse_grade_lines(lines: list[str]) -> list[dict]:
    """Parse CSV lines formatted as 'Name,score1,score2,...'."""
    summaries: list[dict] = []
    for line in lines:
        cleaned = line.strip()
        if not cleaned:
            continue
        parts = [part.strip() for part in cleaned.split(",")]
        name = parts[0]
        if not name:
            continue
        raw_scores = parts[1:]
        summaries.append(summarize_student({"name": name, "scores": raw_scores}))
    return summaries


if __name__ == "__main__":
    sample_lines = [
        "Amina Bello, 90, 85, N/A, 95",
        "",
        "Chidi Okafor, 70, 80, 110",
    ]
    for item in parse_grade_lines(sample_lines):
        print(item)
