"""Warmup 2 (Starter): Cleaning Strings and Simple Math.

Run this file in your terminal:
    python3 day1-python-fundamentals/00-python-first-steps/starter/02_strings_and_numbers.py
"""

# Example (already works):
messy_city = "   jos, nigeria   "
clean_city = messy_city.strip().title()
print("Example:", clean_city)  # Prints: Jos, Nigeria

# TODO 1: Clean raw_email so it has no extra spaces and is all lowercase.
# Hint: use .strip() and .lower()
raw_email = "  AMINA@Example.COM  "
clean_email = raw_email

# TODO 2: Clean raw_name so it has no outer spaces and uses Title Case.
# Hint: use .strip() and .title()
raw_name = "  chidi okafor  "
clean_name = raw_name

# TODO 3: Compute total_hours by multiplying hours_per_day by total_days.
hours_per_day = 6
total_days = 2
total_hours = 0


if __name__ == "__main__":
    print("clean_email:", repr(clean_email))
    print("clean_name:", repr(clean_name))
    print("total_hours:", total_hours)
    if clean_email == "amina@example.com" and clean_name == "Chidi Okafor" and total_hours == 12:
        print("PASS! Awesome work. Move on to 03_if_and_loops.py")
    else:
        print("Keep going! Check TODO 1, TODO 2, and TODO 3, then run again.")
