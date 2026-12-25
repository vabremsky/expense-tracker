from .service import calculate_sum
from .storage import (
    DataFileError,
    add_new_expense,
    delete_expense_by_id,
    get_all_expenses,
    search_expenses_by_category,
    search_expenses_by_date,
    search_expenses_by_date_range,
)


# TODO
def handle_show_expenses() -> None:
    """Description"""
    try:
        expenses = get_all_expenses()
    except DataFileError as e:
        print(f"   {e}")
        print("   Try to restore it from backup.\n")
        return

    show_expenses(expenses)


def show_expenses(expenses: list[dict], limit: int | None = None) -> None:
    """Show expenses, optionally limited to the most recent records.
    Args:
        expenses: List of expense dictionaries to display.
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
    """Description"""
    return 0


# TODO
def get_category_name() -> str:
    """Description"""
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


def show_menu() -> None:
    """Displays a menu when the script starts."""
    while True:
        print("  1. Get all expenses")
        print("  2. Add new expense")
        print("  3. Delete expense by id")
        print("  4. Search expenses by category")
        print("  5. Search expenses by date")
        print("  6. Search expenses by date range")
        print("  7. Calculate total expenses sum")
        print("  8. Calculate expenses sum by category")
        print("  9. Calculate expenses sum by date range")
        print("  0 or 'q' to quit\n")

        choice = input().strip()

        match choice:
            case "1":
                # show all expenses records
                show_expenses(get_all_expenses())
            case "2":
                # add new expense
                add_new_expense(get_expense_info_from_user())
            case "3":
                # delete expense with a specific id
                delete_expense_by_id(get_id_to_delete())
            case "4":
                # show expenses by category
                show_expenses(search_expenses_by_category(get_category_name()))
            case "5":
                # show expenses by date
                show_expenses(search_expenses_by_date(get_date_from_user()))
            case "6":
                # show expenses by date range
                show_expenses(search_expenses_by_date_range(get_date_range_from_user()))
            case "7":
                # show total sum
                show_expenses_sum(get_all_expenses())
            case "8":
                # show expenses sum by category
                show_expenses_sum(search_expenses_by_category(get_category_name()))
            case "9":
                # show expenses sum by date range
                show_expenses_sum(
                    search_expenses_by_date_range(get_date_range_from_user())
                )
            case "0" | "q":
                break
            case _:
                print("\n  Incorrect input.\n")


def main():
    show_expenses(get_all_expenses(), limit=10)
    show_menu()
