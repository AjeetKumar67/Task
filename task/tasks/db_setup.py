import sqlite3
import os

def create_tasks_table():
    db_path = os.path.join(os.path.dirname(__file__), '..', 'db.sqlite3')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            due_date DATE,
            status TEXT DEFAULT 'pending'
        )
    ''')
    conn.commit()
    conn.close()
    print("Tasks table created successfully.")

if __name__ == '__main__':
    create_tasks_table()