"""Automated tests verifying all Module 0 beginner warmup reference solutions."""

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


def test_warmup_01_hello_and_variables():
    mod = _load("01_hello_and_variables.py")
    assert mod.days_of_workshop == 2
    assert mod.my_name in mod.greeting
    assert "Jos" in mod.greeting


def test_warmup_02_strings_and_numbers():
    mod = _load("02_strings_and_numbers.py")
    assert mod.clean_email == "amina@example.com"
    assert mod.clean_name == "Chidi Okafor"
    assert mod.total_hours == 12


def test_warmup_03_if_and_loops():
    mod = _load("03_if_and_loops.py")
    assert mod.result == "Pass"
    assert mod.total_cost == 4300


def test_warmup_04_lists_dicts_functions():
    mod = _load("04_lists_dicts_functions.py")
    assert mod.greet("  Grace  ") == "Hello, Grace!"
    assert mod.make_profile("  Grace  ", " Beginner ") == {"name": "Grace", "track": "Beginner"}
