"""Automated tests for Module 1.1: Python Syntax & Data Structures."""

from __future__ import annotations

import importlib.util
import os
from pathlib import Path


def _load_module():
    mode = os.environ.get("WORKSHOP_MODE", "solution").strip().lower()
    folder = "starter" if mode == "starter" else "solution"
    module_path = Path(__file__).resolve().parents[1] / folder / "directory.py"
    spec = importlib.util.spec_from_file_location("directory_mod", module_path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


directory = _load_module()


def test_normalize_name_cleans_whitespace_and_case():
    assert directory.normalize_name("  amina   bello ") == "Amina Bello"
    assert directory.normalize_name("CHIDI okafor") == "Chidi Okafor"


def test_create_member_normalizes_fields_and_deduplicates_skills():
    member = directory.create_member(
        "  zainab   musa ",
        " Zainab@Blockfuse.NG ",
        " Beginner Track ",
        ["Python", " git ", "python", "", "  "],
    )
    assert member == {
        "name": "Zainab Musa",
        "email": "zainab@blockfuse.ng",
        "track": "Beginner Track",
        "skills": ["git", "python"],
    }


def test_add_skill_keeps_list_unique_and_sorted():
    member = directory.create_member("Tunde Ade", "tunde@example.com", "Builder Track", ["python"])
    directory.add_skill(member, "APIs")
    directory.add_skill(member, "apis")
    directory.add_skill(member, "   ")
    assert member["skills"] == ["apis", "python"]


def test_find_members_by_skill_is_case_insensitive():
    members = [
        directory.create_member("Amina Bello", "a@example.com", "Track A", ["python", "git"]),
        directory.create_member("David Gyang", "d@example.com", "Track B", ["sql", "git"]),
    ]
    python_devs = directory.find_members_by_skill(members, "PYTHON")
    assert [m["name"] for m in python_devs] == ["Amina Bello"]
    assert len(directory.find_members_by_skill(members, "git")) == 2
    assert directory.find_members_by_skill(members, "") == []


def test_unique_skills_collects_across_directory():
    members = [
        directory.create_member("Amina Bello", "a@example.com", "Track A", ["python", "git"]),
        directory.create_member("Grace Dung", "g@example.com", "Track A", ["python", "pytest"]),
    ]
    assert directory.unique_skills(members) == {"python", "git", "pytest"}


def test_format_member_badge_handles_populated_and_empty_skills():
    with_skills = directory.create_member("Amina Bello", "a@example.com", "Beginner Track", ["python", "git"])
    no_skills = directory.create_member("Chidi Okafor", "c@example.com", "Beginner Track")
    assert directory.format_member_badge(with_skills) == "Amina Bello (Beginner Track) | Skills: git, python"
    assert directory.format_member_badge(no_skills) == "Chidi Okafor (Beginner Track) | Skills: None yet"
