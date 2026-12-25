from .models import Expense
from datetime import date
from .exceptions import InvalidExpenseError, ExpenseNotFoundError
from .repository import add_expense, get_expenses, delete_expense, filter_expenses, get_monthly_summary
import math


def validate_expense(expense : Expense) -> None:
    if(not isinstance(expense.category, str) or expense.category.strip() == ""):
        raise InvalidExpenseError("Category must be a non-empty string.")

    if(not isinstance(expense.amount, (int, float)) or isinstance(expense.amount, bool)):
        raise InvalidExpenseError("Boolean values must not be accepted as amounts (bool is a subclass of int).")

    if(expense.amount <= 0 or not math.isfinite(expense.amount)):
        raise InvalidExpenseError("Amount must be a finite number greater than zero.")

    if(not isinstance(expense.payment_method, str) or expense.payment_method.strip() == ""):
        raise InvalidExpenseError("Payment method must be a non-empty string.")

    if(not isinstance(expense.expense_date, date)):
        raise InvalidExpenseError("Expense date must be a valid date object.")

def add_expense_service(expense : Expense) -> Expense:
    validate_expense(expense)
    saved_expense = add_expense(expense)
    return saved_expense


def get_expenses_service() -> list[Expense]:
    expenses = get_expenses()
    return expenses

def delete_expense_service(expense_id : int) -> None:
    if(isinstance(expense_id, bool) or not isinstance(expense_id, int) or expense_id <= 0):
        raise InvalidExpenseError("Expense ID must be a positive integer.")
    deleted = delete_expense(expense_id)
    if(not deleted):
        raise ExpenseNotFoundError(f"Expense with ID {expense_id} not found.")

def filter_expenses_service(
    category : str | None = None,
    start_date : date | None = None,
    end_date : date | None = None
    ) -> list[Expense]:

    if category is not None:
        if not isinstance(category, str) or not category.strip():
            raise InvalidExpenseError("Category must be a non-empty string.")

    if((start_date is None) != (end_date is None)):
        raise InvalidExpenseError("Both start and end dates must be provided.")

    if start_date is not None:
        if not isinstance(start_date, date) or not isinstance(end_date, date):
            raise InvalidExpenseError("Dates must be valid date objects.")

        if start_date > end_date:
            raise InvalidExpenseError("Start date cannot be after end date.")

    result = filter_expenses(category, start_date, end_date)
    return result

def get_monthly_summary_service(year : int, month : int) -> dict:

    if isinstance(year, bool) or not isinstance(year, int):
        raise InvalidExpenseError("Year must be an integer.")

    if isinstance(month, bool) or not isinstance(month, int):
        raise InvalidExpenseError("Month must be an integer.")

    if year < 1 or year > 9999:
        raise InvalidExpenseError("Invalid year")

    if not 1 <= month <= 12:
        raise InvalidExpenseError("Month must be between 1 and 12")

    result = get_monthly_summary(year, month)
    return result
