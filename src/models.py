"""
Task Data Models

This module defines the data structures used in the Todo application.

Specifications:
- spec-002-add-task.md (Task structure)
"""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class TaskStatus(Enum):
    """
    Enumeration of possible task statuses.
    
    Values:
        PENDING: Task is not yet completed.
        COMPLETED: Task has been marked as done.
    """
    PENDING = "PENDING"
    COMPLETED = "COMPLETED"


@dataclass
class Task:
    """
    Represents a single Todo task.
    
    Attributes:
        id: Unique identifier (auto-incrementing, never reused).
        title: Short description of the task (required).
        description: Detailed information about the task (optional).
        status: Current completion status (PENDING or COMPLETED).
        created_at: Timestamp when the task was created.
    """
    id: int
    title: str
    description: str
    status: TaskStatus
    created_at: datetime
