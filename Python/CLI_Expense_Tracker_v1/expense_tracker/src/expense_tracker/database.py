import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATABASE_PATH = PROJECT_ROOT / "expenses.db"

def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    return connection

def initialize_database():
    connect = get_connection()
    cursor = connect.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY,
        category TEXT NOT NULL,
        amount REAL NOT NULL,
        expense_date TEXT NOT NULL,
        payment_method TEXT NOT NULL,
        description TEXT
    )""")

    cursor.close()
    connect.commit()
    connect.close()
