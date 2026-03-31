"""Gradio GUI for Expense Tracker"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

import gradio as gr
from typing import List, Tuple
from src.services.expense_manager import ExpenseManager
from src.utils.formatters import format_expenses_table, format_expense_summary
from src.utils.validators import validate_amount, validate_date, validate_category

# Initialize the expense manager
manager = ExpenseManager()

# Valid categories
VALID_CATEGORIES = ["Food", "Transport", "Entertainment", "Utilities", "Other"]


def add_expense_fn(amount: float, category: str, description: str, date: str, tags: str) -> str:
    """Add a new expense"""
    try:
        # Validate inputs
        if not validate_amount(amount):
            return "❌ Error: Amount must be a positive number."
        
        if not validate_category(category, VALID_CATEGORIES):
            return f"❌ Error: Category must be one of {VALID_CATEGORIES}."
        
        if not description or len(description.strip()) == 0:
            return "❌ Error: Description cannot be empty."
        
        if not validate_date(date):
            return "❌ Error: Invalid date format. Use YYYY-MM-DD."
        
        # Parse tags
        tags_list = [tag.strip() for tag in tags.split(",")] if tags.strip() else []
        
        # Add expense
        expense = manager.add_expense(
            amount=amount,
            category=category,
            description=description,
            date=date,
            tags=tags_list
        )
        
        return f"""✅ Expense added successfully!

ID: {expense.id}
Amount: ${expense.amount:.2f}
Category: {expense.category}
Description: {expense.description}
Date: {expense.date}
Tags: {', '.join(expense.tags) if expense.tags else 'None'}"""
    
    except Exception as e:
        return f"❌ Error: {str(e)}"


def view_all_expenses_fn() -> str:
    """View all expenses"""
    try:
        expenses = manager.view_all_expenses()
        
        if not expenses:
            return "✓ No expenses found."
        
        return format_expenses_table(expenses)
    
    except Exception as e:
        return f"❌ Error: {str(e)}"


def view_expense_details_fn(expense_id: str) -> str:
    """View a specific expense"""
    try:
        if not expense_id or len(expense_id.strip()) == 0:
            return "❌ Error: Please provide an Expense ID."
        
        expense = manager.view_expense(expense_id.strip())
        
        if not expense:
            return f"❌ Error: Expense with ID '{expense_id}' not found."
        
        tags_str = ", ".join(expense.tags) if expense.tags else "None"
        
        return f"""📋 EXPENSE DETAILS

ID:          {expense.id}
Amount:      ${expense.amount:.2f}
Category:    {expense.category}
Description: {expense.description}
Date:        {expense.date}
Tags:        {tags_str}
Created At:  {expense.created_at}"""
    
    except Exception as e:
        return f"❌ Error: {str(e)}"


def update_expense_fn(
    expense_id: str,
    amount: float = None,
    category: str = None,
    description: str = None,
    date: str = None,
    tags: str = None
) -> str:
    """Update an existing expense"""
    try:
        if not expense_id or len(expense_id.strip()) == 0:
            return "❌ Error: Please provide an Expense ID."
        
        expense = manager.view_expense(expense_id.strip())
        
        if not expense:
            return f"❌ Error: Expense with ID '{expense_id}' not found."
        
        # Validate inputs only if provided
        if amount is not None and amount > 0 and not validate_amount(amount):
            return "❌ Error: Amount must be a positive number."
        
        if category and not validate_category(category, VALID_CATEGORIES):
            return f"❌ Error: Category must be one of {VALID_CATEGORIES}."
        
        if date and not validate_date(date):
            return "❌ Error: Invalid date format. Use YYYY-MM-DD."
        
        # Parse tags
        tags_list = [tag.strip() for tag in tags.split(",")] if tags and tags.strip() else None
        
        # Update expense
        updated_expense = manager.update_expense(
            expense_id=expense_id.strip(),
            amount=amount if amount and amount > 0 else None,
            category=category if category else None,
            description=description if description else None,
            date=date if date else None,
            tags=tags_list
        )
        
        if updated_expense:
            tags_str = ", ".join(updated_expense.tags) if updated_expense.tags else "None"
            return f"""✅ Expense updated successfully!

ID:          {updated_expense.id}
Amount:      ${updated_expense.amount:.2f}
Category:    {updated_expense.category}
Description: {updated_expense.description}
Date:        {updated_expense.date}
Tags:        {tags_str}"""
        else:
            return "❌ Error: Failed to update expense."
    
    except Exception as e:
        return f"❌ Error: {str(e)}"


def delete_expense_fn(expense_id: str) -> str:
    """Delete an expense"""
    try:
        if not expense_id or len(expense_id.strip()) == 0:
            return "❌ Error: Please provide an Expense ID."
        
        expense = manager.view_expense(expense_id.strip())
        
        if not expense:
            return f"❌ Error: Expense with ID '{expense_id}' not found."
        
        if manager.delete_expense(expense_id.strip()):
            return f"""✅ Expense deleted successfully!

