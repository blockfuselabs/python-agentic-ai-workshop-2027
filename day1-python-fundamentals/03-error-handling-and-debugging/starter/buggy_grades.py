"""Module 1.3 Starter: Intentional Bugs to Debug and Fix.

Run the tests first to read the real Python tracebacks:
    WORKSHOP_MODE=starter pytest day1-python-fundamentals/03-error-handling-and-debugging

Then fix all 5 bugs marked below until every test passes.
"""

from __future__ import annotations


def parse_score(raw_value: object) -> float | None:
    """Parse a score into a float between 0 and 100 inclusive, or return None."""
    # BUG 1: Crashes with ValueError/TypeError on bad input and does not check 0..100 bounds.
    return float(raw_value)  # type: ignore[arg-type]


def average_score(scores: list[float]) -> float:
    """Return the mean of scores rounded to 2 decimals, or 0.0 if empty."""
    # BUG 2: Crashes with ZeroDivisionError when scores is empty.
    return round(sum(scores) / len(scores), 2)


def letter_grade(score: float) -> str:
    """Convert numeric score (0-100) into a letter grade A-F."""
    # BUG 3: Uses strict > instead of >= on boundary thresholds (90, 80, 70, 60).
    if score > 90:
        return "A"
    if score > 80:
        return "B"
    if score > 70:
        return "C"
    if score > 60:
        return "D"
    return "F"


def summarize_student(record: dict) -> dict:
    """Summarize one student's scores safely."""
    # BUG 4: Crashes with KeyError if 'scores' is missing and keeps None values.
    raw_scores = record["scores"]
    valid = [parse_score(value) for value in raw_scores]
    avg = average_score(valid)  # type: ignore[arg-type]
    return {
        "name": str(record.get("name", "Unknown")).strip(),
        "valid_count": len(valid),
        "average": avg,
        "grade": letter_grade(avg),
    }


def parse_grade_lines(lines: list[str]) -> list[dict]:
    """Parse CSV lines formatted as 'Name,score1,score2,...'."""
    # BUG 5: Does not skip empty lines or lines without a student name.
    summaries = []
    for line in lines:
        parts = [part.strip() for part in line.split(",")]
        name = parts[0]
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
