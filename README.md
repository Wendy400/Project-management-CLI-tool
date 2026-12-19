# Python Project Management CLI

A command-line application built with Python for managing users, projects, and tasks. The application supports creating and updating projects, assigning tasks to contributors, tracking task completion, and storing application data in a JSON file.

## Features

- **User Management:** Register and list users.
- **Project Management:** Create, view, and edit projects.
- **Task Management:** Create, view, edit, and complete tasks.
- **Task Contributors:** Assign multiple users to a task.
- **Data Persistence:** Save and retrieve application data using JSON.
- **Input Validation:** Validate project and task titles and prevent duplicate user emails.
- **Command-Line Interface:** Use `argparse` to execute application commands.
- **Rich Terminal Output:** Display information using formatted terminal tables.

## Technologies Used

- Python 3
- Pipenv
- Rich
- Argparse
- JSON
- Pytest

## Project Structure

```text
python-CLI/
│
├── main.py
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── utils/
│   ├── __init__.py
│   └── storage.py
│
├── data/
│   └── database.json
│
├── tests/
│   ├── __init__.py
│   ├── test_user.py
│   ├── test_project.py
│   ├── test_task.py
│   ├── test_storage.py
│   └── test_cli.py
│
├── Pipfile
├── Pipfile.lock
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate into the project directory

```bash
cd python-CLI
```

### 3. Install dependencies

```bash
pipenv install
```

### 4. Activate the virtual environment

```bash
pipenv shell
```

Alternatively, run commands using `pipenv run` without activating the environment.

## Running the Application

Display available commands:

```bash
python main.py --help
```

### User Management

Add a user:

```bash
python main.py add-user --name "John" --email "john@gmail.com"
```

List users:

```bash
python main.py list-users
```

### Project Management

Create a project:

```bash
python main.py add-project --user "Brian" --title "Ecommerce Website" --description "Build an online shopping platform" --due-date "2027-02-15"
```

List all projects:

```bash
python main.py list-projects
```

Filter projects by user:

```bash
python main.py list-projects --user "Brian"
```

Edit a project:

```bash
python main.py edit-project --project-id 1 --title "Updated Ecommerce Website"
```

### Task Management

Create a task:

```bash
python main.py add-task --project "Ecommerce Website" --title "Create product listing" --contributors "Brian" "Wendy"
```

List all tasks:

```bash
python main.py list-tasks
```

Filter tasks by project:

```bash
python main.py list-tasks --project "Ecommerce Website"
```

Edit a task:

```bash
python main.py edit-task --task-id 1 --title "Updated product listing" --status Completed
```

Assign contributors:

```bash
python main.py edit-task --task-id 1 --contributors "Brian" "Wendy"
```

Mark a task as completed:

```bash
python main.py complete-task --task-id 1
```

**Note:** Replace example names, project IDs, and task IDs with values from your own application data.

## Running Tests

The project uses Pytest for automated testing.

Run all tests:

```bash
pipenv run pytest -v
```

The test suite covers:

- User model functionality.
- Project model functionality.
- Task model functionality.
- JSON data storage and retrieval.
- Command-line operations.

## Data Storage

Application data is stored in:

```text
data/database.json
```

The application uses Python's built-in `json` module to serialize objects into JSON and reconstruct them when the application starts.

## Object-Oriented Programming Concepts

This project demonstrates:

- **Classes and Objects:** User, Project, Task, and Person classes.
- **Inheritance:** User inherits from Person.
- **Encapsulation:** Properties and setters control access to project and task titles.
- **Polymorphic representations:** Classes implement `__str__()` and `__repr__()`.
- **Class Attributes:** Project and Task classes maintain ID counters.
- **Relationships:** One-to-many and many-to-many relationships between application entities.

## Author

Wendy Wahome

