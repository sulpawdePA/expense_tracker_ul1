"""JSON file operations"""

import json
from pathlib import Path
from typing import List, Dict, Optional
from src.models.expense import Expense

class StorageHandler:
    """Handles data persistence"""
    
    def __init__(self, file_path: str = "data/expenses.json"):
        self.file_path = Path(file_path)
        self._ensure_file_exists()
    
    def _ensure_file_exists(self) -> None:
        """Ensure JSON file exists, create if it doesn't"""
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            self.file_path.write_text(json.dumps([], indent=2), encoding="utf-8")
    
    def load_expenses(self) -> List[Expense]:
        """Load all expenses from JSON file"""
        try:
            content = self.file_path.read_text(encoding="utf-8")
            data = json.loads(content)
            return [Expense.from_dict(item) for item in data]
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def save_expenses(self, expenses: List[Expense]) -> bool:
        """Save expenses to JSON file"""
        try:
            data = [expense.to_dict() for expense in expenses]
            self.file_path.write_text(
                json.dumps(data, indent=2, ensure_ascii=False),
                encoding="utf-8"
            )
            return True
        except Exception as e:
            print(f"Error saving expenses: {e}")
            return False
    
    def get_expense_by_id(self, expense_id: str) -> Optional[Expense]:
        """Get a single expense by ID"""
        expenses = self.load_expenses()
        for expense in expenses:
            if expense.id == expense_id:
                return expense
        return None
    
    def delete_expense(self, expense_id: str) -> bool:
        """Delete an expense by ID"""
        expenses = self.load_expenses()
        filtered_expenses = [e for e in expenses if e.id != expense_id]
        
        if len(filtered_expenses) == len(expenses):
            return False  # Expense not found
        
        return self.save_expenses(filtered_expenses)
