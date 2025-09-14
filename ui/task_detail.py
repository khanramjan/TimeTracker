"""
Task detail and editing UI component
"""

import customtkinter as ctk
import tkinter as tk
from datetime import timedelta

class TaskDetail(ctk.CTkFrame):
    def __init__(self, master, task_manager, timer, **kwargs):
        super().__init__(master, **kwargs)
        
        self.task_manager = task_manager
        self.timer = timer
        self.current_task = None
        self.on_task_updated_callback = None
        
        self._init_ui()
        
    def _init_ui(self):
        """UI: Large Today timer centered, Weekly/Monthly below in a row, all centered"""
        self.grid_rowconfigure((0, 1, 2, 3, 4), weight=1)  # Equal weight for all rows
        self.grid_columnconfigure(0, weight=1)

        # Empty space at top
        top_space = ctk.CTkFrame(self, fg_color="transparent", height=50)
        top_space.grid(row=0, column=0, sticky="nsew")
        
        # Today label - positioned at the marked position (center top)
        self.today_label = ctk.CTkLabel(
            self,
            text="Today: 00:00:00",
            font=("Roboto", 40, "bold")
        )
        self.today_label.grid(row=1, column=0, padx=10, pady=(10, 10), sticky="n")

        # Timer controls (directly under the time label)
        # Create a frame to hold the buttons side by side
        timer_controls_frame = ctk.CTkFrame(self, fg_color="transparent")
        timer_controls_frame.grid(row=2, column=0, padx=10, pady=(0,10), sticky="n")
        
        self.timer_btn = ctk.CTkButton(
            timer_controls_frame,
            text="Start Timer",
            width=140,
            height=40,
            font=("Roboto", 18, "bold"),
            command=self._toggle_timer
        )
        self.timer_btn.grid(row=0, column=0, padx=(0,5), pady=0)
        
        # Add reset button
        self.reset_btn = ctk.CTkButton(
            timer_controls_frame,
            text="Reset Timer",
            width=140,
            height=40,
            font=("Roboto", 18, "bold"),
            fg_color="#BF616A",
            hover_color="#a53d2f",
            command=self._reset_timer
        )
        self.reset_btn.grid(row=0, column=1, padx=(5,0), pady=0)

        # Stats frame for weekly/monthly (horizontal row)
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.grid(row=3, column=0, sticky="nsew", padx=10)
        self.stats_frame.grid_columnconfigure(0, weight=1)
        self.stats_frame.grid_columnconfigure(1, weight=1)

        # Make weekly and monthly labels with increased width and better padding
        self.weekly_label = ctk.CTkLabel(
            self.stats_frame, 
            text="Weekly: 00:00:00", 
            font=("Roboto", 20, "bold"), 
            width=200,
            anchor="e"
        )
        self.weekly_label.grid(row=0, column=0, sticky="e", padx=(5,10), pady=(10,20))
        
        self.monthly_label = ctk.CTkLabel(
            self.stats_frame, 
            text="Monthly: 00:00:00", 
            font=("Roboto", 20, "bold"), 
            width=200,
            anchor="w"
        )
        self.monthly_label.grid(row=0, column=1, sticky="w", padx=(10,5), pady=(10,20))

        # Set UI to disabled initially
        self._set_ui_state(False)
    
    def display_task(self, task):
        """Display only time for the task in the detail view and update live, with stats"""
        self.current_task = task
        self._update_time_label()
        self._update_timer_button()
        self._update_stats_labels()
        self._set_ui_state(bool(task))
        if task:
            self._schedule_time_update()
    def _update_stats_labels(self):
        """Update weekly and monthly stats labels for the current task"""
        if not self.current_task:
            self.weekly_label.configure(text="Weekly: 00:00:00")
            self.monthly_label.configure(text="Monthly: 00:00:00")
            return

        # Get the current date for reference
        from datetime import date, timedelta as td
        today = date.today()

        # Monthly stats - use month and year as parameters
        month = today.month
        year = today.year
        stats = self.task_manager.database.get_monthly_stats(month, year)
        task_stats = stats['tasks'].get(self.current_task.id)
        
        # Get today's accumulated time for this task (which might not be in the database yet)
        today_seconds = self.timer.get_task_time(self.current_task.id)
        
        # Ensure proper time format for monthly stats
        if task_stats and 'time' in task_stats:
            # Convert to seconds then to HH:MM:SS format
            if isinstance(task_stats['time'], td):
                seconds = task_stats['time'].total_seconds()
                # Add today's time if this is a new day and not already in logs
                if today_seconds > 0:
                    seconds += today_seconds
                monthly_time = str(timedelta(seconds=int(seconds)))
            else:
                monthly_time = str(task_stats['time'])
        else:
            # If no monthly stats in logs, use today's time
            if today_seconds > 0:
                monthly_time = str(timedelta(seconds=int(today_seconds)))
            else:
                monthly_time = "00:00:00"
            
        self.monthly_label.configure(text=f"Monthly: {monthly_time}")

        # Weekly stats
        start_of_week = today - td(days=today.weekday())
        stats = self.task_manager.database.get_weekly_stats(start_of_week)
        task_stats = stats['tasks'].get(self.current_task.id)
        
        # Get today's accumulated time for this task (which might not be in the database yet)
        today_seconds = self.timer.get_task_time(self.current_task.id)
        
        # Ensure proper time format for weekly stats
        if task_stats and 'time' in task_stats:
            # Convert to seconds then to HH:MM:SS format
            if isinstance(task_stats['time'], td):
                seconds = task_stats['time'].total_seconds()
                # Add today's time if this is a new day and not already in logs
                if today_seconds > 0:
                    seconds += today_seconds
                weekly_time = str(timedelta(seconds=int(seconds)))
            else:
                weekly_time = str(task_stats['time'])
        else:
            # If no weekly stats in logs, use today's time
            if today_seconds > 0:
                weekly_time = str(timedelta(seconds=int(today_seconds)))
            else:
                weekly_time = "00:00:00"
            
        self.weekly_label.configure(text=f"Weekly: {weekly_time}")

    def _update_time_label(self):
        if self.current_task:
            seconds = self.timer.get_task_time(self.current_task.id)
            self.today_label.configure(text=f"Today: {str(timedelta(seconds=int(seconds)))}")
        else:
            self.today_label.configure(text="Today: 00:00:00")

    def _schedule_time_update(self):
        if self.current_task:
            self._update_time_label()
            self.after(1000, self._schedule_time_update)
    
    def _select_color(self, color):
        """Select a color for the task"""
        self.selected_color = color
        
        # Update color button appearance
        for button, btn_color in self.color_buttons:
            if btn_color == color:
                button.configure(border_width=2, border_color="white")
            else:
                button.configure(border_width=0)
    
    def _save_task(self):
        """Save changes to the current task"""
        if not self.current_task:
            return
            
        name = self.name_entry.get()
        description = self.description_text.get("0.0", tk.END).strip()
        
        if not name:
            # Show error
            return
            
        # Update task
        updated_task = self.task_manager.update_task(
            self.current_task.id,
            name=name,
            description=description,
            color=self.selected_color
        )
        
        # Update current task reference
        self.current_task = updated_task
        
        # Call callback if set
        if self.on_task_updated_callback:
            self.on_task_updated_callback()
    
    def _delete_task(self):
        """Delete the current task"""
        if not self.current_task:
            return
            
        # Stop timer if it's running for this task
        if self.timer.get_current_task_id() == self.current_task.id:
            self.timer.stop()
            
        # Delete task
        success = self.task_manager.delete_task(self.current_task.id)
        
        if success:
            self.current_task = None
            self._set_ui_state(False)
            
            # Call callback if set
            if self.on_task_updated_callback:
                self.on_task_updated_callback()
    
    def _toggle_timer(self):
        """Start or stop the timer for the current task"""
        if not self.current_task:
            return
            
        if self.timer.is_running:
            # Stop the timer
            if self.timer.get_current_task_id() == self.current_task.id:
                self.timer.stop()
        else:
            # Start the timer
            self.timer.start(self.current_task)
            
        # Update button
        self._update_timer_button()
        
        # Call callback if set
        if self.on_task_updated_callback:
            self.on_task_updated_callback()
    
    def _update_timer_button(self):
        """Update the timer button based on timer state"""
        if not self.timer_btn or not self.current_task:
            return
        
        # Check if this task is the one currently being timed
        is_current_task = self.current_task.id == self.timer.get_current_task_id()
        
        # Check if this task has accumulated time
        has_time = self.timer.get_task_time(self.current_task.id) > 0
            
        if self.timer.is_running and is_current_task:
            # Currently timing this task
            self.timer_btn.configure(
                text="Stop Timer",
                fg_color="#BF616A",
                hover_color="#a53d2f"
            )
        else:
            # Timer is stopped or another task is being timed
            if has_time:
                self.timer_btn.configure(
                    text="Resume Timer",
                    fg_color=("#3a7ebf", "#1f538d"),
                    hover_color=("#325882", "#14375e")
                )
            else:
                self.timer_btn.configure(
                    text="Start Timer",
                    fg_color=("#3a7ebf", "#1f538d"),
                    hover_color=("#325882", "#14375e")
                )
    
    def _set_ui_state(self, enabled):
        """Enable or disable UI elements (only timer and time label)"""
        state = "normal" if enabled else "disabled"
        self.today_label.configure(state=state)
        self.timer_btn.configure(state=state)
        self.reset_btn.configure(state=state)
    
    def _reset_timer(self):
        """Reset the daily accumulated time for the current task"""
        if not self.current_task:
            return
            
        # First stop the timer if it's running for this task
        if self.timer.is_running and self.timer.get_current_task_id() == self.current_task.id:
            self.timer.stop()
            
        # Reset the accumulated time for this task
        self.timer.reset_task_time(self.current_task.id)
            
        # Update the display
        self._update_time_label()
        self._update_timer_button()
        self._update_stats_labels()
        
        # Save the timer state
        self.timer.save_timer_state()
        
        # Call callback if set to refresh the task list
        if self.on_task_updated_callback:
            self.on_task_updated_callback()
    
    def set_on_task_updated(self, callback):
        """Set the callback for when a task is updated"""
        self.on_task_updated_callback = callback