from model import TaskManager

class AppController:
    def __init__(self, view):
        self.view = view
        self.model = TaskManager()
        self.view.set_controller(self)

    def load_dashboard_stats(self):
        stats = self.model.get_dashboard_stats()
        self.view.update_dashboard(stats)

    def load_all_tasks(self):
        tasks = self.model.get_all_tasks()
        self.view.update_task_list(tasks)

    def add_task(self, title, description, deadline, priority):
        self.model.add_task(title, description, deadline, priority)
        self.load_all_tasks()
        self.load_dashboard_stats()

    def update_task(self, task_id, title, description, deadline, priority, status):
        self.model.update_task(task_id, title, description, deadline, priority, status)
        self.load_all_tasks()
        self.load_dashboard_stats()

    def delete_task(self, task_id):
        self.model.delete_task(task_id)
        self.load_all_tasks()
        self.load_dashboard_stats()
