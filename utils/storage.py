import json
from models.user import User
from models.project import Project
from models.task import Task


def save_data(users, projects, tasks, filename="data/database.json"):
    """Convert application objects into dictionaries and save them as JSON."""

    data = {
        "users": [
            {
                "name": user.name,
                "email": user.email
            }
            for user in users
        ],

        "projects": [
            {
                "project_id": project.project_id,
                "title": project.title,
                "description": project.description,
                "due_date": project.due_date,
                "user_email": project.user.email
            }
            for project in projects
        ],

        "tasks": [
            {
                "task_id": task.task_id,
                "title": task.title,
                "status": task.status,
                "project_id": task.project.project_id,
                "contributors": [
                    user.email for user in task.contributors
                ]
            }
            for task in tasks
        ]
    }
    
    """with open opens the file and automatically closes it when the operation finishes
       The modes are:
            r for read
            w for write, replaces existing content
            a for appeand    """
    
    with open(filename, "w") as file:
        json.dump(data, file, indent=4) #Converts our Python dictionary into JSON and writes it to the file


def load_data(filename="data/database.json"):
    """Load JSON data and reconstruct users, projects and tasks."""

    try:
        with open(filename, "r") as file:
            data = json.load(file) #Reads the JSON file and converts its contents into Python dictionaries and lists.

    except FileNotFoundError:
        return [], [], []

    except json.JSONDecodeError:
        print("Warning: Database file contains invalid JSON.")
        return [], [], []

    # Recreate users
    users = [
        User(item["name"], item["email"])
        for item in data.get("users", [])
    ]

    # Create lookup dictionaries
    users_by_email = {user.email: user for user in users}

    projects = []

    for item in data.get("projects", []):
        owner = users_by_email[item["user_email"]]

        project = Project(
            item["title"],
            item["description"],
            item["due_date"],
            owner
        )

        project.project_id = item["project_id"]
        owner.add_project(project)
        projects.append(project)

    # Recreate tasks
    projects_by_id = {
        project.project_id: project for project in projects
    }

    tasks = []

    for item in data.get("tasks", []):
        project = projects_by_id[item["project_id"]]

        task = Task(item["title"], project)
        task.task_id = item["task_id"]
        task.status = item["status"]

        project.add_task(task)

        for email in item["contributors"]:
            if email in users_by_email:
                task.add_contributor(users_by_email[email])

        tasks.append(task)

    # Restore ID counters
    Project.project_count = max(
        (project.project_id for project in projects),
        default=0
    )

    Task.task_count = max(
        (task.task_id for task in tasks),
        default=0
    )

    return users, projects, tasks
