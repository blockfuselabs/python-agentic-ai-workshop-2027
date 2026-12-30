"""Module 0.3 (Solution): Conditionals and Loops."""

score = 75
if score >= 60:
    status = "Pass"
else:
    status = "Review"

items = [15, 25, 40]
total_cost = 0
for amount in items:
    total_cost = total_cost + amount


if __name__ == "__main__":
    print("status:", status)
    print("total_cost:", total_cost)
    print("Check passed. Continue to 04_collections_and_functions.py.")
