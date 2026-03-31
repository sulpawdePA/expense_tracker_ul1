"""Core expense operations"""

import uuid
from typing import List, Optional
from src.models.expense import Expense
from src.storage.storage_handler import StorageHandler
from src.utils.csv_export import CSVExporter

class ExpenseManager:
    """Manages expense operations"""
    
    def __init__(self, storage_handler: Optional[StorageHandler] = None):
        self.storage = storage_handler or StorageHandler()
        self.csv_exporter = CSVExporter()
    
    def add_expense(
        self,
        amount: float,
        category: str,
        description: str,
        date: str,
        tags: Optional[List[str]] = None
    ) -> Expense:
        """Add a new expense"""
        expense_id = str(uuid.uuid4())
        expense = Expense(
            id=expense_id,
            amount=amount,
            category=category,
            description=description,
            date=date,
            tags=tags or []
        )
        
        expenses = self.storage.load_expenses()
        expenses.append(expense)
        self.storage.save_expenses(expenses)
        
        return expense
    
    def view_all_expenses(self) -> List[Expense]:
        """View all expenses"""
        return self.storage.load_expenses()
    
    def view_expense(self, expense_id: str) -> Optional[Expense]:
        """View a specific expense"""
        return self.storage.get_expense_by_id(expense_id)
    
    def update_expense(
        self,
        expense_id: str,
        amount: Optional[float] = None,
        category: Optional[str] = None,
        description: Optional[str] = None,
        date: Optional[str] = None,
        tags: Optional[List[str]] = None
    ) -> Optional[Expense]:
        """Update an existing expense"""
        expenses = self.storage.load_expenses()
        
        for i, expense in enumerate(expenses):
            if expense.id == expense_id:
                if amount is not None:
                    expense.amount = amount
                if category is not None:
                    expense.category = category
                if description is not None:
                    expense.description = description
                if date is not None:
                    expense.date = date
                if tags is not None:
                    expense.tags = tags
                
                self.storage.save_expenses(expenses)
                return expense
        
        return None
    
    def delete_expense(self, expense_id: str) -> bool:
        """Delete an expense"""
        return self.storage.delete_expense(expense_id)
    
    def get_expenses_by_category(self, category: str) -> List[Expense]:
        """Get all expenses for a specific category"""
        expenses = self.storage.load_expenses()
        return [e for e in expenses if e.category.lower() == category.lower()]
    
    def get_total_expenses(self) -> float:
        """Get total of all expenses"""
        expenses = self.storage.load_expenses()
        return sum(e.amount for e in expenses)
    
    def get_expenses_by_date_range(self, start_date: str, end_date: str) -> List[Expense]:
        """Get expenses within a date range"""
        expenses = self.storage.load_expenses()
        return [
            e for e in expenses
            if start_date <= e.date <= end_date
        ]
    
    def export_all_expenses_csv(self, filename: str = None) -> str:
        """
        Export all expenses to CSV file
        
        Args:
            filename: Optional custom filename
        
        Returns:
            Path to exported CSV file
        """
        expenses = self.view_all_expenses()
        return self.csv_exporter.export_expenses_to_csv(expenses, filename)
    
    def export_expenses_by_category_csv(self, category: str, filename: str = None) -> str:
        """
        Export expenses by category to CSV file
        
        Args:
            category: Category to filter by
            filename: Optional custom filename
        
        Returns:
            Path to exported CSV file
        """
        expenses = self.view_all_expenses()
        return self.csv_exporter.export_expenses_by_category_csv(expenses, category, filename)
    
    def export_expenses_by_date_range_csv(
        self,
        start_date: str,
        end_date: str,
        filename: str = None
    ) -> str:
        """
        Export expenses by date range to CSV file
        
        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            filename: Optional custom filename
        
        Returns:
            Path to exported CSV file
        """
        expenses = self.view_all_expenses()
        return self.csv_exporter.export_expenses_by_date_range_csv(
            expenses,
            start_date,
            end_date,
            filename
        )
