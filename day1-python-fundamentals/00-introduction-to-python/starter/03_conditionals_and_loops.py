"""Module 0.3 (Starter): Conditionals and Loops.

Run this file in your terminal:
    python3 day1-python-fundamentals/00-introduction-to-python/starter/03_conditionals_and_loops.py
"""

# Working example:
temperature_c = 22
if temperature_c < 18:
    print("Example: Cool conditions.")
else:
    print("Example: Mild conditions.")

# TODO 1: Set status to "Pass" if score >= 60, otherwise "Review".
score = 75
status = ""
# Hint:
# if score >= 60:
#     status = "Pass"
# else:
#     status = "Review"

# TODO 2: Use a for loop to sum all values in items into total_cost.
items = [15, 25, 40]
total_cost = 0
# Hint:
# for amount in items:
#     total_cost = total_cost + amount


if __name__ == "__main__":
    print("status:", status)
    print("total_cost:", total_cost)
    if status == "Pass" and total_cost == 80:
        print("Check passed. Continue to 04_collections_and_functions.py.")
    else:
        print("Check incomplete: review TODO 1 and TODO 2, then re-run.")
