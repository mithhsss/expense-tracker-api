import pytest
import os
import json
from src.app import create_app

@pytest.fixture
def client(tmp_path):
    test_json_file = tmp_path / "test_expenses.json"
    
    app = create_app()
    app.config['TESTING'] = True
    
    # Import routes/storage to override path for isolation
    from src.routes import storage
    old_filepath = storage.filepath
    storage.filepath = str(test_json_file)
    storage._ensure_file_exists()

    with app.test_client() as client:
        yield client
        
    storage.filepath = old_filepath

def test_index(client):
    rv = client.get('/')
    assert rv.status_code == 200
    assert rv.get_json()['name'] == "Expense Tracker API"

def test_create_expense(client):
    new_expense = {
        "title": "Groceries",
        "amount": 45.50,
        "category": "Food"
    }
    rv = client.post('/expenses', json=new_expense)
    assert rv.status_code == 201
    res_data = rv.get_json()
    assert res_data['message'] == "Expense created successfully."
    data = res_data['data']
    assert data['title'] == "Groceries"
    assert data['amount'] == 45.50
    assert 'id' in data

def test_create_expense_validation(client):
    invalid_expense = {
        "title": "Groceries",
        "amount": -10,  # Invalid negative amount
        "category": "Food"
    }
    rv = client.post('/expenses', json=invalid_expense)
    assert rv.status_code == 400
    assert rv.get_json()['error'] == "Bad Request"

def test_get_expenses(client):
    rv = client.get('/expenses')
    assert rv.status_code == 200
    assert rv.get_json() == []
    
    client.post('/expenses', json={"title": "Coffee", "amount": 4.5, "category": "Food"})
    
    rv = client.get('/expenses')
    assert len(rv.get_json()) == 1

def test_get_expenses_filtering(client):
    client.post('/expenses', json={"title": "Coffee", "amount": 4.5, "category": "Food"})
    client.post('/expenses', json={"title": "Notebook", "amount": 10.0, "category": "Office"})
    
    rv = client.get('/expenses?category=food')
    data = rv.get_json()
    assert len(data) == 1
    assert data[0]['category'] == "Food"

def test_get_totals(client):
    # Empty totals
    rv = client.get('/expenses/totals')
    assert rv.status_code == 200
    assert rv.get_json()['total_amount'] == 0
    assert rv.get_json()['count'] == 0

    # Add expenses
    client.post('/expenses', json={"title": "Coffee", "amount": 4.50, "category": "Food"})
    client.post('/expenses', json={"title": "Dinner", "amount": 20.50, "category": "Food"})
    client.post('/expenses', json={"title": "Notebook", "amount": 15.00, "category": "Office"})

    # All totals
    rv = client.get('/expenses/totals')
    assert rv.get_json()['total_amount'] == 40.00
    assert rv.get_json()['count'] == 3

    # Category totals
    rv = client.get('/expenses/totals?category=Food')
    assert rv.get_json()['total_amount'] == 25.00
    assert rv.get_json()['count'] == 2

def test_update_expense(client):
    res = client.post('/expenses', json={"title": "Coffee", "amount": 4.5, "category": "Food"})
    expense_id = res.get_json()['data']['id']
    
    updated = {"title": "Coffee", "amount": 5.0, "category": "Food"}
    rv = client.put(f'/expenses/{expense_id}', json=updated)
    assert rv.status_code == 200
    assert rv.get_json()['amount'] == 5.0

def test_delete_expense(client):
    res = client.post('/expenses', json={"title": "Coffee", "amount": 4.5, "category": "Food"})
    expense_id = res.get_json()['data']['id']
    
    rv = client.delete(f'/expenses/{expense_id}')
    assert rv.status_code == 200
    assert f"successfully deleted" in rv.get_json()['message']
    
    rv = client.get(f'/expenses/{expense_id}')
    assert rv.status_code == 404

def test_monthly_summary(client):
    # Add expenses with specific dates
    client.post('/expenses', json={"title": "Coffee", "amount": 4.50, "category": "Food", "date": "2026-07-01T10:00:00Z"})
    client.post('/expenses', json={"title": "Dinner", "amount": 20.50, "category": "Food", "date": "2026-07-15T19:00:00Z"})
    client.post('/expenses', json={"title": "Laptop", "amount": 1200.00, "category": "Tech", "date": "2026-06-10T12:00:00Z"})

    rv = client.get('/expenses/monthly')
    assert rv.status_code == 200
    data = rv.get_json()
    
    assert "2026-07" in data
    assert data["2026-07"]["total_amount"] == 25.00
    assert data["2026-07"]["count"] == 2
    
    assert "2026-06" in data
    assert data["2026-06"]["total_amount"] == 1200.00
    assert data["2026-06"]["count"] == 1

