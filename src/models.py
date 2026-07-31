import uuid
from datetime import datetime, timezone

class Expense:
    def __init__(self, title, amount, category, date=None, id=None):
        self.id = id or str(uuid.uuid4())
        self.title = title
        self.amount = float(amount)
        self.category = category
        self.date = date or datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "amount": self.amount,
            "category": self.category,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data.get('title'),
            amount=data.get('amount'),
            category=data.get('category'),
            date=data.get('date'),
            id=data.get('id')
        )
