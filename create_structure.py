import os
from pathlib import Path

# Define the project root directory
project_root = Path(r"c:\Users\ankit\Documents\expense-tracker")

# Define all directories to create
directories = [
    "expense_tracker_env",
    "src",
    "src/models",
    "src/services",
    "src/storage",
    "src/utils",
    "src/ui",
    "tests",
    "data",
    "exports",
]

# Define all files to create with their initial content
files = {
    "src/__init__.py": "",
    "src/models/__init__.py": "",
    "src/models/expense.py": '"""Expense data model"""\n\nclass Expense:\n    """Expense data class"""\n    pass\n',
    "src/services/__init__.py": "",
    "src/services/expense_manager.py": '"""Core expense operations"""\n\nclass ExpenseManager:\n    """Manages expense operations"""\n    pass\n',
    "src/storage/__init__.py": "",
    "src/storage/storage_handler.py": '"""JSON file operations"""\n\nclass StorageHandler:\n    """Handles data persistence"""\n    pass\n',
    "src/utils/__init__.py": "",
    "src/utils/validators.py": '"""Input validation utilities"""\n',
    "src/utils/formatters.py": '"""Display formatting utilities"""\n',
    "src/ui/__init__.py": "",
    "src/ui/cli.py": '"""Command-line interface"""\n',
    "src/ui/gui.py": '"""Tkinter GUI (Phase 3)"""\n',
    "tests/__init__.py": "",
    "tests/test_expense.py": '"""Test cases for expense model"""\n',
    "tests/test_expense_manager.py": '"""Test cases for expense manager"""\n',
    "tests/test_storage.py": '"""Test cases for storage handler"""\n',
    "tests/test_validators.py": '"""Test cases for validators"""\n',
    "data/.gitkeep": "",
    "exports/.gitkeep": "",
    "main.py": '"""Application entry point"""\n\nif __name__ == "__main__":\n    pass\n',
    "requirements.txt": "# Project dependencies\n",
    ".gitignore": "expense_tracker_env/\n__pycache__/\n*.pyc\n.pytest_cache/\ndata/expenses.json\n",
}

def create_project_structure():
    """Create all directories and files for the expense tracker project"""
    
    # Create all directories
    print("Creating directories...")
    for directory in directories:
        dir_path = project_root / directory
        dir_path.mkdir(parents=True, exist_ok=True)
        print(f"✓ Created: {dir_path}")
    
    # Create all files
    print("\nCreating files...")
    for file_path, content in files.items():
        full_path = project_root / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_text(content, encoding="utf-8")
        print(f"✓ Created: {full_path}")
    
    print("\n✅ Project structure created successfully!")
    print(f"📁 Project root: {project_root}")

if __name__ == "__main__":
    create_project_structure()