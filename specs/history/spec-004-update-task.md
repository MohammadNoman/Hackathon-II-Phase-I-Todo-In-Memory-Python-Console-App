# Specification: Update Task

## Objective
Allow users to modify the title and/or description of an existing task by specifying its ID. Users can update one or both fields.

## User Story
As a **user**, I want to **update the title or description of a task**, so that **I can correct mistakes or add more details**.

## Key Requirements/User Interactions
- When the user selects "Update Task" from the menu, the system should prompt for the task ID.
- The user will be prompted for `task_id` (required).
- If the task exists, the user is prompted for:
  - `new_title` (optional - pressing Enter keeps the current title)
  - `new_description` (optional - pressing Enter keeps the current description)
- The current values should be displayed to the user as hints.

## System Behavior/Logic
- The system must validate that `task_id` is a valid integer.
- The system must check if a task with the given `task_id` exists.
- If the user provides a new value, it replaces the old value.
- If the user leaves a field blank (presses Enter), the original value is retained.
- The `created_at` timestamp should NOT be modified.
- The `status` should NOT be modified by this operation.

## Success Criteria/Positive Flow

### Scenario: Update Both Title and Description
- **Given:** A task exists with ID 1, title "Buy groceries", description "Milk".
- **When:** The user selects "Update Task", enters ID `1`, enters new title "Buy groceries today", enters new description "Milk, eggs, bread".
- **Then:** The task is updated with the new title and description. The user sees: `"Task updated successfully."`

### Scenario: Update Title Only
- **Given:** A task exists with ID 2, title "Call mom", description "".
- **When:** The user selects "Update Task", enters ID `2`, enters new title "Call mom tonight", leaves description blank.
- **Then:** The task's title is updated to "Call mom tonight", description remains empty. The user sees: `"Task updated successfully."`

### Scenario: Update Description Only
- **Given:** A task exists with ID 1, title "Buy groceries", description "Milk".
- **When:** The user enters ID `1`, leaves title blank, enters new description "Milk, eggs".
- **Then:** The title remains "Buy groceries", description is updated to "Milk, eggs". The user sees: `"Task updated successfully."`

### Scenario: No Changes Made
- **Given:** A task exists with ID 1.
- **When:** The user enters ID `1`, leaves both title and description blank.
- **Then:** The task remains unchanged. The user sees: `"Task updated successfully."` (or optionally: "No changes made.")

## Error Handling/Edge Cases

### Scenario: Task ID Does Not Exist
- **Given:** No task exists with ID 99.
- **When:** The user selects "Update Task" and enters ID `99`.
- **Then:** The system displays: `"Error: Task not found."`

### Scenario: Invalid Task ID Input
- **Given:** The application is running.
- **When:** The user selects "Update Task" and enters `abc` instead of a number.
- **Then:** The system displays: `"Error: Invalid input. Please enter a numeric ID."`

## Output/Confirmation
- Upon success, display: `"Task updated successfully."`
- Upon task not found, display: `"Error: Task not found."`
- Upon invalid ID input, display: `"Error: Invalid input. Please enter a numeric ID."`

## Additional Notes/Constraints
- Display current values as hints: `"Enter new title (current: [title]):"`
- Blank input for title or description should NOT overwrite with empty string; it should retain the original.
