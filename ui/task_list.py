"""
Task list UI component
"""

import customtkinter as ctk
from datetime import timedelta

class TaskList(ctk.CTkScrollableFrame):
    def __init__(self, master, task_manager, timer, **kwargs):
        super().__init__(master, **kwargs)
        
        self.task_manager = task_manager
        self.timer = timer
        self.tasks_frame = None
        self.task_widgets = {}
        self.selected_task_id = None
        self.on_task_selected_callback = None
        
        self._init_ui()
        self.refresh_tasks()
    
    def _init_ui(self):
        """Initialize UI components"""
        # Tasks frame to contain all task rows
        self.tasks_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.tasks_frame.grid(row=0, column=0, sticky="nsew")
        self.grid_columnconfigure(0, weight=1)
        
        # Make the frame fill the entire width
        self.configure(width=350)
    
    def refresh_tasks(self):
        """Refresh the task list"""
        # Clear existing tasks
        for widget in self.tasks_frame.winfo_children():
            widget.destroy()
            
        # Clear tracked widgets
        self.task_widgets = {}
            
        # Add tasks to the list
        for i, task in enumerate(self.task_manager.get_all_tasks()):
            self._create_task_row(task, i)
    
    def _create_task_row(self, task, row):
        """Create a row for a task with edit/delete and resume/stop buttons"""
        # Task frame - main container
        task_frame = ctk.CTkFrame(self.tasks_frame)
        task_frame.grid(row=row, column=0, padx=5, pady=5, sticky="ew")
        
        # Set up grid configuration - separate columns for each button to ensure they're always visible
        task_frame.grid_columnconfigure(0, weight=0, minsize=10)   # Color indicator
        task_frame.grid_columnconfigure(1, weight=1)               # Task name area (let it expand)
        task_frame.grid_columnconfigure(2, weight=0, minsize=80)   # Time display area
        task_frame.grid_columnconfigure(3, weight=0, minsize=34)   # Play/Stop button
        task_frame.grid_columnconfigure(4, weight=0, minsize=34)   # Edit button
        task_frame.grid_columnconfigure(5, weight=0, minsize=34)   # Delete button
        task_frame.grid_columnconfigure(6, weight=0, minsize=19)   # Indicator
        
        # Row for main content
        task_frame.grid_rowconfigure(0, weight=1)

        # Color indicator
        color_indicator = ctk.CTkFrame(task_frame, width=5, fg_color=task.color)
        color_indicator.grid(row=0, column=0, padx=(0, 5), sticky="ns")

        # Get task time
        is_current = self.timer.get_current_task_id() == task.id
        is_running = self.timer.is_running and is_current
        seconds = self.timer.get_task_time(task.id)
        from datetime import timedelta
        task_time = str(timedelta(seconds=int(seconds)))
        
        # Task name (truncated if needed)
        max_display_length = 18
        display_name = task.name
        if len(task.name) > max_display_length:
            display_name = task.name[:max_display_length] + "..."
            
        task_name = ctk.CTkLabel(
            task_frame, 
            text=display_name,
            font=("Roboto", 13),
            anchor="w"
        )
        task_name.grid(row=0, column=1, sticky="ew", pady=5, padx=(5,5))
        
        # Time display (separate from name)
        time_label = ctk.CTkLabel(
            task_frame,
            text=task_time,
            font=("Roboto", 11),
            anchor="e",
            width=80
        )
        time_label.grid(row=0, column=2, sticky="e", pady=5, padx=(0,5))

        # Put buttons directly in the task frame instead of a nested frame
        # This avoids potential layout issues with nested frames
        
        # Resume/Stop button
        btn_text = "⏹️" if is_running else "▶️"
        btn_fg = ("#BF616A", "#a53d2f") if is_running else ("#3a7ebf", "#1f538d")
        btn_hover = ("#a53d2f", "#8c3428") if is_running else ("#325882", "#14375e")
        timer_btn = ctk.CTkButton(
            task_frame,
            text=btn_text,
            width=30,
            height=26,
            fg_color=btn_fg,
            hover_color=btn_hover,
            command=lambda t=task: self._on_timer_btn(t)
        )
        timer_btn.grid(row=0, column=3, padx=2, sticky="e")

        # Edit button
        edit_btn = ctk.CTkButton(
            task_frame,
            text="✏️",
            width=30,
            height=26,
            fg_color="#EBCB8B",
            hover_color="#D08770",
            command=lambda t=task: self._on_edit_task(t)
        )
        edit_btn.grid(row=0, column=4, padx=2, sticky="e")

        # Delete button
        delete_btn = ctk.CTkButton(
            task_frame,
            text="🗑️",
            width=30,
            height=26,
            fg_color="#BF616A",
            hover_color="#a53d2f",
            command=lambda t=task: self._on_delete_task(t)
        )
        delete_btn.grid(row=0, column=5, padx=2, sticky="e")

        # Current task indicator icon
        indicator_text = "⏱️" if is_current else ""
        indicator = ctk.CTkLabel(
            task_frame,
            text=indicator_text,
            font=("Roboto", 12),
            width=15,
            height=26
        )
        indicator.grid(row=0, column=6, padx=2, sticky="e")

        # Save widgets for later reference
        self.task_widgets[task.id] = {
            "frame": task_frame,
            "name": task_name,
            "time_label": time_label,
            "indicator": indicator,
            "edit_btn": edit_btn,
            "delete_btn": delete_btn,
            "timer_btn": timer_btn
        }

        # Configure click event
        task_frame.bind("<Button-1>", lambda e, task_id=task.id: self._on_task_selected(task_id))
        task_name.bind("<Button-1>", lambda e, task_id=task.id: self._on_task_selected(task_id))

        # Mark as selected if it was previously selected
        if task.id == self.selected_task_id:
            # Highlighting handled in _on_task_selected; skip or implement here if needed
            pass

    def _on_timer_btn(self, task):
        """Start/stop timer for this task from the list"""
        is_current = self.timer.get_current_task_id() == task.id
        if self.timer.is_running and is_current:
            self.timer.stop()
        else:
            self.timer.start(task)
        self.refresh_tasks()
        if self.on_task_selected_callback:
            self.on_task_selected_callback(task)

    def _on_edit_task(self, task):
        """Callback for edit button - open edit dialog"""
        if hasattr(self, 'on_edit_task_callback') and self.on_edit_task_callback:
            self.on_edit_task_callback(task)

    def _on_delete_task(self, task):
        """Callback for delete button - delete task and refresh list"""
        self.task_manager.delete_task(task.id)
        self.refresh_tasks()
        # Optionally, notify selection cleared
        if self.on_task_selected_callback:
            self.on_task_selected_callback(None)

    def set_on_edit_task(self, callback):
        """Set callback for edit button"""
        self.on_edit_task_callback = callback
    
    def _on_task_selected(self, task_id):
        """Handle task selection"""
        # Clear previous selection
        if self.selected_task_id in self.task_widgets:
            self.task_widgets[self.selected_task_id]["frame"].configure(
                fg_color=("gray90", "gray25")
            )
        
        # Set new selection
        self.selected_task_id = task_id
        
        # Highlight selected task
        if task_id in self.task_widgets:
            self.task_widgets[task_id]["frame"].configure(
                fg_color=("gray80", "gray30")
            )
            
        # Call callback if set
        if self.on_task_selected_callback:
            task = self.task_manager.get_task(task_id) if task_id else None
            self.on_task_selected_callback(task)
            
    def update_current_task_indicator(self, task_id=None, time_display=None):
        """Update indicator showing which task is currently being timed (Legacy method)"""
        self.update_task_time_display(task_id, time_display)
        
        # Update all timer buttons
        current_task_id = self.timer.get_current_task_id()
        
        # Update all task timer buttons
        for task_id, widgets in self.task_widgets.items():
            if "timer_btn" in widgets:
                is_current = task_id == current_task_id
                
                if is_current and self.timer.is_running:
                    widgets["timer_btn"].configure(
                        text="⏹️",
                        fg_color=("#BF616A", "#a53d2f"),
                        hover_color=("#a53d2f", "#8c3428")
                    )
                else:
                    widgets["timer_btn"].configure(
                        text="▶️",
                        fg_color=("#3a7ebf", "#1f538d"),
                        hover_color=("#325882", "#14375e")
                    )
    
    def update_task_time_display(self, task_id, display_text=None):
        """Update time display for a specific task"""
        if not task_id or task_id not in self.task_widgets:
            return
            
        # Update the indicator icon
        is_current = self.timer.get_current_task_id() == task_id
        indicator_text = "⏱️" if is_current else ""
        self.task_widgets[task_id]["indicator"].configure(text=indicator_text)
        
        # Update just the time display
        if task_id in self.task_widgets:
            seconds = self.timer.get_task_time(task_id)
            from datetime import timedelta
            task_time = str(timedelta(seconds=int(seconds)))
            self.task_widgets[task_id]["time_label"].configure(text=task_time)
            
    def set_on_task_selected(self, callback):
        """Set the callback for when a task is selected"""
        self.on_task_selected_callback = callback