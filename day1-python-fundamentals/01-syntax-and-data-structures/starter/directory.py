"""Module 1.1 Starter: Python Community Member Directory.

New to Python? Complete day1-python-fundamentals/00-introduction-to-python/ first.

Quick hints for this lab:
  - Clean spaces:   " ".join(raw_name.split()).title()
  - Clean email:    email.strip().lower()
  - Unique sorted:  sorted(set(items))
  - Join list:      ", ".join(member["skills"])

Complete each TODO below, then run:
    WORKSHOP_MODE=starter pytest day1-python-fundamentals/01-syntax-and-data-structures
"""

from __future__ import annotations


def normalize_name(raw_name: str) -> str:
    """Clean extra spaces and return Title Case.

    Example:
        normalize_name("  amina   bello ") -> "Amina Bello"
    """
    # TODO: Split on whitespace, rejoin with a single space, and convert to title case.
    raise NotImplementedError("Complete normalize_name")


def create_member(
    name: str,
    email: str,
    track: str,
    skills: list[str] | None = None,
) -> dict:
    """Build a normalized member dictionary.

    Expected keys:
        - "name": normalized full name
        - "email": stripped lowercase email
        - "track": stripped track label
        - "skills": sorted list of unique lowercase non-empty skills
    """
    # TODO: Build and return the member dictionary.
    raise NotImplementedError("Complete create_member")


def add_skill(member: dict, skill: str) -> dict:
    """Add a normalized skill to member['skills'] without duplicates."""
    # TODO: Normalize skill, ignore empty strings, avoid duplicates, keep sorted.
    raise NotImplementedError("Complete add_skill")


def find_members_by_skill(members: list[dict], skill: str) -> list[dict]:
    """Return every member who has the given skill (case-insensitive)."""
    # TODO: Normalize target skill and filter the members list.
    raise NotImplementedError("Complete find_members_by_skill")


def unique_skills(members: list[dict]) -> set[str]:
    """Return a set of all unique skills across every member."""
    # TODO: Collect every skill across members into a set.
    raise NotImplementedError("Complete unique_skills")


def format_member_badge(member: dict) -> str:
    """Format a readable badge string for a workshop name tag.

    Example:
        "Amina Bello (Beginner Track) | Skills: git, python"
        "Chidi Okafor (Beginner Track) | Skills: None yet"
    """
    # TODO: Format using an f-string.
    raise NotImplementedError("Complete format_member_badge")


if __name__ == "__main__":
    sample = create_member("  amina   bello ", "Amina@Example.com ", "Beginner Track", ["Python", "git", "python"])
    add_skill(sample, "APIs")
    print(format_member_badge(sample))
