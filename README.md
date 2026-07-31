# Expense Tracker API

A simple Python Flask-based RESTful API to manage expenses, stored locally in a JSON file.

## Setup Instructions

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the development server:
   ```bash
   python src/app.py
   ```

## API Endpoints

- `GET /expenses` - List all expenses (allows filtering by category)
- `GET /expenses/<id>` - Retrieve a specific expense by ID
- `POST /expenses` - Create a new expense
- `PUT /expenses/<id>` - Update an existing expense
- `DELETE /expenses/<id>` - Delete an expense

## Running Tests

To run the test suite, run:
```bash
pytest
```
