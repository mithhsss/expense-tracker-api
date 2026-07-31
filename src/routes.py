import os
from flask import Blueprint, request, jsonify
from src.storage import JSONStorage
from src.models import Expense
from src.utils import validate_expense_data

expenses_bp = Blueprint('expenses', __name__)

# Initialize storage path relative to workspace
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(BASE_DIR, 'src', 'expenses.json')
storage = JSONStorage(JSON_PATH)

@expenses_bp.route('/expenses', methods=['GET'])
def get_expenses():
    category = request.args.get('category')
    all_expenses = storage.load_all()
    if category:
        filtered = [exp for exp in all_expenses if exp.get('category', '').lower() == category.lower()]
        return jsonify(filtered), 200
    return jsonify(all_expenses), 200

@expenses_bp.route('/expenses/<string:expense_id>', methods=['GET'])
def get_expense(expense_id):
    all_expenses = storage.load_all()
    expense = next((exp for exp in all_expenses if exp['id'] == expense_id), None)
    if not expense:
        return jsonify({"error": "Expense not found"}), 404
    return jsonify(expense), 200

@expenses_bp.route('/expenses', methods=['POST'])
def create_expense():
    data = request.get_json() or {}
    is_valid, error = validate_expense_data(data)
    if not is_valid:
        return jsonify({"error": error}), 400
    
    new_expense = Expense(
        title=data['title'],
        amount=data['amount'],
        category=data['category'],
        date=data.get('date')
    )
    
    all_expenses = storage.load_all()
    all_expenses.append(new_expense.to_dict())
    storage.save_all(all_expenses)
    
    return jsonify(new_expense.to_dict()), 201

@expenses_bp.route('/expenses/<string:expense_id>', methods=['PUT'])
def update_expense(expense_id):
    data = request.get_json() or {}
    all_expenses = storage.load_all()
    expense_idx = next((i for i, exp in enumerate(all_expenses) if exp['id'] == expense_id), None)
    
    if expense_idx is None:
        return jsonify({"error": "Expense not found"}), 404
    
    is_valid, error = validate_expense_data(data)
    if not is_valid:
        return jsonify({"error": error}), 400
        
    updated_expense = Expense(
        title=data['title'],
        amount=data['amount'],
        category=data['category'],
        date=data.get('date'),
        id=expense_id
    )
    
    all_expenses[expense_idx] = updated_expense.to_dict()
    storage.save_all(all_expenses)
    
    return jsonify(updated_expense.to_dict()), 200

@expenses_bp.route('/expenses/<string:expense_id>', methods=['DELETE'])
def delete_expense(expense_id):
    all_expenses = storage.load_all()
    initial_len = len(all_expenses)
    filtered_expenses = [exp for exp in all_expenses if exp['id'] != expense_id]
    
    if len(filtered_expenses) == initial_len:
        return jsonify({"error": "Expense not found"}), 404
        
    storage.save_all(filtered_expenses)
    return jsonify({"message": "Expense deleted successfully"}), 200
