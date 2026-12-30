"""Module 1.2 Reference Solution: Weekly Student Budget Tracker."""

from __future__ import annotations


def add_expense(expenses: list[dict], category: str, amount: float, note: str = "") -> dict:
    """Validate and append an expense record to the list."""
    clean_category = category.strip().lower()
    if not clean_category:
        raise ValueError("Category cannot be empty")
    if amount <= 0:
        raise ValueError("Expense amount must be greater than zero")

    record = {
        "category": clean_category,
        "amount": round(float(amount), 2),
        "note": note.strip(),
    }
    expenses.append(record)
    return record


def total_spent(expenses: list[dict]) -> float:
    """Return the total amount spent, rounded to 2 decimal places."""
    return round(sum(item["amount"] for item in expenses), 2)


def totals_by_category(expenses: list[dict]) -> dict[str, float]:
    """Return a dict mapping each category name to its rounded total spend."""
    totals: dict[str, float] = {}
    for item in expenses:
        category = item["category"]
        totals[category] = round(totals.get(category, 0.0) + item["amount"], 2)
    return totals


def budget_status(spent: float, weekly_limit: float) -> str:
    """Classify weekly spending against the budget limit."""
    if weekly_limit <= 0:
        raise ValueError("Weekly limit must be greater than zero")
    if spent > weekly_limit:
        return "over_budget"
    if spent >= 0.8 * weekly_limit:
        return "warning"
    return "on_track"


def largest_expense(expenses: list[dict]) -> dict | None:
    """Return the expense record with the highest amount, or None if empty."""
    if not expenses:
        return None
    return max(expenses, key=lambda item: item["amount"])


def format_summary(expenses: list[dict], weekly_limit: float, currency: str = "USD") -> str:
    """Format a multi-line budget summary report using the given currency code."""
    spent = total_spent(expenses)
    status = budget_status(spent, weekly_limit)
    remaining = round(weekly_limit - spent, 2)
    by_category = totals_by_category(expenses)
    code = currency.strip().upper() or "USD"

    lines = [
        "Weekly Budget Summary",
        f"Total Spent: {code} {spent:,.2f} / {code} {weekly_limit:,.2f}",
        f"Remaining: {code} {remaining:,.2f}",
        f"Status: {status}",
        "By Category:",
    ]
    if not by_category:
        lines.append("  (no expenses recorded)")
    else:
        for category in sorted(by_category):
            lines.append(f"  - {category}: {code} {by_category[category]:,.2f}")
    return "\n".join(lines)


if __name__ == "__main__":
    week_expenses: list[dict] = []
    add_expense(week_expenses, "Food", 35.0, "Lunch near campus")
    add_expense(week_expenses, "Transport", 12.0, "Weekly bus pass")
    add_expense(week_expenses, "Data", 20.0, "Mobile internet plan")
    print(format_summary(week_expenses, weekly_limit=100.0, currency="USD"))
