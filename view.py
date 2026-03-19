import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import Calendar
from datetime import datetime

class MainView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Smart-Task Academic Project Manager")
        self.geometry("800x600")
        self.controller = None
        
        # Notebook for Tabs
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.dashboard_frame = ttk.Frame(self.notebook)
        self.tasks_frame = ttk.Frame(self.notebook)
        self.calendar_frame = ttk.Frame(self.notebook)
        
        self.notebook.add(self.dashboard_frame, text="Dashboard")
        self.notebook.add(self.tasks_frame, text="Task Management")
        self.notebook.add(self.calendar_frame, text="Calendar")
        
        self.setup_dashboard()
        self.setup_tasks_view()
        self.setup_calendar_view()
        
    def set_controller(self, controller):
        self.controller = controller
        self.controller.load_dashboard_stats()
        self.controller.load_all_tasks()
        
    def setup_dashboard(self):
        lbl_title = ttk.Label(self.dashboard_frame, text="Welcome to Smart-Task", font=("Helvetica", 18, "bold"))
        lbl_title.pack(pady=20)
        
        self.lbl_total = ttk.Label(self.dashboard_frame, text="Total Tasks: 0", font=("Helvetica", 14))
        self.lbl_total.pack(pady=5)
        
        self.lbl_completed = ttk.Label(self.dashboard_frame, text="Completed: 0", font=("Helvetica", 14))
        self.lbl_completed.pack(pady=5)
        
        self.lbl_pending = ttk.Label(self.dashboard_frame, text="Pending: 0", font=("Helvetica", 14))
        self.lbl_pending.pack(pady=5)
        
        self.lbl_next_deadline = ttk.Label(self.dashboard_frame, text="Next Deadline: None", font=("Helvetica", 14, "bold"), foreground="red")
        self.lbl_next_deadline.pack(pady=20)
        
    def update_dashboard(self, stats):
        self.lbl_total.config(text=f"Total Tasks: {stats['total']}")
        self.lbl_completed.config(text=f"Completed: {stats['completed']}")
        self.lbl_pending.config(text=f"Pending: {stats['pending']}")
        self.lbl_next_deadline.config(text=f"Next Deadline: {stats['next_deadline']}")
        
    def setup_tasks_view(self):
        # Controls filter / search
        ctrl_frame = ttk.Frame(self.tasks_frame)
        ctrl_frame.pack(fill='x', pady=5)
        
        btn_add = ttk.Button(ctrl_frame, text="Add Task", command=self.open_task_popup)
        btn_add.pack(side='left', padx=5)
        
        btn_edit = ttk.Button(ctrl_frame, text="Edit Task", command=self.edit_selected_task)
        btn_edit.pack(side='left', padx=5)
        
        btn_delete = ttk.Button(ctrl_frame, text="Delete Task", command=self.delete_selected_task)
        btn_delete.pack(side='left', padx=5)
        
        # Treeview
        columns = ("id", "title", "description", "deadline", "priority", "status")
        self.tree = ttk.Treeview(self.tasks_frame, columns=columns, show='headings')
        self.tree.heading("id", text="ID")
        self.tree.heading("title", text="Title")
        self.tree.heading("description", text="Description")
        self.tree.heading("deadline", text="Deadline")
        self.tree.heading("priority", text="Priority")
        self.tree.heading("status", text="Status")
        
        self.tree.column("id", width=30)
        self.tree.column("deadline", width=100)
        self.tree.column("priority", width=80)
        self.tree.column("status", width=80)
        
        self.tree.pack(fill='both', expand=True, pady=5)
        
    def update_task_list(self, tasks):
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        due_soon_date = datetime.now().strftime("%Y-%m-%d")
        
        for t in tasks:
            values = (t.id, t.title, t.description, t.deadline, t.priority, t.status)
            tag = ""
            if t.status == "Pending" and t.deadline and t.deadline <= due_soon_date:
                tag = "urgent"
            self.tree.insert("", "end", values=values, tags=(tag,))
            
        self.tree.tag_configure("urgent", foreground="red")
            
        self.update_calendar(tasks)
        
    def setup_calendar_view(self):
        self.calendar = Calendar(self.calendar_frame, selectmode='day', date_pattern='yyyy-mm-dd')
        self.calendar.pack(fill="both", expand=True, padx=20, pady=20)
        
    def update_calendar(self, tasks):
        self.calendar.calevent_remove("all") # remove all events
        for t in tasks:
            if t.status == "Pending" and t.deadline:
                try:
                    date_obj = datetime.strptime(t.deadline, "%Y-%m-%d").date()
                    self.calendar.calevent_create(date_obj, t.title, "deadline")
                except ValueError:
                    pass
        self.calendar.tag_config("deadline", background="red", foreground="white")
        
    def open_task_popup(self, task=None):
        popup = tk.Toplevel(self)
        popup.title("Task Details")
        popup.geometry("300x400")
        popup.grab_set() # Modal Popup Handling
        
        ttk.Label(popup, text="Title:").pack(pady=5)
        ent_title = ttk.Entry(popup)
        ent_title.pack(fill='x', padx=10)
        
        ttk.Label(popup, text="Description:").pack(pady=5)
        ent_desc = ttk.Entry(popup)
        ent_desc.pack(fill='x', padx=10)
        
        ttk.Label(popup, text="Deadline (YYYY-MM-DD):").pack(pady=5)
        ent_deadline = ttk.Entry(popup)
        ent_deadline.pack(fill='x', padx=10)
        
        ttk.Label(popup, text="Priority:").pack(pady=5)
        cb_priority = ttk.Combobox(popup, values=["Low", "Medium", "High"])
        cb_priority.pack(fill='x', padx=10)
        
        cb_status = None
        if task:
            ttk.Label(popup, text="Status:").pack(pady=5)
            cb_status = ttk.Combobox(popup, values=["Pending", "Completed"])
            cb_status.pack(fill='x', padx=10)
            
            ent_title.insert(0, task[1])
            ent_desc.insert(0, task[2])
            ent_deadline.insert(0, task[3])
            cb_priority.set(task[4])
            cb_status.set(task[5])
        
        def save():
            title = ent_title.get()
            if not title.strip():
                # Error handling via messagebox as per requirements
                messagebox.showerror("Error", "Title is required", parent=popup)
                return
            
            desc = ent_desc.get()
            deadline = ent_deadline.get()
            if deadline:
                try:
                    datetime.strptime(deadline, "%Y-%m-%d")
                except ValueError:
                    messagebox.showerror("Error", "Deadline must be in YYYY-MM-DD format", parent=popup)
                    return
            
            priority = cb_priority.get() or "Low"
            status = cb_status.get() if cb_status else "Pending"
            
            if task:
                self.controller.update_task(task[0], title, desc, deadline, priority, status)
            else:
                self.controller.add_task(title, desc, deadline, priority)
                
            popup.destroy()
            
        ttk.Button(popup, text="Save", command=save).pack(pady=20)
        
    def edit_selected_task(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task to edit")
            return
        task = self.tree.item(selected[0])['values']
        self.open_task_popup(task)
        
    def delete_selected_task(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task to delete")
            return
        task_id = self.tree.item(selected[0])['values'][0]
        if messagebox.askyesno("Confirm", "Delete this task?"):
            self.controller.delete_task(task_id)
