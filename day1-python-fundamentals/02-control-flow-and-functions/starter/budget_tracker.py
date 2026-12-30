"""Module 1.2 Starter: Weekly Student Budget Tracker.

Complete each TODO below, then run:
    WORKSHOP_MODE=starter pytest day1-python-fundamentals/02-control-flow-and-functions
"""

from __future__ import annotations


def add_expense(expenses: list[dict], category: str, amount: float, note: str = "") -> dict:
    """Validate and append an expense record to the list."""
    # TODO: Reject amount <= 0 or empty category with ValueError.
    # Append {"category": ..., "amount": round(float(amount), 2), "note": note.strip()}.
    raise NotImplementedError("Complete add_expense")


def total_spent(expenses: list[dict]) -> float:
    """Return the total amount spent, rounded to 2 decimal places."""
    # TODO: Sum all expense amounts.
    raise NotImplementedError("Complete total_spent")


def totals_by_category(expenses: list[dict]) -> dict[str, float]:
    """Return a dict mapping each category name to its rounded total spend."""
    # TODO: Loop through expenses and accumulate totals per category.
    raise NotImplementedError("Complete totals_by_category")


def budget_status(spent: float, weekly_limit: float) -> str:
    """Classify weekly spending against the budget limit.

    Returns:
        - "over_budget" if spent > weekly_limit
        - "warning" if spent >= 80% of weekly_limit
        - "on_track" otherwise
    """
    # TODO: Validate weekly_limit > 0 and return the status string.
    raise NotImplementedError("Complete budget_status")


def largest_expense(expenses: list[dict]) -> dict | None:
    """Return the expense record with the highest amount, or None if empty."""
    # TODO: Handle empty list and return the max expense.
    raise NotImplementedError("Complete largest_expense")


def format_summary(expenses: list[dict], weekly_limit: float, currency: str = "USD") -> str:
    """Format a multi-line budget summary report using the given currency code."""
    # TODO: Combine total_spent, budget_status, and totals_by_category into readable text.
    raise NotImplementedError("Complete format_summary")


if __name__ == "__main__":
    week_expenses: list[dict] = []
    add_expense(week_expenses, "Food", 35.0, "Lunch near campus")
    add_expense(week_expenses, "Transport", 12.0, "Weekly bus pass")
    add_expense(week_expenses, "Data", 20.0, "Mobile internet plan")
    print(format_summary(week_expenses, weekly_limit=100.0, currency="USD"))