Deleted Expense:
ID: {expense.id}
Amount: ${expense.amount:.2f}
Category: {expense.category}
Description: {expense.description}"""
        else:
            return "❌ Error: Failed to delete expense."
    
    except Exception as e:
        return f"❌ Error: {str(e)}"


def view_by_category_fn(category: str) -> str:
    """View expenses by category"""
    try:
        if not category or len(category.strip()) == 0:
            return "❌ Error: Please provide a category."
        
        if not validate_category(category, VALID_CATEGORIES):
            return f"❌ Error: Category must be one of {VALID_CATEGORIES}."
        
        expenses = manager.get_expenses_by_category(category.strip())
        
        if not expenses:
            return f"✓ No expenses found for category '{category}'."
        
        total = sum(e.amount for e in expenses)
        
        result = f"📊 EXPENSES FOR {category.upper()}\n"
        result += f"Total: ${total:.2f}\n"
        result += f"Count: {len(expenses)}\n\n"
        result += format_expenses_table(expenses)
        
        return result
    
    except Exception as e:
        return f"❌ Error: {str(e)}"


def view_total_expenses_fn() -> str:
    """View total expenses summary"""
    try:
        expenses = manager.view_all_expenses()
        
        if not expenses:
            return "✓ No expenses found."
        
        total = manager.get_total_expenses()
        average = total / len(expenses)
        
        # Group by category
        category_totals = {}
        for expense in expenses:
            if expense.category not in category_totals:
                category_totals[expense.category] = 0
            category_totals[expense.category] += expense.amount
        
        result = f"""📈 TOTAL EXPENSES SUMMARY

Total Amount:      ${total:.2f}
Number of Expenses: {len(expenses)}
Average per Expense: ${average:.2f}

BREAKDOWN BY CATEGORY:
"""
        
        for category, amount in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
            percentage = (amount / total) * 100
            result += f"\n  {category:<15} ${amount:>10.2f}  ({percentage:>5.1f}%)"
        
        return result
    
    except Exception as e:
        return f"❌ Error: {str(e)}"


def view_by_date_range_fn(start_date: str, end_date: str) -> str:
    """View expenses within a date range"""
    try:
        if not start_date or not end_date:
            return "❌ Error: Please provide both start and end dates."
        
        if not validate_date(start_date):
            return f"❌ Error: Invalid start date format. Use YYYY-MM-DD."
        
        if not validate_date(end_date):
            return f"❌ Error: Invalid end date format. Use YYYY-MM-DD."
        
        if start_date > end_date:
            return "❌ Error: Start date must be before end date."
        
        expenses = manager.get_expenses_by_date_range(start_date, end_date)
        
        if not expenses:
            return f"✓ No expenses found between {start_date} and {end_date}."
        
        total = sum(e.amount for e in expenses)
        
        result = f"📅 EXPENSES FROM {start_date} TO {end_date}\n"
        result += f"Total: ${total:.2f}\n"
        result += f"Count: {len(expenses)}\n\n"
        result += format_expenses_table(expenses)
        
        return result
    
    except Exception as e:
        return f"❌ Error: {str(e)}"


def export_all_csv_fn() -> str:
    """Export all expenses to CSV"""
    try:
        filepath = manager.export_all_expenses_csv()
        return f"""✅ CSV Export Successful!

📁 File saved at: {filepath}

You can download this file and open it in Excel or any spreadsheet application."""
    
    except Exception as e:
        return f"❌ Error exporting to CSV: {str(e)}"


def export_category_csv_fn(category: str) -> str:
    """Export expenses by category to CSV"""
    try:
        if not category or len(category.strip()) == 0:
            return "❌ Error: Please select a category."
        
        if not validate_category(category, VALID_CATEGORIES):
            return f"❌ Error: Category must be one of {VALID_CATEGORIES}."
        
        filepath = manager.export_expenses_by_category_csv(category)
        return f"""✅ CSV Export Successful!

📁 File saved at: {filepath}
📊 Category: {category}

