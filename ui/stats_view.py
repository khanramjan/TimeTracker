"""
Stats UI component for displaying time tracking statistics
"""

import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from datetime import datetime, date, timedelta

class StatsView(ctk.CTkFrame):
    def __init__(self, master, database, **kwargs):
        super().__init__(master, **kwargs)
        
        self.database = database
        self.current_date = date.today()
        self.current_month = date.today().month
        self.current_year = date.today().year
        # Initialize the current week start date (Monday of the current week)
        self.current_week_start = date.today() - timedelta(days=date.today().weekday())
        
        self._init_ui()
        self._update_stats()
    
    def _init_ui(self):
        """Initialize UI components"""
        self.grid_columnconfigure(0, weight=1)
        
        # Tabs for daily, weekly, and monthly views
        self.tab_view = ctk.CTkTabview(self)
        self.tab_view.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        # Daily tab
        self.daily_tab = self.tab_view.add("Daily")
        self.daily_tab.grid_columnconfigure(0, weight=1)
        
        # Daily date selector
        date_frame = ctk.CTkFrame(self.daily_tab)
        date_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        ctk.CTkLabel(date_frame, text="Select Date:").grid(row=0, column=0, padx=5, pady=5)
        
        # Create date picker using dropdowns
        date_selector_frame = ctk.CTkFrame(date_frame)
        date_selector_frame.grid(row=0, column=1, padx=5, pady=5)
        
        # Day dropdown
        days = [str(i) for i in range(1, 32)]
        self.day_var = tk.StringVar(value=str(self.current_date.day))
        self.day_dropdown = ctk.CTkOptionMenu(
            date_selector_frame,
            variable=self.day_var,
            values=days,
            width=60
        )
        self.day_dropdown.grid(row=0, column=0, padx=2)
        self.day_dropdown.configure(command=lambda _: self._on_date_dropdown_changed())
        
        # Month dropdown (numbers)
        months = [str(i) for i in range(1, 13)]
        self.day_month_var = tk.StringVar(value=str(self.current_date.month))
        self.day_month_dropdown = ctk.CTkOptionMenu(
            date_selector_frame,
            variable=self.day_month_var,
            values=months,
            width=60
        )
        self.day_month_dropdown.grid(row=0, column=1, padx=2)
        self.day_month_dropdown.configure(command=lambda _: self._on_date_dropdown_changed())
        
        # Year dropdown
        years = [str(year) for year in range(2020, 2031)]
        self.day_year_var = tk.StringVar(value=str(self.current_date.year))
        self.day_year_dropdown = ctk.CTkOptionMenu(
            date_selector_frame,
            variable=self.day_year_var,
            values=years,
            width=80
        )
        self.day_year_dropdown.grid(row=0, column=2, padx=2)
        self.day_year_dropdown.configure(command=lambda _: self._on_date_dropdown_changed())
        
        # Daily stats frame
        self.daily_stats_frame = ctk.CTkFrame(self.daily_tab)
        self.daily_stats_frame.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
        self.daily_stats_frame.grid_columnconfigure(1, weight=1)
        
        # Weekly tab
        self.weekly_tab = self.tab_view.add("Weekly")
        self.weekly_tab.grid_columnconfigure(0, weight=1)
        
        # Weekly date selector
        week_frame = ctk.CTkFrame(self.weekly_tab)
        week_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        ctk.CTkLabel(week_frame, text="Select Week:").grid(row=0, column=0, padx=5, pady=5)
        
        # Week navigation
        week_nav_frame = ctk.CTkFrame(week_frame)
        week_nav_frame.grid(row=0, column=1, padx=5, pady=5)
        
        ctk.CTkButton(
            week_nav_frame,
            text="◀",
            width=25,
            command=self._prev_week
        ).grid(row=0, column=0)
        
        self.week_label = ctk.CTkLabel(
            week_nav_frame, 
            text=self._get_week_range_text(self.current_week_start)
        )
        self.week_label.grid(row=0, column=1, padx=10)
        
        ctk.CTkButton(
            week_nav_frame,
            text="▶",
            width=25,
            command=self._next_week
        ).grid(row=0, column=2)
        
        # Weekly stats frame
        self.weekly_stats_frame = ctk.CTkFrame(self.weekly_tab)
        self.weekly_stats_frame.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
        self.weekly_stats_frame.grid_columnconfigure(1, weight=1)
        
        # Monthly tab
        self.monthly_tab = self.tab_view.add("Monthly")
        self.monthly_tab.grid_columnconfigure(0, weight=1)
        
        # Monthly date selector
        month_frame = ctk.CTkFrame(self.monthly_tab)
        month_frame.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        ctk.CTkLabel(month_frame, text="Select Month:").grid(row=0, column=0, padx=5, pady=5)
        
        # Month dropdown
        months = ["January", "February", "March", "April", "May", "June", 
                 "July", "August", "September", "October", "November", "December"]
        self.month_var = tk.StringVar(value=months[self.current_month - 1])
        self.month_dropdown = ctk.CTkOptionMenu(
            month_frame,
            variable=self.month_var,
            values=months,
            command=self._on_month_changed
        )
        self.month_dropdown.grid(row=0, column=1, padx=5, pady=5)
        
        # Year selector
        year_frame = ctk.CTkFrame(month_frame)
        year_frame.grid(row=0, column=2, padx=10, pady=5)
        
        ctk.CTkButton(
            year_frame,
            text="◀",
            width=25,
            command=self._prev_year
        ).grid(row=0, column=0)
        
        self.year_label = ctk.CTkLabel(year_frame, text=str(self.current_year))
        self.year_label.grid(row=0, column=1, padx=10)
        
        ctk.CTkButton(
            year_frame,
            text="▶",
            width=25,
            command=self._next_year
        ).grid(row=0, column=2)
        
        # Monthly stats frame
        self.monthly_stats_frame = ctk.CTkFrame(self.monthly_tab)
        self.monthly_stats_frame.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
        self.monthly_stats_frame.grid_columnconfigure(1, weight=1)
    
    def _on_date_dropdown_changed(self):
        """Handle date change in the dropdown selectors"""
        try:
            day = int(self.day_var.get())
            month = int(self.day_month_var.get())
            year = int(self.day_year_var.get())
            
            # Handle invalid dates (e.g., February 30)
            max_day = 31
            if month in [4, 6, 9, 11]:
                max_day = 30
            elif month == 2:
                # Leap year calculation
                if year % 400 == 0 or (year % 100 != 0 and year % 4 == 0):
                    max_day = 29
                else:
                    max_day = 28
            
            day = min(day, max_day)
            self.day_var.set(str(day))
            
            self.current_date = date(year, month, day)
            self._update_stats()
        except (ValueError, TypeError):
            # If values are invalid, do nothing
            pass
    
    def _on_month_changed(self, month):
        """Handle month change in the dropdown"""
        months = ["January", "February", "March", "April", "May", "June", 
                 "July", "August", "September", "October", "November", "December"]
        self.current_month = months.index(month) + 1
        self._update_stats()
    
    def _prev_year(self):
        """Go to previous year"""
        self.current_year -= 1
        self.year_label.configure(text=str(self.current_year))
        self._update_stats()
    
    def _next_year(self):
        """Go to next year"""
        self.current_year += 1
        self.year_label.configure(text=str(self.current_year))
        self._update_stats()
    
    def _update_stats(self):
        """Update all statistics"""
        self._update_daily_stats()
        self._update_weekly_stats()
        self._update_monthly_stats()
    
    def _get_week_range_text(self, start_date):
        """Generate text showing the week range (Monday to Sunday)"""
        end_date = start_date + timedelta(days=6)
        return f"{start_date.strftime('%b %d')} - {end_date.strftime('%b %d, %Y')}"
    
    def _prev_week(self):
        """Go to previous week"""
        self.current_week_start -= timedelta(days=7)
        self.week_label.configure(text=self._get_week_range_text(self.current_week_start))
        self._update_weekly_stats()
    
    def _next_week(self):
        """Go to next week"""
        self.current_week_start += timedelta(days=7)
        self.week_label.configure(text=self._get_week_range_text(self.current_week_start))
        self._update_weekly_stats()
        
    def _update_weekly_stats(self):
        """Update weekly statistics display"""
        # Clear existing widgets
        for widget in self.weekly_stats_frame.winfo_children():
            widget.destroy()
        
        # Get weekly stats
        stats = self.database.get_weekly_stats(self.current_week_start)
        
        if not stats or not stats['tasks']:
            ctk.CTkLabel(
                self.weekly_stats_frame,
                text="No time tracked for this week."
            ).grid(row=0, column=0, padx=10, pady=10, columnspan=2)
            return
        
        # Total time
        ctk.CTkLabel(
            self.weekly_stats_frame,
            text="Total Time:",
            font=("Roboto", 14, "bold")
        ).grid(row=0, column=0, padx=5, pady=10, sticky="w")
        
        total_hours = self._format_timedelta(stats['total_time'])
        ctk.CTkLabel(
            self.weekly_stats_frame,
            text=total_hours,
            font=("Roboto", 14, "bold")
        ).grid(row=0, column=1, padx=5, pady=10, sticky="e")
        
        # Task breakdown
        ctk.CTkLabel(
            self.weekly_stats_frame,
            text="Time per Task:",
            font=("Roboto", 14)
        ).grid(row=1, column=0, padx=5, pady=5, sticky="w", columnspan=2)
        
        # Separator
        separator = ctk.CTkFrame(self.weekly_stats_frame, height=1, fg_color="gray")
        separator.grid(row=2, column=0, padx=5, pady=5, sticky="ew", columnspan=2)
        
        # Task list
        row = 3
        for task_id, task_data in stats['tasks'].items():
            ctk.CTkLabel(
                self.weekly_stats_frame,
                text=task_data['task_name']
            ).grid(row=row, column=0, padx=5, pady=2, sticky="w")
            
            task_hours = self._format_timedelta(task_data['time'])
            ctk.CTkLabel(
                self.weekly_stats_frame,
                text=task_hours
            ).grid(row=row, column=1, padx=5, pady=2, sticky="e")
            
            row += 1
    
    def _update_daily_stats(self):
        """Update daily statistics display"""
        # Clear existing widgets
        for widget in self.daily_stats_frame.winfo_children():
            widget.destroy()
        
        # Get daily stats
        stats = self.database.get_daily_stats(self.current_date)
        
        if not stats or not stats['tasks']:
            ctk.CTkLabel(
                self.daily_stats_frame,
                text="No time tracked for this day."
            ).grid(row=0, column=0, padx=10, pady=10, columnspan=2)
            return
        
        # Total time
        ctk.CTkLabel(
            self.daily_stats_frame,
            text="Total Time:",
            font=("Roboto", 14, "bold")
        ).grid(row=0, column=0, padx=5, pady=10, sticky="w")
        
        total_hours = self._format_timedelta(stats['total_time'])
        ctk.CTkLabel(
            self.daily_stats_frame,
            text=total_hours,
            font=("Roboto", 14, "bold")
        ).grid(row=0, column=1, padx=5, pady=10, sticky="e")
        
        # Task breakdown
        ctk.CTkLabel(
            self.daily_stats_frame,
            text="Time per Task:",
            font=("Roboto", 14)
        ).grid(row=1, column=0, padx=5, pady=5, sticky="w", columnspan=2)
        
        # Separator
        separator = ctk.CTkFrame(self.daily_stats_frame, height=1, fg_color="gray")
        separator.grid(row=2, column=0, padx=5, pady=5, sticky="ew", columnspan=2)
        
        # Task list
        row = 3
        for task_id, task_data in stats['tasks'].items():
            ctk.CTkLabel(
                self.daily_stats_frame,
                text=task_data['task_name']
            ).grid(row=row, column=0, padx=5, pady=2, sticky="w")
            
            task_hours = self._format_timedelta(task_data['time'])
            ctk.CTkLabel(
                self.daily_stats_frame,
                text=task_hours
            ).grid(row=row, column=1, padx=5, pady=2, sticky="e")
            
            row += 1
    
    def _update_monthly_stats(self):
        """Update monthly statistics display"""
        # Clear existing widgets
        for widget in self.monthly_stats_frame.winfo_children():
            widget.destroy()
        
        # Get monthly stats
        stats = self.database.get_monthly_stats(self.current_month, self.current_year)
        
        if not stats or not stats['tasks']:
            ctk.CTkLabel(
                self.monthly_stats_frame,
                text="No time tracked for this month."
            ).grid(row=0, column=0, padx=10, pady=10, columnspan=2)
            return
        
        # Total time
        ctk.CTkLabel(
            self.monthly_stats_frame,
            text="Total Time:",
            font=("Roboto", 14, "bold")
        ).grid(row=0, column=0, padx=5, pady=10, sticky="w")
        
        total_hours = self._format_timedelta(stats['total_time'])
        ctk.CTkLabel(
            self.monthly_stats_frame,
            text=total_hours,
            font=("Roboto", 14, "bold")
        ).grid(row=0, column=1, padx=5, pady=10, sticky="e")
        
        # Task breakdown
        ctk.CTkLabel(
            self.monthly_stats_frame,
            text="Time per Task:",
            font=("Roboto", 14)
        ).grid(row=1, column=0, padx=5, pady=5, sticky="w", columnspan=2)
        
        # Separator
        separator = ctk.CTkFrame(self.monthly_stats_frame, height=1, fg_color="gray")
        separator.grid(row=2, column=0, padx=5, pady=5, sticky="ew", columnspan=2)
        
        # Task list
        row = 3
        for task_id, task_data in stats['tasks'].items():
            ctk.CTkLabel(
                self.monthly_stats_frame,
                text=task_data['task_name']
            ).grid(row=row, column=0, padx=5, pady=2, sticky="w")
            
            task_hours = self._format_timedelta(task_data['time'])
            ctk.CTkLabel(
                self.monthly_stats_frame,
                text=task_hours
            ).grid(row=row, column=1, padx=5, pady=2, sticky="e")
            
            row += 1
    
    def _format_timedelta(self, td):
        """Format a timedelta object into a readable string (HH:MM:SS format)"""
        if not isinstance(td, timedelta):
            try:
                # Try to convert to timedelta if it's not already
                td = timedelta(seconds=float(td))
            except (ValueError, TypeError):
                return "00:00:00"
                
        total_seconds = int(td.total_seconds())
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"