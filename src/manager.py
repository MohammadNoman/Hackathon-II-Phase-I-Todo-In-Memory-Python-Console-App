"""
Task Manager Module

This module provides the core business logic for managing tasks.
It handles CRUD operations and status toggling for the Todo application.

Specifications:
- spec-002-add-task.md
- spec-003-view-tasks.md
- spec-004-update-task.md
- spec-005-delete-task.md
- spec-006-mark-complete.md
"""

from typing import List, Optional, Tuple
from datetime import datetime
from src.models import Task, TaskStatus


class TaskManager:
    """
    Manages the in-memory task list.
    
    Responsibilities:
    - Add new tasks with auto-incrementing IDs
    - Retrieve all tasks or a specific task by ID
    - Update task title and/or description
    - Delete tasks by ID
    - Toggle task completion status
    """

    def __init__(self) -> None:
        """Initialize the TaskManager with an empty task list."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the list.

        Args:
            title: The task title (required, non-empty).
            description: The task description (optional).

        Returns:
            The newly created Task object.

        Note:
            Validation of empty/whitespace title should be done by the CLI layer.
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            status=TaskStatus.PENDING,
            created_at=datetime.now()
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_tasks(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            A list of all Task objects (may be empty).
        """
        return self._tasks

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The Task object if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> Optional[Task]:
        """
        Update a task's title and/or description.

        Args:
            task_id: The ID of the task to update.
            title: New title (None to keep current).
            description: New description (None to keep current).

        Returns:
            The updated Task object if found, None otherwise.
        """
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            True if the task was deleted, False if not found.
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def toggle_task_status(self, task_id: int) -> Tuple[Optional[Task], Optional[str]]:
        """
        Toggle the completion status of a task.

        PENDING -> COMPLETED
        COMPLETED -> PENDING

        Args:
            task_id: The ID of the task to toggle.

        Returns:
            A tuple of (Task, new_status_string) if found, (None, None) otherwise.
            new_status_string is either "completed" or "incomplete".
        """
        task = self.get_task_by_id(task_id)
        if task:
            if task.status == TaskStatus.PENDING:
                task.status = TaskStatus.COMPLETED
                return (task, "completed")
            else:
                task.status = TaskStatus.PENDING
                return (task, "incomplete")
        return (None, None)
