# 📝 Simple Python To-Do List App

A beginner-friendly **command line To-Do List application** built using Python.

This project allows users to **add, view, search, complete, and delete tasks** directly from the terminal. It is designed to help beginners understand core Python concepts like lists, dictionaries, loops, functions, and condition statements.

---

# 🎯 Central Idea of the Project

The main idea of this program is to **manage tasks in a simple way using Python**.

Each task contains:

* Title of the task
* Priority level (High / Medium / Low)
* Due date
* Completion status

All tasks are stored inside a **list**, and each task is represented as a **dictionary**.

Example structure:

```python
task = {
"title": "Finish Python project",
"priority": "High",
"due_date": "20/03/2026",
"completed": False
}
```

Multiple tasks are stored like this:

```python
tasks = [task1, task2, task3]
```

---

# 🚀 Features

This program provides the following features:

1. View all tasks
2. Add a new task
3. Mark a task as completed
4. Delete a task
5. Search tasks by keyword
6. View task statistics (completed / pending)

---

# 📌 Why This Project is Useful

This project is perfect for beginners who want to practice:

* Python basics
* Data structures
* Functions
* Loops
* User input
* Conditional statements

It also demonstrates how a **simple real-world application** can be built using basic Python knowledge.

---

# 🧠 Python Concepts Used

This project uses several important Python concepts.

### Lists

A list stores multiple tasks.

Example:

```python
tasks = []
```

Tasks are added using:

```python
tasks.append(task)
```

---

### Dictionaries

Each task is stored as a dictionary containing information.

Example:

```python
task = {
"title": "Study Python",
"priority": "High",
"due_date": "15/03/2026",
"completed": False
}
```

Dictionaries allow us to store **structured data**.

---

### Functions

Functions help organize the code into reusable blocks.

Example:

```python
def add_task():
```

Each function performs a specific operation.

---

### Loops

Loops allow the program to repeat actions.

Example:

```python
for i in range(len(tasks)):
```

This loop goes through every task in the list.

---

### Conditional Statements

Conditions control the flow of the program.

Example:

```python
if choice == "1":
```

This executes code depending on user input.

---

### User Input

The program interacts with the user using:

```python
input()
```

Example:

```python
title = input("Enter task title: ")
```

---

# ⚙️ Functions Used in the Program

The program is divided into multiple functions to keep the code clean and easy to understand.

---

## 1️⃣ priority_symbol()

Purpose:

Displays priority using emojis.

Example output:

```
🔴 High
🟡 Medium
🟢 Low
```

Why it is used:

It makes the task list more visually clear.

---

## 2️⃣ view_tasks()

Purpose:

Displays all tasks stored in the list.

What it does:

* Checks if the task list is empty
* Loops through all tasks
* Prints task details like title, priority, due date, and status

---

## 3️⃣ add_task()

Purpose:

Allows the user to add a new task.

What it does:

1. Asks the user for task title
2. Asks for priority
3. Asks for due date
4. Creates a dictionary for the task
5. Adds the task to the list

---

## 4️⃣ complete_task()

Purpose:

Marks a task as completed.

What it does:

* Displays tasks
* Asks the user to select a task number
* Changes `"completed"` from `False` to `True`

---

## 5️⃣ delete_task()

Purpose:

Removes a task from the list.

What it does:

* Shows all tasks
* Asks which task to delete
* Removes it using `.pop()`

---

## 6️⃣ search_task()

Purpose:

Search tasks using a keyword.

Example:

Searching for **"python"** will display tasks containing that word in the title.

---

## 7️⃣ task_counter()

Purpose:

Shows statistics about tasks.

Example output:

```
Total Tasks: 5
Completed: 2
Pending: 3
```

---

## 8️⃣ menu()

Purpose:

Controls the entire program.

What it does:

* Displays the main menu
* Takes user input
* Calls the correct function

Example menu:

```
1. View Tasks
2. Add Task
3. Mark Task Completed
4. Delete Task
5. Search Task
6. Task Counter
7. Exit
```

---

# 📊 Program Workflow

The program follows this flow:

```
Start Program
      │
      ▼
Show Menu
      │
      ▼
User Selects Option
      │
      ▼
Call Corresponding Function
      │
      ▼
Perform Task Operation
      │
      ▼
Return to Menu
```

The program continues until the user selects **Exit**.

---

# 🖥 Example Program Output

```
============================
       TO-DO LIST APP
============================
1. View Tasks
2. Add Task
3. Mark Task Completed
4. Delete Task
5. Search Task
6. Task Counter
7. Exit
```

Example task view:

```
Task 1
Title: Study Python
Priority: 🔴 High
Due Date: 15/03/2026
Status: ❌ Pending
```

---

# 🎓 What Beginners Learn from This Project

By building this project, beginners practice:

* Writing structured Python programs
* Using lists and dictionaries together
* Creating reusable functions
* Handling user input
* Designing a simple CLI application

---

# 🔮 Possible Future Improvements

You can improve this project by adding:

* File storage (saving tasks permanently)
* Due date reminders
* Task sorting by priority
* Graphical interface using Tkinter
* Web version using Flask

---

# 👩🏻‍💻 Author

Created as a **beginner Python project to practice programming fundamentals and build problem-solving skills.**

---

If you want, I can also give you a **much more impressive “professional GitHub README” (with badges, screenshots, project structure, and diagrams)** that makes the repo look like a **strong portfolio project for recruiters**.
