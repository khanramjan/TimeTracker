# TimeTracker

<img src="https://img.shields.io/badge/Python-3.7+-blue.svg" alt="Python Version"> <img src="https://img.shields.io/badge/Platform-Windows-brightgreen.svg" alt="Platform">

TimeTracker is a desktop application designed to help you monitor and manage time spent on different tasks and projects. Built with Python and CustomTkinter, it provides a clean, modern interface for efficient time management.

## ✨ Features

- **Task Management** - Create, edit and delete tasks with custom colors
- **Time Tracking** - Start and stop timers for precise time measurement
- **Statistics & Reports** - View daily, weekly and monthly time summaries
- **Data Persistence** - All data is saved locally with JSON storage
- **Modern UI** - Clean and intuitive interface using CustomTkinter

## 📋 Requirements

- Python 3.7+
- CustomTkinter
- Pillow (PIL)
- tkcalendar

## 🚀 Installation

### Option 1: Download the Executable

1. Download the latest TimeTracker installer from the Releases section
2. Run the installer and follow the prompts

### Option 2: Run from Source

```bash
# Clone the repository
git clone https://github.com/khanramjan/TimeTracker.git

# Navigate to the project directory
cd TimeTracker

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## 🔧 Usage

1. **Creating Tasks**
   - Click the "+" button to add a new task
   - Fill in the task details and select a color

2. **Tracking Time**
   - Select a task from the list
   - Click the "Start Timer" button to begin tracking
   - Click "Stop Timer" when you're finished

3. **Viewing Statistics**
   - Navigate to the "Stats" tab
   - View daily, weekly, or monthly time breakdowns

## 📁 Project Structure

```
TimeTracker/
├── app.py             # Main application window
├── database.py        # Data storage and retrieval
├── main.py            # Entry point
├── task_manager.py    # Task management logic
├── timer.py           # Timer functionality
├── ui/                # UI components
│   ├── task_list.py   # Task list view
│   ├── task_detail.py # Task detail view
│   ├── task_dialog.py # Task creation/editing dialog
│   └── stats_view.py  # Statistics view
└── data/              # Data storage directory
```

## 🛠️ Building the Executable

The application can be built into a standalone executable using PyInstaller:

```bash
# Install PyInstaller if needed
pip install pyinstaller

# Build the executable
pyinstaller --onefile --windowed --name "TimeTracker" --icon timetracker_icon.ico --noconsole main.py
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is released under the MIT License.

## 📞 Contact

Ramjan Khan - [@khanramjan](https://github.com/khanramjan)

Project Link: [https://github.com/khanramjan/TimeTracker](https://github.com/khanramjan/TimeTracker)