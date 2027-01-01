from datetime import date
from decimal import Decimal, InvalidOperation


def get_today_date():
    """Return today date."""
    return str(date.today())


def calculate_sum(expenses: list[dict]) -> Decimal:
    """Calculate expenses total sum."""
    return Decimal(sum(Decimal(expense["amount"]) for expense in expenses))


def validate_non_empty(value: str) -> None:
    """Validate non empty input."""
    if not value:
        raise ValueError("Empty input.")


def validate_decimal(value: str) -> None:
    """Validate decimal number format."""
    try:
        amount = Decimal(value)
    except InvalidOperation:
        raise ValueError("Not valid amount input.")
    else:
        if amount <= 0:
            raise ValueError("Amount must be a number greater than 0.")


def validate_date(value: str) -> date:
    """Validate date format: YYYY-MM-DD."""
    try:
        return date.fromisoformat(value)

    except ValueError as e:
        raise ValueError(f"Expected YYYY-MM-DD date, got {value!r}") from e
