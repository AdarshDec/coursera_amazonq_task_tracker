import json
import os
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file. Returns an empty list if the file does not exist."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    """Persist the tasks list to the JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


@app.route("/")
def index():
    """Serve the frontend UI."""
    return render_template("index.html")


@app.route("/tasks", methods=["GET"])
def get_tasks():
    """Return all tasks sorted by priority in ascending order."""
    return jsonify(sorted(load_tasks(), key=lambda t: t["priority"]))


@app.route("/tasks", methods=["POST"])
def add_task():
    """
    Add a new task.

    Request JSON:
        name (str): Non-empty task name.
        priority (int): Integer between 1 and 5.

    Returns:
        201 with success message, or 400 with error message on invalid input.
    """
    data = request.get_json()
    name = data.get("name", "").strip()
    priority = data.get("priority")

    if not name:
        return jsonify({"error": "Task name cannot be empty."}), 400
    if priority not in range(1, 6):
        return jsonify({"error": "Priority must be between 1 and 5."}), 400

    tasks = load_tasks()
    task_id = max((t["id"] for t in tasks), default=0) + 1
    tasks.append({"id": task_id, "name": name, "priority": priority})
    save_tasks(tasks)
    return jsonify({"message": "Task added."}), 201


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def remove_task(task_id):
    """
    Remove a task by its ID.

    Args:
        task_id (int): The unique ID of the task to remove.

    Returns:
        200 with success message, or 404 if the task is not found.
    """
    tasks = load_tasks()
    updated = [t for t in tasks if t["id"] != task_id]
    if len(updated) == len(tasks):
        return jsonify({"error": "Task not found."}), 404
    save_tasks(updated)
    return jsonify({"message": "Task removed."})


if __name__ == "__main__":
    app.run(debug=True)
