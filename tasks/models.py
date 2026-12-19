"""Task status model."""
from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class TaskStatus(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"


@dataclass
class Task:
    id: str
    status: TaskStatus = TaskStatus.QUEUED
    progress: int = 0
    total: int = 0
    result: Any = None
    error: str = ""
    meta: dict = field(default_factory=dict)