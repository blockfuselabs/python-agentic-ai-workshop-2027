"""Module 0.4 (Starter): Collections and Functions.

Run this file in your terminal:
    python3 day1-python-fundamentals/00-introduction-to-python/starter/04_collections_and_functions.py
"""

# Working example using a list and a dictionary:
skills = ["python", "git"]
skills.append("apis")
participant = {"name": "Amina", "track": "Fundamentals", "skills": skills}
print("Example participant:", participant["name"], "-", participant["track"])


# TODO 1: Return "Hello, <name>!" after removing leading and trailing whitespace.
def greet(name):
    # Hint: clean = name.strip()
    #       return f"Hello, {clean}!"
    return ""


# TODO 2: Return a dictionary with keys "name" and "track" (both stripped).
def make_profile(name, track):
    # Hint: return {"name": name.strip(), "track": track.strip()}
    return {}


if __name__ == "__main__":
    sample_greeting = greet("  Grace  ")
    sample_profile = make_profile("  Grace  ", " Fundamentals ")
    print("greet output:", sample_greeting)
    print("profile output:", sample_profile)
    if sample_greeting == "Hello, Grace!" and sample_profile == {"name": "Grace", "track": "Fundamentals"}:
        print("Check passed. You are ready to begin Module 1.1.")
    else:
        print("Check incomplete: finish greet() and make_profile(), then re-run.")
