import json
from datetime import date
from pathlib import Path

DATA_FILE = "./data/expenses.json"


class DataFileError(Exception):
    """Raised when reading, writing a data file fails."""


def restore_data_from_backup():
    """Description"""
    print("   Choose backup file to restore.\n")


def load_data_file(path: Path) -> list[dict]:
    """Loads expenses list from json file.
    Args:
        path: data file path
    Returns:
        A list of dictionaries with expenses info.
    Raises:
        DataFileError: If reading or writing data file fails.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("   Data file not found.")
        return []
    except (json.JSONDecodeError, OSError) as e:
        raise DataFileError(f"Failed to read the file {path}: {e}.") from e


# TODO
def save_to_data_file(path: Path, expenses: list[dict]) -> None:
    """Description"""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2, ensure_ascii=False, default=str)


# TODO
def backup_data(expenses: list[dict]) -> None:
    """Description"""
    print("   Backup data.")


def get_all_expenses() -> list[dict]:
    """Returns all saved expenses."""
    return load_data_file(Path(DATA_FILE))


def get_next_id() -> int:
    """Returns new id for the next expense."""
    data = load_data_file(Path(DATA_FILE))
    return 1 if len(data) == 0 else data[-1]["id"] + 1


def add_new_expense(expense: dict) -> None:
    """Adds a new expense to a data file."""
    expenses = load_data_file(Path(DATA_FILE))
    expenses.append(expense)
    backup_data(expenses)
    save_to_data_file(Path(DATA_FILE), expenses)
    print("\n   New expense added to the data file.\n")


def delete_expense_by_id(id: int) -> None:
    """Deletes expense by expense id."""
    expenses = load_data_file(Path(DATA_FILE))
    expenses = [expense for expense in expenses if expense["id"] != id]
    backup_data(expenses)
    save_to_data_file(Path(DATA_FILE), expenses)
    print(f"\n   Expense with id: {id} deleted.")


def search_expenses_by_category(category: str) -> list[dict]:
    """Searches expense by category name in the data file."""
    expenses = load_data_file(Path(DATA_FILE))
    expenses = [expense for expense in expenses if expense["category"] == category]
    return expenses


# TODO
def search_expenses_by_date_range(dates: tuple[date, date]) -> list[dict]:
    """Description"""
    expenses = load_data_file(Path(DATA_FILE))
    expenses = [
        expense
        for expense in expenses
        if date.fromisoformat(expense["date"]) >= dates[0]
        and date.fromisoformat(expense["date"]) <= dates[1]
    ]
    return expenses


def search_expenses_by_date(date: date) -> list[dict]:
    """Search expenses by date."""
    expenses = load_data_file(Path(DATA_FILE))
    expenses = [expense for expense in expenses if expense["date"] == str(date)]
    if not expenses:
        print("   No records for this date.")
    return expenses
