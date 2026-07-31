from datetime import datetime

def validate_expense_data(data):
    """
    Validates expense dictionary structure.
    Returns (is_valid, error_message).
    """
    required_fields = ['title', 'amount', 'category']
    for field in required_fields:
        if field not in data or data[field] is None:
            return False, f"Missing required field: {field}"
    
    # Validate title
    if not isinstance(data['title'], str) or not data['title'].strip():
        return False, "Title must be a non-empty string"

    # Validate category
    if not isinstance(data['category'], str) or not data['category'].strip():
        return False, "Category must be a non-empty string"

    # Validate amount
    try:
        amount = float(data['amount'])
        if amount <= 0:
            return False, "Amount must be a positive number"
    except (ValueError, TypeError):
        return False, "Amount must be a valid number"
    
    # Validate date if provided
    if 'date' in data and data['date']:
        try:
            # Accept ISO format
            datetime.fromisoformat(data['date'].replace('Z', '+00:00'))
        except ValueError:
            return False, "Date must be in ISO format (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS)"
            
    return True, None
