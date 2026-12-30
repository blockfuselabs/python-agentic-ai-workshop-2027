"""Warmup 4 (Solution): Lists, Dictionaries, and Your First Function."""

skills = ["python", "git"]
skills.append("apis")
learner = {"name": "Amina", "city": "Jos", "skills": skills}


def greet(name):
    """Return a clean greeting string."""
    clean = name.strip()
    return f"Hello, {clean}!"


def make_profile(name, track):
    """Return a simple learner profile dictionary."""
    return {"name": name.strip(), "track": track.strip()}


if __name__ == "__main__":
    print("greet output:", greet("  Grace  "))
    print("profile output:", make_profile("  Grace  ", " Beginner "))
    print("PASS! You are 100% ready for Module 1.1!")
