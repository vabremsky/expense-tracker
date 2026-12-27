# TODO
from decimal import Decimal


def calculate_sum(expenses: list[dict]) -> Decimal:
    """Calculate expenses total sum."""
    return Decimal(sum(expense["amount"] for expense in expenses))
