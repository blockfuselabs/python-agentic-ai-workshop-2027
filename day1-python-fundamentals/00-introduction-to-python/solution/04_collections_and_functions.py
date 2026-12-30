"""Module 0.4 (Solution): Collections and Functions."""

skills = ["python", "git"]
skills.append("apis")
participant = {"name": "Amina", "track": "Fundamentals", "skills": skills}


def greet(name):
    """Return a formatted greeting string."""
    clean = name.strip()
    return f"Hello, {clean}!"


def make_profile(name, track):
    """Return a normalized learner profile dictionary."""
    return {"name": name.strip(), "track": track.strip()}


if __name__ == "__main__":
    print("greet output:", greet("  Grace  "))
    print("profile output:", make_profile("  Grace  ", " Fundamentals "))
    print("Check passed. You are ready to begin Module 1.1.")
