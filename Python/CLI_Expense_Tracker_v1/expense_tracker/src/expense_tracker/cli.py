
import argparse
import logging
from datetime import date

from .models import Expense
from .services import (
    add_expense_service,
    get_expenses_service,
    delete_expense_service,
    filter_expenses_service,
    get_monthly_summary_service
)
from .exceptions import InvalidExpenseError, ExpenseNotFoundError
from .database import initialize_database
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

def create_parser():
    parser = argparse.ArgumentParser(
        description="CLI Expense Tracker - Manage your daily expenses."
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # ADD
    add_parser = subparsers.add_parser(
        "add",
        help="Add a new expense"
    )

    add_parser.add_argument("--category", type=str, required=True)
    add_parser.add_argument("--amount", type=float, required=True)
    add_parser.add_argument("--date", type=str, required=True)
    add_parser.add_argument("--payment", type=str, required=True)
    add_parser.add_argument("--description", type=str, default=None)

    # LIST
    subparsers.add_parser(
        "list",
        help="List all expenses"
    )

    # DELETE
    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete an expense"
    )
    delete_parser.add_argument("--id", type=int, required=True)

    # FILTER
    filter_parser = subparsers.add_parser(
        "filter",
        help="Filter expenses by category or date range"
    )

    filter_parser.add_argument("--category", type=str, default=None)
    filter_parser.add_argument("--from", dest="start_date", type=str)
    filter_parser.add_argument("--to", dest="end_date", type=str)

    # SUMMARY
    summary_parser = subparsers.add_parser(
        "summary",
        help="Display monthly expense summary"
    )

    summary_parser.add_argument("--year", type=int, required=True)
    summary_parser.add_argument("--month", type=int, required=True)

    return parser


def display_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:
        print(
            f"ID: {expense.id} | "
            f"Category: {expense.category} | "
            f"Amount: ₹{expense.amount:.2f} | "
            f"Date: {expense.expense_date} | "
            f"Payment: {expense.payment_method} | "
            f"Description: {expense.description or '-'}"
        )


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(LOG_DIR / "expense_tracker.log"),
            logging.StreamHandler()
        ]
    )

    initialize_database()
    parser = create_parser()
    args = parser.parse_args()

    try:
        if args.command == "add":
            try:
                expense_date = date.fromisoformat(args.date)
            except ValueError:
                raise ValueError("Date must be in YYYY-MM-DD format.")
            expense = Expense(
                category=args.category,
                amount=args.amount,
                expense_date=expense_date,
                payment_method=args.payment,
                description=args.description
            )

            saved_expense = add_expense_service(expense)

            print(f"Expense added successfully! ID: {saved_expense.id}")

        elif args.command == "list":
            expenses = get_expenses_service()
            display_expenses(expenses)

        elif args.command == "delete":
            delete_expense_service(args.id)
            print(f"Expense with ID {args.id} deleted successfully.")

        elif args.command == "filter":
            if (
                args.category is None
                and args.start_date is None
                and args.end_date is None
            ):
                parser.error("Provide at least one filter.")

            start_date = (
                date.fromisoformat(args.start_date)
                if args.start_date else None
            )

            end_date = (
                date.fromisoformat(args.end_date)
                if args.end_date else None
            )

            expenses = filter_expenses_service(
                category=args.category,
                start_date=start_date,
                end_date=end_date
            )

            display_expenses(expenses)

        elif args.command == "summary":
            summary = get_monthly_summary_service(
                args.year,
                args.month
            )

            print(f"\nMonthly Summary: {args.year}-{args.month:02d}")
            print("-" * 45)

            if not summary["categories"]:
                print("No expenses found for this month.")
            else:
                for category, details in summary["categories"].items():
                    print(
                        f"{category}: "
                        f"₹{details['total']:.2f} "
                        f"({details['count']} expenses)"
                    )

                print("-" * 45)
                print(f"Total expenses: {summary['total_expenses']}")
                print(f"Overall total: ₹{summary['overall_total']:.2f}")

    except (InvalidExpenseError, ExpenseNotFoundError, ValueError) as error:
        logging.error("%s", error)
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
