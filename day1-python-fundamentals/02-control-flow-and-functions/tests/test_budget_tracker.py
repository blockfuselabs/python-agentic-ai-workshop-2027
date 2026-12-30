"""Automated tests for Module 1.2: Control Flow & Functions."""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path
import pytest


def _load_module():
    mode = os.environ.get("WORKSHOP_MODE", "solution").strip().lower()
    folder = "starter" if mode == "starter" else "solution"
    module_path = Path(__file__).resolve().parents[1] / folder / "budget_tracker.py"
    spec = importlib.util.spec_from_file_location("budget_tracker_mod", module_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tracker = _load_module()


def test_add_expense_validates_and_normalizes():
    items: list[dict] = []
    record = tracker.add_expense(items, " Food ", 2500, " Rice and stew ")
    assert record == {"category": "food", "amount": 2500.0, "note": "Rice and stew"}
    assert len(items) == 1

    with pytest.raises(ValueError):
        tracker.add_expense(items, "food", 0)
    with pytest.raises(ValueError):
        tracker.add_expense(items, "food", -100)
    with pytest.raises(ValueError):
        tracker.add_expense(items, "   ", 500)


def test_total_spent_and_category_totals():
    items: list[dict] = []
    tracker.add_expense(items, "food", 1500)
    tracker.add_expense(items, "food", 2000.5)
    tracker.add_expense(items, "transport", 800)

    assert tracker.total_spent(items) == 4300.5
    assert tracker.totals_by_category(items) == {"food": 3500.5, "transport": 800.0}


def test_budget_status_thresholds():
    assert tracker.budget_status(5000, 10000) == "on_track"
    assert tracker.budget_status(8000, 10000) == "warning"
    assert tracker.budget_status(10000, 10000) == "warning"
    assert tracker.budget_status(10001, 10000) == "over_budget"

    with pytest.raises(ValueError):
        tracker.budget_status(100, 0)


def test_largest_expense_handles_empty_and_non_empty():
    assert tracker.largest_expense([]) is None
    items: list[dict] = []
    tracker.add_expense(items, "transport", 700)
    tracker.add_expense(items, "data", 3500)
    tracker.add_expense(items, "food", 1800)
    assert tracker.largest_expense(items)["category"] == "data"


def test_format_summary_contains_key_sections():
    items: list[dict] = []
    tracker.add_expense(items, "data", 20.0)
    tracker.add_expense(items, "food", 30.0)
    report = tracker.format_summary(items, weekly_limit=100.0, currency="USD")
    assert "USD 50.00" in report
    assert "Status: on_track" in report
    assert "- data: USD 20.00" in report
    assert "- food: USD 30.00" in report

    ngn_report = tracker.format_summary(items, weekly_limit=100.0, currency="NGN")
    assert "NGN 50.00" in ngn_report
