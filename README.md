expense_tracker/
│
├── expense_tracker_env/          # Virtual environment (auto-generated)
│
├── src/                          # Source code directory
│   ├── __init__.py              # Makes src a Python package
│   ├── models/                   # Data models
│   │   ├── __init__.py
│   │   └── expense.py           # Expense data class
│   │
│   ├── services/                 # Business logic
│   │   ├── __init__.py
│   │   └── expense_manager.py   # Core expense operations
│   │
│   ├── storage/                  # Data persistence
│   │   ├── __init__.py
│   │   └── storage_handler.py   # JSON file operations
│   │
│   ├── utils/                    # Helper functions
│   │   ├── __init__.py
│   │   ├── validators.py        # Input validation
│   │   └── formatters.py        # Display formatting
│   │
│   └── ui/                       # User interfaces
│       ├── __init__.py
│       ├── cli.py               # Command-line interface
│       └── gui.py               # Tkinter GUI (Phase 3)
│
├── tests/                        # Test cases
│   ├── __init__.py
│   ├── test_expense.py
│   ├── test_expense_manager.py
│   ├── test_storage.py
│   └── test_validators.py
│
├── data/                         # Data storage
│   └── expenses.json            # Expense data (auto-generated)
│
├── exports/                      # CSV exports folder
│   └── .gitkeep                 # Keep folder in git
│
├── main.py                       # Application entry point
├── requirements.txt              # Project dependencies
├── README.md                     # Project documentation
└── .gitignore                    # Git ignore file