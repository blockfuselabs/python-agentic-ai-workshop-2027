"""Module 0.2 (Solution): Strings and Arithmetic."""

raw_email = "  AMINA@Example.ORG  "
clean_email = raw_email.strip().lower()

raw_name = "  sofia patel  "
clean_name = raw_name.strip().title()

hours_per_day = 6
total_days = 2
total_hours = hours_per_day * total_days


if __name__ == "__main__":
    print("clean_email:", repr(clean_email))
    print("clean_name:", repr(clean_name))
    print("total_hours:", total_hours)
    print("Check passed. Continue to 03_conditionals_and_loops.py.")
