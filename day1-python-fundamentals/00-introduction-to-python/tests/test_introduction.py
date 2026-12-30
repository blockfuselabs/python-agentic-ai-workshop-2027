"""Automated tests verifying Module 0 reference solutions."""

from __future__ import annotations

import importlib.util
from pathlib import Path

SOLUTION_DIR = Path(__file__).resolve().parents[1] / "solution"


def _load(filename: str):
    spec = importlib.util.spec_from_file_location(filename.replace(".py", ""), SOLUTION_DIR / filename)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_01_variables_and_output():
    mod = _load("01_variables_and_output.py")
    assert mod.workshop_days == 2
    assert mod.participant_name in mod.introduction
    assert "Python" in mod.introduction


def test_02_strings_and_arithmetic():
    mod = _load("02_strings_and_arithmetic.py")
    assert mod.clean_email == "amina@example.org"
    assert mod.clean_name == "Sofia Patel"
    assert mod.total_hours == 12


def test_03_conditionals_and_loops():
    mod = _load("03_conditionals_and_loops.py")
    assert mod.status == "Pass"
    assert mod.total_cost == 80


def test_04_collections_and_functions():
    mod = _load("04_collections_and_functions.py")
    assert mod.greet("  Grace  ") == "Hello, Grace!"
    assert mod.make_profile("  Grace  ", " Fundamentals ") == {"name": "Grace", "track": "Fundamentals"}
