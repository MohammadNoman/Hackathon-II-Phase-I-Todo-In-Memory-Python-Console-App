# Specification: Mark Task Complete/Incomplete

## Objective
Allow users to toggle the completion status of a task by specifying its ID. A PENDING task becomes COMPLETED, and a COMPLETED task becomes PENDING.

## User Story
As a **user**, I want to **mark a task as complete or incomplete**, so that **I can track my progress and revisit tasks if needed**.

## Key Requirements/User Interactions
- When the user selects "Mark Complete" from the menu, the system should prompt for the task ID.
- The user will be prompted for `task_id` (required).
- The system toggles the task's status:
  - If PENDING → set to COMPLETED
  - If COMPLETED → set to PENDING (toggle back)

## System Behavior/Logic
- The system must validate that `task_id` is a valid integer.
- The system must check if a task with the given `task_id` exists.
- The status field is toggled between `TaskStatus.PENDING` and `TaskStatus.COMPLETED`.
- All other task fields remain unchanged.

## Success Criteria/Positive Flow

### Scenario: Mark Pending Task as Complete
- **Given:** A task exists with ID 1, status PENDING.
- **When:** The user selects "Mark Complete" and enters ID `1`.
- **Then:** The task's status changes to COMPLETED. The user sees: `"Task marked as completed."`

### Scenario: Mark Completed Task as Incomplete (Toggle)
- **Given:** A task exists with ID 1, status COMPLETED.
- **When:** The user selects "Mark Complete" and enters ID `1`.
- **Then:** The task's status changes back to PENDING. The user sees: `"Task marked as incomplete."`

### Scenario: Verify Status in List View
- **Given:** Task ID 1 is COMPLETED, Task ID 2 is PENDING.
- **When:** The user lists all tasks.
- **Then:** Task 1 displays `[x]`, Task 2 displays `[ ]`.

## Error Handling/Edge Cases

### Scenario: Task ID Does Not Exist
- **Given:** No task exists with ID 99.
- **When:** The user selects "Mark Complete" and enters ID `99`.
- **Then:** The system displays: `"Error: Task not found."`

### Scenario: Invalid Task ID Input
- **Given:** The application is running.
- **When:** The user selects "Mark Complete" and enters `abc` instead of a number.
- **Then:** The system displays: `"Error: Invalid input. Please enter a numeric ID."`

## Output/Confirmation
- Upon marking complete, display: `"Task marked as completed."`
- Upon marking incomplete (toggle), display: `"Task marked as incomplete."`
- Upon task not found, display: `"Error: Task not found."`
- Upon invalid ID input, display: `"Error: Invalid input. Please enter a numeric ID."`

## Additional Notes/Constraints
- The toggle behavior allows users to "undo" a completion if they marked it by mistake.
- Future phases may add a "completed_at" timestamp field.
