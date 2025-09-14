"""
Main application UI
"""

import customtkinter as ctk
import os
import tkinter as tk
from tkinter import ttk
from datetime import datetime

# Import components
from database import Database
from task_manager import TaskManager
from timer import Timer
from ui.task_list import TaskList
from ui.task_detail import TaskDetail
from ui.task_dialog import TaskDialog
from ui.stats_view import StatsView

class TimeTrackerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Initialize backend components
        self.database = Database()
        self.task_manager = TaskManager(self.database)
        self.timer = Timer(self.database)
        self.timer_running = False
        self.active_task_id = None
        
        # Set up UI
        self._setup_window()
        
        # Status bar (created first to ensure it exists)
        self.status_bar = ctk.CTkFrame(self, height=20, corner_radius=0)
        self.status_bar.grid(row=2, column=0, columnspan=2, sticky="ew")
        self.status_label = ctk.CTkLabel(
            self.status_bar,
            text="Ready",
            font=("Roboto", 12)
        )
        self.status_label.pack(side="left", padx=10, pady=2)
        
        # Initialize the rest of the UI
        self._init_ui()

        # Set up closing protocol
        self.protocol("WM_DELETE_WINDOW", self._on_closing)

        # Start timer update loop after UI is fully initialized
        self._update_timer()
    
    def _setup_window(self):
        """Configure the main window"""
        self.title("Time Tracker")
        self.geometry("900x600")
        self.minsize(900, 600)
        
        # Set the theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Configure grid layout
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=0, minsize=350)  # Task list - increased minimum width
        self.grid_columnconfigure(1, weight=1)               # Main content
    
    def _init_ui(self):
        """Initialize UI components"""
        # Title bar
        title_frame = ctk.CTkFrame(self, corner_radius=0, fg_color=("#d1d5db", "#2d3748"))
        title_frame.grid(row=0, column=0, columnspan=2, sticky="ew")
        
        title_label = ctk.CTkLabel(
            title_frame,
            text="Time Tracker",
            font=("Roboto", 18, "bold")
        )
        title_label.pack(side="left", padx=10, pady=10)
        
        # Timer display frame
        timer_frame = ctk.CTkFrame(title_frame, fg_color="transparent")
        timer_frame.pack(side="right", padx=10, pady=5)
        
        # Daily timer display with label
        daily_label = ctk.CTkLabel(
            timer_frame,
            text="Today:",
            font=("Roboto", 12)
        )
        daily_label.grid(row=0, column=0, sticky="e", padx=(0, 5))
        
        self.timer_label = ctk.CTkLabel(
            timer_frame,
            text="00:00:00",
            font=("Roboto", 18)
        )
        self.timer_label.grid(row=0, column=1, sticky="e")
        
        # Task list frame
        task_list_frame = ctk.CTkFrame(self)
        task_list_frame.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")
        task_list_frame.grid_rowconfigure(1, weight=1)
        task_list_frame.grid_columnconfigure(0, weight=1)
        
        # Task list header
        task_header = ctk.CTkFrame(task_list_frame)
        task_header.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        task_header.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(
            task_header,
            text="Your Tasks",
            font=("Roboto", 16, "bold")
        ).grid(row=0, column=0, padx=5, pady=5, sticky="w")
        
        add_task_btn = ctk.CTkButton(
            task_header,
            text="+",
            width=30,
            command=self._show_add_task_dialog
        )
        add_task_btn.grid(row=0, column=1, padx=5, pady=5)
        
        # Task list
        self.task_list = TaskList(
            task_list_frame,
            self.task_manager,
            self.timer
        )
        self.task_list.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")
        self.task_list.set_on_task_selected(self._on_task_selected)
        self.task_list.set_on_edit_task(self._on_edit_task)
        
        # Content tabs
        self.tabs = ctk.CTkTabview(self)
        self.tabs.grid(row=1, column=1, padx=5, pady=5, sticky="nsew")
        
        # Details tab
        details_tab = self.tabs.add("Details")
        details_tab.grid_rowconfigure(0, weight=1)
        details_tab.grid_columnconfigure(0, weight=1)
        
        # Task detail view
        self.task_detail = TaskDetail(
            details_tab,
            self.task_manager,
            self.timer
        )
        self.task_detail.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.task_detail.set_on_task_updated(self._refresh_ui)
        
        # Stats tab
        stats_tab = self.tabs.add("Stats")
        stats_tab.grid_rowconfigure(0, weight=1)
        stats_tab.grid_columnconfigure(0, weight=1)
        
        # Stats view
        self.stats_view = StatsView(
            stats_tab,
            self.database
        )
        self.stats_view.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

    def _on_edit_task(self, task):
        """Open edit dialog for a task and refresh UI after editing"""
        if not task:
            return
        dialog = TaskDialog(self, self.task_manager, on_task_created=self._on_task_edited)
        # Pre-fill with task data
        dialog.name_entry.insert(0, task.name)
        dialog.description_text.insert("0.0", task.description)
        dialog._select_color(task.color)
        dialog.edit_task = task
        self.wait_window(dialog)

    def _on_task_edited(self, task):
        self._refresh_ui()
        # Select the edited task
        self.task_list.selected_task_id = task.id
        self._on_task_selected(task)
        
        # Stats tab
        stats_tab = self.tabs.add("Stats")
        stats_tab.grid_rowconfigure(0, weight=1)
        stats_tab.grid_columnconfigure(0, weight=1)
        
        # Stats view
        self.stats_view = StatsView(
            stats_tab,
            self.database
        )
        self.stats_view.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        # Testing buttons for simulating day/month changes
        if os.environ.get('TIME_TRACKER_TEST_MODE') == '1':
            test_frame = ctk.CTkFrame(self.status_bar)
            test_frame.pack(side="right", padx=10)
            sim_day_btn = ctk.CTkButton(
                test_frame,
                text="Sim Day",
                width=80,
                height=20,
                command=self._simulate_day_change
            )
            sim_day_btn.pack(side="left", padx=5)
            sim_month_btn = ctk.CTkButton(
                test_frame,
                text="Sim Month",
                width=80,
                height=20,
                command=self._simulate_month_change
            )
            sim_month_btn.pack(side="left", padx=5)
    
    def _show_add_task_dialog(self):
        """Show the dialog to add a new task"""
        dialog = TaskDialog(self, self.task_manager, on_task_created=self._on_task_created)
        self.wait_window(dialog)
    
    def _on_task_created(self, task):
        """Handle new task creation"""
        self._refresh_ui()
        
        # Select the newly created task
        self.task_list.selected_task_id = task.id
        self._on_task_selected(task)
    
    def _on_task_selected(self, task):
        """Handle task selection"""
        self.task_detail.display_task(task)
    
    def _refresh_ui(self):
        """Refresh the UI"""
        self.task_list.refresh_tasks()
        self.task_list.update_current_task_indicator()
        
        # Also update stats if they're being viewed
        if hasattr(self, 'stats_view'):
            self.stats_view._update_stats()
    
    def _update_timer(self):
        """Update the timer display"""
        # Check for day/month changes first
        day_changed, month_changed = self.timer._check_day_month_change()
        if day_changed:
            self.status_label.configure(text="Day changed - Daily timers reset")
            # Force UI refresh to update timer displays
            self._refresh_ui()
        
        current_task_id = self.timer.get_current_task_id()
        
        # Update all task times in the list
        self._update_all_task_times()
        
        if current_task_id:
            current_task = self.task_manager.get_task(current_task_id)
            
            if current_task:
                # Get daily accumulated time
                daily_seconds = self.timer.get_accumulated_time(current_task_id)
                
                # Format daily time
                d_hours, d_remainder = divmod(int(daily_seconds), 3600)
                d_minutes, d_seconds = divmod(d_remainder, 60)
                daily_time = f"{d_hours:02d}:{d_minutes:02d}:{d_seconds:02d}"
                
                # Set text color based on timer state
                text_color = "#2fa572" if self.timer.is_running else "white"
                
                # Update displays
                self.timer_label.configure(text=daily_time, text_color=text_color)
                
                # Update status
                if self.timer.is_running:
                    self.status_label.configure(
                        text=f"Tracking time for: {current_task.name}"
                    )
                elif not day_changed and not month_changed:  # Don't overwrite day/month change message
                    self.status_label.configure(text="Ready")
            else:
                # Reset displays if task no longer exists
                self._reset_timer_displays()
        else:
            # Reset displays if no current task
            self._reset_timer_displays()
            if not day_changed and not month_changed:  # Don't overwrite day/month change message
                self.status_label.configure(text="Ready")
        
        # Schedule the next update
        self.after(1000, self._update_timer)
    
    def _reset_timer_displays(self):
        """Reset timer displays to zeros"""
        self.timer_label.configure(text="00:00:00", text_color="white")
        
    def _simulate_day_change(self):
        """Test function to simulate a day change"""
        day_changed, month_changed = self.timer.simulate_day_change()
        if day_changed:
            self.status_label.configure(text="Day changed - Daily timers reset")
        self._refresh_ui()
        
    def _simulate_month_change(self):
        """Test function to simulate a month change"""
        day_changed, month_changed = self.timer.simulate_month_change()
        if month_changed:
            self.status_label.configure(text="Month changed - Monthly timers reset")
        self._refresh_ui()
        
    def _on_closing(self):
        """Handle application closing"""
        # Stop any running timer
        if self.timer.is_running:
            self.timer.stop()
            
        # Save timer state
        self.timer.save_timer_state()
        
        # Destroy the window and exit
        self.destroy()
        
    def _update_all_task_times(self):
        """Update time display for all tasks"""
        # Get all tasks
        tasks = self.task_manager.get_all_tasks()
        current_task_id = self.timer.get_current_task_id()
        
        # Update each task's time display
        for task in tasks:
            # Get daily time
            daily_seconds = self.timer.get_task_time(task.id)
            
            if daily_seconds > 0:
                # Format daily time
                d_hours, d_remainder = divmod(int(daily_seconds), 3600)
                d_minutes, d_seconds = divmod(d_remainder, 60)
                
                # Choose format based on hours
                if d_hours > 0:
                    time_str = f"{d_hours:02d}:{d_minutes:02d}:{d_seconds:02d}"
                else:
                    time_str = f"{d_minutes:02d}:{d_seconds:02d}"
                
                # Add icon based on if task is currently running
                if self.timer.is_running and task.id == current_task_id:
                    display_text = f"⏱️ {time_str}"
                else:
                    display_text = f"⏸️ {time_str}"
                
                self.task_list.update_task_time_display(task.id, display_text)