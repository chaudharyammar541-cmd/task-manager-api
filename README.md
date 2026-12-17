# Task Manager

A simple Python project to manage tasks in memory.

## Features

- Add a task
- List all tasks
- Find a task by ID
- Mark a task as completed
- Update a task title by ID
- Filter tasks by status (pending or completed)
- Delete a task by ID

## How to run

```bash
python tasks.py
```

## Example output

```text
[{'id': 1, 'title': 'Learn Python functions', 'status': 'pending'}, {'id': 2, 'title': 'Finish Library project', 'status': 'completed'}, {'id': 3, 'title': 'Build Task Manager', 'status': 'pending'}]
Pending: [{'id': 1, 'title': 'Learn Python functions', 'status': 'pending'}, {'id': 3, 'title': 'Build Task Manager', 'status': 'pending'}]
Completed: [{'id': 2, 'title': 'Finish Library project', 'status': 'completed'}]
```

## Tests

```bash
python -m unittest test_tasks.py
```

## What I learned

- Lists and dictionaries
- Functions
- Searching records by ID
- Updating and deleting records
- Filtering records by status
- Writing simple unit tests

## Status

Basic version complete.

## Next improvements

- Save tasks in a SQL database
- Add due dates and priorities
- Turn it into a REST API with FastAPI
---
By Ammar Nadeem — Software Engineering Student (5th Semester) @ UMT Lahore | Aspiring Backend Developer
