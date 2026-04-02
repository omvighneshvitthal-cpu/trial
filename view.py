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
        self.current_bg = "black"
        self.configure(bg=self.current_bg)
        
        # Theme Configuration
        self.style = ttk.Style(self)
        try:
            self.style.theme_use('clam')
        except Exception:
            pass
            
        # Notebook for Tabs
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.dashboard_frame = ttk.Frame(self.notebook)
        self.tasks_frame = ttk.Frame(self.notebook)
        self.calendar_frame = ttk.Frame(self.notebook)
        self.history_frame = ttk.Frame(self.notebook)
        self.timer_frame = ttk.Frame(self.notebook)
        self.settings_frame = ttk.Frame(self.notebook)
        
        self.notebook.add(self.dashboard_frame, text="Dashboard")
        self.notebook.add(self.tasks_frame, text="Task Management")
        self.notebook.add(self.calendar_frame, text="Calendar")
        self.notebook.add(self.history_frame, text="History")
        self.notebook.add(self.timer_frame, text="Timer")
        self.notebook.add(self.settings_frame, text="Settings")
        
        self.setup_dashboard()
        self.setup_tasks_view()
        self.setup_calendar_view()
        self.setup_history_view()
        self.setup_timer_view()
        self.setup_settings_view()

        self.set_dark_mode()
        
    def apply_theme(self, bg_col, fg_col, active_btn):
        self.current_bg = bg_col
        self.configure(bg=bg_col)
        self.style.configure('.', background=bg_col, foreground=fg_col, fieldbackground=bg_col, insertcolor=fg_col)
        self.style.configure('TFrame', background=bg_col)
        self.style.configure('TLabel', background=bg_col, foreground=fg_col)
        self.style.configure('TButton', background=fg_col, foreground=bg_col, font=('Helvetica', 10, 'bold'))
        self.style.map('TButton', background=[('active', active_btn)])
        self.style.configure('TNotebook', background=bg_col, borderwidth=0)
        self.style.configure('TNotebook.Tab', background=bg_col, foreground=fg_col)
        self.style.map('TNotebook.Tab', background=[('selected', fg_col)], foreground=[('selected', bg_col)])
        self.style.configure('Treeview', background=bg_col, fieldbackground=bg_col, foreground=fg_col)
        self.style.configure('Treeview.Heading', background=fg_col, foreground=bg_col, font=('Helvetica', 10, 'bold'))
        self.style.map('Treeview', background=[('selected', fg_col)], foreground=[('selected', bg_col)])
        
        if hasattr(self, 'calendar'):
            try:
                self.calendar.configure(background=bg_col, foreground=fg_col,
                                     headersbackground=fg_col, headersforeground=bg_col, 
                                     normalbackground=bg_col, normalforeground=fg_col, 
                                     weekendbackground=bg_col, weekendforeground=fg_col,
                                     bordercolor=fg_col, selectbackground=fg_col, selectforeground=bg_col)
            except Exception:
                pass
                
    def set_dark_mode(self):
        self.apply_theme('black', 'orange', '#ffb04f')

    def set_light_mode(self):
        self.apply_theme('white', 'black', '#e0e0e0')
        
    def setup_settings_view(self):
        lbl_title = ttk.Label(self.settings_frame, text="Settings", font=("Helvetica", 18, "bold"))
        lbl_title.pack(pady=20)
        
        btn_dark = ttk.Button(self.settings_frame, text="Dark Mode", command=self.set_dark_mode)
        btn_dark.pack(pady=10)
        
        btn_light = ttk.Button(self.settings_frame, text="Light Mode", command=self.set_light_mode)
        btn_light.pack(pady=10)
        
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
        
        self.lbl_next_deadline = ttk.Label(self.dashboard_frame, text="Next Deadline: None", font=("Helvetica", 14, "bold"), foreground="#ff4500")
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
            
        if hasattr(self, 'history_tree'):
            for row in self.history_tree.get_children():
                self.history_tree.delete(row)
            
        due_soon_date = datetime.now().strftime("%Y-%m-%d")
        
        for t in tasks:
            values = (t.id, t.title, t.description, t.deadline, t.priority, t.status)
            
            # Populate History tree for completed tasks
            if t.status == "Completed" and hasattr(self, 'history_tree'):
                self.history_tree.insert("", "end", values=values)
            
            # Populate main Task Management tree
            tag = ""
            if t.status == "Pending" and t.deadline and t.deadline <= due_soon_date:
                tag = "urgent"
            self.tree.insert("", "end", values=values, tags=(tag,))
            
        self.tree.tag_configure("urgent", foreground="red")
            
        self.update_calendar(tasks)
        
    def setup_history_view(self):
        lbl_title = ttk.Label(self.history_frame, text="Completed Tasks", font=("Helvetica", 18, "bold"))
        lbl_title.pack(pady=20)
        
        columns = ("id", "title", "description", "deadline", "priority", "status")
        self.history_tree = ttk.Treeview(self.history_frame, columns=columns, show='headings')
        self.history_tree.heading("id", text="ID")
        self.history_tree.heading("title", text="Title")
        self.history_tree.heading("description", text="Description")
        self.history_tree.heading("deadline", text="Deadline")
        self.history_tree.heading("priority", text="Priority")
        self.history_tree.heading("status", text="Status")
        
        self.history_tree.column("id", width=30)
        self.history_tree.column("deadline", width=100)
        self.history_tree.column("priority", width=80)
        self.history_tree.column("status", width=80)
        
        self.history_tree.pack(fill='both', expand=True, pady=10, padx=10)
        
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
        
    def setup_timer_view(self):
        self.timer_running = False
        self.time_left = 25 * 60  # 25 minutes default Pomodoro
        
        lbl_title = ttk.Label(self.timer_frame, text="Pomodoro Timer", font=("Helvetica", 18, "bold"))
        lbl_title.pack(pady=20)
        
        self.lbl_timer = ttk.Label(self.timer_frame, text="25:00", font=("Helvetica", 48, "bold"))
        self.lbl_timer.pack(pady=20)
        
        controls_frame = ttk.Frame(self.timer_frame)
        controls_frame.pack(pady=10)
        
        btn_start_timer = ttk.Button(controls_frame, text="Start", command=self.start_timer)
        btn_start_timer.pack(side="left", padx=10)
        
        btn_pause_timer = ttk.Button(controls_frame, text="Pause", command=self.pause_timer)
        btn_pause_timer.pack(side="left", padx=10)
        
        btn_reset_timer = ttk.Button(controls_frame, text="Reset", command=self.reset_timer)
        btn_reset_timer.pack(side="left", padx=10)
        
        btn_short_break = ttk.Button(controls_frame, text="Short Break (5m)", command=self.set_short_break)
        btn_short_break.pack(side="left", padx=10)

    def update_timer_display(self):
        mins, secs = divmod(self.time_left, 60)
        self.lbl_timer.config(text=f"{mins:02d}:{secs:02d}")

    def countdown(self):
        if self.timer_running and self.time_left > 0:
            self.time_left -= 1
            self.update_timer_display()
            self.after(1000, self.countdown)
        elif self.time_left == 0 and self.timer_running:
            self.timer_running = False
            messagebox.showinfo("Pomodoro", "Time's up!")

    def start_timer(self):
        if not self.timer_running and self.time_left > 0:
            self.timer_running = True
            self.countdown()

    def pause_timer(self):
        self.timer_running = False

    def reset_timer(self):
        self.timer_running = False
        self.time_left = 25 * 60
        self.update_timer_display()
        
    def set_short_break(self):
        self.timer_running = False
        self.time_left = 5 * 60
        self.update_timer_display()
        
    def open_task_popup(self, task=None):
        popup = tk.Toplevel(self)
        popup.title("Task Details")
        popup.geometry("300x400")
        popup.configure(bg=self.current_bg)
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
