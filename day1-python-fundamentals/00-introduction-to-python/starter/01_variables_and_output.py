"""Module 0.1 (Starter): Variables and Formatted Output.

Run this file in your terminal:
    python3 day1-python-fundamentals/00-introduction-to-python/starter/01_variables_and_output.py
"""

# Working example:
language = "Python"
print(f"Welcome to {language} programming.")

# TODO 1: Assign your first name to participant_name (inside quotes).
participant_name = ""

# TODO 2: Assign the integer 2 to workshop_days (without quotes).
workshop_days = 0

# TODO 3: Build an f-string introduction containing participant_name and language.
# Example: "Hello, I am Amina and I am learning Python."
introduction = ""


if __name__ == "__main__":
    print("Introduction:", introduction)
    if (
        participant_name.strip()
        and workshop_days == 2
        and participant_name in introduction
        and "Python" in introduction
    ):
        print("Check passed. Continue to 02_strings_and_arithmetic.py.")
    else:
        print("Check incomplete: finish TODO 1, TODO 2, and TODO 3, then re-run.")
