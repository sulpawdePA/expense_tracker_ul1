"""Display formatting utilities"""

from typing import List
from src.models.expense import Expense


def format_expense(expense: Expense) -> str:
    """
    Format a single expense for display
    
    Args:
        expense: The Expense object to format
    
    Returns:
        Formatted string representation of the expense
    """
    tags_str = ", ".join(expense.tags) if expense.tags else "None"
    
    formatted = f"""
    ID:          {expense.id}
    Amount:      ${expense.amount:.2f}
    Category:    {expense.category}
    Description: {expense.description}
    Date:        {expense.date}
    Tags:        {tags_str}
    Created At:  {expense.created_at}
    """
    
    return formatted.strip()


def format_expenses_table(expenses: List[Expense]) -> str:
    """
    Format multiple expenses as a table for display
    
    Args:
        expenses: List of Expense objects to format
    
    Returns:
        Formatted table string
    """
    if not expenses:
        return "No expenses to display."
    
    # Header
    header = f"{'ID':<36} {'Amount':>10} {'Category':<15} {'Description':<25} {'Date':<12}"
    separator = "-" * 98
    
    lines = [header, separator]
    
    # Rows
    for expense in expenses:
        # Truncate description if too long
        description = expense.description[:22] + "..." if len(expense.description) > 25 else expense.description
        
        row = f"{expense.id:<36} ${expense.amount:>8.2f}  {expense.category:<15} {description:<25} {expense.date:<12}"
        lines.append(row)
    
    lines.append(separator)
    
    return "\n".join(lines)


def format_expense_summary(expenses: List[Expense]) -> str:
    """
    Format expense summary statistics
    
    Args:
        expenses: List of Expense objects
    
    Returns:
        Formatted summary string
    """
    if not expenses:
        return "No expenses to summarize."
    
    total = sum(e.amount for e in expenses)
    average = total / len(expenses)
    
    # Group by category
    category_totals = {}
    for expense in expenses:
        if expense.category not in category_totals:
            category_totals[expense.category] = 0
        category_totals[expense.category] += expense.amount
    
    summary = f"""
    ╔══════════════════════════════════════╗
    ║      EXPENSE SUMMARY REPORT          ║
    ╠══════════════════════════════════════╣
    ║ Total Expenses:        ${total:>20.2f} ║
    ║ Number of Expenses:    {len(expenses):>20} ║
    ║ Average per Expense:   ${average:>20.2f} ║
    ╚══════════════════════════════════════╝
    
    BREAKDOWN BY CATEGORY:
    """
    
    for category, amount in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
        percentage = (amount / total) * 100
        summary += f"\n    {category:<15} ${amount:>10.2f}  ({percentage:>5.1f}%)"
    
    return summary


def format_expense_detailed(expense: Expense) -> str:
    """
    Format a single expense with detailed information
    
    Args:
        expense: The Expense object to format
    
    Returns:
        Detailed formatted string representation
    """
    tags_str = ", ".join(expense.tags) if expense.tags else "No tags"
    
    detailed = f"""
    ╔════════════════════════════════════════════╗
    ║         EXPENSE DETAILS                    ║
    ╠════════════════════════════════════════════╣
    ║ ID:                  {expense.id}
    ║ Amount:              ${expense.amount:.2f}
    ║ Category:            {expense.category}
    ║ Description:         {expense.description}
    ║ Date:                {expense.date}
    ║ Tags:                {tags_str}
    ║ Created At:          {expense.created_at}
    ╚════════════════════════════════════════════╝
    """
    
    return detailed.strip()


def format_category_report(category: str, expenses: List[Expense]) -> str:
    """
    Format expenses grouped by category
    
    Args:
        category: The category name
        expenses: List of Expense objects for that category
    
    Returns:
        Formatted category report string
    """
    if not expenses:
        return f"No expenses found for category '{category}'."
    
    total = sum(e.amount for e in expenses)
    
    report = f"""
    ╔══════════════════════════════════════╗
    ║  EXPENSES FOR {category.upper():<27} ║
    ╠══════════════════════════════════════╣
    ║ Count:  {len(expenses):<31} ║
    ║ Total:  ${total:>30.2f} ║
    ╚══════════════════════════════════════╝
    """
    
    report += "\n" + format_expenses_table(expenses)
    
    return report


def format_date_range_report(start_date: str, end_date: str, expenses: List[Expense]) -> str:
    """
    Format expenses for a date range
    
    Args:
        start_date: Start date (YYYY-MM-DD)
        end_date: End date (YYYY-MM-DD)
        expenses: List of Expense objects in the range
    
    Returns:
        Formatted date range report string
    """
    if not expenses:
        return f"No expenses found between {start_date} and {end_date}."
    
    total = sum(e.amount for e in expenses)
    
    report = f"""
    ╔══════════════════════════════════════╗
    ║  EXPENSES ({start_date} to {end_date})
    ╠══════════════════════════════════════╣
    ║ Count:  {len(expenses):<31} ║
    ║ Total:  ${total:>30.2f} ║
    ╚══════════════════════════════════════╝
    """
    
    report += "\n" + format_expenses_table(expenses)
    
    return report
