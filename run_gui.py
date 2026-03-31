"""Script to run the Gradio GUI"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

if __name__ == "__main__":
    from src.ui.gui import launch_gui
    
    print("\n" + "="*50)
    print("   STARTING EXPENSE TRACKER GUI")
    print("="*50)
    print("\n✓ Launching Gradio interface...")
    print("📱 Open your browser at: http://127.0.0.1:7860\n")
    
    try:
        launch_gui()
    except KeyboardInterrupt:
        print("\n\n✓ Application closed.")