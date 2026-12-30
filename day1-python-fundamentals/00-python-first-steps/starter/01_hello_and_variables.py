"""Warmup 1 (Starter): Printing Text and Variables.

Run this file in your terminal:
    python3 day1-python-fundamentals/00-python-first-steps/starter/01_hello_and_variables.py
"""

# Example (already works):
workshop_city = "Jos"
print(f"Welcome to Python in {workshop_city}!")

# TODO 1: Change my_name to your own first name (keep the quotes).
my_name = ""

# TODO 2: Set days_of_workshop to the number 2 (no quotes for numbers).
days_of_workshop = 0

# TODO 3: Create an f-string greeting like: "Hi, I am Amina and I am coding in Jos!"
# Hint: f"Hi, I am {my_name} and I am coding in {workshop_city}!"
greeting = ""


if __name__ == "__main__":
    print("Your greeting:", greeting)
    if my_name.strip() and days_of_workshop == 2 and my_name in greeting and "Jos" in greeting:
        print("PASS! Great job. Move on to 02_strings_and_numbers.py")
    else:
        print("Almost there! Finish TODO 1, TODO 2, and TODO 3, then run this file again.")
