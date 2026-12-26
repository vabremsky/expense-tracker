import json
from pathlib import Path

DATA_FILE = "./data/expenses.json"


class DataFileError(Exception):
    """Raised when reading, writing a data file fails."""


def restore_data_from_backup():
    """Description"""
    print("   Choose backup file to restore.\n")


# TODO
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
def get_all_expenses() -> list[dict]:
    """Return all saved expenses."""
    return load_data_file(Path(DATA_FILE))


def get_next_id() -> int:
    """Returns new id for the next expense."""
    data = load_data_file(Path(DATA_FILE))
    return 1 if len(data) == 0 else data[-1]["id"] + 1


# TODO
def add_new_expense(expense: dict) -> None:
    """Description"""


# TODO
def delete_expense_by_id(id: int) -> None:
    """Description"""


# TODO
def search_expenses_by_category(category: str) -> list[dict]:
    """Description"""
    return []


# TODO
def search_expenses_by_date_range(dates: tuple[str, str]) -> list[dict]:
    """Description"""
    return []


# TODO
def search_expenses_by_date(date: str) -> list[dict]:
    """Description"""
    return []
