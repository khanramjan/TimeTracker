# Time Tracker App

A Windows desktop application built with Python and CustomTkinter for tracking time spent on different tasks.

## Features

- Create, edit, and delete tasks
- Start and stop timer for tracking work time on tasks
- View daily and monthly time tracking statistics
- Data persistence - your tasks and time logs are saved locally

## Requirements

- Python 3.7+
- CustomTkinter
- Pillow
- tkcalendar

## Installation

1. Clone this repository or download the source code
2. Install the required packages:

```
pip install customtkinter pillow tkcalendar
```

3. Run the application:

```
python main.py
```

## Usage

1. Add tasks using the "Add Task" button
2. Select a task from the list and use the Start/Stop button to track your time
3. View your daily and monthly statistics in the Stats tab
4. All your data is automatically saved to a local file

## Project Structure

- `main.py` - Entry point for the application
- `app.py` - Main application class
- `task_manager.py` - Task management functionality
- `timer.py` - Timer functionality
- `database.py` - Data persistence functionality
- `ui/` - UI components
- `data/` - Directory where data is stored

## License

This project is open-source, feel free to modify and distribute as needed.