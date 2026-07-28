"""
main.py
--------
This is our FastAPI application. It defines all the API endpoints:
GET /tasks -> get every task
POST /tasks -> create a new task
PUT /tasks/{id} -> update a task's title and/or completed status
DELETE /tasks/{id} -> delete a task
It also serves our frontend (the HTML/CSS/JS files in /static).
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from database import get_connection, init_db
# Create the FastAPI app
app = FastAPI(title="Task Manager API")
# CORS lets our frontend (running in the browser) talk to our backend
# without the browser blocking the request. "*" means "allow everyone" —
# fine for a small school project like this one.
app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_methods=["*"],
allow_headers=["*"],
)
# Make sure the database + table exist before we accept any requests
init_db()
# ------------------------------------------------------------------
# PYDANTIC MODELS — these describe the "shape" of the data we expect.
# FastAPI automatically REJECTS bad data that doesn't match these rules!
# ------------------------------------------------------------------
class TaskCreate(BaseModel):
# min_length=1 means an empty string "" is NOT allowed.
# This is our input validation for creating a task.
    title: str = Field(..., min_length=1, max_length=200)
class TaskUpdate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
completed: bool
# ------------------------------------------------------------------
# ENDPOINTS
# ------------------------------------------------------------------
@app.get("/tasks")
def get_tasks():
    """Return every task in the database, newest first."""
    conn = get_connection()
    rows = conn.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
    conn.close()
# Convert each database row into a normal Python dictionary
    return [dict(row) for row in rows]
@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    """
Create a new task.
FastAPI + Pydantic already checked that task.title is not empty
before this code even runs — that's our validation in action!
"""
    conn = get_connection()
    cursor = conn.execute(
"INSERT INTO tasks (title, completed) VALUES (?, 0)", (task.title.strip(),),
)
    conn.commit()
    new_id = cursor.lastrowid
    new_task = conn.execute("SELECT * FROM tasks WHERE id = ?", (new_id,)).fetchone()
    conn.close()
    return dict(new_task)
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    """Update a task's title and/or completed status."""
    conn = get_connection()
    existing = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,) ).fetchone()
    if existing is None:
        conn.close()
    # 404 means "not found" — a standard web error code
    raise HTTPException(status_code=404, detail="Task not found")
    conn.execute("UPDATE tasks SET title = ?, completed = ? WHERE id = ?",
    (task.title.strip(), int(task.completed), task_id),)
    conn.commit()
    updated = conn.execute(
    "SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    conn.close()
    return dict(updated)
@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    """Delete a task by its id."""
    conn = get_connection()
    existing = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if existing is None:
        conn.close()
    raise HTTPException(status_code=404, detail="Task not found")
    conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return # 204 = "success, nothing to send back"
# ------------------------------------------------------------------
# SERVE THE FRONTEND
# This must be added LAST, so it doesn't "steal" requests meant
# for /tasks. html=True means visiting "/" automatically loads index.html.
# ------------------------------------------------------------------
app.mount("/", StaticFiles(directory="static", html=True),
name="frontend")