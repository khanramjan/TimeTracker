"""
Task manager functionality
"""

import uuid
from datetime import datetime

class Task:
    def __init__(self, name, description="", id=None, color="#1f6aa5"):
        self.id = id if id else str(uuid.uuid4())
        self.name = name
        self.description = description
        self.color = color
        self.created_at = datetime.now()
    
    def to_dict(self):
        """Convert task to dictionary for storage"""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "color": self.color,
            "created_at": self.created_at.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a Task object from dictionary data"""
        task = cls(
            name=data["name"],
            description=data.get("description", ""),
            id=data["id"],
            color=data.get("color", "#1f6aa5")
        )
        task.created_at = datetime.fromisoformat(data["created_at"])
        return task

class TaskManager:
    def __init__(self, database):
        self.database = database
        self.tasks = []
        self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from database"""
        task_data = self.database.get_tasks()
        self.tasks = [Task.from_dict(task) for task in task_data]
    
    def save_tasks(self):
        """Save tasks to database"""
        task_data = [task.to_dict() for task in self.tasks]
        self.database.save_tasks(task_data)
    
    def add_task(self, name, description="", color="#1f6aa5"):
        """Add a new task"""
        task = Task(name=name, description=description, color=color)
        self.tasks.append(task)
        self.save_tasks()
        return task
    
    def update_task(self, task_id, name=None, description=None, color=None):
        """Update an existing task"""
        for task in self.tasks:
            if task.id == task_id:
                if name is not None:
                    task.name = name
                if description is not None:
                    task.description = description
                if color is not None:
                    task.color = color
                self.save_tasks()
                return task
        return None
    
    def delete_task(self, task_id):
        """Delete a task"""
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                self.save_tasks()
                return True
        return False
    
    def get_task(self, task_id):
        """Get a task by ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self):
        """Get all tasks"""
        return self.tasks