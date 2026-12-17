tasks = []


def add_task(title, task_id):
    task = {"id": task_id, "title": title, "status": "pending"}
    tasks.append(task)
    return task


def list_tasks():
    return tasks


def find_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def complete_task(task_id):
    task = find_task(task_id)
    if task is None:
        return False
    task["status"] = "completed"
    return True


def filter_tasks(status):
    return [task for task in tasks if task["status"] == status]


def update_task(task_id, new_title):
    task = find_task(task_id)
    if task is None:
        return False
    task["title"] = new_title
    return True


def delete_task(task_id):
    task = find_task(task_id)
    if task is None:
        return False
    tasks.remove(task)
    return True


if __name__ == "__main__":
    add_task("Learn Python functions", 1)
    add_task("Finish Library project", 2)
    add_task("Build Task Manager", 3)
    complete_task(2)
    print(list_tasks())
    print("Pending:", filter_tasks("pending"))
    print("Completed:", filter_tasks("completed"))
