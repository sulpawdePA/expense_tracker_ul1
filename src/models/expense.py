# expenses are like id, amount, date, category, description
"""Expense data model"""

from datetime import datetime
from typing import Optional

class Expense:
    """Expense data class"""
    
    def __init__(
        self,
        id: str,
        amount: float,
        category: str,
        description: str,
        date: str,
        tags: Optional[list] = None
    ):
        self.id = id
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date
        self.tags = tags or []
        self.created_at = datetime.now().isoformat()
    
    def to_dict(self) -> dict:
        """Convert expense to dictionary"""
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date,
            "tags": self.tags,
            "created_at": self.created_at
        }
    
    @staticmethod
    def from_dict(data: dict) -> "Expense":
        """Create expense from dictionary"""
        expense = Expense(
            id=data["id"],
            amount=data["amount"],
            category=data["category"],
            description=data["description"],
            date=data["date"],
            tags=data.get("tags", [])
        )
        expense.created_at = data.get("created_at", expense.created_at)
        return expense
    
    def __repr__(self) -> str:
        return f"Expense(id={self.id}, amount={self.amount}, category={self.category}, date={self.date})"