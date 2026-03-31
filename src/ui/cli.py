"""Command-line interface for expense tracker"""

from datetime import datetime
from typing import Optional
from src.services.expense_manager import ExpenseManager
from src.utils.validators import validate_amount, validate_date, validate_category
from src.utils.formatters import format_expense, format_expenses_table

class ExpenseTrackerCLI:
    """Command-line interface for expense tracker"""
    
    def __init__(self):
        self.manager = ExpenseManager()
        self.running = True
    
    def display_menu(self) -> None:
        """Display main menu"""
        print("\n" + "="*50)
        print("       EXPENSE TRACKER APPLICATION")
        print("="*50)
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Expense Details")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. View Expenses by Category")
        print("7. View Total Expenses")
        print("8. View Expenses by Date Range")
        print("9. Exit")
        print("="*50)
    
    def add_expense(self) -> None:
        """Add a new expense"""
        try:
            print("\n--- ADD NEW EXPENSE ---")
            
            amount = self._get_valid_amount("Enter amount: $")
            category = self._get_valid_category("Enter category (Food/Transport/Entertainment/Utilities/Other): ")
            description = input("Enter description: ").strip()
            date = self._get_valid_date("Enter date (YYYY-MM-DD) [default: today]: ")
            tags_input = input("Enter tags (comma-separated, optional): ").strip()
            tags = [tag.strip() for tag in tags_input.split(",")] if tags_input else []
            
            expense = self.manager.add_expense(
                amount=amount,
                category=category,
                description=description,
                date=date,
                tags=tags
            )
            
            print(f"\n✓ Expense added successfully!")
            print(format_expense(expense))
        
        except Exception as e:
            print(f"\n✗ Error adding expense: {e}")
    
    def view_all_expenses(self) -> None:
        """View all expenses"""
        try:
            expenses = self.manager.view_all_expenses()
            
            if not expenses:
                print("\n✓ No expenses found.")
                return
            
            print("\n--- ALL EXPENSES ---")
            print(format_expenses_table(expenses))
            print(f"\nTotal Expenses: ${self.manager.get_total_expenses():.2f}")
        
        except Exception as e:
            print(f"\n✗ Error viewing expenses: {e}")
    
    def view_expense_details(self) -> None:
        """View a specific expense"""
        try:
            expense_id = input("\nEnter Expense ID: ").strip()
            expense = self.manager.view_expense(expense_id)
            
            if not expense:
                print(f"\n✗ Expense with ID '{expense_id}' not found.")
                return
            
            print("\n--- EXPENSE DETAILS ---")
            print(format_expense(expense))
        
        except Exception as e:
            print(f"\n✗ Error viewing expense: {e}")
    
    def update_expense(self) -> None:
        """Update an existing expense"""
        try:
            expense_id = input("\nEnter Expense ID to update: ").strip()
            expense = self.manager.view_expense(expense_id)
            
            if not expense:
                print(f"\n✗ Expense with ID '{expense_id}' not found.")
                return
            
            print("\n--- UPDATE EXPENSE ---")
            print("Leave field empty to keep current value")
            print(format_expense(expense))
            
            amount_input = input("\nEnter new amount (or press Enter to skip): ").strip()
            amount = self._get_valid_amount("Amount: $") if amount_input else None
            
            category_input = input("Enter new category (or press Enter to skip): ").strip()
            category = self._get_valid_category("Category: ") if category_input else None
            
            description = input("Enter new description (or press Enter to skip): ").strip() or None
            
            date_input = input("Enter new date (or press Enter to skip): ").strip()
            date = self._get_valid_date("Date (YYYY-MM-DD): ") if date_input else None
            
            tags_input = input("Enter new tags (comma-separated, or press Enter to skip): ").strip()
            tags = [tag.strip() for tag in tags_input.split(",")] if tags_input else None
            
            updated_expense = self.manager.update_expense(
                expense_id=expense_id,
                amount=amount,
                category=category,
                description=description,
                date=date,
                tags=tags
            )
            
            if updated_expense:
                print(f"\n✓ Expense updated successfully!")
                print(format_expense(updated_expense))
            else:
                print(f"\n✗ Failed to update expense.")
        
        except Exception as e:
            print(f"\n✗ Error updating expense: {e}")
    
    def delete_expense(self) -> None:
        """Delete an expense"""
        try:
            expense_id = input("\nEnter Expense ID to delete: ").strip()
            expense = self.manager.view_expense(expense_id)
            
            if not expense:
                print(f"\n✗ Expense with ID '{expense_id}' not found.")
                return
            
            print("\nExpense to delete:")
            print(format_expense(expense))
            
            confirm = input("\nAre you sure you want to delete this expense? (yes/no): ").strip().lower()
            
            if confirm == "yes":
                if self.manager.delete_expense(expense_id):
                    print("\n✓ Expense deleted successfully!")
                else:
                    print("\n✗ Failed to delete expense.")
            else:
                print("\n✗ Deletion cancelled.")
        
        except Exception as e:
            print(f"\n✗ Error deleting expense: {e}")
    
    def view_by_category(self) -> None:
        """View expenses by category"""
        try:
            category = self._get_valid_category("Enter category: ")
            expenses = self.manager.get_expenses_by_category(category)
            
            if not expenses:
                print(f"\n✓ No expenses found for category '{category}'.")
                return
            
            print(f"\n--- EXPENSES FOR {category.upper()} ---")
            print(format_expenses_table(expenses))
            
            total = sum(e.amount for e in expenses)
            print(f"\nTotal for {category}: ${total:.2f}")
        
        except Exception as e:
            print(f"\n✗ Error viewing expenses by category: {e}")
    
    def view_total_expenses(self) -> None:
        """View total expenses"""
        try:
            total = self.manager.get_total_expenses()
            expenses = self.manager.view_all_expenses()
            
            print("\n--- TOTAL EXPENSES SUMMARY ---")
            print(f"Total Amount: ${total:.2f}")
            print(f"Number of Expenses: {len(expenses)}")
            
            if expenses:
                average = total / len(expenses)
                print(f"Average per Expense: ${average:.2f}")
        
        except Exception as e:
            print(f"\n✗ Error calculating total: {e}")
    
    def view_by_date_range(self) -> None:
        """View expenses within a date range"""
        try:
            start_date = self._get_valid_date("Enter start date (YYYY-MM-DD): ")
            end_date = self._get_valid_date("Enter end date (YYYY-MM-DD): ")
            
            if start_date > end_date:
                print("\n✗ Start date must be before end date.")
                return
            
            expenses = self.manager.get_expenses_by_date_range(start_date, end_date)
            
            if not expenses:
                print(f"\n✓ No expenses found between {start_date} and {end_date}.")
                return
            
            print(f"\n--- EXPENSES FROM {start_date} TO {end_date} ---")
            print(format_expenses_table(expenses))
            
            total = sum(e.amount for e in expenses)
            print(f"\nTotal for date range: ${total:.2f}")
        
        except Exception as e:
            print(f"\n✗ Error viewing expenses by date range: {e}")
    
    def _get_valid_amount(self, prompt: str) -> float:
        """Get valid amount from user"""
        while True:
            try:
                amount = float(input(prompt))
                if validate_amount(amount):
                    return amount
            except ValueError:
                pass
            print("✗ Invalid amount. Please enter a positive number.")
    
    def _get_valid_date(self, prompt: str) -> str:
        """Get valid date from user"""
        while True:
            date_input = input(prompt).strip()
            
            if not date_input:
                return datetime.now().strftime("%Y-%m-%d")
            
            if validate_date(date_input):
                return date_input
            
            print("✗ Invalid date format. Please use YYYY-MM-DD.")
    
    def _get_valid_category(self, prompt: str) -> str:
        """Get valid category from user"""
        valid_categories = ["Food", "Transport", "Entertainment", "Utilities", "Other"]
        
        while True:
            category = input(prompt).strip().capitalize()
            
            if validate_category(category, valid_categories):
                return category
            
            print(f"✗ Invalid category. Choose from: {', '.join(valid_categories)}")
    
    def run(self) -> None:
        """Run the CLI application"""
        print("\n✓ Expense Tracker initialized successfully!")
        
        while self.running:
            try:
                self.display_menu()
                choice = input("Enter your choice (1-9): ").strip()
                
                if choice == "1":
                    self.add_expense()
                elif choice == "2":
                    self.view_all_expenses()
                elif choice == "3":
                    self.view_expense_details()
                elif choice == "4":
                    self.update_expense()
                elif choice == "5":
                    self.delete_expense()
                elif choice == "6":
                    self.view_by_category()
                elif choice == "7":
                    self.view_total_expenses()
                elif choice == "8":
                    self.view_by_date_range()
                elif choice == "9":
                    print("\n✓ Thank you for using Expense Tracker. Goodbye!")
                    self.running = False
                else:
                    print("\n✗ Invalid choice. Please enter a number between 1 and 9.")
            
            except KeyboardInterrupt:
                print("\n\n✗ Application interrupted by user.")
                self.running = False
            except Exception as e:
                print(f"\n✗ Unexpected error: {e}")


def main():
    """Entry point for CLI"""
    cli = ExpenseTrackerCLI()
    cli.run()


if __name__ == "__main__":
    main()