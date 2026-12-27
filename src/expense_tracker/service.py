# TODO
from decimal import Decimal, InvalidOperation


def calculate_sum(expenses: list[dict]) -> Decimal:
    """Calculate expenses total sum."""
    return Decimal(sum(expense["amount"] for expense in expenses))


def validate_non_empty(value: str) -> None:
    """Validate non empty input."""
    if not value:
        raise ValueError("Empty input.")


def validate_decimal(value: str) -> None:
    """Validate valid decimal number format."""
    try:
        amount = Decimal(value)
    except InvalidOperation:
        raise ValueError("Not valid amount input.")
    else:
        if amount <= 0:
            raise ValueError("Amount must be a number greater than 0.")
