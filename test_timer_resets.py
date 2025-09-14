"""
Test script to verify timer resets on day/month change
"""

import os
import subprocess
import sys

# Set test mode environment variable
os.environ['TIME_TRACKER_TEST_MODE'] = '1'

# Launch the application
print("Launching Time Tracker in test mode...")
print("You will see 'Sim Day' and 'Sim Month' buttons in the status bar")
print("Test Instructions:")
print("1. Create a task and start timing it")
print("2. After a few seconds, stop the timer")
print("3. Note the daily and monthly time values")
print("4. Click 'Sim Day' button - daily time should reset to 0")
print("5. Click 'Sim Month' button - monthly time should reset to 0")

# Run the main application
if __name__ == "__main__":
    try:
        subprocess.run([sys.executable, "main.py"])
    except KeyboardInterrupt:
        print("Test completed.")