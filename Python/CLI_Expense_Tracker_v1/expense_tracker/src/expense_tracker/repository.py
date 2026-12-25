from .database import get_connection
from .models import Expense
from datetime import date

def _row_to_expense(row) -> Expense:
    expense = Expense(
                id = row[0],
                category = row[1],
                amount = row[2],
                expense_date = date.fromisoformat(row[3]),
                payment_method = row[4],
                description = row[5]
            )
    return expense

def add_expense(expense : Expense) -> Expense:
    connect = get_connection()
    try:
        cursor = connect.cursor()
        cursor.execute("""INSERT INTO expenses
                    (category, amount, expense_date, payment_method, description)
                    VALUES(?, ?, ?, ?, ?)""",
                    (expense.category, expense.amount, expense.expense_date.isoformat(), expense.payment_method, expense.description))

        expense.id = cursor.lastrowid
        connect.commit()

    finally:
        cursor.close()
        connect.close()
    return expense

def get_expenses() -> list[Expense]:
    connect = get_connection()
    try:
        cursor = connect.cursor()
        cursor.execute("""SELECT * FROM expenses""")
        rows = cursor.fetchall()
    finally:
        cursor.close()
        connect.close()

    expenses = []

    for row in rows:
        expense = _row_to_expense(row)
        expenses.append(expense)

    return expenses

def delete_expense(expense_id : int) -> bool:
    connect = get_connection()
    try:
        cursor = connect.cursor()
        cursor.execute("""DELETE FROM expenses WHERE id = ?""", (expense_id,))
        deleted = cursor.rowcount
        connect.commit()
    finally:
        cursor.close()
        connect.close()
    return deleted > 0


def filter_expenses(
    category : str | None = None,
    start_date : date | None = None,
    end_date : date | None = None
    ) -> list[Expense]:

    query = "SELECT * FROM expenses"
    conditions = []
    parameters = []

    if(category is not None):
        conditions.append("category = ?")
        parameters.append(category)

    if (start_date is None) != (end_date is None):
        raise ValueError("Both start and end dates must be provided.")

    if start_date is not None and end_date is not None:
        if start_date > end_date:
            raise ValueError("Start date cannot be after end date.")

        conditions.append("expense_date BETWEEN ? AND ?")
        parameters.extend([
            start_date.isoformat(),
            end_date.isoformat()
        ])


    connect = get_connection()
    try:
        cursor = connect.cursor()
        if(conditions):
            query += " WHERE " + " AND ".join(conditions)

        cursor.execute(query, parameters)
        rows = cursor.fetchall()

        expenses = []

        for row in rows:
            expense = _row_to_expense(row)
            expenses.append(expense)
    finally:
        cursor.close()
        connect.close()

    return expenses

def get_monthly_summary(year: int, month: int) -> dict:
    connect = get_connection()

    try:
        cursor = connect.cursor()

        cursor.execute("""
            SELECT category, SUM(amount), COUNT(*)
            FROM expenses
            WHERE strftime('%Y-%m', expense_date) = ?
            GROUP BY category
            ORDER BY category
        """, (f"{year:04d}-{month:02d}",))

        rows = cursor.fetchall()

        category_summary = {}
        overall_total = 0.0
        total_expenses = 0

        for row in rows:
            category = row[0]
            total_amount = row[1]
            expense_count = row[2]

            category_summary[category] = {
                "total": total_amount,
                "count": expense_count
            }

            overall_total += total_amount
            total_expenses += expense_count

        return {
            "year": year,
            "month": month,
            "categories": category_summary,
            "overall_total": overall_total,
            "total_expenses": total_expenses
        }

    finally:
        cursor.close()
        connect.close()