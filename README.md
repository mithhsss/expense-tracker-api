# Expense Tracker API

A simple Python Flask-based RESTful API to manage expenses, stored locally in a JSON file.

## Setup Instructions

1. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment**:
   - **On macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```
   - **On Windows (Command Prompt)**:
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **On Windows (PowerShell)**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```

3. **Install dependencies**:
   ```bash
   python -m pip install -r requirements.txt
   ```

4. **Start the server**:
   ```bash
   python src/app.py
   ```

## API Endpoints

- `GET /expenses` - List all expenses (allows filtering by category: `GET /expenses?category=Food`)
- `GET /expenses/totals` - Get overall totals (allows filtering by category: `GET /expenses/totals?category=Food`)
- `GET /expenses/monthly` - Get monthly breakdown summary of total amount and count (Bonus)
- `GET /expenses/<id>` - Retrieve a specific expense by ID
- `POST /expenses` - Create a new expense
- `PUT /expenses/<id>` - Update an existing expense
- `DELETE /expenses/<id>` - Delete an expense

## Running Tests

To run the test suite, run:
```bash
python -m pytest
```
