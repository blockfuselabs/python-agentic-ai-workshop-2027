"""Warmup 2 (Solution): Cleaning Strings and Simple Math."""

raw_email = "  AMINA@Example.COM  "
clean_email = raw_email.strip().lower()

raw_name = "  chidi okafor  "
clean_name = raw_name.strip().title()

hours_per_day = 6
total_days = 2
total_hours = hours_per_day * total_days


if __name__ == "__main__":
    print("clean_email:", repr(clean_email))
    print("clean_name:", repr(clean_name))
    print("total_hours:", total_hours)
    print("PASS! Awesome work. Move on to 03_if_and_loops.py")
