# CLI Expense Tracker

A command-line expense management application built with Python and SQLite. It supports recording, viewing, deleting, filtering, and summarizing personal expenses.

## Features

- Add expenses with category, amount, date, payment method, and optional description.
- List all recorded expenses.
- Delete expenses using their ID.
- Filter expenses by category and/or date range.
- Generate monthly expense summaries grouped by category.
- Validate user input and handle application errors.
- Store expense records persistently using SQLite.
- Log application errors to a log file.

## Tech Stack

- **Language:** Python 3.12+
- **Database:** SQLite (`sqlite3`)
- **CLI:** `argparse`
- **Project management:** uv
- **Data modeling:** dataclasses
- **Logging:** Python logging module

## Project Structure

```text
expense_tracker/
├── pyproject.toml
├── uv.lock
├── README.md
├── expenses.db
├── logs/
│   └── expense_tracker.log
├── src/
│   └── expense_tracker/
│       ├── __init__.py
│       ├── __main__.py
│       ├── models.py
│       ├── database.py
│       ├── repository.py
│       ├── services.py
│       ├── cli.py
│       └── exceptions.py
└── tests/
```

## Setup

Clone the repository:

```bash
git clone <your-repository-url>
cd expense_tracker
```

Install dependencies and synchronize the environment:

```bash
uv sync
```

## Usage

### Add an expense

```bash
uv run expense-tracker add \
  --category Food \
  --amount 250 \
  --date 2026-12-25 \
  --payment UPI \
  --description "Lunch"
```

### List all expenses

```bash
uv run expense-tracker list
```

### Delete an expense

```bash
uv run expense-tracker delete --id 1
```

### Filter expenses

By category:

```bash
uv run expense-tracker filter --category Food
```

By date range:

```bash
uv run expense-tracker filter \
  --from 2026-12-01 \
  --to 2026-12-31
```

By category and date range:

```bash
uv run expense-tracker filter \
  --category Food \
  --from 2026-12-01 \
  --to 2026-12-31
```

### Monthly summary

```bash
uv run expense-tracker summary --year 2026 --month 12
```

## Architecture

The application separates responsibilities into layers:

- **Models:** Defines the Expense dataclass.
- **Database:** Creates and manages SQLite connections and schema initialization.
- **Repository:** Handles SQL operations and data persistence.
- **Services:** Implements business logic and input validation.
- **CLI:** Defines commands, parses arguments, and displays results.
- **Exceptions:** Defines application-specific exceptions.

## Data and Logs

- Expense records are stored in `expenses.db`.
- Application errors are logged in `logs/expense_tracker.log`.
- The database is initialized automatically when the application starts.

## Learning Objectives

This project demonstrates practical use of:

- Python OOP and dataclasses
- Type hints
- Modules and package structure
- Custom exceptions and validation
- SQLite and parameterized SQL queries
- CRUD operations
- Command-line interfaces with argparse
- Logging and error handling

## Scope

This is a local command-line application. It does not use AI, external APIs, or an ORM.