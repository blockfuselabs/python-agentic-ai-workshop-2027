"""Automated tests for Module 1.3: Error Handling & Debugging."""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path


def _load_module():
    mode = os.environ.get("WORKSHOP_MODE", "solution").strip().lower()
    folder = "starter" if mode == "starter" else "solution"
    module_path = Path(__file__).resolve().parents[1] / folder / "buggy_grades.py"
    spec = importlib.util.spec_from_file_location("buggy_grades_mod", module_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


grades = _load_module()


def test_parse_score_handles_valid_and_invalid_values():
    assert grades.parse_score("85") == 85.0
    assert grades.parse_score(0) == 0.0
    assert grades.parse_score(100) == 100.0
    assert grades.parse_score("N/A") is None
    assert grades.parse_score(None) is None
    assert grades.parse_score(-5) is None
    assert grades.parse_score(105) is None


def test_average_score_handles_empty_list():
    assert grades.average_score([]) == 0.0
    assert grades.average_score([80.0, 90.0, 95.0]) == 88.33


def test_letter_grade_exact_boundaries():
    assert grades.letter_grade(90) == "A"
    assert grades.letter_grade(80) == "B"
    assert grades.letter_grade(70) == "C"
    assert grades.letter_grade(60) == "D"
    assert grades.letter_grade(59.9) == "F"


def test_summarize_student_tolerates_missing_scores_and_bad_entries():
    missing = grades.summarize_student({"name": "Grace Dung"})
    assert missing == {"name": "Grace Dung", "valid_count": 0, "average": 0.0, "grade": "F"}

    mixed = grades.summarize_student({"name": " Amina Bello ", "scores": ["90", "N/A", "150", "80"]})
    assert mixed == {"name": "Amina Bello", "valid_count": 2, "average": 85.0, "grade": "B"}


def test_parse_grade_lines_skips_blank_and_unnamed_rows():
    lines = [
        "Amina Bello, 90, 90, bad",
        "   ",
        ", 80, 90",
        "Chidi Okafor, 70, 80",
    ]
    result = grades.parse_grade_lines(lines)
    assert len(result) == 2
    assert result[0]["name"] == "Amina Bello"
    assert result[0]["grade"] == "A"
    assert result[1]["name"] == "Chidi Okafor"
    assert result[1]["average"] == 75.0
