# Specification: Add Task

## Objective
Allow users to create a new task by providing a title and description. The task will be stored in memory with a unique ID and a default "PENDING" status.

## User Story
As a **user**, I want to **add a new task with a title and description**, so that **I can keep track of things I need to do**.

## Key Requirements/User Interactions
- When the user selects "Add Task" from the menu, the system should prompt for task details.
- The user will be prompted for `title` (required), then `description` (optional).
- After input, the system will create the task and confirm success.

## System Behavior/Logic
- The system must generate a unique, auto-incrementing `task_id` for each new task.
- The system must validate that the `title` is not empty or whitespace-only.
- Data to be stored:
  - `task_id`: int (auto-generated)
  - `title`: str (user-provided, required)
  - `description`: str (user-provided, optional, defaults to empty string)
  - `status`: TaskStatus (defaults to `PENDING`)
  - `created_at`: datetime (auto-generated at creation time)
- The new task is appended to the in-memory task list.

## Success Criteria/Positive Flow

### Scenario: Add Task with Full Details
- **Given:** The application is running and the task list may or may not be empty.
- **When:** The user selects "Add Task", enters title "Buy groceries", and enters description "Milk, eggs, bread".
- **Then:** A new task is created with ID 1 (or next available), title "Buy groceries", description "Milk, eggs, bread", status "PENDING", and a timestamp. The user sees a confirmation message.

### Scenario: Add Task with Title Only
- **Given:** The application is running.
- **When:** The user selects "Add Task", enters title "Call mom", and leaves description empty.
- **Then:** A new task is created with the title "Call mom", an empty description, status "PENDING". The user sees a confirmation message.

## Error Handling/Edge Cases

### Scenario: Attempt to Add Task with Empty Title
- **Given:** The application is running.
- **When:** The user selects "Add Task" and enters an empty string or whitespace-only for the title.
- **Then:** The system displays an error message: "Error: Title cannot be empty." The task is NOT created.

### Scenario: Attempt to Add Task with Whitespace-Only Title
- **Given:** The application is running.
- **When:** The user selects "Add Task" and enters "   " (spaces only) for the title.
- **Then:** The system displays an error message: "Error: Title cannot be empty." The task is NOT created.

## Output/Confirmation
- Upon success, display: `"Task '[title]' added successfully with ID [task_id]."`
- Upon failure (empty title), display: `"Error: Title cannot be empty."`

## Additional Notes/Constraints
- Task IDs should never be reused, even if a task is deleted.
- The `created_at` timestamp should reflect the exact moment of task creation.
