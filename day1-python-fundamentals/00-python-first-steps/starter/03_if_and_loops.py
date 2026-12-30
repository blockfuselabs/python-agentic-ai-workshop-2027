"""Warmup 3 (Starter): Making Decisions (if/else) and Loops (for).

Run this file in your terminal:
    python3 day1-python-fundamentals/00-python-first-steps/starter/03_if_and_loops.py
"""

# Example (already works):
temperature_c = 24
if temperature_c < 20:
    print("Example: Bring a jacket.")
else:
    print("Example: Mild weather in Jos.")

# TODO 1: Set result to "Pass" if score is 60 or higher, otherwise "Try Again".
score = 75
result = ""
# Hint:
# if score >= 60:
#     result = "Pass"
# else:
#     result = "Try Again"

# TODO 2: Use a for loop to add up all numbers in expenses into total_cost.
expenses = [1500, 800, 2000]
total_cost = 0
# Hint:
# for amount in expenses:
#     total_cost = total_cost + amount


if __name__ == "__main__":
    print("result:", result)
    print("total_cost:", total_cost)
    if result == "Pass" and total_cost == 4300:
        print("PASS! You just used if/else and a for loop. Next: 04_lists_dicts_functions.py")
    else:
        print("Not quite yet! Complete TODO 1 and TODO 2, then run again.")
