📝 Simple Python To-Do List App

A beginner-friendly command-line To-Do List application built using Python.

This application helps users organize daily responsibilities by allowing them to add, view, search, complete, and delete tasks. It includes task priorities, categories, due dates, input validation, and permanent data storage.

🎯 Project Overview

The purpose of this project is to provide a simple task management application while demonstrating important Python programming concepts.

Each task includes:

Task title

Priority level (High, Medium, Low)

Category (Household, Work, Kids, Personal)

Due date

Completion status

🚀 Features

View all tasks.

Add new tasks.

Assign priority levels.

Organize tasks by category.

Enter task due dates.

Mark tasks as completed.

Delete tasks.

Search tasks by keyword.

View task statistics.

Save tasks permanently using JSON file storage.

Validate user input to prevent common errors.

✨ Project Improvements

This project was enhanced with three main improvements:

1. Permanent Task Storage

Previously, tasks were stored only in the program's memory and disappeared when the application closed.

The application now uses a tasks.json file to save task information. Tasks are automatically loaded when the application starts and updated when tasks are added, completed, or deleted.

2. Input Validation

Input validation was added to make the application more reliable and user-friendly.

Examples include:

Preventing blank task titles.

Rejecting invalid priority selections.

Handling non-numeric task numbers.

Requiring valid numbered selections.

3. Task Categories

Users can organize tasks into four categories:

Household

Work

Kids

Personal

This makes it easier to separate responsibilities and find specific tasks.

💾 Data Storage

Tasks are saved in a JSON file named tasks.json.

Example task:

{
    "title": "Buy groceries",
    "priority": "High",
    "category": "Household",
    "due_date": "01/01/2027",
    "completed": false
}

The JSON file allows task information to remain available even after the application is closed.

🧠 Python Concepts Used

This project demonstrates:

Lists: Store multiple tasks.

Dictionaries: Organize individual task information.

Functions: Separate the application into reusable operations.

Loops: Repeat the menu and process tasks.

Conditional Statements: Control program decisions.

User Input: Collect information from users.

JSON: Store and retrieve task information.

Exception Handling: Handle invalid user input and file errors.

⚙️ How to Run the Application

Requirements

Python 3 installed.

A code editor or terminal.

Instructions

Clone or download the repository.

Open the project folder.

Run the following command in your terminal:

python todo.py

Follow the menu instructions to manage your tasks.

📁 Project Structure

to-do_list/
│
├── README.md
├── todo.py
└── tasks.json

Note: The tasks.json file is created automatically when task data is saved.

🖥️ Main Menu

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

🎓 Learning Outcomes

This project provides practical experience with Python fundamentals, data structures, functions, user input, error handling, and file storage.

The improvements demonstrate how a basic beginner application can be expanded into a more useful and reliable task management program.

👩🏻‍💻 Author

Created as an individual programming improvement project to practice Python development, problem-solving, and software enhancement.