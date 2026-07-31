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
    data = rv.get_json()
    assert data['title'] == "Groceries"
    assert data['amount'] == 45.50
    assert 'id' in data

def test_get_expenses(client):
    rv = client.get('/expenses')
    assert rv.status_code == 200
    assert rv.get_json() == []
    
    client.post('/expenses', json={"title": "Coffee", "amount": 4.5, "category": "Food"})
    
    rv = client.get('/expenses')
    assert len(rv.get_json()) == 1

def test_update_expense(client):
    res = client.post('/expenses', json={"title": "Coffee", "amount": 4.5, "category": "Food"})
    expense_id = res.get_json()['id']
    
    updated = {"title": "Coffee", "amount": 5.0, "category": "Food"}
    rv = client.put(f'/expenses/{expense_id}', json=updated)
    assert rv.status_code == 200
    assert rv.get_json()['amount'] == 5.0

def test_delete_expense(client):
    res = client.post('/expenses', json={"title": "Coffee", "amount": 4.5, "category": "Food"})
    expense_id = res.get_json()['id']
    
    rv = client.delete(f'/expenses/{expense_id}')
    assert rv.status_code == 200
    
    rv = client.get(f'/expenses/{expense_id}')
    assert rv.status_code == 404
