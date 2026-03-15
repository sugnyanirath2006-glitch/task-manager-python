import json
import os

TASKS_FILE = "tasks.json"


# ---------------------- LOAD & SAVE ---------------------- #
def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []

    with open(TASKS_FILE, "r") as file:
        return json.load(file)


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


# ---------------------- APP FUNCTIONS ---------------------- #
def add_task():
    task = input("Enter task: ").strip()
    if task == "":
        print("Task cannot be empty.")
        return

    tasks = load_tasks()
    tasks.append({"task": task, "completed": False})
    save_tasks(tasks)

    print("Task added successfully!")


def view_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\n----- YOUR TASKS -----")
    for i, t in enumerate(tasks, 1):
        status = "✔ Completed" if t["completed"] else "❌ Not Completed"
        print(f"{i}. {t['task']} — {status}")
    print("----------------------\n")


def complete_task():
    tasks = load_tasks()
    view_tasks()

    if not tasks:
        return

    try:
        choice = int(input("Enter task number to mark complete: "))
        tasks[choice - 1]["completed"] = True
        save_tasks(tasks)
        print("Task marked as completed!")
    except:
        print("Invalid input.")


def delete_task():
    tasks = load_tasks()
    view_tasks()

    if not tasks:
        return

    try:
        choice = int(input("Enter task number to delete: "))
        removed = tasks.pop(choice - 1)
        save_tasks(tasks)
        print(f"Deleted: {removed['task']}")
    except:
        print("Invalid input.")


# ---------------------- MAIN MENU ---------------------- #
def main():
    while True:
        print("\n============================")
        print("     TASK MANAGER APP")
        print("============================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Complete")
        print("4. Delete Task")
        print("5. Exit")
        print("============================")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Exiting Task Manager... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()