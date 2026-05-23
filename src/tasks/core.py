from __future__ import annotations

import json
from pathlib import Path

DEFAULT_PATH = Path.home() / ".tasks.json"


def _load(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text())


def _save(tasks: list[dict], path: Path) -> None:
    path.write_text(json.dumps(tasks, indent=2, ensure_ascii=False))


def add_task(title: str, path: Path = DEFAULT_PATH) -> dict:
    tasks = _load(path)
    task = {"id": len(tasks) + 1, "title": title, "done": False}
    tasks.append(task)
    _save(tasks, path)
    return task


def list_tasks(path: Path = DEFAULT_PATH) -> list[dict]:
    return _load(path)


def complete_task(task_id: int, path: Path = DEFAULT_PATH) -> dict | None:
    tasks = _load(path)
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            _save(tasks, path)
            return task
    return None


def delete_task(task_id: int, path: Path = DEFAULT_PATH) -> bool:
    tasks = _load(path)
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        return False
    _save(new_tasks, path)
    return True
