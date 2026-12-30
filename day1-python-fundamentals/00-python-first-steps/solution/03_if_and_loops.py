"""Warmup 3 (Solution): Making Decisions (if/else) and Loops (for)."""

score = 75
if score >= 60:
    result = "Pass"
else:
    result = "Try Again"

expenses = [1500, 800, 2000]
total_cost = 0
for amount in expenses:
    total_cost = total_cost + amount


if __name__ == "__main__":
    print("result:", result)
    print("total_cost:", total_cost)
    print("PASS! You just used if/else and a for loop. Next: 04_lists_dicts_functions.py")
