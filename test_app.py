import unittest
import os
import sqlite3
from model import TaskManager, Task
from database import init_db

class TestSmartTaskApp(unittest.TestCase):
    def setUp(self):
        # We rewrite DB_FILENAME for testing
        import database
        database.DB_FILENAME = "test_smart_task.db"
        init_db()
        self.manager = TaskManager()

    def tearDown(self):
        # remove test DB
        if os.path.exists("test_smart_task.db"):
            # Ensure connections are closed by GC or explicitly if needed
            # In simple SQLite, it's usually fine, but we can do a try-except
            try:
                os.remove("test_smart_task.db")
            except PermissionError:
                pass # locked by a trailing connection

    def test_add_and_get_tasks(self):
        task_id = self.manager.add_task("Test Task", "Desc", "2026-12-31", "High")
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Test Task")
        self.assertEqual(tasks[0].id, task_id)

    def test_update_task(self):
        task_id = self.manager.add_task("Old Title", "Desc", "2026-12-31", "Low")
        self.manager.update_task(task_id, "New Title", "New Desc", "2027-01-01", "High", "Completed")
        
        tasks = self.manager.get_all_tasks()
        self.assertEqual(tasks[0].title, "New Title")
        self.assertEqual(tasks[0].status, "Completed")

    def test_delete_task(self):
        task_id = self.manager.add_task("To Delete", "Desc", "2026-12-31", "Low")
        self.manager.delete_task(task_id)
        
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 0)

    def test_dashboard_stats(self):
        self.manager.add_task("Task 1", "Desc", "2026-12-31", "Low")
        self.manager.add_task("Task 2", "Desc", "2026-12-30", "Low")
        task3_id = self.manager.add_task("Task 3", "Desc", "2026-12-29", "Low")
        
        self.manager.update_task(task3_id, "Task 3", "Desc", "2026-12-29", "Low", "Completed")
        
        stats = self.manager.get_dashboard_stats()
        self.assertEqual(stats['total'], 3)
        self.assertEqual(stats['completed'], 1)
        self.assertEqual(stats['pending'], 2)
        # Next deadline should be Task 2 (2026-12-30) because Task 3 is completed
        self.assertEqual(stats['next_deadline'], "2026-12-30")

if __name__ == "__main__":
    unittest.main()
