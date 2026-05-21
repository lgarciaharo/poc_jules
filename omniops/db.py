import sqlite3
import os
from contextlib import contextmanager

DB_PATH = os.path.expanduser("~/.omniops.db")

@contextmanager
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.commit()
        conn.close()

def init_db():
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                description TEXT
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER,
                title TEXT NOT NULL,
                description TEXT,
                status TEXT DEFAULT 'TODO',
                deadline TEXT,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
        ''')

def add_project(name, description=""):
    with get_db() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO projects (name, description) VALUES (?, ?)", (name, description))
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None # Project exists

def list_projects():
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, description FROM projects")
        return [dict(row) for row in cursor.fetchall()]

def add_task(project_id, title, description="", deadline=None):
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO tasks (project_id, title, description, deadline)
            VALUES (?, ?, ?, ?)
        ''', (project_id, title, description, deadline))
        return cursor.lastrowid

def list_tasks(project_id=None):
    with get_db() as conn:
        cursor = conn.cursor()
        if project_id:
            cursor.execute('''
                SELECT tasks.id, projects.name as project_name, tasks.title, tasks.status, tasks.deadline
                FROM tasks
                LEFT JOIN projects ON tasks.project_id = projects.id
                WHERE tasks.project_id = ?
            ''', (project_id,))
        else:
            cursor.execute('''
                SELECT tasks.id, projects.name as project_name, tasks.title, tasks.status, tasks.deadline
                FROM tasks
                LEFT JOIN projects ON tasks.project_id = projects.id
            ''')
        return [dict(row) for row in cursor.fetchall()]

def update_task_status(task_id, status):
     with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET status = ? WHERE id = ?", (status, task_id))
