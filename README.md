# Task Tracker

A task management application with a CLI interface (`task_tracker.py`) and a Flask web interface (`app.py`). Tasks are persisted to a local `tasks.json` file.

---

## Project Structure

```
code/
├── app.py                  # Flask backend (REST API)
├── task_tracker.py         # Original CLI application
├── requirements.txt        # Python dependencies
├── tasks.json              # Auto-generated task storage file
└── templates/
    └── index.html          # Frontend UI
```

---

## Requirements

- Python 3.8+
- Flask 3.0.0+

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Web App

```bash
python app.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

---

## Running the CLI App

```bash
python task_tracker.py
```

---

## REST API Reference

### GET /tasks
Returns all tasks sorted by priority in ascending order.

**Response `200 OK`:**
```json
[
  { "id": 1, "name": "Buy groceries", "priority": 1 },
  { "id": 2, "name": "Submit report", "priority": 3 }
]
```

---

### POST /tasks
Adds a new task.

**Request body:**
```json
{ "name": "Task name", "priority": 3 }
```

**Validation:**
- `name` must be a non-empty string
- `priority` must be an integer between 1 and 5

**Response `201 Created`:**
```json
{ "message": "Task added." }
```

**Response `400 Bad Request`:**
```json
{ "error": "Task name cannot be empty." }
```

---

### DELETE /tasks/\<id\>
Removes a task by its ID.

**Response `200 OK`:**
```json
{ "message": "Task removed." }
```

**Response `404 Not Found`:**
```json
{ "error": "Task not found." }
```

---

## Task Storage

Tasks are stored in `tasks.json` in the project root. The file is created automatically when the first task is added. Each task has the following structure:

```json
{ "id": 1, "name": "Task name", "priority": 2 }
```

- `id` — auto-incrementing integer, unique per task
- `name` — non-empty string
- `priority` — integer from 1 (highest) to 5 (lowest)

---

## CLI Usage

| Option | Description                        |
|--------|------------------------------------|
| 1      | Add a task (name + priority 1–5)   |
| 2      | List all tasks sorted by priority  |
| 3      | Remove a task by its list number   |
| 4      | Exit the application               |
