# Simple To-Do List App (Beginner Version)

tasks = []

CATEGORIES = ["Household", "Work", "Kids", "Personal"]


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

    for i in range(len(tasks)):

        task = tasks[i]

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

    c = input("Choose category: ")

    if c == "1":
        category = "Household"
    elif c == "2":
        category = "Work"
    elif c == "3":
        category = "Kids"
    else:
        category = "Personal"

    due_date = input("Enter due date (DD/MM/YYYY): ")

    task = {
        "title": title,
        "priority": priority,
        "category": category,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)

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
    print("Deleted:", removed["title"])


# Search task
def search_task():

    keyword = input("Enter keyword to search: ").strip().lower()

    if not keyword:
        print("Please enter a search keyword.")
        return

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
            print("Invalid choice.")


menu()
