# TimeTracker Distribution Guide

## Contents
- TimeTracker.exe - The standalone application executable
- TimeTracker_Installer - A simple installer package

## Distribution Options

### Option 1: Direct Distribution
You can directly share the `TimeTracker.exe` file from the `dist` folder. Users can run it without installation.

### Option 2: Installer Distribution
1. Share the entire `TimeTracker_Installer` folder
2. Users should run the `Install.bat` file, which will:
   - Create a desktop shortcut to the application
   - Show a brief installation confirmation

## Application Features
- **Task Management**: Create, edit and delete tasks
- **Time Tracking**: Start and stop time tracking for tasks
- **Statistics**: View daily and monthly time reports
- **Data Storage**: All data is stored locally on the user's computer

## Technical Information

The executable was created using PyInstaller with the following command:
```
pyinstaller --onefile --windowed --name "TimeTracker" --icon timetracker_icon.ico --noconsole main.py
```

This produces a standalone executable that does not require Python or any additional dependencies to be installed.

## Data Storage
The application creates a `data` folder in the same directory as the executable where it stores:
- `tasks.json` - Task information
- `time_logs.json` - Time tracking logs

## Customization
If you want to modify and redistribute the application:
1. Edit the source code
2. Regenerate the executable using PyInstaller
3. Update the installer files as needed