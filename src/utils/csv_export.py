"""CSV export utilities for expenses"""

import csv
from pathlib import Path
from typing import List
from datetime import datetime
from src.models.expense import Expense


class CSVExporter:
    """Handles CSV export operations"""
    
    def __init__(self, export_dir: str = "exports"):
        self.export_dir = Path(export_dir)
        self.export_dir.mkdir(parents=True, exist_ok=True)
    
    def export_expenses_to_csv(self, expenses: List[Expense], filename: str = None) -> str:
        """
        Export expenses to CSV file
        
        Args:
            expenses: List of Expense objects to export
            filename: Optional custom filename (default: expenses_YYYY-MM-DD.csv)
        
        Returns:
            Path to the exported CSV file
        """
        if not expenses:
            raise ValueError("No expenses to export.")
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"expenses_{timestamp}.csv"
        
        filepath = self.export_dir / filename
        
        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = [
                    'ID',
                    'Amount',
                    'Category',
                    'Description',
                    'Date',
                    'Tags',
                    'Created At'
                ]
                
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for expense in expenses:
                    writer.writerow({
                        'ID': expense.id,
                        'Amount': f"${expense.amount:.2f}",
                        'Category': expense.category,
                        'Description': expense.description,
                        'Date': expense.date,
                        'Tags': ', '.join(expense.tags) if expense.tags else 'None',
                        'Created At': expense.created_at
                    })
            
            return str(filepath)
        
        except Exception as e:
            raise Exception(f"Error exporting to CSV: {str(e)}")
    
    def export_expenses_by_category_csv(
        self,
        expenses: List[Expense],
        category: str,
        filename: str = None
    ) -> str:
        """
        Export expenses filtered by category to CSV
        
        Args:
            expenses: List of all Expense objects
            category: Category to filter by
            filename: Optional custom filename
        
        Returns:
            Path to the exported CSV file
        """
        filtered_expenses = [e for e in expenses if e.category.lower() == category.lower()]
        
        if not filtered_expenses:
            raise ValueError(f"No expenses found for category '{category}'.")
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"expenses_{category}_{timestamp}.csv"
        
        return self.export_expenses_to_csv(filtered_expenses, filename)
    
    def export_expenses_by_date_range_csv(
        self,
        expenses: List[Expense],
        start_date: str,
        end_date: str,
        filename: str = None
    ) -> str:
        """
        Export expenses filtered by date range to CSV
        
        Args:
            expenses: List of all Expense objects
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            filename: Optional custom filename
        
        Returns:
            Path to the exported CSV file
        """
        filtered_expenses = [
            e for e in expenses
            if start_date <= e.date <= end_date
        ]
        
        if not filtered_expenses:
            raise ValueError(f"No expenses found between {start_date} and {end_date}.")
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"expenses_{start_date}_to_{end_date}_{timestamp}.csv"
        
        return self.export_expenses_to_csv(filtered_expenses, filename)