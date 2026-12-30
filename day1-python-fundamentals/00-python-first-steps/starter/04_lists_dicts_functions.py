"""Warmup 4 (Starter): Lists, Dictionaries, and Your First Function.

Run this file in your terminal:
    python3 day1-python-fundamentals/00-python-first-steps/starter/04_lists_dicts_functions.py
"""

# Example list and dictionary (already works):
skills = ["python", "git"]
skills.append("apis")
learner = {"name": "Amina", "city": "Jos", "skills": skills}
print("Example learner:", learner["name"], "from", learner["city"])


# TODO 1: Complete this function so it returns "Hello, <name>!" after stripping extra spaces.
def greet(name):
    # Hint: clean = name.strip()
    #       return f"Hello, {clean}!"
    return ""


# TODO 2: Complete this function so it returns a dictionary with keys "name" and "track".
def make_profile(name, track):
    # Hint: return {"name": name.strip(), "track": track.strip()}
    return {}


if __name__ == "__main__":
    sample_greeting = greet("  Grace  ")
    sample_profile = make_profile("  Grace  ", " Beginner ")
    print("greet output:", sample_greeting)
    print("profile output:", sample_profile)
    if sample_greeting == "Hello, Grace!" and sample_profile == {"name": "Grace", "track": "Beginner"}:
        print("PASS! You are 100% ready for Module 1.1!")
    else:
        print("Almost done! Complete greet() and make_profile(), then run again.")
