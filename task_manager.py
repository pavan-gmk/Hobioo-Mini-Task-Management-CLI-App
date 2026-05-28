import json
import os

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(title, priority):
    tasks = load_tasks()
    tasks.append({"title": title, "priority": priority, "done": False})
    save_tasks(tasks)
    print("✅ Task added!")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    tasks_sorted = sorted(tasks, key=lambda x: x["priority"])
    for i, task in enumerate(tasks_sorted, 1):
        status = "✔️ Done" if task["done"] else "❌ Not Done"
        print(f"{i}. {task['title']} (Priority: {task['priority']}) - {status}")

def mark_done(index):
    tasks = load_tasks()
    if 0 < index <= len(tasks):
        tasks[index-1]["done"] = True
        save_tasks(tasks)
        print("✅ Task marked as done!")
    else:
        print("Invalid task number.")

def delete_task(index):
    tasks = load_tasks()
    if 0 < index <= len(tasks):
        tasks.pop(index-1)
        save_tasks(tasks)
        print("🗑️ Task deleted!")
    else:
        print("Invalid task number.")

def main():
    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Task title: ")
            priority = int(input("Priority (1=High, 2=Medium, 3=Low): "))
            add_task(title, priority)
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            list_tasks()
            index = int(input("Enter task number to mark done: "))
            mark_done(index)
        elif choice == "4":
            list_tasks()
            index = int(input("Enter task number to delete: "))
            delete_task(index)
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
