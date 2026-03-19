from database import get_connection

class Task:
    def __init__(self, id, title, description, deadline, priority, status):
        self.id = id
        self.title = title
        self.description = description
        self.deadline = deadline
        self.priority = priority
        self.status = status

class TaskManager:
    def __init__(self):
        pass

    def add_task(self, title, description, deadline, priority):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO tasks (title, description, deadline, priority, status)
            VALUES (?, ?, ?, ?, 'Pending')
        ''', (title, description, deadline, priority))
        conn.commit()
        task_id = cursor.lastrowid
        conn.close()
        return task_id

    def get_all_tasks(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM tasks')
        rows = cursor.fetchall()
        conn.close()
        return [Task(*row) for row in rows]

    def update_task(self, task_id, title, description, deadline, priority, status):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE tasks
            SET title=?, description=?, deadline=?, priority=?, status=?
            WHERE id=?
        ''', (title, description, deadline, priority, status, task_id))
        conn.commit()
        conn.close()

    def delete_task(self, task_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM tasks WHERE id=?', (task_id,))
        conn.commit()
        conn.close()
        
    def get_dashboard_stats(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM tasks')
        total = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM tasks WHERE status="Completed"')
        completed = cursor.fetchone()[0]
        
        # Next immediate deadline (earliest deadline among pending tasks)
        # Assuming deadline is stored in a sortable string format like YYYY-MM-DD
        cursor.execute('SELECT deadline FROM tasks WHERE status="Pending" AND deadline != "" ORDER BY deadline ASC LIMIT 1')
        next_deadline_row = cursor.fetchone()
        next_deadline = next_deadline_row[0] if next_deadline_row else "None"
        
        conn.close()
        
        return {
            'total': total,
            'completed': completed,
            'pending': total - completed,
            'next_deadline': next_deadline
        }
