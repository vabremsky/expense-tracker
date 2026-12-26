import sys

from .service import calculate_sum
from .storage import (
    DataFileError,
    add_new_expense,
    delete_expense_by_id,
    get_all_expenses,
    restore_data_from_backup,
    search_expenses_by_category,
    search_expenses_by_date,
    search_expenses_by_date_range,
)

# TODO
# def handle_show_expenses() -> None:
#     """Description"""
#     try:
#         expenses = get_all_expenses()
#     except DataFileError as e:
#         print(f"   {e}")
#         print("   Try to restore it from backup.\n")
#         return

#     show_expenses(expenses)


def show_expenses(expenses: list[dict], limit: int | None = None) -> None:
    """Show expenses, optionally limited to the most recent records.
    Args:
        expenses: List of expense dictionaries to show.
        limit: Maximum number of recent records to show. Show all if None.
    """

    if len(expenses) == 0:
        print("   You do not have any expenses yet.")
        print("   Add a new expense.\n")
        return

        if limit is not None and limit > 0:
            expenses = expenses[-limit:]

        for expense in expenses:
            print(f"   Expense id: {expense['id']}")
            print(f"   Expense category: {expense['category']}")
            print(f"   Expense title: {expense['title']}")
            print(f"   Expense amonut: {expense['amount']}")
            print(f"   Expense comment: {expense['comment']}")
            print()


# TODO
def get_expense_info_from_user() -> dict:
    """Description"""
    return {}


# TODO
def get_id_to_delete() -> int:
    """Prompts the user for the expense id."""
    return int(input("   Enter expense id to delete: ").strip())


# TODO
def get_category_name() -> str:
    """Prompts the user for the category name."""
    return ""


# TODO
def get_date_range_from_user() -> tuple[str, str]:
    """Description"""
    return ("", "")


# TODO
def get_date_from_user() -> str:
    """Description"""
    return ""


# TODO
def show_expenses_sum(expenses: list[dict]) -> None:
    """Description"""
    sum = calculate_sum(expenses)
    print(f"  Total sum: {sum}")


def run_menu() -> None:
    """Displays a menu when the script starts."""

    while True:
        print("  0. Restore data file from backup.")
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
                    restore_data_from_backup()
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
        except ValueError:
            print("   Incorrect value.\n")
        except KeyboardInterrupt:
            print("   Exiting...\n")
            sys.exit()


def main():
    try:
        show_expenses(get_all_expenses(), limit=10)
    except DataFileError as e:
        print(f"\n   Warning: {e}")
        print("   Try restoring the data file from a backup or fixing the error.\n")
    run_menu()
