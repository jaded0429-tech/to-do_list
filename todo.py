# Simple To-Do List App (Improved Version)

import json
import os

# File used to save tasks permanently
FILE_NAME = "tasks.json"

# Available task categories
CATEGORIES = ["Household", "Work", "Kids", "Personal"]

# Load saved tasks when the program starts
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                saved_tasks = json.load(file)

                for task in saved_tasks:
                    if "category" not in task:
                        task["category"] = "Personal"

                return saved_tasks

        except (json.JSONDecodeError, OSError):
            print("Could not load saved tasks. Starting with an empty list.")
            return []

    return []


tasks = load_tasks()


# Save tasks to the JSON file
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


# Get a valid number from the user
def get_valid_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))

            if minimum <= number <= maximum:
                return number

            print("Please enter a number between", minimum, "and", maximum)

        except ValueError:
            print("Invalid input. Please enter a number.")


# View all tasks
def view_tasks():

    if len(tasks) == 0:
        print("\nNo tasks available.")
        return

    print("\n========== YOUR TASKS ==========")

    for i, task in enumerate(tasks):

        if task["completed"]:
            status = "✅ Completed"
        else:
            status = "❌ Pending"

        print("\nTask", i + 1)
        print("Title:", task["title"])
        print("Priority:", priority_symbol(task["priority"]))
        print("Category:", task["category"])
        print("Due Date:", task["due_date"])
        print("Status:", status)


# Add new task
def add_task():

    while True:
        title = input("Enter task title: ").strip()

        if title:
            break

        print("Task title cannot be blank.")

    print("\nSelect Priority")
    print("1. High")
    print("2. Medium")
    print("3. Low")

    p = get_valid_number("Choose priority: ", 1, 3)

    priorities = ["High", "Medium", "Low"]
    priority = priorities[p - 1]

    print("\nSelect Category")

    for i, category in enumerate(CATEGORIES):
        print(str(i + 1) + ".", category)

    c = get_valid_number("Choose category: ", 1, len(CATEGORIES))
    category = CATEGORIES[c - 1]

    due_date = input("Enter due date (DD/MM/YYYY): ").strip()

    task = {
        "title": title,
        "priority": priority,
        "category": category,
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

    num = get_valid_number(
        "Enter task number to mark complete: ", 1, len(tasks)
    )

    tasks[num - 1]["completed"] = True
    save_tasks()

    print("Task marked as completed.")


# Delete task
def delete_task():

    view_tasks()

    if len(tasks) == 0:
        return

    num = get_valid_number(
        "Enter task number to delete: ", 1, len(tasks)
    )

    removed = tasks.pop(num - 1)
    save_tasks()

    print("Deleted:", removed["title"])


# Search task
def search_task():

    keyword = input("Enter keyword to search: ").strip().lower()

    if not keyword:
        print("Please enter a search keyword.")
        return

    found = False

    for i, task in enumerate(tasks):

        if keyword in task["title"].lower():

            status = "Completed" if task["completed"] else "Pending"

            print("\nTask", i + 1)
            print("Title:", task["title"])
            print("Priority:", priority_symbol(task["priority"]))
            print("Category:", task["category"])
            print("Due Date:", task["due_date"])
            print("Status:", status)

            found = True

    if not found:
        print("No matching tasks found.")


# Task summary
def task_counter():

    total = len(tasks)
    completed = sum(1 for task in tasks if task["completed"])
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

        choice = input("Enter your choice: ").strip()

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
            print("Invalid choice. Please select 1-7.")


menu()
