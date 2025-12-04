# Specification: View Tasks (List All)

## Objective
Allow users to view all tasks currently stored in memory, displaying their ID, completion status, title, and description in a readable format.

## User Story
As a **user**, I want to **see a list of all my tasks**, so that **I can review what I need to do and what I have completed**.

## Key Requirements/User Interactions
- When the user selects "List Tasks" from the menu, the system should display all tasks.
- No additional input is required from the user.
- Tasks should be displayed in the order they were added (by ID, ascending).

## System Behavior/Logic
- The system retrieves all tasks from the in-memory task list.
- For each task, the system formats and displays:
  - `task_id`
  - `status` (displayed as `[ ]` for PENDING, `[x]` for COMPLETED)
  - `title`
  - `description`
- If the task list is empty, display an appropriate message.

## Success Criteria/Positive Flow

### Scenario: View Multiple Tasks
- **Given:** The task list contains 3 tasks (IDs 1, 2, 3) with mixed statuses.
- **When:** The user selects "List Tasks".
- **Then:** The system displays all 3 tasks in a formatted list:
  ```
  --- Your Tasks ---
  1. [ ] Buy groceries - Milk, eggs, bread
  2. [x] Call mom - 
  3. [ ] Finish report - Due Friday
  ```

### Scenario: View Single Task
- **Given:** The task list contains 1 task.
- **When:** The user selects "List Tasks".
- **Then:** The system displays the single task in the same format.

## Error Handling/Edge Cases

### Scenario: View Tasks When List is Empty
- **Given:** The task list is empty (no tasks have been added or all have been deleted).
- **When:** The user selects "List Tasks".
- **Then:** The system displays: `"No tasks found."`

## Output/Confirmation
- Upon success (tasks exist), display:
  ```
  --- Your Tasks ---
  [task_id]. [status_icon] [title] - [description]
  ```
- Upon empty list, display: `"No tasks found."`

## Additional Notes/Constraints
- The display format should be consistent and easy to read.
- Long descriptions should not wrap or break formatting (for Phase I, simple inline display is acceptable).
- Status icons: `[ ]` = PENDING, `[x]` = COMPLETED.
