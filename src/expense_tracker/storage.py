import json
import os
from datetime import date, datetime
from pathlib import Path
from shutil import copy2

DATA_FILE = "./data/expenses.json"
BACKUP_DIR = "./data/backup/"
BACKUP_LIMIT = 5


class DataFileError(Exception):
    """Raised when reading, writing a data file fails."""


def backup_data(expenses: list[dict]) -> None:
    """Backup data file before editing."""
    if not Path.exists(Path(BACKUP_DIR)):
        Path.mkdir(Path(BACKUP_DIR))

    stump = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"{Path(BACKUP_DIR) / stump}.json"

    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2, ensure_ascii=False, default=str)
        f.flush()
        os.fsync(f.fileno())

    backups = sorted((Path(BACKUP_DIR).glob("*.json")), reverse=True)

    for file in backups[BACKUP_LIMIT:]:
        file.unlink()


def get_backups() -> list[str] | None:
    """Return a list of available backup files."""
    if not Path(BACKUP_DIR).exists():
        return
    return sorted(os.listdir(Path(BACKUP_DIR)), reverse=True)


def restore_data_from_backup(file_name: str | None) -> None:
    """Restore data file from backup file."""
    if not file_name:
        return
    copy2(Path(f"{BACKUP_DIR}{file_name}"), Path(DATA_FILE))


def load_data_file(path: Path) -> list[dict]:
    """Load expenses list from json file.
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


def save_to_data_file(path: Path, expenses: list[dict]) -> None:
    """Save expenses list to json file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2, ensure_ascii=False, default=str)


def get_all_expenses() -> list[dict]:
    """Return all saved expenses."""
    return load_data_file(Path(DATA_FILE))


def get_next_id() -> int:
    """Return new id for the next expense."""
    data = load_data_file(Path(DATA_FILE))
    return 1 if len(data) == 0 else data[-1]["id"] + 1


def add_new_expense(expense: dict) -> None:
    """Add a new expense to a data file."""
    expenses = load_data_file(Path(DATA_FILE))
    expenses.append(expense)
    backup_data(expenses)
    save_to_data_file(Path(DATA_FILE), expenses)
    print("\n   New expense added to the data file.\n")


def delete_expense_by_id(id: int) -> None:
    """Delete expense by expense id."""
    expenses = load_data_file(Path(DATA_FILE))
    expenses = [expense for expense in expenses if expense["id"] != id]
    backup_data(expenses)
    save_to_data_file(Path(DATA_FILE), expenses)
    print(f"\n   Expense with id: {id} deleted.")


def search_expenses_by_category(category: str) -> list[dict]:
    """Search expenses by category name in the data file."""
    expenses = load_data_file(Path(DATA_FILE))
    expenses = [expense for expense in expenses if expense["category"] == category]
    return expenses


def search_expenses_by_date_range(dates: tuple[date, date]) -> list[dict]:
    """Search expenses between two dates."""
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
