"""
Todo Console Application - Main Entry Point

Phase I: In-Memory Python Console App
Built using Spec-Driven Development with Claude Code and Spec-Kit Plus.

Usage:
    uv run src/main.py
    python src/main.py

Specifications:
    See specs/history/ for detailed feature specifications.
"""

import sys
from src.manager import TaskManager
from src.models import TaskStatus


def print_menu() -> None:
    """Display the main menu options."""
    print("\n=== TODO CONSOLE APP ===")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete/Incomplete")
    print("6. Exit")


def handle_add_task(manager: TaskManager) -> None:
    """
    Handle the Add Task feature.
    
    Spec: spec-002-add-task.md
    - Prompts for title (required) and description (optional)
    - Validates title is not empty or whitespace-only
    """
    title = input("Enter title: ").strip()
    
    # Validate title per spec-002
    if not title:
        print("Error: Title cannot be empty.")
        return
    
    description = input("Enter description: ").strip()
    task = manager.add_task(title, description)
    print(f"Task '{task.title}' added successfully with ID {task.id}.")


def handle_list_tasks(manager: TaskManager) -> None:
    """
    Handle the List Tasks feature.
    
    Spec: spec-003-view-tasks.md
    - Displays all tasks with ID, status icon, title, and description
    - Shows appropriate message when list is empty
    """
    tasks = manager.get_tasks()
    
    if not tasks:
        print("No tasks found.")
        return
    
    print("\n--- Your Tasks ---")
    for task in tasks:
        status_icon = "[x]" if task.status == TaskStatus.COMPLETED else "[ ]"
        print(f"{task.id}. {status_icon} {task.title} - {task.description}")


def handle_update_task(manager: TaskManager) -> None:
    """
    Handle the Update Task feature.
    
    Spec: spec-004-update-task.md
    - Prompts for task ID
    - Shows current values as hints
    - Blank input retains original value
    """
    try:
        task_id = int(input("Enter Task ID to update: "))
    except ValueError:
        print("Error: Invalid input. Please enter a numeric ID.")
        return
    
    task = manager.get_task_by_id(task_id)
    if not task:
        print("Error: Task not found.")
        return
    
    # Show current values as hints per spec-004
    new_title = input(f"Enter new title (current: {task.title}): ").strip()
    new_desc = input(f"Enter new description (current: {task.description}): ").strip()
    
    # Pass None to retain original values if input is blank
    manager.update_task(
        task_id,
        new_title if new_title else None,
        new_desc if new_desc else None
    )
    print("Task updated successfully.")


def handle_delete_task(manager: TaskManager) -> None:
    """
    Handle the Delete Task feature.
    
    Spec: spec-005-delete-task.md
    - Prompts for task ID
    - Permanently removes task from memory
    """
    try:
        task_id = int(input("Enter Task ID to delete: "))
    except ValueError:
        print("Error: Invalid input. Please enter a numeric ID.")
        return
    
    if manager.delete_task(task_id):
        print("Task deleted successfully.")
    else:
        print("Error: Task not found.")


def handle_mark_complete(manager: TaskManager) -> None:
    """
    Handle the Mark Complete/Incomplete feature.
    
    Spec: spec-006-mark-complete.md
    - Prompts for task ID
    - Toggles status: PENDING -> COMPLETED, COMPLETED -> PENDING
    """
    try:
        task_id = int(input("Enter Task ID to toggle status: "))
    except ValueError:
        print("Error: Invalid input. Please enter a numeric ID.")
        return
    
    task, new_status = manager.toggle_task_status(task_id)
    
    if task:
        print(f"Task marked as {new_status}.")
    else:
        print("Error: Task not found.")


def main() -> None:
    """Main application loop."""
    manager = TaskManager()

    while True:
        print_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            handle_add_task(manager)

        elif choice == "2":
            handle_list_tasks(manager)

        elif choice == "3":
            handle_update_task(manager)

        elif choice == "4":
            handle_delete_task(manager)

        elif choice == "5":
            handle_mark_complete(manager)

        elif choice == "6":
            print("Goodbye!")
            sys.exit(0)

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
