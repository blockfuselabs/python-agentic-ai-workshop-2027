# Module 1.2: Control Flow & Functions

- **Duration:** 90 minutes (20 min instructor walkthrough + 70 min hands-on coding)
- **Prerequisite:** Module 1.1

## Learning Objectives

By the end of this module, you will be able to:

1. Structure reusable Python functions with clear parameters and return types.
2. Use conditionals (`if` / `elif` / `else`) and `for` loops to aggregate and classify data.
3. Separate core business logic from interactive CLI input/output so your code stays easy to test.

## Scenario: Weekly Expense & Budget Tracker

You are building a lightweight weekly expense tracker that supports any currency code (defaulting to `USD`, and configurable to `NGN`, `EUR`, `KES`, `INR`, or any local currency). Users record expenses by category (`food`, `transport`, `data`, `books`), evaluate spending against their weekly limit, and generate a structured summary report.

## Your Tasks

Open [`starter/budget_tracker.py`](starter/budget_tracker.py) and implement the six functions marked with `TODO`:

1. `add_expense(expenses: list[dict], category: str, amount: float, note: str = "") -> dict`: Validate that `amount > 0` (raise `ValueError` otherwise), normalize `category` to stripped lowercase, append a dictionary `{"category": ..., "amount": round(float(amount), 2), "note": note.strip()}` to `expenses`, and return the created record.
2. `total_spent(expenses: list[dict]) -> float`: Return the rounded sum (2 decimal places) of all expense amounts.
3. `totals_by_category(expenses: list[dict]) -> dict[str, float]`: Return a dictionary mapping each category to its rounded total spend.
4. `budget_status(spent: float, weekly_limit: float) -> str`:
   - Raise `ValueError` if `weekly_limit <= 0`.
   - Return `"over_budget"` when `spent > weekly_limit`.
   - Return `"warning"` when `spent >= 0.8 * weekly_limit`.
   - Return `"on_track"` otherwise.
5. `largest_expense(expenses: list[dict]) -> dict | None`: Return the single expense with the highest `"amount"`, or `None` if `expenses` is empty.
6. `format_summary(expenses: list[dict], weekly_limit: float, currency: str = "USD") -> str`: Return a multi-line readable report showing total spent, weekly limit, remaining balance, status, and each category sorted alphabetically formatted with the selected `currency` code.

## Check Your Work

```bash
WORKSHOP_MODE=starter pytest day1-python-fundamentals/02-control-flow-and-functions
```

Run the interactive demo:

```bash
python3 day1-python-fundamentals/02-control-flow-and-functions/starter/budget_tracker.py
```

## Stretch Goal

Add a `filter_by_category(expenses: list[dict], category: str) -> list[dict]` helper and display the top spending category inside the summary.
