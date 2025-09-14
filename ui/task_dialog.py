"""
Task creation dialog
"""

import customtkinter as ctk
import tkinter as tk

class TaskDialog(ctk.CTkToplevel):
    def __init__(self, parent, task_manager, on_task_created=None, task=None):
        super().__init__(parent)
        self.task_manager = task_manager
        self.on_task_created = on_task_created
        self.selected_color = "#1f6aa5"
        self.edit_task = task

        # Configure window
        self.title("Edit Task" if task else "Add New Task")
        self.geometry("400x300")
        self.resizable(False, False)

        # Make the dialog modal
        self.transient(parent)
        self.grab_set()

        # Center the dialog on the parent
        self.update_idletasks()
        parent_x = parent.winfo_rootx()
        parent_y = parent.winfo_rooty()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()

        width = self.winfo_width()
        height = self.winfo_height()

        x = parent_x + (parent_width - width) // 2
        y = parent_y + (parent_height - height) // 2

        self.geometry(f"+{x}+{y}")

        self._init_ui()

        # If editing, prefill fields
        if self.edit_task:
            self.name_entry.insert(0, self.edit_task.name)
            self.description_text.insert("0.0", self.edit_task.description)
            self.selected_color = self.edit_task.color
            # Optionally update color UI if needed
    
    def _init_ui(self):
        """Initialize UI components"""
        self.grid_columnconfigure(0, weight=1)
        
        # Form frame
        form_frame = ctk.CTkFrame(self)
        form_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        form_frame.grid_columnconfigure(1, weight=1)
        
        # Task name
        ctk.CTkLabel(form_frame, text="Name:").grid(row=0, column=0, padx=5, pady=10, sticky="w")
        self.name_entry = ctk.CTkEntry(form_frame, width=250)
        self.name_entry.grid(row=0, column=1, padx=5, pady=10, sticky="ew")
        
        # Task description
        ctk.CTkLabel(form_frame, text="Description:").grid(row=1, column=0, padx=5, pady=5, sticky="nw")
        self.description_text = ctk.CTkTextbox(form_frame, height=100)
        self.description_text.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
        
        # Task color
        ctk.CTkLabel(form_frame, text="Color:").grid(row=2, column=0, padx=5, pady=10, sticky="w")
        color_frame = ctk.CTkFrame(form_frame)
        color_frame.grid(row=2, column=1, padx=5, pady=10, sticky="w")
        
        # Predefined colors
        colors = ["#1f6aa5", "#2fa572", "#a53d2f", "#8a2fa5", "#a5822f", "#5E81AC", "#BF616A"]
        self.color_buttons = []
        
        for i, color in enumerate(colors):
            color_btn = ctk.CTkButton(
                color_frame, 
                text="",
                width=25,
                height=25,
                corner_radius=12,
                fg_color=color,
                hover_color=color,
                command=lambda c=color: self._select_color(c)
            )
            color_btn.grid(row=0, column=i, padx=2)
            self.color_buttons.append((color_btn, color))
        
        # Mark first color as selected
        self._select_color(colors[0])
        
        # Buttons frame
        buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        buttons_frame.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="ew")
        buttons_frame.grid_columnconfigure(0, weight=1)
        buttons_frame.grid_columnconfigure(1, weight=1)
        
        # Cancel button
        ctk.CTkButton(
            buttons_frame, 
            text="Cancel",
            fg_color="#BF616A",
            hover_color="#a53d2f",
            command=self._cancel
        ).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        
        # Save button
        ctk.CTkButton(
            buttons_frame,
            text="Add Task",
            command=self._save_task
        ).grid(row=0, column=1, padx=10, pady=10, sticky="w")
    
    def _select_color(self, color):
        """Select a color for the task"""
        self.selected_color = color
        
        # Update color button appearance
        for button, btn_color in self.color_buttons:
            if btn_color == color:
                button.configure(border_width=2, border_color="white")
            else:
                button.configure(border_width=0)
    
    def _cancel(self):
        """Cancel the dialog"""
        print("[TaskDialog] Cancel pressed")
        self.destroy()
    
    def _save_task(self):
        """Save the task"""
        try:
            name = self.name_entry.get()
            description = self.description_text.get("0.0", tk.END).strip()
            print(f"[TaskDialog] Save pressed. Name: {name}, Desc: {description}, Color: {self.selected_color}")
            
            if not name:
                print("[TaskDialog] Name is empty, not saving.")
                return
            
            # If we're editing, update the task
            if hasattr(self, 'edit_task') and self.edit_task:
                task = self.task_manager.update_task(
                    self.edit_task.id,
                    name=name,
                    description=description,
                    color=self.selected_color
                )
                print(f"[TaskDialog] Task updated: {task}")
            else:
                # Create a new task
                task = self.task_manager.add_task(
                    name=name,
                    description=description,
                    color=self.selected_color
                )
                print(f"[TaskDialog] Task created: {task}")
            
            # Call callback if set
            if self.on_task_created and task:
                print("[TaskDialog] Calling on_task_created callback")
                self.on_task_created(task)
            
            # Close dialog
            self.destroy()
        except Exception as e:
            print(f"[TaskDialog] Exception in _save_task: {e}")