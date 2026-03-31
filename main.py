"""Application entry point"""

import sys
from pathlib import Path

# Add src directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

from src.ui.cli import ExpenseTrackerCLI


def main():
    """Main entry point for the expense tracker application"""
    try:
        print("\n" + "="*50)
        print("   WELCOME TO EXPENSE TRACKER APPLICATION")
        print("="*50)
        
        # Initialize and run the CLI
        cli = ExpenseTrackerCLI()
        cli.run()
    
    except KeyboardInterrupt:
        print("\n\n✗ Application interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
