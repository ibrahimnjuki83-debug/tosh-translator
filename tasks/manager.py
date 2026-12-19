"""Thread-based task manager. In-memory; lost on restart (OK for Render free)."""
import threading
import uuid
from tasks.models import Task, TaskStatus
from utils.logger import get_logger

log = get_logger("tasks.manager")

_tasks: dict[str, Task] = {}
_lock = threading.Lock()


def create_task(meta: dict | None = None) -> str:
    task_id = uuid.uuid4().hex
    with _lock:
        _tasks[task_id] = Task(id=task_id, meta=meta or {})
    return task_id


def get_task(task_id: str) -> Task | None:
    with _lock:
        return _tasks.get(task_id)


def update_progress(task_id: str, current: int, total: int) -> None:
    with _lock:
        t = _tasks.get(task_id)
        if t:
            t.progress = current
            t.total = total


def run_in_background(task_id: str, fn, *args, **kwargs) -> None:
    def _wrap():
        with _lock:
            t = _tasks.get(task_id)
            if t:
                t.status = TaskStatus.RUNNING
        try:
            result = fn(task_id, *args, **kwargs)
            with _lock:
                t = _tasks.get(task_id)
                if t:
                    t.status = TaskStatus.DONE
                    t.result = result
        except Exception as e:
            log.exception("Task %s failed", task_id)
            with _lock:
                t = _tasks.get(task_id)
                if t:
                    t.status = TaskStatus.FAILED
                    t.error = str(e)

    threading.Thread(target=_wrap, daemon=True).start()