You can download this file and open it in Excel or any spreadsheet application."""
    
    except Exception as e:
        return f"❌ Error exporting to CSV: {str(e)}"


def export_date_range_csv_fn(start_date: str, end_date: str) -> str:
    """Export expenses by date range to CSV"""
    try:
        if not start_date or not end_date:
            return "❌ Error: Please provide both start and end dates."
        
        if not validate_date(start_date):
            return "❌ Error: Invalid start date format. Use YYYY-MM-DD."
        
        if not validate_date(end_date):
            return "❌ Error: Invalid end date format. Use YYYY-MM-DD."
        
        if start_date > end_date:
            return "❌ Error: Start date must be before end date."
        
        filepath = manager.export_expenses_by_date_range_csv(start_date, end_date)
        return f"""✅ CSV Export Successful!

📁 File saved at: {filepath}
📅 Date Range: {start_date} to {end_date}

You can download this file and open it in Excel or any spreadsheet application."""
    
    except Exception as e:
        return f"❌ Error exporting to CSV: {str(e)}"


def create_gradio_interface():
    """Create the Gradio interface for the expense tracker"""
    
    with gr.Blocks(title="Expense Tracker", theme=gr.themes.Soft()) as demo:
        
        gr.Markdown("# 💰 Expense Tracker Application")
        gr.Markdown("Manage your expenses efficiently with our easy-to-use interface")
        
        with gr.Tabs():
            # Tab 1: Add Expense
            with gr.TabItem("➕ Add Expense"):
                gr.Markdown("### Add a new expense to your tracker")
                
                with gr.Row():
                    amount = gr.Number(
                        label="Amount ($)",
                        value=0,
                        minimum=0,
                        info="Enter the expense amount"
                    )
                    category = gr.Dropdown(
                        choices=VALID_CATEGORIES,
                        label="Category",
                        info="Select expense category"
                    )
                
                description = gr.Textbox(
                    label="Description",
                    placeholder="Enter description of the expense",
                    lines=2
                )
                
                with gr.Row():
                    date = gr.Textbox(
                        label="Date (YYYY-MM-DD)",
                        placeholder="2025-11-14",
                        info="Leave empty for today's date"
                    )
                    tags = gr.Textbox(
                        label="Tags (comma-separated)",
                        placeholder="work, important, urgent",
                        info="Optional: separate tags with commas"
                    )
                
                add_btn = gr.Button("Add Expense", variant="primary", size="lg")
                add_output = gr.Textbox(label="Result", interactive=False, lines=5)
                
                add_btn.click(
                    fn=add_expense_fn,
                    inputs=[amount, category, description, date, tags],
                    outputs=add_output
                )
            
            # Tab 2: View All Expenses
            with gr.TabItem("📋 View All Expenses"):
                gr.Markdown("### View all your expenses")
                
                view_all_btn = gr.Button("Refresh Expenses", variant="primary")
                all_expenses_output = gr.Textbox(label="Expenses", interactive=False, lines=15)
                
                view_all_btn.click(
                    fn=view_all_expenses_fn,
                    outputs=all_expenses_output
                )
            
            # Tab 3: View Expense Details
            with gr.TabItem("🔍 View Details"):
                gr.Markdown("### View details of a specific expense")
                
                expense_id = gr.Textbox(
                    label="Expense ID",
                    placeholder="Enter the expense ID",
                    info="UUID format (8-4-4-4-12)"
                )
                
                view_detail_btn = gr.Button("View Details", variant="primary")
                detail_output = gr.Textbox(label="Expense Details", interactive=False, lines=10)
                
                view_detail_btn.click(
                    fn=view_expense_details_fn,
                    inputs=expense_id,
                    outputs=detail_output
                )
            
            # Tab 4: Update Expense
            with gr.TabItem("✏️ Update Expense"):
                gr.Markdown("### Update an existing expense")
                
                update_id = gr.Textbox(
                    label="Expense ID",
                    placeholder="Enter the expense ID to update"
                )
                
                with gr.Row():
                    update_amount = gr.Number(
                        label="New Amount ($)",
                        value=None,
                        minimum=0,
                        info="Leave 0 to skip"
                    )
                    update_category = gr.Dropdown(
                        choices=[None] + VALID_CATEGORIES,
                        label="New Category",
                        info="Leave empty to skip"
                    )
                
                update_description = gr.Textbox(
                    label="New Description",
                    placeholder="Leave empty to skip",
                    lines=2
                )
                
                with gr.Row():
                    update_date = gr.Textbox(
                        label="New Date",
                        placeholder="Leave empty to skip"
                    )
                    update_tags = gr.Textbox(
                        label="New Tags",
                        placeholder="Leave empty to skip"
                    )
                
                update_btn = gr.Button("Update Expense", variant="primary")
                update_output = gr.Textbox(label="Result", interactive=False, lines=8)
                
                update_btn.click(
                    fn=update_expense_fn,
                    inputs=[update_id, update_amount, update_category, update_description, update_date, update_tags],
                    outputs=update_output
                )
            
            # Tab 5: Delete Expense
            with gr.TabItem("🗑️ Delete Expense"):
                gr.Markdown("### Delete an expense from your tracker")
                
                delete_id = gr.Textbox(
                    label="Expense ID",
                    placeholder="Enter the expense ID to delete"
                )
                
                delete_btn = gr.Button("Delete Expense", variant="stop", size="lg")
                delete_output = gr.Textbox(label="Result", interactive=False, lines=8)
                
                delete_btn.click(
                    fn=delete_expense_fn,
                    inputs=delete_id,
                    outputs=delete_output
                )
            
            # Tab 6: Filter by Category
            with gr.TabItem("📊 By Category"):
                gr.Markdown("### View expenses for a specific category")
                
                filter_category = gr.Dropdown(
                    choices=VALID_CATEGORIES,
                    label="Select Category"
                )
                
                category_btn = gr.Button("View Category", variant="primary")
                category_output = gr.Textbox(label="Results", interactive=False, lines=12)
                
                category_btn.click(
                    fn=view_by_category_fn,
                    inputs=filter_category,
                    outputs=category_output
                )
            
            # Tab 7: Date Range Filter
            with gr.TabItem("📅 Date Range"):
                gr.Markdown("### View expenses within a date range")
                
                with gr.Row():
                    range_start = gr.Textbox(
                        label="Start Date",
                        placeholder="YYYY-MM-DD",
                        value="2025-01-01"
                    )
                    range_end = gr.Textbox(
                        label="End Date",
                        placeholder="YYYY-MM-DD",
                        value="2025-12-31"
                    )
                
                range_btn = gr.Button("View Range", variant="primary")
                range_output = gr.Textbox(label="Results", interactive=False, lines=12)
                
                range_btn.click(
                    fn=view_by_date_range_fn,
                    inputs=[range_start, range_end],
                    outputs=range_output
                )
            
            # Tab 8: Summary
            with gr.TabItem("📈 Summary"):
                gr.Markdown("### View your expense summary and statistics")
                
                summary_btn = gr.Button("Generate Summary", variant="primary", size="lg")
                summary_output = gr.Textbox(label="Summary", interactive=False, lines=15)
                
                summary_btn.click(
                    fn=view_total_expenses_fn,
                    outputs=summary_output
                )
            
            # Tab 9: Export to CSV
            with gr.TabItem("📥 Export to CSV"):
                gr.Markdown("### Export your expenses to CSV format")
                
                with gr.Tabs():
                    # Export All
                    with gr.TabItem("Export All"):
                        gr.Markdown("Export all expenses to a CSV file")
                        export_all_btn = gr.Button("Export All Expenses", variant="primary", size="lg")
                        export_all_output = gr.Textbox(label="Export Result", interactive=False, lines=6)
                        
                        export_all_btn.click(
                            fn=export_all_csv_fn,
                            outputs=export_all_output
                        )
                    
                    # Export by Category
                    with gr.TabItem("Export by Category"):
                        gr.Markdown("Export expenses for a specific category")
                        export_cat = gr.Dropdown(
                            choices=VALID_CATEGORIES,
                            label="Select Category"
                        )
                        export_cat_btn = gr.Button("Export Category", variant="primary")
                        export_cat_output = gr.Textbox(label="Export Result", interactive=False, lines=6)
                        
                        export_cat_btn.click(
                            fn=export_category_csv_fn,
                            inputs=export_cat,
                            outputs=export_cat_output
                        )
                    
                    # Export by Date Range
                    with gr.TabItem("Export Date Range"):
                        gr.Markdown("Export expenses for a specific date range")
                        export_range_start = gr.Textbox(
                            label="Start Date",
                            placeholder="YYYY-MM-DD",
                            value="2025-01-01"
                        )
                        export_range_end = gr.Textbox(
                            label="End Date",
                            placeholder="YYYY-MM-DD",
                            value="2025-12-31"
                        )
                        export_range_btn = gr.Button("Export Date Range", variant="primary")
                        export_range_output = gr.Textbox(label="Export Result", interactive=False, lines=6)
                        
                        export_range_btn.click(
                            fn=export_date_range_csv_fn,
                            inputs=[export_range_start, export_range_end],
                            outputs=export_range_output
                        )
                
                gr.Markdown("""
                **📌 Note:** 
                - CSV files are saved in the `exports/` folder in your project directory
                - You can open them with Excel, Google Sheets, or any text editor
                - Files are automatically named with timestamps to avoid overwrites
                """)
    
    return demo


def launch_gui():
    """Launch the Gradio interface"""
    demo = create_gradio_interface()
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
        show_error=True
    )


if __name__ == "__main__":
    launch_gui()
