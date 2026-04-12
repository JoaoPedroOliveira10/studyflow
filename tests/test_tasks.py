def test_add_task():
    tasks = []
    tasks.append({"task": "estudar", "done": False})
    assert len(tasks) == 1

def test_remove_task():
    tasks = [{"task": "teste", "done": False}]
    tasks.pop(0)
    assert len(tasks) == 0

def test_invalid_task():
    task = ""
    assert task.strip() == ""
