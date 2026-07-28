"""
database.py
------------
This file handles our connection to the SQLite database.
SQLite stores the whole database as ONE file (tasks.db) — no server
needed!
"""
import sqlite3
# The name of our database file. It will be created automatically
# the first time we run the app.
DB_NAME = "tasks.db"
def get_connection():
    """
    Opens a connection to the database file.
    row_factory = sqlite3.Row lets us access columns by NAME
    (like row["title"]) instead of just by number (like row[1]).
    """
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    """
Creates the 'tasks' table if it doesn't already exist.
This runs once, when the app starts up.
Columns:
id -> a unique number for each task, created automatically
title -> the text of the task, cannot be empty (NOT NULL)
completed -> 0 (not done) or 1 (done), defaults to 0
    """
conn = get_connection()
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT NOT NULL,
completed BOOLEAN NOT NULL DEFAULT 0
)
""")
conn.commit()
conn.close()
