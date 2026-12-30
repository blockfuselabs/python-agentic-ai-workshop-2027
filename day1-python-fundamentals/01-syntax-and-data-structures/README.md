# Module 1.1: Syntax, Strings & Core Data Structures

- **Duration:** 60 minutes (following the 30-minute [Module 0: Introduction to Python](../00-introduction-to-python) inside the first 90-minute morning session)
- **Prerequisite:** Complete [Module 0: Introduction to Python](../00-introduction-to-python) if you have no prior Python experience.

> **New to Python?** Start with [`00-introduction-to-python/`](../00-introduction-to-python) first to practice variables, strings, conditionals, loops, and basic functions before moving into automated `pytest` labs. Learners already familiar with Python basics can start directly below.

## Learning Objectives

By the end of this module, you will be able to:

1. Clean and format text using Python string methods and f-strings.
2. Model structured records with dictionaries (`dict`) and collections with lists (`list`).
3. Deduplicate and query tags using sets (`set`).
4. Verify your own functions using `pytest`.

## Scenario: Python Community Member Directory

You are building a member directory for a local Python user group or study cohort. Each member record stores a cleaned full name, email address, learning track, and a sorted list of unique skills.

## Your Tasks

Open [`starter/directory.py`](starter/directory.py) and complete the six functions marked with `TODO`:

1. `normalize_name(raw_name: str) -> str`: Strip extra whitespace, collapse repeated spaces, and return Title Case (for example, `"  amina   bello "` becomes `"Amina Bello"`).
2. `create_member(name: str, email: str, track: str, skills: list[str] | None = None) -> dict`: Return a dictionary with keys `"name"`, `"email"` (lowercased and stripped), `"track"` (stripped), and `"skills"` (sorted list of unique lowercase skill strings, skipping empty entries).
3. `add_skill(member: dict, skill: str) -> dict`: Add a normalized lowercase skill to `member["skills"]` without duplicates, keep the list sorted, and return `member`.
4. `find_members_by_skill(members: list[dict], skill: str) -> list[dict]`: Return all members who have the requested skill (case-insensitive).
5. `unique_skills(members: list[dict]) -> set[str]`: Return the set of all unique skills across every member in the directory.
6. `format_member_badge(member: dict) -> str`: Return a clean one-line badge string, such as `"Amina Bello (Beginner Track) | Skills: git, python"` (or `"None yet"` when skills are empty).

## Check Your Work

Run the automated test suite against your starter code:

```bash
WORKSHOP_MODE=starter pytest day1-python-fundamentals/01-syntax-and-data-structures
```

Try running your file directly to see the interactive sample output:

```bash
python3 day1-python-fundamentals/01-syntax-and-data-structures/starter/directory.py
```

Stuck on a step? Ask a mentor or compare your work with [`solution/directory.py`](solution/directory.py).

## Stretch Goal

Add a function `count_by_track(members: list[dict]) -> dict[str, int]` that returns how many members belong to each learning track.
