"""Module 0.2 (Starter): Strings and Arithmetic.

Run this file in your terminal:
    python3 day1-python-fundamentals/00-introduction-to-python/starter/02_strings_and_arithmetic.py
"""

# Working example:
raw_topic = "   python programming   "
clean_topic = raw_topic.strip().title()
print("Example:", clean_topic)  # Python Programming

# TODO 1: Remove surrounding whitespace and convert raw_email to lowercase.
raw_email = "  AMINA@Example.ORG  "
clean_email = raw_email

# TODO 2: Remove surrounding whitespace and convert raw_name to Title Case.
raw_name = "  sofia patel  "
clean_name = raw_name

# TODO 3: Compute total_hours by multiplying hours_per_day by total_days.
hours_per_day = 6
total_days = 2
total_hours = 0


if __name__ == "__main__":
    print("clean_email:", repr(clean_email))
    print("clean_name:", repr(clean_name))
    print("total_hours:", total_hours)
    if clean_email == "amina@example.org" and clean_name == "Sofia Patel" and total_hours == 12:
        print("Check passed. Continue to 03_conditionals_and_loops.py.")
    else:
        print("Check incomplete: review TODO 1, TODO 2, and TODO 3, then re-run.")
