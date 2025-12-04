"""
Test Suite: TaskManager (manager.py)

Spec References:
- spec-002-add-task.md
- spec-003-view-tasks.md
- spec-004-update-task.md
- spec-005-delete-task.md
- spec-006-mark-complete.md

This module tests all TaskManager CRUD operations.
"""

import pytest
from datetime import datetime
from src.manager import TaskManager
from src.models import TaskStatus


class TestAddTask:
    """Task 3: Test TaskManager - Add Task"""

    def test_add_task_with_title_and_description(self):
        """Task 3.1: Add task with full details."""
        manager = TaskManager()
        task = manager.add_task("Buy groceries", "Milk, eggs, bread")

        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"

    def test_add_task_with_title_only(self):
        """Task 3.2: Add task with empty description."""
        manager = TaskManager()
        task = manager.add_task("Call mom", "")

        assert task.title == "Call mom"
        assert task.description == ""

    def test_add_task_auto_incrementing_id(self):
        """Task 3.3: Verify auto-incrementing ID."""
        manager = TaskManager()
        task1 = manager.add_task("Task 1", "")
        task2 = manager.add_task("Task 2", "")
        task3 = manager.add_task("Task 3", "")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_default_status_pending(self):
        """Task 3.4: Verify default status is PENDING."""
        manager = TaskManager()
        task = manager.add_task("New task", "")

        assert task.status == TaskStatus.PENDING

    def test_add_task_has_created_at_timestamp(self):
        """Task 3.5: Verify created_at timestamp."""
        manager = TaskManager()
        before = datetime.now()
        task = manager.add_task("Timestamped task", "")
        after = datetime.now()

        assert task.created_at is not None
        assert isinstance(task.created_at, datetime)
        assert before <= task.created_at <= after


class TestGetTasks:
    """Task 4: Test TaskManager - Get Tasks"""

    def test_get_tasks_empty_list(self):
        """Task 4.1: Get tasks from empty list."""
        manager = TaskManager()
        tasks = manager.get_tasks()

        assert tasks == []
        assert len(tasks) == 0

    def test_get_tasks_after_adding_one(self):
        """Task 4.2: Get tasks after adding one task."""
        manager = TaskManager()
        manager.add_task("Single task", "")
        tasks = manager.get_tasks()

        assert len(tasks) == 1
        assert tasks[0].title == "Single task"

    def test_get_tasks_after_adding_multiple(self):
        """Task 4.3: Get tasks after adding multiple tasks."""
        manager = TaskManager()
        manager.add_task("Task 1", "")
        manager.add_task("Task 2", "")
        manager.add_task("Task 3", "")
        tasks = manager.get_tasks()

        assert len(tasks) == 3

    def test_get_task_by_valid_id(self):
        """Task 4.4: Get task by valid ID."""
        manager = TaskManager()
        manager.add_task("Task 1", "")
        added_task = manager.add_task("Task 2", "Target task")
        manager.add_task("Task 3", "")

        found_task = manager.get_task_by_id(2)

        assert found_task is not None
        assert found_task.id == 2
        assert found_task.description == "Target task"

    def test_get_task_by_invalid_id(self):
        """Task 4.5: Get task by invalid ID returns None."""
        manager = TaskManager()
        manager.add_task("Task 1", "")

        found_task = manager.get_task_by_id(999)

        assert found_task is None


class TestUpdateTask:
    """Task 5: Test TaskManager - Update Task"""

    def test_update_title_only(self):
        """Task 5.1: Update title only, description unchanged."""
        manager = TaskManager()
        manager.add_task("Original Title", "Original Desc")

        updated = manager.update_task(1, title="New Title", description=None)

        assert updated is not None
        assert updated.title == "New Title"
        assert updated.description == "Original Desc"

    def test_update_description_only(self):
        """Task 5.2: Update description only, title unchanged."""
        manager = TaskManager()
        manager.add_task("Original Title", "Original Desc")

        updated = manager.update_task(1, title=None, description="New Desc")

        assert updated is not None
        assert updated.title == "Original Title"
        assert updated.description == "New Desc"

    def test_update_both_title_and_description(self):
        """Task 5.3: Update both title and description."""
        manager = TaskManager()
        manager.add_task("Original Title", "Original Desc")

        updated = manager.update_task(1, title="New Title", description="New Desc")

        assert updated is not None
        assert updated.title == "New Title"
        assert updated.description == "New Desc"

    def test_update_with_none_values_retains_original(self):
        """Task 5.4: Update with None values retains original."""
        manager = TaskManager()
        manager.add_task("Keep This", "Keep This Too")

        updated = manager.update_task(1, title=None, description=None)

        assert updated is not None
        assert updated.title == "Keep This"
        assert updated.description == "Keep This Too"

    def test_update_nonexistent_task(self):
        """Task 5.5: Update non-existent task returns None."""
        manager = TaskManager()
        manager.add_task("Task 1", "")

        updated = manager.update_task(999, title="New", description="New")

        assert updated is None


class TestDeleteTask:
    """Task 6: Test TaskManager - Delete Task"""

    def test_delete_existing_task(self):
        """Task 6.1: Delete existing task returns True."""
        manager = TaskManager()
        manager.add_task("To be deleted", "")

        result = manager.delete_task(1)

        assert result is True

    def test_delete_nonexistent_task(self):
        """Task 6.2: Delete non-existent task returns False."""
        manager = TaskManager()

        result = manager.delete_task(999)

        assert result is False

    def test_delete_and_verify_removal(self):
        """Task 6.3: Delete and verify task is removed from list."""
        manager = TaskManager()
        manager.add_task("Task 1", "")
        manager.add_task("Task 2", "")
        manager.add_task("Task 3", "")

        manager.delete_task(2)
        tasks = manager.get_tasks()

        assert len(tasks) == 2
        task_ids = [t.id for t in tasks]
        assert 2 not in task_ids

    def test_delete_already_deleted_task(self):
        """Task 6.4: Delete already deleted task returns False."""
        manager = TaskManager()
        manager.add_task("Task 1", "")

        manager.delete_task(1)  # First delete
        result = manager.delete_task(1)  # Second delete attempt

        assert result is False


class TestToggleStatus:
    """Task 7: Test TaskManager - Toggle Status"""

    def test_toggle_pending_to_completed(self):
        """Task 7.1: Toggle PENDING to COMPLETED."""
        manager = TaskManager()
        manager.add_task("Pending task", "")

        task, status_str = manager.toggle_task_status(1)

        assert task is not None
        assert task.status == TaskStatus.COMPLETED
        assert status_str == "completed"

    def test_toggle_completed_to_pending(self):
        """Task 7.2: Toggle COMPLETED to PENDING."""
        manager = TaskManager()
        manager.add_task("Task", "")
        manager.toggle_task_status(1)  # Now COMPLETED

        task, status_str = manager.toggle_task_status(1)  # Toggle back

        assert task is not None
        assert task.status == TaskStatus.PENDING
        assert status_str == "incomplete"

    def test_toggle_nonexistent_task(self):
        """Task 7.3: Toggle non-existent task returns (None, None)."""
        manager = TaskManager()

        task, status_str = manager.toggle_task_status(999)

        assert task is None
        assert status_str is None

    def test_double_toggle_returns_to_original(self):
        """Task 7.4: Double toggle returns to original status."""
        manager = TaskManager()
        manager.add_task("Toggle test", "")

        # Original: PENDING
        manager.toggle_task_status(1)  # Now: COMPLETED
        manager.toggle_task_status(1)  # Now: PENDING again

        task = manager.get_task_by_id(1)
        assert task.status == TaskStatus.PENDING
