"""Shared pytest configuration for cross-platform workshop testing.

Allows learners on Windows PowerShell, macOS, and Linux to test starter files
without setting persistent shell environment variables:

    pytest --starter day1-python-fundamentals/01-syntax-and-data-structures
"""

from __future__ import annotations

import os


def pytest_addoption(parser):
    parser.addoption(
        "--starter",
        action="store_true",
        default=False,
        help="Run workshop tests against starter/ files instead of solution/ files.",
    )


def pytest_configure(config):
    if config.getoption("--starter"):
        os.environ["WORKSHOP_MODE"] = "starter"
