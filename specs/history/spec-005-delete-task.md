# Specification: Delete Task

## Objective
Allow users to permanently remove a task from the in-memory task list by specifying its ID.

## User Story
As a **user**, I want to **delete a task I no longer need**, so that **my task list stays clean and relevant**.

## Key Requirements/User Interactions
- When the user selects "Delete Task" from the menu, the system should prompt for the task ID.
- The user will be prompted for `task_id` (required).
- Upon successful deletion, the task is permanently removed from memory.

## System Behavior/Logic
- The system must validate that `task_id` is a valid integer.
- The system must check if a task with the given `task_id` exists.
- If the task exists, it is removed from the in-memory list.
- The deleted task's ID should NOT be reused for new tasks.
- Deletion is permanent for this phase (no undo/recycle bin).

## Success Criteria/Positive Flow

### Scenario: Delete Existing Task
- **Given:** A task exists with ID 2, title "Call mom".
- **When:** The user selects "Delete Task" and enters ID `2`.
- **Then:** The task with ID 2 is removed from the list. The user sees: `"Task deleted successfully."`

### Scenario: Delete and Verify Removal
- **Given:** Tasks with IDs 1, 2, 3 exist.
- **When:** The user deletes task ID 2, then lists all tasks.
- **Then:** Only tasks with IDs 1 and 3 are displayed.

## Error Handling/Edge Cases

### Scenario: Task ID Does Not Exist
- **Given:** No task exists with ID 99.
- **When:** The user selects "Delete Task" and enters ID `99`.
- **Then:** The system displays: `"Error: Task not found."`

### Scenario: Invalid Task ID Input
- **Given:** The application is running.
- **When:** The user selects "Delete Task" and enters `abc` instead of a number.
- **Then:** The system displays: `"Error: Invalid input. Please enter a numeric ID."`

### Scenario: Attempt to Delete Already Deleted Task
- **Given:** Task with ID 1 was previously deleted.
- **When:** The user attempts to delete task ID 1 again.
- **Then:** The system displays: `"Error: Task not found."`

## Output/Confirmation
- Upon success, display: `"Task deleted successfully."`
- Upon task not found, display: `"Error: Task not found."`
- Upon invalid ID input, display: `"Error: Invalid input. Please enter a numeric ID."`

## Additional Notes/Constraints
- Consider adding a confirmation prompt before deletion in future phases (e.g., "Are you sure? [y/n]"). For Phase I, immediate deletion is acceptable.
- Task IDs are never recycled.
