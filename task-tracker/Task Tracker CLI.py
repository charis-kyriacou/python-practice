import json
from datetime import datetime
import shlex

def main():
    tasks = load_file()

    command = shlex.split(input("Enter command"))
    match command:
        case ["add", task, desc]:
            add_task(f"{task}", f"{desc}", tasks)
        case ["delete", task]:
            delete_task(task, tasks)
        case ["update", old_task, new_task]:
            update_task(old_task, new_task, tasks)
        case ["mark", task, new_status]:
            update_status(task, new_status, tasks)
        case ["list"]:
            list_tasks(tasks)
        case ["list", status]:
            list_tasks_by_status(status, tasks)
        case _:
            print("Command doesn't exist")

def list_tasks_by_status(status, tasks):
    found = 0
    for task in tasks.values():
        if task['status'] == status:
            print(f"{task['task']}, {task['description']}")
            found = found + 1

    if found == 0:
        print(f"No tasks marked as {status}")
    return 0

def list_tasks(tasks):
    for task in tasks.values():
        print(f"{task['task']}, {task['description']}, {task['status']}")

def update_status(task, new_status, tasks):
    statuses = ("done", "in-progress", "todo")
    if new_status not in statuses:
        print("Status can only be done, in-progress or todo")
        return 0

    for task_id, items in tasks.items():
        if task.lower().strip() == items["task"].lower().strip():
            time = datetime.now().isoformat()
            items["updatedAt"] = time
            items["status"] = new_status
            print("Status updated")
            save_file(tasks)
            return 0

    print("Task not found")
    return 0

def name_exists(name, tasks):
    name = name.lower().strip()
    for item in tasks.values():
        existing_task = item["task"].lower().strip()
        if existing_task == name:
            return True
    return False

def add_task(task, desc, tasks):

    if name_exists(task, tasks):
        print("Task already exists")
        return 0

    time = datetime.now().isoformat()
    task_id = next_id(tasks)
    tasks[task_id] = {
        "task": task,
        "description": desc,
        "createdAt" :  time,
        "status" : "todo",
        "updatedAt" : time
    }
    save_file(tasks)
    return 0

def update_task(old_task, new_task, tasks):

    if name_exists(new_task, tasks):
        print("New task already exists")
        return 0

    for task_id, task in tasks.items():
        if old_task.lower().strip() == task["task"].lower().strip():
            time = datetime.now().isoformat()
            task["task"] = new_task
            task["updatedAt"] = time
            print("task updated")
            save_file(tasks)
            return 0
    print("Task not found")
    return 0

def delete_task(name, tasks):
    for task_id, task in tasks.items():
        if name.lower().strip() == task["task"].lower().strip():
            tasks.pop(task_id)
            save_file(tasks)
            print("Task deleted")
            return 0

    print("Not found")
    return 0

def next_id(tasks):
    if not tasks:
        return "1"
    biggest = int(max(tasks, key=int))
    return str(biggest + 1)

def load_file():
    try:
        with open("tasks.json") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        with open("tasks.json", "w") as file:
            json.dump({}, file)
        with open("tasks.json") as file:
            tasks = json.load(file)
    return tasks

def save_file(file):
    with open("tasks.json", "w") as w:
        json.dump(file, w)

main()