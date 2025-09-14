"""
Database handler for storing and retrieving task and time tracking data
"""

import os
import json
from datetime import datetime, date, timedelta

class Database:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.tasks_file = os.path.join(data_dir, "tasks.json")
        self.time_logs_file = os.path.join(data_dir, "time_logs.json")
        
        # Initialize files if they don't exist
        self._initialize_files()
        
    def _initialize_files(self):
        """Initialize data files if they don't exist"""
        # Create tasks file
        if not os.path.exists(self.tasks_file):
            with open(self.tasks_file, 'w') as f:
                json.dump([], f)
                
        # Create time logs file
        if not os.path.exists(self.time_logs_file):
            with open(self.time_logs_file, 'w') as f:
                json.dump([], f)
    
    def get_tasks(self):
        """Get all tasks"""
        try:
            with open(self.tasks_file, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def save_tasks(self, tasks):
        """Save all tasks"""
        with open(self.tasks_file, 'w') as f:
            json.dump(tasks, f)
            
    def get_task(self, task_id):
        """Get a specific task by ID"""
        tasks = self.get_tasks()
        for task in tasks:
            if task.get('id') == task_id:
                return task
        return None
    
    def get_time_logs(self):
        """Get all time logs"""
        try:
            with open(self.time_logs_file, 'r') as f:
                logs = json.load(f)
                # Convert string dates back to datetime objects
                for log in logs:
                    log['start_time'] = datetime.fromisoformat(log['start_time']) if log['start_time'] else None
                    log['end_time'] = datetime.fromisoformat(log['end_time']) if log['end_time'] else None
                return logs
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def save_time_log(self, time_log):
        """Save a new time log"""
        try:
            with open(self.time_logs_file, 'r') as f:
                logs = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            logs = []
        
        # Convert datetime objects to strings for JSON serialization
        serializable_log = time_log.copy()
        if isinstance(time_log['start_time'], datetime):
            serializable_log['start_time'] = time_log['start_time'].isoformat()
        
        if isinstance(time_log['end_time'], datetime):
            serializable_log['end_time'] = time_log['end_time'].isoformat()
        
        logs.append(serializable_log)
        
        with open(self.time_logs_file, 'w') as f:
            json.dump(logs, f)
    
    def update_time_log(self, time_log_id, end_time):
        """Update an existing time log with end time"""
        try:
            with open(self.time_logs_file, 'r') as f:
                logs = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            logs = []
            
        # Find and update the log
        for log in logs:
            if log['id'] == time_log_id:
                log['end_time'] = end_time.isoformat() if isinstance(end_time, datetime) else end_time
                break
        
        with open(self.time_logs_file, 'w') as f:
            json.dump(logs, f)
    
    def get_daily_stats(self, day=None):
        """Get time tracking statistics for a specific day"""
        if day is None:
            day = date.today()
            
        logs = self.get_time_logs()
        daily_logs = []
        
        for log in logs:
            if log['start_time'] and log['end_time']:
                log_date = log['start_time'].date()
                
                if log_date == day:
                    daily_logs.append(log)
        
        return self._calculate_stats(daily_logs)
    
    def get_monthly_stats(self, month=None, year=None):
        """Get time tracking statistics for a specific month"""
        if month is None:
            month = date.today().month
            
        if year is None:
            year = date.today().year
            
        logs = self.get_time_logs()
        monthly_logs = []
        
        for log in logs:
            if log['start_time'] and log['end_time']:
                log_date = log['start_time'].date()
                
                if log_date.month == month and log_date.year == year:
                    monthly_logs.append(log)
        
        return self._calculate_stats(monthly_logs)
        
    def get_weekly_stats(self, start_date=None):
        """Get time tracking statistics for a specific week"""
        if start_date is None:
            # Get start of current week (Monday)
            today = date.today()
            start_date = today - timedelta(days=today.weekday())
        elif isinstance(start_date, str):
            # If we received a string date, convert it
            start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
        elif hasattr(start_date, 'date') and callable(getattr(start_date, 'date')):
            # If we have a datetime object, convert to date
            start_date = start_date.date()
        
        # Calculate end date (Sunday)
        end_date = start_date + timedelta(days=6)
            
        logs = self.get_time_logs()
        weekly_logs = []
        
        for log in logs:
            if log['start_time'] and log['end_time']:
                # Ensure we have a date object for comparison
                if isinstance(log['start_time'], datetime):
                    log_date = log['start_time'].date()
                else:
                    continue  # Skip if we can't get a valid date
                
                if start_date <= log_date <= end_date:
                    weekly_logs.append(log)
        
        return self._calculate_stats(weekly_logs)
    
    def _calculate_stats(self, logs):
        """Calculate statistics from a list of time logs"""
        if not logs:
            return {
                'total_time': timedelta(0),
                'tasks': {}
            }
        
        total_time = timedelta(0)
        task_times = {}
        
        for log in logs:
            if log['start_time'] and log['end_time']:
                duration = log['end_time'] - log['start_time']
                total_time += duration
                
                if log['task_id'] in task_times:
                    task_times[log['task_id']]['time'] += duration
                else:
                    task_times[log['task_id']] = {
                        'task_id': log['task_id'],
                        'task_name': log['task_name'],
                        'time': duration
                    }
        
        return {
            'total_time': total_time,
            'tasks': task_times
        }