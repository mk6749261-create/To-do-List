
import json

# To-Do List Application in Python
FILENAME = "tasks.json"

# uploading tasks from the file
def load_tasks():
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

# saving tasks to the file
def save_tasks(tasks):
    with open(FILENAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)

# add a new task
def add_task():
    task = input("add a new task: ")
    tasks = load_tasks()
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)
    print(" Task added successfully!")

# display the list of tasks
def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print(" There are not tasks now")
    else:
        print("\n===== list of tasks=====")
        for i, t in enumerate(tasks, start=1):
            status = "done" if t["done"] else "not done"
            print(f"{i}. {t['task']} [{status}]")

# put a mark of completion on a task
def mark_done():
    list_tasks()
    try:
        task_num = int(input("enter number of task you want Know his state: "))
        tasks = load_tasks()
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["done"] = True
            save_tasks(tasks)
            print("Task marked as done!")
        else:
            print(" Invalid task number.")
    except ValueError:
        print(" Please enter a valid number.")

# delete a task
def delete_task():
    list_tasks()
    try:
        task_num = int(input("enter number of task you want to delete: "))
        tasks = load_tasks()
        if 1 <= task_num <= len(tasks):
            deleted = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"the task was deleted {deleted['task']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print(" Please enter a valid number.")

# main menu
while True:
    print("\n=====  To-Do List Menu =====")
    print("1.Add a new task")
    print("2.display the list of tasks")
    print("3. put a mark of completion on a task")
    print("4. delete a task")
    print("5. exit the application")

    choice = input("choice a number from the list  ")

    if choice == "1":
        add_task()
    elif choice == "2":
        list_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print(" Thanks for use this APP")
        break
    else:
        print("Invalid choice. Please try again.")