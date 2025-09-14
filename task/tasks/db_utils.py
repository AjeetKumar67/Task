import sqlite3
import os
import logging

logger = logging.getLogger(__name__)

def get_db_connection():
    db_path = os.path.join(os.path.dirname(__file__), '..', 'db.sqlite3')
    return sqlite3.connect(db_path)

def get_all_tasks():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, description, due_date, status FROM tasks")
        rows = cursor.fetchall()
        conn.close()
        tasks = []
        for row in rows:
            task = {
                'id': row[0],
                'title': row[1],
                'description': row[2],
                'due_date': row[3],
                'status': row[4]
            }
            tasks.append(task)
        return tasks
    except Exception as e:
        logger.error(f"Error fetching all tasks: {e}")
        raise

def get_task_by_id(task_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, description, due_date, status FROM tasks WHERE id = ?", (task_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return {
                'id': row[0],
                'title': row[1],
                'description': row[2],
                'due_date': row[3],
                'status': row[4]
            }
        return None
    except Exception as e:
        logger.error(f"Error fetching task {task_id}: {e}")
        raise

def create_task(title, description, due_date, status):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO tasks (title, description, due_date, status) VALUES (?, ?, ?, ?)",
            (title, description, due_date, status)
        )
        task_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return task_id
    except Exception as e:
        logger.error(f"Error creating task: {e}")
        raise

def update_task(task_id, title, description, due_date, status):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE tasks SET title = ?, description = ?, due_date = ?, status = ? WHERE id = ?",
            (title, description, due_date, status, task_id)
        )
        conn.commit()
        conn.close()
    except Exception as e:
        logger.error(f"Error updating task {task_id}: {e}")
        raise

def delete_task(task_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
        conn.close()
    except Exception as e:
        logger.error(f"Error deleting task {task_id}: {e}")
        raise