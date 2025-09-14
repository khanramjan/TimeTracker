"""
Main application entry point
"""

import sys
import os
from app import TimeTrackerApp

if __name__ == "__main__":
    # Create data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)
    
    # Launch the application
    app = TimeTrackerApp()
    app.mainloop()