"""
Test Suite: Task Model (models.py)

Spec Reference: spec-002-add-task.md (Section 4.1 Data Model)

This module tests the Task dataclass and TaskStatus enum.
"""

import pytest
from datetime import datetime
from src.models import Task, TaskStatus


class TestTaskStatus:
    """Task 2.1-2.2: Test TaskStatus Enum"""

    def test_pending_status_value(self):
        """Test TaskStatus enum has PENDING value."""
        assert TaskStatus.PENDING.value == "PENDING"

    def test_completed_status_value(self):
        """Test TaskStatus enum has COMPLETED value."""
        assert TaskStatus.COMPLETED.value == "COMPLETED"

    def test_status_enum_members(self):
        """Test TaskStatus enum has exactly 2 members."""
        assert len(TaskStatus) == 2


class TestTask:
    """Task 2.3-2.4: Test Task Dataclass"""

    def test_task_creation_with_all_fields(self):
        """Test Task dataclass creation with all fields."""
        now = datetime.now()
        task = Task(
            id=1,
            title="Test Task",
            description="Test Description",
            status=TaskStatus.PENDING,
            created_at=now
        )

        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.status == TaskStatus.PENDING
        assert task.created_at == now

    def test_task_creation_with_empty_description(self):
        """Test Task can be created with empty description."""
        task = Task(
            id=1,
            title="Test Task",
            description="",
            status=TaskStatus.PENDING,
            created_at=datetime.now()
        )

        assert task.description == ""

    def test_task_status_can_be_completed(self):
        """Test Task can have COMPLETED status."""
        task = Task(
            id=1,
            title="Done Task",
            description="",
            status=TaskStatus.COMPLETED,
            created_at=datetime.now()
        )

        assert task.status == TaskStatus.COMPLETED

    def test_task_fields_are_mutable(self):
        """Test Task fields can be modified (for update feature)."""
        task = Task(
            id=1,
            title="Original",
            description="Original Desc",
            status=TaskStatus.PENDING,
            created_at=datetime.now()
        )

        task.title = "Updated"
        task.description = "Updated Desc"
        task.status = TaskStatus.COMPLETED

        assert task.title == "Updated"
        assert task.description == "Updated Desc"
        assert task.status == TaskStatus.COMPLETED
