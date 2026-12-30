"""Module 1.1 Reference Solution: Python Community Member Directory."""

from __future__ import annotations


def normalize_name(raw_name: str) -> str:
    """Clean extra spaces and return Title Case."""
    return " ".join(raw_name.split()).title()


def create_member(
    name: str,
    email: str,
    track: str,
    skills: list[str] | None = None,
) -> dict:
    """Build a normalized member dictionary."""
    cleaned_skills = sorted({s.strip().lower() for s in (skills or []) if s.strip()})
    return {
        "name": normalize_name(name),
        "email": email.strip().lower(),
        "track": track.strip(),
        "skills": cleaned_skills,
    }


def add_skill(member: dict, skill: str) -> dict:
    """Add a normalized skill to member['skills'] without duplicates."""
    normalized = skill.strip().lower()
    if normalized and normalized not in member["skills"]:
        member["skills"].append(normalized)
        member["skills"].sort()
    return member


def find_members_by_skill(members: list[dict], skill: str) -> list[dict]:
    """Return every member who has the given skill (case-insensitive)."""
    target = skill.strip().lower()
    if not target:
        return []
    return [member for member in members if target in member["skills"]]


def unique_skills(members: list[dict]) -> set[str]:
    """Return a set of all unique skills across every member."""
    all_skills: set[str] = set()
    for member in members:
        all_skills.update(member["skills"])
    return all_skills


def format_member_badge(member: dict) -> str:
    """Format a readable badge string for a workshop name tag."""
    skills_text = ", ".join(member["skills"]) if member["skills"] else "None yet"
    return f"{member['name']} ({member['track']}) | Skills: {skills_text}"


if __name__ == "__main__":
    sample = create_member("  amina   bello ", "Amina@Example.com ", "Beginner Track", ["Python", "git", "python"])
    add_skill(sample, "APIs")
    print(format_member_badge(sample))
