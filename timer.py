"""
Timer functionality for tracking time spent on tasks
"""

import uuid
import os
import json
from datetime import datetime

class TimeLog:
    def __init__(self, task_id, task_name, start_time=None, end_time=None, id=None):
        self.id = id if id else str(uuid.uuid4())
        self.task_id = task_id
        self.task_name = task_name
        self.start_time = start_time if start_time else datetime.now()
        self.end_time = end_time
    
    def stop(self):
        """Stop the timer"""
        self.end_time = datetime.now()
    
    def to_dict(self):
        """Convert time log to dictionary for storage"""
        return {
            "id": self.id,
            "task_id": self.task_id,
            "task_name": self.task_name,
            "start_time": self.start_time,
            "end_time": self.end_time
        }

class Timer:
    def __init__(self, database):
        self.database = database
        self.current_time_log = None
        self.is_running = False
        
        # Track accumulated time per task
        self.task_accumulated_seconds = {}  # Daily tracking
        self.task_monthly_seconds = {}      # Monthly tracking
        self.task_total_seconds = {}        # Total all-time tracking
        
        # Track current day and month for reset
        self.current_day = datetime.now().day
        self.current_month = datetime.now().month
        self.current_year = datetime.now().year
        
        # Last timed task for UI reference
        self.last_task_id = None
        
        # Timer state file path
        self.timer_state_file = os.path.join(self.database.data_dir, "timer_state.json")
        
        # Load saved timer state if available
        self._load_timer_state()
    
    def start(self, task):
        """Start timing a task"""
        if self.is_running:
            self.stop()
            
        # Check if day or month changed and handle resets
        self._check_day_month_change()
        
        # Initialize tracking dictionaries for this task if needed
        if task.id not in self.task_accumulated_seconds:
            self.task_accumulated_seconds[task.id] = 0
        if task.id not in self.task_monthly_seconds:
            self.task_monthly_seconds[task.id] = 0
        if task.id not in self.task_total_seconds:
            self.task_total_seconds[task.id] = 0
            
        # Create new time log
        self.current_time_log = TimeLog(
            task_id=task.id,
            task_name=task.name
        )
        
        self.is_running = True
        self.last_task_id = task.id
        return self.current_time_log
    
    def stop(self):
        """Stop timing the current task"""
        if not self.is_running:
            return None
        
        # Check if day or month has changed during timing
        self._check_day_month_change()
            
        self.current_time_log.stop()
        
        # Calculate elapsed time
        elapsed = self.current_time_log.end_time - self.current_time_log.start_time
        elapsed_seconds = elapsed.total_seconds()
        task_id = self.current_time_log.task_id
        
        # Ensure dictionaries are initialized
        if task_id not in self.task_accumulated_seconds:
            self.task_accumulated_seconds[task_id] = 0
        if task_id not in self.task_monthly_seconds:
            self.task_monthly_seconds[task_id] = 0
        if task_id not in self.task_total_seconds:
            self.task_total_seconds[task_id] = 0
        
        # Add to daily, monthly, and total accumulated time
        self.task_accumulated_seconds[task_id] += elapsed_seconds
        self.task_monthly_seconds[task_id] += elapsed_seconds
        self.task_total_seconds[task_id] += elapsed_seconds
        
        # Save time log to database
        self.database.save_time_log(self.current_time_log.to_dict())
        
        stopped_log = self.current_time_log
        
        # Mark as not running but retain the current_time_log for reference
        self.is_running = False
        
        return stopped_log
    
    def get_current_task_id(self):
        """Get the ID of the currently timed task"""
        if self.is_running and self.current_time_log:
            return self.current_time_log.task_id
        return self.last_task_id  # Return last timed task if not running
        
    def get_accumulated_time(self, task_id=None):
        """Get the daily accumulated time in seconds for the specified task
        or current task if no task_id is provided"""
        
        # Default to current task if not specified
        if task_id is None:
            task_id = self.get_current_task_id()
        
        if not task_id or task_id not in self.task_accumulated_seconds:
            return 0
            
        # Get base accumulated time for this task
        accumulated = self.task_accumulated_seconds[task_id]
        
        # If this is the currently running task, add the current session time
        if self.is_running and self.current_time_log and self.current_time_log.task_id == task_id:
            current_elapsed = (datetime.now() - self.current_time_log.start_time).total_seconds()
            return accumulated + current_elapsed
        
        return accumulated
    
    def get_monthly_time(self, task_id=None):
        """Get the monthly accumulated time in seconds for a task"""
        # Check if day or month has changed
        self._check_day_month_change()
        
        # Default to current task if not specified
        if task_id is None:
            task_id = self.get_current_task_id()
        
        if not task_id or task_id not in self.task_monthly_seconds:
            return 0
            
        # Get base monthly accumulated time for this task
        accumulated = self.task_monthly_seconds[task_id]
        
        # If this is the currently running task, add the current session time
        if self.is_running and self.current_time_log and self.current_time_log.task_id == task_id:
            current_elapsed = (datetime.now() - self.current_time_log.start_time).total_seconds()
            return accumulated + current_elapsed
        
        return accumulated
    
    def get_total_time(self, task_id=None):
        """Get the all-time accumulated time in seconds for a task"""
        # Default to current task if not specified
        if task_id is None:
            task_id = self.get_current_task_id()
        
        if not task_id or task_id not in self.task_total_seconds:
            return 0
            
        # Get base total accumulated time for this task
        accumulated = self.task_total_seconds[task_id]
        
        # If this is the currently running task, add the current session time
        if self.is_running and self.current_time_log and self.current_time_log.task_id == task_id:
            current_elapsed = (datetime.now() - self.current_time_log.start_time).total_seconds()
            return accumulated + current_elapsed
        
        return accumulated
        
    def get_task_time(self, task_id):
        """Get the daily accumulated time for a specific task"""
        return self.get_accumulated_time(task_id)
        
    def reset_task_time(self, task_id):
        """Reset the daily accumulated time for a specific task"""
        if task_id in self.task_accumulated_seconds:
            self.task_accumulated_seconds[task_id] = 0
            return True
        return False
        
    def _check_day_month_change(self):
        """Check if day or month has changed and reset appropriate counters"""
        now = datetime.now()
        day_changed = False
        month_changed = False
        
        # Check if day has changed
        if now.day != self.current_day:
            # Reset daily counters
            self.task_accumulated_seconds = {}
            self.current_day = now.day
            day_changed = True
            
        # Check if month has changed
        if now.month != self.current_month or now.year != self.current_year:
            # Reset monthly counters
            self.task_monthly_seconds = {}
            self.current_month = now.month
            self.current_year = now.year
            month_changed = True
            
        return day_changed, month_changed
        
    def simulate_day_change(self):
        """For testing: simulate a day change by forcing the timer to think it's a new day"""
        self.current_day = (datetime.now().day - 1) % 28 + 1  # Ensure we get a different day
        return self._check_day_month_change()
        
    def simulate_month_change(self):
        """For testing: simulate a month change by forcing the timer to think it's a new month"""
        self.current_month = (datetime.now().month - 1) % 12 + 1  # Ensure we get a different month
        return self._check_day_month_change()
        
    def save_timer_state(self):
        """Save current timer state to file"""
        # If timer is running, stop it first to save current progress
        was_running = False
        if self.is_running:
            was_running = True
            self.stop()
        
        # Prepare state data
        state = {
            "day": self.current_day,
            "month": self.current_month,
            "year": self.current_year,
            "daily_time": self.task_accumulated_seconds,
            "monthly_time": self.task_monthly_seconds,
            "total_time": self.task_total_seconds,
            "last_task_id": self.last_task_id
        }
        
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(self.timer_state_file), exist_ok=True)
        
        # Save to file
        with open(self.timer_state_file, 'w') as f:
            json.dump(state, f)
            
        # Restart timer if it was running before
        if was_running and self.last_task_id:
            task = self.database.get_task(self.last_task_id)
            if task:
                self.start(task)
                
        return True
    
    def _load_timer_state(self):
        """Load timer state from file"""
        if not os.path.exists(self.timer_state_file):
            return False
            
        try:
            with open(self.timer_state_file, 'r') as f:
                state = json.load(f)
                
            # Check if the day has changed since last save
            today = datetime.now()
            day_changed = False
            month_changed = False
            
            # Check for day change
            if today.day != state.get("day") or today.month != state.get("month") or today.year != state.get("year"):
                # Reset daily counters if day changed
                if today.day != state.get("day") or today.month != state.get("month") or today.year != state.get("year"):
                    state["daily_time"] = {}
                    day_changed = True
                
                # Reset monthly counters if month changed
                if today.month != state.get("month") or today.year != state.get("year"):
                    state["monthly_time"] = {}
                    month_changed = True
            
            # Restore state
            self.task_accumulated_seconds = state.get("daily_time", {})
            self.task_monthly_seconds = state.get("monthly_time", {})
            self.task_total_seconds = state.get("total_time", {})
            self.last_task_id = state.get("last_task_id")
            
            # Update current day/month/year
            self.current_day = today.day
            self.current_month = today.month
            self.current_year = today.year
            
            # Log change detection
            if day_changed:
                print(f"Day changed: Reset daily timers")
            if month_changed:
                print(f"Month changed: Reset monthly timers")
                
            return True
        except (json.JSONDecodeError, KeyError, FileNotFoundError):
            # If any error occurs, use default values
            return False