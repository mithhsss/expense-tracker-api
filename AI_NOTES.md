# AI and Developer Notes

## Project Architecture

- **`src/app.py`**: Entry point. Sets up the Flask app and registers blueprints.
- **`src/routes.py`**: Contains HTTP route definitions and input parsing.
- **`src/models.py`**: Simple dataclasses/dicts defining the structure of an Expense.
- **`src/storage.py`**: Data Access Layer. Handles synchronous JSON file read/write operations to prevent file corruption.
- **`src/utils.py`**: Helper routines like UUID/timestamp generators, validators.

## Design Decisions

1. **Storage Choice**: JSON-file based storage for simplicity and lightweight portability. Standard file I/O is wrapped with locks (if needed) or simple sequential write calls.
2. **Framework Choice**: Flask is standard for lightweight APIs and easy to read.
