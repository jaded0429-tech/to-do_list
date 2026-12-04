# Simple To-Do List App (Beginner Version)

import json
import os

FILE_NAME = "tasks.json"


# Load saved tasks from JSON file
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not load saved tasks. Starting with an empty list.")
            return []

    return []


tasks = load_tasks()

# Save tasks to JSON file
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Convert priority to emoji
def priority_symbol(priority):

    if priority == "High":
        return "🔴 High"
    elif priority == "Medium":
        return "🟡 Medium"
    else:
        return "🟢 Low"


# View all tasks
def view_tasks():

    if len(tasks) == 0:
        print("\nNo tasks available.")
        return

    print("\n========== YOUR TASKS ==========")

    for i in range(len(tasks)):

        task = tasks[i]

        if task["completed"]:
            status = "✅ Completed"
        else:
            status = "❌ Pending"

        print("\nTask", i + 1)
        print("Title:", task["title"])
        print("Priority:", priority_symbol(task["priority"]))
        print("Due Date:", task["due_date"])
        print("Status:", status)


# Add new task
def add_task():

    title = input("Enter task title: ")

    print("\nSelect Priority")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    p = input("Choose priority: ")

    if p == "1":
        priority = "High"
    elif p == "2":
        priority = "Medium"
    else:
        priority = "Low"

    due_date = input("Enter due date (DD/MM/YYYY): ")

    task = {
        "title": title,
        "priority": priority,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    save_tasks()

    print("Task added successfully!")


# Mark task completed
def complete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    num = int(input("Enter task number to mark complete: "))

    if num > 0 and num <= len(tasks):
        tasks[num - 1]["completed"] = True
        save_tasks()

        print("Task marked as completed.")
    else:
        print("Invalid task number.")


# Delete task
def delete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    num = int(input("Enter task number to delete: "))

    if num > 0 and num <= len(tasks):
        removed = tasks.pop(num - 1)
        save_tasks()
        
        print("Deleted:", removed["title"])
    else:
        print("Invalid task number.")


# Search task
def search_task():

    keyword = input("Enter keyword to search: ").lower()

    found = False

    for i in range(len(tasks)):

        task = tasks[i]

        if keyword in task["title"].lower():

            if task["completed"]:
                status = "✅ Completed"
            else:
                status = "❌ Pending"

            print("\nTask", i + 1)
            print("Title:", task["title"])
            print("Priority:", priority_symbol(task["priority"]))
            print("Due Date:", task["due_date"])
            print("Status:", status)

            found = True

    if not found:
        print("No matching tasks found.")


# Task summary
def task_counter():

    total = len(tasks)
    completed = 0

    for t in tasks:
        if t["completed"]:
            completed += 1

    pending = total - completed

    print("\n===== TASK SUMMARY =====")
    print("Total Tasks:", total)
    print("Completed:", completed)
    print("Pending:", pending)


# Main menu
def menu():

    while True:

        print("\n============================")
        print("       TO-DO LIST APP       ")
        print("============================")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task Completed")
        print("4. Delete Task")
        print("5. Search Task")
        print("6. Task Counter")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_tasks()

        elif choice == "2":
            add_task()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            search_task()

        elif choice == "6":
            task_counter()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


menu()
