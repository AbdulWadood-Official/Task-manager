/* ============================================================
script.js — the "brain" of our frontend.
It talks to our FastAPI backend using fetch() calls.
============================================================ */
// Because our frontend is served BY the same FastAPI app,
// we can just use "/tasks" — no need for the full domain name.
const API_URL = "/tasks";
const taskForm = document.getElementById("task-form");
const taskInput = document.getElementById("task-input");
const taskList = document.getElementById("task-list");
const errorMessage = document.getElementById("error-message");
// As soon as the page loads, fetch and display all tasks
document.addEventListener("DOMContentLoaded", loadTasks);
// Handle submitting the "Add Task" form
taskForm.addEventListener("submit", async (event) => {
event.preventDefault(); // stops the page from reloading
const title = taskInput.value.trim();
if (title === "") {
showError("Please type a task before adding it!");
return;
}
await addTask(title);
taskInput.value = "";
loadTasks();
});
// GET /tasks — fetch every task and draw it on the page
async function loadTasks() {
const response = await fetch(API_URL);
const tasks = await response.json();
taskList.innerHTML = ""; // clear the old list first
tasks.forEach((task) => {
const li = document.createElement("li");
li.className = task.completed ? "completed" : "";
li.innerHTML = `
<input type="checkbox" ${task.completed ? "checked" : ""} dataid="${task.id}" class="toggle">
<span class="task-title">${escapeHTML(task.title)}</span>
<button class="edit-btn" data-id="${task.id}" title="Edit">
</button>
<button class="delete-btn" data-id="${task.id}" title="Delete">
</button>
`;
taskList.appendChild(li);
});
attachEventListeners();
}
// POST /tasks — create a new task
async function addTask(title) {
try {
const response = await fetch(API_URL, {
method: "POST",
headers: { "Content-Type": "application/json" },
body: JSON.stringify({ title: title }),
});
if (!response.ok) {
showError("Something went wrong adding your task.");
} else {
errorMessage.textContent = "";
}
} catch (err) {
showError("Could not reach the server. Is it running?");
}
}
// PUT /tasks/{id} — used both for editing text and toggling "done"
async function updateTask(id, title, completed) {
await fetch(`${API_URL}/${id}`, {
method: "PUT",
headers: { "Content-Type": "application/json" },
body: JSON.stringify({ title: title, completed: completed }),
});
loadTasks();
}
// DELETE /tasks/{id}
async function deleteTask(id) {
await fetch(`${API_URL}/${id}`, { method: "DELETE" });
loadTasks();
}
// Attach click/change listeners to the buttons inside the list
// (we have to re-attach these every time we redraw the list)
function attachEventListeners() {
document.querySelectorAll(".toggle").forEach((checkbox) => {
checkbox.addEventListener("change", (e) => {
const id = e.target.dataset.id;
const li = e.target.closest("li");
const title = li.querySelector(".task-title").textContent;
updateTask(id, title, e.target.checked);
});
});
document.querySelectorAll(".edit-btn").forEach((btn) => {
btn.addEventListener("click", (e) => {
const id = e.target.dataset.id;
const li = e.target.closest("li");
const oldTitle = li.querySelector(".task-title").textContent;
const newTitle = prompt("Edit your task:", oldTitle);
if (newTitle && newTitle.trim() !== "") {
const isCompleted = li.classList.contains("completed");
updateTask(id, newTitle.trim(), isCompleted);
}
});
});
document.querySelectorAll(".delete-btn").forEach((btn) => {
btn.addEventListener("click", (e) => {
const id = e.target.dataset.id;
if (confirm("Delete this task?")) {
deleteTask(id);
}
});
});
}
function showError(message) {
errorMessage.textContent = message;
}
// Prevents someone typing HTML/script tags as a "task" from
// breaking our page — always a good habit!
function escapeHTML(str) {
const div = document.createElement("div");
div.textContent = str;
return div.innerHTML;
}