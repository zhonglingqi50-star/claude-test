import pytest

from tasks.core import add_task, complete_task, delete_task, list_tasks


@pytest.fixture
def store(tmp_path):
    return tmp_path / "tasks.json"


def test_add_task(store):
    task = add_task("Buy milk", path=store)
    assert task["id"] == 1
    assert task["title"] == "Buy milk"
    assert task["done"] is False


def test_list_tasks_empty(store):
    assert list_tasks(path=store) == []


def test_list_tasks(store):
    add_task("A", path=store)
    add_task("B", path=store)
    tasks = list_tasks(path=store)
    assert len(tasks) == 2
    assert tasks[0]["title"] == "A"
    assert tasks[1]["title"] == "B"


def test_complete_task(store):
    add_task("Do laundry", path=store)
    result = complete_task(1, path=store)
    assert result is not None
    assert result["done"] is True
    assert list_tasks(path=store)[0]["done"] is True


def test_complete_missing_task(store):
    assert complete_task(99, path=store) is None


def test_delete_task(store):
    add_task("Read book", path=store)
    assert delete_task(1, path=store) is True
    assert list_tasks(path=store) == []


def test_delete_missing_task(store):
    assert delete_task(99, path=store) is False
