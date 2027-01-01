import sys
from datetime import date

from .service import (
    calculate_sum,
    get_today_date,
    validate_date,
    validate_decimal,
    validate_non_empty,
)
from .storage import (
    DataFileError,
    add_new_expense,
    delete_expense_by_id,
    get_all_expenses,
    get_backups,
    get_next_id,
    restore_data_from_backup,
    search_expenses_by_category,
    search_expenses_by_date,
    search_expenses_by_date_range,
)

RECENT_RECORDS_LIMIT = 10


def show_expenses(items: list[dict], limit: int | None = None) -> None:
    """Show expenses, optionally limited to the most recent records.
    Args:
        expenses: List of expense dictionaries to show.
        limit: Maximum number of recent records to show. Show all if None.
    """
    if len(items) == 0:
        return

    expenses = items[-limit:] if limit is not None else items[:]

    for expense in expenses:
        print(f"   Expense id: {expense['id']}")
        print(f"   Expense date: {expense['date']}")
        print(f"   Expense category: {expense['category']}")
        print(f"   Expense title: {expense['title']}")
        print(f"   Expense amonut: {expense['amount']}")
        print(f"   Expense comment: {expense['comment']}")
        print()

    print(f"   {len(items)} expenses found.")
    print(f"   {len(expenses)} recent expenses shown.")


def get_expense_info_from_user() -> dict:
    """Prompt expense details from user."""
    print("   Enter new expense details.\n")
    expense_id = get_next_id()
    print(f"   Expense id: {expense_id}")
    expense_date = str(get_today_date())
    print(f"   Expense date: {expense_date}")
    expense_category = get_category_name()
    expense_title = input("   Expense title: ").strip()
    validate_non_empty(expense_title)
    expense_amount = input("   Expense amount: ").strip().replace(",", ".")
    validate_decimal(expense_amount)
    expense_comment = input("   Comment to expense: ").strip()

    return {
        "id": expense_id,
        "category": expense_category,
        "title": expense_title,
        "amount": expense_amount,
        "date": expense_date,
        "comment": expense_comment,
    }


def get_id_to_delete() -> int:
    """Prompt the user for the id to delete expense."""
    id = int(input("   Enter expense id to delete: ").strip())
    if id < 1:
        raise ValueError("ID must be an integer greater than or equal to 1.")

    return id


# TODO
def get_date_range_from_user() -> tuple[date, date]:
    """Prompt the user for two dates."""
    first_date = input("   Enter first date: ").strip()
    first_date = validate_date(first_date)
    second_date = input("   Enter second date: ").strip()
    second_date = validate_date(second_date)
    if second_date <= first_date:
        raise ValueError("Second date must be greater than first date.")
    return (first_date, second_date)


def get_date_from_user() -> date:
    """Prompt the user for date."""
    user_input = input("   Enter a date in YYYY-MM-DD format: ").strip()
    return validate_date(user_input)


def get_category_name() -> str:
    """Prompt the user for category name."""
    category_name = input("   Expense category name: ").strip()
    if not category_name:
        raise ValueError("Category name must not be empty.")

    return category_name


def show_expenses_sum(expenses: list[dict]) -> None:
    """Show expenses sum."""
    sum = calculate_sum(expenses)
    print(f"   Total sum: {sum}")


def get_file_name_to_restore() -> str | None:
    """Prompt the user for a file name to restore."""
    backups = get_backups()
    if not backups:
        print("   No files to restore.\n")
        return
    print("\n   Existing backup files:\n")
    for number, file_name in enumerate(backups, start=1):
        print(f"   {number}. {file_name}")
    choice = input("\n   Select backup file or 'q' to quit: ").strip()

    if choice == "q" or int(choice) < 1 or int(choice) > (len(backups) - 1):
        return

    return backups[int(choice) - 1]


def run_menu() -> None:
    """Display a menu when the script starts."""

    while True:
        print()
        print("  0. Restore data from backup.")
        print("  1. Get all expenses.")
        print("  2. Add new expense.")
        print("  3. Delete expense by id.")
        print("  4. Search expenses by category.")
        print("  5. Search expenses by date.")
        print("  6. Search expenses by date range.")
        print("  7. Calculate total expenses sum.")
        print("  8. Calculate expenses sum by category.")
        print("  9. Calculate expenses sum by date range.")
        print("  'q' to quit\n")

        try:
            choice = input().strip()
            match choice:
                case "0":
                    restore_data_from_backup(get_file_name_to_restore())
                case "1":
                    show_expenses(get_all_expenses())
                case "2":
                    add_new_expense(get_expense_info_from_user())
                case "3":
                    delete_expense_by_id(get_id_to_delete())
                case "4":
                    show_expenses(search_expenses_by_category(get_category_name()))
                case "5":
                    show_expenses(search_expenses_by_date(get_date_from_user()))
                case "6":
                    show_expenses(
                        search_expenses_by_date_range(get_date_range_from_user())
                    )
                case "7":
                    show_expenses_sum(get_all_expenses())
                case "8":
                    show_expenses_sum(search_expenses_by_category(get_category_name()))
                case "9":
                    show_expenses_sum(
                        search_expenses_by_date_range(get_date_range_from_user())
                    )
                case "q":
                    break
                case _:
                    print("\n  Invalid menu option.\n")

        except DataFileError:
            print("   Try to restore file from backup.\n")
        except ValueError as e:
            print("   Incorrect value.")
            print(f"   {e}\n")
        except KeyboardInterrupt:
            print("\n\n   Exiting...\n")
            sys.exit()


def main():
    try:
        show_expenses(get_all_expenses(), limit=RECENT_RECORDS_LIMIT)
    except DataFileError as e:
        print(f"\n   Warning: {e}")
        print("   Try restoring the data file from a backup or fixing the error.\n")
    run_menu()
