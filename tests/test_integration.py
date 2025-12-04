"""
Test Suite: Integration Tests

Spec Reference: All specs (spec-002 through spec-006)

This module tests full workflows combining multiple operations.
"""

import pytest
from src.manager import TaskManager
from src.models import TaskStatus


class TestIntegration:
    """Task 8: Integration Tests - Full Workflows"""

    def test_add_list_verify(self):
        """Task 8.1: Add → List → Verify task appears."""
        manager = TaskManager()

        # Add
        added_task = manager.add_task("Integration Test", "Testing workflow")

        # List
        tasks = manager.get_tasks()

        # Verify
        assert len(tasks) == 1
        assert tasks[0].id == added_task.id
        assert tasks[0].title == "Integration Test"

    def test_add_update_verify(self):
        """Task 8.2: Add → Update → Verify changes reflected."""
        manager = TaskManager()

        # Add
        manager.add_task("Original", "Original Desc")

        # Update
        manager.update_task(1, title="Updated", description="Updated Desc")

        # Verify
        task = manager.get_task_by_id(1)
        assert task.title == "Updated"
        assert task.description == "Updated Desc"

    def test_add_complete_verify(self):
        """Task 8.3: Add → Complete → Verify status updated."""
        manager = TaskManager()

        # Add
        manager.add_task("Complete me", "")
        assert manager.get_task_by_id(1).status == TaskStatus.PENDING

        # Complete
        manager.toggle_task_status(1)

        # Verify
        task = manager.get_task_by_id(1)
        assert task.status == TaskStatus.COMPLETED

    def test_add_delete_verify(self):
        """Task 8.4: Add → Delete → Verify task removed."""
        manager = TaskManager()

        # Add
        manager.add_task("Delete me", "")
        assert len(manager.get_tasks()) == 1

        # Delete
        result = manager.delete_task(1)

        # Verify
        assert result is True
        assert len(manager.get_tasks()) == 0
        assert manager.get_task_by_id(1) is None

    def test_full_crud_cycle(self):
        """Task 8.5: Full CRUD cycle - all operations work together."""
        manager = TaskManager()

        # CREATE: Add multiple tasks
        task1 = manager.add_task("Task 1", "First task")
        task2 = manager.add_task("Task 2", "Second task")
        task3 = manager.add_task("Task 3", "Third task")

        assert len(manager.get_tasks()) == 3

        # READ: Verify all tasks exist
        assert manager.get_task_by_id(1) is not None
        assert manager.get_task_by_id(2) is not None
        assert manager.get_task_by_id(3) is not None

        # UPDATE: Modify task 2
        manager.update_task(2, title="Task 2 Updated", description="Modified")
        updated = manager.get_task_by_id(2)
        assert updated.title == "Task 2 Updated"

        # COMPLETE: Mark task 1 as complete
        manager.toggle_task_status(1)
        assert manager.get_task_by_id(1).status == TaskStatus.COMPLETED

        # INCOMPLETE: Toggle task 1 back
        manager.toggle_task_status(1)
        assert manager.get_task_by_id(1).status == TaskStatus.PENDING

        # DELETE: Remove task 3
        manager.delete_task(3)
        assert len(manager.get_tasks()) == 2
        assert manager.get_task_by_id(3) is None

        # VERIFY: Final state
        tasks = manager.get_tasks()
        assert len(tasks) == 2
        task_ids = [t.id for t in tasks]
        assert 1 in task_ids
        assert 2 in task_ids
        assert 3 not in task_ids

    def test_ids_never_reused_after_delete(self):
        """Verify that task IDs are never reused after deletion."""
        manager = TaskManager()

        # Add and delete
        manager.add_task("Task 1", "")  # ID: 1
        manager.add_task("Task 2", "")  # ID: 2
        manager.delete_task(1)
        manager.delete_task(2)

        # Add new task
        new_task = manager.add_task("Task 3", "")  # Should be ID: 3, not 1

        assert new_task.id == 3

    def test_empty_manager_operations(self):
        """Test operations on empty manager don't crash."""
        manager = TaskManager()

        # All these should work without exceptions
        assert manager.get_tasks() == []
        assert manager.get_task_by_id(1) is None
        assert manager.update_task(1, title="X") is None
        assert manager.delete_task(1) is False
        task, status = manager.toggle_task_status(1)
        assert task is None
        assert status is None
