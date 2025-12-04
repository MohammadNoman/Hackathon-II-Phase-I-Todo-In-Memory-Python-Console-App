# Spec 001: Phase I - Todo In-Memory Python Console App

## 1. Overview
Build a simple, text-based console application to manage a Todo list. The application will run locally and store data in memory (non-persistent for this phase).

## 2. Goals
- Demonstrate basic CRUD (Create, Read, Update, Delete) operations.
- Demonstrate "Mark as Complete" functionality.
- Establish the project structure using `uv` and Python 3.13.

## 3. User Stories
1.  **Add Task**: As a user, I want to add a new task with a title and description so I can remember what to do.
2.  **View Tasks**: As a user, I want to see a list of all my tasks, showing their ID, Title, and Status ( [ ] or [x] ).
3.  **Update Task**: As a user, I want to edit the title or description of an existing task.
4.  **Complete Task**: As a user, I want to mark a task as "Done".
5.  **Delete Task**: As a user, I want to remove a task I no longer need.
6.  **Exit**: As a user, I want to cleanly exit the application.

## 4. Technical Architecture

### 4.1 Data Model (`Task` class)
- `id`: int (Unique identifier, auto-incrementing)
- `title`: str
- `description`: str
- `status`: str (Enum: "PENDING", "COMPLETED")
- `created_at`: datetime

### 4.2 Components
1.  **TaskManager (Logic)**:
    - Holds the list of tasks in a private list `_tasks`.
    - Methods: `add_task`, `get_tasks`, `update_task`, `delete_task`, `mark_complete`.
2.  **CLI (Interface)**:
    - Handles user input/output.
    - Displays the main menu.
    - Calls `TaskManager` methods based on user choice.

### 4.3 Interface Design (Menu)
```text
=== TODO CONSOLE APP ===
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Exit
Select an option: 
```

## 5. Implementation Plan
1.  Setup `src/` directory.
2.  Implement `Task` data class.
3.  Implement `TaskManager` class with in-memory storage.
4.  Implement `main.py` with the CLI loop.
5.  Verify all user stories.
